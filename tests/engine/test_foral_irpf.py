"""Perfiles sintéticos de IRPF 2026. Las cifras de regresión no son evidencia oficial."""

from dataclasses import replace

import pytest

import vertical_catala as vc
import vertical_coverage as coverage
from foral_irpf import (
    AlavaIrpfFacts,
    BizkaiaIrpfFacts,
    NavarraDescendant,
    NavarraIrpfFacts,
    UnsupportedForalTerritory,
    assess_alava_irpf,
    assess_bizkaia_irpf,
    assess_foral_irpf,
    assess_navarra_irpf,
)

pytestmark = pytest.mark.synthetic_non_decisional
needs_catala = pytest.mark.skipif(
    not vc.available("ccaa_2026"), reason="requiere clerk build ccaa_2026",
)


@needs_catala
@pytest.mark.parametrize(
    "salary, age, savings, bonus, base, general_tax, savings_tax, reduced, senior, net",
    [
        (1_000_000, 40, 0, 800_000, 200_000, 46_000, 0, 0, 0, 0),
        (3_500_000, 40, 0, 300_000, 3_200_000, 805_600, 0, 644_100, 0, 644_100),
        (8_000_000, 40, 1_000_000, 300_000, 7_700_000, 2_465_280, 192_500, 2_303_780, 0, 2_496_280),
        (2_200_000, 65, 0, 360_944, 1_839_056, 424_536, 0, 263_036, 39_300, 223_736),
        (2_200_000, 75, 0, 360_944, 1_839_056, 424_536, 0, 263_036, 71_400, 191_636),
        (0, 40, 100_000, 0, 0, 0, 19_000, 0, 0, 19_000),
    ],
    ids=["baja", "media", "alta-ahorro", "cumple-65", "cumple-75", "solo-ahorro"],
)
def test_alava(salary, age, savings, bonus, base, general_tax, savings_tax, reduced, senior, net):
    result = assess_foral_irpf("VI", AlavaIrpfFacts(salary, age, savings_income_cents=savings))
    assert result.territory == "VI"
    assert result.gross_employment_income_cents == salary
    assert result.employment_bonus_cents == bonus
    assert result.net_employment_income_cents == result.general_tax_base_cents == base
    assert result.general_taxable_base_cents == base
    assert result.savings_tax_base_cents == result.savings_taxable_base_cents == savings
    assert result.general_gross_tax_cents == general_tax
    assert result.savings_gross_tax_cents == savings_tax
    # AlavaGrossTax publica la general minorada y después la íntegra con el ahorro.
    assert result.gross_tax_after_reduction_cents == reduced
    assert result.gross_tax_cents == reduced + savings_tax
    assert result.age_deduction_cents == result.total_deductions_cents == senior
    assert result.net_tax_cents == result.differential_tax_cents == net


@needs_catala
def test_alava_shared_descendants_and_full_chain():
    facts = AlavaIrpfFacts(
        2_200_000, 65, descendant_ages=(9, 4), ascendants_sharing_the_deduction=2,
        minimum_wage_cents=1_600_000,
    )
    result = assess_foral_irpf("VI", facts)
    assert result.descendants_deduction_cents == 106_865
    assert result.total_deductions_cents == 146_165
    assert result.net_tax_cents == result.differential_tax_cents == 116_871
    entries = coverage.load()
    assert {entries[ev.module].ticket for ev in result.trace} == {
        f"W2-VI-{i:02}" for i in range(1, 13)
    }
    assert len({ev.scope for ev in result.trace}) == 14
    outputs = {ev.output: ev.value_cents for ev in result.trace}
    assert outputs["under_six_supplement"] == 21_230
    assert outputs["school_age_supplement"] == 3_410
    assert outputs["descendants_deduction"] == result.descendants_deduction_cents
    assert outputs["differential_tax"] == result.differential_tax_cents
    high = assess_alava_irpf(replace(facts, savings_income_cents=1_200_000))
    assert high.employment_bonus_cents == 300_000
    assert high.age_deduction_cents == 0


