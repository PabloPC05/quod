"""Presupuesto de supuestos en la ruta vertical: qué supuestos `trusted` tocan cada cifra.

Estas pruebas **no necesitan el backend de Catala**: construyen los términos a mano (como los
produciría la cadena del IRPF) y comprueban las reglas del presupuesto y de su serialización. Las que
usan `report_module.build` valen con o sin backend, porque en ambos casos el informe real tiene
términos sin cifra y no puede estar validado.
"""

from __future__ import annotations

import copy
import dataclasses
import json
import sys
from pathlib import Path

import pytest

import trust_budget as trust
import vertical_report as report_module
import vertical_states as states

SCRIPTS_TESTS = Path(__file__).resolve().parents[2] / "scripts" / "tests"
if str(SCRIPTS_TESTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_TESTS))
import schema_lite  # noqa: E402

pytestmark = pytest.mark.synthetic_non_decisional

SCHEMA = json.loads(
    (Path(__file__).resolve().parents[2] / "engine" / "schema" / "vertical_route_report.schema.json").read_text(
        encoding="utf-8"
    )
)
# Fixtures alineados con el registro real de `tests/golden_aeat/` (engine/aeat_evidence_registry.py):
# un golden oficial solo acredita el módulo que cubre, y los nombres inventados («AEAT Manual Práctico,
# cap. 15») ya no son evidencia. `aeat_minimo_personal_familiar` es un ejemplo oficial y ejecutable
# del Manual que asierta `Minimo_personal.TaxpayerPersonalAllowance`.
MODULE = "src/lirpf/2026/minimo_personal.catala_en.md"
SCOPE = "TaxpayerPersonalAllowance"
OFFICIAL = ("aeat_minimo_personal_familiar",)
ALL_VALIDATED = {MODULE: "validado_aeat"}


def evidence(state="validado_aeat", golden=OFFICIAL, module=MODULE) -> states.Evidence:
    return states.Evidence(
        kind="catala",
        reference="Minimo_personal.TaxpayerPersonalAllowance.taxpayer_personal_allowance",
        module=module,
        scope=SCOPE,
        output="taxpayer_personal_allowance",
        coverage_state=state,
        backend="python",
        golden_cases=golden,
    )


def determined(tax="irpf_estatal", actor="socio_a", exercise=2026, ev=None) -> states.Term:
    return states.Term(
        tax=tax, actor=actor, exercise=exercise, state=states.State.DETERMINED, amount_cents=1_000,
        evidence=(ev or evidence(),),
    )


def unavailable(tax="iva", actor="socio_a", exercise=2026) -> states.Term:
    return states.Term(
        tax=tax, actor=actor, exercise=exercise, state=states.State.UNAVAILABLE, amount_cents=None,
        reason="falta el módulo", blocked_by=("W4-IVA-04",),
    )


def conditional(tax="isd", actor="socio_a", exercise=2026) -> states.Term:
    return states.Term(
        tax=tax, actor=actor, exercise=exercise, state=states.State.CONDITIONAL, amount_cents=500,
        condition="si el contribuyente ejerce la opción del art. 14.2.d", evidence=(evidence(),),
    )


def not_applicable(tax="itpajd", actor="socio_a", exercise=2026) -> states.Term:
    return states.Term(
        tax=tax, actor=actor, exercise=exercise, state=states.State.NOT_APPLICABLE, amount_cents=None,
        reason="sin hecho imponible", evidence=(states.Evidence(kind="hecho", reference="hechos del caso"),),
    )


def budget(*terms, coverage=ALL_VALIDATED):
    return report_module.trust_budget_of(terms, coverage=coverage)


# --------------------------------------------------------------------------- #
# Supuestos por término
# --------------------------------------------------------------------------- #


def test_un_termino_validado_con_contraste_oficial_no_introduce_supuestos():
    b = budget(determined())
    assert b.assumption_count == 0
    assert b.terms_examined == 1
    assert b.fully_validated_aeat is True


@pytest.mark.parametrize("state", ["auditado", "en_curso", "pendiente"])
def test_un_modulo_que_no_esta_validado_bloquea(state):
    b = budget(determined(ev=evidence(state=state)), coverage={MODULE: state})
    (a,) = b.assumptions
    assert a.category is trust.Category.UNVALIDATED_AEAT
    assert a.blocks_validation is True
    assert (a.tax, a.actor, a.exercise, a.module, a.scope) == (
        "irpf_estatal", "socio_a", 2026, MODULE, SCOPE,
    )
    assert state in a.reason and "docs/COVERAGE.md" in a.source
    assert b.fully_validated_aeat is False


