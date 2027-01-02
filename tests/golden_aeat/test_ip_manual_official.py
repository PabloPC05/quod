"""Ejemplos del Manual de Patrimonio 2025 contra ip_2026, sin red ni simulador.

Solo se contrastan salidas publicadas. El JSON distingue cada enunciado de sus
resultados y documenta qué parte se puede ejecutar. Los ceros en vías ajenas al
supuesto (aval, convenio, familia, etc.) son entradas neutras del contrato.
"""

import fcntl
import json
import os
import subprocess
import sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "engine"))

import bridge
import vertical_catala as vc

MANUAL = json.loads((HERE / "ip_official/manual_patrimonio_cases.json").read_text(encoding="utf-8"))
CASES = MANUAL["cases"]
IP = "ip_2026"


def test_fuentes():
    assert MANUAL["target"] == IP
    assert set(CASES) == {"ahc", "beta", "aplazado", "reserva", "galicia", "toledo", "avila", "ceuta"}
    root = ("https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/"
            "manuales-practicos/patrimonio-2025/")
    for case in [*CASES.values(), *MANUAL["unmapped"]]:
        assert case["url"].startswith(root) and case["url"].endswith(".html")
        assert case["section"] and case["page"] > 0 and case["quote"]


@pytest.fixture(scope="module", autouse=True)
def build_ip():
    with Path(__file__).open() as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        slot = "scripts/clerk_slot.sh"
        subprocess.run([slot, "clerk", "build", IP], cwd=ROOT, check=True)
        subprocess.run(
            [slot, "make", "-C", "_target/c", f"CLERK_TARGETS=libcatala {IP}",
             f"LDFLAGS={os.environ.get('LDFLAGS', '')} -Wl,-rpath,{bridge.C_DIR}",
             "libcatala.so", f"{IP}.so"],
            cwd=ROOT, check=True,
        )


@pytest.fixture(params=["python", "c"])
def ip(request):
    if request.param == "python":
        # Los constructores de vc cargan también lirpf_2026. Basta el runtime de IP.
        vc.ensure(IP)
        import catala_runtime as rt

        yield SimpleNamespace(run=vc.run, money=rt.Money, boolean=rt.Bool,
                              integer=rt.Integer, decimal=rt.Decimal, array=rt.Array)
    else:
        bridge.ensure(IP)
        try:
            yield bridge
        finally:
            bridge.free()


def _number(text):
    return Decimal(text.replace(".", "").replace(",", "."))


def _cents(text):
    cents = _number(text) * 100
    assert cents == int(cents)
    return int(cents)


def _inputs(case):
    return {k: _cents(v) for k, v in CASES[case]["inputs"].items() if not k.endswith("_pct")}


def _check(case, result, *fields):
    """Mostrar todas las diferencias del scope, incluso si falla la primera."""
    expected = CASES[case]["expected"]
    errata = CASES[case].get("manual_erratum", {"differences": {}})["differences"]
    errors = []
    for field in fields:
        value = getattr(result, field)
        if type(expected[field]) is bool:
            assert value.value is expected[field], (case, field)
            continue
        actual = int(value)
        target = _cents(expected[field])
        # Una errata del Manual tiene una diferencia exacta y documentada, no una tolerancia.
        if actual - target != errata.get(field, 0):
            errors.append(f"{field} AEAT={target} Catala={actual} Δ={actual-target:+d} céntimos")
    assert not errors, CASES[case]["url"] + "\n" + "\n".join(errors)


def test_patrimonio_empresarial(ip):
    x = _inputs("ahc")
    result = ip.run(
        "Ip_business_and_shareholding_exemption", "IpBusinessAssetsExemption", IP,
        business_assets_value=ip.money(x["business_assets_value"]),
        activity_exercised_habitually_personally_and_directly=ip.boolean(True),
        activity_income=ip.money(x["activity_income"]),
        other_income_excluding_participation_remuneration=ip.money(
            x["irpf_base"] - x["director_remuneration"] - x["activity_income"]),
        spouse_common_assets_used_in_activity=ip.boolean(False),
    )
    _check("ahc", result, "activity_is_main_income_source", "business_assets_exempt_value")


