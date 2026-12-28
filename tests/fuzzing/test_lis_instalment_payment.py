"""LIS art. 40, W4-IS-08. Importes en céntimos en las tres propiedades."""

import os

import pytest
from hypothesis import example, given, strategies as st

import _bridge
import shard_selection

if not shard_selection.includes("lis"):
    pytest.skip("selección de otro shard", allow_module_level=True)

try:
    _bridge.ensure("lis_2026")
except _bridge.TargetUnavailable as error:
    if os.environ.get("QUOD_FUZZ_REQUIRE_TARGET"):
        pytest.fail(str(error), pytrace=False)
    pytest.skip(str(error), allow_module_level=True)

from catala_runtime import Bool, Decimal, Money
from lis_2026 import Lis_instalment_payment as lis

amounts = st.integers(-1_000_000_000, 1_000_000_000)


def _percentage(cents, points):
    """Redondeo al céntimo, con los empates alejándose de cero."""
    magnitude = (abs(cents) * points + 50) // 100
    return -magnitude if cents < 0 else magnitude


@given(turnover=amounts, exempt=st.booleans(), opted=st.booleans())
@example(turnover=0, exempt=False, opted=True)
@example(turnover=599_999_999, exempt=False, opted=False)
@example(turnover=600_000_000, exempt=False, opted=False)
@example(turnover=600_000_001, exempt=False, opted=False)
@example(turnover=600_000_001, exempt=True, opted=True)
def test_lis_instalment_obligation(turnover, exempt, opted):
    result = lis.lis_instalment_payment_obligation(lis.LisInstalmentPaymentObligationIn(
        entity_under_article_29_4_or_5_in=Bool(exempt),
        net_turnover_previous_twelve_months_in=Money(turnover),
        period_instalment_option_exercised_in=Bool(opted),
    ))
    compulsory = not exempt and turnover > 600_000_000
    assert bool(result.instalment_payment_required) == (not exempt)
    assert bool(result.period_instalment_modality_compulsory) == compulsory
    assert bool(result.period_instalment_modality_applies) == (not exempt and (opted or compulsory))


@given(gross=amounts, deductions=amounts, withheld=amounts)
@example(gross=25, deductions=0, withheld=0)
@example(gross=0, deductions=0, withheld=25)
def test_lis_prior_period_instalment(gross, deductions, withheld):
    result = lis.lis_prior_period_instalment_payment(lis.LisPriorPeriodInstalmentPaymentIn(
        prior_period_gross_tax_in=Money(gross),
        prior_period_deductions_and_bonuses_in=Money(deductions),
        prior_period_withholdings_and_payments_on_account_in=Money(withheld),
    ))
    assert int(result.instalment_payment_amount) == _percentage(gross - deductions - withheld, 18)


@given(base=amounts, rate=st.integers(0, 100), bonuses=amounts, withheld=amounts, prior=amounts)
def test_lis_period_instalment(base, rate, bonuses, withheld, prior):
    result = lis.lis_period_instalment_payment(lis.LisPeriodInstalmentPaymentIn(
        partial_period_taxable_base_in=Money(base),
        applicable_tax_rate_in=Decimal(rate, 100),
        period_bonuses_in=Money(bonuses),
        withholdings_and_payments_on_account_in=Money(withheld),
        prior_instalments_of_the_period_in=Money(prior),
    ))
    gross = _percentage(base, rate * 5 // 7)
    assert int(result.instalment_payment_amount) == gross - bonuses - withheld - prior
