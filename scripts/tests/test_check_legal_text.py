"""Tests de `scripts/check_legal_text.py` (comprobaciones mecánicas del texto legal)."""

from __future__ import annotations

import contextlib
import io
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
        path = root / "sources" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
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


GALICIA_LEGAL = (
    "El contribuyente podrá deducir de la cuota íntegra autonómica el 5 por ciento de las "
    "cantidades satisfechas en el período por la instalación de climatización renovable en la "
    "vivienda habitual, con un límite de 280 euros por sujeto pasivo."
)
MADRID_LEGAL = (
    "El contribuyente podrá deducir de la cuota íntegra autonómica el 10 por ciento de las "
    "cantidades satisfechas en el período por la adquisición de vivienda habitual en los "
    "municipios con riesgo de despoblación, con un límite de 1.000 euros."
)
LIRPF_LEGAL = (
    "Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, "
    "éste formará parte de la base liquidable general por el importe de esta última y de la base "
    "liquidable del ahorro por el resto."
)
LIRPF_2027 = (
    "La cuantía de la deducción por descendientes se incrementará en 600 euros cuando el "
    "contribuyente tenga dos o más descendientes que generen el mínimo por descendientes."
)


def build_ccaa_repo(root: Path) -> None:
    """Repo mínimo con dos comunidades, la LIRPF fijada y su instantánea pre2027."""
    (root / "sources" / "ccaa" / "2026" / "galicia").mkdir(parents=True, exist_ok=True)
    (root / "sources" / "ccaa" / "2026" / "madrid").mkdir(parents=True, exist_ok=True)
    (root / "sources" / "lirpf.md").write_text(
        f"# LIRPF\n\n{LIRPF_LEGAL}\n\n{LIRPF_2027}\n", encoding="utf-8"
    )
    (root / "sources" / "lirpf.pre2027.md").write_text(f"# LIRPF\n\n{LIRPF_LEGAL}\n", encoding="utf-8")
    (root / "sources" / "ccaa" / "2026" / "galicia" / "ley.md").write_text(
        f"# Ley de Galicia\n\n{GALICIA_LEGAL}\n", encoding="utf-8"
    )
    (root / "sources" / "ccaa" / "2026" / "madrid" / "ley.md").write_text(
        f"# Ley de Madrid\n\n{MADRID_LEGAL}\n", encoding="utf-8"
    )
    build_repo_with(
        root,
        norms=[
            {"id": "LIRPF_35_2006", "local_path": "sources/lirpf.md", "tax_year": 2026},
            {
                "id": "LIRPF_35_2006_PRE2027_A",
                "local_path": "sources/lirpf.pre2027.md",
                "tax_year": 2026,
                "snapshot_of": "LIRPF_35_2006",
                "use_for": ["LIRPF art. 56.2"],
            },
            {
                "id": "CCAA_GALICIA",
                "local_path": "sources/ccaa/2026/galicia/ley.md",
                "tax_year": 2026,
                "ccaa": "galicia",
            },
            {
                "id": "CCAA_MADRID",
                "local_path": "sources/ccaa/2026/madrid/ley.md",
                "tax_year": 2026,
                "ccaa": "madrid",
            },
        ],
        files={},
    )


def write_ccaa_module(root: Path, ccaa: str, name: str, body: str) -> Path:
    path = root / "src" / "ccaa" / "2026" / ccaa / f"{name}.catala_en.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    return path


