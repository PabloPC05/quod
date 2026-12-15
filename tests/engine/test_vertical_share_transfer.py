"""Ejecución real de la venta de participaciones no cotizadas por persona física: contado vs aplazado.

Lo que comprueban estas pruebas, y por qué vale:

1. **La cadena se ejecuta y el tramo del IRPF es real.** Con el precio pactado (200.000,00), un
   patrimonio neto prorrateado de 150.000,00 y un coste de 61.000,00, la ganancia es 139.000,00 y la
   cuota del ahorro sale del módulo (32.532,79 = 16.277,75 + 16.255,04), no de una fórmula de este
   repositorio. La cuota marginal se mide contra la baseline real sin operación (1.322,79).
2. **El art. 14.2.d) no se rellena a mano.** Con la opción ejercida, `TemporalImputation` publica la
   condición y el año de la alteración pero no el importe de cada período: la ganancia de 2026 y la
   de 2027 salen `unavailable` con el contrato que falta, y en ningún sitio aparece un prorrateo.
   El `imputed_tax_year` (2026) **no** se usa como cifra del reparto.
3. **2027 no se calcula con la ley de 2026.** Las filas de un ejercicio no modelado se bloquean con
   su motivo; no se etiquetan como proyección certificada.
4. **El comprador sociedad no confunde coste del activo con gasto.** Se publica la caja (hecho) y se
   bloquean coste fiscal, gasto y cuota del IS; la autocartera solo se decide con los hechos del
   art. 140 LSC y, si no constan, no se presume viable.
5. **Nada se ordena con importes ausentes** y no se emite recomendación ni se declara ante la AEAT.

Los perfiles son sintéticos y **no decisionales**: no cierran cobertura ni acreditan exactitud fiscal.
"""

from __future__ import annotations

from dataclasses import replace
from datetime import date

import pytest

import vertical_share_transfer as vt
import vertical_states as states
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional, requires_backend]

EUR = 100


def _election(case: vt.TransferCase, value: bool | None) -> vt.TransferCase:
    return replace(case, settlement=replace(case.settlement, deferred_price_election=value))


# --------------------------------------------------------------------------- #
# 1. Contado: cadena completa ejecutada y tramo real
# --------------------------------------------------------------------------- #


def test_contado_runs_the_chain_and_publishes_a_real_savings_tramo(synthetic_case) -> None:
    contado, _ = vt.synthetic_pair()
    result = vt.scenario(contado)
    seller = contado.seller.id

    assert result.regime.applies_spread is False
    assert result.amount(seller, 2026, "ganancia_patrimonial") == 139_000 * EUR
    assert result.amount(seller, 2026, "base_ahorro") == 151_000 * EUR
    assert result.amount(seller, 2026, "irpf_estatal") == 16_277_75
    assert result.amount(seller, 2026, "irpf_autonomico") == 16_255_04
    assert result.amount(seller, 2026, "irpf_total") == 32_532_79
    # Baseline real sin la operación: la persona ya tributa por su renta del ahorro.
    assert result.amount(seller, 2026, "irpf_sin_operacion") == 1_322_79
    assert result.amount(seller, 2026, "irpf_marginal_total") == 31_210 * EUR
    # Estatal y autonómico marginales coinciden con la diferencia de cuotas de cada cadena.
    assert result.amount(seller, 2026, "irpf_marginal_estatal") == 1_560_500
    assert result.amount(seller, 2026, "irpf_marginal_autonomico") == 1_560_500
    # Calendario separado del coste fiscal y del neto.
    assert result.amount(seller, 2026, "precio_cobrado") == 200_000 * EUR
    assert result.amount(seller, 2026, "neto_operacion") == 168_790 * EUR


def test_every_determined_row_cites_audited_catala_evidence() -> None:
    contado, _ = vt.synthetic_pair()
    result = vt.scenario(contado)
    catala_rows = [
        row
        for row in result.rows
        if row.concept in {"ganancia_patrimonial", "irpf_estatal", "irpf_autonomico", "irpf_total"}
    ]
    assert catala_rows
    for row in catala_rows:
        assert row.state is states.State.DETERMINED
        kinds = {item.kind for item in row.evidence}
        assert "catala" in kinds, row.concept
        for item in row.evidence:
            if item.kind != "catala":
                continue
            assert item.module.endswith(".catala_en.md")
            assert item.coverage_state == "auditado"
            assert len(item.module_sha256) == 64
            assert item.backend == "python"
        assert "validado_aeat" not in {item.coverage_state for item in row.evidence}


# --------------------------------------------------------------------------- #
# 2. Aplazado con la opción del art. 14.2.d: no se fabrica la cifra de cada año
# --------------------------------------------------------------------------- #


