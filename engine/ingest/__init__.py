"""Ingesta universal de documentos fiscales, sin parsers por entidad.

normalizar → extraer localmente o anonimizar y usar un backend → cortafuegos → motor.

    from ingest import ingest_documents, clarification_questions, apply_clarifications
    from ingest import build_confirmation_package, finalize_irpf

    dossier = ingest_documents(["extracto.pdf", "operaciones.csv"], backend=mi_backend)
    preguntas = clarification_questions(dossier)
    dossier = apply_clarifications(dossier, respuestas_por_question_id)
    resumen = build_confirmation_package(dossier, caso)
    liquidacion = finalize_irpf(resumen, confirmed=aceptacion_explicita)

Los datos dudosos se revisan en held_records. Para simulaciones, to_irpf_inputs y
to_wealth_case consumen exclusivamente las filas verificadas. Sin caso personal el
resumen solo mide el efecto sobre la base del ahorro.
"""

from __future__ import annotations

from typing import Any, Callable, Iterable

from .backends import OpenAICompatibleBackend, make_tesseract_ocr, ollama_backend
from .bridge import IrpfInputs, SavingsAssessment, WealthInputs, to_irpf_inputs, to_wealth_case
from .coherence import DEFAULT_TAX_YEAR, check_coherence
from .confirmation import (
    ConfirmationItem, ConfirmationPackage, ConfirmationRequired, build_confirmation_package, finalize_irpf,
)
from .evaluation import MisclassificationCase, measure_silent_misclassification_leakage
from .extractor import (
    Attachment, SemanticBackend, build_extraction_prompt, extract_document, extract_pdf_heuristic,
    extract_semantic, extract_structured,
)
from .firewall import MatchedLot, PendingConfirmation, Reconciliation, VerifiedFiscalDossier, quote_in_source, verify
from .normalizer import NormalizedDocument, Page, apply_ocr, normalize
from .pii import Redactor, redact, restore
from .questions import ClarificationQuestion, apply_clarifications, clarification_questions
from .schema import (
    EXTRACTION_JSON_SCHEMA, AccountBalanceRecord, AeatBoxSummaryRecord, DeductibleCustodyExpenseRecord,
    DividendOrFixedIncomeRecord, EmploymentIncomeRecord, ExtractedDocument, FiscalDossier, FundReimbursementRecord,
    InterestIncomeRecord, Issue, MortgagePaymentRecord, PensionPlanEventRecord, RealEstateRecord, Record,
    SchemaError, SecurityDisposalRecord, SecurityTradeRecord, SourceProvenance, record_from_dict,
)


def ingest_documents(
    sources: Iterable[Any],
    backend: SemanticBackend | None = None,
    *,
    ocr: Callable[[bytes, int], str] | None = None,
    allow_unredacted_images: bool = False,
    tax_year: int = DEFAULT_TAX_YEAR,
) -> VerifiedFiscalDossier:
    """`sources`: rutas, pares `(nombre, bytes)` o `NormalizedDocument`."""
    documents = [normalize(source) for source in sources]
    if ocr is not None:
        documents = [apply_ocr(document, ocr) for document in documents]
    dossier = FiscalDossier(tuple(
        extract_document(d, backend, allow_unredacted_images=allow_unredacted_images) for d in documents
    ))
    return verify(documents, dossier.documents, tax_year=tax_year)


__all__ = [name for name in dir() if not name.startswith("_")]
