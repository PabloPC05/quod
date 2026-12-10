"""Tests de `scripts/check_legal_text.py` (comprobaciones mecánicas del texto legal)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_legal_text  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]

LEGAL = (
    "Cuando el adquirente, cesionario, arrendatario o subarrendatario del bien inmueble o del derecho "
    "real que recaiga sobre el mismo sea el cónyuge o un pariente, incluido el afín, hasta el tercer grado "
    "inclusive, el rendimiento neto total no podrá ser inferior al que resulte de las reglas del apartado 2."
)
CURRENT = "El porcentaje medio efectivo será el resultado de multiplicar por 100 el cociente de la renta imputada."
SNAPSHOT = "La cuantía de la reducción se aplicará conforme a la redacción vigente durante el ejercicio 2026."


def build_repo(root: Path) -> None:
    """Repo mínimo: una norma fijada, su instantánea pre2027 y un módulo."""
    (root / "sources").mkdir(parents=True, exist_ok=True)
    current = root / "sources" / "ley.md"
    current.write_text(f"# Ley\n\n{LEGAL}\n\n{CURRENT}\n", encoding="utf-8")
    snapshot = root / "sources" / "ley.pre2027.md"
    snapshot.write_text(f"# Ley\n\n{LEGAL}\n\n{SNAPSHOT}\n", encoding="utf-8")
    (root / "sources" / "MANIFEST.json").write_text(
        json.dumps(
            {
                "norms": [
                    {"id": "LEY", "local_path": "sources/ley.md"},
                    {
                        "id": "LEY_PRE2027",
                        "local_path": "sources/ley.pre2027.md",
                        "snapshot_of": "LEY",
                        "use_for": ["LEY art. 24"],
                    },
                ]
            }
        ),
        encoding="utf-8",
    )


def write_module(root: Path, body: str, *, name: str = "module.catala_en.md") -> Path:
    path = root / "src" / "lirpf" / "2026" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    return path


POST_2012 = (
    "La deducción por inversión en vivienda habitual se aplicará con una base máxima de "
    "9.040 euros anuales en la redacción vigente a partir de 2013."
)


def build_repo_with(root: Path, norms: list[dict], files: dict[str, str]) -> None:
    """Repo mínimo con el MANIFEST y los ficheros de `sources/` que pida el test."""
    (root / "sources").mkdir(parents=True, exist_ok=True)
    for name, body in files.items():
        (root / "sources" / name).write_text(body, encoding="utf-8")
    (root / "sources" / "MANIFEST.json").write_text(json.dumps({"norms": norms}), encoding="utf-8")


def snapshot_repo(root: Path, snapshot_key: str, snapshot_year: int) -> None:
    """Norma fijada de 2026 con una línea posterior a 2012 y su instantánea."""
    build_repo_with(
        root,
        norms=[
            {"id": "LEY", "local_path": "sources/ley.md", "tax_year": 2026},
            {
                "id": "LEY_SNAPSHOT",
                "local_path": "sources/ley.snapshot.md",
                "tax_year": snapshot_year,
                snapshot_key: "LEY",
                "use_for": ["LEY art. 68.1"],
            },
        ],
        files={
            "ley.md": f"# Ley\n\n{LEGAL}\n\n{POST_2012}\n",
            "ley.snapshot.md": f"# Ley\n\n{LEGAL}\n",
        },
    )


class SnapshotKindTest(unittest.TestCase):
    """`snapshot_of` (pre2027) frente a `historical_of` (otro ejercicio) — hallazgo (a) de F3-A."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_snapshot_kind_distingue_las_dos_claves(self) -> None:
        self.assertEqual(check_legal_text.snapshot_kind({"snapshot_of": "LEY"}), "snapshot_of")
        self.assertEqual(check_legal_text.snapshot_kind({"historical_of": "LEY"}), "historical_of")
        self.assertIsNone(check_legal_text.snapshot_kind({"id": "LEY"}))
        self.assertEqual(
            check_legal_text.snapshot_kind({"snapshot_of": "A", "historical_of": "B"}), "conflictiva"
        )

    def test_historical_of_no_marca_la_lirpf_posterior_a_2012(self) -> None:
        snapshot_repo(self.root, "historical_of", 2012)
        write_module(self.root, f"> Module X\n\n## 1. Texto legal\n\n{POST_2012}\n")
        stats: dict = {}
        errors, warnings = check_legal_text.run(self.root, stats=stats)
        self.assertEqual(errors, [], "la redacción posterior a 2012 no es redacción 2027")
        self.assertEqual(warnings, [])
        self.assertEqual(stats["instantaneas_historicas"], 1)
        self.assertEqual(stats["instantaneas_pre2027"], 0)

    def test_snapshot_of_sigue_marcando_la_redaccion_con_efectos_2027(self) -> None:
        snapshot_repo(self.root, "snapshot_of", 2026)
        write_module(self.root, f"> Module X\n\n## 1. Texto legal\n\n{POST_2012}\n")
        stats: dict = {}
        errors, _warnings = check_legal_text.run(self.root, stats=stats)
        self.assertEqual(len(errors), 1)
        self.assertIn("Redacción con efectos 2027", errors[0])
        self.assertEqual(stats["instantaneas_pre2027"], 1)

    def test_historical_of_del_mismo_ejercicio_avisa(self) -> None:
        snapshot_repo(self.root, "historical_of", 2026)
        write_module(self.root, f"> Module X\n\n## 1. Texto legal\n\n{LEGAL}\n")
        errors, warnings = check_legal_text.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("historical_of", warnings[0])
        self.assertIn("snapshot_of", warnings[0])

    def test_snapshot_of_de_otro_ejercicio_no_detecta_2027_y_avisa(self) -> None:
        snapshot_repo(self.root, "snapshot_of", 2012)
        write_module(self.root, f"> Module X\n\n## 1. Texto legal\n\n{POST_2012}\n")
        errors, warnings = check_legal_text.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("otro ejercicio", warnings[0])

    def test_instantanea_con_las_dos_claves_es_error(self) -> None:
        build_repo_with(
            self.root,
            norms=[
                {"id": "LEY", "local_path": "sources/ley.md", "tax_year": 2026},
                {
                    "id": "LEY_SNAPSHOT",
                    "local_path": "sources/ley.snapshot.md",
                    "tax_year": 2026,
                    "snapshot_of": "LEY",
                    "historical_of": "LEY",
                },
            ],
            files={"ley.md": f"# Ley\n\n{LEGAL}\n", "ley.snapshot.md": f"# Ley\n\n{LEGAL}\n"},
        )
        errors, _warnings = check_legal_text.run(self.root, literal_text=False)
        self.assertEqual(len(errors), 1)
        self.assertIn("a la vez", errors[0])

    def test_instantanea_que_cita_una_norma_inexistente_es_error(self) -> None:
        build_repo_with(
            self.root,
            norms=[
                {
                    "id": "LEY_SNAPSHOT",
                    "local_path": "sources/ley.snapshot.md",
                    "tax_year": 2012,
                    "historical_of": "NO_EXISTE",
                }
            ],
            files={"ley.snapshot.md": f"# Ley\n\n{LEGAL}\n"},
        )
        errors, _warnings = check_legal_text.run(self.root, literal_text=False)
        self.assertEqual(len(errors), 1)
        self.assertIn("NO_EXISTE", errors[0])


class CheckLegalTextTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_repo(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def run_checks(self, *, literal_text: bool = True) -> tuple[list[str], list[str]]:
        return check_legal_text.run(self.root, literal_text=literal_text)

    def test_parrafo_identico_no_da_error(self) -> None:
        write_module(self.root, f"> Module X\n\n## 1. Texto legal\n\n{LEGAL}\n")
        errors, warnings = self.run_checks()
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_parrafo_alterado_da_error(self) -> None:
        altered = LEGAL.replace("tercer grado", "cuarto grado")
        write_module(self.root, f"> Module X\n\n## 1. Texto legal\n\n{altered}\n")
        errors, _warnings = self.run_checks()
        self.assertEqual(len(errors), 1)
        self.assertIn("Texto legal alterado", errors[0])
        self.assertIn("module.catala_en.md:5", errors[0])

    def test_prosa_del_agente_no_se_compara(self) -> None:
        prose = (
            "Este módulo modela el límite del rendimiento neto del arrendamiento a familiares con las "
            "decisiones de modelado del ticket W1-04 y remite al auditor para las dudas abiertas."
        )
        write_module(self.root, f"> Module X\n\n{prose}\n")
        errors, _warnings = self.run_checks()
        self.assertEqual(errors, [])

    def test_bloques_de_codigo_encabezados_y_notas_se_ignoran(self) -> None:
        altered = LEGAL.replace("tercer grado", "cuarto grado")
        body = (
            "> Module X\n\n"
            "# Encabezado con el texto legal alterado que no se compara nunca\n\n"
            "- <small>Se modifica el apartado 1 con efectos 1 de enero de 2027.</small>\n\n"
            "```catala\n"
            f"# {altered}\n"
            "```\n"
        )
        write_module(self.root, body)
        errors, _warnings = self.run_checks()
        self.assertEqual(errors, [])

    def test_parrafo_envuelto_en_varias_lineas_se_une(self) -> None:
        wrapped = LEGAL.replace(" el cónyuge", "\n el cónyuge").replace(" tercer grado inclusive", "\n tercer grado inclusive")
        write_module(self.root, f"> Module X\n\n{wrapped}\n")
        errors, _warnings = self.run_checks()
        self.assertEqual(errors, [])

    def test_cita_con_adorno_markdown_cuenta_como_literal(self) -> None:
        write_module(self.root, f"> Module X\n\n- {LEGAL}\n")
        errors, _warnings = self.run_checks()
        self.assertEqual(errors, [])

    def test_redaccion_2027_en_un_modulo_da_error(self) -> None:
        write_module(self.root, f"> Module X\n\n## 1. Texto legal\n\n{CURRENT}\n")
        errors, _warnings = self.run_checks()
        self.assertEqual(len(errors), 1)
        self.assertIn("Redacción con efectos 2027", errors[0])
        self.assertIn("LEY art. 24", errors[0])

    def test_redaccion_2027_fuera_de_los_modulos_no_da_error(self) -> None:
        write_module(self.root, f"> Module X\n\n## 1. Texto legal\n\n{LEGAL}\n")
        errors, _warnings = self.run_checks()
        self.assertEqual(errors, [])

    def test_redaccion_2027_en_un_fichero_de_tests_no_da_error(self) -> None:
        path = self.root / "src" / "lirpf" / "tests" / "test_x.catala_en.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"> Using X\n\n{CURRENT}\n", encoding="utf-8")
        errors, _warnings = self.run_checks()
        self.assertEqual(errors, [])

    def test_condicion_negativa_solo_avisa(self) -> None:
        body = (
            "> Module X\n\n"
            "```catala\n"
            "scope S:\n"
            "  exception e\n"
            "  definition d\n"
            "  under condition\n"
            "    not some_requirement_met\n"
            "  consequence equals $0\n"
            "```\n"
        )
        write_module(self.root, body)
        errors, warnings = self.run_checks()
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("module.catala_en.md:7", warnings[0])

    def test_identificador_con_not_no_avisa(self) -> None:
        body = (
            "> Module X\n\n"
            "```catala\n"
            "scope S:\n"
            "  definition image_rights_conditions_not_met equals\n"
            "    not image_rights_conditions_met\n"
            "```\n"
        )
        write_module(self.root, body)
        _errors, warnings = self.run_checks()
        self.assertEqual(warnings, [])


class RepositorioActualTest(unittest.TestCase):
    def test_el_repositorio_actual_no_tiene_errores(self) -> None:
        errors, _warnings = check_legal_text.run(REPO_ROOT)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
