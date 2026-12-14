"""Tests del decisor y del analizador de condiciones de `scripts/verify_symbolic.py`.

No necesitan Catala: cubren el fragmento decidible (tokenizador, analizador, forma normal
disyuntiva y decisor) y los casos límite que el piloto debe saber rechazar en vez de aproximar.
"""

from __future__ import annotations

import sys
import unittest
from fractions import Fraction
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import verify_symbolic as vs  # noqa: E402

VARIABLES = {
    "completed_age",
    "disability_level",
    "taxable_base",
    "exemption_applies",
    "accrual_date",
    "rate",
}


def cond(text: str) -> vs.Cond:
    return vs.parse_condition(text, VARIABLES)


def domains() -> dict[str, vs.Domain]:
    return {name: vs.domain_of("integer") for name in VARIABLES}


class MoneyLiteralTest(unittest.TestCase):
    def test_formatos_del_boe(self) -> None:
        self.assertEqual(vs.parse_money_literal("$12,450.00"), 1245000)
        self.assertEqual(vs.parse_money_literal("$12,450"), 1245000)
        self.assertEqual(vs.parse_money_literal("$0"), 0)
        self.assertEqual(vs.parse_money_literal("$0.01"), 1)
        self.assertEqual(vs.format_money(1244999), "$12,449.99")
        self.assertEqual(vs.format_money(-150), "-$1.50")

    def test_rechaza_lo_que_no_es_importe(self) -> None:
        with self.assertRaises(vs.CondError):
            vs.parse_money_literal("12,450")
        with self.assertRaises(vs.CondError):
            vs.parse_money_literal("|2026-12-31|")


class ParserTest(unittest.TestCase):
    def test_comparacion_simple(self) -> None:
        parsed = cond("completed_age >= 65")
        self.assertEqual(parsed.kind, "atom")
        self.assertEqual(parsed.atom, vs.Atom("completed_age", ">=", vs.Const("int", 65)))

    def test_booleano_suelto(self) -> None:
        parsed = cond("exemption_applies")
        self.assertEqual(parsed.kind, "atom")
        self.assertEqual(parsed.atom, vs.Atom("exemption_applies", "bool", None))

    def test_conjuncion_y_negacion(self) -> None:
        parsed = cond("exemption_applies and not (completed_age >= 65)")
        self.assertEqual(parsed.kind, "and")
        self.assertEqual(parsed.right.kind, "not")

    def test_operadores_simbolicos_del_compilador(self) -> None:
        """`catala exceptions` imprime `&&`, `||` y a veces `≥`; el analizador los acepta."""
        self.assertEqual(cond("completed_age >= 65 && exemption_applies").kind, "and")
        self.assertEqual(cond("completed_age >= 65 || exemption_applies").kind, "or")
        self.assertEqual(cond("!exemption_applies").kind, "not")
        self.assertEqual(cond("completed_age \u2265 65").atom.op, ">=")
        self.assertEqual(cond("completed_age \u2260 65").atom.op, "!=")

    def test_literales_tipados(self) -> None:
        self.assertEqual(cond("taxable_base > $1,234.56").atom.rhs, vs.Const("money", 123456))
        self.assertEqual(cond("rate > 19%").atom.rhs, vs.Const("decimal", Fraction(19, 100)))
        self.assertEqual(cond("accrual_date < |2026-12-31|").atom.rhs.kind, "date")
        self.assertEqual(cond("taxable_base > -$5.00").atom.rhs, vs.Const("money", -500))

    def test_constructor_de_enumeracion(self) -> None:
        parsed = cond("disability_level = AtLeast65")
        self.assertEqual(parsed.atom.rhs, vs.Const("named", "AtLeast65"))

    def test_comentario_al_final(self) -> None:
        parsed = cond("completed_age > 65 # nota del Coder")
        self.assertEqual(parsed.atom, vs.Atom("completed_age", ">", vs.Const("int", 65)))

    def test_fuera_del_fragmento(self) -> None:
        for text in (
            "exists a among taxable_base such that a.death_date != Absent",
            "match disability_level with | None -> true | _ -> false",
            "taxable_base.death_date > |2026-01-01|",
            "completed_age >= 65 and",
        ):
            with self.subTest(text=text):
                self.assertEqual(cond(text).kind, "unknown")

    def test_sin_condicion_es_cierto(self) -> None:
        self.assertEqual(vs.parse_condition(None, VARIABLES).kind, "true")
        self.assertEqual(vs.parse_condition("   ", VARIABLES).kind, "true")

    def test_constantes_comparadas_se_pliegan(self) -> None:
        self.assertEqual(cond("1 < 2").kind, "true")
        self.assertEqual(cond("2 < 1").kind, "false")


class DnfTest(unittest.TestCase):
    def test_negacion_de_una_disyuncion(self) -> None:
        clauses = vs.to_dnf(cond("not (a1 or a2)".replace("a1", "exemption_applies").replace("a2", "completed_age >= 65")))
        self.assertIsNotNone(clauses)
        self.assertEqual(len(clauses), 1)
        self.assertEqual(len(clauses[0]), 2)

    def test_negacion_de_una_conjuncion(self) -> None:
        clauses = vs.to_dnf(cond("not (exemption_applies and completed_age >= 65)"))
        self.assertEqual(len(clauses), 2)

    def test_unknown_no_tiene_dnf(self) -> None:
        self.assertIsNone(vs.to_dnf(cond("match disability_level with | None -> true")))

    def test_doble_negacion(self) -> None:
        clauses = vs.to_dnf(cond("not (not (exemption_applies))"))
        self.assertEqual(clauses, [[vs.Atom("exemption_applies", "bool", None)]])


