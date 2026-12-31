"""Tests de `scripts/check_repo.py` (puerta de cierres de la Oleada 2).

La regla que se prueba: todo ticket de la Oleada 2 cuyo `target_file` ya lleva código Catala
efectivo debe tener en `docs/AUDIT_REGISTRY.json` el cierre del Coder y el del Oracle, y al menos un
`#[test]` de código en el `oracle_test_file` declarado. Un esqueleto de Oracle con «Pendiente» ya no cierra el ticket.
"""

from __future__ import annotations

import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_repo  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]

REGISTRY = "docs/AUDIT_REGISTRY.json"
CONTRACT = "contracts/irpf_madrid.json"
TICKET_ID = "W2-M-99"
TARGET = "src/ccaa/2026/madrid/madrid_module.catala_en.md"
ORACLE = "src/ccaa/tests/test_madrid_module_oracle.catala_en.md"
CODER_TEST = "src/ccaa/tests/test_madrid_module.catala_en.md"

IMPLEMENTED_MODULE = """\
> Module Madrid_module

Texto literal copiado de la norma.

```catala-metadata
declaration scope Madrid_module.Deduction:
  input base_amount content money
  output deduction content money
```

```catala
declaration scope Madrid_module.Deduction:
  input base_amount content money
  output deduction content money

scope Madrid_module.Deduction:
  definition deduction equals $0.00
```
"""

SKELETON_MODULE = """\
> Module Madrid_module

Pendiente de implementación.

```catala-metadata
declaration scope Madrid_module.Deduction:
  input base_amount content money
  output deduction content money
```
"""

ORACLE_WITH_TESTS = """\
> Using Madrid_module

# Tests (Oracle) — W2-M-99

```catala
#[test]
declaration scope Test_Oracle_Base_Cero:
  output result scope Madrid_module.Deduction
scope Test_Oracle_Base_Cero:
  definition result.base_amount equals $0.00
  assertion result.deduction = $0.00
```
"""

# El esqueleto que depositaba el Oracle: cinco líneas y «Pendiente», sin ni un `#[test]`.
ORACLE_PENDING = """\
> Using Madrid_module

# Tests (Oracle) — W2-M-99 Deducción por acogimiento familiar

Pendiente.
"""

# Prosa que menciona el atributo y un atributo comentado dentro de un bloque `catala`.
ORACLE_TEST_ONLY_IN_PROSE = """\
> Using Madrid_module

# Tests (Oracle) — W2-M-99

Queda un `#[test]` por escribir; esta prosa menciona #[test] pero no lo ejecuta.

```catala
# #[test]
declaration scope Test_Oracle_Pendiente:
  output result scope Madrid_module.Deduction
```
"""


def write(root: Path, relative: str, text: str) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_json(root: Path, relative: str, payload: object) -> None:
    write(root, relative, json.dumps(payload, ensure_ascii=False))


def closure(module: str = "Madrid_module", **overrides: object) -> dict:
    """Cierre de un rol tal como lo guarda el registro de auditoría."""
    return {
        "module": module,
        "checks": 1,
        "failed_checks": 0,
        "skipped_checks": 0,
        "open_doubts": 0,
        "blocking_doubts": 0,
        "sha256": "a" * 64,
        **overrides,
    }


def write_registry(root: Path, tickets: dict[str, dict[str, dict]]) -> None:
    write_json(root, REGISTRY, {"tickets": tickets})


def wave2_ticket(**overrides: object) -> dict:
    ticket: dict = {
        "id": TICKET_ID,
        "wave": 2,
        "module_name": "Madrid_module",
        "target_file": TARGET,
        "test_file": CODER_TEST,
        "oracle_test_file": ORACLE,
        "articles": ["CCAA_MADRID 10"],
        "edge_classes_strict": True,
    }
    ticket.update(overrides)
    return ticket


