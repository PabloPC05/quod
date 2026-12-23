"""Hito de producción IRPF 2025 contra la matriz y los goldens oficiales del checkout."""

from __future__ import annotations

import json
from datetime import date
from decimal import Decimal
from pathlib import Path

import cert_verifier as cv
import levers as lv
import particulares_optimizer_2025 as optimizer
import solver
import total_burden as tb

ROOT = Path(__file__).resolve().parents[2]


def _official_case(region: str) -> dict[str, object]:
    slug = "galicia" if region == "GA" else "madrid"
    raw = json.loads((ROOT / "tests" / "golden_aeat" / f"rwo_2025_{slug}_30000.json").read_text())
    inputs = raw["inputs"]
    gross_euros = inputs["Employment_net_2025.NetEmploymentIncome2025.gross_employment_income"]
    return {
        "region": region,
        "gross_employment_cents": int(Decimal(str(gross_euros)) * 100),
        # 3.750 € de cotización más los 200 € de otros gastos deducibles dan los 3.950 € del golden.
        "social_security_cents": 375_000,
        "savings_income_cents": 0,
        "pension_reduction_cents": 0,
        "withholdings_cents": 0,
        "filing_mode": "Individual",
        "family_unit_modality": "NotInFamilyUnit",
        "lives_with_parent_of_a_member_child": False,
        "birth_date": date(1990, 1, 1),
        "accrual_date": date(2025, 12, 31),
        "available_liquidity_cents": 150_000,
        "official_golden": raw["id"],
    }


def _verify_again(case: dict[str, object], backend: str, outcome: solver.VerifiedRecommendation):
    names = tuple(action.name for action in outcome.actions)
    evaluate = optimizer._evaluate_for(case, backend, names)
    specs = optimizer._lever_specs(case, names)
    coverage, goldens = solver.verification_context_from_repo()
    return cv.verify_certificate(
        outcome.certificate,
        solver.verifier_evaluator(evaluate),
        legal_levers=lv.build_legal_catalog(specs),
        coverage=coverage,
        golden_registry=goldens,
    )


def test_real_coverage_and_rwo_goldens_produce_verified_savings_in_python_and_c():
    # La ruta usa solve_in_production sin cobertura ni GoldenRegistry sustitutos.
    for region in ("MD", "GA"):
        for backend in ("python", "c"):
            case = _official_case(region)
            result = optimizer.optimize_irpf_2025_in_production(case, backend=backend)
            assert isinstance(result, solver.VerifiedRecommendation), (region, backend, result)
            assert result.verification.ok
            assert result.saving_cents > 0
            assert result.certificate.declared_saving_cents == result.saving_cents
            assert _verify_again(case, backend, result).ok
            citations = {
                cat.golden_cases
                for term in result.certificate.baseline.terms
                if term.provenance is tb.Provenance.CATALA
                for cat in (term.catala,)
                if cat is not None
            }
            assert citations
            assert any(any(ref.startswith("rwo_2025_") for ref in refs) for refs in citations)


def test_full_chain_fails_closed_until_personal_minimum_and_state_deductions_are_validated():
    case = _official_case("MD")
    result = optimizer.optimize_irpf_2025_full_chain_in_production(case, backend="python")
    assert isinstance(result, solver.NoRecommendation)
    assert solver.SIMULATION_INCOMPLETE in result.codes
    message = " ".join(result.messages)
    assert "Minimo_personal_2025" in message
    assert "State_deductions_2025" in message


def test_certified_saving_matches_exactly_between_python_and_c():
    for region in ("MD", "GA"):
        case = _official_case(region)
        python_result = optimizer.optimize_irpf_2025_in_production(case, backend="python")
        c_result = optimizer.optimize_irpf_2025_in_production(case, backend="c")
        assert isinstance(python_result, solver.VerifiedRecommendation)
        assert isinstance(c_result, solver.VerifiedRecommendation)
        assert python_result.saving_cents == c_result.saving_cents
