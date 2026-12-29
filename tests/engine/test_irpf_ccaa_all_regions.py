"""Deducciones reales de 2026 con hechos sintéticos en las quince comunidades comunes."""

import hashlib
from pathlib import Path

import pytest

import bridge
import irpf_ccaa as ccaa
import vertical_catala as vc
import vertical_coverage

pytestmark = pytest.mark.synthetic_non_decisional
ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(params=[vc, bridge], ids=["python", "c"])
def backend(request):
    yield request.param
    if request.param is bridge:
        bridge.free()


def _individual(b):
    return b.enum(b.module("Fiscal_types", ccaa.CCAA).FilingMode, "Individual")


def _evaluate(b, code, deductions=None, *, base=2_200_000, savings=0, **kwargs):
    return ccaa.evaluate(
        code, general_taxable_base=b.money(base), savings_taxable_base=b.money(savings),
        state_personal_and_family_allowance=b.money(555_000),
        regional_deductions=deductions, backend=b, **kwargs,
    )[1]


def _income(b):
    return dict(general_tax_base=b.money(2_200_000), savings_tax_base=b.money(0), filing_mode=_individual(b))


# Caso positivo, salida y céntimos esperados independientes del registro del enrutador.
CASES = {
    "AN": ("birth_adoption_or_foster_deduction", 20_000, lambda b: dict(
        qualifying_births_adoptions_or_foster_placements=b.integer(1), municipality_population=b.integer(10_000),
        multiple_birth_adoption_or_foster_placement=b.boolean(False), taxpayers_sharing_deduction=b.integer(1),
    )),
    "AR": ("ecological_and_research_donations_deduction", 2_000, lambda b: dict(
        donations_to_eligible_entities=b.money(10_000),
    )),
    "AS": ("international_adoption_deduction", 75_000, lambda b: dict(
        internationally_adopted_children=b.integer(1), taxpayers_sharing_deduction=b.integer(2),
    )),
    "IB": ("third_sector_donations_deduction", 2_500, lambda b: dict(
        donations_amount=b.money(10_000), certificate_available=b.boolean(True),
    )),
    "CN": ("primary_residence_rent_deduction", 76_000, lambda b: dict(
        **_income(b), rent_paid=b.money(600_000), housing_subsidies_received=b.money(0),
        taxpayer_completed_age=b.integer(35),
    )),
    "CB": ("family_care_deduction", 30_000, lambda b: dict(
        descendants_under_three=b.integer(1), ascendants_over_seventy=b.integer(1),
        relatives_with_disability_at_least_65=b.integer(1),
    )),
    "CM": ("birth_or_adoption_deduction", 50_000, lambda b: dict(
        **_income(b), children_per_birth=b.array([b.integer(2)]), proration_share=b.decimal("1"),
    )),
    "CL": ("research_donation_deduction", 1_500, lambda b: dict(
        donated_amounts=b.money(10_000), donation_requirements_met=b.boolean(True),
    )),
    "CT": ("birth_or_adoption_deduction", 15_000, lambda b: dict(
        filing_mode=_individual(b), single_parent_family=b.boolean(False),
        children_born_or_adopted_in_period=b.integer(1), fostered_minors_not_adopted_in_period=b.integer(0),
    )),
    "CV": ("birth_or_adoption_deduction", 60_000, lambda b: dict(
        periods_since_birth_or_adoption=b.integer(0), child_position_among_qualifying_children=b.integer(1),
        taxpayers_sharing_deduction=b.integer(1),
    )),
    "EX": ("birth_or_adoption_deduction", 50_000, lambda b: dict(
        **_income(b), birth_or_adoption_ordinals=b.array([b.integer(1)]), taxpayers_sharing_deduction=b.integer(1),
    )),
    "LR": ("cultural_companies_donations_deduction", 2_000, lambda b: dict(
        donations_to_cultural_companies=b.money(10_000),
    )),
    "MC": ("taxpayer_disability_deduction", 15_000, lambda b: dict(
        taxpayer_disability_level=b.enum(b.module("Fiscal_types", ccaa.CCAA).DisabilityLevel, "Between33And65"),
        general_tax_base=b.money(2_200_000), savings_tax_base=b.money(0),
    )),
    "MD": ("ascendants_care_deduction", 25_775, lambda b: dict(
        entitled_ascendants_count=b.integer(1), taxpayers_sharing_deduction=b.integer(2),
    )),
    "GA": ("new_company_investment_deduction", 45_000, lambda b: dict(
        investment_deduction_base=b.money(100_000), participation_and_entity_requirements_met=b.boolean(True),
        innovative_technology_or_university_entity=b.boolean(True),
    )),
}


