"""Detector de tipos marginales anómalos y precipicios (`engine/marginal.py`, Oleada 7).

Todos los evaluadores son **sintéticos**: ni las escalas ni los importes son evidencia fiscal, solo
ejercitan el contrato (curvas con una forma conocida y un resultado calculable a mano). Los tests del
adaptador vertical sustituyen la cadena de Catala por una función con la misma firma, de modo que
corren sin `_target/python`; el único que ejecuta la cadena real se salta sin backend.
"""

from __future__ import annotations

import dataclasses
import json
from fractions import Fraction
from types import SimpleNamespace

import pytest

import marginal as mg
import total_burden as tb
import vertical_irpf as irpf
import vertical_states as states
from vertical_facts import invoice_case, synthetic_case
from vertical_support import requires_backend

EST, AUT, SS = tb.Tax.IRPF_ESTATAL, tb.Tax.IRPF_AUTONOMICO, tb.Tax.COTIZACIONES_SS


def _round(value: Fraction) -> int:
    return int(value + Fraction(1, 2)) if value >= 0 else -int(-value + Fraction(1, 2))


def _progressive(income: int) -> Fraction:
    """Escala sintética de cuatro tramos (19 / 24 / 30 / 37 %), continua."""
    out, floor = Fraction(0), 0
    for ceiling, rate in ((1_200_000, Fraction(19, 100)), (3_500_000, Fraction(24, 100)), (6_000_000, Fraction(30, 100))):
        if income > floor:
            out += (min(income, ceiling) - floor) * rate
        floor = ceiling
    if income > floor:
        out += (income - floor) * Fraction(37, 100)
    return out


def smooth(income: int):
    half = _progressive(income) / 2
    return {EST: _round(half), AUT: _round(half)}


def cliff_at(threshold: int, jump: int = 120_000):
    """Escala continua que pierde de golpe una reducción de `jump` al pasar de `threshold` (estatal)."""

    def evaluate(income: int):
        burden = smooth(income)
        if income > threshold:
            burden[EST] += jump
        return burden

    return evaluate


def total(evaluate, income: int) -> int:
    return sum(evaluate(income).values())


# --------------------------------------------------------------------------- #
# Curva suave: nada que señalar
# --------------------------------------------------------------------------- #


def test_curva_progresiva_suave_no_tiene_anomalias_ni_precipicios():
    analysis = mg.scan_marginal_profile(smooth, 2_500_000)
    assert analysis.anomalies == ()
    assert analysis.cliffs == ()
    assert analysis.flagged_segments == ()
    assert {s.severity for s in analysis.segments} == {mg.NORMAL}
    assert analysis.max_effective_rate is not None and analysis.max_effective_rate <= Fraction(24, 100) + Fraction(1, 1000)
    # Ventana ±2.000 € en pasos de 100 €: 41 rentas, una evaluación por renta y ninguna bisección.
    assert (analysis.window_cents, analysis.step_cents) == (200_000, 10_000)
    assert len(analysis.segments) == 40
    assert analysis.evaluations == 41


def test_el_cambio_de_tramo_de_la_escala_no_es_un_precipicio():
    analysis = mg.scan_marginal_profile(smooth, 1_200_000)  # cruza el 19 % → 24 %
    assert analysis.anomalies == () and analysis.cliffs == ()
    rates = {s.effective_rate for s in analysis.segments}
    assert min(rates) == Fraction(19, 100) and max(rates) == Fraction(24, 100)


def test_rejilla_incluye_base_y_extremos_aunque_no_cuadren_con_el_paso():
    seen: list[int] = []

    def evaluate(income: int):
        seen.append(income)
        return smooth(income)

    mg.scan_marginal_profile(evaluate, 2_150_037, window_cents=200_000, step_cents=7_333)
    assert min(seen) == 1_950_037 and max(seen) == 2_350_037 and 2_150_037 in seen
    assert len(seen) == len(set(seen)), "cada renta se evalúa una sola vez"


