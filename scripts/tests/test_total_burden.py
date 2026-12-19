"""Tests del contrato de carga total (`engine/total_burden.py`, ADR 010 §6)."""

from __future__ import annotations

import dataclasses
import json
import sys
import unittest
import unittest.mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "engine"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import aeat_evidence_registry as registry  # noqa: E402
import golden_fixtures  # noqa: E402
import schema_lite  # noqa: E402
import total_burden as tb  # noqa: E402
import trust_budget as trust  # noqa: E402

# `trust_budget` verifica cada referencia contra `tests/golden_aeat/`; estos tests ejercitan la matriz
# y los contadores con módulos inventados, así que inyectan un registro con un caso oficial ficticio
# que cubre esos módulos (ver `golden_fixtures`) en lugar de citar un nombre que ya no es evidencia.
GOLDEN = (golden_fixtures.OFFICIAL_FIXTURE,)
_FIXTURE_MODULES = ("Filing_obligation_and_modelo100", "Galicia_tax_liability", "Modulo_desconocido")
_patch = None


def setUpModule():
    global _patch
    fixture = golden_fixtures.official_registry({m: {"Modelo100StateReturn"} for m in _FIXTURE_MODULES})
    _patch = unittest.mock.patch.object(registry, "default_registry", return_value=fixture)
    _patch.start()


def tearDownModule():
    _patch.stop()


IRPF = tb.CatalaSource("Filing_obligation_and_modelo100", "Modelo100StateReturn", "state_tax_liability", "validado_aeat", GOLDEN)
IS_PARAM = tb.ParameterSource("tipo_efectivo", "0.25", "tipo", "MANIFEST:LIS_27_2014 art. 29.1")
SS_PARAM = tb.ParameterSource("cuota_fija", "294.00", "euros/mes", "declarado por el usuario")


def term(tax, prov, cents=None, **kw):
    return tb.ObjectiveTerm(tax, prov, cents, **kw)


def scenario(name, irpf=1_000_000, is_cents=0, ss_cents=350_000):
    terms = [
        term(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, irpf, catala=IRPF),
        term(tb.Tax.IRPF_AUTONOMICO, tb.Provenance.CATALA, irpf, catala=dataclasses.replace(IRPF, module="Galicia_tax_liability")),
        term(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.PARAMETRICO, is_cents, parameter=IS_PARAM),
        term(tb.Tax.COTIZACIONES_SS, tb.Provenance.PARAMETRICO, ss_cents, parameter=SS_PARAM),
    ]
    for tax in (tb.Tax.IVA, tb.Tax.IP_ITSGF, tb.Tax.ISD, tb.Tax.ITPAJD, tb.Tax.TRIBUTOS_LOCALES):
        terms.append(term(tax, tb.Provenance.FUERA_DE_ALCANCE, out_of_scope_reason="sin módulo ni parámetro declarado"))
    return tb.Scenario(name, tuple(terms))