class FenceDetectionTest(unittest.TestCase):
    """Detección de «implementado» y de `#[test]`: solo cuenta el código, no la prosa."""

    def test_metadata_sola_no_es_codigo(self) -> None:
        self.assertFalse(check_repo.has_effective_catala(SKELETON_MODULE))

    def test_bloque_catala_vacio_o_de_comentarios_no_es_codigo(self) -> None:
        self.assertFalse(check_repo.has_effective_catala("```catala\n\n```\n"))
        self.assertFalse(check_repo.has_effective_catala("```catala\n# solo un comentario\n```\n"))

    def test_bloque_catala_con_codigo_es_implementado(self) -> None:
        self.assertTrue(check_repo.has_effective_catala(IMPLEMENTED_MODULE))

    def test_el_test_debe_estar_solo_en_su_linea(self) -> None:
        self.assertTrue(check_repo.has_oracle_test(ORACLE_WITH_TESTS))
        self.assertFalse(check_repo.has_oracle_test(ORACLE_PENDING))
        self.assertFalse(check_repo.has_oracle_test(ORACLE_TEST_ONLY_IN_PROSE))

    def test_un_fichero_sin_cercas_es_codigo_a_secas(self) -> None:
        self.assertTrue(check_repo.has_oracle_test("> Using Madrid_module\n\n#[test]\n"))


# Ficheros de tests de la puerta de marcadores (ADR 007 §17): el bueno ejecuta un caso y los otros
# tres son los que `clerk test` deja en «cero fallos sobre cero casos».
TESTS_DIR = "src/ccaa/tests"
TEST_FILE_WITH_CASES = """\
> Using Madrid_module

# Tests (Coder) — W2-M-99

```catala
#[test]
declaration scope Test_Madrid_Base_0_00:
  output result scope Madrid_module.Deduction
```
"""

# Test escrito y sin marca: el bloque `catala` existe, pero no declara ningún caso de prueba.
TEST_FILE_WITHOUT_MARKER = """\
> Using Madrid_module

# Tests (Coder) — W2-M-99

```catala
declaration scope Test_Madrid_Base_0_00:
  output result scope Madrid_module.Deduction
```
"""

# La marca con variante: es el caso de W2-CB-05, cuyos 35 casos se marcaron con `##[test]`.
TEST_FILE_WITH_VARIANT = """\
> Using Madrid_module

# Tests (Oracle) — W2-M-99

```catala
##[test]
declaration scope Test_Madrid_Base_0_00:
  output result scope Madrid_module.Deduction
```
"""

# El atributo existe, pero fuera del bloque `catala`: Catala no lo ve.
TEST_FILE_WITH_MARKER_IN_PROSE = """\
> Using Madrid_module

# Tests (Oracle) — W2-M-99

Falta envolver el caso de debajo en un bloque `catala`.

#[test]
declaration scope Test_Madrid_Base_0_00:
  output result scope Madrid_module.Deduction
"""

# El atributo comentado tampoco ejecuta nada, y no es una variante del marcador.
TEST_FILE_WITH_COMMENTED_MARKER = """\
> Using Madrid_module

# Tests (Oracle) — W2-M-99

```catala
# #[test]
declaration scope Test_Madrid_Base_0_00:
  output result scope Madrid_module.Deduction
```
"""

TEST_FILE_PENDING = """\
> Using Madrid_module

# Tests (Coder) — W2-M-99

Pendiente.
"""


