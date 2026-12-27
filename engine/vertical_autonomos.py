"""Cadena vertical RETA + actividad económica + pagos fraccionados.

Tablas RETA 2026: art. 18.1 y 18.2 Orden PJC/297/2026, de 30 de marzo,
BOE-A-2026-7296 (https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-7296).
Las reglas se ejecutan en los scopes Catala compilados; este archivo prepara sus entradas.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import vertical_catala as vc

LGSS = "lgss_2026"
LIRPF = "lirpf_2026"
IVA = "iva_2026"


@dataclass(frozen=True)
class RetaBracket:
    floor_cents: int
    ceiling_cents: int | None
    minimum_base_cents: int
    maximum_base_cents: int


@dataclass(frozen=True)
class ContributionRate:
    contingency: str
    employer_rate: str
    employee_rate: str = "0"


# Compatibilidad con casos históricos autocontenidos; no son los defaults de AutonomousCase.
SYNTHETIC_TABLE = (
    RetaBracket(100_000, 116_666, 95_000, 116_666),
    RetaBracket(116_667, 170_000, 116_667, 170_000),
    RetaBracket(170_001, None, 170_001, 495_000),
)
SYNTHETIC_REDUCED_TABLE = (
    RetaBracket(0, 67_000, 67_000, 70_000),
    RetaBracket(67_001, 99_999, 70_000, 99_999),
)
SYNTHETIC_RATES = (ContributionRate("CommonContingencies", "0.28"),)

# Orden PJC/297/2026, art. 18.1. Rendimientos y bases en céntimos; los límites
# representan intervalos inclusivos al céntimo, según los signos > y ≤ del BOE.
OFFICIAL_RETA_2026_REDUCED_TABLE = (
    # El primer tramo no tiene límite inferior; Catala recibe un valor monetario finito.
    RetaBracket(-(10**30), 67_000, 65_359, 71_894),
    RetaBracket(67_001, 90_000, 71_895, 90_000),
    RetaBracket(90_001, 116_669, 84_967, 116_670),
)
OFFICIAL_RETA_2026_GENERAL_TABLE = (
    RetaBracket(116_670, 130_000, 95_098, 130_000),
    RetaBracket(130_001, 150_000, 96_078, 150_000),
    RetaBracket(150_001, 170_000, 96_078, 170_000),
    RetaBracket(170_001, 185_000, 114_379, 185_000),
    RetaBracket(185_001, 203_000, 120_915, 203_000),
    RetaBracket(203_001, 233_000, 127_451, 233_000),
    RetaBracket(233_001, 276_000, 135_621, 276_000),
    RetaBracket(276_001, 319_000, 143_791, 319_000),
    RetaBracket(319_001, 362_000, 151_961, 362_000),
    RetaBracket(362_001, 405_000, 160_131, 405_000),
    RetaBracket(405_001, 600_000, 173_203, 510_120),
    RetaBracket(600_001, None, 192_810, 510_120),
)
OFFICIAL_RETA_2026_RATES = (
    ContributionRate("CommonContingencies", "0.283"),
    ContributionRate("ProfessionalContingencies", "0.013"),
    ContributionRate("CessationOfActivity", "0.009"),
    ContributionRate("VocationalTraining", "0.001"),
    ContributionRate("CommonContingencies", "0.009"),  # MEI
)


@dataclass(frozen=True)
class AutonomousCase:
    """Hechos del caso y parámetros RETA entregados al modelo Catala."""

    case_id: str
    social_security_contributions_cents: int = 3_600_00
    reduced_deduction_worker: bool = False
    days_registered: int = 365
    annual_period_months: int = 12
    gross_business_income_cents: int = 36_000_00
    deductible_business_expenses_cents: int = 0
    net_income_before_provisions_cents: int = 60_000_00
    opts_for_art_26_reduction: bool = False
    professional_activity: bool = True
    estimation_method: str = "simplified"
    withheld_percentage: str = "0.00"
    withheld_cents: int = 0
    quarter_net_income_cents: int = 10_000_00
    prior_year_net_income_cents: int = 20_000_00
    general_table: tuple[RetaBracket, ...] = OFFICIAL_RETA_2026_GENERAL_TABLE
    reduced_table: tuple[RetaBracket, ...] = OFFICIAL_RETA_2026_REDUCED_TABLE
    contribution_rates: tuple[ContributionRate, ...] = OFFICIAL_RETA_2026_RATES
    chosen_base_cents: int | None = None
    general_regime_minimum_base_cents: int = 116_670
    general_regime_group_7_minimum_base_cents: int = 100_000
    applicable_bracket_index: int | None = None
    ex_officio_registration: bool = False
    provisional_contribution_base_cents: int | None = None
    provisional_monthly_quota_cents: int | None = None
    provisional_quota_paid_in_voluntary_period: bool = True
    income_tax_return_filed_with_declared_income: bool = True
    reduced_quota_eligible: bool = False
    registration_date: tuple[int, int, int] = (2026, 1, 1)
    reference_date: tuple[int, int, int] = (2026, 6, 30)
    severe_disability_gender_violence_or_terrorism_victim: bool = False
    annual_minimum_interprofessional_wage_cents: int = 15_876_00
    prior_natural_year_income_below_interprofessional_wage: bool = True
    second_period_spans_two_natural_years: bool = False
    # 80 € de cuota reducida más el MEI (0,90 % de la base mínima general: 950,98 €).
    monthly_reduced_quota_cents: int = 8_856
    monthly_reduced_quota_from_twenty_fifth_month_cents: int = 8_856
    months_of_second_period_affected_by_reduction: int = 0
    iva_sales_taxable_base_cents: int = 3_000_00
    iva_deductible_vat_cents: int = 0
    iva_pending_compensation_cents: int = 0
    iva_taxpayer_opts_for_refund: bool = False
    iva_refund_option_available: bool = False


@dataclass(frozen=True)
class AutonomousAssessment:
    case_id: str
    backend: str
    values: dict[str, int | bool]


def _cents(value: Any) -> int:
    return int(getattr(value, "value", value))


def _api(backend: str) -> Any:
    if backend == "python":
        return vc
    if backend == "c":
        import bridge
        return bridge
    raise ValueError("backend debe ser 'python' o 'c'")


def _enum(api: Any, module: str, name: str, label: str, package: str) -> Any:
    return api.enum(getattr(api.module(module, package), name), label)


def _brackets(api: Any, rows: tuple[RetaBracket, ...], backend: str) -> Any:
    return api.array([_bracket_value(api, row, backend) for row in rows])


def _bracket_value(api: Any, row: RetaBracket, backend: str) -> Any:
    module = "Ss_reta_contribution"
    fields = dict(
        bracket_floor=api.money(row.floor_cents),
        bracket_ceiling=api.option(None if row.ceiling_cents is None else api.money(row.ceiling_cents)),
        minimum_contribution_base=api.money(row.minimum_base_cents),
        maximum_contribution_base=api.money(row.maximum_base_cents),
    )
    if backend == "python":
        return getattr(api.module(module, LGSS), "SsRetaBracket")(**fields)
    return api.structure(module, "SsRetaBracket", LGSS, **fields)


def _rates(api: Any, rows: tuple[ContributionRate, ...], backend: str) -> Any:
    module = "Ss_contribution_quota"
    # RETA's five 2026 components apply to the same base. Pass their exact combined rate as one
    # row so Catala rounds the final monthly quota once (e.g. 849.67 € × 31.50 % = 267.65 €).
    if rows == OFFICIAL_RETA_2026_RATES:
        rows = (ContributionRate("CommonContingencies", "0.315"),)
    if backend == "python":
        cls = getattr(api.module(module, LGSS), "SsContingencyRate")
        return api.array([cls(
            contingency=_enum(api, module, "SsSocialSecurityContingency", row.contingency, LGSS),
            employer_rate=api.decimal(row.employer_rate),
            employee_rate=api.decimal(row.employee_rate),
            applies_to_overtime_remuneration=api.boolean(False),
        ) for row in rows])
    return api.array([api.structure(
        module, "SsContingencyRate", LGSS,
        contingency=_enum(api, module, "SsSocialSecurityContingency", row.contingency, LGSS),
        employer_rate=api.decimal(row.employer_rate),
        employee_rate=api.decimal(row.employee_rate),
        applies_to_overtime_remuneration=api.boolean(False),
    ) for row in rows])


def _bracket_index(rows: tuple[RetaBracket, ...], income_cents: int, override: int | None) -> int:
    """Return the income's position in the selected table, preserving legacy explicit cases."""
    if override is not None:
        if not 0 <= override < len(rows):
            raise ValueError("applicable_bracket_index fuera de la tabla seleccionada")
        return override
    for index, row in enumerate(rows):
        if income_cents >= row.floor_cents and (row.ceiling_cents is None or income_cents <= row.ceiling_cents):
            return index
    raise ValueError(f"rendimiento {income_cents} céntimos fuera de los tramos RETA")


