"""Ejemplos del Manual práctico IVA 2026 de la AEAT, sin red ni tolerancia.

Los importes son céntimos. Cada prueba consume los hechos y contrasta por
separado los resultados del PDF. El año relativo n se representa por 2026.
Cuando solo consta el trimestre se usa su último día como referencia técnica,
sin atribuir al manual una fecha exacta de operación o de presentación.
"""

import fcntl
import hashlib
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path
from random import Random

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "engine"))

import bridge
import vertical_catala as vc
import vertical_iva_303 as iva

DATA = (HERE / "iva_official/manual_iva_2026_cases.json").read_bytes()
MANUAL = json.loads(DATA)
CASES = {case["id"]: case for case in MANUAL["cases"]}
PACKAGE = iva.PACKAGE
GENERAL = "Iva_prorrata_general"
SPECIAL = "Iva_prorrata_special"
INVESTMENT = "Iva_investment_goods_regularisation"
DELIVERY = "Iva_investment_goods_delivery"
AGRICULTURE = "Iva_agriculture_compensation"
CASH = "Iva_cash_basis_accrual"
DOCUMENTS = "Iva_deduction_requirements"
RETAIL = "Iva_retail_surcharge_subjection"


def test_fuente():
    assert hashlib.sha256(DATA).hexdigest() == "ba0fce1c83a8fdeb582bba8fea88681e9776efe4b7ff7cce4fbeb677e25aef13"
    assert len(CASES) == len(MANUAL["cases"]) == 21
    assert set(CASES) == set().union(*MANUAL["case_ids_by_module"].values())
    for case in CASES.values():
        assert case["literal"] and case["chapter"] and case["example"]
        assert case["url"] == (
            "https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/"
            f"Practicos/IVA/Manual_IVA_2026.pdf#page={case['pages'][0]}"
        )


@pytest.fixture(scope="module")
def catala_build():
    # El Makefile generado incluye los make.deps de todos los targets salvo
    # que se indique el subconjunto compilado. Serializar también pytest -n.
    with Path(__file__).open() as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        slot = "scripts/clerk_slot.sh"
        # vertical_catala._runtime() registra también lirpf_2026.
        if not (vc.available("lirpf_2026") and vc.available(PACKAGE)
                and (bridge.C_DIR / PACKAGE).is_dir()):
            subprocess.run([slot, "clerk", "build", "lirpf_2026", PACKAGE], cwd=ROOT, check=True)
        subprocess.run(
            [slot, "make", "-C", "_target/c", f"CLERK_TARGETS=libcatala {PACKAGE}",
             f"LDFLAGS={os.environ.get('LDFLAGS', '')} -Wl,-rpath,{bridge.C_DIR}",
             "libcatala.so", f"{PACKAGE}.so"],
            cwd=ROOT, check=True,
        )


@pytest.fixture(params=["python", "c"])
def backend(request, catala_build):
    if request.param == "python":
        yield vc
    else:
        try:
            yield bridge
        finally:
            bridge.free()


def _case(name):
    case = CASES[name]
    return case["inputs"], case["expected"]


def _check(actual, expected):
    assert actual.keys() == expected.keys()
    for key, value in expected.items():
        got = actual[key]
        if type(value) is int:
            assert type(got) is int
            assert got == value, f"{key} AEAT={value} Catala={got} Δ={got - value:+d}"
        else:
            assert got == value, key


def _percentage(b, commercial, housing):
    result = b.run(
        GENERAL, "IvaGeneralProrrataPercentage", PACKAGE,
        operations_granting_deduction_amount=b.money(commercial),
        operations_not_granting_deduction_amount=b.money(housing),
        consideration_to_taxable_base_adjustment_granting=b.money(0),
        consideration_to_taxable_base_adjustment_not_granting=b.money(0),
        operations_not_computable_amount=b.money(0),
        operations_not_computable_granting_amount=b.money(0),
    )
    assert result.deduction_percentage_defined.value
    pct = result.deduction_percentage
    return int(pct.value if b is vc else pct)


def _deduct(b, vat, pct):
    return int(b.run(
        GENERAL, "IvaProrrataDeductionAmount", PACKAGE,
        supported_quotas_amount=b.money(vat),
        non_deductible_quotas_under_articles_95_and_96=b.money(0),
        deduction_percentage=b.integer(pct),
    ).deductible_amount)