class TestMarkerGateTest(unittest.TestCase):
    """Puerta de marcadores (ADR 007 §17): un fichero de tests ejecuta casos o es un error.

    «Cero fallos» y «cero casos» son estados distintos: el fichero tiene que llevar `#[test]`
    dentro de un bloque ```` ```catala ````, sin variantes (`##[test]`, `#[Test]`, `# [test]`) y
    sin el atributo fuera del bloque. Un esqueleto «Pendiente.» no se toca.
    """

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def check(self) -> list[str]:
        errors: list[str] = []
        check_repo.check_test_markers(self.root, errors)
        return errors

    def coder_test(self) -> str:
        return f"{TESTS_DIR}/test_madrid_module.catala_en.md"

    def oracle_test(self) -> str:
        return f"{TESTS_DIR}/test_madrid_module_oracle.catala_en.md"

    def test_un_fichero_con_su_test_en_el_bloque_catala_pasa(self) -> None:
        write(self.root, self.coder_test(), TEST_FILE_WITH_CASES)
        self.assertEqual(self.check(), [])

    def test_un_fichero_sin_ningun_test_se_rechaza(self) -> None:
        write(self.root, self.coder_test(), TEST_FILE_WITHOUT_MARKER)
        errors = self.check()
        self.assertEqual(len(errors), 1, errors)
        self.assertIn(self.coder_test(), errors[0])
        self.assertIn("no tiene ningún `#[test]` dentro de un bloque `catala`", errors[0])
        self.assertIn("cero casos", errors[0])
        self.assertIn("ADR 007 §17", errors[0])

    def test_una_variante_del_marcador_se_rechaza_con_fichero_y_linea(self) -> None:
        for variant in ("##[test]", "#[Test]", "# [test]", "#[ tests ]"):
            with self.subTest(variant=variant):
                write(
                    self.root,
                    self.oracle_test(),
                    TEST_FILE_WITH_VARIANT.replace("##[test]", variant),
                )
                errors = self.check()
                self.assertEqual(len(errors), 2, errors)
                self.assertIn(
                    f"{self.oracle_test()}:6: marcador de test con una variante (`{variant}`)",
                    errors[0],
                )
                self.assertIn("no tiene ningún `#[test]` dentro de un bloque `catala`", errors[1])

    def test_un_test_fuera_del_bloque_catala_no_cuenta(self) -> None:
        write(self.root, self.oracle_test(), TEST_FILE_WITH_MARKER_IN_PROSE)
        errors = self.check()
        self.assertEqual(len(errors), 2, errors)
        self.assertIn(
            f"{self.oracle_test()}:7: el marcador `#[test]` está fuera de un bloque `catala`",
            errors[0],
        )
        self.assertIn("no tiene ningún `#[test]` dentro de un bloque `catala`", errors[1])

    def test_un_test_dentro_de_otra_cerca_no_es_codigo_catala(self) -> None:
        write(
            self.root,
            self.coder_test(),
            f"> Using Madrid_module\n\n# Tests\n\n```text\n#[test]\n```\n",
        )
        errors = self.check()
        self.assertEqual(len(errors), 2, errors)
        self.assertIn("está fuera de un bloque `catala`", errors[0])

    def test_un_marcador_comentado_no_es_una_variante_ni_un_caso(self) -> None:
        write(self.root, self.oracle_test(), TEST_FILE_WITH_COMMENTED_MARKER)
        errors = self.check()
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("no tiene ningún `#[test]` dentro de un bloque `catala`", errors[0])

    def test_el_esqueleto_pendiente_no_se_toca(self) -> None:
        write(self.root, self.coder_test(), TEST_FILE_PENDING)
        self.assertEqual(self.check(), [])

    def test_solo_se_miran_los_test_de_los_directorios_tests(self) -> None:
        write(self.root, "src/ccaa/2026/madrid/notas.catala_en.md", TEST_FILE_WITHOUT_MARKER)
        write(self.root, "src/ccaa/2026/madrid/test_suelto.catala_en.md", TEST_FILE_WITHOUT_MARKER)
        write(self.root, f"{TESTS_DIR}/helper.catala_en.md", TEST_FILE_WITHOUT_MARKER)
        write(self.root, "tests/test_fuera_de_src.catala_en.md", TEST_FILE_WITHOUT_MARKER)
        self.assertEqual(self.check(), [])


