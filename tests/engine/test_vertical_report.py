"""Informe: términos por actor y ejercicio, orden y reglas de publicación (con backend).

Los importes que se fijan aquí salen de la cadena auditada del IRPF y del caso sintético; las
comprobaciones que importan son las de **forma**: que un total incompleto no se ordene, que la
retención no se sume, que el perímetro no omita un impuesto y que el validador rechace el informe
que incumpla cualquiera de las tres.
"""

from __future__ import annotations

import pytest

import vertical_facts as facts
import vertical_ports as ports
import vertical_report as report_module
import vertical_states as states
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional, requires_backend]


@pytest.fixture(scope="module")
def report(synthetic_case):
    return report_module.build(synthetic_case)


def test_informe_valido_y_orden_rechazado(report):
    check = report_module.validate(report)
    assert check.ok, check.errors
    assert report.ordering.allowed is False
    assert report.ordering.best is None
    assert report.ordering.reasons


def test_terminos_del_socio_en_el_ejercicio(report):
    person = report.case.person.id
    terms = {t.tax: t for t in report.terms_of(actor=person, exercise=2026)}
    assert terms["irpf_estatal"].amount_cents == 4_796_71
    assert terms["irpf_autonomico"].amount_cents == 4_774_01
    assert terms["irpf_estatal"].state is states.State.DETERMINED
    assert terms["irpf_autonomico"].state is states.State.DETERMINED
    # El subtotal suma lo cuantificado; el total es `None` porque el perímetro no está completo.
    assert report.subtotal_cents(actor=person, exercise=2026) == 4_796_71 + 4_774_01
    assert report.total_or_none(actor=person, exercise=2026) is None
    assert report.total_cents(actor=person, exercise=2026) is None
    assert report.complete(actor=person, exercise=2026) is False
    assert report.blocking_taxes(actor=person, exercise=2026)
    assert report.state_of(actor=person, exercise=2026) is states.State.UNAVAILABLE


def test_el_ejercicio_siguiente_se_publica_sin_cifra(report):
    person = report.case.person.id
    terms = [t for t in report.terms_of(actor=person, exercise=2027)]
    # El perímetro entero del ejercicio se publica: no se omite un impuesto por no tener hechos.
    assert {t.tax for t in terms} == set(report_module.PERSON_TAXES)
    assert all(t.state is states.State.UNAVAILABLE for t in terms)
    assert all("art. 14.2.d" in t.reason for t in terms)
    assert all("G-04" in t.blocked_by for t in terms)


def test_perimetro_completo_por_par_actor_ejercicio(report):
    person = report.case.person.id
    company = report.case.company.id
    assert {t.tax for t in report.terms_of(actor=person, exercise=2026)} == set(report_module.PERSON_TAXES)
    assert set(report_module.COMPANY_TAXES) <= {
        t.tax for t in report.terms_of(actor=company, exercise=2026)
    }
    # Un par (actor, ejercicio) no acredita el perímetro de otro: 2027 también tiene sus ocho.
    assert {t.tax for t in report.terms_of(actor=person, exercise=2027)} == set(report_module.PERSON_TAXES)
    assert len(report.actor_exercise_pairs()) == 3


def test_la_retencion_no_entra_en_la_carga(report):
    # La retención del art. 99 LIRPF y la cotización del art. 145 LGSS son flujos distintos y
    # ninguno se suma a la carga: la retención minora la cuota diferencial y la cotización ya está
    # dentro del rendimiento neto del trabajo (trabajador) y del coste de la sociedad (empresario).
    assert [f.concept for f in report.flows] == ["retencion", "cotizacion_ss", "cotizacion_ss"]
    assert all(f.counted_in_burden is False for f in report.flows)
    assert report.subtotal_cents() == sum(t.amount_cents or 0 for t in report.terms if t.counted)
    # La cuota del IS y los huecos del perímetro impiden publicar un total.
    assert report.total_cents() is None


def test_la_sociedad_no_se_estima_con_un_tipo_fijo(report):
    company = report.case.company.id
    term = next(t for t in report.terms_of(actor=company) if t.tax == "impuesto_sociedades")
    assert term.state is states.State.UNAVAILABLE
    assert term.amount_cents is None
    assert term.blocked_by == ("W4-IS-07",)


