from __future__ import annotations

import pytest

import vertical_patrimonio_isd as vertical


@pytest.mark.parametrize("backend", ["python", "c"])
def test_wealth_one_million_below_joint_limit(backend):
    result = vertical.evaluate_wealth_and_itsgf(
        vertical.WealthCase(assets_cents=100_000_000, irpf_gross_tax_cents=1_000_000,
                            irpf_general_base_cents=5_000_000), backend=backend)
    assert result.itsgf_tax_due_cents == 0
    assert result.ip_reduction_cents == 0


@pytest.mark.parametrize("backend", ["python", "c"])
def test_large_wealth_low_income_shield_and_itsgf(backend):
    result = vertical.evaluate_wealth_and_itsgf(
        vertical.WealthCase(assets_cents=500_000_000, irpf_gross_tax_cents=10_000,
                            irpf_general_base_cents=100_000, regional_ip_tax_bonus_cents=10_000_000),
        backend=backend)
    assert result.ip_reduction_cents > 0
    assert result.itsgf_gross_tax_cents > 0
    assert result.itsgf_tax_due_cents > 0


@pytest.mark.parametrize("backend", ["python", "c"])
def test_ip_filing_obligation_by_tax_or_assets_threshold(backend):
    owed = vertical.evaluate_wealth_and_itsgf(vertical.WealthCase(assets_cents=100_000_000), backend=backend)
    threshold = vertical.evaluate_wealth_and_itsgf(
        vertical.WealthCase(assets_cents=200_000_001, regional_ip_tax_bonus_cents=10_000_000), backend=backend)
    assert owed.ip_tax_due_cents > 0 and owed.ip_filing_obligation
    assert threshold.ip_filing_obligation


@pytest.mark.parametrize("backend", ["python", "c"])
def test_donation_madrid_galicia_and_state(backend):
    result = vertical.compare_donation_regions(vertical.DonationCase(20_000_000), backend=backend)
    assert result["madrid"].tax_due_cents < result["galicia"].tax_due_cents
    assert result["madrid"].tax_due_cents < result["state"].tax_due_cents
    assert result["madrid"].bonification_cents > 0


def test_python_and_c_match_each_other_to_the_cent():
    wealth_cases = (
        vertical.WealthCase(assets_cents=100_000_000, irpf_gross_tax_cents=1_000_000,
                            irpf_general_base_cents=5_000_000),
        vertical.WealthCase(assets_cents=500_000_000, irpf_gross_tax_cents=10_000,
                            irpf_general_base_cents=100_000, regional_ip_tax_bonus_cents=10_000_000),
        vertical.WealthCase(assets_cents=200_000_001, regional_ip_tax_bonus_cents=10_000_000),
    )
    for case in wealth_cases:
        assert vertical.evaluate_wealth_and_itsgf(case, "python") == vertical.evaluate_wealth_and_itsgf(case, "c")
    donation = vertical.DonationCase(20_000_000)
    assert vertical.compare_donation_regions(donation, "python") == vertical.compare_donation_regions(donation, "c")
