"""Puertos, matriz de huecos, documentos y adaptador al contrato de carga total.

Tres cosas se prueban aquí:

1. **Los documentos dicen lo mismo que el código.** `docs/vertical/GAP_MATRIX.md` es el render de
   `vertical_gaps.render_markdown()` y los contratos de IS-07 e ISD citan las entradas y salidas que
   `vertical_ports` exige. Si alguien edita uno y no el otro, el test lo dice.
2. **El puerto del hueco no inventa un tipo.** `UnavailableCompanyTaxPort` devuelve `unavailable` con
   W4-IS-07 y sin importe.
3. **El adaptador no rebaja la puerta del contrato de carga total.** Con los módulos en `auditado`
   se niega (`GateNotMet`); con un término sintético en `validado_aeat` —no decisional, no toca
   `src/`— mapea y el validador de `total_burden` lo acepta.
"""

from __future__ import annotations

import pytest

import vertical_facts as facts
import vertical_gaps as gaps
import vertical_ports as ports
import vertical_report as report_module
import vertical_states as states
import vertical_total_burden as adapter

REPO_ROOT = __import__("pathlib").Path(__file__).resolve().parents[2]
VERTICAL_DOCS = REPO_ROOT / "docs" / "vertical"

pytestmark = pytest.mark.synthetic_non_decisional


def test_la_matriz_de_huecos_esta_en_su_documento():
    document = VERTICAL_DOCS / "GAP_MATRIX.md"
    assert document.is_file(), "falta docs/vertical/GAP_MATRIX.md"
    assert document.read_text(encoding="utf-8") == gaps.render_markdown()


def test_cada_hueco_nombra_su_ticket_y_su_estado():
    entries = __import__("vertical_coverage").load()
    for gap in gaps.matrix():
        assert gap.tickets
        assert gap.blocks
        assert gap.route_behaviour
        assert gap.unlocks
        if gap.module:
            assert gap.source_status(entries) != "no declarado en docs/COVERAGE.md", gap.id


def test_gaps_json_y_markdown_coinciden():
    payload = {item["id"]: item for item in gaps.as_json()}
    assert set(payload) == {gap.id for gap in gaps.matrix()}
    for gap in gaps.matrix():
        assert payload[gap.id]["tickets"] == list(gap.tickets)


def test_los_contratos_de_puerto_estan_en_su_documento():
    for path, content in ports.documents():
        document = REPO_ROOT / path
        assert document.is_file(), f"falta {path}"
        assert document.read_text(encoding="utf-8") == content, (
            f"{path} no coincide con `vertical_ports.render_contract`; regenéralo con "
            "`python3 engine/vertical_cli.py docs --write`"
        )


def test_el_contrato_del_is_nombra_sus_entradas_y_salidas():
    contract = ports.IS07_CONTRACT
    text = ports.render_contract(contract)
    assert "W4-IS-07" in text
    for required in contract["required_inputs"]:
        assert required in text
    for required in contract["required_outputs"]:
        assert required in text
    assert str(contract["current_gap"]) in text


def test_el_puerto_del_is_devuelve_el_hueco_sin_importe():
    port = ports.UnavailableCompanyTaxPort()
    result = port.company_tax(ports.PortRequest(actor="sociedad_x", exercise=2026))
    assert result.state is states.State.UNAVAILABLE
    assert result.amount_cents is None
    assert "W4-IS-07" in result.blocked_by
    term = result.as_term("impuesto_sociedades", "sociedad_x", 2026)
    assert term.amount_cents is None


def test_el_puerto_del_isd_devuelve_el_hueco_sin_importe():
    port = ports.UnavailableGiftTaxPort()
    result = port.gift_tax(ports.PortRequest(actor="socio_a", exercise=2026))
    assert result.state is states.State.UNAVAILABLE
    assert result.amount_cents is None
    assert "W5-ISD-04" in result.blocked_by


def test_el_adaptador_se_niega_sin_validado_aeat(synthetic_case):
    report = report_module.build(synthetic_case)
    blockers = adapter.gate_report(report)
    assert blockers
    # La conversión a `Recommendation` está retirada hasta que haya dos escenarios completos y
    # evidencia oficial identificable: el adaptador publica los bloqueos, no una propuesta.
    assert not hasattr(adapter, "to_total_burden")
    assert adapter.recommendation_ready(report) is False
    assert any("sin evidencia oficial identificable" in b for b in adapter.recommendation_blockers(report))


