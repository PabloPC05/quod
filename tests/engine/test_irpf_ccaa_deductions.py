"""Deducciones autonómicas de 2026 con los dos backends Catala reales."""

import hashlib
from pathlib import Path

import pytest

import bridge
import irpf_ccaa
import vertical_catala as vc

pytestmark = pytest.mark.synthetic_non_decisional
ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(params=[vc, bridge], ids=["python", "c"])
def catala(request):
    yield request.param
    if request.param is bridge:
        bridge.free()


def _evaluate(b, code, deductions=None, *, income=None, base=2_200_000, savings=0, article68=0):
    return irpf_ccaa.evaluate(
        code, general_taxable_base=b.money(base), savings_taxable_base=b.money(savings),
        state_personal_and_family_allowance=b.money(555_000),
        article_68_2_to_68_5_deductions=b.money(article68),
        regional_deductions=deductions, madrid_income=income, backend=b,
    )[1]


def _enum(b, name, label):
    return b.enum(getattr(b.module("Fiscal_types", irpf_ccaa.CCAA), name), label)


def _records(b, module, name, **fields):
    if b is bridge:
        item = b.structure(module, name, irpf_ccaa.CCAA, **fields)
    else:
        item = getattr(b.module(module, irpf_ccaa.CCAA), name)(**fields)
    return b.array([item])


def _income(b, individual=2_200_000, family=4_000_000):
    return dict(
        general_tax_base=b.money(individual), savings_tax_base=b.money(0),
        family_unit_tax_bases_sum=b.money(family), family_unit_members=b.integer(2),
        filing_mode=_enum(b, "FilingMode", "Individual"),
    )


def _check(result, b, expected):
    assert [(e.output, e.value_cents) for e in result.deduction_evidence] == list(expected.items())
    for e in result.deduction_evidence:
        assert e.backend == b.BACKEND
        assert e.coverage_state == "auditado"
        assert e.module_sha256 == hashlib.sha256((ROOT / e.module).read_bytes()).hexdigest()
        assert e.module.startswith("src/ccaa/2026/")
        assert e.scope and e.reference.endswith(f".{e.scope}.{e.output}")


@pytest.mark.parametrize(("individual", "family", "rent", "birth"), [
    (2_641_422, 6_186_000, 123_720, 72_170),
    (2_641_423, 6_186_000, 0, 72_170),
    (3_093_000, 6_186_000, 0, 72_170),
    (3_093_001, 6_186_000, 0, 0),
    (2_641_422, 6_186_001, 0, 0),
])
def test_madrid_limites_de_renta_acumulacion_y_articulo_68(catala, individual, family, rent, birth):
    b = catala
    facts = {
        "primary_residence_lease_deduction": dict(taxpayer_age=b.integer(35), rent_amounts_paid=b.money(800_000)),
        "birth_or_adoption_deduction": dict(
            children_count=b.integer(1), multiple_birth_or_adoption=b.boolean(False),
            first_period=b.boolean(True), lives_with_both_parents=b.boolean(False),
            taxpayers_sharing_deduction=b.integer(1),
        ),
    }
    result = _evaluate(b, "MD", facts, income=_income(b, individual, family), base=individual, article68=20_000)
    _check(result, b, {"primary_residence_lease_deduction": rent, "birth_or_adoption_deduction": birth})
    lease, child = result.deduction_evidence
    assert lease.module == "src/ccaa/2026/madrid/madrid_housing_lease_deductions.catala_en.md"
    assert lease.scope == "MadridPrimaryResidenceLeaseDeduction"
    assert child.scope == "MadridBirthOrAdoptionDeduction"
    assert int(result.regional_net_tax_liability) == int(result.regional_gross_tax) - 10_000 - rent - birth


