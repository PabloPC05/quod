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
