"""Tests de `engine/trust_budget.py`: el presupuesto de supuestos `trusted`."""

from __future__ import annotations

import json
import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "engine"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import aeat_evidence_registry as registry  # noqa: E402
import golden_fixtures  # noqa: E402
import schema_lite  # noqa: E402
import trust_budget as tb  # noqa: E402

C = tb.Category
MODULE = "src/lirpf/2026/state_gross_tax.catala_en.md"
# Registro inyectado (ver `golden_fixtures`): un caso oficial ficticio que cubre MODULE.S. Los nombres
# libres como «AEAT Manual Práctico Renta 2025, cap. 15» ya no son evidencia: la verificación contra el
# registro real de `tests/golden_aeat/` la cubre `RealGoldenEvidenceTest`.
OFFICIAL = (golden_fixtures.OFFICIAL_FIXTURE,)
FIXTURE = golden_fixtures.official_registry({MODULE: {"S"}})


def assumption(tax="irpf_estatal", category=C.OUT_OF_SCOPE, **kw):
    kw.setdefault("reason", "motivo concreto")
    kw.setdefault("source", "fuente concreta")
    return tb.TrustedAssumption(tax=tax, category=category, **kw)


class AssumptionTest(unittest.TestCase):
    def test_exige_impuesto_motivo_y_fuente(self):
        for field in ("tax", "reason", "source"):
            kw = {"tax": "iva", "reason": "r", "source": "s", field: "  "}
            with self.assertRaises(ValueError, msg=field):
                tb.TrustedAssumption(category=C.OUT_OF_SCOPE, **kw)

    def test_solo_el_hecho_condicionado_puede_no_bloquear(self):
        for category in C:
            if category is C.CONDITIONAL_FACT:
                self.assertFalse(assumption(category=category, blocks_validation=False).blocks_validation)
            else:
                with self.assertRaises(ValueError, msg=category.value):
                    assumption(category=category, blocks_validation=False)

    def test_la_categoria_acepta_su_valor_en_texto(self):
        self.assertIs(assumption(category="parametric_estimate").category, C.PARAMETRIC_ESTIMATE)
        with self.assertRaises(ValueError):
            assumption(category="corazonada")

    def test_ida_y_vuelta_json(self):
        a = assumption(category=C.UNVALIDATED_AEAT, module="Galicia_scale", scope="S", actor="socio_a", exercise=2026, context="baseline")
        self.assertEqual(tb.TrustedAssumption.from_json(json.loads(json.dumps(a.as_json()))), a)

    def test_ejercicio_debe_ser_entero_o_null(self):
        raw = assumption().as_json() | {"exercise": "2026"}
        with self.assertRaises(ValueError):
            tb.TrustedAssumption.from_json(raw)