def test_madrid_educacion_cuidados_y_tope_de_donativos_sobre_base_liquidable(catala):
    b = catala
    students = _records(
        b, "Madrid_education_deductions", "MadridStudentEducationExpenses",
        schooling_and_languages_amount=b.money(100_000), school_uniform_amount=b.money(10_000),
        first_cycle_infant_education=b.boolean(False), grants_covering_expenses=b.money(0),
        taxpayers_sharing_deduction=b.integer(1),
    )
    facts = {
        "education_expenses_deduction": dict(students=students),
        "household_employee_contributions_deduction": dict(
            household_employee_contributions=b.money(200_000), large_family_titleholder=b.boolean(False),
        ),
        "ascendants_care_deduction": dict(entitled_ascendants_count=b.integer(1), taxpayers_sharing_deduction=b.integer(2)),
        "donations_deduction": dict(donations_to_foundations=b.money(300_000), donations_to_sports_clubs=b.money(100_000)),
    }
    result = _evaluate(b, "MD", facts, income=_income(b, 2_500_000), savings=100_000)
    _check(result, b, {
        "education_expenses_deduction": 15_500, "household_employee_contributions_deduction": 46_395,
        "ascendants_care_deduction": 25_775, "donations_deduction": 34_500,
    })
    assert int(result.regional_net_tax_liability) == int(result.regional_gross_tax) - 122_170


def test_madrid_inversion_con_tope_y_suelo_de_cuota(catala):
    b = catala
    investments = _records(
        b, "Madrid_investment_deductions", "MadridEntityInvestment", investment_amount=b.money(3_000_000),
        university_or_research_entity=b.boolean(False), requirements_met=b.boolean(True),
    )
    result = _evaluate(b, "MD", {"new_entity_investment_deduction": dict(investments=investments)})
    _check(result, b, {"new_entity_investment_deduction": 927_900})
    assert int(result.regional_net_tax_liability) == 0


@pytest.mark.parametrize(("income", "deposit", "rent", "care"), [
    (2_200_000, True, 30_000, 40_000), (2_200_001, True, 0, 0), (2_200_000, False, 0, 40_000),
])
def test_galicia_alquiler_y_cuidado_de_hijos(catala, income, deposit, rent, care):
    b = catala
    individual = _enum(b, "FilingMode", "Individual")
    facts = {
        "primary_residence_rent_deduction": dict(
            rent_deduction_base=b.money(600_000), minor_children_count=b.integer(1),
            taxpayer_birth_date=b.date(1991, 1, 1), accrual_date=b.date(2026, 12, 31),
            lease_contract_date=b.date(2024, 1, 1), deposit_or_denunciation_evidence=b.boolean(deposit),
            tax_base_before_minimum_reductions=b.money(income), tenant_disability_level=_enum(b, "DisabilityLevel", "None"),
            filing_mode=individual, taxpayers_sharing_deduction=b.integer(1),
        ),
        "childcare_deduction": dict(
            childcare_deduction_base=b.money(200_000), children_aged_three_or_less=b.integer(1),
            both_parents_registered_in_social_security=b.boolean(True),
            household_employee_registered_in_social_security=b.boolean(True),
            tax_base_minus_personal_and_family_allowance=b.money(income), filing_mode=individual,
            taxpayers_sharing_deduction=b.integer(1),
        ),
    }
    result = _evaluate(b, "GA", facts, article68=10_000)
    _check(result, b, {"primary_residence_rent_deduction": rent, "childcare_deduction": care})
    gross = int(result.regional_general_gross_tax) + int(result.regional_savings_gross_tax)
    assert int(result.regional_net_tax_liability) == gross - 5_000 - rent - care


def test_galicia_nacimiento_por_hijo_y_suelo_de_cuota(catala):
    b = catala
    children = [dict(
        periods_since_birth_or_adoption=b.integer(0), multiple_birth=b.boolean(True),
        child_position_among_qualifying_children=b.integer(position),
        tax_base_minus_personal_and_family_allowance=b.money(2_200_000),
        municipality_population=b.integer(30_000), municipality_from_merger_or_incorporation=b.boolean(False),
        taxpayers_sharing_deduction=b.integer(1), child_disability_level=_enum(b, "DisabilityLevel", "None"),
    ) for position in (1, 2)]
    result = _evaluate(b, "GA", {"birth_or_adoption_deduction": children}, base=1_500_000)
    assert [(e.scope, e.value_cents) for e in result.deduction_evidence] == [
        ("GaliciaBirthOrAdoptionDeduction", 36_000), ("GaliciaBirthOrAdoptionDeduction", 120_000),
    ]
    assert int(result.regional_net_tax_liability) == 0


