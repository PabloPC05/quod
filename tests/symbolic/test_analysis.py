"""Tests del analizador del árbol de prioridades de `scripts/verify_symbolic.py`.

Trabajan sobre árboles sintéticos con la misma forma que publica
``catala exceptions --output-format=json``, así que no necesitan Catala: fijan la semántica de
prioridades (niveles), el reparto de conflictos, huecos y reglas inalcanzables, y el control
negativo de que dos excepciones disjuntas no producen ningún hallazgo.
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


def kinds(findings: list[vs.Finding]) -> list[tuple[str, str]]:
    return sorted((finding.kind, finding.status) for finding in findings)


class FlattenTest(unittest.TestCase):
    def test_un_solo_nivel(self) -> None:
        levels = levels_of(node("base", [rule(10, "exemption_applies")]))
        self.assertEqual([level.index for level in levels], [0])
        self.assertEqual(levels[0].label, "base")
        self.assertEqual(levels[0].rules[0].condition.render(), "exemption_applies")

    def test_excepciones_son_mas_prioritarias(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [node("later", [rule(20, "completed_age >= 65")], [node("latest", [rule(30)])])],
        )
        levels = levels_of(tree)
        self.assertEqual([level.label for level in levels], ["base", "later", "latest"])
        self.assertEqual([level.index for level in levels], [0, 1, 2])

    def test_reglas_hermanas_comparten_nivel(self) -> None:
        tree = node("base", [rule(10)], [node("sibling", [rule(20, "exemption_applies"), rule(30, "completed_age >= 65")])])
        levels = levels_of(tree)
        self.assertEqual(len(levels), 2)
        self.assertEqual(len(levels[1].rules), 2)
        self.assertEqual(levels[1].label, "sibling")

    def test_condicion_fuera_del_fragmento_se_cuenta(self) -> None:
        tree = node("base", [rule(10, "match disability_level with | None -> true")])
        levels = vs.flatten_levels([tree], "x")
        self.assertEqual(vs.attach_conditions(levels, VARIABLES), 1)
        self.assertEqual(levels[0].rules[0].condition.kind, "unknown")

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

    def test_descendiente_tiene_mas_prioridad_que_su_padre(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [
                node("adult", [rule(20, "completed_age >= 18")], [node("senior", [rule(30, "completed_age >= 65")])]),
                node("minor_disabled", [rule(40, "disability_level = AtLeast65 and completed_age < 18")]),
            ],
        )
        levels = levels_of(tree)
        self.assertEqual([level.index for level in levels], [0, 1, 2])
        self.assertEqual(levels[1].labels, ("adult", "minor_disabled"))
        self.assertEqual(levels[2].labels, ("senior",))

    def test_varias_raices_es_unknown(self) -> None:
        with self.assertRaises(vs.UnsupportedTree):
            vs.flatten_levels([node("a", [rule(10)]), node("b", [rule(20)])], "x")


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

    def test_hermanas_que_cubren_todo_dejan_muerta_la_base(self) -> None:
        """Si las dos hermanas cubren todo el dominio, la base no puede aplicarse nunca."""
        tree = node(
            "base",
            [rule(10)],
            [node("sibling", [rule(20, "completed_age >= 65"), rule(30, "completed_age < 65")])],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(kinds(findings), [("dead_level", "unsat"), ("unreachable", "unsat")])

    def test_hermanas_que_comparten_condicion_siempre_conflictan(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [node("sibling", [rule(20, "exemption_applies"), rule(30, "exemption_applies")])],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(kinds(findings), [("conflict", "sat")])
        self.assertEqual(findings[0].witness, {"exemption_applies": True})

    def test_conflicto_entre_hermanos_de_etiquetas_distintas(self) -> None:
        """El conflicto real entre dos hermanas de etiquetas distintas no se puede esconder."""
        tree = node(
            "base",
            [rule(10)],
            [
                node("over_60", [rule(20, "completed_age >= 60")]),
                node("over_50", [rule(30, "completed_age >= 50")]),
            ],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(kinds(findings), [("conflict", "sat")])
        self.assertEqual(findings[0].labels, ("over_60", "over_50"))
        self.assertEqual(findings[0].witness, {"completed_age": 60})

    def test_hermanos_de_etiquetas_distintas_y_disjuntos_no_producen_hallazgos(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [
                node("adult", [rule(20, "completed_age >= 18")]),
                node(
                    "minor_disabled",
                    [rule(30, "disability_level = AtLeast65 and completed_age < 18")],
                ),
            ],
        )
        self.assertEqual(vs.analyze_levels("S", "x", levels_of(tree), DOMAINS), [])

    def test_el_descendiente_no_tapa_a_la_hermana_de_su_padre(self) -> None:
        """Un nodo de profundidad 2 no puede ocultar a la hermana de su padre.

        El recorrido en post-orden colocaba `senior` por encima de `minor_disabled` y declaraba
        esta última inalcanzable; con prioridad por profundidad las dos viven.
        """
        tree = node(
            "base",
            [rule(10)],
            [
                node(
                    "adult",
                    [rule(20, "completed_age >= 18")],
                    [node("senior", [rule(30, "completed_age >= 65")])],
                ),
                node(
                    "minor_disabled",
                    [rule(40, "disability_level = AtLeast65 and completed_age < 18")],
                ),
            ],
        )
        self.assertEqual(vs.analyze_levels("S", "x", levels_of(tree), DOMAINS), [])

    def test_hueco_con_una_sola_regla_condicional(self) -> None:
        tree = node("base", [rule(10, "exemption_applies")])
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(kinds(findings), [("gap", "sat")])
        self.assertEqual(findings[0].witness, {"exemption_applies": False})

    def test_sin_hueco_si_hay_base_incondicional(self) -> None:
        tree = node("base", [rule(10)], [node("later", [rule(20, "exemption_applies")])])
        self.assertEqual(vs.analyze_levels("S", "x", levels_of(tree), DOMAINS), [])

    def test_regla_con_condicion_insatisfacible(self) -> None:
        tree = node(
            "base",
            [rule(10)],
            [node("later", [rule(20, "completed_age > 100 and completed_age < 50")])],
        )
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertIn(("unreachable", "unsat"), kinds(findings))
        self.assertIn(("dead_level", "unsat"), kinds(findings))

    def test_regla_tapada_por_excepcion_incondicional(self) -> None:
        tree = node("base", [rule(10)], [node("always", [rule(20)])])
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual(kinds(findings), [("dead_level", "unsat"), ("unreachable", "unsat")])

    def test_hueco_fuera_del_fragmento_es_unknown(self) -> None:
        tree = node("base", [rule(10, "match disability_level with | None -> true")])
        findings = vs.analyze_levels("S", "x", levels_of(tree), DOMAINS)
        self.assertEqual([(f.kind, f.status) for f in findings if f.kind in {"gap", "conflict"}], [("gap", "unknown")])


class UndefinedVariablesTest(unittest.TestCase):
    def test_aviso_en_formato_gnu(self) -> None:
        text = (
            'src/x.catala_en.md:32.12-37: [WARNING] In scope "S", the variable\n'
            '"trigger_excludes_interest" is declared but never defined;\n'
            "did you forget something?\n"
        )
        matches = vs._UNDEFINED_RE.findall(text)
        self.assertEqual([(match[2], int(match[1])) for match in matches], [("trigger_excludes_interest", 32)])

    def test_aviso_de_definiciones_en_conflicto(self) -> None:
        text = (
            "src/x.catala_en.md:20.40-55: [WARNING] Multiple conflicting definitions: these have "
            "the same conditions and will always trigger a conflict at runtime.\n"
        )
        self.assertEqual([match.group("line") for match in vs._CONFLICTING_DEFINITIONS_RE.finditer(text)], ["20"])

    def test_no_confunde_otros_avisos(self) -> None:
        text = 'src/x.catala_en.md:8.6-10: [WARNING] The constructor "None" of enumeration "Level" is never used; maybe it\'s unnecessary?\n'
        self.assertEqual(vs._UNDEFINED_RE.findall(text), [])


class ReportTest(unittest.TestCase):
    def test_informe_json(self) -> None:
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
        self.assertEqual(payload["findings"][0]["positions"], [{"file": "src/test.catala_en.md", "line": 20}])
        self.assertEqual(payload["findings"][0]["witness"], {"exemption_applies": True})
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
        self.assertIn('"exemption_applies": false', text)
        self.assertIn("linea del runtime", text)

    def test_sin_hallazgos(self) -> None:
        buffer = io.StringIO()
        vs.render_human([], stream=buffer)
        self.assertIn("sin hallazgos", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