@needs_catala
@pytest.mark.parametrize(
    "salary, age, savings, bonus, base, general_tax, savings_tax, reduced, senior, net",
    [
        (1_000_000, 40, 0, 800_000, 200_000, 46_000, 0, 0, 0, 0),
        (3_500_000, 40, 0, 300_000, 3_200_000, 805_600, 0, 644_100, 0, 644_100),
        (8_000_000, 40, 1_000_000, 300_000, 7_700_000, 2_465_280, 192_500, 2_496_280, 0, 2_496_280),
        (2_200_000, 68, 0, 360_944, 1_839_056, 424_536, 0, 263_036, 39_300, 223_736),
    ],
    ids=["baja", "media", "alta-ahorro", "mayor-65"],
)
def test_bizkaia(salary, age, savings, bonus, base, general_tax, savings_tax, reduced, senior, net):
    result = assess_bizkaia_irpf(BizkaiaIrpfFacts(salary, age, savings_income_cents=savings))
    assert result.territory == "BI"
    assert result.gross_employment_income_cents == salary
    assert result.employment_bonus_cents == bonus
    assert result.net_employment_income_cents == result.general_tax_base_cents == base
    assert result.general_taxable_base_cents == base
    assert result.savings_tax_base_cents == result.savings_taxable_base_cents == savings
    assert result.general_gross_tax_cents == general_tax
    assert result.savings_gross_tax_cents == savings_tax
    assert result.gross_tax_cents == general_tax + savings_tax
    assert result.gross_tax_after_reduction_cents == reduced
    assert result.age_deduction_cents == result.total_deductions_cents == senior
    assert result.net_tax_cents == result.differential_tax_cents == net
    assert result.personal_minimum_deduction_cents is None


@needs_catala
def test_bizkaia_age_and_shared_descendants():
    facts = BizkaiaIrpfFacts(
        2_200_000, 68, descendant_ages=(9, 4), ascendants_sharing_the_deduction=2,
    )
    result = assess_foral_irpf("BI", facts)
    assert result.descendants_deduction_cents == 96_000
    assert result.total_deductions_cents == 135_300
    assert result.net_tax_cents == 127_736
    # El ahorro también interviene en la renta para la deducción por edad.
    high = assess_foral_irpf("BI", replace(facts, savings_income_cents=1_200_000))
    assert high.age_deduction_cents == 0


@needs_catala
def test_bizkaia_savings_survive_general_reduction():
    result = assess_bizkaia_irpf(BizkaiaIrpfFacts(0, 40, savings_income_cents=100_000))
    assert result.general_gross_tax_cents == 0
    assert result.savings_gross_tax_cents == result.net_tax_cents == 19_000


@needs_catala
@pytest.mark.parametrize(
    "salary, age, savings, general_tax, savings_tax, work, personal, net",
    [
        (1_000_000, 40, 0, 179_878, 0, 140_000, 236_400, 0),
        (3_500_000, 40, 0, 846_263, 0, 70_000, 108_400, 667_863),
        (8_000_000, 40, 1_000_000, 2_659_626, 208_000, 40_000, 108_400, 2_719_226),
        (3_500_000, 68, 0, 846_263, 0, 70_000, 134_800, 641_463),
    ],
    ids=["baja", "media", "alta-ahorro", "minimo-personal-edad"],
)
def test_navarra(salary, age, savings, general_tax, savings_tax, work, personal, net):
    result = assess_navarra_irpf(NavarraIrpfFacts(salary, age, savings_income_cents=savings))
    assert result.territory == "NA"
    assert result.gross_employment_income_cents == result.net_employment_income_cents == salary
    assert result.general_tax_base_cents == result.general_taxable_base_cents == salary
    assert result.savings_tax_base_cents == result.savings_taxable_base_cents == savings
    assert result.general_gross_tax_cents == general_tax
    assert result.savings_gross_tax_cents == savings_tax
    assert result.gross_tax_cents == general_tax + savings_tax
    assert result.work_deduction_cents == work
    assert result.personal_minimum_deduction_cents == personal
    assert result.total_deductions_cents == work + personal
    assert result.net_tax_cents == result.differential_tax_cents == net
    assert result.gross_tax_after_reduction_cents is None


