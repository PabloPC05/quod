"""Tests unitarios del arnés de mutation testing (`scripts/mutation_test.py`).

No necesitan `nix` ni `clerk`: la ejecución de `clerk test` se inyecta como función, de modo que
esta suite corre en cualquier intérprete y en cualquier worktree, sin plazas de compilación y sin
tocar los módulos fiscales reales. La prueba de punta a punta contra `clerk` de verdad —el piloto
sobre `Lsc_legal_reserve`— vive en `test_pilot_lsc_legal_reserve.py` y solo corre si se pide
(`QUOD_MUTATION_PILOT=1`).
"""

from __future__ import annotations

import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import mutation_test  # noqa: E402

MODULE = "Fake_mod"
CODE_FILE = "src/fake/2026/fake_mod.catala_en.md"
TEST_FILE = "src/fake/tests/test_fake_mod.catala_en.md"

#: Módulo de juguete: un importe, una tasa, una comparación y un suelo.
FAKE_MODULE = """\
> Module Fake_mod

# Prosa que menciona 20% y $100.00 y no se debe mutar.

```catala
scope Fake:
  definition a equals $100.00
  definition b equals 20%
  definition c equals (x >= y)
  definition d equals Money.max of $0, (x - y)
  # Comentario con 20% y $100.00 que tampoco se muta.
```
"""

FAKE_METADATA = """\
> Module Fake_meta

```catala-metadata
declaration scope Fake_meta:
  output quota content money
```

```catala
scope Fake_meta:
  definition quota equals $100.00
```
"""


def ok_run(cases: int = 3, seconds: float = 0.1) -> mutation_test.Ejecucion:
    """`clerk test` en verde con `cases` casos."""
    report = {
        "test-results": [
            {
                "file": TEST_FILE,
                "tests": {
                    "scopes": [
                        {"scope_name": f"Test_{index}", "success": True, "errors": []}
                        for index in range(cases)
                    ],
                    "inline-tests": [],
                },
            }
        ]
    }
    return mutation_test.Ejecucion(code=0, stdout=json.dumps(report), seconds=seconds)


def failed_run(names: tuple[str, ...] = ("Test_umbral",), code: int = 1) -> mutation_test.Ejecucion:
    """`clerk test` con `names` en rojo."""
    report = {
        "test-results": [
            {
                "file": TEST_FILE,
                "tests": {
                    "scopes": [
                        {
                            "scope_name": name,
                            "success": False,
                            "errors": [
                                {
                                    "message": "Assertion failed",
                                    "location": {"file": TEST_FILE, "line": 42},
                                }
                            ],
                        }
                        for name in names
                    ]
                    + [{"scope_name": "Test_ok", "success": True, "errors": []}],
                    "inline-tests": [],
                },
            }
        ]
    }
    return mutation_test.Ejecucion(code=code, stdout=json.dumps(report))


def compile_error(message: str = "Syntax error at \"*\": unexpected token.") -> mutation_test.Ejecucion:
    """`clerk test` que no compila: sin informe JSON y con código de error."""
    return mutation_test.Ejecucion(
        code=123,
        stdout="",
        stderr=f"FAILED: [code=123]\n┌─[ERROR]─\n│\n│  {message}\n└─\n",
    )


class MoneyTest(unittest.TestCase):
    def test_parsea_los_formatos_del_boe(self) -> None:
        self.assertEqual(mutation_test.parse_money("$12,450.00"), 1245000)
        self.assertEqual(mutation_test.parse_money("$12450"), 1245000)
        self.assertEqual(mutation_test.parse_money("$0"), 0)
        self.assertEqual(mutation_test.parse_money("$0.01"), 1)

    def test_no_confunde_miles_con_decimales(self) -> None:
        self.assertEqual(mutation_test.parse_money("$12,450"), 1245000)
        self.assertEqual(mutation_test.parse_money("$1,000"), 100000)
        self.assertEqual(mutation_test.parse_money("$2,000,000.00"), 200000000)
        self.assertEqual(mutation_test.parse_money("$12.450,00"), 1245000)

    def test_formatea_en_centimos(self) -> None:
        self.assertEqual(mutation_test.format_money(0), "$0.00")
        self.assertEqual(mutation_test.format_money(1), "$0.01")
        self.assertEqual(mutation_test.format_money(123456), "$1,234.56")


