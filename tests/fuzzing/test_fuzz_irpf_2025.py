"""Propiedades de fuzzing para los scopes y la cadena vertical de IRPF 2025."""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

import pytest
from hypothesis import given, strategies as st

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "engine"))

import vertical_catala as vc
from vertical_irpf_2025 import evaluate_irpf_2025


if not vc.available("lirpf_2025") or not vc.available("ccaa_2025"):
    pytest.skip("faltan los artefactos Python 2025; ejecutar clerk build", allow_module_level=True)

vc.ensure("lirpf_2025")
vc.ensure("ccaa_2025")


def _cents(value):
    return int(value)


@st.composite
def _valid_cases(draw):
    return {
        "region": draw(st.sampled_from(("GA", "MD"))),
        "gross_employment_cents": draw(st.integers(0, 100_000_000)),
        "social_security_cents": draw(st.integers(0, 3_000_000)),
        "savings_income_cents": draw(st.integers(0, 100_000_000)),
        "pension_reduction_cents": draw(st.integers(0, 5_000_000)),
        "withholdings_cents": draw(st.integers(0, 20_000_000)),
        "birth_date": dt.date(draw(st.integers(1925, 2025)), 1, 1),
        "filing_mode": draw(st.sampled_from(("Individual", "Joint"))),
        "family_unit_modality": draw(
            st.sampled_from(("SpousesModality", "ParentAndChildrenModality"))
        ),
        "lives_with_parent_of_a_member_child": draw(st.booleans()),
    }


@given(_valid_cases())
def test_modelo100_core_identities(case):
    """La cadena estatal y autonómica 2025 evalúa en ambos backends sin errores."""
    py = evaluate_irpf_2025(case, backend="python")
    c = evaluate_irpf_2025(case, backend="c")
    boxes = ("0025", "0435", "0460", "0505", "0510", "0545", "0546", "0570", "0571", "0585", "0595")
    assert {box: py[box] for box in boxes} == {box: c[box] for box in boxes}
    assert py["0545"] >= 0 and py["0546"] >= 0
    assert py["0570"] >= 0 and py["0571"] >= 0 and py["0585"] >= 0


@given(
    gross=st.integers(0, 2_500_000),
    expenses=st.integers(0, 250_000),
    extra_expenses=st.integers(0, 250_000),
)
def test_state_gross_tax_minimums_and_non_negative(gross, expenses, extra_expenses):
    """Arts. 19–20: aplicar la reducción del art. 20 nunca deja neto negativo."""
    module = "Employment_net_2025"
    reduction = vc.run(
        module, "EmploymentIncomeReduction2025", "lirpf_2025",
        gross_employment_income=vc.money(gross), irregular_work_reduction=vc.money(0),
        expenses_excluding_other_expenses=vc.money(expenses),
        non_employment_income_excluding_exempt=vc.money(0),
    ).employment_income_reduction
    if _cents(reduction) > 0:
        net = vc.run(
            module, "NetEmploymentIncome2025", "lirpf_2025",
            gross_employment_income=vc.money(gross), irregular_work_reduction=vc.money(0),
            deductible_employment_expenses=vc.money(expenses + extra_expenses),
            employment_income_reduction=reduction,
        )
        assert _cents(net.net_employment_income) >= 0


@given(base=st.integers(0, 100_000_000), negative=st.integers(-5_000_000, -1))
def test_taxable_bases_reductions_are_bounded(base, negative):
    """ADR 003 §4.1: reducciones de base negativas se limitan a cero."""
    fiscal = vc.module("Fiscal_types", "lirpf_2025")
    joint = vc.module("Joint_filing", "lirpf_2025")
    result = vc.run(
        "Tax_base_reductions_2025", "TaxableBases2025", "lirpf_2025",
        general_tax_base=vc.money(base), savings_tax_base=vc.money(base),
        filing_mode=vc.enum(fiscal.FilingMode, "Individual"),
        family_unit_modality=vc.enum(joint.FamilyUnitModality, "SpousesModality"),
        lives_with_parent_of_a_member_child=vc.boolean(False),
        prevision_social_reduction=vc.money(negative), disability_plan_reduction=vc.money(negative),
        protected_patrimony_reduction=vc.money(negative),
        compensatory_pension_and_alimony_reduction=vc.money(negative),
        professional_athletes_mutuality_reduction=vc.money(negative),
    )
    assert _cents(result.general_reductions_applied) == 0
    assert _cents(result.reduction_applied_to_savings_base) == 0
    assert _cents(result.general_taxable_base) == base
    assert _cents(result.savings_taxable_base) == base