def test_participaciones_beta(ip):
    x = _inputs("beta")
    stake = _number(CASES["beta"]["inputs"]["stake_pct"]) / 100
    result = ip.run(
        "Ip_business_and_shareholding_exemption", "IpShareholdingExemption", IP,
        shareholding_value=ip.money(x["shareholding_value"]),
        entity_is_asset_management_company=ip.boolean(False), asset_management_days=ip.integer(0),
        taxpayer_individual_stake=ip.decimal(str(stake)), family_group_stake=ip.decimal("0"),
        taxpayer_directs_entity=ip.boolean(True), director_remuneration=ip.money(x["director_remuneration"]),
        business_and_professional_income=ip.money(0), personal_work_income=ip.money(x["personal_work_income"]),
        family_group_member_directs_and_is_remunerated=ip.boolean(False),
        business_assets_net_of_debts_value=ip.money(x["business_assets_net_of_debts_value"]),
        entity_net_equity_value=ip.money(x["entity_net_equity_value"]),
        shares_valued_per_article_16_1=ip.money(x["shareholding_value"]),
    )
    _check("beta", result, "shareholding_conditions_met", "shareholding_exempt_value")


@pytest.mark.parametrize("case", ["aplazado", "reserva"])
def test_titularidad(ip, case):
    x = _inputs(case)
    result = ip.run(
        "Ip_asset_attribution", "IpDeferredPriceAllocation", IP,
        asset_value=ip.money(x.get("asset_value", x["price"])),
        deferred_consideration_value=ip.money(x["price"] - x["paid"]),
        sale_with_reserved_domain=ip.boolean(case == "reserva"),
        amounts_paid_by_buyer_before_accrual=ip.money(x["paid"]),
    )
    if case == "aplazado":
        _check(case, result, "buyer_asset_value", "buyer_debt_value", "seller_right_value")
    else:
        # El derecho del comprador no equivale a un crédito del vendedor.
        _check(case, result, "seller_asset_value")


@pytest.mark.parametrize("case", ["aplazado", "reserva"])
def test_acciones_cotizadas(ip, case):
    x = _inputs(case)
    result = ip.run(
        "Ip_shares_valuation", "IpListedSharesValue", IP,
        fourth_quarter_average_market_price=ip.money(x["fourth_quarter_average_market_price"]),
        new_shares_not_yet_listed=ip.boolean(False), old_shares_last_trade_price=ip.money(0),
        part_pending_payment_value=ip.money(0),
    )
    _check(case, result, "listed_shares_value")


@pytest.mark.parametrize("case", ["aplazado", "reserva", "avila"])
def test_deuda_deducible(ip, case):
    x = _inputs(case)
    if case == "aplazado":
        debt, asset = x["price"] - x["paid"], x["price"]
    elif case == "reserva":
        debt, asset = x["paid"], x["asset_value"]
    else:
        debt, asset = x["outstanding"], x["acquisition_price"]
    result = ip.run(
        "Ip_taxable_base", "IpDeductibleDebts", IP,
        debt_nominal_value=ip.money(debt), debt_duly_justified=ip.boolean(True),
        guaranteed_amount_value=ip.money(0), guarantor_obliged_to_pay=ip.boolean(False),
        mortgage_secures_deferred_price=ip.boolean(False), debt_funds_exempt_assets=ip.boolean(False),
        exempt_asset_value=ip.money(0), total_asset_value=ip.money(asset),
    )
    _check(case, result, "deductible_debts_value")


def test_escala_galicia(ip):
    x = _inputs("galicia")
    result = ip.run("Ip_galicia", "IpGaliciaRegionalGrossTax", IP,
                    liquidable_base=ip.money(x["liquidable_base"] + x["exempt_for_progression"]))
    _check("galicia", result, "regional_gross_tax")


def _base(ip, case):
    # Ávila, Toledo y Málaga (sin mínimo especial) aplican el mínimo estatal.
    minimum = ip.run(
        "Ip_liquidable_base", "IpExemptMinimum", IP,
        regional_minimum_approved=ip.boolean(False), regional_minimum_amount=ip.money(0),
        taxes_under_real_obligation=ip.boolean(False),
    )
    return ip.run(
        "Ip_liquidable_base", "IpLiquidableBase", IP,
        taxable_base=ip.money(_inputs(case)["taxable_base"]), exempt_minimum=minimum.exempt_minimum,
    )


