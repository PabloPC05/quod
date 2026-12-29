"""Conectores locales. La previsualización no abre el libro."""

from pathlib import Path
import re
import sqlite3

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field

from engine.accounting import Ledger
from engine.accounting.importers import (
    MAX_LENGTH, Direction, Kind, Source, import_erp_csv, invoice_kwargs, parse_facturae,
)

router = APIRouter(prefix="/v1/importar", tags=["Conectores ERP y Facturae"])


class _Body(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")


class FacturaeRequest(_Body):
    xml: str = Field(min_length=1, max_length=MAX_LENGTH)
    direction: Direction
    db_path: str | None = Field(default=None, min_length=1, max_length=512)
    persistir: bool = False


class ERPRequest(_Body):
    csv: str = Field(min_length=1, max_length=MAX_LENGTH)
    source_hint: Source = "auto"
    kind: Kind


def _book_path(request: Request, db_path: str | None) -> Path:
    root = getattr(request.app.state, "work_root", None)
    if root is None:
        raise HTTPException(503, detail="Falta configurar work_root")
    root = Path(root).resolve(strict=True)
    path = root / (db_path or "contabilidad.sqlite3")
    if path.parent != root or not re.fullmatch(r"[A-Za-z0-9_-]+\.(?:db|sqlite|sqlite3)", path.name):
        raise ValueError("db_path debe identificar un libro local dentro de work_root")
    return path


@router.post("/facturae")
def facturae(request: Request, body: FacturaeRequest) -> dict:
    try:
        invoice = parse_facturae(body.xml)
        entry_id = None
        if body.persistir:
            kwargs = invoice_kwargs(invoice, body.direction)
            with Ledger(_book_path(request, body.db_path)) as ledger:
                entry_id = ledger.invoice(**kwargs)
        return dict(invoice=invoice, direction=body.direction, entry_id=entry_id)
    except ValueError as exc:
        raise HTTPException(422, detail=str(exc)) from exc
    except (OSError, sqlite3.Error) as exc:
        raise HTTPException(503, detail="Libro local no disponible") from exc


@router.post("/erp-csv")
def erp_csv(body: ERPRequest) -> dict:
    try:
        return import_erp_csv(body.csv, kind=body.kind, source_hint=body.source_hint)
    except ValueError as exc:
        raise HTTPException(422, detail=str(exc)) from exc
