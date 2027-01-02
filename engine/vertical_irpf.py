"""Cadena real de IRPF estatal y autonómico: de las rentas del caso a la cuota líquida.

Todo importe de este módulo lo produce un *scope* de Catala ya auditado (`docs/COVERAGE.md`):
rentas del trabajo (arts. 17-20), capital mobiliario (arts. 25-26), ganancia patrimonial con el
mínimo del art. 37.1.b) (arts. 33-37), integración y compensación (arts. 44-49), base liquidable
(arts. 50-55), mínimo personal (arts. 56-61), cuota íntegra estatal (arts. 62-66), cuota líquida
estatal (arts. 67-70), cierre autonómico seleccionado desde `irpf_ccaa` (arts. 73-77) y el integrador del
Modelo 100 (art. 96).

Aquí **no hay ninguna regla de impuesto**: ni un tipo, ni un tramo, ni un mínimo, ni un redondeo. El
módulo solo pone en orden los *scope* que ya existen, les pasa hechos y lee salidas. Las cuatro
comprobaciones que se publican (`invariants`) no son reglas nuevas: son identidades que los propios
*scope* declaran y que se contrastan para que una cadena mal cableada no pase por buena.

Límites que el módulo no resuelve y publica como tales:

- El reparto de la renta por períodos del art. 14.2.d) (precio aplazado) no está en la salida de
  `TemporalImputation`: el *scope* publica la condición y la fecha de imputación, no el importe de
  cada período. Solo se acepta el calendario proporcional declarado y conciliado con la ganancia.
- El tipo marginal de la sociedad y la cuota del IS no se calculan aquí: van por `vertical_ports`.
"""

from __future__ import annotations

import ctypes
from dataclasses import dataclass, field, replace
from datetime import date

import vertical_catala as vc
import vertical_states as states
import irpf_ccaa
from vertical_facts import Case

LIRPF = "lirpf_2026"
CCAA = "ccaa_2026"


class FactsIncomplete(RuntimeError):
    """Faltan hechos sin los cuales la cadena no se puede ejecutar sin inventar una cifra.

    No es un error de programación: el informe lo convierte en términos `unavailable` con el
    motivo, en vez de publicar un cero que nadie ha acreditado.
    """


def _zero() -> object:
    return vc.money(0)


def _cents(value: object) -> int:
    """Lee una salida monetaria en ambos runtimes (Money en Python, Value en C)."""
    return int(getattr(value, "value", value))


def _enum(module_name: str, cls_name: str, label: str, package: str = LIRPF) -> object:
    generated = vc.module(module_name, package)
    return vc.enum(getattr(generated, cls_name), label)


def _structure(module_name: str, cls_name: str, **fields: object) -> object:
    """Construye una estructura Catala; el puente C usa el mismo layout puntero del header generado."""
    generated = vc.module(module_name, LIRPF)
    struct_type = getattr(generated, cls_name)
    if not hasattr(vc, "scope_spec"):
        return struct_type(**fields)
    c_struct = type(f"{module_name}_{cls_name}_C", (ctypes.Structure,), {
        "_fields_": [(name, ctypes.c_void_p) for name in fields]
    })
    keepalive = tuple(fields.values())
    value = c_struct(*(getattr(item, "pointer", 0) for item in keepalive))
    return vc.Value(ctypes.addressof(value), (value, *keepalive))


@dataclass(frozen=True)
class Assessment:
    """Lo que la cadena determina para el socio en un ejercicio, con su evidencia."""

    actor: str
    exercise: int
    values: dict[str, vc.ScopeRun] = field(default_factory=dict)
    terms: tuple[states.Term, ...] = ()
    flows: tuple[states.Flow, ...] = ()
    notes: tuple[str, ...] = ()
    invariants: tuple[str, ...] = ()

    def value(self, name: str) -> int | None:
        run = self.values.get(name)
        return None if run is None else run.value


@dataclass(frozen=True)
class FilingOptionsComparison:
    """Comparación de la cuota líquida agregada de ambas modalidades."""

    individual_total_cents: int
    joint_total_cents: int
    recommended_modality: str
    savings_cents: int
    individual_assessments: tuple[Assessment, ...]
    joint_assessment: Assessment


def _joint_case(primary_case: Case, spouse_case: Case | None) -> Case:
    """Une las rentas de la unidad familiar; conserva una sola persona y su mínimo del art. 57."""
    modality = "SpousesModality" if spouse_case is not None else "ParentAndChildrenModality"
    if spouse_case is not None:
        if spouse_case.exercise != primary_case.exercise:
            raise ValueError("la unidad familiar debe comparar el mismo ejercicio")
        if spouse_case.person.residence.strip().upper() != primary_case.person.residence.strip().upper():
            raise ValueError("la declaración conjunta requiere la misma residencia autonómica")

    updates: dict[str, object] = {
        "filing_mode": "Joint",
        "family_unit_modality": modality,
        "lives_with_parent_of_a_member_child": False,
    }
    if spouse_case is not None:
        additive_fields = (
            "movable_capital_income_cents", "pending_general_capital_losses_cents",
            "pending_movable_capital_losses_cents", "pending_savings_capital_losses_cents",
            "rental_gross_cents", "rental_vat_cents", "rental_financing_and_repair_cents",
            "rental_taxes_and_charges_cents", "rental_doubtful_balances_cents",
            "rental_third_party_services_cents", "rental_other_expenses_cents",
            "rental_amortization_cents", "rental_acquisition_cost_cents",
            "rental_cadastral_value_excluding_land_cents", "imputed_estate_cadastral_value_cents",
            "imputed_estate_days", "prevision_social_reduction_cents",
            "primary_residence_transitional_amount_cents", "donations_base_cents",
            "donations_to_foundations_cents", "political_party_contributions_cents",
            "primary_residence_exemption_cents", "primary_residence_reinvestment_exemption_cents",
            "startup_reinvestment_exemption_cents", "over65_annuity_reinvestment_exemption_cents",
            "capital_gain_abatement_cents",
        )
        for name in additive_fields:
            left, right = getattr(primary_case, name), getattr(spouse_case, name)
            updates[name] = (left or 0) + (right or 0)
        left_business, right_business = primary_case.business_income_cents, spouse_case.business_income_cents
        if left_business is not None or right_business is not None:
            updates["business_income_cents"] = (left_business or 0) + (right_business or 0)

        left_comp, right_comp = primary_case.compensation, spouse_case.compensation
        if left_comp is None:
            updates["compensation"] = right_comp
        elif right_comp is not None:
            if left_comp.contract_kind != right_comp.contract_kind:
                raise ValueError("no se pueden agregar compensaciones de canales distintos en esta ruta")
            updates["compensation"] = replace(
                left_comp,
                gross_cents=(left_comp.gross_cents or 0) + (right_comp.gross_cents or 0),
                withholding_cents=left_comp.withholding_cents + right_comp.withholding_cents,
                social_security_cents=left_comp.social_security_cents + right_comp.social_security_cents,
                invoice_recoverable_iva_cents=(
                    left_comp.invoice_recoverable_iva_cents + right_comp.invoice_recoverable_iva_cents
                ),
            )
        updates["notes"] = tuple(primary_case.notes) + tuple(spouse_case.notes)
    return replace(primary_case, **updates)


def compare_filing_options(
    primary_case: Case, spouse_case: Case | None = None, *, backend: object = vc
) -> FilingOptionsComparison:
    """Compara la suma individual con una conjunta calculada por la cadena Catala.

    `backend` puede ser `vertical_catala`, `bridge` o la cadena "c". El mínimo personal y
    familiar conjunto se calcula una sola vez, al evaluar el caso agregado con el primer declarante.
    """
    if backend is vc or backend == "python":
        individual = (
            assess(replace(primary_case, filing_mode="Individual", family_unit_modality="NotInFamilyUnit")),
        )
        if spouse_case is not None:
            individual += (
                assess(replace(spouse_case, filing_mode="Individual", family_unit_modality="NotInFamilyUnit")),
            )
        joint = assess(_joint_case(primary_case, spouse_case))
    else:
        import bridge
        chosen = bridge if backend == "c" else backend
        if chosen is not bridge:
            raise ValueError("backend debe ser vertical_catala, bridge o 'c'")
        with bridge.as_backend():
            individual = (
                assess(replace(primary_case, filing_mode="Individual", family_unit_modality="NotInFamilyUnit")),
            )
            if spouse_case is not None:
                individual += (
                    assess(replace(spouse_case, filing_mode="Individual", family_unit_modality="NotInFamilyUnit")),
                )
            joint = assess(_joint_case(primary_case, spouse_case))
    individual_total = sum(a.value("modelo100_total_net_tax_liability") or 0 for a in individual)
    joint_total = joint.value("modelo100_total_net_tax_liability") or 0
    if joint_total < individual_total:
        recommended, savings = "joint", individual_total - joint_total
    else:
        recommended, savings = "individual", joint_total - individual_total
    return FilingOptionsComparison(individual_total, joint_total, recommended, savings, individual, joint)


