"""Perfiles sintéticos para los dos targets de IRPF 2025, sin acceso a la AEAT."""

from datetime import date

import pytest

from vertical_irpf_2025 import evaluate_irpf_2025


pytestmark = pytest.mark.synthetic_non_decisional


@pytest.fixture(params=["python", "c"])
def calculate(request):
    return lambda **facts: evaluate_irpf_2025(facts, backend=request.param)


@pytest.mark.parametrize("lease, reduction", [
    ({}, 300_000),
    ({"contract_signed_before_2023_05_26": True}, 360_000),
    ({"rehabilitated_in_previous_two_years": True}, 360_000),
    ({"qualifying_social_housing_arrangement": True}, 420_000),
    ({"first_lease_in_tensioned_zone_with_young_tenant": True}, 420_000),
    ({"new_contract_by_same_lessor": True, "rent_reduction_percentage": "0.05"}, 300_000),
    ({"new_contract_by_same_lessor": True, "rent_reduction_percentage": "0.0501"}, 540_000),
    ({"net_income_self_assessed_before_verification": False}, 0),
])
def test_alquiler_gastos_amortizacion_y_reduccion(calculate, lease, reduction):
    result = calculate(
        residential_rent_cents=1_200_000, financing_expenses_cents=60_000, repair_expenses_cents=40_000,
        other_necessary_expenses_cents=50_000, non_state_taxes_and_charges_cents=45_000,
        third_party_personal_services_cents=5_000, doubtful_balances_cents=100_000,
        doubtful_balances_meet_requirements=True, claimed_amortization_cents=400_000,
        cadastral_value_excluding_land_cents=10_000_000, acquisition_cost_satisfied_cents=9_000_000, **lease,
    )
    assert result["0102"] == 1_200_000
    assert (result["0107"], result["0108"], result["0116"], result["0131"]) == (100_000, 0, 100_000, 300_000)
    assert (result["0149"], result["0150"]) == (600_000, reduction)
    assert result["0154"] == result["0156"] == result["0435"] == 600_000 - reduction


@pytest.mark.parametrize("costs, applied, pending", [
    (0, 0, 0), (99_999, 99_999, 0), (100_000, 100_000, 0), (100_001, 100_000, 1),
])
def test_limite_por_inmueble_sin_compensar_con_otro(calculate, costs, applied, pending):
    boxes = calculate(properties=[
        {"rent_cents": 100_000, "financing_and_repair_expenses_cents": costs, "other_necessary_expenses_cents": 100_000},
        {"rent_cents": 200_000},
    ])
    assert (boxes["0107"], boxes["0108"]) == (applied, pending)
    assert boxes["0150"] == 100_000
    assert boxes["0156"] == 100_000 - applied


@pytest.mark.parametrize("revised, days, share, expected", [
    (False, 365, "1", 200_000), (True, 365, "1", 110_000),
    (True, 73, "0.25", 5_500), (False, 100, "0.5", 27_397),
])
def test_imputacion(calculate, revised, days, share, expected):
    boxes = calculate(cadastral_value_cents=10_000_000, cadastral_value_revised=revised,
                      imputed_days=days, ownership_share=share)
    assert boxes["0089"] == boxes["0155"] == boxes["0435"] == expected
    assert boxes["0156"] == 0


def test_parentesco_y_periodos_de_uso_distintos(calculate):
    boxes = calculate(residential_rent_cents=10_000, rented_days=292, imputed_days=73,
                      cadastral_value_cents=10_000_000, tenant_is_relative_up_to_third_degree=True)
    assert boxes["0152"] == boxes["0156"] == 160_000
    assert boxes["0155"] == 40_000
    assert boxes["0435"] == 200_000


@pytest.mark.parametrize("row", [
    {"imputed_days": 366}, {"imputed_days": -1}, {"imputed_days": 200, "rented_days": 200, "rent_cents": 1},
    {"imputed_days": 1, "ownership_share": 0}, {"imputed_days": 1, "ownership_share": "1.01"},
])
def test_rechaza_dias_y_participaciones_incompatibles(calculate, row):
    with pytest.raises(ValueError):
        calculate(properties=[{"cadastral_value_cents": 1_000_000, **row}])


@pytest.mark.parametrize("modality, cohabits, amount, general, savings", [
    ("SpousesModality", False, 340_000, 100_000, 240_000),
    ("ParentAndChildrenModality", False, 215_000, 100_000, 115_000),
    ("ParentAndChildrenModality", True, 0, 0, 0),
])
def test_conjunta_y_remanente_en_ahorro(calculate, modality, cohabits, amount, general, savings):
    boxes = calculate(filing_mode="Joint", family_unit_modality=modality,
                      lives_with_parent_of_a_member_child=cohabits,
                      commercial_rent_cents=100_000, savings_income_cents=400_000)
    assert boxes["0461"] == boxes["joint_reduction_2025"] == amount
    assert (boxes["0491"], boxes["0506"]) == (general, savings)
    assert (boxes["0505"], boxes["0510"]) == (100_000 - general, 400_000 - savings)