@needs_catala
def test_navarra_family_minimum_and_disability():
    facts = NavarraIrpfFacts(
        3_500_000, 40, disability_level="Between33And65", iprem_cents=840_000,
        descendants=(
            NavarraDescendant(8, 1, False, taxpayers_sharing_deduction=2),
            NavarraDescendant(2, 2, True, taxpayers_sharing_deduction=2),
        ),
    )
    result = assess_foral_irpf("NA", facts)
    assert result.work_deduction_cents == 105_000
    assert result.personal_minimum_deduction_cents == 185_000
    assert result.family_minimum_deduction_cents == 81_950
    assert result.total_deductions_cents == 371_950
    assert result.net_tax_cents == 474_313
    assert [ev.value_cents for ev in result.trace if ev.output == "family_minimum_deduction"] == [
        24_150, 57_800,
    ]


@needs_catala
def test_navarra_savings_count_towards_personal_minimum():
    facts = NavarraIrpfFacts(1_750_000, 40, savings_income_cents=1_250_000)
    assert assess_navarra_irpf(facts).personal_minimum_deduction_cents == 123_400


@needs_catala
@pytest.mark.parametrize(
    "territory, facts, expected_net, expected_differential",
    [
        ("BI", BizkaiaIrpfFacts, 3_200_000, -55_900),
        ("NA", NavarraIrpfFacts, 3_500_000, -32_137),
        ("VI", AlavaIrpfFacts, 3_200_000, -55_900),
    ],
)
def test_contributions_and_refund(territory, facts, expected_net, expected_differential):
    profile = facts(
        3_700_001, 40, social_security_contributions_cents=200_001, withholdings_cents=700_000,
    )
    result = assess_foral_irpf(territory, profile)
    assert result.net_employment_income_cents == expected_net
    assert result.differential_tax_cents == expected_differential


@needs_catala
@pytest.mark.parametrize(
    "territory, facts, expected_state",
    [
        ("BI", BizkaiaIrpfFacts, "auditado"),
        ("NA", NavarraIrpfFacts, "auditado"),
        ("VI", AlavaIrpfFacts, "auditado"),
    ],
)
def test_monotonicity_and_trace(territory, facts, expected_state):
    results = [
        assess_foral_irpf(territory, facts(salary, 40))
        for salary in (0, 1_000_000, 2_200_000, 3_500_000, 8_000_000)
    ]
    assert results[0].gross_tax_cents == results[0].net_tax_cents == 0
    assert results[-1].net_tax_cents > results[1].net_tax_cents
    for lower, upper in zip(results, results[1:]):
        assert lower.gross_tax_cents <= upper.gross_tax_cents
        assert lower.net_tax_cents <= upper.net_tax_cents
    entries = coverage.load()
    for result in results:
        assert result.coverage_state == expected_state
        assert result.trace
        for ev in result.trace:
            assert ev.kind == "catala" and ev.backend == "python"
            assert ev.coverage_state == entries[ev.module].state == expected_state
            assert ev.coverage_state != "validado_aeat" and not ev.golden_cases
            assert len(ev.module_sha256) == 64
            assert ev.value_cents is not None
        outputs = {ev.output: ev.value_cents for ev in result.trace}
        assert outputs["general_gross_tax"] == result.general_gross_tax_cents
        assert outputs["savings_gross_tax"] == result.savings_gross_tax_cents
        assert outputs["gross_tax"] == result.gross_tax_cents
        assert outputs["net_tax_liability" if territory == "NA" else "net_tax"] == result.net_tax_cents


