"""Tests de la ronda 2 de la CI de LG19: alcance, puerta de `check_repo.py` y workflow.

La CI de la línea (`.github/workflows/legalize.yml`) se cerró en la ronda 1 con tres huecos, y esta
es su regresión:

1. **Alcance corto.** El `grep -vE` del YAML tenía la lista de patrones escrita a mano y no admitía
   ni los ficheros de la ronda (`scripts/check_repo.py`, `docs/lg_ci_r2.md`) ni los nombres con
   dígitos (`lg_ci_r2.py`, `test_lg_ci_r2.py`). Ahora la lista vive en `scripts/lg_ci_r2.py`, es
   única, y aquí se prueba familia por familia: lo de la línea entra y lo ajeno (`sources/`, `src/`,
   `clerk.toml`, `ci.yml`, `normative_impact.py`) sigue fuera.
2. **Suite parcial.** El `discover` filtraba por `test_lg_*.py`, así que `test_normative_impact.py`
   —la suite normativa que la línea usa— no se ejecutaba nunca en la CI de la línea. El workflow
   corre la suite normativa entera y el test lo comprueba sobre el propio YAML.
3. **Flujo parcial verde.** La simulación no comprobaba nada de lo que ella misma publica: un flujo
   `completo` sin tareas en la cola o sin su validación de evidencias quedaba verde, y `STRICT` solo
   cubría las PR contra `main`, así que una PR de integración contra otra rama podía acreditar media
   línea. El veredicto pasa a `scripts/lg_ci_r2.py gate` (determinista y con tests aquí) y el test
   fija que cualquier PR es estricta. No se usa `simulate --strict`: en modo `estructural` ninguna
   evidencia puede verificar contra el `MANIFEST`, así que saldría rojo siempre y no distinguiría
   «no hay traza» de «la traza es una nota en prosa».

Y la puerta nueva de `scripts/check_repo.py`: contrato **estático** de cada etapa (compila y declara
`run(root, events)`), trazabilidad módulo → doc → test, y registro de etapas en `KINDS`. Se prueba
con repos de mentira en un temporal: una etapa ausente es aviso en rama de módulo y error con
`--strict-lg19`; un módulo presente que incumple el contrato, que no compila o que no tiene doc ni
test es error en cualquier contexto.
"""

from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import check_repo  # noqa: E402
import lg_ci_r2  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = REPO_ROOT / ".github" / "workflows" / "legalize.yml"

#: Las seis etapas de la línea, en el orden del flujo. Es la copia de `KINDS` que se espera.
KINDS = ("monitor", "temporal", "grafo", "auditoria", "backlog", "cola")

#: Módulo de mentira con el contrato mínimo: `run(root, events)` y nada más.
VALID_MODULE = '''\
"""Etapa de prueba `lg_@KIND@.py` del contrato de la línea."""

from pathlib import Path


def run(root: Path, events: list[dict]) -> list[dict]:
    return []
'''

INTEGRATOR_MODULE = '''\
"""Integrador de prueba de la línea."""

from pathlib import Path


def run(root: Path, events: list[dict]) -> list[dict]:
    return []
'''


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def doc_for(name: str) -> str:
    """Doc de un módulo de la línea: cita al módulo y a su test, que es la traza que exige la puerta."""
    return (
        f"# lg_{name}\n\n"
        f"`scripts/lg_{name}.py` es el módulo y sus tests viven en "
        f"`tests/normative/test_lg_{name}.py`.\n"
    )


def run_blocks(text: str) -> list[str]:
    """Los bloques `run: |` de un workflow, dedentados y en orden.

    Sin PyYAML (la CI de la línea no tiene dependencias) el YAML se lee a mano: un `run: |` abre un
    bloque escalar y el bloque dura mientras las líneas vayan más sangradas que la clave.
    """
    blocks: list[str] = []
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.strip() == "run: |":
            indent = len(line) - len(line.lstrip())
            index += 1
            body: list[str] = []
            while index < len(lines):
                candidate = lines[index]
                if candidate.strip() and (len(candidate) - len(candidate.lstrip())) <= indent:
                    break
                body.append(candidate)
                index += 1
            while body and not body[0].strip():
                body.pop(0)
            while body and not body[-1].strip():
                body.pop()
            blocks.append(textwrap.dedent("\n".join(body)))
            continue
        index += 1
    return blocks