@pytest.mark.parametrize("case", ["avila", "ceuta"])
def test_base_liquidable(ip, case):
    _check(case, _base(ip, case), "liquidable_base")


def _gross(ip, case):
    scale = ip.run(
        "Ip_gross_tax", "IpStateScale", IP,
        regional_scale_approved=ip.boolean(False), regional_scale_brackets=ip.array([]),
        taxes_under_real_obligation=ip.boolean(False),
        taxpayer_is_non_resident_under_personal_obligation=ip.boolean(False),
    )
    return ip.run(
        "Ip_gross_tax", "IpGrossTax", IP,
        liquidable_base=_base(ip, case).liquidable_base, scale_brackets=ip.array(scale.scale_brackets),
    )


@pytest.mark.parametrize("case", ["toledo", "avila", "ceuta"])
def test_cuota_integra(ip, case):
    _check(case, _gross(ip, case), "gross_tax")


def test_limite_conjunto_toledo(ip):
    x = _inputs("toledo")
    result = ip.run(
        "Ip_irpf_joint_limit", "IpIrpfJointLimit", IP,
        ip_gross_tax=_gross(ip, "toledo").gross_tax,
        irpf_gross_tax=ip.money(x["irpf_general_tax"] + x["irpf_savings_tax"]),
        irpf_general_taxable_base=ip.money(x["irpf_general_taxable_base"]),
        irpf_savings_taxable_base=ip.money(x["irpf_savings_taxable_base"]),
        long_term_gains_in_savings_base=ip.money(x["long_term_gains_in_savings_base"]),
        irpf_gross_tax_on_long_term_gains=ip.money(x["irpf_gross_tax_on_long_term_gains"]),
        assets_not_producing_irpf_income_value=ip.money(x["assets_not_producing_irpf_income_value"]),
        ip_gross_tax_on_assets_not_producing_irpf_income=ip.money(
            x["ip_gross_tax_on_assets_not_producing_irpf_income"]),
        joint_filing_in_family_unit=ip.boolean(False), family_unit_ip_gross_tax=ip.array([]),
        family_unit_ip_gross_tax_on_assets_not_producing_irpf_income=ip.money(0),
    )
    _check("toledo", result, "quotas_considered", "limit_amount", "excess_amount",
           "reduction_amount", "net_gross_tax")


def test_doble_imposicion_avila(ip):
    x = _inputs("avila")
    result = ip.run(
        "Ip_foreign_tax_and_ceuta_bonus", "IpForeignTaxDeduction", IP,
        foreign_tax_paid=ip.money(x["foreign_tax_paid"]), gross_tax=_gross(ip, "avila").gross_tax,
        liquidable_base=_base(ip, "avila").liquidable_base,
        foreign_taxed_liquidable_base=ip.money(x["foreign_taxed_liquidable_base"]),
        international_treaty_provides_otherwise=ip.boolean(False), treaty_deduction_amount=ip.money(0),
    )
    rate = result.effective_average_rate
    assert Fraction(getattr(rate, "text", rate)) == _number(CASES["avila"]["expected"]["effective_average_rate_pct"])
    _check("avila", result, "deduction_amount")


def test_bonificacion_ceuta(ip):
    x = _inputs("ceuta")
    gross = _gross(ip, "ceuta").gross_tax
    result = ip.run(
        "Ip_foreign_tax_and_ceuta_bonus", "IpCeutaMelillaBonus", IP,
        ceuta_melilla_assets_value=ip.money(x["qualifying_shares"]),
        total_computable_assets_value=ip.money(x["taxable_base"]), gross_tax=gross,
        taxpayer_resides_in_city=ip.boolean(False), shares_or_permanent_establishment_in_city=ip.boolean(True),
    )
    _check("ceuta", result, "bonus_amount")
    # Solo se contrasta la resta. El patrimonio bruto no se publica y no
    # interviene en tax_due, por lo que no se valida la obligación de declarar.
    due = ip.run(
        "Ip_filing_obligation", "IpFilingObligation", IP,
        net_gross_tax=gross, deductions_and_bonuses_amount=result.bonus_amount,
        assets_and_rights_value=ip.money(0),
    )
    _check("ceuta", due, "tax_due")
