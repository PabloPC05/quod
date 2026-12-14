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
        # La regla tapada es la base (línea 16), no la excepción que la tapa.
        self.assertEqual([line for _, line in unreachable[0].positions], [16])
        self.assertEqual(unreachable[0].labels, ("base",))
        self.assertIn("tapada por su descendencia", unreachable[0].detail)
        # Un nodo tapado no es un nodo muerto: su condición sí se cumple.
        self.assertFalse(any(finding.kind == "dead_level" for finding in findings))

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


class CrossBranchConflictTest(PilotCase):
    """El choque entre ramas de **profundidad distinta**, que el agrupado por profundidad no veía.

    La condición del padre (`adult_rule`, profundidad 1) es disjunta de la de su hermana
    (`minor_rule`, profundidad 1), así que el agrupado por profundidad no tenía ningún par que
    comparar en el nivel 1 y veía el nivel 2 por encima: cero hallazgos. El runtime, en cambio,
    levanta un conflicto en cuanto la condición del descendiente (`senior_disabled_rule`,
    profundidad 2) y la de la hermana de su padre se cumplen a la vez.
    """

    @needs_catala
    def test_conflicto_entre_ramas_de_profundidad_distinta(self) -> None:
        findings = self.analyze("descendant_vs_sibling.catala_en.md", "Descendant_vs_sibling")
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual(len(conflicts), 1)
        conflict = conflicts[0]
        self.assertEqual(set(conflict.labels), {"senior_disabled_rule", "minor_rule"})
        self.assertEqual(conflict.status, "reproduced")
        self.assertEqual(conflict.runtime["outcome"], "conflict")
        self.assertEqual(conflict.witness, {"completed_age": 17, "disability_level": "AtLeast65"})
        self.assertEqual(
            conflict.condition.render(),
            "(completed_age < 18) and (disability_level = AtLeast65)",
        )

    @needs_catala
    def test_no_declara_inalcanzable_la_hermana_de_la_rama(self) -> None:
        findings = self.analyze("descendant_vs_sibling.catala_en.md", "Descendant_vs_sibling")
        unreachable = [finding for finding in findings if finding.kind == "unreachable"]
        for finding in unreachable:
            self.assertNotIn("minor_rule", finding.labels)
            self.assertNotIn("senior_disabled_rule", finding.labels)

    @needs_catala
    def test_el_runtime_confirma_el_descendiente_y_el_control_negativo(self) -> None:
        """Control negativo: sin solape entre ramas el runtime devuelve valor, no conflicto."""
        toolchain = vs.CatalaToolchain(include_dirs=[FIXTURES])
        cases = {
            (30, "AtLeast65"): "4000.00",  # el descendiente tapa a su padre
            (30, "None"): "2000.00",  # solo el padre
            (10, "None"): "3000.00",  # solo la hermana del padre
        }
        for (age, level), expected in cases.items():
            with self.subTest(age=age, level=level):
                result = toolchain.interpret(
                    FIXTURES / "descendant_vs_sibling.catala_en.md",
                    "Descendant_vs_sibling",
                    {"completed_age": age, "disability_level": level},
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout)["deduction"], expected)


