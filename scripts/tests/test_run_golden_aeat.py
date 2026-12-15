"""Tests de `scripts/run_golden_aeat.py` (runner de los golden AEAT).

Cubren lo que el runner promete: esquema cerrado, gramática de claves, dinero exacto, separación de
`source_exercise` y `tax_year`, informe reproducible y fallo explícito ante casos no ejecutados. Los
tests que necesitan `_target/python` (la ejecución real de los *scope*) se saltan si no hay
`clerk build`, salvo que se pida explícitamente con `QUOD_GOLDEN_REQUIRE_TARGET=1`.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import run_golden_aeat as runner  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
GOLDEN_DIR = REPO_ROOT / "tests" / "golden_aeat"

EXECUTED_CASES = 7  # casos que ejecutan al menos una aserción (el resto es documental)

_SOURCE = (
    "AEAT, Manual práctico de Renta 2025. Parte 1, capítulo 14 «Adecuación del impuesto a las "
    "circunstancias personales y familiares del contribuyente». Ejercicio de la fuente: 2025."
)
_SOURCE_URL = (
    "https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/"
    "irpf-2025/c14-adecuacion-impuesto-circunstancias-personales.html"
)

_INDEX: runner.Index | None = None


def index() -> runner.Index:
    """Índice de `src/`, calculado una sola vez por proceso (tarda ~2 s)."""
    global _INDEX
    if _INDEX is None:
        _INDEX = runner.load_index()
    return _INDEX


def target_available() -> bool:
    return runner.Catala(index()).available()


def require_target(reason: str) -> None:
    if target_available():
        return
    if os.environ.get("QUOD_GOLDEN_REQUIRE_TARGET"):
        raise AssertionError(reason)
    raise unittest.SkipTest(reason)


def case_payload(**overrides) -> dict:
    """Caso mínimo válido: una casilla del mínimo del contribuyente, ya ejecutable.

    Ancla sus cifras en la norma fijada (`source_norm`), no solo en la URL del Manual: desde
    `WORK-D` un caso sin `source_pin` ni `source_norm` no tiene huella fijada y el runner lo
    rechaza.
    """
    payload = {
        "id": "synthetic_case",
        "tax_year": 2026,
        "source_exercise": 2025,
        "source": _SOURCE,
        "source_url": _SOURCE_URL,
        "source_norm": "LIRPF_35_2006",
        "source_parameters_checked_against_2026_text": {
            "art_57_1": "5.550 euros: art. 57.1 del texto fijado en sources/ para 2026."
        },
        "inputs": {
            "Minimo_personal.TaxpayerPersonalAllowance.taxpayer_birth_date": "1950-06-15",
            "Minimo_personal.TaxpayerPersonalAllowance.accrual_date": "2026-12-31",
        },
        "expected_boxes": {
            "Minimo_personal.TaxpayerPersonalAllowance.taxpayer_personal_allowance": 8100.0
        },
    }
    payload.update(overrides)
    return payload


def write_case(directory: Path, name: str, payload: dict) -> Path:
    path = directory / f"{name}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


def run_cli(argv: list[str]) -> tuple[int, str, str]:
    stdout, stderr = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        code = runner.main(argv)
    return code, stdout.getvalue(), stderr.getvalue()


class ParseTypeTest(unittest.TestCase):
    def test_primitivos(self) -> None:
        self.assertEqual(runner.parse_type("money").kind, "money")
        self.assertEqual(runner.parse_type("boolean").kind, "boolean")
        self.assertEqual(runner.parse_type("  integer ").kind, "integer")

    def test_opcional_y_lista(self) -> None:
        optional = runner.parse_type("optional of integer")
        self.assertEqual(optional.kind, "optional")
        self.assertEqual(optional.arg.kind, "integer")
        lista = runner.parse_type("list of Minimo_personal.Ascendant")
        self.assertEqual(lista.kind, "list")
        self.assertEqual(lista.arg.kind, "named")
        self.assertEqual(lista.arg.module, "Minimo_personal")
        self.assertEqual(lista.arg.name, "Ascendant")

    def test_nombrado_con_y_sin_modulo(self) -> None:
        fiscal = runner.parse_type("Fiscal_types.DisabilityLevel")
        self.assertEqual((fiscal.module, fiscal.name), ("Fiscal_types", "DisabilityLevel"))
        local = runner.parse_type("RealEstateIncomeAsset")
        self.assertIsNone(local.module)
        self.assertEqual(local.name, "RealEstateIncomeAsset")

    def test_tipo_mal_formado(self) -> None:
        with self.assertRaises(runner.GoldenError):
            runner.parse_type("")


class IndexTest(unittest.TestCase):
    def test_scope_de_produccion(self) -> None:
        scope = index().scopes["Modelo100StateReturn"]
        self.assertEqual(scope.module, "Filing_obligation_and_modelo100")
        self.assertFalse(scope.is_test)
        self.assertEqual(len(scope.inputs), 46)
        self.assertIn("total_gross_tax", scope.outputs)

    def test_scope_autonomico(self) -> None:
        self.assertEqual(index().scopes["GaliciaTaxpayerAllowance"].module, "Galicia_minimum")

    def test_scope_de_test_marcado(self) -> None:
        scope = index().scopes["Test_Golden_Galicia_Modelo100_Cuota_Liquida_Autonomica"]
        self.assertTrue(scope.is_test)

    def test_enumeracion(self) -> None:
        enum = index().enums[("Fiscal_types", "DisabilityLevel")]
        self.assertEqual(sorted(enum.tags), ["AtLeast65", "Between33And65", "None"])
        self.assertTrue(all(payload is None for payload in enum.tags.values()))

    def test_estructura(self) -> None:
        struct = index().structs[("Fiscal_math", "ScaleBracket")]
        self.assertEqual(sorted(struct.fields), ["applicable_rate", "bracket_floor", "bracket_width"])


class ResolveKeyTest(unittest.TestCase):
    def resolve(self, key: str, *, outputs: bool = True) -> runner.Ref:
        return runner.resolve_key(key, index(), outputs=outputs)

    def test_con_modulo(self) -> None:
        ref = self.resolve("Employment_gross.GrossEmploymentIncome.gross_employment_income")
        self.assertEqual(
            (ref.module, ref.scope, ref.alias, ref.variant, ref.field),
            ("Employment_gross", "GrossEmploymentIncome", None, None, "gross_employment_income"),
        )

    def test_sin_modulo(self) -> None:
        ref = self.resolve("GrossEmploymentIncome.gross_employment_income")
        self.assertEqual(ref.module, "Employment_gross")

    def test_entrada_con_modulo(self) -> None:
        ref = self.resolve("Minimo_personal.TaxpayerPersonalAllowance.accrual_date", outputs=False)
        self.assertEqual((ref.scope, ref.field), ("TaxpayerPersonalAllowance", "accrual_date"))

    def test_alias_de_instancia(self) -> None:
        ref = self.resolve("PensionPlanReductionLimit_hermano.protected_patrimony_reduction")
        self.assertEqual(ref.scope, "PensionPlanReductionLimit")
        self.assertEqual(ref.alias, "hermano")
        self.assertEqual(ref.instance, "Tax_base_reductions.PensionPlanReductionLimit_hermano")

    def test_variante(self) -> None:
        ref = self.resolve("InternationalDoubleTaxation.general.effective_average_tax_rate")
        self.assertEqual(ref.scope, "InternationalDoubleTaxation")
        self.assertEqual(ref.variant, "general")
        self.assertEqual(
            ref.instance, "Differential_deductions.InternationalDoubleTaxation.general"
        )

    def test_modulo_y_campo_unico(self) -> None:
        ref = self.resolve("State_gross_tax.state_gross_tax")
        self.assertEqual(ref.scope, "StateGrossTax")

    def test_modulo_y_campo_ambiguo(self) -> None:
        with self.assertRaises(runner.GoldenError) as caught:
            self.resolve("State_gross_tax.general_base_gross_tax")
        self.assertIn("ambiguo", str(caught.exception))

    def test_casilla_sin_scope(self) -> None:
        with self.assertRaises(runner.GoldenError) as caught:
            self.resolve("taxpayer_personal_allowance")
        self.assertIn("Scope.campo", str(caught.exception))

    def test_modulo_que_no_es_del_scope(self) -> None:
        with self.assertRaises(runner.GoldenError) as caught:
            self.resolve("Employment_net.GrossEmploymentIncome.gross_employment_income")
        self.assertIn("pertenece al módulo", str(caught.exception))

    def test_campo_que_no_es_salida(self) -> None:
        with self.assertRaises(runner.GoldenError) as caught:
            self.resolve("GrossEmploymentIncome.monetary_compensations")
        self.assertIn("no es una salida", str(caught.exception))

    def test_modulo_desconocido(self) -> None:
        with self.assertRaises(runner.GoldenError):
            self.resolve("Nope.Nope.gross_employment_income")


class GoldenCasesTest(unittest.TestCase):
    def test_los_ocho_casos_cargan(self) -> None:
        files = runner.golden_files()
        self.assertEqual(len(files), 8)
        cases = [runner.load_case(path, index()) for path in files]
        self.assertEqual(len({case.id for case in cases}), 8)
        for case in cases:
            self.assertEqual(case.tax_year, 2026)
            self.assertLessEqual(case.source_exercise, case.tax_year)
            self.assertTrue(case.boxes)
            self.assertTrue(case.inputs)

    def test_sha256_y_orden_estable(self) -> None:
        path = GOLDEN_DIR / "art57_minimo_personal.json"
        first = runner.load_case(path, index())
        second = runner.load_case(path, index())
        self.assertEqual(first.sha256, second.sha256)
        self.assertEqual(first.sha256, runner.hashlib.sha256(path.read_bytes()).hexdigest())

    def test_esquema_y_runner_coinciden(self) -> None:
        schema = json.loads((GOLDEN_DIR / "schema.json").read_text(encoding="utf-8"))
        self.assertFalse(schema["additionalProperties"])
        self.assertEqual(tuple(schema["required"]), runner.REQUIRED_KEYS)
        self.assertEqual(set(schema["properties"]), set(runner.ALLOWED_KEYS))
        self.assertEqual(tuple(schema["$defs"]["wrapped"]["properties"].keys()), runner.BOX_META_KEYS)
        self.assertEqual(
            schema["properties"]["execution"]["properties"]["status"]["enum"],
            list(runner.EXECUTION_STATUSES),
        )

    def test_art57_cita_su_norma(self) -> None:
        case = runner.load_case(GOLDEN_DIR / "art57_minimo_personal.json", index())
        self.assertEqual(case.tax_year, case.source_exercise)
        self.assertEqual(case.source_exercise, 2026)


class CaseValidationTest(unittest.TestCase):
    def load(self, payload: dict) -> runner.Case:
        with tempfile.TemporaryDirectory() as raw:
            path = write_case(Path(raw), "caso", payload)
            return runner.load_case(path, index())

    def test_caso_minimo_valido(self) -> None:
        case = self.load(case_payload())
        self.assertEqual(case.id, "synthetic_case")
        self.assertEqual(len(case.boxes), 1)

    def test_clave_desconocida(self) -> None:
        with self.assertRaises(runner.GoldenError) as caught:
            self.load(case_payload(expectativas={}))
        self.assertIn("no admitidas", str(caught.exception))

    def test_falta_clave_obligatoria(self) -> None:
        payload = case_payload()
        del payload["source_exercise"]
        with self.assertRaises(runner.GoldenError) as caught:
            self.load(payload)
        self.assertIn("source_exercise", str(caught.exception))

    def test_tax_year_no_entero(self) -> None:
        with self.assertRaises(runner.GoldenError):
            self.load(case_payload(tax_year="2026"))

    def test_fuente_posterior_al_ejercicio(self) -> None:
        with self.assertRaises(runner.GoldenError) as caught:
            self.load(case_payload(source_exercise=2027))
        self.assertIn("posterior", str(caught.exception))

    def test_desfase_sin_parametros_comprobados(self) -> None:
        payload = case_payload()
        del payload["source_parameters_checked_against_2026_text"]
        with self.assertRaises(runner.GoldenError) as caught:
            self.load(payload)
        self.assertIn("source_parameters_checked_against_2026_text", str(caught.exception))

    def test_sin_procedencia_verificable(self) -> None:
        payload = case_payload()
        for key in ("source_url", "source_pdf", "source_norm", "source_pin"):
            payload.pop(key, None)
        with self.assertRaises(runner.GoldenError) as caught:
            self.load(payload)
        self.assertIn("procedencia", str(caught.exception))

    def test_sin_huella_fijada(self) -> None:
        """Una URL no es una huella: sin `source_pin` ni `source_norm` el caso no se ejecuta."""
        payload = case_payload()
        payload.pop("source_norm")
        with self.assertRaises(runner.GoldenError) as caught:
            self.load(payload)
        self.assertIn("huella", str(caught.exception))

    def test_norma_del_manifest(self) -> None:
        payload = case_payload(source_exercise=2026, source_norm="LIRPF_35_2006")
        del payload["source_parameters_checked_against_2026_text"]
        self.assertEqual(self.load(payload).source_exercise, 2026)

    def test_norma_inexistente(self) -> None:
        with self.assertRaises(runner.GoldenError) as caught:
            self.load(case_payload(source_norm="LIRPF_1999"))
        self.assertIn("MANIFEST", str(caught.exception))

    def test_importe_con_fraccion_de_centimo(self) -> None:
        payload = case_payload()
        payload["inputs"]["Minimo_personal.TaxpayerPersonalAllowance.accrual_date"] = "2026-12-31"
        payload["expected_boxes"][
            "Minimo_personal.TaxpayerPersonalAllowance.taxpayer_personal_allowance"
        ] = 8100.005
        with self.assertRaises(runner.GoldenError) as caught:
            self.load(payload)
        self.assertIn("céntimos", str(caught.exception))

    def test_casilla_con_metadato_desconocido(self) -> None:
        payload = case_payload()
        payload["expected_boxes"][
            "Minimo_personal.TaxpayerPersonalAllowance.taxpayer_personal_allowance"
        ] = {"value": 8100.0, "aeat_page": "pág. 1068"}
        with self.assertRaises(runner.GoldenError) as caught:
            self.load(payload)
        self.assertIn("aeat_page", str(caught.exception))

    def test_booleano_donde_hay_importe(self) -> None:
        payload = case_payload()
        payload["expected_boxes"][
            "Minimo_personal.TaxpayerPersonalAllowance.taxpayer_personal_allowance"
        ] = True
        with self.assertRaises(runner.GoldenError):
            self.load(payload)

    def test_execution_incompleta(self) -> None:
        with self.assertRaises(runner.GoldenError):
            self.load(case_payload(execution={"status": "documented"}))
        with self.assertRaises(runner.GoldenError):
            self.load(case_payload(execution={"status": "skipped", "reason": "porque sí"}))


class ValueTest(unittest.TestCase):
    def test_fracion_decimal_exacta(self) -> None:
        self.assertEqual(runner._fraction_str(Fraction(1, 2)), "0.5")
        self.assertEqual(runner._fraction_str(Fraction(171, 1000)), "0.171")
        self.assertEqual(runner._fraction_str(Fraction(1, 3)), "1/3")
        self.assertEqual(runner._fraction_str(Fraction(-1, 2)), "-0.5")

    def test_importe_con_dos_decimales(self) -> None:
        self.assertEqual(runner.display_money(Fraction(20300)), "20300.00")
        self.assertEqual(runner.display_money(Fraction(8892, 10)), "889.20")
        self.assertEqual(runner.display_money(Fraction(-1, 100)), "-0.01")

    def test_dinero_exacto(self) -> None:
        money = runner.Type("money")
        runner._check_value_type(Decimal("20300.00"), money, "k", Path("caso.json"))
        runner._check_value_type(Decimal("0.01"), money, "k", Path("caso.json"))
        with self.assertRaises(runner.GoldenError):
            runner._check_value_type(Decimal("0.001"), money, "k", Path("caso.json"))

    def test_decimal_admite_fraccion(self) -> None:
        runner._check_value_type(Decimal("0.171"), runner.Type("decimal"), "k", Path("caso.json"))

    def test_entero_y_booleano_no_se_confunden(self) -> None:
        with self.assertRaises(runner.GoldenError):
            runner._check_value_type(True, runner.Type("integer"), "k", Path("caso.json"))
        with self.assertRaises(runner.GoldenError):
            runner._check_value_type(1, runner.Type("boolean"), "k", Path("caso.json"))

    def test_opcional_ausente(self) -> None:
        optional = runner.Type("optional", runner.Type("integer"))
        for form in ("Absent", {"optional": "Absent"}, {"value": None, "optional": "Absent"}):
            runner._check_value_type(form, optional, "k", Path("caso.json"))
        with self.assertRaises(runner.GoldenError):
            runner._check_value_type(
                {"optional": "Absent", "value": 5}, optional, "k", Path("caso.json")
            )

    def test_opcional_con_valor(self) -> None:
        optional = runner.Type("optional", runner.Type("integer"))
        runner._check_value_type({"optional": "Some", "value": 3}, optional, "k", Path("caso.json"))
        with self.assertRaises(runner.GoldenError):
            runner._check_value_type({"optional": "Some"}, optional, "k", Path("caso.json"))

    def test_envoltorio_documentado(self) -> None:
        money = runner.Type("money")
        runner._check_value_type(
            {"value": Decimal("20300.00"), "note": "10.100 + 10.200"}, money, "k", Path("caso.json")
        )
        with self.assertRaises(runner.GoldenError):
            runner._check_value_type(
                {"value": Decimal("1.00"), "optional": "Absent"}, money, "k", Path("caso.json")
            )


class DuplicateKeyTest(unittest.TestCase):
    def test_una_clave_repetida_es_error_de_esquema(self) -> None:
        """`json.loads` se queda con la última: una casilla duplicada pasaría el esquema."""
        payload = case_payload()
        box_key = next(iter(payload["expected_boxes"]))
        rendered = json.dumps(payload)
        twice = rendered.replace(f'"{box_key}": ', f'"{box_key}": "1.00", "{box_key}": ', 1)
        self.assertNotEqual(twice, rendered, "la casilla de prueba tiene que repetirse de verdad")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "dup.json")
            path.write_text(twice, encoding="utf-8")
            with self.assertRaises(runner.GoldenError) as caught:
                runner.load_case(path, index())
        self.assertIn("repetida", str(caught.exception))


class StaleTargetTest(unittest.TestCase):
    def test_un_backend_obsoleto_se_publica_y_no_se_lee_como_pass(self) -> None:
        result = ReportTest().make_result(status="pass", executed=1, skipped=0)
        report = runner.build_report(
            [result], target_available=True, require_all=False, stale_target=["Minimo_personal"]
        )
        self.assertEqual(report["target"]["stale"], ["Minimo_personal"])
        self.assertEqual(report["status"], "partial")
        self.assertIn("backend Python más viejo", runner.render_summary(report))

    def test_require_all_falla_con_backend_obsoleto(self) -> None:
        result = ReportTest().make_result(status="pass", executed=1, skipped=0)
        report = runner.build_report(
            [result], target_available=True, require_all=True, stale_target=["Minimo_personal"]
        )
        self.assertEqual(report["exit_code"], runner.EXIT_FAIL)

    def test_sin_artefactos_no_hay_obsoletos(self) -> None:
        result = ReportTest().make_result(status="pass", executed=1, skipped=0)
        report = runner.build_report([result], target_available=True, require_all=False)
        self.assertEqual(report["target"]["stale"], [])
        self.assertEqual(report["status"], "pass")


class ReportTest(unittest.TestCase):
    def make_result(self, *, status: str, executed: int, skipped: int) -> runner.CaseResult:
        case = runner.load_case(GOLDEN_DIR / "art57_minimo_personal.json", index())
        assertions = [
            runner.Assertion(box=f"box_{n}", expected="1.00", actual="1.00", status="pass")
            for n in range(executed)
        ]
        skips = [
            runner.SkippedBox(box=f"box_{n}", instance="M.S", reason="faltan entradas")
            for n in range(skipped)
        ]
        return runner.CaseResult(
            case=case, status=status, assertions=assertions, skipped=skips, unused_inputs=[]
        )

    def test_orden_y_totales(self) -> None:
        results = [
            self.make_result(status="pass", executed=2, skipped=0),
            self.make_result(status="partial", executed=1, skipped=1),
        ]
        report = runner.build_report(results, target_available=True, require_all=False)
        # Una casilla sin ejecutar impide leer la tanda como `pass`: es `partial`.
        self.assertEqual(report["status"], "partial")
        self.assertEqual(report["exit_code"], runner.EXIT_OK)
        self.assertEqual(report["totals"]["passed"], 3)
        self.assertEqual(report["totals"]["not_executed_boxes"], 1)
        self.assertEqual(report["totals"]["documented_boxes"], 0)
        self.assertEqual(len(report["cases"]), 2)

    def test_sin_omisiones_el_estado_es_pass(self) -> None:
        result = self.make_result(status="pass", executed=2, skipped=0)
        report = runner.build_report([result], target_available=True, require_all=False)
        self.assertEqual(report["status"], "pass")
        self.assertEqual(report["totals"]["not_executed_boxes"], 0)
        self.assertEqual(report["totals"]["documented_boxes"], 0)
        self.assertEqual(report["totals"]["cases_not_executed_ids"], [])

    def test_casillas_documentales_impiden_pass(self) -> None:
        """`derived_boxes`/`unasserted_boxes` son documentación, no aserciones ejecutadas."""
        result = self.make_result(status="pass", executed=2, skipped=0)
        object.__setattr__(result.case, "documented_keys", ("M.S.box_documentada",))
        report = runner.build_report([result], target_available=True, require_all=False)
        self.assertEqual(report["status"], "partial")
        self.assertEqual(report["exit_code"], runner.EXIT_OK)
        self.assertEqual(report["totals"]["documented_boxes"], 1)

    def test_fallo_de_aserción(self) -> None:
        result = self.make_result(status="fail", executed=0, skipped=0)
        result.assertions.append(
            runner.Assertion(box="b", expected="1.00", actual="0.99", status="fail")
        )
        report = runner.build_report([result], target_available=True, require_all=False)
        self.assertEqual(report["exit_code"], runner.EXIT_FAIL)
        self.assertEqual(report["totals"]["failed"], 1)

    def test_require_all(self) -> None:
        result = self.make_result(status="partial", executed=1, skipped=1)
        self.assertEqual(
            runner.build_report([result], target_available=True, require_all=False)["exit_code"],
            runner.EXIT_OK,
        )
        self.assertEqual(
            runner.build_report([result], target_available=True, require_all=True)["exit_code"],
            runner.EXIT_FAIL,
        )

    def test_require_all_no_acepta_documentacion_como_asercion(self) -> None:
        result = self.make_result(status="pass", executed=2, skipped=0)
        object.__setattr__(result.case, "documented_keys", ("M.S.box_documentada",))
        self.assertEqual(
            runner.build_report([result], target_available=True, require_all=False)["status"],
            "partial",
        )
        self.assertEqual(
            runner.build_report([result], target_available=True, require_all=True)["exit_code"],
            runner.EXIT_FAIL,
        )

    def test_sin_aserciones(self) -> None:
        result = self.make_result(status="not_executed", executed=0, skipped=1)
        self.assertEqual(
            runner.build_report([result], target_available=True, require_all=False)["exit_code"],
            runner.EXIT_FAIL,
        )

    def test_informe_sin_coma_flotante(self) -> None:
        result = self.make_result(status="pass", executed=1, skipped=0)
        report = runner.build_report([result], target_available=True, require_all=False)
        for case in report["cases"]:
            for assertion in case["assertions"]:
                self.assertIsInstance(assertion["expected"], str)
                self.assertIsInstance(assertion["actual"], str)
        rendered = json.dumps(report, sort_keys=True)
        self.assertNotIn("e-", rendered)


class CliTest(unittest.TestCase):
    def test_lista_los_casos(self) -> None:
        code, out, _ = run_cli(["--list"])
        self.assertEqual(code, runner.EXIT_OK)
        self.assertIn("aeat_2026_c03_caso_practico_rendimientos_trabajo", out)
        self.assertEqual(len(out.strip().splitlines()), 8)

    def test_validacion_sin_ejecutar(self) -> None:
        code, out, _ = run_cli(["--validate-only"])
        self.assertEqual(code, runner.EXIT_FAIL)
        self.assertIn("0 ejecutados", out)

    def test_caso_desconocido(self) -> None:
        code, _, err = run_cli(["--case", "no_existe"])
        self.assertEqual(code, runner.EXIT_SCHEMA)
        self.assertIn("no hay ningún caso", err)

    def test_filtro_por_id(self) -> None:
        # Ejecutar el caso necesita el backend: sin `clerk build` el runner sale con código 2 y el
        # test se saltaría, como el resto de los que necesitan `_target/python`.
        require_target("hace falta `clerk build` para ejecutar el caso filtrado")
        with tempfile.TemporaryDirectory() as raw:
            code, out, _ = run_cli(
                ["--case", "aeat_2026_art57_contribuyente_76", "--report", f"{raw}/r.json"]
            )
            self.assertEqual(code, runner.EXIT_OK)
            self.assertIn("1 casos", out)
            report = json.loads(Path(raw, "r.json").read_text(encoding="utf-8"))
            self.assertEqual([case["id"] for case in report["cases"]],
                             ["aeat_2026_art57_contribuyente_76"])

    def test_esquema_invalido_sale_con_dos(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            write_case(directory, "malo", case_payload(otra_cosa=1))
            code, _, err = run_cli(["--golden-dir", raw, "--validate-only"])
            self.assertEqual(code, runner.EXIT_SCHEMA)
            self.assertIn("otra_cosa", err)

    def test_caso_no_ejecutado_sin_declarar(self) -> None:
        payload = case_payload(
            inputs={
                "Modelo100StateReturn.net_employment_income": 20000.0,
                "Modelo100StateReturn.filing_mode": "Individual",
            },
            expected_boxes={"Modelo100StateReturn.total_gross_tax": 4000.0},
        )
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            write_case(directory, "incompleto", payload)
            require_target("hace falta `clerk build` para distinguir ejecutado de no ejecutado")
            code, out, _ = run_cli(["--golden-dir", raw])
            self.assertEqual(code, runner.EXIT_FAIL)
            self.assertIn("0 aserciones", out)

    def test_caso_documentado_pasa(self) -> None:
        payload = case_payload(
            inputs={
                "Modelo100StateReturn.net_employment_income": 20000.0,
                "Modelo100StateReturn.filing_mode": "Individual",
            },
            expected_boxes={"Modelo100StateReturn.total_gross_tax": 4000.0},
            execution={"status": "documented", "reason": "faltan 44 entradas del Modelo 100"},
        )
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            write_case(directory, "incompleto", payload)
            require_target("hace falta `clerk build` para distinguir ejecutado de no ejecutado")
            code, out, _ = run_cli(["--golden-dir", raw])
            self.assertEqual(code, runner.EXIT_OK)
            self.assertIn("faltan 44 entradas del Modelo 100", out)


class ExecutionTest(unittest.TestCase):
    """Ejecución real: los *scope* de `clerk build` contra las cifras de la AEAT."""

    def test_todos_los_casos_ejecutan_y_casan(self) -> None:
        require_target(
            "hace falta `clerk build` (`LD_LIBRARY_PATH= nix develop --command clerk build`)"
        )
        catala = runner.Catala(index())
        results = [runner.run_case(case, index(), catala)
                   for case in (runner.load_case(path, index()) for path in runner.golden_files())]
        executed = sum(len(result.assertions) for result in results)
        failures = [
            (result.case.id, assertion)
            for result in results
            for assertion in result.assertions
            if assertion.status != "pass"
        ]
        self.assertEqual(failures, [])
        self.assertEqual(executed, 32)
        self.assertEqual(sum(1 for result in results if result.assertions), EXECUTED_CASES)

    def test_documentado_que_ejecuta_es_error(self) -> None:
        require_target("hace falta `clerk build` para ejecutar el caso")
        payload = case_payload(
            execution={"status": "documented", "reason": "no debería ejecutarse"}
        )
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            write_case(directory, "mentira", payload)
            code, _, err = run_cli(["--golden-dir", raw])
            self.assertEqual(code, runner.EXIT_SCHEMA)
            self.assertIn("documental", err)

    def test_fallo_al_centimo(self) -> None:
        require_target("hace falta `clerk build` para ejecutar el caso")
        payload = case_payload()
        payload["expected_boxes"][
            "Minimo_personal.TaxpayerPersonalAllowance.taxpayer_personal_allowance"
        ] = 8100.01
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            write_case(directory, "desviado", payload)
            code, out, _ = run_cli(["--golden-dir", raw])
            self.assertEqual(code, runner.EXIT_FAIL)
            self.assertIn("0.01", out)


if __name__ == "__main__":
    unittest.main()