def step_block(text: str, marker: str) -> str:
    """El comando del paso cuyo `name:` contiene `marker`: bloque `run: |` o línea suelta."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith(("- name:", "name:")) or marker not in stripped:
            continue
        for candidate in lines[index + 1 :]:
            inner = candidate.strip()
            if inner.startswith(("- name:", "- uses:")):
                break
            if inner.startswith("run:"):
                body = inner.split("run:", 1)[1].strip()
                if body not in ("|", ">") and body:
                    return body
                blocks = run_blocks("\n".join(lines[index:]))
                if blocks:
                    return blocks[0]
                break
    raise AssertionError(f"no hay ningún paso con `{marker}` y un `run:`")


class ScopeWhitelistTest(unittest.TestCase):
    """La lista blanca de `scripts/lg_ci_r2.py`: lo de la línea entra y lo demás no."""

    def test_los_ficheros_de_la_ronda_estan_dentro_del_alcance(self) -> None:
        for rel in (
            "scripts/check_repo.py",
            "scripts/lg_ci_r2.py",
            "tests/normative/test_lg_ci_r2.py",
            "tests/normative/test_normative_impact.py",
            "docs/lg_ci_r2.md",
            ".github/workflows/legalize.yml",
            "docs/ADR/056-linea-lg19-grafo-de-citas-y-remisiones.md",
        ):
            with self.subTest(rel=rel):
                self.assertTrue(lg_ci_r2.allowed(rel), f"{rel} debería ser de la línea")

    def test_los_nombres_con_digitos_y_guion_bajo_se_aceptan(self) -> None:
        """Regresión: el patrón de la ronda 1 era `[a-z]+` y rechazaba `lg_ci_r2.py`."""
        for rel in (
            "scripts/lg_ci_r2.py",
            "tests/normative/test_lg_ci_r2.py",
            "docs/lg_ci_r2.md",
            "scripts/lg_monitor.py",
        ):
            with self.subTest(rel=rel):
                self.assertTrue(lg_ci_r2.allowed(rel), rel)

    def test_la_familia_no_admite_mayusculas_ni_rutas_anidadas(self) -> None:
        for rel in (
            "scripts/lg_Monitor.py",
            "docs/LG_monitor.md",
            "tests/normative/test_LG_monitor.py",
            "scripts/sub/lg_monitor.py",
            "docs/lg_monitor.markdown",
        ):
            with self.subTest(rel=rel):
                self.assertFalse(lg_ci_r2.allowed(rel), rel)

    def test_las_fuentes_y_los_modulos_catala_se_rechazan_con_su_motivo(self) -> None:
        for rel, needle in (
            ("sources/MANIFEST.json", "sources/"),
            ("src/lirpf/2026/tarifa.catala_en.md", "src/"),
        ):
            with self.subTest(rel=rel):
                self.assertFalse(lg_ci_r2.allowed(rel))
                self.assertIn(needle, lg_ci_r2.motif(rel))

    def test_los_ficheros_compartidos_se_rechazan(self) -> None:
        for rel in (
            "clerk.toml",
            ".github/workflows/ci.yml",
            "docs/COVERAGE.md",
            "docs/WAVE2_BACKLOG.json",
            "docs/ticket_reports/W2-MD-01__coder.json",
            "scripts/normative_impact.py",
            "scripts/wire_wave2.py",
            "tests/normative/test_check_repo.py",
            "AGENTS.md",
        ):
            with self.subTest(rel=rel):
                self.assertFalse(lg_ci_r2.allowed(rel), rel)
                self.assertTrue(lg_ci_r2.motif(rel), f"{rel} sin motivo de rechazo")

    def test_las_rutas_que_no_salen_de_un_diff_se_rechazan(self) -> None:
        for rel in (
            "/home/pablo/quod/scripts/lg_monitor.py",
            "scripts/../src/lirpf/tarifa.catala_en.md",
            "scripts\\lg_monitor.py",
            "scripts/lg_monitor.py:12",
        ):
            with self.subTest(rel=rel):
                self.assertFalse(lg_ci_r2.allowed(rel), rel)

    def test_un_diff_vacio_es_verde_y_lo_dice(self) -> None:
        report = lg_ci_r2.receipt([])
        self.assertTrue(report["ok"])
        self.assertEqual(report["total"], 0)
        self.assertIn("0 fichero", lg_ci_r2.render(report))

    def test_el_informe_cuenta_aceptados_y_lista_cada_ajeno(self) -> None:
        report = lg_ci_r2.receipt(
            [
                "scripts/lg_ci_r2.py",
                "sources/MANIFEST.json",
                "clerk.toml",
                "",
                "scripts/lg_ci_r2.py",
            ]
        )
        self.assertFalse(report["ok"])
        self.assertEqual(report["aceptados"], 1)
        self.assertEqual(report["total"], 3)
        rutas = [row["ruta"] for row in report["inesperados"]]
        self.assertEqual(rutas, ["sources/MANIFEST.json", "clerk.toml"])

    def test_la_cli_sale_cero_cuando_todo_es_de_la_linea(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            listing = Path(tmp) / "alcance.txt"
            listing.write_text(
                "scripts/lg_ci_r2.py\ntests/normative/test_lg_ci_r2.py\nscripts/check_repo.py\n",
                encoding="utf-8",
            )
            code = lg_ci_r2.main(["scope", "--from-file", str(listing)])
        self.assertEqual(code, 0)

    def test_la_cli_sale_uno_y_nombra_el_fichero_ajeno(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            listing = Path(tmp) / "alcance.txt"
            listing.write_text("scripts/lg_ci_r2.py\nclerk.toml\n", encoding="utf-8")
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = lg_ci_r2.main(["scope", "--from-file", str(listing)])
            self.assertEqual(code, lg_ci_r2.EXIT_AJENO)
            self.assertIn("clerk.toml", buffer.getvalue())

    def test_la_cli_en_json_da_un_informe_reproducible(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            listing = Path(tmp) / "alcance.txt"
            listing.write_text("scripts/lg_ci_r2.py\nsrc/lirpf/tarifa.catala_en.md\n", encoding="utf-8")
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = lg_ci_r2.main(["scope", "--from-file", str(listing), "--json"])
        self.assertEqual(code, lg_ci_r2.EXIT_AJENO)
        report = json.loads(buffer.getvalue())
        self.assertEqual(report["schema"], lg_ci_r2.SCHEMA)
        self.assertFalse(report["ok"])
        self.assertEqual(report["aceptados"], 1)
        self.assertIn("src/", report["inesperados"][0]["motivo"])

    def test_la_cli_sale_dos_si_el_fichero_no_existe(self) -> None:
        code = lg_ci_r2.main(["scope", "--from-file", "/no/existe/alcance.txt"])
        self.assertEqual(code, lg_ci_r2.EXIT_USO)


class CheckRepoGateCase(unittest.TestCase):
    """Base de la puerta: un repo de mentira con lo que la línea necesita."""

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def build(
        self,
        *,
        kinds: tuple[str, ...] = KINDS,
        module_text: str = VALID_MODULE,
        integrator: bool = True,
        docs: bool = True,
        tests: bool = True,
        normative_test: bool = True,
        workflow: bool = True,
        doc_text: str | None = None,
    ) -> None:
        for kind in kinds:
            write(self.root, f"scripts/lg_{kind}.py", module_text.replace("@KIND@", kind))
            if docs:
                write(self.root, f"docs/lg_{kind}.md", doc_text or doc_for(kind))
            if tests:
                write(self.root, f"tests/normative/test_lg_{kind}.py", "")
        if integrator:
            write(self.root, "scripts/lg_integracion.py", INTEGRATOR_MODULE)
            if docs:
                write(self.root, "docs/lg_integracion.md", doc_text or doc_for("integracion"))
            if tests:
                write(self.root, "tests/normative/test_lg_integracion.py", "")
        if normative_test:
            write(self.root, "tests/normative/test_normative_impact.py", "")
        if workflow:
            write(self.root, ".github/workflows/legalize.yml", "name: prueba\n")

    def check(self, *, strict: bool = False) -> tuple[list[str], list[str]]:
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_lg19_line(self.root, errors, warnings, strict=strict)
        return errors, warnings


class Lg19GateTest(CheckRepoGateCase):
    """La puerta LG19 de `scripts/check_repo.py`."""

    def test_la_linea_completa_pasa_sin_errores_ni_avisos(self) -> None:
        self.build()
        self.assertEqual(self.check(), ([], []))

    def test_sin_modulos_es_aviso_y_no_error(self) -> None:
        """Un árbol sin línea LG19 (main, otra oleada) no rompe `check_repo.py`."""
        errors, warnings = self.check()
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("sin empezar", warnings[0])

    def test_sin_modulos_y_en_estricto_es_error(self) -> None:
        errors, _ = self.check(strict=True)
        self.assertEqual(len(errors), 1)
        self.assertIn("sin empezar", errors[0])

    def test_una_etapa_ausente_es_aviso_en_rama_de_modulo(self) -> None:
        self.build(kinds=tuple(kind for kind in KINDS if kind != "cola"))
        errors, warnings = self.check()
        self.assertEqual(errors, [])
        self.assertTrue(any("lg_cola.py" in line for line in warnings), warnings)

    def test_una_etapa_ausente_en_estricto_es_error(self) -> None:
        self.build(kinds=tuple(kind for kind in KINDS if kind != "cola"))
        errors, _ = self.check(strict=True)
        self.assertEqual(len(errors), 1)
        self.assertIn("lg_cola.py", errors[0])

    def test_un_modulo_presente_sin_run_es_error(self) -> None:
        self.build(module_text='"""Sin contrato."""\n\nX = 1\n')
        errors, _ = self.check()
        self.assertTrue(any("no define `run(root, events)`" in line for line in errors), errors)

    def test_la_firma_tiene_que_ser_root_events(self) -> None:
        self.build(module_text='"""Firma mala."""\n\n\ndef run(events: list[dict]) -> list[dict]:\n    return []\n')
        errors, _ = self.check()
        self.assertTrue(any("`(root, events)`" in line for line in errors), errors)

    def test_un_modulo_que_no_compila_es_error(self) -> None:
        self.build(module_text='"""Roto."""\n\n\ndef run(root, events)\n    return []\n')
        errors, _ = self.check()
        self.assertTrue(any("no compila" in line for line in errors), errors)

    def test_sin_documentacion_es_error_de_trazabilidad(self) -> None:
        self.build(docs=False)
        errors, _ = self.check()
        self.assertTrue(any("sin documentación" in line for line in errors), errors)

    def test_sin_test_es_error_de_trazabilidad(self) -> None:
        self.build(tests=False)
        errors, _ = self.check()
        self.assertTrue(any("sin test" in line for line in errors), errors)

    def test_el_doc_tiene_que_citar_al_modulo_y_a_su_test(self) -> None:
        self.build(doc_text="# lg_monitor\n\nSin trazas.\n")
        errors, _ = self.check()
        self.assertTrue(any("no cita `scripts/lg_monitor.py`" in line for line in errors), errors)
        self.assertTrue(
            any("no cita `tests/normative/test_lg_monitor.py`" in line for line in errors), errors
        )

    def test_una_etapa_no_registrada_en_kinds_es_error(self) -> None:
        self.build()
        write(self.root, "scripts/lg_extra.py", VALID_MODULE.replace("@KIND@", "extra"))
        errors, _ = self.check()
        self.assertTrue(any("lg_extra.py" in line and "KINDS" in line for line in errors), errors)

    def test_una_herramienta_sin_contrato_de_etapa_no_es_una_etapa(self) -> None:
        """`lg_ci_r2.py` no es una etapa: no define `run` y nadie la echa en falta en `KINDS`."""
        self.build()
        write(self.root, "scripts/lg_ci_r2.py", '"""Herramienta de alcance."""\n')
        self.assertEqual(self.check(), ([], []))

    def test_sin_integrador_es_aviso_y_en_estricto_error(self) -> None:
        """El integrador también llega con la integración: en la rama de un módulo no está."""
        self.build(integrator=False)
        errors, warnings = self.check()
        self.assertEqual(errors, [])
        self.assertTrue(any("lg_integracion.py" in line for line in warnings), warnings)
        strict_errors, _ = self.check(strict=True)
        self.assertTrue(any("lg_integracion.py" in line for line in strict_errors))

    def test_sin_la_suite_normativa_es_aviso_y_en_estricto_error(self) -> None:
        """En una rama de módulo la suite normativa llega con la integración, como el workflow."""
        self.build(normative_test=False)
        errors, warnings = self.check()
        self.assertEqual(errors, [])
        self.assertTrue(any("test_normative_impact.py" in line for line in warnings), warnings)
        strict_errors, _ = self.check(strict=True)
        self.assertTrue(any("test_normative_impact.py" in line for line in strict_errors))

    def test_sin_el_workflow_es_aviso_y_en_estricto_error(self) -> None:
        self.build(workflow=False)
        errors, warnings = self.check()
        self.assertEqual(errors, [])
        self.assertTrue(any("legalize.yml" in line for line in warnings), warnings)
        strict_errors, _ = self.check(strict=True)
        self.assertTrue(any("legalize.yml" in line for line in strict_errors))

    def test_un_import_de_red_es_aviso(self) -> None:
        self.build(module_text='"""Con red."""\n\nimport urllib.request\n\n\ndef run(root, events):\n    return []\n')
        errors, warnings = self.check()
        self.assertEqual(errors, [])
        self.assertTrue(any("urllib" in line for line in warnings), warnings)

    def test_only_lg19_no_arrastra_las_demas_puertas(self) -> None:
        self.build()

        def explode(*_args: object, **_kwargs: object) -> None:
            raise AssertionError("una puerta que no es de la línea se ha ejecutado")

        with mock.patch.object(check_repo, "ROOT", self.root), mock.patch.object(
            check_repo, "check_sources_manifest", explode
        ), mock.patch.object(check_repo, "check_backlogs", explode), mock.patch.object(
            check_repo, "check_legal_and_boundaries", explode
        ), mock.patch.object(
            check_repo, "check_ticket_reports", explode
        ):
            code = check_repo.main(["--only-lg19"])
        self.assertEqual(code, 0)

    def test_only_lg19_en_estricto_falla_si_falta_una_etapa(self) -> None:
        self.build(kinds=tuple(kind for kind in KINDS if kind != "grafo"))
        with mock.patch.object(check_repo, "ROOT", self.root):
            code = check_repo.main(["--only-lg19", "--strict-lg19"])
        self.assertEqual(code, 1)

    def test_la_puerta_no_ejecuta_los_modulos_ni_recorre_las_fuentes(self) -> None:
        """La puerta es estática: un módulo que revienta al importarse no la tumba."""
        self.build(
            module_text='"""Revienta al importar."""\n\nraise SystemExit("no debería ejecutarse")\n\n\ndef run(root, events):\n    return []\n'
        )
        errors, _ = self.check()
        self.assertEqual(errors, [])

    def test_la_linea_del_repositorio_pasa_la_puerta(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_lg19_line(REPO_ROOT, errors, warnings, strict=True)
        self.assertEqual(errors, [])
        self.assertTrue(
            any("urllib" in line for line in warnings),
            f"se espera el aviso de `urllib` de `lg_monitor.py`: {warnings}",
        )


class WorkflowTest(unittest.TestCase):
    """El workflow de la línea, leído como texto: sus invariantes no pueden volver atrás."""

    def setUp(self) -> None:
        self.text = WORKFLOW.read_text(encoding="utf-8")

    def test_la_suite_normativa_es_completa(self) -> None:
        block = step_block(self.text, "Suite normativa")
        self.assertIn("-s tests/normative", block)
        self.assertIn('test_*.py', block)
        self.assertNotIn("test_lg_*.py", block)

    def test_la_suite_cubre_los_ficheros_de_la_ronda(self) -> None:
        """El patrón `test_*.py` deja entrar a los dos que la ronda 1 no ejecutaba."""
        block = step_block(self.text, "Suite normativa")
        patron = "test_*.py"
        self.assertIn(patron, block)
        for rel in ("tests/normative/test_normative_impact.py", "tests/normative/test_lg_ci_r2.py"):
            self.assertTrue((REPO_ROOT / rel).is_file(), rel)

    def test_cualquier_pr_es_estricta(self) -> None:
        self.assertIn("github.event_name == 'pull_request'", self.text)
        self.assertNotIn("github.base_ref == 'main'", self.text)

    def test_la_integracion_final_sigue_siendo_estricta(self) -> None:
        self.assertIn("refs/heads/feat/lg19-integracion", self.text)
        self.assertIn("refs/heads/main", self.text)

    def test_el_veredicto_del_flujo_lo_da_la_puerta_y_no_el_yaml(self) -> None:
        block = step_block(self.text, "Simulación offline")
        self.assertIn("scripts/lg_ci_r2.py gate", block)
        self.assertIn('if [ "$STRICT" = "true" ]', block)
        self.assertIn("--strict", block)
        self.assertNotIn("simulate --strict", block)
        self.assertNotIn("<<'PY'", block)

    def test_el_alcance_lo_decide_la_lista_unica(self) -> None:
        block = step_block(self.text, "Alcance del cambio")
        self.assertIn("scripts/lg_ci_r2.py scope", block)
        self.assertNotIn("grep -vE", block)
        # Sin la herramienta el paso no puede decidir: falla con un mensaje, no se salta el alcance.
        self.assertIn("if [ ! -f scripts/lg_ci_r2.py ]", block)

    def test_el_alcance_no_se_rompe_sin_ancestro_comun(self) -> None:
        block = step_block(self.text, "Alcance del cambio")
        self.assertIn("git merge-base --quiet", block)
        self.assertIn('origin/$base...HEAD', block)

    def test_el_workflow_ejecuta_la_puerta_de_check_repo(self) -> None:
        block = step_block(self.text, "Puerta LG19")
        self.assertIn("--only-lg19", block)
        self.assertIn("--strict-lg19", block)

    def test_el_workflow_es_de_solo_lectura_y_no_empuja(self) -> None:
        self.assertIn("permissions:\n  contents: read", self.text)
        for forbidden in (
            "contents: write",
            "pull_request_target",
            "git push",
            "--force",
            "secrets.",
        ):
            with self.subTest(forbidden=forbidden):
                self.assertNotIn(forbidden, self.text)

    def test_el_filtro_de_paths_cubre_lo_que_la_rueda_toca(self) -> None:
        head = self.text.split("permissions:")[0]
        for rel in (
            "scripts/lg_*.py",
            "scripts/check_repo.py",
            "tests/normative/test_lg_*.py",
            "tests/normative/test_normative_impact.py",
            "docs/lg_*.md",
            ".github/workflows/legalize.yml",
        ):
            with self.subTest(rel=rel):
                self.assertIn(f'"{rel}"', head)

    def test_todos_los_bloques_run_son_bash_valido(self) -> None:
        blocks = run_blocks(self.text)
        self.assertGreaterEqual(len(blocks), 6)
        for index, block in enumerate(blocks):
            with self.subTest(bloque=index):
                completed = subprocess.run(
                    ["bash", "-n"], input=block, text=True, capture_output=True
                )
                self.assertEqual(completed.returncode, 0, completed.stderr)

    def test_el_yaml_no_lleva_tabuladores_y_cada_paso_se_identifica(self) -> None:
        self.assertNotIn("\t", self.text)
        # Los pasos son los `- ` que cuelgan de `steps:`; las listas de `branches:` y `paths:` no.
        blocks = self.text.split("    steps:\n", 1)
        self.assertEqual(len(blocks), 2, "el job no declara `steps:`")
        steps = [line for line in blocks[1].splitlines() if line.strip().startswith("- ")]
        self.assertGreaterEqual(len(steps), 7)
        for line in steps:
            with self.subTest(paso=line.strip()):
                self.assertTrue(
                    line.strip().startswith(("- name:", "- uses:")),
                    f"paso sin `name` ni `uses`: {line.strip()}",
                )

    def test_los_informes_se_publican_como_artefacto(self) -> None:
        self.assertIn("actions/upload-artifact@v4", self.text)
        self.assertIn("_target/lg19/", self.text)


def flow_report(**overrides: object) -> dict:
    """Informe de flujo de mentira con la forma que publica `lg_integracion.py`."""
    report: dict = {
        "estado": "completo",
        "etapas": [
            {"kind": kind, "status": "ejecutada", "entrada": 1, "salida": 1} for kind in KINDS
        ],
        "resumen": {"reforma": 2, "impacto": 3, "tickets": 4, "revision": 1, "eventos": 9},
        "evidencia": {
            "modo": "estructural",
            "totales": {"forma_ok": 4, "sin_esquema": 0},
            "findings": [],
            "eventos_sin_evidencia": [],
        },
        "pendientes": [],
        "cola_artefactos": [
            {"kind": "cola", "ruta": "_target/lg_cola/queue.json", "existe": True, "tareas": 7}
        ],
        "cola_ficheros": ["queue.json"],
        "queue_dir": "/tmp/cola-lg19",
    }
    report.update(overrides)
    return report


class FlowGateTest(unittest.TestCase):
    """El veredicto sobre el informe del flujo: `lg_ci_r2.py gate`."""

    def check(self, report: object, *, strict: bool = False) -> tuple[list[str], list[str]]:
        return lg_ci_r2.flow_problems(report, strict=strict)

    def test_un_flujo_completo_con_tareas_pasa(self) -> None:
        self.assertEqual(self.check(flow_report()), ([], []))

    def test_un_flujo_incompleto_es_aviso_en_rama_de_modulo(self) -> None:
        errors, warnings = self.check(flow_report(estado="incompleto", pendientes=["cola"]))
        self.assertEqual(errors, [])
        self.assertTrue(any("incompleto" in line for line in warnings), warnings)

    def test_un_flujo_incompleto_es_error_en_estricto(self) -> None:
        errors, _ = self.check(
            flow_report(estado="incompleto", pendientes=["cola", "backlog"]), strict=True
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("cola", errors[0])
        self.assertIn("backlog", errors[0])

    def test_un_flujo_fallido_es_error_en_cualquier_contexto(self) -> None:
        report = flow_report(estado="fallido", pendientes=["grafo"])
        for strict in (False, True):
            with self.subTest(strict=strict):
                errors, _ = self.check(report, strict=strict)
                self.assertTrue(any("fallido" in line for line in errors), errors)

    def test_un_flujo_completo_sin_tareas_es_error(self) -> None:
        report = flow_report(
            cola_artefactos=[{"kind": "cola", "ruta": "x", "existe": False, "tareas": None}]
        )
        errors, _ = self.check(report)
        self.assertTrue(any("ni una tarea" in line for line in errors), errors)

    def test_un_informe_sin_validacion_de_evidencias_es_error(self) -> None:
        errors, _ = self.check(flow_report(evidencia=None))
        self.assertTrue(any("traza" in line for line in errors), errors)

    def test_una_validacion_de_evidencias_incompleta_es_error(self) -> None:
        report = flow_report(evidencia={"modo": "estructural", "totales": {}, "findings": []})
        errors, _ = self.check(report)
        self.assertTrue(any("eventos_sin_evidencia" in line for line in errors), errors)

    def test_un_informe_que_no_es_objeto_es_error(self) -> None:
        for report in ([], "texto", 42, None):
            with self.subTest(report=report):
                errors, _ = self.check(report)
                self.assertEqual(len(errors), 1)

    def test_un_informe_sin_las_claves_del_flujo_es_error(self) -> None:
        report = flow_report()
        for key in ("estado", "etapas", "resumen", "evidencia", "cola_artefactos", "pendientes"):
            with self.subTest(key=key):
                partial = dict(report)
                partial.pop(key)
                errors, _ = self.check(partial)
                self.assertEqual(len(errors), 1)
                self.assertIn(key, errors[0])

    def test_un_estado_desconocido_es_error(self) -> None:
        errors, _ = self.check(flow_report(estado="casi"))
        self.assertTrue(any("desconocido" in line for line in errors), errors)

    def test_los_eventos_sin_evidencia_son_aviso_con_sus_indices(self) -> None:
        """El contrato del evento admite `evidence: []` avisando: no se convierte en error aquí."""
        evidencia = {
            "modo": "estructural",
            "totales": {"forma_ok": 4},
            "findings": [],
            "eventos_sin_evidencia": [7, 8, 9],
        }
        for strict in (False, True):
            with self.subTest(strict=strict):
                errors, warnings = self.check(flow_report(evidencia=evidencia), strict=strict)
                self.assertEqual(errors, [])
                self.assertEqual(len(warnings), 1)
                self.assertIn("7, 8, 9", warnings[0])

    def test_la_cli_del_veredicto_sale_cero_y_uno(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ok = Path(tmp) / "ok.json"
            ok.write_text(json.dumps(flow_report()), encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(lg_ci_r2.main(["gate", "--report", str(ok)]), 0)
            broken = Path(tmp) / "roto.json"
            broken.write_text(json.dumps(flow_report(estado="fallido")), encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(lg_ci_r2.main(["gate", "--report", str(broken)]), 1)
            self.assertEqual(lg_ci_r2.main(["gate", "--report", str(Path(tmp) / "no.json")]), 2)

    def test_la_cli_del_veredicto_en_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "informe.json"
            path.write_text(json.dumps(flow_report(estado="incompleto", pendientes=["cola"])), encoding="utf-8")
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = lg_ci_r2.main(["gate", "--report", str(path), "--strict", "--json"])
        self.assertEqual(code, 1)
        verdict = json.loads(buffer.getvalue())
        self.assertEqual(verdict["schema"], lg_ci_r2.GATE_SCHEMA)
        self.assertTrue(verdict["estricto"])
        self.assertFalse(verdict["ok"])
        self.assertEqual(verdict["errores"][0].count("incompleto"), 1)

    def test_el_resumen_del_flujo_nombra_lo_que_falta(self) -> None:
        report = flow_report(
            estado="incompleto",
            pendientes=["cola"],
            etapas=[
                {"kind": "monitor", "status": "ejecutada", "entrada": 1, "salida": 1},
                {"kind": "cola", "status": "ausente", "entrada": 0, "salida": 0},
            ],
        )
        summary = lg_ci_r2.render_flow(report)
        self.assertIn("etapas sin ejecutar: cola", summary)
        self.assertIn("7 tarea(s)", summary)


class RoundDocsTest(unittest.TestCase):
    """`docs/lg_ci_r2.md` acredita la ronda: alcance, severidades y límites."""

    def setUp(self) -> None:
        self.doc = (REPO_ROOT / "docs" / "lg_ci_r2.md").read_text(encoding="utf-8")

    def test_el_doc_existe_y_documenta_el_alcance(self) -> None:
        for needle in (
            "scripts/lg_ci_r2.py",
            "scripts/check_repo.py",
            "test_normative_impact.py",
            "--strict-lg19",
            "--only-lg19",
            "legalize.yml",
        ):
            with self.subTest(needle=needle):
                self.assertIn(needle, self.doc)

    def test_el_doc_declara_lo_que_no_se_toca(self) -> None:
        for needle in ("sources/", "src/", "clerk.toml", "normative_impact.py"):
            with self.subTest(needle=needle):
                self.assertIn(needle, self.doc)


if __name__ == "__main__":
    unittest.main()
