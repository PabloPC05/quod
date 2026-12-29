"""Consola y MCP locales. Casos sintéticos sin necesidad de Docker."""

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.api.routes_ui import create_self_hosted_app
from engine.mcp_http import create_app as create_mcp_app
from test_mcp_server import case
import vertical_catala as vc

TOKEN = "test-a119-token-only-in-the-environment"
HEADERS = {"X-Quod-Token": TOKEN}


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("QUOD_API_TOKEN", TOKEN)
    app = create_self_hosted_app(work_root=tmp_path)
    assert app.state.work_root == tmp_path.resolve()
    with TestClient(app, follow_redirects=False) as test:
        yield test


@pytest.mark.parametrize("path", ["/ui", "/ui/"])
def test_console_is_public_static_and_private(client, tmp_path, path):
    response = client.get(path)
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    assert response.content == (ROOT / "engine/api/static/index.html").read_bytes()
    assert client.get(path, headers=HEADERS).content == response.content
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["cache-control"] == "no-store"
    assert "set-cookie" not in response.headers
    csp = response.headers["content-security-policy"].split("; ")
    assert {"default-src 'self' 'unsafe-inline'", "connect-src 'self'", "frame-ancestors 'none'",
            "base-uri 'none'", "form-action 'none'"} <= set(csp)
    html = response.text
    assert re.findall(r'data-page="(\w+)"', html) == ["catalog", "accounting", "billing", "payroll", "taxes"]
    assert html.count("<section ") == 5
    for marker in ('class="sidebar"', "-apple-system", "BlinkMacSystemFont", "SF Pro Display", "SF Pro Text",
                   "tabular-nums", "#F5F5F7", "#FFFFFF", "#0071E3", "prefers-color-scheme: dark",
                   'id="approved" type="checkbox" required', "Descargar XML Modelo 100", "memoria justificativa PDF"):
        assert marker in html
    for secret in (TOKEN, str(tmp_path), "QUOD_API_TOKEN"):
        assert secret not in html and secret not in str(response.headers)
    for external in ("https://cdn", "fonts.googleapis", "unpkg", "http://", "https://", "localstorage",
                     "document.cookie", "innerhtml", "sendbeacon"):
        assert external not in html.lower()
    assert not re.search(r'(?:src|href)\s*=\s*["\']?//|@import|url\(', html, re.I)
    assert "sessionStorage.removeItem" in html and "sessionStorage.setItem(key, token)" in html
    assert "X-Quod-Token" in html and "mode:'same-origin'" in html and "redirect:'error'" in html


def test_console_operations_are_real_and_token_protected(client):
    assert client.get("/health").json()["estado"] == "ok"
    for path in ("/docs", "/redoc"):
        assert client.get(path).status_code == 404
    response = client.get("/v1/esquemas", headers=HEADERS)
    assert response.status_code == 200 and TOKEN not in response.text
    endpoints = {(e["metodo"], e["ruta"]) for e in response.json()["endpoints"]}
    html = client.get("/ui").text
    operations = {
        ("GET", "/v1/esquemas"), ("GET", "/v1/catalogo/modulos"),
        ("POST", "/v1/irpf/2025/liquidar"), ("POST", "/v1/irpf/2025/optimizar"),
        ("POST", "/v1/irpf/2026/liquidar"), ("POST", "/v1/sociedades/socios-sl/liquidar"),
        ("POST", "/v1/contabilidad/facturas"), ("POST", "/v1/contabilidad/norma43/conciliar"),
        ("POST", "/v1/contabilidad/beancount/exportar"), ("POST", "/v1/contabilidad/impuestos/trimestre"),
        ("POST", "/v1/verifactu/alta"), ("POST", "/v1/verifactu/verificar-cadena"),
        ("POST", "/v1/nominas/calcular"), ("POST", "/v1/nominas/lote-trimestre"),
        ("POST", "/v1/iva/303/liquidar"), ("POST", "/v1/autonomos/130/liquidar"),
        ("POST", "/v1/patrimonio/714/liquidar"), ("POST", "/v1/isd/liquidar"),
    }
    for method, path in operations:
        assert path in html
        assert (method, path) in endpoints
        assert client.request(method, path).status_code == 401
    assert ("POST", "/v1/boe/exportar/{modelo}") in endpoints and "/v1/boe/exportar/" in html
    assert client.post("/v1/boe/exportar/303").status_code == 401
    sessions = "/v1/irpf/2025/sesiones/"
    assert sessions in html
    for op in ("leer", "confirmar", "calcular", "xml", "justificante"):
        path = sessions + ("" if op == "leer" else "{session_id}/") + op
        assert ("POST", path) in endpoints and op in html
        assert client.post(path.replace("{session_id}", "prueba")).status_code == 401
    assert "No lo sé" in html and "Confirmar expresamente" in html
    assert "confirmado:false" in html and "confirmado:true" in html


