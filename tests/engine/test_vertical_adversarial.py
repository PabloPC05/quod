"""Pruebas adversarias de la ruta vertical: perímetro, procedencia, delta y liquidez.

Cada caso intenta **romper** una regla de publicación, no confirmarla: dos actores con el mismo
impuesto, dos ejercicios, claves repetidas, impuestos ausentes, evidencia que se declara mejor de lo
que es, comparaciones de hechos distintos y deltas que caen. El objetivo es que el informe se niegue
o lo nombre, nunca que sume o elija en silencio.

Todo es sintético: no hay datos personales ni cierra ninguna cobertura.
"""

from __future__ import annotations

import dataclasses

import pytest

import vertical_catala as vc
import vertical_delta as delta
import vertical_facts as facts
import vertical_report as report_module
import vertical_scenarios as scen
import vertical_states as states
import vertical_total_burden as adapter
from vertical_support import requires_backend

pytestmark = pytest.mark.synthetic_non_decisional

AUDITADO = "src/lirpf/2026/state_gross_tax.catala_en.md"


def _catala_evidence(**overrides) -> states.Evidence:
    base = dict(
        kind="catala",
        reference="State_gross_tax.StateGrossTax.state_gross_tax",
        module=AUDITADO,
        scope="StateGrossTax",
        output="state_gross_tax",
        coverage_state="auditado",
        backend="python",
        module_sha256=vc.module_sha256("State_gross_tax"),
    )
    base.update(overrides)
    return states.Evidence(**base)


def _determined(tax: str, *, actor: str = "socio_a", exercise: int = 2026, cents: int = 100) -> states.Term:
    return states.Term(
        tax=tax,
        actor=actor,
        exercise=exercise,
        state=states.State.DETERMINED,
        amount_cents=cents,
        evidence=(_catala_evidence(),),
    )


def _unavailable(tax: str, *, actor: str = "socio_a", exercise: int = 2026, reason: str = "hueco") -> states.Term:
    return states.Term(
        tax=tax,
        actor=actor,
        exercise=exercise,
        state=states.State.UNAVAILABLE,
        amount_cents=None,
        reason=reason,
    )


def _not_applicable(tax: str, *, actor: str = "socio_a", exercise: int = 2026) -> states.Term:
    return states.Term(
        tax=tax,
        actor=actor,
        exercise=exercise,
        state=states.State.NOT_APPLICABLE,
        amount_cents=None,
        evidence=(states.Evidence(kind="hecho", reference="hechos del caso, prueba adversaria"),),
        reason="el impuesto no existe en el perímetro de estos hechos",
    )


def _report(case, terms, *, flows=(), marginal=(), comparisons=(), ordering=None) -> report_module.Report:
    return report_module.Report(
        case=case,
        terms=tuple(terms),
        flows=tuple(flows),
        scenarios=(),
        comparisons=tuple(comparisons),
        marginal=tuple(marginal),
        ordering=ordering or report_module.Ordering(allowed=False, reasons=("incompleto",)),
    )


def _full_perimeter(*, actor: str, exercise: int = 2026) -> list[states.Term]:
    taxes = report_module.PERSON_TAXES if actor == "socio_a" else report_module.COMPANY_TAXES
    return [_determined(tax, actor=actor, exercise=exercise) for tax in taxes]


# --------------------------------------------------------------------------- #
# 1. Dos actores con el mismo impuesto
# --------------------------------------------------------------------------- #


def test_dos_actores_con_el_mismo_impuesto_no_se_funden(synthetic_case):
    terms = _full_perimeter(actor="socio_a") + _full_perimeter(actor="sociedad_x")
    report = _report(synthetic_case, terms)
    assert report_module.validate(report).ok, report_module.validate(report).errors

    grouped = adapter.perimeter_terms(report)
    assert len(grouped["iva"]) == 2
    assert {t.actor for t in grouped["iva"]} == {"socio_a", "sociedad_x"}
    # El contrato de carga total no puede publicar dos cuotas del mismo impuesto en una fila: se
    # niega y nombra los dos pares en vez de quedarse con el primero.
    blocker = next(b for b in adapter.gate_report(report) if b.startswith("iva:"))
    assert "socio_a en 2026" in blocker and "sociedad_x en 2026" in blocker


