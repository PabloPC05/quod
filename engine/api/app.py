"""Composición de los routers y descubrimiento de la API local."""

from collections import Counter
from pathlib import Path
from threading import Lock

from fastapi import APIRouter, FastAPI, Request, Security
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

import mcp_server
import trust_budget
import vertical_catala
import vertical_coverage

from . import routes_irpf, schemas_irpf
from .auth import api_key, install_auth


def create_app(*, token: str | None = None, work_root: Path | None = None) -> FastAPI:
    root = (work_root or Path.cwd()).resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(root)
    app = FastAPI(title="Quod · API local", version="1.0.0",
                  description="Cálculos Catala. Importes enteros en céntimos y fechas ISO 8601. Sin presentación.")
    app.state.work_root = root
    app.state.mcp = mcp_server.Server(root)
    app.state.session_lock = Lock()
    install_auth(app, token)

    @app.exception_handler(RequestValidationError)
    async def invalid_input(request: Request, exc: RequestValidationError):
        # No devolver el cuerpo recibido, citas, claves arbitrarias o datos del declarante.
        return JSONResponse(status_code=422, content={"detail": [
            {"type": e["type"], "loc": e["loc"][:1] if e["type"] == "extra_forbidden" else e["loc"][:2]} for e in exc.errors()
        ]})

    @app.exception_handler(vertical_catala.BridgeUnavailable)
    async def missing_build(request: Request, exc: Exception):
        return JSONResponse(status_code=503, content={"detail": vertical_catala.build_command()})

    states = trust_budget.load_coverage_states()
    coverage = Counter(entry.state for entry in vertical_coverage.load().values())

    @app.get("/health", summary="Estado local y número de módulos en la matriz")
    def health():
        return {"estado": "ok", "version": app.version, "modulos": coverage.total()}

    # La cabecera se valida en el middleware, incluso ante JSON mal formado.
    v1 = APIRouter(prefix="/v1", dependencies=[Security(api_key)],
                   responses={401: {"description": "Se requiere X-Quod-Token."}})

    @v1.get("/esquemas", summary="Operaciones registradas y cobertura global de la matriz",
            description="Incluye el contrato de declarante.json en declarante_schema y la configuración de work_root.")
    def schemas():
        spec = app.openapi()
        operations = []
        for path, methods in spec["paths"].items():
            if not path.startswith("/v1/"):
                continue
            for method, operation in methods.items():
                body = operation.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema", {})
                name = body.get("$ref", "").split("/")[-1]
                model = spec["components"]["schemas"].get(name, body)
                required = model.get("required", [])
                if discriminator := model.get("discriminator"):
                    required = [discriminator["propertyName"]]
                operations.append({"metodo": method.upper(), "ruta": path, "esquema": name or None,
                                   "parametros": [p["name"] for p in operation.get("parameters", [])]
                                   + required,
                                   "modulos_de_referencia": {
                                       module: states.get(module) for module in routes_irpf.REFERENCE_MODULES.get(path, ())
                                   }})
        return {"cobertura": dict(coverage), "endpoints": operations,
                "declarante_schema": mcp_server.DECLARANTE_SCHEMA, "work_root": schemas_irpf.WORK_ROOT_DESCRIPTION}

    v1.include_router(routes_irpf.router)
    app.include_router(v1)

    def include_optional(router: APIRouter):
        # Admitir los routers que ya traen el prefijo de versión en sus rutas.
        versioned = router.routes and all(getattr(r, "path", "").startswith("/v1/") for r in router.routes)
        app.include_router(router, prefix="" if versioned else "/v1", dependencies=[Security(api_key)])

    for mod_name in ("routes_empresa", "routes_patrimonio", "routes_accounting", "routes_importers", "routes_verifactu_boe", "routes_payroll"):
        try:
            mod = __import__(f"{__package__}.{mod_name}", fromlist=["router"])
        except ImportError as exc:
            if exc.name != f"{__package__}.{mod_name}":
                raise
        else:
            include_optional(mod.router)
    try:
        from .routes_ui import router as ui_router
    except ImportError as exc:
        if exc.name != f"{__package__}.routes_ui":
            raise
    else:
        app.include_router(ui_router)
    return app
