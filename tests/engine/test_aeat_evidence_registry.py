"""Checks that the Renta WEB Open 2025 goldens are executable official evidence."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.aeat_evidence_registry import KIND_OFFICIAL, load_registry  # noqa: E402


def test_rwo_2025_goldens_register_and_accredit_all_2025_modules() -> None:
    registry = load_registry()

    assert registry.errors == {}
    cases = [case for case in registry.cases if case.ref.startswith("rwo_2025_")]
    assert len(cases) == 25
    assert all(case.kind == KIND_OFFICIAL and case.executable for case in cases)

    expected_modules = {
        "Employment_net_2025",
        "Filing_obligation_and_modelo100_2025",
        "Minimo_personal_2025",
        "Tax_bases_integration_2025",
        "Tax_base_reductions_2025",
        "Joint_filing_2025",
        "State_gross_tax_2025",
        "State_deductions_2025",
        "Galicia_minimum_2025",
        "Galicia_scale_2025",
        "Madrid_minimum_2025",
        "Madrid_scale_2025",
        "Galicia_tax_liability_2025",
        "Madrid_regional_settlement_2025",
        "Andalucia_minimum_2025",
        "Andalucia_scale_2025",
        "Catalonia_minimum_2025",
        "Catalonia_scale_2025",
        "Valencia_minimum_2025",
        "Valencia_scale_2025",
        "Business_direct_estimation",
        "Movable_capital_income_2025",
        "Withholdings_2025",
    }
    accredited = {module for case in cases for module in case.covers}
    assert accredited == expected_modules

    for module in expected_modules:
        verdicts = [registry.check(case.ref, module=module) for case in cases]
        assert any(verdict.ok for verdict in verdicts), module