# --------------------------------------------------------------------------- #
# 2. Dos ejercicios del mismo impuesto
# --------------------------------------------------------------------------- #


def test_dos_ejercicios_del_mismo_impuesto_no_se_suman(synthetic_case):
    terms = (
        _full_perimeter(actor="socio_a", exercise=2026)
        + _full_perimeter(actor="socio_a", exercise=2027)
        # La sociedad del caso también entra: su perímetro no se acredita con el del socio.
        + _full_perimeter(actor="sociedad_x", exercise=2026)
    )
    report = _report(synthetic_case, terms)
    assert report_module.validate(report).ok
    grouped = adapter.perimeter_terms(report)
    assert {t.exercise for t in grouped["irpf_estatal"]} == {2026, 2027}
    assert any("socio_a en 2027" in b for b in adapter.gate_report(report))
    # El total de cada par es suyo: 2027 no hereda la cifra de 2026.
    assert report.total_cents(actor="socio_a", exercise=2026) == report.total_cents(
        actor="socio_a", exercise=2027
    )
    assert len(report.actor_exercise_pairs()) == 3


# --------------------------------------------------------------------------- #
# 3. Duplicados y ausencias
# --------------------------------------------------------------------------- #


def test_una_clave_repetida_es_doble_computo(synthetic_case):
    terms = _full_perimeter(actor="socio_a")
    terms.append(_determined("irpf_estatal", cents=9_999))
    errors = report_module.validate(_report(synthetic_case, terms)).errors
    assert any("2 términos con la misma clave" in e for e in errors)
    # Y el informe no suma las dos cuotas en silencio.
    assert "suma" in " ".join(errors) or "doble cómputo" in " ".join(errors)


def test_un_impuesto_ausente_en_un_par_se_nombra(synthetic_case):
    terms = _full_perimeter(actor="socio_a", exercise=2026)
    terms = [t for t in terms if not (t.tax == "isd")]
    terms.append(_determined("irpf_estatal", exercise=2027))
    errors = report_module.validate(_report(synthetic_case, terms)).errors
    assert any("socio_a en 2026: faltan términos del perímetro (isd)" in e for e in errors)
    # El perímetro de 2026 no se acredita con un término de 2027.
    assert any("socio_a en 2027: faltan términos del perímetro" in e for e in errors)


# --------------------------------------------------------------------------- #
# 4. No aplicable no es cero ni desconocido
# --------------------------------------------------------------------------- #


def test_no_aplicable_no_es_cero_ni_desconocido():
    not_applicable = _not_applicable("iva")
    assert not_applicable.amount_cents is None
    assert not_applicable.counted is False
    # Un cero acreditado sí es un importe, y suma cero pero se ve como determinado.
    zero = states.Term(
        tax="iva",
        actor="socio_a",
        exercise=2026,
        state=states.State.DETERMINED,
        amount_cents=0,
        evidence=(states.Evidence(kind="hecho", reference="declaración sintética sin cuota"),),
    )
    assert zero.counted is True
    assert states.aggregate_state([zero]) is states.State.DETERMINED
    assert states.aggregate_state([not_applicable]) is states.State.NOT_APPLICABLE
    # Un agregado con un hueco sigue siendo un hueco, aunque lo demás no aplique.
    assert (
        states.aggregate_state([not_applicable, _unavailable("isd")]) is states.State.UNAVAILABLE
    )
    # Y no aplicable convive con determinado sin degradarlo.
    assert states.aggregate_state([not_applicable, zero]) is states.State.DETERMINED


