"""Tests de `scripts/cross_check_wave2.py` (cruce ciego Coder × Oracle de la Oleada 2).

Desde el ADR 013 el cruce también corre sobre un ticket de un fragmento estatal
(`docs/wave4_backlog/sociedades.json`), con los dos ficheros que declara ese ticket.

No se invoca Catala ni `git` de verdad: se inyecta el ejecutor de comandos, que además crea el
worktree temporal en un directorio de verdad para comprobar que el cruce lee su fichero del Oracle
y que **siempre** lo limpia, también cuando algo falla.
"""

from __future__ import annotations

import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import cross_check_wave2 as cc  # noqa: E402

TICKET_ID = "W2-GA-01"
MODULE = "Galicia_scale"
ORACLE_FILE = "src/ccaa/tests/test_galicia_scale_oracle.catala_en.md"
CODER_FILE = "src/ccaa/tests/test_galicia_scale.catala_en.md"
CODER_MODULE_FILE = "src/ccaa/2026/galicia/galicia_scale.catala_en.md"
CODER_SENTINEL = "# CODIGO_DEL_CODER_QUE_EL_ORACLE_NO_PUEDE_VER"

DISPLAY_NAME = {"ocaml": "OCaml", "python": "Python", "c": "C"}


def summary_row(backend: str, *, failed: int = 0, passed: int = 71) -> str:
    """Salida de `clerk test` como la imprime de verdad, para un backend."""
    name = DISPLAY_NAME.get(backend, backend)
    total = passed + failed
    ratio = 100 if failed == 0 else round(100 * passed / total)
    title = "ALL TESTS PASSED" if failed == 0 else "TESTS FAILED"
    lines = [
        f"┏━━━━━━━━━━━━━━━━━━━━━━━━━━  {title}  ━━━━━━━━━━━━━━━━━━━━━━━━━━┓",
        "┃                     FAILED     PASSED      TOTAL      RATIO                  ┃",
        f"┃   {name:<8}{failed:>13}{passed:>11}{total:>11}{ratio:>8} %                  ┃",
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛",
    ]
    if failed:
        lines.insert(
            0,
            "\x1b[1;31m[ERROR]\x1b[m At src/ccaa/tests/test_galicia_scale_oracle.catala_en.md"
            ":1041.3-1041.58: this assertion doesn't hold",
        )
    return "\n".join(lines) + "\n"


GREEN_OUTPUT = summary_row("python")
RED_OUTPUT = summary_row("python", failed=3, passed=68)

GARBLED_OUTPUT = """\
Error: cannot compile the test program
"""

ORACLE_OK = f"""> Using {MODULE}

# Tests (Oracle) — {TICKET_ID}

```catala
#[test]
declaration scope Test_Galicia_Base_0_00:
  output result scope {MODULE}.GaliciaGeneralScale
```
"""

# Ticket con la puerta de fronteras activa: un umbral en dinero y las cuatro clases de borde.
BOUNDARY_TICKET = {
    "boundary_thresholds": ["$12,450.00"],
    "edge_classes": [
        "negative_money",
        "zero_divisor",
        "empty_and_singleton_list",
        "boundary_dates",
    ],
}

# Fichero de tests que cubre los tres puntos del umbral (`u-0.01`, `u`, `u+0.01`) y las cuatro
# clases de entrada con la evidencia exacta que busca `scripts/check_boundaries.py`.
BOUNDARIES_OK = """\
# tests de frontera

```catala
#[test]
declaration scope Test_Galicia_Base_12449_99:
  output result content money equals $12,449.99

#[test]
declaration scope Test_Galicia_Base_12450_00:
  output result content money equals $12,450.00

#[test]
declaration scope Test_Galicia_Base_12450_01:
  output result content money equals $12,450.01

#[test]
declaration scope Test_Galicia_Negative:
  output result content money equals -$1,000.00

#[test]
declaration scope Test_Galicia_Zero_Divisor:
  definition galicia_sharing_base equals 0

#[test]
declaration scope Test_Galicia_Lists:
  output vacia content list of money equals []
  output unitaria content list of money equals [$1,000.00]

#[test]
declaration scope Test_Galicia_Leap:
  output fecha content date equals |2024-02-29|
```
"""

# El mismo fichero sin el punto superior del umbral: le falta `u+0.01`.
BOUNDARIES_MISSING_TOP = BOUNDARIES_OK.replace("$12,450.01", "$12,450.02")

# Y sin el importe negativo: le falta la evidencia de `negative_money`.
BOUNDARIES_MISSING_EDGE = BOUNDARIES_OK.replace("-$1,000.00", "$1,000.00")

# Y sin las dos cosas: ni `u+0.01` ni la evidencia de `negative_money`.
BOUNDARIES_MISSING_TOP_AND_EDGE = BOUNDARIES_MISSING_TOP.replace("-$1,000.00", "$1,000.00")


