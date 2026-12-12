"""Tests de `scripts/check_boundaries.py` (fronteras de umbrales y clases de entrada)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_boundaries  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]

CODER_TEST_FILE = "src/lirpf/tests/test_x.catala_en.md"
ORACLE_TEST_FILE = "src/lirpf/tests/test_x_oracle.catala_en.md"

ALL_EDGE_CLASSES = """```catala
#[test]
declaration scope Test_All_Edges:
  output result scope Module.Scope
scope Test_All_Edges:
  definition result.taxable_base equals $0
  definition result.compensation_balance equals -$1,500.00
  definition result.large_family_situations equals []
  definition result.disabled_relatives equals [Disabled_relatives]
  definition result.accrual_date equals |2024-02-29|
  assertion result.quota = $0.00
```
"""


class ParseMoneyTest(unittest.TestCase):
    def test_formatos_del_boe(self) -> None:
        self.assertEqual(check_boundaries.parse_money("$12,450.00"), 1245000)
        self.assertEqual(check_boundaries.parse_money("$12,450"), 1245000)
        self.assertEqual(check_boundaries.parse_money("$12450"), 1245000)
        self.assertEqual(check_boundaries.parse_money("$12.450,00"), 1245000)
        self.assertEqual(check_boundaries.parse_money("$0"), 0)
        self.assertEqual(check_boundaries.parse_money("$0.01"), 1)
        self.assertEqual(check_boundaries.parse_money("$ 3,000.00"), 300000)

    def test_no_son_importes(self) -> None:
        self.assertIsNone(check_boundaries.parse_money("3%"))
        self.assertIsNone(check_boundaries.parse_money("65"))
        self.assertIsNone(check_boundaries.parse_money("|2026-12-31|"))

    def test_formato_de_salida(self) -> None:
        self.assertEqual(check_boundaries.format_money(1244999), "$12,449.99")
        self.assertEqual(check_boundaries.format_money(0), "$0.00")
        self.assertEqual(check_boundaries.format_money(1), "$0.01")


class BoundaryPointsTest(unittest.TestCase):
    def test_tres_puntos(self) -> None:
        self.assertEqual(
            check_boundaries.boundary_points("$12,450.00"), [1244999, 1245000, 1245001]
        )

    def test_cero_no_tiene_punto_negativo(self) -> None:
        self.assertEqual(check_boundaries.boundary_points("$0"), [0, 1])


class EdgeClassDetectionTest(unittest.TestCase):
    def test_negative_money(self) -> None:
        self.assertTrue(
            check_boundaries.edge_class_present("negative_money", "assertion unit.result = -$5,000.00")
        )
        self.assertTrue(check_boundaries.edge_class_present("negative_money", "equals -$0.01"))
        self.assertFalse(
            check_boundaries.edge_class_present("negative_money", "assertion unit.result = $5,000.00")
        )
        # Un guion de fin de línea no se convierte en importe negativo con el `$` de la siguiente.
        self.assertFalse(check_boundaries.edge_class_present("negative_money", "# comentario-\n$5,000"))

    def test_zero_divisor_acepta_los_tres_literales(self) -> None:
        for literal in ("$0", "$0.00", "$0,00", "0", "0.0"):
            with self.subTest(literal=literal):
                code = f"definition result.taxable_base equals {literal}\n"
                self.assertTrue(check_boundaries.edge_class_present("zero_divisor", code))

    def test_zero_divisor_reconoce_base_divisor_y_cotitulares(self) -> None:
        fields = ("taxable_base", "divisor", "denominator", "taxpayers_sharing_minimum", "cotitulares")
        for field in fields:
            with self.subTest(field=field):
                code = f"definition unit.{field} equals $0\n"
                self.assertTrue(check_boundaries.edge_class_present("zero_divisor", code))

    def test_zero_divisor_reconoce_los_divisores_de_la_oleada_2(self) -> None:
        fields = ("months", "days_worked", "period_days", "members", "ownership_share")
        for field in fields:
            with self.subTest(field=field):
                code = f"definition unit.{field} equals 0\n"
                self.assertTrue(check_boundaries.edge_class_present("zero_divisor", code))
        self.assertIn("month", check_boundaries.ZERO_DIVISOR_FIELDS)
        self.assertIn("day", check_boundaries.ZERO_DIVISOR_FIELDS)
        self.assertIn("period", check_boundaries.ZERO_DIVISOR_FIELDS)
        self.assertIn("member", check_boundaries.ZERO_DIVISOR_FIELDS)
        self.assertIn("share", check_boundaries.ZERO_DIVISOR_FIELDS)

    def test_zero_divisor_fields_del_ticket_se_suman_a_los_de_por_defecto(self) -> None:
        ticket = {"zero_divisor_fields": ["Installment", " dependant "]}
        fields = check_boundaries.zero_divisor_fields_of(ticket)
        self.assertEqual(fields[: len(check_boundaries.ZERO_DIVISOR_FIELDS)], check_boundaries.ZERO_DIVISOR_FIELDS)
        self.assertIn("installment", fields)
        self.assertIn("dependant", fields)
        code = "definition unit.installments equals $0\n"
        self.assertFalse(check_boundaries.edge_class_present("zero_divisor", code))
        self.assertTrue(
            check_boundaries.edge_class_present("zero_divisor", code, zero_divisor_fields=fields)
        )

    def test_zero_divisor_fields_ausente_o_invalido_usa_los_de_por_defecto(self) -> None:
        self.assertEqual(
            check_boundaries.zero_divisor_fields_of({}), check_boundaries.ZERO_DIVISOR_FIELDS
        )
        self.assertEqual(
            check_boundaries.zero_divisor_fields_of({"zero_divisor_fields": 7}),
            check_boundaries.ZERO_DIVISOR_FIELDS,
        )
        self.assertEqual(
            check_boundaries.zero_divisor_fields_of({"zero_divisor_fields": ["cost"]})[-1], "cost"
        )

    def test_zero_divisor_ignora_campos_ajenos_y_valores_no_nulos(self) -> None:
        self.assertFalse(
            check_boundaries.edge_class_present("zero_divisor", "definition unit.interest equals $0\n")
        )
        self.assertFalse(
            check_boundaries.edge_class_present("zero_divisor", "definition unit.taxable_base equals $0.01\n")
        )
        self.assertFalse(
            check_boundaries.edge_class_present(
                "zero_divisor", "definition unit.taxable_base equals $10,000.00\n"
            )
        )
        self.assertFalse(
            check_boundaries.edge_class_present("zero_divisor", "assertion result.taxable_base = $0\n")
        )

    def test_empty_and_singleton_list(self) -> None:
        both = "definition x equals []\ndefinition y equals [Disabled_relatives]\n"
        self.assertTrue(check_boundaries.has_empty_and_singleton_list(both))
        self.assertFalse(check_boundaries.has_empty_and_singleton_list("definition x equals []\n"))
        self.assertFalse(
            check_boundaries.has_empty_and_singleton_list("definition y equals [Disabled_relatives]\n")
        )
        self.assertFalse(
            check_boundaries.has_empty_and_singleton_list("[a; b]\n[]\n"),
            "una lista con ; no es de un solo elemento (y la de un elemento falta)",
        )
        self.assertTrue(check_boundaries.has_empty_and_singleton_list("[]\n[a; b]\n[c]\n"))
        self.assertFalse(
            check_boundaries.has_empty_and_singleton_list("#[test]\ndefinition x equals []\n"),
            "el atributo #[test] no es una lista de un elemento",
        )

    def test_boundary_dates(self) -> None:
        for date in ("|2026-12-31|", "|2026-06-30|", "|2026-01-31|", "|2024-02-29|"):
            with self.subTest(date=date):
                self.assertTrue(check_boundaries.has_boundary_date(f"equals {date}\n"))
        self.assertFalse(check_boundaries.has_boundary_date("equals |2026-06-15|\n"))
        self.assertFalse(
            check_boundaries.has_boundary_date("equals |2026-02-29|\n"),
            "2026 no es bisiesto: ese 29 de febrero no es un fin de mes válido",
        )
        self.assertFalse(check_boundaries.has_boundary_date("equals |2026-02-03|\n"))

    def test_clase_desconocida_no_esta_en_la_lista_cerrada(self) -> None:
        self.assertFalse(check_boundaries.edge_class_present("rounding", "equals $0"))
        self.assertEqual(
            check_boundaries.EDGE_CLASSES,
            ("negative_money", "zero_divisor", "empty_and_singleton_list", "boundary_dates"),
        )


class CatalaCodeTest(unittest.TestCase):
    def test_solo_bloques_catala(self) -> None:
        text = (
            "Prosa con un enlace [ADR](x.md) y una lista [suelta].\n"
            "```catala\n"
            "definition x.base equals $0\n"
            "```\n"
        )
        code = check_boundaries.catala_code(text)
        self.assertIn("definition x.base equals $0", code)
        self.assertNotIn("[ADR](x.md)", code)

    def test_fichero_sin_bloques_usa_todo_el_texto(self) -> None:
        self.assertEqual(check_boundaries.catala_code("equals $0"), "equals $0")


def write_backlog(root: Path, name: str, tickets: list[dict]) -> None:
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "docs" / name).write_text(json.dumps({"tickets": tickets}), encoding="utf-8")


def write_test_file(root: Path, name: str, text: str) -> None:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def money_ticket(*, ticket_id: str = "T-01", **extra) -> dict:
    ticket = {
        "id": ticket_id,
        "test_file": CODER_TEST_FILE,
        "boundary_thresholds": ["$0", "$12,450.00", "3%"],
    }
    ticket.update(extra)
    return ticket


def edge_ticket(*, ticket_id: str = "T-02", **extra) -> dict:
    ticket = {
        "id": ticket_id,
        "test_file": CODER_TEST_FILE,
        "edge_classes": list(check_boundaries.EDGE_CLASSES),
    }
    ticket.update(extra)
    return ticket


COMPLETE_AMOUNTS = (
    "equals $0.00\nequals $0.01\nequals $12,449.99\nequals $12,450.00\nequals $12,450.01\n"
)


class TemporaryRepoTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()


class CheckBoundariesTest(TemporaryRepoTest):
    def test_fronteras_completas_no_avisan(self) -> None:
        write_backlog(self.root, "WAVE1_BACKLOG.json", [money_ticket()])
        write_test_file(self.root, CODER_TEST_FILE, COMPLETE_AMOUNTS)
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual((errors, warnings), ([], []))

    def test_fronteras_incompletas_avisan_sin_bloquear(self) -> None:
        write_backlog(self.root, "WAVE1_BACKLOG.json", [money_ticket()])
        write_test_file(self.root, CODER_TEST_FILE, "equals $12,450.00\n")
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("T-01", warnings[0])
        self.assertIn("$0.00", warnings[0])
        self.assertIn("$0.01", warnings[0])
        self.assertIn("$12,449.99", warnings[0])
        self.assertIn("$12,450.01", warnings[0])
        self.assertNotIn("$12,450.00,", warnings[0])

    def test_backlog_ausente_es_error(self) -> None:
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("WAVE1_BACKLOG.json", errors[0])

    def test_ticket_sin_fichero_de_tests_avisa(self) -> None:
        write_backlog(self.root, "WAVE1_BACKLOG.json", [money_ticket(test_file=None)])
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("test_files", warnings[0])

    def test_fichero_de_tests_inexistente_avisa(self) -> None:
        write_backlog(self.root, "WAVE1_BACKLOG.json", [money_ticket()])
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("no existe el fichero de tests", warnings[0])

    def test_backlog_sin_clave_tickets_es_error(self) -> None:
        (self.root / "docs").mkdir()
        (self.root / "docs" / "WAVE1_BACKLOG.json").write_text(json.dumps({"wave": 1}), encoding="utf-8")
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("'tickets'", errors[0])

    def test_estadisticas(self) -> None:
        write_backlog(self.root, "WAVE1_BACKLOG.json", [money_ticket()])
        write_test_file(self.root, CODER_TEST_FILE, COMPLETE_AMOUNTS)
        stats: dict = {}
        check_boundaries.run(self.root, stats=stats)
        self.assertEqual(stats["backlogs"], 1)
        self.assertEqual(stats["tickets_con_umbrales"], 1)
        self.assertEqual(stats["tickets_fronteras_completas"], 1)
        self.assertEqual(stats["tickets_con_edge_classes"], 0)
        self.assertIn("segundos_fronteras", stats)


class MultiBacklogTest(TemporaryRepoTest):
    def test_comprueba_todos_los_backlogs_de_oleada(self) -> None:
        write_backlog(self.root, "WAVE1_BACKLOG.json", [money_ticket()])
        write_backlog(
            self.root,
            "WAVE2_BACKLOG.json",
            [money_ticket(ticket_id="W2-01", test_file="src/lirpf/ccaa/tests/test_galicia.catala_en.md")],
        )
        write_test_file(self.root, CODER_TEST_FILE, COMPLETE_AMOUNTS)
        write_test_file(self.root, "src/lirpf/ccaa/tests/test_galicia.catala_en.md", "equals $0\n")
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("docs/WAVE2_BACKLOG.json:W2-01", warnings[0])

    def test_sin_wave1_se_comprueba_la_oleada_que_haya(self) -> None:
        write_backlog(self.root, "WAVE2_BACKLOG.json", [money_ticket(ticket_id="W2-06")])
        write_test_file(self.root, CODER_TEST_FILE, COMPLETE_AMOUNTS)
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual((errors, warnings), ([], []))

    def test_los_dos_backlogs_en_verde_no_producen_nada(self) -> None:
        write_backlog(self.root, "WAVE1_BACKLOG.json", [money_ticket()])
        write_backlog(self.root, "WAVE2_BACKLOG.json", [money_ticket(ticket_id="W2-01")])
        write_test_file(self.root, CODER_TEST_FILE, COMPLETE_AMOUNTS)
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual((errors, warnings), ([], []))

    def test_otros_backlogs_no_se_tocan(self) -> None:
        write_backlog(self.root, "WAVE1_BACKLOG.json", [money_ticket()])
        write_test_file(self.root, CODER_TEST_FILE, COMPLETE_AMOUNTS)
        # Un backlog de fase con tickets sin tests ni edge_classes no entra en el patrón.
        (self.root / "docs" / "PHASE3_BACKLOG.json").write_text("no es json", encoding="utf-8")
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual((errors, warnings), ([], []))

    def test_json_invalido_nombra_el_fichero(self) -> None:
        write_backlog(self.root, "WAVE1_BACKLOG.json", [money_ticket()])
        write_test_file(self.root, CODER_TEST_FILE, COMPLETE_AMOUNTS)
        (self.root / "docs" / "WAVE3_BACKLOG.json").write_text("{ roto", encoding="utf-8")
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("docs/WAVE3_BACKLOG.json", errors[0])
        self.assertIn("no es JSON válido", errors[0])


class MultipleTestFilesTest(TemporaryRepoTest):
    def test_test_files_reparte_los_umbrales(self) -> None:
        write_backlog(
            self.root,
            "WAVE2_BACKLOG.json",
            [
                money_ticket(
                    ticket_id="W2-02",
                    test_file=CODER_TEST_FILE,
                    test_files=[ORACLE_TEST_FILE],
                )
            ],
        )
        write_test_file(self.root, CODER_TEST_FILE, "equals $0.00\nequals $0.01\nequals $12,449.99\n")
        write_test_file(self.root, ORACLE_TEST_FILE, "equals $12,450.00\nequals $12,450.01\n")
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual((errors, warnings), ([], []))

    def test_test_files_solo_lista(self) -> None:
        ticket = money_ticket(ticket_id="W2-03")
        del ticket["test_file"]
        ticket["test_files"] = [CODER_TEST_FILE, ORACLE_TEST_FILE]
        write_backlog(self.root, "WAVE2_BACKLOG.json", [ticket])
        write_test_file(self.root, CODER_TEST_FILE, COMPLETE_AMOUNTS)
        write_test_file(self.root, ORACLE_TEST_FILE, "equals $0.00\n")
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual((errors, warnings), ([], []))

    def test_un_fichero_declarado_que_falta_avisa(self) -> None:
        write_backlog(
            self.root,
            "WAVE2_BACKLOG.json",
            [money_ticket(ticket_id="W2-04", test_files=[ORACLE_TEST_FILE])],
        )
        write_test_file(self.root, CODER_TEST_FILE, COMPLETE_AMOUNTS)
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn(ORACLE_TEST_FILE, warnings[0])

    def test_si_faltan_todos_los_ficheros_no_se_avisa_de_fronteras(self) -> None:
        write_backlog(
            self.root,
            "WAVE2_BACKLOG.json",
            [money_ticket(ticket_id="W2-05", test_file=None, test_files=[ORACLE_TEST_FILE])],
        )
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("no existe el fichero de tests", warnings[0])


class EdgeClassesTest(TemporaryRepoTest):
    def test_todas_las_clases_cubiertas_no_avisan(self) -> None:
        write_backlog(self.root, "WAVE2_BACKLOG.json", [edge_ticket(edge_classes_strict=True)])
        write_test_file(self.root, CODER_TEST_FILE, ALL_EDGE_CLASSES)
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual((errors, warnings), ([], []))

    def test_clases_repartidas_entre_coder_y_oracle(self) -> None:
        write_backlog(
            self.root,
            "WAVE2_BACKLOG.json",
            [
                edge_ticket(
                    test_file=None,
                    test_files=[CODER_TEST_FILE, ORACLE_TEST_FILE],
                    edge_classes_strict=True,
                )
            ],
        )
        write_test_file(
            self.root,
            CODER_TEST_FILE,
            "```catala\ndefinition result.taxable_base equals $0\n"
            "definition result.situations equals []\n```\n",
        )
        write_test_file(
            self.root,
            ORACLE_TEST_FILE,
            "```catala\ndefinition balance equals -$500.00\n"
            "definition relatives equals [Disabled_relatives]\n"
            "definition date equals |2028-02-29|\n```\n",
        )
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual((errors, warnings), ([], []))

    def test_strict_reporta_error(self) -> None:
        write_backlog(self.root, "WAVE2_BACKLOG.json", [edge_ticket(edge_classes_strict=True)])
        write_test_file(self.root, CODER_TEST_FILE, "```catala\ndefinition x equals $1\n```\n")
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(warnings, [])
        self.assertEqual(len(errors), 1)
        self.assertIn("docs/WAVE2_BACKLOG.json:T-02", errors[0])
        for edge_class in check_boundaries.EDGE_CLASSES:
            self.assertIn(edge_class, errors[0])

    def test_sin_strict_reporta_aviso(self) -> None:
        write_backlog(self.root, "WAVE2_BACKLOG.json", [edge_ticket()])
        write_test_file(self.root, CODER_TEST_FILE, "```catala\ndefinition x equals $1\n```\n")
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("negative_money", warnings[0])

    def test_solo_se_reportan_las_clases_que_faltan(self) -> None:
        write_backlog(
            self.root,
            "WAVE2_BACKLOG.json",
            [edge_ticket(edge_classes_strict=True)],
        )
        write_test_file(
            self.root,
            CODER_TEST_FILE,
            "```catala\ndefinition balance equals -$10.00\ndefinition date equals |2026-12-31|\n```\n",
        )
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("zero_divisor", errors[0])
        self.assertIn("empty_and_singleton_list", errors[0])
        self.assertNotIn("negative_money", errors[0])
        self.assertNotIn("boundary_dates", errors[0])

    def test_clase_desconocida_es_error_siempre(self) -> None:
        write_backlog(
            self.root,
            "WAVE2_BACKLOG.json",
            [edge_ticket(edge_classes=["negative_money", "rounding"])],
        )
        write_test_file(self.root, CODER_TEST_FILE, ALL_EDGE_CLASSES)
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("rounding", errors[0])
        self.assertIn("clase de entrada desconocida", errors[0])

    def test_edge_classes_sin_fichero_de_tests(self) -> None:
        write_backlog(
            self.root,
            "WAVE2_BACKLOG.json",
            [edge_ticket(test_file=None, edge_classes_strict=True)],
        )
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("edge_classes", errors[0])

    def test_edge_classes_no_estrictas_sin_fichero_avisan(self) -> None:
        write_backlog(self.root, "WAVE2_BACKLOG.json", [edge_ticket(test_file=None)])
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)

    def test_fichero_de_tests_inexistente_en_modo_estricto(self) -> None:
        write_backlog(self.root, "WAVE2_BACKLOG.json", [edge_ticket(edge_classes_strict=True)])
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("no existe el fichero de tests", errors[0])

    def test_ticket_sin_edge_classes_no_se_comprueba(self) -> None:
        write_backlog(self.root, "WAVE1_BACKLOG.json", [money_ticket()])
        write_test_file(self.root, CODER_TEST_FILE, COMPLETE_AMOUNTS)
        stats: dict = {}
        check_boundaries.run(self.root, stats=stats)
        self.assertEqual(stats["tickets_con_edge_classes"], 0)

    def test_la_prosa_no_cuenta_como_evidencia(self) -> None:
        write_backlog(self.root, "WAVE2_BACKLOG.json", [edge_ticket(edge_classes_strict=True)])
        write_test_file(
            self.root,
            CODER_TEST_FILE,
            "Prosa con [enlace](x.md) y un importe -$5,000.00 citado en el texto.\n"
            "```catala\ndefinition x equals $1\n```\n",
        )
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("negative_money", errors[0])


    def test_ticket_con_sus_propios_divisores(self) -> None:
        write_backlog(
            self.root,
            "WAVE2_BACKLOG.json",
            [
                edge_ticket(
                    edge_classes=["zero_divisor"],
                    edge_classes_strict=True,
                    zero_divisor_fields=["installment"],
                )
            ],
        )
        write_test_file(self.root, CODER_TEST_FILE, "```catala\ndefinition unit.installments equals 0\n```\n")
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual((errors, warnings), ([], []))

    def test_divisores_del_ticket_sin_evidencia_siguen_siendo_error(self) -> None:
        write_backlog(
            self.root,
            "WAVE2_BACKLOG.json",
            [edge_ticket(edge_classes=["zero_divisor"], edge_classes_strict=True)],
        )
        write_test_file(
            self.root,
            CODER_TEST_FILE,
            "```catala\ndefinition unit.installments equals 0\n```\n",
        )
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("zero_divisor", errors[0])
        self.assertIn("zero_divisor_fields", errors[0])


def write_fragment(root: Path, relative: str, payload: dict) -> None:
    """Fragmento del Planner en su directorio de oleada."""
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding="utf-8")


FRAGMENT_MODULE = "src/lis/2026/lis_modulo.catala_en.md"
FRAGMENT_TESTS = "src/lis/tests/test_lis_modulo.catala_en.md"
IMPLEMENTED_FRAGMENT_MODULE = """\
> Module Lis_modulo

