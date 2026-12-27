"""Cadena vertical del IRPF 2025 sobre los targets Catala de 2025.

Este adaptador solo transforma hechos en valores de los runtimes y conecta scopes. No contiene
tramos, tipos, importes de mínimos ni operaciones de liquidación fiscal. Los importes públicos
están en céntimos enteros.
"""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import Any

import vertical_catala as vc

LIRPF = "lirpf_2025"
CCAA = "ccaa_2025"
_REGIONS = {
    "GA": ("Galicia_scale_2025", "GaliciaGeneralScale2025", "Galicia_minimum_2025", "GaliciaTaxpayerAllowance2025"),
    "MD": ("Madrid_scale_2025", "MadridGeneralScale2025", "Madrid_minimum_2025", "MadridTaxpayerPersonalAllowance2025"),
    "AN": ("Andalucia_scale_2025", "AndaluciaGeneralScale2025", "Andalucia_minimum_2025", "AndaluciaTaxpayerAllowance2025"),
    "CT": ("Catalonia_scale_2025", "CataloniaGeneralScale2025", "Catalonia_minimum_2025", "CataloniaTaxpayerAllowance2025"),
    "VC": ("Valencia_scale_2025", "ValenciaGeneralScale2025", "Valencia_minimum_2025", "ValenciaTaxpayerAllowance2025"),
}


def _money(cents: int) -> Any:
    return vc.money(int(cents))


def _value(value: Any) -> int:
    return int(getattr(value, "value", value))


def _box_cents(value: Any) -> int:
    return int(Decimal(str(value)) * 100)


def _age(birth: date, accrual: date) -> int:
    return accrual.year - birth.year - ((accrual.month, accrual.day) < (birth.month, birth.day))


def _enum(backend: Any, module: str, class_name: str, label: str) -> Any:
    return backend.enum(getattr(backend.module(module, LIRPF), class_name), label)


def _inputs(case_or_input: Any) -> dict[str, Any]:
    """Normalize a Renta WEB Open capture or the concise input mapping used by callers."""
    if not isinstance(case_or_input, dict):
        raise TypeError("IRPF 2025 espera un objeto de captura RWO o un mapping de hechos")
    if "input" in case_or_input:
        case_or_input = case_or_input["input"]
    if "casillas" in case_or_input:
        boxes = case_or_input["casillas"]
        taxpayer = case_or_input.get("declarante", {})
        raw_birth = taxpayer.get("fnac", "01/01/1990")
        day, month, year = (int(part) for part in raw_birth.split("/"))
        birth = date(year, month, day)
        return {
            "region": {
                "GALICIA": "GA", "MADRID": "MD", "ANDALUCÍA": "AN", "ANDALUCIA": "AN",
                "CATALUÑA": "CT", "CATALUNA": "CT", "COMUNITAT VALENCIANA": "VC",
            }.get(taxpayer.get("ccaa", "").upper(), taxpayer.get("ccaa", "")),
            "birth_date": birth,
            "gross_employment_cents": _box_cents(boxes.get("0003", 0)),
            "social_security_cents": _box_cents(boxes.get("0013", 0)),
            "withholdings_cents": _box_cents(boxes.get("0596", 0)),
            "filing_mode": "Joint" if not case_or_input.get("individual", True) else "Individual",
            "family_unit_modality": case_or_input.get("family_unit_modality", "SpousesModality"),
            "lives_with_parent_of_a_member_child": case_or_input.get("lives_with_parent_of_a_member_child", False),
            "savings_income_cents": _box_cents(boxes.get("0027", 0)),
            "pension_reduction_cents": _box_cents(boxes.get("0465", 0)),
        }
    out = dict(case_or_input)
    out.setdefault("region", out.pop("ccaa", "MD"))
    out.setdefault("gross_employment_cents", 0)
    out.setdefault("social_security_cents", 0)
    out.setdefault("savings_income_cents", 0)
    out.setdefault("pension_reduction_cents", 0)
    out.setdefault("withholdings_cents", 0)
    out.setdefault("filing_mode", "Individual")
    out.setdefault("family_unit_modality", "NotInFamilyUnit")
    out.setdefault("lives_with_parent_of_a_member_child", False)
    out.setdefault("birth_date", date(1990, 1, 1))
    out.setdefault("accrual_date", date(2025, 12, 31))
    return out


