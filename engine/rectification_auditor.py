"""Revisión de IRPF 2022–2025. Los cálculos fiscales pertenecen a los targets Catala.

Se compara la cuota líquida (sin deducciones en la cadena simple) o, si se
aportan retenciones, la diferencial con signo. Una diferencia no acredita
por sí sola qué casilla se omitió. Los indicios sirven para cotejar el original.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import date, timedelta
from fractions import Fraction
from typing import Any, Iterable, Literal, Mapping

import past_returns
import vertical_catala as vc
import vertical_coverage as coverage
from ingest import VerifiedFiscalDossier, to_irpf_inputs
from vertical_facts import Case, LossHarvestingFacts
from vertical_irpf_2025 import evaluate_irpf_2025
from vertical_irpf_historical import evaluate_historical_irpf
from vertical_pazos import INTEREST, SURCHARGE

_LGT = past_returns.LGT_PACKAGE
_REGIONS = {"GA": "Galicia", "MD": "Madrid", "AN": "Andalucia", "CT": "Catalonia", "CV": "Valencia"}
_INCOME = ("gross_employment_cents", "social_security_cents", "savings_income_cents", "pension_reduction_cents")
_DEDUCTIONS = ("donations_base_cents", "donations_to_foundations_cents", "political_party_contributions_cents")
_SETTLEMENTS = {
    "GA": ("Galicia_tax_liability", "GaliciaTaxLiability2025"),
    "MD": ("Madrid_regional_settlement", "MadridRegionalSettlement2025"),
}
Facts = Case | Mapping[str, Any]


@dataclass(frozen=True)
class HistoricalReturnInput:
    """Hechos corregidos. Las interrupciones deben estar acreditadas para el derecho revisado.

    En una conjunta sin spouse_case se esperan los hechos ya agregados.
    Las retenciones explícitas son el total, nunca se suman dos veces.
    """

    exercise: int
    residence: str
    declared_quota_cents: int
    case: Facts
    filing_deadline: date | None = None
    interruption_dates: tuple[date, ...] = ()
    withholdings_cents: int = 0
    filing_mode_declared: str = "individual"
    default_interest_rate: str = "0.040625"

    def __post_init__(self) -> None:
        _cents(self.declared_quota_cents, signed=True)
        _cents(self.withholdings_cents)
        if Fraction(self.default_interest_rate) < 0:
            raise ValueError("tipo de interés negativo")
        if self.filing_mode_declared.lower() not in ("individual", "joint", "conjunta"):
            raise ValueError("modalidad declarada desconocida")


@dataclass(frozen=True)
class YearAuditFinding:
    exercise: int
    prescribed: bool
    prescription_deadline: date  # último día incluido
    days_remaining: int
    declared_quota_cents: int
    recomputed_quota_cents: int | None
    delta_cents: int | None
    action: Literal["rectificacion_art_120_3", "complementaria_art_27", "sin_diferencia", "prescrito"]
    recoverable_amount_cents: int
    surcharge_cents: int
    late_interest_cents: int
    alternative_joint_savings_cents: int | None
    reasons: tuple[str, ...]
    provenance_state: str


@dataclass(frozen=True)
class RectificationReport:
    as_of_date: date
    findings: tuple[YearAuditFinding, ...]
    total_recoverable_cents: int
    total_additional_payable_cents: int  # principal, recargo íntegro e interés
    urgent_deadlines: tuple[int, ...]
    warnings: tuple[str, ...]


def _cents(amount: int, *, signed: bool = False) -> int:
    if type(amount) is not int:
        raise TypeError("se requieren céntimos enteros")
    if amount < 0 and not signed:
        raise ValueError("importe negativo fuera de dominio")
    return amount


def _day(day: date):
    return vc.date(day.year, day.month, day.day)


def _deadline(filing: date, acts: tuple[date, ...], today: date, *, assessment: bool) -> date:
    """Arts. 66–68. El plazo ordinario se cuenta desde el día siguiente.

    Se supone que el plazo de solicitud coincide con el de presentación y
    que los actos comunicados interrumpen el derecho objeto de revisión.
    """
    periods = vc.module("Lgt_prescription_periods", _LGT)
    computation = vc.module("Lgt_prescription_computation", _LGT)
    if assessment:
        right_name, rule, kind = "DetermineTaxDebtByAssessment", "AssessmentFromFilingDeadline", "TaxpayerAssessmentAction"
    else:
        right_name, rule, kind = "RequestRefunds", "RequestRefundFromRefundDeadline", "TaxpayerRectificationAction"
    right = vc.enum(periods.LgtPrescribedRight, right_name)
    years = vc.run("Lgt_prescription_periods", "LgtPrescriptionPeriod", _LGT,
                   prescribed_right=right).prescription_years
    start = vc.run(
        "Lgt_prescription_computation", "LgtPrescriptionStartDate", _LGT,
        start_rule=vc.enum(computation.LgtPrescriptionStartRule, rule),
        filing_deadline_date=_day(filing), voluntary_period_end_date=_day(filing),
        refund_deadline_date=vc.option(_day(filing)), accrual_date=vc.option(None),
        latest_collection_action_notice_date=vc.option(None), responsibility_facts_date=vc.option(None),
    ).prescription_start_date

    def last_day(first) -> date:
        if first.value is None:
            raise ValueError("Catala no ha determinado el inicio de la prescripción")
        until = computation.date_en.add_round_down(first.value, computation.Duration((int(years), 0, 0)))
        return past_returns._as_date(until) - timedelta(days=1)

    expiry = last_day(start)
    # Cada acto se contrasta con el vencimiento anterior, nunca con el del primer plazo.
    for day in sorted(set(acts)):
        if day <= filing:
            continue
        if day > today or day > expiry:
            break
        mod = vc.module("Lgt_prescription_interruption", _LGT)
        act = mod.LgtInterruptiveAct(
            act_date=_day(day), act_kind=vc.enum(mod.LgtInterruptiveActKind, kind),
        )
        result = vc.run(
            "Lgt_prescription_interruption", "LgtPrescriptionInterruption", _LGT,
            prescribed_right=right, interruptive_acts=vc.array([act]),
            prescription_expiry_date=vc.option(_day(expiry)),
            firm_resolution_notice_date=vc.option(None), prosecutor_file_return_notice_date=vc.option(None),
            insolvency_conclusion_firm_date=vc.option(None), convenio_approval_date=vc.option(None),
            debt_subject_to_convenio=vc.boolean(False), convenio_debt_exigible_date=vc.option(None),
            administrative_court_suspension_agreed=vc.boolean(False), obligation_is_joint_shared=vc.boolean(False),
            claim_limited_to_one_obligor=vc.boolean(False), connected_obligations_with_different_taxation=vc.boolean(False),
        )
        expiry = last_day(result.prescription_restart_date)
    return expiry


def _accessories(filing: date, today: date, delta: int, rate: str) -> tuple[int, int]:
    """Supuesto ordinario de presentación y pago voluntarios, sin dispensa ni reducción."""
    applies = vc.run(
        SURCHARGE, "LgtLateFilingSurchargeApplicability", _LGT,
        prior_administrative_requirement=vc.boolean(False),
        presented_after_statutory_deadline=vc.boolean(today > filing),
        paid_or_requested_deferral_at_presentation=vc.boolean(True),
    )
    if not applies.late_filing_surcharge_applies.value:
        return 0, 0
    result = vc.run(
        SURCHARGE, "LgtLateFilingSurcharge", _LGT,
        filing_deadline_date=_day(filing), presentation_date=_day(today),
        complete_months_of_delay=vc.integer(past_returns._complete_months(filing, today)),
        amount_to_be_paid=vc.money(delta),
    )
    surcharge = int(result.late_filing_surcharge)
    if result.interest_excluded_by_surcharge.value:
        return surcharge, 0
    start = vc.run(
        SURCHARGE, "LgtLateFilingSurchargeInterest", _LGT,
        filing_deadline_date=_day(filing), liquidation_derived_from_late_declaration=vc.boolean(False),
    ).late_filing_interest_start_date
    # Ambos extremos incluidos, como en CatalaRegularisationPort de vertical_pazos.
    days = (today - past_returns._as_date(start)).days + 1
    segment = vc.module(INTEREST, _LGT).LgtInterestRateSegment(
        segment_start_date=start, segment_end_date=_day(today), segment_days=vc.integer(days),
        applicable_interest_rate=vc.decimal(rate),
    )
    interest = vc.run(
        INTEREST, "LgtDefaultInterestAmount", _LGT, default_interest_base=vc.money(delta),
        interest_rate_segments=vc.array([segment]),
    )
    return surcharge, int(interest.default_interest_amount)


def _region(value: str) -> str:
    code = value.strip().upper()
    return {"MA": "MD", "VC": "CV"}.get(code, code)


def _provenance(year: int, region: str, entries: dict[str, coverage.CoverageEntry],
                reasons: list[str], settlement: bool) -> str:
    """Mínimo de los estados de los módulos IRPF anuales de la ruta ejecutada."""
    if year not in range(2022, 2026) or region not in _REGIONS or (year < 2024 and region not in ("GA", "MD")):
        raise ValueError(f"sin cadena histórica ejecutable para {year} {region}")
    modules = ["Employment_net", "Minimo_personal", "State_gross_tax",
               f"{_REGIONS[region]}_minimum", f"{_REGIONS[region]}_scale"]
    if year == 2025:
        modules += ["Tax_bases_integration", "Tax_base_reductions", "Joint_filing", "State_deductions",
                    "Movable_capital_income", "Real_estate_income", "Imputed_income", "Capital_gains_rules",
                    "Capital_gains_exemptions", "Filing_obligation_and_modelo100"]
    if settlement:
        modules.append(_SETTLEMENTS[region][0])
    states = {}
    for module in modules:
        path = vc.relative_module_path(f"{module}_{year}")
        state = coverage.state_of(path, entries)
        if state not in {"auditado", "validado_aeat"}:
            raise ValueError(f"cobertura insuficiente en {module}_{year}")
        states[module] = state
    for state in ("validado_aeat", "auditado"):
        names = [name for name, value in states.items() if value == state]
        if names:
            reasons.append(f"IRPF {year} {region} · {state} · {', '.join(names)}")
    return "auditado" if "auditado" in states.values() else "validado_aeat"


def _facts(case: Facts, year: int, region: str, warnings: list[str]) -> dict[str, Any]:
    if isinstance(case, Case):
        if case.person.exercise != year or case.exercise != year:
            raise ValueError("el ejercicio del Case no coincide")
        pay = case.compensation
        if pay and (pay.contract_kind == "factura" or pay.gross_cents is None):
            raise ValueError("se necesita una retribución del trabajo acreditada")
        if (case.transmission or case.business_income_cents or case.rental_gross_cents
                or case.imputed_estate_days or case.flexible_health_insurance_paid_cents
                or case.flexible_transport_paid_cents or case.paid_work_under_sale_or_gift_label):
            raise ValueError("rentas fuera del alcance de la cadena histórica simple")
        if case.descendants or case.ascendants or case.pending_general_capital_losses_cents:
            raise ValueError("mínimos familiares o pérdidas generales sin ruta histórica")
        if (case.primary_residence_transitional_amount_cents
                or case.primary_residence_transitional_patrimony_start_cents is not None
                or case.primary_residence_transitional_patrimony_end_cents is not None
                or case.primary_residence_transitional_interest_and_financing_expenses_cents is not None):
            raise ValueError("deducciones fuera del alcance de la cadena histórica simple")
        data = dict(
            residence=case.person.residence, birth_date=case.person.birth_date, accrual_date=case.accrual_date,
            gross_employment_cents=pay.gross_cents if pay else 0,
            social_security_cents=pay.social_security_cents if pay else 0,
            savings_income_cents=case.movable_capital_income_cents,
            pension_reduction_cents=case.prevision_social_reduction_cents,
            pending_movable_capital_losses_cents=case.pending_movable_capital_losses_cents,
            pending_savings_capital_losses_cents=case.pending_savings_capital_losses_cents,
            transfers=tuple(x for x in (case.loss_harvesting, case.loss_compensation_loss) if x),
            disability_level=case.disability_level,
            disability_requires_assistance_or_reduced_mobility=case.disability_requires_assistance_or_reduced_mobility,
            donations_effective_rate=case.donations_effective_rate,
            **{name: getattr(case, name) for name in _DEDUCTIONS},
            spouse_case=case.spouse_case, family_unit_modality=case.family_unit_modality,
            lives_with_parent_of_a_member_child=case.lives_with_parent_of_a_member_child,
        )
    else:
        data = dict(case.get("input", case))
    for key in ("region", "residence", "ccaa"):
        if _region(data.pop(key, region)) != region:
            raise ValueError("residencia contradictoria")
    for key in ("exercise", "tax_year"):
        if data.pop(key, year) != year:
            raise ValueError("ejercicio contradictorio")
    if "birth_date" not in data:
        warnings.append("Sin fecha de nacimiento se usa el supuesto de la cadena anual (01/01/1990).")
        data["birth_date"] = date(1990, 1, 1)
    data.setdefault("accrual_date", date(year, 12, 31))
    for key in ("birth_date", "accrual_date"):
        if isinstance(data[key], str):
            data[key] = date.fromisoformat(data[key])
        if not isinstance(data[key], date):
            raise ValueError(f"falta {key}")
    if data["accrual_date"].year != year or data["birth_date"] > data["accrual_date"]:
        raise ValueError("fecha de nacimiento o devengo incoherente")
    for key in _INCOME:
        data[key] = _cents(data.get(key, 0))
    if year < 2025 and data["pension_reduction_cents"]:
        raise ValueError("la cadena anterior a 2025 no admite reducciones de previsión social")
    data["region"] = "VC" if year == 2025 and region == "CV" else region
    unknown = data.keys() - {*_INCOME, *_DEDUCTIONS, "birth_date", "accrual_date", "region",
                             "family_unit_modality", "lives_with_parent_of_a_member_child", "spouse_case",
                             "transfers", "pending_movable_capital_losses_cents", "pending_savings_capital_losses_cents",
                             "custody_expenses_cents", "released_loss_cents", "withholdings_cents", "filing_mode",
                             "disability_level", "disability_requires_assistance_or_reduced_mobility",
                             "donations_effective_rate", "regional_deductions_cents"}
    if unknown:
        raise ValueError(f"hechos sin ruta histórica: {', '.join(sorted(unknown))}")
    return data


def _savings(data: dict[str, Any], year: int, reasons: list[str]) -> None:
    """Integra operaciones verificadas en la base anual, sin usar el paquete de 2026 de ingest."""
    transfers: tuple[LossHarvestingFacts, ...] = data.pop("transfers", ())
    movable = _cents(data.pop("pending_movable_capital_losses_cents", 0))
    capital = _cents(data.pop("pending_savings_capital_losses_cents", 0))
    custody = _cents(data.pop("custody_expenses_cents", 0))
    gains = _cents(data.pop("released_loss_cents", 0), signed=True)
    if not (transfers or movable or capital or custody or gains):
        return
    if year != 2025:
        raise ValueError("solo 2025 dispone de integración del ahorro, custodia y pérdidas en Catala")
    package = "lirpf_2025"
    for transfer in transfers:
        if transfer.transfer_date.year != year:
            raise ValueError("transmisión de otro ejercicio")
        rule = vc.module("Capital_gains_rules_2025", package)
        reacquisition = transfer.reacquisition_date
        homogeneous = transfer.homogeneous_acquisition_date
        washed = vc.run(
            "Capital_gains_rules_2025", "WashSaleLossBlock2025", package,
            asset_kind=vc.enum(rule.CapitalAssetKind2025, transfer.asset_kind),
            transfer_date=_day(transfer.transfer_date),
            reacquisition_date=vc.option(_day(reacquisition) if reacquisition else None),
            homogeneous_acquisition_date=vc.option(_day(homogeneous) if homogeneous else None),
            capital_gain_or_loss=vc.money(_cents(transfer.capital_gain_or_loss_cents, signed=True)),
        )
        gains += int(washed.computed_capital_gain_or_loss)
        if int(washed.deferred_capital_loss):
            reasons.append(f"Pérdida diferida por recompra de valores ({int(washed.deferred_capital_loss)} céntimos).")
    net = vc.run(
        "Movable_capital_income_2025", "NetMovableCapitalIncome2025", package,
        gross_movable_capital_income=vc.money(data["savings_income_cents"]),
        gross_general_movable_capital_income=vc.money(0), administration_and_deposit_expenses=vc.money(custody),
        assistance_technical_and_lease_expenses=vc.money(0), generation_period_exceeds_two_years=vc.boolean(False),
        irregularly_obtained_in_time=vc.boolean(False), accrued_in_single_tax_period=vc.boolean(False),
    )
    savings = vc.run(
        "Tax_bases_integration_2025", "SavingsTaxBase2025", package,
        net_movable_capital_income=net.net_movable_capital_income, excess_related_party_income=vc.money(0),
        savings_capital_gain_or_loss=vc.money(gains),
        pending_movable_capital_income_loss_from_prior_years=vc.money(movable),
        pending_savings_capital_loss_from_prior_years=vc.money(capital),
    )
    data["savings_income_cents"] = int(savings.savings_tax_base)
    reasons.append(f"Revisar custodia ({custody} céntimos), transmisiones y compensación de pérdidas. "
                   f"Base del ahorro de Catala de {int(savings.savings_tax_base)} céntimos.")


def _needs_settlement(data: dict[str, Any]) -> bool:
    return (data.get("disability_level", "None") != "None" or bool(data.get("regional_deductions_cents"))
            or any(data.get(key) for key in _DEDUCTIONS))


def _disabled_worker_bases(data: dict[str, Any]) -> dict[str, Any]:
    """La cadena simple fija DisabilityLevel a None. Rehace el tramo afectado en Catala."""
    package = "lirpf_2025"
    fiscal = vc.module("Fiscal_types", package)
    zero = vc.money(0)
    gross = vc.money(data["gross_employment_cents"])
    assistance = data.get("disability_requires_assistance_or_reduced_mobility", False)
    expenses = vc.run(
        "Employment_net_2025", "DeductibleEmploymentExpenses2025", package,
        gross_employment_income=gross, irregular_work_reduction=zero,
        social_security_contributions=vc.money(data["social_security_cents"]), passive_rights_deductions=zero,
        orphan_school_contributions=zero, union_fees=zero, professional_college_fees=zero,
        legal_defence_expenses=zero, disability_level=vc.enum(fiscal.DisabilityLevel, data["disability_level"]),
        active_worker=vc.boolean(True), requires_assistance_or_reduced_mobility=vc.boolean(assistance),
        unemployed_registered_at_employment_office=vc.boolean(False),
        relocation_requires_change_of_residence=vc.boolean(False), relocation_period_offset=vc.option(None),
    )
    reduction = vc.run(
        "Employment_net_2025", "EmploymentIncomeReduction2025", package, gross_employment_income=gross,
        irregular_work_reduction=zero, expenses_excluding_other_expenses=expenses.expenses_excluding_other_expenses,
        non_employment_income_excluding_exempt=vc.money(data["savings_income_cents"]),
    )
    employment = vc.run(
        "Employment_net_2025", "NetEmploymentIncome2025", package, gross_employment_income=gross,
        irregular_work_reduction=zero, deductible_employment_expenses=expenses.deductible_employment_expenses,
        employment_income_reduction=reduction.employment_income_reduction,
    )
    general = vc.run(
        "Tax_bases_integration_2025", "GeneralTaxBase2025", package,
        net_employment_income=employment.net_employment_income, net_real_estate_income=zero,
        net_general_movable_capital_income=zero, business_net_income_after_reductions=zero,
        imputed_real_estate_income=zero, cfc_imputed_income=zero, image_rights_imputed_income=zero,
        tax_haven_iic_imputed_income=zero, corporate_transparency_imputed_income=zero,
        excess_related_party_income=zero, general_capital_gain_or_loss=zero,
        pending_capital_losses_from_prior_years=zero,
    )
    taxable = vc.run(
        "Tax_base_reductions_2025", "TaxableBases2025", package,
        general_tax_base=general.general_tax_base, savings_tax_base=vc.money(data["savings_income_cents"]),
        filing_mode=vc.enum(fiscal.FilingMode, data.get("filing_mode", "Individual")),
        family_unit_modality=vc.enum(vc.module("Joint_filing", package).FamilyUnitModality,
                                     data.get("family_unit_modality", "NotInFamilyUnit")),
        lives_with_parent_of_a_member_child=vc.boolean(data.get("lives_with_parent_of_a_member_child", False)),
        prevision_social_reduction=vc.money(data["pension_reduction_cents"]), disability_plan_reduction=zero,
        protected_patrimony_reduction=zero, compensatory_pension_and_alimony_reduction=zero,
        professional_athletes_mutuality_reduction=zero,
    )
    return dict(general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base)


def _settle_2025(data: dict[str, Any], boxes: dict, withheld: int, reasons: list[str]) -> int:
    """Cierra las bases de la cadena anual con los mínimos y deducciones documentados."""
    region = data["region"]
    module, scope = _SETTLEMENTS[region]
    bases = dict(general_taxable_base=vc.money(boxes["0505"]), savings_taxable_base=vc.money(boxes["0510"]))
    gross, minimum = vc.money(boxes["0545"]), vc.money(boxes["0520"])
    level = data.get("disability_level", "None")
    if level != "None":
        if data["gross_employment_cents"]:
            bases = _disabled_worker_bases(data)
            reasons.append("Gastos deducibles por discapacidad del trabajador activo.")
        assistance = vc.boolean(data.get("disability_requires_assistance_or_reduced_mobility", False))
        state = vc.run(
            "Minimo_personal_2025", "DisabilityAllowance2025", "lirpf_2025",
            period_start=vc.date(2025, 1, 1), accrual_date=_day(data["accrual_date"]),
            contributor_disability_level=vc.enum(vc.module("Fiscal_types", "lirpf_2025").DisabilityLevel, level),
            contributor_requires_assistance_or_reduced_mobility=assistance,
            descendants=vc.array([]), ascendants=vc.array([]),
        )
        prefix = "taxpayer" if region == "MD" else "contributor"
        regional = vc.run(
            f"{_REGIONS[region]}_minimum_2025", f"{_REGIONS[region]}DisabilityAllowance2025", "ccaa_2025",
            allowance_generating_descendants=vc.array([]), allowance_generating_ascendants=vc.array([]),
            **{f"{prefix}_disability_level": vc.enum(vc.module("Fiscal_types", "ccaa_2025").DisabilityLevel, level),
               f"{prefix}_requires_assistance_or_reduced_mobility": assistance},
        )
        minimum += regional.regional_disability_allowance
        gross = vc.run(
            "State_gross_tax_2025", "StateGrossTax2025", "lirpf_2025", **bases,
            state_personal_and_family_allowance=vc.money(boxes["0519"]) + state.disability_allowance,
            food_annuities_to_children=vc.money(0), children_entitled_to_descendants_allowance=vc.boolean(False),
        ).state_gross_tax
        reasons.append(f"Mínimos estatal y autonómico por discapacidad ({level}).")
    rate = data.get("donations_effective_rate", "0")
    if not 0 <= Fraction(rate) <= 1 or (data.get("donations_base_cents") and not Fraction(rate)):
        raise ValueError("se requiere un tipo efectivo de donativos válido")
    donations = vc.run(
        "State_deductions_2025", "DonationsDeduction2025", "lirpf_2025", **bases,
        ley_49_2002_deduction_base=vc.money(_cents(data.get("donations_base_cents", 0))),
        ley_49_2002_effective_rate=vc.decimal(rate),
        donations_to_foundations_and_public_utility_associations=vc.money(
            _cents(data.get("donations_to_foundations_cents", 0))),
        political_party_dues_and_contributions=vc.money(_cents(data.get("political_party_contributions_cents", 0))),
    ).donations_deduction
    deductions = [vc.money(_cents(x)) for x in data.get("regional_deductions_cents", ())]
    if int(donations):
        reasons.append(f"Deducción por donativos y aportaciones del art. 68.3 ({int(donations)} céntimos).")
    if deductions:
        reasons.append("Contrastar las deducciones autonómicas documentadas con las declaradas.")
    net = vc.run(
        "State_deductions_2025", "StateNetTaxLiability2025", "lirpf_2025", state_gross_tax=gross,
        article_68_1_deduction=vc.money(0), article_68_2_to_68_5_deductions=donations,
    )
    local = vc.run(
        f"{module}_2025", scope, "ccaa_2025", **bases, regional_personal_and_family_allowance=minimum,
        article_68_2_to_68_5_deductions=donations, regional_deductions=vc.array(deductions),
    )
    model = vc.run(
        "Filing_obligation_and_modelo100_2025", "Modelo100StateReturn2025", "lirpf_2025",
        state_net_tax_liability=net.state_net_tax_liability, regional_net_tax_liability=local.regional_net_tax_liability,
        international_double_taxation_deduction=vc.money(0), other_differential_deductions=vc.money(0),
        withholdings=vc.money(withheld), payments_on_account=vc.money(0),
    )
    return int(model.differential_tax)


def _annual_quota(item: HistoricalReturnInput, data: dict[str, Any], reasons: list[str],
                  warnings: list[str]) -> tuple[int, int | None]:
    year, region = item.exercise, _region(item.residence)
    spouse = data.pop("spouse_case", None)
    embedded = _cents(data.pop("withholdings_cents", 0))
    withheld = item.withholdings_cents or embedded
    data.pop("filing_mode", None)  # Se mantiene siempre la opción declarada.
    joint = item.filing_mode_declared.lower() != "individual"
    _savings(data, year, reasons)
    age = vc.run("Fiscal_types", "CompletedAge", f"lirpf_{year}",
                 birth_date=_day(data["birth_date"]), reference_date=_day(data["accrual_date"]))
    reasons.append(f"Contrastar el mínimo personal a los {int(age.completed_age)} años de edad al devengo.")
    if withheld:
        reasons.append(f"Retenciones incluidas en la cuota diferencial ({withheld} céntimos).")
    if year < 2025:
        if joint:
            raise ValueError("tributación conjunta histórica disponible solo para 2025")
        if spouse is not None:
            warnings.append("Sin cadena conjunta para este ejercicio. No se estima ahorro alternativo.")
        result = evaluate_historical_irpf(year, data, backend="python")
        # La cadena publica la cuota antes de retenciones. Conciliación con la cifra declarada.
        reasons.append("Cuota histórica simple sin deducciones estatales ni autonómicas.")
        return int(result["total_tax_cents"]) - withheld, None

    if data["pension_reduction_cents"]:
        reasons.append(f"Reducción de previsión social aportada ({data['pension_reduction_cents']} céntimos).")
    alternative = None
    if spouse is not None:
        other = _facts(spouse, year, region, warnings)
        if _needs_settlement(data) or _needs_settlement(other):
            raise ValueError("comparación conjunta con discapacidad o deducciones fuera de alcance")
        _savings(other, year, reasons)
        combined = {**data, **{key: data[key] + other[key] for key in _INCOME},
                    "filing_mode": "Joint", "family_unit_modality": "SpousesModality"}
        if joint:
            data = combined
        else:
            individual = evaluate_irpf_2025(data, backend="python")
            partner = evaluate_irpf_2025({**other, "filing_mode": "Individual"}, backend="python")
            together = evaluate_irpf_2025(combined, backend="python")
            alternative = max(0, individual["0585"] + partner["0585"] - together["0585"])
            reasons.append("La comparación conjunta es informativa y no modifica la devolución.")
        warnings.append("Conjunta simplificada con ingresos agregados y mínimo del primer declarante. "
                        "Revisar la opción fuera de plazo (art. 83.2 LIRPF).")
    elif joint:
        data["filing_mode"] = "Joint"
        if data.get("family_unit_modality", "NotInFamilyUnit") == "NotInFamilyUnit":
            data["family_unit_modality"] = "SpousesModality"
    result = evaluate_irpf_2025({**data, "withholdings_cents": withheld}, backend="python")
    if _needs_settlement(data):
        return _settle_2025(data, result, withheld, reasons), None
    return int(result["0610"]), alternative


def audit_historical_returns(returns: Iterable[HistoricalReturnInput], *, as_of_date: date) -> RectificationReport:
    """Revisión a fecha fija. Un ejercicio prescrito no necesita cadena de IRPF."""
    entries = coverage.load()
    lgt_modules = {"Lgt_prescription_periods", "Lgt_prescription_computation"}
    findings: list[YearAuditFinding] = []
    warnings: list[str] = []
    for item in returns:
        year = item.exercise
        filing = item.filing_deadline or date(year + 1, 6, 30)
        if year == 2023 and item.filing_deadline is None:
            warnings.append("2023 · Se usa el 30/06 por defecto. El plazo ordinario real terminó el "
                            "01/07/2024. Indíquelo en filing_deadline para aplicar esa fecha.")
        # La entrada solo describe un calendario. No atribuir el plazo del art. 66.c
        # a una deuda del art. 66.a si los scopes dejan de dar el mismo vencimiento.
        expiry = _deadline(filing, item.interruption_dates, as_of_date, assessment=False)
        if expiry != _deadline(filing, item.interruption_dates, as_of_date, assessment=True):
            raise ValueError("los derechos a liquidar y a solicitar la devolución exigen calendarios separados")
        if item.interruption_dates:
            lgt_modules.add("Lgt_prescription_interruption")
            warnings.append(f"{year} · Confirmar que cada acto interrumpe el derecho concreto revisado (art. 68 LGT).")
        if as_of_date > expiry:
            findings.append(YearAuditFinding(
                exercise=year, prescribed=True, prescription_deadline=expiry, days_remaining=0,
                declared_quota_cents=item.declared_quota_cents, recomputed_quota_cents=None, delta_cents=None,
                action="prescrito", recoverable_amount_cents=0, surcharge_cents=0, late_interest_cents=0,
                alternative_joint_savings_cents=None, provenance_state="no_evaluado",
                reasons=("Plazo agotado (arts. 66–68 LGT). No se ha recalculado el IRPF.",),
            ))
            continue
        reasons: list[str] = []
        notes: list[str] = []
        region = _region(item.residence)
        data = _facts(item.case, year, region, notes)
        settlement = _needs_settlement(data)
        if settlement and (year != 2025 or region not in _SETTLEMENTS):
            raise ValueError("discapacidad y deducciones disponibles en Galicia y Madrid 2025")
        state = _provenance(year, region, entries, reasons, settlement)
        quota, alternative = _annual_quota(item, data, reasons, notes)
        delta = quota - item.declared_quota_cents
        surcharge = interest = 0
        if delta < 0:
            action = "rectificacion_art_120_3"
            reasons.append("Cuota inferior a la declarada. Revisar la rectificación del art. 120.3 LGT.")
        elif delta > 0:
            action = "complementaria_art_27"
            lgt_modules.add(SURCHARGE)
            surcharge, interest = _accessories(filing, as_of_date, delta, item.default_interest_rate)
            if interest:
                lgt_modules.add(INTEREST)
            reasons.append("Cuota superior a la declarada. Regularización voluntaria (arts. 26 y 27 LGT).")
            if as_of_date > filing:
                notes.append("Se supone pago al presentar, sin requerimiento, dispensa ni reducción de recargo. "
                             f"Tipo de demora uniforme supuesto de {item.default_interest_rate}.")
        else:
            action = "sin_diferencia"
            reasons.append("La cuota coincide con la declarada.")
        if year >= 2024 and delta:
            notes.append("La acción identifica el signo de la corrección. La vía ordinaria es la "
                         "autoliquidación rectificativa del Modelo 100.")
        warnings.extend(f"{year} · {note}" for note in notes)
        findings.append(YearAuditFinding(
            exercise=year, prescribed=False, prescription_deadline=expiry, days_remaining=(expiry - as_of_date).days,
            declared_quota_cents=item.declared_quota_cents, recomputed_quota_cents=quota, delta_cents=delta,
            action=action, recoverable_amount_cents=max(0, -delta), surcharge_cents=surcharge,
            late_interest_cents=interest, alternative_joint_savings_cents=alternative,
            reasons=tuple(reasons), provenance_state=state,
        ))
    if findings:
        states = {coverage.state_of(vc.relative_module_path(m), entries) or "sin cobertura" for m in lgt_modules}
        warnings.append(f"El estado de cada ejercicio se refiere al IRPF. Módulos LGT · {', '.join(sorted(states))}.")
    return RectificationReport(
        as_of_date, tuple(findings), sum(f.recoverable_amount_cents for f in findings),
        sum(f.delta_cents + f.surcharge_cents + f.late_interest_cents for f in findings
            if f.delta_cents is not None and f.delta_cents > 0),
        tuple(f.exercise for f in findings if not f.prescribed and f.days_remaining < 180),
        tuple(dict.fromkeys(warnings)),
    )


def audit_from_dossier(
    exercise: int, residence: str, declared_quota_cents: int, dossier: VerifiedFiscalDossier, *,
    as_of_date: date, birth_date: date | None = None, filing_deadline: date | None = None,
    interruption_dates: tuple[date, ...] = (), withholdings_cents: int | None = None,
    filing_mode_declared: str = "individual", pending_movable_capital_losses_cents: int = 0,
    pending_savings_capital_losses_cents: int = 0,
) -> RectificationReport:
    """Trabajo y ahorro verificados. Los registros sin fecha deben pertenecer al ejercicio indicado."""
    if not isinstance(dossier, VerifiedFiscalDossier):
        raise TypeError("se requiere un VerifiedFiscalDossier")
    facts = to_irpf_inputs(dossier, exercise)
    lots = [lot for lot in facts.lots if not lot.is_exempt_transfer]
    if facts.rental_gross_cents or facts.rental_expenses_cents:
        raise ValueError("alquileres fuera de la ruta histórica de trabajo y ahorro")
    if not (facts.employment_gross_cents or facts.movable_capital_income_cents or lots or facts.custody_expenses_cents):
        raise ValueError("el dosier no contiene rentas verificadas para el ejercicio")
    data = dict(
        gross_employment_cents=facts.employment_gross_cents,
        social_security_cents=facts.employment_social_security_cents,
        savings_income_cents=facts.movable_capital_income_cents,
        custody_expenses_cents=facts.custody_expenses_cents,
        pending_movable_capital_losses_cents=pending_movable_capital_losses_cents,
        pending_savings_capital_losses_cents=pending_savings_capital_losses_cents,
        released_loss_cents=sum(lot.released_loss_cents for lot in lots),
        transfers=tuple(LossHarvestingFacts(
            lot.gain_cents, date.fromisoformat(lot.disposal_date), "ListedSecurity",
            homogeneous_acquisition_date=date.fromisoformat(lot.repurchase_date) if lot.repurchase_date else None,
        ) for lot in lots),
    )
    if birth_date is not None:
        data["birth_date"] = birth_date
    if withholdings_cents is None:
        withholdings_cents = facts.savings_withholding_cents + facts.employment_withholding_cents
    item = HistoricalReturnInput(exercise, residence, declared_quota_cents, data, filing_deadline,
                                 interruption_dates, withholdings_cents, filing_mode_declared)
    report = audit_historical_returns([item], as_of_date=as_of_date)
    notes = [issue.code for issue in facts.issues]
    notes.extend(p.code for p in facts.pending_confirmations if p.code != "not_routed_to_engine")
    if dossier.held_records or dossier.rejected_records:
        notes.append("Se excluyen registros retenidos o rechazados por la verificación.")
    if facts.foreign_withholding_cents:
        notes.append("Retenciones extranjeras pendientes de revisar por doble imposición.")
    if any(record.holders_count > 1 for record in dossier.records):
        notes.append("Cotitularidad. Se respeta el reparto ya verificado sin volver a prorratear.")
    return replace(report, warnings=report.warnings + tuple(notes))