def test_alquiler_general(backend):
    b = backend
    x, expected = _case("alquiler-general")
    previous = _percentage(b, x["prior_commercial"], x["prior_housing"])
    pct = _percentage(b, x["commercial"], x["housing"])
    provisional = b.run(
        SPECIAL, "IvaProvisionalProrrataPercentage", PACKAGE,
        previous_year_definitive_percentage=b.option(b.integer(previous)),
        significant_circumstances_altering_the_percentage=b.boolean(False),
        requested_provisional_percentage=b.option(None),
        activity_start_provisional_percentage=b.option(None),
    ).provisional_deduction_percentage
    provisional = int(provisional.value if b is vc else provisional)
    adjustment = b.run(
        SPECIAL, "IvaDefinitiveProrrataAndRegularisation", PACKAGE,
        definitive_deduction_percentage=b.integer(pct),
        provisional_percentage_applied=b.option(b.integer(provisional)),
        supported_quotas_amount=b.money(x["q1_to_q3"]),
        non_deductible_quotas_under_articles_95_and_96=b.money(0),
    )
    already = _deduct(b, x["q1_to_q3"], provisional)
    q4 = _deduct(b, x["q4"], pct)
    excess = -int(adjustment.provisional_regularisation_amount)
    annual = _deduct(b, x["q1_to_q3"] + x["q4"], pct)
    assert already + q4 - excess == annual
    _check(dict(provisional=provisional, definitive=pct, already_deducted=already,
                correct=int(adjustment.definitive_deduction_amount), excess=excess,
                q4=q4, net_q4=q4 - excess, annual=annual), expected)


def test_alquiler_especial(backend):
    b = backend
    x, expected = _case("alquiler-especial")
    pct = _percentage(b, x["commercial"], x["housing"])
    annual = b.run(
        SPECIAL, "IvaSpecialProrrataDeduction", PACKAGE,
        quotas_used_exclusively_in_operations_granting_deduction=b.money(x["exclusive"]),
        quotas_used_exclusively_in_operations_not_granting_deduction=b.money(0),
        quotas_used_only_in_part_in_operations_granting_deduction=b.money(x["common"]),
        deduction_percentage=b.integer(pct),
        non_deductible_quotas_under_articles_95_and_96=b.money(0),
    )
    _check(dict(definitive=pct, common=_deduct(b, x["common"], pct),
                annual=int(annual.deductible_amount)), expected)


def _annual_adjustment(b, vat, original, current, building):
    return b.run(
        INVESTMENT, "IvaInvestmentGoodsRegularisationAmount", PACKAGE,
        investment_goods_quotas_amount=b.money(vat),
        definitive_deduction_percentage=b.integer(current),
        percentage_applied_in_repurcusion_year=b.integer(original),
        is_land_or_building=b.boolean(building),
        quotas_supported_after_acquisition_or_entry_into_service=b.boolean(False),
    )


@pytest.mark.parametrize("name", ["tractor", "maquina-67", "maquina-58", "maquina-30"])
def test_regularizacion(backend, name):
    b = backend
    x, expected = _case(name)
    old, new = x["original"], x["current"]
    trigger = b.run(
        INVESTMENT, "IvaInvestmentGoodsRegularisationTrigger", PACKAGE,
        definitive_deduction_percentage=b.integer(new),
        percentage_applied_in_repurcusion_year=b.integer(old),
        exclusively_granting_operations_in_acquisition_year=b.boolean(old == 100),
        exclusively_non_granting_operations_in_acquisition_year=b.boolean(old == 0),
        situation_modified_in_a_later_year=b.boolean(name == "tractor"),
    )
    actual = {"applies": trigger.regularisation_applies.value}
    if actual["applies"]:
        result = _annual_adjustment(b, x["vat"], old, new, False)
        amount = int(result.regularisation_amount)
        actual.update(original=_deduct(b, x["vat"], old), current=_deduct(b, x["vat"], new))
        # Catala firma la deducción como positiva y el ingreso como negativo.
        if result.regularisation_amount_is_complementary_income.value:
            actual["income"] = -amount
        else:
            actual["deduction"] = amount
    _check(actual, expected)


def _delivery(b, exempt, last, sale_tax, pending):
    return b.run(
        DELIVERY, "IvaInvestmentGoodsDeliveryRegularisation", PACKAGE,
        delivery_is_taxable_and_not_exempt=b.boolean(not exempt),
        delivery_is_exempt_or_not_subject=b.boolean(exempt),
        delivery_originates_right_to_deduction=b.boolean(not exempt),
        year_of_delivery=b.integer(2026), regularisation_last_year=b.integer(last),
        vat_charged_on_the_delivery_amount=b.money(sale_tax),
        deduction_for_the_remaining_years_amount=b.money(pending),
    )