@needs_catala
@pytest.mark.parametrize("state", [None, "pendiente", "validado_aeat"])
@pytest.mark.parametrize(
    "territory, facts, module",
    [
        ("NA", NavarraIrpfFacts, "Navarre_tax_liability"),
        ("VI", AlavaIrpfFacts, "Alava_settlement"),
    ],
)
def test_missing_or_unexpected_coverage_is_rejected(monkeypatch, state, territory, facts, module):
    entries = coverage.load()
    path = vc.relative_module_path(module)
    if state is None:
        del entries[path]
    else:
        entries[path] = replace(entries[path], state=state)
    monkeypatch.setattr(coverage, "load", lambda: entries)
    with pytest.raises(vc.ScopeError, match=module):
        assess_foral_irpf(territory, facts(3_500_000, 40))


@needs_catala
@pytest.mark.parametrize(
    "territory, facts, module",
    [("BI", BizkaiaIrpfFacts, "Bizkaia_settlement"), ("NA", NavarraIrpfFacts, "Navarre_tax_liability")],
)
def test_other_territories_still_require_audit(monkeypatch, territory, facts, module):
    entries = coverage.load()
    path = vc.relative_module_path(module)
    entries[path] = replace(entries[path], state="contrastado")
    monkeypatch.setattr(coverage, "load", lambda: entries)
    with pytest.raises(vc.ScopeError, match=module):
        assess_foral_irpf(territory, facts(3_500_000, 40))


@needs_catala
def test_alava_coverage_keeps_least_advanced_module(monkeypatch):
    entries = coverage.load()
    path = vc.relative_module_path("Alava_settlement")
    entries[path] = replace(entries[path], state="contrastado")
    monkeypatch.setattr(coverage, "load", lambda: entries)
    result = assess_alava_irpf(AlavaIrpfFacts(3_500_000, 40))
    assert result.coverage_state == "contrastado"
    assert result.trace[-1].coverage_state == "contrastado"


def test_unsupported_territory():
    with pytest.raises(UnsupportedForalTerritory, match="SS.*Gipuzkoa"):
        assess_foral_irpf("SS", BizkaiaIrpfFacts(3_500_000, 40))
    with pytest.raises(ValueError, match="desconocido") as error:
        assess_foral_irpf("XX", AlavaIrpfFacts(3_500_000, 40))
    assert not isinstance(error.value, UnsupportedForalTerritory)


def test_wrong_profile_and_invalid_inputs():
    with pytest.raises(TypeError, match="VI"):
        assess_foral_irpf("VI", BizkaiaIrpfFacts(3_500_000, 40))
    with pytest.raises(TypeError, match="BI"):
        assess_foral_irpf("BI", AlavaIrpfFacts(3_500_000, 40))
    with pytest.raises(ValueError, match="minimum_wage_cents"):
        AlavaIrpfFacts(3_500_000, 40, descendant_ages=(8,))
    with pytest.raises(ValueError, match="ascendiente"):
        AlavaIrpfFacts(3_500_000, 40, ascendants_sharing_the_deduction=0)
    with pytest.raises(TypeError, match="BI"):
        assess_foral_irpf("BI", NavarraIrpfFacts(3_500_000, 40))
    with pytest.raises(TypeError, match="NA"):
        assess_foral_irpf("NA", BizkaiaIrpfFacts(3_500_000, 40))
    with pytest.raises(ValueError, match="gross_employment_income_cents"):
        BizkaiaIrpfFacts(35000.0, 40)
    with pytest.raises(ValueError, match="savings_income_cents"):
        NavarraIrpfFacts(3_500_000, 40, savings_income_cents=-1)
    with pytest.raises(ValueError, match="iprem_cents"):
        NavarraIrpfFacts(3_500_000, 40, descendants=(NavarraDescendant(8, 1, False),))