class FakeExecutor:
    """Ejecutor inyectado: responde por comando y apunta todo lo que se le pide."""

    def __init__(self, *, files: dict[str, str] | None = None, outputs: dict[str, str] | None = None):
        self.calls: list[tuple[list[str], Path]] = []
        self.temp_dir: Path | None = None
        self.worktree: Path | None = None
        self.files = dict(files or {})
        self.outputs = dict(outputs or {})
        self.fail: set[str] = set()

    def __call__(self, argv, cwd):  # type: ignore[no-untyped-def]
        argv = [str(argument) for argument in argv]
        cwd = Path(cwd)
        self.calls.append((argv, cwd))
        if argv[0] == cc.CLERK_SLOT:
            # Dentro del devShell (`IN_NIX_SHELL`) no hay `nix develop --command` delante: se
            # enruta igual que la forma completa, pero se apunta tal como llegó.
            argv = ["nix", "develop", "--command", *argv]
        head = argv[0]

        if head == "mktemp":
            if "mktemp" in self.fail:
                return cc.CommandResult(1, "", "mktemp: no queda espacio")
            self.temp_dir = Path(tempfile.mkdtemp())
            return cc.CommandResult(0, f"{self.temp_dir}\n")

        if head == "git" and argv[1] == "worktree" and argv[2] == "add":
            if "add" in self.fail:
                return cc.CommandResult(1, "", "fatal: invalid reference: main")
            self.worktree = Path(argv[4])
            self.worktree.mkdir(parents=True, exist_ok=True)
            for rel, content in self.files.items():
                path = self.worktree / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
            return cc.CommandResult(0)

        if head == "git" and argv[1] == "merge":
            if "merge" in self.fail:
                return cc.CommandResult(1, "", "CONFLICT (content): Merge conflict")
            return cc.CommandResult(0)

        if head == "git" and argv[1] == "worktree" and argv[2] == "remove":
            if "remove" in self.fail:
                return cc.CommandResult(1, "", "fatal: worktree no encontrado")
            shutil.rmtree(Path(argv[4]), ignore_errors=True)
            return cc.CommandResult(0)

        if head == "nix":
            # `clerk` va siempre dentro de la plaza de compilación compartida (`clerk_slot.sh`).
            argv = [a for a in argv if a != cc.CLERK_SLOT]
            command = argv[4]
            if command == "typecheck":
                if "typecheck" in self.fail:
                    return cc.CommandResult(1, "", "Error: typecheck failed")
                return cc.CommandResult(0, "typecheck OK")
            backend = argv[argv.index("--backend") + 1]
            rel = argv[-1]
            return cc.CommandResult(
                0, self.outputs.get(f"{backend}|{rel}", summary_row(backend))
            )

        return cc.CommandResult(0)

    @property
    def argv_list(self) -> list[list[str]]:
        return [argv for argv, _cwd in self.calls]

    def commands(self, *prefix: str) -> list[list[str]]:
        return [argv for argv in self.argv_list if argv[: len(prefix)] == list(prefix)]


def build_repo(root: Path, *, ticket_overrides: dict | None = None) -> None:
    """Repo sintético con el ticket en la fusión del Integrador y el módulo del Coder."""
    ticket = {
        "id": TICKET_ID,
        "ccaa": "galicia",
        "wave": 2,
        "module_name": MODULE,
        "target_file": CODER_MODULE_FILE,
        "test_file": CODER_FILE,
        "oracle_test_file": ORACLE_FILE,
        "articles": ["Galicia 4"],
        "edge_classes_strict": True,
    }
    ticket.update(ticket_overrides or {})
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "WAVE2_BACKLOG.json").write_text(
        json.dumps({"wave": 2, "tickets": [ticket]}), encoding="utf-8"
    )
    (root / CODER_MODULE_FILE).parent.mkdir(parents=True, exist_ok=True)
    (root / CODER_MODULE_FILE).write_text(
        f"> Module {MODULE}\n\n{CODER_SENTINEL}\n", encoding="utf-8"
    )


_ENVIRON_PATCH = mock.patch.dict("os.environ")


def setUpModule() -> None:  # noqa: N802 (nombre que fija unittest)
    """Los tests fijan la forma `nix develop --command`: se aíslan del devShell de quien los corre."""
    _ENVIRON_PATCH.start()
    import os

    os.environ.pop("IN_NIX_SHELL", None)


def tearDownModule() -> None:  # noqa: N802
    _ENVIRON_PATCH.stop()


class TemporaryRepoTest(unittest.TestCase):
    # Claves que el test añade al ticket del backlog (umbrales y clases de borde, sobre todo).
    ticket_overrides: dict = {}

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_repo(self.root, ticket_overrides=self.ticket_overrides)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def run_cross_check(self, executor: FakeExecutor, **overrides) -> dict:
        options = {
            "base": "main",
            "backends": cc.BACKENDS,
            "run": executor,
        }
        options.update(overrides)
        return cc.cross_check(
            self.root, TICKET_ID, "t3/coder", "t3/oracle", **options
        )


