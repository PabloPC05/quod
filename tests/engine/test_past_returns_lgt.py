import calendar
from datetime import date

import pytest

import bridge
import modelo100_import
import past_returns


def make_input(**changes):
    values = {
        "tax_year": 2022,
        "voluntary_deadline": date(2023, 6, 30),
        "review_date": date(2024, 1, 1),
        "declared_tax_cents": 1_000_000,
        "recomputed_tax_cents": 1_000_000,
    }
    values.update(changes)
    return past_returns.PastReturnInput(**values)


def test_prescription_and_valid_interruptions_are_decided_by_lgt_scopes():
    assert past_returns.review_past_return(
        make_input(review_date=date(2027, 7, 1))
    ).verdict is past_returns.PRESCRIBED
    interrupted = past_returns.review_past_return(
        make_input(
            review_date=date(2028, 1, 1),
            interruption_dates=(date(2024, 1, 1), date(2025, 2, 1)),
        )
    )
    assert interrupted.verdict is past_returns.NO_CHANGE
    assert "LgtPrescriptionInterruption" in {run.scope for run in interrupted.scope_runs}


def test_act_after_expiry_does_not_revive_prescribed_right():
    result = past_returns.review_past_return(
        make_input(
            review_date=date(2028, 1, 1),
            interruption_date=date(2027, 7, 2),
        )
    )
    assert result.verdict is past_returns.PRESCRIBED


@pytest.mark.parametrize("months", range(1, 13))
def test_article_27_monthly_surcharge_scale(months):
    month_index = 2023 * 12 + 6 - 1 + months
    year, month_zero_based = divmod(month_index, 12)
    month = month_zero_based + 1
    review = date(year, month, min(30, calendar.monthrange(year, month)[1]))
    result = past_returns.review_past_return(
        make_input(review_date=review, recomputed_tax_cents=1_100_000)
    )
    assert result.verdict is past_returns.REGULARIZATION_EXTEMPORANEOUS
    assert result.surcharge_cents == 1_000 * (months + 1)
    assert result.interest_cents == 0


def test_after_twelve_months_applies_fifteen_percent_and_article_26_interest():
    result = past_returns.review_past_return(
        make_input(
            review_date=date(2024, 7, 2),
            recomputed_tax_cents=1_100_000,
        )
    )
    assert result.surcharge_cents == 15_000
    assert result.interest_cents > 0
    assert "LgtDefaultInterestAmount" in {run.scope for run in result.scope_runs}


def test_refund_uses_rectification_and_not_article_27():
    result = past_returns.review_past_return(
        make_input(recomputed_tax_cents=900_000)
    )
    assert result.verdict is past_returns.RECTIFICATION_REFUND
    assert result.delta_cents == -100_000
    assert result.surcharge_cents == result.interest_cents == 0
    assert result.legal_references == ("LGT art. 120.3",)


def test_modelo100_import_recalculates_historic_tax_then_applies_lgt_review():
    imported = modelo100_import.import_to_case(
        modelo100_import.parse_modelo100_json(
            {"casillas": {"0003": "50.000,00", "0013": "3.000,00", "0670": "100,00"}}
        ),
        residence_code="MD",
        exercise=2024,
        birth_date=date(1980, 5, 4),
        withholding_cents=0,
    )
    result = modelo100_import.review_imported_modelo100(
        imported,
        voluntary_deadline=date(2025, 6, 30),
        review_date=date(2025, 9, 30),
        backend="python",
    )
    assert result.verdict is past_returns.REGULARIZATION_EXTEMPORANEOUS
    assert result.delta_cents > 0
    assert result.surcharge_cents > 0


@pytest.mark.skipif(not bridge.available("lgt_2026"), reason="backend C de Catala no compilado")
def test_c_backend_uses_catala_restart_and_prescription_result():
    result = past_returns.review_past_return(
        make_input(
            review_date=date(2028, 1, 1),
            interruption_date=date(2027, 7, 2),
        ), backend="c",
    )
    assert result.verdict is past_returns.PRESCRIBED
