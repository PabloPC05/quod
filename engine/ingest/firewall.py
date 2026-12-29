"""Capa 4 (a): cortafuegos determinista y reconciliador multi-entidad.

Nada llega al motor sin haber pasado por aquí. Lo que no se puede acreditar o repartir se aparta
(`rejected_records`, `held_records`) y se explica en `issues` y `pending_confirmations`.
"""

from __future__ import annotations

import calendar
import math
import re
from dataclasses import dataclass, field, replace
from datetime import date
from fractions import Fraction
from typing import Sequence

from .amounts import amounts_in_text, parse_cents
from .coherence import DEFAULT_TAX_YEAR, check_coherence, euros
from .normalizer import NormalizedDocument, Page
from .pdf_heuristic import _columns, _fold, _money
from .schema import (
    AccountBalanceRecord, DividendOrFixedIncomeRecord, ExtractedDocument, InterestIncomeRecord, Issue, Record,
    SecurityDisposalRecord, SecurityTradeRecord,
)


@dataclass(frozen=True)
class PendingConfirmation:
    code: str
    question: str
    file_name: str = ""
    record: Record | None = None
    affected: tuple[Record, ...] = ()


@dataclass(frozen=True)
class Reconciliation:
    file_name: str
    category: str
    declared_cents: int
    observed_cents: int
    pages: tuple[int, ...]
    section_id: str | None = None
    file_sha256: str = ""

    @property
    def difference_cents(self) -> int:
        return self.observed_cents - self.declared_cents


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

    sale: Record | None = field(default=None, repr=False, compare=False)

    @property
    def gain_cents(self) -> int:
        return self.disposal_cents - self.acquisition_cents


@dataclass(frozen=True)
class _Review:
    """Permite repetir la verificación sin conservar archivos binarios ni volver a consultar a la IA."""
    documents: tuple[NormalizedDocument, ...]
    extracted: tuple[ExtractedDocument, ...]
    decisions: tuple[tuple[str, Record, str], ...] = ()
    unknown_totals: frozenset[str] = frozenset()


@dataclass(frozen=True)
class VerifiedFiscalDossier:
    records: tuple[Record, ...] = ()
    lots: tuple[MatchedLot, ...] = ()
    issues: tuple[Issue, ...] = ()
    pending_confirmations: tuple[PendingConfirmation, ...] = ()
    rejected_records: tuple[Record, ...] = ()
    held_records: tuple[Record, ...] = ()
    reconciliations: tuple[Reconciliation, ...] = ()
    blocked_by_unknown: tuple[Record, ...] = ()
    tax_year: int = DEFAULT_TAX_YEAR
    _review: _Review | None = field(default=None, repr=False, compare=False)

    @property
    def verified_records(self) -> tuple[Record, ...]:
        """Las filas legibles de tablas parciales siguen visibles en records para revisión."""
        return tuple(r for r in self.records if r not in self.held_records and r not in self.blocked_by_unknown)

    def of_type(self, cls: type[Record]) -> tuple[Record, ...]:
        return tuple(r for r in self.verified_records if isinstance(r, cls))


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


def _source_line(record: Record, document: NormalizedDocument) -> str:
    """Contrasta también la línea original si el modelo citó solo el número y omitió la etiqueta."""
    ref = record.provenance
    page = next(p for p in document.pages if p.page_num == ref.page)
    if ref.raw_quote:
        needle = _squash(ref.raw_quote)
        matches = [line for line in page.text.splitlines() if needle in _squash(line)]
    else:
        amount = abs(getattr(record, record.PRIMARY))
        matches = [line for line in page.text.splitlines() if amount in amounts_in_text(line)]
    return matches[0] if len(matches) == 1 else ref.raw_quote


def _ground(record: Record, document: NormalizedDocument | None, issues: list[Issue]) -> str:
    """`ok`, `rejected` (hay texto y el número no está) o `unverifiable` (no hay texto)."""
    where = record.provenance
    page = next((p for p in document.pages if p.page_num == where.page), None) if document else None
    meta = dict(file_name=where.file_name, page=where.page, record_kind=record.KIND, record=record)
    if page is None:
        issues.append(Issue("ungrounded_value", "la página citada no existe", "error", **meta))
        return "rejected"
    if not page.text:
        return "unverifiable"
    for name in record.money_fields():
        value = getattr(record, name)
        if name == "acquisition_value_cents" and value == 0 and 0 not in amounts_in_text(where.raw_quote):
            issues.append(Issue("ungrounded_value", "El valor de compra cero no figura en la cita.", "error", **meta))
            return "rejected"
        if not value:
            continue
        if where.amounts_in_cents:
            grounded = any(where.cell_cents(cell) == value for row in page.rows for cell in row)
        else:
            grounded = quote_in_source(value, page)
        if not grounded:
            issues.append(Issue("ungrounded_value", f"{name}={value} no aparece en la página", "error", **meta))
            return "rejected"
    if where.raw_quote and _squash(where.raw_quote) not in _squash(page.text):
        issues.append(Issue("quote_not_found", "la cita literal no coincide con la página", "error", **meta))
        return "rejected"
    return "ok"