@given(
    salary=st.integers(0, 100_000_000),
    increment=st.integers(0, 2_000_000),
    savings=st.integers(0, 100_000_000),
)
def test_state_gross_tax_is_monotone_in_the_general_base(salary, increment, savings):
    """La base general y la del ahorro no hacen decrecer las cuotas del Modelo 100."""
    for region in ("GA", "MD"):
        base = {"region": region, "gross_employment_cents": salary, "savings_income_cents": savings}
        low = evaluate_irpf_2025(base, backend="python")
        high = evaluate_irpf_2025(
            {**base, "gross_employment_cents": salary + increment}, backend="python"
        )
        assert high["0545"] >= low["0545"]
        assert high["0546"] >= low["0546"]
        savings_high = evaluate_irpf_2025(
            {**base, "savings_income_cents": savings + increment}, backend="python"
        )
        assert savings_high["0545"] >= low["0545"]
        assert savings_high["0546"] >= low["0546"]


@given(share=st.integers(min_value=-20, max_value=0))
def test_minimo_personal_allowances(share):
    """ADR 065: un divisor no positivo aporta mínimo cero y no divide por cero."""
    module = vc.module("Minimo_personal_2025", "lirpf_2025")
    fiscal = vc.module("Fiscal_types", "lirpf_2025")
    descendant = module.Descendant2025(
        descendant_birth_date=vc.date(2015, 6, 15),
        disability_level=vc.enum(fiscal.DisabilityLevel, "None"),
        requires_assistance_or_reduced_mobility=vc.boolean(False),
        lives_with_taxpayer=vc.boolean(True),
        non_exempt_annual_income=vc.money(0),
        files_declaration=vc.boolean(False),
        declaration_income=vc.money(0),
        adoption_or_foster_care_increase_period=vc.boolean(False),
        death_date=vc.option(None),
        taxpayers_sharing_minimum=vc.integer(share),
    )
    result = vc.run(
        "Minimo_personal_2025", "DescendantsAllowance2025", "lirpf_2025",
        accrual_date=vc.date(2025, 12, 31), descendants=vc.array([descendant]),
    )
    assert _cents(result.descendants_allowance) == 0


@given(general=st.integers(0, 100_000_000), increment=st.integers(0, 1_000_000))
def test_regional_gross_tax_is_monotone_without_food_annuities(general, increment):
    """Las escalas estatales y autonómicas mantienen cuota no negativa y monótona."""
    for module_name, scope, package in (
        ("State_gross_tax_2025", "StateGrossTax2025", "lirpf_2025"),
        ("Galicia_scale_2025", "GaliciaGeneralScale2025", "ccaa_2025"),
        ("Madrid_scale_2025", "MadridGeneralScale2025", "ccaa_2025"),
    ):
        def tax(base):
            if package == "lirpf_2025":
                out = vc.run(
                    module_name, scope, package,
                    general_taxable_base=vc.money(base), savings_taxable_base=vc.money(0),
                    state_personal_and_family_allowance=vc.money(0), food_annuities_to_children=vc.money(0),
                    children_entitled_to_descendants_allowance=vc.boolean(False),
                )
                return _cents(out.state_gross_tax)
            out = vc.run(
                module_name, scope, package,
                general_taxable_base=vc.money(base), minimum_in_general_base=vc.money(0),
            )
            return _cents(out.regional_general_gross_tax)

        assert tax(general) >= 0
        assert tax(general + increment) >= tax(general)