class MultipleRootsTest(PilotCase):
    """Dos raíces independientes son incomparables: choque si las dos se cumplen, no «unknown»."""

    @needs_catala
    def test_conflicto_y_hueco_reproducidos(self) -> None:
        findings = self.analyze("multiple_roots.catala_en.md", "Multiple_roots")
        kinds = sorted((finding.kind, finding.status) for finding in findings)
        self.assertEqual(kinds, [("conflict", "reproduced"), ("gap", "reproduced")])
        conflict = next(f for f in findings if f.kind == "conflict")
        self.assertEqual(set(conflict.labels), {"contributory_rule", "pensioner_rule"})
        self.assertEqual(conflict.witness, {"completed_age": 60})

    @needs_catala
    def test_el_runtime_confirma_las_tres_situaciones(self) -> None:
        toolchain = vs.CatalaToolchain(include_dirs=[FIXTURES])
        path = FIXTURES / "multiple_roots.catala_en.md"
        only_first = toolchain.interpret(path, "Multiple_roots", {"completed_age": 30})
        self.assertEqual(only_first.returncode, 0, only_first.stderr)
        self.assertEqual(json.loads(only_first.stdout)["deduction"], "1000.00")
        both = toolchain.interpret(path, "Multiple_roots", {"completed_age": 70})
        self.assertIn("conflict between multiple valid consequences", both.stderr)
        none = toolchain.interpret(path, "Multiple_roots", {"completed_age": 10})
        self.assertIn("no applicable rule to define this variable", none.stderr)


class EnumMatchTest(PilotCase):
    """`match` sobre enumeración cerrada: se decide, y el `match` sobre `optional` se declara."""

    @needs_catala
    def test_match_traducido_y_conflicto_reproducido(self) -> None:
        findings = self.analyze("enum_match.catala_en.md", "Enum_match")
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual(len(conflicts), 1)
        conflict = conflicts[0]
        self.assertEqual(conflict.status, "reproduced")
        self.assertEqual(set(conflict.labels), {"senior_or_young_rule", "over_60_rule"})
        self.assertEqual(conflict.witness, {"completed_age": 60, "level": "AtLeast65"})
        # La condición del match está traducida a una disyunción de igualdades, no a `unknown`.
        self.assertIn("level = AtLeast65", conflict.condition.render())
        self.assertIn("level = AtLeast33", conflict.condition.render())

    @needs_catala
    def test_condicion_fuera_del_fragmento_por_match_optional(self) -> None:
        findings = self.analyze("enum_match.catala_en.md", "Enum_match_optional")
        unsupported = [finding for finding in findings if finding.kind == "unsupported"]
        self.assertEqual(len(unsupported), 1)
        self.assertEqual(unsupported[0].status, "unknown")
        self.assertIn("optional", unsupported[0].detail)
        self.assertEqual([line for _, line in unsupported[0].positions], [40])
        self.assertFalse(any(finding.kind in {"conflict", "gap"} for finding in findings))

    @needs_catala
    def test_strict_falla_con_el_limite(self) -> None:
        base = [
            str(FIXTURES / "enum_match.catala_en.md"),
            "--scope",
            "Enum_match_optional",
        ]
        self.assertEqual(self.run_main(*base)[0], vs.EXIT_OK)
        self.assertEqual(self.run_main("--strict", *base)[0], vs.EXIT_FINDINGS)


class StructFieldTest(PilotCase):
    """Acceso a campos de una estructura: dominio del esquema y testigo anidado en el JSON."""

    @needs_catala
    def test_conflicto_con_testigo_anidado(self) -> None:
        findings = self.analyze("struct_field.catala_en.md", "Struct_field")
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual(len(conflicts), 1)
        conflict = conflicts[0]
        self.assertEqual(conflict.status, "reproduced")
        self.assertEqual(conflict.runtime["outcome"], "conflict")
        self.assertEqual(
            conflict.witness,
            {"situation": {"special_category": True, "months_meeting_requirements": 12}},
        )
        self.assertEqual(
            set(conflict.labels), {"special_rule", "full_year_rule"}
        )

    @needs_catala
    def test_limite_de_number_of_queda_visible(self) -> None:
        findings = self.analyze("struct_field.catala_en.md", "Struct_field_limit")
        unsupported = [finding for finding in findings if finding.kind == "unsupported"]
        self.assertEqual(len(unsupported), 1)
        self.assertEqual(unsupported[0].status, "unknown")
        self.assertIn("length", unsupported[0].detail)


