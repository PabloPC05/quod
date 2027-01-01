#!/usr/bin/env python3
"""Tests del comprobador de contratos `produces` / `consumes` (scripts/check_contracts.py).

Se ejecutan sin dependencias externas:

    python3 -m unittest discover -s scripts/tests
    python3 scripts/tests/test_check_contracts.py
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
ROOT = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))

import check_contracts as cc  # noqa: E402

MODULE_FIXTURE = """\
> Module Modulo_de_prueba
> Using Otro_modulo

# Módulo de prueba

```catala-metadata
declaration scope Scope_de_prueba:
  input entrada_a content money
  internal intermedia content decimal
  output salida_b content Fiscal_types.FilingMode
  sub_scope scope Otro_modulo.Scope_ajeno
```

```catala
scope Scope_de_prueba:
  definition sub_scope.entrada equals entrada_a
  definition salida_b equals
    (output of Otro_modulo.Scope_ajeno with { -- entrada: entrada_a }).resultado
```
"""


class NormalizeTypeTest(unittest.TestCase):
    def test_quita_calificador_de_modulo(self) -> None:
        self.assertEqual(cc.normalize_type("Joint_filing.FamilyUnitModality"), "FamilyUnitModality")
        self.assertEqual(
            cc.normalize_type("list of Fiscal_math.ScaleBracket"), "list of ScaleBracket"
        )

    def test_quita_comentarios_y_compacta_espacios(self) -> None:
        self.assertEqual(cc.normalize_type("optional  of  date  # nota"), "optional of date")
        self.assertEqual(cc.normalize_type(" money "), "money")


class ParseModuleTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.path = Path(self._tmp.name) / "modulo_de_prueba.catala_en.md"
        self.path.write_text(MODULE_FIXTURE, encoding="utf-8")
        self.module = cc.parse_module(self.path)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_cabecera_y_using(self) -> None:
        self.assertIsNotNone(self.module)
        assert self.module is not None
        self.assertEqual(self.module.name, "Modulo_de_prueba")
        self.assertEqual(self.module.using, {"Otro_modulo"})

    def test_declaraciones_con_tipo_y_kind(self) -> None:
        assert self.module is not None
        scope = self.module.scopes["Scope_de_prueba"]
        self.assertEqual(scope.members["entrada_a"][0], "input")
        self.assertEqual(scope.members["entrada_a"][1], "money")
        self.assertEqual(scope.members["intermedia"][0], "internal")
        self.assertEqual(scope.members["salida_b"][0], "output")
        self.assertEqual(scope.members["salida_b"][1], "FilingMode")
        self.assertGreater(scope.members["entrada_a"][2], 0)

    def test_subscope_y_llamada_en_linea(self) -> None:
        assert self.module is not None
        scope = self.module.scopes["Scope_de_prueba"]
        self.assertEqual(scope.subscopes["sub_scope"][0], "Otro_modulo.Scope_ajeno")
        self.assertIn("Otro_modulo.Scope_ajeno", self.module.inline_calls)


class ReportTest(unittest.TestCase):
    def test_mismatch_registrado_no_bloquea(self) -> None:
        report = cc.Report()
        report.settle(
            "mismatch",
            "W1-00",
            "consumes A.b (money) ← W1-99 X.y",
            ["`A` no declara `b`"],
            "src/x.catala_en.md:1",
            "nota de prueba",
        )
        self.assertEqual(report.errors, [])
        self.assertEqual(len(report.mismatches), 1)
        self.assertIn("no declara", report.mismatches[0]["message"])
        self.assertIn("nota de prueba", report.mismatches[0]["message"])

    def test_error_sin_marcar_bloquea(self) -> None:
        report = cc.Report()
        report.settle(None, "W1-00", "produces A.b (money)", ["`A` no declara `b`"], None, None)
        self.assertEqual(len(report.errors), 1)
        self.assertEqual(report.mismatches, [])

    def test_entrada_marcada_sin_desajuste_se_lista(self) -> None:
        report = cc.Report()
        report.settle("mismatch", "W1-00", "consumes A.b (money)", [], None, "solo el nombre cambia")
        self.assertEqual(len(report.mismatches), 1)


PRODUCER_MODULE = """\
> Module Mod_estatal

```catala-metadata
declaration scope Liquidacion:
  output general_taxable_base content money
```
"""

CONSUMER_MODULE = """\
> Module Mod_autonomico

