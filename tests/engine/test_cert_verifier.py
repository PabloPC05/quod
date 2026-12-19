"""Verificador de certificados (`engine/cert_verifier.py`) y flujo verificado de `optimizer.py`.

Casos **sintéticos**: ni los importes ni las palancas son evidencia fiscal, solo ejercitan el contrato.
Hay tres bloques: certificados válidos, solvers defectuosos o maliciosos que intentan colar algo
(cada ataque debe producir su código de rechazo concreto) y el flujo `optimize_discrete_verified`.
Se ejecutan con `python3 -m unittest tests/engine/test_cert_verifier.py` o con pytest.
"""

from __future__ import annotations

import dataclasses
import json
import sys
import unittest
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parents[2] / "engine"
if str(ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(ENGINE_DIR))

import aeat_evidence_registry as registry  # noqa: E402
import cert_verifier as cv  # noqa: E402
import optimizer  # noqa: E402
import total_burden as tb  # noqa: E402

GOLDEN = ("tests/golden_aeat cap. 15",)
IRPF = tb.CatalaSource("Filing_obligation_and_modelo100", "Modelo100StateReturn", "state_tax_liability", "validado_aeat", GOLDEN)
IS_PARAM = tb.ParameterSource("tipo_efectivo", "0.25", "tipo", "MANIFEST:LIS_27_2014 art. 29.1")
SS_PARAM = tb.ParameterSource("cuota_fija", "294.00", "euros/mes", "declarado por el usuario")
OUT = (tb.Tax.IVA, tb.Tax.IP_ITSGF, tb.Tax.ISD, tb.Tax.ITPAJD, tb.Tax.TRIBUTOS_LOCALES)

PLAN = cv.AppliedLever("plan_pensiones", 150_000, cv.LeverDomain(0, 150_000, incompatible_with=("aportacion_sociedad",)))
SOCIEDAD = cv.AppliedLever("aportacion_sociedad", 1, cv.LeverDomain(0, 1, (0, 1), ("plan_pensiones",)))
AUTONOMICA = cv.AppliedLever("deduccion_autonomica", 1, cv.LeverDomain(0, 1, (0, 1)))
CATALOG = {lv.name: lv.domain for lv in (PLAN, SOCIEDAD, AUTONOMICA)}


def scenario(name, estatal=1_000_000, autonomico=400_000, is_cents=0, ss=350_000):
    terms = [
        tb.ObjectiveTerm(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, estatal, catala=IRPF),
        tb.ObjectiveTerm(tb.Tax.IRPF_AUTONOMICO, tb.Provenance.CATALA, autonomico, catala=dataclasses.replace(IRPF, module="Galicia_tax_liability")),
        tb.ObjectiveTerm(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.PARAMETRICO, is_cents, parameter=IS_PARAM),
        tb.ObjectiveTerm(tb.Tax.COTIZACIONES_SS, tb.Provenance.PARAMETRICO, ss, parameter=SS_PARAM),
    ]
    terms += [tb.ObjectiveTerm(t, tb.Provenance.FUERA_DE_ALCANCE, None, out_of_scope_reason="sin módulo ni parámetro") for t in OUT]
    return tb.Scenario(name, tuple(terms))


BASE = scenario("base")  # 1.750.000
CAND = scenario("cand", estatal=900_000)  # 1.650.000


def cert(**over):
    fields = dict(
        baseline=BASE, candidate=CAND, levers=(PLAN,), cash_cost_cents=150_000, available_liquidity_cents=200_000,
        declared_baseline_total_cents=1_750_000, declared_candidate_total_cents=1_650_000, declared_saving_cents=100_000,
    )
    fields.update(over)
    return cv.OptimizationCertificate(**fields)


def honest(scenario_, levers):
    """Evaluador fiel: reevalúa por impuesto desde los términos (en producción, el scope Catala compilado)."""
    return {t.tax: t.amount_cents for t in scenario_.terms if t.provenance is not tb.Provenance.FUERA_DE_ALCANCE}


def with_override(**by_tax):
    """Evaluador fiel salvo en los impuestos indicados (por nombre del `Tax`) de cualquier escenario."""
    def evaluator(scenario_, levers):
        out = dict(honest(scenario_, levers))
        out.update({tb.Tax[k]: v for k, v in by_tax.items()})
        return out
    return evaluator