@pytest.mark.parametrize("name", ["edificio-renuncia", "edificio-exento"])
def test_entrega(backend, name):
    b = backend
    x, expected = _case(name)
    years = b.run(
        INVESTMENT, "IvaInvestmentGoodsRegularisationYears", PACKAGE,
        is_land_or_building=b.boolean(True), acquisition_year=b.integer(2025),
        effective_use_or_entry_into_service_year=b.option(None),
    )
    last = int(years.regularisation_last_year)
    pct = 0 if x["exempt"] else 100
    annual = _annual_adjustment(b, x["vat"], x["original"], pct, True)
    # El contrato pide el agregado pendiente. Aquí la cuota anual es exacta
    # en céntimos. No se inyecta la cifra de 189.000 del resultado del manual.
    pending = abs(int(annual.regularisation_amount)) * (last - 2026 + 1)
    sale_tax = iva._tax_amount(b, x["sale"], "GeneralRate", 1)
    result = _delivery(b, x["exempt"], last, sale_tax, pending)
    assert result.single_regularisation_applies.value
    _check(dict(sale_tax=sale_tax, original=_deduct(b, x["vat"], x["original"]),
                current=_deduct(b, x["vat"], pct), period=int(years.regularisation_years),
                remaining=int(result.remaining_regularisation_years),
                deduction=int(result.complementary_deduction_amount),
                income=int(result.complementary_income_amount)), expected)


def _compensation(b, price):
    return int(b.run(
        AGRICULTURE, "IvaAgricultureCompensation", PACKAGE,
        operation_class=iva._enum(b, AGRICULTURE, "IvaAgricultureCompensationClass",
                                  "AgriculturalOrForestryProductsAndAccessoryServices"),
        compensation_right_has_arisen=b.boolean(True),
        sale_price_of_the_products_or_services=b.money(price),
        indirect_taxes_included_in_the_price=b.money(0),
        separately_charged_accessory_expenses=b.money(0),
        operation_without_monetary_consideration=b.boolean(False),
        market_value_of_the_products_or_services=b.money(0),
    ).compensation_amount)


@pytest.mark.parametrize("name", ["baleares", "francia"])
def test_compensacion_agricola(backend, name):
    b = backend
    x, expected = _case(name)
    amount = _compensation(b, x["price"])
    refund = b.run(
        AGRICULTURE, "IvaAgricultureCompensationRefund", PACKAGE,
        operation_is_an_export_or_a_dispatch_to_another_member_state=b.boolean(x["dispatch"]),
        services_rendered_to_recipients_established_outside_the_application_territory=b.boolean(False),
        payer_is_under_the_retail_surcharge_regime=b.boolean(False),
        acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime=b.boolean(False),
        compensation_paid=b.money(amount),
    )
    obligor = refund.refund_obligor
    _check(dict(compensation=amount, obligor=obligor.code.label if b is vc else obligor), expected)


def _date(b, day):
    return b.date(day.year, day.month, day.day)


def _iso(value):
    return date(*value).isoformat() if isinstance(value, tuple) else json.loads(value.to_json())


def _cash(b, operation, payment, base, rate):
    # Art. 163 terdecies. Al cierre se comunica solo la parte pendiente.
    return b.run(
        CASH, "IvaCashBasisAccrual", PACKAGE,
        operation_date=_date(b, operation),
        collection_date=b.option(_date(b, payment) if payment else None),
        collected_amount=b.money(base if payment else 0),
        total_operation_amount=b.money(base),
        vat_rate_of_the_operation=b.decimal(rate),
    )


def test_caja_mercancias(backend):
    b = backend
    x, expected = _case("caja-mercancias")
    purchase = date(2026, 3, 31)
    actual = {}
    for part in ("first", "last"):
        payment = date.fromisoformat(x[part])
        # A 31/12 de n+1 el pago de febrero de n+2 aún no se ha producido.
        paid = payment if payment <= date(2027, 12, 31) else None
        base = x["price"] // 2
        sale = _cash(b, purchase, paid, base, x["rate"])
        vat = int(sale.vat_accrued_in_the_period)
        buyer = b.run(
            CASH, "IvaCashBasisRecipientDeduction", PACKAGE,
            recipient_is_under_the_cash_basis_regime=b.boolean(False),
            operation_date=_date(b, purchase),
            payment_date=b.option(_date(b, paid) if paid else None),
            paid_amount=b.money(base if paid else 0), input_vat_amount=b.money(vat),
        )
        assert _iso(buyer.deduction_right_date) == _iso(sale.vat_accrual_date)
        assert int(buyer.deductible_vat_in_the_period) == vat
        actual[part + "_date"] = _iso(sale.vat_accrual_date)
        actual[part] = vat
    _check(actual, expected)