# --------------------------------------------------------------------------- #
# Imputación temporal (arts. 6, 7, 14 y 14.2.d)
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Imputation:
    """Lo que `Exemptions_and_accrual.TemporalImputation` decide sobre un hecho con fecha."""

    run: vc.ScopeRun
    imputed_tax_year: int
    within_tax_period: bool
    deferral_exceeds_one_year: bool
    detail: str


def _imputation_run(output: str, value: int | None) -> vc.ScopeRun:
    """Salida no monetaria de `TemporalImputation` con el estado de cobertura del módulo."""
    return vc.ScopeRun(
        module="Exemptions_and_accrual",
        scope="TemporalImputation",
        output=output,
        value=value,
        is_money=False,
        coverage_state=vc.coverage.state_of(vc.relative_module_path("Exemptions_and_accrual")) or "",
    )


def impute_income(case: Case, due_date: date) -> Imputation:
    """Imputación temporal de una renta del trabajo: manda la exigibilidad, no el cobro."""
    accrual = case.accrual_date
    result = vc.run(
        "Exemptions_and_accrual",
        "TemporalImputation",
        LIRPF,
        tax_year=vc.integer(case.exercise),
        deceased_on=vc.option(None),
        employment_or_capital_income_due_date=vc.date(due_date.year, due_date.month, due_date.day),
        is_capital_gain_or_loss=vc.boolean(False),
        capital_gain_alteration_date=vc.date(due_date.year, due_date.month, due_date.day),
        judicial_resolution_pending=vc.boolean(False),
        judicial_resolution_final_date=vc.date(accrual.year, accrual.month, accrual.day),
        public_aid_capital_gain=vc.boolean(False),
        public_aid_collection_date=vc.date(accrual.year, accrual.month, accrual.day),
        received_in_later_tax_period=vc.boolean(False),
        loses_contributor_status=vc.boolean(False),
        delivery_date=vc.date(due_date.year, due_date.month, due_date.day),
        last_installment_due_date=vc.date(due_date.year, due_date.month, due_date.day),
    )
    imputed = int(result.imputed_tax_year)
    return Imputation(
        run=_imputation_run("imputed_tax_year", imputed),
        imputed_tax_year=imputed,
        within_tax_period=bool(result.imputation_within_tax_period.value),
        deferral_exceeds_one_year=bool(result.installment_price_deferral_exceeds_one_year.value),
        detail=f"art. 14.1 y 14.2: exigibilidad {due_date.isoformat()} → ejercicio {imputed}",
    )


def installment_condition(case: Case) -> Imputation | None:
    """Condición del art. 14.2.d) sobre el precio aplazado, sin prorratear importes."""
    plan = case.collections
    if plan is None or plan.delivery_date is None or plan.last_installment_due_date is None:
        return None
    settlement = plan.last_installment_due_date
    accrual = case.accrual_date
    result = vc.run(
        "Exemptions_and_accrual",
        "TemporalImputation",
        LIRPF,
        tax_year=vc.integer(case.exercise),
        deceased_on=vc.option(None),
        employment_or_capital_income_due_date=vc.date(settlement.year, settlement.month, settlement.day),
        is_capital_gain_or_loss=vc.boolean(True),
        capital_gain_alteration_date=vc.date(
            case.transmission.transmission_date.year if case.transmission and case.transmission.transmission_date else accrual.year,
            case.transmission.transmission_date.month if case.transmission and case.transmission.transmission_date else accrual.month,
            case.transmission.transmission_date.day if case.transmission and case.transmission.transmission_date else accrual.day,
        ),
        judicial_resolution_pending=vc.boolean(False),
        judicial_resolution_final_date=vc.date(accrual.year, accrual.month, accrual.day),
        public_aid_capital_gain=vc.boolean(False),
        public_aid_collection_date=vc.date(accrual.year, accrual.month, accrual.day),
        received_in_later_tax_period=vc.boolean(False),
        loses_contributor_status=vc.boolean(False),
        delivery_date=vc.date(plan.delivery_date.year, plan.delivery_date.month, plan.delivery_date.day),
        last_installment_due_date=vc.date(settlement.year, settlement.month, settlement.day),
    )
    return Imputation(
        run=_imputation_run("installment_price_deferral_exceeds_one_year", None),
        imputed_tax_year=int(result.imputed_tax_year),
        within_tax_period=bool(result.imputation_within_tax_period.value),
        deferral_exceeds_one_year=bool(result.installment_price_deferral_exceeds_one_year.value),
        detail=(
            "art. 14.2.d): entrega "
            f"{plan.delivery_date.isoformat()} y último plazo {settlement.isoformat()}"
        ),
    )


def _scheduled_gain(case: Case, gain: int) -> tuple[int, states.Evidence]:
    """Comprobar el reparto aportado, sin generar vencimientos ni redondear cuotas."""
    plan, sale = case.collections, case.transmission
    condition = installment_condition(case)
    if (condition is None or not condition.deferral_exceeds_one_year or plan is None
            or sale is None or sale.transmission_date is None or not sale.price_cents
            or plan.delivery_date != sale.transmission_date):
        raise FactsIncomplete("G-04: entrega, precio o plazo incompatible con el art. 14.2.d)")
    receipts: dict[int, int] = {}
    for day, cents in plan.instalments:
        if day < plan.delivery_date or type(cents) is not int or cents <= 0:
            raise FactsIncomplete("G-04: cobro fuera del calendario de la venta")
        receipts[day.year] = receipts.get(day.year, 0) + cents
    schedule = case.deferred_gain_schedule_cents
    if not schedule or any(type(y) is not int or type(c) is not int for y, c in schedule):
        raise FactsIncomplete("G-04: faltan importes en céntimos del calendario")
    amounts = dict(schedule)
    # Se admite el residuo de céntimos del reparto, nunca un céntimo completo de desviación.
    price = plan.total_cents
    if (price != sale.price_cents or len(amounts) != len(schedule) or amounts.keys() != receipts.keys()
            or sum(amounts.values()) != gain
            or any(abs(amounts[y] * price - gain * cash) >= price
                   for y, cash in receipts.items())):
        raise FactsIncomplete("G-04: reparto incompatible con los cobros o con la ganancia de Catala")
    if case.exercise not in amounts and case.exercise != condition.imputed_tax_year:
        raise FactsIncomplete("G-04: ejercicio fuera del calendario")
    return amounts.get(case.exercise, 0), condition.run.evidence(condition.detail)


# --------------------------------------------------------------------------- #
# Retención de la actividad profesional (W1-18 → W4-PF-03)
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class ProfessionalWithholding:
    """Retención del art. 95.1 RIRPF, calculada por dos *scope* auditados.

    `Withholdings.FixedWithholdings` (W1-18) entrega el tipo del artículo y
    `Pf_professional_activity_withholding` (W4-PF-03) resuelve el tramo de inicio y aplica el tipo
    una sola vez sobre los ingresos íntegros. Este módulo no escribe ningún porcentaje.
    """

    rate_run: vc.ScopeRun
    amount_run: vc.ScopeRun
    amount_cents: int
    detail: str


