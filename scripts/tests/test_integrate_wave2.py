"""Tests de `scripts/integrate_wave2.py` (registro de tickets cruzados en la fusión y COVERAGE)."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import integrate_wave2 as iw  # noqa: E402
from test_run_wave2_queue import build_repo, fragment_payload, ticket_payload  # noqa: E402


def coverage_text(rows: list[tuple[str, str, str]]) -> str:
    lines = [
        "# Cobertura",
        "",
        "## Oleada 2 — galicia (esqueletos con la spec congelada del Planner)",
        "",
        "| Ticket | Módulo Catala | Archivo | Estado |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for ticket_id, module, state in rows:
        lines.append(
            f"| {ticket_id} | `{module}` | `src/ccaa/2026/galicia/{module.lower()}.catala_en.md` | `{state}` |"
        )
    return "\n".join(lines) + "\n"


class IntegrateTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
        ]
        # Los dos con código efectivo (como Illes Balears en `main`), ninguno en la fusión.
        build_repo(
            self.root,
            {"galicia": fragment_payload("galicia", self.tickets)},
            integrated={"W2-GA-01", "W2-GA-02"},
        )
        aggregated = self.root / iw.AGGREGATED_BACKLOG
        aggregated.write_text(
            json.dumps({"wave": 2, "note": "n", "tickets": []}, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        (self.root / iw.COVERAGE).write_text(
            coverage_text(
                [("W2-GA-01", "Galicia_scale", "pendiente"), ("W2-GA-02", "Galicia_minimum", "pendiente")]
            ),
            encoding="utf-8",
        )
        self.reports = self.root / iw.REPORTS_DIR
        self.reports.mkdir(parents=True, exist_ok=True)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def close(self, ticket_id: str) -> None:
        for role in ("coder", "oracle"):
            (self.reports / f"{ticket_id}__{role}.json").write_text(
                json.dumps({"ticket_id": ticket_id, "role": role, "checks": []}), encoding="utf-8"
            )

    def aggregated(self) -> list[dict]:
        return json.loads((self.root / iw.AGGREGATED_BACKLOG).read_text(encoding="utf-8"))["tickets"]

    def coverage(self) -> str:
        return (self.root / iw.COVERAGE).read_text(encoding="utf-8")

    def test_registra_copia_literal_y_marca_auditado_idempotente(self) -> None:
        self.close("W2-GA-01")
        code, report = iw.integrate(self.root, ["W2-GA-01"], check=True)
        self.assertEqual((code, report.registered, report.coverage), (1, ["W2-GA-01"], ["W2-GA-01"]))
        self.assertEqual(self.aggregated(), [], "--check no escribe")

        code, report = iw.integrate(self.root, ["W2-GA-01"])
        self.assertEqual(code, 0)
        self.assertEqual(self.aggregated(), [self.tickets[0]])
        self.assertIn("| W2-GA-01 | `Galicia_scale`", self.coverage())
        self.assertIn("`auditado` |", self.coverage().splitlines()[-2])
        self.assertIn("`pendiente` |", self.coverage().splitlines()[-1])

        code, report = iw.integrate(self.root, ["W2-GA-01"])
        self.assertEqual((code, report.changes, report.already), (0, False, ["W2-GA-01"]))
        self.assertEqual(iw.integrate(self.root, ["W2-GA-01"], check=True)[0], 0)

    def test_sin_cierres_no_registra(self) -> None:
        code, report = iw.integrate(self.root, ["W2-GA-01"])
        self.assertEqual(code, 1)
        self.assertTrue(any("cierre del coder" in problem for problem in report.problems))
        self.assertEqual(self.aggregated(), [])

    def test_ccaa_es_todo_o_nada(self) -> None:
        self.close("W2-GA-01")
        code, report = iw.integrate(self.root, [], ccaa="galicia")
        self.assertEqual(code, 1)
        self.assertEqual(self.aggregated(), [], "falta W2-GA-02: no se registra ninguno")
        self.close("W2-GA-02")
        code, report = iw.integrate(self.root, [], ccaa="galicia")
        self.assertEqual((code, sorted(report.registered)), (0, ["W2-GA-01", "W2-GA-02"]))

    def test_nunca_toca_validado_aeat_ni_lo_escribe(self) -> None:
        self.close("W2-GA-01")
        (self.root / iw.COVERAGE).write_text(
            coverage_text([("W2-GA-01", "Galicia_scale", "validado_aeat")]), encoding="utf-8"
        )
        code, _report = iw.integrate(self.root, ["W2-GA-01"])
        self.assertEqual(code, 0)
        self.assertIn("`validado_aeat`", self.coverage())
        self.assertNotIn("`auditado`", self.coverage())

    def test_sin_fila_en_coverage_pide_wire(self) -> None:
        self.close("W2-GA-01")
        (self.root / iw.COVERAGE).write_text(coverage_text([]), encoding="utf-8")
        code, report = iw.integrate(self.root, ["W2-GA-01"])
        self.assertEqual(code, 1)
        self.assertTrue(any("wire_wave2" in problem for problem in report.problems))

    def test_un_fragmento_estatal_es_un_no_op_explicito(self) -> None:
        """`docs/wave4_backlog/` es su propia fuente de verdad: no se funde en la Oleada 2."""
        state = {
            "wave": "4",
            "tax": "IS",
            "identifier": "sociedades",
            "source_norm": "LIS_27_2014",
            "tickets": [
                {
                    "id": "W4-IS-01",
                    "wave": "4",
                    "module_name": "Lis_value_corrections",
                    "target_file": "src/lis/2026/lis_value_corrections.catala_en.md",
                    "test_file": "src/lis/tests/test_lis_value_corrections.catala_en.md",
                    "oracle_test_file": "src/lis/tests/test_lis_value_corrections_oracle.catala_en.md",
                }
            ],
        }
        directory = self.root / "docs" / "wave4_backlog"
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "sociedades.json").write_text(json.dumps(state), encoding="utf-8")

        code, report = iw.integrate(self.root, ["W4-IS-01"])
        self.assertEqual((code, report.no_op, report.problems), (0, ["W4-IS-01"], []))
        self.assertEqual(report.registered, [])
        self.assertEqual(self.aggregated(), [], "los tickets estatales no entran en la fusión")
        self.assertIn("`pendiente` |", self.coverage(), "tampoco se marca `auditado`")
        self.assertEqual(iw.integrate(self.root, ["W4-IS-01"], check=True)[0], 0)

    def test_el_cierre_de_un_fragmento_estatal_por_ccaa_es_un_no_op(self) -> None:
        state = {
            "wave": "5",
            "tax": "ISD",
            "identifier": "isd_donaciones",
            "source_norm": "ISD_29_1987",
            "tickets": [{"id": "W5-ISD-01", "wave": "5", "module_name": "Isd_transfer_and_taxable_event"}],
        }
        directory = self.root / "docs" / "wave5_backlog"
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "isd_donaciones.json").write_text(json.dumps(state), encoding="utf-8")
        code, report = iw.integrate(self.root, [], ccaa="isd_donaciones")
        self.assertEqual((code, report.no_op), (0, ["W5-ISD-01"]))
        self.assertEqual(self.aggregated(), [])

    def test_un_fragmento_que_no_existe_sigue_siendo_un_error(self) -> None:
        code, report = iw.integrate(self.root, [], ccaa="narnia")
        self.assertEqual(code, 1)
        self.assertTrue(any("narnia" in problem for problem in report.problems))

    def test_cli_exige_tickets_o_ccaa(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(iw.main(["--root", str(self.root)]), 2)
        self.close("W2-GA-02")
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(iw.main(["--root", str(self.root), "W2-GA-02"]), 0)
        self.assertIn("registrados: W2-GA-02", out.getvalue())


if __name__ == "__main__":
    unittest.main()