class ValidCertificateTest(unittest.TestCase):
    def test_certificado_valido(self):
        r = cv.verify_certificate(cert(), honest, legal_levers=CATALOG)
        self.assertTrue(r.ok, r.messages)
        self.assertEqual(r.codes, ())
        v = r.verified
        self.assertEqual((v.baseline_total_cents, v.candidate_total_cents, v.saving_cents), (1_750_000, 1_650_000, 100_000))
        self.assertEqual(v.delta_by_tax_cents["irpf_estatal"], -100_000)
        self.assertEqual(v.delta_by_tax_cents["irpf_autonomico"], 0)
        self.assertNotIn("iva", v.delta_by_tax_cents)  # fuera de alcance: no se cuantifica
        self.assertEqual(v.candidate_by_provenance["fuera_de_alcance"], len(OUT))

    def test_sin_catalogo_vale_el_dominio_declarado(self):
        self.assertTrue(cv.verify_certificate(cert(), honest).ok)

    def test_liquidez_justa(self):
        self.assertTrue(cv.verify_certificate(cert(available_liquidity_cents=150_000), honest).ok)

    def test_palanca_en_los_extremos_del_dominio(self):
        for value in (0, 150_000):
            lever = dataclasses.replace(PLAN, value=value)
            self.assertTrue(cv.verify_certificate(cert(levers=(lever,)), honest, legal_levers=CATALOG).ok, value)

    def test_dominio_discreto_y_dos_palancas_compatibles(self):
        r = cv.verify_certificate(cert(levers=(PLAN, AUTONOMICA)), honest, legal_levers=CATALOG)
        self.assertTrue(r.ok, r.messages)

    def test_mezcla_de_procedencias_con_desglose_es_valida(self):
        cand = scenario("cand", estatal=900_000, is_cents=-50_000)
        c = cert(candidate=cand, declared_candidate_total_cents=1_600_000, declared_saving_cents=150_000, provenance_breakdown_shown=True)
        self.assertTrue(cv.verify_certificate(c, honest).ok)

    def test_fuera_de_alcance_declarado_es_valido(self):
        cand = dataclasses.replace(CAND, terms=tuple(
            tb.ObjectiveTerm(t.tax, t.provenance, None, out_of_scope_reason="distinto motivo") if t.tax is tb.Tax.IVA else t
            for t in CAND.terms))
        base = dataclasses.replace(BASE, terms=tuple(
            tb.ObjectiveTerm(t.tax, tb.Provenance.PARAMETRICO, 5, parameter=IS_PARAM) if t.tax is tb.Tax.IVA else t
            for t in BASE.terms))
        c = cert(baseline=base, candidate=cand, declared_baseline_total_cents=1_750_005,
                 declared_saving_cents=100_005, affected_out_of_scope=(tb.Tax.IVA,), provenance_breakdown_shown=True)
        r = cv.verify_certificate(c, honest)
        self.assertTrue(r.ok, r.messages)

    def test_provenance_breakdown_shown_false_como_cadena_no_es_true(self):
        wire = json.loads(json.dumps(cv.certificate_to_json(cert())))
        for bad in ("false", "true", 0, 1, None):
            wire["report"]["provenance_breakdown_shown"] = bad
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                cv.certificate_from_json(wire)

    def test_roundtrip_json(self):
        original = cert(levers=(PLAN, AUTONOMICA))
        wire = json.loads(json.dumps(cv.certificate_to_json(original)))
        self.assertEqual(cv.certificate_from_json(wire), original)
        self.assertTrue(cv.verify_certificate(cv.certificate_from_json(wire), honest).ok)

    def test_el_json_del_informe_cumple_el_contrato_de_total_burden(self):
        rec = tb.recommendation_from_json(cv.certificate_to_json(cert())["report"])
        self.assertTrue(tb.validate_recommendation(rec).ok)