def test_la_matriz_real_manda_sobre_lo_que_declara_la_evidencia():
    # La evidencia dice `validado_aeat`; la matriz, `auditado`: manda el estado más débil.
    b = budget(determined(), coverage={MODULE: "auditado"})
    assert b.blocking_count == 1 and b.fully_validated_aeat is False
    # Un módulo que la matriz no declara no está validado.
    assert budget(determined(), coverage={}).blocking_count == 1


def test_la_matriz_real_del_repositorio_no_valida_ningun_modulo():
    """Con `docs/COVERAGE.md` tal como está (ningún `validado_aeat`) la cifra de Catala bloquea."""
    live = trust.load_coverage_states()
    assert live.get(MODULE) != "validado_aeat"
    b = report_module.trust_budget_of((determined(),))  # coverage=None: lee la matriz real
    assert b.fully_validated_aeat is False
    assert [a.category for a in b.assumptions] == [trust.Category.UNVALIDATED_AEAT]


def test_validado_sin_caso_de_contraste_oficial_es_synthetic_golden_only():
    for golden in ((), ("caso synthetic 3",)):
        b = budget(determined(ev=evidence(golden=golden)))
        (a,) = b.assumptions
        assert a.category is trust.Category.SYNTHETIC_GOLDEN_ONLY and a.blocks_validation
        assert b.fully_validated_aeat is False


def test_determinado_sin_evidencia_catala_no_esta_validado():
    term = states.Term(
        tax="iva", actor="socio_a", exercise=2026, state=states.State.DETERMINED, amount_cents=10,
        evidence=(states.Evidence(kind="hecho", reference="factura declarada"),),
    )
    (a,) = budget(term).assumptions
    assert a.category is trust.Category.UNVALIDATED_AEAT
    assert "sin evidencia de un *scope* ejecutado" in a.reason
    assert a.source == "factura declarada"


def test_unavailable_bloquea_con_su_motivo_y_sus_tickets():
    b = budget(determined(), unavailable())
    (a,) = b.assumptions
    assert a.category is trust.Category.OUT_OF_SCOPE and a.blocks_validation
    assert a.reason == "falta el módulo" and a.source == "W4-IVA-04"
    assert b.fully_validated_aeat is False


def test_unavailable_sin_ticket_cita_la_matriz_de_huecos():
    term = states.Term(
        tax="iva", actor="socio_a", exercise=2026, state=states.State.UNAVAILABLE, amount_cents=None, reason="x"
    )
    (a,) = budget(term).assumptions
    assert a.source == "docs/vertical/GAP_MATRIX.md"


def test_conditional_bloquea_y_ademas_arrastra_los_supuestos_de_su_modulo():
    b = budget(conditional(), coverage={MODULE: "auditado"})
    assert {a.category for a in b.assumptions} == {trust.Category.CONDITIONAL_FACT, trust.Category.UNVALIDATED_AEAT}
    assert b.blocking_count == 2
    cond = next(a for a in b.assumptions if a.category is trust.Category.CONDITIONAL_FACT)
    assert cond.reason.startswith("si el contribuyente ejerce")
    # Incluso con el módulo validado, la condición sola bloquea.
    assert budget(conditional()).fully_validated_aeat is False


def test_not_applicable_se_anota_pero_no_bloquea():
    b = budget(determined(), not_applicable())
    (a,) = b.assumptions
    assert a.category is trust.Category.CONDITIONAL_FACT and a.blocks_validation is False
    assert a.reason.startswith("ausencia afirmada por los hechos") and a.source == "hechos del caso"
    assert (b.assumption_count, b.blocking_count) == (1, 0)
    assert b.fully_validated_aeat is True


def test_un_solo_termino_malo_basta_para_negar_la_validacion():
    good = [determined(tax=f"t{i}") for i in range(20)]
    assert budget(*good).fully_validated_aeat is True
    for bad in (unavailable(), conditional(), determined(ev=evidence(state="auditado"))):
        b = budget(*good, bad, coverage={MODULE: "validado_aeat"} if bad.evidence == () else {MODULE: "auditado"})
        assert b.fully_validated_aeat is False, bad


