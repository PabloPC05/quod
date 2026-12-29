"""Modelo de datos canónico de la ingesta (`FiscalDossier`) y JSON Schema cerrado.

Convenciones: importes en céntimos enteros (`int`, nunca `float`), fechas ISO `YYYY-MM-DD`,
divisas ISO-4217. Cada registro lleva su procedencia (`SourceProvenance`). El esquema JSON se
deriva de las propias clases, así que no puede desalinearse de ellas.
"""

from __future__ import annotations

import re
from dataclasses import MISSING, dataclass, field, fields
from datetime import date
from typing import Any, ClassVar, Mapping

from .amounts import parse_cents

OWNERSHIP_BASES = ("total_contract", "prorated_per_holder", "unknown")
EXTRACTOR_LAYERS = ("geometric", "ocr_vlm", "structured_file")
ISIN_RE = re.compile(r"^[A-Z]{2}[A-Z0-9]{9}[0-9]$")


class SchemaError(ValueError):
    """Un registro no cumple el contrato canónico."""


@dataclass(frozen=True)
class SourceProvenance:
    file_sha256: str
    file_name: str
    page: int
    raw_quote: str
    section_subtotal_cents: int | None = None
    section_id: str | None = None
    extractor_layer: str = "geometric"
    section_withholding_cents: int | None = None
    withholding_declared: bool = False
    social_security_declared: bool = False
    amounts_in_cents: bool = False

    def cell_cents(self, cell: str) -> int | None:
        if self.amounts_in_cents:
            return int(cell) if re.fullmatch(r"[0-9]{1,15}", cell) else None
        return parse_cents(cell)


def _f(kind: str, *, default: Any = MISSING, **extra: Any) -> Any:
    """Campo con su tipo de esquema (`money`, `date`, `str`, `int`, `bool`, `quantity`, `enum`)."""
    meta = {"t": kind, **extra}
    if default is MISSING:
        return field(metadata=meta)
    return field(default=default, metadata=meta)


@dataclass(frozen=True, kw_only=True)
class Record:
    """Base común. `MONEY` son los importes (y los que se prorratean entre cotitulares)."""

    KIND: ClassVar[str] = ""
    PRIMARY: ClassVar[str] = ""

    provenance: SourceProvenance
    currency: str = _f("str", default="EUR")
    holders_count: int = _f("int", default=1)
    ownership_basis: str = _f("enum", default="unknown", values=OWNERSHIP_BASES)
    account_ref: str = _f("str", default="")

    @classmethod
    def money_fields(cls) -> tuple[str, ...]:
        return tuple(f.name for f in fields(cls) if f.metadata.get("t") == "money")

    def __post_init__(self) -> None:
        for f in fields(self):
            kind = f.metadata.get("t")
            if kind is None:
                continue
            value = getattr(self, f.name)
            if value is None:
                if f.default is not None:
                    raise SchemaError(f"{self.KIND}.{f.name} es obligatorio")
                continue
            ok = True
            if kind in ("money", "int"):
                ok = type(value) is int
                if ok and kind == "money" and not f.metadata.get("signed"):
                    ok = value >= 0
            elif kind == "bool":
                ok = type(value) is bool
            elif kind == "date":
                try:
                    ok = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value)) and bool(date.fromisoformat(value))
                except (TypeError, ValueError):
                    ok = False
            elif kind == "enum":
                ok = value in f.metadata["values"]
            elif kind == "quantity":
                ok = isinstance(value, str) and bool(re.fullmatch(r"\d+(\.\d+)?", value)) and float(value) > 0
            else:
                ok = isinstance(value, str)
            if not ok:
                raise SchemaError(f"{self.KIND}.{f.name}: valor no válido {value!r}")
        if self.holders_count < 1:
            raise SchemaError("holders_count debe ser >= 1")
        if not re.fullmatch(r"[A-Z]{3}", self.currency):
            raise SchemaError(f"divisa no ISO-4217: {self.currency!r}")
        isin = getattr(self, "isin", "")
        if isin and not ISIN_RE.match(isin):
            raise SchemaError(f"ISIN no válido: {isin!r}")


@dataclass(frozen=True, kw_only=True)
class AccountBalanceRecord(Record):
    KIND: ClassVar[str] = "account_balance"
    PRIMARY: ClassVar[str] = "balance_dec31_cents"

    balance_dec31_cents: int = _f("money", signed=True)
    q4_average_balance_cents: int | None = _f("money", default=None, signed=True)


@dataclass(frozen=True, kw_only=True)
class InterestIncomeRecord(Record):
    KIND: ClassVar[str] = "interest_income"
    PRIMARY: ClassVar[str] = "gross_cents"

    gross_cents: int = _f("money")
    withholding_cents: int = _f("money", default=0)
    expenses_cents: int = _f("money", default=0)
    source_country: str = _f("str", default="ES")
    event_date: str | None = _f("date", default=None)
    # Conservar una propuesta contradictoria permite apartarla y preguntar por ella.
    acquisition_date: str | None = _f("date", default=None)
    acquisition_value_cents: int | None = _f("money", default=None)