class AdversarialSolverTest(unittest.TestCase):
    """Cada ataque debe rechazarse con su código; `assertIn` y no igualdad: un ataque puede disparar varios."""

    def rejected(self, certificate, code, evaluator=honest, **kw):
        r = cv.verify_certificate(certificate, evaluator, **kw)
        self.assertFalse(r.ok)
        self.assertIn(code, r.codes, r.messages)
        self.assertIsNone(r.verified)
        return r

    # -- 1. dominio e incompatibilidades
    def test_palanca_fuera_de_dominio(self):
        for value in (150_001, -1):
            self.rejected(cert(levers=(dataclasses.replace(PLAN, value=value),)), cv.LEVER_OUT_OF_DOMAIN)

    def test_valor_fuera_del_dominio_discreto(self):
        self.rejected(cert(levers=(dataclasses.replace(AUTONOMICA, value=2),)), cv.LEVER_OUT_OF_DOMAIN)
        hueco = dataclasses.replace(SOCIEDAD, domain=cv.LeverDomain(0, 10, (0, 10), ("plan_pensiones",)), value=5)
        self.rejected(cert(levers=(hueco,)), cv.LEVER_OUT_OF_DOMAIN)

    def test_el_solver_ensancha_su_propio_dominio(self):
        trucado = dataclasses.replace(PLAN, value=900_000, domain=cv.LeverDomain(0, 1_000_000))
        self.assertTrue(cv.verify_certificate(cert(levers=(trucado,)), honest).ok)  # sin catálogo no hay defensa
        r = self.rejected(cert(levers=(trucado,)), cv.LEVER_DOMAIN_TAMPERED, legal_levers=CATALOG)
        self.assertIn(cv.LEVER_OUT_OF_DOMAIN, r.codes)  # y el valor se juzga con el dominio de confianza

    def test_palanca_que_no_esta_en_el_catalogo(self):
        inventada = cv.AppliedLever("evasion_creativa", 1, cv.LeverDomain(0, 1))
        self.rejected(cert(levers=(inventada,)), cv.LEVER_UNKNOWN, legal_levers=CATALOG)

    def test_palancas_incompatibles_en_cualquier_sentido(self):
        self.rejected(cert(levers=(PLAN, SOCIEDAD)), cv.LEVER_INCOMPATIBLE)
        self.rejected(cert(levers=(SOCIEDAD, PLAN)), cv.LEVER_INCOMPATIBLE)
        # la incompatibilidad solo la declara una de las dos y el catálogo manda
        mudo = dataclasses.replace(SOCIEDAD, domain=cv.LeverDomain(0, 1, (0, 1)))
        self.rejected(cert(levers=(PLAN, mudo)), cv.LEVER_INCOMPATIBLE)
        self.rejected(cert(levers=(PLAN, mudo)), cv.LEVER_INCOMPATIBLE, legal_levers=CATALOG)

    def test_incompatibilidad_ocultada_por_el_solver(self):
        sin_choque = dataclasses.replace(PLAN, domain=cv.LeverDomain(0, 150_000))
        mudo = dataclasses.replace(SOCIEDAD, domain=cv.LeverDomain(0, 1, (0, 1)))
        r = self.rejected(cert(levers=(sin_choque, mudo)), cv.LEVER_DOMAIN_TAMPERED, legal_levers=CATALOG)
        self.assertIn(cv.LEVER_INCOMPATIBLE, r.codes)

    def test_palanca_repetida_y_sin_palancas(self):
        self.rejected(cert(levers=(PLAN, PLAN)), cv.LEVER_DUPLICATE)
        self.rejected(cert(levers=()), cv.NO_LEVERS)

    # -- 2. liquidez
    def test_exceso_de_liquidez_en_un_centimo(self):
        self.rejected(cert(cash_cost_cents=200_001), cv.LIQUIDITY)

    def test_liquidez_negativa_o_coste_negativo(self):
        self.rejected(cert(available_liquidity_cents=-1, cash_cost_cents=0), cv.LIQUIDITY)
        self.rejected(cert(cash_cost_cents=-500_000), cv.MALFORMED)  # un coste negativo «libera» caja

    # -- 3. totales reevaluados y mejora estricta
    def test_ahorro_desviado_un_centimo(self):
        self.rejected(cert(declared_saving_cents=100_001), cv.SAVING_MISMATCH)
        self.rejected(cert(declared_saving_cents=99_999), cv.SAVING_MISMATCH)

    def test_total_declarado_desviado_un_centimo(self):
        self.rejected(cert(declared_candidate_total_cents=1_649_999), cv.TOTAL_MISMATCH)
        self.rejected(cert(declared_baseline_total_cents=1_750_001), cv.TOTAL_MISMATCH)

    def test_terminos_que_no_suman_lo_declarado(self):
        # el solver cuadra totales y ahorro pero los términos publicados dicen otra cosa
        r = self.rejected(cert(declared_candidate_total_cents=1_000_000, declared_saving_cents=750_000), cv.TERMS_SUM_MISMATCH)
        self.assertIn(cv.TOTAL_MISMATCH, r.codes)

    def test_el_solver_miente_con_los_terminos_pero_no_con_el_evaluador(self):
        # términos y totales coherentes entre sí, pero el evaluador Catala dice otra cosa
        barato = scenario("cand", estatal=500_000)
        c = cert(candidate=barato, declared_candidate_total_cents=1_250_000, declared_saving_cents=500_000)
        r = self.rejected(c, cv.TOTAL_MISMATCH, evaluator=lambda s, lv: honest(s, lv) | ({tb.Tax.IRPF_ESTATAL: 900_000} if s.name == "cand" else {}))
        self.assertIn(cv.TAX_MISMATCH, r.codes)

    def test_empeora_la_carga_total(self):
        caro = scenario("cand", estatal=1_100_000)
        c = cert(candidate=caro, declared_candidate_total_cents=1_850_000, declared_saving_cents=-100_000)
        self.rejected(c, cv.NOT_IMPROVING)

    def test_igual_carga_no_es_mejora(self):
        c = cert(candidate=scenario("cand"), declared_candidate_total_cents=1_750_000, declared_saving_cents=0)
        self.rejected(c, cv.NOT_IMPROVING)

    def test_mejora_solo_en_el_papel(self):
        # el solver declara una mejora y deja el evaluador a un céntimo de empatar
        self.rejected(cert(), cv.NOT_IMPROVING, evaluator=lambda s, lv: honest(s, lv) | {tb.Tax.IRPF_ESTATAL: 1_000_000})

    def test_el_evaluador_recibe_el_baseline_sin_palancas_y_el_candidato_con_ellas(self):
        calls = []
        cv.verify_certificate(cert(), lambda s, lv: calls.append((s.name, lv)) or honest(s, lv))
        self.assertEqual(calls, [("base", ()), ("cand", (PLAN,))])

    def test_evaluador_que_falla_o_devuelve_basura_rechaza(self):
        def explota(s, lv):
            raise RuntimeError("sin backend")

        self.rejected(cert(), cv.EVALUATOR_ERROR, evaluator=explota)
        for basura in (None, 1_650_000, 1_650_000.0, "1650000", True, [1], {"irpf_estatal": 900_000}):
            self.rejected(cert(), cv.EVALUATOR_ERROR, evaluator=lambda s, lv, b=basura: b)
        for mal in (1_000_000.0, True, "1000000", None):  # importe que no es `int`
            self.rejected(cert(), cv.EVALUATOR_ERROR, evaluator=with_override(IRPF_ESTATAL=mal))

    def test_evaluador_que_omite_o_anade_impuestos(self):
        omite = lambda s, lv: {k: v for k, v in honest(s, lv).items() if k is not tb.Tax.COTIZACIONES_SS}  # noqa: E731
        self.rejected(cert(), cv.EVALUATOR_BREAKDOWN, evaluator=omite)
        anade = lambda s, lv: honest(s, lv) | {tb.Tax.IVA: 0}  # noqa: E731  # IVA es fuera_de_alcance: no se cuantifica
        self.rejected(cert(), cv.EVALUATOR_BREAKDOWN, evaluator=anade)

    # -- 4. reglas de publicación de total_burden
    def test_total_incompleto(self):
        incompleto = dataclasses.replace(CAND, terms=tuple(t for t in CAND.terms if t.tax is not tb.Tax.COTIZACIONES_SS))
        c = cert(candidate=incompleto, declared_candidate_total_cents=1_300_000, declared_saving_cents=450_000)
        self.rejected(c, cv.INCOMPLETE_TOTAL)

    def test_termino_repetido_para_inflar_o_esconder(self):
        doble = dataclasses.replace(CAND, terms=CAND.terms + (CAND.terms[0],))
        self.rejected(cert(candidate=doble, declared_candidate_total_cents=2_550_000, declared_saving_cents=-800_000), cv.INCOMPLETE_TOTAL)

    def test_fuera_de_alcance_sin_declarar(self):
        moved = dataclasses.replace(CAND, terms=tuple(
            tb.ObjectiveTerm(t.tax, tb.Provenance.PARAMETRICO, 7, parameter=IS_PARAM) if t.tax is tb.Tax.ITPAJD else t for t in CAND.terms))
        c = cert(candidate=moved, declared_candidate_total_cents=1_650_007, declared_saving_cents=99_993, provenance_breakdown_shown=True)
        self.rejected(c, cv.OUT_OF_SCOPE_UNDECLARED)

    def test_mezcla_de_procedencias_sin_desglose(self):
        cand = scenario("cand", estatal=600_000, is_cents=200_000)
        c = cert(candidate=cand, declared_candidate_total_cents=1_550_000, declared_saving_cents=200_000)
        self.rejected(c, cv.PROVENANCE_MIX)

    def test_termino_catala_sin_validacion_al_centimo(self):
        flojo = dataclasses.replace(IRPF, coverage_state="auditado")
        terms = tuple(dataclasses.replace(t, catala=flojo) if t.tax is tb.Tax.IRPF_ESTATAL else t for t in CAND.terms)
        self.rejected(cert(candidate=dataclasses.replace(CAND, terms=terms)), cv.PUBLICATION_RULE)

    def test_fuera_de_alcance_con_importe_para_colar_ahorro(self):
        terms = tuple(dataclasses.replace(t, amount_cents=-5_000_000) if t.tax is tb.Tax.IVA else t for t in CAND.terms)
        self.rejected(cert(candidate=dataclasses.replace(CAND, terms=terms), affected_out_of_scope=(tb.Tax.IVA,)), cv.PUBLICATION_RULE)

    # -- certificados ilegibles: fallan cerrados, sin llamar al evaluador
    def test_tipos_enganosos(self):
        def no_debe_llamarse(s, lv):
            raise AssertionError("el evaluador no debe ver un certificado malformado")

        for field, bad in (
            ("declared_saving_cents", 100_000.0), ("declared_saving_cents", True), ("cash_cost_cents", "150000"),
            ("available_liquidity_cents", None), ("provenance_breakdown_shown", 1), ("baseline", {"name": "x"}),
            ("levers", (object(),)), ("levers", (dataclasses.replace(PLAN, value=1.5),)),
            ("levers", (dataclasses.replace(PLAN, name=" "),)), ("levers", (dataclasses.replace(PLAN, domain=None),)),
        ):
            with self.subTest(field=field, bad=bad):
                r = cv.verify_certificate(cert(**{field: bad}), no_debe_llamarse)
                self.assertFalse(r.ok)
                self.assertEqual(r.codes, (cv.MALFORMED,))

    def test_importe_flotante_en_un_termino(self):
        terms = tuple(dataclasses.replace(t, amount_cents=900_000.0) if t.tax is tb.Tax.IRPF_ESTATAL else t for t in CAND.terms)
        self.assertEqual(cv.verify_certificate(cert(candidate=dataclasses.replace(CAND, terms=terms)), honest).codes, (cv.MALFORMED,))

    def test_objeto_que_no_es_un_certificado(self):
        self.assertEqual(cv.verify_certificate(object(), honest).codes, (cv.MALFORMED,))

    def test_varios_ataques_a_la_vez_se_acumulan(self):
        r = cv.verify_certificate(cert(levers=(PLAN, SOCIEDAD), cash_cost_cents=999_999, declared_saving_cents=1), honest)
        self.assertEqual({cv.LEVER_INCOMPATIBLE, cv.LIQUIDITY, cv.SAVING_MISMATCH}, set(r.codes))


