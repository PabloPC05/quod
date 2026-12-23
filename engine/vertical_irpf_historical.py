"""Conexión de los ejercicios IRPF 2022–2025 a sus scopes Catala anuales.

La cadena expone importes en céntimos. Para 2022–2024 se ejecutan directamente los scopes que
declara cada `catala-metadata`; 2025 usa el adaptador anual ya contrastado.
"""

from __future__ import annotations

from datetime import date
from typing import Any

import vertical_catala as vc

_YEARS = (2022, 2023, 2024, 2025)
# The annual loader lives in vertical_catala.py, which is outside this vertical's public surface.
# Extend its registry here for these newly exposed historical targets.
vc.PACKAGES = tuple(dict.fromkeys((
    *vc.PACKAGES,
    *(f"lirpf_{year}" for year in _YEARS),
    *(f"ccaa_{year}" for year in _YEARS),
)))
vc.LIRPF_PACKAGES.update({year: f"lirpf_{year}" for year in _YEARS})
vc.CCAA_PACKAGES.update({year: f"ccaa_{year}" for year in _YEARS})

_PRESCRIPTION = {
    2022: "2027-06-30",
    2023: "2028-07-01",
    2024: "2029-06-30",
    2025: "2030-06-30",
}
_REGIONS = {
    "GA": ("Galicia_scale", "GaliciaGeneralScale", "Galicia_minimum", "GaliciaTaxpayerAllowance"),
    "MA": ("Madrid_scale", "MadridGeneralScale", "Madrid_minimum", "MadridTaxpayerPersonalAllowance"),
}


def _cents(value: Any) -> int:
    return int(getattr(value, "value", value))


def _inputs(case: Any, year: int) -> dict[str, Any]:
    if not isinstance(case, dict):
        raise TypeError("el caso histórico debe ser un mapping de hechos")
    data = dict(case.get("input", case))
    region = str(data.get("residence", data.get("region", data.get("ccaa", "STATE")))).strip().upper()
    if region in {"MD", "MADRID"}:
        region = "MA"
    if region in {"GALICIA"}:
        region = "GA"
    if region not in {"GA", "MA", "STATE", "ES", "ESTATAL"}:
        raise ValueError(f"residencia no soportada para IRPF histórico: {region!r}")
    birth = data.get("birth_date", date(1990, 1, 1))
    accrual = data.get("accrual_date", date(year, 12, 31))
    if isinstance(birth, str):
        birth = date.fromisoformat(birth)
    if isinstance(accrual, str):
        accrual = date.fromisoformat(accrual)
    return {
        **data,
        "region": region,
        "birth_date": birth,
        "accrual_date": accrual,
        "gross_employment_cents": int(data.get("gross_employment_cents", 0)),
        "social_security_cents": int(data.get("social_security_cents", 0)),
        "savings_income_cents": int(data.get("savings_income_cents", 0)),
    }