def professional_withholding(case: Case) -> ProfessionalWithholding:
    """Retención de la renta de actividad profesional del caso, con la cadena auditada."""
    compensation = case.compensation
    if compensation is None or compensation.gross_cents is None:
        raise FactsIncomplete("la retención de la actividad profesional exige los ingresos íntegros")
    facts = compensation.professional_withholding
    if facts is None:
        raise FactsIncomplete(
            "el tipo del art. 95.1 RIRPF exige los hechos que el contribuyente comunica al pagador "
            "(tramo de inicio, comunicación y supuesto del párrafo cuarto); no se supone el 15 %"
        )
    fixed = vc.run(
        "Withholdings",
        "FixedWithholdings",
        LIRPF,
        income_class=_enum("Withholdings", "WithholdingIncomeClass", "ProfessionalActivity"),
        payer_net_turnover=vc.money(case.company.prior_year_net_turnover_cents or 0),
        prior_year_arts_works_gross_income=_zero(),
        prior_year_economic_and_employment_gross_income=_zero(),
        seven_percent_intellectual_property_rate_applies=vc.boolean(False),
        professional_seven_percent_rate_applies=vc.boolean(facts.four_supports_seven_percent),
        pork_or_poultry_fattening_livestock=vc.boolean(False),
        capital_gain_not_computed_under_art_94_1_a=vc.boolean(False),
        income_obtained_in_ceuta_or_melilla_with_deduction=vc.boolean(facts.ceuta_or_melilla_deduction),
        payment_on_account_art_92_8=vc.boolean(False),
    )
    rate = vc.reading_decimal("Withholdings", "FixedWithholdings", fixed, "withholding_rate")
    applied = vc.run(
        "Pf_professional_activity_withholding",
        "PfProfessionalActivityWithholding",
        LIRPF,
        gross_income_paid=vc.money(compensation.gross_cents),
        withholding_rate=vc.decimal(rate.rate_text),
        tax_periods_since_activity_start=vc.integer(facts.start_up_tax_period_index),
        professional_activity_exercised_in_year_before_start=vc.boolean(
            facts.activity_exercised_in_year_before_start
        ),
        start_up_conditions_communicated_to_payer=vc.boolean(facts.start_up_conditions_communicated_to_payer),
        income_obtained_in_ceuta_or_melilla_with_deduction=vc.boolean(facts.ceuta_or_melilla_deduction),
    )
    amount = vc.reading(
        "Pf_professional_activity_withholding",
        "PfProfessionalActivityWithholding",
        applied,
        "withholding_amount",
    )
    return ProfessionalWithholding(
        rate_run=rate,
        amount_run=amount,
        amount_cents=int(amount.value or 0),
        detail=(
            "art. 95.1 RIRPF: tipo aplicado "
            f"{float(applied.applicable_withholding_rate):.4f} sobre los ingresos íntegros, con el "
            "tramo de inicio resuelto por W4-PF-03 y el tipo entregado por W1-18"
        ),
    )


# --------------------------------------------------------------------------- #
# Cadena completa
# --------------------------------------------------------------------------- #


def assess(case: Case) -> Assessment:
    """Ejecuta la cadena estatal y el cierre territorial del ejercicio de `case`."""
    # El optimizador enlaza su adaptador de Catala en el espacio de nombres de assess.
    return assess_with_savings(case, vc)


