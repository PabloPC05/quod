from __future__ import annotations

from datetime import date

import pytest

import past_returns as past
import bridge


def inp(**changes) -> past.PastReturnInput:
    values = {
        "tax_year": 2022,
        "voluntary_deadline": date(2023, 6, 30),
        "review_date": date(2024, 1, 1),
        "declared_tax_cents": 10_000_00,
        "recomputed_tax_cents": 10_000_00,
    }
    values.update(changes)
    return past.PastReturnInput(**values)


def test_no_change():
    assert past.review_past_return(inp()).verdict is past.NO_CHANGE


def test_rectification_refund_exact_cents_and_art_120_3():
    result = past.review_past_return(inp(recomputed_tax_cents=9_876_54))
    assert result.verdict is past.RECTIFICATION_REFUND
    assert result.delta_cents == -12_346
    assert result.total_cost_cents == -12_346
    assert "LGT art. 120.3" in result.legal_references


def test_modality_change_after_deadline_is_locked():
    result = past.review_past_return(
        inp(recomputed_tax_cents=9_000_00, changes_filing_modality=True)
    )
    assert result.verdict is past.MODALITY_LOCKED_OUT_OF_TERM
    assert "LIRPF art. 83.2" in result.legal_references


def test_modality_change_on_deadline_is_not_out_of_term():
    result = past.review_past_return(
        inp(review_date=date(2023, 6, 30), recomputed_tax_cents=9_000_00,
            changes_filing_modality=True)
    )
    assert result.verdict is past.RECTIFICATION_REFUND


def test_prior_requirement_is_outside_article_27():
    result = past.review_past_return(
        inp(recomputed_tax_cents=11_000_00, prior_administrative_requirement=True)
    )
    assert result.verdict is past.OUT_OF_SCOPE_PRIOR_REQUIREMENT
    assert result.surcharge_cents == result.interest_cents == result.total_cost_cents == 0


def test_prescription_day_before_four_year_expiry():
    result = past.review_past_return(inp(review_date=date(2027, 6, 30)))
    assert result.verdict is past.NO_CHANGE
    assert {run.scope for run in result.scope_runs} >= {
        "LgtPrescriptionPeriod", "LgtPrescriptionStartDate"
    }


def test_prescription_on_four_year_expiry_is_prescribed():
    result = past.review_past_return(inp(review_date=date(2027, 7, 1)))
    assert result.verdict is past.PRESCRIBED


def test_prescription_interruption_restarts_four_year_period():
    result = past.review_past_return(
        inp(review_date=date(2028, 1, 1), interruption_date=date(2024, 1, 1))
    )
    assert result.verdict is past.NO_CHANGE
    assert "LgtPrescriptionInterruption" in {run.scope for run in result.scope_runs}


def test_surcharge_three_complete_months_is_four_percent():
    result = past.review_past_return(
        inp(review_date=date(2023, 9, 30), recomputed_tax_cents=11_000_00)
    )
    assert result.verdict is past.REGULARIZATION_EXTEMPORANEOUS
    assert result.surcharge_cents == 40_00
    assert result.interest_cents == 0


def test_surcharge_at_twelve_months_uses_monthly_scale():
    result = past.review_past_return(
        inp(review_date=date(2024, 6, 30), recomputed_tax_cents=11_000_00)
    )
    assert result.surcharge_cents == 130_00
    assert result.interest_cents == 0


def test_surcharge_after_twelve_months_is_fifteen_percent_and_interest():
    result = past.review_past_return(
        inp(review_date=date(2025, 1, 1), recomputed_tax_cents=11_000_00)
    )
    assert result.surcharge_cents == 150_00
    assert result.interest_cents == 2_048
    assert result.total_cost_cents == 117_048
    assert "LgtDefaultInterestAmount" in {run.scope for run in result.scope_runs}


def test_reduction_art_27_5_is_applied_by_catala():
    result = past.review_past_return(
        inp(review_date=date(2023, 9, 30), recomputed_tax_cents=11_000_00,
            surcharge_paid_within_voluntary_period=True,
            tax_paid_within_voluntary_period=True)
    )
    assert result.surcharge_cents == 30_00
    assert "LgtLateFilingSurchargeReduction" in {run.scope for run in result.scope_runs}


def test_review_four_years_aggregates_refunds_and_regularizations():
    result = past.review_past_years(
        [
            inp(recomputed_tax_cents=9_000_00),
            inp(review_date=date(2023, 9, 30), recomputed_tax_cents=11_000_00),
        ]
    )
    assert result.potential_refund_cents == 100_000
    assert result.regularization_cost_cents == 104_000


@pytest.mark.skipif(not bridge.available("lgt_2026"), reason="backend C de Catala no compilado")
@pytest.mark.parametrize(
    "case",
    [
        inp(),
        inp(recomputed_tax_cents=9_000_00),
        inp(recomputed_tax_cents=9_000_00, changes_filing_modality=True),
        inp(recomputed_tax_cents=11_000_00, prior_administrative_requirement=True),
        inp(review_date=date(2027, 7, 1)),
        inp(review_date=date(2028, 1, 1), interruption_date=date(2024, 1, 1)),
        inp(review_date=date(2023, 9, 30), recomputed_tax_cents=11_000_00),
        inp(review_date=date(2024, 6, 30), recomputed_tax_cents=11_000_00),
        inp(review_date=date(2025, 1, 1), recomputed_tax_cents=11_000_00),
    ],
)
def test_python_and_c_backend_have_exact_parity(case):
    python_result = past.review_past_return(case, backend="python")
    c_result = past.review_past_return(case, backend="c")
    assert (
        c_result.verdict,
        c_result.delta_cents,
        c_result.surcharge_cents,
        c_result.interest_cents,
        c_result.total_cost_cents,
    ) == (
        python_result.verdict,
        python_result.delta_cents,
        python_result.surcharge_cents,
        python_result.interest_cents,
        python_result.total_cost_cents,
    )
