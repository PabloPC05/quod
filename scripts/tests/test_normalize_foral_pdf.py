import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import normalize_foral_pdf as nf  # noqa: E402

LAYOUT = (
    "Artículo 75. Escala aplicable a la base liquidable general.\n\n"
    "1. La base liquidable general será gravada a los tipos que se indican en la siguiente\n"
    "   escala:\n\n"
    "                                                    83\n"
    "\f  Euros                      Euros             Euros                           %\n"
    "                      0,00                                        18.080,00              23,00\n"
    "                18.080,00           4.158,40                      18.080,00              28,00\n\n"
    "f)        Las prestaciones públicas por maternidad y paternidad percibidas de las\n"
    "          Comunidades Autónomas o entidades locales.\n"
)


class NormalizeForalPdfTest(unittest.TestCase):
    def test_tabla_conserva_la_celda_vacia(self):
        out = nf.normalize(LAYOUT)
        self.assertIn("| Euros | Euros | Euros | % |", out)
        self.assertIn("| 0,00 |  | 18.080,00 | 23,00 |", out)
        self.assertIn("| 18.080,00 | 4.158,40 | 18.080,00 | 28,00 |", out)

    def test_parrafos_unidos_y_sin_numero_de_pagina(self):
        out = nf.normalize(LAYOUT)
        self.assertIn("1. La base liquidable general será gravada a los tipos que se indican en la siguiente escala:", out)
        self.assertIn("f) Las prestaciones públicas por maternidad y paternidad percibidas de las Comunidades Autónomas o entidades locales.", out)
        self.assertNotIn("83", out.split())

    def test_invariante_de_palabras(self):
        self.assertEqual(nf.words(nf.normalize(LAYOUT)), nf.raw_words(LAYOUT))

    def test_check_detecta_diferencias(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "layout.txt"
            src.write_text(LAYOUT, encoding="utf-8")
            out = Path(tmp) / "norma.md"
            self.assertEqual(nf.main([str(src), str(out)]), 0)
            self.assertEqual(nf.main(["--check", str(src), str(out)]), 0)
            out.write_text(out.read_text(encoding="utf-8").replace("escala", "tabla"), encoding="utf-8")
            self.assertEqual(nf.main(["--check", str(src), str(out)]), 1)


if __name__ == "__main__":
    unittest.main()
