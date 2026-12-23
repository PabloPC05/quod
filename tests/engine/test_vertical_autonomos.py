"""Paridad de la cadena vertical de autónomos entre los runtimes Catala Python y C."""

from __future__ import annotations

import pytest

import bridge
import vertical_autonomos as va
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional]
requires_c = pytest.mark.skipif(
    not bridge.available("lgss_2026"), reason="hace falta el backend C compilado (`clerk build`)"
)


CASES = (
    va.AutonomousCase("deduccion-generica-7", net_income_cents=36_000_00),
    va.AutonomousCase("deduccion-generica-3", net_income_cents=36_000_00,
                      reduced_deduction_worker=True, days_registered=100),
    va.AutonomousCase("simplificada-tope-2000", gross_business_income_cents=100_000_00,
                      deductible_business_expenses_cents=0, net_income_before_provisions_cents=100_000_00),
    va.AutonomousCase("simplificada-renuncia-5pct", opts_for_art_26_reduction=True),
    va.AutonomousCase("mod130-retencion-70", withheld_percentage="0.70", withheld_cents=700_00),
    va.AutonomousCase("mod130-bajo-70", withheld_percentage="0.69", withheld_cents=700_00),
    va.AutonomousCase("mod130-sin-retenciones", withheld_percentage="0.00", withheld_cents=0),
    va.AutonomousCase("actividad-rendimiento-bajo", net_income_cents=12_000_00,
                      quarter_net_income_cents=3_000_00),
    va.AutonomousCase("actividad-rendimiento-alto", net_income_cents=60_000_00,
                      quarter_net_income_cents=18_000_00),
)


@requires_backend
@requires_c
@pytest.mark.parametrize("case", CASES, ids=lambda case: case.case_id)
def test_vertical_autonomos_has_exact_cent_parity(case: va.AutonomousCase) -> None:
    python_result = va.assess(case, backend="python")
    c_result = va.assess(case, backend="c")
    assert c_result.values == python_result.values


@requires_backend
@requires_c
def test_vertical_autonomos_covers_expected_edges() -> None:
    general = va.assess(CASES[0], backend="python")
    assert general.values["reta_net_computable_income"] < general.values["reta_computable_income"]
    high = va.assess(CASES[2], backend="python")
    assert high.values["irpf_simplified_expenses"] == 200_000
    exempt = va.assess(CASES[4], backend="python")
    assert exempt.values["mod130_obliged"] is False
    ordinary = va.assess(CASES[6], backend="python")
    assert ordinary.values["mod130_obliged"] is True
    assert va.assess(CASES[1], backend="python").values["reta_generic_deduction"] < general.values["reta_generic_deduction"]
    assert va.assess(CASES[3], backend="python").values["irpf_simplified_expenses"] == 0
    assert "Ss_reta_reduced_quota.SsRetaReducedQuota" in general.unavailable_scopes
