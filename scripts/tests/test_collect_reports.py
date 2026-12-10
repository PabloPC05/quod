"""Tests de `scripts/collect_reports.py` (esquema y agregación de los cierres de ticket)."""

from __future__ import annotations

import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import collect_reports  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
REAL_SCHEMA = REPO_ROOT / "docs" / "ticket_reports" / "schema.json"


def valid_report(**overrides: object) -> dict:
    """Informe de cierre que cumple el esquema, con los campos que cada test quiera cambiar."""
    report: dict = {
        "ticket_id": "W1-04",
        "role": "coder",
        "module": "Real_estate_income",
        "thresholds_verified": ["$0", "$1,800"],
        "edge_classes_verified": ["negative_money", "zero_divisor"],
        "decisions": [
            {"article": "24", "summary": "La reducción del art. 23.2 va antes que la del art. 24.", "adr": "003"}
        ],
        "open_doubts": [
            {
                "article": "23.2.a)",
                "summary": "El reparto del exceso del art. 46.a) no está en el texto.",
                "severity": "media",
                "needs_adr": False,
            }
        ],
        "checks_run": [
            {"command": "clerk test --backend all", "status": "ok", "duration_seconds": 31.0},
            {"command": "python3 scripts/check_repo.py", "status": "ok", "duration_seconds": None},
        ],
    }
    report.update(overrides)
    return report


def build_repo(root: Path, *, reports: dict[str, object] | None = None, schema: dict | None = None) -> None:
    directory = root / "docs" / "ticket_reports"
    directory.mkdir(parents=True, exist_ok=True)
    if schema is None:
        shutil.copyfile(REAL_SCHEMA, directory / "schema.json")
    else:
        (directory / "schema.json").write_text(json.dumps(schema), encoding="utf-8")
    for name, payload in (reports or {}).items():
        text = payload if isinstance(payload, str) else json.dumps(payload)
        (directory / name).write_text(text, encoding="utf-8")


class CollectorTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def collect(self, *, strict: bool = False):
        return collect_reports.collect(self.root, strict=strict)

    def test_informe_valido_agrega_decisiones_y_dudas(self) -> None:
        build_repo(self.root, reports={"W1-04__coder.json": valid_report()})
        errors, warnings, collection = self.collect()
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        self.assertEqual(len(collection.reports), 1)
        summary = collection.reports[0]
        self.assertEqual((summary.ticket_id, summary.role, summary.module), ("W1-04", "coder", "Real_estate_income"))
        self.assertEqual((summary.decisions, summary.open_doubts), (1, 1))
        self.assertEqual((summary.checks_ok, summary.checks_failed), (2, 0))
        self.assertEqual(collection.decisions[0].adr, "003")
        self.assertEqual(collection.doubts[0].severity, "media")

    def test_el_esquema_no_cuenta_como_informe(self) -> None:
        build_repo(self.root, reports={})
        errors, _, collection = self.collect(strict=True)
        self.assertEqual(errors, [])
        self.assertEqual(collection.reports, [])

    def test_falta_un_campo_obligatorio(self) -> None:
        report = valid_report()
        del report["checks_run"]
        build_repo(self.root, reports={"W1-04__coder.json": report})
        errors, _, _ = self.collect()
        self.assertEqual(len(errors), 1)
        self.assertIn("falta el campo obligatorio 'checks_run'", errors[0])

    def test_rol_fuera_del_enum(self) -> None:
        build_repo(self.root, reports={"W1-04__reviewer.json": valid_report(role="reviewer")})
        errors, _, _ = self.collect()
        self.assertTrue(any("role" in error and "no está entre los valores permitidos" in error for error in errors))

    def test_campo_adicional_no_admitido(self) -> None:
        report = valid_report()
        report["extra"] = "no"
        build_repo(self.root, reports={"W1-04__coder.json": report})
        errors, _, _ = self.collect()
        self.assertTrue(any("campo no admitido por el esquema: 'extra'" in error for error in errors))

    def test_nombre_de_fichero_fuera_del_contrato(self) -> None:
        build_repo(self.root, reports={"coder_W1-04.json": valid_report()})
        errors, _, _ = self.collect()
        self.assertTrue(any("el nombre debe ser 'W1-04__coder.json'" in error for error in errors))

    def test_dos_informes_del_mismo_rol(self) -> None:
        build_repo(
            self.root,
            reports={
                "W1-04__coder.json": valid_report(),
                "W1-04__coder__extra.json": valid_report(module="Capital_gains_rules"),
            },
        )
        errors, _, collection = self.collect()
        self.assertEqual(len(collection.reports), 1)
        self.assertTrue(any("ya hay un informe de 'coder' para el ticket 'W1-04'" in error for error in errors))

    def test_json_no_valido(self) -> None:
        build_repo(self.root, reports={"W1-04__coder.json": "{no es json"})
        errors, _, _ = self.collect()
        self.assertEqual(len(errors), 1)
        self.assertIn("JSON no válido", errors[0])

    def test_strict_bloquea_duda_que_exige_adr(self) -> None:
        report = valid_report(
            open_doubts=[
                {"article": "24", "summary": "Falta decidir el orden.", "severity": "baja", "needs_adr": True}
            ]
        )
        build_repo(self.root, reports={"W1-04__coder.json": report})
        errors, warnings, _ = self.collect(strict=False)
        self.assertEqual(errors, [])
        self.assertTrue(any("exige ADR" in warning for warning in warnings))
        errors, _, _ = self.collect(strict=True)
        self.assertEqual(len(errors), 1)
        self.assertIn("la duda exige ADR antes del cierre", errors[0])

    def test_strict_bloquea_duda_de_severidad_alta(self) -> None:
        report = valid_report(
            open_doubts=[
                {"article": "24", "summary": "Puede cambiar un resultado.", "severity": "alta", "needs_adr": False}
            ]
        )
        build_repo(self.root, reports={"W1-04__coder.json": report})
        self.assertEqual(self.collect(strict=False)[0], [])
        errors, _, _ = self.collect(strict=True)
        self.assertEqual(len(errors), 1)
        self.assertIn("duda abierta de severidad alta", errors[0])

    def test_duda_media_o_baja_no_bloquea_el_cierre_estricto(self) -> None:
        report = valid_report(
            open_doubts=[
                {"article": "24", "summary": "Caso límite sin golden.", "severity": "media", "needs_adr": False},
                {"article": "25", "summary": "Falta citar el Manual.", "severity": "baja", "needs_adr": False},
            ]
        )
        build_repo(self.root, reports={"W1-04__coder.json": report})
        errors, warnings, _ = self.collect(strict=True)
        self.assertEqual((errors, warnings), ([], []))

    def test_strict_bloquea_un_check_en_fail(self) -> None:
        report = valid_report(checks_run=[{"command": "clerk typecheck", "status": "fail"}])
        build_repo(self.root, reports={"W1-04__coder.json": report})
        errors, warnings, _ = self.collect(strict=False)
        self.assertEqual(errors, [])
        self.assertTrue(any("estado 'fail'" in warning for warning in warnings))
        errors, _, _ = self.collect(strict=True)
        self.assertEqual(len(errors), 1)
        self.assertIn("no puede llevar una comprobación en rojo", errors[0])

    def test_agrega_las_dudas_por_severidad(self) -> None:
        first = valid_report(
            ticket_id="W1-04",
            open_doubts=[{"article": "24", "summary": "baja", "severity": "baja", "needs_adr": False}],
        )
        second = valid_report(
            ticket_id="W1-05",
            role="oracle",
            module="Movable_capital_income",
            open_doubts=[{"article": "25", "summary": "alta", "severity": "alta", "needs_adr": False}],
        )
        build_repo(self.root, reports={"W1-04__coder.json": first, "W1-05__oracle.json": second})
        _, _, collection = self.collect()
        self.assertEqual([doubt.severity for doubt in collection.doubts], ["alta", "baja"])
        self.assertEqual([report.ticket_id for report in collection.reports], ["W1-04", "W1-05"])
        rendered = "\n".join(collect_reports.render_collection(collection))
        self.assertIn("Dudas abiertas (2):", rendered)
        self.assertIn("Decisiones (2):", rendered)

    def test_main_devuelve_codigo_1_con_informe_invalido(self) -> None:
        build_repo(self.root, reports={"W1-04__coder.json": valid_report(role="coder", ticket_id="mal")})
        self.assertEqual(collect_reports.main(["--root", str(self.root)]), 1)
        build_repo(self.root, reports={"W1-04__coder.json": valid_report()})
        self.assertEqual(collect_reports.main(["--root", str(self.root), "--strict"]), 0)


