"""Lectura local de tablas y bloques fiscales. Solo se transcriben importes impresos.

La geometría de PDF ya se ha resuelto en normalizer. Las columnas se identifican por
su encabezado y orden, nunca por coordenadas fijas o por el emisor del documento.
"""

from __future__ import annotations

import re
import unicodedata
from collections.abc import Iterator
from dataclasses import dataclass, replace

from .amounts import amount_tokens, parse_cents, parse_date, parse_quantity
from .normalizer import NormalizedDocument, Page
from .schema import (
    AccountBalanceRecord, AeatBoxSummaryRecord, DividendOrFixedIncomeRecord, EmploymentIncomeRecord,
    ExtractedDocument, FundReimbursementRecord, InterestIncomeRecord, Issue, MortgagePaymentRecord,
    RealEstateRecord, Record, SchemaError, SecurityDisposalRecord, SecurityTradeRecord, SourceProvenance,
)


def _fold(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(c))


_HOLDERS = re.compile(r"\b(?:(?:numero de|n[.º°o]*\s*(?:de)?)\s*titulares\s*[:=]?|titulares\s*[:=])\s*(\d{1,3})\b")
_LOAN = r"prestamo\w*|hipotec\w*|mortgage\w*|loan\w*"


@dataclass(frozen=True)
class _Ownership:
    holders: int
    basis: str
    mortgage_basis: str


def _ownership(document: NormalizedDocument) -> _Ownership:
    text = " ".join(_fold(" ".join(page.text for page in document.pages)).split())
    counts = {int(n) for n in _HOLDERS.findall(text) if int(n)}
    holders = counts.pop() if len(counts) == 1 else 1
    exception = re.search(rf"\b(?:excepto|salvo|a excepcion de|except)\b.{{0,35}}?\b(?:{_LOAN})", text)
    general = text[:exception.start()] if exception else text
    proportional = re.search(
        r"\b(?:parte proporcional|prorratead\w*|imputad\w*.{0,55}proporcional\w*|"
        r"dividir (?:los )?importes totales entre (?:todos )?los titulares|pro rata|prorated)\b", general,
    )
    total = re.search(r"\b(?:importes? total(?:es)? (?:por|del|de cada) (?:contrato|cuenta)|"
                      r"100\s*% (?:del|de cada) (?:contrato|cuenta)|total per contract)\b", general)
    if bool(total) == bool(proportional) or re.search(r"\bno (?:se )?(?:prorratea|han prorrateado)", general):
        basis = "unknown"
    else:
        basis = "total_contract" if total else "prorated_per_holder"
    return _Ownership(holders, basis, "total_contract" if exception and basis == "prorated_per_holder" else basis)