class CruceEnVerdeTest(TemporaryRepoTest):
    def test_reporta_las_cifras_de_cada_backend_y_de_cada_fichero(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        report = self.run_cross_check(executor)
        self.assertTrue(report["ok"], report["problems"])
        self.assertEqual(report["typecheck"]["status"], "ok")
        for role, rel in (("oracle", ORACLE_FILE), ("coder", CODER_FILE)):
            for backend in cc.BACKENDS:
                data = report["files"][role][backend]
                self.assertEqual(data["status"], "ok")
                self.assertEqual((data["passed"], data["failed"], data["total"]), (71, 0, 71))
                self.assertIn(
                    ["nix", "develop", "--command", cc.CLERK_SLOT, "clerk", "test", "--backend",
                     backend, "--color=never", rel],
                    executor.argv_list,
                )

    def test_el_worktree_queda_siempre_en_un_directorio_de_mktemp(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        self.run_cross_check(executor)
        self.assertIn(["mktemp", "-d"], executor.argv_list)
        added = executor.commands("git", "worktree", "add")
        self.assertEqual(len(added), 1)
        worktree_path = Path(added[0][4])
        self.assertIsNotNone(executor.temp_dir)
        self.assertEqual(worktree_path.parent, executor.temp_dir)
        self.assertEqual(
            added[0], ["git", "worktree", "add", "--detach", str(worktree_path), "main"]
        )

    def test_fusiona_las_dos_ramas_sobre_la_base(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        self.run_cross_check(executor)
        merges = executor.commands("git", "merge")
        self.assertEqual([argv[-1] for argv in merges], ["t3/coder", "t3/oracle"])

    def test_elimina_el_worktree_y_el_temporal_al_terminar(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        report = self.run_cross_check(executor)
        self.assertTrue(report["worktree"]["removed"])
        self.assertEqual(len(executor.commands("git", "worktree", "remove", "--force")), 1)
        assert executor.temp_dir is not None
        self.assertFalse(executor.temp_dir.exists())

    def test_el_ticket_sin_umbrales_ni_clases_no_abre_la_puerta(self) -> None:
        """Un ticket sin umbrales ni `edge_classes` no tiene nada que exigir en fronteras."""
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        report = self.run_cross_check(executor)
        self.assertTrue(report["ok"], report["problems"])
        self.assertEqual(report["boundaries"]["problems"], [])
        self.assertEqual(report["boundaries"]["per_role"], {"coder": [], "oracle": []})

    def test_el_resumen_no_incluye_el_codigo_del_coder(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        report = self.run_cross_check(executor)
        rendered = cc.render_report(report) + json.dumps(report, ensure_ascii=False)
        self.assertNotIn(CODER_SENTINEL, rendered)
        self.assertIn("CRUCE EN VERDE", cc.render_report(report))


class ContratoDelOracleTest(TemporaryRepoTest):
    def test_un_fichero_que_no_empieza_por_su_using_es_un_problema(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: "> Using Otro_modulo\n"})
        report = self.run_cross_check(executor)
        self.assertFalse(report["ok"])
        joined = " ".join(report["contract_problems"])
        self.assertIn(f"no empieza por `> Using {MODULE}`", joined)

    def test_un_scope_sin_marca_propia_es_un_problema(self) -> None:
        oracle = f"> Using {MODULE}\n\ndeclaration scope Test_Otra_Comunidad_X:\n  output x content money\n"
        report = self.run_cross_check(FakeExecutor(files={ORACLE_FILE: oracle}))
        self.assertFalse(report["ok"])
        self.assertIn(
            "no lleva ninguna marca propia del ticket",
            " ".join(report["contract_problems"]),
        )

    def test_un_fichero_sin_scopes_es_un_problema(self) -> None:
        report = self.run_cross_check(FakeExecutor(files={ORACLE_FILE: f"> Using {MODULE}\n"}))
        self.assertIn("no declara ningún `declaration scope`", " ".join(report["contract_problems"]))

    def test_una_rama_que_no_aporta_el_fichero_del_oracle_es_un_problema(self) -> None:
        executor = FakeExecutor(files={})
        report = self.run_cross_check(executor)
        self.assertFalse(report["ok"])
        self.assertIn("no aporta el fichero declarado", " ".join(report["problems"]))
        assert executor.temp_dir is not None
        self.assertFalse(executor.temp_dir.exists())

    def test_los_scopes_con_marca_propia_pasan(self) -> None:
        self.assertEqual(cc.oracle_contract_problems(ORACLE_OK, TICKET_ID, MODULE), [])
        for scope in (
            "Test_Galicia_Base_0_00",
            "Test_Oracle_Galicia_Art4_Dos",
            "Test_W2GA01_Base_0_00",
            "Art4bis_Galicia_Scale",
        ):
            text = f"> Using {MODULE}\n\ndeclaration scope {scope}:\n  output x content money\n"
            self.assertEqual(cc.oracle_contract_problems(text, TICKET_ID, MODULE), [], scope)

    def test_las_marcas_del_ticket_son_su_comunidad_su_modulo_y_su_id(self) -> None:
        self.assertEqual(
            cc.own_markers("W2-M-12", "Madrid_mortgage_interest_deductions"),
            ("Madrid", "Madrid_mortgage_interest_deductions", "W2M12"),
        )


class LimpiezaTest(TemporaryRepoTest):
    """El worktree es desechable: se elimina también cuando el cruce falla."""

    def assert_cleaned(self, executor: FakeExecutor) -> None:
        self.assertEqual(len(executor.commands("git", "worktree", "remove", "--force")), 1)
        assert executor.temp_dir is not None
        self.assertFalse(executor.temp_dir.exists())

    def test_una_fusion_fallida_no_deja_el_worktree(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        executor.fail.add("merge")
        report = self.run_cross_check(executor)
        self.assertFalse(report["ok"])
        self.assertIn("falló", " ".join(report["problems"]))
        self.assert_cleaned(executor)

    def test_unos_tests_en_rojo_no_dejan_el_worktree(self) -> None:
        executor = FakeExecutor(
            files={ORACLE_FILE: ORACLE_OK},
            outputs={f"python|{ORACLE_FILE}": RED_OUTPUT},
        )
        report = self.run_cross_check(executor)
        self.assertFalse(report["ok"])
        self.assertEqual(report["files"]["oracle"]["python"]["failed"], 3)
        self.assertEqual(report["files"]["oracle"]["python"]["passed"], 68)
        self.assert_cleaned(executor)

    def test_un_typecheck_en_rojo_no_deja_el_worktree_ni_corre_tests(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        executor.fail.add("typecheck")
        report = self.run_cross_check(executor)
        self.assertFalse(report["ok"])
        self.assertEqual(report["typecheck"]["status"], "fail")
        self.assertEqual(executor.commands("nix", "develop", "--command", cc.CLERK_SLOT, "clerk", "test"), [])
        self.assert_cleaned(executor)

    def test_un_worktree_que_no_se_puede_crear_no_deja_el_temporal(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        executor.fail.add("add")
        report = self.run_cross_check(executor)
        self.assertFalse(report["ok"])
        self.assertIn("git worktree add", " ".join(report["problems"]))
        assert executor.temp_dir is not None
        self.assertFalse(executor.temp_dir.exists())

    def test_un_mktemp_fallido_se_reporta_sin_worktree(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        executor.fail.add("mktemp")
        report = self.run_cross_check(executor)
        self.assertFalse(report["ok"])
        self.assertIn("mktemp", " ".join(report["problems"]))
        self.assertEqual(executor.commands("git", "worktree", "add"), [])

    def test_si_el_worktree_no_se_puede_quitar_el_cruce_no_es_verde(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        executor.fail.add("remove")
        report = self.run_cross_check(executor)
        self.assertFalse(report["ok"])
        self.assertFalse(report["worktree"]["removed"])
        self.assertEqual(len(executor.commands("git", "worktree", "prune")), 1)


class FronterasTest(TemporaryRepoTest):
    """Puerta de fronteras y clases de borde: sin ellas el cruce no puede ser verde."""

    ticket_overrides = BOUNDARY_TICKET

    def oracle_text(self, body: str) -> str:
        """Fichero del Oracle con su `> Using` y el cuerpo de fronteras del test."""
        return f"> Using {MODULE}\n\n{body}"

    def test_un_umbral_sin_el_punto_superior_deja_el_cruce_en_rojo(self) -> None:
        executor = FakeExecutor(
            files={
                CODER_FILE: BOUNDARIES_MISSING_TOP,
                ORACLE_FILE: self.oracle_text(BOUNDARIES_MISSING_TOP),
            }
        )
        report = self.run_cross_check(executor)

        self.assertFalse(report["ok"])
        problems = " ".join(report["boundaries"]["problems"])
        self.assertIn("$12,450.01", problems)
        self.assertIn("fronteras incompletas", problems)
        # El cruce no se salta los tests: corre igual y el hueco va aparte.
        self.assertEqual(report["files"]["oracle"]["python"]["status"], "ok")

    def test_una_clase_de_borde_sin_evidencia_deja_el_cruce_en_rojo(self) -> None:
        executor = FakeExecutor(
            files={
                CODER_FILE: BOUNDARIES_MISSING_EDGE,
                ORACLE_FILE: self.oracle_text(BOUNDARIES_MISSING_EDGE),
            }
        )
        report = self.run_cross_check(executor)

        self.assertFalse(report["ok"])
        problems = " ".join(report["boundaries"]["problems"])
        self.assertIn("negative_money", problems)

    def test_las_fronteras_y_las_cuatro_clases_completas_pasan(self) -> None:
        executor = FakeExecutor(
            files={CODER_FILE: BOUNDARIES_OK, ORACLE_FILE: self.oracle_text(BOUNDARIES_OK)}
        )
        report = self.run_cross_check(executor)

        self.assertTrue(report["ok"], report["boundaries"]["problems"])
        self.assertEqual(report["boundaries"]["problems"], [])
        self.assertEqual(report["boundaries"]["per_role"], {"coder": [], "oracle": []})

    def test_cada_hueco_se_atribuye_al_fichero_de_su_rol(self) -> None:
        """El Oracle recibe su hueco, y solo el suyo: lo del Coder se queda en el Coder."""
        executor = FakeExecutor(
            files={
                CODER_FILE: BOUNDARIES_MISSING_TOP,
                ORACLE_FILE: self.oracle_text(BOUNDARIES_MISSING_TOP_AND_EDGE),
            }
        )
        report = self.run_cross_check(executor)
        per_role = report["boundaries"]["per_role"]
        coder, oracle = " ".join(per_role["coder"]), " ".join(per_role["oracle"])

        self.assertFalse(report["ok"])
        # El Coder solo tiene el hueco del umbral; el importe negativo lo aporta su fichero.
        self.assertIn("$12,450.01", coder)
        self.assertNotIn("negative_money", coder)
        # El Oracle tiene los dos huecos de su fichero, sin una sola ruta del Coder.
        self.assertIn("$12,450.01", oracle)
        self.assertIn("negative_money", oracle)
        self.assertNotIn(CODER_FILE, oracle)
        self.assertEqual(len(report["boundaries"]["problems"]), 1)

    def test_la_puerta_es_del_conjunto_de_ficheros_del_ticket(self) -> None:
        """El hueco de un fichero que cubre el otro no bloquea: manda el conjunto, como en repo."""
        executor = FakeExecutor(
            files={
                CODER_FILE: BOUNDARIES_MISSING_EDGE,
                ORACLE_FILE: self.oracle_text(BOUNDARIES_OK),
            }
        )
        report = self.run_cross_check(executor)

        self.assertTrue(report["ok"], report["boundaries"]["problems"])
        self.assertEqual(report["boundaries"]["problems"], [])

    def test_solo_cuentan_los_ficheros_del_ticket(self) -> None:
        """Un fichero suelto del worktree fusionado no tapa el hueco: la puerta es del ticket."""
        ajeno = "src/ccaa/tests/test_otro_ticket.catala_en.md"
        executor = FakeExecutor(
            files={
                CODER_FILE: BOUNDARIES_MISSING_TOP,
                ORACLE_FILE: self.oracle_text(BOUNDARIES_MISSING_TOP),
                ajeno: BOUNDARIES_OK,
            }
        )
        report = self.run_cross_check(executor)

        self.assertFalse(report["ok"])
        self.assertIn("$12,450.01", " ".join(report["boundaries"]["problems"]))
        self.assertNotIn(ajeno, " ".join(report["boundaries"]["problems"]))

    def test_el_resumen_legible_lista_los_huecos_y_queda_en_rojo(self) -> None:
        executor = FakeExecutor(
            files={
                CODER_FILE: BOUNDARIES_MISSING_TOP,
                ORACLE_FILE: self.oracle_text(BOUNDARIES_MISSING_TOP),
            }
        )
        report = self.run_cross_check(executor)
        rendered = cc.render_report(report)

        self.assertIn("Fronteras y clases de borde: ", rendered)
        self.assertIn("$12,450.01", rendered)
        self.assertIn("CRUCE EN ROJO", rendered)

    def test_el_cli_sale_con_1_si_faltan_fronteras(self) -> None:
        executor = FakeExecutor(
            files={
                CODER_FILE: BOUNDARIES_MISSING_TOP,
                ORACLE_FILE: self.oracle_text(BOUNDARIES_MISSING_TOP),
            }
        )
        output = io.StringIO()
        with mock.patch.object(cc, "run_command", executor), contextlib.redirect_stdout(output):
            code = cc.main(
                [
                    "--root",
                    str(self.root),
                    TICKET_ID,
                    "--coder-branch",
                    "t3/coder",
                    "--oracle-branch",
                    "t3/oracle",
                    "--json",
                ]
            )
        report = json.loads(output.getvalue())
        self.assertEqual(code, 1)
        self.assertFalse(report["ok"])
        self.assertTrue(report["boundaries"]["problems"])


class ParseoTest(unittest.TestCase):
    def test_cifras_de_un_cruce_en_verde(self) -> None:
        parsed = cc.parse_test_output(GREEN_OUTPUT)
        self.assertEqual(parsed["status"], "ok")
        self.assertEqual(
            parsed["backends"]["python"],
            {"failed": 0, "passed": 71, "total": 71, "ratio": "100 %", "status": "ok"},
        )

    def test_cifras_y_aserciones_de_un_cruce_en_rojo(self) -> None:
        parsed = cc.parse_test_output(RED_OUTPUT)
        self.assertEqual(parsed["status"], "fail")
        self.assertEqual(parsed["backends"]["python"]["failed"], 3)
        self.assertEqual(len(parsed["failed_assertions"]), 1)
        assertion = parsed["failed_assertions"][0]
        self.assertEqual(assertion["location"], ORACLE_FILE + ":1041.3-1041.58")
        self.assertEqual(assertion["message"], "this assertion doesn't hold")

    def test_una_salida_que_no_se_entiende_es_un_error(self) -> None:
        self.assertEqual(cc.parse_test_output(GARBLED_OUTPUT)["status"], "error")

    def test_los_colores_no_estorban(self) -> None:
        plain = cc.parse_test_output(RED_OUTPUT.replace("\x1b[1;31m", "").replace("\x1b[m", ""))
        self.assertEqual(plain["backends"]["python"]["failed"], 3)


class TypecheckStatusTest(unittest.TestCase):
    # Caja de error de `clerk`: el mensaje y la posición van arriba y la cola son solo bordes.
    BOX = (
        "\x1b[1;31m┌─[ERROR]─\x1b[m\n"
        "│\n"
        "│  Unknown scope Foo_bar\n"
        "│\n"
        "├─➤ src/ccaa/tests/test_x.catala_en.md:12.1-12.4:\n"
        "│\n"
        "│    │            ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾\n"
        "└─ Metadatos congelados por el Planner\n"
    )

    def test_un_typecheck_en_rojo_trae_mensaje_y_posicion_ademas_de_la_cola(self) -> None:
        result = cc.CommandResult(1, self.BOX, "")
        report = cc.typecheck_status(result)
        self.assertEqual(report["status"], "fail")
        self.assertEqual(
            report["errors"],
            ["- src/ccaa/tests/test_x.catala_en.md:12.1-12.4: Unknown scope Foo_bar"],
        )
        # La cola cruda se conserva (compatibilidad) pero ya no es lo único que se cita.
        self.assertTrue(any("‾‾‾" in line for line in report["tail"]))

    def test_un_typecheck_en_verde_no_lleva_errores(self) -> None:
        self.assertNotIn("errors", cc.typecheck_status(cc.CommandResult(0, "ok\n", "")))


class CeroCasosTest(TemporaryRepoTest):
    """Un backend con `total == 0` es un error, no un backend en verde (ADR 007 §17).

    Es el fallo de W2-CB-05: 35 casos marcados con `##[test]` que Catala no reconoce, y un
    `clerk test` que informa de cero fallos porque no ejecutó ninguno.
    """

    def test_cero_fallos_sobre_cero_casos_no_es_un_backend_en_verde(self) -> None:
        row = cc.backend_result(summary_row("python", passed=0), "python")
        self.assertEqual(
            (row["passed"], row["failed"], row["total"], row["status"]), (0, 0, 0, "error")
        )
        self.assertEqual(cc.backend_result(GREEN_OUTPUT, "python")["status"], "ok")

    def test_un_backend_sin_casos_deja_el_cruce_en_rojo_y_lo_explica(self) -> None:
        executor = FakeExecutor(
            files={ORACLE_FILE: ORACLE_OK},
            outputs={f"python|{ORACLE_FILE}": summary_row("python", passed=0)},
        )
        report = self.run_cross_check(executor)

        self.assertFalse(report["ok"])
        oracle_python = report["files"]["oracle"]["python"]
        self.assertEqual((oracle_python["total"], oracle_python["status"]), (0, "error"))
        problems = " ".join(report["problems"])
        self.assertIn("0 tests", problems)
        self.assertIn(ORACLE_FILE, problems)
        self.assertIn("ADR 007 §17", problems)
        # Los demás backends siguen corriendo: el cruce informa, no se salta la ejecución.
        self.assertEqual(report["files"]["oracle"]["c"]["status"], "ok")

    def test_el_json_del_cli_sale_en_rojo_con_un_backend_sin_casos(self) -> None:
        executor = FakeExecutor(
            files={ORACLE_FILE: ORACLE_OK},
            outputs={f"python|{CODER_FILE}": summary_row("python", passed=0)},
        )
        output = io.StringIO()
        with mock.patch.object(cc, "run_command", executor), contextlib.redirect_stdout(output):
            code = cc.main(
                [
                    "--root",
                    str(self.root),
                    TICKET_ID,
                    "--coder-branch",
                    "t3/coder",
                    "--oracle-branch",
                    "t3/oracle",
                    "--json",
                ]
            )
        report = json.loads(output.getvalue())
        self.assertEqual(code, 1)
        self.assertFalse(report["ok"])
        self.assertEqual(report["files"]["coder"]["python"]["total"], 0)
        self.assertEqual(report["files"]["coder"]["python"]["status"], "error")
        self.assertEqual(report["files"]["oracle"]["python"]["status"], "ok")

    def test_el_resumen_legible_marca_el_backend_sin_casos(self) -> None:
        executor = FakeExecutor(
            files={ORACLE_FILE: ORACLE_OK},
            outputs={f"ocaml|{ORACLE_FILE}": summary_row("ocaml", passed=0)},
        )
        rendered = cc.render_report(self.run_cross_check(executor))

        self.assertIn("Oracle · ocaml: 0 pasados, 0 fallidos (0 tests", rendered)
        self.assertIn("[error]", rendered)
        self.assertIn("0 tests", rendered)
        self.assertIn("CRUCE EN ROJO", rendered)


class CliTest(TemporaryRepoTest):
    def run_main(self, argv: list[str]) -> tuple[int, str]:
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()):
            code = cc.main(["--root", str(self.root)] + argv)
        return code, output.getvalue()

    def test_json_imprime_el_informe_y_sale_en_verde(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        with mock.patch.object(cc, "run_command", executor):
            code, output = self.run_main(
                [TICKET_ID, "--coder-branch", "t3/coder", "--oracle-branch", "t3/oracle", "--json"]
            )
        report = json.loads(output)
        self.assertEqual(code, 0)
        self.assertTrue(report["ok"])
        self.assertEqual(report["ticket"], TICKET_ID)
        self.assertNotIn(CODER_SENTINEL, output)

    def test_json_sale_en_rojo_si_un_backend_falla(self) -> None:
        executor = FakeExecutor(
            files={ORACLE_FILE: ORACLE_OK},
            outputs={f"c|{CODER_FILE}": summary_row("c", failed=3, passed=68)},
        )
        with mock.patch.object(cc, "run_command", executor):
            code, output = self.run_main(
                [TICKET_ID, "--coder-branch", "t3/coder", "--oracle-branch", "t3/oracle", "--json"]
            )
        report = json.loads(output)
        self.assertEqual(code, 1)
        self.assertFalse(report["ok"])
        self.assertEqual(report["files"]["coder"]["c"]["failed"], 3)

    def test_un_ticket_desconocido_sale_con_1(self) -> None:
        code, _output = self.run_main(
            ["W2-XX-99", "--coder-branch", "a", "--oracle-branch", "b"]
        )
        self.assertEqual(code, 1)

    def test_un_backend_desconocido_sale_con_1(self) -> None:
        code, _output = self.run_main(
            [TICKET_ID, "--coder-branch", "a", "--oracle-branch", "b", "--backends", "haskell"]
        )
        self.assertEqual(code, 1)

    def test_el_resumen_legible_lista_las_aserciones_fallidas(self) -> None:
        executor = FakeExecutor(
            files={ORACLE_FILE: ORACLE_OK}, outputs={f"python|{ORACLE_FILE}": RED_OUTPUT}
        )
        with mock.patch.object(cc, "run_command", executor):
            code, output = self.run_main(
                [TICKET_ID, "--coder-branch", "t3/coder", "--oracle-branch", "t3/oracle"]
            )
        self.assertEqual(code, 1)
        self.assertIn("Oracle · python: 68 pasados, 3 fallidos", output)
        self.assertIn("Aserciones fallidas:", output)
        self.assertIn("this assertion doesn't hold", output)
        self.assertIn("CRUCE EN ROJO", output)

# --------------------------------------------------------------------------------------------
# Ticket de un fragmento estatal (`docs/wave4_backlog/sociedades.json`)
# --------------------------------------------------------------------------------------------

STATE_TICKET_ID = "W4-IS-01"
STATE_MODULE = "Lis_value_corrections"
STATE_CODER_FILE = "src/lis/tests/test_lis_value_corrections.catala_en.md"
STATE_ORACLE_FILE = "src/lis/tests/test_lis_value_corrections_oracle.catala_en.md"
STATE_MODULE_FILE = "src/lis/2026/lis_value_corrections.catala_en.md"

STATE_ORACLE_OK = f"""> Using {STATE_MODULE}

# Tests (Oracle) — {STATE_TICKET_ID}

```catala
#[test]
declaration scope Test_Lis_Maximum_0_00:
  output result scope {STATE_MODULE}.LisStraightLineDepreciation
```
"""


def build_state_repo(root: Path) -> None:
    """Repo sintético con el ticket en el fragmento estatal (no en la fusión de la Oleada 2)."""
    ticket = {
        "id": STATE_TICKET_ID,
        "wave": "4",
        "module_name": STATE_MODULE,
        "target_file": STATE_MODULE_FILE,
        "test_file": STATE_CODER_FILE,
        "oracle_test_file": STATE_ORACLE_FILE,
        "articles": ["LIS 12"],
        "edge_classes_strict": True,
    }
    fragment = {
        "wave": "4",
        "tax": "IS",
        "identifier": "sociedades",
        "source_norm": "LIS_27_2014",
        "norm_ids": ["LIS_27_2014"],
        "tickets": [ticket],
    }
    directory = root / "docs" / "wave4_backlog"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "sociedades.json").write_text(json.dumps(fragment), encoding="utf-8")
    (root / STATE_MODULE_FILE).parent.mkdir(parents=True, exist_ok=True)
    (root / STATE_MODULE_FILE).write_text(
        f"> Module {STATE_MODULE}\n\n{CODER_SENTINEL}\n", encoding="utf-8"
    )


class TicketEstatalTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_state_repo(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_el_ticket_se_localiza_en_el_fragmento_estatal(self) -> None:
        ticket, backlog = cc.resolve_ticket(self.root, STATE_TICKET_ID)
        self.assertEqual(ticket["module_name"], STATE_MODULE)
        self.assertEqual(backlog["path"], "docs/wave4_backlog/sociedades.json")
        self.assertEqual(backlog["ccaa"], "sociedades")

    def test_la_fusion_de_la_oleada_2_sigue_valiendo_como_respaldo(self) -> None:
        """Un ticket registrado solo en `docs/WAVE2_BACKLOG.json` se sigue resolviendo."""
        ticket = {
            "id": TICKET_ID,
            "ccaa": "galicia",
            "module_name": MODULE,
            "target_file": CODER_MODULE_FILE,
            "test_file": CODER_FILE,
            "oracle_test_file": ORACLE_FILE,
            "articles": ["Galicia 4"],
            "edge_classes_strict": True,
        }
        (self.root / "docs" / "WAVE2_BACKLOG.json").write_text(
            json.dumps({"wave": 2, "tickets": [ticket]}), encoding="utf-8"
        )
        found, backlog = cc.resolve_ticket(self.root, TICKET_ID)
        self.assertEqual(found["module_name"], MODULE)
        self.assertEqual(backlog["path"], "docs/WAVE2_BACKLOG.json")

    def test_un_ticket_desconocido_es_un_error_de_negocio(self) -> None:
        with self.assertRaises(LookupError) as error:
            cc.resolve_ticket(self.root, "W4-IS-99")
        self.assertIn("wave4_backlog", str(error.exception))

    def test_corre_clerk_test_de_los_dos_ficheros_del_ticket_estatal(self) -> None:
        executor = FakeExecutor(files={STATE_ORACLE_FILE: STATE_ORACLE_OK})
        report = cc.cross_check(self.root, STATE_TICKET_ID, "t3/coder", "t3/oracle", run=executor)
        self.assertEqual(report["ticket"], STATE_TICKET_ID)
        self.assertTrue(report["ok"], report["problems"])
        probados = {
            argv[-1]
            for argv in executor.argv_list
            if argv and argv[0] == "nix" and "test" in argv
        }
        self.assertEqual(probados, {STATE_CODER_FILE, STATE_ORACLE_FILE})
        # El código del Coder no se filtra al informe del cruce.
        self.assertNotIn(CODER_SENTINEL, cc.render_report(report))

    def test_el_fichero_del_oracle_de_un_ticket_estatal_lleva_su_marca(self) -> None:
        executor = FakeExecutor(files={STATE_ORACLE_FILE: STATE_ORACLE_OK})
        report = cc.cross_check(self.root, STATE_TICKET_ID, "t3/coder", "t3/oracle", run=executor)
        self.assertEqual(report["contract_problems"], [])


class PipelineApiAjustesTest(TemporaryRepoTest):
    """Ajustes de Q2 para `scripts/pipeline_api.py` (`B2`, `P4`, `P8`): sin romper el uso manual."""

    def test_dentro_del_devshell_no_anida_nix_develop(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        with mock.patch.dict("os.environ", {"IN_NIX_SHELL": "impure"}):
            report = self.run_cross_check(executor)
        self.assertTrue(report["ok"], report["problems"])
        self.assertEqual(executor.commands("nix"), [])
        self.assertIn([cc.CLERK_SLOT, "clerk", "typecheck"], executor.argv_list)
        self.assertEqual(
            len(executor.commands(cc.CLERK_SLOT, "clerk", "test")), 2 * len(cc.BACKENDS)
        )

    def test_fuera_del_devshell_conserva_nix_develop(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        report = self.run_cross_check(executor)
        self.assertTrue(report["ok"], report["problems"])
        self.assertIn(
            ["nix", "develop", "--command", cc.CLERK_SLOT, "clerk", "typecheck"], executor.argv_list
        )
        self.assertEqual(executor.commands(cc.CLERK_SLOT), [])

    def test_nix_shell_explicito_manda_sobre_el_entorno(self) -> None:
        self.assertEqual(cc.clerk_argv("typecheck", nix_shell=True), [cc.CLERK_SLOT, "clerk", "typecheck"])
        self.assertEqual(
            cc.clerk_argv("typecheck", nix_shell=False),
            ["nix", "develop", "--command", cc.CLERK_SLOT, "clerk", "typecheck"],
        )

    def test_la_plaza_sale_de_la_raiz_de_herramientas_y_no_del_arbol_de_datos(self) -> None:
        tools_root = Path(cc.__file__).resolve().parents[1]
        self.assertEqual(Path(cc.CLERK_SLOT), tools_root / "scripts" / "clerk_slot.sh")
        self.assertNotEqual(self.root.resolve(), tools_root)
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        self.run_cross_check(executor)
        slots = [argv for argv in executor.argv_list if cc.CLERK_SLOT in argv]
        self.assertTrue(slots)
        self.assertFalse(any(str(self.root) in " ".join(argv) for argv in slots))

    def test_sin_prune_no_poda_aunque_falle_el_remove(self) -> None:
        executor = FakeExecutor(files={ORACLE_FILE: ORACLE_OK})
        executor.fail.add("remove")
        report = self.run_cross_check(executor, prune=False)
        self.assertFalse(report["ok"])
        self.assertFalse(report["worktree"]["removed"])
        self.assertEqual(executor.commands("git", "worktree", "prune"), [])
        assert executor.temp_dir is not None
        self.assertFalse(executor.temp_dir.exists())


if __name__ == "__main__":
    unittest.main()