class Wave2ClosureGateTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def build(
        self,
        ticket: dict | None = None,
        *,
        module_text: str = IMPLEMENTED_MODULE,
        oracle_text: str = ORACLE_WITH_TESTS,
        reports: tuple[str, ...] = ("coder", "oracle"),
        contract: str = CONTRACT,
        wave: object = 2,
        module: bool = True,
        oracle: bool = True,
    ) -> dict:
        data = wave2_ticket() if ticket is None else ticket
        write_json(self.root, contract, {"wave": wave, "tickets": [data]})
        if module:
            write(self.root, str(data["target_file"]), module_text)
        if oracle:
            write(self.root, str(data["oracle_test_file"]), oracle_text)
        write_registry(self.root, {str(data["id"]): {role: closure() for role in reports}})
        return data

    def check(self) -> tuple[list[str], list[str]]:
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_wave2_closures(self.root, errors, warnings)
        return errors, warnings

    def test_esqueleto_sin_catala_no_exige_cierre(self) -> None:
        self.build(module_text=SKELETON_MODULE, reports=())
        errors, warnings = self.check()
        self.assertEqual((errors, warnings), ([], []))

    def test_contrato_por_delante_del_codigo_no_falla(self) -> None:
        self.build(module=False, oracle=False, reports=())
        self.assertEqual(self.check(), ([], []))

    def test_modulo_implementado_completo_pasa(self) -> None:
        self.build()
        self.assertEqual(self.check(), ([], []))

    def test_falta_el_cierre_del_coder(self) -> None:
        self.build(reports=("oracle",))
        errors, _ = self.check()
        self.assertEqual(len(errors), 1)
        self.assertIn("cierre del Coder", errors[0])
        self.assertIn(TICKET_ID, errors[0])
        self.assertIn(TARGET, errors[0])

    def test_falta_el_cierre_del_oracle(self) -> None:
        self.build(reports=("coder",))
        errors, _ = self.check()
        self.assertEqual(len(errors), 1)
        self.assertIn("cierre del Oracle", errors[0])
        self.assertNotIn("falta el cierre del Coder", errors[0])

    def test_falta_el_fichero_de_tests_del_oracle(self) -> None:
        self.build(oracle=False)
        errors, _ = self.check()
        self.assertEqual(len(errors), 1)
        self.assertIn(f"falta el fichero de tests del Oracle {ORACLE}", errors[0])

    def test_oracle_con_pendiente_falla(self) -> None:
        self.build(oracle_text=ORACLE_PENDING)
        errors, _ = self.check()
        self.assertEqual(len(errors), 1)
        self.assertIn("no tiene ningún `#[test]` de código", errors[0])
        self.assertIn(ORACLE, errors[0])

    def test_test_solo_en_comentario_o_prosa_no_cuenta(self) -> None:
        self.build(oracle_text=ORACLE_TEST_ONLY_IN_PROSE)
        errors, _ = self.check()
        self.assertEqual(len(errors), 1)
        self.assertIn("no tiene ningún `#[test]` de código", errors[0])

    def test_otras_oleadas_no_se_comprueban(self) -> None:
        wave1 = {
            "id": "W1-99",
            "target_file": TARGET,
            "test_file": CODER_TEST,
            "oracle_test_file": ORACLE,
        }
        self.build(ticket=wave1, reports=(), contract="contracts/irpf_estatal.json", wave="1")
        self.assertEqual(self.check(), ([], []))


