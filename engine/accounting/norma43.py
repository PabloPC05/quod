"""Cuaderno 43 AEB, anexo 1. Registros de 80 posiciones y cuentas en EUR."""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from datetime import date
from hashlib import sha256

from .ledger import Ledger, Posting


@dataclass(frozen=True)
class Movement:
    account: str
    day: date
    value_day: date
    amount_cents: int
    reference: str
    fingerprint: str
    concepts: tuple[str, ...] = ()


def _number(field: str) -> int:
    if not field.isascii() or not field.isdigit():
        raise ValueError("Campo numérico inválido en Norma 43")
    return int(field)


def _signed(field: str) -> int:
    if field[0] not in "12":
        raise ValueError("Clave debe/haber inválida")
    return _number(field[1:]) * (-1 if field[0] == "1" else 1)


def _date(field: str) -> date:
    _number(field)
    try:
        return date(2000 + int(field[:2]), int(field[2:4]), int(field[4:]))
    except ValueError as exc:
        raise ValueError("Fecha Norma 43 inválida") from exc


def parse_norma43(data: str | bytes) -> list[Movement]:
    if isinstance(data, bytes):
        data = data.decode("latin-1")
    lines = data.replace("\r\n", "\n").removesuffix("\n").split("\n")
    if any(len(line) != 80 or "\r" in line or "\x00" in line for line in lines):
        raise ValueError("Norma 43 requiere registros de 80 posiciones")
    end = lines.pop()
    if not lines or end[:20] != "88" + "9"*18 or _number(end[20:26]) != len(lines):
        raise ValueError("Cierre 88 ausente o número de registros incorrecto")

    result = []
    account = None
    for index, line in enumerate(lines, 1):
        tag = line[:2]
        if tag == "11" and account is None:
            account = line[2:20]
            _number(account)
            start, stop = _date(line[20:26]), _date(line[26:32])
            opening = _signed(line[32:47])
            if start > stop or line[47:50] != "978" or line[50] not in "123":
                raise ValueError("Periodo, moneda o modalidad no admitidos en 11")
            movements = []
        elif tag == "22" and account is not None:
            day, value_day = _date(line[10:16]), _date(line[16:22])
            amount = _signed(line[27:42])
            if not start <= day <= stop or not amount:
                raise ValueError("Fecha de operación fuera de periodo o movimiento nulo")
            # Las descripciones 23 pueden cambiar entre descargas solapadas.
            fingerprint = sha256((account + line).encode()).hexdigest()
            movements.append(Movement(account, day, value_day, amount, line[42:].strip(), fingerprint))
        elif tag == "23" and account is not None and movements:
            movement = movements[-1]
            sequence = _number(line[2:4])
            if sequence > 5 or sequence != len(movement.concepts) // 2 + 1:
                raise ValueError("Secuencia incorrecta de conceptos 23")
            concepts = movement.concepts + (line[4:42].strip(), line[42:].strip())
            movements[-1] = replace(movement, concepts=concepts)
        elif tag == "33" and account is not None:
            debit = [-m.amount_cents for m in movements if m.amount_cents < 0]
            credit = [m.amount_cents for m in movements if m.amount_cents > 0]
            declared = (_number(line[20:25]), _number(line[25:39]),
                        _number(line[39:44]), _number(line[44:58]), _signed(line[58:73]))
            expected = (len(debit), sum(debit), len(credit), sum(credit), opening + sum(credit) - sum(debit))
            if line[2:20] != account or line[73:76] != "978" or declared != expected:
                raise ValueError("Cuenta, moneda, recuentos, sumas o saldo descuadrados en 33")
            result.extend(movements)
            account = None
        else:
            raise ValueError(f"Registro Norma 43 no admitido o fuera de orden en la línea {index}")
    if account is not None:
        raise ValueError("Falta cierre de cuenta 33")
    return result


def reconcile(ledger: Ledger, data: str | bytes, window_days: int = 7) -> list[dict]:
    """Solo aplicar aristas únicas en ambos extremos, contra una misma foto del libro."""
    if type(window_days) is not int or not 0 <= window_days <= 366:
        raise ValueError("Ventana de conciliación inválida")
    movements = parse_norma43(data)
    with ledger.transaction():
        paid = dict(ledger.db.execute("SELECT fingerprint,invoice_id FROM settlements"))
        by_amount = defaultdict(list)
        for row in ledger.db.execute("SELECT * FROM invoice_book WHERE payment_id IS NULL ORDER BY entry_id"):
            sign = 1 if row["kind"] == "emitida" else -1
            by_amount[sign * row["total_cents"]].append(row)
        choices = []
        demand = Counter()
        for movement in movements:
            candidates = [] if movement.fingerprint in paid else [
                row for row in by_amount[movement.amount_cents]
                if abs((movement.day - date.fromisoformat(row["day"])).days) <= window_days
            ]
            demand.update(row["entry_id"] for row in candidates)
            choices.append(candidates)

        results = []
        for movement, candidates in zip(movements, choices):
            ids = [row["entry_id"] for row in candidates]
            invoice_id = paid.get(movement.fingerprint)
            if invoice_id is not None:
                status = "ya_conciliado"
            elif not ids:
                status = "sin_coincidencia"
            elif len(ids) != 1 or demand[ids[0]] != 1:
                status = "dudoso"
            else:
                status = "conciliado"
                invoice_id = ids[0]
                other = candidates[0]["counterparty"]
                debit, credit = ("572", other) if movement.amount_cents > 0 else (other, "572")
                amount = abs(movement.amount_cents)
                payment = ledger._post(movement.day.isoformat(), f"Norma 43 · factura #{invoice_id}",
                                       [Posting(debit, amount), Posting(credit, credit=amount)])
                ledger.db.execute("INSERT INTO settlements VALUES (?,?,?)",
                                  (movement.fingerprint, invoice_id, payment))
            results.append(dict(day=movement.day.isoformat(), amount_cents=movement.amount_cents,
                                fingerprint=movement.fingerprint, status=status, invoice_id=invoice_id,
                                candidates=ids))
        return results