def test_el_informe_no_convierte_lo_desconocido_en_cero(synthetic_case):
    report = report_module.build(synthetic_case)
    person = report.case.person.id
    iva = next(
        t for t in report.terms if t.tax == "iva" and t.actor == person and t.exercise == 2026
    )
    assert iva.state is states.State.NOT_APPLICABLE
    ip = next(
        t for t in report.terms if t.tax == "ip_itsgf" and t.actor == person and t.exercise == 2026
    )
    assert ip.state is states.State.UNAVAILABLE
    assert ip.amount_cents is None
    isd = next(
        t for t in report.terms if t.tax == "isd" and t.actor == person and t.exercise == 2026
    )
    assert isd.state is states.State.NOT_APPLICABLE
    assert isd.reason


# --------------------------------------------------------------------------- #
# 5. Procedencia falsa
# --------------------------------------------------------------------------- #


def test_procedencia_que_sube_la_cobertura_se_rechaza(synthetic_case):
    forged = states.Term(
        tax="irpf_estatal",
        actor="socio_a",
        exercise=2026,
        state=states.State.DETERMINED,
        amount_cents=100,
        evidence=(_catala_evidence(coverage_state="validado_aeat"),),
    )
    errors = report_module.validate(_report(synthetic_case, [forged])).errors
    assert any("docs/COVERAGE.md dice `auditado`" in e for e in errors)


def test_procedencia_con_sha_falso_se_rechaza(synthetic_case):
    forged = states.Term(
        tax="irpf_estatal",
        actor="socio_a",
        exercise=2026,
        state=states.State.DETERMINED,
        amount_cents=100,
        evidence=(_catala_evidence(module_sha256="0" * 64),),
    )
    errors = report_module.validate(_report(synthetic_case, [forged])).errors
    assert any("procedencia falsa" in e for e in errors)


def test_procedencia_de_un_modulo_que_no_esta_en_la_matriz(synthetic_case):
    forged = states.Term(
        tax="irpf_estatal",
        actor="socio_a",
        exercise=2026,
        state=states.State.DETERMINED,
        amount_cents=100,
        evidence=(
            _catala_evidence(
                module="src/lirpf/2026/modulo_inventado.catala_en.md",
                module_sha256=vc.module_sha256("State_gross_tax"),
            ),
        ),
    )
    errors = report_module.validate(_report(synthetic_case, [forged])).errors
    assert any("no está en docs/COVERAGE.md" in e for e in errors)


def test_una_evidencia_catala_sin_sha_no_vale(synthetic_case):
    forged = states.Term(
        tax="irpf_estatal",
        actor="socio_a",
        exercise=2026,
        state=states.State.DETERMINED,
        amount_cents=100,
        evidence=(_catala_evidence(module_sha256=""),),
    )
    errors = report_module.validate(_report(synthetic_case, [forged])).errors
    assert any("sin sha256 del módulo" in e for e in errors)


# --------------------------------------------------------------------------- #
# 6. Comparación no equivalente
# --------------------------------------------------------------------------- #


def test_venta_directa_frente_a_retribucion_real_no_es_equivalente(synthetic_case):
    sale, both = scen.first_pair(synthetic_case)
    assert (sale.id, both.id) == ("S1", "S1+S2")
    assert both.signature.same_result_as(sale.signature) is False
    comparison = report_module._compare_scenarios(sale, both, (), ())
    assert comparison.equivalent is False
    assert comparison.differences
    assert any("resultado económico distinto" in reason for reason in comparison.reasons)
    assert report_module.ordering_for((), [comparison]).allowed is False


def test_el_primer_par_del_informe_es_venta_directa_frente_a_retribucion_mas_transmision(synthetic_case):
    report = report_module.build(synthetic_case)
    first = report.comparisons[0]
    assert (first.baseline, first.candidate) == ("S1", "S1+S2")
    _, combined = scen.first_pair(synthetic_case)
    assert "Retribución real" in combined.name
    assert combined.signature.same_result_as(scen.first_pair(synthetic_case)[0].signature) is False
    # La equivalencia la deciden los hechos, no la ruta: con estos hechos no lo son.
    assert first.equivalent is False


# --------------------------------------------------------------------------- #
# 7. Liquidez: retención e IVA recuperable no son carga
# --------------------------------------------------------------------------- #


