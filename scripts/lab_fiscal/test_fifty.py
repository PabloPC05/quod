"""Pruebas públicas, sin acceder a entradas de Bench ni al Oracle."""
import json
from pathlib import Path
import unittest

from fifty import code, tests
from fifty_luna import contracts, digest

DOC = Path("docs/fifty")


class Fifty(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = list(contracts())
        cls.result = json.loads((DOC/"evidence.json").read_text())

    def test_population(self):
        self.assertEqual(len(self.rows),50)
        self.assertEqual(len({u["unit"] for u,_,_ in self.rows}),50)
        self.assertEqual(len({u["module"].lower() for u,_,_ in self.rows}),50)

    def test_reviewed_snapshots(self):
        for (u,p,source), row in zip(self.rows,self.result["articles"],strict=True):
            with self.subTest(ticket=u["id"]):
                self.assertEqual(row["id"],u["id"])
                text = code(u,p,source)
                self.assertEqual(digest(text.encode()),row["sha256"])
                self.assertIn(p["catala_metadata"],text)
                for line in source.splitlines():
                    self.assertIn(line,text)

    def test_reject_ambiguous_rate(self):
        u,p,source = self.rows[0]
        with self.assertRaises(ValueError):
            code(u,p,source+"\n99 %")
        with self.assertRaises(ValueError):
            code(u,{**p,"rate_percent":"999"},source)

    def test_release(self):
        root = Path("src/fifty")
        modules = set((root/"2026").glob("*.catala_en.md"))
        self.assertEqual(len(modules),45)
        for u,p,source in self.rows:
            name = u["module"].lower()
            module = root/"2026"/(name+".catala_en.md")
            if p["blocked"] or u["id"]=="F50-30":
                self.assertNotIn(module,modules)
                continue
            self.assertEqual(module.read_text(),code(u,p,source))
            self.assertEqual((root/"tests"/("test_"+name+".catala_en.md")).read_text(),
                             "\n".join(tests(u,p))+"\n")

    def test_totals(self):
        rows = self.result["articles"]
        self.assertEqual(sum(r["development_exact"] for r in rows),4245)
        self.assertEqual(sum(b["exact"] for b in self.result["blind_batches"].values()),3421)
        self.assertEqual(sum(r["coder_cases"] for r in rows),285)


if __name__ == "__main__":
    unittest.main()
