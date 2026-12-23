"""Cadena de autónomos RETA + actividad económica + pagos fraccionados.

Este módulo solo conecta scopes Catala compilados. Las tablas RETA y los tipos de cotización son
hechos de entrada que debe aportar el llamador, tal como declara la cadena legal.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import vertical_catala as vc

LGSS = "lgss_2026"
LIRPF = "lirpf_2026"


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


@dataclass(frozen=True)
class AutonomousCase:
    """Hechos de un ejercicio y entradas presupuestarias para el cálculo Catala."""

    case_id: str
    net_income_cents: int = 36_000_00
    social_security_contributions_cents: int = 3_600_00
    reduced_deduction_worker: bool = False
    days_registered: int = 365
    annual_period_months: int = 12
    gross_business_income_cents: int = 80_000_00
    deductible_business_expenses_cents: int = 20_000_00
    net_income_before_provisions_cents: int = 60_000_00
    opts_for_art_26_reduction: bool = False
    professional_activity: bool = True
    withheld_percentage: str = "0.00"
    withheld_cents: int = 0
    quarter_net_income_cents: int = 10_000_00
    prior_year_net_income_cents: int = 20_000_00


@dataclass(frozen=True)
class AutonomousAssessment:
    case_id: str
    backend: str
    values: dict[str, int | bool]
    unavailable_scopes: tuple[str, ...] = (
        "Ss_reta_contribution.SsRetaContributionBracket",
        "Ss_reta_contribution.SsRetaContributionBase",
        "Ss_reta_contribution.SsRetaMonthlyQuota",
        "Ss_reta_annual_regularisation.SsRetaAnnualRegularisation",
        "Ss_reta_reduced_quota.SsRetaReducedQuota",
    )


def assess(case: AutonomousCase, *, backend: str = "python") -> AutonomousAssessment:
    """Ejecuta la cadena vertical con Catala Python o C y devuelve importes en céntimos."""
    api = _api(backend)
    api.ensure(LGSS)
    api.ensure(LIRPF)
    ss_method = _enum(api, "Ss_reta_computable_income", "SsIncomeEstimationMethod", "DirectEstimation", LGSS)
    raw_reta = api.run(
        "Ss_reta_computable_income", "SsRetaComputableIncome", LGSS,
        net_income=api.money(case.net_income_cents),
        social_security_and_mutual_fund_contributions=api.money(case.social_security_contributions_cents),
        estimation_method=ss_method,
        objective_estimation_prior_net_income=api.money(0),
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
    business = api.run(
        "Business_direct_estimation", "DirectBusinessNetIncome", LIRPF,
        gross_business_income=api.money(case.gross_business_income_cents),
        deductible_business_expenses=api.money(case.deductible_business_expenses_cents),
        simplified_modality_applies=api.boolean(True),
        opts_for_art_26_1_reduction=api.boolean(case.opts_for_art_26_reduction),
    )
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
        voluntary_higher_percentage=api.option(None),
        destines_amounts_to_housing_with_financing=api.boolean(False),
        two_or_more_activities_in_different_ordinals=api.boolean(False),
        employment_income_with_art_88_1_communication=api.boolean(False),
        housing_construction_or_extension=api.boolean(False),
    )
    values: dict[str, int | bool] = {
        "reta_computable_income": _cents(raw_reta.computable_income),
        "reta_generic_deduction": _cents(deduction.deductible_generic_expenses),
        "reta_net_computable_income": _cents(deduction.net_computable_income),
        "reta_monthly_average": _cents(average.monthly_average_net_income),
        "irpf_activity_net_income": _cents(business.direct_business_net_income),
        "irpf_simplified_expenses": _cents(simplified_expenses.provisions_and_hard_to_justify_expenses),
        "mod130_obliged": bool(mod130.installment_obliged),
        "mod130_payment": _cents(mod130.installment_payment),
    }
    if backend == "c":
        api.free()
    return AutonomousAssessment(case.case_id, backend, values)
