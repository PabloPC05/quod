"""Contraste sin red de quod-bench f9c7631 con los originales de tests/golden_aeat.

Los importes del motor y del panel son céntimos enteros. Las capturas RWO están
en euros. Los datos personales ficticios de los simuladores no son el oráculo:
los esperados proceden de las respuestas de la AEAT o de sus manuales.
"""

import fcntl
import hashlib
import json
import os
import subprocess
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path
from random import Random

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "engine"))

import bridge
import vertical_catala as vc
import vertical_irpf_2025 as irpf
import vertical_iva_303 as iva


@pytest.fixture(scope="module", autouse=True)
def catala_build():
    """Permite ejecutar este fichero solo en nix develop o tras clerk build en CI."""
    packages = ("lirpf_2026", "lirpf_2025", "ccaa_2025", "iva_2026", "lis_2026")
    # Serializar también los workers de pytest que comparten _target.
    with Path(__file__).open() as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        slot = "scripts/clerk_slot.sh"
        if not all(vc.available(p) and (bridge.C_DIR / p).is_dir() for p in packages):
            subprocess.run([slot, "clerk", "build", *packages], cwd=ROOT, check=True)
        # El Makefile incluye por defecto los make.deps de todo clerk.toml,
        # también los de targets ajenos que un build selectivo no genera.
        subprocess.run(
            [slot, "make", "-C", "_target/c", "CLERK_TARGETS=libcatala " + " ".join(packages),
             f"LDFLAGS={os.environ.get('LDFLAGS', '')} -Wl,-rpath,{bridge.C_DIR}", "libcatala.so",
             *(f"{p}.so" for p in packages if p != "lirpf_2026")],
            cwd=ROOT, check=True,
        )


@pytest.fixture(params=["python", "c"])
def backend(request):
    if request.param == "python":
        yield vc
    else:
        try:
            yield bridge
        finally:
            bridge.free()


def _pinned(path, sha256):
    data = (HERE / path).read_bytes()
    assert hashlib.sha256(data).hexdigest() == sha256
    return data


def _check(actual, expected):
    for name, cents in expected.items():
        assert type(cents) is int and type(actual[name]) is int
        delta = actual[name] - cents
        assert delta == 0, f"{name} AEAT={cents} Catala={actual[name]} Δ={delta:+d} céntimos"


def _cents(euros):
    value = euros * 100
    assert value == int(value)
    return int(value)


# aeat-2025/rwo_extended.jsonl (official_rwo). Cada fila remite a una de
# estas ocho respuestas. Los cuatro diálogos no figuran en input_applied.
RWO = HERE / "rwo_2025_extended_cache"
DIALOGS = {
    "madrid_acciones": {"listed_share_sale_cents": 1_250_000, "listed_share_cost_cents": 1_000_000},
    "madrid_alquiler": {"commercial_rent_cents": 600_000},
    "madrid_donativo": {"donations_to_foundations_cents": 20_000},
    "madrid_hijo": {"sole_minor_birth_date": date(2018, 1, 1)},
}
SUMMARY = {
    "employment_gross": "Total ingresos íntegros computables",
    "net": "Rendimiento neto",
    "0025": "Rendimiento neto reducido",
    "0435": "Base imponible general",
    "0460": "Base imponible del ahorro",
    "0505": "Base liquidable general sometida a gravamen",
    "0510": "Base liquidable del ahorro",
    "0519": "Mínimo personal y familiar. Parte estatal",
    "0520": "Mínimo personal y familiar. Parte autonómica",
    "0545": "Cuota íntegra estatal",
    "0546": "Cuota íntegra autonómica",
    "0570": "Cuota líquida estatal incrementada",
    "0571": "Cuota líquida autonómica incrementada",
    "0585": "Cuota líquida incrementada total",
    "0595": "Cuota resultante de la autoliquidación",
    "0609": "Retenciones y demás pagos a cuenta",
    "0610": "Cuota diferencial",
    "0670": "Resultado de la declaración",
}