class TermTest(unittest.TestCase):
    def test_sociedades_no_puede_ser_catala(self):
        t = term(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.CATALA, 100, catala=IRPF)
        self.assertTrue(any("ADR 010" in e for e in tb.validate_term(t)))

    def test_isd_y_cotizaciones_tampoco(self):
        for tax in (tb.Tax.ISD, tb.Tax.COTIZACIONES_SS):
            self.assertTrue(tb.validate_term(term(tax, tb.Provenance.CATALA, 1, catala=IRPF)))

    def test_catala_exige_validacion_al_centimo(self):
        auditado = dataclasses.replace(IRPF, coverage_state="auditado")
        errors = tb.validate_term(term(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 1, catala=auditado))
        self.assertTrue(any("validación al céntimo" in e for e in errors))
        sin_casos = dataclasses.replace(IRPF, golden_cases=())
        self.assertTrue(tb.validate_term(term(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 1, catala=sin_casos)))

    def test_parametrico_exige_tipo_y_fuente(self):
        self.assertTrue(tb.validate_term(term(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.PARAMETRICO, 1)))
        sin_fuente = dataclasses.replace(IS_PARAM, source=" ")
        self.assertTrue(tb.validate_term(term(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.PARAMETRICO, 1, parameter=sin_fuente)))
        raro = dataclasses.replace(IS_PARAM, kind="corazonada")
        self.assertTrue(tb.validate_term(term(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.PARAMETRICO, 1, parameter=raro)))
        self.assertEqual(tb.validate_term(term(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.PARAMETRICO, 1, parameter=IS_PARAM)), [])

    def test_fuera_de_alcance_sin_importe_y_con_motivo(self):
        self.assertTrue(tb.validate_term(term(tb.Tax.IVA, tb.Provenance.FUERA_DE_ALCANCE, 0, out_of_scope_reason="x")))
        self.assertTrue(tb.validate_term(term(tb.Tax.IVA, tb.Provenance.FUERA_DE_ALCANCE)))

    def test_fuera_de_alcance_nunca_suma(self):
        self.assertEqual(scenario("a").total_cents(), 1_000_000 * 2 + 350_000)


class RecommendationTest(unittest.TestCase):
    def test_solo_irpf_cambia_no_exige_desglose(self):
        rec = tb.Recommendation(scenario("base"), scenario("opt", irpf=900_000), ("plan de pensiones art. 52",))
        self.assertTrue(tb.validate_recommendation(rec).ok, tb.validate_recommendation(rec).errors)

    def test_mezcla_sin_desglose_se_rechaza(self):
        rec = tb.Recommendation(scenario("base"), scenario("sl", irpf=600_000, is_cents=200_000), ("nómina frente a dividendos",))
        check = tb.validate_recommendation(rec)
        self.assertFalse(check.ok)
        self.assertTrue(any("mezcla procedencias" in e for e in check.errors))

    def test_mezcla_con_desglose_se_acepta(self):
        rec = tb.Recommendation(
            scenario("base"), scenario("sl", irpf=600_000, is_cents=200_000), ("nómina frente a dividendos",),
            provenance_breakdown_shown=True,
        )
        self.assertTrue(tb.validate_recommendation(rec).ok)
        self.assertEqual(tb.provenance_breakdown(rec.candidate)["fuera_de_alcance"], 5)

    def test_falta_un_termino(self):
        base = scenario("base")
        cojo = tb.Scenario("cojo", base.terms[:-1])
        check = tb.validate_recommendation(tb.Recommendation(base, cojo, ("x",)))
        self.assertTrue(any("faltan términos" in e for e in check.errors))

    def test_afecta_a_fuera_de_alcance_sin_declararlo(self):
        base = scenario("base")
        cand_terms = list(scenario("cand", irpf=900_000).terms)
        cand_terms = [t if t.tax is not tb.Tax.ISD else term(tb.Tax.ISD, tb.Provenance.PARAMETRICO, 50_000, parameter=dataclasses.replace(IS_PARAM, source="MANIFEST:ISD_29_1987 art. 21")) for t in cand_terms]
        rec = tb.Recommendation(base, tb.Scenario("cand", tuple(cand_terms)), ("donar en vida",), provenance_breakdown_shown=True)
        self.assertTrue(any("fuera_de_alcance" in e for e in tb.validate_recommendation(rec).errors))
        ok = dataclasses.replace(rec, affected_out_of_scope=(tb.Tax.ISD,))
        self.assertTrue(tb.validate_recommendation(ok).ok, tb.validate_recommendation(ok).errors)