def _evaluate(case: AutonomousCase, api: Any, backend: str) -> dict[str, int | bool]:
    if case.estimation_method not in {"normal", "simplified"}:
        raise ValueError("estimation_method debe ser 'normal' o 'simplified'")
    api.ensure(LGSS)
    api.ensure(LIRPF)
    api.ensure(IVA)
    business = api.run(
        "Business_direct_estimation", "DirectBusinessNetIncome", LIRPF,
        gross_business_income=api.money(case.gross_business_income_cents),
        deductible_business_expenses=api.money(case.deductible_business_expenses_cents), simplified_modality_applies=api.boolean(case.estimation_method == "simplified"),
        opts_for_art_26_1_reduction=api.boolean(case.opts_for_art_26_reduction),
    )
    direct = _enum(api, "Ss_reta_computable_income", "SsIncomeEstimationMethod", "DirectEstimation", LGSS)
    raw_reta = api.run(
        "Ss_reta_computable_income", "SsRetaComputableIncome", LGSS,
        net_income=business.direct_business_net_income,
        social_security_and_mutual_fund_contributions=api.money(case.social_security_contributions_cents),
        estimation_method=direct, objective_estimation_prior_net_income=api.money(0),
        agricultural_forestry_or_livestock_minimisation=api.money(0),
        agricultural_forestry_or_livestock_activity=api.boolean(False),
        income_imputed_by_entity_in_income_attribution=api.boolean(False),
    )
    deduction = api.run(
        "Ss_reta_computable_income", "SsRetaGenericExpenseDeduction", LGSS,
        computable_income=raw_reta.computable_income,
        autonomous_worker_under_article_305_2_b_or_e=api.boolean(case.reduced_deduction_worker),
        days_registered_in_special_regime=api.integer(case.days_registered),
    )
    average = api.run(
        "Ss_reta_computable_income", "SsRetaMonthlyAverageIncome", LGSS,
        annual_net_computable_income=deduction.net_computable_income,
        months_of_the_regularised_period=api.integer(case.annual_period_months),
    )
    bracket = api.run(
        "Ss_reta_contribution", "SsRetaContributionBracket", LGSS,
        monthly_average_net_income=average.monthly_average_net_income,
        general_table_brackets=_brackets(api, case.general_table, backend),
        reduced_table_brackets=_brackets(api, case.reduced_table, backend),
        general_regime_minimum_contribution_base=api.money(case.general_regime_minimum_base_cents),
    )
    selected_rows = case.reduced_table if bool(bracket.reduced_table_applies) else case.general_table
    applicable_index = _bracket_index(selected_rows, _cents(average.monthly_average_net_income), case.applicable_bracket_index)
    selected_bracket = _bracket_value(api, selected_rows[applicable_index], backend)
    chosen = case.chosen_base_cents
    if chosen is None:
        chosen = selected_rows[applicable_index].minimum_base_cents
    base = api.run(
        "Ss_reta_contribution", "SsRetaContributionBase", LGSS,
        chosen_contribution_base=api.money(chosen), applicable_bracket=selected_bracket,
        general_regime_group_7_minimum_base=api.money(case.general_regime_group_7_minimum_base_cents),
        first_general_table_bracket_minimum_base=api.money(case.general_table[0].minimum_base_cents),
        autonomous_worker_under_article_305_2_b_e_or_k=api.boolean(case.reduced_deduction_worker),
        days_registered_in_special_regime=api.integer(case.days_registered),
        ex_officio_registration=api.boolean(case.ex_officio_registration),
    )
    rates = _rates(api, case.contribution_rates, backend)
    quota = api.run(
        "Ss_reta_contribution", "SsRetaMonthlyQuota", LGSS,
        contribution_base=base.contribution_base, contingency_rates=rates,
    )
    reduced = api.run(
        "Ss_reta_reduced_quota", "SsRetaReducedQuota", LGSS,
        registration_effective_date=api.date(*case.registration_date),
        reference_date=api.date(*case.reference_date),
        reduced_quota_applies=api.boolean(case.reduced_quota_eligible),
        severe_disability_gender_violence_or_terrorism_victim=api.boolean(case.severe_disability_gender_violence_or_terrorism_victim),
        annual_net_computable_income=deduction.net_computable_income,
        annual_minimum_interprofessional_wage=api.money(case.annual_minimum_interprofessional_wage_cents),
        prior_natural_year_income_below_interprofessional_wage=api.boolean(case.prior_natural_year_income_below_interprofessional_wage),
        second_period_spans_two_natural_years=api.boolean(case.second_period_spans_two_natural_years),
        monthly_reduced_quota=api.money(case.monthly_reduced_quota_cents),
        monthly_reduced_quota_from_twenty_fifth_month=api.money(case.monthly_reduced_quota_from_twenty_fifth_month_cents),
        first_general_table_bracket_minimum_base=api.money(case.general_table[0].minimum_base_cents),
        months_of_the_second_period_affected_by_reduction=api.integer(case.months_of_second_period_affected_by_reduction),
    )
    monthly_quota = _cents(reduced.monthly_quota) if case.reduced_quota_eligible else _cents(quota.monthly_quota)
    provisional_base = case.provisional_contribution_base_cents
    if provisional_base is None:
        provisional_base = _cents(base.contribution_base)
    provisional_quota = case.provisional_monthly_quota_cents
    if provisional_quota is None:
        provisional_quota = monthly_quota
    definitive = api.run(
        "Ss_reta_annual_regularisation", "SsRetaDefinitiveContributionBase", LGSS,
        annual_net_computable_income=deduction.net_computable_income,
        months_of_the_regularised_period=api.integer(case.annual_period_months),
        applicable_bracket=selected_bracket,
        income_tax_return_filed_with_declared_income=api.boolean(case.income_tax_return_filed_with_declared_income),
        general_regime_group_7_minimum_base=api.money(case.general_regime_group_7_minimum_base_cents),
    )
    definitive_quota = api.run(
        "Ss_reta_contribution", "SsRetaMonthlyQuota", LGSS,
        contribution_base=definitive.definitive_contribution_base, contingency_rates=rates,
    )
    regularisation = api.run(
        "Ss_reta_annual_regularisation", "SsRetaAnnualRegularisation", LGSS,
        provisional_contribution_base=api.money(provisional_base),
        provisional_quota=api.money(provisional_quota), definitive_contribution_base=definitive.definitive_contribution_base,
        contingency_rates=rates, months_of_the_regularised_period=api.integer(case.annual_period_months),
        provisional_quota_paid_in_the_voluntary_period=api.boolean(case.provisional_quota_paid_in_voluntary_period),
    )
    simplified_expenses = None
    if case.estimation_method == "simplified":
        simplified_expenses = api.run(
            "Business_direct_estimation", "SimplifiedDirectExpenses", LIRPF,
            net_income_before_provisions=api.money(case.net_income_before_provisions_cents),
            opts_for_art_26_1_reduction=api.boolean(case.opts_for_art_26_reduction),
        )
    mod130 = api.run(
        "Withholdings", "QuarterlyInstallmentsMod130", LIRPF,
        professional_activity=api.boolean(case.professional_activity),
        prior_year_withheld_income_percentage=api.decimal(case.withheld_percentage),
        current_period_withheld_income_percentage=api.decimal(case.withheld_percentage),
        activity_started_during_period=api.boolean(False),
        economic_activity_net_income_for_period=api.money(case.quarter_net_income_cents),
        prior_year_net_income=api.money(case.prior_year_net_income_cents),
        previous_installments_without_prior_year_minoracion=api.money(0),
        retentions_and_payments_on_account_for_period=api.money(case.withheld_cents),
        foreseeable_gross_income_for_tax_period=api.money(case.gross_business_income_cents),
        income_obtained_in_ceuta_or_melilla_with_deduction=api.boolean(False),
        voluntary_higher_percentage=api.option(None), destines_amounts_to_housing_with_financing=api.boolean(False),
        two_or_more_activities_in_different_ordinals=api.boolean(False),
        employment_income_with_art_88_1_communication=api.boolean(False), housing_construction_or_extension=api.boolean(False),
    )
    iva_tax = api.run(
        "Iva_tax_rate", "IvaTaxAmount", IVA,
        taxable_base=api.money(case.iva_sales_taxable_base_cents),
        operation_qualification=_enum(api, "Iva_tax_rate", "IvaOperationQualification", "SubjectAndNotExempt", IVA),
        operation_rate_class=_enum(api, "Iva_tax_rate", "IvaTaxRateClass", "GeneralRate", IVA),
        accrual_date=api.date(2026, 6, 30),
    )
    iva_settlement = api.run(
        "Iva_period_settlement", "IvaPeriodSettlement", IVA,
        accrued_vat_amount=iva_tax.accrued_vat_amount,
        deductible_vat_amount=api.money(case.iva_deductible_vat_cents),
        pending_compensation_from_previous_periods=api.money(case.iva_pending_compensation_cents),
        taxpayer_opts_for_refund=api.boolean(case.iva_taxpayer_opts_for_refund),
        refund_option_available=api.boolean(case.iva_refund_option_available),
    )
    return {
        "reta_computable_income": _cents(raw_reta.computable_income),
        "reta_generic_deduction": _cents(deduction.deductible_generic_expenses),
        "reta_net_computable_income": _cents(deduction.net_computable_income),
        "reta_monthly_average": _cents(average.monthly_average_net_income),
        "reta_reduced_table_applies": bool(bracket.reduced_table_applies),
        "reta_contribution_base": _cents(base.contribution_base),
        "reta_monthly_quota": monthly_quota,
        "reta_reduced_quota_regularisation_applies": bool(reduced.regularisation_applies),
        "reta_definitive_base": _cents(definitive.definitive_contribution_base),
        "reta_definitive_monthly_quota": _cents(definitive_quota.monthly_quota),
        "reta_regularisation_difference": _cents(regularisation.regularisation_difference),
        "reta_amount_due": _cents(regularisation.amount_due),
        "reta_refund_due": _cents(regularisation.refund_due),
        "irpf_activity_net_income": _cents(business.direct_business_net_income),
        "irpf_simplified_expenses": 0 if simplified_expenses is None else _cents(simplified_expenses.provisions_and_hard_to_justify_expenses),
        "mod130_obliged": bool(mod130.installment_obliged),
        "mod130_payment": _cents(mod130.installment_payment),
        "iva_accrued_quota": _cents(iva_tax.accrued_vat_amount),
        "iva_303_settlement_result": _cents(iva_settlement.settlement_result),
        "iva_303_amount_to_pay": _cents(iva_settlement.amount_to_pay),
        "iva_303_amount_to_compensate": _cents(iva_settlement.amount_to_compensate),
        "iva_303_amount_to_refund": _cents(iva_settlement.amount_to_refund),
    }