class RealImplementedModuleNegativeControlTest(unittest.TestCase):
    """Control negativo con los módulos reales de W2-GA-08 y W2-M-06.

    Los dos tickets llegaron con el módulo implementado y un Oracle de cinco líneas con
    «Pendiente»: la puerta debe rechazarlos. El mismo módulo con un Oracle de verdad pasa, de
    modo que el único cambio que decide el veredicto es el contenido del Oracle.
    """

    CASES = (
        (
            "W2-GA-08",
            "galicia",
            "src/ccaa/2026/galicia/galicia_market_and_project_deductions.catala_en.md",
            "src/ccaa/tests/test_galicia_market_and_project_deductions.catala_en.md",
            "src/ccaa/tests/test_galicia_market_and_project_deductions_oracle.catala_en.md",
        ),
        (
            "W2-M-06",
            "madrid",
            "src/ccaa/2026/madrid/madrid_foster_care_deductions.catala_en.md",
            "src/ccaa/tests/test_madrid_foster_care_deductions.catala_en.md",
            "src/ccaa/tests/test_madrid_foster_care_deductions_oracle.catala_en.md",
        ),
    )

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def build(self, cases, *, reports: tuple[str, ...] = ("coder", "oracle"), oracle_text=None) -> None:
        for ccaa in {case[1] for case in cases}:
            tickets = [
                {
                    "id": ticket_id,
                    "wave": 2,
                    "module_name": ticket_id,
                    "target_file": target,
                    "test_file": coder_test,
                    "oracle_test_file": oracle,
                }
                for ticket_id, case_ccaa, target, coder_test, oracle in cases
                if case_ccaa == ccaa
            ]
            write_json(
                self.root, f"contracts/irpf_{ccaa}.json", {"ccaa": ccaa, "wave": 2, "tickets": tickets}
            )
        write_registry(self.root, {case[0]: {role: closure() for role in reports} for case in cases})
        for _ticket_id, _ccaa, target, _coder_test, oracle in cases:
            destination = self.root / target
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO_ROOT / target, destination)
            write(self.root, oracle, ORACLE_PENDING if oracle_text is None else oracle_text)

    def check(self) -> list[str]:
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_wave2_closures(self.root, errors, warnings)
        return errors

    def test_modulo_real_con_oracle_pendiente_se_rechaza(self) -> None:
        self.build(self.CASES)
        errors = self.check()
        for ticket_id, _ccaa, _target, _coder_test, oracle in self.CASES:
            with self.subTest(ticket=ticket_id):
                mine = [error for error in errors if f"({ticket_id})" in error]
                self.assertEqual(len(mine), 1, errors)
                self.assertIn("no tiene ningún `#[test]` de código", mine[0])
                self.assertIn(oracle, mine[0])
        self.assertEqual(len(errors), len(self.CASES))

    def test_el_mismo_modulo_con_oracle_de_verdad_pasa(self) -> None:
        self.build(self.CASES, oracle_text=ORACLE_WITH_TESTS)
        self.assertEqual(self.check(), [])

    def test_sin_cierre_del_oracle_tambien_se_rechaza(self) -> None:
        self.build(self.CASES, reports=("coder",), oracle_text=ORACLE_WITH_TESTS)
        errors = self.check()
        for ticket_id, *_ in self.CASES:
            with self.subTest(ticket=ticket_id):
                mine = [error for error in errors if f"({ticket_id})" in error]
                self.assertEqual(len(mine), 1, errors)
                self.assertIn("cierre del Oracle", mine[0])