class CodeLinesTest(unittest.TestCase):
    def test_solo_los_bloques_catala(self) -> None:
        lines = mutation_test.code_lines(FAKE_MODULE)
        code = "\n".join(line[1] for line in lines)
        self.assertIn("definition a equals $100.00", code)
        self.assertNotIn("Prosa", code)

    def test_no_muta_catala_metadata(self) -> None:
        lines = mutation_test.code_lines(FAKE_METADATA)
        self.assertEqual([number for number, _code, _line in lines], [9, 10])
        self.assertIn("quota equals", "\n".join(code for _number, code, _line in lines))

    def test_recorta_los_comentarios(self) -> None:
        lines = mutation_test.code_lines(FAKE_MODULE)
        comentarios = [code for _number, code, line in lines if "Comentario" in line]
        self.assertEqual(len(comentarios), 1)
        self.assertNotIn("20%", comentarios[0])


class GenerateMutantsTest(unittest.TestCase):
    def mutants(self, operators=("comparador", "aritmetica", "tasa", "umbral", "techo_suelo")) -> list:
        return mutation_test.generate_mutants(FAKE_MODULE, file=CODE_FILE, operators=operators)

    def test_comparador_cambia_de_lado(self) -> None:
        found = [mutant for mutant in self.mutants(("comparador",)) if mutant.original == ">="]
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].replacement, ">")

    def test_aritmetica_solo_binarios(self) -> None:
        mutants = self.mutants(("aritmetica",))
        # `(x - y)` es el único binario: `of $0` no es una resta.
        self.assertEqual([(mutant.original, mutant.replacement) for mutant in mutants], [("-", "+")])

    def test_tasa_sube_y_baja_un_punto(self) -> None:
        replacements = sorted(mutant.replacement for mutant in self.mutants(("tasa",)))
        self.assertEqual(replacements, ["19%", "21%"])

    def test_tasa_conserva_la_parte_decimal(self) -> None:
        mutants = mutation_test.generate_mutants(
            "```catala\nscope A:\n  definition x equals base * 10.5%\n```\n",
            file=CODE_FILE,
            operators=("tasa",),
        )
        self.assertEqual([mutant.replacement for mutant in mutants], ["11.5%", "9.5%"])

    def test_umbral_mueve_un_centimo(self) -> None:
        mutants = [mutant for mutant in self.mutants(("umbral",)) if mutant.line == 7]
        self.assertEqual([mutant.replacement for mutant in mutants], ["$100.01", "$99.99"])

    def test_techo_suelo_intercambia(self) -> None:
        mutants = self.mutants(("techo_suelo",))
        self.assertEqual(len(mutants), 1)
        self.assertEqual((mutants[0].original, mutants[0].replacement), ("max", "min"))

    def test_no_muta_prosa_ni_comentarios_ni_metadata(self) -> None:
        metadata = mutation_test.generate_mutants(FAKE_METADATA, file=CODE_FILE, operators=mutation_test.OPERATORS)
        self.assertEqual([mutant.line for mutant in metadata], [10, 10])
        for mutant in self.mutants():
            self.assertGreaterEqual(mutant.line, 7)
            self.assertLessEqual(mutant.line, 10)

    def test_orden_determinista(self) -> None:
        first = self.mutants()
        second = self.mutants()
        self.assertEqual([mutant.id for mutant in first], [mutant.id for mutant in second])
        self.assertEqual(
            [(mutant.line, mutant.column) for mutant in first],
            sorted((mutant.line, mutant.column) for mutant in first),
        )

    def test_identificadores_unicos(self) -> None:
        mutants = mutation_test.generate_mutants(
            "```catala\nscope A:\n  definition x equals $1 >= 2\n  definition y equals $1 >= 2\n```\n",
            file=CODE_FILE,
        )
        identifiers = [mutant.id for mutant in mutants]
        self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_identificador_estable_si_el_fichero_se_mueve_de_linea(self) -> None:
        before = mutation_test.generate_mutants(FAKE_MODULE, file=CODE_FILE, operators=("comparador",))
        shifted = mutation_test.generate_mutants(
            FAKE_MODULE.replace("> Module Fake_mod\n", "> Module Fake_mod\n\n\n"), file=CODE_FILE,
            operators=("comparador",),
        )
        self.assertNotEqual(before[0].line, shifted[0].line)
        self.assertEqual(before[0].id, shifted[0].id)