@pytest.mark.parametrize("value", [None, "", "  ", "inválido"])
def test_no_generated_token_or_secret_in_logs(value, monkeypatch, tmp_path, capsys):
    if value is None:
        monkeypatch.delenv("QUOD_API_TOKEN", raising=False)
    else:
        monkeypatch.setenv("QUOD_API_TOKEN", value)
    with pytest.raises((RuntimeError, ValueError), match="QUOD_API_TOKEN"):
        create_self_hosted_app(work_root=tmp_path)
    assert capsys.readouterr() == ("", "")


def test_container_defaults():
    dockerfile = (ROOT / "Dockerfile").read_text()
    compose = (ROOT / "docker-compose.yml").read_text()
    ignore = (ROOT / ".dockerignore").read_text().splitlines()
    assert dockerfile.count("\nFROM ") >= 2
    assert "COPY --from=build" in dockerfile and "_target/python" in dockerfile
    assert re.findall(r"^USER (.+)$", dockerfile, re.M) == ["10001:10001"]
    assert 'VOLUME ["/data"]' in dockerfile
    assert "HEALTHCHECK" in dockerfile and "'/health'" in dockerfile
    assert "127.0.0.1" in dockerfile and "8765" in dockerfile
    assert "engine.api.routes_ui:create_self_hosted_app" in dockerfile
    assert not re.search(r"^(ARG|ENV).*QUOD_API_TOKEN", dockerfile, re.M)
    assert re.findall(r'(?m)^\s*- "(.+:8765)"$', compose) == ["127.0.0.1:8765:8765"]
    assert re.findall(r'(?m)^  (quod-\w+):$', compose) == ["quod-api", "quod-mcp"]
    assert re.findall(r'(?m)^\s*- "(.+:8766)"$', compose) == ["127.0.0.1:8766:8766"]
    assert "engine.mcp_http" in compose and "--allow-container-bind" in compose
    assert compose.count("<<: *quod") == compose.count("healthcheck:") == compose.count("'/health'") == 2
    assert 'user: "10001:10001"' in compose and "EXPOSE 8765 8766" in dockerfile
    assert "${QUOD_API_TOKEN:?" in compose and "expedientes:/data" in compose
    assert "read_only: true" in compose and "cap_drop: [ALL]" in compose
    assert "no-new-privileges:true" in compose
    assert {".git", "_build", "**/__pycache__", "**/.pytest_cache", "**/.env*", "**/*.tmp"} <= set(ignore)


@pytest.fixture(scope="module")
def compiled():
    targets = ("lgss_2026", "lirpf_2026", "lirpf_2025", "ccaa_2025", "itpajd_2026")
    if not all(vc.available(target) for target in targets):
        subprocess.run(["scripts/clerk_slot.sh", "clerk", "build", *targets], cwd=ROOT, check=True)


@pytest.fixture
def mcp(tmp_path, monkeypatch):
    monkeypatch.setenv("QUOD_API_TOKEN", TOKEN)
    with TestClient(create_mcp_app(work_root=tmp_path)) as test:
        yield test


def rpc(mcp, method, **params):
    response = mcp.post("/mcp", headers=HEADERS, json={
        "jsonrpc": "2.0", "id": 0, "method": method, "params": params,
    })
    assert response.status_code == 200 and response.headers["cache-control"] == "no-store"
    assert TOKEN not in response.text
    data = response.json()
    assert data["id"] == 0 and data["jsonrpc"] == "2.0"
    return data["result"]


def call(mcp, name, failed=False, **args):
    result = rpc(mcp, "tools/call", name=name, arguments=args)
    assert result["isError"] is failed, result
    text = result["content"][0]["text"]
    return text if args.get("accion") == "beancount" else json.loads(text)


