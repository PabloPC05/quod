"""Prueba reproducible del piloto de mutation testing sobre `Lsc_legal_reserve`.

Corre `clerk` de verdad sobre un subconjunto determinista de mutantes del módulo representativo
—los tres del operador `comparador`, que es el que distingue una frontera fiscal de su vecina— y
comprueba tres cosas que solo se pueden comprobar ejecutando: que los tests del módulo **detectan**
los tres, que la puerta del fichero de excepciones queda en verde y que el módulo real del checkout
sigue byte a byte igual después del piloto.

Está desactivada por defecto porque necesita el devShell de Nix y una plaza de compilación
(`scripts/clerk_slot.sh`), y las suites de este repositorio se ejecutan en máquinas con varios
worktrees compilando a la vez. Se enciende a propósito:

    LD_LIBRARY_PATH= nix develop --command python3 -m unittest tests/mutation/test_pilot_lsc_legal_reserve.py

o, en una pasada completa (los 30 mutantes del módulo, unos 60 s):

    LD_LIBRARY_PATH= nix develop --command python3 scripts/mutation_test.py run \\
        --module Lsc_legal_reserve --jobs 2 --report /tmp/lsc_legal_reserve.json
"""

from __future__ import annotations

import hashlib
import os
import shutil
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import mutation_test  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
MODULE = "Lsc_legal_reserve"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


@unittest.skipUnless(
    os.environ.get("QUOD_MUTATION_PILOT") == "1",
    "piloto de mutación desactivado: exporta QUOD_MUTATION_PILOT=1 dentro del devShell de Nix",
)
class PilotTest(unittest.TestCase):
    def setUp(self) -> None:
        if shutil.which("nix") is None:
            self.skipTest("no hay `nix` en PATH: el piloto necesita el devShell del repositorio")
        self.module_file = mutation_test.resolve_module_file(ROOT, MODULE)

    def test_los_tests_del_modulo_detectan_los_comparadores(self) -> None:
        before = digest(self.module_file)
        report = mutation_test.run_mutation(ROOT, MODULE, operators=("comparador",), jobs=1)
        self.assertEqual(digest(self.module_file), before, "el piloto no debe tocar el módulo real")
        self.assertEqual(report["schema"], mutation_test.REPORT_SCHEMA)
        self.assertEqual(report["summary"]["mutants"], 3)
        self.assertEqual(
            [mutant["status"] for mutant in report["mutants"]],
            [mutation_test.STATUS_KILLED] * 3,
            report["mutants"],
        )
        self.assertEqual(report["summary"]["score"], 1.0)
        self.assertTrue(report["gate"]["ok"], report["gate"]["reasons"])
        self.assertEqual(report["gate"]["orphan_exceptions"], [])

    def test_el_informe_de_la_puerta_es_maquina_legible(self) -> None:
        report = mutation_test.run_mutation(
            ROOT, MODULE, operators=("comparador",), max_mutants=1, jobs=1
        )
        mutant = report["mutants"][0]
        for key in ("id", "operator", "file", "line", "column", "original", "replacement", "status"):
            self.assertIn(key, mutant)
        self.assertEqual(mutant["original"], ">=")
        self.assertEqual(mutant["replacement"], ">")
        self.assertTrue(mutant["failed_tests"], "un mutante detectado debe nombrar los casos que lo matan")
        self.assertTrue(mutant["detail"])


if __name__ == "__main__":
    unittest.main()
