import json
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

from extract import CASES, source
from round2 import PLAN, digest, extract, load, render, typed
from measure2 import normalise, flatten

DOC = Path("docs/lab_fiscal/segunda")


class RoundTwo(unittest.TestCase):
    def setUp(self):
        self.plans = json.loads(PLAN.read_text())

    def test_previous_seven(self):
        for name, (region, a, b, rates, amounts) in CASES.items():
            text = "\n".join(source(region)[1][a-1:b])
            result = typed(text)
            with self.subTest(case=name):
                self.assertEqual(result["euros"], amounts)
                self.assertEqual(result["porcentajes"], rates)

    def test_spanish_formats(self):
        figures = typed("1.234,56 euros, 0,50 por ciento, 5,2 %, cinco años, 15 por 100")
        self.assertEqual(figures["euros"], [Decimal("1234.56")])
        self.assertEqual(figures["porcentajes"], [Decimal("0.5"), Decimal("5.2"), 15])
        self.assertEqual(figures["años"], [5])
        self.assertEqual(typed("8/2007, art. 9.1, 2026")["euros"], [])

    def test_no_drift(self):
        for plan in self.plans:
            with self.assertRaises(ValueError):
                render({**plan, "source_sha256": "0"*64})
            with self.assertRaises(ValueError):
                render({**plan, "contract": "0"*64})
            with self.assertRaises(ValueError):
                render({**plan, "expected": {}})

    def test_extract_context(self):
        for plan in self.plans:
            _, parts = load(plan)
            expected = {k: Decimal(v) for k, v in plan["expected"].items()}
            self.assertEqual(extract(plan["kind"], parts), expected)
            self.assertTrue(normalise(expected) <= flatten(typed("\n".join(parts.values()))))

    def test_ambiguity_fails_closed(self):
        for plan in self.plans:
            _, parts = load(plan)
            with self.assertRaises(ValueError):
                extract(plan["kind"], {k: v+"\n"+v for k, v in parts.items()})

    def test_source_only(self):
        original_open = Path.open

        def guard(path, *args, **kwargs):
            if "src" in path.parts:
                raise AssertionError(path)
            return original_open(path, *args, **kwargs)

        with patch.object(Path, "open", guard):
            for plan in self.plans:
                t, passages = load(plan)
                files = render(plan)
                module = files[t["target_file"]]
                self.assertIn(t["catala_metadata"], module)
                for passage in passages.values():
                    for line in passage.splitlines():
                        self.assertIn(line, module)
                self.assertEqual(set(files), {t["target_file"], t["test_file"]})

    def test_frozen_boundaries(self):
        frozen = {path: sha for sha, path in (line.split() for line in (DOC/"freeze.txt").read_text().splitlines())}
        final = {path: sha for sha, path in (line.split() for line in (DOC/"final.txt").read_text().splitlines())}
        for plan in self.plans:
            t, _ = load(plan)
            for path, text in render(plan).items():
                self.assertEqual(digest(text.encode()), final[path])
                if path == t["test_file"]:
                    self.assertEqual(frozen[path], final[path])


if __name__ == "__main__":
    unittest.main()
