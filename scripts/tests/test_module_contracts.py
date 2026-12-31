"""Tests de `module_contracts.py`: localización de contratos y validez del registro de cierres."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import module_contracts as mc  # noqa: E402

CLOSURE = {
    "module": "Madrid_module",
    "checks": 3,
    "failed_checks": 0,
    "skipped_checks": 0,
    "open_doubts": 1,
    "blocking_doubts": 0,
    "sha256": "0" * 64,
}


class PathsTest(unittest.TestCase):
    def test_target_y_directorio_de_tests_siguen_el_area(self) -> None:
        self.assertEqual(mc.clerk_target_for("src/ccaa/2026/madrid/x.catala_en.md"), "ccaa_2026")
        self.assertEqual(mc.clerk_target_for("src/lis/2026/x.catala_en.md"), "lis_2026")
        self.assertEqual(mc.tests_dir_for("src/lis/2026/x.catala_en.md"), "src/lis/tests/")
        with self.assertRaises(ValueError):
            mc.clerk_target_for("docs/x.catala_en.md")

    def test_los_contratos_salen_ordenados_y_se_buscan_por_nombre(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(mc.contract_paths(root), [])
            (root / "contracts").mkdir()
            for name in ("b", "a"):
                (root / "contracts" / f"{name}.json").write_text("{}", encoding="utf-8")
            self.assertEqual([path.stem for path in mc.contract_paths(root)], ["a", "b"])
            self.assertEqual(mc.find_contract(root, "b"), root / "contracts" / "b.json")
            self.assertIsNone(mc.find_contract(root, "c"))


class RegistryProblemsTest(unittest.TestCase):
    def problems(self, payload: object | None) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            if payload is not None:
                (root / "docs").mkdir()
                text = payload if isinstance(payload, str) else json.dumps(payload)
                (root / mc.REGISTRY_REL).write_text(text, encoding="utf-8")
            return mc.registry_problems(root)

    def closure_problems(self, role: str = "coder", **overrides: object) -> list[str]:
        return self.problems({"tickets": {"W2-M-99": {role: {**CLOSURE, **overrides}}}})

    def test_un_cierre_valido_pasa(self) -> None:
        self.assertEqual(self.closure_problems(), [])

    def test_sin_registro_o_ilegible_se_falla(self) -> None:
        for payload in (None, "{", {"tickets": {}}, {"otra": 1}, {"tickets": {"W2-M-99": {}}}):
            with self.subTest(payload=payload):
                self.assertEqual(len(self.problems(payload)), 1)

    def test_cada_defecto_del_cierre_se_rechaza(self) -> None:
        cases = (
            ({"failed_checks": 1}, "en rojo"),
            ({"blocking_doubts": 2}, "bloquean el cierre"),
            ({"checks": "3"}, "contadores no válidos"),
            ({"open_doubts": True}, "contadores no válidos"),
            ({"sha256": "abc"}, "huella"),
            ({"module": ""}, "falta 'module'"),
        )
        for overrides, expected in cases:
            with self.subTest(overrides=overrides):
                problems = self.closure_problems(**overrides)
                self.assertEqual(len(problems), 1, problems)
                self.assertIn(expected, problems[0])

    def test_un_rol_desconocido_se_rechaza(self) -> None:
        self.assertIn("rol desconocido", self.closure_problems(role="revisor")[0])


if __name__ == "__main__":
    unittest.main()
