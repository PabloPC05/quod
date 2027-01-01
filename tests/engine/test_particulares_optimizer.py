"""Optimización de particulares con la ruta vertical Catala y el verificador de certificados."""

from __future__ import annotations

from dataclasses import replace

import pytest
from datetime import date

import particulares_optimizer as po
import solver
import total_burden as tb
import vertical_facts
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional, requires_backend]


def eligible_case(residence: str = "GA"):
    base = vertical_facts.synthetic_case()
    return replace(
        base,
        person=replace(base.person, residence=residence),
        transitional_home_eligible=True,
        transitional_deduction_practiced_before_2013=True,
        primary_residence_transitional_amount_cents=0,
        primary_residence_transitional_rate="0.15",
        # ADR 085: datos de la comprobación patrimonial del art. 70.1 (redacción
        # 31-12-2012) con valores que no limitan: aumento de 1 M€, muy por encima
        # de cualquier base que la palanca hipotecaria pueda generar en el caso.
        primary_residence_transitional_patrimony_start_cents=0,
        primary_residence_transitional_patrimony_end_cents=100_000_000,
        primary_residence_transitional_interest_and_financing_expenses_cents=0,
    )


@pytest.mark.parametrize("residence", ("GA", "MD"))
def test_evaluador_catala_python_y_c_tiene_paridad_exacta(residence):
    case = eligible_case(residence)
    python_eval = po.make_irpf_lever_evaluator(case, backend="python")
    c_eval = po.make_irpf_lever_evaluator(case, backend="c")
    assignment = {"pension_plan_contribution": 73_219, "pre2013_mortgage_amortization": 41_137}
    assert python_eval(assignment) == c_eval(assignment)
    assert set(c_eval(assignment)) == {tb.Tax.IRPF_ESTATAL, tb.Tax.IRPF_AUTONOMICO}


def test_solver_recomienda_aportacion_a_pensiones_y_certifica_caja_en_c():
    result = po.optimize_particular(eligible_case("GA"), liquidity_cents=150_000,
                                    enabled_levers=("pension_plan_contribution",), backend="c")
    assert isinstance(result.outcome, solver.VerifiedRecommendation), getattr(result.outcome, "messages", None)
    assert result.outcome.verification.ok
    assert result.outcome.saving_cents > 0
    assert result.cash_cost_cents <= 150_000
    assert result.active_levers[0]["name"] == "pension_plan_contribution"


def test_hipoteca_transitoria_reduce_cuota_en_madrid_con_python():
    case = eligible_case("MD")
    result = po.optimize_particular(case, liquidity_cents=90_400,
                                    enabled_levers=("pre2013_mortgage_amortization",), backend="python")
    assert isinstance(result.outcome, solver.VerifiedRecommendation), getattr(result.outcome, "messages", None)
    assert result.outcome.saving_cents > 0
    assert result.outcome.verification.ok
    assert "DT 18.ª" in result.legal_citations[0]


def test_combinacion_respeta_liquidez_y_verifica_cada_cuota_al_centimo():
    result = po.optimize_particular(
        eligible_case("GA"), liquidity_cents=150_000,
        enabled_levers=("pension_plan_contribution", "pre2013_mortgage_amortization"), backend="c",
    )
    assert isinstance(result.outcome, solver.VerifiedRecommendation), getattr(result.outcome, "messages", None)
    recommendation = result.outcome
    assert recommendation.cash_cost_cents <= recommendation.available_liquidity_cents
    assert recommendation.verification.ok
    assert recommendation.verification.verified is not None
    assert recommendation.verification.verified.baseline_total_cents == sum(result.baseline_by_tax_cents.values())
    assert recommendation.verification.verified.candidate_total_cents == sum(result.optimum_by_tax_cents.values())
    assert recommendation.saving_cents == result.saving_cents


def test_produccion_bloquea_hasta_validacion_aeat_de_la_matriz():
    result = po.optimize_particular(eligible_case("GA"), liquidity_cents=150_000,
                                    enabled_levers=("pension_plan_contribution",), production=True)
    assert isinstance(result.outcome, solver.NoRecommendation)
    assert solver.SIMULATION_INCOMPLETE in result.outcome.codes
    assert result.baseline_by_tax_cents is None
    assert result.optimum_by_tax_cents is None


def test_default_no_ofrece_hipoteca_sin_hechos_transitorios():
    result = po.optimize_particular(vertical_facts.synthetic_case(), liquidity_cents=50_000, backend="python")
    assert isinstance(result.outcome, solver.VerifiedRecommendation), getattr(result.outcome, "messages", None)
    assert {action["name"] for action in result.active_levers} <= {"pension_plan_contribution"}


def test_palancas_sin_hechos_en_case_fallan_cerradamente():
    with pytest.raises(po.MissingLeverFacts, match="spouse_case"):
        po.optimize_particular(eligible_case(), liquidity_cents=100_000, enabled_levers=("joint_filing",))


def test_evaluador_no_inventa_elegibilidad_transitoria():
    case = replace(eligible_case(), transitional_home_eligible=False)
    evaluator = po.make_irpf_lever_evaluator(case, backend="python")
    with pytest.raises(po.MissingLeverFacts, match="no acredita vivienda habitual"):
        evaluator({"pre2013_mortgage_amortization": 1})


