from __future__ import annotations

import solver as sv
import total_burden as tb
from vertical_irpf_historical import evaluate_historical_irpf


STATE = tb.CatalaSource("State_gross_tax", "StateGrossTax", "state_tax", "validado_aeat", ("aeat_historico",))
REGIONAL = tb.CatalaSource("Regional_scale", "RegionalGeneralScale", "regional_tax", "validado_aeat", ("aeat_historico",))
MODEL = sv.ObjectiveModel(tuple(
    [
        tb.ObjectiveTerm(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 0, catala=STATE),
        tb.ObjectiveTerm(tb.Tax.IRPF_AUTONOMICO, tb.Provenance.CATALA, 0, catala=REGIONAL),
    ]
    + [tb.ObjectiveTerm(tax, tb.Provenance.FUERA_DE_ALCANCE, None, out_of_scope_reason="no evaluado en este caso")
       for tax in tb.Tax if tax not in (tb.Tax.IRPF_ESTATAL, tb.Tax.IRPF_AUTONOMICO)]
))


def historical_evaluator(year: int, assignment):
    # El baseline cobra una transmisión en 2025; el calendario puede desplazarla íntegra a 2024.
    amount = (60_000_000 if assignment["gain_timing"] else 0) if "gain_timing" in assignment else (
        60_000_000 if year == 2025 else 0
    )
    result = evaluate_historical_irpf(
        year, {"residence": "STATE", "savings_income_cents": amount}, backend="python"
    )
    return {
        tb.Tax.IRPF_ESTATAL: result["state_general_tax_cents"] + result["state_savings_tax_cents"],
        tb.Tax.IRPF_AUTONOMICO: 0,
    }


def timing_spec(*, cost_2024: int = 0, cost_2025: int = 0):
    return sv.MultiYearLeverSpec("gain_timing", (
        sv.MultiYearSchedule("neutro", {}),
        sv.MultiYearSchedule("2024", {2024: 1, 2025: 0}, cost_2024),
        sv.MultiYearSchedule("2025", {2024: 0, 2025: 1}, cost_2025),
    ))


def test_level3_finds_real_catala_saving_across_consecutive_years():
    # La optimización anual conserva el cobro de 2025; el nivel 3 compara su traslado a 2024.
    result = sv.solve_multiyear(
        MODEL, historical_evaluator, (2024, 2025), (timing_spec(),), available_liquidity_cents=0,
    )
    assert isinstance(result, sv.MultiYearRecommendation)
    baseline = sum(
        historical_evaluator(year, {})[tb.Tax.IRPF_ESTATAL] for year in (2024, 2025)
    )
    assert result.baseline_total_cents == baseline
    assert result.candidate_total_cents < baseline
    assert result.saving_cents == baseline - result.candidate_total_cents
    assert result.schedules == (("gain_timing", "2024"),)


def test_level3_never_exceeds_shared_liquidity_budget():
    result = sv.solve_multiyear(
        MODEL, historical_evaluator, (2024, 2025),
        (timing_spec(cost_2024=300, cost_2025=800),), available_liquidity_cents=500,
    )
    assert isinstance(result, sv.MultiYearRecommendation)
    assert result.cash_cost_cents <= result.available_liquidity_cents
    assert result.schedules == (("gain_timing", "2024"),)


def test_level3_is_deterministic():
    kwargs = dict(model=MODEL, evaluate=historical_evaluator, years=(2024, 2025),
                  specs=(timing_spec(),), available_liquidity_cents=0)
    first = sv.solve_multiyear(**kwargs)
    second = sv.solve_multiyear(**kwargs)
    assert first == second
