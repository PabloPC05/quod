"""Ejemplos de Sociedades de la AEAT sobre los módulos reales de LIS 2026.

nix develop --command pytest tests/golden_aeat/test_lis_manual_official.py -q

Se compila un fichero de aserciones Catala por backend en un directorio temporal.
El JSON conserva las cifras del Manual, sin depender de un build previo ni de la red.
"""

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
CASES = Path(__file__).parent / "lis_official/manual_sociedades_cases.json"
DATA = json.loads(CASES.read_text(encoding="utf-8"))
PDF = (
    "https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/"
    "Practicos/Sociedades/Manual_Sociedades_2025.pdf"
)


def money(cents):
    assert type(cents) is int and cents >= 0
    return f"${cents // 100:,}.{cents % 100:02d}"


def depreciation(inputs, expected):
    return f"""
  definition result.asset_class equals {inputs['asset_class']}
  definition result.asset_value equals {money(inputs['asset_value'])}
  assertion result.maximum_linear_depreciation = {money(expected['maximum_linear_depreciation'])}
"""


def surcharge(inputs, expected):
    return f"""
  definition result.net_turnover_amount equals $0.00
  definition result.expenses equals [
    Lis_non_deductible_expenses.LisExpenseItem {{
      -- expense_amount: {money(inputs['surcharge'])}
      -- expense_class: FinesAndPenalties
      -- effective_transaction_proven: false
      -- valid_economic_reasons_proven: false
      -- is_customer_or_supplier_entertainment: false
      -- is_customary_personnel_expense: false
      -- is_sales_promotion_expense: false
      -- is_correlated_with_income: false
      -- is_high_management_director_remuneration: false
      -- prior_increase_in_taxable_base: $0.00 }}]
  assertion result.deductible_expenses = {money(expected['deductible'])}
  assertion result.non_deductible_expenses = {money(expected['01815'])}
"""


def financial(inputs, expected):
    checks = f"""
  definition result.operating_profit equals {money(inputs['operating_profit'])}
  definition result.net_financial_expenses equals {money(inputs['01248'])}
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = {money(expected['01256'])}
  assertion result.non_deductible_net_financial_expenses = {money(expected['01257'])}
"""
    if "unused_limit" in expected:
        checks += f"  assertion result.unused_limit_to_carry_forward = {money(expected['unused_limit'])}\n"
    return checks


def loss_offset(inputs, expected, turnover):
    def balance(cents):
        return ("[Lis_loss_offset.LisNegativeBaseCarryforward { "
                f"-- generation_tax_year: {inputs['generation_year']} -- pending_amount: {money(cents)} }}]")

    return f"""
  definition result.prior_taxable_base equals {money(inputs['00564'])}
  definition result.net_turnover_previous_twelve_months equals {money(turnover)}
  definition result.pending_negative_bases equals {balance(inputs['pending'])}
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.offset_limit_applies
  assertion result.applied_loss_offset = {money(expected['01890'])}
  assertion result.remaining_negative_bases = {balance(expected['remaining'])}
  assertion {money(inputs['00564'])} - result.applied_loss_offset = {money(expected['01577'])}
"""


def base_inputs(inputs, adjustment=0):
    adjustments = "[]"
    if adjustment:
        adjustments = f"[Lis_taxable_base.LisTaxAdjustment {{ -- adjustment_amount: {money(adjustment)} }}]"
    return f"""
  definition result.accounting_result equals {money(inputs['00500'])}
  definition result.tax_adjustments equals {adjustments}
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals {money(inputs.get('00547', 0))}
  definition result.loss_offset_limit_certification equals
    Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
"""


def base_checks(before, after):
    return f"""
  assertion result.outcome.base_status = BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisTaxableBaseAmounts {{
    -- income_before_loss_offset: {money(before)} -- taxable_base: {money(after)} }})
"""


def rate_inputs(inputs):
    return f"""
  definition result.net_turnover_previous_period equals {money(inputs['turnover_above'] + 1)}
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
"""


