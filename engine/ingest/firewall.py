"""Capa 4 (a): cortafuegos determinista y reconciliador multi-entidad.

Nada llega al motor sin haber pasado por aquí. Lo que no se puede acreditar o repartir se aparta
(`rejected_records`, `held_records`) y se explica en `issues` y `pending_confirmations`.
"""

from __future__ import annotations

import calendar
import math
import re
from dataclasses import dataclass, replace
from datetime import date
from fractions import Fraction
from typing import Sequence

from .amounts import amounts_in_text, parse_cents
from .normalizer import NormalizedDocument, Page
from .schema import (
    AccountBalanceRecord, DividendOrFixedIncomeRecord, ExtractedDocument, InterestIncomeRecord, Issue, Record,
    SecurityDisposalRecord, SecurityTradeRecord,
)

# Retención general del capital mobiliario (art. 101.4 LIRPF): solo para avisar, no para calcular.
SAVINGS_WITHHOLDING_PERCENT = 19


@dataclass(frozen=True)
class PendingConfirmation:
    code: str
    question: str
    file_name: str = ""
    record: Record | None = None


@dataclass(frozen=True)
class MatchedLot:
    """Una porción de venta casada por FIFO con una adquisición."""

    isin: str
    quantity: str
    acquisition_date: str
    disposal_date: str
    acquisition_cents: int  # incluye gastos de adquisición cuando constan
    disposal_cents: int  # neto de gastos de venta
    withholding_cents: int = 0
    repurchase_date: str | None = None  # adquisición homogénea dentro de ±2 meses
    is_exempt_transfer: bool = False
    released_loss_cents: int = 0  # pérdida diferida antes (≤ 0) que se integra al vender la recompra

    @property
    def gain_cents(self) -> int:
        return self.disposal_cents - self.acquisition_cents


@dataclass(frozen=True)
class VerifiedFiscalDossier:
    records: tuple[Record, ...] = ()
    lots: tuple[MatchedLot, ...] = ()
    issues: tuple[Issue, ...] = ()
    pending_confirmations: tuple[PendingConfirmation, ...] = ()
    rejected_records: tuple[Record, ...] = ()
    held_records: tuple[Record, ...] = ()

    def of_type(self, cls: type[Record]) -> tuple[Record, ...]:
        return tuple(r for r in self.records if isinstance(r, cls))


# ---------------------------------------------------------------- anclaje


def quote_in_source(cents: int, page: Page) -> bool:
    """Si el importe aparece literalmente en la página (texto o celda de una tabla)."""
    if cents == 0:
        return True
    target = abs(cents)
    if target in amounts_in_text(page.text):
        return True
    return any((value := parse_cents(cell)) is not None and abs(value) == target
               for row in page.rows for cell in row)


def _squash(text: str) -> str:
    return re.sub(r"\s+", "", text).lower()


def _ground(record: Record, document: NormalizedDocument | None, issues: list[Issue]) -> str:
    """`ok`, `rejected` (hay texto y el número no está) o `unverifiable` (no hay texto)."""
    where = record.provenance
    page = next((p for p in document.pages if p.page_num == where.page), None) if document else None
    meta = dict(file_name=where.file_name, page=where.page, record_kind=record.KIND)
    if page is None:
        issues.append(Issue("ungrounded_value", "la página citada no existe", "error", **meta))
        return "rejected"
    if not page.text:
        return "unverifiable"
    for name in record.money_fields():
        value = getattr(record, name)
        if value and not quote_in_source(value, page):
            issues.append(Issue("ungrounded_value", f"{name}={value} no aparece en la página", "error", **meta))
            return "rejected"
    if where.raw_quote and _squash(where.raw_quote) not in _squash(page.text):
        issues.append(Issue("quote_not_found", "la cita literal no coincide con la página", "warning", **meta))
    return "ok"


# ---------------------------------------------------------------- subtotales y coherencia


