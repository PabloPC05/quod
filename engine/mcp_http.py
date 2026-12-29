"""MCP Streamable HTTP local, sin SSE. El adaptador ASGI conserva los contratos de /v1/."""

import argparse
import json
import os
from pathlib import Path
import re
import secrets

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse

from .api import create_app as create_api
from .api.auth import HEADER
from .api.routes_patrimonio import detalle_modulo, modulos

VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26")
SESSIONS = "/v1/irpf/2025/sesiones/"
MODELS = ("303", "130", "111", "115", "202")
ROUTES = {
    "irpf_2025_flujo": {
        "leer": SESSIONS + "leer",
        **{op: SESSIONS + "{session_id}/" + op for op in ("confirmar", "calcular", "xml", "justificante")},
    },
    "irpf_liquidar": {
        "2025": "/v1/irpf/2025/liquidar", "optimizar": "/v1/irpf/2025/optimizar",
        "2026": "/v1/irpf/2026/liquidar", "foral": "/v1/irpf/foral/liquidar",
        "rectificativas": "/v1/irpf/rectificativas/auditar",
    },
    "contabilidad_y_norma43": {
        "facturas": "/v1/contabilidad/facturas", "asientos": "/v1/contabilidad/asientos",
        "conciliar": "/v1/contabilidad/norma43/conciliar",
        "beancount": "/v1/contabilidad/beancount/exportar",
        "trimestre": "/v1/contabilidad/impuestos/trimestre",
    },
    "verifactu_y_boe": {
        "alta": "/v1/verifactu/alta", "verificar_cadena": "/v1/verifactu/verificar-cadena",
        "exportar": "/v1/boe/exportar/{modelo}",
    },
    "nominas_y_empresa": {
        "calcular": "/v1/nominas/calcular", "lote_trimestre": "/v1/nominas/lote-trimestre",
        "iva303": "/v1/iva/303/liquidar", "autonomos130": "/v1/autonomos/130/liquidar",
        "socios_sl": "/v1/sociedades/socios-sl/liquidar",
        "modelo202": "/v1/sociedades/pago-fraccionado-202/liquidar",
        "patrimonio714": "/v1/patrimonio/714/liquidar", "isd": "/v1/isd/liquidar",
        "carga_total": "/v1/carga-total/evaluar",
    },
}
DESCRIPTIONS = {
    "irpf_2025_flujo": "Expediente local. Tras leer usa session_id. Confirmar solo con aceptación expresa.",
    "irpf_liquidar": "IRPF común, optimización 2025, foral y auditoría de rectificativas.",
    "contabilidad_y_norma43": "Facturas, asientos y conciliación escriben en el libro. Beancount y borradores 303/130.",
    "verifactu_y_boe": "Sin remisión. Exportar requiere modelo y datos.confirmed=true tras aprobación expresa.",
    "nominas_y_empresa": "Nómina RG, lote 111 y CRA, empresa e impuestos. Importes en céntimos.",
}


def _tool(name, description, properties, required):
    return {"name": name, "description": description,
            "inputSchema": {"type": "object", "properties": properties, "required": required,
                            "additionalProperties": False}}


def _tools():
    string = {"type": "string"}
    yield _tool("esquemas_y_catalogo", "Busca módulos o pide firma con package y module. Endpoints indica qué esquema consultar para datos.",
                {"accion": {"type": "string", "enum": ["endpoints", "esquema", "modulos", "firma"]},
                 "esquema": string, "q": string, "package": string, "module": string, "estado": string,
                 "offset": {"type": "integer", "minimum": 0},
                 "limit": {"type": "integer", "minimum": 1, "maximum": 50}}, [])
    yield _tool("ejecutar_modulo_catala", "Ejecuta una firma completa. Céntimos enteros y fechas ISO.",
                {"package": string, "module": string, "scope": string, "inputs": {"type": "object"}},
                ["package", "module", "scope", "inputs"])
    for name, actions in ROUTES.items():
        fields = {"accion": {"type": "string", "enum": list(actions)}, "datos": {"type": "object"}}
        if name == "irpf_2025_flujo":
            fields["session_id"] = string
        if name == "verifactu_y_boe":
            fields["modelo"] = {"type": "string", "enum": list(MODELS)}
        yield _tool(name, DESCRIPTIONS[name], fields, ["accion"])


