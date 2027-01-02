"""Cobertura de enrutamiento territorial sobre los scopes auditados de Catala."""

from __future__ import annotations

from dataclasses import replace
from datetime import date

import pytest

import bridge
import irpf_ccaa
import vertical_facts as facts
import vertical_irpf as irpf
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional, requires_backend]


TERRITORIES = ("AN", "AR", "AS", "CN", "CB", "CM", "CL", "CT", "EX", "GA", "MD", "MC", "CV", "IB", "LR")


@pytest.mark.parametrize("residence", TERRITORIES)
def test_cada_comunidad_ejecuta_su_cierre_y_tiene_paridad_python_c(synthetic_case, residence):
    case = replace(synthetic_case, person=replace(synthetic_case.person, residence=residence))
    python_result = irpf.assess(case)
    python_repeat = irpf.assess(case)
    c_result = bridge.evaluate(case)
    c_repeat = bridge.evaluate(case)

    assert python_result.value("regional_net_tax_liability") is not None
    assert python_repeat.value("regional_net_tax_liability") == python_result.value("regional_net_tax_liability")
    assert c_result.value("regional_net_tax_liability") == python_result.value("regional_net_tax_liability")
    assert c_repeat.value("regional_net_tax_liability") == c_result.value("regional_net_tax_liability")
    assert c_result.value("modelo100_final_tax_due") == python_result.value("modelo100_final_tax_due")
    assert f"({residence})" in " ".join(python_result.notes)
    assert c_result.terms[1].evidence[0].backend == "c"


@pytest.mark.parametrize("residence", ("PV", "NC", "", "comun"))
def test_territorios_sin_cierre_publican_fuera_de_alcance(synthetic_case, residence):
    case = replace(synthetic_case, person=replace(synthetic_case.person, residence=residence))
    with pytest.raises(irpf.FactsIncomplete, match="no se emite cuota"):
        irpf.assess(case)


def test_registro_incluye_las_quince_ccaa_auditadas():
    assert set(irpf_ccaa.supported_residences()) == set(TERRITORIES)
    assert len(irpf_ccaa.ROUTES) == 15


def test_comparacion_modalidades_matrimonio_paridad_python_c(synthetic_case):
    primary = replace(
        synthetic_case,
        transmission=None,
        collections=None,
        person=replace(synthetic_case.person, id="declarante_a", residence="CV"),
        compensation=replace(synthetic_case.compensation, gross_cents=8_000_000, withholding_cents=0),
    )
    spouse = replace(
        primary,
        person=replace(primary.person, id="declarante_b"),
        compensation=replace(primary.compensation, gross_cents=0, withholding_cents=0),
    )
    python_result = irpf.compare_filing_options(primary, spouse)
    c_result = irpf.compare_filing_options(primary, spouse, backend=bridge)

    assert python_result.recommended_modality == "joint"
    assert python_result.savings_cents > 0
    assert (c_result.individual_total_cents, c_result.joint_total_cents, c_result.savings_cents) == (
        python_result.individual_total_cents, python_result.joint_total_cents, python_result.savings_cents
    )


def test_comparacion_modalidades_individual_ventaja_por_progresividad_python_c(synthetic_case):
    primary = replace(
        synthetic_case,
        transmission=None,
        collections=None,
        person=replace(synthetic_case.person, id="declarante_a", residence="CV"),
        compensation=replace(synthetic_case.compensation, gross_cents=5_000_000, withholding_cents=0),
    )
    spouse = replace(
        primary,
        person=replace(primary.person, id="declarante_b"),
        compensation=replace(primary.compensation, gross_cents=5_000_000, withholding_cents=0),
    )
    python_result = irpf.compare_filing_options(primary, spouse)
    c_result = irpf.compare_filing_options(primary, spouse, backend=bridge)

    assert python_result.recommended_modality == "individual"
    assert python_result.savings_cents > 0
    assert (c_result.individual_total_cents, c_result.joint_total_cents, c_result.savings_cents) == (
        python_result.individual_total_cents, python_result.joint_total_cents, python_result.savings_cents
    )


