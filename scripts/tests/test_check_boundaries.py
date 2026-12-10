"""Tests de `scripts/check_boundaries.py` (fronteras de los umbrales del backlog)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_boundaries  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]


class ParseMoneyTest(unittest.TestCase):
    def test_formatos_del_boe(self) -> None:
        self.assertEqual(check_boundaries.parse_money("$12,450.00"), 1245000)
        self.assertEqual(check_boundaries.parse_money("$12,450"), 1245000)
        self.assertEqual(check_boundaries.parse_money("$12450"), 1245000)
        self.assertEqual(check_boundaries.parse_money("$12.450,00"), 1245000)
        self.assertEqual(check_boundaries.parse_money("$0"), 0)
        self.assertEqual(check_boundaries.parse_money("$0.01"), 1)
        self.assertEqual(check_boundaries.parse_money("$ 3,000.00"), 300000)

    def test_no_son_importes(self) -> None:
        self.assertIsNone(check_boundaries.parse_money("3%"))
        self.assertIsNone(check_boundaries.parse_money("65"))
        self.assertIsNone(check_boundaries.parse_money("|2026-12-31|"))

    def test_formato_de_salida(self) -> None:
        self.assertEqual(check_boundaries.format_money(1244999), "$12,449.99")
        self.assertEqual(check_boundaries.format_money(0), "$0.00")
        self.assertEqual(check_boundaries.format_money(1), "$0.01")


class BoundaryPointsTest(unittest.TestCase):
    def test_tres_puntos(self) -> None:
        self.assertEqual(
            check_boundaries.boundary_points("$12,450.00"), [1244999, 1245000, 1245001]
        )

    def test_cero_no_tiene_punto_negativo(self) -> None:
        self.assertEqual(check_boundaries.boundary_points("$0"), [0, 1])


def build_repo(root: Path, *, amounts: str) -> None:
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "WAVE1_BACKLOG.json").write_text(
        json.dumps(
            {
                "tickets": [
                    {
                        "id": "T-01",
                        "test_file": "src/lirpf/tests/test_x.catala_en.md",
                        "boundary_thresholds": ["$0", "$12,450.00", "3%"],
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    test_file = root / "src" / "lirpf" / "tests" / "test_x.catala_en.md"
    test_file.parent.mkdir(parents=True, exist_ok=True)
    test_file.write_text(amounts, encoding="utf-8")


class CheckBoundariesTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_fronteras_completas_no_avisan(self) -> None:
        build_repo(
            self.root,
            amounts="equals $0.00\nequals $0.01\nequals $12,449.99\nequals $12,450.00\nequals $12,450.01\n",
        )
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual((errors, warnings), ([], []))

    def test_fronteras_incompletas_avisan_sin_bloquear(self) -> None:
        build_repo(self.root, amounts="equals $12,450.00\n")
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("T-01", warnings[0])
        self.assertIn("$0.00", warnings[0])
        self.assertIn("$0.01", warnings[0])
        self.assertIn("$12,449.99", warnings[0])
        self.assertIn("$12,450.01", warnings[0])
        self.assertNotIn("$12,450.00,", warnings[0])

    def test_backlog_ausente_es_error(self) -> None:
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("WAVE1_BACKLOG.json", errors[0])


class RepositorioActualTest(unittest.TestCase):
    def test_el_repositorio_actual_no_tiene_errores(self) -> None:
        errors, _warnings = check_boundaries.run(REPO_ROOT)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