def test_aplazado_with_election_blocks_every_year_and_fabricates_nothing() -> None:
    _, aplazado = vt.synthetic_pair()
    result = vt.scenario(aplazado)
    seller = aplazado.seller.id

    assert result.regime.deferral_exceeds_one_year is True
    assert result.regime.election is True
    assert result.regime.applies_spread is True

    for year in (2026, 2027):
        gain = result.row(seller, year, "ganancia_patrimonial")
        assert gain is not None and gain.state is states.State.UNAVAILABLE
        assert gain.amount_cents is None
        assert "14.2.d" in gain.reason
        assert vt.ALLOCATION_CONTRACT in gain.blocked_by
        # El hueco que ya declara `engine/vertical_gaps.py`, no uno inventado aquí.
        assert vt.ALLOCATION_GAP == "G-04"
        assert vt.ALLOCATION_GAP in gain.blocked_by

    # Ni la mitad de la ganancia ni ningún prorrateo se publica como importe en ningún año.
    amounts = {row.amount_cents for row in result.rows if row.amount_cents is not None}
    assert 6_950 * EUR not in amounts
    for row in result.rows:
        if row.concept in {"ganancia_patrimonial", "irpf_total", "neto_operacion"}:
            assert row.state is states.State.UNAVAILABLE


def test_imputed_tax_year_is_the_alteration_year_and_not_the_allocation() -> None:
    """La trampa: el *scope* devuelve 2026, pero con reparto esa cifra no es la de 2026."""
    _, aplazado = vt.synthetic_pair()
    result = vt.scenario(aplazado)
    assert result.regime.imputed_tax_year == 2026
    assert result.regime.applies_spread is True
    row = result.row(aplazado.seller.id, 2026, "ganancia_patrimonial")
    assert row is not None and row.state is states.State.UNAVAILABLE
    assert any("no es el reparto" in note for note in result.notes)


def test_aplazado_of_2027_also_blocks_the_unmodelled_normative() -> None:
    _, aplazado = vt.synthetic_pair()
    row = vt.scenario(aplazado).row(aplazado.seller.id, 2027, "irpf_total")
    assert row is not None and row.state is states.State.UNAVAILABLE
    assert "NORMATIVA-2027" in row.blocked_by
    assert "2027" in row.reason


def test_unknown_election_blocks_both_branches() -> None:
    _, aplazado = vt.synthetic_pair()
    result = vt.scenario(_election(aplazado, None))
    assert result.regime.applies_spread is None
    row = result.row(aplazado.seller.id, 2026, "ganancia_patrimonial")
    assert row is not None and row.state is states.State.UNAVAILABLE
    assert "no consta" in row.reason


def test_election_declined_imputes_the_whole_gain_in_the_alteration_year() -> None:
    contado, aplazado = vt.synthetic_pair()
    declined = _election(aplazado, False)
    result = vt.scenario(declined)
    seller = declined.seller.id

    assert result.regime.applies_spread is False
    assert result.amount(seller, 2026, "ganancia_patrimonial") == 139_000 * EUR
    assert result.amount(seller, 2026, "irpf_total") == vt.scenario(contado).amount(
        contado.seller.id, 2026, "irpf_total"
    )
    # 2027 recoge cobros, no renta nueva, y su cuota sigue sin calcularse.
    assert result.amount(seller, 2027, "precio_cobrado") == 100_000 * EUR
    later = result.row(seller, 2027, "irpf_total")
    assert later is not None and later.state is states.State.UNAVAILABLE
    assert "NORMATIVA-2027" in later.blocked_by


# --------------------------------------------------------------------------- #
# 3. Años no modelados
# --------------------------------------------------------------------------- #


def test_a_transmission_in_2027_is_never_valued_with_the_2026_law() -> None:
    contado, _ = vt.synthetic_pair()
    shifted = replace(
        contado,
        exercise=2027,
        accrual_date=date(2027, 12, 31),
        package=replace(contado.package, transmission_date=date(2027, 6, 30)),
        settlement=replace(
            contado.settlement,
            delivery_date=date(2027, 6, 30),
            instalments=((date(2027, 6, 30), 200_000 * EUR),),
        ),
    )
    result = vt.scenario(shifted)
    seller = shifted.seller.id
    for concept in ("ganancia_patrimonial", "irpf_estatal", "irpf_autonomico", "irpf_total"):
        row = result.row(seller, 2027, concept)
        assert row is not None and row.state is states.State.UNAVAILABLE
        assert row.amount_cents is None
        assert "NORMATIVA-2027" in row.blocked_by
        assert "2026" in row.reason
    # Los hechos (cobro, acreditación) sí se publican: son datos, no normativa.
    assert result.amount(seller, 2027, "precio_cobrado") == 200_000 * EUR


# --------------------------------------------------------------------------- #
# 4. Comprador sociedad: coste del activo frente a gasto deducible
# --------------------------------------------------------------------------- #


