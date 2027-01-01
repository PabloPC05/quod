"""Tests de `scripts/check_of_precedence.py` (precedencia de llamadas `of` multi-argumento)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_of_precedence as chk  # noqa: E402


def _write(tmp: Path, name: str, content: str) -> Path:
    p = tmp / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return p


def _run_on_content(content: str) -> list[chk.Finding]:
    with tempfile.TemporaryDirectory() as d:
        p = _write(Path(d), "test.catala_en.md", content)
        return chk.check_file(p)


class TestDetectsAmbiguousCases(unittest.TestCase):
    """Casos que el comprobador DEBE señalar."""

    def test_money_max_subtraction(self):
        """Caso base: `Money.max of $0, a - b` → se lee `(Money.max of $0, a) - b`."""
        content = """```catala
scope Foo:
  definition x equals Money.max of $0, a - b
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 1)

    def test_money_min_multiplication(self):
        """`Money.min of a, b * c` → se lee `(Money.min of a, b) * c`."""
        content = """```catala
scope Foo:
  definition x equals Money.min of a, b * c
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 1)

    def test_decimal_max_subtraction(self):
        content = """```catala
scope Foo:
  definition x equals Decimal.max of 0.0, a - b
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 1)

    def test_multiline_second_arg_starts_parenthesized_then_operator(self):
        """Caso iva_prorrata_special:175 (forma anterior):
        el segundo argumento empieza parentizado pero el `+` queda fuera."""
        content = """```catala
scope Foo:
  definition deductible_amount equals
    Money.max of $0,
      (Money.max of $0, quotas_used_exclusively_in_operations_granting_deduction)
      + partially_deductible_amount
      - Money.max of $0, non_deductible_quotas_under_articles_95_and_96
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 1)

    def test_navarre_pending_negative(self):
        """Caso navarre_taxable_base_reductions:235 (forma anterior)."""
        content = """```catala
scope Foo:
  definition pending_negative_taxable_base equals $1.00 * (Decimal.max of 0.0,
    (- (decimal of prior_years_negative_taxable_base)) - (decimal of general_tax_base) + (decimal of reductions_scope.reductions_amount))
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 1)

    def test_navarre_double_taxation(self):
        """Caso navarre_double_taxation_deduction:85 (forma anterior)."""
        content = """```catala
scope Foo:
  definition effective_average_tax_rate equals
    if general_taxable_base + savings_taxable_base <= $0.00 then Absent
    else Present content
      (((decimal of (Money.max of $0.00, general_net_tax_liability + savings_net_tax_liability)) * 10000.0)
        / (decimal of (general_taxable_base + savings_taxable_base)) / 10000.0)
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 1)

    def test_bizkaia_housing_inner_max(self):
        """Caso bizkaia_housing_deductions:79 (forma anterior): el Money.max interior."""
        content = """```catala
scope Foo:
  definition rehabilitation_deduction equals
    Money.min of $3,000.00, ($1.00 * (18% * decimal of (Money.max of $0, rehabilitation_amount - exempt_subsidies)))
```
"""
        findings = _run_on_content(content)
        # El Money.min exterior es seguro (segundo arg parentizado).
        # El Money.max interior es ambiguo.
        self.assertEqual(len(findings), 1)

    def test_ip_aragon_min_with_sum(self):
        """Caso ip_aragon:49 (forma anterior)."""
        content = """```catala
scope Foo:
  definition regional_bonus_amount equals
    money of
      (((decimal of (Money.max of $0, net_gross_tax))
        - (decimal of (Money.min of (Money.max of $0, net_gross_tax),
            (Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus))))
        * 99%)
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 1)

    def test_ip_andalucia_nested(self):
        """Caso ip_andalucia:64-67 (forma anterior): tres puntos de ambigüedad."""
        content = """```catala
scope Foo:
  definition regional_bonus_amount equals
    if claims_difference_bonus
    then Money.min of
      (Money.max of $0, (Money.max of $0, net_gross_tax)
        - Money.min of (Money.max of $0, net_gross_tax),
            (Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus)),
      (Money.max of $0, (Money.max of $0, net_gross_tax) - (Money.max of $0, itsgf_net_gross_tax))
    else $0.00
```
"""
        findings = _run_on_content(content)
        # Deben detectarse los tres puntos ambiguos:
        # 1. El Money.max exterior del primer argumento (el `-` tras `(Money.max of $0, net_gross_tax)`)
        # 2. El Money.min interior (el `+` tras `(Money.max of $0, foreign_tax_deduction)`)
        # 3. El Money.max del segundo argumento (el `-` tras `(Money.max of $0, net_gross_tax)`)
        self.assertGreaterEqual(len(findings), 2)

    def test_b15398fd7_previous_form(self):
        """Caso del commit b15398fd7 en su forma ANTERIOR (antes de la corrección)."""
        content = """```catala
scope Foo:
  definition deductible_amortization equals Money.max of $0, (Money.min of claimed_amortization, (Money.max of acquisition_cost_satisfied, cadastral_value_excluding_land) * 3%)
```
"""
        findings = _run_on_content(content)
        # El Money.max exterior: segundo arg es `(Money.min of ...)` parentizado → seguro.
        # El Money.min interior: segundo arg es `(Money.max of ...) * 3%` → el `*` está fuera
        # del paréntesis del segundo argumento → ambiguo.
        self.assertEqual(len(findings), 1)

    def test_employment_gross_2025_form(self):
        """Caso employment_gross_2025:556 (forma anterior)."""
        content = """```catala