def test_la_ventana_inferior_se_recorta_en_cero():
    analysis = mg.scan_marginal_profile(smooth, 100_000)
    assert analysis.segments[0].start_income_cents == 0
    assert analysis.segments[-1].end_income_cents == 300_000
    summary = analysis.window_summary
    assert (summary.lower_income_cents, summary.upper_income_cents) == (0, 300_000)
    assert summary.downward_rate == Fraction(total(smooth, 100_000) - total(smooth, 0), 100_000)
    zero = mg.scan_marginal_profile(smooth, 0)
    assert zero.window_summary.downward_rate is None
    assert zero.window_summary.downward_severity is None


# --------------------------------------------------------------------------- #
# Precipicio: pérdida súbita de una reducción de 1.200 € al pasar de 22.000,00 a 22.000,01
# --------------------------------------------------------------------------- #

U = 2_200_000  # 22.000,00 €


def _brute_force_jump(evaluate, start: int, end: int) -> int:
    """Último céntimo antes del mayor salto de un céntimo en `[start, end]` (referencia exhaustiva)."""
    return max(range(start, end), key=lambda x: total(evaluate, x + 1) - total(evaluate, x))


def test_precipicio_de_1200_euros_se_clasifica_como_cliff_y_se_localiza_al_centimo():
    analysis = mg.scan_marginal_profile(cliff_at(U), 2_150_000)
    assert analysis.anomalies == ()
    assert len(analysis.cliffs) == 1
    cliff = analysis.cliffs[0]
    assert cliff.kind == "jump" and cliff.exact
    assert cliff.threshold_income_cents == U  # 22.000,00 € todavía no paga; 22.000,01 € sí
    assert cliff.first_income_over_cents == U + 1
    assert 120_000 <= cliff.jump_cents <= 120_002
    assert cliff.triggering_taxes == ("irpf_estatal",)
    assert cliff.direction == "above"
    assert cliff.distance_from_base_cents == 50_000  # 500 € de margen sobre 21.500,00 €
    assert cliff.effective_rate >= Fraction(1) and cliff.effective_rate > 12
    assert "22.000,00 €" in cliff.recommendation and "500,00 €" in cliff.recommendation

    offending = [s for s in analysis.segments if s.severity == mg.CLIFF]
    assert [(s.start_income_cents, s.end_income_cents) for s in offending] == [(U, U + 10_000)]
    assert offending[0].jump_threshold_income_cents == U
    assert all(s.severity == mg.NORMAL for s in analysis.segments if s not in offending)
    assert analysis.max_effective_rate == offending[0].effective_rate
    # Los tramos vecinos conservan su tipo real: el precipicio no los contamina.
    assert max(s.effective_rate for s in analysis.segments if s not in offending) < Fraction(30, 100)


@pytest.mark.parametrize("threshold", [2_203_457, 2_150_001, 2_349_999, 1_950_000, 2_149_999])
def test_la_biseccion_coincide_con_la_busqueda_exhaustiva(threshold):
    evaluate = cliff_at(threshold)
    analysis = mg.scan_marginal_profile(evaluate, 2_150_000)
    (cliff,) = analysis.cliffs
    segment = next(s for s in analysis.segments if s.severity == mg.CLIFF)
    assert cliff.threshold_income_cents == threshold
    assert cliff.threshold_income_cents == _brute_force_jump(evaluate, segment.start_income_cents, segment.end_income_cents)
    assert evaluate(threshold + 1)[EST] - evaluate(threshold)[EST] >= 120_000
    assert evaluate(threshold)[EST] - evaluate(threshold - 1)[EST] <= 1


def test_bisecciona_en_logaritmo_de_evaluaciones():
    analysis = mg.scan_marginal_profile(cliff_at(2_203_457), 2_150_000)
    # 41 puntos de la rejilla + log2(10.000) ≈ 14 de la bisección (más el tramo parcial).
    assert 41 < analysis.evaluations <= 41 + 20


