"""Tests de `engine/aeat_evidence_registry.py`: el registro verificable de `tests/golden_aeat/`."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "engine"))

import aeat_evidence_registry as reg  # noqa: E402

CASE = {
    "id": "caso_a",
    "tax_year": 2026,
    "source_exercise": 2026,
    "source": "Manual",
    "inputs": {"Mod_a.Alpha.x": 1},
    "expected_boxes": {"Mod_a.Alpha.y": 2, "Mod_a.Beta_otro.z": 3},
}
MODULE_SRC = "> Module Mod_a\n\n```catala-metadata\ndeclaration scope Alpha:\n  input x content money\n\ndeclaration scope Beta:\n  output z content money\n```\n"


class Tree:
    """Un `src/` y un `tests/golden_aeat/` mínimos en un directorio temporal."""

    def __init__(self, cases: dict[str, object]):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        (base / "src").mkdir()
        (base / "src" / "a.catala_en.md").write_text(MODULE_SRC, encoding="utf-8")
        (base / "tests" / "golden_aeat").mkdir(parents=True)
        for name, raw in cases.items():
            text = raw if isinstance(raw, str) else json.dumps(raw)
            (base / "tests" / "golden_aeat" / f"{name}.json").write_text(text, encoding="utf-8")
        (base / "tests" / "golden_aeat" / "schema.json").write_text("{}", encoding="utf-8")
        self.registry = reg.load_registry(base / "tests" / "golden_aeat", base / "src")

    def close(self):
        self.tmp.cleanup()


class ClassifyTest(unittest.TestCase):
    def test_solo_el_estado_ausente_o_el_oficial_es_oficial(self):
        self.assertEqual(reg.classify_status(None), reg.KIND_OFFICIAL)
        self.assertEqual(reg.classify_status("official_aeat_example"), reg.KIND_OFFICIAL)
        self.assertEqual(reg.classify_status("synthetic_hand_computed_from_boe"), reg.KIND_SYNTHETIC)
        self.assertEqual(reg.classify_status("construido con las tablas"), reg.KIND_UNOFFICIAL)
        self.assertEqual(reg.classify_status("cualquier otra cosa"), reg.KIND_UNOFFICIAL)


class SyntheticTreeTest(unittest.TestCase):
    def build(self, **cases):
        tree = Tree(cases)
        self.addCleanup(tree.close)
        return tree.registry

    def test_resuelve_modulo_scope_alias_y_solo_expected_boxes(self):
        registry = self.build(caso_a=CASE)
        (case,) = registry.cases
        # `inputs` no cuenta; `Beta_otro` es el alias `otro` de Beta.
        self.assertEqual(dict(case.covers), {"Mod_a": frozenset({"Alpha", "Beta"})})

    def test_identifica_por_fichero_e_id_y_rechaza_lo_demas(self):
        registry = self.build(fichero_x=CASE | {"id": "id_distinto"})
        for ref in ("fichero_x", "fichero_x.json", "tests/golden_aeat/fichero_x.json", "id_distinto"):
            self.assertTrue(registry.check(ref, module="Mod_a", scope="Alpha").ok, ref)
        self.assertIn("no existe", registry.check("NO_EXISTE", module="Mod_a").reason)
        self.assertIn("vacía", registry.check("  ", module="Mod_a").reason)

    def test_modulo_por_ruta_y_scope(self):
        registry = self.build(caso_a=CASE)
        self.assertTrue(registry.check("caso_a", module="src/a.catala_en.md", scope="Beta").ok)
        self.assertFalse(registry.check("caso_a", module="src/a.catala_en.md", scope="Gamma").ok)
        self.assertFalse(registry.check("caso_a", module="Otro").ok)

    def test_ficheros_rotos_no_se_registran(self):
        registry = self.build(
            roto="{no es json",
            sin_id={k: v for k, v in CASE.items() if k != "id"},
            estado_vacio=CASE | {"case_status": " "},
            ok=CASE | {"id": "ok"},
        )
        self.assertEqual({c.ref for c in registry.cases}, {"ok"})
        self.assertEqual(set(registry.errors), {"roto.json", "sin_id.json", "estado_vacio.json"})
        self.assertFalse(registry.check("roto", module="Mod_a").ok)

    def test_un_identificador_compartido_es_ambiguo(self):
        registry = self.build(uno=CASE | {"id": "mismo"}, dos=CASE | {"id": "mismo"})
        verdict = registry.check("mismo", module="Mod_a")
        self.assertFalse(verdict.ok)
        self.assertIn("ambigua", verdict.reason)
        self.assertTrue(registry.check("uno", module="Mod_a").ok)

    def test_sintetico_unofficial_y_documental(self):
        registry = self.build(
            sin=CASE | {"id": "sin", "case_status": "synthetic_hand_computed_from_boe"},
            con=CASE | {"id": "con", "case_status": "construido con las tablas"},
            doc=CASE | {"id": "doc", "execution": {"status": "documented", "reason": "x"}},
        )
        self.assertIn("sintético", registry.check("sin", module="Mod_a").reason)
        self.assertIn("no es un ejemplo oficial", registry.check("con", module="Mod_a").reason)
        self.assertIn("documental", registry.check("doc", module="Mod_a").reason)

    def test_modulo_campo_cubre_el_modulo_con_cualquier_scope(self):
        registry = self.build(caso_a=CASE | {"expected_boxes": {"Mod_a.z": 1}})
        self.assertTrue(registry.check("caso_a", module="Mod_a", scope="Cualquiera").ok)


class RealRegistryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = reg.load_registry()
        cls.by_ref = {c.ref: c for c in cls.registry.cases}

    def test_indexa_todos_los_json_reales_sin_errores(self):
        files = {p.stem for p in (ROOT / "tests" / "golden_aeat").glob("*.json")} - {"schema"}
        self.assertEqual(set(self.by_ref), files)
        self.assertEqual(dict(self.registry.errors), {})

    def test_el_estado_de_cada_caso_real_es_el_que_declara_su_json(self):
        for path in (ROOT / "tests" / "golden_aeat").glob("*.json"):
            if path.stem == "schema":
                continue
            raw = json.loads(path.read_text(encoding="utf-8"))
            case = self.by_ref[path.stem]
            self.assertEqual(case.case_status, raw.get("case_status"), path.name)
            self.assertEqual(case.case_id, raw["id"], path.name)
            self.assertEqual(
                case.official, raw.get("case_status") in (None, "official_aeat_example"), path.name
            )

    def test_los_sinteticos_de_wave1_no_son_oficiales_y_cada_caso_cubre_algun_modulo(self):
        synthetic = [c for c in self.registry.cases if c.kind == reg.KIND_SYNTHETIC]
        self.assertGreaterEqual(len(synthetic), 8)
        self.assertFalse(any(c.official for c in synthetic))
        for case in self.registry.cases:
            self.assertTrue(case.covers, f"{case.ref}: ninguna clave de expected_boxes resolvió contra src/")

    def test_los_modulos_resueltos_existen_en_src(self):
        modules = reg.SourceIndex.from_directory().modules
        for case in self.registry.cases:
            self.assertLessEqual(set(case.covers), modules, case.ref)

    def test_el_documental_real_no_es_ejecutable(self):
        self.assertFalse(self.by_ref["aeat_cuota_integra_estatal"].executable)


if __name__ == "__main__":
    unittest.main()