class SolverTest(unittest.TestCase):
    def solve(self, text: str, table: dict[str, vs.Domain] | None = None) -> vs.SolveResult:
        return vs.solve(cond(text), table or {name: vs.domain_of("integer") for name in VARIABLES})

    def test_intervalo_vacio_es_insatisfacible(self) -> None:
        self.assertEqual(self.solve("completed_age > 100 and completed_age < 50").status, "unsat")
        self.assertEqual(self.solve("completed_age >= 65 and completed_age <= 64").status, "unsat")

    def test_intervalo_no_vacio_es_satisfacible(self) -> None:
        result = self.solve("completed_age > 64 and completed_age < 66")
        self.assertEqual(result.status, "sat")
        self.assertEqual(result.assignment["completed_age"], 65)

    def test_exclusion_de_un_punto(self) -> None:
        result = self.solve("completed_age >= 65 and completed_age <= 65 and completed_age != 65")
        self.assertEqual(result.status, "unsat")

    def test_booleano_contradictorio(self) -> None:
        table = {"exemption_applies": vs.domain_of("bool")}
        self.assertEqual(vs.solve(cond("exemption_applies and not exemption_applies"), table).status, "unsat")
        self.assertEqual(vs.solve(cond("exemption_applies"), table).status, "sat")

    def test_importes_en_centimos(self) -> None:
        table = {"taxable_base": vs.domain_of("money")}
        result = vs.solve(cond("taxable_base > $1,000.00"), table)
        self.assertEqual(result.status, "sat")
        self.assertEqual(result.assignment["taxable_base"], 100001)

    def test_enumeracion_abierta_sin_esquema(self) -> None:
        table = {"disability_level": vs.domain_of("Level")}
        self.assertEqual(vs.solve(cond("disability_level != AtLeast65"), table).status, "sat")
        self.assertEqual(
            vs.solve(cond("disability_level = AtLeast65 and disability_level != AtLeast65"), table).status,
            "unsat",
        )

    def test_enumeracion_cerrada_con_un_solo_constructor(self) -> None:
        table = {"disability_level": vs.domain_of("Level", frozenset({"AtLeast65"}))}
        self.assertEqual(vs.solve(cond("disability_level != AtLeast65"), table).status, "unsat")
        self.assertEqual(vs.solve(cond("disability_level = None"), table).status, "unsat")

    def test_constructor_desconocido_fuera_del_tipo(self) -> None:
        table = {"disability_level": vs.domain_of("Level", frozenset({"None", "AtLeast65"}))}
        self.assertEqual(vs.solve(cond("disability_level = Inventado"), table).status, "unsat")

    def test_comparacion_entre_variables(self) -> None:
        table = {
            "completed_age": vs.domain_of("integer"),
            "taxable_base": vs.domain_of("integer"),
        }
        # El testigo se acepta solo si satisface los dos átomos al evaluarlos, así que un `sat`
        # por esta vía sigue siendo una prueba.
        result = vs.solve(cond("completed_age < taxable_base"), table)
        self.assertIn(result.status, {"sat", "unknown"})
        if result.status == "sat":
            self.assertLess(result.assignment["completed_age"], result.assignment["taxable_base"])

    def test_fuera_del_fragmento_es_unknown(self) -> None:
        table = {"taxable_base": vs.domain_of("list of money")}
        self.assertEqual(vs.solve(cond("taxable_base > $0"), table).status, "unknown")
        self.assertEqual(self.solve("match disability_level with | None -> true").status, "unknown")

    def test_variable_sin_tipo_es_unknown(self) -> None:
        self.assertEqual(vs.solve(cond("exemption_applies"), {}).status, "unknown")


class DomainTest(unittest.TestCase):
    def test_tipos_primitivos(self) -> None:
        self.assertEqual(vs.domain_of("bool").kind, "bool")
        self.assertEqual(vs.domain_of("integer").kind, "numeric")
        self.assertEqual(vs.domain_of("money").kind, "numeric")
        self.assertEqual(vs.domain_of("decimal").kind, "numeric")
        self.assertFalse(vs.domain_of("decimal").discrete)
        self.assertEqual(vs.domain_of("date").detail, "date")

    def test_tipos_complejos(self) -> None:
        self.assertEqual(vs.domain_of("list of money").kind, "complex")
        self.assertEqual(vs.domain_of("optional of date").kind, "complex")

    def test_enumeraciones(self) -> None:
        self.assertEqual(vs.domain_of("Fiscal_types.DisabilityLevel").kind, "named")
        self.assertEqual(vs.domain_of("Level").kind, "named")

    def test_miembros_se_propagan(self) -> None:
        domain = vs.domain_of("Level", frozenset({"None", "AtLeast65"}))
        self.assertEqual(domain.members, frozenset({"None", "AtLeast65"}))

    def test_marcador_del_impresor_de_dcalc(self) -> None:
        """`dcalc` envuelve algunos tipos en `⟪…⟫`: el dominio es el de dentro."""
        self.assertEqual(vs.domain_of("\u27ea bool\u27eb").kind, "bool")
        self.assertEqual(vs.domain_of("\u27ea money\u27eb").detail, "money")


if __name__ == "__main__":
    unittest.main()