def test_registro_solo_expone_salidas_monetarias_de_scopes_reales():
    assert set(ccaa.DEDUCTIONS) == set(ccaa.ROUTES) == set(CASES)
    coverage = vertical_coverage.load()
    for code, deductions in ccaa.DEDUCTIONS.items():
        territory = vc.module_path(ccaa.ROUTES[code].module).parent
        for output, (module, scope) in deductions.items():
            assert vc.module_path(module).parent == territory
            assert coverage[vc.relative_module_path(module)].state == "auditado"
            assert ccaa.has_output(ccaa.Route(code, "", module, scope), output)
            assert dict(bridge.scope_spec(module, scope, ccaa.CCAA).outputs)[output] == "money"


@pytest.mark.parametrize("code", CASES)
def test_deduccion_y_trazabilidad_por_comunidad(backend, code):
    b = backend
    output, cents, facts = CASES[code]
    before = _evaluate(b, code)
    result = _evaluate(b, code, {output: facts(b)}, filing_mode=_individual(b))
    assert int(before.regional_net_tax_liability) - int(result.regional_net_tax_liability) == cents > 0
    evidence, = result.deduction_evidence
    module, scope = ccaa.DEDUCTIONS[code][output]
    assert (evidence.kind, evidence.backend, evidence.value_cents) == ("catala", b.BACKEND, cents)
    assert (evidence.scope, evidence.output) == (scope, output)
    assert evidence.reference == f"{module}.{scope}.{output}"
    assert evidence.module == vc.relative_module_path(module)
    assert evidence.module.startswith("src/ccaa/2026/")
    assert evidence.module_sha256 == hashlib.sha256((ROOT / evidence.module).read_bytes()).hexdigest()
    assert evidence.coverage_state == vertical_coverage.state_of(evidence.module) == "auditado"
    assert evidence.commit == vc.repo_commit()


@pytest.mark.parametrize("code", CASES)
def test_sin_hechos_y_claves_desconocidas(backend, code):
    absent = _evaluate(backend, code)
    empty = _evaluate(backend, code, {})
    assert type(absent) is type(empty)
    assert not isinstance(empty, ccaa.SettlementWithDeductions)
    for name in ("regional_general_gross_tax", "regional_savings_gross_tax", "regional_net_tax_liability"):
        assert int(getattr(absent, name)) == int(getattr(empty, name))
    with pytest.raises(ValueError, match=f"no conectadas para {code}"):
        _evaluate(backend, code, {"regional_net_tax_liability": {}})


@pytest.mark.parametrize(("alias", "code"), [("ca", "CN"), (" MU ", "MC")])
def test_codigos_de_ticket_conservan_la_ruta_de_residencia(backend, alias, code):
    output, cents, facts = CASES[code]
    result = _evaluate(backend, alias, {output: facts(backend)})
    assert result.deduction_evidence[0].value_cents == cents
    assert int(_evaluate(backend, code).regional_net_tax_liability) - int(result.regional_net_tax_liability) == cents


def test_canarias_separa_vivienda_del_resto_y_aplica_su_tope(backend):
    b = backend
    result = _evaluate(b, "CN", {
        "ecological_donations_deduction": dict(donation_amount=b.money(10_000)),
        "primary_residence_investment_deduction": dict(
            investment_amount=b.money(600_000), general_tax_base=b.money(2_200_000),
            savings_tax_base=b.money(0), taxpayer_completed_age=b.integer(45),
        ),
        "built_heritage_restoration_deduction": dict(restoration_expenses=b.money(50_000)),
    })
    gross = int(result.regional_gross_tax)
    assert [e.value_cents for e in result.deduction_evidence] == [1_000, 30_000, 5_000]
    cap = (gross * 15 + 50) // 100
    assert cap < 35_000
    assert int(result.regional_net_tax_liability) == gross - cap - 1_000


def test_rioja_topes_sucesivos_y_conservacion_fuera_del_apartado_14(backend):
    b = backend
    facts = {
        "heritage_patronage_donations_deduction": dict(heritage_donations=b.money(300_000)),
        "promotion_donations_deduction": dict(promotion_donations=b.money(200_000)),
        "cultural_companies_donations_deduction": dict(donations_to_cultural_companies=b.money(200_000)),
        "heritage_conservation_deduction": dict(conservation_amounts=b.money(10_000)),
        "young_home_investment_deduction": dict(
            amounts_satisfied=b.money(20_000), taxpayer_birth_date=b.date(1999, 1, 1),
            accrual_date=b.date(2026, 12, 31), transitional_home_deduction_applies=b.boolean(False),
        ),
    }
    result = _evaluate(b, "LR", facts, base=1_803_000, filing_mode=_individual(b))
    assert [(e.output, e.value_cents) for e in result.deduction_evidence] == list(
        zip(facts, [20_000, 30_000, 40_000, 1_500, 3_000])
    )
    gross = int(result.regional_gross_tax)
    cap = (gross * 30 + 50) // 100
    assert cap < 90_000
    assert int(result.regional_net_tax_liability) == gross - cap - 1_500 - 3_000
    above = _evaluate(b, "LR", facts, base=1_803_001, filing_mode=_individual(b))
    assert above.deduction_evidence[-1].value_cents == 0