@dataclass(frozen=True, kw_only=True)
class DividendOrFixedIncomeRecord(Record):
    KIND: ClassVar[str] = "dividend_or_fixed_income"
    PRIMARY: ClassVar[str] = "gross_cents"

    isin: str = _f("str", default="")
    income_kind: str = _f("enum", default="dividend", values=("dividend", "fixed_income"))
    gross_cents: int = _f("money")
    spanish_withholding_cents: int = _f("money", default=0)
    foreign_withholding_cents: int = _f("money", default=0)
    custody_expenses_cents: int = _f("money", default=0)
    event_date: str | None = _f("date", default=None)
    # Conservar una propuesta contradictoria permite apartarla y preguntar por ella.
    acquisition_date: str | None = _f("date", default=None)
    acquisition_value_cents: int | None = _f("money", default=None)


@dataclass(frozen=True, kw_only=True)
class SecurityDisposalRecord(Record):
    """Venta ya casada por la entidad con su adquisición."""

    KIND: ClassVar[str] = "security_disposal"
    PRIMARY: ClassVar[str] = "disposal_value_cents"

    isin: str = _f("str")
    disposal_date: str = _f("date")
    disposal_value_cents: int = _f("money")
    acquisition_date: str | None = _f("date", default=None)
    acquisition_value_cents: int | None = _f("money", default=None)
    quantity: str | None = _f("quantity", default=None)
    expenses_cents: int = _f("money", default=0)
    withholding_cents: int = _f("money", default=0)
    is_exempt_transfer: bool = _f("bool", default=False)


@dataclass(frozen=True, kw_only=True)
class FundReimbursementRecord(SecurityDisposalRecord):
    """Reembolso identificado por el texto, con el mismo contrato y FIFO que una transmisión."""


@dataclass(frozen=True, kw_only=True)
class SecurityTradeRecord(Record):
    """Operación suelta (compra o venta) para el FIFO global del art. 37.2 LIRPF."""

    KIND: ClassVar[str] = "security_trade"
    PRIMARY: ClassVar[str] = "amount_cents"

    isin: str = _f("str")
    side: str = _f("enum", values=("buy", "sell"))
    trade_date: str = _f("date")
    quantity: str = _f("quantity")
    amount_cents: int = _f("money")
    expenses_cents: int = _f("money", default=0)
    withholding_cents: int = _f("money", default=0)


@dataclass(frozen=True, kw_only=True)
class DeductibleCustodyExpenseRecord(Record):
    KIND: ClassVar[str] = "custody_expense"
    PRIMARY: ClassVar[str] = "total_deductible_cents"

    gross_cents: int = _f("money")
    vat_cents: int = _f("money", default=0)
    total_deductible_cents: int = _f("money")
    event_date: str | None = _f("date", default=None)


@dataclass(frozen=True, kw_only=True)
class PensionPlanEventRecord(Record):
    KIND: ClassVar[str] = "pension_plan_event"
    PRIMARY: ClassVar[str] = "amount_cents"

    event_kind: str = _f("enum", values=("individual_contribution", "employer_contribution", "redemption"))
    amount_cents: int = _f("money")
    withholding_cents: int = _f("money", default=0)
    event_date: str | None = _f("date", default=None)


@dataclass(frozen=True, kw_only=True)
class MortgagePaymentRecord(Record):
    KIND: ClassVar[str] = "mortgage_payment"
    PRIMARY: ClassVar[str] = "principal_cents"

    deed_date: str | None = _f("date", default=None)
    principal_cents: int = _f("money")
    interest_cents: int = _f("money", default=0)
    commission_cents: int = _f("money", default=0)


@dataclass(frozen=True, kw_only=True)
class EmploymentIncomeRecord(Record):
    KIND: ClassVar[str] = "employment_income"
    PRIMARY: ClassVar[str] = "gross_cents"

    gross_cents: int = _f("money")
    withholding_cents: int = _f("money", default=0)
    social_security_cents: int = _f("money", default=0)


@dataclass(frozen=True, kw_only=True)
class RealEstateRecord(Record):
    KIND: ClassVar[str] = "real_estate"
    PRIMARY: ClassVar[str] = "cadastral_value_cents"

    cadastral_ref: str = _f("str", default="")
    use: str = _f("enum", default="unknown", values=("habitual", "rented", "available", "unknown"))
    cadastral_value_cents: int = _f("money", default=0)
    rental_gross_cents: int = _f("money", default=0)
    rental_expenses_cents: int = _f("money", default=0)


@dataclass(frozen=True, kw_only=True)
class AeatBoxSummaryRecord(Record):
    KIND: ClassVar[str] = "aeat_box_summary"
    PRIMARY: ClassVar[str] = "amount_cents"

    model: str = _f("enum", values=("100", "303", "130", "datos_fiscales", "importass"))
    box: str = _f("str")
    amount_cents: int = _f("money", signed=True)
    description: str = _f("str", default="")


