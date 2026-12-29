"""Contrato HTTP y ejecución real de empresa sobre Catala 2026, sin servidor ni ficheros de salida."""

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

from fastapi import FastAPI
from fastapi.testclient import TestClient
import pytest

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.api.routes_empresa import router
from engine.api.schemas_empresa import EMPRESA_SCHEMAS_CATALOG
import vertical_catala as vc
import vertical_coverage

pytestmark = pytest.mark.synthetic_non_decisional
IVA = "/v1/iva/303/liquidar"
AUTO = "/v1/autonomos/130/liquidar"
SOCIOS = "/v1/sociedades/socios-sl/liquidar"
LIS = "/v1/sociedades/pago-fraccionado-202/liquidar"
CARGA = "/v1/carga-total/evaluar"
GOLDEN = ROOT / "tests/golden_aeat"
VAT_CASE = json.loads((GOLDEN / "ref_aeat_iva_2026.jsonl").read_text().splitlines()[0])["row"]
LIS_CASES = json.loads((GOLDEN / "lis_official/cases.json").read_text())
SELF = {
    "gross_business_income_cents": 3_600_000, "deductible_business_expenses_cents": 600_000,
    "quarter_net_income_cents": 1_000_000, "prior_year_net_income_cents": 2_000_000,
    "withheld_cents": 10_000,
}
PERSON = {
    "birth_date": "1980-01-01", "residence": "MD", "net_turnover_previous_period_cents": 150_000_000,
    "entity_meets_article_101": False, "entity_is_newly_created": False,
    "positive_base_period_ordinal": 0, "entity_is_asset_holding": False,
}
SL = {
    **PERSON, "salary_grid_cents": [0, 2_500_000], "annual_profit_before_salary_cents": 10_000_000,
    "share_capital_cents": 300_000, "legal_reserve_balance_cents": 60_000, "net_assets_cents": 10_000_000,
    "prior_year_losses_cents": 0, "freely_disposable_reserves_cents": 0,
    "research_and_development_assets_cents": 0, "participation_share": "1",
    "effective_control_family_holds_half": False, "effective_control_presumptions_rebutted": False,
    "effective_control_admin_proves": False, "is_director": True,
    "remuneration_system_set_in_bylaws": True, "annual_director_remuneration_maximum_cents": 10_000_000,
    "reta_chosen_base_cents": 200_000, "reta_group7_minimum_base_cents": 100_000,
}
OBLIGATION = {
    "net_turnover_previous_twelve_months_cents": 600_000_000,
    "entity_under_article_29_4_or_5": False, "period_instalment_option_exercised": False,
}
TOTAL = {
    **PERSON, "salary_cents": 2_500_000, "dividend_cents": 5_625_000, "social_security_cents": 756_000,
    "withholding_cents": 100_000, "is_director": True, "accounting_result_cents": 7_500_000,
    "adjustments_certified_complete": True, "reversal_of_non_deductible_expense_applies": False,
    "prior_period_loss_offset_cents": 0, "loss_offset_limit_certified": True,
    "entity_applies_article_105": False, "net_tax_adjustments_certified_nil": True,
    "entity_subject_to_article_30_bis": False,
}


@pytest.fixture(scope="module")
def client():
    app = FastAPI()
    app.include_router(router)
    with TestClient(app) as session:
        yield session


@pytest.fixture(scope="module")
def compiled(client):
    packages = ("lirpf_2026", "iva_2026", "lgss_2026", "lis_2026", "lsc_2026", "ccaa_2026")
    if not all(vc.available(package) for package in packages):
        subprocess.run(["scripts/clerk_slot.sh", "clerk", "build", *packages], cwd=ROOT, check=True)
    return client


def test_openapi_empresa(client):
    response = client.get("/openapi.json")
    assert response.status_code == 200
    spec = response.json()
    assert spec["openapi"].startswith("3.")
    assert set(spec["paths"]) == set(EMPRESA_SCHEMAS_CATALOG) == {IVA, AUTO, SOCIOS, LIS, CARGA}
    models = spec["components"]["schemas"]
    for path, methods in spec["paths"].items():
        operation = methods["post"]
        assert operation["tags"] == ["Empresa, Autónomos e IVA"]
        assert EMPRESA_SCHEMAS_CATALOG[path]["norma"] and EMPRESA_SCHEMAS_CATALOG[path]["impuesto"]
        for key in ("requestBody", "response"):
            body = operation[key] if key == "requestBody" else operation["responses"]["200"]
            name = body["content"]["application/json"]["schema"]["$ref"].split("/")[-1]
            model = models[name]
            assert model["additionalProperties"] is False
            for field in model["properties"].values():
                assert field["description"]
                if key == "requestBody":
                    assert re.search(r"(?:LIVA|RIVA|LIRPF|RIRPF|LGSS|LETA|LIS|LSC) arts?\. \d", field["description"])


