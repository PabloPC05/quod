from __future__ import annotations

import pytest

import vertical_patrimonio_isd as vertical


@pytest.mark.parametrize("backend", ["python", "c"])
def test_primary_residence_exemption_is_capped_at_300000_euros(backend):
    result = vertical.evaluate_wealth_and_itsgf(
        vertical.WealthCase(assets_cents=0, primary_residence_value_cents=42_000_000,
                            qualifies_as_primary_residence=True), backend=backend)
    assert result.primary_residence_exempt_cents == 30_000_000
    assert result.ip_taxable_base_cents == 12_000_000


@pytest.mark.parametrize("backend", ["python", "c"])
def test_business_exemption_and_asset_valuation_scopes_feed_the_base(backend):
    result = vertical.evaluate_wealth_and_itsgf(
        vertical.WealthCase(
            assets_cents=0,
            cadastral_value_cents=10_000_000,
            administrative_checked_value_cents=12_000_000,
            acquisition_price_value_cents=11_000_000,
            deposits_accrual_balance_cents=5_000_000,
            deposits_last_quarter_average_cents=6_000_000,
            listed_shares_average_price_cents=7_000_000,
            unlisted_shares_theoretical_value_cents=8_000_000,
            unlisted_shares_audited=True,
            business_assets_value_cents=20_000_000,
            business_activity_qualified=True,
            business_activity_income_cents=9_000_000,
            other_income_cents=1_000_000,
        ), backend=backend)
    assert result.real_estate_value_cents == 12_000_000
    assert result.deposits_value_cents == 6_000_000
    assert result.shares_value_cents == 15_000_000
    assert result.business_exempt_cents == 20_000_000
    # 12m real estate + 6m deposits + 15m securities; the qualified business assets are exempt.
    assert result.ip_taxable_base_cents == 33_000_000


@pytest.mark.parametrize("backend", ["python", "c"])
def test_ip_joint_limit_reduces_tax_when_irpf_and_ip_exceed_60_percent(backend):
    result = vertical.evaluate_wealth_and_itsgf(
        vertical.WealthCase(assets_cents=500_000_000, irpf_gross_tax_cents=10_000,
                            irpf_general_base_cents=100_000,
                            regional_ip_tax_bonus_cents=100_000_000), backend=backend)
    assert result.ip_reduction_cents > 0
    assert result.ip_tax_due_cents < result.ip_gross_tax_cents
    assert result.itsgf_tax_due_cents > 0


@pytest.mark.parametrize("backend", ["python", "c"])
def test_itsgf_quota_is_computed_after_joint_limit_and_ip_credit(backend):
    result = vertical.evaluate_wealth_and_itsgf(
        vertical.WealthCase(assets_cents=1_000_000_000, ip_exempt_minimum_cents=70_000_000,
                            irpf_gross_tax_cents=100_000, irpf_general_base_cents=200_000,
                            regional_ip_tax_bonus_cents=1_000_000_000), backend=backend)
    assert result.itsgf_taxable_base_cents == 1_000_000_000
    assert result.itsgf_gross_tax_cents > 0
    assert 0 < result.itsgf_tax_due_cents <= result.itsgf_gross_tax_cents

