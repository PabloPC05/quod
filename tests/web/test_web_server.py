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


def profile(territory: str = "GA"):
    return {
        "territory": territory, "birth_date": "1985-06-15", "salary": 42000,
        "social_security": 2700, "movable_income": 250, "rental_income": 0,
        "capital_gains": 0, "pension_contribution": 1500,
        "mortgage_pre2013": 0, "donations": 100, "liquidity": 5000,
    }


def test_root_and_territories(http_server):
    with urllib.request.urlopen(http_server + "/", timeout=10) as response:
        assert response.status == 200
        assert "simulación" in response.read().decode().lower()
    status, data = request(http_server, "/api/territories")
    assert status == 200
    assert [item["code"] for item in data["territories"]] == list(server.facts.SUPPORTED_IRPF_RESIDENCES)
    assert all("auditado" in item and "validado_aeat" in item for item in data["territories"])
    status, health = request(http_server, "/api/health")
    assert status == 200 and health["solve_in_production_blocked"] is True
    assert len(health["territories"]) == 15 and health["validado_aeat"] is False
    assert health["validado_aeat_count"] >= 9 and len(health["validado_aeat_modules"]) == health["validado_aeat_count"]


@pytest.mark.parametrize("territory", ["GA", "MD", "CV"])
def test_evaluate_calcula_cuotas_con_motor_catala(http_server, territory):
    status, data = request(http_server, "/api/evaluate", profile(territory))
    assert status == 200, data
    assert data["state_tax_cents"] is not None
    assert data["regional_tax_cents"] is not None
    assert data["total_tax_cents"] == data["state_tax_cents"] + data["regional_tax_cents"]
    assert data["validado_aeat"] is False
    assert data["terms"] and data["citations"]


def test_evaluate_compara_individual_y_conjunta_con_conyuge(http_server):
    data = profile("CV")
    data["spouse"] = {"birth_date": "1986-08-20", "salary": 18000, "social_security": 1200}
    status, result = request(http_server, "/api/evaluate", data)
    assert status == 200, result
    assert result["filing_options"]["individual_total_cents"] > 0
    assert result["filing_options"]["joint_total_cents"] > 0


def test_optimize_usa_liquidez_y_recomienda_pension_con_ahorro(http_server):
    status, data = request(http_server, "/api/optimize", profile())
    assert status == 200, data
    assert data["verified_recommendation"] is True
    assert data["saving_cents"] > 0
    assert 0 <= data["cash_cost_cents"] <= 500000
    assert data["levers"] and data["citations"]
    assert data["validado_aeat"] is False
    assert "validado_aeat = 0" in data["validation_notice"]


@pytest.mark.parametrize("payload", [
    {**profile(), "territory": "NA"},
    {**profile(), "salary": -1},
    {**profile(), "birth_date": "n/a"},
    {**profile(), "capital_gains": 1000},
])
def test_rechaza_entradas_invalidas_con_400(http_server, payload):
    status, data = request(http_server, "/api/evaluate", payload)
    assert status == 400
    assert "error" in data


def test_compare_filing_conecta_vertical_irpf_y_devuelve_cuantias_exactas(http_server):
    status, data = request(http_server, "/api/compare-filing", {
        "spouse_a": profile("MD"),
        "spouse_b": {"territory": "MD", "birth_date": "1986-08-20", "salary": 18000,
                     "social_security": 1200},
    })
    assert status == 200, data
    assert data["backend"] in ("c", "python")
    assert data["individual_total_cents"] > 0 and data["joint_total_cents"] > 0
    assert data["individual_total_euros"] == f'{data["individual_total_cents"] // 100}.{data["individual_total_cents"] % 100:02d}'
    assert data["savings_cents"] == abs(data["individual_total_cents"] - data["joint_total_cents"])
    assert data["recommended_modality"] in ("individual", "joint")
    assert data["validado_aeat"] is False


@pytest.mark.parametrize("payload", [{}, {"spouse_a": profile(), "spouse_b": {**profile(), "territory": "XX"}}])
def test_compare_filing_rechaza_entrada_invalida(http_server, payload):
    status, data = request(http_server, "/api/compare-filing", payload)
    assert status == 400 and "error" in data


def test_import_modelo100_evalua_case_real_y_contrasta_casillas(http_server):
    status, data = request(http_server, "/api/import-modelo100", {
        "territory": "MD", "exercise": 2025, "birth_date": "1985-06-15",
        "casillas": {"0003": "42000,00", "0013": "2700,00", "0670": "5000,00", "0524": "80,00"},
    })
    assert status == 200, data
    assert data["evaluated"] is True and data["backend"] in ("c", "python")
    assert {item["box"] for item in data["comparison"]} == {"0003", "0013", "0524", "0670"}
    assert any(item["box"] == "0670" and item["comparable"] for item in data["comparison"])
    assert "0524" in data["out_of_scope_boxes"]
    assert data["missing_fields"] and data["validado_aeat"] is False


@pytest.mark.parametrize("payload", [
    {"territory": "MD", "exercise": 2025, "birth_date": "1985-01-01", "casillas": {"0003": 12.5}},
    {"territory": "ZZ", "exercise": 2025, "birth_date": "1985-01-01", "casillas": {"0003": "100"}},
])
def test_import_modelo100_rechaza_entrada_invalida(http_server, payload):
    status, data = request(http_server, "/api/import-modelo100", payload)
    assert status == 400 and "error" in data