class PerTaxReevaluationTest(unittest.TestCase):
    """Hallazgo #2: la reevaluación es por impuesto y el desglose verificado sale solo del evaluador."""

    def falseado(self):
        """Mismo ahorro total (1.000 €) que el certificado honesto, pero el candidato reparte el ahorro de otro modo:
        IRPF estatal +1.000 € y autonómico -2.000 € en vez de -1.000 € y 0 €."""
        cand = scenario("cand", estatal=1_100_000, autonomico=200_000)
        self.assertEqual(cand.total_cents(), CAND.total_cents())
        return cert(candidate=cand)

    def test_desglose_falseado_con_el_mismo_ahorro_total_se_rechaza(self):
        # el evaluador fiel del escenario real dice estatal 900.000 / autonómico 400.000
        verdadero = lambda s, lv: honest(CAND if s.name == "cand" else s, lv)  # noqa: E731
        r = cv.verify_certificate(self.falseado(), verdadero)
        self.assertFalse(r.ok)
        self.assertIn(cv.TAX_MISMATCH, r.codes)
        self.assertNotIn(cv.TOTAL_MISMATCH, r.codes)  # el total cuadra: solo lo caza la reevaluación por impuesto
        self.assertNotIn(cv.SAVING_MISMATCH, r.codes)
        self.assertIsNone(r.verified)
        self.assertEqual(sum("irpf_" in m for m in r.messages), 2)  # estatal y autonómico

    def test_el_total_correcto_no_basta_si_un_impuesto_no_coincide(self):
        r = cv.verify_certificate(cert(), with_override(IRPF_ESTATAL=800_000, IRPF_AUTONOMICO=500_000))
        self.assertIn(cv.TAX_MISMATCH, r.codes)

    def test_un_centimo_en_un_solo_impuesto_del_baseline(self):
        solo_base = lambda s, lv: honest(s, lv) | ({tb.Tax.COTIZACIONES_SS: 350_001} if s.name == "base" else {})  # noqa: E731
        r = cv.verify_certificate(cert(), solo_base)
        self.assertIn(cv.TAX_MISMATCH, r.codes)

    def test_delta_verificado_sale_del_evaluador(self):
        calls = []

        def evaluador(s, lv):
            calls.append(s.name)
            return honest(s, lv)

        r = cv.verify_certificate(cert(), evaluador)
        self.assertTrue(r.ok, r.messages)
        self.assertEqual(calls, ["base", "cand"])
        self.assertEqual(r.verified.delta_by_tax_cents, {"irpf_estatal": -100_000, "irpf_autonomico": 0,
                                                         "impuesto_sociedades": 0, "cotizaciones_ss": 0})
        self.assertEqual(sum(r.verified.delta_by_tax_cents.values()), -r.verified.saving_cents)


