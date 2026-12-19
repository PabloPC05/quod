"""Solver de carga total (`engine/solver.py`): Nivel 1, Nivel 2, presupuesto de caja y verificación.

Qué se comprueba, y por qué vale:

1. **Nivel 1 contra fuerza bruta.** El óptimo discreto coincide con la enumeración exhaustiva del producto
   de palancas filtrada por incompatibilidad y liquidez; la poda cuenta lo que descarta.
2. **Nivel 2 contra fuerza bruta céntimo a céntimo.** En un dominio de 1.500 € se evalúan los 150.001 valores:
   el solver da el mismo óptimo. Un precipicio entre dos puntos de rejilla (salto de tramo) solo se encuentra
   con los puntos de ruptura inyectados; una rejilla uniforme sin ellos devuelve «sin recomendación».
3. **Presupuesto de caja.** Con liquidez compartida gana la palanca de mayor ROI fiscal; un céntimo de
   liquidez menos cambia el resultado y nunca se rebasa.
4. **Carga total, no impuesto aislado.** Una palanca que baja el IRPF 500 € pero sube cotizaciones o patrimonio
   600 € no se recomienda.
5. **Verificación obligatoria (Rattle).** Todo ganador pasa por `cert_verifier.verify_certificate` con el
   catálogo legal; si el verificador lo rechaza, el resultado es `NoRecommendation` y no lleva ninguna cifra.

Los casos son **sintéticos**: las escalas, rentas y ahorros son inventados y no son evidencia fiscal.
Se ejecutan con `python3 -m unittest tests/engine/test_solver.py` o con pytest.
"""

from __future__ import annotations

import itertools
import random
import sys
import unittest
from dataclasses import replace
from fractions import Fraction
from pathlib import Path
from unittest import mock

ENGINE_DIR = Path(__file__).resolve().parents[2] / "engine"
if str(ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(ENGINE_DIR))

import aeat_evidence_registry as registry  # noqa: E402
import bridge  # noqa: E402
import cert_verifier as cv  # noqa: E402
import levers as lv  # noqa: E402
import solver as sv  # noqa: E402
import total_burden as tb  # noqa: E402
import trust_budget as trust  # noqa: E402

T = tb.Tax
IRPF_E = tb.CatalaSource("Minimo_personal", "TaxpayerPersonalAllowance", "taxpayer_personal_allowance", "validado_aeat",
                         ("aeat_minimo_personal_familiar",))
IRPF_A = tb.CatalaSource("Employment_net", "NetEmploymentIncome", "net_employment_income", "validado_aeat",
                         ("aeat_caso_practico_trabajo",))
REAL_COVERAGE = {"Minimo_personal": "validado_aeat", "Employment_net": "validado_aeat"}
SS = tb.ParameterSource("cuota_fija", "294.00", "euros/mes", "declarado por el usuario")
IP = tb.ParameterSource("tipo_efectivo", "0.002", "tipo", "declarado por el usuario")
FUERA = {T.IVA, T.IMPUESTO_SOCIEDADES, T.ISD, T.ITPAJD, T.TRIBUTOS_LOCALES}


def make_model(*, quantified_extra: frozenset[tb.Tax] = frozenset()) -> sv.ObjectiveModel:
    """IRPF (Catala), cotizaciones e IP/ITSGF (paramétricos) cuantificados; el resto, fuera de alcance."""
    terms = [
        tb.ObjectiveTerm(T.IRPF_ESTATAL, tb.Provenance.CATALA, 0, catala=IRPF_E),
        tb.ObjectiveTerm(T.IRPF_AUTONOMICO, tb.Provenance.CATALA, 0, catala=IRPF_A),
        tb.ObjectiveTerm(T.COTIZACIONES_SS, tb.Provenance.PARAMETRICO, 0, parameter=SS),
        tb.ObjectiveTerm(T.IP_ITSGF, tb.Provenance.PARAMETRICO, 0, parameter=IP),
    ]
    for tax in sorted(FUERA, key=lambda t: t.value):
        if tax in quantified_extra:
            terms.append(tb.ObjectiveTerm(tax, tb.Provenance.PARAMETRICO, 0, parameter=SS))
        else:
            terms.append(tb.ObjectiveTerm(tax, tb.Provenance.FUERA_DE_ALCANCE, None, out_of_scope_reason="sin módulo ni parámetro"))
    return sv.ObjectiveModel(tuple(terms))


MODEL = make_model()
BASE_E, BASE_A, BASE_SS, BASE_IP = 3_000_000, 1_500_000, 400_000, 100_000


def burden(estatal=BASE_E, autonomico=BASE_A, ss=BASE_SS, ip=BASE_IP) -> dict[tb.Tax, int]:
    return {T.IRPF_ESTATAL: estatal, T.IRPF_AUTONOMICO: autonomico, T.COTIZACIONES_SS: ss, T.IP_ITSGF: ip}


def total(by_tax) -> int:
    return sum(by_tax.values())


def solve(evaluate, specs, liquidity, **kw):
    return sv.solve(MODEL, evaluate, specs, available_liquidity_cents=liquidity, **kw)


def custom(name="c", *, max_value=1_000_000, breakpoints=(), cost=lv.AMOUNT, incompatible=()) -> lv.LeverSpec:
    return lv.LeverSpec(name, lv.CONTINUOUS, "art. 1 LIRPF (sintético)", "31/12", max_value=max_value,
                        breakpoints_cents=breakpoints, cash_cost=cost, incompatible_with=incompatible)


def alone(spec: lv.LeverSpec) -> lv.LeverSpec:
    """La palanca del catálogo sin su incompatibilidad, para probarla suelta (el catálogo exige las dos puntas)."""
    return replace(spec, incompatible_with=())


def custom_discrete(name, *, values=(0, 1), cost=lv.FREE, incompatible=()) -> lv.LeverSpec:
    return lv.LeverSpec(name, lv.DISCRETE, "art. 1 LIRPF (sintético)", "31/12", max_value=max(values),
                        allowed_values=tuple(values), cash_cost=cost, incompatible_with=incompatible)


class CountingEvaluator:
    """Envuelve un evaluador y cuenta llamadas: el verificador debe reevaluar por su cuenta."""

    def __init__(self, fn):
        self.fn, self.calls = fn, []

    def __call__(self, assignment):
        self.calls.append(dict(assignment))
        return self.fn(assignment)


# --------------------------------------------------------------------------- #
# Búsqueda de Fibonacci
# --------------------------------------------------------------------------- #


class FibonacciArgminTest(unittest.TestCase):
    def test_intervalos_pequenos_y_un_solo_punto(self):
        self.assertEqual(sv.fibonacci_argmin(lambda x: (x - 3) ** 2, 3, 3), 3)
        for lo, hi in itertools.product(range(0, 6), range(0, 6)):
            if lo <= hi:
                for t in range(lo - 1, hi + 2):
                    f = lambda x, t=t: abs(x - t)  # noqa: E731
                    expected = min(range(lo, hi + 1), key=lambda x: (f(x), x))
                    self.assertEqual(sv.fibonacci_argmin(f, lo, hi), expected, (lo, hi, t))

    def test_unimodales_aleatorias_coinciden_con_la_fuerza_bruta(self):
        rng = random.Random(20261219)
        for _ in range(400):
            lo = rng.randrange(-50, 50)
            hi = lo + rng.randrange(0, 400)
            t = rng.randrange(lo - 5, hi + 6)
            left, right = rng.randrange(1, 9), rng.randrange(1, 9)
            f = lambda x, t=t, left=left, right=right: (t - x) * left if x < t else (x - t) * right  # noqa: E731
            expected = min(range(lo, hi + 1), key=lambda x: (f(x), x))
            self.assertEqual(sv.fibonacci_argmin(f, lo, hi), expected, (lo, hi, t))

    def test_empates_en_el_minimo_devuelven_el_menor(self):
        f = lambda x: 0 if 40 <= x <= 60 else 10  # noqa: E731
        self.assertIn(sv.fibonacci_argmin(f, 0, 100), range(40, 61))
        self.assertEqual(sv.fibonacci_argmin(lambda x: 5, 0, 1000), 0)

    def test_pocas_evaluaciones_en_un_dominio_grande(self):
        calls = []
        def f(x):
            calls.append(x)
            return abs(x - 412_345)
        self.assertEqual(sv.fibonacci_argmin(f, 0, 1_000_000), 412_345)
        self.assertLess(len(set(calls)), 50)  # O(log n), no 1.000.001

    def test_intervalo_vacio(self):
        with self.assertRaises(ValueError):
            sv.fibonacci_argmin(lambda x: x, 5, 4)