def post(client, path, data):
    response = client.post(path, json=data)
    assert response.status_code == 200, response.text
    report = response.json()
    assert report["year"] == 2026 and report["unit"] == "EUR_cent"
    trace = report["trace"]
    assert trace and trace == sorted(trace, key=lambda entry: entry["scope"])
    coverage = vertical_coverage.load()
    for entry in trace:
        source = (ROOT / entry["path"]).read_bytes()
        assert entry["sha256"] == hashlib.sha256(source).hexdigest()
        assert entry["coverage_state"] == coverage[entry["path"]].state
        assert entry["calls"] > 0
        assert f'> Module {entry["module"]}\n'.encode() in source
        assert f'declaration scope {entry["scope"]}:'.encode() in source
    return report


def test_iva303_borrador_confirmado_y_traza(compiled):
    data = VAT_CASE["inputs"]
    report = post(compiled, IVA, data)
    assert report["borrador"] is None
    assert report["boxes"]["27"] == 2_308_800
    assert report["boxes"]["45"] == 1_680_000
    assert report["boxes"]["71"] == VAT_CASE["boxes"]["result"]
    assert report["boxes"]["23"] == "5.20"
    assert any(t["module"] == "Iva_period_settlement" and t["scope"] == "IvaPeriodSettlement"
               and t["coverage_state"] == "validado_aeat" for t in report["trace"])
    confirmed = post(compiled, IVA, data | {"confirmar_exportacion": True})
    assert confirmed["borrador"] == {k: v for k, v in report.items() if k != "borrador"}


def test_autonomos130_irpf_reta_y_exclusion(compiled):
    report = post(compiled, AUTO, SELF)
    assert report["boxes"]["19"] == 190_000
    assert report["values"]["irpf_activity_net_income"] == 2_850_000
    assert report["values"]["reta_monthly_quota"] > 0
    assert {"DirectBusinessNetIncome", "SsRetaMonthlyQuota", "QuarterlyInstallmentsMod130"} <= {
        t["scope"] for t in report["trace"]
    }
    exempt = post(compiled, AUTO, SELF | {"withheld_percentage": "0.70"})
    assert exempt["values"]["mod130_obliged"] is False and exempt["boxes"]["19"] is None


def test_autonomos_cuota_reducida_y_ventas(compiled):
    report = post(compiled, AUTO, SELF | {
        "registration_date": [2026, 1, 1], "reference_date": [2026, 6, 30],
        "reduced_quota_eligible": True, "monthly_reduced_quota_cents": 8856,
        "iva_sales_taxable_base_cents": 100_000,
    })
    assert report["values"]["reta_monthly_quota"] == 8856
    assert report["values"]["iva_accrued_quota"] == 21_000


def test_socios_sl_comparativa(compiled):
    report = post(compiled, SOCIOS, SL)
    assert report["optimum_salary_cents"] == 2_500_000
    assert [row["lis_net_tax"] for row in report["rows"]] == [2_500_000, 1_875_000]
    assert [row["partner_dividend"] for row in report["rows"]] == [7_500_000, 5_625_000]
    assert {"LisNetTax", "LscDividendDistribution", "SsRetaMonthlyQuota"} <= {
        t["scope"] for t in report["trace"]
    }
    partial = post(compiled, SOCIOS, SL | {"participation_share": "0.50", "salary_grid_cents": [0]})
    assert partial["rows"][0]["partner_dividend"] == 3_750_000
    assert partial["rows"][0]["partner_net_cash_cents"] is None
    assert partial["optimum_salary_cents"] is None


def test_socios_sl_no_optimiza_un_reparto_sin_reservas_para_id(compiled):
    report = post(compiled, SOCIOS, SL | {
        "research_and_development_assets_cents": 100_000, "salary_grid_cents": [0],
    })
    assert report["rows"][0]["lsc_distribution_permitted"] is False
    assert report["rows"][0]["lsc_blocked"] is True
    assert report["optimum_salary_cents"] is None