class BudgetTest(unittest.TestCase):
    def test_un_presupuesto_vacio_no_esta_validado_por_vacuidad(self):
        budget = tb.TrustBudget()
        self.assertEqual((budget.assumption_count, budget.blocking_count), (0, 0))
        self.assertFalse(budget.fully_validated_aeat)

    def test_sin_supuestos_y_con_terminos_esta_validado(self):
        self.assertTrue(tb.TrustBudget((), terms_examined=3).fully_validated_aeat)

    def test_un_solo_bloqueante_basta_para_negar_la_validacion(self):
        budget = tb.TrustBudget((assumption(category=C.PARAMETRIC_ESTIMATE),), terms_examined=9)
        self.assertFalse(budget.fully_validated_aeat)
        self.assertEqual((budget.assumption_count, budget.blocking_count), (1, 1))

    def test_la_ausencia_afirmada_no_bloquea_pero_se_cuenta(self):
        soft = assumption("itpajd", C.CONDITIONAL_FACT, blocks_validation=False)
        budget = tb.TrustBudget((soft,), terms_examined=2)
        self.assertTrue(budget.fully_validated_aeat)
        self.assertEqual((budget.assumption_count, budget.blocking_count), (1, 0))

    def test_orden_determinista_y_sin_duplicados(self):
        items = [
            assumption("iva", C.OUT_OF_SCOPE, actor="b", exercise=2026),
            assumption("iva", C.OUT_OF_SCOPE, actor="a", exercise=2027),
            assumption("iva", C.OUT_OF_SCOPE, actor="a", exercise=2026),
            assumption("isd", C.PARAMETRIC_ESTIMATE),
            assumption("irpf_estatal", C.UNVALIDATED_AEAT, module="M"),
        ]
        expected = tb.TrustBudget(tuple(items), 5).as_json()
        rng = random.Random(7)
        for _ in range(20):
            shuffled = items + items[:2]  # con duplicados
            rng.shuffle(shuffled)
            self.assertEqual(tb.TrustBudget(tuple(shuffled), 5).as_json(), expected)
        taxes = [a["tax"] for a in expected["assumptions"]]
        self.assertEqual(taxes, sorted(taxes))

    def test_por_categoria_cuenta_las_cinco(self):
        budget = tb.TrustBudget(
            (assumption(category=C.OUT_OF_SCOPE), assumption("iva", C.OUT_OF_SCOPE), assumption("isd", C.PARAMETRIC_ESTIMATE)), 3
        )
        counts = budget.by_category()
        self.assertEqual(set(counts), {c.value for c in C})
        self.assertEqual((counts["out_of_scope"], counts["parametric_estimate"], counts["unvalidated_aeat"]), (2, 1, 0))

    def test_merge_suma_terminos_y_supuestos(self):
        a = tb.TrustBudget((assumption("iva"),), 2)
        b = tb.TrustBudget((assumption("isd"),), 3)
        merged = a.merge(b)
        self.assertEqual((merged.terms_examined, merged.assumption_count), (5, 2))

    def test_touching_filtra_por_actor_y_ejercicio(self):
        budget = tb.TrustBudget((assumption("iva", actor="a", exercise=2026), assumption("iva", actor="b", exercise=2026)), 2)
        self.assertEqual(len(budget.touching(actor="a")), 1)
        self.assertEqual(len(budget.touching(exercise=2026)), 2)
        self.assertEqual(len(budget.touching(exercise=2027)), 0)

    def test_terms_examined_invalido(self):
        for bad in (-1, True, 1.5):
            with self.assertRaises(ValueError, msg=repr(bad)):
                tb.TrustBudget((), bad)


class JsonTest(unittest.TestCase):
    def budget(self):
        return tb.TrustBudget((assumption("iva", C.OUT_OF_SCOPE), assumption("isd", C.CONDITIONAL_FACT, blocks_validation=False)), 4)

    def test_ida_y_vuelta(self):
        budget = self.budget()
        self.assertEqual(tb.TrustBudget.from_json(json.loads(budget.dumps())), budget)

    def test_dumps_es_estable(self):
        self.assertEqual(self.budget().dumps(), self.budget().dumps())
        self.assertEqual(list(self.budget().as_json())[:2], ["schema", "fully_validated_aeat"])

    def test_rechaza_fully_validated_con_bloqueantes(self):
        raw = self.budget().as_json()
        raw["fully_validated_aeat"] = True
        with self.assertRaisesRegex(ValueError, "fully_validated_aeat"):
            tb.TrustBudget.from_json(raw)

    def test_rechaza_contadores_que_no_casan_con_la_lista(self):
        for name, value in (("assumption_count", 0), ("blocking_count", 0)):
            raw = self.budget().as_json() | {name: value}
            with self.assertRaises(ValueError, msg=name):
                tb.TrustBudget.from_json(raw)
        raw = self.budget().as_json()
        raw["by_category"]["out_of_scope"] = 9
        with self.assertRaises(ValueError):
            tb.TrustBudget.from_json(raw)

    def test_rechaza_esquema_ajeno_y_listas_rotas(self):
        raw = self.budget().as_json()
        with self.assertRaises(ValueError):
            tb.TrustBudget.from_json(raw | {"schema": "otro/1"})
        with self.assertRaises(ValueError):
            tb.TrustBudget.from_json(raw | {"assumptions": "no es una lista"})
        with self.assertRaises(ValueError):
            tb.TrustBudget.from_json(raw | {"terms_examined": True})

    def test_un_documento_sin_terminos_no_puede_declararse_validado(self):
        raw = tb.TrustBudget().as_json() | {"fully_validated_aeat": True}
        with self.assertRaises(ValueError):
            tb.TrustBudget.from_json(raw)