# Los patrones largos preceden a los cortos (p. ej., retención en origen / retención).
_LABELS = {
    "balance": r"saldo (?:al? )?31(?:[./-]12(?:[./-]\d{2,4})?| de diciembre)|year[- ]end balance|balance (?:at )?31/12",
    "average": r"saldo medio(?: del)?(?: ultimo trimestre| 4[ºo]? trimestre)?|(?:q4 )?average balance",
    "principal": r"(?:capital |principal |importe )?amortizad[oa]|amortizacion(?: de capital)?|principal(?: repaid)?",
    "social": r"cotizaciones(?: a la seguridad social)?|seguridad social|social security",
    "cadastral": r"valor catastral|cadastral value",
    "rental": r"alquiler(?:es)?|ingresos (?:del )?alquiler|rent(?:al income)?",
    "acquired": r"(?:fecha|f\.?) (?:de )?(?:adquisicion|compra)|acquisition date|purchase date",
    "sold": r"(?:fecha|f\.?) (?:de )?(?:transmision|venta|reembolso)|(?:disposal|sale|redemption) date",
    "cost": r"(?:(?:valor|importe) (?:de )?)?(?:adquisicion|compra)|acquisition (?:cost|value)|purchase value",
    "proceeds": r"(?:(?:valor|importe) (?:de )?)?(?:transmision|venta|reembolso)|(?:sale|disposal) (?:value|proceeds)",
    "quantity": r"(?:n[ºo]? (?:de )?)?(?:titulos|participaciones|cantidad|quantity|shares|units)",
    "date": r"fecha(?: de operacion| valor)?|(?:trade )?date",
    "foreign": r"retencion (?:en (?:el )?origen|extranjera|origen)|foreign (?:withholding|tax)",
    "withheld": r"retencion(?:es)?|withholding(?: tax)?|tax withheld",
    "expenses": r"gastos|comision(?:es)?|fees?|expenses|commission",
    "gross": r"rendimientos? (?:integros? )?del trabajo|"
             r"(?:rendimientos?|ingresos?|importes?|retribuciones) (?:integros?|brutos?|dinerarias)|"
             r"retribuciones|bruto|gross(?: income| amount)?",
    "interest": r"interes(?:es)?(?: brutos?)?|(?:gross )?interest",
    "dividend": r"dividendos?|cupon(?:es)?|dividends?|coupons?",
    "amount": r"importe|amount",
}
_HEADER = re.compile(r"\b(?:" + "|".join(f"(?P<{k}>{v})" for k, v in _LABELS.items()) + r")\b")
_DATE = re.compile(r"\b(?:\d{1,2}[./-]\d{1,2}[./-]\d{4}|\d{4}-\d\d-\d\d)\b")
_ISIN = re.compile(r"\b[A-Z]{2}[A-Z0-9]{9}\d\b")
_SIDE = re.compile(r"\b(compra|venta|buy|sell)\b")
_CODE = re.compile(r"^\s*(?:(?:casilla|clave|box)\s*[:.]?\s*)?\[?([a-z]\d{3}|\d{4})\]?(?![\w/]|[.,-]\d)")
_TOTAL = re.compile(r"^(?:sub)?total(?:es|s)?\b|^suma\b")
_SECTIONS = {
    "mortgage": rf"\b(?:{_LOAN})",
    "employment": r"\b(?:trabajo|retribuciones|salarios?|employment|salary)\b",
    "estate": r"\b(?:inmuebles?|inmobiliario|catastral|real estate)\b",
    "fund": r"\b(?:reembolsos?|fondos?|redemptions?|funds?)\b",
    "fixed": r"\b(?:cupon(?:es)?|renta fija|bonos?|coupons?|fixed income)\b",
    "dividend": r"\b(?:dividendos?|dividends?|clase de valor|acciones)\b",
    "account": r"\b(?:cuentas?|depositos?|saldos?|capital mobiliario|intereses|interest|accounts?|deposits?)\b",
}


def _section(line: str, previous: str) -> str:
    for name, pattern in _SECTIONS.items():
        if re.search(pattern, line):
            if (name == "account" and previous == "mortgage" and re.search(r"\b(intereses|interest)\b", line)
                    and not re.search(r"\b(cuentas?|depositos?|retencion|withholding)\b", line)):
                return previous
            return name
    return previous


def _columns(line: str) -> list[str]:
    names = [m.lastgroup for m in _HEADER.finditer(" ".join(line.split()))]
    if "gross" in names:
        names = [n for n in names if n not in ("interest", "dividend")]
    if "quantity" in names and ("amount" in names or "gross" in names):
        names = ["amount" if n == "gross" else n for n in names if n not in ("cost", "proceeds")]
    if "amount" in names and "quantity" not in names and len(names) >= 2:
        names.remove("amount")
    return ["gross" if n in ("interest", "dividend") else n for n in names]


def _money(line: str) -> list[int]:
    values = []
    for m in amount_tokens(line):
        value = parse_cents(m[1])
        if value is None:
            raise SchemaError("importe fuera de rango")
        before, after = line[:m.start()].rstrip(), line[m.end(1):].lstrip()
        if before.endswith(("-", "−")) or (before.endswith("(") and after.startswith(")")):
            value = -value
        values.append(value)
    return values