def _check_subtotals(records: Sequence[Record], issues: list[Issue], pending: list[PendingConfirmation]) -> None:
    groups: dict[tuple, list[Record]] = {}
    for record in records:
        where = record.provenance
        if where.section_subtotal_cents is None:
            continue
        section = where.section_id or f"{record.KIND}:{where.section_subtotal_cents}"
        groups.setdefault((where.file_sha256, section), []).append(record)
    for rows in groups.values():
        declared = {r.provenance.section_subtotal_cents for r in rows}
        total = sum(getattr(r, r.PRIMARY) for r in rows)
        if declared != {total}:
            first = rows[0].provenance
            message = f"las filas suman {total} y el subtotal declarado es {sorted(declared)} (céntimos)"
            issues.append(Issue("subtotal_mismatch", message, "error", first.file_name, first.page, rows[0].KIND))
            pending.append(PendingConfirmation("subtotal_mismatch", message, first.file_name, rows[0]))


def _check_coherence(record: Record, issues: list[Issue], pending: list[PendingConfirmation]) -> None:
    where = record.provenance
    meta = dict(file_name=where.file_name, page=where.page, record_kind=record.KIND)
    withheld = None
    if isinstance(record, InterestIncomeRecord) and record.source_country == "ES":
        withheld = record.withholding_cents
    elif isinstance(record, DividendOrFixedIncomeRecord):
        if record.foreign_withholding_cents:
            message = ("retención en origen: revisar la deducción por doble imposición internacional "
                       f"(art. 80 LIRPF): {record.foreign_withholding_cents} céntimos")
            issues.append(Issue("foreign_withholding", message, "warning", **meta))
            pending.append(PendingConfirmation("art80_double_taxation", message, where.file_name, record))
        elif not record.isin or record.isin.startswith("ES"):
            withheld = record.spanish_withholding_cents
    if withheld is not None and record.currency == "EUR":
        expected = (record.gross_cents * SAVINGS_WITHHOLDING_PERCENT + 50) // 100
        if abs(withheld - expected) > 1:
            issues.append(Issue("withholding_rate_mismatch",
                                f"retención {withheld} frente al 19 % esperado {expected}", "warning", **meta))


# ---------------------------------------------------------------- cotitulares y divisa


def _share(cents: int, holders: int) -> int:
    quotient = (abs(cents) * 2 + holders) // (2 * holders)  # medio céntimo, hacia arriba
    return quotient if cents >= 0 else -quotient


def _prorate(record: Record) -> Record:
    changes = {
        name: _share(getattr(record, name), record.holders_count)
        for name in record.money_fields() if getattr(record, name) is not None
    }
    if isinstance(record, (SecurityTradeRecord, SecurityDisposalRecord)) and record.quantity:
        text = f"{float(Fraction(record.quantity) / record.holders_count):.8f}".rstrip("0").rstrip(".")
        changes["quantity"] = text
    return replace(record, ownership_basis="prorated_per_holder", **changes)


# ---------------------------------------------------------------- deduplicación


def _identity(record: Record) -> tuple:
    amounts = tuple(getattr(record, n) for n in record.money_fields()
                    if n in ("withholding_cents", "spanish_withholding_cents") or n in (record.PRIMARY, "gross_cents", "acquisition_value_cents"))
    extra = tuple(getattr(record, n, None) for n in
                  ("side", "event_kind", "model", "box", "quantity", "acquisition_date"))
    return (record.KIND, record.currency, amounts, extra)


def _compatible(a: Record, b: Record) -> bool:
    for name in ("isin", "account_ref", "cadastral_ref", "event_date", "trade_date", "disposal_date"):
        left, right = getattr(a, name, None), getattr(b, name, None)
        if name == "account_ref":
            left, right = _squash(left or ""), _squash(right or "")
        if left and right and left != right:
            return False
    return True


def _detail(record: Record) -> int:
    return sum(1 for value in vars(record).values() if value not in (None, "", 0, False, "unknown"))