class InternalHypothesisTest(PilotCase):
    """Un testigo sobre variables internas **dependientes** no es un conflicto: es una hipótesis."""

    @needs_catala
    def test_testigo_inviable_no_es_conflicto_real(self) -> None:
        findings = self.analyze("internal_hypothesis.catala_en.md", "Internal_hypothesis")
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual(len(conflicts), 1)
        conflict = conflicts[0]
        self.assertEqual(conflict.status, "hypothesis")
        self.assertEqual(vs.guarantee_of(conflict), "hypothesis")
        self.assertIn("first_rule_applies", conflict.note)
        self.assertIn("second_rule_applies", conflict.note)
        self.assertEqual(conflict.runtime["outcome"], "not_reproduced")

    @needs_catala
    def test_el_runtime_no_conflicta_con_ninguna_entrada(self) -> None:
        """Control negativo: las dos internas son mutuamente excluyentes, así que no chocan."""
        toolchain = vs.CatalaToolchain(include_dirs=[FIXTURES])
        path = FIXTURES / "internal_hypothesis.catala_en.md"
        base = {
            "dependent": False,
            "disabled": False,
            "large_family": False,
            "rural": False,
            "single_parent": False,
        }
        for tenant, landlord, expected in ((True, False, "1000.00"), (False, True, "2000.00"), (True, True, "0.00"), (False, False, "0.00")):
            with self.subTest(tenant=tenant, landlord=landlord):
                result = toolchain.interpret(
                    path,
                    "Internal_hypothesis",
                    {**base, "tenant": tenant, "landlord": landlord},
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout)["deduction"], expected)

    @needs_catala
    def test_hipotesis_no_bloquea_pero_strict_la_marca(self) -> None:
        base = [str(FIXTURES / "internal_hypothesis.catala_en.md"), "--scope", "Internal_hypothesis"]
        self.assertEqual(self.run_main(*base)[0], vs.EXIT_OK)
        self.assertEqual(self.run_main("--strict", *base)[0], vs.EXIT_FINDINGS)


class CompilerErrorTest(PilotCase):
    """El módulo que no compila se publica como error con fichero y línea."""

    @needs_catala
    def test_error_del_compilador_visible(self) -> None:
        findings = self.analyze("compiler_error.catala_en.md", "Compiler_error")
        errors = [finding for finding in findings if finding.kind == "compiler_error"]
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].status, "error")
        self.assertEqual(vs.guarantee_of(errors[0]), "compiler_error")
        self.assertEqual([line for _, line in errors[0].positions], [13])

    @needs_catala
    def test_codigo_de_salida_de_un_modulo_roto(self) -> None:
        code, output = self.run_main(
            str(FIXTURES / "compiler_error.catala_en.md"), "--scope", "Compiler_error"
        )
        self.assertEqual(code, vs.EXIT_FINDINGS)
        self.assertIn("COMPILER_ERROR", output)


