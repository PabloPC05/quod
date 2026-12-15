"""Contrato de estados, términos y flujos de la ruta vertical (sin backend)."""

from __future__ import annotations

import pytest

import vertical_coverage as coverage
import vertical_states as states

pytestmark = pytest.mark.synthetic_non_decisional


def term(**overrides):
    base = dict(
        tax="irpf_estatal",
        actor="socio_a",
        exercise=2026,
        state=states.State.DETERMINED,
        amount_cents=100,
        evidence=(states.Evidence(kind="hecho", reference="hecho declarado"),),
    )
    base.update(overrides)
    return states.Term(**base)


def test_unavailable_no_lleva_importe():
    with pytest.raises(ValueError):
        term(state=states.State.UNAVAILABLE, amount_cents=100, reason="falta el módulo")


def test_unavailable_exige_motivo():
    with pytest.raises(ValueError):
        term(state=states.State.UNAVAILABLE, amount_cents=None, reason="")


def test_determined_exige_evidencia():
    with pytest.raises(ValueError):
        term(evidence=())


def test_conditional_exige_condicion():
    with pytest.raises(ValueError):
        term(state=states.State.CONDITIONAL, condition="")


def test_conditional_no_es_importe_cierto():
    conditional = term(state=states.State.CONDITIONAL, condition="opción del art. 14.2.d)")
    assert conditional.counted is True
    assert states.aggregate_state([conditional]) is states.State.CONDITIONAL


def test_agregado_es_el_peor_termino():
    determined = term()
    conditional = term(state=states.State.CONDITIONAL, condition="pendiente")
    unavailable = term(state=states.State.UNAVAILABLE, amount_cents=None, reason="sin módulo")
    assert states.aggregate_state([determined, determined]) is states.State.DETERMINED
    assert states.aggregate_state([determined, conditional]) is states.State.CONDITIONAL
    assert states.aggregate_state([determined, conditional, unavailable]) is states.State.UNAVAILABLE
    assert states.aggregate_state([]) is states.State.UNAVAILABLE


def test_unavailable_no_suma_en_el_conjunto():
    conjunto = states.TermSet()
    conjunto.add(term(amount_cents=1_000))
    conjunto.add(term(tax="isd", state=states.State.UNAVAILABLE, amount_cents=None, reason="hueco"))
    assert conjunto.total_cents() == 1_000
    assert conjunto.complete() is False


def test_flujos_que_nunca_son_carga():
    for concept in ("retencion", "iva_repercutido_recuperable", "cobro_precio"):
        assert concept in states.Flow.NON_BURDEN_CONCEPTS
    flow = states.Flow(actor="socio_a", exercise=2026, concept="retencion", amount_cents=1_800, counted_in_burden=True)
    assert flow.counted_in_burden is True  # el dataclass no lo impide: lo rechaza el validador
    assert flow.as_json()["counted_in_burden"] is True


def test_cobertura_se_lee_de_la_matriz():
    entries = coverage.load()
    assert coverage.state_of("src/ccaa/2026/galicia/galicia_scale.catala_en.md", entries) == "auditado"
    assert coverage.state_of("src/lirpf/2026/capital_gains_rules.catala_en.md", entries) == "auditado"
    assert coverage.state_of("src/no/existe.catala_en.md", entries) is None