def evaluate_autonomo(case: AutonomousCase, *, backend: str = "python") -> AutonomousAssessment:
    """Evalúa la cadena completa con el backend Catala indicado."""
    api = _api(backend)
    values = _evaluate(case, api, backend)
    if backend == "c":
        api.free()
    return AutonomousAssessment(case.case_id, backend, values)


def assess(case: AutonomousCase, *, backend: str = "python") -> AutonomousAssessment:
    """Compatibilidad con el nombre anterior de la evaluación vertical."""
    return evaluate_autonomo(case, backend=backend)


def compare_reta_base_min_vs_max(case: AutonomousCase, *, backend: str = "python") -> dict[str, dict[str, int]]:
    """Compara cuotas anuales y gasto deducible al elegir los extremos del tramo Catala."""
    api = _api(backend)
    api.ensure(LGSS)
    api.ensure(LIRPF)
    values = _evaluate(case, api, backend)
    # La salida pública de la evaluación da la base elegida. Obtiene los extremos con el mismo
    # scope de tramo y construye dos evaluaciones completas cambiando solo la elección.
    rows = case.reduced_table if values["reta_reduced_table_applies"] else case.general_table
    selected = rows[_bracket_index(rows, values["reta_monthly_average"], case.applicable_bracket_index)]
    minimum = selected.minimum_base_cents
    maximum = selected.maximum_base_cents
    result: dict[str, dict[str, int]] = {}
    for label, chosen in (("min", minimum), ("max", maximum)):
        evaluated = evaluate_autonomo(
            AutonomousCase(**{**case.__dict__, "chosen_base_cents": chosen}), backend=backend
        ).values
        annual = evaluated["reta_monthly_quota"] * case.annual_period_months
        activity_after_reta = api.run(
            "Business_direct_estimation", "DirectBusinessNetIncome", LIRPF,
            gross_business_income=api.money(case.gross_business_income_cents),
            deductible_business_expenses=api.money(case.deductible_business_expenses_cents + annual),
            simplified_modality_applies=api.boolean(case.estimation_method == "simplified"),
            opts_for_art_26_1_reduction=api.boolean(case.opts_for_art_26_reduction),
        )
        result[label] = {
            "chosen_base": evaluated["reta_contribution_base"],
            "annual_reta_quota": annual,
            "deductible_activity_expense": annual,
            "irpf_activity_net_income_after_reta_deduction": _cents(activity_after_reta.direct_business_net_income),
        }
    if backend == "c":
        api.free()
    return result