class AssessModuleTest(unittest.TestCase):
    def assess(self, state, golden=OFFICIAL, **kw):
        kw.setdefault("golden_registry", FIXTURE)
        return tb.assess_catala_module(tax="irpf_estatal", module=MODULE, scope="S", declared_state=state, golden_cases=golden, **kw)

    def test_validado_con_contraste_oficial_no_introduce_supuesto(self):
        self.assertIsNone(self.assess("validado_aeat"))

    def test_cualquier_estado_inferior_es_no_validado(self):
        for state in ("auditado", "en_curso", "pendiente", "no_computacional", None):
            got = self.assess(state)
            self.assertIs(got.category, C.UNVALIDATED_AEAT, state)
            self.assertTrue(got.blocks_validation)
            self.assertEqual((got.module, got.scope), (MODULE, "S"))

    def test_validado_sin_golden_o_con_golden_no_verificable(self):
        sin = self.assess("validado_aeat", golden=())
        self.assertIs(sin.category, C.SYNTHETIC_GOLDEN_ONLY)
        self.assertIn("ningún caso de contraste oficial", sin.reason)
        # Los nombres sintéticos o inventados no existen en el registro: no acreditan nada.
        inventados = self.assess("validado_aeat", golden=("caso synthetic 1", "golden sintético"))
        self.assertIs(inventados.category, C.SYNTHETIC_GOLDEN_ONLY)
        self.assertIn("no existe en tests/golden_aeat/", inventados.reason)
        # Basta una referencia verificada entre varias rechazadas.
        self.assertIsNone(self.assess("validado_aeat", golden=("caso synthetic 1", golden_fixtures.OFFICIAL_FIXTURE)))
        self.assertIs(self.assess("validado_aeat", golden=("  ",)).category, C.SYNTHETIC_GOLDEN_ONLY)

    def test_la_matriz_real_rebaja_lo_que_declara_la_evidencia(self):
        got = self.assess("validado_aeat", coverage={MODULE: "auditado"})
        self.assertIs(got.category, C.UNVALIDATED_AEAT)
        self.assertIn("manda el más débil", got.reason)
        self.assertIsNone(self.assess("validado_aeat", coverage={MODULE: "validado_aeat"}))

    def test_la_matriz_no_sube_lo_que_declara_la_evidencia(self):
        got = self.assess("auditado", coverage={MODULE: "validado_aeat"})
        self.assertIs(got.category, C.UNVALIDATED_AEAT)

    def test_modulo_ausente_de_la_matriz(self):
        got = self.assess("validado_aeat", coverage={"otro": "validado_aeat"})
        self.assertIs(got.category, C.UNVALIDATED_AEAT)
        self.assertIn("no figura en docs/COVERAGE.md", got.reason)

    def test_sin_matriz_se_fia_de_la_evidencia(self):
        self.assertIsNone(self.assess("validado_aeat", coverage=None))

    def test_identifica_actor_y_ejercicio(self):
        got = self.assess("auditado", actor="socio_a", exercise=2026, context="baseline")
        self.assertEqual((got.actor, got.exercise, got.context), ("socio_a", 2026, "baseline"))