def test_la_retencion_y_el_iva_recuperable_no_suman(synthetic_case):
    terms = _full_perimeter(actor="socio_a") + _full_perimeter(actor="sociedad_x")
    flows = (
        states.Flow(actor="socio_a", exercise=2026, concept="retencion", amount_cents=1_800_00),
        states.Flow(
            actor="sociedad_x", exercise=2026, concept="iva_repercutido_recuperable", amount_cents=2_100_00
        ),
        states.Flow(actor="socio_a", exercise=2026, concept="cotizacion_ss", amount_cents=780_00),
    )
    report = _report(synthetic_case, terms, flows=flows)
    assert report_module.validate(report).ok, report_module.validate(report).errors
    assert report.total_cents() == sum(t.amount_cents or 0 for t in terms)

    smuggled = dataclasses.replace(flows[0], counted_in_burden=True)
    errors = report_module.validate(_report(synthetic_case, terms, flows=(smuggled,))).errors
    assert any("un flujo no se suma a la carga" in e for e in errors)


def test_un_concepto_no_puede_ser_flujo_y_termino_a_la_vez(synthetic_case):
    terms = _full_perimeter(actor="socio_a")
    flow = states.Flow(actor="socio_a", exercise=2026, concept="iva", amount_cents=100)
    errors = report_module.validate(_report(synthetic_case, terms, flows=(flow,))).errors
    assert any("a la vez como flujo y como término" in e for e in errors)


# --------------------------------------------------------------------------- #
# 8. Delta con signo
# --------------------------------------------------------------------------- #


def _marginal(point: delta.DeltaPoint) -> delta.MarginalPoint:
    return delta.MarginalPoint(component="general_income", increment_cents=100_000, points=(point,))


def test_un_delta_negativo_se_publica_con_su_signo(synthetic_case):
    point = delta.DeltaPoint(
        tax="irpf_estatal",
        actor="socio_a",
        exercise=2026,
        baseline_cents=1_000_00,
        candidate_cents=900_00,
        state=states.State.DETERMINED,
        note="anomalía: la cuota cae 100,00 con más renta y se publica así",
    )
    assert point.delta_cents == -100_00
    assert point.as_json()["delta_cents"] == -100_00
    report = _report(
        synthetic_case,
        _full_perimeter(actor="socio_a") + _full_perimeter(actor="sociedad_x"),
        marginal=(_marginal(point),),
    )
    assert report_module.validate(report).ok, report_module.validate(report).errors


def test_un_delta_negativo_sin_anomalia_declarada_se_rechaza(synthetic_case):
    point = delta.DeltaPoint(
        tax="irpf_estatal",
        actor="socio_a",
        exercise=2026,
        baseline_cents=1_000_00,
        candidate_cents=900_00,
        state=states.State.DETERMINED,
        note="",
    )
    errors = report_module.validate(
        _report(synthetic_case, _full_perimeter(actor="socio_a"), marginal=(_marginal(point),))
    ).errors
    assert any("delta negativo" in e and "sin anomalía" in e for e in errors)


class _IncoherentPoint:
    """Punto de delta que declara una diferencia que no es la resta de sus dos bases."""

    tax = "irpf_estatal"
    actor = "socio_a"
    exercise = 2026
    baseline_cents = 1_000_00
    candidate_cents = 900_00
    state = states.State.DETERMINED
    note = "diferencia escrita a mano"

    @property
    def delta_cents(self) -> int:
        return -50_00


def test_un_delta_incoherente_se_rechaza(synthetic_case):
    marginal = delta.MarginalPoint(
        component="general_income", increment_cents=100_000, points=(_IncoherentPoint(),)
    )
    errors = report_module.validate(
        _report(synthetic_case, _full_perimeter(actor="socio_a"), marginal=(marginal,))
    ).errors
    assert any("delta incoherente" in e for e in errors)


# --------------------------------------------------------------------------- #
# 9. Canal factura: renta de actividad y cadena auditada (W1-18 → W4-PF-03)
# --------------------------------------------------------------------------- #


