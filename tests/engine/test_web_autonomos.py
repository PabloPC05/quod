from __future__ import annotations

import json
import threading
import urllib.error
import urllib.request

import pytest

from web import server


@pytest.fixture(scope="module")
def http_server():
    instance = server.make_server("127.0.0.1", 0)
    thread = threading.Thread(target=instance.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{instance.server_port}"
    instance.shutdown()
    instance.server_close()
    thread.join(timeout=2)


def request(base: str, path: str, payload: dict | None = None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(base + path, data=data, headers={"Content-Type": "application/json"})
    try:
        response = urllib.request.urlopen(req, timeout=180)
    except urllib.error.HTTPError as error:
        response = error
    return response.status, json.loads(response.read())


def professional(**overrides):
    return {
        "case_id": "profesional-web", "territory": "GA", "estimation_method": "simplified",
        "gross_business_income": 52000, "deductible_business_expenses": 14000,
        "net_income_before_provisions": 38000, "withheld": 7800, "quarter_net_income": 9500,
        "prior_year_net_income": 32000, "social_security_contributions": 3900,
        "iva_sales_taxable_base": 13000, "iva_deductible_vat": 1900,
        "iva_pending_compensation": 0, "iva_rate_bps": 2100, "quarter": 1,
        "professional_activity": True,
        "irpf": {"birth_date": "1985-06-15", "professional_withholding": {
            "start_up_tax_period_index": 5, "activity_exercised_in_year_before_start": True,
            "start_up_conditions_communicated_to_payer": False, "four_supports_seven_percent": False}},
        **overrides,
    }


def test_evaluacion_profesional_irpf_130_iva_reta_y_verificacion(http_server):
    status, data = request(http_server, "/api/autonomos/evaluate", professional())
    assert status == 200, data
    assert data["irpf"]["status"] == "calculated"
    assert data["irpf"]["state_tax_cents"] is not None
    assert data["irpf"]["regional_tax_cents"] is not None
    assert data["modelo130"]["payment_cents"] >= 0
    assert data["reta"]["monthly_provisional_quota_cents"] > 0
    assert data["iva303"]["executed"]["accrued"] > 0
    assert data["validado_aeat"] is False
    assert data["module_verification"]["irpf"]["validado_aeat"] is False
    assert all(not row["validado_aeat"] for row in data["module_verification"]["reta"].values())
    verified = {"coverage_state": "validado_aeat", "auditado": True, "validado_aeat": True}
    assert data["module_verification"]["iva303"] == {
        "iva_tax_rate": verified,
        "iva_period_settlement": verified,
    }


def test_comercio_sin_retencion_modelos_130_303_y_compensacion(http_server):
    status, data = request(http_server, "/api/autonomos/evaluate", professional(
        professional_activity=False, irpf=None, withheld=0, iva_sales_taxable_base=17000,
        iva_deductible_vat=2600, iva_prorrata_percent=50, iva_pending_compensation=300, quarter_net_income=10000))
    assert status == 200, data
    assert data["modelo130"]["obliged"] is True
    assert data["modelo130"]["payment_cents"] >= 0
    assert data["iva303"]["executed"]["accrued"] == 357000
    assert data["iva_prorrata_percent"] == 50
    assert data["iva303"]["executed"]["deductible"] == 130000


def test_tarifa_plana_y_regularizacion_reta_anual(http_server):
    status, data = request(http_server, "/api/autonomos/evaluate", professional(
        tarifa_plana=True, provisional_monthly_quota_cents=8000,
        provisional_contribution_base_cents=70000, chosen_base_cents=70000,
        reduced_quota_eligible=True))
    assert status == 200, data
    assert data["reta"]["reduced_quota_applies"] is True
    assert data["reta"]["monthly_provisional_quota_cents"] == 8856
    assert data["reta"]["monthly_definitive_quota_cents"] >= 0
    assert "regularisation_difference_cents" in data["reta"]
    assert "amount_due_cents" in data["reta"] and "refund_due_cents" in data["reta"]


def test_comparador_modalidades_reta_plan_pensiones_y_130(http_server):
    status, data = request(http_server, "/api/autonomos/plan", professional(pension_plan_contribution=1500))
    assert status == 200, data
    assert set(data["scenarios"]) == {"simplified_general", "normal_general", "simplified_reduced_quota"}
    assert data["scenarios"]["simplified_general"]["modelo130_payment_cents"] >= 0
    assert data["scenarios"]["simplified_reduced_quota"]["reta_monthly_quota_cents"] >= 0
    assert data["scenarios"]["simplified_general"]["simplified_expenses_cents"] >= 0
    assert data["scenarios"]["normal_general"]["simplified_expenses_cents"] == 0
    assert data["validado_aeat"] is False


def test_importa_resumen_de_modelos_130_y_303(http_server):
    status, data = request(http_server, "/api/autonomos/import", {
        **professional(), "modelo130": {"quarter_net_income": 9000, "withheld": 1000},
        "modelo303": {"sales_taxable_base": 12000, "deductible_vat": 1700, "rate_bps": 2100},
    })
    assert status == 200, data
    assert data["imported"] is True
    assert data["source_sections"] == ["modelo130", "modelo303"]
    assert data["evaluation"]["iva303"]["executed"]["accrued"] == 252000


@pytest.mark.parametrize("payload,fragment", [
    (professional(territory="NA"), "territory no soportado"),
    (professional(estimation_method="objetiva"), "estimation_method"),
    (professional(iva_rate_bps=1750), "iva_rate_bps"),
    (professional(iva_prorrata_percent=101), "iva_prorrata_percent"),
    (professional(tarifa_plana="sí"), "tarifa_plana"),
])
def test_rechaza_entradas_invalidas(http_server, payload, fragment):
    status, data = request(http_server, "/api/autonomos/evaluate", payload)
    assert status == 400
    assert fragment in data["error"]


def test_ui_publica_pestana_y_formulario_fase_2(http_server):
    with urllib.request.urlopen(http_server + "/", timeout=10) as response:
        html = response.read().decode()
    assert "Autónomos (Fase 2)" in html
    assert 'id="autonomoForm"' in html
    assert "Modelo 130 / 303" in html
    assert "cuota reducida" in html