def _read_row(columns: list[str], line: str) -> dict:
    """No desplazar valores si falta una columna. Fechas y títulos no son dinero."""
    data = {}
    folded = _fold(line)
    isin = _ISIN.search(line.upper())
    if isin:
        data["isin"] = isin[0].upper()
    side = _SIDE.search(folded)
    if side:
        data["side"] = "buy" if side[1] in ("compra", "buy") else "sell"
    currency = re.search(r"\b(EUR|USD|GBP|CHF|JPY|CAD|AUD|SEK|NOK|DKK|HKD|CNY)\b", line.upper())
    if currency:
        data["currency"] = currency[1]
    dates = [n for n in columns if n in ("date", "acquired", "sold")]
    if dates:
        tokens = _DATE.findall(line)
        if len(tokens) != len(dates) or not all(parse_date(t) for t in tokens):
            raise SchemaError("fechas ausentes o ambiguas")
        data.update(zip(dates, map(parse_date, tokens)))
    fields = [n for n in columns if n not in dates]
    if "quantity" in fields:
        clean = _DATE.sub(" ", line)
        numbers = list(re.finditer(r"(?<![\w.,/-])-?\d+(?:[.,]\d+)*(?![\w.,/-]|\s*%)", clean))
        if len(numbers) != len(fields):
            raise SchemaError("cantidad de títulos ambigua")
        quantity = numbers[fields.index("quantity")]
        data["quantity"] = parse_quantity(quantity[0])
        if not data["quantity"]:
            raise SchemaError("número de títulos ilegible")
        line = clean[:quantity.start()] + " " + clean[quantity.end():]
        fields.remove("quantity")
    amounts = _money(line)
    if len(amounts) != len(fields) or len(set(fields)) != len(fields):
        raise SchemaError("los importes no coinciden con las columnas")
    data.update(zip(fields, amounts))
    return data


def _record(data: dict, section: str, source: SourceProvenance, ownership: _Ownership) -> Record:
    source = replace(source, withholding_declared="withheld" in data, social_security_declared="social" in data)
    common = dict(provenance=source, holders_count=ownership.holders,
                  ownership_basis=ownership.mortgage_basis if section == "mortgage" else ownership.basis,
                  currency=data.get("currency", "EUR"))
    expenses = data.get("expenses", 0)
    withheld = data.get("withheld", 0)
    isin = data.get("isin", "")
    if "balance" in data:
        return AccountBalanceRecord(**common, balance_dec31_cents=data["balance"],
                                    q4_average_balance_cents=data.get("average"))
    if "principal" in data and section == "mortgage":
        return MortgagePaymentRecord(**common, principal_cents=data["principal"],
                                     interest_cents=data.get("gross", 0), commission_cents=expenses)
    if "cadastral" in data or "rental" in data:
        return RealEstateRecord(**common, cadastral_value_cents=data.get("cadastral", 0),
                                rental_gross_cents=data.get("rental", 0), rental_expenses_cents=expenses,
                                use="rented" if "rental" in data else "unknown")
    if isin and "proceeds" in data and ("sold" in data or "date" in data):
        cls = FundReimbursementRecord if section == "fund" else SecurityDisposalRecord
        return cls(**common, isin=isin, disposal_date=data.get("sold") or data["date"],
                   acquisition_date=data.get("acquired"), acquisition_value_cents=data.get("cost"),
                   disposal_value_cents=data["proceeds"], quantity=data.get("quantity"),
                   expenses_cents=expenses, withholding_cents=withheld)
    if isin and {"date", "side", "quantity", "amount"} <= data.keys():
        return SecurityTradeRecord(**common, isin=isin, side=data["side"], trade_date=data["date"],
                                   quantity=data["quantity"], amount_cents=data["amount"],
                                   expenses_cents=expenses, withholding_cents=withheld)
    if "gross" in data:
        if section == "employment" or "social" in data:
            return EmploymentIncomeRecord(**common, gross_cents=data["gross"], withholding_cents=withheld,
                                          social_security_cents=data.get("social", 0))
        if section in ("dividend", "fixed") or isin:
            return DividendOrFixedIncomeRecord(
                **common, isin=isin, gross_cents=data["gross"], event_date=data.get("date"),
                income_kind="fixed_income" if section == "fixed" else "dividend",
                spanish_withholding_cents=withheld, foreign_withholding_cents=data.get("foreign", 0),
                custody_expenses_cents=expenses,
            )
        if section in ("", "account") and "withheld" in data:
            return InterestIncomeRecord(**common, gross_cents=data["gross"], withholding_cents=withheld,
                                        expenses_cents=expenses, event_date=data.get("date"))
    raise SchemaError("faltan campos para identificar el hecho fiscal")