@pytest.mark.parametrize("name", [*DIALOGS, "madrid_plan", "madrid_optimo", "galicia_plan", "galicia_optimo"])
def test_rwo_2025(backend, name):
    manifest = json.loads(_pinned(
        RWO / "MANIFEST.json", "cf02f287a009b3b329e234ffa7ca592cdfd70fd5f3fda46f2a23be7610881408"
    ))
    case, = (c for c in manifest["cases"] if c["case_id"] == name)
    response = json.loads(_pinned(RWO / case["response_file"], case["response_sha256"]), parse_float=Decimal)
    assert response["ok"] and not response["cached"] and response["source_exercise"] == 2025
    facts = irpf._inputs(response["input_applied"]) | DIALOGS.get(name, {})
    labels = SUMMARY.copy()
    if name.endswith(("_plan", "_optimo")):
        labels["0468"] = "Por aportaciones y contribuciones a sistemas de previsión social (régimen general)."
    elif name == "madrid_acciones":
        labels["0336"] = "Ganancias patrimoniales reducidas no exentas"
    elif name == "madrid_alquiler":
        labels["0154"] = "Suma de rendimientos netos reducidos del capital inmobiliario"
    elif name == "madrid_donativo":
        labels["0552"] = "Por donativos y otras aportaciones parte estatal"
        labels["0553"] = "Por donativos y otras aportaciones parte autonómica"
    expected = {key: _cents(response["resumen"][label]) for key, label in labels.items()}
    _check(expected, {key: _cents(v) for key, v in response["casillas"].items()})

    gross = backend.run(
        "Employment_gross_2025", "GrossEmploymentIncome2025", irpf.LIRPF,
        monetary_compensations=backend.money(facts["gross_employment_cents"]),
        taxable_travel_and_subsistence_allowances=backend.money(0),
        reclassified_as_business_income=backend.boolean(False), in_kind_income=backend.money(0),
    )
    facts["gross_employment_cents"] = int(gross.gross_employment_income)
    expenses = irpf._employment_expenses(backend, facts)
    net = int(irpf._net_work(backend, facts, expenses))
    actual = irpf.evaluate_irpf_2025(facts, backend="c" if backend is bridge else "python")
    _check({**actual, "employment_gross": facts["gross_employment_cents"], "net": net}, expected)


def test_imputacion_playa_2025(backend):
    # manual_extended.jsonl, irpf-2025-imputacion-playa-11 (official_manual).
    # Manual de Renta 2025, parte 1, pág. 806. Los cuatro inmuebles de
    # J.V.C. forman un solo caso. El panel recoge solo el apartamento de playa.
    no, yes, zero = backend.boolean(False), backend.boolean(True), backend.money(0)

    def impute(cadastral, *, home=False, revised=None, purchase=0, days=365):
        result = backend.run(
            "Imputed_income_2025", "ImputedRealEstateIncome2025", irpf.LIRPF,
            is_urban_estate=yes, is_rustic_estate_with_non_essential_constructions=no,
            affected_to_economic_activity=no, generates_capital_income=no,
            is_habitual_dwelling=backend.boolean(home), is_non_built_land=no,
            under_construction_or_not_susceptible_of_use=no,
            cadastral_value=backend.option(None if cadastral is None else backend.money(cadastral)),
            cadastral_value_notified=backend.boolean(cadastral is not None),
            value_verified_by_administration=zero, acquisition_or_consideration_value=backend.money(purchase),
            periods_since_collective_valuation_in_force=backend.option(
                None if revised is None else backend.integer(2025 - revised)
            ),
            imputed_days=backend.integer(days), tax_period_days=backend.integer(365),
            is_shared_use_right=no, shared_use_right_annual_days=backend.integer(0),
            shared_use_right_acquisition_price=zero,
        )
        return int(result.imputed_real_estate_income)

    home = impute(3_480_000, home=True)
    garage = impute(390_000, home=True)
    beach = impute(4_080_000, revised=2015)
    # A disposición del 1 de julio al 31 de agosto, antes del arrendamiento.
    apartment = impute(None, purchase=10_500_000, days=62)
    assert home == garage == 0
    assert beach * 10_000 == 4_080_000 * 110
    assert beach == 44_880
    assert apartment == 9_810
    assert home + garage + beach + apartment == 54_690


@pytest.mark.parametrize("month", ["abril", "octubre", "diciembre"])
def test_modelo_202_2026(backend, month):
    # aeat-2026/is.jsonl, solo los tres pagos de M (official_manual).
    data = json.loads(_pinned(
        "lis_official/cases.json", "732dc851e5c6540a4c9dacad4a7c0e9db7b7c02bb188e4f0d84713c238000816"
    ))
    assert data["aeat"]["prior"]["html_sha256"] == (
        "e9a053a72f2ab975593f1b35388b1b6e80caeeafcc9bcb348521c0298321396d"
    )
    case, = (c for c in data["prior"] if c["id"] == "M_" + month)
    result = backend.run(
        "Lis_instalment_payment", "LisPriorPeriodInstalmentPayment", "lis_2026",
        prior_period_gross_tax=backend.money(case["gross"]),
        prior_period_deductions_and_bonuses=backend.money(case["deductions"]),
        prior_period_withholdings_and_payments_on_account=backend.money(case["withholdings"]),
    )
    # La 01 es interna en Catala. Aquí se cotejan los datos de partida de M.
    _check({"01": case["gross"] - case["deductions"] - case["withholdings"],
            "03": int(result.instalment_payment_amount)}, case["expected"])