def test_mcp_auth_and_protocol(mcp, tmp_path, monkeypatch):
    monkeypatch.delenv("QUOD_API_TOKEN")
    with pytest.raises(RuntimeError, match="QUOD_API_TOKEN"):
        create_mcp_app(work_root=tmp_path)
    assert mcp.get("/health").json()["estado"] == "ok"
    for headers in ({}, {"Authorization": "Bearer wrong"}, {"X-Quod-Token": "wrong"},
                    {**HEADERS, "Authorization": "Bearer " + TOKEN}, [("X-Quod-Token", TOKEN)] * 2):
        assert mcp.post("/mcp", headers=headers, content=b"{").status_code == 401
    assert mcp.post("/mcp", headers={**HEADERS, "Origin": "https://example.org"}).status_code == 403
    assert mcp.post("/mcp", headers=HEADERS, content=b"{").json()["error"]["code"] == -32700
    assert mcp.get("/mcp", headers=HEADERS).status_code == 405
    init = mcp.post("/mcp", headers={"Authorization": "Bearer " + TOKEN}, json={
        "jsonrpc": "2.0", "id": "init", "method": "initialize", "params": {"protocolVersion": "2025-06-18"},
    }).json()
    assert init["id"] == "init" and init["result"]["protocolVersion"] == "2025-06-18"
    assert "tools" in init["result"]["capabilities"]
    ready = mcp.post("/mcp", headers=HEADERS, json={"jsonrpc": "2.0", "method": "notifications/initialized"})
    assert ready.status_code == 202 and not ready.content
    assert rpc(mcp, "ping") == {}
    invalid_version = {**HEADERS, "MCP-Protocol-Version": "unknown"}
    assert mcp.post("/mcp", headers=invalid_version, json={}).status_code == 400
    for method, code in [("unknown", -32601), ("tools/call", -32602)]:
        result = mcp.post("/mcp", headers=HEADERS, json={"jsonrpc": "2.0", "id": 1, "method": method})
        assert result.json()["error"]["code"] == code
    tools = rpc(mcp, "tools/list")["tools"]
    assert {t["name"] for t in tools} == {
        "esquemas_y_catalogo", "ejecutar_modulo_catala", "irpf_2025_flujo", "irpf_liquidar",
        "contabilidad_y_norma43", "verifactu_y_boe", "nominas_y_empresa",
    }
    assert all(t["inputSchema"]["type"] == "object" for t in tools)


def test_mcp_catalog_and_execution(mcp, compiled):
    tool = "esquemas_y_catalogo"
    summary = call(mcp, tool)
    assert sum(summary["cobertura"].values()) >= 725
    payroll = next(e for e in summary["endpoints"] if e["ruta"] == "/v1/nominas/calcular")
    schema = call(mcp, tool, accion="esquema", esquema=payroll["esquema"])
    assert "base_salary_cents" in schema["required"]
    foral = call(mcp, tool, accion="esquema", esquema="foral")
    assert foral["discriminator"]["propertyName"] == "territory"
    assert len(call(mcp, tool, accion="modulos", limit=2)["modulos"]) == 2
    assert call(mcp, tool, accion="modulos", limit=51, failed=True)["status"] == 422
    module = dict(package="itpajd_2026", module="Itpajd_notarial_and_corporate_duties")
    result = call(mcp, tool, accion="modulos", q="ItpajdCorporateDuty", package=module["package"])
    assert result["modulos"][0]["module"] == module["module"]
    signature = call(mcp, tool, accion="firma", **module)
    assert "ItpajdCorporateDuty" in {s["scope"] for s in signature["scopes"]}
    run = call(mcp, "ejecutar_modulo_catala", **module, scope="ItpajdCorporateDuty",
               inputs={"corporate_transaction": "Dissolution", "delivered_assets_value": 12345, "contribution_base": 0})
    assert run["outputs"]["corporate_duty"] == 123 and run["sha256"] == signature["sha256"]


def test_mcp_ledger_shared_and_norma43(mcp, client):
    tool = "contabilidad_y_norma43"
    invoice = dict(day="2026-03-31", kind="emitida", number="F1", party="C1", base_cents=10000,
                   rate_bps=2100, vat_cents=2100)
    assert call(mcp, tool, accion="facturas", datos=invoice) == {"entry_id": 1}
    bank = "123456780123456789"
    statement = "\n".join([
        f"11{bank}2603012603312{0:014d}9783".ljust(80),
        f"22    5678260331260331040002{12100:014d}".ljust(80),
        f"33{bank}00000{0:014d}00001{12100:014d}2{12100:014d}978    ",
        ("88" + "9" * 18 + "000003").ljust(80),
    ])
    result, = call(mcp, tool, accion="conciliar", datos={"data": statement})
    assert result["status"] == "conciliado" and result["invoice_id"] == 1
    book = call(mcp, tool, accion="beancount")
    assert "Factura emitida F1" in book
    assert book == client.post("/v1/contabilidad/beancount/exportar", headers=HEADERS).text