TOOLS = {tool["name"]: tool for tool in _tools()}


def _catalog(args):
    if args.get("accion") == "firma":
        item = detalle_modulo(args.get("package", ""), args.get("module", ""))
        return item.model_dump()
    start, size = args.get("offset", 0), args.get("limit", 15)
    records = modulos(args.get("package"), args.get("estado"), args.get("q", ""))
    return {"total": len(records), "offset": start, "modulos": [
        {"package": m.package, "module": m.module, "estado": m.coverage_state}
        for m in records[start:start + size]
    ]}


async def _discover(api, client, args):
    action = args.get("accion", "endpoints")
    if action in ("firma", "modulos"):
        return await run_in_threadpool(_catalog, args)
    if action == "esquema":
        name = args.get("esquema")
        if name == "declarante":
            return (await client.get("/v1/esquemas")).json()["declarante_schema"]
        if name == "foral":
            return api.openapi()["paths"][ROUTES["irpf_liquidar"]["foral"]]["post"][
                "requestBody"]["content"]["application/json"]["schema"]
        schema = api.openapi()["components"]["schemas"].get(name)
        if not schema:
            raise HTTPException(404, "Esquema desconocido")
        return schema
    info = (await client.get("/v1/esquemas")).json()
    actions = {path: op for routes in ROUTES.values() for op, path in routes.items()}
    actions.update({"/v1/esquemas": "endpoints", "/v1/catalogo/modulos": "modulos",
                    "/v1/catalogo/modulos/{package}/{module}": "firma"})
    return {"cobertura": info["cobertura"], "endpoints": [
        {"ruta": e["ruta"], "accion": actions.get(e["ruta"]),
         "esquema": "foral" if actions.get(e["ruta"]) == "foral" else e["esquema"]}
        for e in info["endpoints"]
    ]}


def _validate(name, args):
    schema = TOOLS[name]["inputSchema"]
    fields = schema["properties"]
    if not isinstance(args, dict) or args.keys() - fields.keys() or not set(schema["required"]) <= args.keys():
        raise HTTPException(422, "Revisa los argumentos de la herramienta")
    for key, value in args.items():
        field = fields[key]
        kind = field["type"]
        if (kind == "string" and not isinstance(value, str)
                or kind == "object" and not isinstance(value, dict)
                or kind == "integer" and (type(value) is not int or value < field["minimum"]
                                          or value > field.get("maximum", value))
                or "enum" in field and value not in field["enum"]):
            raise HTTPException(422, f"Valor inválido para {key}")


async def _call(api, client, name, args):
    _validate(name, args)
    if name == "esquemas_y_catalogo":
        return await _discover(api, client, args)
    if name == "ejecutar_modulo_catala":
        path, data = "/v1/catalogo/ejecutar", args
    else:
        path = ROUTES[name][args["accion"]]
        data = args.get("datos", {})
        if "{session_id}" in path:
            sid = args.get("session_id", "")
            if not re.fullmatch(r"[a-zA-Z0-9_-]+", sid):
                raise HTTPException(422, "Falta un session_id válido")
            path = path.format(session_id=sid)
        if "{modelo}" in path:
            if data.get("confirmed") is not True or "modelo" not in args:
                raise HTTPException(403, "Se requiere modelo y confirmación expresa en datos.confirmed")
            path = path.format(modelo=args["modelo"])
    response = await client.post(path, json=data)
    if response.is_error:
        raise HTTPException(response.status_code, response.json()["detail"])
    if response.headers["content-type"].startswith("text/plain"):
        return response.text
    return response.json()


def _content(value, failed=False):
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return {"content": [{"type": "text", "text": text}], "isError": failed}


def _error(code, message, request_id=None):
    return {"jsonrpc": "2.0", "id": request_id, "error": {"code": code, "message": message}}