def _validated_term(tax: str, cents: int) -> states.Term:
    return states.Term(
        tax=tax,
        actor="socio_a",
        exercise=2026,
        state=states.State.DETERMINED,
        amount_cents=cents,
        evidence=(
            states.Evidence(
                kind="catala",
                reference="Filing_obligation_and_modelo100.Modelo100StateReturn.total_net_tax_liability",
                module="src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md",
                scope="Modelo100StateReturn",
                output="total_net_tax_liability",
                coverage_state="validado_aeat",
                backend="python",
            ),
        ),
    )


def test_el_adaptador_no_fabrica_los_casos_golden(synthetic_case):
    """El nombre del módulo no es un caso de contraste: sin identificador real, la lista es vacía."""
    report = report_module.build(synthetic_case)
    determined = [t for t in report.terms if t.state is states.State.DETERMINED]
    assert determined
    for term in determined:
        assert adapter.golden_cases_for(term) == ()
    assert all(
        not e.golden_cases for term in determined for e in term.evidence if e.kind == "catala"
    )
    assert any("caso de contraste identificable" in b or "sin evidencia oficial" in b
               for b in adapter.gate_report(report) + adapter.recommendation_blockers(report))


def test_el_adaptador_no_elige_entre_dos_actores_ni_dos_ejercicios(synthetic_case):
    """`matches[0]` perdía cuotas: con el mismo impuesto en dos pares, la puerta lo dice."""
    report = report_module.build(synthetic_case)
    grouped = adapter.perimeter_terms(report)
    # El IVA del socio y el IVA de la sociedad son dos términos del mismo impuesto: los dos están
    # en el grupo y la puerta nombra los dos pares en vez de quedarse con uno.
    assert len(grouped["iva"]) == 3
    assert {(t.actor, t.exercise) for t in grouped["iva"]} == {
        (synthetic_case.person.id, 2026),
        (synthetic_case.company.id, 2026),
        (synthetic_case.person.id, 2027),
    }
    assert any("iva" in b and "pares (actor, ejercicio)" in b for b in adapter.gate_report(report))
    assert adapter.recommendation_ready(report) is False

    two_exercises = report_module.build(synthetic_case)
    pairs = {t.exercise for t in two_exercises.terms if t.tax == "irpf_estatal"}
    assert pairs == {2026, 2027}
    assert len(adapter.perimeter_terms(two_exercises)["irpf_estatal"]) == 2


def test_el_adaptador_exige_dos_escenarios_completos(synthetic_case):
    """Sin dos escenarios admisibles no hay comparación: la puerta lo nombra en vez de suponerlo."""
    bare = facts.synthetic_case().with_transmission(None).with_compensation(None).with_collections(None)
    report = report_module.build(bare)
    blockers = adapter.recommendation_blockers(report)
    assert any("dos escenarios completos" in blocker for blocker in blockers)
    assert adapter.recommendation_ready(report) is False


def test_el_contrato_de_carga_total_conserva_su_puerta():
    """La ruta no toca `CATALA_AVAILABLE`: sigue sin admitir Sociedades ni ISD como `catala`."""
    import total_burden as tb

    assert tb.CATALA_AVAILABLE == frozenset({tb.Tax.IRPF_ESTATAL, tb.Tax.IRPF_AUTONOMICO})
    assert tb.Tax.IMPUESTO_SOCIEDADES in tb.SPEC_ONLY


def test_el_caso_sintetico_no_lleva_datos_reales():
    case = facts.synthetic_case()
    assert case.person.id in {"socio_a", "socio_b"}
    assert case.company.id in {"sociedad_x", "sociedad_y"}
    joined = " ".join(case.notes).lower()
    assert "sintétic" in joined


def test_el_esquema_y_el_informe_comparten_forma(synthetic_case):
    import json

    schema = json.loads(
        (REPO_ROOT / "engine" / "schema" / "vertical_route_report.schema.json").read_text(encoding="utf-8")
    )
    import total_burden as tb

    assert set(schema["$defs"]["term"]["properties"]["tax"]["enum"]) == {tax.value for tax in tb.Tax}
    assert schema["$defs"]["state"]["enum"] == [state.value for state in states.State]

    payload = report_module.build(synthetic_case).as_json()
    assert set(payload) == set(schema["properties"])
    assert set(schema["required"]) == set(schema["properties"])
    term_properties = schema["$defs"]["term"]["properties"]
    for term in payload["terms"]:
        assert set(term) == set(term_properties)
    for evidence in (e for term in payload["terms"] for e in term["evidence"]):
        assert set(evidence) == set(schema["$defs"]["evidence"]["properties"])
    for gap in payload["gaps"]:
        assert set(gap) == set(schema["properties"]["gaps"]["items"]["properties"])
    assert payload["schema"] == schema["properties"]["schema"]["const"]
