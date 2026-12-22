import copy
import json
import unittest
from unittest.mock import patch
from pathlib import Path
from generate import REGISTRY, render, validate
from extract import CASES, regex, source
from review_draft import candidate
from changes import compare


class Lab(unittest.TestCase):
    def setUp(self):
        self.items = json.loads(REGISTRY.read_text())

    def test_literal_and_deterministic(self):
        for item in self.items:
            t, passages, _ = validate(item)
            files = render(item)
            self.assertEqual(files, render(item))
            self.assertEqual(set(files), {t["target_file"], t["test_file"]})
            module = files[t["target_file"]]
            for text in [*passages, t["catala_metadata"]]:
                self.assertIn(text, module)
            self.assertEqual(files[t["test_file"]].count("#[test]"), 7)

    def test_reject_drift(self):
        for item in self.items:
            for field in ("lines", "template", "ticket_digest", "sha256", "snapshot", "period", "source"):
                with self.subTest(field=field), self.assertRaises(ValueError):
                    render({**item, field: None})
            for field, value in [("unit", "USD"), ("type", "integer"),
                                 ("values", {"2026-01-01": True}), ("values", {"2026-01-01": 1}),
                                 ("values", {"2027-01-01": 600})]:
                bad = copy.deepcopy(item)
                next(iter(bad["parameters"].values()))[field] = value
                with self.assertRaises(ValueError):
                    render(bad)

    def test_source_bytes(self):
        with patch.object(Path, "read_bytes", return_value=b"changed"):
            with self.assertRaises(ValueError):
                source("NAVARRA")

    def test_numeric(self):
        for region, a, b, rates, amounts in CASES.values():
            passage = "\n".join(source(region)[1][a-1:b])
            self.assertEqual(regex(passage), dict(porcentajes=rates, euros=amounts))

    def test_reviewed_drafts(self):
        for item in self.items:
            if item["ticket"].startswith("W2"):
                path, repaired = candidate(item, True)
                self.assertEqual(candidate(item, False)[0], path)
                self.assertIn("  definition ", repaired)
                self.assertNotEqual(candidate(item, False)[1], repaired)

    def test_actual_boe_versions(self):
        changes = {r["after"]: r for r in compare()}
        self.assertIn("art-684-2", changes["CCAA_CATALUNA"]["changed"])
        self.assertIn("art-24", changes["LIRPF_35_2006"]["changed"])
        self.assertIn("dt-22", changes["RIRPF_439_2007"]["added"])


if __name__ == "__main__":
    unittest.main()
