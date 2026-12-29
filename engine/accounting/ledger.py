"""Diario y libros locales. Un fichero por titular, una transacción por operación."""

from __future__ import annotations

import csv
import io
import json
import os
import re
import sqlite3
import stat
import unicodedata
from collections import defaultdict
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date
from itertools import groupby
from pathlib import Path
from typing import Iterable

from .pgc_es import account

_SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS entries (
    id INTEGER PRIMARY KEY, day TEXT NOT NULL, description TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS postings (
    entry_id INTEGER NOT NULL REFERENCES entries, line INTEGER NOT NULL,
    code TEXT NOT NULL, debit INTEGER NOT NULL, credit INTEGER NOT NULL,
    PRIMARY KEY(entry_id,line),
    CHECK ((debit > 0 AND credit = 0) OR (credit > 0 AND debit = 0))
) STRICT;
CREATE TABLE IF NOT EXISTS invoices (
    entry_id INTEGER PRIMARY KEY REFERENCES entries, kind TEXT NOT NULL,
    number TEXT NOT NULL, party TEXT NOT NULL, base_cents INTEGER NOT NULL,
    rate_bps INTEGER NOT NULL, vat_cents INTEGER NOT NULL, withheld_cents INTEGER NOT NULL,
    code TEXT NOT NULL, counterparty TEXT NOT NULL, total_cents INTEGER NOT NULL,
    UNIQUE (kind,party,number)
) STRICT;
CREATE UNIQUE INDEX IF NOT EXISTS issued_number ON invoices(number) WHERE kind='emitida';
CREATE TABLE IF NOT EXISTS settlements (
    fingerprint TEXT PRIMARY KEY, invoice_id INTEGER UNIQUE NOT NULL REFERENCES invoices,
    payment_id INTEGER UNIQUE NOT NULL REFERENCES entries
) STRICT;
CREATE TABLE IF NOT EXISTS investments (
    invoice_id INTEGER PRIMARY KEY REFERENCES invoices, description TEXT NOT NULL,
    in_service TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS depreciation (
    entry_id INTEGER PRIMARY KEY REFERENCES entries, invoice_id INTEGER NOT NULL REFERENCES investments,
    amount_cents INTEGER NOT NULL
) STRICT;
CREATE TABLE IF NOT EXISTS funds (
    id INTEGER PRIMARY KEY, day TEXT NOT NULL, kind TEXT NOT NULL, party TEXT NOT NULL,
    reference TEXT NOT NULL, amount_cents INTEGER NOT NULL, UNIQUE(kind, party, reference)
) STRICT;
CREATE VIEW IF NOT EXISTS invoice_book AS
    SELECT e.day,i.*,s.payment_id FROM invoices i JOIN entries e ON e.id=i.entry_id
    LEFT JOIN settlements s ON s.invoice_id=i.entry_id;
CREATE VIEW IF NOT EXISTS investment_book AS
    SELECT i.day,i.entry_id,i.number,i.party,i.code,i.base_cents,i.vat_cents,a.description,a.in_service,
           COALESCE((SELECT sum(d.amount_cents) FROM depreciation d WHERE d.invoice_id=a.invoice_id),0)
           AS depreciated_cents
    FROM investments a JOIN invoice_book i ON i.entry_id=a.invoice_id;
"""
_BOOKS = {
    "emitidas": "SELECT * FROM invoice_book WHERE kind='emitida' ORDER BY day,entry_id",
    "recibidas": "SELECT * FROM invoice_book WHERE kind='recibida' ORDER BY day,entry_id",
    "bienes_inversion": "SELECT * FROM investment_book ORDER BY day,entry_id",
    "provisiones_suplidos": "SELECT * FROM funds ORDER BY day,id",
}


@dataclass(frozen=True)
class Posting:
    code: str
    debit: int = 0
    credit: int = 0


def cents(value: int) -> int:
    if type(value) is not int or not 0 <= value < 2**63:
        raise ValueError("Se requieren céntimos enteros no negativos dentro del rango SQLite")
    return value


def _day(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("Fecha ISO AAAA-MM-DD requerida")
    try:
        return date.fromisoformat(value).isoformat()
    except ValueError as exc:
        raise ValueError("Fecha inexistente") from exc


def _text(value: str) -> str:
    if not isinstance(value, str) or not value.strip() or not value.isprintable():
        raise ValueError("Se requiere texto visible en una sola línea")
    return value.strip()


def _euros(text: str) -> int:
    value = text.strip() or "0"
    if re.fullmatch(r"[0-9]{1,3}(?:\.[0-9]{3})+,[0-9]{1,2}", value):
        value = value.replace(".", "")
    if not re.fullmatch(r"[0-9]+(?:[.,][0-9]{1,2})?", value):
        raise ValueError("Importe CSV inválido o con más de dos decimales")
    whole, _, fraction = value.replace(",", ".").partition(".")
    return cents(int(whole) * 100 + int(fraction.ljust(2, "0")))


def _column(header: str) -> str:
    key = unicodedata.normalize("NFKD", header).encode("ascii", "ignore").decode().strip().lower()
    if key in {"cuenta", "codigo", "codcuenta", "codigo de cuenta", "codigo cuenta", "no cuenta", "account", "account code", "code"}:
        return "code"
    if key in {"debe", "debit", "debito", "total debe"}:
        return "debit"
    if key in {"haber", "credit", "credito", "total haber"}:
        return "credit"
    return ""


class Ledger:
    def __init__(self, path: str | Path):
        path = Path(path).absolute()
        fd = os.open(path, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
        try:
            info = os.fstat(fd)
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != os.getuid():
                raise ValueError("El libro debe ser un fichero privado del usuario")
            os.fchmod(fd, 0o600)
            self.db = sqlite3.connect(path)
        finally:
            os.close(fd)
        self.db.row_factory = sqlite3.Row
        try:
            self.db.executescript(_SCHEMA)
        except Exception:
            self.db.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def close(self):
        self.db.close()

    @contextmanager
    def transaction(self, *, write: bool = True):
        try:
            with self.db:
                self.db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
                yield
        except sqlite3.IntegrityError as exc:
            raise ValueError("Registro duplicado o referencia inválida") from exc

    def _post(self, day: str, description: str, postings: Iterable[Posting]) -> int:
        lines = list(postings)
        for line in lines:
            account(line.code)
            if bool(cents(line.debit)) == bool(cents(line.credit)):
                raise ValueError("Cada apunte requiere solo debe o solo haber, positivo")
        if not lines or sum(p.debit for p in lines) != sum(p.credit for p in lines):
            raise ValueError("Asiento descuadrado o vacío")
        entry = self.db.execute("INSERT INTO entries(day,description) VALUES (?,?)",
                                (_day(day), _text(description))).lastrowid
        self.db.executemany("INSERT INTO postings VALUES (?,?,?,?,?)", [
            (entry, n, p.code, p.debit, p.credit) for n, p in enumerate(lines)
        ])
        return entry

    def post(self, day: str, description: str, postings: Iterable[Posting]) -> int:
        with self.transaction():
            return self._post(day, description, postings)

    def invoice(self, day: str, kind: str, number: str, party: str, base_cents: int,
                rate_bps: int, vat_cents: int, withheld_cents: int = 0, code: str | None = None,
                asset: str | None = None, in_service: str | None = None) -> int:
        """Registra las cifras documentadas. Catala contrasta la cuota al generar el borrador."""
        number, party = _text(number), _text(party)
        if kind not in ("emitida", "recibida") or type(rate_bps) is not int or rate_bps not in (0, 400, 1000, 2100):
            raise ValueError("Clase de factura o tipo de IVA no admitido")
        if not cents(base_cents) or cents(withheld_cents) > base_cents:
            raise ValueError("Base o retención inválida")
        total = cents(base_cents + cents(vat_cents) - withheld_cents)
        if not total or (rate_bps == 0 and vat_cents):
            raise ValueError("Total o cuota de IVA inválidos")
        issued = kind == "emitida"
        if code is None:
            code = "705" if issued else "629"
        account(code)
        if asset is not None:
            if issued or not code.startswith("21") or _day(in_service) < _day(day):
                raise ValueError("Se requiere compra de inmovilizado y fecha de puesta en servicio válida")
            counterparty = "523"
        else:
            if in_service is not None or not code.startswith("7" if issued else ("60", "62")):
                raise ValueError("Cuenta incompatible con la clase de factura")
            counterparty = "430" if issued else ("400" if code.startswith("60") else "410")
        if issued:
            lines = [Posting(counterparty, total), Posting(code, credit=base_cents)]
            if vat_cents:
                lines.append(Posting("477", credit=vat_cents))
            if withheld_cents:
                lines.append(Posting("473", withheld_cents))
        else:
            lines = [Posting(code, base_cents), Posting(counterparty, credit=total)]
            if vat_cents:
                lines.append(Posting("472", vat_cents))
            if withheld_cents:
                lines.append(Posting("4751", credit=withheld_cents))
        with self.transaction():
            entry = self._post(day, f"Factura {kind} {number} · {party}", lines)
            self.db.execute("INSERT INTO invoices VALUES (?,?,?,?,?,?,?,?,?,?,?)", (
                entry, kind, number, party, base_cents, rate_bps, vat_cents, withheld_cents,
                code, counterparty, total))
            if asset is not None:
                self.db.execute("INSERT INTO investments VALUES (?,?,?)", (entry, _text(asset), in_service))
            return entry

    def depreciate(self, invoice_id: int, day: str, amount_cents: int) -> int:
        with self.transaction():
            asset = self.db.execute("SELECT * FROM investment_book WHERE entry_id=?", (cents(invoice_id),)).fetchone()
            if (not asset or _day(day) < asset["in_service"]
                    or asset["depreciated_cents"] + cents(amount_cents) > asset["base_cents"]):
                raise ValueError("Bien, fecha o importe de amortización inválido")
            entry = self._post(day, "Amortización " + asset["description"],
                               [Posting("681", amount_cents), Posting("281", credit=amount_cents)])
            self.db.execute("INSERT INTO depreciation VALUES (?,?,?)", (entry, invoice_id, amount_cents))
            return entry

    def fund(self, day: str, kind: str, party: str, reference: str, amount_cents: int) -> int:
        if kind not in ("provision", "suplido") or not cents(amount_cents):
            raise ValueError("Provisión o suplido inválido")
        with self.transaction():
            return self.db.execute(
                "INSERT INTO funds(day,kind,party,reference,amount_cents) VALUES (?,?,?,?,?)",
                (_day(day), kind, _text(party), _text(reference), amount_cents)).lastrowid

    def book(self, name: str) -> list[dict]:
        if name not in _BOOKS:
            raise ValueError("Libro desconocido")
        return [dict(row) for row in self.db.execute(_BOOKS[name])]

    def trial_balance(self, start: str = "0001-01-01", end: str = "9999-12-31") -> dict:
        if _day(start) > _day(end):
            raise ValueError("Periodo invertido")
        # Acumular en Python evita el desbordamiento de SUM de SQLite en diarios muy grandes.
        totals = defaultdict(lambda: [0, 0])
        for code, debit, credit in self.db.execute("""
                SELECT code,debit,credit FROM postings JOIN entries ON id=entry_id
                WHERE day BETWEEN ? AND ? ORDER BY code""", (start, end)):
            totals[code][0] += debit
            totals[code][1] += credit
        return {code: dict(debit=d, credit=c, balance=d-c, nature=account(code).nature)
                for code, (d, c) in totals.items()}

    def profit_loss(self, start: str = "0001-01-01", end: str = "9999-12-31") -> dict:
        balance = self.trial_balance(start, end)
        income = -sum(row["balance"] for code, row in balance.items() if code.startswith("7"))
        expenses = sum(row["balance"] for code, row in balance.items() if code.startswith("6"))
        return dict(income=income, expenses=expenses, result=income-expenses)

    def import_csv(self, day: str, text: str) -> int:
        """Importa sumas en euros en un asiento, conservando ambos lados de cada cuenta."""
        stream = io.StringIO(text.removeprefix("\ufeff"), newline="")
        header = stream.readline()
        stream.seek(0)
        delimiter = next((s for s in (";", "\t", ",") if s in header), ",")
        reader = csv.reader(stream, delimiter=delimiter, strict=True)
        keys = [_column(h) for h in next(reader, [])]
        if any(keys.count(k) != 1 for k in ("code", "debit", "credit")):
            raise ValueError("CSV requiere cuenta, debe y haber sin duplicados")
        lines = []
        seen = set()
        for values in reader:
            if not values:
                continue
            if len(values) != len(keys):
                raise ValueError("Fila CSV incompleta")
            row = dict(zip(keys, values))
            code = row["code"].strip().split(" ", 1)[0]
            account(code)
            if code in seen:
                raise ValueError("Cuenta duplicada en CSV")
            seen.add(code)
            if debit := _euros(row["debit"]):
                lines.append(Posting(code, debit))
            if credit := _euros(row["credit"]):
                lines.append(Posting(code, credit=credit))
        return self.post(day, "Balance de sumas y saldos CSV", lines)

    def beancount(self) -> str:
        rows = list(self.db.execute("""
            SELECT day,id,description,code,debit,credit FROM entries JOIN postings ON entry_id=id
            ORDER BY day,id,line"""))
        names = {code: f"{account(code).root}:PGC{code}" for code in sorted({r["code"] for r in rows})}
        output = ['option "operating_currency" "EUR"']
        output.extend(f'{rows[0]["day"]} open {name} EUR' for name in names.values())
        for entry, group in groupby(rows, key=lambda row: row["id"]):
            lines = list(group)
            description = json.dumps(lines[0]["description"], ensure_ascii=False)
            output.extend(["", f'{lines[0]["day"]} * {description} ^asiento-{entry}'])
            for row in lines:
                amount = row["debit"] - row["credit"]
                euros, fraction = divmod(abs(amount), 100)
                sign = "-" if amount < 0 else ""
                output.append(f'  {names[row["code"]]}  {sign}{euros}.{fraction:02d} EUR')
        return "\n".join(output) + "\n"