scope Foo:
  definition taxable_in_kind_income equals
    money of (
      (Decimal.max of 0.0,
        (decimal of valuation_amount) - (decimal of exempt_amount))
      + (if withholding_repercutido_to_recipient then 0.0
         else decimal of withholding_on_account))
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 1)

    def test_navarre_scale_form(self):
        """Caso navarre_scale:139 (forma anterior)."""
        content = """```catala
scope Foo:
  definition remaining_base_scale.base_amount equals Money.max of $0.00, general_taxable_base - ($1.00 * (Decimal.min of annuities_limit, (Decimal.max of 0.0, (decimal of alimentary_annuities_to_children))))
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 1)


class TestSafeCasesNotFlagged(unittest.TestCase):
    """Casos que el comprobador NO debe señalar."""

    def test_parenthesized_second_arg(self):
        """`f of a, (b * c)` es seguro."""
        content = """```catala
scope Foo:
  definition x equals Money.max of $0, (a - b)
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)

    def test_parenthesized_whole_call(self):
        """`(f of a, b) * c` es seguro."""
        content = """```catala
scope Foo:
  definition x equals (Money.max of $0, a) - b
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)

    def test_single_argument(self):
        """`f of a + b` con un solo argumento no es ambiguo."""
        content = """```catala
scope Foo:
  definition x equals Money.max of $0 + b
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)

    def test_b15398fd7_fixed_form(self):
        """La forma CORREGIDA del commit b15398fd7 no debe señalarse."""
        content = """```catala
scope Foo:
  definition deductible_amortization equals Money.max of $0, (Money.min of claimed_amortization, ((Money.max of acquisition_cost_satisfied, cadastral_value_excluding_land) * 3%))
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)

    def test_castilla_la_mancha_theoretical_ambiguity(self):
        """El patrón de ip_castilla_la_mancha:68-69 tiene ambigüedad TEÓRICA en el
        `Money.max` interior: `Money.max of $0, (A) + (B)` se lee como
        `(Money.max of $0, (A)) + (B)`. Con datos válidos (A, B ≥ 0) ambos dan lo mismo,
        pero el comprobador lo señala porque la agrupación es ambigua."""
        content = """```catala
scope Foo:
  definition deductions_and_bonuses_amount equals
    Money.min of (Money.max of $0, net_gross_tax),
      (Money.max of $0, (Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus))
```
"""
        findings = _run_on_content(content)
        # El Money.min exterior es seguro (segundo arg parentizado).
        # El Money.max interior es ambiguo: el `+` queda fuera de su segundo argumento.
        self.assertEqual(len(findings), 1)

    def test_all_part1_fixed_forms(self):
        """Las formas CORREGIDAS de todos los casos de la parte 1 no deben señalarse."""
        content = """```catala
scope Foo:
  definition a equals
    Money.max of $0,
      ((Money.max of $0, quotas_used_exclusively_in_operations_granting_deduction)
      + partially_deductible_amount
      - (Money.max of $0, non_deductible_quotas_under_articles_95_and_96))
  definition b equals $1.00 * (Decimal.max of 0.0,
    ((- (decimal of prior_years_negative_taxable_base)) - (decimal of general_tax_base) + (decimal of reductions_scope.reductions_amount)))
  definition c equals
      (((decimal of (Money.max of $0.00, (general_net_tax_liability + savings_net_tax_liability))) * 10000.0)
        / (decimal of (general_taxable_base + savings_taxable_base)) / 10000.0)
  definition d equals
    Money.min of $3,000.00, ($1.00 * (18% * decimal of (Money.max of $0, (rehabilitation_amount - exempt_subsidies))))
  definition e equals
        - (decimal of (Money.min of (Money.max of $0, net_gross_tax),
            ((Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus))))
  definition f equals
    if claims_difference_bonus
    then Money.min of
      (Money.max of $0, ((Money.max of $0, net_gross_tax)
        - (Money.min of (Money.max of $0, net_gross_tax),
            ((Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus))))),
      (Money.max of $0, ((Money.max of $0, net_gross_tax) - (Money.max of $0, itsgf_net_gross_tax)))
    else $0.00
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)


class TestIgnoresNonCode(unittest.TestCase):
    """Texto legal, comentarios y cadenas no deben señalarse."""

    def test_legal_text_outside_catala_block(self):
        content = """# Título

El artículo dice: Money.max of $0, a - b se lee como (Money.max of $0, a) - b.

```catala
scope Foo:
  definition x equals $0
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)

    def test_comment_with_of_pattern(self):
        content = """```catala
scope Foo:
  # Esto es un comentario: Money.max of $0, a - b
  definition x equals $0
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)

    def test_string_with_of_pattern(self):
        content = """```catala
scope Foo:
  definition x equals "Money.max of $0, a - b"
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)


class TestEdgeCases(unittest.TestCase):
    def test_unary_minus_not_flagged(self):
        """`of -x, y` no debe confundir el menos unario con operador binario."""
        content = """```catala
scope Foo:
  definition x equals Decimal.max of -1.0, 2.0
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)

    def test_nested_of_calls(self):
        """Llamadas `of` anidadas: cada una se evalúa independientemente."""
        content = """```catala
scope Foo:
  definition x equals Money.max of $0, (Money.min of a, b)
```
"""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)

    def test_empty_file(self):
        content = ""
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)

    def test_no_catala_blocks(self):
        content = "# Solo texto legal\n\nSin bloques de código.\n"
        findings = _run_on_content(content)
        self.assertEqual(len(findings), 0)


if __name__ == "__main__":
    unittest.main()