def test_precipicio_por_debajo_de_la_renta_base():
    analysis = mg.scan_marginal_profile(cliff_at(U), 2_250_000)
    (cliff,) = analysis.cliffs
    assert cliff.direction == "below"
    assert cliff.threshold_income_cents == U
    assert cliff.distance_from_base_cents == 50_000  # hay que bajar 500 € para volver a 22.000,00 €
    assert "ya supera el umbral" in cliff.recommendation
    assert "ahorro neto" in cliff.recommendation  # bajar 500 € para ahorrar 1.200 € compensa


def test_renta_base_justo_en_el_umbral_esta_por_encima_con_distancia_cero():
    (cliff,) = mg.scan_marginal_profile(cliff_at(U), U).cliffs
    assert cliff.direction == "above" and cliff.distance_from_base_cents == 0
    assert "un céntimo más" in cliff.recommendation


def test_precipicio_con_umbral_y_base_fuera_de_la_rejilla():
    analysis = mg.scan_marginal_profile(cliff_at(2_203_457), 2_150_037, step_cents=7_333)
    (cliff,) = analysis.cliffs
    assert cliff.threshold_income_cents == 2_203_457
    assert cliff.distance_from_base_cents == 2_203_457 - 2_150_037


def test_pendiente_continua_superior_al_100_por_100_es_cliff_sin_umbral_exacto():
    def evaluate(income: int):  # retiradas solapadas: 130 % continuo entre 21.500 y 22.500
        extra = Fraction(130, 100) * min(max(income - 2_150_000, 0), 100_000)
        return {EST: _round(Fraction(30, 100) * income + extra)}

    analysis = mg.scan_marginal_profile(evaluate, 2_150_000)
    assert analysis.cliffs and all(c.kind == "slope" and not c.exact for c in analysis.cliffs)
    assert all(not s.has_discontinuity for s in analysis.segments)
    assert analysis.cliffs[0].threshold_income_cents == 2_150_000
    assert "otro euro" in analysis.cliffs[0].recommendation


def test_una_pendiente_continua_no_publica_el_salto_de_miles_de_euros_que_no_existe():
    def evaluate(income: int):
        return {EST: _round(Fraction(6, 5) * income)}

    analysis = mg.scan_marginal_profile(evaluate, 2_150_000)
    assert analysis.cliffs and all(cliff.kind == "slope" and not cliff.exact for cliff in analysis.cliffs)
    base_cliff = next(c for c in analysis.cliffs if c.threshold_income_cents == 2_150_000)
    # 120 % de 100 € son 12.000 céntimos de Δcarga en el tramo, pero el primer céntimo por encima
    # del umbral no salta nada: publicarlo como `jump_cents` diría que el céntimo cuesta 120 €.
    segment = next(s for s in analysis.segments if s.start_income_cents == 2_150_000)
    assert segment.delta_total_cents == 12_000
    assert base_cliff.jump_cents == 0
    assert base_cliff.first_income_over_cents == base_cliff.threshold_income_cents
    published = next(
        cliff for cliff in json.loads(analysis.to_json())["cliffs"]
        if cliff["threshold_income_cents"] == 2_150_000
    )
    assert (published["jump_cents"], published["kind"], published["first_income_over_cents"]) == (
        0,
        "slope",
        2_150_000,
    )


def test_un_salto_localizado_sigue_publicando_el_umbral_y_el_primero_que_paga():
    analysis = mg.scan_marginal_profile(cliff_at(U), 2_150_000)
    (cliff,) = analysis.cliffs
    assert cliff.kind == "jump" and cliff.exact
    assert (cliff.threshold_income_cents, cliff.first_income_over_cents) == (U, U + 1)
    assert cliff.jump_cents > 0


def test_sin_biseccion_solo_clasifica_a_escala_de_la_rejilla():
    analysis = mg.scan_marginal_profile(cliff_at(2_203_457), 2_150_000, refine=False)
    (cliff,) = analysis.cliffs
    assert cliff.kind == "slope" and cliff.threshold_income_cents == 2_200_000
    assert analysis.evaluations == 41


# --------------------------------------------------------------------------- #
# Anomalía entre el 60 % y el 100 %: no es un precipicio
# --------------------------------------------------------------------------- #


