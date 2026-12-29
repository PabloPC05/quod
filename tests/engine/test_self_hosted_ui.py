"""Consola del despliegue privado. No requiere Docker ni un backend ya compilado."""

import re
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.api.routes_ui import create_self_hosted_app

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
        ("POST", "/v1/iva/303/liquidar"), ("POST", "/v1/autonomos/130/liquidar"),
        ("POST", "/v1/patrimonio/714/liquidar"), ("POST", "/v1/isd/liquidar"),
    }
    for method, path in operations:
        assert path in html
        assert (method, path) in endpoints
        assert client.request(method, path).status_code == 401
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
    assert "${QUOD_API_TOKEN:?" in compose and "expedientes:/data" in compose
    assert "read_only: true" in compose and "cap_drop: [ALL]" in compose
    assert "no-new-privileges:true" in compose
    assert {".git", "_build", "**/__pycache__", "**/.pytest_cache", "**/.env*", "**/*.tmp"} <= set(ignore)
