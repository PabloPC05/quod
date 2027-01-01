"""Catálogo de palancas (`engine/levers.py`): dominios, incompatibilidades, costes de caja y rupturas.

Dos familias de pruebas:

- **Contrato del catálogo**: dominios, simetría de las incompatibilidades, coste de caja en enteros,
  puntos de ruptura y conversión a `cert_verifier.LeverDomain` (el catálogo de confianza del verificador).
- **Trazabilidad legal**: cada tope numérico del catálogo se contrasta con el texto literal de `sources/`
  (art. 52, art. 42.3, DT 18.ª vía art. 68.1 a 31-12-2012). Si el BOE fijado cambia, estas pruebas fallan
  en lugar de dejar un tope obsoleto en silencio.

Se ejecutan con `python3 -m unittest tests/engine/test_levers.py` o con pytest. Los casos son sintéticos:
ni los importes ni las rentas son evidencia fiscal, solo ejercitan el contrato.
"""

from __future__ import annotations

import dataclasses
import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ENGINE_DIR = REPO_ROOT / "engine"
if str(ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(ENGINE_DIR))

import cert_verifier as cv  # noqa: E402
import levers as lv  # noqa: E402
import total_burden as tb  # noqa: E402

ALL_FACTORIES = (
    lv.joint_filing,
    lv.minimum_allocation,
    lv.loss_compensation_choice,
    lv.reinvestment_exemption,
    lv.pension_plan_contribution,
    lv.flexible_compensation,
    lv.pre2013_mortgage_amortization,
    lambda: lv.tax_loss_harvesting(unrealised_loss_cents=1_000_000, offsettable_gains_cents=300_000, capital_income_cents=400_000),
)


def discrete(**over) -> lv.LeverSpec:
    fields = dict(name="d", kind=lv.DISCRETE, legal_ref="art. 1 LIRPF", deadline="31/12", allowed_values=(0, 1))
    fields.update(over)
    return lv.LeverSpec(**fields)


def continuous(**over) -> lv.LeverSpec:
    fields = dict(name="c", kind=lv.CONTINUOUS, legal_ref="art. 1 LIRPF", deadline="31/12", max_value=100_000)
    fields.update(over)
    return lv.LeverSpec(**fields)


class CatalogContentTest(unittest.TestCase):
    def test_las_ocho_palancas_de_la_oleada_7(self):
        names = {f().name for f in ALL_FACTORIES}
        self.assertEqual(names, {
            "joint_filing", "minimum_allocation", "loss_compensation_choice", "reinvestment_exemption",
            "pension_plan_contribution", "flexible_compensation", "pre2013_mortgage_amortization", "tax_loss_harvesting",
        })

    def test_niveles_discretas_y_continuas(self):
        self.assertTrue(all(s.is_discrete for s in lv.discrete_specs()))
        self.assertEqual(len(lv.discrete_specs()), 4)
        for f in (lv.pension_plan_contribution, lv.flexible_compensation, lv.pre2013_mortgage_amortization):
            self.assertEqual(f().kind, lv.CONTINUOUS)

    def test_cada_palanca_cita_su_articulo(self):
        refs = {
            "joint_filing": "arts. 82 a 84", "minimum_allocation": "arts. 58 a 61", "loss_compensation_choice": "art. 49",
            "reinvestment_exemption": "art. 38", "pension_plan_contribution": "art. 52",
            "flexible_compensation": "art. 42.3", "pre2013_mortgage_amortization": "DT 18.ª", "tax_loss_harvesting": "49.1",
        }
        for factory in ALL_FACTORIES:
            spec = factory()
            with self.subTest(spec.name):
                self.assertIn(refs[spec.name], spec.legal_ref)
                self.assertTrue(spec.preconditions, "toda palanca declara los hechos que el Planner debe acreditar")

    def test_el_catalogo_completo_es_coherente_y_se_convierte_a_lever_domain(self):
        specs = [f() for f in ALL_FACTORIES]
        catalog = lv.build_legal_catalog(specs)
        self.assertEqual(set(catalog), {s.name for s in specs})
        self.assertTrue(all(isinstance(d, cv.LeverDomain) for d in catalog.values()))
        for s in specs:
            self.assertEqual(catalog[s.name], s.domain())

    def test_joint_filing_y_minimum_allocation_son_incompatibles_en_ambos_sentidos(self):
        self.assertEqual(lv.joint_filing().domain().incompatible_with, ("minimum_allocation",))
        self.assertEqual(lv.minimum_allocation().domain().incompatible_with, ("joint_filing",))

    def test_dominios_discretos(self):
        self.assertEqual(lv.joint_filing().domain(), cv.LeverDomain(0, 1, (0, 1), ("minimum_allocation",)))
        self.assertEqual(lv.minimum_allocation().domain().allowed_values, (0, 1, 2))
        self.assertEqual(lv.loss_compensation_choice().domain(), cv.LeverDomain(0, 1, (0, 1)))
        self.assertEqual(lv.reinvestment_exemption().domain(), cv.LeverDomain(0, 1, (0, 1)))

    def test_impuestos_afectados_son_terminos_de_total_burden(self):
        for factory in ALL_FACTORIES:
            spec = factory()
            with self.subTest(spec.name):
                self.assertTrue(all(isinstance(t, tb.Tax) for t in spec.affected_taxes))
                self.assertIn(tb.Tax.IRPF_ESTATAL, spec.affected_taxes)
        self.assertIn(tb.Tax.COTIZACIONES_SS, lv.flexible_compensation().affected_taxes)
        self.assertIn(tb.Tax.ITPAJD, lv.reinvestment_exemption().affected_taxes)

    def test_los_plazos_son_validos(self):
        self.assertEqual({f().deadline for f in ALL_FACTORIES}, {"31/12", "fin_campana", "plazo_reglamentario"})