@pytest.mark.parametrize(("periods", "population", "income", "expected"), [
    (0, 4_000, 2_000_000, 43_200),
    (1, 4_000, 2_000_000, 43_200),
    (1, 4_000, 2_500_000, 36_000),
    (1, 20_000, 2_500_000, 30_000),
])
def test_galicia_incremento_municipal_por_nacimiento(catala, periods, population, income, expected):
    b = catala
    result = b.run(
        "Galicia_birth_deduction", "GaliciaBirthOrAdoptionDeduction", irpf_ccaa.CCAA,
        periods_since_birth_or_adoption=b.integer(periods), multiple_birth=b.boolean(False),
        child_position_among_qualifying_children=b.integer(1),
        tax_base_minus_personal_and_family_allowance=b.money(income),
        municipality_population=b.integer(population), municipality_from_merger_or_incorporation=b.boolean(False),
        taxpayers_sharing_deduction=b.integer(1), child_disability_level=_enum(b, "DisabilityLevel", "None"),
    )
    assert int(result.birth_or_adoption_deduction) == expected


def test_galicia_familia_numerosa_de_tres_hijos(catala):
    b = catala
    result = b.run(
        "Galicia_family_deductions", "GaliciaChildrenFamilyDeduction", irpf_ccaa.CCAA,
        descendants_generating_allowance=b.integer(3), large_family_title=b.boolean(True),
        large_family_special_category=b.boolean(False), qualifying_children_count=b.integer(3),
        taxpayer_or_descendant_disability_at_least_65=b.boolean(False), taxpayers_sharing_deduction=b.integer(1),
    )
    assert int(result.large_family_deduction) == 50_000


def test_galicia_material_escolar_mayores_y_tope_donativos_en_cuota_integra(catala):
    b = catala
    descendants = _records(
        b, "Galicia_school_materials_deduction", "GaliciaSchoolMaterialsExpense",
        deductible_expense=b.money(100_000), public_scholarship_for_same_school_year=b.boolean(False),
    )
    facts = {
        "school_materials_deduction": dict(
            descendants=descendants, family_income=b.money(4_000_000), computable_family_members=b.decimal("2"),
        ),
        "disabled_senior_assistance_deduction": dict(
            taxpayer_birth_date=b.date(1958, 1, 1), accrual_date=b.date(2026, 12, 31),
            taxpayer_disability_level=_enum(b, "DisabilityLevel", "AtLeast65"),
            requires_assistance_or_reduced_mobility=b.boolean(True), third_party_assistance_deduction_base=b.money(900_000),
            tax_base_minus_personal_and_family_allowance=b.money(2_200_000),
            filing_mode=_enum(b, "FilingMode", "Individual"), public_or_concerted_residence_user=b.boolean(False),
        ),
        "research_donations_deduction": dict(donation_deduction_base=b.money(2_000_000)),
    }
    result = _evaluate(b, "GA", facts, savings=120_000)
    gross = int(result.regional_general_gross_tax) + int(result.regional_savings_gross_tax)
    cap = (gross + 5) // 10
    _check(result, b, {
        "school_materials_deduction": 10_500, "disabled_senior_assistance_deduction": 60_000,
        "research_donations_deduction": cap,
    })
    donation = result.deduction_evidence[-1]
    assert donation.module == "src/ccaa/2026/galicia/galicia_donations_and_agrarian_deductions.catala_en.md"
    assert donation.scope == "GaliciaResearchDonationsDeduction"
    assert int(result.regional_net_tax_liability) == gross - 70_500 - cap


@pytest.mark.parametrize(("eligible", "amount"), [(True, 45_000), (False, 0)])
def test_galicia_inversion_en_entidad_innovadora(catala, eligible, amount):
    b = catala
    facts = {"new_company_investment_deduction": dict(
        investment_deduction_base=b.money(100_000), participation_and_entity_requirements_met=b.boolean(eligible),
        innovative_technology_or_university_entity=b.boolean(True),
    )}
    _check(_evaluate(b, "GA", facts), b, {"new_company_investment_deduction": amount})


