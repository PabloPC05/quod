import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from compiler import compile_article


def compile_text(body):
    return compile_article(body, "synthetic", 2026)


def execute(program, scope, **facts):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "article.catala_en.md"
        path.write_text(program)
        result = subprocess.run(["catala", "interpret", "-s", scope, "--input", json.dumps(facts), str(path)],
                                capture_output=True, text=True)
        if result.returncode:
            raise AssertionError(result.stdout + result.stderr)
        return result.stdout


TABLE = """Artículo 8. Tarifa.
La tarifa será la siguiente:
| Base liquidable hasta euros | Cuota íntegra euros | Resto base liquidable hasta euros | Tipo aplicable % |
| --- | --- | --- | --- |
| 0 | 0 | 1.000 | 10 |
| 1.000 | 100 | En adelante | 25 |
"""
RATE = """Artículo 8. Tipo.
1. El tipo aplicable será del 15 por ciento.
2. No obstante, para los contribuyentes menores de 30 años, el tipo aplicable será del 7%.
"""


class CompilerTest(unittest.TestCase):
    def test_scale(self):
        model, program = compile_text(TABLE)
        self.assertEqual(model["status"], "complete")
        self.assertIn(TABLE, program)
        for base, tax in [(0, "0.00"), (999.99, "100.00"), (1000, "100.00"),
                          (1000.01, "100.00"), (1020, "105.00")]:
            self.assertIn("$" + tax, execute(program, "ProgressiveScale", base_amount=base))
        changed = compile_text(TABLE.replace("25 |", "31 |"))[1]
        self.assertIn("$106.20", execute(changed, "ProgressiveScale", base_amount=1020))

    def test_exception(self):
        model, program = compile_text(RATE)
        self.assertEqual(model["rules"][1]["exception_to"], 2)
        for age, expected in [(0, "0.07"), (29, "0.07"), (30, "0.15"), (31, "0.15")]:
            self.assertIn(expected, execute(program, "ApplicableRate", completed_age=age))

    def test_pending(self):
        body = TABLE + "3. Salvo lo previsto en el artículo 12.3.\n"
        model, program = compile_text(body)
        self.assertEqual(model["status"], "partial")
        self.assertEqual(model["sections"]["3."]["pending"], [7])
        self.assertEqual(model["coverage"][-1]["references"], ["artículo 12.3"])
        self.assertIn(body, program)
        self.assertEqual(compile_text(body), (model, program))

    def test_reject(self):
        for text in [TABLE.replace("| 1.000 | 100", "| 1.001 | 100"),
                     TABLE.replace("25 |", "25 salvo exentos |"), TABLE + "```catala\n",
                     RATE + RATE.splitlines()[-1], "Artículo 3. Sin contenido."]:
            model, code = compile_text(text)
            self.assertIsNone(code)
            self.assertEqual(model["status"], "partial")

    def test_header_variants(self):
        body = TABLE.replace("euros", "(euros)").replace("hasta", "hasta –")
        body = body.replace("Resto base", "Resto b.").replace("En adelante", "En adelante.")
        self.assertEqual(compile_text(body)[0]["status"], "complete")
        self.assertEqual(compile_text(body.replace("(euros)", "%"))[0]["status"], "partial")

    def test_external_law(self):
        body = TABLE + "De acuerdo con el artículo 5.2.c) de la Ley 1/2000.\n"
        model, _ = compile_text(body)
        self.assertEqual(model["status"], "partial")
        self.assertEqual(model["coverage"][-1]["references"], ["artículo 5.2.c)", "Ley 1/2000"])

    def test_currency_context(self):
        body = TABLE.replace(" euros", "").replace("Tipo aplicable %", "Tipo % aplicable")
        self.assertIsNone(compile_text(body)[1])
        explicit = body.replace("siguiente:", "siguiente (en euros):")
        self.assertEqual(compile_text(explicit)[0]["status"], "complete")