class ValidateTest(unittest.TestCase):
    def test_tipo_union_con_null(self) -> None:
        schema = {"type": ["string", "null"]}
        self.assertEqual(collect_reports.validate("x", schema), [])
        self.assertEqual(collect_reports.validate(None, schema), [])
        self.assertEqual(len(collect_reports.validate(3, schema)), 1)
        self.assertIn("se esperaba string o null", collect_reports.validate(3, schema)[0])

    def test_booleano_no_es_numero(self) -> None:
        self.assertEqual(len(collect_reports.validate(True, {"type": "number"})), 1)
        self.assertEqual(collect_reports.validate(1.5, {"type": "number"}), [])

    def test_patron_longitud_y_unicos(self) -> None:
        schema = {"type": "array", "uniqueItems": True, "items": {"type": "string", "pattern": "^a", "minLength": 2}}
        self.assertEqual(collect_reports.validate(["ab", "ac"], schema), [])
        errors = collect_reports.validate(["ab", "ab", "b", "a"], schema)
        # repetido + 'b' fuera de patrón + 'a' fuera de patrón + 'a' demasiado corta
        self.assertEqual(len(errors), 4)
        self.assertTrue(any("elementos repetidos" in error for error in errors))
        self.assertTrue(any("no cumple el patrón" in error for error in errors))
        self.assertTrue(any("cadena demasiado corta" in error for error in errors))

    def test_any_of(self) -> None:
        schema = {"anyOf": [{"type": "integer"}, {"type": "string", "const": "auto"}]}
        self.assertEqual(collect_reports.validate(4, schema), [])
        self.assertEqual(collect_reports.validate("auto", schema), [])
        errors = collect_reports.validate("manual", schema)
        self.assertEqual(len(errors), 1)
        self.assertIn("no encaja en ninguna de las alternativas de 'anyOf'", errors[0])


class SchemaContractTest(unittest.TestCase):
    def test_el_esquema_declara_los_campos_obligatorios_del_ticket(self) -> None:
        schema = json.loads(REAL_SCHEMA.read_text(encoding="utf-8"))
        self.assertEqual(
            schema["required"],
            [
                "ticket_id",
                "role",
                "module",
                "thresholds_verified",
                "edge_classes_verified",
                "decisions",
                "open_doubts",
                "checks_run",
            ],
        )
        self.assertEqual(schema["properties"]["role"]["enum"], ["planner", "coder", "oracle", "auditor"])
        self.assertEqual(
            schema["properties"]["open_doubts"]["items"]["required"],
            ["article", "summary", "severity", "needs_adr"],
        )
        self.assertFalse(schema["additionalProperties"])

    def test_el_esquema_versionado_valida_un_informe_correcto(self) -> None:
        schema = collect_reports.load_schema(REAL_SCHEMA)
        self.assertEqual(collect_reports.validate(valid_report(), schema), [])
        broken = copy.deepcopy(valid_report(open_doubts=[{"article": "24", "summary": "x"}]))
        errors = collect_reports.validate(broken, schema)
        self.assertTrue(any("falta el campo obligatorio 'severity'" in error for error in errors))

    def test_edge_classes_verified_es_una_lista_cerrada(self) -> None:
        schema = collect_reports.load_schema(REAL_SCHEMA)
        expected = ["negative_money", "zero_divisor", "empty_and_singleton_list", "boundary_dates"]
        self.assertEqual(
            schema["properties"]["edge_classes_verified"]["items"]["enum"],
            expected,
            "las clases del esquema son las 4 de scripts/check_boundaries.py (EDGE_CLASSES)",
        )
        self.assertEqual(collect_reports.validate(valid_report(edge_classes_verified=expected), schema), [])
        self.assertEqual(collect_reports.validate(valid_report(edge_classes_verified=[]), schema), [])
        errors = collect_reports.validate(valid_report(edge_classes_verified=["rounding"]), schema)
        self.assertEqual(len(errors), 1)
        self.assertIn("no está entre los valores permitidos", errors[0])
        self.assertIn("$.edge_classes_verified[0]", errors[0])

    def test_el_id_del_ticket_admite_las_siglas_de_la_oleada_2(self) -> None:
        schema = collect_reports.load_schema(REAL_SCHEMA)
        for ticket_id in ("W1-04", "B0-02", "F3-02", "W2-GA-01", "W2B-CLM-12"):
            with self.subTest(ticket_id=ticket_id):
                self.assertEqual(
                    collect_reports.validate(valid_report(ticket_id=ticket_id), schema), []
                )
        for ticket_id in ("mal", "W2-", "-01", "W2_GA_01"):
            with self.subTest(ticket_id=ticket_id):
                self.assertTrue(collect_reports.validate(valid_report(ticket_id=ticket_id), schema))

    def test_las_clases_del_esquema_y_del_comprobador_no_se_divergen(self) -> None:
        import check_boundaries  # noqa: PLC0415  (import local: solo lo necesita este test)

        schema = collect_reports.load_schema(REAL_SCHEMA)
        self.assertEqual(
            tuple(schema["properties"]["edge_classes_verified"]["items"]["enum"]),
            check_boundaries.EDGE_CLASSES,
        )


class RealRepositoryTest(unittest.TestCase):
    def test_el_repositorio_pasa_el_cierre_estricto(self) -> None:
        errors, _, _ = collect_reports.collect(REPO_ROOT, strict=True)
        self.assertEqual(errors, [])

    def test_no_hay_informes_colados_como_esquema(self) -> None:
        for path in collect_reports.report_files(REPO_ROOT):
            self.assertNotEqual(path.name, "schema.json")


if __name__ == "__main__":
    unittest.main()
