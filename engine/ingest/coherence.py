"""Contrastes de la clasificación propuesta. Nunca se deducen importes ausentes."""

from __future__ import annotations

import re

from .schema import (
    DividendOrFixedIncomeRecord, EmploymentIncomeRecord, FundReimbursementRecord, InterestIncomeRecord, Issue,
    Record, SecurityDisposalRecord, SecurityTradeRecord,
)

DEFAULT_TAX_YEAR = 2026
SAVINGS_WITHHOLDING_PERCENT = 19

_DISPOSAL = re.compile(
    r"\b(?:reembolsos?|ventas?|traspasos?|transmisi[oó]n(?:es)?|participaciones\s+reembolsadas?|"
    r"(?:fecha|valor|importe)\s+(?:de\s+)?(?:adquisici[oó]n|compra)|redemptions?|sales?|disposals?)\b", re.I)
_INCOME = re.compile(r"\b(?:dividendos?|inter[eé]s(?:es)?|cupones|cup[oó]n|dividends?|interest)\b", re.I)


def euros(cents: int) -> str:
    integer, fraction = divmod(abs(cents), 100)
    return f"{'-' if cents < 0 else ''}{integer},{fraction:02d} €"


def check_coherence(
    record: Record, tax_year: int = DEFAULT_TAX_YEAR, *, source_line: str = "",
) -> tuple[Issue, ...]:
    """Incidencias que impiden verificar la fila. Las compras históricas alimentan el FIFO."""
    ref = record.provenance
    quote = source_line or ref.raw_quote
    issues = []

    def flag(code: str, message: str) -> None:
        issues.append(Issue(code, message, "error", ref.file_name, ref.page, record.KIND, record))

    day = getattr(record, "event_date", None)
    if isinstance(record, SecurityTradeRecord) and record.side == "sell":
        day = record.trade_date
    if isinstance(record, SecurityDisposalRecord):
        day = record.disposal_date
        if record.acquisition_date is None or record.acquisition_value_cents is None:
            flag("missing_acquisition", f"Falta la fecha o el valor de compra de {record.isin}.")
        elif record.acquisition_date > day:
            flag("acquisition_after_disposal", f"La compra de {record.isin} es posterior a la venta.")
    if day and not day.startswith(f"{tax_year}-"):
        flag("outside_tax_year", f"La fecha {day} queda fuera de {tax_year}.")

    if isinstance(record, EmploymentIncomeRecord):
        if not ref.withholding_declared or not ref.social_security_declared:
            flag("missing_payroll_data", "El certificado debe acreditar la retención y las cotizaciones.")

    base = withheld = None
    if isinstance(record, (InterestIncomeRecord, DividendOrFixedIncomeRecord)):
        if record.acquisition_date is not None or record.acquisition_value_cents is not None:
            flag("unexpected_acquisition", "El cobro incluye datos de compra.")
        if _DISPOSAL.search(quote):
            flag("classification_mismatch", "La cita del cobro describe una transmisión.")
        elif (isinstance(record, InterestIncomeRecord) and re.search(r"\bdividendos?\b", quote, re.I)
              and not re.search(r"\binter[eé]s(?:es)?\b", quote, re.I)):
            flag("classification_mismatch", "La cita de los intereses describe un dividendo.")
        elif (isinstance(record, DividendOrFixedIncomeRecord) and record.income_kind == "dividend"
              and re.search(r"\binter[eé]s(?:es)?\b", quote, re.I) and not re.search(r"\bdividendos?\b", quote, re.I)):
            flag("classification_mismatch", "La cita del dividendo describe intereses.")
        if isinstance(record, InterestIncomeRecord) and record.source_country == "ES":
            base, withheld = record.gross_cents, record.withholding_cents
        if (isinstance(record, DividendOrFixedIncomeRecord) and not record.foreign_withholding_cents
                and (not record.isin or record.isin.startswith("ES"))):
            base, withheld = record.gross_cents, record.spanish_withholding_cents
    elif isinstance(record, SecurityDisposalRecord) or (
            isinstance(record, SecurityTradeRecord) and record.side == "sell"):
        if _INCOME.search(quote):
            flag("classification_mismatch", "La cita de la venta describe un cobro de rendimientos.")
        if (isinstance(record, SecurityDisposalRecord) and record.acquisition_value_cents is not None
                and not record.is_exempt_transfer and (isinstance(record, FundReimbursementRecord)
                or re.search(r"\breembolso", quote, re.I) or record.withholding_cents)):
            base = max(0, record.disposal_value_cents - record.expenses_cents - record.acquisition_value_cents)
            withheld = record.withholding_cents

    # El esquema histórico usa cero también cuando el certificado no menciona retención.
    # No se inventa una retención para un cobro que solo declara el bruto.
    if base is not None and record.currency == "EUR":
        expected = (base * SAVINGS_WITHHOLDING_PERCENT + 50) // 100
        if expected and not withheld and not ref.withholding_declared:
            issues.append(Issue("missing_withholding", "El certificado no indica cuánto se retuvo.",
                                "warning", ref.file_name, ref.page, record.KIND, record))
        elif withheld != expected:
            flag("withholding_rate_mismatch",
                 f"Retención de {euros(withheld)} frente a {euros(expected)} al 19 %.")
    return tuple(issues)