```catala-metadata
declaration scope Tramo_autonomico:
  input general_taxable_base content money
```
"""


def build_multiwave_repo(root: Path, *, wave1: list[dict], wave2: list[dict]) -> None:
    """Repo sintético con dos ficheros de contratos (solo para los tests)."""
    (root / "src" / "lirpf" / "2026").mkdir(parents=True, exist_ok=True)
    (root / "src" / "lirpf" / "2026" / "liquidacion.catala_en.md").write_text(
        PRODUCER_MODULE, encoding="utf-8"
    )
    (root / "src" / "ccaa" / "2026" / "galicia").mkdir(parents=True, exist_ok=True)
    (root / "src" / "ccaa" / "2026" / "galicia" / "tramo.catala_en.md").write_text(
        CONSUMER_MODULE, encoding="utf-8"
    )
    (root / "contracts").mkdir(parents=True, exist_ok=True)
    (root / "contracts" / "irpf_estatal.json").write_text(
        json.dumps({"tickets": wave1}), encoding="utf-8"
    )
    (root / "contracts" / "irpf_galicia.json").write_text(
        json.dumps({"tickets": wave2}), encoding="utf-8"
    )


def producer_ticket(*, ticket_id: str = "W1-01", **extra) -> dict:
    ticket = {
        "id": ticket_id,
        "module_name": "Mod_estatal",
        "produces": [{"scope": "Liquidacion", "name": "general_taxable_base", "type": "money"}],
        "consumes": [],
    }
    ticket.update(extra)
    return ticket


def consumer_ticket(*, ticket_id: str = "W2-01", **extra) -> dict:
    ticket = {
        "id": ticket_id,
        "module_name": "Mod_autonomico",
        "produces": [],
        "consumes": [
            {
                "scope": "Tramo_autonomico",
                "name": "general_taxable_base",
                "type": "money",
                "from": "W1-01",
                "from_scope": "Liquidacion",
                "from_name": "general_taxable_base",
            }
        ],
    }
    ticket.update(extra)
    return ticket


class MultiWaveTest(unittest.TestCase):
    """Los contratos se leen todos y cruzan de un fichero a otro."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_productor_de_otro_fichero_satisface_el_consumes(self) -> None:
        build_multiwave_repo(self.root, wave1=[producer_ticket()], wave2=[consumer_ticket()])
        report = cc.run(self.root)
        self.assertEqual([f"{e['ticket']}: {e['message']}" for e in report.errors], [])
        self.assertEqual(report.stats["files"], 2)
        self.assertEqual(report.stats["tickets"], 2)
        self.assertEqual((report.stats["produces"], report.stats["consumes"]), (1, 1))

    def test_consumes_de_un_ticket_que_no_existe_es_error(self) -> None:
        build_multiwave_repo(
            self.root,
            wave1=[producer_ticket()],
            wave2=[consumer_ticket(consumes=[dict(consumer_ticket()["consumes"][0], **{"from": "W9-99"})])],
        )
        report = cc.run(self.root)
        self.assertEqual(len(report.errors), 1)
        self.assertIn("W9-99", report.errors[0]["message"])

    def test_id_repetido_entre_ficheros_es_error(self) -> None:
        build_multiwave_repo(
            self.root, wave1=[producer_ticket()], wave2=[consumer_ticket(ticket_id="W1-01")]
        )
        report = cc.run(self.root)
        self.assertEqual(len(report.errors), 1)
        self.assertIn("ticket duplicado", report.errors[0]["message"])
        self.assertIn("irpf_galicia.json", report.errors[0]["message"])

    def test_sin_contratos_es_error(self) -> None:
        (self.root / "src").mkdir(parents=True, exist_ok=True)
        (self.root / "docs").mkdir(parents=True, exist_ok=True)
        report = cc.run(self.root)
        self.assertEqual(len(report.errors), 1)
        self.assertIn("contracts/*.json", report.errors[0]["message"])

    def test_main_devuelve_1_sin_contratos_y_0_con_el_repo_real(self) -> None:
        (self.root / "docs").mkdir(parents=True, exist_ok=True)
        self.assertEqual(cc.main(["--root", str(self.root)]), 1)
        self.assertEqual(cc.main([]), 0)