def _records(data: dict, section: str, source: SourceProvenance, ownership: _Ownership) -> list[Record]:
    rows = [_record(data, section, source, ownership)]
    if {"balance", "gross", "withheld"} <= data.keys():
        # Una cuenta puede declarar patrimonio y rentas en la misma fila.
        income = {k: v for k, v in data.items() if k not in ("balance", "average")}
        rows.append(_record(income, section, source, ownership))
    return rows


_SUBTOTAL_FIELDS = {
    "balance_dec31_cents": "balance", "principal_cents": "principal", "gross_cents": "gross",
    "disposal_value_cents": "proceeds", "amount_cents": "amount", "cadastral_value_cents": "cadastral",
}


def _lines(page: Page) -> Iterator[tuple[int, str, str]]:
    """Mantiene el desplazamiento literal también con CRLF y filas ya segmentadas."""
    offset = 0
    for i, literal in enumerate(page.lines or page.text.splitlines()):
        pos = page.text.find(literal, offset)
        if pos < 0:
            continue
        offset = pos + len(literal)
        cells = page.rows[i] if i < len(page.rows) else ()
        yield pos, literal, "  ".join(cells) if cells else literal


def _read_page(document: NormalizedDocument, page: Page, ownership: _Ownership,
               records: list[Record], issues: list[Issue]) -> None:
    section = ""
    table: list[str] = []
    needs_isin = fiscal_keys = False
    first_row = 0
    block: dict = {}
    start = end = 0

    def warn(reason: str) -> None:
        issues.append(Issue("skipped_row", reason, "warning", document.file_name, page.page_num))

    def source(quote: str) -> SourceProvenance:
        return SourceProvenance(document.file_sha256, document.file_name, page.page_num, quote,
                                extractor_layer="geometric" if page.has_text_layer else "ocr_vlm")

    def flush() -> None:
        if block:
            try:
                records.extend(_records(block, section, source(page.text[start:end]), ownership))
            except SchemaError as exc:
                warn(str(exc))
            block.clear()

    def box(code: re.Match, line: str, literal: str, amounts: list[int], columns: list[str]) -> None:
        # Las claves identifican filas, no determinan por sí solas su naturaleza fiscal.
        if len(amounts) == 1:
            value = amounts[0]
        elif len(columns) == len(amounts) and "gross" in columns:
            value = amounts[columns.index("gross")]
        else:
            warn("clave fiscal sin importe principal inequívoco")
            return
        before_amount = line.strip()[:next(amount_tokens(line.strip())).start()]
        records.append(AeatBoxSummaryRecord(
            provenance=source(literal), box=code[1].upper(), model="datos_fiscales", amount_cents=value,
            description=before_amount[code.end():].strip(" .:-"),
        ))

    def subtotal(line: str) -> None:
        if first_row == len(records):
            return
        fields = [k for k in table if k not in ("date", "acquired", "sold", "quantity")]
        amounts = _money(line)
        if len(fields) != len(amounts):
            return
        totals = dict(zip(fields, amounts))
        for index in range(first_row, len(records)):
            row = records[index]
            field = _SUBTOTAL_FIELDS.get(row.PRIMARY)
            if field in totals and not isinstance(row, AeatBoxSummaryRecord):
                provenance = replace(row.provenance, section_id=f"{page.page_num}:{first_row}:{field}",
                                     section_subtotal_cents=totals[field],
                                     section_withholding_cents=totals.get("withheld") if hasattr(
                                         row, "withholding_cents") or isinstance(row, DividendOrFixedIncomeRecord)
                                     else None)
                records[index] = replace(row, provenance=provenance)

    for pos, literal, line in _lines(page):
        folded = _fold(line.strip())
        if not folded:
            continue
        try:
            if _TOTAL.match(folded):
                flush()
                if table:
                    subtotal(line)
                    table = []
                section = ""
                continue

            amounts = _money(line)
            holder_count = _HOLDERS.search(folded)
            if holder_count and int(holder_count[1]):
                flush()
                ownership = replace(ownership, holders=int(holder_count[1]))
                if not amounts:
                    table = []
                    continue

            columns = _columns(folded)
            code = _CODE.match(folded)
            if code and code[1].isdigit():
                year = 1900 <= int(code[1]) <= 2100 and folded[0].isdigit()
                if year or (table and not folded.startswith(("casilla", "box", "["))):
                    code = None
            if not amounts:
                flush()
                # La prosa de reparto puede citar préstamos sin abrir una sección de hipotecas.
                if not re.search(r"\b(?:excepto|salvo|proporcional|prorratead\w*)\b", folded):
                    section = _section(folded, section)
                table = columns if len(columns) >= 2 or columns == ["balance"] else []
                needs_isin = "isin" in folded
                fiscal_keys = bool(re.search(r"\b(?:clave|codigo|key)\b", folded))
                first_row = len(records)
                continue

            # Una fila puede traer "Compra", "Venta" o "Cupón" como dato de la operación.
            numeric_box = code and code[1].isdigit()
            if table and not numeric_box and set(columns) <= {"cost", "proceeds", "gross"}:
                data = _read_row(table, line)
                if needs_isin and not data.get("isin"):
                    raise SchemaError("ISIN ausente o ilegible")
                typed = _records(data, _section(folded, section), source(literal), ownership)
                if code and fiscal_keys:
                    box(code, line, literal, amounts, table)
                records.extend(typed)
                continue

            table = []
            if code:
                flush()
                box(code, line, literal, amounts, columns)
                if code[1].isdigit() or not columns:
                    continue

            if not columns:
                flush()
                continue
            next_section = _section(folded, section)
            balances = {"balance", "average"}
            different_balance = balances.isdisjoint(block) != balances.isdisjoint(columns)
            if block and (different_balance or next_section != section or block.keys() & set(columns)):
                flush()
            section = next_section
            if not block:
                start = pos
            end = pos + len(literal)
            block.update(_read_row(columns, line))
            if code:
                flush()
        except SchemaError as exc:
            block.clear()
            warn(str(exc))
    flush()


def extract_pdf_heuristic(document: NormalizedDocument) -> ExtractedDocument:
    """Extrae localmente PDF con texto, texto plano y páginas con OCR aportado."""
    ownership = _ownership(document)
    records: list[Record] = []
    issues: list[Issue] = []
    for page in document.pages:
        if not page.has_text_layer and not any(c.isalnum() for c in page.text):
            issues.append(Issue("scanned_pdf_needs_ocr_or_vlm", "página sin texto: aporta OCR o un VLM",
                                "error", document.file_name, page.page_num))
        else:
            _read_page(document, page, ownership, records, issues)
    if not records and not issues:
        issues.append(Issue("unrecognized_structure", "sin datos fiscales reconocibles", "warning", document.file_name))
    return ExtractedDocument(document.file_sha256, document.file_name, tuple(records), tuple(issues))
