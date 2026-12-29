"""API local sin firma, credenciales ni remisión. El anfitrión monta el router."""

import os
from pathlib import Path
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from engine import boe_exports as boe
from engine import verifactu as vf

router = APIRouter(prefix="/v1", tags=["Veri*Factu y Ficheros BOE"])


class _Request(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Invoice(_Request):
    issuer_name: str
    description: str
    base_cents: int
    rate_bps: int
    recipient_name: str | None = None
    recipient_nif: str | None = None


class System(_Request):
    producer_name: str
    producer_nif: str
    name: str
    identifier: str
    version: str
    installation: str
    verifactu_only: Literal["S", "N"]
    multi_taxpayer: Literal["S", "N"]
    multiple_taxpayers_in_use: Literal["S", "N"]


class AltaRequest(_Request):
    issuer_nif: str
    number: str
    issue_date: str
    generated_at: str
    invoice_type: Literal["F1", "F2"]
    tax_cents: int
    total_cents: int
    previous: dict | None = None
    system: System
    invoice: Invoice
    environment: Literal["preproduccion", "produccion"] = "preproduccion"


class ChainRequest(_Request):
    records: list[dict]
    expected_head: str | None = None


class ExportRequest(_Request):
    year: int = 2026
    period: str
    nif: str
    developer_nif: str
    name: str
    first_name: str = ""
    data: dict
    filename: str | None = Field(None, pattern=r"^[a-zA-Z0-9][a-zA-Z0-9_-]{0,99}\.(txt|boe)$")
    confirmed: bool = False


@router.post("/verifactu/alta")
def alta(request: AltaRequest):
    try:
        previous = vf.Record(**request.previous) if request.previous is not None else None
        record = vf.alta(previous=previous, **request.model_dump(
            exclude={"previous", "system", "invoice", "environment"}))
        xml = vf.record_xml(record, system=vf.System(**request.system.model_dump()), previous=previous,
                            invoice=vf.Invoice(**request.invoice.model_dump()))
        return dict(record=record, huella=record.huella, xml=xml,
                    qr_url=vf.qr_url(record, request.environment), submitted=False)
    except TypeError as exc:
        raise HTTPException(422, "Datos del sistema o registro anterior incompletos") from exc
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc


@router.post("/verifactu/verificar-cadena")
def verificar_cadena(request: ChainRequest):
    return {"valid": vf.verify_chain(request.records, expected_head=request.expected_head)}


@router.post("/boe/exportar/{modelo}")
def exportar(modelo: Literal["303", "130", "111", "115", "202"], request: ExportRequest):
    path = None
    if request.filename is not None:
        directory = os.getenv("QUOD_BOE_DIR")
        if not request.confirmed or not directory:
            raise HTTPException(403, "La escritura requiere confirmed=true y QUOD_BOE_DIR configurado")
        path = Path(directory) / request.filename
    try:
        return boe.export_boe(modelo, path=path, **request.model_dump(exclude={"filename"}))
    except boe.vc.BridgeUnavailable as exc:
        raise HTTPException(503, str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc
    except FileExistsError as exc:
        raise HTTPException(409, "El fichero ya existe") from exc
    except OSError as exc:
        raise HTTPException(500, "No se pudo publicar el fichero") from exc
