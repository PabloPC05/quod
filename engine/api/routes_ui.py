"""Consola autocontenida y punto de entrada para el despliegue privado."""

import os
from pathlib import Path

from fastapi import APIRouter, FastAPI
from fastapi.responses import FileResponse

from .app import create_app

router = APIRouter(tags=["Consola Web Local"])
_INDEX = Path(__file__).with_name("static") / "index.html"
_HEADERS = {
    "Content-Security-Policy": (
        "default-src 'self' 'unsafe-inline'; connect-src 'self'; "
        "frame-ancestors 'none'; object-src 'none'; base-uri 'none'; form-action 'none'"
    ),
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Cache-Control": "no-store",
}


@router.get("/ui", include_in_schema=False)
@router.get("/ui/", include_in_schema=False)
def console() -> FileResponse:
    return FileResponse(_INDEX, media_type="text/html", headers=_HEADERS)


def create_self_hosted_app(*, work_root: Path = Path("/data")) -> FastAPI:
    """Uvicorn --factory. Una instancia y un proceso por volumen privado."""
    token = os.environ.get("QUOD_API_TOKEN")
    if not token:
        raise RuntimeError("Se requiere QUOD_API_TOKEN para iniciar la consola")
    app = create_app(token=token, work_root=work_root)
    # Las vistas de documentación de FastAPI descargan scripts y estilos externos.
    external_docs = {app.docs_url, app.redoc_url, app.swagger_ui_oauth2_redirect_url}
    app.router.routes[:] = [r for r in app.routes if getattr(r, "path", "") not in external_docs]
    app.include_router(router)
    return app