def test_company_buyer_separates_cash_from_asset_cost_and_never_calls_it_expense() -> None:
    case = vt.synthetic_third_party_company_case()
    result = vt.scenario(case)
    buyer = case.buyer.id

    assert result.amount(buyer, 2026, "precio_pagado") == 200_000 * EUR
    assert result.amount(buyer, 2026, "caja_salida") == 200_000 * EUR

    cost = result.row(buyer, 2026, "coste_fiscal_del_activo")
    assert cost is not None and cost.state is states.State.UNAVAILABLE
    assert "G-01" in cost.blocked_by

    expense = result.row(buyer, 2026, "gasto_deducible_del_precio")
    assert expense is not None and expense.state is states.State.UNAVAILABLE
    assert "no" in expense.reason and "gasto" in expense.reason

    quota = result.row(buyer, 2026, "cuota_sociedades")
    assert quota is not None and quota.state is states.State.UNAVAILABLE

    autocartera = {item.concept: item for item in result.findings}["autocartera_lsc"]
    assert autocartera.state is states.State.NOT_APPLICABLE


def test_issuer_buyer_runs_the_lsc_scope_with_the_declared_facts() -> None:
    case = vt.synthetic_issuer_buyer_case()
    result = vt.scenario(case)
    autocartera = {item.concept: item for item in result.findings}["autocartera_lsc"]

    assert autocartera.state is states.State.DETERMINED
    assert autocartera.value == "permitida"
    kinds = {item.kind for item in autocartera.evidence}
    assert "catala" in kinds
    evidence = next(item for item in autocartera.evidence if item.kind == "catala")
    assert evidence.scope == "LscLimitedLiabilityOwnSharesAcquisition"
    assert evidence.coverage_state == "auditado"


def test_issuer_buyer_without_facts_does_not_assume_viability() -> None:
    case = vt.synthetic_issuer_buyer_case()
    blind = replace(case, buyer=replace(case.buyer, own_shares=None))
    result = vt.scenario(blind)
    autocartera = {item.concept: item for item in result.findings}["autocartera_lsc"]
    assert autocartera.state is states.State.UNAVAILABLE
    assert "no se asume" in autocartera.reason


def test_issuer_with_refused_authorisation_is_null_not_viable() -> None:
    case = vt.synthetic_issuer_buyer_case()
    refused = replace(
        case,
        buyer=replace(
            case.buyer,
            own_shares=replace(case.buyer.own_shares, authorised_by_general_meeting=False),
        ),
    )
    result = vt.scenario(refused)
    autocartera = {item.concept: item for item in result.findings}["autocartera_lsc"]
    assert autocartera.value is not None and "nula" in autocartera.value


# --------------------------------------------------------------------------- #
# 5. Comparación: comparabilidad, liquidez y orden
# --------------------------------------------------------------------------- #


def test_comparison_separates_comparability_from_liquidity_equivalence() -> None:
    contado, aplazado = vt.synthetic_pair()
    comparison = vt.compare(contado, aplazado)

    assert comparison.comparability.holds is True
    assert comparison.nominal.amount_cents == 20_000 * EUR
    assert comparison.nominal.amount_cents != contado.package.price_cents
    assert comparison.liquidity.state is states.State.UNAVAILABLE
    assert comparison.liquidity.amount_cents is None
    assert "TIPO-DESCUENTO" in comparison.liquidity.blocked_by


def test_incomplete_results_are_not_ordered_but_are_published_per_actor_and_year() -> None:
    contado, aplazado = vt.synthetic_pair()
    comparison = vt.compare(contado, aplazado)

    assert comparison.ordering.holds is False
    assert "no se ordena" in comparison.ordering.reason
    # Los importes ejecutados del contado siguen publicados, año y actor incluidos.
    assert comparison.scenario("contado").amount(contado.seller.id, 2026, "irpf_total") == 32_532_79
    assert comparison.scenario("contado").amount(contado.buyer.id, 2026, "precio_pagado") == 200_000 * EUR
    assert comparison.scenario("aplazado").amount(aplazado.seller.id, 2027, "precio_cobrado") == 100_000 * EUR
    # El escenario aplazado no está completo y así se publica.
    assert comparison.scenario("contado").complete is False  # el IVA y la SS no son cuota
    assert comparison.scenario("aplazado").absent


def test_gates_stay_intact_and_no_recommendation_is_emitted() -> None:
    comparison = vt.compare(*vt.synthetic_pair())
    gates = comparison.gates
    assert gates["aeat_gate"] == "intacta"
    assert gates["validado_aeat"] is False
    assert gates["declara_aeat"] is False
    assert gates["recommendation"] is False
    assert gates["coverage_claimed"] is False
    assert any("no es asesoramiento" in note for note in comparison.notes)
    assert any("no se declara ante la AEAT" in note for note in comparison.notes)