def _lever_facts_case(residence="GA"):
    case = eligible_case(residence)
    return replace(
        case,
        flexible_health_insured_persons=1,
        flexible_health_insurance_paid_cents=50_000,
        flexible_transport_paid_cents=30_000,
        reinvestment=vertical_facts.ReinvestmentFacts(
            transmission_value_cents=2_000_000, capital_gain_cents=100_000,
            reinvested_amount_cents=10_000, new_home_is_primary_residence=True,
            reinvestment_within_two_years=True,
        ),
        loss_compensation_loss=vertical_facts.LossHarvestingFacts(-20_000, date(2026, 5, 1)),
        loss_harvesting=vertical_facts.LossHarvestingFacts(-50_000, date(2026, 6, 1)),
    )


@pytest.mark.parametrize("backend", ("python", "c"))
def test_palancas_especiales_con_hechos_catala_real_aceptan_asignaciones(backend):
    case = _lever_facts_case()
    evaluate = po.make_irpf_lever_evaluator(case, backend=backend)
    assignments = (
        {"flexible_compensation": 50_000},
        {"reinvestment_exemption": 1},
        {"loss_compensation_choice": 1},
        {"tax_loss_harvesting": 50_000},
    )
    for assignment in assignments:
        result = evaluate(assignment)
        assert set(result) == {tb.Tax.IRPF_ESTATAL, tb.Tax.IRPF_AUTONOMICO}
        assert all(type(value) is int for value in result.values())


@pytest.mark.parametrize("backend", ("python", "c"))
def test_joint_filing_con_descendientes_compara_opciones_y_certifica(backend):
    primary = replace(
        _lever_facts_case("CV"),
        descendants=(vertical_facts.DescendantFacts(date(2020, 1, 1)),),
        spouse_case=None,
    )
    spouse = replace(
        primary,
        person=replace(primary.person, id="declarante_b"),
        compensation=replace(primary.compensation, gross_cents=0, withholding_cents=0),
        descendants=(),
    )
    primary = replace(primary, spouse_case=spouse)
    evaluator = po.make_irpf_lever_evaluator(primary, backend=backend)
    assert evaluator({"joint_filing": 0}) != evaluator({"joint_filing": 1})
    result = po.optimize_particular(
        primary, liquidity_cents=0, enabled_levers=("joint_filing",), backend=backend
    )
    assert isinstance(result.outcome, solver.VerifiedRecommendation), getattr(result.outcome, "messages", None)
    assert result.outcome.verification.ok


@pytest.mark.parametrize("backend", ("python", "c"))
def test_minimum_allocation_familiar_se_certifica_en_ambos_backends(backend):
    primary = replace(
        _lever_facts_case("CV"),
        descendants=(vertical_facts.DescendantFacts(date(2020, 1, 1), taxpayers_sharing_minimum=2),),
    )
    spouse = replace(
        primary,
        person=replace(primary.person, id="declarante_b"),
        compensation=replace(primary.compensation, gross_cents=0, withholding_cents=0),
    )
    primary = replace(primary, spouse_case=spouse)
    result = po.optimize_particular(
        primary, liquidity_cents=0, enabled_levers=("minimum_allocation",), backend=backend
    )
    assert isinstance(result.outcome, solver.VerifiedRecommendation), getattr(result.outcome, "messages", None)
    assert result.outcome.verification.ok


def test_combinacion_de_palancas_respeta_liquidez_y_verifica_en_c():
    primary = _lever_facts_case("CV")
    spouse = replace(
        primary,
        person=replace(primary.person, id="declarante_b"),
        compensation=replace(primary.compensation, gross_cents=0, withholding_cents=0),
        reinvestment=None,
    )
    case = replace(primary, spouse_case=spouse)
    result = po.optimize_particular(
        case, liquidity_cents=20_000,
        enabled_levers=("joint_filing", "reinvestment_exemption"),
        backend="c",
    )
    assert isinstance(result.outcome, solver.VerifiedRecommendation), getattr(result.outcome, "messages", None)
    assert result.outcome.verification.ok
    assert result.cash_cost_cents <= 20_000


@pytest.mark.parametrize(
    ("lever", "facts", "liquidity"),
    (
        ("flexible_compensation", {
            "flexible_health_insured_persons": 1,
            "flexible_health_insurance_paid_cents": 50_000,
            "flexible_transport_paid_cents": 30_000,
        }, 50_000),
        ("loss_compensation_choice", {
            "loss_compensation_loss": vertical_facts.LossHarvestingFacts(-50_000, date(2026, 5, 1)),
        }, 0),
        ("tax_loss_harvesting", {
            "loss_harvesting": vertical_facts.LossHarvestingFacts(-50_000, date(2026, 6, 1)),
        }, 0),
    ),
)
def test_cada_palanca_restante_se_optimiza_y_certifica_en_c(lever, facts, liquidity):
    case = replace(eligible_case(), **facts)
    result = po.optimize_particular(
        case, liquidity_cents=liquidity, enabled_levers=(lever,), backend="c"
    )
    assert isinstance(result.outcome, solver.VerifiedRecommendation), getattr(result.outcome, "messages", None)
    assert result.outcome.verification.ok
    assert result.outcome.verification.verified is not None
