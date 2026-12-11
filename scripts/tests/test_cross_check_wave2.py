"""Tests de `scripts/cross_check_wave2.py` (cruce ciego Coder × Oracle de la Oleada 2).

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


def build_repo(root: Path) -> None:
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
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "WAVE2_BACKLOG.json").write_text(
        json.dumps({"wave": 2, "tickets": [ticket]}), encoding="utf-8"
    )
    (root / CODER_MODULE_FILE).parent.mkdir(parents=True, exist_ok=True)
    (root / CODER_MODULE_FILE).write_text(
        f"> Module {MODULE}\n\n{CODER_SENTINEL}\n", encoding="utf-8"
    )


class TemporaryRepoTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_repo(self.root)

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


if __name__ == "__main__":
    unittest.main()