class MainWiringTest(unittest.TestCase):
    """La puerta está enganchada en `main()`, activa por defecto y omisible en el worktree del Coder con `--skip-wave2-closures`."""

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def run_main(self, *argv: str) -> tuple[int, str]:
        stubs = (
            mock.patch.object(check_repo, "ROOT", self.root),
            mock.patch.object(check_repo, "check_required_files", lambda root, errors: None),
            mock.patch.object(check_repo, "check_sources_manifest", lambda root, errors: None),
            mock.patch.object(check_repo, "check_catala_modules_and_duplicates", lambda root, errors: None),
            mock.patch.object(check_repo, "check_contract_files", lambda root, errors, warnings: None),
            mock.patch.object(
                check_repo, "check_contract_states", lambda root, errors, warnings: None
            ),
            mock.patch.object(
                check_repo, "check_legal_and_boundaries", lambda root, errors, warnings, **kwargs: None
            ),
            mock.patch.object(check_repo, "check_normative_coverage", lambda root, errors: None),
        )
        for stub in stubs:
            stub.start()
        try:
            stderr = io.StringIO()
            with redirect_stderr(stderr), redirect_stdout(io.StringIO()):
                code = check_repo.main(list(argv))
            return code, stderr.getvalue()
        finally:
            for stub in reversed(stubs):
                stub.stop()

    def build(self, *, reports: tuple[str, ...]) -> None:
        write_json(
            self.root, CONTRACT, {"ccaa": "madrid", "wave": 2, "tickets": [wave2_ticket()]}
        )
        write(self.root, TARGET, IMPLEMENTED_MODULE)
        write(self.root, ORACLE, ORACLE_WITH_TESTS)
        write_registry(self.root, {TICKET_ID: {role: closure() for role in reports}})

    def test_main_falla_por_la_puerta_aunque_se_omitan_reports_e_indice(self) -> None:
        self.build(reports=("coder",))
        code, stderr = self.run_main("--skip-symbol-index", "--skip-reports")
        self.assertEqual(code, 1)
        self.assertIn("cierre del Oracle", stderr)

    def test_main_pasa_sin_la_puerta_de_cierres_en_un_worktree_de_coder(self) -> None:
        """`--skip-wave2-closures` es la salida del Coder: su Oracle aún no existe."""
        self.build(reports=("coder",))
        code, stderr = self.run_main(
            "--skip-symbol-index", "--skip-reports", "--skip-wave2-closures"
        )
        self.assertEqual((code, stderr), (0, ""))

    def test_main_pasa_con_el_cierre_completo(self) -> None:
        self.build(reports=("coder", "oracle"))
        code, stderr = self.run_main("--skip-symbol-index", "--skip-reports")
        self.assertEqual((code, stderr), (0, ""))

    def test_main_falla_por_un_marcador_de_test_con_variante(self) -> None:
        """La puerta de marcadores está enganchada en `main()` y no tiene bandera de omisión."""
        self.build(reports=("coder", "oracle"))
        broken = f"{TESTS_DIR}/test_madrid_variante.catala_en.md"
        write(
            self.root,
            broken,
            "# Tests\n\n```catala\n##[test]\ndeclaration scope Test_X:\n  output x content money\n```\n",
        )
        code, stderr = self.run_main("--skip-symbol-index", "--skip-reports")
        self.assertEqual(code, 1)
        self.assertIn(f"{broken}:4: marcador de test con una variante", stderr)