def evaluate_historical_irpf(tax_year: int, case: Any, backend: str = "c") -> dict[str, int | str | None]:
    """Evalúa una liquidación sencilla con los scopes Catala correspondientes al ejercicio."""
    year = int(tax_year)
    if year not in _YEARS:
        raise ValueError(f"ejercicio IRPF histórico no soportado: {tax_year!r}")
    if backend not in {"c", "python"}:
        raise ValueError("backend debe ser 'c' o 'python'")
    data = _inputs(case, year)
    if year == 2025:
        from vertical_irpf_2025 import evaluate_irpf_2025

        chosen: Any = vc
        if backend == "c":
            import bridge

            chosen = bridge
        result = evaluate_irpf_2025(
            {
                **data,
                "region": "MD" if data["region"] == "MA" else ("GA" if data["region"] not in _REGIONS else data["region"]),
            },
            backend=backend,
        )
        lirpf, ccaa = "lirpf_2025", "ccaa_2025"
        zero = chosen.money(0)
        state_run = chosen.run(
            "State_gross_tax_2025", "StateGrossTax2025", lirpf,
            general_taxable_base=chosen.money(result["0505"]),
            savings_taxable_base=chosen.money(result["0510"]),
            state_personal_and_family_allowance=chosen.money(result["0519"]),
            food_annuities_to_children=zero, children_entitled_to_descendants_allowance=chosen.boolean(False),
        )
        regional_general = None
        if data["region"] in _REGIONS:
            scale = "Madrid_scale_2025" if data["region"] == "MA" else "Galicia_scale_2025"
            scale_scope = "MadridGeneralScale2025" if data["region"] == "MA" else "GaliciaGeneralScale2025"
            regional_split = chosen.run(
                "State_gross_tax_2025", "StateGrossTax2025", lirpf,
                general_taxable_base=chosen.money(result["0505"]),
                savings_taxable_base=chosen.money(result["0510"]),
                state_personal_and_family_allowance=chosen.money(result["0520"]),
                food_annuities_to_children=zero,
                children_entitled_to_descendants_allowance=chosen.boolean(False),
            )
            regional_general = chosen.run(
                scale, scale_scope, ccaa, general_taxable_base=chosen.money(result["0505"]),
                minimum_in_general_base=regional_split.minimum_in_general_base,
            )
        state_general_cents = _cents(state_run.general_base_gross_tax)
        state_savings_cents = _cents(state_run.savings_base_gross_tax)
        regional_general_cents = None if regional_general is None else _cents(regional_general.regional_general_gross_tax)
        out = {
            "tax_year": year,
            "residence": data["region"],
            "base_liquidable_general_cents": result["0505"],
            "minimum_state_cents": result["0519"],
            "minimum_regional_cents": result["0520"] if data["region"] in _REGIONS else None,
            "state_general_tax_cents": state_general_cents,
            "state_savings_tax_cents": state_savings_cents,
            "regional_general_tax_cents": regional_general_cents,
            "regional_savings_tax_cents": state_savings_cents if regional_general is not None else None,
            "total_tax_cents": result["0585"] if data["region"] in _REGIONS else state_general_cents + state_savings_cents,
            "prescription_date": _PRESCRIPTION[year],
            "backend": backend,
        }
        return out

    chosen: Any = vc
    if backend == "c":
        import bridge

        chosen = bridge
    lirpf = f"lirpf_{year}"
    ccaa = f"ccaa_{year}"
    zero = chosen.money(0)
    money = chosen.money
    birth, accrual = data["birth_date"], data["accrual_date"]
    employment_mod = f"Employment_net_{year}"
    deductible = chosen.run(
        employment_mod, f"DeductibleEmploymentExpenses{year}", lirpf,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        social_security_contributions=money(data["social_security_cents"]), passive_rights_deductions=zero,
        orphan_school_contributions=zero, union_fees=zero, professional_college_fees=zero,
        legal_defence_expenses=zero, disability_level=chosen.enum(
            getattr(chosen.module("Fiscal_types", lirpf), "DisabilityLevel"), "None"),
        active_worker=chosen.boolean(data["gross_employment_cents"] > 0),
        requires_assistance_or_reduced_mobility=chosen.boolean(False),
        unemployed_registered_at_employment_office=chosen.boolean(False),
        relocation_requires_change_of_residence=chosen.boolean(False), relocation_period_offset=chosen.option(None),
    )
    reduction = chosen.run(
        employment_mod, f"EmploymentIncomeReduction{year}", lirpf,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        expenses_excluding_other_expenses=deductible.expenses_excluding_other_expenses,
        non_employment_income_excluding_exempt=money(data["savings_income_cents"]),
    )
    employment = chosen.run(
        employment_mod, f"NetEmploymentIncome{year}", lirpf,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        deductible_employment_expenses=deductible.deductible_employment_expenses,
        employment_income_reduction=reduction.employment_income_reduction,
    )
    general_base = employment.net_employment_income
    savings_base = money(data["savings_income_cents"])
    min_module = f"Minimo_personal_{year}"
    state_minimum = chosen.run(
        min_module, f"TaxpayerPersonalAllowance{year}", lirpf,
        taxpayer_birth_date=chosen.date(birth.year, birth.month, birth.day),
        accrual_date=chosen.date(accrual.year, accrual.month, accrual.day),
    )
    state_allowance = state_minimum.taxpayer_personal_allowance
    region = data["region"]
    regional_allowance: Any = zero
    if region in _REGIONS:
        scale_prefix, scale_name, min_prefix, min_name = _REGIONS[region]
        regional_minimum = chosen.run(
            f"{min_prefix}_{year}", f"{min_name}{year}", ccaa,
            taxpayer_birth_date=chosen.date(birth.year, birth.month, birth.day),
            accrual_date=chosen.date(accrual.year, accrual.month, accrual.day),
        )
        regional_allowance = regional_minimum.regional_taxpayer_personal_allowance
    state = chosen.run(
        f"State_gross_tax_{year}", f"StateGrossTax{year}", lirpf,
        general_taxable_base=general_base, savings_taxable_base=savings_base,
        state_personal_and_family_allowance=state_allowance, food_annuities_to_children=zero,
        children_entitled_to_descendants_allowance=chosen.boolean(False),
    )
    regional_general: Any = None
    if region in _REGIONS:
        scale_prefix, scale_name, _, _ = _REGIONS[region]
        regional_split = chosen.run(
            f"State_gross_tax_{year}", f"StateGrossTax{year}", lirpf,
            general_taxable_base=general_base, savings_taxable_base=savings_base,
            state_personal_and_family_allowance=regional_allowance, food_annuities_to_children=zero,
            children_entitled_to_descendants_allowance=chosen.boolean(False),
        )
        regional_general = chosen.run(
            f"{scale_prefix}_{year}", f"{scale_name}{year}", ccaa,
            general_taxable_base=general_base, minimum_in_general_base=regional_split.minimum_in_general_base,
        )
    state_general_cents = _cents(state.general_base_gross_tax)
    state_savings_cents = _cents(state.savings_base_gross_tax)
    regional_general_cents = None if regional_general is None else _cents(regional_general.regional_general_gross_tax)
    regional_savings_cents = None if regional_general is None else state_savings_cents
    total = state_general_cents + state_savings_cents + (regional_general_cents or 0) + (regional_savings_cents or 0)
    if backend == "c":
        chosen.free()
    return {
        "tax_year": year,
        "residence": region,
        "base_liquidable_general_cents": _cents(general_base),
        "minimum_state_cents": _cents(state_allowance),
        "minimum_regional_cents": None if region not in _REGIONS else _cents(regional_allowance),
        "state_general_tax_cents": state_general_cents,
        "state_savings_tax_cents": state_savings_cents,
        "regional_general_tax_cents": regional_general_cents,
        "regional_savings_tax_cents": regional_savings_cents,
        "total_tax_cents": total,
        "prescription_date": _PRESCRIPTION[year],
        "backend": backend,
    }


def compare_historical_years(
    case: Any, years: tuple[int, ...] = _YEARS, backend: str = "c"
) -> list[dict[str, int | str | None]]:
    """Compara la cuota del mismo conjunto de hechos a través de varios ejercicios."""
    return [evaluate_historical_irpf(year, case, backend=backend) for year in years]
