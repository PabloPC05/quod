"""Tablas oficiales RETA 2026 y paridad de la cadena completa Catala Python/C."""

from __future__ import annotations

import pytest

import bridge
import vertical_autonomos as va
from vertical_support import requires_backend

requires_c = pytest.mark.skipif(
    not bridge.available("lgss_2026"), reason="hace falta el backend C compilado (`clerk build`)"
)


ALL_ROWS = va.OFFICIAL_RETA_2026_REDUCED_TABLE + va.OFFICIAL_RETA_2026_GENERAL_TABLE
EXPECTED_MINIMUM_QUOTAS_CENTS = (
    20_588, 22_647, 26_765,
    29_956, 30_265, 30_265, 36_029, 38_088, 40_147,
    42_721, 45_294, 47_868, 50_441, 54_559, 60_735,
)


def case_in_bracket(index: int, **kwargs) -> va.AutonomousCase:
    row = ALL_ROWS[index]
    floor = max(0, row.floor_cents)
    target_monthly = floor if row.ceiling_cents == floor else (floor + (row.ceiling_cents or floor + 100_000)) // 2
    # Under normal estimation, RETA net income is the business net minus its 7% generic expense
    # deduction. Search nearby cents to avoid relying on an intermediate rounding assumption.
    gross = round(target_monthly * 12 / 0.93)
    return va.AutonomousCase(
        f"reta2026-{index + 1}", estimation_method="normal", social_security_contributions_cents=0,
        gross_business_income_cents=gross, deductible_business_expenses_cents=0, **kwargs,
    )


@requires_backend
@requires_c
@pytest.mark.parametrize("index", range(15))
def test_official_2026_minimum_quota_and_python_c_parity(index: int) -> None:
    case = case_in_bracket(index)
    python = va.evaluate_autonomo(case, backend="python").values
    c = va.evaluate_autonomo(case, backend="c").values
    assert python == c
    assert python["reta_contribution_base"] == ALL_ROWS[index].minimum_base_cents
    assert python["reta_monthly_quota"] == EXPECTED_MINIMUM_QUOTAS_CENTS[index]
    if ALL_ROWS[index].maximum_base_cents != ALL_ROWS[index].minimum_base_cents:
        maximum_case = case_in_bracket(index, chosen_base_cents=ALL_ROWS[index].maximum_base_cents)
        maximum = va.evaluate_autonomo(maximum_case, backend="python").values
        maximum_c = va.evaluate_autonomo(maximum_case, backend="c").values
        expected_maximum_quota = round(ALL_ROWS[index].maximum_base_cents * 0.315)
        assert maximum == maximum_c
        assert maximum["reta_contribution_base"] == ALL_ROWS[index].maximum_base_cents
        assert maximum["reta_monthly_quota"] == expected_maximum_quota


@requires_backend
@requires_c
def test_annual_regularisation_assesses_underpayment_and_overpayment() -> None:
    case = case_in_bracket(8, provisional_contribution_base_cents=90_000,
                           provisional_monthly_quota_cents=20_000)
    due = va.evaluate_autonomo(case).values
    assert due["reta_amount_due"] > 0
    assert due["reta_refund_due"] == 0

    refund_case = case_in_bracket(8, provisional_contribution_base_cents=250_000,
                                  provisional_monthly_quota_cents=70_000)
    refund = va.evaluate_autonomo(refund_case).values
    assert refund["reta_refund_due"] > 0
    assert refund["reta_amount_due"] == 0


@requires_backend
@requires_c
def test_reduced_quota_and_full_autonomo_integration() -> None:
    flat = va.evaluate_autonomo(va.AutonomousCase(
        "tarifa-plana-mei", reduced_quota_eligible=True,
    )).values
    assert flat["reta_monthly_quota"] == 8_856

    integrated = va.evaluate_autonomo(case_in_bracket(9)).values
    assert integrated["irpf_activity_net_income"] > 0
    assert integrated["mod130_payment"] >= 0
    assert integrated["iva_accrued_quota"] > 0
    assert integrated["iva_303_settlement_result"] >= 0
    assert integrated["reta_monthly_quota"] == EXPECTED_MINIMUM_QUOTAS_CENTS[9]