def _settlement(b, accrued, deductible, refund=False):
    return b.run(
        "Iva_period_settlement", "IvaPeriodSettlement", PACKAGE,
        accrued_vat_amount=b.money(accrued), deductible_vat_amount=b.money(deductible),
        pending_compensation_from_previous_periods=b.money(0),
        taxpayer_opts_for_refund=b.boolean(refund), refund_option_available=b.boolean(refund),
    )


def test_caja_aceite(backend):
    b = backend
    x, expected = _case("caja-aceite")
    sale = _cash(b, date.fromisoformat(x["sale"]), date.fromisoformat(x["payment"]),
                 x["price"], x["rate"])
    assert _iso(sale.vat_accrual_date) == x["payment"]
    end = date(2024, 12, 31)
    collected = x["q4_sales"] // 2
    q4 = _cash(b, end, end, collected, x["rate"])
    other = int(q4.vat_accrued_in_the_period)
    vat = int(sale.vat_accrued_in_the_period) + other
    _check(dict(base=x["price"] + collected, q4_vat=other, vat=vat,
                result=int(_settlement(b, vat, 0).amount_to_pay)), expected)


@pytest.mark.parametrize("name", ["engorde", "cafeteria"])
def test_simplificado_anual(backend, name):
    b = backend
    x, expected = _case(name)
    result = b.run(
        "Iva_simplified_settlement", "IvaSimplifiedAnnualSettlement", PACKAGE,
        accrued_vat_and_retail_surcharge_from_modules=b.money(x["accrued"]),
        input_vat_on_current_operations=b.money(x["supported"]),
        input_vat_on_common_acquisitions=b.money(0),
        input_vat_on_travel_hospitality_and_restaurants=b.money(0),
        activity_is_carried_out_in_determined_premises=b.boolean(name == "cafeteria"),
        input_vat_on_agricultural_compensations_paid=b.money(0),
        effective_use_share_of_common_acquisitions=b.decimal("1"),
        vat_on_intra_community_acquisitions=b.money(x["intra_vat"]),
        vat_on_reverse_charge_operations=b.money(0), vat_on_fixed_asset_disposals=b.money(0),
        input_vat_on_fixed_assets=b.money(x["fixed_vat"]),
        minimum_amount_fixed_by_the_minister=b.money(x["minimum"]),
    )
    annual = int(result.settlement_result)
    assert int(result.amount_to_be_paid) == annual
    deductible = int(result.deductible_input_vat) - x["fixed_vat"]
    # Control aritmético externo del 4T. IvaSimplifiedInstalmentPayments solo
    # admite una fracción constante de la cuota anual. El manual usa ingresos
    # trimestrales o módulos iniciales. No inferir una fracción del esperado.
    advances = sum(x["advances"])
    _check(dict(deductible_current=deductible, simplified=x["accrued"] - deductible,
                annual=annual, advances=advances, q4=annual - advances), expected)


@pytest.mark.parametrize("name", ["devolucion-3", "devolucion-5"])
def test_devolucion_mensual(backend, name):
    b = backend
    x, expected = _case(name)
    # El tipo general del ejemplo es también el del módulo de 2026.
    accrued = iva._tax_amount(b, x["sales"], "GeneralRate", 3)
    settlement = _settlement(b, accrued, x["deductible"], refund=True)
    balance = int(settlement.settlement_result)
    result = b.run(
        "Iva_refund", "IvaRefundOfCreditBalance", PACKAGE,
        credit_balance_at_period_end=b.money(-balance), credit_balance_at_year_end=b.money(0),
        taxpayer_opts_for_monthly_refund=b.boolean(True),
    )
    assert result.refund_request_available.value and result.period_of_liquidation_is_monthly.value
    assert int(settlement.amount_to_refund) == int(result.refundable_amount)
    _check(dict(balance=balance, refund=int(result.refundable_amount)), expected)