class FormatFractionTest(unittest.TestCase):
    def test_decimal_exacto_sin_coma_flotante(self):
        self.assertEqual(sv.format_fraction(Fraction(1, 3)), "0.3333")
        self.assertEqual(sv.format_fraction(Fraction(2, 3)), "0.6667")
        self.assertEqual(sv.format_fraction(Fraction(5, 2)), "2.5000")
        self.assertEqual(sv.format_fraction(Fraction(1, 8), 2), "0.13")  # mitad hacia arriba
        self.assertEqual(sv.format_fraction(Fraction(-1, 3)), "-0.3333")
        self.assertEqual(sv.format_fraction(Fraction(-1, 100_000)), "0.0000")
        self.assertEqual(sv.format_fraction(Fraction(7, 2), 0), "4")
        self.assertEqual(sv.format_fraction(None), "n/d")


# --------------------------------------------------------------------------- #
# Modelo y contrato del evaluador
# --------------------------------------------------------------------------- #


class ObjectiveModelTest(unittest.TestCase):
    def test_un_termino_por_impuesto_y_escenarios_con_el_desglose_exacto(self):
        self.assertEqual(MODEL.quantified, {T.IRPF_ESTATAL, T.IRPF_AUTONOMICO, T.COTIZACIONES_SS, T.IP_ITSGF})
        self.assertEqual(MODEL.out_of_scope, FUERA)
        scenario = MODEL.scenario("x", burden())
        self.assertEqual(scenario.total_cents(), total(burden()))
        self.assertTrue(tb.validate_recommendation(tb.Recommendation(scenario, MODEL.scenario("y", burden(estatal=1)), ("p",), True)).ok)
        with self.assertRaises(ValueError):
            MODEL.scenario("x", {T.IRPF_ESTATAL: 1})
        with self.assertRaises(ValueError):
            MODEL.scenario("x", {**burden(), T.IVA: 1})

    def test_modelo_incompleto_repetido_o_invalido(self):
        with self.assertRaises(ValueError) as ctx:
            sv.ObjectiveModel(MODEL.terms[:-1])
        self.assertIn("falta", str(ctx.exception))
        with self.assertRaises(ValueError):
            sv.ObjectiveModel((*MODEL.terms, MODEL.terms[0]))
        bad = tuple(tb.ObjectiveTerm(t.tax, tb.Provenance.CATALA, 0, catala=IRPF_E) if t.tax is T.IVA else t for t in MODEL.terms)
        with self.assertRaises(ValueError) as ctx:
            sv.ObjectiveModel(bad)  # IVA como `catala`: `total_burden.validate_term` lo rechaza
        self.assertIn("iva", str(ctx.exception))


class EvaluatorContractTest(unittest.TestCase):
    SPECS = [custom(max_value=100)]

    def check(self, evaluate):
        with self.assertRaises(sv.SolverError):
            solve(evaluate, self.SPECS, 1_000)

    def test_evaluador_fuera_de_contrato(self):
        self.check(lambda a: [1, 2])  # no es un Mapping
        self.check(lambda a: {**burden(), T.IVA: 5})  # impuesto no cuantificado
        self.check(lambda a: {T.IRPF_ESTATAL: 1})  # faltan impuestos
        self.check(lambda a: {**burden(), T.IRPF_ESTATAL: 1.5})  # importe float
        self.check(lambda a: {**burden(), T.IRPF_ESTATAL: True})  # bool
        self.check(lambda a: {"irpf_estatal": 1, **{k: v for k, v in burden().items() if k is not T.IRPF_ESTATAL}})  # clave str

    def test_un_evaluador_que_falla_no_produce_recomendacion(self):
        def boom(assignment):
            raise RuntimeError("catala abortó")
        with self.assertRaises(sv.SolverError) as ctx:
            solve(boom, self.SPECS, 1_000)
        self.assertIn("catala abortó", str(ctx.exception))