class ApplyMutantTest(unittest.TestCase):
    def test_aplica_el_reemplazo(self) -> None:
        mutant = mutation_test.generate_mutants(FAKE_MODULE, file=CODE_FILE, operators=("comparador",))[0]
        mutated = mutation_test.apply_mutant(FAKE_MODULE, mutant)
        self.assertIn("definition c equals (x > y)", mutated)
        self.assertEqual(len(mutated.splitlines()), len(FAKE_MODULE.splitlines()))

    def test_anclaje_roto(self) -> None:
        mutant = mutation_test.generate_mutants(FAKE_MODULE, file=CODE_FILE, operators=("comparador",))[0]
        with self.assertRaises(ValueError):
            mutation_test.apply_mutant(FAKE_MODULE.replace("x >= y", "x => y"), mutant)

    def test_linea_fuera_de_rango(self) -> None:
        mutant = mutation_test.Mutante(
            id="x", operator="comparador", file=CODE_FILE, line=99, column=0, original=">=", replacement=">", context=""
        )
        with self.assertRaises(ValueError):
            mutation_test.apply_mutant(FAKE_MODULE, mutant)


class ParseReportTest(unittest.TestCase):
    def test_tolera_el_ruido_del_devshell(self) -> None:
        run = mutation_test.Ejecucion(
            code=0, stdout='Quod devShell · Catala 1.3.2\n┌─[WARNING]─\n' + ok_run().stdout
        )
        report = mutation_test.parse_clerk_report(run.output)
        self.assertIsNotNone(report)
        self.assertEqual(len(mutation_test.clerk_tests(report)), 3)

    def test_sin_informe(self) -> None:
        self.assertIsNone(mutation_test.parse_clerk_report("nada útil"))

    def test_cuenta_tambien_los_inline_tests(self) -> None:
        report = {
            "test-results": [
                {"tests": {"scopes": [], "inline-tests": [{"name": "cli", "success": False}]}}
            ]
        }
        cases = mutation_test.clerk_tests(report)
        self.assertEqual(len(cases), 1)
        self.assertFalse(cases[0]["success"])


class ClassifyTest(unittest.TestCase):
    def test_detectado(self) -> None:
        status, detail, failed = mutation_test.classify(failed_run(("Test_umbral", "Test_otro")))
        self.assertEqual(status, mutation_test.STATUS_KILLED)
        self.assertEqual(len(failed), 2)
        self.assertIn("Test_umbral", detail)
        self.assertIn("Assertion failed", detail)

    def test_sobreviviente(self) -> None:
        status, detail, failed = mutation_test.classify(ok_run())
        self.assertEqual(status, mutation_test.STATUS_SURVIVED)
        self.assertIn("3 casos", detail)
        self.assertEqual(failed, [])

    def test_invalido_no_compila(self) -> None:
        status, detail, _ = mutation_test.classify(compile_error())
        self.assertEqual(status, mutation_test.STATUS_INVALID)
        self.assertIn("Syntax error", detail)

    def test_sin_tests_no_es_sobreviviente(self) -> None:
        empty = mutation_test.Ejecucion(
            code=0, stdout=json.dumps({"test-results": [{"tests": {"scopes": [], "inline-tests": []}}]})
        )
        self.assertEqual(mutation_test.classify(empty)[0], mutation_test.STATUS_NO_TESTS)

    def test_fallo_sin_diagnostico_de_compilacion_no_es_invalido(self) -> None:
        run = mutation_test.Ejecucion(code=1, stdout="", stderr="Killed")
        self.assertEqual(mutation_test.classify(run)[0], mutation_test.STATUS_ERROR)

    def test_error_del_arnes(self) -> None:
        run = mutation_test.Ejecucion(code=0, stdout="", stderr="")
        self.assertEqual(mutation_test.classify(run)[0], mutation_test.STATUS_ERROR)
        timed_out = mutation_test.Ejecucion(code=-1, timed_out=True, stderr="tiempo agotado")
        self.assertEqual(mutation_test.classify(timed_out), (mutation_test.STATUS_ERROR, "tiempo agotado", []))


