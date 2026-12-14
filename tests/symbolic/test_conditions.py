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
    "situation.special_category",
    "situation.months_meeting_requirements",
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


class DenseDomainTest(unittest.TestCase):
    """Extremos estrictos en `decimal`: un testigo que no cumple sus átomos no es un testigo."""

    def table(self) -> dict[str, vs.Domain]:
        return {"rate": vs.domain_of("decimal")}

    def test_banda_entre_dos_umbrales(self) -> None:
        result = vs.solve(cond("rate <= 0.2 and not (rate <= 0.15)"), self.table())
        self.assertEqual(result.status, "sat")
        self.assertGreater(result.assignment["rate"], Fraction(3, 20))
        self.assertLessEqual(result.assignment["rate"], Fraction(1, 5))

    def test_intervalo_de_un_punto_con_extremo_estricto_es_vacio(self) -> None:
        self.assertEqual(vs.solve(cond("rate > 0.15 and rate <= 0.15"), self.table()).status, "unsat")

    def test_intervalo_de_un_punto_cerrado_no_es_vacio(self) -> None:
        result = vs.solve(cond("rate >= 0.15 and rate <= 0.15"), self.table())
        self.assertEqual(result.status, "sat")
        self.assertEqual(result.assignment["rate"], Fraction(3, 20))

    def test_cota_inferior_estricta_sin_superior(self) -> None:
        result = vs.solve(cond("rate > 0.15"), self.table())
        self.assertEqual(result.status, "sat")
        self.assertGreater(result.assignment["rate"], Fraction(3, 20))

    def test_cota_superior_estricta_sin_inferior(self) -> None:
        """`x < 0` es satisfacible: el error contrario publicaba pruebas de inalcanzabilidad falsas."""
        for kind in ("decimal", "money"):
            with self.subTest(kind=kind):
                result = vs.solve(cond("rate < 0"), {"rate": vs.domain_of(kind)})
                self.assertEqual(result.status, "sat")
                self.assertLess(result.assignment["rate"], 0)

    def test_sin_extremos_no_es_cero_por_accidente(self) -> None:
        result = vs.solve(cond("rate != 0 and rate != -1 and rate >= -1"), self.table())
        self.assertEqual(result.status, "sat")
        self.assertNotIn(result.assignment["rate"], {0, -1})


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


class MatchTest(unittest.TestCase):
    """`match` sobre una enumeración cerrada: traducción exacta, sin adivinar constructores."""

    def test_match_exhaustivo_con_cuerpo_condicional(self) -> None:
        parsed = cond(
            "match disability_level with\n| None \u2192 false\n| AtLeast65 \u2192 true"
        )
        self.assertNotEqual(parsed.kind, "unknown")
        clauses = vs.to_dnf(parsed)
        self.assertIsNotNone(clauses)
        self.assertEqual(parsed.render(), "disability_level = AtLeast65")

    def test_match_con_rama_por_defecto(self) -> None:
        parsed = cond("match disability_level with | None \u2192 true | _ \u2192 false")
        self.assertEqual(parsed.render(), "disability_level = None")

    def test_match_sobre_booleanos(self) -> None:
        parsed = cond("match exemption_applies with | true \u2192 true | false \u2192 false")
        self.assertEqual(parsed.kind, "atom")
        self.assertEqual(parsed.atom.var, "exemption_applies")
        self.assertEqual(parsed.atom.rhs, vs.Const("bool", True))

    def test_match_sobre_optional_queda_fuera(self) -> None:
        for text in (
            "match taxable_base with | Absent \u2192 false | Present amount \u2192 amount > $0.00",
            "match taxable_base with | Present amount \u2192 true | _ \u2192 false",
        ):
            with self.subTest(text=text):
                parsed = cond(text)
                self.assertEqual(parsed.kind, "unknown")
                self.assertIn("optional", parsed.note)

    def test_match_con_constructor_repetido_es_unknown(self) -> None:
        parsed = cond("match disability_level with | None \u2192 true | None \u2192 false")
        self.assertEqual(parsed.kind, "unknown")

    def test_match_sobre_una_expresion_es_unknown(self) -> None:
        self.assertEqual(cond("match (completed_age + 1) with | None \u2192 true").kind, "unknown")