class LimitsTest(unittest.TestCase):
    """Los topes 2026 en céntimos y sus rupturas."""

    def test_planes_de_pensiones_tope_general(self):
        spec = lv.pension_plan_contribution()
        self.assertEqual((spec.min_value, spec.max_value), (0, 150_000))
        self.assertEqual(spec.breakpoints_cents, (150_000,))
        self.assertEqual(spec.cash_cost_cents(150_000), 150_000)  # una aportación cuesta lo que se aporta
        self.assertEqual(spec.cash_cost_cents(0), 0)

    def test_planes_de_pensiones_30_por_ciento_de_los_rendimientos(self):
        self.assertEqual(lv.pension_plan_contribution(net_work_and_activity_income_cents=300_000).max_value, 90_000)
        self.assertEqual(lv.pension_plan_contribution(net_work_and_activity_income_cents=300_001).max_value, 90_000)  # a la baja
        self.assertEqual(lv.pension_plan_contribution(net_work_and_activity_income_cents=10_000_000).max_value, 150_000)
        self.assertEqual(lv.pension_plan_contribution(net_work_and_activity_income_cents=-5).max_value, 0)

    def test_planes_de_pensiones_cuadro_de_la_contribucion_empresarial(self):
        def own(e, **kw):
            return lv.pension_plan_contribution(employer_contribution_cents=e, **kw).max_value

        # contribución <= 500 €: el trabajador puede aportar 2,5 veces (incremento = E + 2,5E)
        self.assertEqual(own(30_000), 150_000 + 30_000 + 75_000 - 30_000)
        # entre 500,01 y 1.500 €: 1.250 € + 0,25 * (E - 500 €)
        self.assertEqual(own(100_000), 150_000 + 100_000 + 137_500 - 100_000)
        # más de 1.500 €: multiplicador 1
        self.assertEqual(own(200_000), 150_000 + 200_000 + 200_000 - 200_000)
        # >60.000 € de la empresa que contribuye: multiplicador 1 siempre
        self.assertEqual(own(30_000, employer_gross_over_60000=True), 150_000 + 30_000 + 30_000 - 30_000)
        # el incremento tiene techo de 8.500 €
        self.assertEqual(lv.pension_plan_limit_cents(employer_contribution_cents=5_000_000), 150_000 + 850_000)
        self.assertEqual(own(5_000_000), 0)  # ya no cabe nada propio

    def test_planes_de_pensiones_autonomos_y_techo_comun(self):
        self.assertEqual(lv.pension_plan_contribution(self_employed_increment=True).max_value, 150_000 + 425_000)
        # incrementos 1.º y 2.º suman más de 8.500 €: el techo común los recorta
        self.assertEqual(
            lv.pension_plan_limit_cents(employer_contribution_cents=500_000, self_employed_increment=True),
            150_000 + 850_000,
        )

    def test_planes_de_pensiones_ruptura_donde_acaba_el_tope_general(self):
        spec = lv.pension_plan_contribution(employer_contribution_cents=100_000)
        self.assertEqual(spec.breakpoints_cents, (50_000, spec.max_value))  # 1.500 € - 1.000 € de la empresa

    def test_planes_de_pensiones_treinta_por_ciento_tope_del_total(self):
        # ADR 088 (criterio AEAT): el 30 % es tope del total, no se suma a la letra b)
        # incrementada. Rendimientos de 6.000 € (30 % = 1.800 €) y contribución empresarial de
        # 400 € (incremento de 400 + 1.000 = 1.400 €): el límite es min(1.800; 1.500 + 1.400)
        # = 1.800 €; la lectura anterior daría min(1.800; 1.500) + 1.400 = 2.900 €.
        self.assertEqual(
            lv.pension_plan_limit_cents(
                net_work_and_activity_income_cents=600_000, employer_contribution_cents=40_000
            ),
            180_000,
        )

    def test_retribucion_flexible(self):
        spec = lv.flexible_compensation()
        self.assertEqual(spec.max_value, 50_000 + 150_000)  # 500 € de seguro + 1.500 € de transporte
        self.assertEqual(spec.breakpoints_cents, (50_000, 200_000))
        spec = lv.flexible_compensation(health_insured_persons=2, health_insured_disabled_persons=1, include_transport=False)
        self.assertEqual(spec.max_value, 2 * 50_000 + 150_000)
        self.assertEqual(lv.flexible_compensation(health_insured_persons=0, include_transport=False).max_value, 0)
        with self.assertRaises(lv.CatalogError):
            lv.flexible_compensation(health_insured_persons=-1)

    def test_hipoteca_pre_2013(self):
        spec = lv.pre2013_mortgage_amortization()
        self.assertEqual((spec.max_value, spec.breakpoints_cents), (904_000, (904_000,)))
        self.assertEqual(lv.pre2013_mortgage_amortization(regular_payments_cents=500_000).max_value, 404_000)
        full = lv.pre2013_mortgage_amortization(regular_payments_cents=904_000)
        self.assertEqual((full.max_value, full.breakpoints_cents), (0, ()))
        self.assertEqual(lv.pre2013_mortgage_amortization(regular_payments_cents=2_000_000).max_value, 0)
        with self.assertRaises(lv.CatalogError):
            lv.pre2013_mortgage_amortization(regular_payments_cents=-1)

    def test_tax_loss_harvesting_rupturas_del_art_49(self):
        spec = lv.tax_loss_harvesting(unrealised_loss_cents=1_000_000, offsettable_gains_cents=300_000, capital_income_cents=400_000)
        # compensación íntegra hasta las ganancias; después, solo el 25 % de los rendimientos del capital mobiliario
        self.assertEqual(spec.breakpoints_cents, (300_000, 400_000, 1_000_000))
        small = lv.tax_loss_harvesting(unrealised_loss_cents=200_000, offsettable_gains_cents=300_000)
        self.assertEqual(small.breakpoints_cents, (200_000,))  # las ganancias (3.000 €) quedan fuera del dominio
        self.assertEqual(small.max_value, 200_000)
        with self.assertRaises(lv.CatalogError):
            lv.tax_loss_harvesting(unrealised_loss_cents=-1)

    def test_coste_de_caja_por_puntos_basicos_redondea_al_alza(self):
        spec = lv.tax_loss_harvesting(unrealised_loss_cents=1_000_000, transaction_cost_bps=25)
        self.assertEqual(spec.cash_cost_cents(0), 0)
        self.assertEqual(spec.cash_cost_cents(10_000), 25)
        self.assertEqual(spec.cash_cost_cents(10_001), 26)  # ceil(25,0025): nunca subestima la liquidez
        self.assertEqual(lv.tax_loss_harvesting(unrealised_loss_cents=100).cash_cost_cents(100), 0)

    def test_reinversion_compromete_el_importe_reinvertido(self):
        spec = lv.reinvestment_exemption(reinvested_amount_cents=25_000_000)
        self.assertEqual((spec.cash_cost_cents(0), spec.cash_cost_cents(1)), (0, 25_000_000))
        self.assertEqual(lv.reinvestment_exemption().cash_cost_cents(1), 0)


