"""Cuotas, recargo y liquidación del régimen general de IVA, en céntimos."""

import os

import pytest
from hypothesis import example, given, strategies as st

import _bridge
import shard_selection

if not shard_selection.includes("iva"):
    pytest.skip("selección de otro shard", allow_module_level=True)

try:
    _bridge.ensure("iva_2026")
except _bridge.TargetUnavailable as error:
    if os.environ.get("QUOD_FUZZ_REQUIRE_TARGET"):
        pytest.fail(str(error), pytrace=False)
    pytest.skip(str(error), allow_module_level=True)

from catala_runtime import Bool, Date, Money, Unit
from iva_2026 import Iva_period_settlement as settlement
from iva_2026 import Iva_retail_surcharge_rate as surcharge
from iva_2026 import Iva_tax_rate as vat

amounts = st.integers(-1_000_000_000, 1_000_000_000)
vat_rates = {"GeneralRate": 2100, "ReducedRate": 1000, "SuperReducedRate": 400, "ZeroRate": 0}
surcharge_rates = {
    "General": 520,
    "GoodsUnderTheArticle91OneRate": 140,
    "GoodsUnderTheArticle91TwoRate": 50,
    "ManufacturedTobacco": 175,
}


def _quota(base, basis_points):
    magnitude = (abs(base) * basis_points + 5000) // 10000
    return -magnitude if base < 0 else magnitude


@given(base=amounts, rate=st.sampled_from(tuple(vat_rates)),
       qualification=st.sampled_from(tuple(vat.IvaOperationQualification.Code)))
@example(base=-1, rate="GeneralRate", qualification=vat.IvaOperationQualification.Code.SubjectAndNotExempt)
@example(base=0, rate="GeneralRate", qualification=vat.IvaOperationQualification.Code.SubjectAndNotExempt)
@example(base=1, rate="GeneralRate", qualification=vat.IvaOperationQualification.Code.SubjectAndNotExempt)
def test_iva_tax_amount(base, rate, qualification):
    result = vat.iva_tax_amount(vat.IvaTaxAmountIn(
        taxable_base_in=Money(base),
        operation_qualification_in=vat.IvaOperationQualification(qualification, Unit()),
        operation_rate_class_in=vat.IvaTaxRateClass(vat.IvaTaxRateClass.Code[rate], Unit()),
        accrual_date_in=Date((2026, 12, 31)),
    ))
    points = vat_rates[rate] if qualification.label == "SubjectAndNotExempt" else 0
    assert int(result.accrued_vat_amount) == _quota(base, points)


@given(base=amounts, rate=st.sampled_from(tuple(surcharge_rates)))
@example(base=-1, rate="General")
@example(base=0, rate="General")
@example(base=1, rate="General")
def test_iva_retail_surcharge(base, rate):
    cls = surcharge.IvaRetailSurchargeRateClass
    result = surcharge.iva_retail_surcharge_amount(surcharge.IvaRetailSurchargeAmountIn(
        rate_class_in=cls(cls.Code[rate], Unit()),
        vat_taxable_base_of_the_operation_in=Money(base),
    ))
    assert int(result.surcharge_amount) == _quota(base, surcharge_rates[rate])


@given(accrued=amounts, deductible=amounts, credit=st.integers(0, 100_000_000),
       opted=st.booleans(), available=st.booleans())
def test_iva_period_settlement(accrued, deductible, credit, opted, available):
    result = settlement.iva_period_settlement(settlement.IvaPeriodSettlementIn(
        accrued_vat_amount_in=Money(accrued),
        deductible_vat_amount_in=Money(deductible),
        pending_compensation_from_previous_periods_in=Money(credit),
        taxpayer_opts_for_refund_in=Bool(opted),
        refund_option_available_in=Bool(available),
    ))
    balance = accrued - deductible
    assert int(result.settlement_result) == balance
    assert int(result.amount_to_pay) == int(result.final_balance_after_compensation) == max(0, balance - credit)
    assert int(result.amount_to_refund) == (max(0, credit - balance) if opted and available else 0)
    carry = credit - balance if balance <= 0 and not (opted and available) else 0
    assert int(result.amount_to_compensate) == carry
