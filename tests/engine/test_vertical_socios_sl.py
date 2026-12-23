"""Paridad Catala Python/C de la cadena experimental sueldo frente a dividendo."""
from __future__ import annotations

from dataclasses import replace

import pytest

import bridge
import vertical_facts
import vertical_socios_sl as socios

pytestmark = [pytest.mark.synthetic_non_decisional]
requires_c = pytest.mark.skipif(not all(bridge.available(p) for p in ("lis_2026", "lsc_2026", "lgss_2026", "lirpf_2026", "ccaa_2026")), reason="hace falta compilar los backends Catala Python y C")


def case(residence: str = "MD", **updates: object) -> socios.SocioSLCase:
    irpf = vertical_facts.synthetic_case()
    irpf = replace(irpf, transmission=None, person=replace(irpf.person, residence=residence))
    base = socios.SocioSLCase(
        irpf_case=irpf,
        annual_profit_before_salary_cents=10_000_000,
        share_capital_cents=300_000,
        legal_reserve_balance_cents=60_000,
        net_assets_cents=10_000_000,
        prior_year_losses_cents=0,
        freely_disposable_reserves_cents=0,
        research_and_development_assets_cents=0,
        participation_share="1/1",
        effective_control_family_holds_half=False,
        effective_control_presumptions_rebutted=False,
        effective_control_admin_proves=False,
        is_director=True,
        remuneration_system_set_in_bylaws=True,
        annual_director_remuneration_maximum_cents=10_000_000,
        net_turnover_previous_period_cents=90_000_000,
        reta_general_table=((0, None, 1_000_00, 5_000_00),),
        reta_reduced_table=((0, None, 1_000_00, 5_000_00),),
        general_regime_minimum_base_cents=1_000_00,
        reta_chosen_base_cents=2_000_00,
        reta_group7_minimum_base_cents=1_000_00,
        reta_contingency_rates=(("CommonContingencies", "0.28", "0.00"), ("CessationOfActivity", "0.08", "0.00")),
    )
    return replace(base, **updates)


@requires_c
@pytest.mark.parametrize("residence", ("MD", "GA"))
def test_socio_unico_100_por_cien_100000_euros_paridad_python_c(residence: str) -> None:
    facts = case(residence)
    py = socios.optimize_salary_vs_dividend(facts, (0, 2_500_000, 5_000_000), backend="python")
    c = socios.optimize_salary_vs_dividend(facts, (0, 2_500_000, 5_000_000), backend="c")
    assert py == c
    assert len(py.rows) == 3
    assert py.optimum_salary_cents in (0, 2_500_000, 5_000_000)
    assert "Laboratorio" in py.warning
    assert all(row["reta_control"] is True for row in py.rows)
    assert all(row["lis_taxable_base"] is not None for row in py.rows)


@requires_c
@pytest.mark.parametrize("updates", (
    {"prior_year_losses_cents": 2_000_000, "net_assets_cents": 200_000},
    {"legal_reserve_balance_cents": 0},
))
def test_reparto_bloqueado_por_lsc_si_hay_perdidas_o_reserva_insuficiente(updates: dict[str, int]) -> None:
    facts = case(**updates)
    py = socios.assess(facts, 0, backend="python")
    c = socios.assess(facts, 0, backend="c")
    assert py == c
    assert py.lsc_blocked
    assert "bloqueado por LSC" in (py.lsc_reason or "")


@requires_c
def test_tipo_is_micropyme_y_general_sale_de_lis_tax_rate() -> None:
    micro = socios.assess(case(net_turnover_previous_period_cents=90_000_000), 0, backend="python")
    general = socios.assess(case(net_turnover_previous_period_cents=150_000_000), 0, backend="python")
    micro_c = socios.assess(case(net_turnover_previous_period_cents=90_000_000), 0, backend="c")
    general_c = socios.assess(case(net_turnover_previous_period_cents=150_000_000), 0, backend="c")
    assert micro == micro_c
    assert general == general_c
    assert micro.values["lis_net_tax"] != general.values["lis_net_tax"]
