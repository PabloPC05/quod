"""Paridad Catala Python/C y fronteras funcionales de la cadena autónomos."""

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
    va.AutonomousCase("reta-tramo-1", gross_business_income_cents=8_000_00, applicable_bracket_index=1),
    va.AutonomousCase("reta-tramo-2", gross_business_income_cents=18_000_00, applicable_bracket_index=2),
    va.AutonomousCase("reta-tramo-alto", gross_business_income_cents=60_000_00, applicable_bracket_index=2),
    va.AutonomousCase("tarifa-plana-ano-1", reduced_quota_eligible=True,
                      registration_date=(2026, 1, 1), reference_date=(2026, 12, 31)),
    va.AutonomousCase("tarifa-plana-ano-2-bajo-smi", reduced_quota_eligible=True,
                      registration_date=(2025, 1, 1), reference_date=(2026, 6, 30),
                      gross_business_income_cents=8_000_00, applicable_bracket_index=1),
    va.AutonomousCase("tarifa-plana-ano-2-sobre-smi", reduced_quota_eligible=True,
                      registration_date=(2025, 1, 1), reference_date=(2026, 6, 30),
                      gross_business_income_cents=60_000_00,
                      prior_natural_year_income_below_interprofessional_wage=False,
                      applicable_bracket_index=2, months_of_second_period_affected_by_reduction=1),
    va.AutonomousCase("regularizacion-ingreso", gross_business_income_cents=60_000_00,
                      provisional_contribution_base_cents=950_000,
                      provisional_monthly_quota_cents=100_000, applicable_bracket_index=2),
    va.AutonomousCase("regularizacion-devolucion", gross_business_income_cents=8_000_00,
                      provisional_contribution_base_cents=1_000_000,
                      provisional_monthly_quota_cents=400_000, applicable_bracket_index=1),
    va.AutonomousCase("mod130-retencion-70", withheld_percentage="0.70", withheld_cents=700_00),
    va.AutonomousCase("mod130-sin-retenciones", withheld_percentage="0.00", withheld_cents=0),
)


@requires_backend
@requires_c
@pytest.mark.parametrize("case", CASES, ids=lambda case: case.case_id)
def test_vertical_autonomos_has_exact_cent_parity(case: va.AutonomousCase) -> None:
    assert va.evaluate_autonomo(case, backend="c").values == va.evaluate_autonomo(case, backend="python").values


@requires_backend
@requires_c
def test_vertical_autonomos_edges() -> None:
    low, middle, high = (va.evaluate_autonomo(case).values for case in CASES[:3])
    assert low["reta_reduced_table_applies"] is True
    assert middle["reta_reduced_table_applies"] is False
    assert high["reta_contribution_base"] >= middle["reta_contribution_base"]

    first, second_under, second_over = (va.evaluate_autonomo(case).values for case in CASES[3:6])
    assert first["reta_monthly_quota"] == 8_000
    assert second_under["reta_monthly_quota"] == 8_000
    assert second_over["reta_monthly_quota"] == 0
    assert second_over["reta_reduced_quota_regularisation_applies"] is True

    due = va.evaluate_autonomo(CASES[6]).values
    refund = va.evaluate_autonomo(CASES[7]).values
    assert due["reta_amount_due"] > 0 and due["reta_refund_due"] == 0
    assert refund["reta_refund_due"] > 0 and refund["reta_amount_due"] == 0

    assert va.evaluate_autonomo(CASES[8]).values["mod130_obliged"] is False
    assert va.evaluate_autonomo(CASES[9]).values["mod130_obliged"] is True


@requires_backend
@requires_c
def test_base_min_vs_max_compares_quota_and_deductible_activity_effect() -> None:
    compared = va.compare_reta_base_min_vs_max(CASES[2])
    assert compared["min"]["chosen_base"] < compared["max"]["chosen_base"]
    assert compared["min"]["annual_reta_quota"] < compared["max"]["annual_reta_quota"]
    assert compared["min"]["deductible_activity_expense"] == compared["min"]["annual_reta_quota"]
    assert compared["max"]["irpf_activity_net_income_after_reta_deduction"] < compared["min"]["irpf_activity_net_income_after_reta_deduction"]
    assert va.compare_reta_base_min_vs_max(CASES[2], backend="c") == va.compare_reta_base_min_vs_max(CASES[2], backend="python")