def test_comparaciones_cerradas_por_defecto(report):
    assert [c.baseline + ">" + c.candidate for c in report.comparisons] == ["S1>S1+S2", "S1>S3", "S2>S4"]
    # La venta frente a la venta con retribución publica el delta real de cuota sin ordenar.
    first = report.comparisons[0]
    assert first.equivalent is False
    deltas = {p.tax: p.delta_cents for p in first.points if p.exercise == 2026}
    # Las dos cadenas parten de la misma base y redondean su propia cuota, así que el delta de cada
    # una puede diferir en un céntimo; lo que no puede es tener signos distintos.
    assert deltas["irpf_estatal"] > 0
    assert deltas["irpf_autonomico"] > 0
    assert abs(deltas["irpf_estatal"] - deltas["irpf_autonomico"]) <= 2
    # La venta aplazada es el mismo resultado con otro tiempo: sin coste de caja no hay orden.
    second = report.comparisons[1]
    assert second.equivalent is True
    assert second.timing_differences
    assert any("G-09" in reason for reason in second.reasons)


def test_delta_marginal_sale_de_dos_ejecuciones(report):
    components = {point.component: point for point in report.marginal}
    assert set(components) == {"general_income", "savings_income"}
    for point in report.marginal:
        assert point.increment_cents == 100_000
        assert point.total_rate() is not None
        assert point.total_rate() > 0
        assert all(p.delta_cents >= 0 for p in point.points)
    # El ahorro no tributa al mismo tipo marginal que la base general: son escalas distintas.
    assert components["general_income"].total_rate() != components["savings_income"].total_rate()


def test_invariantes_de_la_cadena(report):
    assert any("art. 62" in text for text in report.invariants)
    assert any("art. 79" in text for text in report.invariants)
    assert any("art. 14.2.d" in text for text in report.invariants)


def test_el_total_es_none_con_un_termino_sin_cifra_y_el_subtotal_suma_lo_determinado(report):
    """Un subtotal parcial no es un total: nadie puede leerlo como la carga del actor."""
    payload = {f"{t['actor']}/{t['exercise']}": t for t in report.as_json()["totals"]}
    persona = payload[f"{report.case.person.id}/2026"]
    assert persona["total_cents"] is None
    assert persona["complete"] is False
    assert persona["subtotal_cents"] == 4_796_71 + 4_774_01
    assert any("cotizaciones_ss" in item for item in persona["blocking_taxes"])
    # La sociedad tampoco cierra: la cuota íntegra del IS no tiene *scope* propio.
    sociedad = payload[f"{report.case.company.id}/2026"]
    assert sociedad["total_cents"] is None
    assert sociedad["subtotal_cents"] == 0
    assert any("impuesto_sociedades" in item for item in sociedad["blocking_taxes"])

    # El total solo aparece cuando todos los términos del par están determinados o son ausencias.
    completo = report_module.Report(
        case=report.case,
        terms=(
            _determined_term("irpf_estatal", cents=100),
            states.Term(
                tax="isd",
                actor="socio_a",
                exercise=2026,
                state=states.State.NOT_APPLICABLE,
                amount_cents=None,
                evidence=(states.Evidence(kind="hecho", reference="hechos del caso"),),
                reason="no hay acto gratuito en los hechos",
            ),
        ),
        flows=(),
        scenarios=(),
        comparisons=(),
        marginal=(),
        ordering=report_module.Ordering(allowed=False, reasons=("incompleto",)),
    )
    assert completo.total_or_none(actor="socio_a", exercise=2026) == 100
    assert completo.subtotal_cents(actor="socio_a", exercise=2026) == 100
    assert completo.complete(actor="socio_a", exercise=2026) is True
    assert completo.blocking_taxes(actor="socio_a", exercise=2026) == ()


def test_la_cotizacion_del_trabajo_se_cuenta_una_sola_vez(report):
    """El término sigue `unavailable` y su motivo dice que la cotización ya está dentro del neto."""
    person = report.case.person.id
    term = next(
        t
        for t in report.terms_of(actor=person, exercise=2026)
        if t.tax == "cotizaciones_ss"
    )
    assert term.state is states.State.UNAVAILABLE
    assert term.amount_cents is None
    assert "dentro" in term.reason
    assert "no se suma otra vez" in term.reason
    assert "cuota marginal" in term.reason
    # No se publica dos veces: ni como término cuantificado ni como flujo sumado.
    assert not [f for f in report.flows if f.concept == "cotizacion_ss" and f.counted_in_burden]
    assert all(
        f.counted_in_burden is False
        for f in report.flows
        if f.concept in states.Flow.NON_BURDEN_CONCEPTS
    )


