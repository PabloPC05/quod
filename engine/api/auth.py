"""Autenticación antes de que FastAPI lea el cuerpo de la petición."""

import os
import secrets
import sys

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.security import APIKeyHeader

HEADER = "X-Quod-Token"
api_key = APIKeyHeader(name=HEADER, scheme_name="QuodToken", auto_error=False)


def install_auth(app: FastAPI, token: str | None) -> None:
    if token is None:
        token = os.environ.get("QUOD_API_TOKEN")
    if not token:
        token = secrets.token_urlsafe(32)
        print(f"QUOD_API_TOKEN={token}", file=sys.stderr, flush=True)
    if not token.isascii() or not token.isprintable() or token.strip() != token:
        raise ValueError("QUOD_API_TOKEN debe ser ASCII imprimible sin espacios exteriores")

    @app.middleware("http")
    async def authenticate(request: Request, call_next):
        if request.scope["path"].startswith("/v1/"):
            values = request.headers.getlist(HEADER)
            if len(values) != 1 or not values[0].isascii() or not secrets.compare_digest(values[0], token):
                return JSONResponse(
                    {"detail": f"Token de API ausente o incorrecto en la cabecera {HEADER}."},
                    status_code=401, headers={"WWW-Authenticate": HEADER},
                )
            response = await call_next(request)
            response.headers["Cache-Control"] = "no-store"
            return response
        return await call_next(request)