def test_render_shows_the_year_table_without_ranking() -> None:
    comparison = vt.compare(*vt.synthetic_pair())
    text = comparison.render()
    assert "| aplazado |" in text and "| contado |" in text
    assert "2027" in text
    assert "Ordenable: False" in text
    assert "Valor nominal" in text


# --------------------------------------------------------------------------- #
# 6. Admisibilidad: sin donación ni remuneración simuladas
# --------------------------------------------------------------------------- #


def test_gift_is_rejected() -> None:
    contado, _ = vt.synthetic_pair()
    with pytest.raises(vt.Inadmissible):
        vt.scenario(replace(contado, gift_declared=True))


def test_work_paid_under_sale_label_is_rejected() -> None:
    contado, _ = vt.synthetic_pair()
    with pytest.raises(vt.Inadmissible):
        vt.scenario(replace(contado, paid_work_under_sale_label=True))


def test_unaccredited_buyer_is_rejected() -> None:
    contado, _ = vt.synthetic_pair()
    with pytest.raises(vt.Inadmissible):
        vt.scenario(replace(contado, buyer=replace(contado.buyer, accredited=False)))


def test_two_scenarios_that_are_not_the_same_operation_are_rejected() -> None:
    contado, aplazado = vt.synthetic_pair()
    other = replace(aplazado, package=replace(aplazado.package, price_cents=210_000 * EUR))
    with pytest.raises(vt.Inadmissible) as error:
        vt.compare(contado, other)
    assert "misma operación" in str(error.value)


def test_calendar_that_does_not_add_up_to_the_price_is_rejected() -> None:
    contado, _ = vt.synthetic_pair()
    broken = replace(
        contado,
        settlement=replace(contado.settlement, instalments=((date(2026, 6, 30), 199_000 * EUR),)),
    )
    with pytest.raises(vt.Inadmissible):
        vt.scenario(broken)


# --------------------------------------------------------------------------- #
# 7. Perímetro: no se afirma la ausencia de cotización si hay trabajo
# --------------------------------------------------------------------------- #


def test_social_security_is_not_asserted_absent_when_work_income_exists() -> None:
    contado, _ = vt.synthetic_pair()
    with_work = vt.scenario(replace(contado, declares_work_income=True))
    row = with_work.row(contado.seller.id, 2026, "cotizaciones_ss")
    assert row is not None and row.state is states.State.UNAVAILABLE
    assert row.amount_cents is None

    without_work = vt.scenario(contado)
    plain = without_work.row(contado.seller.id, 2026, "cotizaciones_ss")
    assert plain is not None and plain.state is states.State.NOT_APPLICABLE


def test_iva_is_never_published_as_a_zero() -> None:
    contado, _ = vt.synthetic_pair()
    row = vt.scenario(contado).row(contado.seller.id, 2026, "iva")
    assert row is not None and row.state is states.State.UNAVAILABLE
    assert row.amount_cents is None
    assert "IVA-20.1.18" in row.blocked_by


# --------------------------------------------------------------------------- #
# 8. Invariantes del cableado y contrato de los estados
# --------------------------------------------------------------------------- #


def test_comparison_keeps_the_same_price_and_the_same_quota_when_the_gain_matches() -> None:
    contado, aplazado = vt.synthetic_pair()
    comparison = vt.compare(contado, _election(aplazado, False))
    assert "mismo precio total en los dos calendarios" in comparison.invariants
    assert any("art. 14.1.c" in item for item in comparison.invariants)


def test_repeatable_serialisation_of_the_comparison() -> None:
    comparison = vt.compare(*vt.synthetic_pair())
    payload = comparison.as_json()
    assert payload["gates"]["recommendation"] is False
    assert payload["ordering"]["holds"] is False
    assert payload["nominal_value"]["amount_cents"] == 20_000 * EUR
    assert payload["modelled_exercises"] == [2026]
    for scenario_payload in payload["scenarios"]:
        assert scenario_payload["imputation_regime"]["evidence"]
        for row in scenario_payload["rows"]:
            if row["state"] == "unavailable":
                assert row["amount_cents"] is None
                assert row["reason"]


def test_row_and_finding_contracts_reject_incoherent_states() -> None:
    with pytest.raises(ValueError):
        vt.Row(actor="a", exercise=2026, concept="x", state=states.State.DETERMINED)
    with pytest.raises(ValueError):
        vt.Row(
            actor="a",
            exercise=2026,
            concept="x",
            state=states.State.UNAVAILABLE,
            amount_cents=100,
            reason="r",
        )
    with pytest.raises(ValueError):
        vt.Row(actor="a", exercise=2026, concept="x", state=states.State.UNAVAILABLE)
    with pytest.raises(ValueError):
        vt.Finding(actor="a", exercise=2026, concept="x", state=states.State.DETERMINED)