def _deduplicate(per_document: list[list[Record]], issues: list[Issue]) -> list[Record]:
    """Solo entre documentos distintos: dos filas iguales dentro de uno son dos hechos."""
    kept: list[tuple[int, Record]] = []
    for index, records in enumerate(per_document):
        used: set[int] = set()
        for record in records:
            match = next((
                i for i, (owner, other) in enumerate(kept)
                if owner != index and i not in used and _identity(other) == _identity(record)
                and _compatible(other, record)
            ), None)
            if match is None:
                kept.append((index, record))
                used.add(len(kept) - 1)
                continue
            used.add(match)
            owner, other = kept[match]
            winner, loser = (record, other) if _detail(record) > _detail(other) else (other, record)
            kept[match] = (owner, winner)
            issues.append(Issue(
                "duplicate_record",
                f"mismo hecho en {winner.provenance.file_name} y {loser.provenance.file_name}: se cuenta una vez",
                "info", loser.provenance.file_name, loser.provenance.page, loser.KIND,
            ))
    return [record for _, record in kept]


# ---------------------------------------------------------------- FIFO global y regla de 2 meses


def _add_months(day: date, months: int) -> date:
    year, month = divmod(day.month - 1 + months, 12)
    year, month = day.year + year, month + 1
    return date(year, month, min(day.day, calendar.monthrange(year, month)[1]))


class _Portions:
    """Reparte un importe en porciones proporcionales sin perder ni crear céntimos."""

    def __init__(self, cents: int, quantity: Fraction) -> None:
        self.cents, self.quantity = cents, quantity

    def take(self, quantity: Fraction) -> int:
        part = self.cents if quantity == self.quantity else math.floor(
            self.cents * quantity / self.quantity + Fraction(1, 2))
        self.cents -= part
        self.quantity -= quantity
        return part