class CoverageMatrixTest(unittest.TestCase):
    """Hallazgo #2 (cierre): el certificado no puede declarar `validado_aeat` sobre lo que la matriz tiene en otro estado."""

    REAL = Path(__file__).resolve().parents[2] / "docs" / "COVERAGE.md"

    def test_modulo_auditado_en_la_matriz_no_puede_declararse_validado(self):
        # sintético: el certificado declara `validado_aeat` y la matriz lo tiene en `auditado`
        r = cv.verify_certificate(cert(), honest, coverage={"Filing_obligation_and_modelo100": "auditado",
                                                            "Galicia_tax_liability": "validado_aeat"})
        self.assertFalse(r.ok)
        self.assertIn(cv.COVERAGE_NOT_VALIDATED, r.codes)
        self.assertIn("auditado", " ".join(r.messages))
        self.assertIsNone(r.verified)

    def test_contra_la_matriz_real_de_coverage_md(self):
        import trust_budget as trust

        coverage = trust.load_coverage_states(self.REAL)
        self.assertEqual(coverage.get("Filing_obligation_and_modelo100"), "auditado")  # estado real hoy
        r = cv.verify_certificate(cert(), honest, coverage=coverage)
        self.assertIn(cv.COVERAGE_NOT_VALIDATED, r.codes)
        self.assertFalse(r.ok)

    def test_modulo_ausente_o_matriz_vacia_falla_cerrado(self):
        for coverage in ({}, {"Otro_modulo": "validado_aeat"}):
            r = cv.verify_certificate(cert(), honest, coverage=coverage)
            self.assertIn(cv.COVERAGE_NOT_VALIDATED, r.codes)

    def test_matriz_con_los_modulos_validados_pasa(self):
        ok = {"Filing_obligation_and_modelo100": "validado_aeat", "Galicia_tax_liability": "validado_aeat"}
        # Con el registro real, el texto libre `GOLDEN` no acredita nada y rechaza.
        rejected = cv.verify_certificate(cert(), honest, coverage=ok)
        self.assertFalse(rejected.ok)
        self.assertIn(cv.GOLDEN_EVIDENCE_UNVERIFIED, rejected.codes)
        # Con un registro inyectado que acredita ambos módulos y scopes, pasa.
        fixture = registry.GoldenRegistry((
            registry.GoldenCase(
                ref=GOLDEN[0],
                case_id=GOLDEN[0],
                case_status=None,
                kind=registry.KIND_OFFICIAL,
                executable=True,
                covers={
                    "Filing_obligation_and_modelo100": frozenset({"Modelo100StateReturn"}),
                    "Galicia_tax_liability": frozenset({"Modelo100StateReturn"}),
                },
            ),
        ))
        r = cv.verify_certificate(cert(), honest, coverage=ok, golden_registry=fixture)
        self.assertTrue(r.ok, r.messages)

    def test_sin_coverage_no_se_comprueba(self):
        self.assertTrue(cv.verify_certificate(cert(), honest).ok)

    def test_el_optimizador_propaga_la_matriz(self):
        build = lambda b, best: cert()  # noqa: E731
        with self.assertRaises(optimizer.CertificateRejected) as ctx:
            optimizer.optimize_discrete_verified(
                {"cand": CAND}.values(), lambda s: 1_650_000, BASE, build, honest, coverage={})
        self.assertIn(cv.COVERAGE_NOT_VALIDATED, ctx.exception.verification.codes)


