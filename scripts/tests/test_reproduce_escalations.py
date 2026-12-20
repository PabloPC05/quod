"""Tests de `scripts/reproduce_escalations.py` (receta de reproducción de escalados).

Lo que se prueba es la parte que no necesita `clerk` ni un worktree: la validación del
manifiesto, el parseo de la salida de `clerk test` —los dos backends dicen cosas distintas— y
la comparación con las cifras declaradas. Los comandos se componen aquí, pero no se ejecutan.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import reproduce_escalations as repro  # noqa: E402

# Resumen real de `clerk test … --backend python` (W5-IP-04): el artefacto aborta en el primer
# `assert`, así que «fallidos» incluye los casos que no se ejecutaron.
PYTHON_FAILED = """
[ERROR] At src/ip/tests/test_ip_business_and_shareholding_exemption_oracle.catala_en.md:1473.3-1473.54: this assertion doesn't hold
┏━━━━━━━━━━━━━━━━━━━━━━━━━  TESTS FAILED  ━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                     FAILED     PASSED      TOTAL      RATIO     ┃
┃   Python                 2         34         36       94 %     ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
"""

# Resumen real del intérprete (W2-BI-08): cada scope de test se evalúa por separado, así que
# «fallidos» es el número de casos divergentes y vienen con su nombre.
INTERPRET_FAILED = """
__ src/ccaa/tests/test_bizkaia_savings_capital_income_oracle.catala_en.md: 30 / 34 tests passed
■ scope Test_Oracle_Bizkaia_W2BI08_Ordinary_Expenses_And_Deterioration failed
src/ccaa/tests/test_bizkaia_savings_capital_income_oracle.catala_en.md:178.4-53 Assertion failed: $1,000.00 ≠ $750.00
■ scope Test_Oracle_Bizkaia_W2BI08_Ordinary_Expenses_Equal_Gross failed
┏━━━━━━━━━━━━━━━━━━━━━━━━━  TESTS FAILED  ━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                     FAILED     PASSED      TOTAL      RATIO     ┃
┃   Interpreted            4         30         34       88 %     ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
"""

VALID = {
    "base": "a696b15585cff7be2bad0545780f8ec2af1a7b83",
    "tickets": [
        {
            "id": "W5-IP-04",
            "task": "W5-IP-04:oracle",
            "kind": "patch",
            "patch": "patches/qnext19-tests/W5-IP-04.patch",
            "files": ["src/ip/tests/test_ip_business_and_shareholding_exemption_oracle.catala_en.md"],
            "expect": {
                "python": {"failed": 2, "passed": 34, "total": 36},
                "interpreted": {"failed": 2, "passed": 34, "total": 36},
            },
        },
        {
            "id": "W4-SS-04",
            "task": "W4-SS-04:oracle",
            "kind": "branches",
            "coder": "dev/wave-2c/W4-SS-04/coder",
            "oracle": "dev/wave-2c/W4-SS-04/oracle",
            "checkout": ["src/lgss/tests/test_ss_reta_contribution_oracle.catala_en.md"],
            "files": ["src/lgss/tests/test_ss_reta_contribution_oracle.catala_en.md"],
            "expect": {"python": {"failed": 7, "passed": 44, "total": 51}},
        },
        {
            "id": "W4-SS-07",
            "task": "W4-SS-07:oracle",
            "kind": "branches",
            "coder": "dev/wave-2c/W4-SS-07/coder",
            "files": ["src/lgss/tests/test_ss_autonomo_societario_oracle.catala_en.md"],
            "merge_blocked": "la rama del Coder no fusiona con la copia",
        },
    ],
}


class ManifestTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def manifest(self, payload: object) -> repro.Manifest:
        path = self.root / "reproduce.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        return repro.load_manifest(path)

    def test_lee_base_tickets_y_cifras(self) -> None:
        manifest = self.manifest(VALID)
        self.assertEqual(manifest.base, VALID["base"])
        self.assertEqual([ticket.id for ticket in manifest.tickets], ["W5-IP-04", "W4-SS-04", "W4-SS-07"])
        ip = manifest.tickets[0]
        self.assertEqual(ip.files, tuple(VALID["tickets"][0]["files"]))
        self.assertEqual(ip.expect["interpreted"]["failed"], 2)
        self.assertTrue(ip.needs_clerk)

    def test_un_ticket_bloqueado_no_necesita_cifras(self) -> None:
        manifest = self.manifest(VALID)
        bloqueado = manifest.tickets[2]
        self.assertTrue(bloqueado.merge_blocked)
        self.assertEqual(bloqueado.expect, {})
        self.assertFalse(bloqueado.needs_clerk, "no medirlo es lo correcto: no fusiona")

    def test_sin_base_falla(self) -> None:
        payload = dict(VALID)
        payload.pop("base")
        with self.assertRaises(repro.ManifestError):
            self.manifest(payload)

    def test_un_ticket_sin_ficheros_falla(self) -> None:
        payload = json.loads(json.dumps(VALID))
        payload["tickets"][0]["files"] = []
        with self.assertRaises(repro.ManifestError):
            self.manifest(payload)

    def test_un_kind_desconocido_falla(self) -> None:
        payload = json.loads(json.dumps(VALID))
        payload["tickets"][0]["kind"] = "parche"
        with self.assertRaises(repro.ManifestError):
            self.manifest(payload)

    def test_un_parche_sin_ruta_falla(self) -> None:
        payload = json.loads(json.dumps(VALID))
        payload["tickets"][0].pop("patch")
        with self.assertRaises(repro.ManifestError):
            self.manifest(payload)

    def test_unas_ramas_sin_coder_fallan(self) -> None:
        payload = json.loads(json.dumps(VALID))
        payload["tickets"][1].pop("coder")
        with self.assertRaises(repro.ManifestError):
            self.manifest(payload)

    def test_cifras_incompletas_fallan(self) -> None:
        payload = json.loads(json.dumps(VALID))
        payload["tickets"][0]["expect"]["python"].pop("total")
        with self.assertRaises(repro.ManifestError):
            self.manifest(payload)

    def test_tickets_repetidos_fallan(self) -> None:
        payload = json.loads(json.dumps(VALID))
        payload["tickets"].append(json.loads(json.dumps(payload["tickets"][0])))
        with self.assertRaises(repro.ManifestError):
            self.manifest(payload)


class ParseTest(unittest.TestCase):
    def test_la_puerta_de_python_cuenta_los_no_ejecutados_como_fallidos(self) -> None:
        measures = repro.parse_measures(PYTHON_FAILED)
        self.assertEqual(measures["python"]["failed"], 2)
        self.assertEqual(measures["python"]["passed"], 34)
        self.assertEqual(measures["python"]["total"], 36)
        self.assertEqual(measures["python"]["failed_scopes"], [])
        self.assertNotIn(repro.INTERPRET_LABEL, measures)

    def test_el_interprete_da_los_casos_divergentes_con_su_nombre(self) -> None:
        measures = repro.parse_measures(INTERPRET_FAILED)
        row = measures[repro.INTERPRET_LABEL]
        self.assertEqual((row["failed"], row["passed"], row["total"]), (4, 30, 34))
        self.assertEqual(
            row["failed_scopes"],
            [
                "Test_Oracle_Bizkaia_W2BI08_Ordinary_Expenses_And_Deterioration",
                "Test_Oracle_Bizkaia_W2BI08_Ordinary_Expenses_Equal_Gross",
            ],
        )
        self.assertEqual(len(row["failed_assertions"]), 1)
        self.assertEqual(
            row["failed_assertions"][0]["location"],
            "src/ccaa/tests/test_bizkaia_savings_capital_income_oracle.catala_en.md:178",
        )
        self.assertIn("$1,000.00", row["failed_assertions"][0]["message"])

    def test_una_salida_sin_cuadro_no_inventa_cifras(self) -> None:
        self.assertEqual(repro.parse_measures("clerk: error de compilación"), {})


class CompareTest(unittest.TestCase):
    def test_las_cifras_que_cuadran_no_dan_motivo(self) -> None:
        self.assertEqual(
            repro.compare({"failed": 2, "passed": 34, "total": 36}, {"failed": 2, "passed": 34, "total": 36}),
            [],
        )

    def test_sin_resumen_es_un_motivo(self) -> None:
        self.assertEqual(
            repro.compare(None, {"failed": 2, "passed": 34, "total": 36}),
            ["sin resumen de `clerk test`: la puerta no ha corrido"],
        )

    def test_una_cifra_distinta_nombra_la_clave(self) -> None:
        problems = repro.compare(
            {"failed": 31, "passed": 3, "total": 36}, {"failed": 2, "passed": 34, "total": 36}
        )
        self.assertEqual(
            problems,
            ["failed: esperado 2, medido 31", "passed: esperado 34, medido 3"],
        )


class CommandTest(unittest.TestCase):
    def test_usa_las_plazas_de_compilacion_si_existen(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "scripts").mkdir()
            slot = root / "scripts" / "clerk_slot.sh"
            slot.write_text("#!/bin/sh\n", encoding="utf-8")
            argv = repro.clerk_command(("src/ip/tests/x.catala_en.md",), "python", root)
            self.assertEqual(argv[0], str(slot))
            self.assertEqual(argv[1:4], ["clerk", "test", "src/ip/tests/x.catala_en.md"])
            self.assertEqual(argv[-2:], ["--backend", "python"])

    def test_sin_plazas_llama_a_clerk(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            argv = repro.clerk_command(("a.catala_en.md",), "interpret", Path(tmp))
            self.assertEqual(argv, ["clerk", "test", "a.catala_en.md", "--backend", "interpret"])


class RenderTest(unittest.TestCase):
    def test_un_ticket_bloqueado_se_informa_sin_cifras(self) -> None:
        texto = repro.render({"id": "W4-SS-07", "task": "W4-SS-07:oracle", "blocked": "no fusiona"})
        self.assertIn("no reproducible: no fusiona", texto)

    def test_un_ticket_medido_lleva_sus_casos_divergentes(self) -> None:
        report = {
            "id": "W2-BI-08",
            "task": "W2-BI-08:oracle",
            "measures": {
                "interpret": {
                    "failed": 4,
                    "passed": 30,
                    "total": 34,
                    "exit_code": 1,
                    "failed_scopes": ["Test_A", "Test_B"],
                }
            },
            "problems": {"interpret": []},
        }
        texto = repro.render(report)
        self.assertIn("casos_divergentes=2", texto)
        self.assertIn("· Test_A", texto)
        self.assertNotIn("NO CUADRA", texto)

    def test_una_cifra_que_no_cuadra_sale_en_el_informe(self) -> None:
        report = {
            "id": "W5-IP-04",
            "task": "W5-IP-04:oracle",
            "measures": {},
            "problems": {"python": ["failed: esperado 2, medido 31"]},
        }
        self.assertEqual(repro.failures(report), ["python: failed: esperado 2, medido 31"])
        self.assertIn("NO CUADRA", repro.render(report))


if __name__ == "__main__":
    unittest.main()
