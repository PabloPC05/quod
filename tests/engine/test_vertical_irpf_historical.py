from __future__ import annotations

import pytest

from vertical_irpf_historical import compare_historical_years, evaluate_historical_irpf


YEARS = (2022, 2023, 2024, 2025)
PRESCRIPTION = {
    2022: "2027-06-30",
    2023: "2028-07-01",
    2024: "2029-06-30",
    2025: "2030-06-30",
}


@pytest.mark.parametrize("year", YEARS)
@pytest.mark.parametrize("residence", ("GA", "MA"))
@pytest.mark.parametrize(
    "case",
    (
        {"gross_employment_cents": 1_600_000},
        {"savings_income_cents": 35_000_000},
        {"gross_employment_cents": 3_000_000},
    ),
)
def test_historical_irpf_python_c_parity(year, residence, case):
    facts = {**case, "residence": residence}
    python = evaluate_historical_irpf(year, facts, backend="python")
    c = evaluate_historical_irpf(year, facts, backend="c")
    assert {k: v for k, v in python.items() if k != "backend"} == {
        k: v for k, v in c.items() if k != "backend"
    }
    assert python["prescription_date"] == PRESCRIPTION[year]
    assert python["total_tax_cents"] >= 0


@pytest.mark.parametrize("year", YEARS)
def test_state_only_historical_case(year):
    result = evaluate_historical_irpf(year, {"residence": "STATE", "gross_employment_cents": 3_000_000})
    assert result["regional_general_tax_cents"] is None
    assert result["regional_savings_tax_cents"] is None


def test_compare_historical_years_returns_each_annual_result():
    results = compare_historical_years({"residence": "MA", "gross_employment_cents": 1_600_000})
    assert tuple(result["tax_year"] for result in results) == YEARS
    assert tuple(result["prescription_date"] for result in results) == tuple(PRESCRIPTION[y] for y in YEARS)
    assert len({result["total_tax_cents"] for result in results}) > 1


@pytest.mark.parametrize("year, marginal_rate_cents_per_euro", ((2022, 13), (2023, 14), (2024, 14), (2025, 15)))
def test_savings_marginal_rate_above_300000(year, marginal_rate_cents_per_euro):
    at_300k = evaluate_historical_irpf(year, {"residence": "STATE", "savings_income_cents": 30_000_000})
    at_350k = evaluate_historical_irpf(year, {"residence": "STATE", "savings_income_cents": 35_000_000})
    assert at_350k["state_savings_tax_cents"] - at_300k["state_savings_tax_cents"] == (
        50_000 * marginal_rate_cents_per_euro
    )


@pytest.mark.parametrize("year", (2024, 2025))
@pytest.mark.parametrize("residence", ("AN", "CT", "CV"))
@pytest.mark.parametrize("income_cents", (3_000_000, 6_500_000))
def test_new_regional_irpf_scopes_python_c_parity(year, residence, income_cents):
    facts = {"residence": residence, "gross_employment_cents": income_cents}
    python = evaluate_historical_irpf(year, facts, backend="python")
    c = evaluate_historical_irpf(year, facts, backend="c")
    assert {k: v for k, v in python.items() if k != "backend"} == {
        k: v for k, v in c.items() if k != "backend"
    }
    assert python["minimum_regional_cents"] is not None
    assert python["regional_general_tax_cents"] is not None
    assert python["total_tax_cents"] >= 0


@pytest.mark.parametrize("residence", ("AN", "CT", "CV"))
@pytest.mark.parametrize("income_cents", (3_000_000, 6_500_000))
def test_new_regional_irpf_compares_2024_and_2025(residence, income_cents):
    results = compare_historical_years(
        {"residence": residence, "gross_employment_cents": income_cents}, years=(2024, 2025), backend="python"
    )
    assert tuple(result["tax_year"] for result in results) == (2024, 2025)
    assert all(result["residence"] == residence for result in results)
    assert all(result["minimum_regional_cents"] is not None for result in results)
    assert all(result["regional_general_tax_cents"] is not None for result in results)