def test_sin_terminos_no_hay_validacion_por_vacuidad():
    assert budget().fully_validated_aeat is False


# --------------------------------------------------------------------------- #
# Informe
# --------------------------------------------------------------------------- #


def with_terms(synthetic_case, terms) -> report_module.Report:
    """Informe real del caso sintético con los términos sustituidos (escenarios y huecos intactos)."""
    return dataclasses.replace(report_module.build(synthetic_case), terms=tuple(terms), flows=(), marginal=())


def test_el_presupuesto_del_informe_se_filtra_por_par(synthetic_case):
    person, company = synthetic_case.person.id, synthetic_case.company.id
    report = with_terms(
        synthetic_case,
        [determined(actor=person), unavailable(actor=person), determined(actor=company, tax="impuesto_sociedades")],
    )
    cov = ALL_VALIDATED
    assert report.trust_budget(coverage=cov).terms_examined == 3
    assert report.trust_budget(actor=person, coverage=cov).blocking_count == 1
    assert report.trust_budget(actor=company, coverage=cov).fully_validated_aeat is True
    assert report.trust_budget(actor=company, exercise=2027, coverage=cov).terms_examined == 0


def test_el_informe_real_nunca_esta_validado(synthetic_case):
    report = report_module.build(synthetic_case)
    b = report.trust_budget()
    assert b.fully_validated_aeat is False
    assert b.blocking_count > 0
    # Cada término no determinado deja su supuesto bloqueante.
    keys = {(a.tax, a.actor, a.exercise) for a in b.blocking()}
    for term in report.terms:
        if term.state in (states.State.UNAVAILABLE, states.State.CONDITIONAL):
            assert (term.tax, term.actor, term.exercise) in keys
    assert report_module.validate(report).ok, report_module.validate(report).errors


def test_el_json_lleva_el_presupuesto_global_y_el_de_cada_par(synthetic_case):
    payload = json.loads(json.dumps(report_module.build(synthetic_case).as_json()))
    assert payload["trust_budget"]["schema"] == "quod.trust_budget/1"
    assert payload["trust_budget"]["fully_validated_aeat"] is False
    assert payload["totals"]
    for total in payload["totals"]:
        pair = total["trust_budget"]
        assert all(a["actor"] == total["actor"] and a["exercise"] == total["exercise"] for a in pair["assumptions"])
        assert pair["blocking_count"] >= len(total["blocking_taxes"]) > 0
    # Los pares reparten el global sin perder ni inventar supuestos.
    assert sum(t["trust_budget"]["assumption_count"] for t in payload["totals"]) == payload["trust_budget"]["assumption_count"]
    assert sum(t["trust_budget"]["terms_examined"] for t in payload["totals"]) == len(payload["terms"])


def test_el_json_valida_contra_el_esquema(synthetic_case):
    payload = json.loads(json.dumps(report_module.build(synthetic_case).as_json()))
    assert schema_lite.validate(payload, SCHEMA) == []
    assert report_module.payload_trust_errors(payload) == []


def test_un_informe_validado_serializa_y_valida_el_esquema(synthetic_case, monkeypatch):
    monkeypatch.setattr(trust, "load_coverage_states", lambda path=None: dict(ALL_VALIDATED))
    person = synthetic_case.person.id
    report = with_terms(synthetic_case, [determined(actor=person), not_applicable(actor=person)])
    payload = json.loads(json.dumps(report.as_json()))
    assert payload["trust_budget"]["fully_validated_aeat"] is True
    assert payload["trust_budget"]["assumption_count"] == 1 and payload["trust_budget"]["blocking_count"] == 0
    assert schema_lite.validate(payload, SCHEMA) == []
    assert report_module.payload_trust_errors(payload) == []


def test_el_esquema_rechaza_validado_con_bloqueantes(synthetic_case):
    payload = json.loads(json.dumps(report_module.build(synthetic_case).as_json()))
    payload["trust_budget"]["fully_validated_aeat"] = True
    assert schema_lite.validate(payload, SCHEMA)
    for total in payload["totals"]:
        total.pop("trust_budget")
    assert schema_lite.validate(payload, SCHEMA)