def test_json_del_informe(report):
    payload = report.as_json()
    assert payload["schema"] == "quod.vertical_route/1"
    # Los tres estados que el caso usa: calculado, hueco y no aplicable (nunca un cero supuesto).
    assert {t["state"] for t in payload["terms"]} == {"determined", "unavailable", "not_applicable"}
    assert {t["actor"] + str(t["exercise"]) for t in payload["totals"]} == {
        t["actor"] + str(t["exercise"]) for t in payload["terms"]
    }
    assert all(g["id"].startswith("G-") for g in payload["gaps"])
    assert payload["ordering"]["allowed"] is False
    # Ningún ahorro recomendado: el informe no publica una cifra de ahorro.
    assert "savings_cents" not in payload and "recommended_cents" not in payload


# --------------------------------------------------------------------------- #
# Orden: la rama positiva solo con todo determinado (no decisional)
# --------------------------------------------------------------------------- #


def _determined_term(tax: str, actor: str = "socio_a", cents: int = 100) -> states.Term:
    return states.Term(
        tax=tax,
        actor=actor,
        exercise=2026,
        state=states.State.DETERMINED,
        amount_cents=cents,
        evidence=(
            states.Evidence(
                kind="catala",
                reference="Modulo.Scope.output",
                module="src/lirpf/2026/state_gross_tax.catala_en.md",
                scope="StateGrossTax",
                output="state_gross_tax",
                coverage_state="validado_aeat",
                backend="python",
            ),
        ),
    )


def test_el_orden_solo_procede_con_todo_determinado():
    terms = tuple(_determined_term(tax) for tax in report_module.PERSON_TAXES)
    ordering = report_module.ordering_for(terms, [])
    assert ordering.allowed is True

    gap = states.Term(
        tax="isd",
        actor="socio_a",
        exercise=2026,
        state=states.State.UNAVAILABLE,
        amount_cents=None,
        reason="sin hechos de donación",
    )
    ordering = report_module.ordering_for(terms + (gap,), [])
    assert ordering.allowed is False
    assert "isd" in ordering.reasons[0]


def test_el_validador_rechaza_el_flujo_sumado(synthetic_case):
    flow = states.Flow(actor="socio_a", exercise=2026, concept="retencion", amount_cents=100, counted_in_burden=True)
    fake = report_module.Report(
        case=synthetic_case,
        terms=tuple(_determined_term(tax) for tax in report_module.PERSON_TAXES)
        + tuple(_determined_term(tax, actor="sociedad_x") for tax in report_module.COMPANY_TAXES),
        flows=(flow,),
        scenarios=(),
        comparisons=(),
        marginal=(),
        ordering=report_module.Ordering(allowed=False, reasons=("incompleto",)),
        generated_at="2026-12-15T00:00:00+00:00",
    )
    errors = report_module.validate(fake).errors
    assert any("flujo no se suma" in e for e in errors)


def test_el_validador_rechaza_perimetro_incompleto(synthetic_case):
    fake = report_module.Report(
        case=synthetic_case,
        terms=(_determined_term("irpf_estatal"),),
        flows=(),
        scenarios=(),
        comparisons=(),
        marginal=(),
        ordering=report_module.Ordering(allowed=False, reasons=("incompleto",)),
    )
    errors = report_module.validate(fake).errors
    assert any("faltan términos del perímetro" in e for e in errors)


def test_el_validador_exige_la_sociedad_aunque_el_constructor_la_olvide(synthetic_case):
    """El perímetro no se deduce de lo publicado: si falta la sociedad, `validate` falla."""
    solo_socio = tuple(_determined_term(tax) for tax in report_module.PERSON_TAXES)
    fake = report_module.Report(
        case=synthetic_case,
        terms=solo_socio,
        flows=(),
        scenarios=(),
        comparisons=(),
        marginal=(),
        ordering=report_module.Ordering(allowed=False, reasons=("incompleto",)),
    )
    errors = report_module.validate(fake).errors
    assert any(
        f"{synthetic_case.company.id} en {synthetic_case.exercise}: faltan términos del perímetro" in e
        for e in errors
    )
    # La persona del caso tampoco se acredita con términos de otro actor.
    ajeno = report_module.Report(
        case=synthetic_case,
        terms=tuple(
            _determined_term(tax, actor="sociedad_y") for tax in report_module.COMPANY_TAXES
        ),
        flows=(),
        scenarios=(),
        comparisons=(),
        marginal=(),
        ordering=report_module.Ordering(allowed=False, reasons=("incompleto",)),
    )
    errors = report_module.validate(ajeno).errors
    assert any(
        f"{synthetic_case.person.id} en {synthetic_case.exercise}: faltan términos del perímetro" in e
        for e in errors
    )