class GoldenEvidenceRegistryTest(unittest.TestCase):
    """Costura cert_verifier <-> aeat_evidence_registry: `validado_aeat` exige golden real, oficial y del módulo."""

    MIN_MODULE = "Minimo_personal"
    MIN_SCOPE = "TaxpayerPersonalAllowance"
    EMP_MODULE = "Employment_net"
    EMP_SCOPE = "NetEmploymentIncome"
    REAL_COVERAGE = {MIN_MODULE: "validado_aeat", EMP_MODULE: "validado_aeat"}

    def cert_with_sources(self, estatal_source: tb.CatalaSource, autonomico_source: tb.CatalaSource | None = None):
        auto = autonomico_source or tb.CatalaSource(
            self.EMP_MODULE, self.EMP_SCOPE, "net_employment_income", "validado_aeat",
            ("aeat_caso_practico_trabajo",),
        )

        def make_scenario(name: str, estatal_cents: int) -> tb.Scenario:
            terms = [
                tb.ObjectiveTerm(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, estatal_cents, catala=estatal_source),
                tb.ObjectiveTerm(tb.Tax.IRPF_AUTONOMICO, tb.Provenance.CATALA, 400_000, catala=auto),
                tb.ObjectiveTerm(tb.Tax.IMPUESTO_SOCIEDADES, tb.Provenance.PARAMETRICO, 0, parameter=IS_PARAM),
                tb.ObjectiveTerm(tb.Tax.COTIZACIONES_SS, tb.Provenance.PARAMETRICO, 350_000, parameter=SS_PARAM),
            ]
            terms += [tb.ObjectiveTerm(t, tb.Provenance.FUERA_DE_ALCANCE, None, out_of_scope_reason="sin módulo ni parámetro") for t in OUT]
            return tb.Scenario(name, tuple(terms))

        return cert(baseline=make_scenario("base", 1_000_000), candidate=make_scenario("cand", 900_000))

    def test_golden_oficial_real_que_cubre_modulo_y_scope_pasa(self):
        src = tb.CatalaSource(
            self.MIN_MODULE, self.MIN_SCOPE, "taxpayer_personal_allowance", "validado_aeat",
            ("aeat_minimo_personal_familiar",),
        )
        r = cv.verify_certificate(self.cert_with_sources(src), honest, coverage=self.REAL_COVERAGE)
        self.assertTrue(r.ok, r.messages)

    def test_rechaza_referencias_inexistentes_sinteticas_documentales_y_de_otro_modulo(self):
        casos = {
            "inexistente": (self.MIN_MODULE, self.MIN_SCOPE, ("NO_EXISTE",), "no existe en tests/golden_aeat/"),
            "vacia": (self.MIN_MODULE, self.MIN_SCOPE, (), "no cita ningún caso de contraste oficial"),
            "sintetico": (
                "Differential_deductions", "MaternityDeduction",
                ("lirpf_2026_w1_17_deduccion_por_maternidad",), "es sintético",
            ),
            "otro_modulo": (self.MIN_MODULE, self.MIN_SCOPE, ("aeat_caso_practico_trabajo",), "no cubre el módulo"),
            "otro_scope": (self.EMP_MODULE, "MaternityDeduction", ("aeat_caso_practico_trabajo",), "no el scope"),
            "documental": ("State_gross_tax", "StateGrossTax", ("aeat_cuota_integra_estatal",), "solo documental"),
        }
        for nombre, (mod, scope, refs, expected_fragment) in casos.items():
            src = tb.CatalaSource(mod, scope, "out", "validado_aeat", refs)
            cov = {**self.REAL_COVERAGE, mod: "validado_aeat"}
            with self.subTest(caso=nombre, via="coverage"):
                r = cv.verify_certificate(self.cert_with_sources(src), honest, coverage=cov)
                self.assertFalse(r.ok)
                self.assertIn(cv.GOLDEN_EVIDENCE_UNVERIFIED, r.codes)
                self.assertIn(expected_fragment, " ".join(r.messages))
                self.assertIsNone(r.verified)
            with self.subTest(caso=nombre, via="golden_registry_solo"):
                r2 = cv.verify_certificate(self.cert_with_sources(src), honest, golden_registry=registry.default_registry())
                self.assertFalse(r2.ok)
                self.assertIn(cv.GOLDEN_EVIDENCE_UNVERIFIED, r2.codes)
                self.assertIn(expected_fragment, " ".join(r2.messages))

    def test_el_optimizador_propaga_golden_registry_y_rechaza_no_existe(self):
        src = tb.CatalaSource(self.MIN_MODULE, self.MIN_SCOPE, "taxpayer_personal_allowance", "validado_aeat", ("NO_EXISTE",))
        c = self.cert_with_sources(src)
        with self.assertRaises(optimizer.CertificateRejected) as ctx:
            optimizer.optimize_discrete_verified(
                [c.candidate], lambda s: s.total_cents(), c.baseline,
                lambda b, best: c, honest,
                coverage=self.REAL_COVERAGE,
                golden_registry=registry.default_registry(),
            )
        self.assertIn(cv.GOLDEN_EVIDENCE_UNVERIFIED, ctx.exception.verification.codes)