def write_fake_repo(root: Path, *, exceptions: dict | None = None) -> Path:
    """Árbol mínimo con `clerk.toml`, el módulo de juguete y su test."""
    (root / "src/fake/2026").mkdir(parents=True)
    (root / "src/fake/tests").mkdir(parents=True)
    (root / "clerk.toml").write_text(
        "[project]\n"
        'name = "fake"\n'
        'include_dirs = ["src"]\n'
        "\n"
        "[[target]]\n"
        'name = "fake_2026"\n'
        'modules = ["Fake_mod"]\n'
        'tests = ["src/fake/tests/"]\n',
        encoding="utf-8",
    )
    (root / CODE_FILE).write_text(FAKE_MODULE, encoding="utf-8")
    (root / TEST_FILE).write_text("> Using Fake_mod\n", encoding="utf-8")
    exceptions_path = root / "tests/mutation/exceptions.json"
    exceptions_path.parent.mkdir(parents=True)
    exceptions_path.write_text(json.dumps(exceptions or {}), encoding="utf-8")
    return exceptions_path


class DiscoveryTest(unittest.TestCase):
    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory()
        self.root = Path(self.directory.name)
        self.exceptions = write_fake_repo(self.root)

    def tearDown(self) -> None:
        self.directory.cleanup()

    def test_modulo_por_su_cabecera(self) -> None:
        self.assertEqual(
            mutation_test.resolve_module_file(self.root, MODULE), self.root / CODE_FILE
        )

    def test_modulo_inexistente(self) -> None:
        with self.assertRaises(LookupError):
            mutation_test.resolve_module_file(self.root, "No_existe")

    def test_tests_del_target(self) -> None:
        (self.root / "src/fake/tests/test_fake_mod_oracle.catala_en.md").write_text(
            "> Using Fake_mod\n", encoding="utf-8"
        )
        found = mutation_test.resolve_test_files(self.root, MODULE)
        self.assertEqual(
            found,
            [
                self.root / TEST_FILE,
                self.root / "src/fake/tests/test_fake_mod_oracle.catala_en.md",
            ],
        )

    def test_snake(self) -> None:
        self.assertEqual(mutation_test.module_snake("Lsc_legal_reserve"), "lsc_legal_reserve")
        self.assertEqual(mutation_test.module_snake("Iva_prorrata_general"), "iva_prorrata_general")


class ThresholdsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory()
        self.root = Path(self.directory.name)
        write_fake_repo(self.root)

    def tearDown(self) -> None:
        self.directory.cleanup()

    def write(self, payload: dict) -> Path:
        path = self.root / "tests/mutation/exceptions.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def test_por_defecto_sin_fichero(self) -> None:
        thresholds, warnings = mutation_test.load_thresholds(
            self.root, MODULE, exceptions_file=self.root / "no-existe.json"
        )
        self.assertEqual(thresholds.min_score, 0.8)
        self.assertTrue(warnings)

    def test_precedencia_cli_sobre_modulo_sobre_global(self) -> None:
        self.write(
            {
                "schema": mutation_test.EXCEPTIONS_SCHEMA,
                "global": {"min_score": 0.6, "max_invalid_ratio": 0.5},
                "modules": {MODULE: {"min_score": 0.9, "min_score_by_operator": {"tasa": 0.7}}},
            }
        )
        thresholds, _ = mutation_test.load_thresholds(self.root, MODULE)
        self.assertEqual(thresholds.min_score, 0.9)
        self.assertEqual(thresholds.max_invalid_ratio, 0.5)
        self.assertEqual(thresholds.min_score_by_operator, {"tasa": 0.7})
        overridden, _ = mutation_test.load_thresholds(self.root, MODULE, min_score=0.95, max_invalid_ratio=0.1)
        self.assertEqual(overridden.min_score, 0.95)
        self.assertEqual(overridden.max_invalid_ratio, 0.1)

    def test_excepcion_sin_motivo_no_aplica(self) -> None:
        self.write({"modules": {MODULE: {"exceptions": [{"mutant": "tasa-12345678"}]}}})
        thresholds, warnings = mutation_test.load_thresholds(self.root, MODULE)
        self.assertEqual(thresholds.exceptions[0]["state"], "invalid")
        self.assertTrue(any("motivo" in warning for warning in warnings))

    def test_excepcion_caducada(self) -> None:
        self.write(
            {
                "modules": {
                    MODULE: {
                        "exceptions": [
                            {
                                "mutant": "tasa-12345678",
                                "reason": "el caso no discrimina por diseño",
                                "until": "2026-01-31",
                            }
                        ]
                    }
                }
            }
        )
        thresholds, warnings = mutation_test.load_thresholds(self.root, MODULE, today=date(2026, 3, 1))
        self.assertEqual(thresholds.exceptions[0]["state"], "expired")
        self.assertTrue(any("caducó" in warning for warning in warnings))
        vigente, _ = mutation_test.load_thresholds(self.root, MODULE, today=date(2026, 1, 15))
        self.assertEqual(vigente.exceptions[0]["state"], "active")

    def test_esquema_desconocido_avisa(self) -> None:
        self.write({"schema": "otro.esquema.v9"})
        _, warnings = mutation_test.load_thresholds(self.root, MODULE)
        self.assertTrue(any("esquema" in warning for warning in warnings))