def assess_with_savings(
    case: Case, vc, *, savings_withholding_cents: int = 0, custody_expenses_cents: int = 0, dividend_cents: int = 0,
) -> Assessment:
    """Misma cadena con dividendos, gastos de custodia y retenciones adicionales documentados."""
    person = case.person
    if person.birth_date is None:
        raise ValueError("la cadena del IRPF necesita la fecha de nacimiento (art. 57 LIRPF)")

    # La ruta exige residencia territorial y solo calcula la transmisión de participaciones no
    # cotizadas. Para territorios fuera del registro, sociedades cotizadas o participaciones
    # incoherentes no se aproxima ni se publica una cuota autonómica.
    if not person.residence.strip():
        raise FactsIncomplete(
            "art. 4.2 LIRPF: sin residencia no hay normativa autonómica aplicable; no se emite cuota"
        )
    out_of_scope = case.route_scope_gaps()
    if out_of_scope:
        raise FactsIncomplete(
            "supuesto fuera del perímetro de la cadena ejecutable (no se emite cuota): "
            + "; ".join(f"{gap.field}: {gap.why}" for gap in out_of_scope)
        )

    notes: list[str] = []
    values: dict[str, vc.ScopeRun] = {}

    # ------------------------------------------------------------------ #
    # 1. Rentas del trabajo (arts. 17-20) e imputación temporal
    # ------------------------------------------------------------------ #
    employment_cents = 0
    business_net_cents = 0
    withholding_cents: int | None = 0
    professional: ProfessionalWithholding | None = None
    social_security_flow_cents = 0
    company_ss_cents = 0
    imputation: Imputation | None = None
    if case.compensation is not None and case.professional_activity_applicable:
        # Canal factura: la renta es de actividad económica (arts. 27-32 LIRPF). Su neto lo declara
        # el hecho y la ruta no reimplementa la cadena de gastos ni las reducciones; sin el hecho,
        # cero no es un valor por defecto y la cuota se publica `unavailable`.
        if case.business_income_cents is None:
            raise FactsIncomplete(
                "el canal factura es renta de actividad económica y no consta su renta neta "
                "(arts. 27-32 LIRPF): no se asume cero ni se reutiliza el bruto como renta del trabajo"
            )
        accrual = case.compensation.accrual_date
        if accrual is None or accrual.year != case.exercise:
            raise FactsIncomplete(
                "la renta de actividad se imputa al ejercicio de su devengo y los hechos la sitúan "
                f"fuera de {case.exercise}: ese ejercicio no forma parte de los hechos aportados"
            )
        business_net_cents = case.business_income_cents
        professional = professional_withholding(case)
        withholding_cents = professional.amount_cents
        social_security_flow_cents = case.compensation.social_security_cents
        notes.append(
            "renta de actividad profesional declarada como neta (arts. 27-32 LIRPF); la retención "
            f"del art. 95.1 la calcula la cadena: {professional.detail}"
        )
    elif case.compensation is not None:
        imputation = impute_income(case, case.compensation.exigibility_date)
        if imputation.imputed_tax_year == case.exercise:
            employment_cents = case.compensation.gross_cents or 0
            withholding_cents = case.compensation.withholding_cents
            company_ss_cents = case.compensation.social_security_cents
            notes.append(
                f"retribución del trabajo imputada a {case.exercise} por exigibilidad "
                f"({case.compensation.exigibility_date.isoformat()})"
            )
        else:
            notes.append(
                "retribución del trabajo NO imputada a "
                f"{case.exercise}: el art. 14 la sitúa en {imputation.imputed_tax_year} "
                f"(exigibilidad {case.compensation.exigibility_date.isoformat()}); ese ejercicio "
                "no forma parte de los hechos aportados"
            )

    in_kind_cents = 0
    if employment_cents and (case.flexible_health_insurance_paid_cents or case.flexible_transport_paid_cents):
        for kind, paid, insured, disabled in (
            ("HealthInsurance", case.flexible_health_insurance_paid_cents,
             case.flexible_health_insured_persons, case.flexible_health_insured_disabled_persons),
            ("PublicTransportCard", case.flexible_transport_paid_cents, 0, 0),
        ):
            if not paid:
                continue
            valued = vc.run(
                "Employment_gross", "InKindValuation", LIRPF,
                income_class=_enum("Employment_gross", "InKindEmploymentIncomeClass", kind),
                amount_satisfied_by_payer=vc.money(paid), payer_is_usual_provider=vc.boolean(False),
                public_offer_price=_zero(), catastral_value=_zero(), catastral_value_available=vc.boolean(False),
                catastral_value_revised_last_ten_years=vc.boolean(False), administration_checked_value=_zero(),
                acquisition_value=_zero(), remaining_employment_compensations=vc.money(employment_cents),
                vehicle_acquisition_cost=_zero(), vehicle_owned_by_payer=vc.boolean(False),
                vehicle_market_value_as_new=_zero(), vehicle_valuation_reduction_rate=vc.decimal("0"),
                vehicle_private_use_share=vc.decimal("1"),
                interest_paid=_zero(), legal_interest_amount=_zero(), meal_allowance_days=vc.integer(0),
                insured_persons=vc.integer(insured), insured_disabled_persons=vc.integer(disabled),
                company_is_emerging_startup=vc.boolean(False), offer_extended_to_all_employees=vc.boolean(False),
                owns_over_five_percent_of_company=vc.boolean(False),
                payer_delivers_cash_to_acquire_the_goods=vc.boolean(False), withholding_on_account=_zero(),
                withholding_repercutido_to_recipient=vc.boolean(False),
            )
            exempt = _cents(valued.exempt_amount)
            in_kind_cents += _cents(valued.taxable_in_kind_income)
            employment_cents = max(0, employment_cents - min(paid, exempt))

    gross = vc.run(
        "Employment_gross",
        "GrossEmploymentIncome",
        LIRPF,
        monetary_compensations=vc.money(employment_cents),
        taxable_travel_and_subsistence_allowances=_zero(),
        reclassified_as_business_income=vc.boolean(False),
        in_kind_income=vc.money(in_kind_cents),
    )
    values["gross_employment_income"] = vc.reading(
        "Employment_gross", "GrossEmploymentIncome", gross, "gross_employment_income"
    )

    expenses = vc.run(
        "Employment_net",
        "DeductibleEmploymentExpenses",
        LIRPF,
        gross_employment_income=vc.money(employment_cents),
        irregular_work_reduction=_zero(),
        social_security_contributions=vc.money(company_ss_cents),
        passive_rights_deductions=_zero(),
        orphan_school_contributions=_zero(),
        union_fees=_zero(),
        professional_college_fees=_zero(),
        legal_defence_expenses=_zero(),
        disability_level=_enum("Fiscal_types", "DisabilityLevel", "None"),
        active_worker=vc.boolean(employment_cents > 0),
        requires_assistance_or_reduced_mobility=vc.boolean(False),
        unemployed_registered_at_employment_office=vc.boolean(False),
        relocation_requires_change_of_residence=vc.boolean(False),
        relocation_period_offset=vc.option(None),
    )
    values["deductible_employment_expenses"] = vc.reading(
        "Employment_net", "DeductibleEmploymentExpenses", expenses, "deductible_employment_expenses"
    )

    reduction = vc.run(
        "Employment_net",
        "EmploymentIncomeReduction",
        LIRPF,
        gross_employment_income=vc.money(employment_cents),
        irregular_work_reduction=_zero(),
        expenses_excluding_other_expenses=expenses.expenses_excluding_other_expenses,
        non_employment_income_excluding_exempt=_zero(),
    )
    values["employment_income_reduction"] = vc.reading(
        "Employment_net", "EmploymentIncomeReduction", reduction, "employment_income_reduction"
    )

    net_employment = vc.run(
        "Employment_net",
        "NetEmploymentIncome",
        LIRPF,
        gross_employment_income=vc.money(employment_cents),
        irregular_work_reduction=_zero(),
        deductible_employment_expenses=expenses.deductible_employment_expenses,
        employment_income_reduction=reduction.employment_income_reduction,
    )
    values["net_employment_income"] = vc.reading(
        "Employment_net", "NetEmploymentIncome", net_employment, "net_employment_income"
    )

    # ------------------------------------------------------------------ #
    # 2. Ganancia patrimonial con el mínimo del art. 37.1.b)
    # ------------------------------------------------------------------ #
    gain_cents = 0
    gain_evidence: tuple[states.Evidence, ...] = ()
    if case.scheduled_gain and case.transmission is None:
        raise FactsIncomplete("G-04: reparto sin transmisión")
    if case.transmission is not None:
        t = case.transmission
        result = vc.run(
            "Capital_gains_rules",
            "CapitalGainOrLoss",
            LIRPF,
            asset_kind=_enum("Capital_gains_rules", "CapitalAssetKind", "UnlistedSecurity"),
            is_transmission=vc.boolean(True),
            acquisition_title=_enum("Capital_gains_rules", "TransferTitle", "Onerous"),
            transmission_title=_enum("Capital_gains_rules", "TransferTitle", "Onerous"),
            acquisition_amount=vc.money(t.acquisition_amount_cents or 0),
            isd_acquisition_value=_zero(),
            acquisition_market_value=_zero(),
            investment_and_improvement_costs=vc.money(t.investment_and_improvement_cents),
            acquisition_expenses_and_taxes=vc.money(t.acquisition_expenses_cents),
            amortizations=_zero(),
            transmission_amount=vc.money(t.price_cents or 0),
            isd_transmission_value=_zero(),
            normal_market_value=vc.money(t.price_cents or 0),
            transmission_expenses_and_taxes=vc.money(t.transmission_expenses_cents),
            quotation_value=_zero(),
            net_equity_value=vc.money(t.net_equity_portion_cents or 0),
            three_year_average_results=vc.money(t.three_year_average_portion_cents or 0),
            independent_parties_price_evidence=vc.boolean(t.independent_parties_price_evidence),
        )
        values["capital_gain_or_loss"] = vc.reading(
            "Capital_gains_rules", "CapitalGainOrLoss", result, "capital_gain_or_loss"
        )
        gain_cents = int(result.capital_gain_or_loss)
        notes.append(
            "ganancia patrimonial de la transmisión onerosa de participaciones no cotizadas "
            f"({gain_cents / 100:.2f}) con el mínimo del art. 37.1.b) aplicado por el módulo"
        )
        if case.scheduled_gain:
            gain_cents, condition = _scheduled_gain(case, gain_cents)
            gain_evidence = (
                condition,
                values["capital_gain_or_loss"].evidence("ganancia total de la venta antes del reparto"),
                states.Evidence("hecho", "deferred_gain_schedule_cents",
                                f"art. 14.2.d) · ganancia imputada en {case.exercise}", value_cents=gain_cents),
            )
    for loss_facts in (case.loss_compensation_loss, case.loss_harvesting):
        if loss_facts is None:
            continue
        facts = loss_facts
        washed = vc.run(
            "Capital_gains_rules", "WashSaleLossBlock", LIRPF,
            asset_kind=_enum("Capital_gains_rules", "CapitalAssetKind", facts.asset_kind),
            transfer_date=vc.date(facts.transfer_date.year, facts.transfer_date.month, facts.transfer_date.day),
            reacquisition_date=vc.option(None if facts.reacquisition_date is None else vc.date(
                facts.reacquisition_date.year, facts.reacquisition_date.month, facts.reacquisition_date.day)),
            homogeneous_acquisition_date=vc.option(None if facts.homogeneous_acquisition_date is None else vc.date(
                facts.homogeneous_acquisition_date.year, facts.homogeneous_acquisition_date.month,
                facts.homogeneous_acquisition_date.day)),
            capital_gain_or_loss=vc.money(facts.capital_gain_or_loss_cents),
        )
        gain_cents += _cents(washed.computed_capital_gain_or_loss)
        values["computed_harvested_capital_gain_or_loss"] = vc.reading(
            "Capital_gains_rules", "WashSaleLossBlock", washed, "computed_capital_gain_or_loss"
        )

    # ------------------------------------------------------------------ #
    # 3. Capital mobiliario (arts. 25-26)
    # ------------------------------------------------------------------ #
    movable_gross = vc.run(
        "Movable_capital_income",
        "SavingsMovableCapital",
        LIRPF,
        profit_participation_income=vc.money(dividend_cents),
        share_premium_distribution_amount=_zero(),
        share_acquisition_value=_zero(),
        share_premium_from_unlisted_securities=vc.boolean(False),
        equity_value_of_last_closed_year=_zero(),
        benefits_distributed_from_equity_reserves=_zero(),
        unavailable_reserves_generated_after_acquisition=_zero(),
        interest_income=vc.money(case.movable_capital_income_cents),
        price_deferral_consideration=_zero(),
        deferred_price_in_habitual_economic_activity=vc.boolean(False),
        debt_securities_transfer_value=_zero(),
        debt_securities_acquisition_value=_zero(),
        debt_securities_accessory_expenses=_zero(),
        transmission_by_reason_of_death=vc.boolean(False),
        gratuitous_inter_vivos_transmission=vc.boolean(False),
        capitalization_insurance_and_annuity_income=_zero(),
    )
    values["gross_savings_movable_capital_income"] = vc.reading(
        "Movable_capital_income", "SavingsMovableCapital", movable_gross, "gross_savings_movable_capital_income"
    )
    movable = vc.run(
        "Movable_capital_income",
        "NetMovableCapitalIncome",
        LIRPF,
        gross_movable_capital_income=movable_gross.gross_savings_movable_capital_income,
        gross_general_movable_capital_income=_zero(),
        administration_and_deposit_expenses=vc.money(custody_expenses_cents),
        assistance_technical_and_lease_expenses=_zero(),
        generation_period_exceeds_two_years=vc.boolean(False),
        irregularly_obtained_in_time=vc.boolean(False),
        accrued_in_single_tax_period=vc.boolean(False),
    )
    values["net_movable_capital_income"] = vc.reading(
        "Movable_capital_income", "NetMovableCapitalIncome", movable, "net_movable_capital_income"
    )

    # Capital inmobiliario (arts. 22-24): Catala calcula gastos, amortización y reducción.
    real_estate = vc.run(
        "Real_estate_income", "NetRealEstateIncome", LIRPF,
        amount_paid_for_all_concepts=vc.money(case.rental_gross_cents),
        value_added_tax_or_igic=vc.money(case.rental_vat_cents),
        financing_and_repair_expenses=vc.money(case.rental_financing_and_repair_cents),
        non_state_taxes_and_charges=vc.money(case.rental_taxes_and_charges_cents),
        doubtful_balances=vc.money(case.rental_doubtful_balances_cents),
        doubtful_balances_meet_requirements=vc.boolean(case.rental_doubtful_balances_qualify),
        third_party_personal_services=vc.money(case.rental_third_party_services_cents),
        other_necessary_expenses=vc.money(case.rental_other_expenses_cents),
        claimed_amortization=vc.money(case.rental_amortization_cents),
        asset=_enum("Real_estate_income", "RealEstateIncomeAsset", "Property"),
        acquisition_cost_satisfied=vc.money(case.rental_acquisition_cost_cents),
        cadastral_value_excluding_land=vc.money(case.rental_cadastral_value_excluding_land_cents),
        simplified_amortization_coefficient=vc.decimal("0"), use_right_term_years=vc.integer(1),
        use_right_is_lifelong=vc.boolean(False), dwelling_lease=vc.boolean(case.rental_is_dwelling),
        net_income_self_assessed_before_verification=vc.boolean(case.rental_net_income_self_assessed_before_verification),
        initial_rent=vc.money(case.rental_initial_rent_cents),
        previous_contract_rent=vc.money(case.rental_previous_contract_rent_cents),
        new_contract_by_same_lessor=vc.boolean(case.rental_new_contract_by_same_lessor),
        new_contract_with_a_different_tenant=vc.boolean(case.rental_new_contract_with_different_tenant),
        first_lease_of_the_dwelling=vc.boolean(case.rental_first_lease),
        landlord_is_gran_tenedor=vc.boolean(case.rental_landlord_is_gran_tenedor),
        minimum_term_or_last_extension_completed_with_same_tenant=vc.boolean(case.rental_minimum_term_completed),
        maximum_applicable_price_index_limit=vc.money(case.rental_maximum_price_index_cents),
        dwelling_in_tensioned_residential_market_zone=vc.boolean(case.rental_in_tensioned_market),
        tenant_age=vc.integer(case.rental_tenant_age),
        age_qualifying_tenant_share=vc.decimal(case.rental_age_qualifying_tenant_share),
        qualifying_social_housing_arrangement=vc.boolean(case.rental_social_housing_arrangement),
        dwelling_rehabilitated_in_previous_two_years=vc.boolean(case.rental_rehabilitated_previous_two_years),
        tacit_extension_of_lease=vc.boolean(case.rental_tacit_extension),
        lessee_is_related_party=vc.boolean(case.rental_related_party),
        imputed_income=_zero(),
    )
    net_real_estate = vc.reading("Real_estate_income", "NetRealEstateIncome", real_estate, "net_real_estate_income")
    values["net_real_estate_income"] = net_real_estate

    # Imputación inmobiliaria (art. 85), también resuelta por el scope auditado.
    imputed = vc.run(
        "Imputed_income", "ImputedRealEstateIncome", LIRPF,
        is_urban_estate=vc.boolean(case.imputed_estate_is_urban),
        is_rustic_estate_with_non_essential_constructions=vc.boolean(False),
        affected_to_economic_activity=vc.boolean(False), generates_capital_income=vc.boolean(False),
        is_habitual_dwelling=vc.boolean(case.imputed_estate_is_habitual_dwelling),
        is_non_built_land=vc.boolean(False), under_construction_or_not_susceptible_of_use=vc.boolean(False),
        cadastral_value=vc.option(None if case.imputed_estate_cadastral_value_cents is None else vc.money(case.imputed_estate_cadastral_value_cents)),
        cadastral_value_notified=vc.boolean(case.imputed_estate_cadastral_value_notified),
        value_verified_by_administration=_zero(), acquisition_or_consideration_value=_zero(),
        periods_since_collective_valuation_in_force=vc.option(
            None if case.imputed_estate_periods_since_collective_valuation_in_force is None
            else vc.integer(case.imputed_estate_periods_since_collective_valuation_in_force)),
        imputed_days=vc.integer(case.imputed_estate_days), tax_period_days=vc.integer(366 if case.exercise % 4 == 0 else 365),
        is_shared_use_right=vc.boolean(False), shared_use_right_annual_days=vc.integer(0),
        shared_use_right_acquisition_price=_zero(),
    )
    imputed_real_estate = vc.reading("Imputed_income", "ImputedRealEstateIncome", imputed, "imputed_real_estate_income")
    values["imputed_real_estate_income"] = imputed_real_estate

    reinvestment_exemption_cents = case.primary_residence_reinvestment_exemption_cents
    if case.reinvestment is not None:
        facts = case.reinvestment
        reinvestment = vc.run(
            "Capital_gains_exemptions", "PrimaryResidenceReinvestment", LIRPF,
            transmission_value=vc.money(facts.transmission_value_cents),
            third_party_financing_used=vc.boolean(facts.third_party_financing_used),
            outstanding_loan_principal=vc.money(facts.outstanding_loan_principal_cents),
            capital_gain=vc.money(facts.capital_gain_cents),
            reinvested_amount=vc.money(facts.reinvested_amount_cents),
            new_home_is_primary_residence=vc.boolean(facts.new_home_is_primary_residence),
            reinvestment_within_two_years=vc.boolean(facts.reinvestment_within_two_years),
        )
        reinvestment_exemption_cents = _cents(reinvestment.exempt_capital_gain)

    net_capital_gains = vc.run(
        "Capital_gains_exemptions", "NetCapitalGainsAndLosses", LIRPF,
        computed_capital_gain_or_loss=vc.money(gain_cents), unjustified_capital_gain=_zero(),
        primary_residence_exemption=vc.money(case.primary_residence_exemption_cents),
        primary_residence_reinvestment_exemption=vc.money(reinvestment_exemption_cents),
        startup_reinvestment_exemption=vc.money(case.startup_reinvestment_exemption_cents),
        over65_annuity_reinvestment_exemption=vc.money(case.over65_annuity_reinvestment_exemption_cents),
        abatement_amount=vc.money(case.capital_gain_abatement_cents),
    )
    values["savings_capital_gain_or_loss"] = vc.reading(
        "Capital_gains_exemptions", "NetCapitalGainsAndLosses", net_capital_gains, "savings_capital_gain_or_loss"
    )

    # ------------------------------------------------------------------ #
    # 4. Bases imponibles (arts. 44-49)
    # ------------------------------------------------------------------ #
    pending_general_losses = case.pending_general_capital_losses_cents
    pending_movable_losses = case.pending_movable_capital_losses_cents
    pending_savings_losses = case.pending_savings_capital_losses_cents
    general_base = vc.run(
        "Tax_bases_integration",
        "GeneralTaxBase",
        LIRPF,
        net_employment_income=net_employment.net_employment_income,
        net_real_estate_income=net_real_estate.value,
        net_general_movable_capital_income=_zero(),
        business_net_income_after_reductions=vc.money(business_net_cents),
        imputed_real_estate_income=imputed_real_estate.value,
        cfc_imputed_income=_zero(),
        image_rights_imputed_income=_zero(),
        tax_haven_iic_imputed_income=_zero(),
        corporate_transparency_imputed_income=_zero(),
        excess_related_party_income=_zero(),
        general_capital_gain_or_loss=net_capital_gains.general_capital_gain_or_loss,
        pending_capital_losses_from_prior_years=vc.money(pending_general_losses),
    )
    values["general_tax_base"] = vc.reading(
        "Tax_bases_integration", "GeneralTaxBase", general_base, "general_tax_base"
    )
    savings_base = vc.run(
        "Tax_bases_integration",
        "SavingsTaxBase",
        LIRPF,
        net_movable_capital_income=movable.net_movable_capital_income,
        excess_related_party_income=_zero(),
        savings_capital_gain_or_loss=net_capital_gains.savings_capital_gain_or_loss,
        pending_movable_capital_income_loss_from_prior_years=vc.money(
            pending_movable_losses
        ),
        pending_savings_capital_loss_from_prior_years=vc.money(
            pending_savings_losses
        ),
    )
    values["savings_tax_base"] = vc.reading(
        "Tax_bases_integration", "SavingsTaxBase", savings_base, "savings_tax_base"
    )

    joint = vc.run(
        "Joint_filing", "JointFilingReduction", LIRPF,
        filing_mode=_enum("Fiscal_types", "FilingMode", case.filing_mode),
        family_unit_modality=_enum("Joint_filing", "FamilyUnitModality", case.family_unit_modality),
        general_tax_base=general_base.general_tax_base, savings_tax_base=savings_base.savings_tax_base,
        lives_with_parent_of_a_member_child=vc.boolean(case.lives_with_parent_of_a_member_child),
    )
    values["joint_filing_reduction"] = vc.reading("Joint_filing", "JointFilingReduction", joint, "joint_filing_reduction")

    # ------------------------------------------------------------------ #
    # 5. Base liquidable (arts. 50-55) y mínimos (arts. 56-61)
    # ------------------------------------------------------------------ #
    taxable = vc.run(
        "Tax_base_reductions",
        "TaxableBases",
        LIRPF,
        general_tax_base=general_base.general_tax_base,
        savings_tax_base=savings_base.savings_tax_base,
        filing_mode=_enum("Fiscal_types", "FilingMode", case.filing_mode),
        family_unit_modality=_enum("Joint_filing", "FamilyUnitModality", case.family_unit_modality),
        lives_with_parent_of_a_member_child=vc.boolean(case.lives_with_parent_of_a_member_child),
        prevision_social_reduction=vc.money(case.prevision_social_reduction_cents),
        disability_plan_reduction=_zero(),
        protected_patrimony_reduction=_zero(),
        compensatory_pension_and_alimony_reduction=_zero(),
        professional_athletes_mutuality_reduction=_zero(),
    )
    values["general_taxable_base"] = vc.reading(
        "Tax_base_reductions", "TaxableBases", taxable, "general_taxable_base"
    )
    values["savings_taxable_base"] = vc.reading(
        "Tax_base_reductions", "TaxableBases", taxable, "savings_taxable_base"
    )

    birth = person.birth_date
    taxpayer_minimum = vc.run(
        "Minimo_personal",
        "TaxpayerPersonalAllowance",
        LIRPF,
        taxpayer_birth_date=vc.date(birth.year, birth.month, birth.day),
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
    )
    values["taxpayer_personal_allowance"] = vc.reading(
        "Minimo_personal", "TaxpayerPersonalAllowance", taxpayer_minimum, "taxpayer_personal_allowance"
    )

    # Los mínimos familiares y por discapacidad se calculan con las estructuras del módulo Catala.
    descendants_input = vc.array([
        _structure("Minimo_personal", "Descendant",
            descendant_birth_date=vc.date(d.birth_date.year, d.birth_date.month, d.birth_date.day),
            disability_level=_enum("Fiscal_types", "DisabilityLevel", d.disability_level),
            requires_assistance_or_reduced_mobility=vc.boolean(d.requires_assistance_or_reduced_mobility),
            lives_with_taxpayer=vc.boolean(d.lives_with_taxpayer),
            non_exempt_annual_income=vc.money(d.non_exempt_annual_income_cents),
            files_declaration=vc.boolean(d.files_declaration), declaration_income=vc.money(d.declaration_income_cents),
            adoption_or_foster_care_increase_period=vc.boolean(d.adoption_or_foster_care_increase_period),
            death_date=vc.option(None if d.death_date is None else vc.date(d.death_date.year, d.death_date.month, d.death_date.day)),
            taxpayers_sharing_minimum=vc.integer(d.taxpayers_sharing_minimum),
        ) for d in case.descendants
    ])
    ascendants_input = vc.array([
        _structure("Minimo_personal", "Ascendant",
            ascendant_birth_date=vc.date(a.birth_date.year, a.birth_date.month, a.birth_date.day),
            disability_level=_enum("Fiscal_types", "DisabilityLevel", a.disability_level),
            requires_assistance_or_reduced_mobility=vc.boolean(a.requires_assistance_or_reduced_mobility),
            non_exempt_annual_income=vc.money(a.non_exempt_annual_income_cents),
            files_declaration=vc.boolean(a.files_declaration), declaration_income=vc.money(a.declaration_income_cents),
            cohabitation_period=_structure("Period_en", "Period",
                begin=vc.date((a.cohabitation_period_start or date(case.exercise, 1, 1)).year,
                              (a.cohabitation_period_start or date(case.exercise, 1, 1)).month,
                              (a.cohabitation_period_start or date(case.exercise, 1, 1)).day),
                end=vc.date((a.cohabitation_period_end or case.accrual_date).year,
                            (a.cohabitation_period_end or case.accrual_date).month,
                            (a.cohabitation_period_end or case.accrual_date).day)),
            death_date=vc.option(None if a.death_date is None else vc.date(a.death_date.year, a.death_date.month, a.death_date.day)),
            taxpayers_sharing_minimum=vc.integer(a.taxpayers_sharing_minimum),
        ) for a in case.ascendants
    ])
    allowance_generating_descendants = vc.run(
        "Minimo_personal", "AllowanceGeneratingDescendants", LIRPF,
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
        descendants=descendants_input,
    )
    allowance_generating_ascendants = vc.run(
        "Minimo_personal", "AllowanceGeneratingAscendants", LIRPF,
        period_start=vc.date(case.exercise, 1, 1),
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
        ascendants=ascendants_input,
    )
    descendants = vc.run(
        "Minimo_personal",
        "DescendantsAllowance",
        LIRPF,
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
        descendants=descendants_input,
    )
    ascendants = vc.run(
        "Minimo_personal",
        "AscendantsAllowance",
        LIRPF,
        period_start=vc.date(case.exercise, 1, 1),
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
        ascendants=ascendants_input,
    )
    disability = vc.run(
        "Minimo_personal",
        "DisabilityAllowance",
        LIRPF,
        period_start=vc.date(case.exercise, 1, 1),
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
        contributor_disability_level=_enum("Fiscal_types", "DisabilityLevel", case.disability_level),
        contributor_requires_assistance_or_reduced_mobility=vc.boolean(case.disability_requires_assistance_or_reduced_mobility),
        descendants=descendants_input,
        ascendants=ascendants_input,
    )

    # ------------------------------------------------------------------ #
    # 6. Cuota autonómica: el registro territorial despacha al cierre Catala auditado.
    # ------------------------------------------------------------------ #
    state_minimum_before_adjustment = vc.money(
        int(taxpayer_minimum.taxpayer_personal_allowance)
        + int(descendants.descendants_allowance)
        + int(ascendants.ascendants_allowance)
        + int(disability.disability_allowance)
    )
    regional_minimum_value = irpf_ccaa.personal_minimum(
        person.residence,
        birth,
        case.accrual_date,
        state_minimum_before_adjustment,
        descendants=allowance_generating_descendants.allowance_generating_descendants,
        ascendants=allowance_generating_ascendants.allowance_generating_ascendants,
        state_descendants_disability=disability.descendants_disability_allowance,
        contributor_disability_level=case.disability_level,
        contributor_requires_assistance_or_reduced_mobility=vc.boolean(
            case.disability_requires_assistance_or_reduced_mobility
        ),
        backend=vc,
    )
    region, regional = irpf_ccaa.evaluate(
        person.residence,
        general_taxable_base=taxable.general_taxable_base,
        savings_taxable_base=taxable.savings_taxable_base,
        state_personal_and_family_allowance=state_minimum_before_adjustment,
        regional_personal_and_family_allowance=regional_minimum_value,
        backend=vc,
    )
    has_regional_minimum = irpf_ccaa.has_output(region, "regional_personal_and_family_allowance", vc)
    regional_allowance_value = (
        regional.regional_personal_and_family_allowance if has_regional_minimum else state_minimum_before_adjustment
    )
    notes.append(f"normativa autonómica: {region.name} ({person.residence.strip().upper()})")
    if has_regional_minimum:
        values["regional_personal_and_family_allowance"] = vc.reading(
            region.module, region.scope, regional, "regional_personal_and_family_allowance"
        )
    if irpf_ccaa.has_output(region, "regional_allowance_adjustment", vc):
        regional_adjustment = regional.regional_allowance_adjustment
        values["regional_allowance_adjustment"] = vc.reading(
            region.module, region.scope, regional, "regional_allowance_adjustment"
        )
    else:
        # Extremadura no publica ajuste del art. 56.3 en este cierre: el módulo del estado
        # regional ya aplica el mismo mínimo estatal y el consumidor recibe el cero nativo.
        regional_adjustment = _zero()
    gross_module = "Extremadura_scale" if region.code == "EX" else region.module
    gross_scope = "ExtremaduraGrossTax" if region.code == "EX" else region.scope
    values["regional_general_gross_tax"] = vc.reading(
        gross_module, gross_scope, regional, "regional_general_gross_tax"
    )
    values["regional_savings_gross_tax"] = vc.reading(
        gross_module, gross_scope, regional, "regional_savings_gross_tax"
    )
    values["regional_net_tax_liability"] = vc.reading(
        region.module, region.scope, regional, "regional_net_tax_liability"
    )

    total_minimum = vc.run(
        "Minimo_personal",
        "TotalPersonalAndFamilyAllowance",
        LIRPF,
        taxpayer_personal_allowance=taxpayer_minimum.taxpayer_personal_allowance,
        descendants_allowance=descendants.descendants_allowance,
        ascendants_allowance=ascendants.ascendants_allowance,
        disability_allowance=disability.disability_allowance,
        regional_allowance_adjustment=regional_adjustment,
    )
    values["state_personal_and_family_allowance"] = vc.reading(
        "Minimo_personal",
        "TotalPersonalAndFamilyAllowance",
        total_minimum,
        "state_personal_and_family_allowance",
    )

    # ------------------------------------------------------------------ #
    # 7. Cuota íntegra y líquida estatal (arts. 62-70)
    # ------------------------------------------------------------------ #
    state_gross = vc.run(
        "State_gross_tax",
        "StateGrossTax",
        LIRPF,
        general_taxable_base=taxable.general_taxable_base,
        savings_taxable_base=taxable.savings_taxable_base,
        state_personal_and_family_allowance=total_minimum.state_personal_and_family_allowance,
        food_annuities_to_children=_zero(),
        children_entitled_to_descendants_allowance=vc.boolean(False),
    )
    for name in ("general_base_gross_tax", "savings_base_gross_tax", "state_gross_tax"):
        values[name] = vc.reading("State_gross_tax", "StateGrossTax", state_gross, name)

    donations = vc.run(
        "State_deductions", "DonationsDeduction", LIRPF,
        ley_49_2002_deduction_base=vc.money(case.donations_base_cents),
        ley_49_2002_effective_rate=vc.decimal(case.donations_effective_rate),
        donations_to_foundations_and_public_utility_associations=vc.money(case.donations_to_foundations_cents),
        political_party_dues_and_contributions=vc.money(case.political_party_contributions_cents),
        general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
    )
    transitional_home = vc.run(
        "State_deductions", "PrimaryResidenceTransitionalDeduction", LIRPF,
        housing_acquired_or_construction_amounts_paid_before_2013=vc.boolean(case.transitional_home_eligible),
        rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017=vc.boolean(False),
        disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017=vc.boolean(False),
        deduction_practiced_before_2013=vc.boolean(case.transitional_deduction_practiced_before_2013), article_68_1_2_2012_wording_applied=vc.boolean(False),
        amounts_paid_in_the_period=vc.money(case.primary_residence_transitional_amount_cents),
        transitional_housing_deduction_rate=vc.decimal(case.primary_residence_transitional_rate),
        maximum_annual_deduction_base=vc.money(case.primary_residence_transitional_amount_cents),
        patrimony_at_period_start=vc.option(
            None if case.primary_residence_transitional_patrimony_start_cents is None
            else vc.money(case.primary_residence_transitional_patrimony_start_cents)),
        patrimony_at_period_end=vc.option(
            None if case.primary_residence_transitional_patrimony_end_cents is None
            else vc.money(case.primary_residence_transitional_patrimony_end_cents)),
        interest_and_financing_expenses=vc.option(
            None if case.primary_residence_transitional_interest_and_financing_expenses_cents is None
            else vc.money(case.primary_residence_transitional_interest_and_financing_expenses_cents)),
    )
    if (case.primary_residence_transitional_amount_cents
            and (case.primary_residence_transitional_patrimony_start_cents is None
                 or case.primary_residence_transitional_patrimony_end_cents is None
                 or case.primary_residence_transitional_interest_and_financing_expenses_cents is None)):
        notes.append(
            "DT 18.ª.2 y art. 70.1 LIRPF en su redacción a 31-12-2012 (ADR 085): no constan el "
            "patrimonio inicial y final depurados ni los intereses y gastos de financiación; la base "
            "de la deducción transitoria por vivienda no se limita por la comprobación patrimonial"
        )
    article_68_1_and_68_6 = transitional_home.primary_residence_transitional_deduction
    article_68_2_to_68_5 = donations.donations_deduction
    values["donations_deduction"] = vc.reading("State_deductions", "DonationsDeduction", donations, "donations_deduction")
    values["primary_residence_transitional_deduction"] = vc.reading(
        "State_deductions", "PrimaryResidenceTransitionalDeduction", transitional_home, "primary_residence_transitional_deduction"
    )
    state_net = vc.run(
        "State_deductions",
        "StateNetTaxLiability",
        LIRPF,
        state_gross_tax=state_gross.state_gross_tax,
        article_68_1_and_68_6_deductions=article_68_1_and_68_6,
        article_68_2_to_68_5_deductions=article_68_2_to_68_5,
        energy_efficiency_housing_deduction=_zero(),
        electric_vehicle_and_charging_point_deduction=_zero(),
    )
    for name in ("state_net_tax_liability", "state_net_tax_liability_after_additional_state_deductions"):
        values[name] = vc.reading("State_deductions", "StateNetTaxLiability", state_net, name)

    # ------------------------------------------------------------------ #
    # 8. Integrador del Modelo 100 (art. 96): cierra la cuota diferencial
    # ------------------------------------------------------------------ #
    if withholding_cents is not None:
        withholding_cents += savings_withholding_cents
    declaration = vc.run(
        "Filing_obligation_and_modelo100",
        "Modelo100StateReturn",
        LIRPF,
        net_employment_income=net_employment.net_employment_income,
        net_real_estate_income=net_real_estate.value,
        net_general_movable_capital_income=_zero(),
        business_net_income_after_reductions=vc.money(business_net_cents),
        imputed_real_estate_income=imputed_real_estate.value,
        cfc_imputed_income=_zero(),
        image_rights_imputed_income=_zero(),
        tax_haven_iic_imputed_income=_zero(),
        corporate_transparency_imputed_income=_zero(),
        excess_related_party_income=_zero(),
        general_capital_gain_or_loss=net_capital_gains.general_capital_gain_or_loss,
        pending_capital_losses_from_prior_years=vc.money(pending_general_losses),
        net_movable_capital_income=movable.net_movable_capital_income,
        savings_capital_gain_or_loss=net_capital_gains.savings_capital_gain_or_loss,
        pending_movable_capital_income_loss_from_prior_years=vc.money(
            pending_movable_losses
        ),
        pending_savings_capital_loss_from_prior_years=vc.money(pending_savings_losses),
            filing_mode=_enum("Fiscal_types", "FilingMode", case.filing_mode),
            family_unit_modality=_enum("Joint_filing", "FamilyUnitModality", case.family_unit_modality),
            lives_with_parent_of_a_member_child=vc.boolean(case.lives_with_parent_of_a_member_child),
        prevision_social_reduction=vc.money(case.prevision_social_reduction_cents),
        disability_plan_reduction=_zero(),
        protected_patrimony_reduction=_zero(),
        compensatory_pension_and_alimony_reduction=_zero(),
        professional_athletes_mutuality_reduction=_zero(),
        state_personal_and_family_allowance=total_minimum.state_personal_and_family_allowance,
        food_annuities_to_children=_zero(),
        children_entitled_to_descendants_allowance=vc.boolean(False),
        article_68_1_and_68_6_deductions=article_68_1_and_68_6,
        article_68_2_to_68_5_deductions=article_68_2_to_68_5,
        energy_efficiency_housing_deduction=_zero(),
        electric_vehicle_and_charging_point_deduction=_zero(),
        regional_general_gross_tax=vc.money(_cents(regional.regional_general_gross_tax)),
        regional_savings_gross_tax=vc.money(_cents(regional.regional_savings_gross_tax)),
        regional_net_tax_liability=vc.money(_cents(regional.regional_net_tax_liability)),
        foreign_tax_paid_general=_zero(),
        foreign_tax_paid_savings=_zero(),
        foreign_income_general=_zero(),
        foreign_income_savings=_zero(),
        positive_income_components_general=_zero(),
        positive_income_components_savings=_zero(),
        article_91_and_92_deductions=_zero(),
        withholdings_art_99_11=_zero(),
        prior_regime_payments_on_residence_change=_zero(),
        withholdings_and_payments_on_account=vc.money(withholding_cents or 0),
        maternity_deduction_against_final_tax_due=_zero(),
        large_family_and_disability_deduction_against_final_tax_due=_zero(),
    )
    for name in (
        "state_gross_tax",
        "state_net_tax_liability",
        "total_gross_tax",
        "total_net_tax_liability",
        "payments_on_account",
        "final_tax_due",
        "self_assessment_result",
    ):
        values[f"modelo100_{name}"] = vc.reading(
            "Filing_obligation_and_modelo100", "Modelo100StateReturn", declaration, name
        )

    # ------------------------------------------------------------------ #
    # 9. Identidades que la cadena tiene que cumplir (no son reglas nuevas)
    # ------------------------------------------------------------------ #
    invariants: list[str] = []
    general_gross = int(state_gross.general_base_gross_tax)
    savings_gross = int(state_gross.savings_base_gross_tax)
    state_total = int(state_gross.state_gross_tax)
    if general_gross + savings_gross != state_total:
        raise ValueError(
            "art. 62: la cuota íntegra estatal no es la suma de general y ahorro "
            f"({general_gross} + {savings_gross} != {state_total})"
        )
    invariants.append("art. 62: cuota íntegra estatal = cuota general + cuota del ahorro")

    total_net = int(state_net.state_net_tax_liability) + _cents(regional.regional_net_tax_liability)
    if total_net != int(declaration.total_net_tax_liability):
        raise ValueError(
            "art. 79: la cuota líquida total no coincide con la del integrador "
            f"({total_net} != {int(declaration.total_net_tax_liability)})"
        )
    invariants.append("art. 79: cuota líquida total = estatal + autonómica (Modelo 100)")

    if int(declaration.total_gross_tax) != state_total + _cents(regional.regional_general_gross_tax) + _cents(
        regional.regional_savings_gross_tax
    ):
        raise ValueError("art. 62/73: la cuota íntegra total no coincide con las dos cadenas")
    invariants.append("arts. 62 y 73: cuota íntegra total = estatal + autonómica")

    if withholding_cents is None:
        notes.append(
            "la cuota diferencial no se cierra: falta la retención del art. 95.1 RIRPF y no se "
            "supone un tipo (W4-PF-03)"
        )
    elif int(declaration.final_tax_due) != total_net - withholding_cents:
        raise ValueError(
            "art. 79 y 99: la cuota diferencial no es la cuota líquida menos las retenciones "
            f"({int(declaration.final_tax_due)} != {total_net - withholding_cents})"
        )
    else:
        invariants.append("art. 79 con art. 99: cuota diferencial = cuota líquida − retenciones")

    # ------------------------------------------------------------------ #
    # 10. Términos (solo los dos IRPF: el resto va por `vertical_ports`)
    # ------------------------------------------------------------------ #
    basis = (
        f"base general {int(taxable.general_taxable_base) / 100:.2f} y base del ahorro "
        f"{int(taxable.savings_taxable_base) / 100:.2f}; mínimo estatal "
        f"{int(total_minimum.state_personal_and_family_allowance) / 100:.2f} y autonómico "
        f"{(values['regional_personal_and_family_allowance'].value if has_regional_minimum else values['state_personal_and_family_allowance'].value) / 100:.2f}"
    )
    terms = (
        states.Term(
            tax="irpf_estatal",
            actor=person.id,
            exercise=case.exercise,
            state=states.State.DETERMINED,
            amount_cents=int(state_net.state_net_tax_liability),
            evidence=(
                *gain_evidence,
                values["state_gross_tax"].evidence(f"art. 62-66: cuota íntegra estatal. {basis}"),
                values["state_net_tax_liability"].evidence("art. 67-70: cuota líquida estatal"),
            ),
            label="cuota líquida estatal (arts. 62-70 LIRPF)",
        ),
        states.Term(
            tax="irpf_autonomico",
            actor=person.id,
            exercise=case.exercise,
            state=states.State.DETERMINED,
            amount_cents=_cents(regional.regional_net_tax_liability),
            evidence=(
                *gain_evidence,
                values["regional_general_gross_tax"].evidence(f"arts. 73-77 LIRPF y normativa de {region.name}. {basis}"),
                values["regional_net_tax_liability"].evidence(f"art. 77: cuota líquida autonómica de {region.name}"),
            ),
            label=f"cuota líquida autonómica de {region.name} (arts. 73-77 LIRPF)",
        ),
    )

    flows: list[states.Flow] = []
    if withholding_cents:
        flows.append(
            states.Flow(
                actor=person.id,
                exercise=case.exercise,
                concept="retencion",
                amount_cents=withholding_cents,
                counted_in_burden=False,
                detail=(
                    "art. 99 LIRPF: minora la cuota diferencial; ya está dentro de la cuota líquida"
                    + (f" ({professional.detail})" if professional is not None else "")
                ),
            )
        )
    if social_security_flow_cents:
        # Canal factura: la cotización la paga el propio contribuyente y es un flujo de caja, no
        # una carga añadida. El RETA societario de G-05 va por otro canal. Aquí solo se
        # publica el importe que los hechos acreditan.
        flows.append(
            states.Flow(
                actor=person.id,
                exercise=case.exercise,
                concept="cotizacion_ss",
                amount_cents=social_security_flow_cents,
                counted_in_burden=False,
                detail=(
                    "cotización acreditada por los hechos: es caja del actor y gasto de la actividad; "
                    "el cálculo marginal del administrador no cubre el canal factura (G-05)"
                ),
            )
        )
    if case.compensation is not None and case.compensation.invoice_recoverable_iva_cents:
        flows.append(
            states.Flow(
                actor=case.company.id,
                exercise=case.exercise,
                concept="iva_repercutido_recuperable",
                amount_cents=case.compensation.invoice_recoverable_iva_cents,
                counted_in_burden=False,
                detail="art. 24.2 LIRPF y arts. 92-104 LIVA: IVA deducible, no es coste del actor",
            )
        )

    return Assessment(
        actor=person.id,
        exercise=case.exercise,
        values=values,
        terms=terms,
        flows=tuple(flows),
        notes=tuple(notes),
        invariants=tuple(invariants),
    )
