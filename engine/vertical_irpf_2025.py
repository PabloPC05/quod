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
            "withholdings_cents": _box_cents(boxes.get("0596", 0)) + _box_cents(
                case_or_input.get("casilla_componentes", {}).get("0027", {}).get("retenciones", 0)
            ),
            "filing_mode": "Joint" if not case_or_input.get("individual", True) else "Individual",
            "family_unit_modality": case_or_input.get("family_unit_modality", "SpousesModality"),
            "lives_with_parent_of_a_member_child": case_or_input.get("lives_with_parent_of_a_member_child", False),
            "savings_income_cents": _box_cents(boxes.get("0027", 0)),
            "pension_reduction_cents": 0,
            "pension_contribution_cents": _box_cents(
                boxes.get("0465", case_or_input.get("aportacion_plan_pensiones", 0))
            ),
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


def _employment_expenses(chosen: Any, data: dict[str, Any]) -> Any:
    money = chosen.money
    zero = money(0)
    return chosen.run(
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


def _net_work(chosen: Any, data: dict[str, Any], expenses: Any) -> Any:
    # Art. 52.1.a, rendimiento neto antes de la reducción del art. 20.
    return chosen.run(
        "Employment_net_2025", "NetEmploymentIncome2025", LIRPF,
        gross_employment_income=chosen.money(data["gross_employment_cents"]),
        irregular_work_reduction=chosen.money(0),
        deductible_employment_expenses=expenses.deductible_employment_expenses,
        employment_income_reduction=chosen.money(0),
    ).net_employment_income


def _pension_reduction(chosen: Any, data: dict[str, Any], expenses: Any) -> int:
    """La 0465 es una aportación individual. La reducción ya calculada sigue siendo admisible."""
    contribution = data.get("pension_contribution_cents", 0)
    if not contribution:
        return data["pension_reduction_cents"]
    if data["pension_reduction_cents"]:
        raise ValueError("indique la aportación o la reducción ya calculada")
    zero = chosen.money(0)
    return _value(chosen.run(
        "Tax_base_reductions_2025", "PensionPlanReductionLimit2025", LIRPF,
        net_employment_and_business_income=_net_work(chosen, data, expenses),
        pension_plan_contributions=chosen.money(contribution),
        business_contributions=zero, employee_contributions_to_same_instrument=zero,
        gross_employment_income_from_contributing_employer=zero,
        sectoral_and_own_business_plan_contributions=zero, carried_forward_contributions=zero,
        dependency_insurance_premiums=zero, company_collective_dependency_premiums=zero,
        spouse_prevision_social_contributions=zero, spouse_net_employment_and_business_income=zero,
        disability_plan_contributions_by_taxpayer=zero, disability_plan_contributions_by_related_persons=zero,
        other_declarants_disability_plan_reductions=zero, protected_patrimony_contributions=zero,
        other_declarants_protected_patrimony_reductions=zero,
    ).prevision_social_reduction)


def _minor_allowances(chosen, birth, accrual, taxpayer, regional):
    """Un menor sin rentas ni discapacidad, mínimo íntegro del declarante en Madrid."""
    zero = chosen.money(0)
    day = chosen.date(accrual.year, accrual.month, accrual.day)

    def child(module, name, package):
        fields = dict(
            descendant_birth_date=chosen.date(birth.year, birth.month, birth.day),
            disability_level=chosen.enum(chosen.module("Fiscal_types", package).DisabilityLevel, "None"),
            requires_assistance_or_reduced_mobility=chosen.boolean(False),
            lives_with_taxpayer=chosen.boolean(True), non_exempt_annual_income=zero,
            files_declaration=chosen.boolean(False), declaration_income=zero,
            adoption_or_foster_care_increase_period=chosen.boolean(False),
            death_date=chosen.option(None), taxpayers_sharing_minimum=chosen.integer(1),
        )
        if chosen is vc:
            return getattr(chosen.module(module, package), name)(**fields)
        return chosen.structure(module, name, package, **fields)

    state_child = child("Minimo_personal_2025", "Descendant2025", LIRPF)
    state_part = chosen.run(
        "Minimo_personal_2025", "DescendantsAllowance2025", LIRPF,
        accrual_date=day, descendants=chosen.array([state_child]),
    ).descendants_allowance
    regional_child = child("Minimo_personal", "Descendant", CCAA)
    regional_part = chosen.run(
        "Madrid_minimum_2025", "MadridDescendantsAllowance2025", CCAA,
        accrual_date=day, allowance_generating_descendants=chosen.array([regional_child]),
    ).regional_descendants_allowance

    def total(personal, descendants):
        return _value(chosen.run(
            "Minimo_personal_2025", "TotalPersonalAndFamilyAllowance2025", LIRPF,
            taxpayer_personal_allowance=personal, descendants_allowance=descendants,
            ascendants_allowance=zero, disability_allowance=zero, regional_allowance_adjustment=zero,
        ).total_personal_and_family_allowance)

    return total(taxpayer, state_part), total(regional, regional_part)


def fund_gain_2025(chosen: Any, acquisition: int, disposal: int) -> int:
    """Reembolso ordinario con los valores fiscales netos certificados por la entidad."""
    zero = chosen.money(0)
    gain = chosen.run(
        "Capital_gains_rules_2025", "CapitalGainOrLoss2025", LIRPF,
        asset_kind=_enum(chosen, "Capital_gains_rules_2025", "CapitalAssetKind2025", "OtherAsset"),
        is_transmission=chosen.boolean(True),
        acquisition_title=_enum(chosen, "Capital_gains_rules_2025", "TransferTitle2025", "Onerous"),
        transmission_title=_enum(chosen, "Capital_gains_rules_2025", "TransferTitle2025", "Onerous"),
        acquisition_amount=chosen.money(acquisition), isd_acquisition_value=zero, acquisition_market_value=zero,
        investment_and_improvement_costs=zero, acquisition_expenses_and_taxes=zero, amortizations=zero,
        transmission_amount=chosen.money(disposal), isd_transmission_value=zero, normal_market_value=chosen.money(disposal),
        transmission_expenses_and_taxes=zero, quotation_value=zero, net_equity_value=zero,
        three_year_average_results=zero, independent_parties_price_evidence=chosen.boolean(False),
    )
    return _value(gain.capital_gain_or_loss)


def evaluate_irpf_2025(case_or_input: Any, *, backend: str = "c") -> dict[str, int | str]:
    """Evaluate IRPF 2025 with Catala, returning Modelo 100 amounts in integer cents.

    `case_or_input` accepts a manifest case/capture or an input mapping with `region` (`GA`/`MD`),
    `gross_employment_cents`, `social_security_cents`, optional `savings_income_cents`,
    `dividend_cents`, `custody_expenses_cents`, `fund_values` (net acquisition and disposal pairs),
    `pension_contribution_cents` (individual plan) or `pension_reduction_cents` (already computed),
    `withholdings_cents`, and joint-filing facts. The extended profiles cover a full-year
    commercial lease without expenses (`commercial_rent_cents`), a listed share sold at
    quotation (`listed_share_sale_cents`, `listed_share_cost_cents`), a donation outside Ley 49/2002
    (`donations_to_foundations_cents`) in Madrid or Galicia, and in Madrid a sole
    qualifying minor (`sole_minor_birth_date`).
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

    expenses = _employment_expenses(chosen, data)
    savings_gross = chosen.run(
        "Movable_capital_income_2025", "SavingsMovableCapital2025", LIRPF,
        profit_participation_income=money(data.get("dividend_cents", 0)), share_premium_distribution_amount=zero,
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
        gross_general_movable_capital_income=zero,
        administration_and_deposit_expenses=money(data.get("custody_expenses_cents", 0)),
        assistance_technical_and_lease_expenses=zero, generation_period_exceeds_two_years=chosen.boolean(False),
        irregularly_obtained_in_time=chosen.boolean(False), accrued_in_single_tax_period=chosen.boolean(False),
    )
    fund_gains = [fund_gain_2025(chosen, cost, proceeds) for cost, proceeds in data.get("fund_values", ())]
    net_income = _value(savings_net.net_movable_capital_income)
    rent = data.get("commercial_rent_cents", 0)
    real_estate_inputs = {
        "amount_paid_for_all_concepts": money(rent), "value_added_tax_or_igic": zero,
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
        affected_to_economic_activity=chosen.boolean(False), generates_capital_income=chosen.boolean(bool(rent)),
        is_habitual_dwelling=chosen.boolean(False), is_non_built_land=chosen.boolean(False),
        under_construction_or_not_susceptible_of_use=chosen.boolean(False), cadastral_value=chosen.option(None),
        cadastral_value_notified=chosen.boolean(False), value_verified_by_administration=zero,
        acquisition_or_consideration_value=zero, periods_since_collective_valuation_in_force=chosen.option(None),
        imputed_days=chosen.integer(0), tax_period_days=chosen.integer(365),
        is_shared_use_right=chosen.boolean(False), shared_use_right_annual_days=chosen.integer(0),
        shared_use_right_acquisition_price=zero,
    )
    sale = data.get("listed_share_sale_cents")
    gain = chosen.run(
        "Capital_gains_rules_2025", "CapitalGainOrLoss2025", LIRPF,
        asset_kind=_enum(chosen, "Capital_gains_rules_2025", "CapitalAssetKind2025", "ListedSecurity"),
        is_transmission=chosen.boolean(sale is not None),
        acquisition_title=_enum(chosen, "Capital_gains_rules_2025", "TransferTitle2025", "Onerous"),
        transmission_title=_enum(chosen, "Capital_gains_rules_2025", "TransferTitle2025", "Onerous"),
        acquisition_amount=money(data["listed_share_cost_cents"]) if sale is not None else zero,
        isd_acquisition_value=zero, acquisition_market_value=zero,
        investment_and_improvement_costs=zero, acquisition_expenses_and_taxes=zero, amortizations=zero,
        transmission_amount=money(sale or 0), isd_transmission_value=zero, normal_market_value=zero,
        transmission_expenses_and_taxes=zero, quotation_value=money(sale or 0), net_equity_value=zero,
        three_year_average_results=zero, independent_parties_price_evidence=chosen.boolean(False),
    )
    exempted_gain = chosen.run(
        "Capital_gains_exemptions_2025", "NetCapitalGainsAndLosses2025", LIRPF,
        computed_capital_gain_or_loss=money(_value(gain.capital_gain_or_loss) + sum(fund_gains)),
        unjustified_capital_gain=zero,
        primary_residence_exemption=zero, primary_residence_reinvestment_exemption=zero,
        startup_reinvestment_exemption=zero, over65_annuity_reinvestment_exemption=zero, abatement_amount=zero,
    )
    employment_reduction = chosen.run(
        "Employment_net_2025", "EmploymentIncomeReduction2025", LIRPF,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        expenses_excluding_other_expenses=expenses.expenses_excluding_other_expenses,
        non_employment_income_excluding_exempt=money(
            net_income + _value(real_estate.net_real_estate_income)
            + _value(exempted_gain.savings_capital_gain_or_loss)
        ),
    )
    employment = chosen.run(
        "Employment_net_2025", "NetEmploymentIncome2025", LIRPF,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        deductible_employment_expenses=expenses.deductible_employment_expenses,
        employment_income_reduction=employment_reduction.employment_income_reduction,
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
    pension = _pension_reduction(chosen, data, expenses)
    taxable = chosen.run(
        "Tax_base_reductions_2025", "TaxableBases2025", LIRPF,
        general_tax_base=general.general_tax_base, savings_tax_base=savings.savings_tax_base,
        filing_mode=_enum(chosen, "Fiscal_types", "FilingMode", data["filing_mode"]),
        family_unit_modality=_enum(chosen, "Joint_filing", "FamilyUnitModality", data["family_unit_modality"]),
        lives_with_parent_of_a_member_child=chosen.boolean(data["lives_with_parent_of_a_member_child"]),
        prevision_social_reduction=money(pension), disability_plan_reduction=zero,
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
    if child_birth := data.get("sole_minor_birth_date"):
        if region != "MD" or data["filing_mode"] != "Individual" or not 0 <= _age(child_birth, accrual) < 18:
            raise ValueError("menor a cargo solo disponible en declaración individual de Madrid")
        state_allowance, region_allowance = _minor_allowances(
            chosen, child_birth, accrual, taxpayer.taxpayer_personal_allowance,
            regional_minimum.regional_taxpayer_personal_allowance,
        )
    state_gross = chosen.run(
        "State_gross_tax_2025", "StateGrossTax2025", LIRPF,
        general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
        state_personal_and_family_allowance=money(state_allowance), food_annuities_to_children=zero,
        children_entitled_to_descendants_allowance=chosen.boolean(bool(child_birth)),
    )
    regional_split = chosen.run(
        "State_gross_tax_2025", "StateGrossTax2025", LIRPF,
        general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
        state_personal_and_family_allowance=money(region_allowance), food_annuities_to_children=zero,
        children_entitled_to_descendants_allowance=chosen.boolean(bool(child_birth)),
    )
    regional_general = chosen.run(
        scale_mod, scale_scope, CCAA, general_taxable_base=taxable.general_taxable_base,
        minimum_in_general_base=regional_split.minimum_in_general_base,
    )
    # La norma estatal y autonómica del ahorro comparten la escala del art. 66; el módulo 2025 la
    # publica en Catala estatal y no existe otro scope autonómico del ahorro en `ccaa_2025`.
    regional_gross_cents = _value(regional_general.regional_general_gross_tax) + _value(regional_split.savings_base_gross_tax)
    regional_net_cents = regional_gross_cents
    donations = zero
    donation_base = donation_total = donation_part = 0
    if donated := data.get("donations_to_foundations_cents"):
        settlements = {
            "MD": ("Madrid_regional_settlement_2025", "MadridRegionalSettlement2025"),
            "GA": ("Galicia_tax_liability_2025", "GaliciaTaxLiability2025"),
        }
        if region not in settlements:
            raise ValueError("donativos de 2025 solo disponibles en Madrid y Galicia")
        deduction = chosen.run(
            "State_deductions_2025", "DonationsDeduction2025", LIRPF,
            ley_49_2002_deduction_base=zero, ley_49_2002_effective_rate=chosen.decimal("0"),
            donations_to_foundations_and_public_utility_associations=money(donated),
            political_party_dues_and_contributions=zero,
            general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
        )
        donations = deduction.donations_deduction
        donation_base = _value(deduction.applied_deduction_base)
        donation_total = _value(donations)
        # El suelo de la cuota líquida puede ocultar parte de la deducción.
        # Aislar el reparto del art. 67 en Catala con cuota suficiente para observarlo.
        after_deduction = chosen.run(
            "State_deductions_2025", "StateNetTaxLiability2025", LIRPF,
            state_gross_tax=donations, article_68_1_deduction=zero, article_68_2_to_68_5_deductions=donations,
        )
        donation_part = donation_total - _value(after_deduction.state_net_tax_liability)
        settlement = chosen.run(
            *settlements[region], CCAA,
            general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
            regional_personal_and_family_allowance=money(region_allowance),
            article_68_2_to_68_5_deductions=donations, regional_deductions=chosen.array([]),
        )
        regional_net_cents = _value(settlement.regional_net_tax_liability)
    state_net = chosen.run(
        "State_deductions_2025", "StateNetTaxLiability2025", LIRPF,
        state_gross_tax=state_gross.state_gross_tax, article_68_1_deduction=zero,
        article_68_2_to_68_5_deductions=donations,
    )
    model = chosen.run(
        "Filing_obligation_and_modelo100_2025", "Modelo100StateReturn2025", LIRPF,
        state_net_tax_liability=state_net.state_net_tax_liability, regional_net_tax_liability=money(regional_net_cents),
        international_double_taxation_deduction=zero, other_differential_deductions=zero,
        withholdings=money(data["withholdings_cents"]), payments_on_account=zero,
    )
    result = {
        "0019": _value(expenses.other_deductible_expenses),
        "0023": _value(employment_reduction.employment_income_reduction),
        "0040": net_income,
        "0324": sum(max(0, gain) for gain in fund_gains),
        "0325": sum(max(0, -gain) for gain in fund_gains),
        "pending_savings_loss": _value(savings.pending_savings_capital_loss_carried_forward),
        "0521": _value(state_gross.minimum_in_general_base),
        "0522": _value(state_gross.minimum_in_savings_base),
        "0523": _value(regional_split.minimum_in_general_base),
        "0524": _value(regional_split.minimum_in_savings_base),
        "0540": _value(state_gross.savings_base_gross_tax),
        "0541": _value(regional_split.savings_base_gross_tax),
        "0025": _value(employment.net_employment_income),
        "0153": _value(real_estate.net_real_estate_income),
        "0336": max(0, _value(gain.capital_gain_or_loss)),
        "0465": data.get("pension_contribution_cents", 0),
        "donation_base": donation_base,
        "0724": donation_total,
        "0552": donation_part,
        # La liquidación autonómica redondea la cuota tras restar la mitad en decimal.
        "0553": donation_total - donation_part,
        "0435": _value(general.general_tax_base),
        "0460": _value(savings.savings_tax_base),
        "0468": pension,
        "0505": _value(taxable.general_taxable_base),
        "0510": _value(taxable.savings_taxable_base),
        "0519": state_allowance,
        "0520": region_allowance,
        "0545": _value(state_gross.state_gross_tax),
        "0546": regional_gross_cents,
        "0570": _value(state_net.state_net_tax_liability),
        "0571": regional_net_cents,
        "0585": _value(model.total_liquid_tax),
        "0595": _value(model.total_liquid_tax),
        "0609": data["withholdings_cents"],
        "0610": _value(model.differential_tax),
        "0670": _value(model.amount_due) if _value(model.refund_amount) == 0 else -_value(model.refund_amount),
        "resultado": _value(model.amount_due) if _value(model.refund_amount) == 0 else -_value(model.refund_amount),
        "joint_reduction_2025": _value(joint.joint_filing_reduction),
        "backend": backend,
    }
    if backend == "c":
        chosen.free()
    return result