def test_el_validador_rechaza_ordenar_incompleto(synthetic_case):
    fake = report_module.Report(
        case=synthetic_case,
        terms=tuple(_determined_term(tax) for tax in report_module.PERSON_TAXES)
        + tuple(_determined_term(tax, actor="sociedad_x") for tax in report_module.COMPANY_TAXES)
        + (
            states.Term(
                tax="isd",
                actor="socio_a",
                exercise=2026,
                state=states.State.UNAVAILABLE,
                amount_cents=None,
                reason="hueco",
            ),
        ),
        flows=(),
        scenarios=(),
        comparisons=(),
        marginal=(),
        ordering=report_module.Ordering(allowed=True, reasons=(), best="S1"),
    )
    errors = report_module.validate(fake).errors
    assert any("se ordena un total con términos no determinados" in e for e in errors)


# --------------------------------------------------------------------------- #
# Puertos inyectados
# --------------------------------------------------------------------------- #


class _DeterminedCompanyPort:
    """Puerto sintético que devuelve una cifra con evidencia (no es un cálculo real del IS)."""

    def company_tax(self, request):
        return ports.PortResult(
            state=states.State.DETERMINED,
            amount_cents=1_000_00,
            evidence=(
                states.Evidence(
                    kind="catala",
                    reference="Lis_taxable_base.LisTaxableBase.cuota",
                    module="src/lis/2026/lis_taxable_base.catala_en.md",
                    scope="LisTaxableBase",
                    output="cuota",
                    coverage_state="auditado",
                    backend="python",
                ),
            ),
        )


def test_un_puerto_declarado_ocupa_el_hueco_pero_no_abre_la_puerta(synthetic_case):
    report = report_module.build(synthetic_case, company_tax=_DeterminedCompanyPort())
    term = next(t for t in report.terms if t.tax == "impuesto_sociedades")
    assert term.state is states.State.DETERMINED
    assert term.amount_cents == 1_000_00
    # Sigue sin ordenarse: quedan huecos (ISD, cotizaciones, IP…) y el delta no es completo.
    assert report.ordering.allowed is False
    import vertical_total_burden as adapter

    blockers = adapter.gate_report(report)
    assert any("impuesto_sociedades" in b and "auditado" in b for b in blockers)


def test_el_caso_sin_backend_no_inventa_cifras(monkeypatch, synthetic_case):
    import vertical_catala as vc

    def boom(package: str) -> None:
        raise vc.BridgeUnavailable("sin _target/python")

    monkeypatch.setattr(vc, "ensure", boom)
    report = report_module.build(synthetic_case)
    person = synthetic_case.person.id
    terms = [t for t in report.terms_of(actor=person, exercise=2026) if t.tax.startswith("irpf")]
    assert all(t.state is states.State.UNAVAILABLE for t in terms)
    assert all("Catala" in t.reason or "catala" in t.reason for t in terms)
    assert report.ordering.allowed is False


def test_la_eleccion_del_art_14_2_d_es_un_hecho(synthetic_case):
    """La opción de imputar por cobros no la presume el motor: la declara el contribuyente."""
    import dataclasses

    exercised = report_module.build(dataclasses.replace(synthetic_case, deferred_price_election=True))
    reason = next(
        t.reason for t in exercised.terms if t.exercise == 2027 and t.tax == "irpf_estatal"
    )
    assert "la opción está ejercida" in reason
    assert "G-04" in reason

    discarded = report_module.build(dataclasses.replace(synthetic_case, deferred_price_election=False))
    assert not [t for t in discarded.terms if t.exercise == 2027]
    assert any("art. 14.2.d) descartado" in note for note in discarded.notes)