class ContratoPorDelanteDelCodigoTest(unittest.TestCase):
    """El módulo que aún no está implementado deja su contrato en `pending`."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def write(self, relative: str, payload: object) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

    def build(self) -> None:
        """Repo mínimo: un productor implementado y un consumidor implementado."""
        (self.root / "src" / "lirpf" / "2026").mkdir(parents=True, exist_ok=True)
        (self.root / "src" / "lirpf" / "2026" / "liquidacion.catala_en.md").write_text(
            PRODUCER_MODULE, encoding="utf-8"
        )
        (self.root / "src" / "ccaa" / "2026" / "galicia").mkdir(parents=True, exist_ok=True)
        (self.root / "src" / "ccaa" / "2026" / "galicia" / "tramo.catala_en.md").write_text(
            CONSUMER_MODULE, encoding="utf-8"
        )

    def fragment_ticket(self, **extra) -> dict:
        """Ticket de una oleada estatal: su módulo no existe en `src/`."""
        ticket = {
            "id": "W5-ISD-01",
            "module_name": "Mod_isd",
            "target_file": "src/isd/2026/isd_modulo.catala_en.md",
            "produces": [{"scope": "Liquidacion", "name": "general_taxable_base", "type": "money"}],
            "consumes": [],
        }
        ticket.update(extra)
        return ticket

    def test_el_modulo_sin_implementar_queda_pending(self) -> None:
        self.build()
        self.write("contracts/irpf_estatal.json", {"tickets": [producer_ticket()]})
        self.write(
            "contracts/isd_donaciones.json",
            {"wave": "5", "identifier": "isd_donaciones", "tickets": [self.fragment_ticket()]},
        )
        report = cc.run(self.root)
        self.assertEqual(report.errors, [])
        self.assertEqual(len(report.pending), 1, report.pending)
        self.assertIn("aún no está implementado", report.pending[0]["message"])

    def test_el_contrato_de_una_enmienda_se_comprueba(self) -> None:
        self.build()
        self.write("contracts/irpf_estatal.json", {"tickets": [producer_ticket()]})
        self.write(
            "contracts/enmienda.json",
            {
                "wave": "1",
                "tickets": [
                    producer_ticket(
                        ticket_id="B0-A",
                        produces=[{"scope": "Liquidacion", "name": "inexistente", "type": "money"}],
                    )
                ],
            },
        )
        report = cc.run(self.root)
        self.assertEqual(len(report.errors), 1, report.errors)
        self.assertIn("B0-A", report.errors[0]["ticket"])
        self.assertIn("no declara `inexistente`", report.errors[0]["message"])


class BacklogContratosTest(unittest.TestCase):
    """Guardas sobre los ficheros reales: forma del contrato y coherencia con el código."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.tickets = [t for _name, data in cc.load_contracts() for t in data["tickets"]]

    def test_todo_ticket_con_modulo_declara_las_dos_listas(self) -> None:
        for ticket in self.tickets:
            if not ticket.get("module_name"):
                continue
            with self.subTest(ticket=ticket["id"]):
                self.assertIsInstance(ticket.get("produces"), list)
                self.assertIsInstance(ticket.get("consumes"), list)

    def test_status_solo_admite_mismatch_o_pending(self) -> None:
        for ticket in self.tickets:
            for key in ("produces", "consumes"):
                for entry in ticket.get(key) or []:
                    status = entry.get("status")
                    if status is None:
                        continue
                    with self.subTest(ticket=ticket["id"], entry=entry.get("name")):
                        self.assertIn(status, cc.MARKED_STATUSES)
                        # Un `mismatch` es un hueco concreto y siempre lleva nota que lo explica;
                        # un `pending` puede ser solo un módulo aún no fusionado en main.
                        if status == "mismatch":
                            self.assertTrue(entry.get("note"), "un mismatch debe llevar note")

    def test_consumes_tiene_las_claves_obligatorias(self) -> None:
        for ticket in self.tickets:
            for entry in ticket.get("consumes") or []:
                # Quien cita a un productor dice de qué scope y, salvo por sub-scope, de qué salida.
                keys = ["scope", "name", "type", "from"]
                if entry.get("from") is not None:
                    keys += ["from_scope"] if entry.get("via") == "subscope" else ["from_scope", "from_name"]
                with self.subTest(ticket=ticket["id"], entry=entry.get("name")):
                    for key in keys:
                        self.assertIn(key, entry)

    def test_comprobador_en_verde(self) -> None:
        report = cc.run()
        self.assertEqual(
            [f"{e['ticket']}: {e['message']}" for e in report.errors],
            [],
            "check_contracts.py no debe tener errores sin registrar",
        )
        self.assertGreater(report.stats["produces"], 0)
        self.assertGreater(report.stats["consumes"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