def test_marginal_del_72_por_ciento_por_retirada_progresiva_es_anomalia_y_no_precipicio():
    def evaluate(income: int):  # 30 % general + 42 % extra de retirada entre 20.000 y 21.000 € → 72 %
        withdrawal = Fraction(42, 100) * min(max(income - 2_000_000, 0), 100_000)
        return {EST: _round(Fraction(30, 100) * income + withdrawal)}

    analysis = mg.scan_marginal_profile(evaluate, 2_050_000)
    assert analysis.cliffs == ()
    assert len(analysis.anomalies) == 10
    assert {s.effective_rate for s in analysis.anomalies} == {Fraction(72, 100)}
    assert all(s.severity == mg.ANOMALOUS for s in analysis.anomalies)
    assert all(2_000_000 <= s.start_income_cents and s.end_income_cents <= 2_100_000 for s in analysis.anomalies)
    assert all(not s.has_discontinuity for s in analysis.anomalies), "pendiente continua: no hay umbral que inventar"
    assert analysis.max_effective_rate == Fraction(72, 100)


def test_salto_de_tramo_reta_del_72_por_ciento_es_anomalia_con_umbral_localizado():
    def evaluate(income: int):  # 30 % de IRPF y un salto de cotización de 42 € a partir de 20.333,34 €
        return {EST: _round(Fraction(30, 100) * income), SS: 4_200 if income > 2_033_333 else 0}

    analysis = mg.scan_marginal_profile(evaluate, 2_050_000)
    assert analysis.cliffs == ()
    (segment,) = analysis.anomalies
    assert segment.severity == mg.ANOMALOUS
    assert (segment.start_income_cents, segment.end_income_cents) == (2_030_000, 2_040_000)
    assert segment.effective_rate == Fraction(7_200, 10_000)
    assert segment.jump_threshold_income_cents == 2_033_333
    assert 4_200 <= segment.jump_cents <= 4_201
    assert segment.delta_by_tax_cents == {"cotizaciones_ss": 4_200, "irpf_estatal": 3_000}


def test_un_umbral_entre_60_y_100_exactos_no_se_clasifica_como_anomalia_ni_cliff():
    for rate, expected in (
        (Fraction(60, 100), mg.NORMAL),  # `> 60 %`, no `>=`
        (Fraction(6001, 10000), mg.ANOMALOUS),
        (Fraction(99, 100), mg.ANOMALOUS),
        (Fraction(100, 100), mg.CLIFF),  # `>= 100 %`: ganar más ya no deja más renta neta
        (Fraction(-3, 10), mg.NORMAL),
    ):
        assert mg.classify(rate, Fraction(60, 100), Fraction(1)) == expected


# --------------------------------------------------------------------------- #
# Interacción multi-impuesto
# --------------------------------------------------------------------------- #