def _taxable_base(backend, price, *, discount=0, extras=0):
    zero = backend.money(0)
    result = backend.run(
        "Iva_taxable_base", "IvaTaxableBase", iva.PACKAGE,
        consideration_amount=backend.money(price),
        commissions_freight_transport_and_insurance_amount=backend.money(extras),
        prior_or_simultaneous_discounts_amount=backend.money(discount),
        price_deferral_interest_amount=zero, interest_excess_over_usual_market_amount=zero,
        subsidies_linked_to_price_amount=zero, taxes_and_levies_amount=zero,
        retained_perceptions_amount=zero, packaging_and_containers_amount=zero,
        debts_assumed_by_recipient_amount=zero, indemnities_amount=zero,
        sums_paid_in_name_and_on_behalf_of_client_amount=zero,
        vat_quota_not_expressly_charged_amount=zero,
        express_vat_repercussion_is_mandatory=backend.boolean(True),
        transaction_is_resolved_with_retained_perceptions=backend.boolean(False),
    )
    return int(result.taxable_base)


def _modified_base(backend, original, returned):
    zero = backend.money(0)
    result = backend.run(
        "Iva_base_modification", "IvaBaseReduction", iva.PACKAGE,
        taxable_base_before_reduction=backend.money(original),
        operation_void_amount=backend.money(returned),
        returned_reusable_packaging_amount=zero, post_operation_discounts_amount=zero,
        price_altered_amount=zero,
    )
    return int(result.modified_taxable_base)


def _import_deduction(backend, quota):
    module = backend.module("Iva_deduction_right", iva.PACKAGE)
    result = backend.run(
        "Iva_deduction_right", "IvaDeductionRight", iva.PACKAGE,
        quota_origin=backend.enum(module.IvaDeductibleQuotaOrigin, "ImportationOfGoods"),
        quota_amount=backend.money(quota), quota_repercutied_directly=backend.boolean(False),
        goods_used_in_operations_under_article_94_one=backend.boolean(True),
    )
    assert bool(result.deduction_right_arises) == (quota > 0)
    return int(result.deductible_quota_amount)