def scopes(case):
    """Una misma liquidación puede observar varios módulos sin multiplicar los ejemplos."""
    inputs, expected = case["inputs"], case["expected"]
    base = "Lis_taxable_base.LisTaxableBase"
    if "asset_class" in inputs:
        yield "Lis_value_corrections.LisStraightLineDepreciation", "", depreciation(inputs, expected)
    elif "surcharge" in inputs:
        yield "Lis_non_deductible_expenses.LisNonDeductibleExpenses", "", surcharge(inputs, expected)
    elif "01248" in inputs:
        yield "Lis_related_party_transactions.LisNetFinancialExpensesDeduction", "", financial(inputs, expected)
    elif "00564" in inputs:
        limit = inputs["turnover_at_most"]
        for suffix, turnover in [("_Inferior", limit - 1), ("_Extremo", limit)]:
            yield "Lis_loss_offset.LisLossOffset", suffix, loss_offset(inputs, expected, turnover)
    elif "01572" in inputs:
        for key, adjustment in [("with_adjustment", inputs["01572"]), ("without_adjustment", 0)]:
            amount = expected[key]
            yield base, "_" + key, base_inputs(inputs, adjustment) + base_checks(amount, amount)
    elif "turnover_above" in inputs:
        yield base, "", base_inputs(inputs) + base_checks(expected["00550"], expected["00552"])
        yield "Lis_tax_rate.LisTaxRate", "", rate_inputs(inputs) + f"""
  assertion result.single_tax_rate_applies
  assertion result.scale_applies = false
  assertion result.applicable_scale = []
  assertion result.single_tax_rate = {expected['percent']}%
"""
        yield "Lis_gross_tax.LisGrossTax", "", base_inputs(inputs) + rate_inputs(inputs) + f"""
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.single_tax_rate_applies
  assertion result.scale_applies = false
  assertion result.outcome.gross_tax = Present content {money(expected['00562'])}
"""
    else:
        raise ValueError(f"Ejemplo sin correspondencia Catala: {case['id']}")


def test_manual_sources():
    cases = DATA["cases"]
    assert len({c["id"] for c in cases}) == len(cases) == 12
    assert len({c["url"] for c in cases}) == len(cases)
    assert re.fullmatch(r"[a-f0-9]{64}", DATA["pdf_sha256"])
    examples = {module: set() for module in DATA["mapping"]}
    for case in cases:
        assert re.fullmatch(re.escape(PDF) + r"#page=[1-9]\d*", case["url"])
        assert case["section"].startswith("Cap. ") and case["literal"]
        if case["id"] == "Financieros_B":
            assert "unused_limit" in case["expected"]
        for scope, _, _ in scopes(case):
            examples[scope.split(".")[0]].add(case["id"])
    assert {module: len(ids) for module, ids in examples.items()} == {
        "Lis_value_corrections": 3,
        "Lis_non_deductible_expenses": 1,
        "Lis_related_party_transactions": 3,
        "Lis_loss_offset": 2,
        "Lis_taxable_base": 3,
        "Lis_tax_rate": 2,
        "Lis_gross_tax": 2,
    }


@pytest.mark.parametrize("backend", ["python", "c"])
def test_manual_official(backend, tmp_path):
    modules = DATA["mapping"]
    for folder, names in [("core", ["Fiscal_math", "Fiscal_types"]), ("lis/2026", modules)]:
        for name in names:
            filename = f"{name.lower()}.catala_en.md"
            shutil.copyfile(ROOT / "src" / folder / filename, tmp_path / filename)

    source = tmp_path / "test_manual.catala_en.md"
    blocks = [f"> Using {module}\n" for module in modules]
    tests = []
    for case in DATA["cases"]:
        for scope, suffix, body in scopes(case):
            name = f"Test_{case['id']}_{scope.split('.')[1]}{suffix}"
            tests.append(f"""
#[test]
declaration scope {name}:
  output result scope {scope}

scope {name}:{body}""")
    assert len(tests) == 19
    source.write_text("".join(blocks) + "\n```catala\n" + "".join(tests) + "```\n", encoding="utf-8")
    run = subprocess.run(
        [ROOT / "scripts/clerk_slot.sh", "clerk", "test", "--color=never", "-I", ".",
         "--backend", backend, source.name],
        cwd=tmp_path, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
    )
    assert run.returncode == 0, run.stdout
    # Un informe vacío o de otro backend no acredita ningún contraste.
    count = len(tests)
    assert re.search(rf"\b{backend}\s+0\s+{count}\s+{count}\s+100\s*%", run.stdout, re.I), run.stdout