class LegalTextTraceabilityTest(unittest.TestCase):
    """Cada tope del catálogo está en el texto literal fijado en `sources/MANIFEST.json`."""

    @classmethod
    def setUpClass(cls):
        manifest = json.loads((REPO_ROOT / "sources" / "MANIFEST.json").read_text(encoding="utf-8"))
        paths = {n["id"]: REPO_ROOT / n["local_path"] for n in manifest["norms"] if "local_path" in n}
        cls.current = paths.get("LIRPF_35_2006")
        cls.pre2013 = paths.get("LIRPF_35_2006_PRE2013")

    def read(self, path):
        if path is None or not path.exists():
            self.skipTest(f"falta el texto fijado: {path}")
        return path.read_text(encoding="utf-8")

    def test_art_52_topes_de_las_aportaciones(self):
        text = self.read(self.current)
        for literal in ("b) 1.500 euros anuales.", "En 8.500 euros anuales", "En 4.250 euros anuales",
                        "la cuantía máxima de reducción por aplicación de los incrementos previstos en los números 1.º y 2.º anteriores será de 8.500 euros anuales",
                        "a) El 30 por 100 de la suma de los rendimientos netos del trabajo y de actividades económicas"):
            self.assertIn(literal, text)
        self.assertEqual((lv.PENSION_BASE_LIMIT_CENTS, lv.PENSION_EMPLOYER_INCREMENT_CENTS,
                          lv.PENSION_SELF_EMPLOYED_INCREMENT_CENTS, lv.PENSION_INCOME_SHARE_PERCENT),
                         (150_000, 850_000, 425_000, 30))

    def test_art_42_3_topes_de_la_retribucion_flexible(self):
        text = self.read(self.current)
        self.assertIn("no excedan de 500 euros anuales por cada una de las personas señaladas en el párrafo anterior o de 1.500 euros para cada una de ellas con discapacidad", text)
        self.assertIn("con el límite de 1.500 euros anuales para cada trabajador", text)
        self.assertEqual((lv.HEALTH_INSURANCE_LIMIT_CENTS, lv.HEALTH_INSURANCE_DISABLED_LIMIT_CENTS, lv.TRANSPORT_LIMIT_CENTS),
                         (50_000, 150_000, 150_000))

    def test_art_49_compensacion_cruzada_del_25_por_ciento(self):
        text = self.read(self.current)
        self.assertIn("con el límite del 25 por ciento de dicho saldo positivo", text)
        self.assertEqual(lv.LOSS_CROSS_COMPENSATION_PERCENT, 25)

    def test_dt_18_base_maxima_de_9040_euros_en_la_redaccion_de_2012(self):
        self.assertIn("Disposición transitoria decimoctava. Deducción por inversión en vivienda habitual", self.read(self.current))
        self.assertIn("La base máxima de esta deducción será de 9.040 euros anuales", self.read(self.pre2013))
        self.assertEqual(lv.DT18_BASE_LIMIT_CENTS, 904_000)

    def test_art_82_61_y_38_estan_en_el_texto(self):
        text = self.read(self.current)
        for heading in ("Artículo 82. Tributación conjunta.", "Artículo 61. Normas comunes para la aplicación del mínimo",
                        "Artículo 38. Ganancias excluidas de gravamen en supuestos de reinversión."):
            self.assertIn(heading, text)


