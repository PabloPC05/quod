"""IS 2026. Ejemplo AEAT y supuestos derivados de la LIS, con tolerancia cero.

Preparación en nix develop: scripts/clerk_slot.sh clerk build lis_2026
Solo se necesita el paquete LIS. La ausencia del backend impide el contraste.
"""

import hashlib
import json
from fractions import Fraction
from pathlib import Path

import pytest

import vertical_catala as vc

ROOT = Path(__file__).resolve().parents[2]
DATA = json.loads((ROOT / "tests/golden_aeat/lis_official/cases.json").read_text(encoding="utf-8"))
LIS = "lis_2026"


@pytest.fixture(scope="module")
def rt():
    vc.ensure(LIS)
    import catala_runtime

    return catala_runtime


def test_fuente_lis_fijada():
    manifest = json.loads((ROOT / "sources/MANIFEST.json").read_text(encoding="utf-8"))
    norm, = (n for n in manifest["norms"] if n["id"] == DATA["lis"]["id"] and n["tax_year"] == 2026)
    assert DATA["tax_year"] == 2026
    digest = hashlib.sha256((ROOT / norm["local_path"]).read_bytes()).hexdigest()
    assert digest == norm["sha256"] == DATA["lis"]["sha256"]


def _check_cents(expected, actual):
    assert actual.keys() == expected.keys()
    differences = []
    for field, amount in expected.items():
        assert type(amount) is int and type(actual[field]) is int
        delta = actual[field] - amount
        if delta != 0:
            differences.append(f"{field}: esperado={amount}, obtenido={actual[field]}, delta={delta:+d}")
    assert not differences, "Diferencias en céntimos\n" + "\n".join(differences)


def _rate(rt, case):
    new = case.get("new_entity", False)
    inputs = dict(
        net_turnover_previous_period=rt.Money(case["turnover"]),
        entity_meets_article_101=rt.Bool(case["article_101"]),
        entity_is_newly_created=rt.Bool(new),
        positive_base_period_ordinal_as_new_entity=rt.Integer(1 if new else 0),
        entity_is_asset_holding_entity=rt.Bool(False),
        tax_period_days=rt.Integer(365),
    )
    rate = vc.run("Lis_tax_rate", "LisTaxRate", LIS, **inputs)
    scaled = case["rate_percent"] is None
    assert bool(rate.scale_applies) == scaled
    assert bool(rate.single_tax_rate_applies) != scaled
    if scaled:
        first, last = rate.applicable_scale
        expected, rest = DATA["micro_scale"]
        _check_cents(
            {"floor": expected["floor"], "width": expected["width"], "next": rest["floor"]},
            {"floor": int(first.bracket_floor), "width": int(first.bracket_width.value),
             "next": int(last.bracket_floor)},
        )
        assert last.bracket_width.value is rest["width"] is None
        assert first.applicable_rate == Fraction(expected["percent"], 100)
        assert last.applicable_rate == Fraction(rest["percent"], 100)
    else:
        assert not rate.applicable_scale
        assert rate.single_tax_rate == Fraction(case["rate_percent"], 100)
    return inputs, rate


def _annual(rt, case, applied_loss_offset=0):
    base = vc.module("Lis_taxable_base", LIS)
    net = vc.module("Lis_net_tax", LIS)
    adjustments = base.LisAdjustmentsCertification
    limit = base.LisLossOffsetLimitCertification
    nil = net.LisNetTaxAdjustmentsCertification
    inputs = dict(
        accounting_result=rt.Money(case["profit"] - case.get("expense", 0)),
        tax_adjustments=rt.Array([]),
        adjustments_certification=adjustments(adjustments.Code.AdjustmentsCertifiedComplete, rt.Unit()),
        prior_period_loss_offset=rt.Money(applied_loss_offset),
        loss_offset_limit_certification=limit(limit.Code.LossOffsetLimitCertified, rt.Unit()),
    )
    outcome = vc.run("Lis_taxable_base", "LisTaxableBase", LIS, **inputs).outcome
    assert outcome.base_status.code.label == "BaseDeterminedFromCertifiedInputs"
    amounts = outcome.amounts.value
    assert amounts is not None

    rate_inputs, rate = _rate(rt, case)
    inputs.update(rate_inputs, entity_applies_article_105=rt.Bool(False))
    gross = vc.run("Lis_gross_tax", "LisGrossTax", LIS, **inputs)
    assert gross.outcome.gross_tax_status.code.label == "GrossTaxDetermined"
    assert gross.scale_applies == rate.scale_applies
    assert gross.single_tax_rate_applies == rate.single_tax_rate_applies
    liquid = vc.run(
        "Lis_net_tax", "LisNetTax", LIS, **inputs,
        net_tax_adjustments_certification=nil(nil.Code.NetTaxAdjustmentsCertifiedNil, rt.Unit()),
        entity_subject_to_article_30_bis=rt.Bool(False),
    ).outcome
    assert liquid.net_tax_status.code.label == "NetTaxDetermined"
    return {
        "income_before_loss_offset": int(amounts.income_before_loss_offset),
        "taxable_base": int(amounts.taxable_base),
        "gross_tax": int(gross.outcome.gross_tax.value),
        "net_tax": int(liquid.net_tax.value),
    }


@pytest.mark.parametrize("case", DATA["annual"], ids=lambda c: c["id"])
def test_liquidacion_ordinaria(rt, case):
    _check_cents(case["expected"], _annual(rt, case))