@pytest.mark.parametrize("quarter", [1, 2, 3, 4], ids=lambda q: f"vat-{q}-2026")
def test_manual_iva_2026(backend, quarter):
    # aeat-2026/manifest.json clasifica el fichero íntegro como official_manual.
    # El SHA es el de iva.jsonl sin transformar. Cada lectura da entradas nuevas.
    raw = _pinned(
        "ref_aeat_iva_2026.jsonl", "da20fcb7b3ce732f65d1105edaac1ed39e45955ed85648435ae37151db1f2a6f"
    )
    cases = {item["row"]["id"]: item for item in map(json.loads, raw.splitlines())}
    case = cases[f"vat-{quarter}-2026"]
    assert case["meta"]["kind"] == "manual" and case["row"]["year"] == 2026
    inputs = case["row"]["inputs"]
    expected = case["row"].pop("boxes")
    assert inputs["scope"] == "vat_quarter" and inputs["quarter"] == quarter

    # Manual práctico IVA 2026, cap. 9. Partir de la factura, antes de que
    # el panel agregue las operaciones, y llevar la base de Catala al 303.
    if quarter == 2:  # (12), pág. 291, descuento simultáneo
        base = _taxable_base(backend, 7_000_000, discount=300_000)
        assert base == inputs["sales"][0] == 6_700_000
        assert iva._tax_amount(backend, base, "GeneralRate", quarter) == 1_407_000
        inputs["sales"][0] = base
    if quarter == 3:  # (33), pág. 295, transporte y seguro
        base = _taxable_base(backend, 4_100_000, extras=50_000 + 50_000)
        assert base == inputs["sales"][2] == 4_200_000
        assert iva._tax_amount(backend, base, "GeneralRate", quarter) == 882_000
        inputs["sales"][2] = base

    if quarter in (2, 4):
        # (19/25) devolución parcial, págs. 292-294. (30/46) devolución
        # total de la venta del 3T, págs. 295 y 298. La operación (27) se
        # mantiene en el otro ajuste del segundo trimestre.
        if quarter == 2:
            original, returned, tax = inputs["intra_eu"][1], 600_000, -126_000
        else:
            original = cases["vat-3-2026"]["row"]["inputs"]["sales"][0]
            returned, tax = 300_000, -63_000
        correction = _modified_base(backend, original, returned) - original
        assert correction == inputs["sales_adjustments"][0]
        assert iva._tax_amount(backend, correction, "GeneralRate", quarter) == tax
        inputs["sales_adjustments"][0] = correction
        if quarter == 2:
            assert inputs["purchase_adjustments"] == [correction]
            inputs["purchase_adjustments"] = [correction]

    result = iva.assess(case, backend=backend)
    _check(result.executed, expected)
    # Solo en el 1T se aplica saldo pendiente. En los otros tres la
    # diferencia coincide con el resultado firmado que publica el Manual.
    difference = expected["before_credit"] if quarter == 1 else expected["result"]
    _check(result.official_boxes, {
        "27": expected["accrued"], "45": expected["deductible"],
        "46": difference, "64": difference, "66": difference,
        "69": expected["result"], "71": expected["result"],
    })
    if quarter <= 3:
        # (6), (11), (31). La vertical estándar calcula la cuota soportada.
        # Ejercitar además el derecho y liquidar con su salida, sin tomar
        # del oráculo ni el importe deducible ni el total del trimestre.
        amounts = result.executed
        imports = _import_deduction(backend, amounts["import_input"])
        assert imports == expected["import_input"]
        deductible = (
            imports + amounts["domestic_input"] + amounts["intra_eu_output"] + amounts["input_correction"]
        )
        assert deductible == expected["deductible"]
        pending = inputs["carry"] if inputs["apply_credit"] else 0
        settlement = backend.run(
            "Iva_period_settlement", "IvaPeriodSettlement", iva.PACKAGE,
            accrued_vat_amount=backend.money(amounts["accrued"]),
            deductible_vat_amount=backend.money(deductible),
            pending_compensation_from_previous_periods=backend.money(pending),
            taxpayer_opts_for_refund=backend.boolean(False), refund_option_available=backend.boolean(False),
        )
        balance = int(settlement.settlement_result)
        if inputs["apply_credit"]:
            assert balance == expected["before_credit"]
            balance = int(settlement.final_balance_after_compensation)
        assert balance == expected["result"]


def test_fronteras_y_fuzzing_iva():
    """Puerta técnica independiente. Ninguna de estas entradas cuenta como caso AEAT."""
    rng = Random(122)
    for value in (-1, 0, 1):
        for backend in (vc, bridge):
            assert _taxable_base(backend, value) == value
            assert _modified_base(backend, value, 0) == value
            assert _import_deduction(backend, value) == max(0, value)
    bridge.free()
    for _ in range(10_000):
        price, discount, extras, returned, quota = (
            rng.randint(-1_000_000_000, 1_000_000_000) for _ in range(5)
        )
        try:
            for backend in (vc, bridge):
                base = _taxable_base(backend, price, discount=discount, extras=extras)
                assert base == price + extras - discount
                assert _modified_base(backend, base, returned) == base - max(0, returned)
                assert _import_deduction(backend, quota) == max(0, quota)
        finally:
            bridge.free()


@pytest.mark.parametrize(("ticket", "module"), [
    ("W4-IVA-01", "Iva_taxable_base"),
    ("W4-IVA-03", "Iva_base_modification"),
    ("W4-IVA-05", "Iva_deduction_right"),
])
def test_cierres_de_los_modulos_promovidos(ticket, module):
    # collect_reports --strict valida los informes presentes. Comprobar
    # también que existen los cuatro y que corresponden al mismo módulo.
    for role in ("planner", "coder", "oracle", "auditor"):
        path = ROOT / "docs/ticket_reports" / f"{ticket}__{role}.json"
        report = json.loads(path.read_bytes())
        assert (report["ticket_id"], report["module"], report["role"]) == (ticket, module, role)
        assert report["checks_run"] and all(c["status"] == "ok" for c in report["checks_run"])
        assert not any(d["needs_adr"] or d["severity"] == "alta" for d in report["open_doubts"])