@given(
    general=st.integers(0, 100_000_000), savings=st.integers(0, 100_000_000),
    deductions=st.lists(st.integers(-5_000_000, 5_000_000), max_size=5),
)
def test_regional_deductions_are_not_negative_with_out_of_domain_inputs(general, savings, deductions):
    """Las deducciones autonómicas negativas no elevan la cuota líquida ni la hacen negativa."""
    for module, scope_name in (
        ("Galicia_tax_liability_2025", "GaliciaTaxLiability2025"),
        ("Madrid_regional_settlement_2025", "MadridRegionalSettlement2025"),
    ):
        result = vc.run(
            module, scope_name, "ccaa_2025",
            general_taxable_base=vc.money(general), savings_taxable_base=vc.money(savings),
            regional_personal_and_family_allowance=vc.money(0),
            article_68_2_to_68_5_deductions=vc.money(0),
            regional_deductions=vc.array([vc.money(value) for value in deductions]),
        )
        assert _cents(result.regional_net_tax_liability) >= 0
        no_deductions = vc.run(
            module, scope_name, "ccaa_2025",
            general_taxable_base=vc.money(general), savings_taxable_base=vc.money(savings),
            regional_personal_and_family_allowance=vc.money(0),
            article_68_2_to_68_5_deductions=vc.money(0), regional_deductions=vc.array([]),
        )
        assert _cents(result.regional_net_tax_liability) <= _cents(
            no_deductions.regional_net_tax_liability
        )

    state = vc.run(
        "State_deductions_2025", "StateNetTaxLiability2025", "lirpf_2025",
        state_gross_tax=vc.money(general), article_68_1_deduction=vc.money(-1),
        article_68_2_to_68_5_deductions=vc.money(-1),
    )
    assert _cents(state.state_net_tax_liability) >= 0
    assert _cents(state.state_net_tax_liability) == general



@given(
    movable=st.integers(-20_000_000, 20_000_000),
    excess=st.integers(0, 2_000_000),
    savings_gain=st.integers(-20_000_000, 20_000_000),
    pending_movable=st.integers(0, 10_000_000),
    pending_savings=st.integers(0, 10_000_000),
)
def test_savings_tax_base_2025_conserves_losses_and_never_goes_negative(
    movable, excess, savings_gain, pending_movable, pending_savings
):
    """Art. 49.1 y 49.2 (ADR 087), ejercicio 2025: conservación de pérdidas.

    Misma propiedad que `test_savings_tax_base_conserves_losses_and_never_goes_negative`
    de `test_invariants.py`, sobre `SavingsTaxBase2025`: las pérdidas iniciales de
    cada letra se reparten entre lo compensado y lo arrastrado, la base nunca es
    negativa ni supera los saldos positivos del período y cada letra no arrastra
    más de lo que tenía.
    """
    result = vc.run(
        "Tax_bases_integration_2025", "SavingsTaxBase2025", "lirpf_2025",
        net_movable_capital_income=vc.money(movable),
        excess_related_party_income=vc.money(excess),
        savings_capital_gain_or_loss=vc.money(savings_gain),
        pending_movable_capital_income_loss_from_prior_years=vc.money(pending_movable),
        pending_savings_capital_loss_from_prior_years=vc.money(pending_savings),
    )

    movable_period = movable - excess
    positive_period = max(0, movable_period) + max(0, savings_gain)
    losses_movable = max(0, -movable_period) + pending_movable
    losses_savings = max(0, -savings_gain) + pending_savings

    base = _cents(result.savings_tax_base)
    carried_movable = _cents(result.pending_movable_capital_income_loss_carried_forward)
    carried_savings = _cents(result.pending_savings_capital_loss_carried_forward)

    assert base >= 0
    assert base <= positive_period
    assert carried_movable >= 0 and carried_savings >= 0
    assert carried_movable <= losses_movable
    assert carried_savings <= losses_savings
    assert base + losses_movable + losses_savings == (
        positive_period + carried_movable + carried_savings
    )