def test_irpf_45_y_reta_30_suman_75_aunque_ninguno_supere_el_60():
    def evaluate(income: int):
        return {EST: income * 30 // 100, AUT: income * 15 // 100, SS: income * 30 // 100}

    analysis = mg.scan_marginal_profile(evaluate, 3_000_000)
    assert analysis.cliffs == ()
    assert len(analysis.anomalies) == 40 and analysis.flagged_segments == analysis.anomalies
    for segment in analysis.anomalies:
        assert segment.effective_rate == Fraction(75, 100)
        assert max(segment.rate_by_tax().values()) <= Fraction(30, 100)
        assert segment.delta_by_tax_cents == {"cotizaciones_ss": 3_000, "irpf_autonomico": 1_500, "irpf_estatal": 3_000}
    assert analysis.max_effective_rate == Fraction(75, 100)
    assert analysis.window_summary.upward_severity == mg.ANOMALOUS


def test_el_evaluador_puede_devolver_los_impuestos_como_texto():
    analysis = mg.scan_marginal_profile(lambda i: {"irpf_estatal": i * 70 // 100}, 1_000_000)
    assert {s.severity for s in analysis.segments} == {mg.ANOMALOUS}


# --------------------------------------------------------------------------- #
# Derivada bilateral
# --------------------------------------------------------------------------- #


def test_marginal_window_summary_es_la_derivada_bilateral_exacta():
    evaluate = cliff_at(U)
    summary = mg.marginal_window_summary(evaluate, 2_150_000)
    lower, base, upper = (total(evaluate, x) for x in (1_950_000, 2_150_000, 2_350_000))
    assert (summary.lower_income_cents, summary.upper_income_cents) == (1_950_000, 2_350_000)
    assert summary.upward_rate == Fraction(upper - base, 200_000)
    assert summary.downward_rate == Fraction(base - lower, 200_000)
    assert summary.central_rate == Fraction(upper - lower, 400_000)
    assert summary.upward_severity == mg.ANOMALOUS  # (1.200 € de salto + 480 € de escala) / 2.000 € = 84 %
    assert summary.upward_rate == Fraction(84, 100)
    assert sum(summary.upward_delta_by_tax_cents.values()) == upper - base
    # El barrido completo comparte las tres evaluaciones y devuelve el mismo resumen.
    assert mg.scan_marginal_profile(evaluate, 2_150_000).window_summary == summary


def test_resumen_bilateral_marca_el_precipicio_si_la_ventana_lo_absorbe():
    summary = mg.marginal_window_summary(cliff_at(U, jump=300_000), 2_150_000)
    assert summary.upward_rate > 1 and summary.upward_severity == mg.CLIFF
    assert summary.downward_severity == mg.NORMAL


# --------------------------------------------------------------------------- #
# Validación de entradas
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize(
    "kwargs, error",
    [
        ({"anomaly_threshold": 0.6}, TypeError),  # un float arrastra error binario
        ({"cliff_threshold": 1.0}, TypeError),
        ({"anomaly_threshold": Fraction(1), "cliff_threshold": Fraction(1, 2)}, ValueError),
        ({"anomaly_threshold": Fraction(-1, 10)}, ValueError),
        ({"step_cents": 0}, ValueError),
        ({"window_cents": 0}, ValueError),
        ({"window_cents": 200_000.0}, TypeError),
        ({"step_cents": True}, TypeError),
        ({"min_jump_cents": 1}, ValueError),
        ({"step_cents": 1, "window_cents": 10_000_000}, ValueError),  # rejilla desorbitada
    ],
)
def test_parametros_invalidos_se_rechazan(kwargs, error):
    with pytest.raises(error):
        mg.scan_marginal_profile(smooth, 2_000_000, **kwargs)


@pytest.mark.parametrize("base", [-1, 1.5, True, "100"])
def test_renta_base_invalida(base):
    with pytest.raises((TypeError, ValueError)):
        mg.scan_marginal_profile(smooth, base)


@pytest.mark.parametrize(
    "bad",
    [
        lambda i: {},  # sin impuestos
        lambda i: {EST: float(i)},  # no son céntimos enteros
        lambda i: {EST: True},
        lambda i: {"iva_inventado": i},  # impuesto fuera del vocabulario
        lambda i: [(EST, i)],  # no es un Mapping
    ],
)
def test_evaluador_que_incumple_el_contrato_se_rechaza(bad):
    with pytest.raises((TypeError, ValueError)):
        mg.scan_marginal_profile(bad, 2_000_000)


def test_un_impuesto_que_aparece_o_desaparece_no_se_lee_como_cero():
    def evaluate(income: int):
        burden = {EST: income // 4}
        if income > 2_000_000:
            burden[SS] = 1_000
        return burden

    with pytest.raises(ValueError, match="aparece o desaparece"):
        mg.scan_marginal_profile(evaluate, 2_000_000)


# --------------------------------------------------------------------------- #
# Serialización
# --------------------------------------------------------------------------- #


def _walk(node):
    yield node
    if isinstance(node, dict):
        for value in node.values():
            yield from _walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from _walk(value)


def test_to_json_es_determinista_y_no_contiene_floats():
    first = mg.scan_marginal_profile(cliff_at(2_203_457), 2_150_000).to_json()
    second = mg.scan_marginal_profile(cliff_at(2_203_457), 2_150_000).to_json()
    assert first == second
    document = json.loads(first)
    assert json.dumps(document, sort_keys=True, ensure_ascii=False, indent=2) == first
    assert not any(isinstance(node, float) for node in _walk(document))
    assert document["schema"] == mg.SCHEMA_ID and document["state"] == "available"
    assert document["cliffs"][0]["threshold_income_cents"] == 2_203_457
    assert document["cliffs"][0]["effective_rate"]["exact"].count("/") <= 1
    assert document["max_effective_rate"]["decimal"].replace(".", "").isdigit()
    assert len(document["segments"]) == len(json.loads(first)["segments"]) == 40


def test_las_tasas_se_publican_exactas_y_con_decimal_entero():
    document = mg.scan_marginal_profile(lambda i: {EST: i * 2 // 3}, 999_000, window_cents=30_000, step_cents=3_000).as_json()
    assert document["segments"][0]["effective_rate"] == {"exact": "2/3", "decimal": "0.666667"}
    assert document["anomaly_threshold"] == {"exact": "3/5", "decimal": "0.600000"}
    assert document["cliff_threshold"] == {"exact": "1", "decimal": "1.000000"}


def test_los_modelos_son_inmutables():
    analysis = mg.scan_marginal_profile(cliff_at(U), 2_150_000)
    with pytest.raises(dataclasses.FrozenInstanceError):
        analysis.cliffs[0].jump_cents = 0  # type: ignore[misc]
    with pytest.raises(dataclasses.FrozenInstanceError):
        analysis.segments[0].severity = mg.CLIFF  # type: ignore[misc]
    assert isinstance(analysis.segments, tuple) and isinstance(analysis.cliffs, tuple)


# --------------------------------------------------------------------------- #
# Adaptador de la ruta vertical
# --------------------------------------------------------------------------- #


class FakeChain:
    """Sustituto de `vertical_irpf.assess` con su misma firma: cuenta llamadas y rentas vistas.

    Tipo del 19 % estatal y 9,5 % autonómico sobre la renta general del caso; con `cliff_over`, el
    estatal pierde una reducción de 500 € al superar esa renta general. Lee la renta por el canal
    correcto (bruto del trabajo o renta neta de la actividad), como la cadena real.
    """

    def __init__(self, *, cliff_over: int | None = None, fail_over: int | None = None, undetermined: bool = False):
        self.cliff_over = cliff_over
        self.fail_over = fail_over
        self.undetermined = undetermined
        self.calls = 0

    def __call__(self, case):
        self.calls += 1
        compensation = case.compensation
        if case.professional_activity_applicable:
            general = case.business_income_cents
            # El incremento sube bruto y renta neta a la vez (PR #109): su diferencia no cambia.
            assert compensation.gross_cents - general == 100_000
        else:
            general = compensation.gross_cents
        assert general is not None
        if self.fail_over is not None and general > self.fail_over:
            raise irpf.FactsIncomplete("falta un hecho en esta renta")
        estatal = _round(Fraction(19, 100) * general) + _round(Fraction(19, 100) * case.movable_capital_income_cents)
        if self.cliff_over is not None and general > self.cliff_over:
            estatal += 50_000
        autonomico = _round(Fraction(95, 1000) * general)
        return SimpleNamespace(terms=self._terms(case, estatal, autonomico))

    def _terms(self, case, estatal, autonomico):
        evidence = (states.Evidence(kind="hecho", reference="evaluador sintético"),)
        out = []
        for tax, amount in (("irpf_estatal", estatal), ("irpf_autonomico", autonomico)):
            if self.undetermined and tax == "irpf_autonomico":
                out.append(states.Term(tax, case.person.id, case.exercise, states.State.UNAVAILABLE, None, reason="sin módulo"))
            else:
                out.append(states.Term(tax, case.person.id, case.exercise, states.State.DETERMINED, amount, evidence))
        return tuple(out)


def test_vertical_localiza_un_precipicio_en_la_renta_general_del_trabajo():
    chain = FakeChain(cliff_over=1_250_000)  # 12.500,00 € de bruto; el caso parte de 12.000,00 €
    analysis = mg.analyze_vertical_case(synthetic_case(), assess=chain)
    assert isinstance(analysis, mg.MarginalAnalysis) and analysis.available
    assert analysis.base_income_cents == 1_200_000
    (cliff,) = analysis.cliffs
    assert (cliff.threshold_income_cents, cliff.distance_from_base_cents, cliff.direction) == (1_250_000, 50_000, "above")
    assert cliff.triggering_taxes == ("irpf_estatal",)
    assert 50_000 <= cliff.jump_cents <= 50_001
    assert set(analysis.segments[0].delta_by_tax_cents) == {"irpf_estatal", "irpf_autonomico"}


def test_vertical_canal_factura_barre_los_ingresos_integros_y_sube_la_renta_neta():
    chain = FakeChain(cliff_over=1_250_000)  # sobre la renta NETA; el eje es el bruto facturado
    case = invoice_case()
    analysis = mg.analyze_vertical_case(case, assess=chain)
    assert isinstance(analysis, mg.MarginalAnalysis)
    assert analysis.base_income_cents == case.compensation.gross_cents == 1_300_000
    (cliff,) = analysis.cliffs
    # La renta neta (12.000,00) va 1.000,00 por debajo del bruto: el umbral neto 12.500,00 es el bruto 13.500,00.
    assert cliff.threshold_income_cents == 1_350_000 and cliff.distance_from_base_cents == 50_000


def test_vertical_no_deja_el_caso_original_modificado():
    case = synthetic_case()
    mg.analyze_vertical_case(case, assess=FakeChain())
    assert case == synthetic_case()


def test_vertical_rentas_del_ahorro_y_otros_impuestos_sobre_el_mismo_eje():
    case = dataclasses.replace(synthetic_case(), movable_capital_income_cents=300_000)
    analysis = mg.analyze_vertical_case(
        case, component="savings_income", assess=FakeChain(), extra_burden=lambda income: {SS: income * 55 // 100}
    )
    assert isinstance(analysis, mg.MarginalAnalysis)
    assert analysis.base_income_cents == 300_000
    # 19 % (ahorro, estatal) + 55 % de otro impuesto = 74 %: anómalo aunque el IRPF solo sea el 19 %.
    assert len(analysis.anomalies) == 40 and analysis.cliffs == ()
    assert set(analysis.segments[0].delta_by_tax_cents) == {"irpf_estatal", "irpf_autonomico", "cotizaciones_ss"}
    assert analysis.segments[0].effective_rate == Fraction(74, 100)


def test_vertical_extra_burden_no_puede_redefinir_el_irpf():
    with pytest.raises(ValueError, match="no puede redefinir"):
        mg.analyze_vertical_case(synthetic_case(), assess=FakeChain(), extra_burden=lambda i: {EST: 1})


def test_vertical_componente_desconocido_es_un_error_de_programacion():
    with pytest.raises(ValueError, match="componente desconocido"):
        mg.analyze_vertical_case(synthetic_case(), component="patrimonio", assess=FakeChain())


@pytest.mark.parametrize("residence", ["NA", "BI", "GI"])
def test_vertical_residencia_no_cableada_no_ejecuta_la_cadena_ni_emite_cifras(residence):
    chain = FakeChain()
    case = dataclasses.replace(
        synthetic_case(), person=dataclasses.replace(synthetic_case().person, residence=residence)
    )
    result = mg.analyze_vertical_case(case, assess=chain)
    assert isinstance(result, mg.MarginalUnavailable) and not result.available
    assert result.state is states.State.UNAVAILABLE
    assert result.blocked_by == ("person.residence",)
    assert residence in result.reason and "no se emite ninguna cifra" in result.reason
    assert chain.calls == 0, "ni se llama a la cadena para una residencia no soportada"
    document = json.loads(result.to_json())
    assert document["state"] == "unavailable"
    assert set(document) == {"schema", "state", "component", "reason", "blocked_by"}, "ninguna cifra, ningún tramo"


@pytest.mark.parametrize(("residence", "module"), [("MD", "Madrid_regional_settlement"), ("CT", "Catalonia_tax_liability")])
def test_vertical_madrid_y_cataluna_ejecutan_su_normativa(residence, module):
    case = dataclasses.replace(synthetic_case(), person=dataclasses.replace(synthetic_case().person, residence=residence))
    result = mg.analyze_vertical_case(case)
    assert not isinstance(result, mg.MarginalUnavailable)
    assessment = irpf.assess(case)
    assert assessment.values["regional_net_tax_liability"].module == module
    assert not any(run.module == "Galicia_tax_liability" for run in assessment.values.values())


def test_vertical_sociedad_cotizada_es_unavailable():
    case = dataclasses.replace(synthetic_case(), company=dataclasses.replace(synthetic_case().company, unlisted=False))
    chain = FakeChain()
    result = mg.analyze_vertical_case(case, assess=chain)
    assert isinstance(result, mg.MarginalUnavailable) and "company.unlisted" in result.blocked_by
    assert chain.calls == 0


def test_vertical_sin_residencia_o_sin_fecha_de_nacimiento_es_unavailable():
    base = synthetic_case()
    no_residence = dataclasses.replace(base, person=dataclasses.replace(base.person, residence=""))
    result = mg.analyze_vertical_case(no_residence)  # la cadena real se niega antes de ejecutar nada
    assert isinstance(result, mg.MarginalUnavailable) and "residencia" in result.reason
    no_birth = dataclasses.replace(base, person=dataclasses.replace(base.person, birth_date=None))
    chain = FakeChain()
    result = mg.analyze_vertical_case(no_birth, assess=chain)
    assert isinstance(result, mg.MarginalUnavailable) and result.blocked_by == ("person.birth_date",)
    assert chain.calls == 0


def test_vertical_canal_factura_sin_renta_neta_es_unavailable():
    case = dataclasses.replace(invoice_case(), business_income_cents=None)
    chain = FakeChain()
    result = mg.analyze_vertical_case(case, assess=chain)
    assert isinstance(result, mg.MarginalUnavailable)
    assert result.blocked_by == ("business_income_cents",) and "arts. 27-32" in result.reason
    assert chain.calls == 0


def test_vertical_sin_hecho_de_trabajo_es_unavailable():
    case = dataclasses.replace(synthetic_case(), compensation=None)
    result = mg.analyze_vertical_case(case, assess=FakeChain())
    assert isinstance(result, mg.MarginalUnavailable) and result.blocked_by == ("compensation.gross_cents",)


def test_vertical_un_hecho_que_falta_a_mitad_de_barrido_no_deja_cifras_parciales():
    result = mg.analyze_vertical_case(synthetic_case(), assess=FakeChain(fail_over=1_300_000))
    assert isinstance(result, mg.MarginalUnavailable) and "falta un hecho" in result.reason
    assert not hasattr(result, "segments")


def test_vertical_un_termino_no_determinado_bloquea_todo_el_barrido():
    chain = FakeChain(undetermined=True)
    result = mg.analyze_vertical_case(synthetic_case(), assess=chain)
    assert isinstance(result, mg.MarginalUnavailable)
    assert result.blocked_by == ("irpf_autonomico",) and "sin módulo" in result.reason
    assert chain.calls == 1, "falla en el caso base, antes del barrido"


def test_vertical_ventana_y_paso_son_configurables():
    analysis = mg.analyze_vertical_case(synthetic_case(), assess=FakeChain(), window_cents=50_000, step_cents=25_000)
    assert isinstance(analysis, mg.MarginalAnalysis)
    assert (analysis.window_cents, analysis.step_cents, len(analysis.segments)) == (50_000, 25_000, 4)


@requires_backend
def test_vertical_con_la_cadena_real_el_barrido_termina_y_es_determinista():
    first = mg.analyze_vertical_case(synthetic_case(), window_cents=200_000, step_cents=100_000)
    assert isinstance(first, mg.MarginalAnalysis)
    assert first.to_json() == mg.analyze_vertical_case(synthetic_case(), window_cents=200_000, step_cents=100_000).to_json()
    assert set(first.segments[0].delta_by_tax_cents) == {"irpf_estatal", "irpf_autonomico"}