```catala
scope Lis_modulo:
  definition deduction equals $0.00
```
"""


class FragmentosDeTodasLasOleadasTest(TemporaryRepoTest):
    """Los fragmentos del Planner y el bloque 0 también se leen, sin bloquear lo no implementado.

    Antes de `ADR 013` los controles solo miraban `docs/WAVE*_BACKLOG.json`: un fragmento de la
    Oleada 4 con umbrales y clases de entrada declarados no lo comprobaba nadie.
    """

    def test_lee_el_fragmento_de_una_oleada_estatal(self) -> None:
        write_fragment(
            self.root,
            "docs/wave4_backlog/sociedades.json",
            {
                "wave": "4",
                "identifier": "sociedades",
                "tickets": [
                    {
                        "id": "W4-IS-01",
                        "target_file": FRAGMENT_MODULE,
                        "test_file": FRAGMENT_TESTS,
                        "boundary_thresholds": ["$300.00"],
                        "edge_classes": ["negative_money"],
                        "edge_classes_strict": True,
                    }
                ],
            },
        )
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1, warnings)
        self.assertIn("docs/wave4_backlog/sociedades.json", warnings[0])
        self.assertIn("W4-IS-01", warnings[0])
        self.assertIn("sin módulo implementado", warnings[0])

    def test_con_el_modulo_implementado_el_hueco_vuelve_a_bloquear(self) -> None:
        write_fragment(
            self.root,
            "docs/wave4_backlog/sociedades.json",
            {
                "wave": "4",
                "identifier": "sociedades",
                "tickets": [
                    {
                        "id": "W4-IS-01",
                        "target_file": FRAGMENT_MODULE,
                        "test_file": FRAGMENT_TESTS,
                        "edge_classes": ["negative_money"],
                        "edge_classes_strict": True,
                    }
                ],
            },
        )
        write_test_file(self.root, FRAGMENT_MODULE, IMPLEMENTED_FRAGMENT_MODULE)
        write_test_file(self.root, FRAGMENT_TESTS, "```catala\nequals $0\n```\n")
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("negative_money", errors[0])
        self.assertIn("docs/wave4_backlog/sociedades.json:W4-IS-01", errors[0])

    def test_el_ticket_de_la_fusion_y_su_fragmento_se_diagnostican_una_vez(self) -> None:
        ticket = edge_ticket(
            edge_classes=["negative_money"],
            edge_classes_strict=True,
            target_file=FRAGMENT_MODULE,
        )
        write_backlog(self.root, "WAVE2_BACKLOG.json", [ticket])
        write_fragment(
            self.root, "docs/wave2_backlog/madrid.json", {"ccaa": "madrid", "tickets": [ticket]}
        )
        write_test_file(self.root, FRAGMENT_MODULE, IMPLEMENTED_FRAGMENT_MODULE)
        write_test_file(self.root, CODER_TEST_FILE, "```catala\nequals $0\n```\n")
        errors, _warnings = check_boundaries.run(self.root)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("docs/WAVE2_BACKLOG.json:T-02", errors[0])

    def test_lee_el_bloque_0(self) -> None:
        (self.root / "docs").mkdir(parents=True, exist_ok=True)
        (self.root / "docs" / "bloque0_backlog.json").write_text(
            json.dumps({"wave": "1", "tickets": [money_ticket(ticket_id="B0-A")]}),
            encoding="utf-8",
        )
        write_test_file(self.root, CODER_TEST_FILE, "equals $12,450.00\n")
        errors, warnings = check_boundaries.run(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1, warnings)
        self.assertIn("docs/bloque0_backlog.json:B0-A", warnings[0])


class RepositorioActualTest(unittest.TestCase):
    def test_el_repositorio_actual_esta_en_verde(self) -> None:
        errors, _warnings = check_boundaries.run(REPO_ROOT)
        self.assertEqual(errors, [])

    def test_los_avisos_del_repositorio_son_solo_de_lo_que_va_por_delante_del_codigo(self) -> None:
        """Un ticket implementado no puede tener huecos: los avisos son del backlog sin código.

        El repositorio tiene fragmentos de oleadas que aún no se han implementado (4, 5 y 6) y el
        bloque 0, así que hay avisos: lo que no puede haber es evidencia ausente en un ticket que
        ya tiene su módulo, que es lo que bloquea (`edge_classes_strict`).
        """
        _errors, warnings = check_boundaries.run(REPO_ROOT)
        for warning in warnings:
            with self.subTest(warning=warning):
                # Un ticket implementado no puede tener huecos: lo que queda son los fragmentos
                # cuyo módulo aún no existe y las fronteras del bloque 0.
                self.assertTrue(
                    "sin módulo implementado" in warning
                    or "fronteras incompletas" in warning
                    or "no existe el fichero de tests" in warning,
                    warning,
                )
                self.assertNotIn("sin evidencia de las clases de entrada", warning)



class ZeroDivisorStructFieldTest(unittest.TestCase):
    """El divisor dentro de una estructura de lista también cuenta como evidencia."""

    def test_campo_de_estructura_a_cero(self) -> None:
        code = "definition result.descendants equals [ Descendant { -- taxpayers_sharing_minimum: 0 } ]"
        self.assertTrue(check_boundaries.has_zero_divisor(code))

    def test_campo_de_estructura_distinto_de_cero_no_cuenta(self) -> None:
        code = "definition result.descendants equals [ Descendant { -- taxpayers_sharing_minimum: 2 } ]"
        self.assertFalse(check_boundaries.has_zero_divisor(code))


if __name__ == "__main__":
    unittest.main()