class ArithmeticTest(unittest.TestCase):
    """Aritmética conservadora: constantes y diferencias de dos variables, nada más."""

    def test_constante_a_la_derecha(self) -> None:
        parsed = cond("completed_age - 1 >= 64")
        self.assertEqual(parsed.atom, vs.Atom("completed_age", ">=", vs.Const("int", 65)))

    def test_constante_a_la_izquierda(self) -> None:
        self.assertEqual(
            cond("65 <= completed_age").atom, vs.Atom("completed_age", ">=", vs.Const("int", 65))
        )
        self.assertEqual(
            cond("$5.00 > taxable_base").atom,
            vs.Atom("taxable_base", "<", vs.Const("money", 500)),
        )

    def test_negacion_de_una_variable(self) -> None:
        self.assertEqual(
            cond("-completed_age >= 5").atom, vs.Atom("completed_age", "<=", vs.Const("int", -5))
        )

    def test_diferencia_de_dos_variables(self) -> None:
        parsed = cond("taxable_base - $100.00 > completed_age")
        self.assertEqual(parsed.atom.var, "taxable_base")
        self.assertEqual(parsed.atom.op, ">")
        self.assertEqual(parsed.atom.rhs, vs.VarRef("completed_age"))
        self.assertEqual(parsed.atom.shift, 10000)
        self.assertEqual(parsed.atom.render(), "taxable_base > (completed_age + 10000)")

    def test_suma_de_dos_variables_queda_fuera(self) -> None:
        parsed = cond("completed_age + taxable_base <= $1,000.00")
        self.assertEqual(parsed.kind, "unknown")
        self.assertIn("suma de dos variables", parsed.note)

    def test_signo_negativo_sobre_un_booleano_queda_fuera(self) -> None:
        parsed = cond("-true")
        self.assertEqual(parsed.kind, "unknown")
        self.assertIn("no es numérico", parsed.note)
        self.assertEqual(cond("-exemption_applies").kind, "unknown")

    def test_relacion_de_tres_terminos_queda_fuera(self) -> None:
        self.assertEqual(
            cond("completed_age - taxable_base < rate").kind,
            "unknown",
        )

    def test_constantes_de_tipos_distintos_no_se_combinan(self) -> None:
        self.assertEqual(cond("|2026-01-01| + completed_age > 5").kind, "unknown")


class ShiftSolverTest(unittest.TestCase):
    """Un testigo de comparación con desplazamiento solo se acepta si cumple todos los átomos."""

    def test_comparacion_con_desplazamiento_tiene_testigo_verificado(self) -> None:
        table = {"completed_age": vs.domain_of("integer"), "taxable_base": vs.domain_of("integer")}
        result = vs.solve(cond("taxable_base > completed_age + 100"), table)
        self.assertEqual(result.status, "sat")
        self.assertGreater(
            result.assignment["taxable_base"], result.assignment["completed_age"] + 100
        )

    def test_no_demuestra_insatisfacibilidad_entre_variables(self) -> None:
        """Límite declarado: sin testigo no se publica `unsat`, se publica `unknown`.

        El decisor resuelve por intervalos una sola variable; para dos variables busca un testigo
        y lo verifica. Si no lo encuentra, no puede afirmar que no exista.
        """
        table = {"completed_age": vs.domain_of("integer"), "taxable_base": vs.domain_of("integer")}
        result = vs.solve(
            cond("taxable_base > completed_age + 100 and taxable_base < completed_age + 100"), table
        )
        self.assertEqual(result.status, "unknown")

    def test_negacion_conserva_el_desplazamiento(self) -> None:
        atom = vs.Atom("a", ">=", vs.VarRef("b"), 5)
        flipped = vs.negate_atom(atom)
        self.assertEqual(flipped, vs.Atom("a", "<", vs.VarRef("b"), 5))


class FieldAccessTest(unittest.TestCase):
    """Campos de estructura: el dominio del campo lo publica `catala json-schema`."""

    SCHEMA = [
        {
            "$ref": "#/definitions/Scope_in",
            "definitions": {
                "Situation": {
                    "type": "object",
                    "properties": {
                        "special_category": {"type": "boolean"},
                        "months_meeting_requirements": {"$ref": "#/definitions/integer"},
                        "notes": {"type": "array"},
                    },
                    "required": ["special_category", "months_meeting_requirements"],
                },
                "Scope_in": {
                    "type": "object",
                    "properties": {"situation": {"$ref": "#/definitions/Situation"}},
                    "required": ["situation"],
                },
                "integer": {"oneOf": [{"type": "integer"}, {"type": "string"}]},
            },
        }
    ]

    def test_dominios_de_los_campos(self) -> None:
        builder = vs.InputBuilder(self.SCHEMA)
        found = dict(builder.field_domains("situation", "Situation"))
        self.assertEqual(found["situation.special_category"].kind, "bool")
        self.assertEqual(found["situation.months_meeting_requirements"].kind, "numeric")
        self.assertTrue(found["situation.months_meeting_requirements"].discrete)
        self.assertEqual(found["situation.notes"].kind, "complex")

    def test_el_testigo_se_anida_en_el_json(self) -> None:
        builder = vs.InputBuilder(self.SCHEMA)
        payload = builder.build(
            {"situation.special_category": True, "situation.months_meeting_requirements": 12}
        )
        self.assertEqual(
            payload,
            {"situation": {"special_category": True, "months_meeting_requirements": 12}},
        )

    def test_condicion_sobre_un_campo_es_decidible(self) -> None:
        table = {
            "situation.special_category": vs.domain_of("bool"),
            "situation.months_meeting_requirements": vs.domain_of("integer"),
        }
        result = vs.solve(cond("situation.special_category and situation.months_meeting_requirements >= 6"), table)
        self.assertEqual(result.status, "sat")
        self.assertEqual(result.assignment["situation.months_meeting_requirements"], 6)

    def test_un_tipo_que_el_esquema_no_publica_no_tiene_campos(self) -> None:
        builder = vs.InputBuilder(self.SCHEMA)
        self.assertEqual(builder.field_domains("situation", "Desconocido"), [])


if __name__ == "__main__":
    unittest.main()
