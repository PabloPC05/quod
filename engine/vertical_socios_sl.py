"""Cadena vertical experimental para comparar sueldo y dividendo de una SL.

La lógica tributaria y mercantil se ejecuta en scopes Catala. Este archivo solo prepara hechos,
conecta sus salidas y calcula flujos de caja aritméticos para el comparador.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import date
from typing import Any

import vertical_catala as vc
import vertical_irpf
from vertical_facts import Case, Compensation

LIS, LSC, LGSS = "lis_2026", "lsc_2026", "lgss_2026"


@dataclass(frozen=True)
class SocioSLCase:
    """Hechos aportados para una sociedad y un socio; importes monetarios en céntimos."""
    irpf_case: Case
    annual_profit_before_salary_cents: int
    share_capital_cents: int
    legal_reserve_balance_cents: int
    net_assets_cents: int
    prior_year_losses_cents: int
    freely_disposable_reserves_cents: int
    research_and_development_assets_cents: int
    participation_share: str
    effective_control_family_holds_half: bool
    effective_control_presumptions_rebutted: bool
    effective_control_admin_proves: bool
    is_director: bool
    remuneration_system_set_in_bylaws: bool
    annual_director_remuneration_maximum_cents: int
    net_turnover_previous_period_cents: int
    entity_meets_article_101: bool = False
    entity_is_newly_created: bool = False
    positive_base_period_ordinal: int = 0
    entity_is_asset_holding: bool = False
    company_is_sl: bool = True
    tax_period_start: date = date(2026, 1, 1)
    tax_period_end: date = date(2026, 12, 31)
    # Tabla y tipos oficiales de RETA son datos del llamador (no constantes Python).
    reta_general_table: tuple[tuple[int, int | None, int, int], ...] = ()
    reta_reduced_table: tuple[tuple[int, int | None, int, int], ...] = ()
    general_regime_minimum_base_cents: int = 0
    reta_chosen_base_cents: int = 0
    reta_group7_minimum_base_cents: int = 0
    reta_days_registered: int = 365
    reta_contingency_rates: tuple[tuple[str, str, str], ...] = ()
    presumptions_rebutted: bool = False
    presumptions_family_holds_half: bool = False


@dataclass(frozen=True)
class SocioSLAssessment:
    salary_cents: int
    dividend_cents: int
    values: dict[str, int | bool | str | None]
    lsc_blocked: bool
    lsc_reason: str | None
    notes: tuple[str, ...]


def _enum(module: str, name: str, label: str, package: str) -> Any:
    return vc.enum(getattr(vc.module(module, package), name), label)


def _fraction(value: str) -> Any:
    return vc.decimal(value)


def _structure(module: str, name: str, package: str, **fields: Any) -> Any:
    if hasattr(vc, "structure"):
        return vc.structure(module, name, package, **fields)
    return getattr(vc.module(module, package), name)(**fields)


def _nested_money(result: Any, output: str, package: str, field_index: int = 1) -> int | None:
    """Lee una salida optional<money>; hace explícita la layout que bridge documenta para C."""
    if not hasattr(vc, "structure"):
        value = getattr(getattr(result, output), "gross_tax", None)
        if value is None:
            value = getattr(getattr(result, output), "net_tax", None)
        value = None if value is None else value.value
        return None if value is None else int(value)
    import ctypes
    import bridge
    outcome = getattr(result, output)
    pointer = ctypes.c_void_p.from_address(outcome.pointer + field_index * ctypes.sizeof(ctypes.c_void_p)).value
    if not pointer:
        return None
    # Catala 1.3.2 optional: { is_present, value }; value is a pointer to a Money.
    class Option(ctypes.Structure):
        _fields_ = [("is_present", ctypes.c_int), ("value", ctypes.c_void_p)]
    optional = Option.from_address(pointer)
    if not optional.is_present or not optional.value:
        return None
    return int(bridge._read("money", int(optional.value), package))


def _nested_struct_money(result: Any, output: str, package: str, outer_index: int = 1, inner_index: int = 1) -> int | None:
    """Lee amounts.taxable_base tras el bloque optional de LisTaxableBaseOutcome."""
    if not hasattr(vc, "structure"):
        amounts = getattr(getattr(result, output), "amounts").value
        return None if amounts is None else int(amounts.taxable_base)
    import ctypes
    import bridge
    outer = getattr(result, output)
    option_ptr = ctypes.c_void_p.from_address(outer.pointer + outer_index * ctypes.sizeof(ctypes.c_void_p)).value
    if not option_ptr:
        return None
    class Option(ctypes.Structure):
        _fields_ = [("is_present", ctypes.c_int), ("value", ctypes.c_void_p)]
    option = Option.from_address(option_ptr)
    if not option.is_present or not option.value:
        return None
    money_ptr = ctypes.c_void_p.from_address(int(option.value) + inner_index * ctypes.sizeof(ctypes.c_void_p)).value
    return None if not money_ptr else int(bridge._read("money", int(money_ptr), package))


def assess(case: SocioSLCase, salary_cents: int, *, backend: Any = vc) -> SocioSLAssessment:
    """Ejecuta RETA, IS, LSC y el IRPF del socio para un sueldo candidato."""
    global vc
    if salary_cents < 0 or salary_cents > case.annual_profit_before_salary_cents:
        raise ValueError("el sueldo debe estar entre cero y el beneficio previo a su deducción")
    if backend is not vc and backend != "python":
        import bridge
        if backend == "c":
            backend = bridge
        if backend is not bridge:
            raise ValueError("backend debe ser vertical_catala, bridge o 'c'")
        previous = vc
        vc = bridge
        try:
            with bridge.as_backend():
                return assess(case, salary_cents, backend=vc)
        finally:
            vc = previous

    # Control efectivo, rendimiento computable, tramo, base elegida y cuota mensual: cada salida
    # procede del scope indicado en la metadata del módulo LGSS.
    control = vc.run("Ss_autonomo_societario", "SsCorporateAutonomoControlTest", LGSS,
        capital_share=_fraction(case.participation_share),
        performs_direction_and_management_functions=vc.boolean(case.is_director),
        family_holds_at_least_half_of_the_capital=vc.boolean(case.effective_control_family_holds_half),
        presumptions_rebutted=vc.boolean(case.effective_control_presumptions_rebutted),
        administration_proves_effective_control=vc.boolean(case.effective_control_admin_proves))
    corp_income = vc.run("Ss_autonomo_societario", "SsCorporateAutonomoComputableIncome", LGSS,
        capital_share=_fraction(case.participation_share), is_director=vc.boolean(case.is_director),
        equity_profit_distributions=vc.money(0), work_income_from_the_entity=vc.money(salary_cents))
    raw_reta = vc.run("Ss_reta_computable_income", "SsRetaComputableIncome", LGSS,
        net_income=corp_income.computable_income, social_security_and_mutual_fund_contributions=vc.money(0),
        estimation_method=_enum("Ss_reta_computable_income", "SsIncomeEstimationMethod", "DirectEstimation", LGSS),
        objective_estimation_prior_net_income=vc.money(0), agricultural_forestry_or_livestock_minimisation=vc.money(0),
        agricultural_forestry_or_livestock_activity=vc.boolean(False), income_imputed_by_entity_in_income_attribution=vc.boolean(False))
    generic = vc.run("Ss_reta_computable_income", "SsRetaGenericExpenseDeduction", LGSS,
        computable_income=raw_reta.computable_income, autonomous_worker_under_article_305_2_b_or_e=control.compulsorily_included_in_reta,
        days_registered_in_special_regime=vc.integer(case.reta_days_registered))
    average = vc.run("Ss_reta_computable_income", "SsRetaMonthlyAverageIncome", LGSS,
        annual_net_computable_income=generic.net_computable_income, months_of_the_regularised_period=vc.integer(12))
    lgss = vc.module("Ss_reta_contribution", LGSS)
    def brackets(rows: tuple[tuple[int, int | None, int, int], ...]) -> Any:
        return vc.array([_structure("Ss_reta_contribution", "SsRetaBracket", LGSS, bracket_floor=vc.money(lo), bracket_ceiling=vc.option(None if hi is None else vc.money(hi)),
            minimum_contribution_base=vc.money(minimum), maximum_contribution_base=vc.money(maximum)) for lo, hi, minimum, maximum in rows])
    # Keep these arrays alive: Catala may return the selected input structure by reference.
    general_brackets = brackets(case.reta_general_table)
    reduced_brackets = brackets(case.reta_reduced_table)
    reta_bracket = vc.run("Ss_reta_contribution", "SsRetaContributionBracket", LGSS,
        monthly_average_net_income=average.monthly_average_net_income,
        general_table_brackets=general_brackets, reduced_table_brackets=reduced_brackets,
        general_regime_minimum_contribution_base=vc.money(case.general_regime_minimum_base_cents))
    reta_base = vc.run("Ss_reta_contribution", "SsRetaContributionBase", LGSS,
        chosen_contribution_base=vc.money(case.reta_chosen_base_cents), applicable_bracket=reta_bracket.applicable_bracket,
        general_regime_group_7_minimum_base=vc.money(case.reta_group7_minimum_base_cents),
        first_general_table_bracket_minimum_base=vc.money(case.reta_general_table[0][2] if case.reta_general_table else 0),
        autonomous_worker_under_article_305_2_b_e_or_k=control.compulsorily_included_in_reta,
        days_registered_in_special_regime=vc.integer(case.reta_days_registered), ex_officio_registration=vc.boolean(False))
    ss_rates = vc.module("Ss_contribution_quota", LGSS)
    rates = [_structure("Ss_contribution_quota", "SsContingencyRate", LGSS, contingency=_enum("Ss_contribution_quota", "SsSocialSecurityContingency", name, LGSS),
        employer_rate=_fraction(employer), employee_rate=_fraction(employee), applies_to_overtime_remuneration=vc.boolean(False))
        for name, employer, employee in case.reta_contingency_rates]
    quota = vc.run("Ss_reta_contribution", "SsRetaMonthlyQuota", LGSS,
        contribution_base=reta_base.contribution_base, contingency_rates=vc.array(rates))
    annual_reta = int(quota.monthly_quota) * 12 if control.compulsorily_included_in_reta.value else 0

    # La deducción del sueldo afecta al resultado contable. Las certificaciones expresan los hechos
    # aportados; la base/tipo/cuotas siguen siendo exclusivamente scopes LIS.
    adjusted_result = case.annual_profit_before_salary_cents - salary_cents
    lis_base = vc.run("Lis_taxable_base", "LisTaxableBase", LIS,
        accounting_result=vc.money(adjusted_result), tax_adjustments=vc.array([]),
        adjustments_certification=_enum("Lis_taxable_base", "LisAdjustmentsCertification", "AdjustmentsCertifiedComplete", LIS),
        prior_period_loss_offset=vc.money(0), loss_offset_limit_certification=_enum("Lis_taxable_base", "LisLossOffsetLimitCertification", "LossOffsetLimitCertified", LIS))
    lis_rate = vc.run("Lis_tax_rate", "LisTaxRate", LIS, net_turnover_previous_period=vc.money(case.net_turnover_previous_period_cents),
        entity_meets_article_101=vc.boolean(case.entity_meets_article_101), entity_is_newly_created=vc.boolean(case.entity_is_newly_created),
        positive_base_period_ordinal_as_new_entity=vc.integer(case.positive_base_period_ordinal), entity_is_asset_holding_entity=vc.boolean(case.entity_is_asset_holding),
        tax_period_days=vc.integer((case.tax_period_end-case.tax_period_start).days+1))
    common = dict(accounting_result=vc.money(adjusted_result), tax_adjustments=vc.array([]),
        adjustments_certification=_enum("Lis_taxable_base", "LisAdjustmentsCertification", "AdjustmentsCertifiedComplete", LIS),
        prior_period_loss_offset=vc.money(0), loss_offset_limit_certification=_enum("Lis_taxable_base", "LisLossOffsetLimitCertification", "LossOffsetLimitCertified", LIS),
        net_turnover_previous_period=vc.money(case.net_turnover_previous_period_cents), entity_meets_article_101=vc.boolean(case.entity_meets_article_101),
        entity_is_newly_created=vc.boolean(case.entity_is_newly_created), positive_base_period_ordinal_as_new_entity=vc.integer(case.positive_base_period_ordinal),
        entity_is_asset_holding_entity=vc.boolean(case.entity_is_asset_holding), tax_period_days=vc.integer((case.tax_period_end-case.tax_period_start).days+1),
        entity_applies_article_105=vc.boolean(False))
    gross = vc.run("Lis_gross_tax", "LisGrossTax", LIS, **common)
    net = vc.run("Lis_net_tax", "LisNetTax", LIS, **common,
        net_tax_adjustments_certification=_enum("Lis_net_tax", "LisNetTaxAdjustmentsCertification", "NetTaxAdjustmentsCertifiedNil", LIS),
        entity_subject_to_article_30_bis=vc.boolean(False))
    taxable_base_cents = _nested_struct_money(lis_base, "outcome", LIS)
    gross_cents = _nested_money(gross, "outcome", LIS)
    net_cents = _nested_money(net, "outcome", LIS)

    after_tax_profit = adjusted_result - (net_cents if net_cents is not None else 0)
    reserve = vc.run("Lsc_legal_reserve", "LscLegalReserveEndowment", LSC,
        profit_of_the_year=vc.money(max(0, after_tax_profit)), share_capital=vc.money(case.share_capital_cents), legal_reserve_balance=vc.money(case.legal_reserve_balance_cents))
    div_limit = vc.run("Lsc_dividend_distribution", "LscDividendDistributionLimit", LSC,
        profit_of_the_year=vc.money(max(0, after_tax_profit)), freely_disposable_reserves=vc.money(case.freely_disposable_reserves_cents),
        legal_reserve_endowment=reserve.legal_reserve_endowment, net_assets=vc.money(case.net_assets_cents), share_capital=vc.money(case.share_capital_cents),
        prior_years_losses=vc.money(case.prior_year_losses_cents), profit_directly_recognised_in_net_assets=vc.money(0))
    rd_limit = vc.run("Lsc_dividend_distribution", "LscResearchAndDevelopmentDistributionLimit", LSC,
        research_and_development_assets=vc.money(case.research_and_development_assets_cents), available_reserves=vc.money(case.freely_disposable_reserves_cents))
    requested_distribution = max(0, after_tax_profit) + case.freely_disposable_reserves_cents
    blocked = (int(rd_limit.distribution_permitted.value) is False or
               requested_distribution > int(div_limit.distributable_profit))
    dividend = 0 if blocked else int(div_limit.distributable_profit)
    partner = vc.run("Lsc_dividend_distribution", "LscDividendDistribution", LSC,
        distributed_amount=vc.money(dividend), is_limited_liability_company=vc.boolean(case.company_is_sl),
        partner_share_in_share_capital=_fraction(case.participation_share), partner_paid_in_share=_fraction(case.participation_share))
    lsc_remuneration = vc.run("Lsc_director_remuneration", "LscDirectorRemunerationRegime", LSC,
        remuneration_system_set_in_bylaws=vc.boolean(case.remuneration_system_set_in_bylaws))
    director_item = _structure("Lsc_director_remuneration", "LscDirectorRemunerationItem", LSC,
        concept=_enum("Lsc_director_remuneration", "LscDirectorRemunerationConcept", "FixedAllowance", LSC), amount=vc.money(salary_cents))
    lsc_maximum = vc.run("Lsc_director_remuneration", "LscDirectorRemunerationMaximum", LSC,
        annual_maximum_approved_by_general_meeting=vc.money(case.annual_director_remuneration_maximum_cents),
        directors_remuneration=vc.array([director_item]))
    remuneration_ok = (not case.is_director or (not bool(lsc_remuneration.office_is_gratuitous.value)
        and bool(lsc_maximum.remuneration_within_approved_maximum.value)))

    # El art. 308.1.c) incluye también los dividendos computables para el umbral del 33 % (25 % si
    # administra). Recalcular desde el scope societario después de conocer el reparto evita omitirlos.
    corp_income = vc.run("Ss_autonomo_societario", "SsCorporateAutonomoComputableIncome", LGSS,
        capital_share=_fraction(case.participation_share), is_director=vc.boolean(case.is_director),
        equity_profit_distributions=vc.money(int(partner.partner_dividend)), work_income_from_the_entity=vc.money(salary_cents))
    raw_reta = vc.run("Ss_reta_computable_income", "SsRetaComputableIncome", LGSS,
        net_income=corp_income.computable_income, social_security_and_mutual_fund_contributions=vc.money(0),
        estimation_method=_enum("Ss_reta_computable_income", "SsIncomeEstimationMethod", "DirectEstimation", LGSS),
        objective_estimation_prior_net_income=vc.money(0), agricultural_forestry_or_livestock_minimisation=vc.money(0),
        agricultural_forestry_or_livestock_activity=vc.boolean(False), income_imputed_by_entity_in_income_attribution=vc.boolean(False))
    generic = vc.run("Ss_reta_computable_income", "SsRetaGenericExpenseDeduction", LGSS,
        computable_income=raw_reta.computable_income, autonomous_worker_under_article_305_2_b_or_e=control.compulsorily_included_in_reta,
        days_registered_in_special_regime=vc.integer(case.reta_days_registered))
    average = vc.run("Ss_reta_computable_income", "SsRetaMonthlyAverageIncome", LGSS,
        annual_net_computable_income=generic.net_computable_income, months_of_the_regularised_period=vc.integer(12))
    reta_bracket = vc.run("Ss_reta_contribution", "SsRetaContributionBracket", LGSS,
        monthly_average_net_income=average.monthly_average_net_income, general_table_brackets=general_brackets,
        reduced_table_brackets=reduced_brackets, general_regime_minimum_contribution_base=vc.money(case.general_regime_minimum_base_cents))
    reta_base = vc.run("Ss_reta_contribution", "SsRetaContributionBase", LGSS,
        chosen_contribution_base=vc.money(case.reta_chosen_base_cents), applicable_bracket=reta_bracket.applicable_bracket,
        general_regime_group_7_minimum_base=vc.money(case.reta_group7_minimum_base_cents),
        first_general_table_bracket_minimum_base=vc.money(case.reta_general_table[0][2] if case.reta_general_table else 0),
        autonomous_worker_under_article_305_2_b_e_or_k=control.compulsorily_included_in_reta,
        days_registered_in_special_regime=vc.integer(case.reta_days_registered), ex_officio_registration=vc.boolean(False))
    quota = vc.run("Ss_reta_contribution", "SsRetaMonthlyQuota", LGSS,
        contribution_base=reta_base.contribution_base, contingency_rates=vc.array(rates))
    annual_reta = int(quota.monthly_quota) * 12 if control.compulsorily_included_in_reta.value else 0

    # IRPF se vuelve a ejecutar con los hechos reales del sueldo/dividendo del candidato.
    c = case.irpf_case
    compensation = Compensation(contract_kind="administrador" if case.is_director else "laboral", functions="trabajo y dirección acreditados",
        exclusive=True, work_performed=True, accrual_date=date(c.exercise,12,31), exigibility_date=date(c.exercise,12,31), payment_date=date(c.exercise,12,31),
        gross_cents=salary_cents, withholding_cents=0, social_security_cents=annual_reta)
    income_case = replace(c, compensation=compensation, movable_capital_income_cents=int(partner.partner_dividend))
    if backend is vc and hasattr(vc, "as_backend"):
        # Mantener el IRPF personal en el mismo puente C que LIS, LSC y LGSS.
        with vc.as_backend():
            irpf = vertical_irpf.assess(income_case)
    else:
        irpf = vertical_irpf.assess(income_case)
    irpf_tax = irpf.value("modelo100_total_net_tax_liability") or 0
    values: dict[str, int | bool | str | None] = {
        "reta_control": bool(control.compulsorily_included_in_reta.value), "reta_computable_income": int(corp_income.computable_income),
        "reta_monthly_quota": int(quota.monthly_quota), "reta_annual_quota": annual_reta,
        "lis_taxable_base": taxable_base_cents,
        "lis_tax_rate": str(lis_rate.single_tax_rate.to_json()), "lis_gross_tax": gross_cents,
        "lis_net_tax": net_cents, "lsc_distributable_profit": int(div_limit.distributable_profit),
        "lsc_distribution_permitted": bool(rd_limit.distribution_permitted.value), "partner_dividend": int(partner.partner_dividend),
        "lsc_office_gratuitous": bool(lsc_remuneration.office_is_gratuitous.value),
        "lsc_remuneration_within_maximum": bool(lsc_maximum.remuneration_within_approved_maximum.value),
        "irpf_total": irpf_tax,
    }
    notes = ("Laboratorio: IS/LSC/LGSS no están cubiertos como validado_aeat.",)
    blocked = blocked or not remuneration_ok
    reason = ("bloqueado por LSC: la remuneración estatutaria es gratuita o supera el máximo aprobado"
              if not remuneration_ok else "bloqueado por LSC: el reparto excede el beneficio distribuible o no cumple la disponibilidad de reservas para I+D"
              if blocked else None)
    return SocioSLAssessment(salary_cents, dividend, values, blocked, reason, notes)


@dataclass(frozen=True)
class SalaryDividendComparison:
    optimum_salary_cents: int | None
    optimum_net_cash_cents: int | None
    rows: tuple[dict[str, int | bool | str | None], ...]
    warning: str = "Laboratorio: IS/LSC/LGSS no están cubiertos como validado_aeat."


def optimize_salary_vs_dividend(case: SocioSLCase, salary_grid_cents: tuple[int, ...] | list[int], *, backend: Any = vc) -> SalaryDividendComparison:
    """Evalúa cada sueldo factible con scopes Catala y devuelve tabla y máximo neto.»"""
    rows = []
    for salary in salary_grid_cents:
        result = assess(case, int(salary), backend=backend)
        r = dict(result.values)
        r.update(salary_cents=int(salary), dividend_cents=result.dividend_cents, lsc_blocked=result.lsc_blocked)
        # Neto del socio: salario y dividendo recibidos menos RETA e IRPF personal; IS queda
        # incluido como carga combinada, sin confundirlo con caja personal.
        r["combined_tax_cents"] = (r.get("lis_net_tax") or 0) + (r.get("reta_annual_quota") or 0) + (r.get("irpf_total") or 0)
        r["partner_net_cash_cents"] = int(salary) + result.dividend_cents - (r.get("reta_annual_quota") or 0) - (r.get("irpf_total") or 0)
        rows.append(r)
    feasible = [row for row in rows if not row["lsc_blocked"]]
    optimum = max(feasible, key=lambda row: row["partner_net_cash_cents"]) if feasible else None
    return SalaryDividendComparison(None if optimum is None else int(optimum["salary_cents"]),
        None if optimum is None else int(optimum["partner_net_cash_cents"]), tuple(rows))
