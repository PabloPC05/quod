"""Unit tests for editorial-note packaging fix, preregistered sample, and runner."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

CLEAN_DIR = Path(__file__).resolve().parents[1]
ARTIFACT_DIR = CLEAN_DIR.parent
REPO_ROOT = ARTIFACT_DIR.parent.parent
sys.path.insert(0, str(CLEAN_DIR))
sys.path.insert(0, str(ARTIFACT_DIR))

from packaging import package_catala_article, sanitize_prose_for_catala, validate_direct_candidate_blocks
import stats
import luna_runner


SAMPLE_ARTICLE_WITH_EDITORIAL = """###### Artículo 13 bis. Escala autonómica.

La escala autonómica aplicable a la base liquidable general será la siguiente:

| Base liquidable hasta euros | Cuota íntegra euros | Resto base liquidable hasta euros | Tipo aplicable % |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | En adelante | 12,00 |

> <small>Se añade por el art. 2 de la Ley 8/2013.</small>
> Téngase en cuenta la redacción vigente para el ejercicio 2026.
"""

VALID_DIRECT_CODE = """```catala-metadata
declaration scope ProgressiveScale:
  input base_amount content money
  output scale_gross_tax content money
```

```catala
scope ProgressiveScale:
  definition scale_gross_tax equals $0
```"""


class EditorialPackagingTests(unittest.TestCase):
    def test_sanitize_removes_directive_prefix_and_preserves_line_count(self) -> None:
        safe, sanitized, editorial = sanitize_prose_for_catala(SAMPLE_ARTICLE_WITH_EDITORIAL)
        self.assertEqual(len(safe.splitlines()), len(SAMPLE_ARTICLE_WITH_EDITORIAL.splitlines()))
        self.assertEqual(editorial, [10, 11])
        self.assertEqual(sanitized, [10, 11])
        for line in safe.splitlines():
            self.assertFalse(line.lstrip().startswith(">"), f"Directive prefix leaked: {line}")

    def test_package_preserves_original_sha256_and_validates_blocks(self) -> None:
        expected_sha = hashlib.sha256(SAMPLE_ARTICLE_WITH_EDITORIAL.encode("utf-8")).hexdigest()
        pkg = package_catala_article(SAMPLE_ARTICLE_WITH_EDITORIAL, VALID_DIRECT_CODE, validate_blocks=True)
        self.assertEqual(pkg.source_sha256, expected_sha)
        self.assertEqual(pkg.editorial_lines, [10, 11])
        self.assertIn("[editorial-note] <small>Se añade", pkg.packaged_text)
        self.assertIn("declaration scope ProgressiveScale:", pkg.packaged_text)

    def test_rejects_rogue_directive_in_direct_candidate(self) -> None:
        rogue = VALID_DIRECT_CODE.replace("definition scale_gross_tax", "> Using Foo\n  definition scale_gross_tax")
        with self.assertRaises(ValueError):
            validate_direct_candidate_blocks(rogue)

    def test_escapes_stray_code_fence_in_source_prose(self) -> None:
        article = "###### Artículo 1.\n```\nTexto.\n```\n> Nota editorial\n"
        safe, sanitized, editorial = sanitize_prose_for_catala(article)
        self.assertEqual(sanitized, [2, 4, 5])
        self.assertEqual(editorial, [5])
        self.assertNotIn("```", safe)


class StatsTests(unittest.TestCase):
    def test_wilson_and_clopper_pearson_ordering(self) -> None:
        wl, wh = stats.wilson_ci(0, 20)
        cl, ch = stats.clopper_pearson_ci(0, 20)
        self.assertEqual(wl, 0.0)
        self.assertEqual(cl, 0.0)
        # Exact Clopper-Pearson upper bound for 0/20 at alpha=0.05 is 1 - 0.025^(1/20) ~= 0.168433
        self.assertAlmostEqual(ch, 1.0 - (0.025 ** (1.0 / 20.0)), places=6)
        self.assertGreater(wh, 0.15)
        self.assertLess(wh, 0.18)

    def test_mcnemar_exact_known_value(self) -> None:
        res = stats.mcnemar_exact(b=13, c=0)
        self.assertAlmostEqual(res["p_value"], 2.0 * (0.5 ** 13), places=8)
        res_eq = stats.mcnemar_exact(b=0, c=0)
        self.assertEqual(res_eq["p_value"], 1.0)

    def test_fisher_exact_symmetric(self) -> None:
        res = stats.fisher_exact_2x2(0, 7, 4, 3)
        self.assertLess(res["p_value"], 0.075)
        self.assertGreater(res["p_value"], 0.06)

    def test_power_monotonic_in_n(self) -> None:
        p20 = stats.mcnemar_power_exact(20, 0.30, 0.05)
        p40 = stats.mcnemar_power_exact(40, 0.30, 0.05)
        self.assertGreater(p40, p20)
        self.assertGreater(p40, 0.70)


class PreregisteredSampleTests(unittest.TestCase):
    def test_sample_exists_stratified_and_disjoint(self) -> None:
        sample_path = CLEAN_DIR / "sample_preregistered.json"
        if not sample_path.exists():
            self.skipTest("sample_preregistered.json not yet generated")
        sample = json.loads(sample_path.read_text(encoding="utf-8"))
        self.assertEqual(sample["total_selected"], 40)
        counts: dict[str, int] = {}
        seen: set[str] = set()
        cov = json.loads((REPO_ROOT / "docs/NORMATIVE_COVERAGE.json").read_text(encoding="utf-8"))
        linked = {(n["norm_id"], k) for n in cov["inverse_index"].values() for k in n["precepts"]}
        for u in sample["units"]:
            self.assertNotIn(u["unit"], seen)
            seen.add(u["unit"])
            self.assertNotIn((u["norm_id"], u["article"]), linked)
            counts[u["stratum"]] = counts.get(u["stratum"], 0) + 1
        self.assertEqual(
            counts,
            {
                "S1_scale_table": 10,
                "S2_rate_or_amount": 10,
                "S3_conditional_exception": 10,
                "S4_crossref_or_general": 10,
            },
        )

    def test_runner_refuses_paid_llm_without_flag(self) -> None:
        old_argv = sys.argv
        try:
            sys.argv = ["luna_runner.py", "--route", "llm_structured_ir"]
            rc = luna_runner.main()
            self.assertEqual(rc, 2)
        finally:
            sys.argv = old_argv


if __name__ == "__main__":
    unittest.main()
