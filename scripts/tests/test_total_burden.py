"""Tests del contrato de carga total (`engine/total_burden.py`, ADR 010 §6)."""

from __future__ import annotations

import dataclasses
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "engine"))

import total_burden as tb  # noqa: E402

GOLDEN = ("tests/golden_aeat cap. 15",)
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

    def test_esquema_es_json(self):
        schema = json.loads((ROOT / "engine/schema/total_burden_report.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(set(schema["$defs"]["tax"]["enum"]), {t.value for t in tb.Tax})


if __name__ == "__main__":
    unittest.main()