def result(status: str, operator: str = "tasa", identifier: str = "x") -> dict:
    return {"id": identifier, "operator": operator, "status": status, "line": 1, "column": 0}


class EvaluateTest(unittest.TestCase):
    def test_puntuacion_sobre_los_validos(self) -> None:
        verdict = mutation_test.evaluate(
            [
                result(mutation_test.STATUS_KILLED),
                result(mutation_test.STATUS_KILLED),
                result(mutation_test.STATUS_SURVIVED),
                result(mutation_test.STATUS_INVALID),
            ],
            mutation_test.Umbrales(min_score=0.6),
        )
        self.assertEqual(verdict["summary"]["score"], 2 / 3)
        self.assertEqual(verdict["summary"]["invalid"], 1)
        self.assertTrue(verdict["gate"]["ok"])

    def test_puntuacion_bajo_umbral(self) -> None:
        verdict = mutation_test.evaluate(
            [result(mutation_test.STATUS_KILLED), result(mutation_test.STATUS_SURVIVED)],
            mutation_test.Umbrales(min_score=0.9),
        )
        self.assertFalse(verdict["gate"]["ok"])
        self.assertTrue(any("por debajo del umbral" in reason for reason in verdict["gate"]["reasons"]))

    def test_umbral_por_operador(self) -> None:
        verdict = mutation_test.evaluate(
            [
                result(mutation_test.STATUS_KILLED, "tasa"),
                result(mutation_test.STATUS_SURVIVED, "aritmetica"),
            ],
            mutation_test.Umbrales(min_score=0.4, min_score_by_operator={"aritmetica": 1.0}),
        )
        self.assertFalse(verdict["gate"]["ok"])
        self.assertTrue(any("aritmetica" in reason for reason in verdict["gate"]["reasons"]))

    def test_tasa_de_invalidos(self) -> None:
        verdict = mutation_test.evaluate(
            [result(mutation_test.STATUS_INVALID) for _ in range(3)] + [result(mutation_test.STATUS_KILLED)],
            mutation_test.Umbrales(min_score=0.5, max_invalid_ratio=0.25),
        )
        self.assertFalse(verdict["gate"]["ok"])
        self.assertTrue(any("inválidos" in reason for reason in verdict["gate"]["reasons"]))

    def test_errores_y_sin_tests_siempre_fallan(self) -> None:
        for status in (mutation_test.STATUS_ERROR, mutation_test.STATUS_NO_TESTS):
            verdict = mutation_test.evaluate(
                [result(status), result(mutation_test.STATUS_KILLED)],
                mutation_test.Umbrales(min_score=0.0, max_invalid_ratio=1.0),
            )
            self.assertFalse(verdict["gate"]["ok"], status)

    def test_excepciones_huerfanas(self) -> None:
        thresholds = mutation_test.Umbrales(
            min_score=0.0,
            exceptions=[
                {"mutant": "tasa-muerta", "reason": "x", "reference": "", "until": None, "state": "active", "used": False}
            ],
        )
        verdict = mutation_test.evaluate([result(mutation_test.STATUS_KILLED)], thresholds)
        self.assertEqual(verdict["gate"]["orphan_exceptions"], ["tasa-muerta"])

    def test_excepcion_de_un_operador_que_no_entro_no_es_huerfana(self) -> None:
        thresholds = mutation_test.Umbrales(
            min_score=0.0,
            exceptions=[
                {"mutant": "tasa-18f8cc48", "reason": "x", "reference": "", "until": None, "state": "active", "used": False}
            ],
        )
        verdict = mutation_test.evaluate(
            [result(mutation_test.STATUS_KILLED, "comparador", "comparador-1")],
            thresholds,
            operators=("comparador",),
            known_ids=["comparador-1"],
        )
        self.assertEqual(verdict["gate"]["orphan_exceptions"], [])

    def test_excepcion_que_ya_no_hace_falta(self) -> None:
        thresholds = mutation_test.Umbrales(
            min_score=0.0,
            exceptions=[
                {"mutant": "tasa-1", "reason": "x", "reference": "", "until": None, "state": "active", "used": False}
            ],
        )
        verdict = mutation_test.evaluate(
            [result(mutation_test.STATUS_KILLED, "tasa", "tasa-1")],
            thresholds,
            operators=("tasa",),
            known_ids=["tasa-1"],
        )
        self.assertEqual(verdict["gate"]["unused_exceptions"], ["tasa-1"])
        self.assertEqual(verdict["gate"]["orphan_exceptions"], [])


