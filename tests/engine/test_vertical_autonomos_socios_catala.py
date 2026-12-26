"""Rutas verticales completas contra el puente Catala C."""
from __future__ import annotations

from dataclasses import replace

import pytest

import bridge
import vertical_autonomos as autonomos
import vertical_facts
import vertical_socios_sl as socios

pytestmark = [pytest.mark.synthetic_non_decisional]
PACKAGES = ("lirpf_2026", "ccaa_2026", "lis_2026", "lsc_2026", "lgss_2026", "iva_2026")
requires_c = pytest.mark.skipif(
    not all(bridge.available(package) for package in PACKAGES),
    reason="hace falta compilar los paquetes Catala Python y C",
)


@requires_c
def test_autonomo_cadena_completa_catala_c():
    case = autonomos.AutonomousCase(
        "integrada-autonomo", gross_business_income_cents=3_600_000,
        deductible_business_expenses_cents=700_000,
        net_income_before_provisions_cents=2_900_000,
        quarter_net_income_cents=725_000, prior_year_net_income_cents=2_000_000,
        iva_sales_taxable_base_cents=1_000_000,
        iva_deductible_vat_cents=21_000,
    )
    result = autonomos.evaluate_autonomo(case, backend="c").values
    assert result["irpf_activity_net_income"] == 2_755_000
    assert result["reta_monthly_quota"] > 0
    assert result["mod130_obliged"] is True
    assert result["iva_accrued_quota"] == 210_000
    assert result["iva_303_settlement_result"] == 189_000
    assert result["iva_303_amount_to_pay"] >= 0


@requires_c
def test_socio_sl_cadena_completa_catala_c():
    irpf = vertical_facts.synthetic_case()
    irpf = replace(irpf, transmission=None, person=replace(irpf.person, residence="MD"))
    case = socios.SocioSLCase(
        irpf_case=irpf, annual_profit_before_salary_cents=10_000_000,
        share_capital_cents=300_000, legal_reserve_balance_cents=60_000,
        net_assets_cents=10_000_000, prior_year_losses_cents=0,
        freely_disposable_reserves_cents=0, research_and_development_assets_cents=0,
        participation_share="1/1", effective_control_family_holds_half=False,
        effective_control_presumptions_rebutted=False, effective_control_admin_proves=False,
        is_director=True, remuneration_system_set_in_bylaws=True,
        annual_director_remuneration_maximum_cents=10_000_000,
        net_turnover_previous_period_cents=9_000_000,
        reta_general_table=((0, None, 100_000, 500_000),),
        reta_reduced_table=((0, None, 100_000, 500_000),),
        general_regime_minimum_base_cents=100_000, reta_chosen_base_cents=200_000,
        reta_group7_minimum_base_cents=100_000,
        reta_contingency_rates=(("CommonContingencies", "0.28", "0.00"), ("CessationOfActivity", "0.08", "0.00")),
    )
    result = socios.assess(case, 2_500_000, backend="c")
    assert result.values["lis_taxable_base"] is not None
    assert result.values["lis_net_tax"] is not None
    assert result.values["lsc_distributable_profit"] >= 0
    assert result.values["reta_annual_quota"] > 0
    assert result.values["irpf_total"] is not None
    assert result.values["partner_dividend"] >= 0
