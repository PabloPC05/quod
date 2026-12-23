"""Cobertura de enrutamiento territorial sobre los scopes auditados de Catala."""

from __future__ import annotations

from dataclasses import replace

import pytest

import bridge
import irpf_ccaa
import vertical_facts as facts
import vertical_irpf as irpf
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional, requires_backend]


TERRITORIES = ("AN", "AR", "AS", "CN", "CB", "CM", "CL", "CT", "EX", "GA", "MD", "MC")


@pytest.mark.parametrize("residence", TERRITORIES)
def test_cada_comunidad_ejecuta_su_cierre_y_tiene_paridad_python_c(synthetic_case, residence):
    case = replace(synthetic_case, person=replace(synthetic_case.person, residence=residence))
    python_result = irpf.assess(case)
    c_result = bridge.evaluate(case)

    assert python_result.value("regional_net_tax_liability") is not None
    assert c_result.value("regional_net_tax_liability") == python_result.value("regional_net_tax_liability")
    assert c_result.value("modelo100_final_tax_due") == python_result.value("modelo100_final_tax_due")
    assert f"({residence})" in " ".join(python_result.notes)
    assert c_result.terms[1].evidence[0].backend == "c"


@pytest.mark.parametrize("residence", ("PV", "NC", "CV", "LR", "IB", "", "comun"))
def test_territorios_sin_cierre_publican_fuera_de_alcance(synthetic_case, residence):
    case = replace(synthetic_case, person=replace(synthetic_case.person, residence=residence))
    with pytest.raises(irpf.FactsIncomplete, match="no se emite cuota"):
        irpf.assess(case)


def test_registro_incluye_las_doce_ccaa_auditadas():
    assert irpf_ccaa.supported_residences() == TERRITORIES
    assert len(irpf_ccaa.ROUTES) == 12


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