RECORD_TYPES: dict[str, type[Record]] = {
    cls.KIND: cls
    for cls in (
        AccountBalanceRecord, InterestIncomeRecord, DividendOrFixedIncomeRecord, SecurityDisposalRecord,
        SecurityTradeRecord, DeductibleCustodyExpenseRecord, PensionPlanEventRecord, MortgagePaymentRecord,
        EmploymentIncomeRecord, RealEstateRecord, AeatBoxSummaryRecord,
    )
}

# Campos de procedencia que rellena el extractor semántico; el resto los pone el código.
_MODEL_PROVENANCE = ("page", "raw_quote", "section_subtotal_cents", "section_id", "section_withholding_cents")


def record_from_dict(
    data: Mapping[str, Any], *, file_sha256: str, file_name: str, extractor_layer: str
) -> Record:
    """Construye un registro validado; cualquier clave desconocida o tipo erróneo lo rechaza."""
    if not isinstance(data, Mapping):
        raise SchemaError("el registro no es un objeto")
    cls = RECORD_TYPES.get(data.get("kind"))
    if cls is None:
        raise SchemaError(f"kind desconocido: {data.get('kind')!r}")
    names = {f.name for f in fields(cls) if "t" in f.metadata}
    unknown = set(data) - names - set(_MODEL_PROVENANCE) - {"kind"}
    if unknown:
        raise SchemaError(f"{cls.KIND}: claves no admitidas {sorted(unknown)}")
    page = data.get("page")
    subtotal = data.get("section_subtotal_cents")
    if type(page) is not int or page < 1:
        raise SchemaError(f"{cls.KIND}: page debe ser un entero >= 1")
    if subtotal is not None and type(subtotal) is not int:
        raise SchemaError(f"{cls.KIND}: section_subtotal_cents debe ser entero en céntimos")
    withholding = data.get("section_withholding_cents")
    if withholding is not None and type(withholding) is not int:
        raise SchemaError("section_withholding_cents debe ser entero en céntimos")
    if data.get("section_id") is not None and not isinstance(data["section_id"], str):
        raise SchemaError("section_id debe ser texto")
    provenance = SourceProvenance(
        file_sha256, file_name, page, str(data.get("raw_quote") or ""), subtotal,
        data.get("section_id"), extractor_layer, withholding,
        any(data.get(k) is not None for k in ("withholding_cents", "spanish_withholding_cents")),
        data.get("social_security_cents") is not None,
    )
    values = {name: data[name] for name in names if data.get(name) is not None}
    try:
        return cls(provenance=provenance, **values)
    except TypeError as exc:
        raise SchemaError(f"{cls.KIND}: faltan campos obligatorios ({exc})") from exc


def _json_type(meta: Mapping[str, Any], nullable: bool) -> dict[str, Any]:
    kind = meta["t"]
    spec: dict[str, Any] = {
        "money": {"type": "integer", "description": "céntimos enteros"},
        "int": {"type": "integer"},
        "bool": {"type": "boolean"},
        "date": {"type": "string", "description": "fecha ISO YYYY-MM-DD"},
        "quantity": {"type": "string", "description": "decimal con punto, sin miles"},
        "str": {"type": "string"},
        "enum": {"type": "string", "enum": list(meta.get("values", ()))},
    }[kind]
    return {"anyOf": [spec, {"type": "null"}]} if nullable else spec


def _record_schema(cls: type[Record]) -> dict[str, Any]:
    properties: dict[str, Any] = {
        "kind": {"type": "string", "enum": [cls.KIND]},
        "page": {"type": "integer"},
        "raw_quote": {"type": "string"},
        "section_subtotal_cents": {"anyOf": [{"type": "integer"}, {"type": "null"}]},
        "section_withholding_cents": {"anyOf": [{"type": "integer"}, {"type": "null"}]},
        "section_id": {"anyOf": [{"type": "string"}, {"type": "null"}]},
    }
    for f in fields(cls):
        if "t" in f.metadata:
            nullable = f.default is None or f.name in ("withholding_cents", "spanish_withholding_cents")
            properties[f.name] = _json_type(f.metadata, nullable)
    return {
        "type": "object", "properties": properties,
        "required": list(properties), "additionalProperties": False,
    }


EXTRACTION_JSON_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "records": {"type": "array", "items": {"anyOf": [_record_schema(c) for c in RECORD_TYPES.values()]}}
    },
    "required": ["records"],
    "additionalProperties": False,
}


@dataclass(frozen=True)
class Issue:
    code: str
    message: str
    severity: str = "warning"  # "info" | "warning" | "error"
    file_name: str = ""
    page: int = 0
    record_kind: str = ""
    record: Record | None = field(default=None, repr=False, compare=False)


@dataclass(frozen=True)
class ExtractedDocument:
    file_sha256: str
    file_name: str
    records: tuple[Record, ...] = ()
    issues: tuple[Issue, ...] = ()


@dataclass(frozen=True)
class FiscalDossier:
    documents: tuple[ExtractedDocument, ...] = ()

    @property
    def records(self) -> tuple[Record, ...]:
        return tuple(r for d in self.documents for r in d.records)

    @property
    def issues(self) -> tuple[Issue, ...]:
        return tuple(i for d in self.documents for i in d.issues)
