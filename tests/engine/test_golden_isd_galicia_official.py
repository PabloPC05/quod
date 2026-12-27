"""Modelo 651 de Galicia hasta la casilla 32. Los esperados se fijan fuera de Catala.

Las instrucciones de ATRIGA publican las tablas y dos bases de ejemplo. Las cuotas
calculadas desde ellas no equivalen a liquidaciones certificadas por la Administración.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

import pytest

import vertical_catala as vc

ROOT = Path(__file__).resolve().parents[2]
GOLDEN = ROOT / "tests/golden_aeat/isd_galicia_official/donaciones_2026.json"
DATA = json.loads(GOLDEN.read_text(encoding="utf-8"))
ISD = "isd_2026"
CCAA = "ccaa_2026"
REDUCTIONS = "Galicia_isd_home_and_family_business_reductions"
MULTIPLIER = "Galicia_isd_multiplier_coefficient"


def test_golden_sources():
    manifest = json.loads((ROOT / "sources/MANIFEST.json").read_text(encoding="utf-8"))
    norms = {n["id"]: n for n in manifest["norms"] if n.get("tax_year") == DATA["tax_year"]}
    assert DATA["sources"].keys() == {"ISD_29_1987", "CCAA_GALICIA"}
    for name, source in DATA["sources"].items():
        norm = norms[name]
        digest = hashlib.sha256((ROOT / norm["local_path"]).read_bytes()).hexdigest()
        assert digest == norm["sha256"] == source["sha256"]
    assert len({case["id"] for case in DATA["cases"]}) == len(DATA["cases"]) >= 23

    # En los límites de tramo se pueden cotejar dos casillas sin calcular la tarifa.
    lines = (ROOT / norms["CCAA_GALICIA"]["local_path"]).read_text(encoding="utf-8").splitlines()
    published = [case for case in DATA["cases"] if "tariff_source_line" in case]
    assert len({case["tariff_source_line"] for case in published}) >= 8
    for case in published:
        row = lines[case["tariff_source_line"] - 1].split("|")
        for field, cell in zip(("taxable_base_after_reductions", "gross_tax"), row[1:3], strict=True):
            euros = Decimal(cell.strip().replace(".", "").replace(",", "."))
            assert euros * 100 == case["expected"][field], (case["id"], field)


@pytest.fixture(scope="module")
def compiled():
    # El puente de tipos de vertical_catala carga el runtime a través de lirpf_2026.
    packages = ("lirpf_2026", ISD, CCAA)
    if not all(vc.available(package) for package in packages):
        subprocess.run(["scripts/clerk_slot.sh", "clerk", "build", *packages], cwd=ROOT, check=True)


def _reduction(inputs):
    kind = inputs.get("reduction")
    if kind is None:
        return None

    rules = vc.run(
        "Galicia_isd_donation_reduction_rules", "GaliciaIsdDonationReductionRules", CCAA,
        state_reduction_based_on_asset_nature=vc.boolean(False),
        reduction_requested_by_taxpayer=vc.boolean(True),
        asset_or_right_value=vc.money(inputs["asset_value"]),
        charges_and_encumbrances_amount=vc.money(0),
        proportional_deductible_debts_amount=vc.money(0),
    )
    assert rules.regional_reductions_available
    assert int(rules.reduction_base) == inputs["asset_value"]
    if kind == "first_home":
        result = vc.run(
            REDUCTIONS, "GaliciaIsdFirstHomeDonationReduction", CCAA,
            donation_amount=rules.reduction_base,
            previous_donations_to_same_donee_amount=vc.money(0),
            donee_completed_age=vc.integer(34),
            donee_is_gender_violence_victim=vc.boolean(False),
            home_is_donee_first_habitational_home=vc.boolean(True),
            donee_owns_another_home=vc.boolean(False),
            donee_income_tax_base_minus_allowance=vc.money(3_000_000),
            donation_formalized_in_public_deed=vc.boolean(inputs["public_deed"]),
            purpose_declaration_simultaneous_with_donation=vc.boolean(True),
            first_donation_date=vc.date(2026, 4, 15),
            home_acquisition_date=vc.option(vc.date(2026, 10, 15)),
            home_located_in_galicia=vc.boolean(True),
            donation_paid_pending_price_or_third_party_financing=vc.boolean(False),
        )
        assert bool(result.first_home_donation_reduction_applies) == (
            int(result.first_home_donation_reduction) > 0
        )
        return result.first_home_donation_reduction

    assert kind == "family_business"
    result = vc.run(
        REDUCTIONS, "GaliciaIsdFamilyBusinessReduction", CCAA,
        donated_business_acquisition_value=rules.reduction_base,
        donor_completed_age=vc.integer(65),
        donor_permanent_absolute_or_greater_disability=vc.boolean(False),
        donor_ceased_director_functions_within_one_year=vc.boolean(True),
        management_centre_or_tax_domicile_in_galicia=vc.boolean(True),
        management_centre_kept_five_years=vc.boolean(True),
        assets_covered_by_wealth_tax_business_exemption=vc.boolean(True),
        donee_relationship_within_allowed_degrees=vc.boolean(True),
        donee_keeps_assets_and_exemption_five_years=vc.boolean(True),
        business_activity_period_over_two_years=vc.boolean(True),
    )
    assert result.family_business_reduction_applies
    return result.family_business_reduction


def _reductions(package, amount):
    # Cada paquete compilado define sus propias clases de estructura y enumeración.
    module = vc.module("Isd_donation_reductions", package)
    regional = []
    if amount is not None and int(amount) > 0:
        regional.append(module.IsdDonationReduction(
            reduction_amount=amount,
            reduction_origin=vc.enum(module.IsdReductionOrigin, "RegionalOwn"),
            replaced_state_reduction_amount=vc.option(None),
        ))
    return dict(
        regional_reductions_regulated=vc.boolean(True),
        regional_regulation_applicable=vc.boolean(True),
        state_reductions=vc.array([]),
        regional_reductions=vc.array(regional),
    )


def _assert_amounts(expected, **actual):
    for field, value in actual.items():
        assert value is not None, f"{field} ausente"
        delta = int(value) - expected[field]
        assert delta == 0, f"{field}: Catala {int(value)}, esperado {expected[field]}, Δ {delta} céntimos"


@pytest.mark.parametrize("case", DATA["cases"], ids=lambda case: case["id"])
def test_golden_isd_galicia(case, compiled):
    inputs, expected = case["inputs"], case["expected"]
    coefficient = Fraction(expected["multiplier_coefficient"])
    reduction = _reduction(inputs)
    if "reduction" in expected:
        _assert_amounts(expected, reduction=reduction)

    assets = dict(
        asset_value=vc.money(inputs["asset_value"]),
        deductible_charges=vc.money(0),
        deductible_debts=vc.money(0),
    )
    group = vc.module("Isd_state_tariff_and_tax", CCAA).IsdRelationshipGroup
    relationship = vc.enum(group, inputs["relationship_group"])
    deed = vc.boolean(inputs["public_deed"])
    wealth = vc.money(inputs["preexisting_wealth"])

    # Cadena desglosada. Cada módulo recibe la salida real del anterior.
    base = vc.run("Isd_donation_taxable_base", "IsdDonationTaxableBase", ISD, **assets)
    net = vc.run(
        "Isd_donation_reductions", "IsdDonationTaxableBaseReductions", ISD,
        taxable_base_before_reductions=base.taxable_base, **_reductions(ISD, reduction),
    )
    tariff = vc.run(
        "Galicia_isd_tariff", "GaliciaIsdTariff", CCAA,
        taxable_base=net.taxable_base, relationship_group=relationship,
        donation_formalized_in_public_deed=deed,
    )
    tax = vc.run(
        MULTIPLIER, "GaliciaIsdDonationTaxLiability", CCAA,
        gross_tax=tariff.gross_tax, relationship_group=relationship, preexisting_wealth=wealth,
    )
    _assert_amounts(
        expected, taxable_base=base.taxable_base, taxable_base_after_reductions=net.taxable_base,
        gross_tax=tariff.gross_tax, tax_liability=tax.tax_liability,
    )
    assert Fraction(tax.multiplier_coefficient) == coefficient

    # El adaptador resuelve por sí mismo la sujeción, la tarifa y el coeficiente.
    yes, no = vc.boolean(True), vc.boolean(False)
    result = vc.run(
        "Galicia_isd_ordinary_liquidation", "GaliciaIsdOrdinaryLiquidation", CCAA,
        liberality_proven=yes, donee_acceptance_proven=yes,
        merit_or_service_rendered_to_donor=no, service_constitutes_payable_debt=no,
        donee_bears_charge_below_value=no, onerous_consideration_paid=no,
        title_is_succession_or_life_insurance=no,
        assets_covered_by_article_20_6=vc.boolean(inputs.get("reduction") == "family_business"),
        recipient_is_legal_person=no, recipient_is_physical_person=yes,
        relationship_group=relationship, preexisting_wealth=wealth,
        regional_scale_approved=yes, regional_coefficients_approved=yes,
        real_obligation_to_contribute=no, real_estate_located_abroad=no,
        taxpayer_or_donor_not_resident=no, donation_formalized_in_public_deed=deed,
        **assets, **_reductions(CCAA, reduction),
    )
    assert result.liquidation_status.code.label == "Determined"
    assert result.transfer_nature.code.label == "LucrativeInterVivos"
    assert result.tariff_origin.value.code.label == "GaliciaRegionalTariff"
    _assert_amounts(
        expected, taxable_base=result.taxable_base.value,
        taxable_base_after_reductions=result.taxable_base_after_reductions.value,
        gross_tax=result.gross_tax.value, tax_liability=result.tax_liability.value,
    )
    assert Fraction(result.multiplier_coefficient.value) == coefficient