@pytest.mark.parametrize("region, children, parents, disability", [
    ("MD", 847_884, 273_684, 1_931_887), ("GA", 823_900, 265_900, 1_877_400),
])
def test_minimos_familiares_y_filtro_estatal_previo(calculate, region, children, parents, disability):
    boxes = calculate(
        region=region, filing_mode="Joint", family_unit_modality="ParentAndChildrenModality",
        contributor_disability_level="Between33And65", gross_employment_cents=6_000_000,
        descendants=[
            {"birth_date": date(2004, 1, 1), "non_exempt_annual_income_cents": 800_001},
            {"birth_date": date(2010, 1, 1), "disability_level": "Between33And65"},
            {"birth_date": date(2023, 1, 1)},
        ],
        ascendants=[
            {"birth_date": date(1945, 1, 1), "disability_level": "AtLeast65"},
            {"birth_date": date(1950, 1, 1), "files_declaration": True, "declaration_income_cents": 180_001},
            {"birth_date": date(1940, 1, 1), "cohabitation_period_start": date(2025, 11, 1)},
        ],
    )
    assert (boxes["0513"], boxes["0515"], boxes["0517"]) == (790_000, 255_000, 1_800_000)
    assert (boxes["0514"], boxes["0516"], boxes["0518"]) == (children, parents, disability)
    assert boxes["0519"] == 3_400_000
    assert boxes["0520"] == boxes["0512"] + children + parents + disability
    assert boxes["0521"] == boxes["0519"] and boxes["0523"] == boxes["0520"]
    assert boxes["0019"] == 550_000


def test_prorrateo_y_asistencia(calculate):
    boxes = calculate(region="GA", descendants=[{
        "birth_date": date(2015, 1, 1), "taxpayers_sharing_minimum": 2,
        "disability_level": "Between33And65", "requires_assistance_or_reduced_mobility": True,
    }])
    assert (boxes["0513"], boxes["0514"], boxes["0517"], boxes["0518"]) == (120_000, 125_150, 300_000, 312_900)


def test_imputacion_sin_redondear_antes_la_participacion(calculate):
    boxes = calculate(cadastral_value_cents=10_000_001, imputed_days=274, ownership_share="0.5")
    assert boxes["0155"] == 75_069


def test_imputacion_cuenta_para_el_limite_del_articulo_20(calculate):
    common = {"gross_employment_cents": 1_400_000, "imputed_days": 365}
    at = calculate(**common, cadastral_value_cents=32_500_000)
    above = calculate(**common, cadastral_value_cents=32_500_050)
    assert (at["0155"], at["0023"]) == (650_000, 730_200)
    assert (above["0155"], above["0023"]) == (650_001, 0)


@pytest.mark.parametrize("claimed, expected", [
    (0, 0), (299_999, 299_999), (300_000, 300_000), (300_001, 300_000),
])
def test_limite_amortizacion_y_iva(calculate, claimed, expected):
    boxes = calculate(commercial_rent_cents=1_210_000, value_added_tax_or_igic_cents=210_000,
                      acquisition_cost_satisfied_cents=10_000_000, cadastral_value_excluding_land_cents=8_000_000,
                      claimed_amortization_cents=claimed)
    assert boxes["0102"] == 1_000_000
    assert boxes["0131"] == expected
    assert boxes["0153"] == boxes["0156"] == 1_000_000 - expected


def test_paridad_integra_de_ambos_targets():
    facts = {
        "region": "MD", "filing_mode": "Joint", "family_unit_modality": "SpousesModality",
        "gross_employment_cents": 4_500_000, "pension_contribution_cents": 100_000,
        "ascendants": [{"birth_date": date(1947, 3, 5), "taxpayers_sharing_minimum": 2}],
        "descendants": [{"birth_date": date(2024, 2, 1), "disability_level": "Between33And65"}],
        "properties": [
            {"rent_cents": 1_000_003, "claimed_amortization_cents": 100_001,
             "acquisition_cost_satisfied_cents": 9_000_000, "contract_signed_before_2023_05_26": True},
            {"cadastral_value_cents": 7_000_001, "imputed_days": 177, "ownership_share": "0.3333"},
        ],
    }
    python = evaluate_irpf_2025(facts, backend="python")
    c = evaluate_irpf_2025(facts, backend="c")
    assert python == {**c, "backend": "python"}