class FamilyUnitModalityTest(PilotCase):
    """El caso real del ticket: `FamilyUnitEligibility.family_unit_modality`.

    Sus dos excepciones hermanas hablan de variables **internas dependientes**
    (`spouses_modality_available`, `parent_and_children_modality_available`) que el `scope` define
    a partir de las entradas y que son mutuamente excluyentes. El decisor encuentra el solape
    simbólico; el runtime no lo puede reproducir con ninguna entrada, así que el piloto publica
    una hipótesis y **no** un conflicto.
    """

    MODULE = REPO_ROOT / "src/lirpf/2026/joint_filing.catala_en.md"
    SCOPE = "FamilyUnitEligibility"

    @needs_catala
    def test_la_interfaz_distingue_entradas_de_internas(self) -> None:
        if not self.MODULE.is_file():
            self.skipTest(f"no está {self.MODULE}")
        toolchain = vs.CatalaToolchain()
        interface = toolchain.interface(self.MODULE, self.SCOPE)
        self.assertTrue(interface.is_input("marital_bond"))
        self.assertFalse(interface.is_input("spouses_modality_available"))
        self.assertFalse(interface.is_input("parent_and_children_modality_available"))
        self.assertTrue(interface.is_input("children"))

    @needs_catala
    def test_conflicto_simbolico_es_hipotesis_no_hecho(self) -> None:
        if not self.MODULE.is_file():
            self.skipTest(f"no está {self.MODULE}")
        toolchain = vs.CatalaToolchain()
        notes: list[str] = []
        findings = vs.analyze_scope(
            toolchain,
            self.MODULE,
            self.SCOPE,
            ["family_unit_modality"],
            [],
            2,
            notes,
        )
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual(len(conflicts), 1)
        conflict = conflicts[0]
        self.assertEqual(conflict.status, "hypothesis")
        self.assertEqual(vs.guarantee_of(conflict), "hypothesis")
        self.assertIn("spouses_modality_available", conflict.note)
        self.assertIn("parent_and_children_modality_available", conflict.note)
        # Una hipótesis no bloquea; `--strict` sí la marca.
        self.assertEqual(vs.blocking_findings(findings), [])
        self.assertIn(conflict, vs.unresolved_findings(findings))


class NotesTest(PilotCase):
    """Las entradas sin árbol se informan como nota, no como hallazgo."""

    @needs_catala
    def test_nota_de_entradas_sin_arbol(self) -> None:
        toolchain = vs.CatalaToolchain(include_dirs=[FIXTURES])
        notes: list[str] = []
        findings = vs.analyze_scope(
            toolchain,
            FIXTURES / "clean_control.catala_en.md",
            "Disjoint_siblings",
            None,
            [],
            2,
            notes,
        )
        self.assertEqual(findings, [])
        self.assertEqual(len(notes), 1)
        self.assertIn("sin árbol de prioridades", notes[0])

    @needs_catala
    def test_informe_json_incluye_notas_y_resumen(self) -> None:
        code, output = self.run_main(
            str(FIXTURES / "internal_hypothesis.catala_en.md"),
            "--scope",
            "Internal_hypothesis",
            "--json",
        )
        payload = json.loads(output)
        self.assertEqual(code, vs.EXIT_OK)
        self.assertEqual(payload["summary"]["by_guarantee"], {"hypothesis": 1})
        self.assertTrue(any("sin árbol de prioridades" in note for note in payload["notes"]))


class ClosedEnumTest(PilotCase):
    """El dominio de una enumeración se cierra con los constructores del esquema.

    Regresión de un defecto real: con `Fiscal_types.FilingMode` (dos constructores) el esquema
    publica la clave cualificada y el piloto la trataba como enumeración abierta; el «hueco»
    `filing_mode ≠ Individual ∧ ≠ Joint` era satisfacible para el decisor, el testigo acababa en un
    constructor inventado y el runtime lo desmentía con un `mismatch`.
    """

    @needs_catala
    def test_enumeracion_cubierta_no_tiene_hueco(self) -> None:
        findings = self.analyze("closed_enum_gap.catala_en.md", "Closed_enum_gap")
        self.assertEqual(findings, [])

    @needs_catala
    def test_enumeracion_con_un_constructor_de_mas_si_tiene_hueco(self) -> None:
        findings = self.analyze("closed_enum_gap.catala_en.md", "Open_enum_gap")
        gaps = [finding for finding in findings if finding.kind == "gap"]
        self.assertEqual(len(gaps), 1)
        self.assertEqual(gaps[0].status, "reproduced")
        self.assertEqual(gaps[0].witness, {"filing_mode": "SeparateDeclaration"})
        self.assertEqual(gaps[0].runtime["outcome"], "gap")


