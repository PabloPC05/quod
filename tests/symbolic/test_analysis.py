"""Tests del analizador del árbol de prioridades de `scripts/verify_symbolic.py`.

Trabajan sobre árboles sintéticos con la misma forma que publica
``catala exceptions --output-format=json``, así que no necesitan Catala: fijan el modelo de
**orden parcial** (conflicto entre reglas incomparables a cualquier profundidad, regla tapada solo
por su descendencia, nodo muerto cuando ninguna de sus condiciones puede cumplirse), el reparto de
hallazgos y los controles negativos. La comprobación de que ese modelo es el del runtime de verdad
está en `test_pilot_catala.py`, contra el binario.
"""

from __future__ import annotations

import io
import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import verify_symbolic as vs  # noqa: E402

VARIABLES = ("completed_age", "disability_level", "taxable_base", "exemption_applies")
DOMAINS = {
    "completed_age": vs.domain_of("integer"),
    "disability_level": vs.domain_of("Level", frozenset({"None", "AtLeast65"})),
    "taxable_base": vs.domain_of("money"),
    "exemption_applies": vs.domain_of("bool"),
}


def rule(line: int, condition: str | None = None) -> dict:
    payload: dict = {"pos": {"filename": "src/test.catala_en.md", "start_line": line, "end_line": line}}
    if condition is not None:
        payload["condition_text"] = condition
    return payload


def node(label: str, rules: list[dict], exceptions: list[dict] | None = None) -> dict:
    return {"label": label, "rules": rules, "exceptions": exceptions or []}


def levels_of(tree: dict, variable: str = "x") -> list[vs.Level]:
    levels = vs.flatten_levels([tree], variable)
    vs.attach_conditions(levels, VARIABLES)
    return levels


def all_rules(levels: list[vs.Level]) -> list[vs.Rule]:
    return [rule for level in levels for rule in level.rules]


def kinds(findings: list[vs.Finding]) -> list[tuple[str, str]]:
    return sorted((finding.kind, finding.status) for finding in findings)