def _authorized(request, token):
    keys = request.headers.getlist(HEADER)
    auth = request.headers.getlist("authorization")
    if len(keys) + len(auth) != 1:
        return False
    if auth:
        scheme, _, value = auth[0].partition(" ")
        if scheme.lower() != "bearer":
            return False
    else:
        value = keys[0]
    return value.isascii() and secrets.compare_digest(value, token)


def create_app(*, token: str | None = None, work_root: Path | None = None) -> FastAPI:
    if token is None:
        token = os.environ.get("QUOD_API_TOKEN")
    if not token:
        raise RuntimeError("Se requiere QUOD_API_TOKEN para iniciar MCP")
    api = create_api(token=token, work_root=work_root)
    app = FastAPI(openapi_url=None)
    transport = httpx.ASGITransport(app=api)

    @app.get("/health")
    def health():
        return {"estado": "ok"}

    @app.middleware("http")
    async def protect(request: Request, call_next):
        if request.scope["path"] != "/health":
            origins = request.headers.getlist("origin")
            if origins and (len(origins) != 1 or not re.fullmatch(
                    r"https?://(?:127\.0\.0\.1|localhost|\[::1\])(?::[0-9]+)?", origins[0])):
                return Response(status_code=403)
            if not _authorized(request, token):
                return Response(status_code=401, headers={"WWW-Authenticate": "Bearer"})
            version = request.headers.get("mcp-protocol-version")
            if version and version not in VERSIONS:
                return Response(status_code=400)
        response = await call_next(request)
        response.headers["Cache-Control"] = "no-store"
        return response

    @app.post("/mcp")
    async def rpc(request: Request):
        try:
            msg = await request.json()
        except (ValueError, RecursionError):
            return _error(-32700, "JSON inválido")
        if (not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0"
                or not isinstance(msg.get("method"), str)
                or "id" in msg and type(msg["id"]) not in (int, str)):
            return _error(-32600, "Solicitud inválida")
        if "id" not in msg:
            return Response(status_code=202)
        ident, method, params = msg["id"], msg["method"], msg.get("params", {})
        if not isinstance(params, dict):
            return _error(-32602, "Parámetros inválidos", ident)
        if method == "initialize":
            version = params.get("protocolVersion")
            result = {"protocolVersion": version if version in VERSIONS else VERSIONS[0],
                      "capabilities": {"tools": {"listChanged": False}},
                      "serverInfo": {"name": "quod", "version": api.version}}
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": list(TOOLS.values())}
        elif method == "tools/call":
            name = params.get("name")
            if not isinstance(name, str) or name not in TOOLS:
                return _error(-32602, "Herramienta desconocida", ident)
            try:
                async with httpx.AsyncClient(transport=transport, base_url="http://quod",
                                             headers={HEADER: token}, trust_env=False) as client:
                    result = _content(await _call(api, client, name, params.get("arguments", {})))
            except HTTPException as exc:
                result = _content({"status": exc.status_code, "detail": exc.detail}, True)
            except Exception:
                # No volcar datos del expediente ni rutas privadas en un error de transporte.
                result = _content("No se pudo completar la operación local", True)
        else:
            return _error(-32601, "Método desconocido", ident)
        return JSONResponse({"jsonrpc": "2.0", "id": ident, "result": result})

    return app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1", choices=("127.0.0.1", "::1", "localhost", "0.0.0.0"))
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument("--work-root", type=Path, default=Path.cwd())
    parser.add_argument("--allow-container-bind", action="store_true")
    args = parser.parse_args()
    if args.host == "0.0.0.0" and not (args.allow_container_bind and Path("/.dockerenv").is_file()):
        parser.error("--host 0.0.0.0 requiere Docker y --allow-container-bind")
    host = "127.0.0.1" if args.host == "localhost" else args.host
    uvicorn.run(create_app(work_root=args.work_root), host=host, port=args.port,
                access_log=False, proxy_headers=False)


if __name__ == "__main__":
    main()