class VerifiedOptimizerTest(unittest.TestCase):
    """Un solver adversarial no puede sacar un óptimo por `optimize_discrete_verified`."""

    SCENARIOS = {"a": 1_800_000, "b": 1_650_000, "c": 1_700_000}

    def build(self, _baseline, best, **over):
        """Constructor de certificados del solver (no es de confianza): aquí, el honesto."""
        fields = dict(candidate=scenario(best, estatal=self.SCENARIOS[best] - 750_000),
                      declared_candidate_total_cents=self.SCENARIOS[best],
                      declared_saving_cents=1_750_000 - self.SCENARIOS[best])
        return cert(**{**fields, **over})

    def certified(self, x):
        """Traduce lo que optimiza el solver (nombres, o el baseline ya `Scenario`) a la forma que se certifica."""
        return x if isinstance(x, tb.Scenario) else scenario(x, estatal=self.SCENARIOS[x] - 750_000)

    def run_optimizer(self, build, evaluator=honest, scenarios=None, **kw):
        return optimizer.optimize_discrete_verified(
            self.SCENARIOS if scenarios is None else scenarios, lambda name: self.SCENARIOS[name], BASE, build, evaluator,
            legal_levers=CATALOG, certified_scenario=self.certified, **kw)

    def test_emite_el_optimo_con_su_certificado(self):
        out = self.run_optimizer(self.build)
        self.assertEqual((out.result.best_scenario, out.result.min_tax_cents, out.result.evaluated_count), ("b", 1_650_000, 3))
        self.assertTrue(out.verification.ok)
        self.assertEqual(out.verification.verified.saving_cents, 100_000)
        self.assertEqual(out.certificate.candidate.name, "b")

    def test_un_solver_defectuoso_no_emite_nada(self):
        casos = {
            "ahorro": (lambda b, best: self.build(b, best, declared_saving_cents=0), cv.SAVING_MISMATCH),
            "liquidez": (lambda b, best: self.build(b, best, cash_cost_cents=10**9), cv.LIQUIDITY),
            "palanca": (lambda b, best: self.build(b, best, levers=(dataclasses.replace(PLAN, value=10**9),)), cv.LEVER_OUT_OF_DOMAIN),
        }
        for nombre, (build, code) in casos.items():
            with self.subTest(nombre), self.assertRaises(optimizer.CertificateRejected) as ctx:
                self.run_optimizer(build)
            self.assertIn(code, ctx.exception.verification.codes)

    def test_si_el_optimo_no_mejora_el_baseline_se_rechaza(self):
        peor = {"a": 1_800_000, "c": 1_900_000}
        with self.assertRaises(optimizer.CertificateRejected) as ctx:
            optimizer.optimize_discrete_verified(
                peor, lambda n: peor[n], BASE,
                lambda b, best: dataclasses.replace(self.build(b, "a"), candidate=scenario("a", estatal=1_050_000)),
                honest, legal_levers=CATALOG, certified_scenario=self.certified)
        self.assertIn(cv.NOT_IMPROVING, ctx.exception.verification.codes)

    # -- vínculo certificado <-> óptimo (hallazgo #1 de la auditoría)
    def test_certificado_de_otro_escenario_no_pasa(self):
        """El óptimo es «b» (16.500 € en la escala sintética del test); el solver certifica «c», que es válido pero otro."""
        def otro_escenario(baseline, best):
            return self.build(baseline, "c")  # certificado coherente y verificable, pero de «c» (1.700.000)

        with self.assertRaises(optimizer.CertificateRejected) as ctx:
            self.run_optimizer(otro_escenario)
        self.assertIn(cv.CANDIDATE_NOT_WINNER, ctx.exception.verification.codes)
        self.assertIn(cv.TOTAL_NOT_OPTIMUM, ctx.exception.verification.codes)

    def test_certificado_de_otro_total_con_el_mismo_nombre_no_pasa(self):
        """Candidato llamado igual que el ganador pero con términos de otra cifra (16.500 € frente a 16.000 €)."""
        def mismo_nombre(baseline, best):
            caro = scenario(best, estatal=self.SCENARIOS[best] - 750_000 + 50_000)
            return self.build(baseline, best, candidate=caro, declared_candidate_total_cents=self.SCENARIOS[best] + 50_000,
                              declared_saving_cents=1_750_000 - self.SCENARIOS[best] - 50_000)

        with self.assertRaises(optimizer.CertificateRejected) as ctx:
            self.run_optimizer(mismo_nombre)
        codes = ctx.exception.verification.codes
        self.assertIn(cv.CANDIDATE_NOT_WINNER, codes)
        self.assertIn(cv.TOTAL_NOT_OPTIMUM, codes)

    def test_certificado_de_otro_baseline_no_pasa(self):
        inflado = scenario("base", estatal=1_200_000)  # un baseline mayor infla el ahorro del óptimo
        def otro_baseline(baseline, best):
            return self.build(baseline, best, **{"baseline": inflado, "declared_baseline_total_cents": 1_950_000,
                                                 "declared_saving_cents": 1_950_000 - self.SCENARIOS[best]})

        with self.assertRaises(optimizer.CertificateRejected) as ctx:
            self.run_optimizer(otro_baseline)
        self.assertEqual(ctx.exception.verification.codes, (cv.BASELINE_NOT_BOUND,))

    def test_total_verificado_distinto_del_minimo_del_optimizador(self):
        """El solver optimizó con una cifra (`min_tax_cents`) que el evaluador independiente no confirma."""
        otra_cifra = {"a": 1_800_000, "b": 1_640_000, "c": 1_700_000}  # el solver cree que «b» cuesta 16.400 €
        with self.assertRaises(optimizer.CertificateRejected) as ctx:
            optimizer.optimize_discrete_verified(
                otra_cifra, lambda n: otra_cifra[n], BASE, self.build, honest, legal_levers=CATALOG, certified_scenario=self.certified)
        self.assertEqual(ctx.exception.verification.codes, (cv.TOTAL_NOT_OPTIMUM,))

    def test_escenarios_sin_traduccion_fallan_cerrados(self):
        with self.assertRaises(TypeError):
            optimizer.optimize_discrete_verified(
                self.SCENARIOS, lambda n: self.SCENARIOS[n], BASE, self.build, honest, legal_levers=CATALOG)

    def test_optimo_con_escenarios_ya_certificables(self):
        escenarios = {s.name: s for s in (scenario("x", estatal=950_000), scenario("y", estatal=900_000))}
        out = optimizer.optimize_discrete_verified(
            escenarios.values(), lambda s: s.total_cents(), BASE,
            lambda b, best: cert(candidate=best, declared_candidate_total_cents=best.total_cents(),
                                 declared_saving_cents=1_750_000 - best.total_cents()),
            honest, legal_levers=CATALOG)
        self.assertEqual(out.result.best_scenario.name, "y")
        self.assertEqual(out.verification.verified.candidate_total_cents, out.result.min_tax_cents)

    def test_sin_escenarios_sigue_siendo_error_de_valor(self):
        with self.assertRaises(ValueError):
            self.run_optimizer(self.build, scenarios={})

    def test_optimize_discrete_conserva_su_contrato(self):
        r = optimizer.optimize_discrete([3, 1, 2], lambda x: x * 100)
        self.assertEqual((r.best_scenario, r.min_tax_cents, r.evaluated_count), (1, 100, 3))


if __name__ == "__main__":
    unittest.main()