class FlattenTest(unittest.TestCase):
    def test_un_solo_nivel(self) -> None:
        levels = levels_of(node("base", [rule(10, "exemption_applies")]))
        self.assertEqual([level.index for level in levels], [0])
        self.assertEqual(levels[0].label, "base")
        self.assertEqual(levels[0].rules[0].condition.render(), "exemption_applies")

    def test_cada_regla_lleva_su_camino_en_el_arbol(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [node("later", [rule(20, "completed_age >= 65")], [node("latest", [rule(30)])])],
        )
        levels = levels_of(tree)
        base, later, latest = all_rules(levels)
        self.assertEqual([len(rule.path) for rule in (base, later, latest)], [1, 2, 3])
        self.assertTrue(vs.rule_is_ancestor(base, latest))
        self.assertTrue(vs.rule_is_ancestor(base, later))
        self.assertFalse(vs.rule_is_ancestor(later, base))
        self.assertFalse(vs.rules_incomparable(base, later))

    def test_reglas_hermanas_comparten_nivel_y_son_incomparables(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [node("sibling", [rule(20, "exemption_applies"), rule(30, "completed_age >= 65")])],
        )
        levels = levels_of(tree)
        self.assertEqual(len(levels), 2)
        self.assertEqual(len(levels[1].rules), 2)
        self.assertEqual(levels[1].label, "sibling")
        first, second = levels[1].rules
        self.assertTrue(vs.rules_incomparable(first, second))

    def test_condicion_fuera_del_fragmento_se_cuenta_con_su_motivo(self) -> None:
        tree = node("base", [rule(10, "exists a among taxable_base such that a.death_date != Absent")])
        levels = vs.flatten_levels([tree], "x")
        details: list[tuple[vs.Rule, str]] = []
        self.assertEqual(vs.attach_conditions(levels, VARIABLES, details), 1)
        self.assertEqual(levels[0].rules[0].condition.kind, "unknown")
        self.assertEqual(len(details), 1)
        self.assertIn("exists", details[0][1])

    def test_hermanos_con_etiquetas_distintas_comparten_nivel(self) -> None:
        """Dos nodos hermanos de etiquetas distintas son alternativas de la misma prioridad.

        Es lo que publica `catala exceptions` cuando cada excepción declara su `label`, y lo que
        comprueba el runtime: con las dos condiciones ciertas levanta un conflicto.
        """
        tree = node(
            "base",
            [rule(10)],
            [
                node("over_60", [rule(20, "completed_age >= 60")]),
                node("over_50", [rule(30, "completed_age >= 50")]),
            ],
        )
        levels = levels_of(tree)
        self.assertEqual([level.index for level in levels], [0, 1])
        self.assertEqual(levels[1].labels, ("over_60", "over_50"))
        self.assertEqual(len(levels[1].rules), 2)
        self.assertEqual(sorted(rule.label for rule in levels[1].rules), ["over_50", "over_60"])

    def test_descendiente_y_hermana_del_padre_son_incomparables(self) -> None:
        """La profundidad no ordena: el descendiente de una rama y la hermana de otra no se tapan."""
        tree = node(
            "base",
            [rule(10)],
            [
                node(
                    "adult",
                    [rule(20, "completed_age >= 18")],
                    [node("senior", [rule(30, "completed_age >= 65")])],
                ),
                node("minor_disabled", [rule(40, "disability_level = AtLeast65")]),
            ],
        )
        levels = levels_of(tree)
        senior = next(r for r in all_rules(levels) if r.label == "senior")
        minor = next(r for r in all_rules(levels) if r.label == "minor_disabled")
        adult = next(r for r in all_rules(levels) if r.label == "adult")
        self.assertTrue(vs.rules_incomparable(senior, minor))
        self.assertTrue(vs.rule_is_ancestor(adult, senior))
        self.assertEqual(vs.rule_blockers(adult, all_rules(levels)), [senior])

    def test_varias_raices_son_incomparables(self) -> None:
        """Dos raíces independientes son reglas incomparables, no un caso «no soportado»."""
        levels = vs.flatten_levels([node("a", [rule(10)]), node("b", [rule(20)])], "x")
        self.assertEqual([level.index for level in levels], [0])
        self.assertEqual(levels[0].labels, ("a", "b"))
        first, second = levels[0].rules
        self.assertTrue(vs.rules_incomparable(first, second))
        self.assertEqual(vs.rule_blockers(first, levels[0].rules), [])

    def test_forma_inesperada_es_arbol_no_soportado(self) -> None:
        with self.assertRaises(vs.UnsupportedTree):
            vs.flatten_levels([{"label": "a", "rules": [], "exceptions": "no es una lista"}], "x")