class IndependentFixtureSmokeTest(unittest.TestCase):
    """Humo de la fixture independiente: mismo módulo, dos Oracles, dos veredictos."""

    def test_humo_de_la_fixture(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_json(
                root,
                CONTRACT,
                {"ccaa": "madrid", "wave": 2, "tickets": [wave2_ticket()]},
            )
            write(root, TARGET, IMPLEMENTED_MODULE)
            write_registry(root, {TICKET_ID: {"coder": closure(), "oracle": closure()}})

            write(root, ORACLE, ORACLE_WITH_TESTS)
            errors: list[str] = []
            check_repo.check_wave2_closures(root, errors, [])
            self.assertEqual(errors, [])

            write(root, ORACLE, ORACLE_PENDING)
            errors = []
            check_repo.check_wave2_closures(root, errors, [])
            self.assertEqual(len(errors), 1, errors)
            self.assertIn("`#[test]`", errors[0])


# --------------------------------------------------------------------------------------------
# Forma de los contratos, colisiones entre tickets y registro de auditoría
# --------------------------------------------------------------------------------------------


def estado_ticket(**overrides: object) -> dict:
    """Ticket estatal con el contrato completo."""
    ticket: dict = {
        "id": "W4-IS-01",
        "wave": "4",
        "module_name": "Lis_module",
        "target_file": "src/lis/2026/lis_module.catala_en.md",
        "test_file": "src/lis/tests/test_lis_module.catala_en.md",
        "oracle_test_file": "src/lis/tests/test_lis_module_oracle.catala_en.md",
        "articles": ["LIS 12", "LIS 13"],
        "edge_classes": ["negative_money"],
        "edge_classes_strict": True,
    }
    ticket.update(overrides)
    return ticket


AMENDED_MODULE = "Capital_gains_rules"
AMENDED_TARGET = "src/lirpf/2026/capital_gains_rules.catala_en.md"


def amended_ticket(ticket_id: str = "W1-08", **overrides: object) -> dict:
    """El ticket cuyo módulo enmiendan B0-A y B0-B."""
    ticket: dict = {
        "id": ticket_id,
        "module_name": AMENDED_MODULE,
        "target_file": AMENDED_TARGET,
        "test_file": "src/lirpf/tests/test_capital_gains_rules.catala_en.md",
        "oracle_test_file": "src/lirpf/tests/test_capital_gains_rules_oracle.catala_en.md",
    }
    ticket.update(overrides)
    return ticket


def amending_ticket(ticket_id: str, **overrides: object) -> dict:
    """Ticket sin módulo propio: enmienda el de W1-08 con otros tests."""
    ticket: dict = {
        "id": ticket_id,
        "amends": "W1-08",
        "module_name": AMENDED_MODULE,
        "target_file": AMENDED_TARGET,
        "test_file": "src/lirpf/tests/test_capital_gains_rules_b0.catala_en.md",
        "oracle_test_file": "src/lirpf/tests/test_capital_gains_rules_b0_oracle.catala_en.md",
    }
    ticket.update(overrides)
    return ticket


OTHER_TICKET = {
    "module_name": "Otro_modulo",
    "target_file": "src/lirpf/2026/otro.catala_en.md",
    "test_file": "src/lirpf/tests/test_otro.catala_en.md",
    "oracle_test_file": "src/lirpf/tests/test_otro_oracle.catala_en.md",
}


class ContractFilesTest(unittest.TestCase):
    """Rutas y forma de los tickets, y colisiones entre **todos** los contratos.

    Un módulo, un test o un `target_file` no puede ser de dos tickets. La única repetición amparada
    es la de un ticket que enmienda a otro (`amends`) sobre el mismo módulo y fichero.
    """

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def check(self, **contracts: list[dict]) -> tuple[list[str], list[str]]:
        for name, tickets in contracts.items():
            wave = "1" if name == "irpf_estatal" else "4"
            write_json(self.root, f"contracts/{name}.json", {"wave": wave, "tickets": tickets})
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_contract_files(self.root, errors, warnings)
        return errors, warnings

    def assert_single_error(self, errors: list[str], *fragments: str) -> None:
        self.assertEqual(len(errors), 1, errors)
        for text in fragments:
            self.assertIn(text, errors[0])

    def test_un_contrato_valido_no_da_errores(self) -> None:
        self.assertEqual(self.check(sociedades=[estado_ticket()])[0], [])

    def test_sin_ningun_contrato_se_falla(self) -> None:
        self.assert_single_error(self.check()[0], "contracts/*.json")

    def test_un_contrato_que_no_es_json_se_rechaza(self) -> None:
        write(self.root, "contracts/roto.json", "{")
        self.assert_single_error(self.check(sociedades=[estado_ticket()])[0], "roto.json")

    def test_el_modulo_vive_bajo_el_area_y_el_ejercicio(self) -> None:
        errors, _ = self.check(sociedades=[estado_ticket(target_file="src/lis/lis_module.catala_en.md")])
        self.assertTrue(any("no vive bajo src/<área>/2026/" in error for error in errors), errors)

    def test_los_tests_viven_en_el_directorio_del_area_del_modulo(self) -> None:
        errors, _ = self.check(
            sociedades=[estado_ticket(test_file="src/ccaa/tests/test_lis_module.catala_en.md")]
        )
        self.assertTrue(any("fuera de src/lis/tests/" in error for error in errors), errors)

    def test_un_ticket_son_de_uno_a_tres_articulos(self) -> None:
        for articles in ([], ["LIS 12", "LIS 13", "LIS 14", "LIS 15"]):
            with self.subTest(articles=articles):
                errors, _ = self.check(sociedades=[estado_ticket(articles=articles)])
                self.assert_single_error(errors, "W4-IS-01", "de 1 a 3 artículos")

    def test_las_clases_de_entrada_son_un_minimo_exigible(self) -> None:
        errors, _ = self.check(sociedades=[estado_ticket(edge_classes_strict=False)])
        self.assert_single_error(errors, "'edge_classes_strict' debe ser true")

    def test_un_id_repetido_se_rechaza(self) -> None:
        errors, _ = self.check(sociedades=[estado_ticket()], otro=[estado_ticket()])
        self.assert_single_error(errors, "W4-IS-01", "ya está en")

    def test_dos_tickets_no_pueden_compartir_fichero_de_tests(self) -> None:
        shared = {**OTHER_TICKET, "test_file": amended_ticket()["test_file"]}
        errors, _ = self.check(irpf_estatal=[amended_ticket(), amended_ticket("W1-09", **shared)])
        self.assert_single_error(errors, "Colisión de fichero", "ya es de W1-08")

    def test_dos_contratos_distintos_no_pueden_compartir_modulo(self) -> None:
        errors, _ = self.check(
            irpf_estatal=[amended_ticket()], sociedades=[estado_ticket(module_name=AMENDED_MODULE)]
        )
        self.assert_single_error(errors, "Colisión de módulo", "W4-IS-01")

    def test_la_enmienda_se_ampara_con_un_aviso(self) -> None:
        errors, warnings = self.check(
            irpf_estatal=[amended_ticket(), amending_ticket("B0-A"), amending_ticket("B0-B")]
        )
        self.assertEqual(errors, [])
        excused = [warning for warning in warnings if "`amends`" in warning]
        self.assertEqual(len(excused), 1, warnings)
        self.assertIn("W1-08", excused[0])
        self.assertIn(AMENDED_MODULE, excused[0])

    def test_sin_amends_la_misma_repeticion_es_un_error(self) -> None:
        errors, _ = self.check(irpf_estatal=[amended_ticket(), amending_ticket("B0-A", amends="")])
        self.assertTrue(any("Colisión de módulo" in error for error in errors), errors)

    def test_la_enmienda_no_ampara_repetir_un_modulo_ajeno(self) -> None:
        intruder = amending_ticket(
            "B0-A", module_name="Otro_modulo", target_file="src/lirpf/2026/otro_b0.catala_en.md"
        )
        errors, _ = self.check(
            irpf_estatal=[amended_ticket(), amended_ticket("W1-09", **OTHER_TICKET), intruder]
        )
        self.assert_single_error(errors, "Colisión de módulo", "ya es de W1-09")

    def test_la_enmienda_no_ampara_repetir_el_modulo_en_otro_fichero(self) -> None:
        copy = amending_ticket("B0-A", target_file="src/lirpf/2026/capital_gains_rules_v2.catala_en.md")
        errors, _ = self.check(irpf_estatal=[amended_ticket(), copy])
        self.assert_single_error(errors, "Colisión de módulo")


class AuditRegistryTest(unittest.TestCase):
    """Un `auditado` exige el cierre del Blind Auditor; solo los heredados pasan con aviso."""

    def check(self, tickets: dict, *audited: str) -> tuple[list[str], list[str]]:
        rows = "".join(f"| {tid} | `M` | `src/x.catala_en.md` | **`auditado`** |\n" for tid in audited)
        header = "| Ticket | Módulo Catala | Archivo | Estado |\n| :--- | :--- | :--- | :--- |\n"
        errors: list[str] = []
        warnings: list[str] = []
        with tempfile.TemporaryDirectory() as tmp:
            write_registry(Path(tmp), tickets)
            write(Path(tmp), "docs/COVERAGE.md", header + rows)
            check_repo.check_audit_registry(Path(tmp), errors, warnings)
        return errors, warnings

    def test_un_auditado_con_su_auditor_pasa(self) -> None:
        self.assertEqual(self.check({TICKET_ID: {"auditor": closure()}}, TICKET_ID), ([], []))

    def test_un_auditado_sin_auditor_es_un_error(self) -> None:
        errors, _ = self.check({TICKET_ID: {"coder": closure()}}, TICKET_ID)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn(TICKET_ID, errors[0])

    def test_un_auditado_heredado_solo_avisa(self) -> None:
        errors, warnings = self.check({TICKET_ID: {"coder": closure()}}, "W1-01")
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1, warnings)

    def test_un_cierre_con_una_duda_bloqueante_es_un_error(self) -> None:
        errors, _ = self.check({TICKET_ID: {"auditor": closure(blocking_doubts=1)}}, TICKET_ID)
        self.assertEqual(len(errors), 1, errors)


if __name__ == "__main__":
    unittest.main()