class DecimalThresholdTest(PilotCase):
    """Cadena de umbrales en `decimal`: ninguna regla es inalcanzable y todas se aplican.

    Regresión del defecto del decisor con extremos estrictos en un dominio denso, medido sobre
    `ResidentialLeaseReduction` del módulo real `Real_estate_income`.
    """

    @needs_catala
    def test_la_cadena_no_produce_hallazgos(self) -> None:
        self.assertEqual(self.analyze("decimal_chain.catala_en.md", "Decimal_chain"), [])

    @needs_catala
    def test_cada_regla_de_la_cadena_esta_viva(self) -> None:
        toolchain = vs.CatalaToolchain(include_dirs=[FIXTURES])
        path = FIXTURES / "decimal_chain.catala_en.md"
        cases = {"0.18": "1/5", "0.12": "3/20", "0.05": "1/10", "0.3": "3/10"}
        for rate, expected in cases.items():
            with self.subTest(rate=rate):
                result = toolchain.interpret(
                    path, "Decimal_chain", {"initial_rent_variation_rate": rate}
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout)["rate_applied"], expected)


class WrappedInterfaceTest(PilotCase):
    """Las entradas cuyo nombre `catala dcalc` parte en dos líneas no se pierden.

    Regresión de `IvaAgricultureCompensationRefund`: dos entradas booleanas de nombre largo no
    llegaban a la interfaz, así que su condición salía como «condición no booleana» y el piloto
    publicaba un `unsupported` que no era un límite del decisor.
    """

    MODULE = REPO_ROOT / "src/iva/2026/iva_agriculture_compensation.catala_en.md"
    SCOPE = "IvaAgricultureCompensationRefund"

    @needs_catala
    def test_las_entradas_partidas_entran_en_la_interfaz(self) -> None:
        if not self.MODULE.is_file():
            self.skipTest(f"no está {self.MODULE}")
        toolchain = vs.CatalaToolchain()
        interface = toolchain.interface(self.MODULE, self.SCOPE)
        self.assertTrue(
            interface.is_input("operation_is_an_export_or_a_dispatch_to_another_member_state")
        )
        self.assertTrue(
            interface.is_input(
                "services_rendered_to_recipients_established_outside_the_application_territory"
            )
        )

    @needs_catala
    def test_la_condicion_ya_se_traduce(self) -> None:
        if not self.MODULE.is_file():
            self.skipTest(f"no está {self.MODULE}")
        findings = vs.analyze_scope(vs.CatalaToolchain(), self.MODULE, self.SCOPE, None, [], 1)
        self.assertFalse([f for f in findings if f.kind == "unsupported"])


class NestedUnknownTest(PilotCase):
    """Una parte decidible y otra fuera del fragmento detrás de un `and` no se dan por traducidas."""

    @needs_catala
    def test_el_limite_anidado_se_publica(self) -> None:
        findings = self.analyze("nested_unsupported.catala_en.md", "Nested_unknown")
        self.assertEqual([(finding.kind, finding.status) for finding in findings],
                         [("unsupported", "unknown")])
        self.assertEqual(vs.guarantee_of(findings[0]), "limit")
        self.assertIn("suma de dos variables", findings[0].detail)

    @needs_catala
    def test_no_inventa_conflicto_ni_hueco(self) -> None:
        findings = self.analyze("nested_unsupported.catala_en.md", "Nested_unknown")
        self.assertFalse({finding.kind for finding in findings} & {"conflict", "gap", "unreachable"})


class UndefinedScopeTest(PilotCase):
    """El aviso «declared but never defined» pertenece a un `scope`, no al fichero entero."""

    @needs_catala
    def test_el_aviso_se_publica_en_su_scope(self) -> None:
        findings = self.analyze("undefined_in_other_scope.catala_en.md", "Undefined_here")
        undefined = [finding for finding in findings if finding.kind == "undefined_variable"]
        self.assertEqual([finding.variable for finding in undefined], ["never_defined"])

    @needs_catala
    def test_el_aviso_no_se_hereda_en_otro_scope(self) -> None:
        findings = self.analyze("undefined_in_other_scope.catala_en.md", "Defined_there")
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