def test_import_modelo100_rechaza_booleano_no_tipado(http_server):
    status, data = request(http_server, "/api/import-modelo100", {
        "territory": "MD", "exercise": 2025, "birth_date": "1985-01-01",
        "casillas": {"0003": "100"}, "transitional_home_eligible": "sí",
    })
    assert status == 400 and "booleano" in data["error"]


def test_review_past_return_usa_scopes_lgt_catala(http_server):
    status, data = request(http_server, "/api/review-past-return", {
        "exercise": 2022, "voluntary_deadline": "2023-06-30", "review_date": "2025-01-01",
        "declared_tax_cents": 1_000_000, "recomputed_tax_cents": 1_100_000,
        "interest_rate": "0.040625",
        "surcharge_paid_within_voluntary_period": True,
        "tax_paid_within_voluntary_period": True,
    })
    assert status == 200, data
    assert data["verdict"] == "REGULARIZATION_EXTEMPORANEOUS"
    assert data["surcharge_cents"] > 0 and data["interest_cents"] > 0
    assert data["surcharge_reduction_25_percent_applied"] is True
    assert "LgtLateFilingSurcharge" in data["scope_runs"]
    assert "LgtDefaultInterestAmount" in data["scope_runs"]
    assert data["prescription_deadline"] == "2027-07-01"
    assert data["total_cost_cents"] == 100_000 + data["surcharge_cents"] + data["interest_cents"]


@pytest.mark.parametrize("payload", [
    {"exercise": 2021, "voluntary_deadline": "2023-06-30", "review_date": "2024-01-01", "declared_tax_cents": 0, "recomputed_tax_cents": 0},
    {"exercise": 2024, "voluntary_deadline": "bad", "review_date": "2024-01-01", "declared_tax_cents": 0, "recomputed_tax_cents": 0},
])
def test_review_past_return_rechaza_entrada_invalida(http_server, payload):
    status, data = request(http_server, "/api/review-past-return", payload)
    assert status == 400 and "error" in data


def test_review_past_return_rechaza_flags_no_booleanos(http_server):
    status, data = request(http_server, "/api/review-past-return", {
        "exercise": 2022, "voluntary_deadline": "2023-06-30", "review_date": "2024-01-01",
        "declared_tax_cents": 100, "recomputed_tax_cents": 101,
        "tax_paid_within_voluntary_period": "sí",
    })
    assert status == 400 and "booleano" in data["error"]


def test_new_vertical_endpoints_return_catala_results(http_server):
    historical = request(http_server, "/api/historical-irpf", {"tax_year": 2022, "region": "MD", "gross_employment_cents": 4_200_000, "social_security_cents": 270_000})
    assert historical[0] == 200 and historical[1]["backend"] in ("c", "python")
    assert historical[1]["validado_aeat"] is False and "validation_notice" in historical[1]

    autonomous = request(http_server, "/api/autonomos", {})
    assert autonomous[0] == 200 and autonomous[1]["backend"] in ("c", "python")
    assert "assessment" in autonomous[1] and autonomous[1]["validado_aeat"] is False

    vat = request(http_server, "/api/iva303", {"row": {"id": "web", "inputs": {"scope": "vat_quarter", "quarter": 1, "rate_bps": 2100, "sales": [100000], "intra_eu": [], "domestic_purchases": [50000], "imports": 0, "surcharge_subset": 0, "carry": 0, "apply_credit": False}, "boxes": {"accrued": 21000, "deductible": 10500}}})
    assert vat[0] == 200 and vat[1]["backend"] in ("c", "python")
    assert "official_boxes" in vat[1]["result"] and vat[1]["validado_aeat"] is False

    socios_payload = {"salary_cents": 100000, "case": {
        "annual_profit_before_salary_cents": 1000000, "share_capital_cents": 300000,
        "legal_reserve_balance_cents": 0, "net_assets_cents": 1000000,
        "prior_year_losses_cents": 0, "freely_disposable_reserves_cents": 0,
        "research_and_development_assets_cents": 0, "participation_share": "1",
        "effective_control_family_holds_half": False, "effective_control_presumptions_rebutted": False,
        "effective_control_admin_proves": False, "is_director": False,
        "remuneration_system_set_in_bylaws": True, "annual_director_remuneration_maximum_cents": 1000000,
        "net_turnover_previous_period_cents": 1000000,
        "reta_general_table": [[0, None, 100000, 495000]], "general_regime_minimum_base_cents": 100000,
        "reta_chosen_base_cents": 100000, "reta_contingency_rates": [["CommonContingencies", "0.28", "0"]],
    }}
    socios = request(http_server, "/api/socios-sl", socios_payload)
    assert socios[0] == 200 and socios[1]["backend"] in ("c", "python")
    assert "lsc_blocked" in socios[1]["result"] and socios[1]["validado_aeat"] is False

    patrimonio = request(http_server, "/api/patrimonio", {"assets_cents": 0})
    assert patrimonio[0] == 200 and patrimonio[1]["backend"] in ("c", "python")
    assert "ip_tax_due_cents" in patrimonio[1]["result"] and patrimonio[1]["validado_aeat"] is False

    donation = request(http_server, "/api/donaciones", {"amount_cents": 1_000_000, "region": "state"})
    assert donation[0] == 200 and donation[1]["backend"] in ("c", "python")
    assert "tax_due_cents" in donation[1]["result"] and donation[1]["validado_aeat"] is False