class SpecValidationTest(unittest.TestCase):
    def rejects(self, factory, fragment, **over):
        with self.assertRaises(lv.CatalogError) as ctx:
            factory(**over)
        self.assertIn(fragment, str(ctx.exception))

    def test_importes_float_o_bool_se_rechazan(self):
        self.rejects(continuous, "enteros (céntimos)", max_value=1_000.5)
        self.rejects(continuous, "enteros (céntimos)", breakpoints_cents=(5.0,))
        self.rejects(discrete, "enteros (céntimos)", allowed_values=(False, True))

    def test_campos_obligatorios(self):
        self.rejects(discrete, "`kind`", kind="mixta")
        self.rejects(discrete, "nombre vacío", name=" ")
        self.rejects(discrete, "`legal_ref`", legal_ref="")
        self.rejects(discrete, "`deadline`", deadline="31-12")
        self.rejects(discrete, "`deadline`", deadline="32/12")
        self.rejects(discrete, "`deadline`", deadline="")
        self.rejects(discrete, "`affected_taxes`", affected_taxes=())
        self.rejects(discrete, "`affected_taxes`", affected_taxes=("irpf",))
        self.rejects(discrete, "precondición vacía", preconditions=("",))

    def test_dominio(self):
        self.rejects(continuous, "dominio vacío", min_value=10, max_value=5, neutral_value=10)
        self.rejects(discrete, "valor neutro", neutral_value=7)
        self.rejects(discrete, "al menos dos valores", allowed_values=(0,))
        self.rejects(discrete, "ordenados, sin repetidos", allowed_values=(1, 0))
        self.rejects(discrete, "fuera de [min_value, max_value]", allowed_values=(0, 5))
        self.rejects(discrete, "puntos de ruptura", breakpoints_cents=(1,))
        self.rejects(continuous, "no lleva `allowed_values`", allowed_values=(0, 1))
        self.rejects(continuous, "es su mínimo", neutral_value=50)

    def test_rupturas_ordenadas_y_dentro_del_dominio(self):
        self.rejects(continuous, "ordenado y sin repetidos", breakpoints_cents=(5, 5))
        self.rejects(continuous, "ordenado y sin repetidos", breakpoints_cents=(9, 5))
        self.rejects(continuous, "fuera del dominio", breakpoints_cents=(100_001,))
        self.assertEqual(continuous(breakpoints_cents=(0, 100_000)).breakpoints_cents, (0, 100_000))

    def test_incompatibilidad_consigo_misma_o_repetida(self):
        self.rejects(discrete, "consigo misma", incompatible_with=("d",))
        self.rejects(discrete, "repetidas", incompatible_with=("x", "x"))

    def test_coste_de_caja_invalido(self):
        self.rejects(continuous, "invocable", cash_cost=5)
        self.rejects(continuous, "enteros no negativos", cash_cost=lambda v: -1)
        self.rejects(continuous, "enteros no negativos", cash_cost=lambda v: 0.5)
        self.rejects(continuous, "falla en los extremos", cash_cost=lambda v: 1 // 0)
        with self.assertRaises(ValueError):
            lv.CashCostModel(numerator=1, denominator=0)
        with self.assertRaises(ValueError):
            lv.CashCostModel(fixed_cents=-1)
        with self.assertRaises(ValueError):
            lv.CashCostModel(numerator=0.5)

    def test_coste_de_caja_y_valores_fuera_de_dominio(self):
        spec = continuous(cash_cost=lv.AMOUNT)
        self.assertEqual(spec.cash_cost_cents(100_000), 100_000)
        for bad in (-1, 100_001, 1.5, True):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                spec.cash_cost_cents(bad)
            with self.subTest(applied=bad), self.assertRaises(ValueError):
                spec.applied(bad)
        self.assertEqual(spec.applied(7), cv.AppliedLever("c", 7, spec.domain()))
        self.assertTrue(spec.is_neutral(0) and not spec.is_neutral(1))
        discrete_spec = discrete(allowed_values=(0, 2), max_value=2)
        self.assertTrue(discrete_spec.contains(2) and not discrete_spec.contains(1))
        self.assertEqual(discrete_spec.candidate_values(), (0, 2))
        self.assertEqual(spec.candidate_values(), (0, 100_000))

    def test_la_palanca_es_inmutable(self):
        with self.assertRaises(dataclasses.FrozenInstanceError):
            lv.joint_filing().name = "otra"  # type: ignore[misc]


class CatalogValidationTest(unittest.TestCase):
    def test_incompatibilidad_asimetrica_se_rechaza(self):
        a, b = discrete(name="a", incompatible_with=("b",)), discrete(name="b")
        errors = lv.validate_catalog([a, b])
        self.assertEqual(len(errors), 1)
        self.assertIn("asimétrica", errors[0])
        with self.assertRaises(lv.CatalogError):
            lv.build_legal_catalog([a, b])

    def test_incompatibilidad_con_palanca_ausente(self):
        with self.assertRaises(lv.CatalogError) as ctx:
            lv.build_legal_catalog([discrete(name="a", incompatible_with=("fantasma",))])
        self.assertIn("fantasma", str(ctx.exception))

    def test_palanca_repetida(self):
        with self.assertRaises(lv.CatalogError) as ctx:
            lv.build_legal_catalog([discrete(name="a"), discrete(name="a")])
        self.assertIn("repetida", str(ctx.exception))

    def test_no_es_una_leverspec(self):
        with self.assertRaises(lv.CatalogError):
            lv.build_legal_catalog([cv.LeverDomain(0, 1)])  # type: ignore[list-item]

    def test_simetrica_se_acepta_y_merge_simetriza(self):
        a, b = discrete(name="a", incompatible_with=("b",)), discrete(name="b", incompatible_with=("a",))
        self.assertEqual(set(lv.build_legal_catalog([a, b])), {"a", "b"})
        left, right = lv.merge_incompatibilities([discrete(name="a"), discrete(name="b")], {"a": ["b"]})
        self.assertEqual((left.incompatible_with, right.incompatible_with), (("b",), ("a",)))
        lv.build_legal_catalog([left, right])  # ya es simétrico
        again = lv.merge_incompatibilities([left, right], {"a": ["b"]})
        self.assertEqual(again, (left, right))  # idempotente

    def test_index_by_name_valida_igual(self):
        self.assertEqual(set(lv.index_by_name(lv.discrete_specs())), {s.name for s in lv.discrete_specs()})
        with self.assertRaises(lv.CatalogError):
            lv.index_by_name([discrete(name="a", incompatible_with=("b",)), discrete(name="b")])


class VerifierCatalogTest(unittest.TestCase):
    """El catálogo es el de confianza de `verify_certificate(legal_levers=...)`."""

    IRPF = tb.CatalaSource("M", "S", "o", "validado_aeat", ("tests/golden_aeat cap. 15",))
    PARAM = tb.ParameterSource("cuota_fija", "1", "euros", "declarado por el usuario")

    def scenario(self, name, estatal):
        terms = [
            tb.ObjectiveTerm(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, estatal, catala=self.IRPF),
            tb.ObjectiveTerm(tb.Tax.IRPF_AUTONOMICO, tb.Provenance.CATALA, 1_000, catala=self.IRPF),
            tb.ObjectiveTerm(tb.Tax.COTIZACIONES_SS, tb.Provenance.PARAMETRICO, 1_000, parameter=self.PARAM),
        ]
        terms += [tb.ObjectiveTerm(t, tb.Provenance.FUERA_DE_ALCANCE, None, out_of_scope_reason="x")
                  for t in tb.Tax if t not in (tb.Tax.IRPF_ESTATAL, tb.Tax.IRPF_AUTONOMICO, tb.Tax.COTIZACIONES_SS)]
        return tb.Scenario(name, tuple(terms))

    def certify(self, applied, catalog):
        base, cand = self.scenario("base", 10_000), self.scenario("cand", 9_000)
        cert = cv.OptimizationCertificate(base, cand, tuple(applied), 0, 10**9, 12_000, 11_000, 1_000, True)

        def honest(scenario, _levers):
            return {t.tax: t.amount_cents for t in scenario.terms if t.provenance is not tb.Provenance.FUERA_DE_ALCANCE}

        return cv.verify_certificate(cert, honest, legal_levers=catalog)

    def test_palanca_en_su_tope_pasa_y_un_centimo_mas_no(self):
        spec = lv.pension_plan_contribution()
        catalog = lv.build_legal_catalog([spec])
        self.assertTrue(self.certify([spec.applied(150_000)], catalog).ok)
        too_much = cv.AppliedLever(spec.name, 150_001, spec.domain())
        self.assertIn(cv.LEVER_OUT_OF_DOMAIN, self.certify([too_much], catalog).codes)

    def test_dominio_alterado_por_el_solver(self):
        spec = lv.pension_plan_contribution()
        catalog = lv.build_legal_catalog([spec])
        widened = cv.AppliedLever(spec.name, 200_000, cv.LeverDomain(0, 1_000_000))
        self.assertIn(cv.LEVER_DOMAIN_TAMPERED, self.certify([widened], catalog).codes)

    def test_incompatibles_se_rechazan(self):
        joint, minimum = lv.joint_filing(), lv.minimum_allocation()
        catalog = lv.build_legal_catalog([joint, minimum])
        self.assertIn(cv.LEVER_INCOMPATIBLE, self.certify([joint.applied(1), minimum.applied(1)], catalog).codes)
        self.assertTrue(self.certify([joint.applied(1)], catalog).ok)

    def test_valor_no_permitido_en_palanca_discreta(self):
        minimum = lv.minimum_allocation()
        catalog = lv.build_legal_catalog([minimum, lv.joint_filing()])
        self.assertTrue(self.certify([minimum.applied(2)], catalog).ok)
        bad = cv.AppliedLever(minimum.name, 3, minimum.domain())
        self.assertIn(cv.LEVER_OUT_OF_DOMAIN, self.certify([bad], catalog).codes)


if __name__ == "__main__":
    unittest.main()