def test_ahorro_marginal_pazos(rt):
    cases = {c["id"]: c for c in DATA["annual"]}
    before, after = cases["pazos_sin_gasto"], cases["pazos_con_gasto"]
    assert before["profit"] == after["profit"] == 15_000_000
    assert before["turnover"] == after["turnover"] == 90_000_000
    assert after["expense"] == 2_406_400
    savings = _annual(rt, before)["net_tax"] - _annual(rt, after)["net_tax"]
    _check_cents({"savings": after["savings"]}, {"savings": savings})


@pytest.mark.parametrize("case", DATA["loss"], ids=lambda c: f'{c["id"]}_incn_{c["turnover"]}ct')
def test_compensacion_bin(rt, case):
    loss = vc.module("Lis_loss_offset", LIS)
    pending = loss.LisNegativeBaseCarryforward(
        generation_tax_year=rt.Integer(2025), pending_amount=rt.Money(case["pending"])
    )
    result = vc.run(
        "Lis_loss_offset", "LisLossOffset", LIS,
        prior_taxable_base=rt.Money(case["prior_taxable_base"]),
        net_turnover_previous_twelve_months=rt.Money(case["turnover"]),
        pending_negative_bases=rt.Array([pending]),
        tax_period_days=rt.Integer(365),
        entity_is_newly_created=rt.Bool(False),
        positive_base_periods_as_new_entity=rt.Integer(0),
        period_is_entity_extinction=rt.Bool(False),
        debt_waiver_income=rt.Money(0),
        ownership_acquired_after_period_end=rt.Bool(False),
        acquirer_prior_participation_below_25_percent=rt.Bool(False),
        entity_inactive_three_months_before_acquisition=rt.Bool(False),
        entity_is_asset_holding=rt.Bool(False),
    )
    assert result.offset_limit_applies
    remaining, = result.remaining_negative_bases
    assert int(remaining.generation_tax_year) == 2025
    _check_cents(case["expected"], {
        "applied_loss_offset": int(result.applied_loss_offset),
        "remaining": int(remaining.pending_amount),
    })
    # Solo se certifica una compensación ya contrastada. Desde 20 M€ entra
    # el art. 30 bis, que LisNetTax excluye de la liquidación ordinaria.
    if case["turnover"] < 2_000_000_000:
        annual = dict(case, profit=case["prior_taxable_base"])
        _check_cents(case["annual_expected"], _annual(rt, annual, result.applied_loss_offset))


def _obligation(rt, turnover, compulsory):
    result = vc.run(
        "Lis_instalment_payment", "LisInstalmentPaymentObligation", LIS,
        entity_under_article_29_4_or_5=rt.Bool(False),
        net_turnover_previous_twelve_months=rt.Money(turnover),
        period_instalment_option_exercised=rt.Bool(False),
    )
    assert result.instalment_payment_required
    assert bool(result.period_instalment_modality_compulsory) == compulsory
    assert bool(result.period_instalment_modality_applies) == compulsory


def _prior_payment(rt, case):
    result = vc.run(
        "Lis_instalment_payment", "LisPriorPeriodInstalmentPayment", LIS,
        prior_period_gross_tax=rt.Money(case["gross"]),
        prior_period_deductions_and_bonuses=rt.Money(case["deductions"]),
        prior_period_withholdings_and_payments_on_account=rt.Money(case["withholdings"]),
    )
    return int(result.instalment_payment_amount)


@pytest.mark.parametrize("case", DATA["prior"], ids=lambda c: c["id"])
def test_modelo_202_cuota_ejemplo_aeat_m(rt, case, monkeypatch):
    _obligation(rt, 600_000_000, compulsory=False)
    # La 01 es interna. Observamos la base que Catala multiplica por el 18 %
    # sin sustituir el cálculo del runtime ni inferirla de la 03 redondeada.
    bases = []
    multiply = rt.Money.__mul__

    def observe_base(amount, rate):
        if rate == Fraction(18, 100):
            bases.append(int(amount))
        return multiply(amount, rate)

    monkeypatch.setattr(rt.Money, "__mul__", observe_base)
    _check_cents(case["expected"], {
        "01": case["gross"] - case["deductions"] - case["withholdings"],
        "03": _prior_payment(rt, case),
    })
    assert bases == [case["expected"]["01"]]


def test_total_pagos_aeat_m(rt):
    total = sum(_prior_payment(rt, c) for c in DATA["prior"])
    _check_cents({"total": DATA["prior_total"]}, {"total": total})


def test_modelo_202_base_erd(rt):
    case = DATA["period"]
    _obligation(rt, case["turnover"], compulsory=True)
    _, rate = _rate(rt, case)

    def payment(bonuses, withholdings, prior):
        result = vc.run(
            "Lis_instalment_payment", "LisPeriodInstalmentPayment", LIS,
            partial_period_taxable_base=rt.Money(case["partial_period_taxable_base"]),
            applicable_tax_rate=rate.single_tax_rate,
            period_bonuses=rt.Money(bonuses),
            withholdings_and_payments_on_account=rt.Money(withholdings),
            prior_instalments_of_the_period=rt.Money(prior),
        )
        return int(result.instalment_payment_amount)

    # La 18 se observa ejecutando el mismo scope sin minoraciones. Sin mínimo,
    # la 32 coincide con la 34. El porcentaje de la 17 es interno de W4-IS-08.
    gross = payment(0, 0, 0)
    due = payment(case["bonuses"], case["withholdings"], case["prior_instalments"])
    _check_cents(case["expected"], {"18": gross, "32": due, "34": due})