def test_mcp_verifactu_and_boe_confirmation(mcp):
    tool = "verifactu_y_boe"
    result = call(mcp, tool, accion="alta", datos={
        "issuer_nif": "89890001K", "number": "F1", "issue_date": "01-01-2026",
        "generated_at": "2026-01-01T10:00:00+01:00", "invoice_type": "F2", "tax_cents": 2100, "total_cents": 12100,
        "system": dict(producer_name="Productor", producer_nif="A12345674", name="Quod", identifier="01",
                       version="1", installation="1", verifactu_only="S", multi_taxpayer="N", multiple_taxpayers_in_use="N"),
        "invoice": dict(issuer_name="Empresa", description="Venta", base_cents=10000, rate_bps=2100),
    })
    assert result["huella"] in result["xml"] and "ValidarQR" in result["qr_url"] and not result["submitted"]
    assert call(mcp, tool, accion="verificar_cadena", datos={"records": [result["record"]]}) == {"valid": True}
    data = dict(period="1T", nif="12345678Z", developer_nif="A12345674", name="Empresa",
                data=dict(recipients=1, base_cents=10000, withheld_cents=1900))
    assert call(mcp, tool, accion="exportar", modelo="115", datos=data, failed=True)["status"] == 403
    export = call(mcp, tool, accion="exportar", modelo="115", datos=dict(data, confirmed=True))
    assert export["content"].startswith("<T115") and not export["submitted"]


@pytest.mark.synthetic_non_decisional
def test_mcp_payroll_and_irpf(mcp, compiled):
    row = dict(base_salary_cents=200000, contribution_group=5, professional_rate_bps=150,
               contract_type="indefinido", irpf_rate_bps=1500, employee_naf="280000000001", period_yyyymm="202601")
    result = call(mcp, "nominas_y_empresa", accion="calcular", datos=row)
    assert result["net_cents"] == 157000 and result["trace"]
    batch = call(mcp, "nominas_y_empresa", accion="lote_trimestre", datos={"company_ccc": "28000000001", "payrolls": [row]})
    assert batch["model_111"]["boxes"]["30"] == 30000 and batch["cra_siltra"][0]["period_yyyymm"] == "202601"
    case_data = dict(region="MD", birth_date="1980-03-05", gross_employment_cents=3200000,
                     social_security_cents=200000, withholdings_cents=510000)
    assert call(mcp, "irpf_liquidar", accion="2025", datos=case_data)["resultado"] == 4012


@pytest.mark.synthetic_non_decisional
def test_confirmed_downloads_and_mcp_flow(client, mcp, compiled, case):
    doc = dict(case, documentos=["sueldo.json"])
    prefix = "/v1/irpf/2025/sesiones/"
    draft = client.post(prefix + "leer", headers=HEADERS, json=doc).json()
    path = prefix + draft["session_id"] + "/"
    invalid = {"confirmation_token": "invalid"}
    assert client.post(path + "descargar/xml", json=invalid).status_code == 401
    assert client.post(path + "descargar/xml", headers=HEADERS, json=invalid).status_code == 409
    confirmation = client.post(path + "confirmar", headers=HEADERS, json={"confirmado": True}).json()
    credential = {"confirmation_token": confirmation["confirmation_token"]}
    for name, body, magic in [("xml", credential, b"<?xml"),
                              ("justificante", dict(credential, generated_on="2026-12-01"), b"%PDF-")]:
        result = client.post(path + "descargar/" + name, headers=HEADERS, json=body)
        assert result.status_code == 200 and result.content.startswith(magic)
        assert "attachment" in result.headers["content-disposition"] and result.headers["cache-control"] == "no-store"
    flow = "irpf_2025_flujo"
    sid = call(mcp, flow, accion="leer", datos=doc)["session_id"]
    assert call(mcp, flow, accion="calcular", session_id=sid, datos=credential, failed=True)["status"] == 409
    confirmed = call(mcp, flow, accion="confirmar", session_id=sid, datos={"confirmado": True})
    auth = {"confirmation_token": confirmed["confirmation_token"]}
    assert call(mcp, flow, accion="xml", session_id=sid, datos=auth)["validado_xsd"]
    assert call(mcp, flow, accion="calcular", session_id=sid, datos=auth)["resultado_centimos"] == 4012
    pdf = call(mcp, flow, accion="justificante", session_id=sid, datos=dict(auth, generated_on="2026-12-01"))
    assert pdf["archivos"]["pdf"].endswith(".pdf")
