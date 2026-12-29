"""Vista previa reproducible y entrega expresa de la liquidación de ingesta."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Any

from .amounts import amounts_in_text, parse_cents
from .bridge import _assess, _inputs
from .coherence import DEFAULT_TAX_YEAR, euros
from .firewall import VerifiedFiscalDossier, _prorate, _verify
from .schema import Record, SourceProvenance


class ConfirmationRequired(ValueError):
    """Faltan datos verificables, un caso personal o la aceptación expresa."""


def _reported_amounts(row: Record) -> dict[str, int]:
    """Los ceros por defecto no se presentan al titular como cifras impresas."""
    required = {row.PRIMARY, "acquisition_value_cents", "q4_average_balance_cents"}
    if row.provenance.withholding_declared:
        required.update(("withholding_cents", "spanish_withholding_cents"))
    return {key: value for key in row.money_fields()
            if (value := getattr(row, key)) is not None and (value or key in required)}


@dataclass(frozen=True)
class ConfirmationItem:
    record: Record
    effect_cents: int

    @property
    def source(self) -> SourceProvenance:
        return self.record.provenance

    @property
    def amounts(self) -> dict[str, int]:
        return _reported_amounts(self.record)

    @property
    def effect_euros(self) -> str:
        return euros(self.effect_cents)


@dataclass(frozen=True)
class ConfirmationPackage:
    items: tuple[ConfirmationItem, ...]
    effect_on: str
    initial_cents: int
    preview_cents: int
    _dossier: VerifiedFiscalDossier = field(repr=False)
    _case: Any = field(repr=False)


def _require_evidence(dossier: VerifiedFiscalDossier, row: Record) -> None:
    ref = row.provenance
    quote = ref.raw_quote
    if not quote.strip() or ref.page < 1:
        raise ConfirmationRequired("Falta página o cita literal de la partida.")
    review = dossier._review
    if review is None or not any(
        doc.file_sha256 == ref.file_sha256 and page.page_num == ref.page and quote in page.text
        for doc in review.documents for page in doc.pages
    ):
        raise ConfirmationRequired("No se puede acreditar la cita en la página original.")
    # El contrato puede mostrar el total antes de repartirlo entre titulares.
    original = next((r for doc in review.extracted for r in doc.records
                     if r.provenance == ref and type(r) is type(row) and r.holders_count > 1
                     and _prorate(r) == row), row)
    amounts = amounts_in_text(quote)
    if ref.extractor_layer == "structured_file":
        amounts.update(abs(n) for cell in quote.split(" ; ") if (n := parse_cents(cell)) is not None)
    if any(abs(value) not in amounts for value in _reported_amounts(original).values()):
        raise ConfirmationRequired(f"La cita de {ref.file_name}, pág. {ref.page}, no acredita cada cifra.")


def _calculate(dossier: VerifiedFiscalDossier, case: Any) -> tuple[ConfirmationPackage, Any]:
    if dossier.tax_year != DEFAULT_TAX_YEAR:
        raise ConfirmationRequired("La ruta de liquidación de ingesta solo está disponible para 2026.")
    if (not dossier.verified_records or dossier.pending_confirmations or dossier.blocked_by_unknown
            or dossier.held_records or dossier.rejected_records or any(
                i.severity == "error" or i.code in ("skipped_row", "unreadable_document", "unrecognized_structure",
                                                   "scanned_pdf_needs_ocr_or_vlm") for i in dossier.issues)):
        raise ConfirmationRequired("Hay datos pendientes, bloqueados o sin verificar.")
    if dossier._review is None:
        raise ConfirmationRequired("Falta la evidencia original del expediente.")
    verified = _verify(dossier._review, dossier.tax_year)
    if verified != dossier:
        raise ConfirmationRequired("El expediente ha cambiado desde la verificación.")
    rows = verified.verified_records
    for row in rows:
        _require_evidence(dossier, row)

    def evaluate(count: int) -> tuple[int, Any]:
        # FIFO ya se resolvió globalmente. Se atribuye cada lote a su venta, sin recalcular
        # adquisiciones o recompras al añadir filas al resumen.
        prefix = rows[:count]
        sales = {id(r) for r in prefix}
        lots = tuple(lot for lot in verified.lots if id(lot.sale) in sales)
        subset = replace(dossier, records=prefix, lots=lots)
        inputs = _inputs(subset, dossier.tax_year, full_assessment=True)
        if inputs.pending_confirmations:
            raise ConfirmationRequired(inputs.pending_confirmations[0].question)
        if case is None:
            savings = inputs.evaluate_savings()
            return savings.savings_tax_base_cents, savings
        result = _assess(inputs, case)
        value = result.value("modelo100_self_assessment_result")
        if value is None:
            raise ConfirmationRequired("Catala no ha determinado la autoliquidación.")
        return value, result

    initial, result = evaluate(0)
    previous = initial
    items = []
    for count, row in enumerate(rows, 1):
        value, result = evaluate(count)
        items.append(ConfirmationItem(row, value - previous))
        previous = value
    target = "savings_tax_base" if case is None else "modelo100_self_assessment_result"
    return ConfirmationPackage(tuple(items), target, initial, previous, dossier, case), result


def build_confirmation_package(dossier: VerifiedFiscalDossier, case: Any = None) -> ConfirmationPackage:
    """Efectos incrementales en orden de expediente. Sin Case solo se simula la base del ahorro."""
    return _calculate(dossier, case)[0]


def finalize_irpf(package: ConfirmationPackage, *, confirmed: bool = False) -> Any:
    """Entrega el Assessment solo si coincide con la vista previa que aceptó el titular."""
    if confirmed is not True:
        raise ConfirmationRequired("Se requiere confirmación expresa (confirmed=True).")
    if package._case is None:
        raise ConfirmationRequired("La base del ahorro no es una liquidación. Falta el caso personal.")
    current, result = _calculate(package._dossier, package._case)
    if current != package:
        raise ConfirmationRequired("La vista previa ha cambiado. Revisa y confirma el nuevo resumen.")
    return result