def test_sin_renta_de_actividad_no_se_publica_un_cero():
    case = dataclasses.replace(facts.invoice_case(), business_income_cents=None)
    assert any(gap.field == "business_income_cents" for gap in case.gaps())
    report = report_module.build(case)
    irpf_terms = [
        t for t in report.terms if t.tax.startswith("irpf") and t.exercise == report.case.exercise
    ]
    assert irpf_terms
    for term in irpf_terms:
        assert term.state is states.State.UNAVAILABLE
        assert term.amount_cents is None
        assert "business_income_cents" in term.reason


def test_un_puerto_que_devuelve_cifra_sin_evidencia_no_puede_publicar():
    """El puerto tipado devuelve cifra **con** evidencia o el hueco: no hay tercera vía."""
    import vertical_ports as ports

    sin_evidencia = ports.PortResult(state=states.State.DETERMINED, amount_cents=1_000_00)
    with pytest.raises(ValueError):
        sin_evidencia.as_term("impuesto_sociedades", "sociedad_x", 2026)
    # Y el puerto por defecto sigue devolviendo el hueco con su ticket.
    hueco = ports.UnavailableCompanyTaxPort().company_tax(
        ports.PortRequest(actor="sociedad_x", exercise=2026)
    )
    assert hueco.state is states.State.UNAVAILABLE
    assert hueco.amount_cents is None
    assert "W4-IS-07" in hueco.blocked_by


@requires_backend
def test_el_canal_factura_conecta_la_retencion_auditada():
    case = facts.invoice_case()
    assessment = __import__("vertical_irpf").assess(case)
    # El 15 % del art. 95.1 lo entrega W1-18 y lo aplica W4-PF-03; no está escrito en la ruta.
    retencion = next(f for f in assessment.flows if f.concept == "retencion")
    assert retencion.amount_cents == 1_950_00
    assert retencion.counted_in_burden is False
    # La cotización del RETA no se publica como flujo ni como cero: sus módulos son esqueleto.
    assert not [f for f in assessment.flows if f.concept == "cotizacion_ss"]
    assert assessment.social_security is not None
    assert assessment.social_security.state is states.State.UNAVAILABLE
    assert assessment.social_security.annual_total_cents is None
    assert {"W4-SS-04", "W4-SS-05"} <= set(assessment.social_security.blocked_by)
    # El IVA devengado sí está calculado por el módulo y sale como flujo de la sociedad.
    iva = next(f for f in assessment.flows if f.concept == "iva_repercutido_recuperable")
    assert iva.actor == case.company.id
    assert iva.amount_cents == 2_730_00
    assert iva.counted_in_burden is False
    assert not [t for t in assessment.terms if t.tax in {"retencion", "cotizacion_ss"}]


@requires_backend
def test_el_tramo_de_inicio_lo_decide_el_modulo_no_un_tipo_fijo():
    case = facts.invoice_case()
    compensation = case.compensation
    assert compensation is not None
    facts_7 = facts.ProfessionalWithholdingFacts(
        start_up_tax_period_index=0,
        activity_exercised_in_year_before_start=False,
        start_up_conditions_communicated_to_payer=True,
        ceuta_or_melilla_deduction=False,
        four_supports_seven_percent=False,
    )
    startup = dataclasses.replace(
        case, compensation=dataclasses.replace(compensation, professional_withholding=facts_7)
    )
    import vertical_irpf as irpf

    assert irpf.professional_withholding(startup).amount_cents == 910_00
    assert irpf.professional_withholding(case).amount_cents == 1_950_00
    run = irpf.professional_withholding(case).amount_run
    assert run.coverage_state == "auditado"
    assert run.scope == "PfProfessionalActivityWithholding"


@requires_backend
def test_sin_hechos_del_art_95_no_se_supone_la_retencion():
    import vertical_irpf as irpf

    case = facts.invoice_case()
    compensation = case.compensation
    assert compensation is not None
    without = dataclasses.replace(
        case, compensation=dataclasses.replace(compensation, professional_withholding=None)
    )
    with pytest.raises(irpf.FactsIncomplete):
        irpf.professional_withholding(without)