@pytest.mark.parametrize("name", ["saldo-390-1", "saldo-390-2"])
def test_exceso_pendiente(backend, name):
    b = backend
    x, expected = _case(name)
    pending = x["opening"]
    balances = []
    # Los ejemplos trasladan saldos vigentes. Solo se contrastan importes,
    # no la fecha de caducidad, que el modelo 390 no publica.
    for quarter, applied in enumerate(x["applied"], 1):
        result = b.run(
            "Iva_deduction_exercise", "IvaExcessCompensation", PACKAGE,
            excess_amount=b.money(pending), origin_period_filing_date=b.date(2025, 12, 31),
            compensation_claim_date=b.date(2026, 3 * quarter, 31 if quarter == 1 else 30),
            compensated_amount=b.money(applied), taxpayer_opts_for_refund=b.boolean(False),
        )
        assert result.compensation_applies.value
        pending = int(result.pending_excess_after_compensation)
        balances.append(pending)
    _check(dict(pending=balances), expected)


def _retail(b, base):
    return b.run(
        RETAIL, "IvaRetailSurchargeSubjection", PACKAGE,
        operation_class=iva._enum(b, RETAIL, "IvaRetailSurchargeOperationClass",
                                  "DeliveryToRetailTraderThatIsNotAMerchantCompany"),
        operation_is_subject_and_not_exempt_from_vat=b.boolean(True),
        buyer_is_a_retail_trader_that_is_not_a_merchant_company=b.boolean(True),
        buyer_accredits_not_being_under_the_retail_surcharge_regime=b.boolean(False),
        seller_is_under_the_agriculture_regime=b.boolean(False),
        goods_are_not_the_object_of_the_buyer_trade=b.boolean(False),
        excluded_product_class=b.option(None), vat_taxable_base_of_the_operation=b.money(base),
    )


def _invoice(b, billed, requested, received):
    return b.run(
        DOCUMENTS, "IvaDeductionFormalRequirements", PACKAGE,
        supporting_document_class=iva._enum(b, DOCUMENTS, "IvaDeductionSupportingDocumentClass",
                                            "OriginalInvoice"),
        document_meets_legal_and_regulatory_requirements=b.boolean(received),
        document_is_rectified=b.boolean(False),
        quota_expressly_and_separately_stated=b.money(billed),
        requested_deduction_amount=b.money(requested),
        goods_acquired_in_common_by_several_persons=b.boolean(False),
        share_of_base_and_quota_stated_in_invoice=b.decimal("1"), deduction_period_is_open=b.boolean(True),
    )


@pytest.mark.parametrize("name", ["303-2t", "303-3t", "303-4t"])
def test_modelo_303(backend, name):
    b = backend
    x, expected = _case(name)
    quarter = x["quarter"]
    retail = _retail(b, x["retail"])
    assert retail.surcharge_applies.value
    base = int(retail.surcharge_taxable_base)
    assert base == x["retail"]
    surcharge = int(b.run(
        "Iva_retail_surcharge_rate", "IvaRetailSurchargeAmount", PACKAGE,
        rate_class=iva._enum(b, "Iva_retail_surcharge_rate", "IvaRetailSurchargeRateClass", "General"),
        vat_taxable_base_of_the_operation=b.money(base),
    ).surcharge_amount)
    actual = {"surcharge": surcharge}
    accrued = sum(x["other_output"]) + surcharge
    deductible = sum(x["other_input"])
    quota = iva._tax_amount(b, x["invoice"], "GeneralRate", quarter)
    document = _invoice(b, quota if quarter != 3 else 0, quota, quarter != 3)
    if quarter == 3:
        actual["exercisable"] = document.deduction_exercisable.value
        gifts = b.run(
            "Iva_deduction_limits", "IvaNonDeductibleExpenses", PACKAGE,
            expense_class=iva._enum(b, "Iva_deduction_limits", "IvaNonDeductibleExpenseClass",
                                     "AttentionToClientsEmployeesOrThirdParties"),
            quota_amount=b.money(iva._tax_amount(b, x["gifts"], "GeneralRate", quarter)),
            free_samples_or_low_value_advertising=b.boolean(False),
            destined_to_be_delivered_for_consideration=b.boolean(False),
            exclusively_industrial_commercial_agrarian_clinical_or_scientific=b.boolean(False),
            fiscally_deductible_for_irpf_or_corporate_income_tax=b.boolean(False),
        )
        actual["gifts"] = int(gifts.deductible_amount)
        deductible += actual["gifts"]
    else:
        assert document.deduction_exercisable.value
        actual["invoice"] = int(document.deductible_amount)
        deductible += actual["invoice"]
    if quarter == 4:
        # (41) El límite formal es la cuota repercutida al 10 %, aunque
        # el tipo de la compra sea el 21 %. Se prueba el tope con ambas.
        billed = iva._tax_amount(b, x["undercharged"], "ReducedRate", quarter)
        ordinary = iva._tax_amount(b, x["undercharged"], "GeneralRate", quarter)
        actual["capped"] = int(_invoice(b, billed, ordinary, True).deductible_amount)
        deductible += actual["capped"]
    result = _settlement(b, accrued, deductible)
    actual.update(accrued=accrued, deductible=deductible, result=int(result.settlement_result))
    _check(actual, expected)


