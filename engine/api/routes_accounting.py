"""Router local. El servidor fija el directorio, nunca el cuerpo de la petición."""

from contextlib import contextmanager
from pathlib import Path
import sqlite3
from typing import Annotated, Literal

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, ConfigDict, Field

from engine.accounting import Ledger, Posting
from engine.accounting.bridge_tax import quarter_drafts, vc
from engine.accounting.norma43 import reconcile
from .schemas_empresa import EmpresaTrace

router = APIRouter(prefix="/v1/contabilidad", tags=["Contabilidad Local, Libros y Norma 43"])

Day = Annotated[str, Field(pattern=r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")]
Text = Annotated[str, Field(min_length=1, max_length=512)]
Cents = Annotated[int, Field(ge=0, lt=2**63)]


class _Model(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")


class Line(_Model):
    code: str
    debit: Cents = 0
    credit: Cents = 0


class Entry(_Model):
    day: Day
    description: Text
    postings: list[Line] = Field(min_length=2, max_length=10000)


class Invoice(_Model):
    day: Day
    kind: Literal["emitida", "recibida"]
    number: Text
    party: Text
    base_cents: Cents
    rate_bps: int
    vat_cents: Cents
    withheld_cents: Cents = 0
    code: str | None = None
    asset: Text | None = None
    in_service: Day | None = None


class Recorded(_Model):
    entry_id: int


class Statement(_Model):
    data: str = Field(min_length=80, max_length=8_200_000)
    window_days: int = Field(default=7, ge=0, le=366)


class Match(_Model):
    day: Day
    amount_cents: int
    fingerprint: str
    status: Literal["conciliado", "ya_conciliado", "dudoso", "sin_coincidencia"]
    invoice_id: int | None
    candidates: list[int]


class Quarter(_Model):
    year: int = 2026
    quarter: int = Field(ge=1, le=4)
    prior_year_net_income_cents: int
    previous_installments_cents: Cents | None = None
    professional_activity: bool = False
    withheld_income_bps: int | None = Field(default=None, ge=0, le=10000)
    simplified: bool = False


class PartialDraft(_Model):
    model: Literal["303", "130"]
    boxes: dict[str, int | None]
    values: dict[str, int | bool]
    trace: list[EmpresaTrace] = Field(min_length=1)


class QuarterReport(_Model):
    year: int
    quarter: int
    status: Literal["borrador_parcial"]
    unit: Literal["EUR_cent"]
    facts: dict[str, int | bool]
    entry_ids: list[int]
    books_sha256: str
    iva303: PartialDraft
    autonomos130: PartialDraft
    sha256: str


@contextmanager
def _ledger(request: Request):
    root = getattr(request.app.state, "work_root", None)
    if root is None:
        raise HTTPException(503, detail="Falta configurar work_root")
    try:
        with Ledger(Path(root) / "contabilidad.sqlite3") as ledger:
            yield ledger
    except vc.BridgeUnavailable as exc:
        raise HTTPException(503, detail=vc.build_command()) from exc
    except ValueError as exc:
        raise HTTPException(422, detail=str(exc)) from exc
    except (OSError, sqlite3.Error) as exc:
        raise HTTPException(503, detail="Libro local no disponible") from exc


@router.post("/asientos", response_model=Recorded)
def asiento(request: Request, body: Entry):
    with _ledger(request) as ledger:
        lines = [Posting(**line.model_dump()) for line in body.postings]
        return Recorded(entry_id=ledger.post(body.day, body.description, lines))


@router.post("/facturas", response_model=Recorded)
def factura(request: Request, body: Invoice):
    with _ledger(request) as ledger:
        return Recorded(entry_id=ledger.invoice(**body.model_dump()))


@router.post("/norma43/conciliar", response_model=list[Match])
def conciliar(request: Request, body: Statement):
    with _ledger(request) as ledger:
        return reconcile(ledger, body.data, body.window_days)


@router.post("/beancount/exportar", response_class=PlainTextResponse)
def exportar(request: Request):
    with _ledger(request) as ledger:
        return PlainTextResponse(ledger.beancount(), headers={
            "Content-Disposition": 'attachment; filename="diario.beancount"', "Cache-Control": "no-store",
        })


@router.post("/impuestos/trimestre", response_model=QuarterReport)
def trimestre(request: Request, body: Quarter):
    with _ledger(request) as ledger:
        return quarter_drafts(ledger, **body.model_dump())