class RunMutationTest(unittest.TestCase):
    """Piloto completo con un `clerk` de mentira: aislamiento, estados, excepciones y puerta."""

    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory()
        self.root = Path(self.directory.name)
        self.exceptions = write_fake_repo(self.root)

    def tearDown(self) -> None:
        self.directory.cleanup()

    def executor(self, seen: list[str] | None = None):
        """Ejecutor falso: el estado del mutante se deduce del importe que aparece en el módulo."""

        def run(sandbox: Path, test_files):
            text = (sandbox / CODE_FILE).read_text(encoding="utf-8")
            if seen is not None:
                seen.append(text)
            if "$100.01" in text:
                return failed_run(("Test_umbral",))
            if "$99.99" in text:
                return compile_error()
            return ok_run()

        return run

    def run_mutation(self, **kwargs):
        return mutation_test.run_mutation(
            self.root,
            MODULE,
            operators=("umbral", "tasa"),
            exceptions_file=self.exceptions,
            executor=self.executor(),
            **kwargs,
        )

    def test_informe_y_estados(self) -> None:
        report = self.run_mutation()
        self.assertEqual(report["schema"], mutation_test.REPORT_SCHEMA)
        self.assertEqual(report["module"], MODULE)
        self.assertEqual(report["test_files"], [TEST_FILE])
        statuses = {mutant["replacement"]: mutant["status"] for mutant in report["mutants"]}
        self.assertEqual(statuses["$100.01"], mutation_test.STATUS_KILLED)
        self.assertEqual(statuses["$99.99"], mutation_test.STATUS_INVALID)
        self.assertEqual(statuses["21%"], mutation_test.STATUS_SURVIVED)
        summary = report["summary"]
        self.assertEqual(summary["mutants"], 5)
        self.assertEqual(summary["invalid"], 1)
        self.assertEqual(summary["score"], 1 / 4)
        self.assertFalse(report["gate"]["ok"])

    def test_no_toca_el_modulo_real(self) -> None:
        module_path = self.root / CODE_FILE
        before = module_path.read_text(encoding="utf-8")
        seen: list[str] = []
        mutation_test.run_mutation(
            self.root,
            MODULE,
            operators=("umbral",),
            exceptions_file=self.exceptions,
            executor=self.executor(seen),
        )
        self.assertEqual(module_path.read_text(encoding="utf-8"), before)
        self.assertTrue(any("$100.01" in text for text in seen))
        self.assertTrue(all("> Module Fake_mod" in text for text in seen))
        self.assertEqual(sorted(path.name for path in self.root.iterdir()), ["clerk.toml", "src", "tests"])

    def sandboxes(self, **kwargs) -> list[tuple[Path, bool]]:
        """Rutas de las copias temporales y si existían al terminar la ejecución."""
        created: list[Path] = []
        original = mutation_test.create_sandbox

        def spy(*arguments, **named):
            sandbox = original(*arguments, **named)
            created.append(sandbox)
            return sandbox

        mutation_test.create_sandbox = spy  # type: ignore[assignment]
        try:
            self.run_mutation(**kwargs)
        finally:
            mutation_test.create_sandbox = original  # type: ignore[assignment]
        return [(path, path.exists()) for path in created]

    def test_borra_las_copias_temporales(self) -> None:
        sandboxes = self.sandboxes()
        self.assertEqual(len(sandboxes), 1)
        self.assertFalse(sandboxes[0][1])

    def test_keep_sandbox_conserva_la_copia(self) -> None:
        sandboxes = self.sandboxes(keep_sandbox=True)
        self.assertTrue(all(exists for _path, exists in sandboxes))
        for path, _exists in sandboxes:
            self.assertTrue((path / "clerk.toml").is_file())
            shutil.rmtree(path, ignore_errors=True)

    def test_max_mutants(self) -> None:
        report = self.run_mutation(max_mutants=1)
        self.assertEqual(len(report["mutants"]), 1)
        self.assertEqual(report["mutants"][0]["line"], 7)

    def test_dos_copias_en_paralelo(self) -> None:
        report = self.run_mutation(jobs=2)
        self.assertEqual(len(report["mutants"]), 5)
        self.assertEqual(report["jobs"], 2)

    def test_excepcion_aceptada_no_cuenta(self) -> None:
        mutants = mutation_test.generate_mutants(FAKE_MODULE, file=CODE_FILE, operators=("tasa",))
        survivor = next(mutant for mutant in mutants if mutant.replacement == "21%")
        self.exceptions.write_text(
            json.dumps(
                {
                    "schema": mutation_test.EXCEPTIONS_SCHEMA,
                    "modules": {
                        MODULE: {
                            "min_score": 0.9,
                            "exceptions": [
                                {
                                    "mutant": survivor.id,
                                    "reason": "el otro caso ya fija el veinte por ciento",
                                    "reference": "ADR 003 §3.a",
                                }
                            ],
                        }
                    },
                }
            ),
            encoding="utf-8",
        )
        report = self.run_mutation()
        excepted = [mutant for mutant in report["mutants"] if mutant["status"] == mutation_test.STATUS_EXCEPTED]
        self.assertEqual(len(excepted), 1)
        self.assertEqual(excepted[0]["id"], survivor.id)
        self.assertEqual(excepted[0]["exception"]["reference"], "ADR 003 §3.a")
        self.assertEqual(report["summary"]["excepted"], 1)
        self.assertEqual(report["summary"]["score"], 1 / 3)
        self.assertEqual(report["gate"]["orphan_exceptions"], [])

    def test_una_linea_base_en_rojo_no_se_puntua(self) -> None:
        """Sin línea base verde todos los mutantes parecen detectados: no se mide nada."""
        self.exceptions.write_text(json.dumps({"modules": {MODULE: {"min_score": 0.0}}}), encoding="utf-8")

        def red(sandbox: Path, test_files):
            return failed_run(("Test_umbral",))

        report = mutation_test.run_mutation(
            self.root, MODULE, operators=("umbral",), exceptions_file=self.exceptions, executor=red
        )
        self.assertEqual(report["baseline"]["status"], mutation_test.STATUS_KILLED)
        self.assertTrue(report["baseline"]["failed_tests"])
        self.assertIn("Test_umbral", report["baseline"]["detail"])
        self.assertEqual(report["mutants"], [])
        self.assertEqual(report["summary"]["killed"], 0)
        self.assertEqual(report["summary"]["survived"], 0)
        self.assertIsNone(report["summary"]["score"])
        self.assertFalse(report["gate"]["ok"])
        self.assertTrue(any("línea base" in reason for reason in report["gate"]["reasons"]))

    def test_la_linea_base_verde_aparece_en_el_informe(self) -> None:
        report = self.run_mutation()
        self.assertEqual(report["baseline"]["status"], mutation_test.STATUS_SURVIVED)
        self.assertEqual(report["baseline"]["exit_code"], 0)
        self.assertTrue(report["mutants"], "con la línea base verde sí se ejecutan los mutantes")

    def test_un_fallo_del_ejecutor_es_un_error_y_no_tumba_la_tanda(self) -> None:
        def broken(sandbox: Path, test_files):
            raise RuntimeError("clerk desapareció")

        report = mutation_test.run_mutation(
            self.root, MODULE, operators=("umbral",), exceptions_file=self.exceptions, executor=broken
        )
        # El fallo cae en la línea base: la tanda no se puntúa y nada se cuenta como detectado.
        self.assertEqual(report["baseline"]["status"], mutation_test.STATUS_ERROR)
        self.assertIn("clerk desapareció", report["baseline"]["detail"])
        self.assertEqual(report["mutants"], [])
        self.assertEqual(report["summary"]["killed"], 0)
        self.assertIsNone(report["summary"]["score"])
        self.assertFalse(report["gate"]["ok"])
        self.assertTrue(any("línea base" in reason for reason in report["gate"]["reasons"]))

    def test_excepcion_de_otro_operador_no_estorba_en_una_tanda_parcial(self) -> None:
        self.exceptions.write_text(
            json.dumps(
                {
                    "modules": {
                        MODULE: {"exceptions": [{"mutant": "tasa-18f8cc48", "reason": "inobservable"}]}
                    }
                }
            ),
            encoding="utf-8",
        )
        report = mutation_test.run_mutation(
            self.root, MODULE, operators=("umbral",), exceptions_file=self.exceptions, executor=self.executor()
        )
        self.assertEqual(report["gate"]["orphan_exceptions"], [])
        self.assertEqual(report["gate"]["unused_exceptions"], [])

    def test_excepcion_huerfana(self) -> None:
        self.exceptions.write_text(
            json.dumps({"modules": {MODULE: {"exceptions": [{"mutant": "tasa-muerta", "reason": "x"}]}}}),
            encoding="utf-8",
        )
        report = self.run_mutation()
        self.assertEqual(report["gate"]["orphan_exceptions"], ["tasa-muerta"])

    def test_fichero_de_test_inexistente(self) -> None:
        with self.assertRaises(LookupError):
            mutation_test.run_mutation(
                self.root,
                MODULE,
                test_files=[self.root / "src/fake/tests/no_existe.catala_en.md"],
                executor=self.executor(),
            )

    def test_modulo_sin_tests_declarados(self) -> None:
        (self.root / "clerk.toml").write_text(
            '[project]\nname = "fake"\ninclude_dirs = ["src"]\n', encoding="utf-8"
        )
        with self.assertRaises(LookupError):
            self.run_mutation()


class CliTest(unittest.TestCase):
    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory()
        self.root = Path(self.directory.name)
        write_fake_repo(self.root)

    def tearDown(self) -> None:
        self.directory.cleanup()

    def cli(self, *arguments: str) -> tuple[int, str]:
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
            code = mutation_test.main(["--root", str(self.root), *arguments])
        return code, buffer.getvalue()

    def test_list_en_json(self) -> None:
        code, output = self.cli("list", "--module", MODULE, "--json")
        self.assertEqual(code, 0)
        mutants = json.loads(output)
        self.assertEqual(len(mutants), 8)
        self.assertEqual({mutant["operator"] for mutant in mutants}, set(mutation_test.OPERATORS) - {"booleano"})

    def test_list_legible(self) -> None:
        code, output = self.cli("list", "--module", MODULE, "--max-mutants", "2")
        self.assertEqual(code, 0)
        self.assertIn("2 mutantes en", output)

    def test_operador_desconocido(self) -> None:
        self.assertEqual(self.cli("list", "--module", MODULE, "--operators", "magia")[0], 2)

    def test_modulo_desconocido(self) -> None:
        self.assertEqual(self.cli("list", "--module", "Nada")[0], 2)


if __name__ == "__main__":
    unittest.main()