def evaluate_irpf_2025(case_or_input: Any, *, backend: str = "c") -> dict[str, int | str]:
    """Evaluate IRPF 2025 with Catala, returning Modelo 100 amounts in integer cents.

    `case_or_input` accepts a manifest case/capture or an input mapping with `region` (`GA`/`MD`),
    `gross_employment_cents`, `social_security_cents`, optional `savings_income_cents`,
    `pension_reduction_cents`, `withholdings_cents`, and joint-filing facts.
    """
    if backend not in {"c", "python"}:
        raise ValueError("backend debe ser 'c' o 'python'")
    chosen = vc
    if backend == "c":
        import bridge

        chosen = bridge
    data = _inputs(case_or_input)
    region = str(data["region"]).strip().upper()
    if region not in _REGIONS:
        raise ValueError(f"territorio 2025 no soportado por esta cadena: {region!r}")
    birth = data["birth_date"]
    accrual = data.get("accrual_date", date(2025, 12, 31))
    money = chosen.money
    zero = money(0)

    expenses = chosen.run(
        "Employment_net_2025", "DeductibleEmploymentExpenses2025", LIRPF,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        social_security_contributions=money(data["social_security_cents"]), passive_rights_deductions=zero,
        orphan_school_contributions=zero, union_fees=zero, professional_college_fees=zero,
        legal_defence_expenses=zero, disability_level=_enum(chosen, "Fiscal_types", "DisabilityLevel", "None"),
        active_worker=chosen.boolean(data["gross_employment_cents"] > 0),
        requires_assistance_or_reduced_mobility=chosen.boolean(False),
        unemployed_registered_at_employment_office=chosen.boolean(False),
        relocation_requires_change_of_residence=chosen.boolean(False), relocation_period_offset=chosen.option(None),
    )
    employment_reduction = chosen.run(
        "Employment_net_2025", "EmploymentIncomeReduction2025", LIRPF,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        expenses_excluding_other_expenses=expenses.expenses_excluding_other_expenses,
        non_employment_income_excluding_exempt=money(data["savings_income_cents"]),
    )
    employment = chosen.run(
        "Employment_net_2025", "NetEmploymentIncome2025", LIRPF,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        deductible_employment_expenses=expenses.deductible_employment_expenses,
        employment_income_reduction=employment_reduction.employment_income_reduction,
    )

    savings_gross = chosen.run(
        "Movable_capital_income_2025", "SavingsMovableCapital2025", LIRPF,
        profit_participation_income=zero, share_premium_distribution_amount=zero,
        share_acquisition_value=zero, share_premium_from_unlisted_securities=chosen.boolean(False),
        equity_value_of_last_closed_year=zero, benefits_distributed_from_equity_reserves=zero,
        unavailable_reserves_generated_after_acquisition=zero, interest_income=money(data["savings_income_cents"]),
        price_deferral_consideration=zero, deferred_price_in_habitual_economic_activity=chosen.boolean(False),
        debt_securities_transfer_value=zero, debt_securities_acquisition_value=zero,
        debt_securities_accessory_expenses=zero, transmission_by_reason_of_death=chosen.boolean(False),
        gratuitous_inter_vivos_transmission=chosen.boolean(False), capitalization_insurance_and_annuity_income=zero,
    )
    savings_net = chosen.run(
        "Movable_capital_income_2025", "NetMovableCapitalIncome2025", LIRPF,
        gross_movable_capital_income=savings_gross.gross_savings_movable_capital_income,
        gross_general_movable_capital_income=zero, administration_and_deposit_expenses=zero,
        assistance_technical_and_lease_expenses=zero, generation_period_exceeds_two_years=chosen.boolean(False),
        irregularly_obtained_in_time=chosen.boolean(False), accrued_in_single_tax_period=chosen.boolean(False),
    )
    real_estate_inputs = {
        "amount_paid_for_all_concepts": zero, "value_added_tax_or_igic": zero,
        "total_deductible_expenses": zero, "residential_lease_reduction": zero,
        "imputed_income": zero, "tenant_is_relative_up_to_third_degree": chosen.boolean(False),
    }
    if chosen is vc:
        # Catala keeps this source scope's `_2025` suffix in the function and drops the underscore
        # in its generated Python class name; construct that generated interface directly.
        real_estate_module = chosen.module("Real_estate_income_2025", LIRPF)
        real_estate_struct = real_estate_module.NetRealEstateIncome2025In
        real_estate = real_estate_module.net_real_estate_income_2025(
            real_estate_struct(**{f"{name}_in": value for name, value in real_estate_inputs.items()})
        )
    else:
        real_estate = chosen.run(
            "Real_estate_income_2025", "NetRealEstateIncome_2025", LIRPF, **real_estate_inputs
        )
    imputed = chosen.run(
        "Imputed_income_2025", "ImputedRealEstateIncome2025", LIRPF,
        is_urban_estate=chosen.boolean(False),
        is_rustic_estate_with_non_essential_constructions=chosen.boolean(False),
        affected_to_economic_activity=chosen.boolean(False), generates_capital_income=chosen.boolean(False),
        is_habitual_dwelling=chosen.boolean(False), is_non_built_land=chosen.boolean(False),
        under_construction_or_not_susceptible_of_use=chosen.boolean(False), cadastral_value=chosen.option(None),
        cadastral_value_notified=chosen.boolean(False), value_verified_by_administration=zero,
        acquisition_or_consideration_value=zero, periods_since_collective_valuation_in_force=chosen.option(None),
        imputed_days=chosen.integer(0), tax_period_days=chosen.integer(365),
        is_shared_use_right=chosen.boolean(False), shared_use_right_annual_days=chosen.integer(0),
        shared_use_right_acquisition_price=zero,
    )
    gain = chosen.run(
        "Capital_gains_rules_2025", "CapitalGainOrLoss2025", LIRPF,
        asset_kind=_enum(chosen, "Capital_gains_rules_2025", "CapitalAssetKind2025", "UnlistedSecurity"),
        is_transmission=chosen.boolean(False),
        acquisition_title=_enum(chosen, "Capital_gains_rules_2025", "TransferTitle2025", "Onerous"),
        transmission_title=_enum(chosen, "Capital_gains_rules_2025", "TransferTitle2025", "Onerous"),
        acquisition_amount=zero, isd_acquisition_value=zero, acquisition_market_value=zero,
        investment_and_improvement_costs=zero, acquisition_expenses_and_taxes=zero, amortizations=zero,
        transmission_amount=zero, isd_transmission_value=zero, normal_market_value=zero,
        transmission_expenses_and_taxes=zero, quotation_value=zero, net_equity_value=zero,
        three_year_average_results=zero, independent_parties_price_evidence=chosen.boolean(False),
    )
    exempted_gain = chosen.run(
        "Capital_gains_exemptions_2025", "NetCapitalGainsAndLosses2025", LIRPF,
        computed_capital_gain_or_loss=gain.capital_gain_or_loss, unjustified_capital_gain=zero,
        primary_residence_exemption=zero, primary_residence_reinvestment_exemption=zero,
        startup_reinvestment_exemption=zero, over65_annuity_reinvestment_exemption=zero, abatement_amount=zero,
    )
    general = chosen.run(
        "Tax_bases_integration_2025", "GeneralTaxBase2025", LIRPF,
        net_employment_income=employment.net_employment_income, net_real_estate_income=real_estate.net_real_estate_income,
        net_general_movable_capital_income=zero, business_net_income_after_reductions=zero,
        imputed_real_estate_income=imputed.imputed_real_estate_income, cfc_imputed_income=zero, image_rights_imputed_income=zero,
        tax_haven_iic_imputed_income=zero, corporate_transparency_imputed_income=zero,
        excess_related_party_income=zero, general_capital_gain_or_loss=exempted_gain.general_capital_gain_or_loss,
        pending_capital_losses_from_prior_years=zero,
    )
    savings = chosen.run(
        "Tax_bases_integration_2025", "SavingsTaxBase2025", LIRPF,
        net_movable_capital_income=savings_net.net_movable_capital_income, excess_related_party_income=zero,
        savings_capital_gain_or_loss=exempted_gain.savings_capital_gain_or_loss,
        pending_movable_capital_income_loss_from_prior_years=zero,
        pending_savings_capital_loss_from_prior_years=zero,
    )
    taxpayer = chosen.run(
        "Minimo_personal_2025", "TaxpayerPersonalAllowance2025", LIRPF,
        taxpayer_birth_date=chosen.date(birth.year, birth.month, birth.day),
        accrual_date=chosen.date(accrual.year, accrual.month, accrual.day),
    )
    joint = chosen.run(
        "Joint_filing_2025", "JointFilingReduction2025", LIRPF,
        filing_mode=_enum(chosen, "Fiscal_types", "FilingMode", data["filing_mode"]),
        family_unit_modality=_enum(chosen, "Joint_filing_2025", "FamilyUnitModality2025", data["family_unit_modality"]),
        general_tax_base=general.general_tax_base, savings_tax_base=savings.savings_tax_base,
        lives_with_parent_of_a_member_child=chosen.boolean(data["lives_with_parent_of_a_member_child"]),
    )
    taxable = chosen.run(
        "Tax_base_reductions_2025", "TaxableBases2025", LIRPF,
        general_tax_base=general.general_tax_base, savings_tax_base=savings.savings_tax_base,
        filing_mode=_enum(chosen, "Fiscal_types", "FilingMode", data["filing_mode"]),
        family_unit_modality=_enum(chosen, "Joint_filing", "FamilyUnitModality", data["family_unit_modality"]),
        lives_with_parent_of_a_member_child=chosen.boolean(data["lives_with_parent_of_a_member_child"]),
        prevision_social_reduction=money(data["pension_reduction_cents"]), disability_plan_reduction=zero,
        protected_patrimony_reduction=zero, compensatory_pension_and_alimony_reduction=zero,
        professional_athletes_mutuality_reduction=zero,
    )
    scale_mod, scale_scope, min_mod, min_scope = _REGIONS[region]
    minimum_inputs = {} if region == "CT" else {
        "taxpayer_birth_date": chosen.date(birth.year, birth.month, birth.day),
        "accrual_date": chosen.date(accrual.year, accrual.month, accrual.day),
    }
    # Catalonia's 2025 taxpayer-minimum scope is a no-input constant. The C bridge only exposes
    # scopes with generated input structs, so read this one scope through the Python target in C
    # parity runs, then compare its plain integer output in the shared vertical calculation.
    minimum_backend = vc if region == "CT" and backend == "c" else chosen
    regional_minimum = minimum_backend.run(min_mod, min_scope, CCAA, **minimum_inputs)
    state_allowance = _value(taxpayer.taxpayer_personal_allowance)
    region_allowance = _value(regional_minimum.regional_taxpayer_personal_allowance)
    state_gross = chosen.run(
        "State_gross_tax_2025", "StateGrossTax2025", LIRPF,
        general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
        state_personal_and_family_allowance=money(state_allowance), food_annuities_to_children=zero,
        children_entitled_to_descendants_allowance=chosen.boolean(False),
    )
    regional_split = chosen.run(
        "State_gross_tax_2025", "StateGrossTax2025", LIRPF,
        general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
        state_personal_and_family_allowance=money(region_allowance), food_annuities_to_children=zero,
        children_entitled_to_descendants_allowance=chosen.boolean(False),
    )
    regional_general = chosen.run(
        scale_mod, scale_scope, CCAA, general_taxable_base=taxable.general_taxable_base,
        minimum_in_general_base=regional_split.minimum_in_general_base,
    )
    # La norma estatal y autonómica del ahorro comparten la escala del art. 66; el módulo 2025 la
    # publica en Catala estatal y no existe otro scope autonómico del ahorro en `ccaa_2025`.
    regional_gross_cents = _value(regional_general.regional_general_gross_tax) + _value(state_gross.savings_base_gross_tax)
    regional_net_cents = regional_gross_cents
    state_net = chosen.run(
        "State_deductions_2025", "StateNetTaxLiability2025", LIRPF,
        state_gross_tax=state_gross.state_gross_tax, article_68_1_deduction=zero,
        article_68_2_to_68_5_deductions=zero,
    )
    model = chosen.run(
        "Filing_obligation_and_modelo100_2025", "Modelo100StateReturn2025", LIRPF,
        state_net_tax_liability=state_net.state_net_tax_liability, regional_net_tax_liability=money(regional_net_cents),
        international_double_taxation_deduction=zero, other_differential_deductions=zero,
        withholdings=money(data["withholdings_cents"]), payments_on_account=zero,
    )
    result = {
        "0025": _value(employment.net_employment_income),
        "0435": _value(general.general_tax_base),
        "0460": _value(savings.savings_tax_base),
        "0505": _value(taxable.general_taxable_base),
        "0510": _value(taxable.savings_taxable_base),
        "0519": state_allowance,
        "0520": region_allowance,
        "0545": _value(state_gross.state_gross_tax),
        "0546": regional_gross_cents,
        "0570": _value(state_net.state_net_tax_liability),
        "0571": regional_net_cents,
        "0585": _value(model.total_liquid_tax),
        "0595": _value(model.differential_tax),
        "0670": _value(model.amount_due) if _value(model.refund_amount) == 0 else -_value(model.refund_amount),
        "resultado": _value(model.amount_due) if _value(model.refund_amount) == 0 else -_value(model.refund_amount),
        "joint_reduction_2025": _value(joint.joint_filing_reduction),
        "backend": backend,
    }
    if backend == "c":
        chosen.free()
    return result