class FileModeTest(unittest.TestCase):
    """`--file`: solo los módulos indicados y solo las fuentes que pueden citarlos."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        # En macOS el temporal cuelga de un enlace (`/tmp` → `/private/tmp`).
        self.root = Path(self._tmp.name).resolve()
        build_ccaa_repo(self.root)
        self.galicia = write_ccaa_module(
            self.root,
            "galicia",
            "galicia_scale",
            f"> Module Galicia_scale\n\nTexto de `sources/ccaa/2026/galicia/ley.md`.\n\n{GALICIA_LEGAL}\n",
        )
        # Texto alterado de la ley de Madrid: en modo completo es un error.
        self.madrid = write_ccaa_module(
            self.root,
            "madrid",
            "madrid_scale",
            f"> Module Madrid_scale\n\n{MADRID_LEGAL.replace('10 por ciento', '15 por ciento')}\n",
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_sin_file_sigue_revisando_todos_los_modulos(self) -> None:
        errors, _warnings = check_legal_text.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("madrid_scale.catala_en.md", errors[0])

    def test_file_solo_revisa_el_modulo_indicado(self) -> None:
        errors, _warnings = check_legal_text.run(self.root, files=[self.galicia])
        self.assertEqual(errors, [], "el texto alterado de Madrid no es del módulo indicado")

    def test_file_detecta_el_texto_alterado_del_modulo_indicado(self) -> None:
        altered = GALICIA_LEGAL.replace("280 euros", "350 euros")
        write_ccaa_module(self.root, "galicia", "galicia_scale", f"> Module Galicia_scale\n\n{altered}\n")
        errors, _warnings = check_legal_text.run(self.root, files=[self.galicia])
        self.assertEqual(len(errors), 1)
        self.assertIn("Texto legal alterado", errors[0])
        self.assertIn("galicia_scale.catala_en.md", errors[0])

    def test_file_con_varios_modulos_los_revisa_todos(self) -> None:
        errors, _warnings = check_legal_text.run(self.root, files=[self.galicia, self.madrid])
        self.assertEqual(len(errors), 1)
        self.assertIn("madrid_scale.catala_en.md", errors[0])

    def test_file_no_toca_los_avisos_de_los_demas_modulos(self) -> None:
        write_module(
            self.root,
            "> Module X\n\n```catala\nscope S:\n  definition d\n  under condition\n    not some_requirement_met\n  consequence equals $0\n```\n",
            name="other.catala_en.md",
        )
        _errors, warnings = check_legal_text.run(self.root, files=[self.galicia])
        self.assertEqual(warnings, [])

    def test_file_sigue_detectando_la_redaccion_2027_en_su_modulo(self) -> None:
        write_ccaa_module(
            self.root, "galicia", "galicia_scale", f"> Module Galicia_scale\n\n{LIRPF_2027}\n"
        )
        errors, _warnings = check_legal_text.run(self.root, files=[self.galicia])
        self.assertEqual(len(errors), 1)
        self.assertIn("Redacción con efectos 2027", errors[0])

    def test_reachable_norm_ids_cubre_la_ccaa_la_lirpf_y_sus_instantaneas(self) -> None:
        norms = check_legal_text.load_manifest(self.root)
        modules = check_legal_text.resolve_module_files(self.root, [self.galicia])
        self.assertEqual(
            check_legal_text.reachable_norm_ids(self.root, modules, norms),
            {"CCAA_GALICIA", "LIRPF_35_2006", "LIRPF_35_2006_PRE2027_A"},
        )

    def test_reachable_norm_ids_anade_la_norma_citada_por_ruta(self) -> None:
        write_ccaa_module(
            self.root,
            "galicia",
            "galicia_scale",
            "> Module Galicia_scale\n\nTexto fijado en `sources/ccaa/2026/madrid/ley.md`.\n",
        )
        norms = check_legal_text.load_manifest(self.root)
        modules = check_legal_text.resolve_module_files(self.root, [self.galicia])
        selected = check_legal_text.reachable_norm_ids(self.root, modules, norms)
        self.assertIn("CCAA_MADRID", selected)

    def test_modulo_estatal_anual_se_clasifica_por_ejercicio(self) -> None:
        module = write_module(self.root, f"> Module X\n\n{LIRPF_LEGAL}\n")
        norms = check_legal_text.load_manifest(self.root)
        modules = check_legal_text.resolve_module_files(self.root, [module])
        self.assertEqual(
            check_legal_text.reachable_norm_ids(self.root, modules, norms),
            {"LIRPF_35_2006", "LIRPF_35_2006_PRE2027_A"},
        )

    def test_ccaa_sin_norma_en_el_manifest_indexa_todo(self) -> None:
        module = write_ccaa_module(self.root, "galicia", "otro", f"> Module Otro\n\n{GALICIA_LEGAL}\n")
        norms = check_legal_text.load_manifest(self.root)
        bob = {key: value for key, value in norms.items() if key != "CCAA_GALICIA"}
        modules = check_legal_text.resolve_module_files(self.root, [module])
        self.assertIsNone(check_legal_text.reachable_norm_ids(self.root, modules, bob))

    def test_resolve_module_files_rechaza_lo_que_no_es_un_modulo(self) -> None:
        plain = self.root / "src" / "notas.md"
        plain.parent.mkdir(parents=True, exist_ok=True)
        plain.write_text("# notas\n", encoding="utf-8")
        for path, motivo in (
            (self.root / "no_existe.catala_en.md", "no existe"),
            (plain, "no es un módulo Catala"),
            (self.root / "sources" / "lirpf.md", "no es un módulo Catala"),
        ):
            with self.assertRaises(ValueError) as captured:
                check_legal_text.resolve_module_files(self.root, [path])
            self.assertIn(motivo, str(captured.exception))

    def test_resolve_module_files_rechaza_los_tests(self) -> None:
        path = self.root / "src" / "ccaa" / "tests" / "test_x.catala_en.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("> Using X\n", encoding="utf-8")
        with self.assertRaises(ValueError) as captured:
            check_legal_text.resolve_module_files(self.root, [path])
        self.assertIn("tests/", str(captured.exception))

    def test_file_reporta_las_fuentes_indexadas(self) -> None:
        stats: dict = {}
        check_legal_text.run(self.root, files=[self.galicia], stats=stats)
        self.assertEqual(stats["fuentes_indexadas"], 3)
        self.assertEqual(stats["modulos_comprobados"], 1)

    def test_el_modo_file_coincide_con_el_completo_en_su_modulo(self) -> None:
        altered = GALICIA_LEGAL.replace("280 euros", "350 euros")
        write_ccaa_module(self.root, "galicia", "galicia_scale", f"> Module Galicia_scale\n\n{altered}\n")
        completa, _warnings = check_legal_text.run(self.root)
        parcial, _warnings = check_legal_text.run(self.root, files=[self.galicia])
        self.assertEqual(
            [error for error in completa if "galicia_scale" in error], parcial
        )

    def test_main_acepta_file_repetible(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            code = check_legal_text.main(
                ["--root", str(self.root), "--file", str(self.galicia), "--file", str(self.madrid)]
            )
        self.assertEqual(code, 1)

    def test_main_sin_file_sigue_funcionando(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            code = check_legal_text.main(["--root", str(self.root)])
        self.assertEqual(code, 1)


YEAR_2025_TEXT = (
    "El contribuyente podrá aplicar la regla fijada exclusivamente para el ejercicio fiscal "
    "dos mil veinticinco conforme al texto normativo correspondiente."
)
YEAR_2026_TEXT = (
    "El contribuyente podrá aplicar la regla fijada exclusivamente para el ejercicio fiscal "
    "dos mil veintiséis conforme al texto normativo correspondiente."
)


class MultiYearSourceSelectionTest(unittest.TestCase):
    """Cada módulo anual solo indexa y cita las fuentes del mismo ejercicio."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name).resolve()
        build_repo_with(
            self.root,
            norms=[
                {
                    "id": "LIRPF_35_2006_2025",
                    "local_path": "sources/lirpf/2025/ley.md",
                    "tax_year": 2025,
                },
                {
                    "id": "RIRPF_439_2007_2025",
                    "local_path": "sources/lirpf/2025/reglamento.md",
                    "tax_year": 2025,
                },
                {
                    "id": "LIRPF_35_2006_2026",
                    "local_path": "sources/lirpf/2026/ley.md",
                    "tax_year": 2026,
                },
                {
                    "id": "RIRPF_439_2007_2026",
                    "local_path": "sources/lirpf/2026/reglamento.md",
                    "tax_year": 2026,
                },
            ],
            files={
                "lirpf/2025/ley.md": f"# Ley 2025\n\n{YEAR_2025_TEXT}\n",
                "lirpf/2025/reglamento.md": "# Reglamento 2025\n\nDisposición reglamentaria de 2025.\n",
                "lirpf/2026/ley.md": f"# Ley 2026\n\n{YEAR_2026_TEXT}\n",
                "lirpf/2026/reglamento.md": "# Reglamento 2026\n\nDisposición reglamentaria de 2026.\n",
            },
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def write_annual_module(self, year: int, cited_path: str, legal_text: str) -> Path:
        path = self.root / "src" / "lirpf" / str(year) / "module.catala_en.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            f"> Module Annual\n\nReferencia: `{cited_path}`.\n\n{legal_text}\n",
            encoding="utf-8",
        )
        return path

    def test_modulo_2025_se_valida_contra_la_fuente_2025(self) -> None:
        module = self.write_annual_module(2025, "sources/lirpf/2025/ley.md", YEAR_2025_TEXT)
        stats: dict = {}
        errors, _warnings = check_legal_text.run(self.root, files=[module], stats=stats)
        self.assertEqual(errors, [])
        self.assertEqual(stats["fuentes_indexadas"], 2)
        norms = check_legal_text.load_manifest(self.root)
        selected = check_legal_text.reachable_norm_ids(
            self.root, check_legal_text.resolve_module_files(self.root, [module]), norms
        )
        self.assertEqual(selected, {"LIRPF_35_2006_2025", "RIRPF_439_2007_2025"})

    def test_modulo_2025_que_cita_fuente_2026_se_rechaza(self) -> None:
        module = self.write_annual_module(2025, "sources/lirpf/2026/ley.md", YEAR_2026_TEXT)
        errors, _warnings = check_legal_text.run(self.root, files=[module])
        self.assertTrue(any("fuente de otro ejercicio" in error and "2026" in error for error in errors))

    def test_modulo_2026_sigue_validandose_contra_su_fuente(self) -> None:
        module = self.write_annual_module(2026, "sources/lirpf/2026/ley.md", YEAR_2026_TEXT)
        stats: dict = {}
        errors, _warnings = check_legal_text.run(self.root, files=[module], stats=stats)
        self.assertEqual(errors, [])
        self.assertEqual(stats["fuentes_indexadas"], 2)
        norms = check_legal_text.load_manifest(self.root)
        selected = check_legal_text.reachable_norm_ids(
            self.root, check_legal_text.resolve_module_files(self.root, [module]), norms
        )
        self.assertEqual(selected, {"LIRPF_35_2006_2026", "RIRPF_439_2007_2026"})

    def test_modulo_2026_puede_citar_instantanea_historical_of(self) -> None:
        build_repo_with(
            self.root,
            norms=[
                {"id": "LIRPF_35_2006_2026", "local_path": "sources/lirpf/2026/ley.md", "tax_year": 2026},
                {
                    "id": "LIRPF_35_2006_PRE2013",
                    "local_path": "sources/aux/2012/pre2013.md",
                    "tax_year": 2012,
                    "historical_of": "LIRPF_35_2006_2026",
                    "use_for": ["LIRPF art. 68.1 (redacción a 31-12-2012)"],
                },
                {"id": "RIRPF_439_2007_2026", "local_path": "sources/lirpf/2026/reglamento.md", "tax_year": 2026},
            ],
            files={
                "lirpf/2026/ley.md": f"# Ley 2026\n\n{YEAR_2026_TEXT}\n",
                "lirpf/2026/reglamento.md": "# Reglamento 2026\n\nDisposición reglamentaria de 2026.\n",
                "aux/2012/pre2013.md": f"# Ley histórica\n\n{YEAR_2026_TEXT}\n",
            },
        )
        module = self.write_annual_module(2026, "sources/aux/2012/pre2013.md", YEAR_2026_TEXT)
        errors, _warnings = check_legal_text.run(self.root, files=[module])
        self.assertEqual(errors, [])

    def test_snapshot_of_de_otro_ejercicio_sigue_rechazandose(self) -> None:
        build_repo_with(
            self.root,
            norms=[
                {"id": "LIRPF_35_2006_2026", "local_path": "sources/lirpf/2026/ley.md", "tax_year": 2026},
                {
                    "id": "LIRPF_35_2006_2025",
                    "local_path": "sources/lirpf/2025/ley.md",
                    "tax_year": 2025,
                    "snapshot_of": "LIRPF_35_2006_2026",
                    "use_for": ["LIRPF art. 68.1"],
                },
                {"id": "RIRPF_439_2007_2026", "local_path": "sources/lirpf/2026/reglamento.md", "tax_year": 2026},
            ],
            files={
                "lirpf/2026/ley.md": f"# Ley 2026\n\n{YEAR_2026_TEXT}\n",
                "lirpf/2026/reglamento.md": "# Reglamento 2026\n\nDisposición reglamentaria de 2026.\n",
                "lirpf/2025/ley.md": f"# Ley 2025\n\n{YEAR_2026_TEXT}\n",
            },
        )
        module = self.write_annual_module(2026, "sources/lirpf/2025/ley.md", YEAR_2026_TEXT)
        errors, _warnings = check_legal_text.run(self.root, files=[module])
        self.assertTrue(any("fuente de otro ejercicio" in error and "2025" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