class JsonTest(unittest.TestCase):
    def test_ida_y_vuelta_json(self):
        def to_json(s):
            out = []
            for t in s.terms:
                d = {"tax": t.tax.value, "provenance": t.provenance.value, "amount_cents": t.amount_cents}
                if t.catala:
                    d["catala"] = dataclasses.asdict(t.catala) | {"golden_cases": list(t.catala.golden_cases)}
                if t.parameter:
                    d["parameter"] = dataclasses.asdict(t.parameter)
                if t.out_of_scope_reason:
                    d["out_of_scope_reason"] = t.out_of_scope_reason
                out.append(d)
            return {"name": s.name, "terms": out}

        raw = {"baseline": to_json(scenario("base")), "candidate": to_json(scenario("sl", irpf=600_000, is_cents=200_000)),
               "levers": ["nómina frente a dividendos"], "provenance_breakdown_shown": False, "affected_out_of_scope": []}
        rec = tb.recommendation_from_json(json.loads(json.dumps(raw)))
        self.assertFalse(tb.validate_recommendation(rec).ok)

    def test_provenance_breakdown_shown_es_un_booleano_estricto(self):
        """`bool("false")` es `True`: una cadena `"false"` habría activado el desglose sin mostrarlo."""
        rec = tb.Recommendation(scenario("base"), scenario("sl", irpf=600_000), ("palanca",))
        for bad in ("false", "true", "", 0, 1, None):
            raw = report_json(rec)
            raw["provenance_breakdown_shown"] = bad
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                tb.recommendation_from_json(raw)
            with self.subTest(bad=bad, via="validate_report_json"), self.assertRaises(ValueError):
                tb.validate_report_json(raw)
        for good in (True, False):
            raw = report_json(rec)
            raw["provenance_breakdown_shown"] = good
            self.assertIs(tb.recommendation_from_json(raw).provenance_breakdown_shown, good)

    def test_esquema_es_json(self):
        schema = json.loads((ROOT / "engine/schema/total_burden_report.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(set(schema["$defs"]["tax"]["enum"]), {t.value for t in tb.Tax})


IRPF_MODULE = "Filing_obligation_and_modelo100"


def report_json(rec, **kw):
    return json.loads(json.dumps(tb.recommendation_to_json(rec, **kw)))


def schema_errors(raw):
    schema = json.loads((ROOT / "engine/schema/total_burden_report.schema.json").read_text(encoding="utf-8"))
    return schema_lite.validate(raw, schema)


class TrustBudgetTest(unittest.TestCase):
    """`trust_budget` en el informe de carga total: qué supuestos tocan la cifra."""

    def rec(self, **kw):
        return tb.Recommendation(scenario("base"), scenario("opt", irpf=900_000, **kw), ("plan de pensiones art. 52",))

    def test_catala_validado_con_contraste_no_introduce_supuesto(self):
        t = term(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 1, catala=IRPF)
        self.assertEqual(tb.trust_assumptions_for_term(t), [])

    def test_catala_auditado_o_sin_casos_es_no_validado(self):
        auditado = term(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 1, catala=dataclasses.replace(IRPF, coverage_state="auditado"))
        (got,) = tb.trust_assumptions_for_term(auditado, context="base")
        self.assertEqual((got.category, got.blocks_validation, got.context), (trust.Category.UNVALIDATED_AEAT, True, "base"))
        self.assertEqual((got.module, got.scope), (IRPF_MODULE, "Modelo100StateReturn"))
        sin_casos = term(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 1, catala=dataclasses.replace(IRPF, golden_cases=()))
        (got,) = tb.trust_assumptions_for_term(sin_casos)
        self.assertEqual(got.category, trust.Category.SYNTHETIC_GOLDEN_ONLY)

    def test_catala_malformado_nunca_cuenta_como_validado(self):
        sin_modulo = term(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 1)
        self.assertEqual([a.category for a in tb.trust_assumptions_for_term(sin_modulo)], [trust.Category.UNVALIDATED_AEAT])
        sociedades = term(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.CATALA, 1, catala=IRPF)
        (got,) = tb.trust_assumptions_for_term(sociedades)
        self.assertIn("sin módulos implementados", got.reason)

    def test_la_matriz_real_rebaja_el_estado_declarado(self):
        t = term(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 1, catala=IRPF)
        (got,) = tb.trust_assumptions_for_term(t, coverage={IRPF_MODULE: "auditado"})
        self.assertEqual(got.category, trust.Category.UNVALIDATED_AEAT)
        self.assertEqual(tb.trust_assumptions_for_term(t, coverage={IRPF_MODULE: "validado_aeat"}), [])

    def test_parametrico_y_fuera_de_alcance_siempre_bloquean(self):
        (par,) = tb.trust_assumptions_for_term(term(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.PARAMETRICO, 5, parameter=IS_PARAM))
        self.assertEqual(par.category, trust.Category.PARAMETRIC_ESTIMATE)
        self.assertTrue(par.blocks_validation)
        self.assertEqual(par.source, "MANIFEST:LIS_27_2014 art. 29.1")
        self.assertIn("tipo_efectivo = 0.25 tipo", par.reason)
        (out,) = tb.trust_assumptions_for_term(term(tb.Tax.IVA, tb.Provenance.FUERA_DE_ALCANCE, out_of_scope_reason="sin módulo ni parámetro"))
        self.assertEqual((out.category, out.reason, out.blocks_validation), (trust.Category.OUT_OF_SCOPE, "sin módulo ni parámetro", True))

    def test_un_informe_de_carga_total_nunca_esta_validado_por_construccion(self):
        # IS, ISD y cotizaciones no pueden ser `catala` (ADR 010 §6): siempre hay un supuesto bloqueante.
        budget = tb.recommendation_trust_budget(self.rec())
        self.assertFalse(budget.fully_validated_aeat)
        self.assertEqual(budget.terms_examined, 18)
        self.assertEqual(budget.assumption_count, budget.blocking_count)
        counts = budget.by_category()
        self.assertEqual((counts["parametric_estimate"], counts["out_of_scope"]), (4, 10))
        self.assertEqual({a.context for a in budget.assumptions}, {"base", "opt"})

    def test_cada_termino_no_validado_deja_un_supuesto_en_su_escenario(self):
        rec = self.rec()
        budget = tb.recommendation_trust_budget(rec)
        for scn in (rec.baseline, rec.candidate):
            for t in scn.terms:
                if t.provenance is not tb.Provenance.CATALA:
                    hit = [a for a in budget.assumptions if a.tax == t.tax.value and a.context == scn.name]
                    self.assertEqual(len(hit), 1, (scn.name, t.tax))

    def test_nunca_validado_ni_con_todo_catala_validado_si_hay_otras_procedencias(self):
        validated = tuple(term(t.tax, tb.Provenance.CATALA, 1, catala=IRPF) for t in scenario("x").terms)
        scn = tb.Scenario("todo catala", validated)
        budget = tb.scenario_trust_budget(scn)
        # Los términos que `validate_term` rechaza (IS, ISD…) siguen contando como supuesto bloqueante.
        self.assertFalse(budget.fully_validated_aeat)
        self.assertEqual(budget.blocking_count, 7)

    def test_el_informe_serializado_lleva_el_presupuesto_y_valida_el_esquema(self):
        raw = report_json(self.rec())
        self.assertIn("trust_budget", raw)
        self.assertFalse(raw["trust_budget"]["fully_validated_aeat"])
        self.assertEqual(schema_errors(raw), [])
        self.assertTrue(tb.validate_report_json(raw).ok, tb.validate_report_json(raw).errors)

    def test_ida_y_vuelta_conserva_el_informe_y_el_presupuesto(self):
        rec = self.rec()
        raw = report_json(rec)
        again = tb.recommendation_from_json(raw)
        self.assertEqual(again, rec)
        self.assertEqual(report_json(again), raw)

    def test_un_informe_anterior_sin_trust_budget_sigue_siendo_valido(self):
        raw = report_json(self.rec())
        del raw["trust_budget"]
        self.assertEqual(schema_errors(raw), [])
        self.assertTrue(tb.validate_report_json(raw).ok)

    def test_un_informe_no_puede_declarar_mas_validacion_de_la_que_respaldan_sus_terminos(self):
        raw = report_json(self.rec())
        raw["trust_budget"] = trust.TrustBudget((), 18).as_json()
        check = tb.validate_report_json(raw)
        self.assertFalse(check.ok)
        self.assertTrue(any("fully_validated_aeat: true" in e for e in check.errors), check.errors)
        self.assertTrue(any("omite" in e for e in check.errors), check.errors)
        # y el esquema ya no puede detectarlo solo (la forma es válida): lo hace el validador.
        self.assertEqual(schema_errors(raw), [])

    def test_un_presupuesto_que_omite_un_supuesto_se_rechaza(self):
        raw = report_json(self.rec())
        trimmed = tb.recommendation_trust_budget(self.rec()).assumptions[1:]
        raw["trust_budget"] = trust.TrustBudget(trimmed, 18).as_json()
        check = tb.validate_report_json(raw)
        self.assertTrue(any("omite 1 supuesto" in e for e in check.errors), check.errors)

    def test_un_presupuesto_incoherente_se_rechaza(self):
        raw = report_json(self.rec())
        raw["trust_budget"]["blocking_count"] = 0
        check = tb.validate_report_json(raw)
        self.assertTrue(any(e.startswith("trust_budget:") and "incoherente" in e for e in check.errors), check.errors)

    def test_la_matriz_real_se_aplica_al_validar_un_documento(self):
        t_validado = lambda name: term(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 1, catala=dataclasses.replace(IRPF, module=name))
        terms = [t_validado("Modulo_desconocido")] + [t for t in scenario("x").terms if t.tax is not tb.Tax.IRPF_ESTATAL]
        rec = tb.Recommendation(tb.Scenario("a", tuple(terms)), tb.Scenario("b", tuple(terms)), ("x",))
        declared = report_json(rec)  # sin matriz: se fía de la evidencia
        self.assertEqual(
            [a for a in trust.TrustBudget.from_json(declared["trust_budget"]).assumptions if a.module == "Modulo_desconocido"], []
        )
        check = tb.validate_report_json(declared, coverage={"Otro_modulo": "validado_aeat"})
        self.assertTrue(any("omite" in e for e in check.errors), check.errors)

    def test_validate_term_no_cambia(self):
        # El presupuesto no relaja la puerta de ADR 010 §6: la procedencia sigue validándose igual.
        t = term(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.CATALA, 100, catala=IRPF)
        self.assertTrue(any("ADR 010" in e for e in tb.validate_term(t)))

    def run_cli(self, raw):
        import contextlib
        import io
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "informe.json"
            path.write_text(json.dumps(raw), encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = tb.main([str(path)])
        return code, out.getvalue()

    def test_cli_imprime_el_presupuesto(self):
        param = tb.ParameterSource("tipo_efectivo", "0.30", "tipo", "declarado por el usuario")
        terms = tuple(
            term(t.tax, tb.Provenance.PARAMETRICO, 1_000, parameter=param) if t.provenance is tb.Provenance.CATALA else t
            for t in scenario("base").terms
        )
        rec = tb.Recommendation(tb.Scenario("base", terms), tb.Scenario("opt", terms), ("x",))
        code, out = self.run_cli(report_json(rec))
        self.assertEqual(code, 0, out)
        self.assertIn("presupuesto de supuestos: 18 (18 bloqueantes)", out)
        self.assertIn("fully_validated_aeat=false", out)

    def test_cli_cruza_con_la_matriz_real_de_cobertura(self):
        # El informe de prueba declara `validado_aeat` para un módulo que COVERAGE.md tiene en
        # `auditado`: el documento no puede omitir ese supuesto y el resumen refleja el cruce real.
        code, out = self.run_cli(report_json(self.rec()))
        self.assertEqual(code, 1, out)
        self.assertIn("omite", out)
        self.assertIn("presupuesto de supuestos: 18 (18 bloqueantes)", out)
        self.assertIn("fully_validated_aeat=false", out)


if __name__ == "__main__":
    unittest.main()
