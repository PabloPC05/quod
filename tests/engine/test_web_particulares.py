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
        "territory": territory,
        "birth_date": "1985-06-15",
        "salary": 42_000,
        "social_security": 2_700,
        "movable_income": 250,
        "rental_income": 0,
        "capital_gains": 0,
        "pension_contribution": 1_500,
        "mortgage_pre2013": 0,
        "donations": 100,
        "liquidity": 5_000,
    }


def test_http_publica_las_15_ccaa_y_la_ui_no_excluye_comunidades(http_server):
    status, data = request(http_server, "/api/territories")
    assert status == 200
    assert [row["code"] for row in data["territories"]] == list(server.facts.SUPPORTED_IRPF_RESIDENCES)
    assert len(data["territories"]) == 15
    assert data["out_of_scope"] == ["territorios forales"]
    with urllib.request.urlopen(http_server + "/", timeout=10) as response:
        html = response.read().decode()
    assert "15 comunidades autónomas de régimen común" in html
    assert "Revisar 2022–2025" in html
    assert "Importar y contrastar" in html


@pytest.mark.parametrize("territory", ["AN", "AR", "AS", "IB", "LR", "MC", "CV", "MD"])
def test_evaluate_y_planifica_en_distintas_ccaa(http_server, territory):
    status, evaluated = request(http_server, "/api/evaluate", profile(territory))
    assert status == 200, evaluated
    assert evaluated["territory"] == territory
    assert evaluated["total_tax_cents"] == evaluated["state_tax_cents"] + evaluated["regional_tax_cents"]
    assert {row["box"] for row in evaluated["box_traceability"]} >= {"0505", "0545", "0546", "0570", "0571", "0595", "0670"}
    assert all(row["source"].startswith("vertical_irpf.Assessment.") for row in evaluated["box_traceability"])


def test_importa_json_de_datos_fiscales_y_texto_modelo100(http_server):
    common = {"territory": "MD", "exercise": 2025, "birth_date": "1985-06-15"}
    status, data = request(http_server, "/api/import-modelo100", {
        **common, "casillas": {"0003": "42000,00", "0013": "2700,00", "0670": "5000,00"},
    })
    assert status == 200, data
    assert data["evaluated"] is True
    assert {row["box"] for row in data["comparison"]} == {"0003", "0013", "0670"}
    assert next(row for row in data["comparison"] if row["box"] == "0670")["comparable"] is True

    status, text_result = request(http_server, "/api/import-modelo100", {
        **common, "text": "0003: 42.000,00\n0013: 2.700,00\n0670: 5.000,00",
    })
    assert status == 200, text_result
    assert text_result["evaluated"] is True
    assert text_result["declared_boxes"]["0670"] == 500_000


@pytest.mark.parametrize("year", [2022, 2023, 2024, 2025])
def test_revision_individual_usa_lgt_y_distingue_prescripcion_rectificacion_y_recargos(http_server, year):
    status, reviewed = request(http_server, "/api/review-past-return", {
        "exercise": year,
        "voluntary_deadline": f"{year + 1}-06-30",
        "review_date": f"{year + 3}-01-15",
        "declared_tax_cents": 1_000_000,
        "recomputed_tax_cents": 1_100_000,
        "interest_rate": "0.040625",
    })
    assert status == 200, reviewed
    assert reviewed["exercise"] == year
    assert reviewed["verdict"] == "REGULARIZATION_EXTEMPORANEOUS"
    assert reviewed["surcharge_cents"] > 0 and reviewed["interest_cents"] > 0
    assert "LgtLateFilingSurcharge" in reviewed["scope_runs"]


def test_revision_lote_cubre_2022_2025_y_expone_prescripcion_y_art1203(http_server):
    rows = [
        {"exercise": year, "voluntary_deadline": f"{year + 1}-06-30", "review_date": "2026-01-15",
         "declared_tax_cents": 1_000_000, "recomputed_tax_cents": 900_000, "interest_rate": "0.040625"}
        for year in range(2022, 2026)
    ]
    rows[0]["changes_filing_modality"] = True
    status, data = request(http_server, "/api/review-past-returns", {"returns": rows})
    assert status == 200, data
    assert [row["exercise"] for row in data["returns"]] == [2022, 2023, 2024, 2025]
    assert data["returns"][0]["verdict"] == "MODALITY_LOCKED_OUT_OF_TERM"
    assert "LIRPF art. 83.2" in data["returns"][0]["legal_references"]
    assert data["returns"][1]["verdict"] == "RECTIFICATION_REFUND"
    assert "LGT art. 120.3" in data["returns"][1]["legal_references"]
    assert data["potential_refund_cents"] == 300_000

    prescribed = {**rows[0], "review_date": "2028-07-01", "changes_filing_modality": False}
    status, result = request(http_server, "/api/review-past-return", prescribed)
    assert status == 200 and result["prescribed"] is True


@pytest.mark.parametrize("territory", ["GA", "MD", "CV"])
def test_optimizador_devuelve_informe_con_trazabilidad_de_casillas(http_server, territory):
    status, data = request(http_server, "/api/optimize", profile(territory))
    assert status == 200, data
    assert data["verified_recommendation"] is True
    assert data["saving_cents"] > 0
    assert data["requested_levers"] == ["pension_plan_contribution"]
    assert {row["box"] for row in data["box_traceability"]} == {"0570", "0571"}
    assert all(row["baseline_cents"] is not None and row["optimum_cents"] is not None
               for row in data["box_traceability"])


def test_optimizador_rechaza_palanaca_sin_hechos_y_palancas_desconocidas(http_server):
    status, data = request(http_server, "/api/optimize", {**profile(), "enabled_levers": ["joint_filing"]})
    assert status == 400 and "spouse_case" in data["error"]
    status, data = request(http_server, "/api/optimize", {**profile(), "enabled_levers": ["no_existe"]})
    assert status == 400 and "palancas desconocidas" in data["error"]