def _qty(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{float(value):.8f}".rstrip("0")


def _fifo(records: list[Record], issues: list[Issue], pending: list[PendingConfirmation]) -> list[MatchedLot]:
    """FIFO del art. 37.2 LIRPF sobre todas las entidades a la vez, por ISIN."""
    lots: list[MatchedLot] = []
    isins = sorted({r.isin for r in records if isinstance(r, (SecurityTradeRecord, SecurityDisposalRecord))})
    for isin in isins:
        rows = [r for r in records
                if isinstance(r, (SecurityTradeRecord, SecurityDisposalRecord)) and r.isin == isin]
        disposals = [r for r in rows if isinstance(r, SecurityDisposalRecord)]
        unsized = [r for r in disposals
                   if r.quantity is None or r.acquisition_date is None or r.acquisition_value_cents is None]
        others = len({r.provenance.file_sha256 for r in rows}) > 1
        for r in unsized:
            if r.acquisition_date is None or r.acquisition_value_cents is None:
                message = f"venta de {isin} del {r.disposal_date} sin fecha o valor de adquisición"
                pending.append(PendingConfirmation("missing_acquisition", message, r.provenance.file_name, r))
                continue
            if others:
                message = f"{isin}: venta sin número de títulos; no se puede aplicar el FIFO global"
                pending.append(PendingConfirmation("fifo_quantity_missing", message, r.provenance.file_name, r))
            lots.append(MatchedLot(
                isin, r.quantity or "1", r.acquisition_date, r.disposal_date, r.acquisition_value_cents,
                r.disposal_value_cents - r.expenses_cents, r.withholding_cents,
                is_exempt_transfer=r.is_exempt_transfer,
            ))
        buys: list[list] = []  # [fecha, cantidad restante, reparto del coste, cantidad original]
        sells: list[tuple] = []

        def add_buy(day: str, quantity: Fraction, cost: int) -> None:
            buys.append([day, quantity, _Portions(cost, quantity), quantity])

        for r in rows:
            if isinstance(r, SecurityTradeRecord) and r.side == "buy":
                add_buy(r.trade_date, Fraction(r.quantity), r.amount_cents + r.expenses_cents)
        trade_buys = [(b[0], b[1]) for b in buys]
        for r in rows:
            if isinstance(r, SecurityTradeRecord) and r.side == "sell":
                sells.append((r.trade_date, Fraction(r.quantity), r.amount_cents - r.expenses_cents,
                              r.withholding_cents, False, r))
            elif isinstance(r, SecurityDisposalRecord) and r not in unsized:
                quantity = Fraction(r.quantity)
                sells.append((r.disposal_date, quantity, r.disposal_value_cents - r.expenses_cents,
                              r.withholding_cents, r.is_exempt_transfer, r))
                # La adquisición que declara la venta es un lote, salvo que ya figure como compra.
                if (r.acquisition_date, quantity) in trade_buys:
                    trade_buys.remove((r.acquisition_date, quantity))
                else:
                    add_buy(r.acquisition_date, quantity, r.acquisition_value_cents)
        buys.sort(key=lambda b: b[0])
        claimed: dict[int, Fraction] = {}  # títulos de cada compra que ya difieren una pérdida
        deferred: dict[int, list[_Portions]] = {}
        for day, quantity, proceeds, withheld, exempt, record in sorted(sells, key=lambda s: s[0]):
            available = sum((b[1] for b in buys if b[0] <= day), Fraction(0))
            if available < quantity:
                message = f"{isin}: se venden {_qty(quantity)} el {day} y solo constan {_qty(available)} adquiridos"
                issues.append(Issue("missing_acquisition", message, "error", record.provenance.file_name))
                pending.append(PendingConfirmation("missing_acquisition", message, record.provenance.file_name, record))
                for lot in buys:  # lo que hubiera queda consumido
                    if lot[0] <= day and lot[1]:
                        lot[2].take(lot[1])
                        lot[1] = Fraction(0)
                continue
            money, tax, left = _Portions(proceeds, quantity), _Portions(withheld, quantity), quantity
            matched: list[MatchedLot] = []
            for index, lot in enumerate(buys):
                if not left or lot[0] > day or not lot[1]:
                    continue
                used = min(left, lot[1])
                left -= used
                lot[1] -= used
                released, pool = 0, used
                for portion in deferred.get(index, []):
                    step = min(pool, portion.quantity)
                    if step:
                        released += portion.take(step)
                        pool -= step
                matched.append(MatchedLot(isin, _qty(used), lot[0], day, lot[2].take(used), money.take(used),
                                          tax.take(used), is_exempt_transfer=exempt, released_loss_cents=released))
            declared = getattr(record, "acquisition_date", None)
            if declared and any(m.acquisition_date != declared for m in matched):
                issues.append(Issue(
                    "fifo_reassigned",
                    f"{isin}: la venta del {day} declara adquisición del {declared}; el FIFO global "
                    "(art. 37.2 LIRPF) le asigna otra", "warning", record.provenance.file_name,
                ))
            for match in matched:
                lots.extend(_wash_sale(match, buys, claimed, deferred, issues))
    return lots


def _wash_sale(
    lot: MatchedLot, buys: list[list], claimed: dict[int, Fraction],
    deferred: dict[int, list[_Portions]], issues: list[Issue],
) -> list[MatchedLot]:
    """Separa la porción de una pérdida cubierta por recompras (art. 33.5.f LIRPF).

    Recompra = título adquirido en los dos meses anteriores que sigue en cartera tras la venta, o en
    los dos posteriores. Aquí solo se detecta; quien no computa la pérdida es `WashSaleLossBlock`.
    """
    if lot.gain_cents >= 0 or lot.is_exempt_transfer:
        return [lot]
    day = date.fromisoformat(lot.disposal_date)
    low, high = _add_months(day, -2).isoformat(), _add_months(day, 2).isoformat()
    quantity = Fraction(lot.quantity)
    cost, value, tax, released = (
        _Portions(lot.acquisition_cents, quantity), _Portions(lot.disposal_cents, quantity),
        _Portions(lot.withholding_cents, quantity), _Portions(lot.released_loss_cents, quantity))
    out, left = [], quantity
    for index, (bought, remaining, _, original) in enumerate(buys):
        if not left or not low <= bought <= high:
            continue
        held = original if bought > lot.disposal_date else remaining
        used = min(left, held - claimed.get(index, Fraction(0)))
        if used <= 0:
            continue
        claimed[index] = claimed.get(index, Fraction(0)) + used
        left -= used
        part = replace(lot, quantity=_qty(used), acquisition_cents=cost.take(used), disposal_cents=value.take(used),
                       withholding_cents=tax.take(used), released_loss_cents=released.take(used),
                       repurchase_date=bought)
        deferred.setdefault(index, []).append(_Portions(part.gain_cents, used))
        out.append(part)
        issues.append(Issue(
            "wash_sale_two_months",
            f"{lot.isin}: pérdida del {lot.disposal_date} con recompra el {bought} "
            f"({_qty(used)} títulos, {part.gain_cents} céntimos no computables aún, art. 33.5.f LIRPF)",
            "warning",
        ))
    if left:
        out.append(replace(lot, quantity=_qty(left), acquisition_cents=cost.cents, disposal_cents=value.cents,
                           withholding_cents=tax.cents, released_loss_cents=released.cents))
    return out


# ---------------------------------------------------------------- orquestación


def verify(
    documents: Sequence[NormalizedDocument], extracted: Sequence[ExtractedDocument]
) -> VerifiedFiscalDossier:
    by_sha = {d.file_sha256: d for d in documents}
    issues: list[Issue] = []
    pending: list[PendingConfirmation] = []
    rejected: list[Record] = []
    held: list[Record] = []
    per_document: list[list[Record]] = []
    seen_files: set[str] = set()

    for doc in documents:
        for warning in doc.warnings:
            issues.append(Issue("unreadable_document", warning, "warning", doc.file_name))

    for extraction in extracted:
        issues.extend(extraction.issues)
        if extraction.file_sha256 in seen_files:
            issues.append(Issue("duplicate_file", "fichero aportado dos veces", "info", extraction.file_name))
            continue
        seen_files.add(extraction.file_sha256)
        _check_subtotals(extraction.records, issues, pending)
        accepted: list[Record] = []
        for record in extraction.records:
            name = record.provenance.file_name
            status = _ground(record, by_sha.get(record.provenance.file_sha256), issues)
            if status == "rejected":
                rejected.append(record)
                continue
            if status == "unverifiable":
                held.append(record)
                pending.append(PendingConfirmation(
                    "unverifiable_ocr",
                    f"{record.KIND} leído de una página sin capa de texto: confirmar los importes o aportar OCR",
                    name, record,
                ))
                continue
            _check_coherence(record, issues, pending)
            if record.holders_count > 1:
                if record.ownership_basis == "total_contract":
                    record = _prorate(record)
                elif record.ownership_basis == "unknown":
                    held.append(record)
                    pending.append(PendingConfirmation(
                        "ownership_basis_unknown",
                        f"{record.KIND} con {record.holders_count} titulares: ¿el importe es del 100 % o ya es tu parte?",
                        name, record,
                    ))
                    continue
            if record.currency != "EUR":
                held.append(record)
                pending.append(PendingConfirmation(
                    "fx_conversion_required",
                    f"{record.KIND} en {record.currency}: falta el contravalor en euros", name, record,
                ))
                continue
            accepted.append(record)
        per_document.append(accepted)

    records = _deduplicate(per_document, issues)
    lots = _fifo(records, issues, pending)
    return VerifiedFiscalDossier(
        tuple(records), tuple(lots), tuple(issues), tuple(pending), tuple(rejected), tuple(held),
    )
