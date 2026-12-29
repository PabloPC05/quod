"""Vista previa reproducible y entrega expresa de la liquidación de ingesta."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import date
from typing import Any

from .amounts import amounts_in_text, parse_date
from .bridge import IrpfInputs, _assess, _inputs
from .coherence import DEFAULT_TAX_YEAR, euros
from .firewall import VerifiedFiscalDossier, _prorate, _verify
from .profiles_2025 import (
    CommercialRentRecord, DonationRecord, ListedShareRecord, SoleMinorRecord, check_profiles, profile_facts,
)
from .schema import (
    AccountBalanceRecord, DividendOrFixedIncomeRecord, EmploymentIncomeRecord, FundReimbursementRecord,
    InterestIncomeRecord, PensionPlanEventRecord, Record, SourceProvenance,
)


class ConfirmationRequired(ValueError):
    """Faltan datos verificables, un caso personal o la aceptación expresa."""


def reported_amounts(row: Record) -> dict[str, int]:
    """Los ceros por defecto no se presentan al titular como cifras impresas."""
    required = {row.PRIMARY, "acquisition_value_cents", "q4_average_balance_cents", "listed_share_cost_cents"}
    if row.provenance.social_security_declared:
        required.add("social_security_cents")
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
        return reported_amounts(self.record)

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
    if isinstance(row, SoleMinorRecord) and not any(
        parse_date(cell) == row.sole_minor_birth_date for cell in quote.split(" ; ")
    ):
        raise ConfirmationRequired("Falta la fecha de nacimiento en el justificante.")
    amounts = set() if ref.amounts_in_cents else amounts_in_text(quote)
    if ref.extractor_layer == "structured_file":
        amounts.update(abs(n) for cell in quote.split(" ; ") if (n := ref.cell_cents(cell)) is not None)
    if any(abs(value) not in amounts for value in reported_amounts(original).values()):
        raise ConfirmationRequired(f"La cita de {ref.file_name}, pág. {ref.page}, no acredita cada cifra.")


@dataclass(frozen=True)
class Individual2025:
    region: str
    birth_date: date

    def facts(self, inputs: IrpfInputs) -> dict[str, Any]:
        return {
            "region": self.region, "birth_date": self.birth_date,
            "gross_employment_cents": inputs.employment_gross_cents,
            "social_security_cents": inputs.employment_social_security_cents,
            "pension_contribution_cents": inputs.pension_contributions_cents,
            "savings_income_cents": inputs.interest_cents, "dividend_cents": inputs.dividend_cents,
            "custody_expenses_cents": inputs.custody_expenses_cents,
            "employment_withholding_cents": inputs.employment_withholding_cents,
            "fund_withholdings": tuple(lot.withholding_cents for lot in inputs.lots),
            "fund_values": tuple((lot.acquisition_cents, lot.disposal_cents) for lot in inputs.lots),
            "withholdings_cents": inputs.employment_withholding_cents + inputs.savings_withholding_cents,
        }

    def check(self, dossier: VerifiedFiscalDossier) -> None:
        if self.region not in ("MD", "GA") or not dossier.of_type(EmploymentIncomeRecord):
            raise ConfirmationRequired("Se requiere trabajo por cuenta ajena en Madrid o Galicia.")
        try:
            check_profiles(dossier.verified_records, self.region)
        except ValueError as exc:
            raise ConfirmationRequired(str(exc)) from exc
        for row in dossier.verified_records:
            if not supported_2025(row):
                raise ConfirmationRequired("Partida fuera del alcance de IRPF 2025.")
        if any(lot.repurchase_date or lot.released_loss_cents for lot in dossier.lots):
            raise ConfirmationRequired("Recompras fuera del alcance de IRPF 2025.")


def supported_2025(row: Record) -> bool:
    if row.currency != "EUR":
        return False
    if isinstance(row, DividendOrFixedIncomeRecord):
        return row.income_kind == "dividend" and not row.foreign_withholding_cents
    if isinstance(row, InterestIncomeRecord):
        return row.source_country == "ES" and not row.expenses_cents
    if isinstance(row, FundReimbursementRecord):
        return not row.is_exempt_transfer
    if isinstance(row, PensionPlanEventRecord):
        return row.event_kind == "individual_contribution" and not row.withholding_cents
    return isinstance(row, (EmploymentIncomeRecord, AccountBalanceRecord, ListedShareRecord,
                            SoleMinorRecord, CommercialRentRecord, DonationRecord))


def _calculate(dossier: VerifiedFiscalDossier, case: Any) -> tuple[ConfirmationPackage, Any]:
    if isinstance(case, Individual2025):
        if dossier.tax_year != 2025:
            raise ConfirmationRequired("El ejercicio no coincide con el caso individual de 2025.")
        case.check(dossier)
    elif dossier.tax_year != DEFAULT_TAX_YEAR:
        raise ConfirmationRequired("Se requiere un caso compatible con el ejercicio del expediente.")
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
        inputs = _inputs(subset, dossier.tax_year, full_assessment=True,
                         individual_2025=isinstance(case, Individual2025))
        if inputs.pending_confirmations:
            raise ConfirmationRequired(inputs.pending_confirmations[0].question)
        if isinstance(case, Individual2025):
            from vertical_irpf_2025 import evaluate_irpf_2025

            facts = case.facts(inputs) | profile_facts(subset)
            facts["interest_withholding_cents"] = sum(
                row.withholding_cents for row in subset.of_type(InterestIncomeRecord)
            )
            boxes = evaluate_irpf_2025(facts, backend="python")
            return boxes["resultado"], (facts, boxes)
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
