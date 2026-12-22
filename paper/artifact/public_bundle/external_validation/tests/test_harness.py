"""Unit tests for same-year external validation harness."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

EXT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXT_DIR))

import harness


class ExternalValidationHarnessTests(unittest.TestCase):
    def test_blocks_cross_year_contamination(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ref = Path(td) / "ref2025.jsonl"
            ref.write_text(
                json.dumps({"row": {"id": "web-01", "tax": "IRPF", "year": 2025, "boxes": {"0545": 10000}}, "meta": {}}) + "\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError) as ctx:
                harness.compare_against_reference(ref, year=2026)
            self.assertIn("Cross-year contamination blocked", str(ctx.exception))

    def test_exact_and_mismatch_and_unsupported_accounting(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ref = Path(td) / "ref2026.jsonl"
            cand = Path(td) / "cand2026.jsonl"
            ref.write_text(
                "\n".join(
                    [
                        json.dumps({"row": {"id": "c1", "tax": "IRPF", "year": 2026, "boxes": {"0545": 25000, "0546": 24000}}, "meta": {"source": "AEAT-2026"}}),
                        json.dumps({"row": {"id": "c2", "tax": "IRPF", "year": 2026, "boxes": {"0545": 10000}}, "meta": {"source": "AEAT-2026"}}),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            cand.write_text(
                "\n".join(
                    [
                        json.dumps({"id": "c1", "boxes": {"0545": 25000, "0546": 24001}}),
                        json.dumps({"id": "c2", "boxes": {}, "unsupported": ["0545"]}),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            report = harness.compare_against_reference(ref, year=2026, cand_path=cand)
            self.assertFalse(report["official_pass"])
            self.assertEqual(report["boxes"]["total"], 3)
            self.assertEqual(report["boxes"]["exact"], 1)
            self.assertEqual(report["boxes"]["mismatch"], 1)
            self.assertEqual(report["boxes"]["unsupported_or_missing"], 1)
            self.assertEqual(report["boxes"]["max_abs_delta_cents"], 1)

    def test_ref_aeat_iva_2026_loads_cleanly_for_2026(self) -> None:
        ref = EXT_DIR / "ref_aeat_iva_2026.jsonl"
        report = harness.compare_against_reference(ref, year=2026)
        self.assertEqual(report["tax_year"], 2026)
        self.assertEqual(report["cases"]["total"], 5)
        self.assertEqual(report["taxes"], ["IVA"])
        self.assertFalse(report["official_pass"])


if __name__ == "__main__":
    unittest.main()