def test_payload_trust_errors_detecta_un_informe_publicado_que_se_declara_validado(synthetic_case):
    report = report_module.build(synthetic_case)
    payload = json.loads(json.dumps(report.as_json()))
    # 1. Presupuesto incoherente: bloqueantes pero `fully_validated_aeat: true`.
    forged = copy.deepcopy(payload)
    forged["trust_budget"]["fully_validated_aeat"] = True
    assert any("incoherente" in e for e in report_module.payload_trust_errors(forged))
    # 2. Presupuesto vacío y coherente en sí mismo, pero con términos `unavailable` en el informe.
    forged = copy.deepcopy(payload)
    forged["trust_budget"] = trust.TrustBudget((), len(forged["terms"])).as_json()
    errors = report_module.payload_trust_errors(forged)
    assert any("`unavailable`" in e for e in errors), errors
    # 3. Evidencia catala en un módulo que no está validado.
    forged = copy.deepcopy(payload)
    forged["terms"][0]["evidence"] = [evidence(state="auditado").as_json()]
    forged["terms"][0]["state"] = "determined"
    forged["trust_budget"] = trust.TrustBudget((), len(forged["terms"])).as_json()
    assert any("`auditado`" in e for e in report_module.payload_trust_errors(forged))
    # 4. Evidencia catala sin casos de contraste oficiales, o término determinado sin evidencia catala.
    forged = copy.deepcopy(payload)
    forged["terms"] = [determined(ev=evidence(golden=())).as_json()]
    forged["totals"] = []
    forged["trust_budget"] = trust.TrustBudget((), 1).as_json()
    assert any("contraste oficial" in e for e in report_module.payload_trust_errors(forged))
    forged_no_catala = copy.deepcopy(forged)
    forged_no_catala["terms"][0]["evidence"] = [states.Evidence(kind="hecho", reference="declarado").as_json()]
    assert any("sin evidencia `catala`" in e for e in report_module.payload_trust_errors(forged_no_catala))
    # 5. Evidencia declara validado_aeat con golden oficial, pero la matriz real dice auditado.
    forged_live = copy.deepcopy(forged)
    forged_live["terms"] = [determined().as_json()]
    assert report_module.payload_trust_errors(forged_live) == []
    assert any(
        "manda el más débil" in e
        for e in report_module.payload_trust_errors(forged_live, coverage={MODULE: "auditado"})
    )
    # 6. Falta de presupuesto.
    missing = copy.deepcopy(payload)
    del missing["trust_budget"]
    assert any("falta el presupuesto" in e for e in report_module.payload_trust_errors(missing))


def test_validate_rechaza_un_adaptador_que_deja_de_recoger_un_bloqueo(synthetic_case, monkeypatch):
    person = synthetic_case.person.id
    report = with_terms(synthetic_case, [unavailable(actor=person)])
    monkeypatch.setattr(report_module, "term_assumptions", lambda term, coverage=None: [])
    errors = report_module.validate(report).errors
    assert any("el presupuesto de supuestos no lo recoge" in e for e in errors), errors
    assert any("`fully_validated_aeat` verdadero" in e for e in errors), errors


def test_el_presupuesto_se_recalcula_y_no_se_puede_asignar(synthetic_case):
    report = with_terms(synthetic_case, [unavailable(actor=synthetic_case.person.id)])
    assert report.trust_budget(coverage=ALL_VALIDATED).fully_validated_aeat is False
    with pytest.raises(Exception):
        report.trust_budget(coverage=ALL_VALIDATED).fully_validated_aeat = True  # type: ignore[misc]
    # Un término más no puede arrastrar el presupuesto anterior: se deriva de los términos.
    report.terms = report.terms + (determined(actor=synthetic_case.person.id),)
    assert report.trust_budget(coverage=ALL_VALIDATED).terms_examined == 2


def test_salida_determinista(synthetic_case):
    terms = [unavailable(tax=t) for t in ("iva", "isd", "ip_itsgf")] + [conditional(), determined(), not_applicable()]
    a = with_terms(synthetic_case, terms).trust_budget(coverage={MODULE: "auditado"}).dumps()
    b = with_terms(synthetic_case, list(reversed(terms))).trust_budget(coverage={MODULE: "auditado"}).dumps()
    assert a == b


def test_el_resumen_de_la_cli_muestra_el_presupuesto(synthetic_case):
    import vertical_cli

    summary = vertical_cli._summary(report_module.build(synthetic_case))
    assert "Presupuesto de supuestos" in summary
    assert "fully_validated_aeat: false" in summary
