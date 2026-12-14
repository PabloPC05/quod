"""Pruebas de extremo a extremo del piloto `scripts/verify_symbolic.py` contra Catala 1.3.2.

Necesitan el `catala` del devShell (`LD_LIBRARY_PATH= nix develop --command python3 -m pytest
tests/symbolic -q`). Si no está en PATH, se saltan; `QUOD_SYMBOLIC_REQUIRE_CATALA=1` convierte el
salto en fallo, igual que `QUOD_FUZZ_REQUIRE_TARGET` en `tests/fuzzing/`.

Cada fixture de `tests/symbolic/fixtures/` inyecta un defecto concreto y el test comprueba las dos
mitades del contrato: el hallazgo simbólico (condición, etiquetas, posición) y su reproducción en
el runtime real. El control negativo (`clean_control.catala_en.md`) falla si el piloto inventa
cualquier hallazgo.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import shutil
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import verify_symbolic as vs  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures"
CATALA = shutil.which("catala")
REQUIRE_CATALA = os.environ.get("QUOD_SYMBOLIC_REQUIRE_CATALA") == "1"


def needs_catala(test):
    if CATALA:
        return test
    if REQUIRE_CATALA:

        def failing(self) -> None:
            self.fail("QUOD_SYMBOLIC_REQUIRE_CATALA=1 y `catala` no está en PATH")

        failing.__name__ = test.__name__
        return failing
    return unittest.skip("`catala` no está en PATH: ejecuta dentro del devShell")(test)


class PilotCase(unittest.TestCase):
    maxDiff = None

    def analyze(self, fixture: str, scope: str, invariants: list[str] | None = None) -> list:
        toolchain = vs.CatalaToolchain(include_dirs=[FIXTURES])
        return vs.analyze_scope(
            toolchain, FIXTURES / fixture, scope, None, invariants or [], 4
        )

    def run_main(self, *args: str) -> tuple[int, str]:
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(io.StringIO()):
            code = vs.main(list(args))
        return code, buffer.getvalue()


class SiblingLabelsTest(PilotCase):
    """Hermanos con etiquetas distintas: comparten prioridad y su solape es un conflicto real.

    Es la semántica que un recorrido en post-orden no puede representar: colocaba una hermana por
    encima de la otra, se comía el conflicto y podía declarar inalcanzable una regla viva.
    """

    @needs_catala
    def test_conflicto_entre_hermanas_de_etiquetas_distintas(self) -> None:
        findings = self.analyze(
            "labeled_siblings_conflict.catala_en.md", "Labeled_siblings_conflict"
        )
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual(len(conflicts), 1)
        conflict = conflicts[0]
        # El orden de los hermanos en el JSON del compilador no sigue el del fuente.
        self.assertEqual(set(conflict.labels), {"over_50_rule", "over_60_rule"})
        self.assertEqual(conflict.status, "reproduced")
        self.assertEqual(conflict.runtime["outcome"], "conflict")
        self.assertEqual(conflict.witness, {"completed_age": 60})
        self.assertFalse(any(finding.kind == "unreachable" for finding in findings))

    @needs_catala
    def test_hermanas_disjuntas_no_producen_hallazgos(self) -> None:
        findings = self.analyze(
            "labeled_siblings_disjoint.catala_en.md", "Labeled_siblings_disjoint"
        )
        self.assertEqual(findings, [])

    @needs_catala
    def test_el_descendiente_no_tapa_a_la_hermana_de_su_padre(self) -> None:
        findings = self.analyze(
            "branch_with_descendant.catala_en.md", "Branch_with_descendant"
        )
        self.assertEqual(findings, [])

    @needs_catala
    def test_el_runtime_confirma_la_prioridad_por_profundidad(self) -> None:
        """Con el padre y la hermana ciertas y el descendiente cierto, gana el descendiente."""
        toolchain = vs.CatalaToolchain(include_dirs=[FIXTURES])
        result = toolchain.interpret(
            FIXTURES / "branch_with_descendant.catala_en.md",
            "Branch_with_descendant",
            {"completed_age": 70, "disability_level": "None"},
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["deduction"], "4000.00")


class ConflictTest(PilotCase):
    @needs_catala
    def test_conflicto_reproducido_por_el_runtime(self) -> None:
        findings = self.analyze("conflict_siblings.catala_en.md", "Disability_deduction")
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual(len(conflicts), 1)
        conflict = conflicts[0]
        self.assertEqual(conflict.status, "reproduced")
        self.assertEqual(conflict.runtime["outcome"], "conflict")
        self.assertEqual(conflict.witness, {"completed_age": 65, "disability_level": "AtLeast65"})
        self.assertEqual(conflict.condition.render(), "(completed_age >= 65) and (disability_level = AtLeast65)")
        self.assertEqual(conflict.labels, ("exception_to_base", "exception_to_base"))
        self.assertEqual([line for _, line in conflict.positions], [19, 21])

    @needs_catala
    def test_salida_humana_y_codigo_de_salida(self) -> None:
        code, output = self.run_main(
            str(FIXTURES / "conflict_siblings.catala_en.md"), "--scope", "Disability_deduction"
        )
        self.assertEqual(code, vs.EXIT_FINDINGS)
        self.assertIn("CONFLICT [reproduced] Disability_deduction.deduction", output)
        self.assertIn("runtime: conflict", output)


class InternalConflictTest(PilotCase):
    """El conflicto depende de una variable interna: el testigo hay que buscarlo ejecutando."""

    @needs_catala
    def test_conflicto_con_variable_interna(self) -> None:
        findings = self.analyze("internal_conflict.catala_en.md", "Internal_conflict")
        self.assertTrue(any(finding.kind == "compiler_conflict" for finding in findings))
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual(len(conflicts), 1)
        self.assertEqual(conflicts[0].status, "reproduced")
        self.assertEqual(conflicts[0].runtime["outcome"], "conflict")
        self.assertEqual(
            conflicts[0].witness, {"first_condition": True, "second_condition": True}
        )


class GapTest(PilotCase):
    @needs_catala
    def test_hueco_reproducido(self) -> None:
        findings = self.analyze("gap_conditional.catala_en.md", "Conditional_only")
        gaps = [finding for finding in findings if finding.kind == "gap"]
        self.assertEqual(len(gaps), 1)
        self.assertEqual(gaps[0].status, "reproduced")
        self.assertEqual(gaps[0].runtime["outcome"], "gap")
        self.assertEqual(gaps[0].witness, {"completed_age": 64})
        self.assertEqual(gaps[0].condition.render(), "not (completed_age >= 65)")


class UnreachableTest(PilotCase):
    @needs_catala
    def test_regla_tapada(self) -> None:
        findings = self.analyze("unreachable_rules.catala_en.md", "Shadowed")
        unreachable = [finding for finding in findings if finding.kind == "unreachable"]
        self.assertEqual(len(unreachable), 1)
        self.assertEqual(unreachable[0].status, "unsat")
        self.assertEqual(unreachable[0].condition.render(), "false")
        self.assertEqual([line for _, line in unreachable[0].positions], [16])
        self.assertTrue(any(finding.kind == "dead_level" for finding in findings))

    @needs_catala
    def test_condicion_imposible(self) -> None:
        findings = self.analyze("unreachable_rules.catala_en.md", "Impossible")
        unreachable = [finding for finding in findings if finding.kind == "unreachable"]
        self.assertEqual(len(unreachable), 1)
        self.assertEqual(
            unreachable[0].condition.render(),
            "(completed_age > 100) and (completed_age < 50)",
        )
        # Ni conflicto ni hueco: la base es incondicional.
        self.assertFalse(any(finding.kind in {"conflict", "gap"} for finding in findings))


class NegativeControlTest(PilotCase):
    @needs_catala
    def test_no_inventa_hallazgos(self) -> None:
        findings = self.analyze("clean_control.catala_en.md", "Disjoint_siblings")
        self.assertEqual(findings, [])

    @needs_catala
    def test_codigo_de_salida_cero(self) -> None:
        code, output = self.run_main(
            str(FIXTURES / "clean_control.catala_en.md"), "--scope", "Disjoint_siblings"
        )
        self.assertEqual(code, vs.EXIT_OK)
        self.assertIn("sin hallazgos", output)


class UnsupportedTest(PilotCase):
    @needs_catala
    def test_condicion_fuera_del_fragmento(self) -> None:
        findings = self.analyze("unsupported_condition.catala_en.md", "List_condition")
        self.assertTrue(any(finding.kind == "unsupported" for finding in findings))
        self.assertFalse(any(finding.kind in {"conflict", "gap"} for finding in findings))

    @needs_catala
    def test_strict_falla_con_desconocidos(self) -> None:
        base = [str(FIXTURES / "unsupported_condition.catala_en.md"), "--scope", "List_condition"]
        self.assertEqual(self.run_main(*base)[0], vs.EXIT_OK)
        self.assertEqual(self.run_main("--strict", *base)[0], vs.EXIT_FINDINGS)


class InvariantTest(PilotCase):
    @needs_catala
    def test_invariante_violado_con_testigo(self) -> None:
        findings = self.analyze(
            "invariants.catala_en.md", "Unflored", ["Unflored: total >= $0"]
        )
        violations = [finding for finding in findings if finding.kind == "invariant_violation"]
        self.assertEqual(len(violations), 1)
        self.assertEqual(violations[0].status, "reproduced")
        self.assertEqual(violations[0].witness, {"taxable_base": -1})
        self.assertEqual(violations[0].runtime["output"], {"total": "-1.00"})

    @needs_catala
    def test_invariante_sin_violacion_no_es_una_demostracion(self) -> None:
        findings = self.analyze("invariants.catala_en.md", "Flored", ["Flored: total >= $0"])
        aserciones = [finding for finding in findings if finding.kind == "invariant_ok"]
        self.assertEqual(len(aserciones), 1)
        self.assertEqual(aserciones[0].status, "no_violation_found")
        self.assertIn("no es una demostración", aserciones[0].note)


class JsonReportTest(PilotCase):
    @needs_catala
    def test_informe_json_parseable(self) -> None:
        code, output = self.run_main(
            str(FIXTURES / "conflict_siblings.catala_en.md"),
            "--scope",
            "Disability_deduction",
            "--json",
        )
        self.assertEqual(code, vs.EXIT_FINDINGS)
        payload = json.loads(output)
        kinds = {finding["kind"] for finding in payload["findings"]}
        self.assertIn("conflict", kinds)
        conflict = next(f for f in payload["findings"] if f["kind"] == "conflict")
        self.assertEqual(conflict["runtime"]["outcome"], "conflict")
        self.assertTrue(conflict["positions"][0]["file"].startswith("tests/symbolic/fixtures/"))


class ToolErrorTest(unittest.TestCase):
    def test_sin_binario_es_error_de_herramienta(self) -> None:
        code, _ = (None, None)
        buffer = io.StringIO()
        with contextlib.redirect_stderr(buffer):
            code = vs.main(
                [
                    str(FIXTURES / "clean_control.catala_en.md"),
                    "--scope",
                    "Disjoint_siblings",
                    "--catala",
                    "/nonexistent/catala",
                ]
            )
        self.assertEqual(code, vs.EXIT_TOOL_ERROR)
        self.assertIn("verify_symbolic", buffer.getvalue())


class RealModuleTest(PilotCase):
    """El piloto también tiene que leer los módulos de `src/`, no solo las fixtures."""

    MODULE = REPO_ROOT / "src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md"
    SCOPE = "MadridGrossTax"

    @needs_catala
    def test_interfaz_y_arbol_del_modulo_real(self) -> None:
        if not self.MODULE.is_file():
            self.skipTest(f"no está {self.MODULE}")
        toolchain = vs.CatalaToolchain()
        interface = toolchain.interface(self.MODULE, self.SCOPE)
        self.assertGreaterEqual(len(interface.inputs), 6)
        self.assertTrue(interface.is_input("general_taxable_base"))
        tree = toolchain.exceptions(self.MODULE, self.SCOPE, "minimum_in_general_base")
        self.assertIsNotNone(tree)
        levels = vs.flatten_levels(tree["trees"], "minimum_in_general_base")
        self.assertGreaterEqual(len(levels), 1)

    @needs_catala
    def test_modulo_real_sin_hallazgos_bloqueantes(self) -> None:
        if not self.MODULE.is_file():
            self.skipTest(f"no está {self.MODULE}")
        toolchain = vs.CatalaToolchain()
        findings = vs.analyze_scope(toolchain, self.MODULE, self.SCOPE, None, [], 2)
        blocking = [
            finding
            for finding in findings
            if finding.kind in {"conflict", "gap", "unreachable", "dead_level", "undefined_variable"}
        ]
        self.assertEqual(blocking, [])


if __name__ == "__main__":
    unittest.main()
