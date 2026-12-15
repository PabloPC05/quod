"""Ejecución real de la venta de participaciones no cotizadas por persona física: contado vs aplazado.

Lo que comprueban estas pruebas, y por qué vale:

1. **La cadena se ejecuta y el tramo del IRPF es real.** Con el precio pactado (200.000,00), un
   patrimonio neto prorrateado de 150.000,00 y un coste de 61.000,00, la ganancia es 139.000,00 y la
   cuota del ahorro sale del módulo, no de una fórmula de este repositorio. La cuota marginal se mide
   contra la baseline real sin operación.
2. **El reparto del art. 14.2.d lo publica un *scope*.** Con la opción ejercida,
   `Deferred_price_allocation` entrega la renta de cada ejercicio por **exigibilidad**; el motor no
   prorratea y el `imputed_tax_year` de `TemporalImputation` (el año de la alteración) no se usa como
   cifra del reparto. La suma de los años es la renta total (I1).
3. **Exigible no es caja.** El impago y el anticipo se publican como diferencia con signo y no mueven
   ni un céntimo de la renta; si la caja no consta acreditada, no se publica un cero.
4. **2027 no se calcula con la ley de 2026.** Su cuota sale `unavailable` con `NORMATIVA-2027` y la
   proyección va en un escenario aparte, etiquetado, que no es una liquidación futura válida.
5. **El comprador sociedad no confunde coste del activo con gasto**, y la autocartera nula o
   indeterminada **bloquea la admisibilidad** (no es un hallazgo menor).
6. **Nada se ordena con importes ausentes** y no se emite recomendación ni se declara ante la AEAT.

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


def _with_cash(
    case: vt.TransferCase, collections: tuple[tuple[date, int], ...], *, accredited: bool = True
) -> vt.TransferCase:
    return replace(
        case,
        settlement=replace(
            case.settlement,
            cash_collections=collections,
            cash_calendar_accredited=accredited,
        ),
    )


# --------------------------------------------------------------------------- #
# 1. Contado: cadena completa ejecutada y tramo real
# --------------------------------------------------------------------------- #


def test_contado_runs_the_chain_and_publishes_a_real_savings_tramo(synthetic_case) -> None:
    contado, _ = vt.synthetic_pair()
    result = vt.scenario(contado)
    seller = contado.seller.id

    assert result.regime.applies_spread is False
    assert result.regime.deferral_exceeds_one_year is False
    assert result.amount(seller, 2026, "ganancia_patrimonial") == 139_000 * EUR
    assert result.amount(seller, 2026, "base_ahorro") == 151_000 * EUR
    assert result.amount(seller, 2026, "irpf_estatal") == 16_277_75
    assert result.amount(seller, 2026, "irpf_autonomico") == 16_255_04
    assert result.amount(seller, 2026, "irpf_total") == 32_532_79
    # Baseline real sin la operación: la persona ya tributa por su renta del ahorro.
    assert result.amount(seller, 2026, "irpf_sin_operacion") == 1_322_79
    assert result.amount(seller, 2026, "irpf_marginal_total") == 31_210 * EUR
    assert result.amount(seller, 2026, "neto_operacion") == 200_000 * EUR - 31_210 * EUR


def test_contado_with_unknown_election_is_not_blocked(synthetic_case) -> None:
    """Sin plazo superior al año el art. 14.2.d no aplica: la opción ni se consulta (ADR 060 §3.3)."""
    contado, _ = vt.synthetic_pair()
    assert contado.settlement.deferred_price_election is None
    result = vt.scenario(contado)
    assert result.regime.election is None
    assert result.amount(contado.seller.id, 2026, "ganancia_patrimonial") == 139_000 * EUR
    for row in result.rows:
        assert row.blocked_by != (vt.ALLOCATION_CONTRACT, "ElectionNotAccredited")


def test_every_determined_row_cites_audited_catala_evidence() -> None:
    contado, aplazado = vt.synthetic_pair()
    for case in (contado, aplazado):
        result = vt.scenario(case)
        for row in result.rows:
            # Los hechos del calendario y el neto de caja son hechos declarados y una resta, no
            # salidas de un *scope*; el resto de importes determinados tiene que citar Catala.
            if row.state is states.State.DETERMINED and row.concept not in {
                "precio_exigible",
                "caja_cobrada",
                "caja_pagada",
                "diferencia_exigible_cobrado",
                "neto_operacion",
            }:
                catala = [item for item in row.evidence if item.kind == "catala"]
                assert catala, f"{row.concept} de {row.exercise} sin evidencia de Catala"
                for item in catala:
                    assert item.module and item.scope and item.output and item.backend


# --------------------------------------------------------------------------- #
# 2. Aplazado: reparto por exigibilidad del *scope* y su conservación
# --------------------------------------------------------------------------- #


def test_aplazado_publishes_the_scope_allocation_year_by_year() -> None:
    _, aplazado = vt.synthetic_pair()
    result = vt.scenario(aplazado)
    seller = aplazado.seller.id

    assert result.regime.applies_spread is True
    assert result.amount(seller, 2026, "ganancia_patrimonial") == 69_500 * EUR
    assert result.amount(seller, 2027, "ganancia_patrimonial") == 69_500 * EUR
    # La conservación (I1) se publica como invariante y sale del propio *scope*.
    assert any("14.2.d" in item and "139000.00" in item for item in result.invariants)


def test_aplazado_2026_quota_is_determined_and_2027_is_not_a_liquidation() -> None:
    _, aplazado = vt.synthetic_pair()
    result = vt.scenario(aplazado)
    seller = aplazado.seller.id

    total_2026 = result.amount(seller, 2026, "irpf_total")
    marginal_2026 = result.amount(seller, 2026, "irpf_marginal_total")
    assert total_2026 is not None and marginal_2026 is not None
    assert marginal_2026 == total_2026 - result.amount(seller, 2026, "irpf_sin_operacion")
    # 2027 tiene renta imputada (la publica el *scope*) y ninguna cuota: la ley de 2027 no está fijada.
    assert result.amount(seller, 2027, "ganancia_patrimonial") == 69_500 * EUR
    assert result.row(seller, 2027, "irpf_total") is not None
    assert result.row(seller, 2027, "irpf_total").state is states.State.UNAVAILABLE
    assert "NORMATIVA-2027" in result.row(seller, 2027, "irpf_total").blocked_by


def test_imputed_tax_year_is_the_alteration_year_and_not_the_allocation() -> None:
    _, aplazado = vt.synthetic_pair()
    result = vt.scenario(aplazado)
    assert result.regime.imputed_tax_year == 2026
    # El reparto reparte: 2027 no es cero, y el año de la alteración no se lleva la renta entera.
    assert result.amount(aplazado.seller.id, 2027, "ganancia_patrimonial") == 69_500 * EUR
    assert result.amount(aplazado.seller.id, 2026, "ganancia_patrimonial") != 139_000 * EUR


def test_unknown_election_with_deferral_blocks_both_branches() -> None:
    _, aplazado = vt.synthetic_pair()
    unknown = _election(aplazado, None)
    result = vt.scenario(unknown)
    assert result.regime.applies_spread is None
    for year in (2026, 2027):
        row = result.row(unknown.seller.id, year, "ganancia_patrimonial")
        assert row.state is states.State.UNAVAILABLE
        assert "ElectionNotAccredited" in row.blocked_by
        assert "14.2.1.c" not in row.reason and "art. 14.1.c" not in row.reason


def test_election_declined_imputes_the_whole_gain_in_the_alteration_year() -> None:
    contado, aplazado = vt.synthetic_pair()
    declined = _election(aplazado, False)
    result = vt.scenario(declined)
    seller = declined.seller.id

    assert result.regime.applies_spread is False
    assert result.amount(seller, 2026, "ganancia_patrimonial") == 139_000 * EUR
    assert result.amount(seller, 2027, "ganancia_patrimonial") == 0
    # Con la misma renta imputada al mismo ejercicio, la cuota coincide con la del contado.
    contado_result = vt.scenario(contado)
    assert result.amount(seller, 2026, "irpf_total") == contado_result.amount(
        contado.seller.id, 2026, "irpf_total"
    )


# --------------------------------------------------------------------------- #
# 3. Exigible no es caja
# --------------------------------------------------------------------------- #


def test_underpayment_does_not_move_the_income() -> None:
    _, aplazado = vt.synthetic_pair()
    result = vt.scenario(aplazado)
    seller = aplazado.seller.id

    assert result.amount(seller, 2027, "precio_exigible") == 100_000 * EUR
    assert result.amount(seller, 2027, "caja_cobrada") == 80_000 * EUR
    assert result.amount(seller, 2027, "diferencia_exigible_cobrado") == 20_000 * EUR
    assert result.amount(seller, 2027, "ganancia_patrimonial") == 69_500 * EUR


def test_advance_collection_does_not_bring_the_income_forward() -> None:
    _, aplazado = vt.synthetic_pair()
    advanced = _with_cash(
        aplazado,
        ((date(2026, 6, 30), 100_000 * EUR), (date(2026, 12, 31), 100_000 * EUR)),
    )
    result = vt.scenario(advanced)
    seller = advanced.seller.id

    # La caja entra en 2026 y el vencimiento del segundo plazo sigue en 2027: la renta no se adelanta.
    assert result.amount(seller, 2026, "caja_cobrada") == 200_000 * EUR
    assert result.amount(seller, 2026, "diferencia_exigible_cobrado") == -100_000 * EUR
    assert result.amount(seller, 2026, "ganancia_patrimonial") == 69_500 * EUR
    assert result.amount(seller, 2027, "ganancia_patrimonial") == 69_500 * EUR


def test_cash_not_accredited_is_unavailable_and_never_zero() -> None:
    _, aplazado = vt.synthetic_pair()
    no_cash = _with_cash(aplazado, (), accredited=False)
    result = vt.scenario(no_cash)
    for year in (2026, 2027):
        row = result.row(no_cash.seller.id, year, "caja_cobrada")
        assert row.state is states.State.UNAVAILABLE
        assert row.amount_cents is None
        assert "CAJA-NO-ACREDITADA" in row.blocked_by
        buyer_row = result.row(no_cash.buyer.id, year, "caja_pagada")
        assert buyer_row.state is states.State.UNAVAILABLE
        assert buyer_row.amount_cents is None


def test_cash_does_not_change_any_imputed_amount() -> None:
    _, aplazado = vt.synthetic_pair()
    other = _with_cash(
        aplazado,
        ((date(2026, 6, 30), 10_000 * EUR), (date(2027, 12, 31), 190_000 * EUR)),
    )
    first = vt.scenario(aplazado)
    second = vt.scenario(other)
    for year in (2026, 2027):
        assert first.amount(aplazado.seller.id, year, "ganancia_patrimonial") == second.amount(
            other.seller.id, year, "ganancia_patrimonial"
        )


# --------------------------------------------------------------------------- #
# 4. Fronteras del calendario
# --------------------------------------------------------------------------- #


def test_zero_final_instalment_imputes_zero_and_closes_the_sum() -> None:
    case = vt.synthetic_zero_final_instalment_case()
    result = vt.scenario(case)
    seller = case.seller.id

    assert result.regime.deferral_exceeds_one_year is True
    assert result.amount(seller, 2026, "ganancia_patrimonial") == 139_000 * EUR
    assert result.amount(seller, 2028, "ganancia_patrimonial") == 0
    assert result.amount(seller, 2028, "precio_exigible") == 0
    assert result.amount(seller, 2028, "caja_cobrada") == 0


def test_loss_is_published_with_its_sign() -> None:
    case = vt.synthetic_loss_case()
    result = vt.scenario(case)
    seller = case.seller.id
    gain = result.amount(seller, 2026, "ganancia_patrimonial")
    assert gain is not None and gain < 0
    assert result.row(seller, 2026, "irpf_total").state is states.State.DETERMINED


def test_special_assumptions_are_excluded_with_their_own_state() -> None:
    _, aplazado = vt.synthetic_pair()
    for flag, expected in (
        ("bills_of_exchange_transmitted_before_maturity", "BillsOfExchangeRuleNotModeled"),
        ("consideration_is_life_or_temporary_annuity", "LifeAnnuityConsiderationNotModeled"),
        ("loses_residence_before_full_imputation", "ResidencyChangeNotModeled"),
    ):
        case = replace(aplazado, **{flag: True})
        result = vt.scenario(case)
        for year in (2026, 2027):
            row = result.row(case.seller.id, year, "ganancia_patrimonial")
            assert row.state is states.State.UNAVAILABLE
            assert expected in row.blocked_by


# --------------------------------------------------------------------------- #
# 5. Comprador sociedad: coste del activo, gasto y autocartera
# --------------------------------------------------------------------------- #


def test_company_buyer_separates_cash_from_asset_cost_and_never_calls_it_expense() -> None:
    case = vt.synthetic_third_party_company_case()
    result = vt.scenario(case)
    buyer = case.buyer.id
    assert result.amount(buyer, case.exercise, "caja_salida") == 200_000 * EUR
    for concept in ("coste_fiscal_del_activo", "gasto_deducible_del_precio", "cuota_sociedades"):
        assert result.row(buyer, case.exercise, concept).state is states.State.UNAVAILABLE


def test_issuer_buyer_runs_the_lsc_scope_with_the_declared_facts() -> None:
    case = vt.synthetic_issuer_buyer_case()
    result = vt.scenario(case)
    finding = [item for item in result.findings if item.concept == "autocartera_lsc"][0]
    assert finding.state is states.State.DETERMINED
    assert finding.value == "permitida"
    assert any(item.kind == "catala" for item in finding.evidence)


def test_issuer_buyer_without_facts_blocks_admissibility() -> None:
    case = vt.synthetic_issuer_buyer_case()
    without = replace(case, buyer=replace(case.buyer, own_shares=None))
    with pytest.raises(vt.Inadmissible, match="autocartera|art. 140"):
        vt.scenario(without)


def test_issuer_with_refused_authorisation_is_null_and_not_admitted() -> None:
    case = vt.synthetic_issuer_buyer_case()
    refused = replace(
        case,
        buyer=replace(
            case.buyer,
            own_shares=replace(case.buyer.own_shares, authorised_by_general_meeting=False),
        ),
    )
    with pytest.raises(vt.Inadmissible, match="140.2|nula"):
        vt.scenario(refused)


def test_issuer_with_unknown_legal_form_is_indeterminate_and_not_admitted() -> None:
    case = vt.synthetic_issuer_buyer_case()
    anonymous = replace(case, buyer=replace(case.buyer, legal_form="SA"))
    with pytest.raises(vt.Inadmissible, match="146|indeterminada"):
        vt.scenario(anonymous)


# --------------------------------------------------------------------------- #
# 6. Admisibilidad del calendario
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize(
    "instalments",
    [
        pytest.param((), id="calendario-vacio"),
        pytest.param(((date(2026, 6, 30), 199_999 * EUR),), id="suma-distinta"),
    ],
)
def test_calendar_that_does_not_add_up_is_rejected(instalments) -> None:
    contado, _ = vt.synthetic_pair()
    case = replace(contado, settlement=replace(contado.settlement, instalments=instalments))
    with pytest.raises(vt.Inadmissible):
        vt.scenario(case)


def test_calendar_that_adds_up_is_admitted() -> None:
    contado, _ = vt.synthetic_pair()
    two_plazos = replace(
        contado,
        settlement=replace(
            contado.settlement,
            instalments=((date(2026, 6, 30), 100_000 * EUR), (date(2027, 12, 31), 100_000 * EUR)),
        ),
    )
    assert vt.scenario(two_plazos).regime.deferral_exceeds_one_year is True


def test_negative_instalment_is_rejected() -> None:
    contado, _ = vt.synthetic_pair()
    case = replace(
        contado,
        settlement=replace(contado.settlement, instalments=((date(2026, 6, 30), -200_000 * EUR),)),
    )
    with pytest.raises(vt.Inadmissible, match="negativo"):
        vt.scenario(case)


def test_non_positive_price_is_rejected() -> None:
    contado, _ = vt.synthetic_pair()
    case = replace(
        contado,
        package=replace(contado.package, price_cents=0),
        settlement=replace(contado.settlement, instalments=((date(2026, 6, 30), 0),)),
    )
    with pytest.raises(vt.Inadmissible, match="precio"):
        vt.scenario(case)


def test_due_date_before_delivery_is_rejected() -> None:
    contado, _ = vt.synthetic_pair()
    case = replace(
        contado,
        settlement=replace(contado.settlement, instalments=((date(2026, 1, 1), 200_000 * EUR),)),
    )
    with pytest.raises(vt.Inadmissible, match="anterior a la entrega"):
        vt.scenario(case)


def test_unordered_due_dates_are_rejected() -> None:
    _, aplazado = vt.synthetic_pair()
    case = replace(
        aplazado,
        settlement=replace(
            aplazado.settlement,
            instalments=((date(2027, 12, 31), 100_000 * EUR), (date(2026, 6, 30), 100_000 * EUR)),
        ),
    )
    with pytest.raises(vt.Inadmissible, match="orden"):
        vt.scenario(case)


def test_gift_is_rejected() -> None:
    contado, _ = vt.synthetic_pair()
    with pytest.raises(vt.Inadmissible, match="donación"):
        vt.scenario(replace(contado, gift_declared=True))


def test_work_paid_under_sale_label_is_rejected() -> None:
    contado, _ = vt.synthetic_pair()
    with pytest.raises(vt.Inadmissible, match="trabajo"):
        vt.scenario(replace(contado, paid_work_under_sale_label=True))


def test_unaccredited_buyer_is_rejected() -> None:
    contado, _ = vt.synthetic_pair()
    with pytest.raises(vt.Inadmissible, match="acreditado"):
        vt.scenario(replace(contado, buyer=replace(contado.buyer, accredited=False)))


def test_two_scenarios_that_are_not_the_same_operation_are_rejected() -> None:
    contado, aplazado = vt.synthetic_pair()
    other = replace(aplazado, package=replace(aplazado.package, units=1_000))
    with pytest.raises(vt.Inadmissible, match="misma operación"):
        vt.compare(contado, other)


# --------------------------------------------------------------------------- #
# 7. Comparación, proyección y puertas
# --------------------------------------------------------------------------- #


def test_comparison_separates_comparability_from_liquidity_equivalence() -> None:
    contado, aplazado = vt.synthetic_pair()
    comparison = vt.compare(contado, aplazado)
    assert comparison.comparability.holds is True
    assert comparison.liquidity.state is states.State.UNAVAILABLE
    assert "TIPO-DESCUENTO" in comparison.liquidity.blocked_by


def test_2027_is_projected_with_the_frozen_2026_law_and_labelled() -> None:
    comparison = vt.compare(*vt.synthetic_pair())
    assert len(comparison.projections) == 1
    projection = comparison.projections[0]
    assert projection.is_projection is True
    assert projection.key == f"{vt.PROJECTION_LABEL}-2027"
    assert "no es una liquidación futura válida" in projection.title
    for row in projection.rows:
        assert row.label.startswith("proyección 2027")
    rendered = comparison.render()
    assert "Escenario de proyección (no es una liquidación futura válida)" in rendered


def test_incomplete_results_are_not_ordered_but_published_per_actor_and_year() -> None:
    contado, aplazado = vt.synthetic_pair()
    comparison = vt.compare(contado, aplazado)
    assert comparison.ordering.holds is False
    scenarios = {item.key: item for item in comparison.scenarios}
    assert scenarios["aplazado"].amount(aplazado.seller.id, 2027, "precio_exigible") == 100_000 * EUR
    assert scenarios["contado"].amount(contado.seller.id, 2026, "precio_exigible") == 200_000 * EUR


def test_gates_stay_intact_and_no_recommendation_is_emitted() -> None:
    contado, aplazado = vt.synthetic_pair()
    comparison = vt.compare(contado, aplazado)
    assert comparison.gates == {
        "aeat_gate": "intacta",
        "validado_aeat": False,
        "declara_aeat": False,
        "recommendation": False,
        "coverage_claimed": False,
    }


def test_render_shows_the_year_table_without_ranking() -> None:
    contado, aplazado = vt.synthetic_pair()
    rendered = vt.compare(contado, aplazado).render()
    assert "| escenario | actor | año | concepto | estado | importe | motivo |" in rendered
    assert "## Escenario de proyección (no es una liquidación futura válida)" in rendered
    assert vt.PROJECTION_LABEL in rendered
    assert "mejor" not in rendered.lower() and "peor" not in rendered.lower()


def test_repeatable_serialisation_of_the_comparison() -> None:
    contado, aplazado = vt.synthetic_pair()
    first = vt.compare(contado, aplazado).as_json()
    second = vt.compare(contado, aplazado).as_json()
    assert first == second
    assert first["gates"]["declara_aeat"] is False
    assert first["projections"][0]["is_projection"] is True
    assert "is_projection" in first["scenarios"][0]


def test_social_security_is_not_asserted_absent_when_work_income_exists() -> None:
    contado, _ = vt.synthetic_pair()
    with_work = replace(contado, declares_work_income=True)
    blocked = vt.scenario(with_work).row(with_work.seller.id, with_work.exercise, "cotizaciones_ss")
    assert blocked.state is states.State.UNAVAILABLE
    assert "G-05" in blocked.blocked_by
    without_work = vt.scenario(contado).row(contado.seller.id, contado.exercise, "cotizaciones_ss")
    assert without_work.state is states.State.NOT_APPLICABLE


def test_iva_is_never_published_as_a_zero() -> None:
    contado, _ = vt.synthetic_pair()
    result = vt.scenario(contado)
    row = result.row(contado.seller.id, contado.exercise, "iva")
    assert row.state is states.State.UNAVAILABLE
    assert row.amount_cents is None
    assert "IVA-20.1.18" in row.blocked_by


def test_row_and_finding_contracts_reject_incoherent_states() -> None:
    with pytest.raises(ValueError):
        vt.Row(actor="a", exercise=2026, concept="c", state=states.State.UNAVAILABLE, amount_cents=1)
    with pytest.raises(ValueError):
        vt.Row(actor="a", exercise=2026, concept="c", state=states.State.DETERMINED)
    with pytest.raises(ValueError):
        vt.Finding(actor="a", exercise=2026, concept="c", state=states.State.DETERMINED)
