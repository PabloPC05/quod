"""Campos que intervienen en la huella de los registros de facturación AEAT."""

from __future__ import annotations

import hashlib
import re
from collections.abc import Iterable
from dataclasses import dataclass, replace
from datetime import datetime


def _text(value: str, limit: int) -> str:
    if (not isinstance(value, str) or not 1 <= len(value) <= limit
            or value.strip() != value or not value.isprintable()):
        raise ValueError(f"Se requiere texto de 1 a {limit} caracteres sin espacios exteriores")
    return value


def _nif(value: str) -> str:
    if not re.fullmatch(r"[A-Z0-9]{9}", _text(value, 9)):
        raise ValueError("Formato de NIF inválido")
    return value


def _amount(cents: int) -> str:
    if type(cents) is not int or abs(cents) >= 10**14:
        raise ValueError("Se requieren céntimos enteros en formato 12.2")
    euros, fraction = divmod(abs(cents), 100)
    return f"{'-' if cents < 0 else ''}{euros}.{fraction:02}"


@dataclass(frozen=True)
class Record:
    kind: str
    issuer_nif: str
    number: str
    issue_date: str
    generated_at: str
    previous_hash: str
    invoice_type: str | None = None
    tax_cents: int | None = None
    total_cents: int | None = None
    huella: str = ""

    def identity(self) -> dict[str, str]:
        if not re.fullmatch(r"[0-9]{2}-[0-9]{2}-[0-9]{4}", _text(self.issue_date, 10)):
            raise ValueError("Fecha de expedición en DD-MM-AAAA")
        datetime.strptime(self.issue_date, "%d-%m-%Y")
        suffix = "Anulada" if self.kind == "anulacion" else ""
        return {"IDEmisorFactura" + suffix: _nif(self.issuer_nif),
                "NumSerieFactura" + suffix: _text(self.number, 60),
                "FechaExpedicionFactura" + suffix: self.issue_date}


def fingerprint(record: Record) -> str:
    fields = record.identity()
    if record.kind == "alta":
        if record.invoice_type not in ("F1", "F2", "F3", "R1", "R2", "R3", "R4", "R5"):
            raise ValueError("TipoFactura no admitido")
        fields.update(TipoFactura=record.invoice_type, CuotaTotal=_amount(record.tax_cents),
                      ImporteTotal=_amount(record.total_cents))
    elif record.kind != "anulacion" or any(
        x is not None for x in (record.invoice_type, record.tax_cents, record.total_cents)
    ):
        raise ValueError("Se esperaba un alta o una anulación sin tipo ni importes")
    if record.previous_hash != "" and not re.fullmatch(r"[A-F0-9]{64}", _text(record.previous_hash, 64)):
        raise ValueError("Huella anterior inválida")
    stamp = _text(record.generated_at, 25)
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
                        r"[+-](?:(?:0[0-9]|1[0-3]):[0-5][0-9]|14:00)", stamp):
        raise ValueError("FechaHoraHusoGenRegistro requiere segundos y huso ±HH:MM")
    datetime.fromisoformat(stamp)
    fields.update(Huella=record.previous_hash, FechaHoraHusoGenRegistro=stamp)
    payload = "&".join(f"{key}={value}" for key, value in fields.items())
    return hashlib.sha256(payload.encode("utf-8")).hexdigest().upper()


def _seal(record: Record, previous: Record | None) -> Record:
    if previous is not None:
        if previous.huella != fingerprint(previous) or previous.issuer_nif != record.issuer_nif:
            raise ValueError("Registro anterior alterado o de otro emisor")
        record = replace(record, previous_hash=previous.huella)
    return replace(record, huella=fingerprint(record))


def alta(*, issuer_nif: str, number: str, issue_date: str, generated_at: str,
         invoice_type: str, tax_cents: int, total_cents: int, previous: Record | None = None) -> Record:
    return _seal(Record("alta", issuer_nif, number, issue_date, generated_at, "",
                        invoice_type, tax_cents, total_cents), previous)


def anulacion(*, issuer_nif: str, number: str, issue_date: str, generated_at: str,
              previous: Record | None = None) -> Record:
    return _seal(Record("anulacion", issuer_nif, number, issue_date, generated_at, ""), previous)


def verify_chain(records: Iterable[Record | dict], *, expected_head: str | None = None) -> bool:
    """Comprueba desde el primer registro. Una punta externa permite detectar truncamientos."""
    previous_hash = ""
    issuer = None
    try:
        for item in records:
            record = Record(**item) if isinstance(item, dict) else item
            if (not isinstance(record, Record) or record.previous_hash != previous_hash
                    or (issuer is not None and record.issuer_nif != issuer)
                    or record.huella != fingerprint(record)):
                return False
            issuer, previous_hash = record.issuer_nif, record.huella
    except (TypeError, ValueError):
        return False
    return bool(previous_hash) and (expected_head is None or previous_hash == expected_head)