# Solo candidatos con dos contrastes y cierre de los cuatro roles. Faltan
# los de Coder de IVA-08, IVA-10 e IVA-13. IVR-02 no cubre los anticipos.
@pytest.mark.parametrize(("ticket", "module"), [
    ("W4-IVA-07", DOCUMENTS),
    ("W4-IVA-09", GENERAL),
    ("W4-IVA-11", INVESTMENT),
    ("W4-IVA-12", DELIVERY),
    ("W4-IVR-04", AGRICULTURE),
    ("W4-IVR-06", RETAIL),
    ("W4-IVR-09", CASH),
])
def test_cierres(ticket, module):
    assert len(set(MANUAL["case_ids_by_module"][module])) >= 2
    for role in ("planner", "coder", "oracle", "auditor"):
        path = ROOT / "docs/ticket_reports" / f"{ticket}__{role}.json"
        report = json.loads(path.read_bytes())
        assert (report["ticket_id"], report["module"], report["role"]) == (ticket, module, role)
        # Los informes históricos conservan las comprobaciones aplazadas al
        # cruce de ramas. No permitir nuevas omisiones ni ningún fallo.
        skipped = {
            ("W4-IVR-04", "auditor"): ("clerk test --backend all (",),
            ("W4-IVR-04", "oracle"): ("python3 scripts/check_legal_text.py --file src/iva/tests/",),
            ("W4-IVR-06", "oracle"): ("clerk test (no ejecutado: el brief del Oracle",),
            ("W4-IVR-09", "coder"): (
                "LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk test --backend ",
                "python3 scripts/collect_reports.py --strict",
            ),
        }.get((ticket, role), ())
        assert any(c["status"] == "ok" for c in report["checks_run"])
        for check in report["checks_run"]:
            if check["status"] == "skipped":
                assert check["command"].startswith(skipped)
            else:
                assert check["status"] == "ok"
        assert not any(d["needs_adr"] or d["severity"] == "alta" for d in report["open_doubts"])


def _probe(b, amount, cap, percentage, last_year, paid):
    """Entradas sintéticas de frontera y fuzzing. Nunca cuentan como casos AEAT."""
    document = _invoice(b, amount, cap, True)
    assert int(document.deductible_amount) == max(0, min(amount, cap))
    retail = _retail(b, amount)
    assert int(retail.surcharge_taxable_base) == amount
    annual = _annual_adjustment(b, amount, 50, percentage, paid)
    delivery = _delivery(b, paid, last_year, cap, amount)
    assert int(delivery.remaining_regularisation_years) == max(0, last_year - 2025)
    cash = _cash(b, date(2026, 1, 1), date(2026, 12, 31) if paid else None, amount, "0.21")
    assert _iso(cash.vat_accrual_date) == ("2026-12-31" if paid else "2027-12-31")
    return (
        _deduct(b, amount, percentage), int(annual.regularisation_amount),
        int(delivery.complementary_deduction_amount), int(delivery.complementary_income_amount),
        _compensation(b, amount), int(cash.vat_accrued_in_the_period),
    )


def test_fronteras_y_fuzzing_sin_conflictos(catala_build):
    rng = Random(20260930)
    for index in range(10_000):
        if index < 9:
            amount = (-1, 0, 1, 999, 1000, 1001, 9999, 10000, 10001)[index]
            cap = 1000
            pct = (0, 1, 39, 40, 41, 59, 60, 61, 100)[index]
        else:
            amount = rng.randint(-1_000_000, 100_000_000)
            cap = rng.randint(0, 100_000_000)
            pct = rng.randint(0, 100)
        args = amount, cap, pct, 2025 + index % 3, bool(index % 2)
        try:
            assert _probe(vc, *args) == _probe(bridge, *args), args
        finally:
            bridge.free()