def test_modelo202_cuota_y_exencion(compiled):
    case = LIS_CASES["prior"][0]
    prior = post(compiled, LIS, OBLIGATION | {
        "prior_period_gross_tax_cents": case["gross"],
        "prior_period_deductions_and_bonuses_cents": case["deductions"],
        "prior_period_withholdings_and_payments_on_account_cents": case["withholdings"],
    })
    assert prior["boxes"] == {"03": case["expected"]["03"]}
    assert prior["period_instalment_modality_compulsory"] is False
    assert {t["scope"] for t in prior["trace"]} == {"LisInstalmentPaymentObligation", "LisPriorPeriodInstalmentPayment"}
    assert {(t["module"], t["coverage_state"]) for t in prior["trace"]} == {("Lis_instalment_payment", "validado_aeat")}
    exempt = post(compiled, LIS, OBLIGATION | {"entity_under_article_29_4_or_5": True})
    assert exempt["instalment_payment_required"] is False
    assert exempt["boxes"] == {} and exempt["instalment_payment_amount_cents"] is None


def test_modelo202_base(compiled):
    case = LIS_CASES["period"]
    report = post(compiled, LIS, OBLIGATION | {
        "net_turnover_previous_twelve_months_cents": case["turnover"],
        "partial_period_taxable_base_cents": case["partial_period_taxable_base"],
        "applicable_tax_rate": "0.23", "period_bonuses_cents": case["bonuses"],
        "withholdings_and_payments_on_account_cents": case["withholdings"],
        "prior_instalments_of_the_period_cents": case["prior_instalments"],
    })
    assert report["period_instalment_modality_compulsory"] is True
    assert report["boxes"] == case["expected"]
    assert report["instalment_payment_amount_cents"] == 870_000
    assert any(t["scope"] == "LisPeriodInstalmentPayment" and t["calls"] == 2 for t in report["trace"])


def test_carga_total_conserva_huecos_y_traza(compiled):
    report = post(compiled, CARGA, TOTAL)
    assert report == post(compiled, CARGA, TOTAL)
    terms = {(t["actor"], t["tax"]): t for t in report["terms"]}
    assert terms["sl", "impuesto_sociedades"]["amount_cents"] == 1_875_000
    assert terms["socio", "irpf_estatal"]["amount_cents"] > 0
    assert terms["sl", "iva"]["state"] == "unavailable"
    assert report["total_cents"] is None and report["subtotal_cents"] > 1_875_000
    assert report["recommendation_blockers"]
    assert any(t["module"] == "Lis_net_tax" and t["coverage_state"] == "auditado" for t in report["trace"])


@pytest.mark.parametrize("path,data,invalid", [
    (IVA, VAT_CASE["inputs"], {"quarter": 5}),
    (IVA, VAT_CASE["inputs"], {"rate_bps": 2100.0}),
    (IVA, VAT_CASE["inputs"], {"sales": [True]}),
    (IVA, VAT_CASE["inputs"], {"confirmar_exportacion": "true"}),
    (AUTO, SELF, {"withheld_percentage": "1.01"}),
    (AUTO, SELF, {"annual_period_months": 0}),
    (AUTO, SELF, {"reduced_quota_eligible": True}),
    (AUTO, SELF, {"reference_date": [2026, 2, 29]}),
    (SOCIOS, SL, {"salary_grid_cents": [-1]}),
    (SOCIOS, SL, {"salary_grid_cents": [10_000_001]}),
    (LIS, OBLIGATION, {"applicable_tax_rate": 0.25}),
    (LIS, OBLIGATION, {"partial_period_taxable_base_cents": 100}),
    (LIS, OBLIGATION, {"net_turnover_previous_twelve_months_cents": 1_000_000_000}),
    (CARGA, TOTAL, {"residence": "XX"}),
    (CARGA, TOTAL, {"birth_date": "2026-02-29"}),
])
def test_rechaza_invalidos_y_extras(compiled, path, data, invalid):
    assert compiled.post(path, json=data | invalid).status_code == 422
    response = compiled.post(path, json=data | {"desconocido": 0})
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "extra_forbidden"