class InputValidationTest(unittest.TestCase):
    def test_liquidez_invalida(self):
        for bad in (-1, 1.5, True, None, "100"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                solve(lambda a: burden(), [], bad)

    def test_modelo_y_catalogo_invalidos(self):
        with self.assertRaises(TypeError):
            sv.solve("no es un modelo", lambda a: burden(), [], available_liquidity_cents=0)
        asym = [custom_discrete("a", incompatible=("b",)), custom_discrete("b")]
        with self.assertRaises(lv.CatalogError):
            solve(lambda a: burden(), asym, 0)

    def test_configuracion(self):
        for kw in ({"grid_points": 1}, {"refine_top": 0}, {"joint_limit": 0}, {"max_rounds": 0}, {"max_discrete_combinations": 0},
                   {"polish_radius": -1}):
            with self.subTest(kw=kw), self.assertRaises(ValueError):
                sv.SolverConfig(**kw)
        with self.assertRaises(ValueError):
            solve(lambda a: burden(), [custom()], 1, config=sv.SolverConfig(extra_breakpoints={"fantasma": (1,)}))

    def test_la_configuracion_no_acepta_bool_ni_float_ni_rupturas_que_no_sean_enteros(self):
        # `bool` es `int` y `9.0` se lee como 9: el llamador no puede colar una rejilla o un tope
        # que no sea un entero de céntimos. Las rupturas se recorren en céntimos uno a uno.
        for kw in (
            {"grid_points": True},
            {"polish_radius": False},
            {"max_discrete_combinations": 1.0},
            {"refine_top": 2.0},
            {"extra_breakpoints": {"c": [1, 2]}},
            {"extra_breakpoints": {"c": (1.5,)}},
            {"extra_breakpoints": {"c": (True,)}},
            {"extra_breakpoints": {"": (1,)}},
        ):
            with self.subTest(kw=kw), self.assertRaises(ValueError):
                sv.SolverConfig(**kw)
        self.assertEqual(sv.SolverConfig(extra_breakpoints={"c": (0, 150_000)}).extra_breakpoints["c"], (0, 150_000))

    def test_sin_palancas_no_hay_recomendacion(self):
        result = solve(lambda a: burden(), [], 1_000_000)
        self.assertIsInstance(result, sv.NoRecommendation)
        self.assertEqual(result.codes, (sv.NO_IMPROVEMENT,))


# --------------------------------------------------------------------------- #
# Nivel 1
# --------------------------------------------------------------------------- #

REINVEST_COST = 5_000_000


def discrete_burden(assignment, *, joint=50_000, minimum=(0, 30_000, 60_000), loss=20_000, reinv=150_000):
    saving = (joint if assignment.get("joint_filing") else 0) + minimum[assignment.get("minimum_allocation", 0)]
    saving += (loss if assignment.get("loss_compensation_choice") else 0) + (reinv if assignment.get("reinvestment_exemption") else 0)
    return burden(estatal=BASE_E - saving)


def discrete_catalog():
    return list(lv.discrete_specs())


class Level1Test(unittest.TestCase):
    def brute_force(self, specs, evaluate, liquidity):
        by_name = {s.name: s for s in specs}
        best = None
        for combo in itertools.product(*(s.allowed_values for s in specs)):
            assignment = {s.name: v for s, v in zip(specs, combo) if v != s.neutral_value}
            if any(o in by_name[n].incompatible_with for n in assignment for o in assignment):
                continue
            cash = sum(by_name[n].cash_cost_cents(v) for n, v in assignment.items())
            if cash > liquidity:
                continue
            key = (total(evaluate(assignment)), cash, len(assignment), tuple(sorted(assignment.items())))
            best = key if best is None or key < best else best
        return best

    def test_optimo_discreto_exacto_contra_fuerza_bruta(self):
        specs = [replace(s, cash_cost=lv.CashCostModel(fixed_cents=REINVEST_COST)) if s.name == "reinvestment_exemption" else s
                 for s in discrete_catalog()]
        for liquidity in (0, REINVEST_COST - 1, REINVEST_COST, 10_000_000):
            for params in ({}, {"joint": 90_000}, {"joint": 10_000, "minimum": (0, 5_000, 80_000)}, {"reinv": 0, "loss": 0}):
                with self.subTest(liquidity=liquidity, **params):
                    evaluate = lambda a, p=params: discrete_burden(a, **p)  # noqa: E731
                    result = solve(evaluate, specs, liquidity)
                    expected = self.brute_force(specs, evaluate, liquidity)
                    if total(evaluate({})) <= expected[0]:
                        self.assertIsInstance(result, sv.NoRecommendation)
                    else:
                        self.assertIsInstance(result, sv.VerifiedRecommendation, getattr(result, "messages", ""))
                        self.assertEqual(result.candidate_total_cents, expected[0])
                        self.assertEqual(result.cash_cost_cents, expected[1])
                        self.assertEqual({a.name: a.value for a in result.actions}, dict(expected[3]))

    def test_incompatibilidad_poda_la_conjunta_con_el_reparto_de_minimos(self):
        # la conjunta (50.000) y el reparto íntegro (60.000) rinden más juntos que por separado, pero la ley las excluye
        result = solve(lambda a: discrete_burden(a, loss=0, reinv=0), discrete_catalog(), 0)
        self.assertEqual({a.name: a.value for a in result.actions}, {"minimum_allocation": 2})
        self.assertEqual(result.saving_cents, 60_000)
        result = solve(lambda a: discrete_burden(a, joint=100_000, loss=0, reinv=0), discrete_catalog(), 0)
        self.assertEqual({a.name: a.value for a in result.actions}, {"joint_filing": 1})
        self.assertEqual(result.saving_cents, 100_000)

    def test_estadisticas_de_la_poda(self):
        result = solve(lambda a: discrete_burden(a), discrete_catalog(), 0)
        # 2 * 2 * 3 * 2 = 24 combinaciones; con la conjunta (1) no valen los repartos 1 y 2: 8 menos
        self.assertEqual(result.stats.discrete_combinations, 16)
        self.assertEqual(result.stats.pruned_incompatible, 4)
        self.assertEqual(result.stats.pruned_liquidity, 0)
        self.assertEqual(result.stats.continuous_sets, 16)

    def test_poda_por_liquidez_al_centimo(self):
        specs = [lv.reinvestment_exemption(reinvested_amount_cents=REINVEST_COST)]
        evaluate = lambda a: burden(estatal=BASE_E - (150_000 if a.get("reinvestment_exemption") else 0))  # noqa: E731
        short = solve(evaluate, specs, REINVEST_COST - 1)
        self.assertIsInstance(short, sv.NoRecommendation)
        self.assertEqual(short.stats.pruned_liquidity, 1)
        exact = solve(evaluate, specs, REINVEST_COST)
        self.assertIsInstance(exact, sv.VerifiedRecommendation)
        self.assertEqual(exact.cash_cost_cents, REINVEST_COST)
        self.assertEqual(exact.available_liquidity_cents, REINVEST_COST)
        # ROI fiscal: ahorro / coste de caja, exacto
        self.assertEqual(exact.roi, Fraction(150_000, REINVEST_COST))
        self.assertEqual(exact.roi_text(), "0.0300")

    def test_palanca_discreta_que_empeora_nunca_se_aplica(self):
        specs = [custom_discrete("d")]
        result = solve(lambda a: burden(estatal=BASE_E + 1 if a else BASE_E), specs, 10)
        self.assertIsInstance(result, sv.NoRecommendation)

    def test_espacio_discreto_demasiado_grande(self):
        with self.assertRaises(sv.SolverError):
            solve(lambda a: burden(), discrete_catalog(), 0, config=sv.SolverConfig(max_discrete_combinations=10))

    def test_orden_de_las_palancas_no_cambia_el_resultado(self):
        base = discrete_catalog() + [lv.pension_plan_contribution(), lv.flexible_compensation()]
        evaluate = linear_evaluator()
        reference = solve(evaluate, base, 250_000)
        rng = random.Random(7)
        for _ in range(5):
            shuffled = base[:]
            rng.shuffle(shuffled)
            other = solve(evaluate, shuffled, 250_000)
            self.assertEqual(other.actions, reference.actions)
            self.assertEqual(other.saving_cents, reference.saving_cents)


# --------------------------------------------------------------------------- #
# Nivel 2
# --------------------------------------------------------------------------- #

BRACKETS = ((0, 19), (1_200_000, 24), (2_000_000, 30), (3_500_000, 37), (6_000_000, 45))  # (borde inferior, %)


def scale_tax(base: int) -> int:
    """Escala progresiva sintética, en céntimos y con enteros: la cuota es convexa en la base."""
    out = 0
    for (lo, pct), nxt in zip(BRACKETS, (*(b[0] for b in BRACKETS[1:]), None)):
        top = base if nxt is None else min(base, nxt)
        if top > lo:
            out += (top - lo) * pct // 100
    return out


INCOME = 5_000_000


def scale_evaluator(income=INCOME):
    def evaluate(assignment):
        base = income - assignment.get("pension_plan_contribution", 0) - assignment.get("flexible_compensation", 0)
        cuota = scale_tax(base)
        return burden(estatal=cuota * 2 // 3, autonomico=cuota - cuota * 2 // 3, ss=BASE_SS - assignment.get("flexible_compensation", 0) // 10)
    return evaluate


def linear_evaluator():
    """Pensiones: 30 % de ahorro por céntimo aportado. Retribución flexible: 30 % de IRPF y 10 % de cotizaciones."""
    def evaluate(assignment):
        pension, flexible = assignment.get("pension_plan_contribution", 0), assignment.get("flexible_compensation", 0)
        irpf = (pension + flexible) * 30 // 100
        return burden(estatal=BASE_E - irpf * 2 // 3, autonomico=BASE_A - (irpf - irpf * 2 // 3), ss=BASE_SS - flexible // 10)
    return evaluate


class Level2Test(unittest.TestCase):
    @staticmethod
    def brute_pension(evaluate, hi):
        """Menor aportación que minimiza la carga, probando los `hi + 1` valores uno a uno."""
        return min(range(0, hi + 1), key=lambda u: (total(evaluate({"pension_plan_contribution": u})), u))

    def test_un_tramo_de_escala_converge_al_maximo_legal_o_de_liquidez(self):
        spec = lv.pension_plan_contribution()
        evaluate = scale_evaluator()
        for liquidity in (1_000_000, 150_000, 149_999, 87_654, 1_000):
            with self.subTest(liquidity=liquidity):
                result = solve(evaluate, [spec], liquidity)
                self.assertIsInstance(result, sv.VerifiedRecommendation)
                expected = self.brute_pension(evaluate, min(spec.max_value, liquidity))
                self.assertEqual({a.name: a.value for a in result.actions}, {"pension_plan_contribution": expected})
                self.assertEqual(result.cash_cost_cents, expected)
                self.assertLessEqual(result.cash_cost_cents, liquidity)

    def test_contra_fuerza_bruta_centimo_a_centimo(self):
        spec = lv.pension_plan_contribution()
        evaluate = scale_evaluator(income=2_050_000)  # la escala cambia de tramo (2.000.000) dentro del dominio
        for liquidity in (100_000, 60_000):
            with self.subTest(liquidity=liquidity):
                result = solve(evaluate, [spec], liquidity)
                self.assertEqual(result.actions[0].value, self.brute_pension(evaluate, min(spec.max_value, liquidity)))

    def test_refinamiento_al_centimo_de_un_optimo_interior(self):
        # carga en forma de V con el mínimo en un céntimo que ninguna rejilla gruesa contiene
        target = 412_345
        evaluate = lambda a: burden(estatal=BASE_E + 3 * abs(a.get("c", 0) - target) - 3 * target)  # noqa: E731
        spec = custom()
        brute = min(range(0, 1_000_001), key=lambda u: (total(evaluate({"c": u})), u))
        self.assertEqual(brute, target)
        result = solve(evaluate, [spec], 10_000_000)
        self.assertEqual({a.name: a.value for a in result.actions}, {"c": target})
        self.assertEqual(result.saving_cents, 3 * target)
        # la rejilla gruesa sola no lo contiene: lo da el refinamiento
        self.assertNotIn(target, [1_000_000 * i // 8 for i in range(9)])
        self.assertLess(result.stats.evaluations, 200)

    def test_escalones_del_redondeo_se_desempatan_por_menor_caja(self):
        # la carga baja 100 céntimos cada 158 de aportación hasta `cap`: la última meseta es [877.374, 877.427]
        step, cap, top = 158, 877_401, 877_427
        evaluate = lambda a: burden(estatal=BASE_E - 100 * (min(a.get("c", 0), cap) // step))  # noqa: E731
        spec = custom(max_value=top)
        polished = solve(evaluate, [spec], top)
        plain = solve(evaluate, [spec], top, config=sv.SolverConfig(polish_radius=0))
        # mismo total mínimo con o sin pulido, pero el pulido recorre los últimos céntimos y gasta menos caja
        self.assertEqual(polished.candidate_total_cents, plain.candidate_total_cents)
        self.assertEqual(polished.actions[0].value, (cap // step) * step)  # primer céntimo de la meseta: 877.374
        self.assertLess(polished.cash_cost_cents, plain.cash_cost_cents)

    CLIFF = 777_777
    BAND = 20_000  # la ayuda solo existe entre CLIFF y CLIFF + 200 €

    @classmethod
    def cliff_evaluator(cls, *, strict=False):
        """Cada céntimo de la palanca cuesta 0,5 céntimos, salvo en la banda `[CLIFF, CLIFF + BAND]`, donde se
        desbloquea una deducción de 4.000 € (con `strict`, la banda es `(CLIFF, CLIFF + BAND]`)."""
        def evaluate(assignment):
            u = assignment.get("c", 0)
            inside = (cls.CLIFF < u if strict else cls.CLIFF <= u) and u <= cls.CLIFF + cls.BAND
            return burden(estatal=BASE_E + u // 2 - (400_000 if inside else 0))
        return evaluate

    def test_precipicio_solo_se_encuentra_inyectando_el_punto_de_ruptura(self):
        evaluate = self.cliff_evaluator()
        # sin rupturas: la rejilla uniforme (y los refinamientos de sus vecinos) no ve la banda y concluye que no hay mejora
        blind = solve(evaluate, [custom()], 10_000_000)
        self.assertIsInstance(blind, sv.NoRecommendation)
        self.assertEqual(blind.codes, (sv.NO_IMPROVEMENT,))
        # con la ruptura legal en el catálogo se encuentra, exactamente en el borde
        seen = solve(evaluate, [custom(breakpoints=(self.CLIFF,))], 10_000_000)
        self.assertIsInstance(seen, sv.VerifiedRecommendation)
        self.assertEqual({a.name: a.value for a in seen.actions}, {"c": self.CLIFF})
        self.assertEqual(seen.saving_cents, 400_000 - self.CLIFF // 2)
        # el óptimo es el borde de la banda y no un punto interior: ahí la palanca cuesta menos caja
        self.assertEqual(seen.cash_cost_cents, self.CLIFF)

    def test_umbral_aportado_en_la_configuracion_equivale_a_la_ruptura_del_catalogo(self):
        config = sv.SolverConfig(extra_breakpoints={"c": (self.CLIFF,)})
        result = solve(self.cliff_evaluator(), [custom()], 10_000_000, config=config)
        self.assertEqual({a.name: a.value for a in result.actions}, {"c": self.CLIFF})

    def test_precipicio_de_borde_estricto_se_encuentra_con_los_vecinos_de_la_ruptura(self):
        # la deducción se gana con `u > CLIFF`, no con `u >= CLIFF`: el óptimo es CLIFF + 1
        result = solve(self.cliff_evaluator(strict=True), [custom(breakpoints=(self.CLIFF,))], 10_000_000)
        self.assertIsInstance(result, sv.VerifiedRecommendation)
        self.assertEqual(result.actions[0].value, self.CLIFF + 1)

    def test_la_liquidez_decide_si_se_alcanza_el_precipicio_al_centimo(self):
        evaluate = self.cliff_evaluator()
        specs = [custom(breakpoints=(self.CLIFF,))]
        self.assertIsInstance(solve(evaluate, specs, self.CLIFF - 1), sv.NoRecommendation)
        exact = solve(evaluate, specs, self.CLIFF)
        self.assertIsInstance(exact, sv.VerifiedRecommendation)
        self.assertEqual(exact.cash_cost_cents, self.CLIFF)

    def test_palanca_continua_nunca_se_sale_de_su_dominio(self):
        spec = custom(max_value=500)
        result = solve(lambda a: burden(estatal=BASE_E - a.get("c", 0)), [spec], 10_000_000)
        self.assertEqual(result.actions[0].value, 500)

    def test_dominio_vacio_no_aporta_nada(self):
        result = solve(lambda a: burden(), [lv.pre2013_mortgage_amortization(regular_payments_cents=904_000)], 10_000)
        self.assertIsInstance(result, sv.NoRecommendation)

    def test_coste_de_caja_no_monotono_se_rechaza(self):
        weird = custom(cost=lambda v: 100 - v if v < 100 else 0, max_value=100)
        with self.assertRaises(sv.SolverError) as ctx:
            solve(lambda a: burden(estatal=BASE_E - a.get("c", 0)), [weird], 1_000)
        self.assertIn("monótono", str(ctx.exception))

    def test_coste_con_puntos_basicos_respeta_la_liquidez(self):
        spec = lv.tax_loss_harvesting(unrealised_loss_cents=1_000_000, transaction_cost_bps=100)  # 1 % de coste
        evaluate = lambda a: burden(estatal=BASE_E - a.get("tax_loss_harvesting", 0) * 25 // 100)  # noqa: E731
        result = solve(evaluate, [spec], 5_000)  # 1 % de v <= 5.000  ->  v <= 500.000
        self.assertEqual(result.actions[0].value, 500_000)
        self.assertEqual(result.cash_cost_cents, 5_000)
        tight = solve(evaluate, [spec], 4_999)
        self.assertEqual(tight.actions[0].value, 499_900)  # ceil(499_900 / 100) = 4.999 pero ceil(499_901 / 100) = 5.000
        self.assertEqual(tight.cash_cost_cents, 4_999)


# --------------------------------------------------------------------------- #
# Presupuesto de caja (ROI fiscal)
# --------------------------------------------------------------------------- #


class CashBudgetTest(unittest.TestCase):
    SPECS = [lv.pension_plan_contribution(), lv.flexible_compensation()]

    def best_split(self, liquidity):
        """Fuerza bruta sobre la aportación de pensiones; el resto va a retribución flexible (la de mayor ROI)."""
        evaluate = linear_evaluator()
        return min(
            ((total(evaluate({"pension_plan_contribution": p, "flexible_compensation": min(200_000, liquidity - p)})), p)
             for p in range(0, min(150_000, liquidity) + 1)),
        )

    def test_prioriza_la_palanca_de_mayor_roi_dentro_de_la_liquidez(self):
        result = solve(linear_evaluator(), self.SPECS, 250_000)
        values = {a.name: a.value for a in result.actions}
        # flexible: 30 % de IRPF + 10 % de cotizaciones (40 %) frente al 30 % de las pensiones
        self.assertEqual(values, {"flexible_compensation": 200_000, "pension_plan_contribution": 50_000})
        self.assertEqual(result.saving_cents, 75_000 + 20_000)
        self.assertEqual(result.cash_cost_cents, 250_000)
        self.assertEqual(result.roi, Fraction(95_000, 250_000))
        self.assertEqual(self.best_split(250_000)[0], result.candidate_total_cents)

    def test_un_centimo_de_liquidez_menos_cambia_el_reparto_y_nunca_se_rebasa(self):
        full = solve(linear_evaluator(), self.SPECS, 350_000)
        self.assertEqual({a.name: a.value for a in full.actions}, {"flexible_compensation": 200_000, "pension_plan_contribution": 150_000})
        short = solve(linear_evaluator(), self.SPECS, 349_999)
        self.assertLessEqual(short.cash_cost_cents, 349_999)
        self.assertEqual(short.actions[0].name, "flexible_compensation")  # la de mayor ROI se llena primero
        self.assertEqual(short.actions[0].value, 200_000)
        self.assertLess(short.saving_cents, full.saving_cents)
        over = solve(linear_evaluator(), self.SPECS, 400_000)
        self.assertEqual(over.cash_cost_cents, 350_000)  # sobra liquidez: no se inventa gasto
        for liquidity in (99_999, 199_999, 200_001, 349_999, 350_000, 350_001):
            with self.subTest(liquidity=liquidity):
                result = solve(linear_evaluator(), self.SPECS, liquidity)
                self.assertLessEqual(result.cash_cost_cents, liquidity)
                self.assertEqual(result.candidate_total_cents, self.best_split(min(liquidity, 350_000))[0])

    def test_el_verificador_rechaza_el_exceso_de_un_centimo(self):
        # certificado a mano con una palanca que cuesta 1 céntimo más que la liquidez
        baseline, candidate = MODEL.scenario("baseline", burden()), MODEL.scenario("candidate", burden(estatal=BASE_E - 10))
        spec = lv.pension_plan_contribution()
        for cost, ok in ((100, True), (101, False)):
            cert = cv.OptimizationCertificate(
                baseline, candidate, (spec.applied(100),), cost, 100, total(burden()), total(burden()) - 10, 10,
                provenance_breakdown_shown=True, affected_out_of_scope=())
            result = cv.verify_certificate(cert, lambda s, l: {t.tax: t.amount_cents for t in s.terms if t.amount_cents is not None},
                                           legal_levers=lv.build_legal_catalog([spec]))
            self.assertEqual(result.ok, ok, result.messages)
            if not ok:
                self.assertIn(cv.LIQUIDITY, result.codes)

    def test_modo_conjunto_y_modo_roi_coinciden(self):
        product = solve(linear_evaluator(), self.SPECS, 250_000)
        greedy = solve(linear_evaluator(), self.SPECS, 250_000, config=sv.SolverConfig(joint_limit=1))
        self.assertEqual(greedy.actions, product.actions)
        self.assertEqual(greedy.saving_cents, product.saving_cents)

    def test_tres_palancas_continuas_con_liquidez_compartida(self):
        specs = [custom("a", max_value=300_000), custom("b", max_value=300_000), custom("c", max_value=300_000)]
        rates = {"a": 10, "b": 30, "c": 20}  # % de ahorro por céntimo aportado
        evaluate = lambda x: burden(estatal=BASE_E - sum(x.get(n, 0) * r // 100 for n, r in rates.items()))  # noqa: E731
        for config in (sv.SolverConfig(), sv.SolverConfig(joint_limit=1)):
            result = solve(evaluate, specs, 500_000, config=config)
            self.assertEqual({a.name: a.value for a in result.actions}, {"b": 300_000, "c": 200_000})
            self.assertEqual(result.saving_cents, 90_000 + 40_000)

    def test_roi_sin_coste_de_caja_no_se_define(self):
        result = solve(lambda a: burden(estatal=BASE_E - 100 * a.get("joint_filing", 0)), [alone(lv.joint_filing())], 0)
        self.assertIsInstance(result, sv.VerifiedRecommendation)
        self.assertEqual(result.cash_cost_cents, 0)
        self.assertIsNone(result.roi)
        self.assertEqual(result.roi_text(), "n/d")

    def test_liquidez_cero_solo_admite_palancas_gratuitas(self):
        specs = [lv.pension_plan_contribution(), alone(lv.joint_filing())]
        evaluate = lambda a: burden(estatal=BASE_E - 10 * a.get("joint_filing", 0) - a.get("pension_plan_contribution", 0))  # noqa: E731
        result = solve(evaluate, specs, 0)
        self.assertEqual({a.name: a.value for a in result.actions}, {"joint_filing": 1})
        self.assertEqual(result.cash_cost_cents, 0)


# --------------------------------------------------------------------------- #
# Incompatibilidades entre continuas y con discretas
# --------------------------------------------------------------------------- #


class IncompatibilityTest(unittest.TestCase):
    def test_dos_continuas_incompatibles_solo_conviven_en_neutro(self):
        a, b = custom("a", incompatible=("b",), max_value=100_000), custom("b", incompatible=("a",), max_value=100_000)
        evaluate = lambda x: burden(estatal=BASE_E - x.get("a", 0) * 10 // 100 - x.get("b", 0) * 30 // 100)  # noqa: E731
        result = solve(evaluate, [a, b], 1_000_000)
        self.assertEqual({x.name: x.value for x in result.actions}, {"b": 100_000})
        result = solve(evaluate, [a, b], 1_000_000, config=sv.SolverConfig(joint_limit=1))
        self.assertEqual({x.name: x.value for x in result.actions}, {"b": 100_000})

    def test_continua_incompatible_con_una_discreta_aplicada(self):
        d = custom_discrete("d", incompatible=("c",))
        c = custom("c", incompatible=("d",), max_value=100_000)
        small_d = lambda x: burden(estatal=BASE_E - 5_000 * x.get("d", 0) - x.get("c", 0) * 10 // 100)  # noqa: E731
        big_d = lambda x: burden(estatal=BASE_E - 50_000 * x.get("d", 0) - x.get("c", 0) * 10 // 100)  # noqa: E731
        self.assertEqual({x.name: x.value for x in solve(small_d, [d, c], 1_000_000).actions}, {"c": 100_000})
        self.assertEqual({x.name: x.value for x in solve(big_d, [d, c], 1_000_000).actions}, {"d": 1})


# --------------------------------------------------------------------------- #
# Carga total frente a impuesto aislado
# --------------------------------------------------------------------------- #


class TotalBurdenTest(unittest.TestCase):
    SPEC = [custom_discrete("restructure")]

    def evaluator(self, tax, extra):
        def evaluate(assignment):
            if assignment.get("restructure"):
                return burden(estatal=BASE_E - 50_000, **{tax: {"ss": BASE_SS, "ip": BASE_IP}[tax] + extra})
            return burden()
        return evaluate

    def test_baja_el_irpf_500_euros_pero_sube_otro_impuesto_600_no_se_recomienda(self):
        for tax in ("ss", "ip"):
            with self.subTest(tax=tax):
                evaluate = self.evaluator(tax, 60_000)
                # el IRPF aislado sí diría que sí: baja 500 €
                self.assertEqual(evaluate({})[T.IRPF_ESTATAL] - evaluate({"restructure": 1})[T.IRPF_ESTATAL], 50_000)
                result = solve(evaluate, self.SPEC, 1_000_000)
                self.assertIsInstance(result, sv.NoRecommendation)
                self.assertEqual(result.codes, (sv.NO_IMPROVEMENT,))
                self.assertFalse(result.ok)
                self.assertFalse(hasattr(result, "saving_cents"), "sin recomendación verificada no hay ninguna cifra")

    def test_empate_exacto_no_es_mejora(self):
        self.assertIsInstance(solve(self.evaluator("ss", 50_000), self.SPEC, 0), sv.NoRecommendation)

    def test_con_un_centimo_de_ahorro_neto_si_se_recomienda_y_el_desglose_muestra_el_otro_impuesto(self):
        result = solve(self.evaluator("ss", 49_999), self.SPEC, 0)
        self.assertIsInstance(result, sv.VerifiedRecommendation)
        self.assertEqual(result.saving_cents, 1)
        self.assertEqual(result.delta_by_tax_cents["irpf_estatal"], -50_000)
        self.assertEqual(result.delta_by_tax_cents["cotizaciones_ss"], 49_999)
        self.assertEqual(result.baseline_total_cents - result.candidate_total_cents, 1)

    def test_un_certificado_forzado_con_esa_palanca_lo_rechaza_el_verificador(self):
        evaluate = self.evaluator("ip", 60_000)
        base, cand = MODEL.scenario("baseline", evaluate({})), MODEL.scenario("candidate", evaluate({"restructure": 1}))
        spec = self.SPEC[0]
        cert = cv.OptimizationCertificate(
            base, cand, (spec.applied(1),), 0, 0, base.total_cents(), cand.total_cents(), base.total_cents() - cand.total_cents(), True, ())
        result = cv.verify_certificate(cert, sv.verifier_evaluator(evaluate), legal_levers=lv.build_legal_catalog(self.SPEC))
        self.assertFalse(result.ok)
        self.assertIn(cv.NOT_IMPROVING, result.codes)
        self.assertIsNone(result.verified)

    def test_una_palanca_que_sube_otro_impuesto_pero_ahorra_neto_se_declara_en_el_desglose(self):
        result = solve(self.evaluator("ip", 20_000), self.SPEC, 0)
        self.assertEqual(result.saving_cents, 30_000)
        self.assertEqual(result.delta_by_tax_cents["ip_itsgf"], 20_000)
        self.assertEqual(result.report["levers"], ["restructure"])
        self.assertTrue(result.report["provenance_breakdown_shown"])  # procedencias mezcladas: catala y parametrico


# --------------------------------------------------------------------------- #
# Verificación obligatoria y trust budget
# --------------------------------------------------------------------------- #


class VerificationTest(unittest.TestCase):
    SPECS = [lv.pension_plan_contribution(), lv.flexible_compensation(), *lv.discrete_specs()]

    def good(self, **kw):
        return solve(linear_evaluator(), self.SPECS, 250_000, **kw)

    def test_el_ganador_pasa_por_verify_certificate_con_el_catalogo_legal(self):
        with mock.patch.object(sv.cv, "verify_certificate", wraps=cv.verify_certificate) as spy:
            result = self.good(coverage=REAL_COVERAGE, golden_registry=registry.default_registry())
        self.assertIsInstance(result, sv.VerifiedRecommendation, getattr(result, "messages", ""))
        self.assertEqual(spy.call_count, 1)
        kwargs = spy.call_args.kwargs
        self.assertEqual(kwargs["legal_levers"], lv.build_legal_catalog(self.SPECS))
        self.assertEqual(kwargs["coverage"], REAL_COVERAGE)
        self.assertIsInstance(kwargs["golden_registry"], registry.GoldenRegistry)
        certificate = spy.call_args.args[0]
        self.assertIs(certificate, result.certificate)
        self.assertTrue(result.verification.ok)

    def test_el_certificado_se_vuelve_a_verificar_por_separado(self):
        result = self.good()
        again = cv.verify_certificate(result.certificate, sv.verifier_evaluator(linear_evaluator()),
                                      legal_levers=lv.build_legal_catalog(self.SPECS))
        self.assertTrue(again.ok, again.messages)
        self.assertEqual(again.verified, result.verification.verified)
        cert = result.certificate
        self.assertEqual(cert.cash_cost_cents, result.cash_cost_cents)
        self.assertEqual(cert.declared_saving_cents, result.saving_cents)
        self.assertTrue(cert.provenance_breakdown_shown)
        self.assertEqual(sorted(l.name for l in cert.levers), sorted(a.name for a in result.actions))

    def test_el_verificador_reevalua_sin_la_cache_del_solver(self):
        counting = CountingEvaluator(linear_evaluator())
        result = solve(counting, self.SPECS, 250_000)
        # el solver evalúa cada asignación una sola vez (caché); el verificador llama de nuevo a baseline y candidato
        keys = [tuple(sorted(c.items())) for c in counting.calls]
        winner = tuple(sorted((a.name, a.value) for a in result.actions))
        self.assertEqual(keys.count(winner), 2)
        self.assertEqual(keys.count(()), 2)

    def test_un_verificador_rechaza_y_el_resultado_no_lleva_cifras(self):
        rejection = cv.VerificationResult(False, ("palancas_incompatibles",), ("x",))
        with mock.patch.object(sv.cv, "verify_certificate", return_value=rejection):
            result = self.good()
        self.assertIsInstance(result, sv.NoRecommendation)
        self.assertEqual(result.codes, ("palancas_incompatibles",))
        self.assertFalse(result.ok)
        for attribute in ("saving_cents", "candidate_total_cents", "certificate", "actions", "roi", "report"):
            self.assertFalse(hasattr(result, attribute), attribute)

    def test_un_verificador_que_reevalua_distinto_rechaza(self):
        honest = linear_evaluator()

        def liar(assignment):
            out = honest(assignment)
            return {**out, T.IRPF_ESTATAL: out[T.IRPF_ESTATAL] + 1} if assignment else out

        result = solve(honest, self.SPECS, 250_000, verifier_evaluate=liar)
        self.assertIsInstance(result, sv.NoRecommendation)
        self.assertIn(cv.TAX_MISMATCH, result.codes)

    def test_cobertura_no_validada_rechaza(self):
        result = self.good(coverage={"Minimo_personal": "auditado", "Employment_net": "validado_aeat"})
        self.assertIsInstance(result, sv.NoRecommendation)
        self.assertIn(cv.COVERAGE_NOT_VALIDATED, result.codes)
        result = self.good(coverage={})
        self.assertIn(cv.COVERAGE_NOT_VALIDATED, result.codes)

    def test_evidencia_aeat_inexistente_rechaza_y_la_real_pasa(self):
        fake = tuple(tb.ObjectiveTerm(t.tax, t.provenance, t.amount_cents, catala=replace(t.catala, golden_cases=("NO_EXISTE",)))
                     if t.tax is T.IRPF_ESTATAL else t for t in MODEL.terms)
        result = sv.solve(sv.ObjectiveModel(fake), linear_evaluator(), self.SPECS, available_liquidity_cents=250_000,
                          coverage=REAL_COVERAGE, golden_registry=registry.default_registry())
        self.assertIsInstance(result, sv.NoRecommendation)
        self.assertIn(cv.GOLDEN_EVIDENCE_UNVERIFIED, result.codes)
        ok = self.good(coverage=REAL_COVERAGE, golden_registry=registry.default_registry())
        self.assertIsInstance(ok, sv.VerifiedRecommendation)

    def test_contexto_de_verificacion_del_repositorio(self):
        coverage, reg = sv.verification_context_from_repo()
        self.assertIsInstance(coverage, dict)
        self.assertIsInstance(reg, registry.GoldenRegistry)
        self.assertEqual(coverage, trust.load_coverage_states())

    def test_trust_budget_enumera_los_supuestos_del_resultado(self):
        result = self.good()
        budget = result.trust_budget
        self.assertFalse(budget.fully_validated_aeat)  # cotizaciones e IP paramétricos y 5 términos fuera de alcance
        categories = budget.by_category()
        self.assertGreaterEqual(categories["parametric_estimate"], 2)
        self.assertGreaterEqual(categories["out_of_scope"], len(FUERA))
        self.assertEqual(result.report["trust_budget"], budget.as_json())
        self.assertEqual(budget, tb.recommendation_trust_budget(
            tb.Recommendation(result.certificate.baseline, result.certificate.candidate,
                              tuple(l.name for l in result.certificate.levers), True, result.certificate.affected_out_of_scope)))
        self.assertTrue(tb.validate_report_json(result.report).ok)

    def test_trust_budget_con_cobertura_real_marca_lo_no_validado(self):
        rec = tb.Recommendation(MODEL.scenario("baseline", burden()), MODEL.scenario("candidate", burden(estatal=1)), ("p",), True)
        declared = tb.recommendation_trust_budget(rec)
        weaker = tb.recommendation_trust_budget(rec, coverage={"Minimo_personal": "pendiente", "Employment_net": "validado_aeat"})
        self.assertGreater(weaker.blocking_count, declared.blocking_count)
        self.assertIn(trust.Category.UNVALIDATED_AEAT.value, {a.category.value for a in weaker.assumptions})

    def test_sin_recomendacion_tambien_lleva_su_trust_budget(self):
        result = solve(lambda a: burden(), self.SPECS, 250_000)
        self.assertIsInstance(result, sv.NoRecommendation)
        self.assertGreater(result.trust_budget.terms_examined, 0)
        self.assertFalse(result.trust_budget.fully_validated_aeat)

    def test_fuera_de_alcance_afectado_se_declara(self):
        specs = [lv.reinvestment_exemption(reinvested_amount_cents=1_000)]
        evaluate = lambda a: burden(estatal=BASE_E - 5_000 * a.get("reinvestment_exemption", 0))  # noqa: E731
        result = solve(evaluate, specs, 1_000)
        self.assertIsInstance(result, sv.VerifiedRecommendation)
        self.assertEqual(set(result.certificate.affected_out_of_scope), {T.ITPAJD, T.TRIBUTOS_LOCALES})
        self.assertEqual({T.ITPAJD.value, T.TRIBUTOS_LOCALES.value}, set(result.report["affected_out_of_scope"]))
        # con ITPAJD y tributos locales cuantificados ya no hay nada que declarar
        quantified = make_model(quantified_extra=frozenset({T.ITPAJD, T.TRIBUTOS_LOCALES}))
        full = lambda a: {**evaluate(a), T.ITPAJD: 0, T.TRIBUTOS_LOCALES: 0}  # noqa: E731
        result = sv.solve(quantified, full, specs, available_liquidity_cents=1_000)
        self.assertEqual(result.certificate.affected_out_of_scope, ())

    def test_acciones_con_trazabilidad_legal(self):
        result = self.good()
        by_name = {a.name: a for a in result.actions}
        flexible = by_name["flexible_compensation"]
        self.assertIn("art. 42.3", flexible.legal_ref)
        self.assertEqual(flexible.deadline, "31/12")
        self.assertEqual(flexible.cash_cost_cents, flexible.value)
        self.assertIn(T.COTIZACIONES_SS, flexible.affected_taxes)
        self.assertEqual(sum(a.cash_cost_cents for a in result.actions), result.cash_cost_cents)

    def test_resultado_determinista(self):
        first, second = self.good(), self.good()
        self.assertEqual((first.actions, first.saving_cents, first.stats), (second.actions, second.saving_cents, second.stats))


# --------------------------------------------------------------------------- #
# Vía de producción: cobertura exigida y simulación incompleta explícita
# --------------------------------------------------------------------------- #


def all_parametric_model() -> sv.ObjectiveModel:
    """Modelo sin ningún término `catala`: no hay cobertura que cruzar."""
    return sv.ObjectiveModel(tuple(tb.ObjectiveTerm(t, tb.Provenance.PARAMETRICO, 0, parameter=SS) for t in T))


class ProductionCoverageTest(unittest.TestCase):
    SPECS = [lv.pension_plan_contribution(), lv.flexible_compensation(), *lv.discrete_specs()]

    def production(self, model=MODEL, evaluate=None, **kw):
        return sv.solve_in_production(model, evaluate or linear_evaluator(), self.SPECS,
                                      available_liquidity_cents=250_000, **kw)

    def test_la_matriz_real_declara_la_simulacion_incompleta_sin_cifras_y_sin_barrer(self):
        counting = CountingEvaluator(linear_evaluator())
        result = self.production(evaluate=counting)
        self.assertIsInstance(result, sv.NoRecommendation)
        self.assertEqual(result.codes, (sv.SIMULATION_INCOMPLETE,))
        for attribute in ("saving_cents", "candidate_total_cents", "certificate", "actions", "roi", "report"):
            self.assertFalse(hasattr(result, attribute), attribute)
        # nada de barrido: se evalúa el baseline (una llamada) y se para
        self.assertEqual(result.stats.evaluations, 1)
        self.assertEqual(result.stats.continuous_sets, 0)
        self.assertEqual([dict(c) for c in counting.calls], [{}])
        # el mensaje nombra los módulos del modelo con el estado real de la matriz, no un «no validado» genérico
        (message,) = result.messages
        self.assertIn("simulación incompleta", message)
        for module in (IRPF_E.module, IRPF_A.module):
            self.assertIn(f"`{module}`", message)
        self.assertIn(trust.VALIDATED_STATE, message)
        # el trust budget viaja con el rechazo y no da nada por validado
        self.assertFalse(result.trust_budget.fully_validated_aeat)
        self.assertGreater(result.trust_budget.terms_examined, 0)

    def test_sin_matriz_no_hay_recomendacion_de_produccion(self):
        result = self.production(coverage={})
        self.assertIsInstance(result, sv.NoRecommendation)
        self.assertEqual(result.codes, (sv.COVERAGE_REQUIRED,))
        self.assertIn("docs/COVERAGE.md", result.messages[0])

    def test_un_modulo_no_validado_se_nombra_con_su_estado_y_el_otro_no(self):
        result = self.production(coverage={IRPF_E.module: trust.VALIDATED_STATE, IRPF_A.module: "pendiente"})
        self.assertEqual(result.codes, (sv.SIMULATION_INCOMPLETE,))
        self.assertIn(f"`{IRPF_A.module}`: `pendiente`", result.messages[0])
        self.assertNotIn(IRPF_E.module, result.messages[0])

    def test_con_la_matriz_completa_certifica_las_mismas_cifras_que_el_laboratorio(self):
        production = self.production(coverage=REAL_COVERAGE, golden_registry=registry.default_registry())
        self.assertIsInstance(production, sv.VerifiedRecommendation)
        laboratory = solve(linear_evaluator(), self.SPECS, 250_000, coverage=REAL_COVERAGE,
                           golden_registry=registry.default_registry())
        self.assertEqual((production.actions, production.saving_cents, production.delta_by_tax_cents),
                         (laboratory.actions, laboratory.saving_cents, laboratory.delta_by_tax_cents))
        # el registro de contraste no se puede olvidar: con la matriz completa se acredita contra el real
        self.assertEqual(production.verification, laboratory.verification)

    def test_la_matriz_completa_no_admite_evidencia_aeat_inventada(self):
        fake = tuple(tb.ObjectiveTerm(t.tax, t.provenance, t.amount_cents, catala=replace(t.catala, golden_cases=("NO_EXISTE",)))
                     if t.tax is T.IRPF_ESTATAL else t for t in MODEL.terms)
        result = self.production(model=sv.ObjectiveModel(fake), coverage=REAL_COVERAGE)
        self.assertIsInstance(result, sv.NoRecommendation)
        self.assertIn(cv.GOLDEN_EVIDENCE_UNVERIFIED, result.codes)
        self.assertFalse(hasattr(result, "saving_cents"))

    def test_un_modelo_sin_terminos_catala_no_tiene_huecos_de_cobertura(self):
        model = all_parametric_model()
        self.assertEqual(sv.coverage_gaps(model, {}), {})
        self.assertEqual(sv.coverage_gaps(MODEL, REAL_COVERAGE), {})
        evaluate = lambda a: {t: 1_000_000 - 300 * a.get("pension_plan_contribution", 0) // 100 for t in T}  # noqa: E731
        result = self.production(model=model, evaluate=evaluate, coverage=REAL_COVERAGE)
        self.assertIsInstance(result, sv.VerifiedRecommendation)
        # la matriz se exige aunque no haya término `catala`: es un invariante de despliegue, no una cortesía
        self.assertEqual(self.production(model=model, evaluate=evaluate, coverage={}).codes, (sv.COVERAGE_REQUIRED,))

    def test_el_defecto_de_produccion_es_la_matriz_real_y_no_el_silencio(self):
        with mock.patch.object(sv.trust, "load_coverage_states", return_value=dict(REAL_COVERAGE)):
            result = self.production()  # sin pasar cobertura: se lee del repositorio, no se omite el cruce
        self.assertIsInstance(result, sv.VerifiedRecommendation)
        # y con la matriz real del repositorio (hoy, sin ninguna fila `validado_aeat`) no certifica
        self.assertIsInstance(self.production(), sv.NoRecommendation)

    def test_el_contrato_de_laboratorio_no_cambia(self):
        # `solve` sigue sin exigir matriz: el defecto es el de siempre y ninguna fila de COVERAGE.md lo altera
        result = solve(linear_evaluator(), self.SPECS, 250_000)
        self.assertIsInstance(result, sv.VerifiedRecommendation)
        self.assertEqual(sv.coverage_gaps(MODEL, {}), {IRPF_E.module: "ausente", IRPF_A.module: "ausente"})
        # y la puerta de producción es la única que cambia el resultado, no el verificador
        self.assertIsInstance(self.production(coverage=REAL_COVERAGE), sv.VerifiedRecommendation)


# --------------------------------------------------------------------------- #
# Adaptador de engine/bridge.py
# --------------------------------------------------------------------------- #


class FakeAssessment:
    """Doble de `vertical_irpf.Assessment`: solo el contrato `value(nombre) -> céntimos | None`."""

    def __init__(self, values):
        self.values = values

    def value(self, name):
        return self.values.get(name)


class BridgeAdapterTest(unittest.TestCase):
    def case_for(self, assignment):
        return {"reduccion": assignment.get("pension_plan_contribution", 0)}

    def fake_bridge_evaluate(self, case):
        cuota = scale_tax(INCOME - case["reduccion"])
        return FakeAssessment({"state_net_tax_liability": cuota * 2 // 3, "regional_net_tax_liability": cuota - cuota * 2 // 3})

    def model(self):
        terms = [
            tb.ObjectiveTerm(T.IRPF_ESTATAL, tb.Provenance.CATALA, 0, catala=IRPF_E),
            tb.ObjectiveTerm(T.IRPF_AUTONOMICO, tb.Provenance.CATALA, 0, catala=IRPF_A),
        ]
        terms += [tb.ObjectiveTerm(t, tb.Provenance.FUERA_DE_ALCANCE, None, out_of_scope_reason="sin módulo ni parámetro")
                  for t in tb.Tax if t not in (T.IRPF_ESTATAL, T.IRPF_AUTONOMICO)]
        return sv.ObjectiveModel(tuple(terms))

    def test_evaluador_inyectado_con_el_contrato_de_bridge(self):
        evaluate = sv.bridge_evaluator(self.case_for, evaluate=self.fake_bridge_evaluate)
        self.assertEqual(set(evaluate({})), {T.IRPF_ESTATAL, T.IRPF_AUTONOMICO})
        result = sv.solve(self.model(), evaluate, [lv.pension_plan_contribution()], available_liquidity_cents=150_000)
        self.assertIsInstance(result, sv.VerifiedRecommendation, getattr(result, "messages", ""))
        expected = min(range(0, 150_001), key=lambda u: (scale_tax(INCOME - u), u))
        self.assertEqual({a.name: a.value for a in result.actions}, {"pension_plan_contribution": expected})
        self.assertEqual(result.saving_cents, scale_tax(INCOME) - scale_tax(INCOME - expected))

    def test_otros_impuestos_parametricos(self):
        evaluate = sv.bridge_evaluator(
            self.case_for, evaluate=self.fake_bridge_evaluate,
            other_taxes=lambda a: {T.COTIZACIONES_SS: 400_000 + a.get("pension_plan_contribution", 0) // 100,
                                   T.IP_ITSGF: BASE_IP})
        result = sv.solve(MODEL, evaluate, [lv.pension_plan_contribution()], available_liquidity_cents=150_000)
        self.assertIsInstance(result, sv.VerifiedRecommendation)
        pension = {a.name: a.value for a in result.actions}["pension_plan_contribution"]
        self.assertGreater(pension, 0)
        self.assertEqual(result.delta_by_tax_cents["cotizaciones_ss"], pension // 100)

    def test_otros_impuestos_no_pueden_redefinir_las_cuotas_del_puente(self):
        # Un `update` silencioso cambiaría la cuota del puente por la de `other_taxes` y el
        # certificado se construiría sobre una cifra que el puente nunca devolvió.
        evaluate = sv.bridge_evaluator(
            self.case_for,
            evaluate=self.fake_bridge_evaluate,
            other_taxes=lambda a: {T.IRPF_ESTATAL: 1},
        )
        with self.assertRaises(sv.SolverError) as error:
            evaluate({})
        self.assertIn("irpf_estatal", str(error.exception))

    def test_una_cuota_ausente_es_un_error_y_no_un_cero(self):
        evaluate = sv.bridge_evaluator(self.case_for, evaluate=lambda case: FakeAssessment({"state_net_tax_liability": 1}))
        with self.assertRaises(sv.SolverError):
            sv.solve(self.model(), evaluate, [lv.pension_plan_contribution()], available_liquidity_cents=1)

    def test_por_defecto_usa_bridge_evaluate_importado_al_primer_uso(self):
        with mock.patch.object(bridge, "evaluate", side_effect=self.fake_bridge_evaluate) as fake:
            evaluate = sv.bridge_evaluator(self.case_for)
            self.assertEqual(fake.call_count, 0)  # nada se ejecuta al crear el adaptador
            evaluate({"pension_plan_contribution": 100})
        fake.assert_called_once_with({"reduccion": 100})

    def test_sin_backend_c_falla_con_bridge_unavailable(self):
        if (bridge.C_DIR / "libcatala.so").is_file():
            self.skipTest("hay backend C: la prueba de ausencia no aplica (y `ensure` podría enlazar)")
        evaluate = sv.bridge_evaluator(self.case_for)
        with self.assertRaises(bridge.BridgeUnavailable):
            evaluate({})


if __name__ == "__main__":
    unittest.main()