@pytest.mark.parametrize("code", ["AN", "GA", "MD"])
def test_sin_hechos_conserva_el_cierre_y_rechaza_peticiones_no_conectadas(catala, code):
    b = catala
    assert int(_evaluate(b, code).regional_net_tax_liability) == int(_evaluate(b, code, {}).regional_net_tax_liability)
    with pytest.raises(ValueError, match=code):
        _evaluate(b, code, {"desconocida": {}})


def test_no_se_pueden_sustituir_los_limites_ni_la_cuota(catala):
    b = catala
    with pytest.raises(ValueError, match="madrid_income"):
        _evaluate(b, "MD", {"birth_or_adoption_deduction": {"article_4_income_limit_met": b.boolean(True)}})
    with pytest.raises(ValueError, match="sustituir"):
        _evaluate(b, "GA", {"research_donations_deduction": {"regional_gross_tax": b.money(1_000_000)}})


def test_madrid_estudios_y_adopcion_internacional(catala):
    b = catala
    loans = _records(
        b, "Madrid_studies_deductions", "MadridStudyLoan",
        interest_paid=b.money(12_345), granted_by_credit_entity=b.boolean(True),
    )
    result = _evaluate(b, "MD", {
        "young_studies_deduction": dict(
            taxpayer_age=b.integer(29), registration_fees_paid=b.money(90_000),
            social_security_registered_days=b.integer(300), full_course_enrolled=b.boolean(True),
        ),
        "studies_loan_interest_deduction": dict(study_loans=loans),
        "international_adoption_deduction": dict(
            adopted_children_count=b.integer(1), lives_with_both_adoptive_parents=b.boolean(False),
            taxpayers_sharing_deduction=b.integer(1),
        ),
        "birth_or_adoption_housing_deduction": dict(acquisition_price=b.money(10_000_000)),
    }, income=_income(b))
    _check(result, b, {
        "young_studies_deduction": 40_000, "studies_loan_interest_deduction": 12_345,
        "international_adoption_deduction": 72_170, "birth_or_adoption_housing_deduction": 100_000,
    })


def test_madrid_acogimiento_de_menores_y_mayores(catala):
    b = catala
    minor = _records(
        b, "Madrid_foster_care_deductions", "MadridFosteredMinor",
        foster_care_days=b.integer(184), adopted_during_period=b.boolean(False),
        taxpayers_sharing_deduction=b.integer(1),
    )
    senior = _records(
        b, "Madrid_foster_care_deductions", "MadridFosteredPerson",
        age=b.integer(65), disability_level=_enum(b, "DisabilityLevel", "None"),
        foster_care_days=b.integer(184), received_regional_grants=b.boolean(False),
        relationship_degree=b.integer(0), taxpayers_sharing_deduction=b.integer(1),
    )
    result = _evaluate(b, "MD", {
        "family_foster_care_deduction": dict(fostered_minors=minor),
        "unpaid_elderly_foster_care_deduction": dict(fostered_persons=senior),
    }, income=_income(b))
    _check(result, b, {"family_foster_care_deduction": 61_860, "unpaid_elderly_foster_care_deduction": 154_650})


def test_galicia_acogimiento_y_financiacion_sin_duplicar_inversion(catala):
    b = catala
    investment = dict(
        investment_deduction_base=b.money(100_000), participation_and_entity_requirements_met=b.boolean(True),
        innovative_technology_or_university_entity=b.boolean(False),
    )
    facts = {
        "foster_care_deduction": dict(
            fostered_minors_count=b.integer(2), preadoptive_fostered_minors_adopted_in_period=b.integer(1),
            taxpayers_sharing_deduction=b.integer(2),
        ),
        "new_company_financing_deduction": dict(**investment, loaned_or_guaranteed_deduction_base=b.money(200_000)),
    }
    _check(_evaluate(b, "GA", facts), b, {"foster_care_deduction": 15_000, "new_company_financing_deduction": 90_000})
    with pytest.raises(ValueError, match="inversión o financiación"):
        _evaluate(b, "GA", {**facts, "new_company_investment_deduction": investment})
