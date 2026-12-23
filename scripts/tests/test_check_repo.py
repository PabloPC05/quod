"""Tests de `scripts/check_repo.py` (puerta de cierres de la Oleada 2).

La regla que se prueba: todo ticket de la Oleada 2 cuyo `target_file` ya lleva código Catala
efectivo debe tener `docs/ticket_reports/<ticket_id>__coder.json`,
`docs/ticket_reports/<ticket_id>__oracle.json` y al menos un `#[test]` de código en el
`oracle_test_file` declarado. Un esqueleto de Oracle con «Pendiente» ya no cierra el ticket.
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

import backlog_fragments  # noqa: E402
import check_repo  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]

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


def closure_report(ticket_id: str = TICKET_ID, role: str = "coder") -> dict:
    """Cierre mínimo con la forma del esquema, suficiente para la puerta."""
    return {
        "ticket_id": ticket_id,
        "role": role,
        "module": "Madrid_module",
        "thresholds_verified": ["$0.00"],
        "edge_classes_verified": [],
        "decisions": [],
        "open_doubts": [],
        "checks_run": [{"command": "clerk typecheck", "status": "ok", "duration_seconds": None}],
    }


def write(root: Path, relative: str, text: str) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_json(root: Path, relative: str, payload: object) -> None:
    write(root, relative, json.dumps(payload, ensure_ascii=False))


def wave2_ticket(**overrides: object) -> dict:
    ticket: dict = {
        "id": TICKET_ID,
        "wave": 2,
        "module_name": "Madrid_module",
        "target_file": TARGET,
        "test_file": CODER_TEST,
        "oracle_test_file": ORACLE,
    }
    ticket.update(overrides)
    return ticket


FRAGMENT_SCHEMA = "docs/wave2_backlog/schema.json"
FRAGMENT = "docs/wave2_backlog/madrid.json"
FAKE_SHA256 = "a" * 64
# El scope se llama como el de `produces`/`consumes` del ticket: un `produces` de un scope que su
# `catala-metadata` no declara es el hueco de W2-IB-11 y lo rechaza `check_fragment_freeze_interface`.
FRAGMENT_METADATA = (
    "declaration scope Madrid_module:\n"
    "  input base_amount content money\n"
    "  input pending_input content boolean\n"
    "  output deduction content money\n"
)


def contract_ticket(**overrides: object) -> dict:
    """Ticket con el contrato completo de AGENTS.md §5, el que exige el esquema del fragmento."""
    ticket: dict = {
        "id": TICKET_ID,
        "module_name": "Madrid_module",
        "target_file": TARGET,
        "test_file": CODER_TEST,
        "oracle_test_file": ORACLE,
        "articles": ["CCAA_MADRID 10", "CCAA_MADRID 12"],
        "boundary_thresholds": ["$300.00", "$390,000.00"],
        "edge_classes": ["negative_money", "boundary_dates"],
        "edge_classes_strict": True,
        "produces": [{"scope": "Madrid_module", "name": "deduction", "type": "money"}],
        "consumes": [
            {"scope": "Madrid_module", "name": "base_amount", "type": "money", "from": "W1-14"},
            {"scope": "Madrid_module", "name": "pending_input", "type": "boolean", "from": None},
        ],
        "catala_metadata": FRAGMENT_METADATA,
        "catala_metadata_sha256": FAKE_SHA256,
    }
    ticket.update(overrides)
    return ticket


def fragment(**overrides: object) -> dict:
    """Fragmento mínimo válido: las claves del contrato con una incompatibilidad y un tope."""
    data: dict = {
        "ccaa": "madrid",
        "wave": 2,
        "source_norm": "CCAA_MADRID",
        "planner_freeze": {
            "catala_metadata": FRAGMENT_METADATA,
            "catala_metadata_sha256": FAKE_SHA256,
        },
        "incompatibilities": [
            {
                "article": "CCAA_MADRID 10.4",
                "deductions": [
                    "MadridMortgageCostIncreaseDeduction.mortgage_cost_increase_deduction",
                    "MadridYoungMortgageInterestDeduction.young_mortgage_interest_deduction",
                ],
                "chooser": "contribuyente",
                "basis": "por los mismos intereses de la vivienda habitual",
                "rule": "4. Esta deducción es incompatible con la deducción que regula "
                "el artículo 12.",
                "resolution": "La elección llega como dato del llamador, con `exception`.",
                "tickets": [TICKET_ID],
            }
        ],
        "global_caps": [
            {
                "article": "CCAA_MADRID 18.1",
                "scope": "contribuyente",
                "amount": "$26,414.22",
                "deductions": ["MadridFamilyFosterCareDeduction.family_foster_care_deduction"],
                "rule": "1. Solo tendrán derecho a la aplicación de las deducciones establecidas "
                "en los artículos 6, 7 y 8 aquellos contribuyentes cuya base imponible no sea "
                "superior a 26.414,22 euros en tributación individual.",
                "resolution": "Se publica como `articles_6_7_8_income_limit_met`.",
                "tickets": [TICKET_ID],
            }
        ],
        "tickets": [contract_ticket()],
    }
    data.update(overrides)
    return data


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
        backlog: str = "WAVE2_BACKLOG.json",
        wave: object = 2,
        module: bool = True,
        oracle: bool = True,
    ) -> dict:
        data = wave2_ticket() if ticket is None else ticket
        write_json(self.root, f"docs/{backlog}", {"wave": wave, "tickets": [data]})
        if module:
            write(self.root, str(data["target_file"]), module_text)
        if oracle:
            write(self.root, str(data["oracle_test_file"]), oracle_text)
        for role in reports:
            write_json(
                self.root,
                f"docs/ticket_reports/{data['id']}__{role}.json",
                closure_report(str(data["id"]), role),
            )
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

    def test_backlog_por_delante_del_codigo_no_falla(self) -> None:
        self.build(module=False, oracle=False, reports=())
        self.assertEqual(self.check(), ([], []))

    def test_modulo_implementado_completo_pasa(self) -> None:
        self.build()
        self.assertEqual(self.check(), ([], []))

    def test_falta_el_cierre_del_coder(self) -> None:
        self.build(reports=("oracle",))
        errors, _ = self.check()
        self.assertEqual(len(errors), 1)
        self.assertIn(f"docs/ticket_reports/{TICKET_ID}__coder.json (no existe)", errors[0])
        self.assertIn(TICKET_ID, errors[0])
        self.assertIn(TARGET, errors[0])

    def test_falta_el_cierre_del_oracle(self) -> None:
        self.build(reports=("coder",))
        errors, _ = self.check()
        self.assertEqual(len(errors), 1)
        self.assertIn(f"docs/ticket_reports/{TICKET_ID}__oracle.json (no existe)", errors[0])
        self.assertNotIn("__coder.json", errors[0])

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

    def test_un_cierre_vacio_o_que_no_es_objeto_no_vale(self) -> None:
        for payload, expected in (("{}", "está vacío"), ("[]", "no es un objeto JSON")):
            with self.subTest(payload=payload):
                self.build(reports=("oracle",))
                write(self.root, f"docs/ticket_reports/{TICKET_ID}__coder.json", payload)
                errors, _ = self.check()
                self.assertEqual(len(errors), 1, errors)
                self.assertIn(expected, errors[0])

    def test_un_cierre_de_otro_ticket_no_vale(self) -> None:
        self.build(reports=("oracle",))
        write_json(
            self.root,
            f"docs/ticket_reports/{TICKET_ID}__coder.json",
            closure_report("W2-M-01", "coder"),
        )
        errors, _ = self.check()
        self.assertEqual(len(errors), 1)
        self.assertIn("declara ticket_id 'W2-M-01'", errors[0])

    def test_el_ticket_duplicado_en_fragmento_y_fusion_se_diagnostica_una_vez(self) -> None:
        self.build(reports=("coder",))
        write_json(
            self.root,
            "docs/wave2_backlog/madrid.json",
            {"ccaa": "madrid", "wave": 2, "tickets": [wave2_ticket()]},
        )
        errors, _ = self.check()
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("docs/WAVE2_BACKLOG.json", errors[0])

    def test_otras_oleadas_no_se_comprueban(self) -> None:
        wave1 = {
            "id": "W1-99",
            "target_file": TARGET,
            "test_file": CODER_TEST,
            "oracle_test_file": ORACLE,
        }
        self.build(ticket=wave1, reports=(), backlog="WAVE1_BACKLOG.json", wave="Oleada 1")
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
                self.root, f"docs/wave2_backlog/{ccaa}.json", {"ccaa": ccaa, "wave": 2, "tickets": tickets}
            )
        for ticket_id, _ccaa, target, _coder_test, oracle in cases:
            destination = self.root / target
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO_ROOT / target, destination)
            write(self.root, oracle, ORACLE_PENDING if oracle_text is None else oracle_text)
            for role in reports:
                write_json(
                    self.root,
                    f"docs/ticket_reports/{ticket_id}__{role}.json",
                    closure_report(ticket_id, role),
                )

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
                self.assertIn(f"docs/ticket_reports/{ticket_id}__oracle.json (no existe)", mine[0])


class Wave2FragmentSchemaTest(unittest.TestCase):
    """El fragmento del Planner valida contra `docs/wave2_backlog/schema.json` (AGENTS.md §5).

    El esquema se copia del repo, no se imita: si el contrato cambia, el test lo sigue.
    """

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def build(self, payload: dict, *, schema: bool = True) -> list[str]:
        if schema:
            destination = self.root / FRAGMENT_SCHEMA
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO_ROOT / FRAGMENT_SCHEMA, destination)
        write_json(self.root, FRAGMENT, payload)
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_planner_fragments(self.root, errors, warnings)
        return errors

    def test_fragmento_valido_no_da_errores(self) -> None:
        self.assertEqual(self.build(fragment()), [])

    def test_las_listas_vacias_valen(self) -> None:
        """La clave es obligatoria, la lista no tiene por qué traer nada."""
        self.assertEqual(self.build(fragment(incompatibilities=[], global_caps=[])), [])

    def test_fragmento_sin_incompatibilities_se_rechaza(self) -> None:
        data = fragment()
        del data["incompatibilities"]
        errors = self.build(data)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("falta el campo obligatorio 'incompatibilities'", errors[0])

    def test_fragmento_sin_global_caps_se_rechaza(self) -> None:
        data = fragment()
        del data["global_caps"]
        errors = self.build(data)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("falta el campo obligatorio 'global_caps'", errors[0])

    def test_un_ticket_con_cuatro_articulos_se_rechaza(self) -> None:
        data = fragment(
            tickets=[
                contract_ticket(
                    articles=[
                        "CCAA_MADRID 10",
                        "CCAA_MADRID 12",
                        "CCAA_MADRID 12 bis",
                        "CCAA_MADRID 18",
                    ]
                )
            ]
        )
        errors = self.build(data)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("sobran elementos (4 > 3)", errors[0])
        self.assertIn("$.tickets[0].articles", errors[0])

    def test_una_edge_class_desconocida_se_rechaza(self) -> None:
        data = fragment(tickets=[contract_ticket(edge_classes=["negative_money", "zero_division"])])
        errors = self.build(data)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("no está entre los valores permitidos", errors[0])
        self.assertIn("$.tickets[0].edge_classes[1]", errors[0])

    def test_sin_el_esquema_el_fragmento_no_pasa(self) -> None:
        errors = self.build(fragment(), schema=False)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn(FRAGMENT_SCHEMA, errors[0])


# La `catala-metadata` de estos tests declara el scope del contrato: es lo que se compara.
CONTRACT_METADATA = (
    "declaration scope Madrid_module:\n"
    "  input base_amount content money\n"
    "  internal helper_amount content money\n"
    "  output deduction content money\n"
    "  scale_source scope Fiscal_math.ProgressiveScale\n"
)

PRODUCES_DEDUCTION = {"scope": "Madrid_module", "name": "deduction", "type": "money"}
CONSUMES_BASE = {"scope": "Madrid_module", "name": "base_amount", "type": "money", "from": "W1-14"}
CONSUMES_SCALE = {
    "scope": "Madrid_module",
    "name": "scale_source",
    "type": "list of Fiscal_math.ScaleBracket",
    "from": "W1-15",
    "via": "subscope",
}


def contract_fragment(
    *,
    consumes: list[dict] | None = None,
    produces: list[dict] | None = None,
    metadata: str = CONTRACT_METADATA,
) -> dict:
    """Fragmento con el contrato de nombres apuntando a la metadata declarada del ticket."""
    return fragment(
        tickets=[
            contract_ticket(
                catala_metadata=metadata,
                consumes=[CONSUMES_BASE] if consumes is None else consumes,
                produces=[PRODUCES_DEDUCTION] if produces is None else produces,
            )
        ]
    )


class Wave2ContractNamesTest(unittest.TestCase):
    """El contrato de nombres se cierra al congelar, contra la `catala-metadata` del ticket.

    Un `consumes` que cita un nombre que su scope no declara (consumir `general_tax_base` donde
    la escala declara `general_taxable_base`) solo se veía en `check_contracts.py`, con el ticket
    ya integrado: esta puerta lo rechaza en el fragmento del Planner. Un `scope` que la metadata
    no declara no se comprueba: puede ser el de otro ticket.
    """

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def build(self, payload: dict) -> tuple[list[str], list[str]]:
        """(errores, avisos) de la comprobación del fragmento escrito en el repo temporal."""
        destination = self.root / FRAGMENT_SCHEMA
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO_ROOT / FRAGMENT_SCHEMA, destination)
        write_json(self.root, FRAGMENT, payload)
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_planner_fragments(self.root, errors, warnings)
        return errors, warnings

    def errors_of(self, payload: dict) -> list[str]:
        return self.build(payload)[0]

    def test_consume_y_produce_que_nombran_la_metadata_no_dan_errores(self) -> None:
        self.assertEqual(self.build(contract_fragment()), ([], []))

    def test_un_consume_con_nombre_inexistente_se_rechaza(self) -> None:
        typo = {**CONSUMES_BASE, "name": "general_tax_base"}
        errors = self.errors_of(contract_fragment(consumes=[typo]))
        self.assertEqual(len(errors), 1, errors)
        self.assertIn(TICKET_ID, errors[0])
        self.assertIn("Madrid_module.general_tax_base", errors[0])
        self.assertIn("no declara ese nombre", errors[0])
        # El mensaje lista lo que el scope sí declara, que es lo que hay que citar.
        self.assertIn("`base_amount`", errors[0])

    def test_un_consume_de_un_scope_que_la_metadata_no_declara_no_se_comprueba(self) -> None:
        """El scope puede ser el de otro ticket del fragmento: sin declaración no hay veredicto."""
        other = {**CONSUMES_BASE, "scope": "Madrid_otro_scope", "name": "base_amount_ajena"}
        self.assertEqual(self.build(contract_fragment(consumes=[other])), ([], []))

    def test_un_consume_que_cita_una_salida_se_rechaza(self) -> None:
        wrong = {**CONSUMES_BASE, "name": "deduction"}
        errors = self.errors_of(contract_fragment(consumes=[wrong]))
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("declara como `output` y no como `input`", errors[0])

    def test_un_consume_por_subscope_tiene_que_ser_un_subscope(self) -> None:
        self.assertEqual(self.errors_of(contract_fragment(consumes=[CONSUMES_SCALE])), [])
        unknown = {**CONSUMES_SCALE, "name": "scale_source_inexistente"}
        errors = self.errors_of(contract_fragment(consumes=[unknown]))
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("no declara ese sub-scope", errors[0])
        self.assertIn("`scale_source`", errors[0])

    def test_un_produce_que_no_es_output_se_rechaza(self) -> None:
        for name, kind in (("helper_amount", "internal"), ("base_amount", "input")):
            with self.subTest(name=name):
                wrong = {**PRODUCES_DEDUCTION, "name": name}
                errors = self.errors_of(contract_fragment(produces=[wrong]))
                self.assertEqual(len(errors), 1, errors)
                self.assertIn(f"declara como `{kind}` y no como `output`", errors[0])

    def test_un_produce_con_nombre_inexistente_se_rechaza(self) -> None:
        wrong = {**PRODUCES_DEDUCTION, "name": "deduction_ajena"}
        errors = self.errors_of(contract_fragment(produces=[wrong]))
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("Madrid_module.deduction_ajena", errors[0])
        self.assertIn("no declara ese nombre", errors[0])

    def test_una_excepcion_documentada_avisa_y_no_bloquea(self) -> None:
        """Lo que la lista de excepciones ampara pasa como WARNING, con el motivo a la vista."""
        typo = {**CONSUMES_BASE, "name": "general_tax_base"}
        key = (TICKET_ID, "consumes", "Madrid_module", "general_tax_base")
        exceptions = {key: "hueco ya congelado"}
        with mock.patch.dict(check_repo.WAVE2_CONTRACT_NAME_EXCEPTIONS, exceptions):
            errors, warnings = self.build(contract_fragment(consumes=[typo]))
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1, warnings)
        self.assertIn("lista de excepciones", warnings[0])
        self.assertIn("hueco ya congelado", warnings[0])

    def test_sin_metadata_propia_manda_la_congelada_del_fragmento(self) -> None:
        self.assertEqual(check_repo.frozen_contract_metadata({}, {}), "")
        self.assertEqual(
            check_repo.frozen_contract_metadata(
                {"catala_metadata": ""}, {"planner_freeze": {"catala_metadata": CONTRACT_METADATA}}
            ),
            CONTRACT_METADATA,
        )
        self.assertEqual(
            check_repo.frozen_contract_metadata(
                {"catala_metadata": "declaration scope Otro:\n"},
                {"planner_freeze": {"catala_metadata": CONTRACT_METADATA}},
            ),
            "declaration scope Otro:\n",
        )


class Wave2FreezeInterfaceTest(unittest.TestCase):
    """Fragmento completo al congelar (docs/archive/HANDOFF_2C.md §4.5 y §4.8), en la CI y no al cablear."""

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def build(self, payload: dict) -> tuple[list[str], list[str]]:
        destination = self.root / FRAGMENT_SCHEMA
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO_ROOT / FRAGMENT_SCHEMA, destination)
        write_json(self.root, FRAGMENT, payload)
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_planner_fragments(self.root, errors, warnings)
        return errors, warnings

    def test_produces_de_un_scope_sin_declarar_se_rechaza(self) -> None:
        ticket = contract_ticket(produces=[{"scope": "Madrid_otro", "name": "deduction", "type": "money"}])
        errors, _ = self.build(fragment(tickets=[ticket]))
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("no declara el scope `Madrid_otro`", errors[0])

    def test_zero_divisor_sin_campo_en_la_interfaz_se_rechaza(self) -> None:
        self.assertEqual(self.build(fragment(tickets=[contract_ticket(zero_divisor_fields=["base_amount"])])), ([], []))
        errors, _ = self.build(fragment(tickets=[contract_ticket(zero_divisor_fields=["taxpayers_sharing"])]))
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("`zero_divisor_fields` cita `taxpayers_sharing`", errors[0])

    def test_una_excepcion_amparada_es_un_solo_aviso(self) -> None:
        ticket = contract_ticket(zero_divisor_fields=["taxpayers_sharing", "owners"])
        keys = frozenset({(TICKET_ID, "zero_divisor_fields", "taxpayers_sharing"), (TICKET_ID, "zero_divisor_fields", "owners")})
        with mock.patch.object(check_repo.wire_wave2, "FREEZE_INTERFACE_EXCEPTIONS", keys):
            errors, warnings = self.build(fragment(tickets=[ticket]))
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1, warnings)
        self.assertIn(f"{TICKET_ID} (2)", warnings[0])

    def test_el_id_lleva_la_sigla_del_territorio(self) -> None:
        errors, _ = self.build(fragment(tickets=[contract_ticket(id="W2-MD-01")]))
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("se espera `W2-M-NN`", errors[0])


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
            mock.patch.object(check_repo, "check_backlogs", lambda root, errors, warnings: None),
            mock.patch.object(
                check_repo, "check_planner_fragments", lambda root, errors, warnings: None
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
            self.root, "docs/wave2_backlog/madrid.json", {"ccaa": "madrid", "wave": 2, "tickets": [wave2_ticket()]}
        )
        write(self.root, TARGET, IMPLEMENTED_MODULE)
        write(self.root, ORACLE, ORACLE_WITH_TESTS)
        for role in reports:
            write_json(
                self.root, f"docs/ticket_reports/{TICKET_ID}__{role}.json", closure_report(TICKET_ID, role)
            )

    def test_main_falla_por_la_puerta_aunque_se_omitan_reports_e_indice(self) -> None:
        self.build(reports=("coder",))
        code, stderr = self.run_main("--skip-symbol-index", "--skip-reports")
        self.assertEqual(code, 1)
        self.assertIn(f"docs/ticket_reports/{TICKET_ID}__oracle.json (no existe)", stderr)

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
                "docs/wave2_backlog/madrid.json",
                {"ccaa": "madrid", "wave": 2, "tickets": [wave2_ticket()]},
            )
            write(root, TARGET, IMPLEMENTED_MODULE)
            for role in ("coder", "oracle"):
                write_json(
                    root, f"docs/ticket_reports/{TICKET_ID}__{role}.json", closure_report(TICKET_ID, role)
                )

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
# Fragmentos de las oleadas estatales (4, 5, 6) y colisiones entre todo lo que declara tickets
# --------------------------------------------------------------------------------------------

ESTADO_SCHEMA = "docs/wave_backlog_schema.json"
ESTADO_FRAGMENT = "docs/wave4_backlog/sociedades.json"
ESTADO_TARGET = "src/lis/2026/lis_module.catala_en.md"
ESTADO_CODER_TEST = "src/lis/tests/test_lis_module.catala_en.md"
ESTADO_ORACLE = "src/lis/tests/test_lis_module_oracle.catala_en.md"
ESTADO_METADATA = (
    "declaration scope Lis_module:\n"
    "  input pending_input content money\n"
    "  output deduction content money\n"
)


def estado_ticket(**overrides: object) -> dict:
    """Ticket de una oleada estatal: el contrato por ticket del esquema genérico."""
    ticket: dict = {
        "id": "W4-IS-01",
        "wave": "4",
        "module_name": "Lis_module",
        "target_file": ESTADO_TARGET,
        "test_file": ESTADO_CODER_TEST,
        "oracle_test_file": ESTADO_ORACLE,
        "articles": ["LIS 12", "LIS 13"],
        "boundary_thresholds": ["$300.00"],
        "edge_classes": ["negative_money"],
        "edge_classes_strict": True,
        "produces": [{"scope": "Lis_module", "name": "deduction", "type": "money"}],
        "consumes": [
            {"scope": "Lis_module", "name": "pending_input", "type": "money", "from": None}
        ],
        "catala_metadata": ESTADO_METADATA,
        "catala_metadata_sha256": backlog_fragments.digest(ESTADO_METADATA),
    }
    ticket.update(overrides)
    return ticket


def estado_fragment(**overrides: object) -> dict:
    """Fragmento estatal mínimo válido: `wave`, `identifier`, la norma y la spec congelada."""
    data: dict = {
        "wave": "4",
        "identifier": "sociedades",
        "source_norm": "LIS_27_2014",
        "norm_ids": ["LIS_27_2014", "LIRPF_35_2006"],
        "planner_freeze": {
            "catala_metadata": ESTADO_METADATA,
            "catala_metadata_sha256": backlog_fragments.digest(ESTADO_METADATA),
        },
        "tickets": [estado_ticket()],
    }
    data.update(overrides)
    return data


class EstadoFragmentSchemaTest(unittest.TestCase):
    """Los fragmentos de las oleadas ≠ 2 validan contra `docs/wave_backlog_schema.json`.

    El esquema de la Oleada 2 exige las claves de la territorial (`ccaa`, `incompatibilities`,
    `global_caps`), que un fragmento estatal no tiene: sin el genérico, los fragmentos de las
    oleadas 4, 5 y 6 no los validaba nadie. El esquema se copia del repo, no se imita.
    """

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def build(self, payload: dict, *, schema: bool = True) -> list[str]:
        if schema:
            destination = self.root / ESTADO_SCHEMA
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO_ROOT / ESTADO_SCHEMA, destination)
        write_json(self.root, ESTADO_FRAGMENT, payload)
        errors: list[str] = []
        check_repo.check_planner_fragments(self.root, errors, [])
        return errors

    def test_fragmento_estatal_valido_no_da_errores(self) -> None:
        self.assertEqual(self.build(estado_fragment()), [])

    def test_sin_identifier_se_rechaza(self) -> None:
        data = estado_fragment()
        del data["identifier"]
        errors = self.build(data)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("falta el campo obligatorio 'identifier'", errors[0])

    def test_un_ticket_sin_contrato_se_rechaza(self) -> None:
        data = estado_fragment(tickets=[estado_ticket(produces=[], consumes=[])])
        self.assertEqual(self.build(data), [])

    def test_la_huella_de_la_spec_congelada_tiene_que_coincidir(self) -> None:
        freeze = dict(estado_fragment()["planner_freeze"])
        freeze["catala_metadata_sha256"] = "0" * 64
        errors = self.build(estado_fragment(planner_freeze=freeze))
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("planner_freeze", errors[0])
        self.assertIn("SHA-256", errors[0])

    def test_la_huella_de_la_spec_de_un_ticket_tiene_que_coincidir(self) -> None:
        errors = self.build(
            estado_fragment(tickets=[estado_ticket(catala_metadata_sha256="f" * 64)])
        )
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("(W4-IS-01)", errors[0])
        self.assertIn("SHA-256", errors[0])

    def test_la_oleada_declarada_tiene_que_ser_la_del_directorio(self) -> None:
        errors = self.build(estado_fragment(wave="5"))
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("wave4_backlog", errors[0])
        self.assertIn("'4'", errors[0])

    def test_el_modulo_vive_bajo_el_area_y_el_ejercicio(self) -> None:
        errors = self.build(
            estado_fragment(tickets=[estado_ticket(target_file="src/lis/lis_module.catala_en.md")])
        )
        self.assertTrue(any("no vive bajo src/<área>/2026/" in error for error in errors), errors)

    def test_los_tests_viven_en_el_directorio_del_area_del_modulo(self) -> None:
        errors = self.build(
            estado_fragment(
                tickets=[estado_ticket(test_file="src/ccaa/tests/test_lis_module.catala_en.md")]
            )
        )
        self.assertTrue(
            any("fuera de src/lis/tests/" in error for error in errors), errors
        )

    def test_un_ticket_con_cuatro_articulos_se_rechaza(self) -> None:
        errors = self.build(
            estado_fragment(tickets=[estado_ticket(articles=["LIS 12", "LIS 13", "LIS 14", "LIS 15"])])
        )
        self.assertTrue(any("sobran elementos (4 > 3)" in error for error in errors), errors)

    def test_las_clases_de_entrada_son_un_minimo_exigible(self) -> None:
        errors = self.build(estado_fragment(tickets=[estado_ticket(edge_classes_strict=False)]))
        self.assertTrue(any("valor fijo True" in error for error in errors), errors)

    def test_sin_el_esquema_generico_el_fragmento_no_pasa(self) -> None:
        errors = self.build(estado_fragment(), schema=False)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn(ESTADO_SCHEMA, errors[0])


# El bloque 0 no crea módulos: enmienda el de W1-08 y repite sus ficheros (lo dice su `note`).
BLOQUE0_MODULE = "Capital_gains_rules"
BLOQUE0_TARGET = "src/lirpf/2026/capital_gains_rules.catala_en.md"
BLOQUE0_TESTS = "src/lirpf/tests/test_capital_gains_rules_b0.catala_en.md"


def amended_ticket(ticket_id: str = "W1-08", **overrides: object) -> dict:
    """El ticket de la Oleada 1 cuyo módulo enmienda el bloque 0."""
    ticket: dict = {
        "id": ticket_id,
        "module_name": BLOQUE0_MODULE,
        "target_file": BLOQUE0_TARGET,
        "test_file": "src/lirpf/tests/test_capital_gains_rules.catala_en.md",
        "oracle_test_file": "src/lirpf/tests/test_capital_gains_rules_oracle.catala_en.md",
    }
    ticket.update(overrides)
    return ticket


def bloque0_ticket(ticket_id: str, **overrides: object) -> dict:
    """Ticket del bloque 0: sin módulo propio, enmienda el de W1-08 con sus mismos tests."""
    ticket: dict = {
        "id": ticket_id,
        "module_name": BLOQUE0_MODULE,
        "target_file": BLOQUE0_TARGET,
        "test_file": BLOQUE0_TESTS,
        "oracle_test_file": "src/lirpf/tests/test_capital_gains_rules_b0_oracle.catala_en.md",
    }
    ticket.update(overrides)
    return ticket


class TicketCollisionsTest(unittest.TestCase):
    """Las colisiones se miran entre **todos** los ficheros que declaran tickets.

    Fusiones de oleada, fragmentos del Planner de todas las oleadas y bloque 0: un módulo, un
    test o un `target_file` no puede ser de dos tickets. La única repetición amparada es la de
    `docs/bloque0_backlog.json`, que enmienda el módulo de W1-08 en vez de crear uno nuevo.
    """

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def build(self, *, wave1: list[dict] | None = None, bloque0: list[dict] | None = None,
              fragments: dict[str, dict] | None = None) -> tuple[list[str], list[str]]:
        write_json(self.root, "docs/WAVE1_BACKLOG.json", {"tickets": wave1 or []})
        if bloque0 is not None:
            write_json(self.root, "docs/bloque0_backlog.json", {"wave": "1", "tickets": bloque0})
        for rel, payload in (fragments or {}).items():
            write_json(self.root, rel, payload)
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_backlogs(self.root, errors, warnings)
        return errors, warnings

    def test_sin_ningun_fichero_de_tickets_se_falla(self) -> None:
        errors: list[str] = []
        check_repo.check_backlogs(self.root, errors, [])
        self.assertEqual(len(errors), 1)
        self.assertIn("WAVE*_BACKLOG.json", errors[0])

    def test_el_mismo_ticket_en_su_fusion_y_su_fragmento_no_colisiona(self) -> None:
        ticket = wave2_ticket()
        errors, _warnings = self.build(
            wave1=[amended_ticket()],
            fragments={
                "docs/WAVE2_BACKLOG.json": {"tickets": [ticket]},
                "docs/wave2_backlog/madrid.json": {"ccaa": "madrid", "tickets": [ticket]},
            },
        )
        self.assertEqual(errors, [])

    def test_dos_tickets_no_pueden_compartir_fichero_de_tests(self) -> None:
        errors, _warnings = self.build(
            wave1=[
                amended_ticket(),
                amended_ticket(
                    "W1-09",
                    module_name="Otro_modulo",
                    target_file="src/lirpf/2026/otro.catala_en.md",
                    oracle_test_file="src/lirpf/tests/test_otro_oracle.catala_en.md",
                ),
            ]
        )
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("Colisión de fichero", errors[0])
        self.assertIn("ya es de W1-08", errors[0])

    def test_dos_tickets_de_oleadas_distintas_no_pueden_compartir_modulo(self) -> None:
        errors, _warnings = self.build(
            wave1=[amended_ticket()],
            fragments={
                "docs/wave4_backlog/sociedades.json": {
                    "wave": "4",
                    "identifier": "sociedades",
                    "tickets": [
                        estado_ticket(
                            id="W4-IS-99",
                            module_name=BLOQUE0_MODULE,
                            test_file="src/lis/tests/test_otro.catala_en.md",
                            oracle_test_file="src/lis/tests/test_otro_oracle.catala_en.md",
                        )
                    ],
                }
            },
        )
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("Colisión de módulo", errors[0])
        self.assertIn("W4-IS-99", errors[0])

    def test_la_enmienda_del_bloque_0_se_ampara_con_un_aviso(self) -> None:
        errors, warnings = self.build(
            wave1=[amended_ticket()],
            bloque0=[bloque0_ticket("B0-A"), bloque0_ticket("B0-B")],
        )
        self.assertEqual(errors, [])
        excused = [warning for warning in warnings if "bloque 0" in warning]
        self.assertEqual(len(excused), 1, warnings)
        self.assertIn("W1-08", excused[0])
        self.assertIn("Capital_gains_rules", excused[0])

    def test_el_bloque_0_no_ampara_repetir_un_modulo_ajeno(self) -> None:
        """El bloque 0 solo repite el módulo del ticket que enmienda, no el de cualquier otro."""
        errors, _warnings = self.build(
            wave1=[
                amended_ticket(),
                amended_ticket(
                    "W1-09",
                    module_name="Otro_modulo",
                    target_file="src/lirpf/2026/otro.catala_en.md",
                    test_file="src/lirpf/tests/test_otro.catala_en.md",
                    oracle_test_file="src/lirpf/tests/test_otro_oracle.catala_en.md",
                ),
            ],
            bloque0=[
                bloque0_ticket("B0-A", module_name="Otro_modulo", target_file="src/lirpf/2026/otro_b0.catala_en.md")
            ],
        )
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("Colisión de módulo", errors[0])
        self.assertIn("ya es de W1-09", errors[0])

    def test_el_bloque_0_no_ampara_repetir_el_modulo_en_otro_fichero(self) -> None:
        """La enmienda es sobre el `target_file` del ticket enmendado, no sobre el nombre."""
        errors, _warnings = self.build(
            wave1=[amended_ticket()],
            bloque0=[bloque0_ticket("B0-A", target_file="src/lirpf/2026/capital_gains_rules_v2.catala_en.md")],
        )
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("Colisión de módulo", errors[0])


if __name__ == "__main__":
    unittest.main()