class AnalyzeTest(unittest.TestCase):
    def test_variable_incondicional_no_produce_hallazgos(self) -> None:
        self.assertEqual(vs.analyze_levels("S", "x", levels_of(node("base", [rule(10)])), DOMAINS), [])

    def test_conflicto_entre_hermanas_solapadas(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [node("sibling", [rule(20, "completed_age >= 65"), rule(30, "disability_level = AtLeast65")])],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(kinds(findings), [("conflict", "sat")])
        self.assertEqual(findings[0].witness, {"completed_age": 65, "disability_level": "AtLeast65"})

    def test_hermanas_disjuntas_no_son_conflicto(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [
                node(
                    "sibling",
                    [
                        rule(20, "completed_age >= 65"),
                        rule(30, "completed_age < 65 and exemption_applies"),
                    ],
                )
            ],
        )
        self.assertEqual(vs.analyze_levels("S", "x", levels_of(tree), DOMAINS), [])

    def test_conflicto_entre_ramas_de_profundidad_distinta(self) -> None:
        """Lo que el agrupado por profundidad escondía: un descendiente choca con la hermana de su padre.

        Las dos hermanas (`adult` y `minor`) son disjuntas, así que el único choque posible cruza
        una regla de profundidad 2 y otra de profundidad 1.
        """
        tree = node(
            "base",
            [rule(10)],
            [
                node(
                    "adult",
                    [rule(20, "completed_age >= 18")],
                    [node("senior_disabled", [rule(30, "disability_level = AtLeast65")])],
                ),
                node("minor", [rule(40, "completed_age < 18")]),
            ],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual(len(conflicts), 1)
        self.assertEqual(set(conflicts[0].labels), {"senior_disabled", "minor"})
        self.assertEqual(
            conflicts[0].witness, {"completed_age": 17, "disability_level": "AtLeast65"}
        )

    def test_el_descendiente_no_tapa_a_la_hermana_de_su_padre(self) -> None:
        """Un descendiente de una rama no genera inalcanzabilidad en la hermana de su padre."""
        tree = node(
            "base",
            [rule(10)],
            [
                node(
                    "adult",
                    [rule(20, "completed_age >= 18")],
                    [node("senior", [rule(30, "completed_age >= 65")])],
                ),
                node("minor", [rule(40, "disability_level = AtLeast65 and completed_age < 18")]),
            ],
        )
        self.assertEqual(vs.analyze_levels("S", "x", levels_of(tree), DOMAINS), [])

    def test_solape_permanente_entre_hermanas_se_informa_como_conflicto(self) -> None:
        """Si `over_60` implica `over_50`, el defecto es el conflicto, no una inalcanzabilidad."""
        tree = node(
            "base",
            [rule(10)],
            [
                node("over_60", [rule(20, "completed_age >= 60")]),
                node("over_50", [rule(30, "completed_age >= 50")]),
            ],
        )
        self.assertEqual(kinds(vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)), [("conflict", "sat")])

    def test_hermanas_que_comparten_condicion_siempre_conflictan(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [node("sibling", [rule(20, "exemption_applies"), rule(30, "exemption_applies")])],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(kinds(findings), [("conflict", "sat")])
        self.assertEqual(findings[0].witness, {"exemption_applies": True})

    def test_la_base_tapada_por_sus_hijas_es_inalcanzable(self) -> None:
        """Si las dos hermanas cubren todo el dominio, la base nunca es la consecuencia elegida."""
        tree = node(
            "base",
            [rule(10)],
            [node("sibling", [rule(20, "completed_age >= 65"), rule(30, "completed_age < 65")])],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(kinds(findings), [("unreachable", "unsat")])
        self.assertEqual(findings[0].labels, ("base",))
        self.assertIn("tapada por su descendencia", findings[0].detail)

    def test_hueco_con_una_sola_regla_condicional(self) -> None:
        tree = node("base", [rule(10, "exemption_applies")])
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(kinds(findings), [("gap", "sat")])
        self.assertEqual(findings[0].witness, {"exemption_applies": False})

    def test_sin_hueco_si_hay_base_incondicional(self) -> None:
        tree = node("base", [rule(10)], [node("later", [rule(20, "exemption_applies")])])
        self.assertEqual(vs.analyze_levels("S", "x", levels_of(tree), DOMAINS), [])

    def test_nodo_muerto_por_condicion_insatisfacible(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [node("later", [rule(20, "completed_age > 100 and completed_age < 50")])],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(
            kinds(findings), [("dead_level", "unsat"), ("unreachable", "unsat")]
        )
        dead = next(finding for finding in findings if finding.kind == "dead_level")
        self.assertEqual(dead.labels, ("later",))
        self.assertEqual(dead.positions[0][1], 20)

    def test_regla_tapada_por_excepcion_incondicional(self) -> None:
        tree = node("base", [rule(10)], [node("always", [rule(20)])])
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(kinds(findings), [("unreachable", "unsat")])
        self.assertEqual(findings[0].labels, ("base",))
        self.assertEqual(findings[0].condition.render(), "false")

    def test_hueco_fuera_del_fragmento_es_unknown(self) -> None:
        tree = node("base", [rule(10, "match disability_level with | None -> true")])
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(
            [(f.kind, f.status) for f in findings if f.kind in {"gap", "conflict"}],
            [("gap", "unknown")],
        )

    def test_conflicto_fuera_del_fragmento_es_unknown(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [
                node(
                    "a",
                    [rule(20, "exists x among taxable_base such that x > $0.00")],
                ),
                node("b", [rule(30, "exemption_applies")]),
            ],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual([finding.status for finding in conflicts], ["unknown"])
        self.assertIn("fuera del fragmento", conflicts[0].note)


class GuaranteeTest(unittest.TestCase):
    def test_cada_tipo_declara_su_respaldo(self) -> None:
        base = dict(scope="S", variable="x", condition=None)
        self.assertEqual(
            vs.guarantee_of(vs.Finding(kind="conflict", status="reproduced", **base)), "runtime_fact"
        )
        self.assertEqual(
            vs.guarantee_of(vs.Finding(kind="conflict", status="hypothesis", **base)), "hypothesis"
        )
        self.assertEqual(
            vs.guarantee_of(vs.Finding(kind="unreachable", status="unsat", **base)), "fragment_proof"
        )
        self.assertEqual(
            vs.guarantee_of(vs.Finding(kind="unsupported", status="unknown", **base)), "limit"
        )
        self.assertEqual(
            vs.guarantee_of(vs.Finding(kind="compiler_conflict", status="proved_by_compiler", **base)),
            "compiler_proof",
        )
        self.assertEqual(
            vs.guarantee_of(vs.Finding(kind="invariant_ok", status="no_violation_found", **base)),
            "not_a_proof",
        )

    def test_una_hipotesis_no_bloquea_pero_strict_la_marca(self) -> None:
        hypothesis = vs.Finding(
            kind="conflict", scope="S", variable="x", condition=vs.C_TRUE, status="hypothesis"
        )
        self.assertEqual(vs.blocking_findings([hypothesis]), [])
        self.assertEqual(vs.unresolved_findings([hypothesis]), [hypothesis])

    def test_un_conflicto_reproducido_bloquea(self) -> None:
        reproduced = vs.Finding(
            kind="conflict", scope="S", variable="x", condition=vs.C_TRUE, status="reproduced"
        )
        self.assertEqual(vs.blocking_findings([reproduced]), [reproduced])


class ReportTest(unittest.TestCase):
    def test_informe_json_con_respaldo_y_resumen(self) -> None:
        finding = vs.Finding(
            kind="conflict",
            scope="S",
            variable="x",
            condition=vs.parse_condition("exemption_applies", VARIABLES),
            status="reproduced",
            labels=("sibling", "sibling"),
            positions=((str(REPO_ROOT / "src" / "test.catala_en.md"), 20),),
            witness={"exemption_applies": True},
            runtime={"outcome": "conflict"},
        )
        payload = vs.findings_to_json([finding])
        self.assertEqual(payload["findings"][0]["kind"], "conflict")
        self.assertEqual(payload["findings"][0]["guarantee"], "runtime_fact")
        self.assertEqual(
            payload["findings"][0]["positions"], [{"file": "src/test.catala_en.md", "line": 20}]
        )
        self.assertEqual(payload["findings"][0]["witness"], {"exemption_applies": True})
        self.assertEqual(payload["summary"]["findings"], 1)
        self.assertEqual(payload["summary"]["by_guarantee"], {"runtime_fact": 1})
        json.dumps(payload)

    def test_informe_humano(self) -> None:
        finding = vs.Finding(
            kind="gap",
            scope="S",
            variable="x",
            condition=vs.parse_condition("not exemption_applies", VARIABLES),
            status="reproduced",
            witness={"exemption_applies": False},
            runtime={"outcome": "gap", "raw": ["linea del runtime"]},
        )
        buffer = io.StringIO()
        vs.render_human([finding], stream=buffer)
        text = buffer.getvalue()
        self.assertIn("GAP [reproduced] S.x", text)
        self.assertIn("garantía: runtime_fact", text)
        self.assertIn('"exemption_applies": false', text)
        self.assertIn("linea del runtime", text)

    def test_sin_hallazgos(self) -> None:
        buffer = io.StringIO()
        vs.render_human([], stream=buffer)
        self.assertIn("sin hallazgos", buffer.getvalue())


class UndefinedVariablesTest(unittest.TestCase):
    def test_aviso_en_formato_gnu(self) -> None:
        text = (
            'src/x.catala_en.md:32.12-37: [WARNING] In scope "S", the variable\n'
            '"trigger_excludes_interest" is declared but never defined;\n'
            "did you forget something?\n"
        )
        matches = list(vs._UNDEFINED_RE.finditer(text))
        self.assertEqual(
            [(match.group("var"), int(match.group("line"))) for match in matches],
            [("trigger_excludes_interest", 32)],
        )
        owner = vs._SCOPE_IN_MESSAGE_RE.search(matches[0].group("body"))
        self.assertIsNotNone(owner)
        self.assertEqual(owner.group("scope_warning"), "S")

    def test_atribuye_cada_aviso_a_su_scope(self) -> None:
        text = (
            'src/x.catala_en.md:9.12-25: [WARNING] In scope "Undefined_here", the variable\n'
            '"never_defined" is declared but never defined; did you forget something?\n'
            'src/x.catala_en.md:20.9-22: [WARNING] Unused variable: completed_age does not\n'
            'contribute to computing any of scope Defined_there outputs.\n'
            'src/x.catala_en.md:31.12-25: [WARNING] In scope "Defined_there", the variable\n'
            '"other" is declared but never defined; did you forget something?\n'
        )
        matches = list(vs._UNDEFINED_RE.finditer(text))
        owners = [
            vs._SCOPE_IN_MESSAGE_RE.search(match.group("body")).group("scope_warning")
            for match in matches
        ]
        self.assertEqual([match.group("var") for match in matches], ["never_defined", "other"])
        self.assertEqual(owners, ["Undefined_here", "Defined_there"])

    def test_interfaz_con_ligaduras_partidas(self) -> None:
        # `catala dcalc` parte `let get` en dos sitios distintos cuando el nombre es largo.
        text = "\n".join(
            [
                "let scope S (i: S_in) : S =",
                "  let get nombre_corto : bool = i.nombre_corto_in",
                "  let get nombre_larguisimo_que_no_cabe_en_la_linea :",
                "      bool =",
                "    i.nombre_larguisimo_que_no_cabe_en_la_linea_in",
                "  let get otro_nombre_largo_de_la_interfaz : bool",
                "      =",
                "    i.otro_nombre_largo_de_la_interfaz_in",
                "  let set salida : money = $0",
            ]
        )
        interface = vs.parse_scope_interface(text, "S")
        self.assertEqual(sorted(interface.inputs), [
            "nombre_corto",
            "nombre_larguisimo_que_no_cabe_en_la_linea",
            "otro_nombre_largo_de_la_interfaz",
        ])
        self.assertEqual(interface.inputs["otro_nombre_largo_de_la_interfaz"], "bool")

    def test_condicion_fuera_del_fragmento_anidada(self) -> None:
        known = {"flag", "first_base", "second_base", "a", "b"}
        mixta = vs.parse_condition("flag and first_base + second_base <= $24,744.00", known)
        self.assertEqual(vs.unknown_conditions(mixta), ["suma de dos variables: fuera del fragmento"])
        self.assertEqual(vs.unknown_conditions(vs.parse_condition("a and b >= 3", known)), [])
        self.assertEqual(vs.unknown_conditions(vs.parse_condition("a", known)), [])

    def test_avisos_de_definiciones_en_conflicto(self) -> None:
        text = (
            "src/x.catala_en.md:20.40-55: [WARNING] Multiple conflicting definitions: these have "
            "the same conditions and will always trigger a conflict at runtime.\n"
        )
        self.assertEqual(
            [match.group("line") for match in vs._CONFLICTING_DEFINITIONS_RE.finditer(text)], ["20"]
        )

    def test_error_del_compilador_se_ve(self) -> None:
        text = (
            'src/x.catala_en.md:9.33-34: [ERROR] Syntax error at "\'"": expected an expression.\n'
            '[ERROR] Maybe you wanted to write: "("?\n'
        )
        self.assertEqual(vs._ERROR_RE.findall(text), [("src/x.catala_en.md", "9")])

    def test_no_confunde_otros_avisos(self) -> None:
        text = (
            'src/x.catala_en.md:8.6-10: [WARNING] The constructor "None" of enumeration "Level" '
            "is never used; maybe it's unnecessary?\n"
        )
        self.assertEqual(vs._UNDEFINED_RE.findall(text), [])
        self.assertEqual(vs._ERROR_RE.findall(text), [])


class EffectiveConditionTest(unittest.TestCase):
    """El par que se publica como conflicto debe ser el que el runtime **elige**.

    La condición de una regla sombreada por un descendiente no es su condición escrita, sino la
    escrita menos lo que tapa el descendiente. Con la conjunción cruda, el choque de la regla
    tapada con una hermana se publicaba como conflicto de una regla que nunca se selecciona.
    """

    def test_la_regla_tapada_por_su_descendiente_no_protagoniza_el_conflicto(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [
                node(
                    "adult",
                    [rule(20, "completed_age >= 65")],
                    [node("senior", [rule(30, "completed_age >= 65")])],
                ),
                node("other", [rule(40, "disability_level = AtLeast65")]),
            ],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        conflicts = [finding for finding in findings if finding.kind == "conflict"]
        self.assertEqual([set(finding.labels) for finding in conflicts], [{"senior", "other"}])
        # La regla tapada no desaparece del informe: se publica como inalcanzable, y el mismo run
        # no puede afirmar a la vez que nunca se elige y que protagoniza un conflicto.
        unreachable = [finding for finding in findings if finding.kind == "unreachable"]
        self.assertEqual([finding.labels for finding in unreachable], [("adult",)])

    def test_el_tapado_parcial_conserva_las_dos_regiones(self) -> None:
        """Si el descendiente tapa solo una parte, la parte viva sigue siendo un conflicto."""
        tree = node(
            "base",
            [rule(10)],
            [
                node(
                    "adult",
                    [rule(20, "completed_age >= 65")],
                    [node("senior", [rule(30, "completed_age >= 70")])],
                ),
                node("other", [rule(40, "disability_level = AtLeast65")]),
            ],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        couples = sorted(
            tuple(sorted(finding.labels))
            for finding in findings
            if finding.kind == "conflict"
        )
        self.assertEqual(couples, [("adult", "other"), ("other", "senior")])
        witnesses = [
            finding.witness["completed_age"]
            for finding in findings
            if finding.kind == "conflict"
        ]
        self.assertEqual(sorted(witnesses), [65, 70])


class ReplayAttributionTest(unittest.TestCase):
    """Un `conflict` del runtime solo demuestra el par si nombra una de sus dos reglas."""

    RUNTIME_CONFLICT = (
        "src/test.catala_en.md:{line}.3-14: [ERROR] conflict between multiple valid "
        "consequences\n"
    )

    def _interface(self):
        text = "\n".join(
            [
                "let scope S (i: S_in) : S =",
                "  let get completed_age : integer = i.completed_age_in",
                "  let set result : boolean = true",
            ]
        )
        return vs.parse_scope_interface(text, "S")

    def _finding(self, positions):
        return vs.Finding(
            kind="conflict",
            scope="S",
            variable="x",
            condition=None,
            status="sat",
            witness={"completed_age": 65},
            positions=positions,
        )

    def _reproduce(self, finding, runtime_line):
        class FakeToolchain:
            def interpret(self, path, scope, payload):
                import subprocess

                return subprocess.CompletedProcess(
                    args=["catala"],
                    returncode=123,
                    stdout="",
                    stderr=self_template.format(line=runtime_line),
                )

        class FakeBuilder:
            def available(self) -> bool:
                return True

            def build(self, assignment):
                return {"completed_age": assignment["completed_age"]}

        self_template = self.RUNTIME_CONFLICT
        vs.reproduce(
            FakeToolchain(),
            Path("src/test.catala_en.md"),
            "S",
            finding,
            self._interface(),
            DOMAINS,
            FakeBuilder(),
        )
        return finding

    def test_la_atribucion_exige_una_posicion_del_par(self) -> None:
        finding = self._finding((("src/test.catala_en.md", 20), ("src/test.catala_en.md", 30)))
        observed = {"positions": [("src/test.catala_en.md", 20)]}
        self.assertTrue(vs.runtime_attribution_matches(finding, observed))
        self.assertFalse(
            vs.runtime_attribution_matches(finding, {"positions": [("src/test.catala_en.md", 99)]})
        )
        self.assertIsNone(vs.runtime_attribution_matches(finding, {"positions": []}))
        self.assertIsNone(vs.runtime_attribution_matches(self._finding(()), observed))

    def test_la_linea_de_la_condicion_cae_dentro_del_tramo_de_la_regla(self) -> None:
        """Catala señala la condición (línea 24), no el `label` (línea 22): es el mismo par."""
        finding = self._finding((("src/test.catala_en.md", 22), ("src/test.catala_en.md", 18)))
        finding.spans = (
            ("src/test.catala_en.md", 22, 24),
            ("src/test.catala_en.md", 18, 20),
        )
        self.assertTrue(
            vs.runtime_attribution_matches(finding, {"positions": [("src/test.catala_en.md", 24)]})
        )
        self.assertTrue(
            vs.runtime_attribution_matches(finding, {"positions": [("src/test.catala_en.md", 20)]})
        )
        self.assertFalse(
            vs.runtime_attribution_matches(finding, {"positions": [("src/test.catala_en.md", 99)]})
        )

    def test_un_conflicto_en_la_misma_posicion_es_prueba(self) -> None:
        finding = self._reproduce(
            self._finding((("src/test.catala_en.md", 20), ("src/test.catala_en.md", 30))), 20
        )
        self.assertEqual(finding.status, "reproduced")
        self.assertEqual(vs.guarantee_of(finding), "runtime_fact")

    def test_un_conflicto_en_otras_reglas_no_es_prueba_del_par(self) -> None:
        finding = self._reproduce(
            self._finding((("src/test.catala_en.md", 20), ("src/test.catala_en.md", 30))), 99
        )
        self.assertEqual(finding.status, "mismatch")
        self.assertIn("otras reglas", finding.note)
        self.assertNotEqual(vs.guarantee_of(finding), "runtime_fact")

    def test_un_estado_no_resuelto_no_bloquea_pero_strict_lo_marca(self) -> None:
        unknown = vs.Finding(
            kind="conflict", scope="S", variable="x", condition=vs.C_TRUE, status="unknown"
        )
        self.assertEqual(vs.blocking_findings([unknown]), [])
        self.assertEqual(vs.unresolved_findings([unknown]), [unknown])


class DiscreteDomainTest(unittest.TestCase):
    def test_un_literal_fraccionario_no_prueba_inalcanzabilidad(self) -> None:
        """`x > -1.5` sobre un entero lo cumple -1: truncar producía un `unsat` falso."""
        result = vs.solve(
            vs.parse_condition("completed_age > -1.5 and completed_age < 0", VARIABLES),
            DOMAINS,
        )
        self.assertEqual(result.status, "unknown")
        self.assertIn("fraccionario", result.note)


if __name__ == "__main__":
    unittest.main()