# ---------------------------------------------------------------- subtotales y coherencia


_TOTAL = re.compile(
    r"^\s*total(?:es)?\s+(?:de\s+)?(intereses|dividendos|reembolsos(?:\s*(?:/|y)\s*ventas)?|"
    r"ventas|retenciones|saldos)\b", re.I)


def _category(row: Record) -> str:
    if isinstance(row, InterestIncomeRecord):
        return "intereses"
    if isinstance(row, DividendOrFixedIncomeRecord):
        return "dividendos"
    if isinstance(row, AccountBalanceRecord):
        return "saldos"
    if isinstance(row, SecurityDisposalRecord) or isinstance(row, SecurityTradeRecord) and row.side == "sell":
        return "reembolsos/ventas"
    return row.KIND


def _withholding(row: Record) -> int | None:
    if isinstance(row, DividendOrFixedIncomeRecord):
        return row.spanish_withholding_cents
    return getattr(row, "withholding_cents", None)


def _check_subtotals(
    extraction: ExtractedDocument, document: NormalizedDocument | None, issues: list[Issue],
    pending: list[PendingConfirmation], checks: list[Reconciliation],
) -> set[Record]:
    """Cuadra antes de prorratear o deduplicar. Un total solo en la última fila cubre todo el bloque."""
    blocked: set[Record] = set()

    def compare(rows: list[Record], category: str, declared: int, section: str | None,
                total_page: int | None = None) -> None:
        pages = {r.provenance.page for r in rows}
        if total_page:
            pages.add(total_page)
        observed = sum((_withholding(r) or 0) if category == "retenciones" else getattr(r, r.PRIMARY)
                       for r in rows)
        check = Reconciliation(extraction.file_name, category, declared, observed, tuple(sorted(pages)),
                               section, extraction.file_sha256)
        checks.append(check)
        if not check.difference_cents:
            return
        message = (f"{category}, páginas {', '.join(map(str, check.pages))}. Filas {euros(observed)}, "
                   f"total declarado {euros(declared)}, diferencia {euros(check.difference_cents)}.")
        first = rows[0] if rows else None
        issues.append(Issue("subtotal_mismatch", message, "error", extraction.file_name, check.pages[0],
                            first.KIND if first else ""))
        pending.append(PendingConfirmation("subtotal_mismatch", message, extraction.file_name, first, tuple(rows)))
        blocked.update(rows)

    groups: dict[tuple, list[Record]] = {}
    for row in extraction.records:
        groups.setdefault((row.provenance.section_id, _category(row)), []).append(row)
    for (section, category), rows in groups.items():
        for field, label in (("section_subtotal_cents", category), ("section_withholding_cents", "retenciones")):
            totals = {getattr(r.provenance, field) for r in rows} - {None}
            for declared in sorted(totals):
                compare(rows, label, declared, section)

    # El modelo puede omitir tanto un total impreso como una categoría entera.
    # En una tabla sin etiquetas en la última fila solo usamos columnas inequívocas.
    categories = {_category(r) for r in extraction.records}
    if document is None:
        return blocked
    for page in document.pages:
        columns = []
        for line in page.text.splitlines():
            if not re.match(r"^\s*total(?:es)?\b", line, re.I):
                if not amounts_in_text(line):
                    columns = [k for k in _columns(_fold(line)) if k not in ("date", "acquired", "sold", "quantity")]
                continue
            amounts = _money(line)
            match = _TOTAL.match(line)
            if match and len(amounts) == 1:
                category = match[1].lower()
                if category.startswith(("venta", "reembolso")):
                    category = "reembolsos/ventas"
                if category == "retenciones":
                    rows = [r for r in extraction.records if _withholding(r) is not None]
                else:
                    rows = [r for r in extraction.records if _category(r) == category]
                compare(rows, category, amounts[0], None, page.page_num)
            elif (len(categories) == 1 and len(amounts) == len(columns)
                  and not any(r.provenance.section_subtotal_cents is not None for r in extraction.records)):
                category = next(iter(categories))
                primary = {"intereses": "gross", "dividendos": "gross",
                           "saldos": "balance", "reembolsos/ventas": "proceeds"}.get(category)
                if primary in columns:
                    rows = list(extraction.records)
                    compare(rows, category, amounts[columns.index(primary)], None, page.page_num)
                    if "withheld" in columns:
                        compare(rows, "retenciones", amounts[columns.index("withheld")], None, page.page_num)
            columns = []
    return blocked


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
                  ("side", "event_kind", "model", "box", "quantity", "acquisition_date",
                   "sole_minor_birth_date", "listed_share_cost_cents", "issuer"))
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
        unsized = [r for r in disposals if r.quantity is None]
        others = len({r.provenance.file_sha256 for r in rows}) > 1
        for r in unsized:
            if others:
                message = f"{isin}: venta sin número de títulos; no se puede aplicar el FIFO global"
                pending.append(PendingConfirmation("fifo_quantity_missing", message, r.provenance.file_name, r))
            lots.append(MatchedLot(
                isin, r.quantity or "1", r.acquisition_date, r.disposal_date, r.acquisition_value_cents,
                r.disposal_value_cents - r.expenses_cents, r.withholding_cents,
                is_exempt_transfer=r.is_exempt_transfer, sale=r,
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
                                          tax.take(used), is_exempt_transfer=exempt,
                                          released_loss_cents=released, sale=record))
            declared = getattr(record, "acquisition_date", None)
            if declared and any(m.acquisition_date != declared for m in matched):
                issues.append(Issue(
                    "fifo_reassigned",
                    f"{isin}: la venta del {day} declara adquisición del {declared}; el FIFO global "
                    "(art. 37.2 LIRPF) le asigna otra", "warning", record.provenance.file_name,
                    record.provenance.page, record.KIND, record,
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
    documents: Sequence[NormalizedDocument], extracted: Sequence[ExtractedDocument], *, tax_year: int = DEFAULT_TAX_YEAR
) -> VerifiedFiscalDossier:
    review = _Review(tuple(replace(d, raw_bytes=b"") for d in documents), tuple(extracted))
    return _verify(review, tax_year)


def _verify(review: _Review, tax_year: int) -> VerifiedFiscalDossier:
    decisions = {(code, row): answer for code, row, answer in review.decisions}
    unknown = tuple(dict.fromkeys(row for code, row, answer in review.decisions if answer == "no_lo_se"))
    documents, extracted = review.documents, review.extracted
    by_sha = {d.file_sha256: d for d in documents}
    issues: list[Issue] = []
    pending: list[PendingConfirmation] = []
    rejected: list[Record] = []
    held: list[Record] = []
    per_document: list[list[Record]] = []
    checks: list[Reconciliation] = []
    partial: list[Record] = []
    seen_files: set[str] = set()

    for file_name in sorted(review.unknown_totals):
        issues.append(Issue("blocked_by_unknown", "El titular no puede identificar las filas del total.",
                            "error", file_name))
    for row in unknown:
        ref = row.provenance
        issues.append(Issue("blocked_by_unknown", "El titular ha respondido «No lo sé».", "error",
                            ref.file_name, ref.page, row.KIND))
    for doc in documents:
        for warning in doc.warnings:
            issues.append(Issue("unreadable_document", warning, "warning", doc.file_name))

    for extraction in extracted:
        issues.extend(extraction.issues)
        if extraction.file_sha256 in seen_files:
            issues.append(Issue("duplicate_file", "fichero aportado dos veces", "info", extraction.file_name))
            continue
        seen_files.add(extraction.file_sha256)
        document = by_sha.get(extraction.file_sha256)
        mismatched = _check_subtotals(extraction, document, issues, pending, checks)
        accepted: list[Record] = []
        for record in extraction.records:
            name = record.provenance.file_name
            ref = record.provenance
            status = _ground(record, document if ref.file_sha256 == extraction.file_sha256 else None, issues)
            if status == "rejected":
                rejected.append(record)
                pending.append(PendingConfirmation(issues[-1].code, issues[-1].message, name, record))
                continue
            if status == "unverifiable":
                held.append(record)
                pending.append(PendingConfirmation(
                    "unverifiable_ocr",
                    f"{record.KIND} leído de una página sin capa de texto: confirmar los importes o aportar OCR",
                    name, record,
                ))
                continue
            failures = check_coherence(record, tax_year, source_line=_source_line(record, document))
            if decisions.get(("withholding_rate_mismatch", record)) == "si":
                failures = tuple(i for i in failures if i.code != "withholding_rate_mismatch")
                issues.append(Issue("withholding_confirmed", "El titular confirmó la retención del documento.",
                                    "info", name, ref.page, record.KIND))
            issues.extend(failures)
            pending.extend(PendingConfirmation(i.code, i.message, name, record) for i in failures)
            if any(i.severity == "error" for i in failures) or record in mismatched:
                held.append(record)
                if not failures and any(i.code == "skipped_row" and i.page == ref.page for i in extraction.issues):
                    partial.append(record)
                continue
            if isinstance(record, DividendOrFixedIncomeRecord) and record.foreign_withholding_cents:
                message = f"Retención en origen de {euros(record.foreign_withholding_cents)}. Revisar doble imposición."
                issues.append(Issue("foreign_withholding", message, "warning", name, ref.page, record.KIND, record))
                pending.append(PendingConfirmation("art80_double_taxation", message, name, record))
            if record in unknown and any(p.record == record for p in pending):
                held.append(record)
                continue
            basis = decisions.get(("ownership_basis_unknown", record))
            if basis in ("total_contract", "prorated_per_holder"):
                record = replace(record, ownership_basis=basis)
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
    unmatched = [p.record for p in pending if p.code in ("missing_acquisition", "fifo_quantity_missing")
                 and p.record in records]
    held.extend(unmatched)
    return VerifiedFiscalDossier(
        tuple(r for r in records if r not in unmatched) + tuple(partial),
        tuple(lot for lot in lots if lot.sale not in unmatched),
        issues=tuple(issues), pending_confirmations=tuple(pending), rejected_records=tuple(rejected),
        held_records=tuple(held), reconciliations=tuple(checks), blocked_by_unknown=unknown,
        tax_year=tax_year, _review=review,
    )