def test_valencia_coeficiente_y_limite_de_donaciones_sobre_las_dos_bases(backend):
    b = backend
    output, _, facts = CASES["CV"]
    result = _evaluate(b, "CV", {
        output: facts(b),
        "valencian_language_donations_deduction": dict(donation_amount=b.money(1_000_000)),
    }, base=2_700_000, savings=150_000, filing_mode=_individual(b))
    assert [e.value_cents for e in result.deduction_evidence] == [30_000, 212_500]
    assert int(result.regional_net_tax_liability) == max(int(result.regional_gross_tax) - 242_500, 0)
    with pytest.raises(ValueError, match="filing_mode"):
        _evaluate(b, "CV", {output: facts(b)})
    with pytest.raises(ValueError, match="sustituir"):
        _evaluate(b, "CV", {output: {**facts(b), "general_income_limit_met": b.boolean(True)}},
                  filing_mode=_individual(b))


@pytest.mark.parametrize(("code", "output", "field"), [
    ("AR", "ecological_and_research_donations_deduction", "donations_to_eligible_entities"),
    ("IB", "catalan_language_donations_deduction", "donations_amount"),
    ("CM", "research_donations_deduction", "donations_amount"),
    ("CT", "language_donations_deduction", "donations_to_catalan_language_entities"),
])
def test_donativos_sobre_cuota_integra_de_la_cadena(backend, code, output, field):
    b = backend
    facts = {field: b.money(1_000_000)}
    if code == "IB":
        facts["requirements_met"] = b.boolean(True)
    result = _evaluate(b, code, {output: facts}, savings=200_000)
    gross = int(result.regional_general_gross_tax) + int(result.regional_savings_gross_tax)
    cap = (gross + 5) // 10
    assert result.deduction_evidence[0].value_cents == cap
    assert int(result.regional_net_tax_liability) == gross - cap
    with pytest.raises(ValueError, match="sustituir"):
        _evaluate(b, code, {output: {**facts, "regional_gross_tax": b.money(0)}})


def test_no_admite_importes_bases_ni_duplicacion_de_hechos(backend):
    b = backend
    with pytest.raises(ValueError, match="sustituir"):
        _evaluate(b, "CM", {"development_cooperation_donations_deduction": {"general_taxable_base": b.money(0)}})
    with pytest.raises(ValueError, match="mapa"):
        _evaluate(b, "AN", {"birth_adoption_or_foster_deduction": [{}, {}]})
    with pytest.raises(b.ScopeError, match="desconocidas"):
        _evaluate(b, "AS", {"international_adoption_deduction": {"amount": b.money(100)}})
    with pytest.raises(ValueError, match="no conectadas para AN"):
        _evaluate(b, "AN", {"regional_deductions": {}})


def test_nacimientos_por_hijo_con_ordinal_y_reparto(backend):
    b = backend
    for code, output, children, expected in (
        ("IB", "birth_deduction", [dict(
            **_income(b), newborn_child_order=b.integer(i), both_parents_entitled_and_separate_filing=b.boolean(True),
            large_family_or_single_parent_category=b.boolean(False), regional_birth_public_aid_received=b.boolean(False),
        ) for i in (1, 2)], [45_000, 60_000]),
        ("IB", "adoption_deduction", [dict(
            **_income(b), adopted_child_order=b.integer(i), taxpayers_sharing_deduction=b.integer(2),
            large_family_or_single_parent_category=b.boolean(False), regional_birth_public_aid_received=b.boolean(False),
        ) for i in (1, 2)], [45_000, 60_000]),
        ("MC", "birth_or_adoption_deduction", [dict(
            **_income(b), child_birth_order=b.integer(i), taxpayers_sharing_deduction=b.integer(2),
        ) for i in (1, 2)], [5_000, 10_000]),
        ("CV", "birth_or_adoption_deduction", [dict(
            periods_since_birth_or_adoption=b.integer(0), child_position_among_qualifying_children=b.integer(i),
            taxpayers_sharing_deduction=b.integer(2),
        ) for i in (1, 2)], [30_000, 37_500]),
    ):
        result = _evaluate(b, code, {output: children}, filing_mode=_individual(b))
        assert [e.value_cents for e in result.deduction_evidence] == expected
        before = _evaluate(b, code)
        assert int(before.regional_net_tax_liability) - int(result.regional_net_tax_liability) == sum(expected)