class RealGoldenEvidenceTest(unittest.TestCase):
    """Hallazgo #4 de la auditoría: la evidencia se verifica **contra `tests/golden_aeat/`**, no por lista negra.

    Se simula una matriz con el módulo en `validado_aeat` (la real no tiene ninguno) y se prueba qué
    referencias lo sostienen. Usa el registro real, sin inyectar nada.
    """

    MIN = "src/lirpf/2026/minimo_personal.catala_en.md"
    SCOPE = "TaxpayerPersonalAllowance"

    def assess(self, golden, *, module=None, scope=None, state="validado_aeat"):
        module = module or self.MIN
        return tb.assess_catala_module(
            tax="irpf_estatal", module=module, scope=self.SCOPE if scope is None else scope,
            declared_state=state, golden_cases=golden, coverage={module: "validado_aeat"},
        )

    def test_referencia_inexistente_no_acredita(self):
        got = self.assess(("NO_EXISTE",))
        self.assertIs(got.category, C.SYNTHETIC_GOLDEN_ONLY)
        self.assertTrue(got.blocks_validation)
        self.assertIn("`NO_EXISTE` no existe en tests/golden_aeat/", got.reason)
        budget = tb.TrustBudget((got,), 1)
        self.assertFalse(budget.fully_validated_aeat)

    def test_caso_real_sintetico_no_acredita(self):
        got = self.assess(("lirpf_2026_w1_17_deduccion_por_maternidad",),
                          module="src/lirpf/2026/differential_deductions.catala_en.md", scope="MaternityDeduction")
        self.assertIs(got.category, C.SYNTHETIC_GOLDEN_ONLY)
        self.assertIn("es sintético (case_status: synthetic_hand_computed_from_boe)", got.reason)

    def test_caso_construido_o_propio_no_es_oficial(self):
        for ref in ("aeat_manual_galicia_cuota_liquida_autonomica", "art57_minimo_personal"):
            got = self.assess((ref,))
            self.assertIs(got.category, C.SYNTHETIC_GOLDEN_ONLY, ref)
            self.assertIn("no es un ejemplo oficial de la AEAT", got.reason)

    def test_caso_documental_no_acredita(self):
        got = self.assess(("aeat_cuota_integra_estatal",),
                          module="src/lirpf/2026/state_gross_tax.catala_en.md", scope="StateGrossTax")
        self.assertIs(got.category, C.SYNTHETIC_GOLDEN_ONLY)
        self.assertIn("solo documental", got.reason)

    def test_caso_oficial_de_otro_modulo_no_acredita(self):
        # `aeat_caso_practico_trabajo` es oficial y real, pero contrasta Employment_*, no Minimo_personal.
        got = self.assess(("aeat_caso_practico_trabajo",))
        self.assertIs(got.category, C.SYNTHETIC_GOLDEN_ONLY)
        self.assertIn("no cubre el módulo", got.reason)
        self.assertIn("Employment_net", got.reason)

    def test_caso_oficial_del_modulo_pero_de_otro_scope_no_acredita(self):
        got = self.assess(("aeat_caso_practico_trabajo",), module="src/lirpf/2026/employment_net.catala_en.md",
                          scope="MaternityDeduction")
        self.assertIn("no el scope `MaternityDeduction`", got.reason)

    def test_caso_oficial_real_que_cubre_el_modulo_acredita(self):
        for ref in ("aeat_minimo_personal_familiar", "aeat_minimo_personal_familiar.json",
                    "tests/golden_aeat/aeat_minimo_personal_familiar.json", "aeat_2026_c14_minimo_personal_familiar_65_75"):
            self.assertIsNone(self.assess((ref,)), ref)
        # Por nombre de módulo en vez de ruta, y sin scope.
        self.assertIsNone(self.assess(("aeat_minimo_personal_familiar",), module="Minimo_personal"))

    def test_una_buena_entre_malas_basta_y_el_motivo_enumera_las_malas(self):
        self.assertIsNone(self.assess(("NO_EXISTE", "aeat_minimo_personal_familiar")))
        got = self.assess(("NO_EXISTE", "aeat_caso_practico_trabajo"))
        self.assertIn("NO_EXISTE", got.reason)
        self.assertIn("aeat_caso_practico_trabajo", got.reason)

    def test_texto_libre_del_manual_ya_no_es_evidencia(self):
        got = self.assess(("AEAT Manual Práctico Renta 2025, cap. 15",))
        self.assertIs(got.category, C.SYNTHETIC_GOLDEN_ONLY)

    def test_el_registro_inyectado_manda_sobre_el_real(self):
        empty = registry.GoldenRegistry()
        got = tb.assess_catala_module(
            tax="irpf_estatal", module=self.MIN, scope=self.SCOPE, declared_state="validado_aeat",
            golden_cases=("aeat_minimo_personal_familiar",), golden_registry=empty,
        )
        self.assertIs(got.category, C.SYNTHETIC_GOLDEN_ONLY)

    def test_la_matriz_real_sigue_mandando_antes_que_la_evidencia(self):
        got = tb.assess_catala_module(
            tax="irpf_estatal", module=self.MIN, scope=self.SCOPE, declared_state="validado_aeat",
            golden_cases=("aeat_minimo_personal_familiar",), coverage={self.MIN: "auditado"},
        )
        self.assertIs(got.category, C.UNVALIDATED_AEAT)


