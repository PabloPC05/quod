"""Contrato HTTP real con datos sintéticos. Requiere clerk build para las liquidaciones."""

import json
import os
import stat
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pymupdf
import pytest
from fastapi import APIRouter
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.api import create_app
import irpf_ccaa
import modelo100_export
from test_ingest_pipeline import doc
from test_mcp_server import case

pytestmark = pytest.mark.synthetic_non_decisional
BASE = "/v1/irpf/"
SESSIONS = BASE + "2025/sesiones/"
HEADERS = {"X-Quod-Token": "token-local-de-prueba"}
IDENTITY_FIELDS = {"nif", "apellidos_nombre", "fecha_nacimiento", "sexo", "estado_civil"}
WORK = {"birth_date": "1990-01-01", "gross_employment_cents": 3_000_000}


@pytest.fixture
def client(tmp_path):
    with TestClient(create_app(token=HEADERS["X-Quod-Token"], work_root=tmp_path), headers=HEADERS) as test:
        yield test


def test_discovery_token_and_openapi(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("QUOD_API_TOKEN", raising=False)
    client = TestClient(create_app(work_root=tmp_path))
    out, err = capsys.readouterr()
    token = err.strip().removeprefix("QUOD_API_TOKEN=")
    assert not out and len(token) >= 40
    for url in ("/health", "/docs", "/redoc", "/openapi.json"):
        response = client.get(url)
        assert response.status_code == 200 and token not in response.text
    schema = client.get("/openapi.json").json()
    assert schema["openapi"].startswith("3.")
    assert schema["components"]["securitySchemes"]["QuodToken"]["name"] == "X-Quod-Token"
    for path, methods in schema["paths"].items():
        if not path.startswith("/v1/"):
            continue
        for method, operation in methods.items():
            assert {"QuodToken": []} in operation["security"]
            for headers in ({}, HEADERS):
                result = client.request(method, path, headers=headers, content=b"{")
                assert result.status_code == 401 and token not in result.text
                assert result.headers["WWW-Authenticate"] == "X-Quod-Token"
                assert "X-Quod-Token" in result.json()["detail"]
                assert HEADERS["X-Quod-Token"] not in result.text
    models = schema["components"]["schemas"]
    salary = models["Irpf2025"]["properties"]["gross_employment_cents"]
    assert all(term in salary["description"] for term in ("BOE", "17.1", "céntimos"))
    assert "23.2.a" in models["Property"]["properties"]["rent_reduction_percentage"]["description"]
    summary = client.get("/v1/esquemas", headers={"X-Quod-Token": token}).json()
    assert sum(summary["cobertura"].values()) == client.get("/health").json()["modulos"]
    assert summary["cobertura"]["auditado"] > 0 and summary["cobertura"]["validado_aeat"] > 0
    direct = next(row for row in summary["endpoints"] if row["ruta"] == BASE + "2025/liquidar")
    assert direct["modulos_de_referencia"]["State_gross_tax_2025"] == "validado_aeat"
    assert direct["modulos_de_referencia"]["Real_estate_income_2025"] == "auditado"
    assert {row["ruta"] for row in summary["endpoints"]} == {p for p in schema["paths"] if p.startswith("/v1/")}


def test_read_contract(client, tmp_path):
    summary = client.get("/v1/esquemas").json()
    schema = summary["declarante_schema"]
    assert set(schema["required"]) == schema["properties"].keys() == IDENTITY_FIELDS
    assert schema["additionalProperties"] is False
    assert all(field["type"] == "string" for field in schema["properties"].values())
    assert schema["properties"]["fecha_nacimiento"]["format"] == "date"
    assert schema["properties"]["sexo"]["enum"] == ["H", "M"]
    assert schema["properties"]["estado_civil"]["enum"] == ["1", "2", "3", "4"]
    spec = client.get("/openapi.json").json()
    operation = spec["paths"][SESSIONS + "leer"]["post"]["description"]
    field = spec["components"]["schemas"]["ReadSession"]["properties"]["declarante"]
    for description in (field["description"], operation):
        assert all(key in description for key in IDENTITY_FIELDS | {"YYYY-MM-DD"})
    for description in (summary["work_root"], operation):
        assert all(term in description for term in ("work_root", "--work-root", "QUOD_MCP_ROOT", "directorio de trabajo"))
        assert str(tmp_path) not in description


def test_environment_token(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("QUOD_API_TOKEN", HEADERS["X-Quod-Token"])
    client = TestClient(create_app(work_root=tmp_path))
    assert not capsys.readouterr().err
    assert client.get("/v1/esquemas", headers=HEADERS).status_code == 200
    assert client.get("/v1/esquemas", headers=list(HEADERS.items()) * 2).status_code == 401


def test_optional_routers_share_auth_and_discovery(monkeypatch, tmp_path):
    for name, prefix in (("empresa", "/v1/empresa"), ("patrimonio", "/patrimonio")):
        module = ModuleType("engine.api.routes_" + name)
        module.router = APIRouter(prefix=prefix)
        module.router.add_api_route("/prueba", lambda: {"ok": True}, methods=["GET"])
        monkeypatch.setitem(sys.modules, module.__name__, module)
    client = TestClient(create_app(token=HEADERS["X-Quod-Token"], work_root=tmp_path))
    routes = client.get("/v1/esquemas", headers=HEADERS).json()["endpoints"]
    for path in ("/v1/empresa/prueba", "/v1/patrimonio/prueba"):
        assert client.get(path).status_code == 401
        assert client.get(path, headers=HEADERS).json() == {"ok": True}
        assert path in {row["ruta"] for row in routes}


@pytest.mark.parametrize("host", ["0.0.0.0", "::", "192.168.1.1"])
def test_no_public_bind(host):
    run = subprocess.run([sys.executable, "-m", "engine.api", "--host", host], capture_output=True,
                         timeout=30, text=True, env={**os.environ, "QUOD_API_TOKEN": "test"})
    assert run.returncode == 2 and "--host" in run.stderr


@pytest.fixture
def proposal(tmp_path, case):
    quote = "Abono de intereses en cuenta  100,00  Ret. IRPF  14,00"
    _, pdf = doc("banco.pdf", "Certificado fiscal 2025", quote, "Total intereses 100,00", "Total retenciones 14,00")
    (tmp_path / "banco.pdf").write_bytes(pdf)
    row = {"kind": "interest_income", "raw_quote": quote, "page": 1,
           "gross_cents": 10000, "withholding_cents": 1400}
    return dict(case, documentos=["sueldo.json", "banco.pdf"], propuestas={"documento-2.pdf": [row]})


@pytest.mark.parametrize("region", ["Madrid", "Galicia"])
def test_confirm_calculate_xml_and_report(client, tmp_path, proposal, region):
    response = client.post(SESSIONS + "leer", json=dict(proposal, ccaa=region))
    assert response.status_code == 200, response.text
    assert all(secret not in response.text for secret in ("00000000T", "PRUEBA FICTICIA", str(tmp_path)))
    draft = response.json()
    prefix = SESSIONS + draft["session_id"] + "/"
    question, = draft["preguntas"]
    assert "no_lo_se" in question["opciones"]
    assert client.post(prefix + "calcular", json={"confirmation_token": "inventado"}).status_code == 409
    args = {"confirmado": True, "respuestas": {question["question_id"]: "no lo sé"}}
    blocked = client.post(prefix + "confirmar", json=args)
    assert blocked.status_code == 409 and blocked.json()["detail"]["estado"] == "bloqueado"
    assert client.post(prefix + "confirmar", json={"confirmado": True}).status_code == 409
    preview = client.post(prefix + "confirmar", json={
        "confirmado": False, "respuestas": {question["question_id"]: "si"}}).json()
    assert preview["estado"] == "vista_previa" and "confirmation_token" not in preview
    assert all(row["pagina"] == 1 and row["efecto_euros"].endswith(" €") for row in preview["partidas"])
    confirmed = client.post(prefix + "confirmar", json={"confirmado": True}).json()
    assert confirmed["partidas"] == preview["partidas"]
    credential = {"confirmation_token": confirmed["confirmation_token"]}
    result = client.post(prefix + "calcular", json=credential).json()
    assert result["resultado_centimos"] == preview["resultado_centimos"] == result["casillas_centimos"]["0670"]
    assert result["casillas_centimos"]["0040"] == 10_000 and "palancas" in result
    xml = client.post(prefix + "xml", json=credential).json()
    assert xml["xsd"] == "Renta2025.xsd" and xml["validado_xsd"] and not xml["presentado"]
    path = tmp_path / xml["archivo"]
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    modelo100_export.validar_xml(path.read_bytes())
    args = dict(credential, generated_on="2026-12-01")
    report = client.post(prefix + "justificante", json=args).json()
    second = client.post(prefix + "justificante", json=args).json()
    assert report["package_sha256"] == second["package_sha256"]
    assert set(report["archivos"]) == {"tex", "pdf", "md"}
    for extension, name in report["archivos"].items():
        path = tmp_path / name
        assert path.stat().st_size and stat.S_IMODE(path.stat().st_mode) == 0o600
        assert path.read_bytes() == (tmp_path / second["archivos"][extension]).read_bytes()
    with pymupdf.open(tmp_path / report["archivos"]["pdf"]) as pdf:
        assert pdf.page_count > 0
    client.post(prefix + "confirmar", json={"confirmado": False}).raise_for_status()
    for operation in ("calcular", "xml", "justificante"):
        response = client.post(prefix + operation, json=args if operation == "justificante" else credential)
        assert response.status_code == 409 and credential["confirmation_token"] not in response.text


@pytest.mark.parametrize("changes", [
    {"estado_civil": 1}, {"estado_civil": "5"}, {"sexo": "X"},
    {"fecha_nacimiento": "1980-02-31"}, {"fecha_nacimiento": "19800305"},
    {"campo_privado": "secreto"},
])
def test_invalid_identity_is_actionable_and_private(client, tmp_path, case, changes):
    path = tmp_path / case["declarante"]
    path.write_text(json.dumps({**json.loads(path.read_text()), **changes}))
    response = client.post(SESSIONS + "leer", json=case)
    assert response.status_code == 422
    detail = response.json()["detail"]
    assert detail["codigo"] == "declarante_invalido"
    assert all(key in detail["mensaje"] for key in IDENTITY_FIELDS | {"cadena", '"1"', '"2"', '"3"', '"4"'})
    for secret in ("00000000T", "PRUEBA FICTICIA", "1980", "campo_privado", "secreto", str(tmp_path)):
        assert secret not in response.text


def test_quote_whitespace_preserves_literal_evidence(client, proposal):
    row, = proposal["propuestas"]["documento-2.pdf"]
    row["raw_quote"] = "  Certificado fiscal 2025 Abono de  intereses\nen cuenta\t100,00   Ret. IRPF\n14,00\n"
    draft = client.post(SESSIONS + "leer", json=proposal).raise_for_status().json()
    question, = draft["preguntas"]
    preview = client.post(SESSIONS + draft["session_id"] + "/confirmar", json={
        "confirmado": False, "respuestas": {question["question_id"]: "si"}})
    assert preview.status_code == 200
    interest, = [item for item in preview.json()["partidas"] if item["tipo"] == "interest_income"]
    assert interest["centimos"] == {"gross_cents": 10000, "withholding_cents": 1400}

    for changes, code in [
        ({"gross_cents": 10001}, "fuera_de_alcance"),
        ({"withholding_cents": None}, "fuera_de_alcance"),
        ({"raw_quote": "Abono de intereses en cuenta\n100,00", "withholding_cents": None}, "fuera_de_alcance"),
        ({"raw_quote": row["raw_quote"].replace("100,00", "100,01"), "gross_cents": 10001}, "propuestas_invalidas"),
        ({"raw_quote": row["raw_quote"].replace("Ret.", "Ret")}, "propuestas_invalidas"),
    ]:
        body = dict(proposal, propuestas={"documento-2.pdf": [dict(row, **changes)]})
        response = client.post(SESSIONS + "leer", json=body)
        assert response.status_code == 422 and response.json()["detail"]["codigo"] == code
    proposal["propuestas"]["documento-2.pdf"].append(dict(row))
    duplicate = client.post(SESSIONS + "leer", json=proposal)
    assert duplicate.status_code == 422 and duplicate.json()["detail"]["codigo"] == "fuera_de_alcance"


def test_firewall_and_work_root(client, proposal, tmp_path):
    link = tmp_path / "fuera.json"
    link.symlink_to(__file__)
    assert client.post(SESSIONS + "leer", json=dict(proposal, declarante=link.name)).status_code == 422
    assert client.post(SESSIONS + "leer", json=dict(proposal, declarante="../fuera.json")).status_code == 422
    row, = proposal["propuestas"]["documento-2.pdf"]
    row["raw_quote"] = "Cita inventada 100,00 14,00"
    result = client.post(SESSIONS + "leer", json=proposal)
    assert result.status_code == 422 and result.json()["detail"]["codigo"] == "propuestas_invalidas"
    assert row["raw_quote"] not in result.text
    row["gross_cents"] = 10000.0
    result = client.post(SESSIONS + "leer", json=proposal)
    assert result.status_code == 422 and row["raw_quote"] not in result.text


@pytest.mark.parametrize("lease,expected", [
    ({}, 300_000), ({"rehabilitated_in_previous_two_years": True}, 360_000),
    ({"qualifying_social_housing_arrangement": True}, 420_000),
    ({"new_contract_by_same_lessor": True, "rent_reduction_percentage": "0.0501"}, 540_000),
])
def test_direct_2025(client, lease, expected):
    data = dict(WORK, region="GA", filing_mode="Joint", family_unit_modality="SpousesModality",
                descendants=[{"birth_date": "2012-01-01"}], ascendants=[{"birth_date": "1940-01-01"}],
                listed_share_cost_cents=20_000, listed_share_sale_cents=30_000,
                pension_contribution_cents=100_000, donations_to_foundations_cents=10_000,
                properties=[dict(lease, rent_cents=600_000),
                            {"cadastral_value_cents": 10_000_001, "imputed_days": 274, "ownership_share": "0.5"}])
    response = client.post(BASE + "2025/liquidar", json=data)
    assert response.status_code == 200, response.text
    boxes = response.json()
    assert (boxes["0150"], boxes["0089"], boxes["0461"]) == (expected, 75_069, 340_000)
    assert (boxes["0336"], boxes["0465"], boxes["0513"], boxes["0515"]) == (10_000, 100_000, 240_000, 255_000)
    assert boxes["0724"] > 0 and boxes["resultado"] == boxes["0670"]


def test_optimize_and_reject_unmodelled_facts(client):
    data = dict(WORK, region="MD", available_liquidity_cents=150_000)
    result = client.post(BASE + "2025/optimizar", json=data).json()
    assert result["ok"] and result["verification"] and result["saving_cents"] > 0
    assert result["actions"][0]["name"] == "pension_plan_contribution"
    assert client.post(BASE + "2025/optimizar", json=dict(data, properties=[])).status_code == 422
    for fields in ({"gross_employment_cents": True}, {"listed_share_sale_cents": 1}, {"birth_date": 0},
                   {"descendants": [{"birth_date": "2026-01-01"}]},
                   {"ascendants": [{"birth_date": "1940-01-01", "death_date": "2022-01-01"}]},
                   {"properties": [{"imputed_days": 1}]}, {"resultado": 1}):
        assert client.post(BASE + "2025/liquidar", json=dict(WORK, region="MD", **fields)).status_code == 422


@pytest.mark.parametrize("region", irpf_ccaa.supported_residences())
def test_2026_all_common_regions(client, region):
    result = client.post(BASE + "2026/liquidar", json=dict(WORK, region=region)).json()
    assert result["region"] == region
    assert result["values"]["regional_net_tax_liability"]["value"] > 0
    assert result["resultado_centimos"] == result["values"]["modelo100_self_assessment_result"]["value"]


@pytest.mark.parametrize("periods, expected_cents", [
    (None, 200_000),  # sin revisión catastral colectiva consta: 2 % general del art. 85.1
    (10, 110_000),    # art. 85.1, párrafo segundo: período corriente y diez anteriores
    (11, 110_000),    # DA 55.ª: en vigor en 2015 (2026 - 11), a partir del 1-1-2012
    (14, 110_000),    # DA 55.ª, frontera: en vigor desde el 1-1-2012 (2026 - 2012)
    (15, 200_000),    # en vigor en 2011, anterior al 1-1-2012: 2 % general
])
def test_2026_imputacion_da55_periodos_valoracion_colectiva(client, periods, expected_cents):
    data = dict(WORK, region="MD", imputed_estate_is_urban=True,
                imputed_estate_cadastral_value_cents=10_000_000,
                imputed_estate_cadastral_value_notified=True, imputed_estate_days=365)
    if periods is not None:
        data["imputed_estate_periods_since_collective_valuation_in_force"] = periods
    response = client.post(BASE + "2026/liquidar", json=data)
    assert response.status_code == 200, response.text
    assert response.json()["values"]["imputed_real_estate_income"]["value"] == expected_cents


def test_2026_sin_inmueble_imputable_declarado_no_cambia_el_resultado(client):
    # Sin los campos de imputación (defaults) la ruta se comporta como antes: renta imputada 0.
    result = client.post(BASE + "2026/liquidar", json=dict(WORK, region="MD")).json()
    assert result["values"]["imputed_real_estate_income"]["value"] == 0


@pytest.mark.parametrize("territory,expected", [("NA", -32_137), ("BI", -55_900), ("VI", -55_900)])
def test_foral(client, territory, expected):
    response = client.post(BASE + "foral/liquidar", json={
        "territory": territory, "taxpayer_age": 40, "gross_employment_income_cents": 3_700_001,
        "social_security_contributions_cents": 200_001, "withholdings_cents": 700_000})
    assert response.status_code == 200
    assert response.json()["differential_tax_cents"] == expected
    assert response.json()["trace"]


def test_gipuzkoa_fails_closed(client):
    response = client.post(BASE + "foral/liquidar", json={"territory": "SS"})
    assert response.status_code == 501 and "Gipuzkoa" in response.text


def test_rectification(client):
    result = client.post(BASE + "rectificativas/auditar", json={
        "as_of_date": "2026-12-01",
        "returns": [{"exercise": 2022, "residence": "GA", "declared_quota_cents": 600_000, "case": WORK}]}).json()
    finding, = result["findings"]
    assert finding["action"] == "rectificacion_art_120_3"
    assert finding["recomputed_quota_cents"] == 537_765
    assert result["total_recoverable_cents"] == 62_235
