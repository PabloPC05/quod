"""Regresión de los cierres de 2025 sin deducciones autonómicas."""

import pytest

import vertical_catala as vc
from vertical_irpf_2025 import evaluate_irpf_2025

pytestmark = pytest.mark.synthetic_non_decisional


@pytest.mark.parametrize("backend", ["python", "c"])
@pytest.mark.parametrize(("region", "module", "scope"), [
    ("MD", "Madrid_regional_settlement_2025", "MadridRegionalSettlement2025"),
    ("GA", "Galicia_tax_liability_2025", "GaliciaTaxLiability2025"),
])
def test_cuotas_sin_deducciones_coinciden_con_el_cierre_del_ejercicio(backend, region, module, scope):
    boxes = evaluate_irpf_2025({
        "region": region, "gross_employment_cents": 3_000_000, "savings_income_cents": 120_000,
    }, backend=backend)
    settlement = vc.run(
        module, scope, "ccaa_2025",
        general_taxable_base=vc.money(boxes["0505"]),
        savings_taxable_base=vc.money(boxes["0510"]),
        regional_personal_and_family_allowance=vc.money(boxes["0520"]),
        article_68_2_to_68_5_deductions=vc.money(0),
        regional_deductions=vc.array([]),
    )
    assert boxes["0546"] == int(settlement.regional_gross_tax)
    assert boxes["0571"] == int(settlement.regional_net_tax_liability)