class CoverageTest(unittest.TestCase):
    TEXT = """
| Norma | Artículo | Descripción | Módulo Catala | Estado | Golden AEAT | Notas |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| LIRPF | Art. 1 | A | `src/lirpf/2026/a.catala_en.md` | `validado_aeat` | 3 | `TaxPeriod` en `auditado` |
| LIRPF | Art. 2 | B | `src/lirpf/2026/b.catala_en.md` | `auditado` | 0 | |

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W1-01 | `Mod_c` | `src/lirpf/2026/c.catala_en.md` | `en_curso` |
| W1-02 | `Mod_a` | `src/lirpf/2026/a.catala_en.md` | `auditado` |
| W1-03 | `Mod_sin_estado` | `src/lirpf/2026/d.catala_en.md` | `raro` |
sin pipe de inicio | `src/lirpf/2026/e.catala_en.md` | `validado_aeat` |
"""

    def test_indexa_ruta_y_nombre(self):
        states = tb.parse_coverage_states(self.TEXT)
        self.assertEqual(states["src/lirpf/2026/b.catala_en.md"], "auditado")
        self.assertEqual(states["src/lirpf/2026/c.catala_en.md"], "en_curso")
        self.assertEqual(states["Mod_c"], "en_curso")

    def test_gana_el_estado_mas_debil_si_se_repite(self):
        states = tb.parse_coverage_states(self.TEXT)
        self.assertEqual(states["src/lirpf/2026/a.catala_en.md"], "auditado")
        self.assertEqual(states["Mod_a"], "auditado")

    def test_ignora_filas_sin_estado_valido_y_celdas_de_notas(self):
        states = tb.parse_coverage_states(self.TEXT)
        self.assertNotIn("src/lirpf/2026/d.catala_en.md", states)
        self.assertNotIn("Mod_sin_estado", states)
        self.assertNotIn("TaxPeriod", states)
        self.assertNotIn("src/lirpf/2026/e.catala_en.md", states)

    def test_fichero_inexistente_devuelve_vacio(self):
        self.assertEqual(tb.load_coverage_states(ROOT / "no_existe.md"), {})

    def test_la_matriz_real_se_lee_y_solo_usa_estados_conocidos(self):
        states = tb.load_coverage_states()
        paths = {k: v for k, v in states.items() if k.startswith("src/")}
        self.assertGreater(len(paths), 100)
        self.assertTrue(set(states.values()) <= set(tb._STATES))
        self.assertEqual(states["Fiscal_math"], states["src/core/fiscal_math.catala_en.md"])


class SchemaTest(unittest.TestCase):
    def schema(self, name):
        return json.loads((ROOT / "engine" / "schema" / name).read_text(encoding="utf-8"))

    def defs(self):
        return {
            name: self.schema(f"{name}.schema.json")
            for name in ("total_burden_report", "vertical_route_report")
        }

    def validate(self, budget_json, which="total_burden_report"):
        schema = self.defs()[which]["$defs"]["trust_budget"]
        return schema_lite.validate(budget_json, schema, root=self.defs()[which])

    def test_las_definiciones_son_las_mismas_en_los_dos_esquemas(self):
        a, b = (s["$defs"] for s in self.defs().values())
        for name in ("trust_category", "trusted_assumption", "trust_budget"):
            self.assertEqual(a[name], b[name], name)

    def test_las_categorias_del_esquema_son_las_del_modulo(self):
        for s in self.defs().values():
            self.assertEqual(s["$defs"]["trust_category"]["enum"], [c.value for c in C])
            self.assertEqual(set(s["$defs"]["trust_budget"]["properties"]["by_category"]["required"]), {c.value for c in C})

    def test_los_campos_del_supuesto_son_los_del_esquema(self):
        props = self.defs()["total_burden_report"]["$defs"]["trusted_assumption"]["properties"]
        self.assertEqual(set(assumption().as_json()), set(props))

    def test_un_presupuesto_serializado_valida(self):
        for budget in (tb.TrustBudget(), tb.TrustBudget((), 2), tb.TrustBudget((assumption(exercise=2026),), 1)):
            for which in self.defs():
                self.assertEqual(self.validate(budget.as_json(), which), [], budget)

    def test_el_esquema_rechaza_validado_con_bloqueantes_y_forma_rota(self):
        raw = tb.TrustBudget((assumption(),), 3).as_json()
        self.assertEqual(self.validate(raw), [])
        raw["fully_validated_aeat"] = True
        self.assertTrue(self.validate(raw))  # blocking_count no es 0
        raw["blocking_count"] = 0
        self.assertTrue(self.validate(raw))  # el supuesto sigue bloqueando
        self.assertTrue(self.validate(tb.TrustBudget().as_json() | {"fully_validated_aeat": True}))
        self.assertTrue(self.validate(tb.TrustBudget((assumption(),), 1).as_json() | {"extra": 1}))
        broken = tb.TrustBudget((assumption(),), 1).as_json()
        broken["assumptions"][0]["category"] = "corazonada"
        self.assertTrue(self.validate(broken))


if __name__ == "__main__":
    unittest.main()