def test_rentas_reducciones_y_deducciones_particulares_en_python_y_c(synthetic_case):
    case = replace(
        synthetic_case,
        rental_gross_cents=1_200_000,
        rental_financing_and_repair_cents=100_000,
        rental_taxes_and_charges_cents=25_000,
        rental_is_dwelling=True,
        imputed_estate_is_urban=True,
        imputed_estate_cadastral_value_cents=8_000_000,
        imputed_estate_cadastral_value_notified=True,
        imputed_estate_days=365,
        prevision_social_reduction_cents=50_000,
        primary_residence_transitional_amount_cents=100_000,
        primary_residence_transitional_rate="0.15",
        transitional_home_eligible=True,
        transitional_deduction_practiced_before_2013=True,
        # ADR 085: datos de la comprobación patrimonial con valores que no limitan
        # (aumento de 1 M€ frente a 1.000 € satisfechos); ejercitan el paso de las
        # entradas opcionales por la ruta sin cambiar ningún valor esperado.
        primary_residence_transitional_patrimony_start_cents=0,
        primary_residence_transitional_patrimony_end_cents=100_000_000,
        primary_residence_transitional_interest_and_financing_expenses_cents=0,
        donations_base_cents=50_000,
        donations_effective_rate="0.4",
        donations_to_foundations_cents=10_000,
        political_party_contributions_cents=2_000,
        primary_residence_reinvestment_exemption_cents=5_000,
        filing_mode="Joint",
        family_unit_modality="SpousesModality",
    )
    python_result = irpf.assess(case)
    c_result = bridge.evaluate(case)
    for name in (
        "net_real_estate_income",
        "imputed_real_estate_income",
        "savings_capital_gain_or_loss",
        "joint_filing_reduction",
        "donations_deduction",
        "primary_residence_transitional_deduction",
        "modelo100_final_tax_due",
    ):
        assert python_result.value(name) is not None, name
        assert c_result.value(name) == python_result.value(name), name
    assert python_result.value("net_real_estate_income") > 0
    assert python_result.value("imputed_real_estate_income") > 0
    assert python_result.value("donations_deduction") > 0
    assert python_result.value("primary_residence_transitional_deduction") > 0
    assert python_result.value("joint_filing_reduction") > 0


def test_minimos_descendientes_ascendientes_y_discapacidad_paridad_python_c(synthetic_case):
    case = replace(
        synthetic_case,
        descendants=(facts.DescendantFacts(
            date(2020, 1, 1), disability_level="AtLeast65",
            requires_assistance_or_reduced_mobility=True, taxpayers_sharing_minimum=2,
        ),),
        ascendants=(facts.AscendantFacts(
            date(1940, 1, 1), disability_level="Between33And65",
            taxpayers_sharing_minimum=2,
        ),),
        disability_level="Between33And65",
        disability_requires_assistance_or_reduced_mobility=True,
    )
    python_result = irpf.assess(case)
    c_result = bridge.evaluate(case)
    assert python_result.value("state_personal_and_family_allowance") == 2_152_500
    assert c_result.value("state_personal_and_family_allowance") == python_result.value("state_personal_and_family_allowance")
    assert c_result.value("modelo100_final_tax_due") == python_result.value("modelo100_final_tax_due")


@pytest.mark.parametrize("periods, expected_cents", [
    (None, 200_000),  # sin revisión catastral colectiva consta: 2 % general del art. 85.1
    (10, 110_000),    # art. 85.1, párrafo segundo: período corriente y diez anteriores
    (11, 110_000),    # DA 55.ª: en vigor en 2015 (2026 - 11), a partir del 1-1-2012
    (14, 110_000),    # DA 55.ª, frontera: en vigor desde el 1-1-2012 (2026 - 2012)
    (15, 200_000),    # en vigor en 2011, anterior al 1-1-2012: 2 % general
])
def test_imputacion_da55_periodos_desde_valoracion_colectiva_python_y_c(synthetic_case, periods, expected_cents):
    # Valor catastral de 100.000,00 € a disposición todo el ejercicio 2026 (365/365):
    # 2 % = 2.000,00 € (200_000 céntimos) y 1,1 % = 1.100,00 € (110_000 céntimos).
    case = replace(
        synthetic_case,
        imputed_estate_is_urban=True,
        imputed_estate_cadastral_value_cents=10_000_000,
        imputed_estate_cadastral_value_notified=True,
        imputed_estate_days=365,
        imputed_estate_periods_since_collective_valuation_in_force=periods,
    )
    python_result = irpf.assess(case)
    c_result = bridge.evaluate(case)
    assert python_result.value("imputed_real_estate_income") == expected_cents
    assert c_result.value("imputed_real_estate_income") == expected_cents

