"""Ingesta universal de documentos fiscales, sin parsers por entidad.

normalizar (local) → anonimizar → extraer (backend enchufable o tablas) → cortafuegos → motor.

    from ingest import ingest_documents, to_irpf_inputs, to_wealth_case
    dossier = ingest_documents(["extracto.pdf", "operaciones.csv"], backend=mi_backend)
"""

from __future__ import annotations

from typing import Any, Callable, Iterable

from .bridge import IrpfInputs, SavingsAssessment, WealthInputs, to_irpf_inputs, to_wealth_case
from .extractor import (
    Attachment, SemanticBackend, build_extraction_prompt, extract_semantic, extract_structured,
)
from .firewall import MatchedLot, PendingConfirmation, VerifiedFiscalDossier, quote_in_source, verify
from .normalizer import NormalizedDocument, Page, apply_ocr, normalize
from .pii import Redactor, redact, restore
from .schema import (
    EXTRACTION_JSON_SCHEMA, AccountBalanceRecord, AeatBoxSummaryRecord, DeductibleCustodyExpenseRecord,
    DividendOrFixedIncomeRecord, EmploymentIncomeRecord, ExtractedDocument, FiscalDossier, InterestIncomeRecord,
    Issue, MortgagePaymentRecord, PensionPlanEventRecord, RealEstateRecord, Record, SchemaError,
    SecurityDisposalRecord, SecurityTradeRecord, SourceProvenance, record_from_dict,
)

_TABULAR = ("csv", "xlsx", "xml", "json")


def extract_document(
    document: NormalizedDocument, backend: SemanticBackend | None = None, *, allow_unredacted_images: bool = False
) -> ExtractedDocument:
    """Tablas reconocibles sin modelo; el resto, con el backend semántico."""
    if document.media_type in _TABULAR:
        result = extract_structured(document)
        if backend is None or not any(i.code == "unrecognized_structure" for i in result.issues):
            return result
    if backend is None:
        issue = Issue("no_semantic_backend", "documento no tabular y sin backend: no se ha extraído nada",
                      "error", document.file_name)
        return ExtractedDocument(document.file_sha256, document.file_name, (), (issue,))
    return extract_semantic(document, backend, allow_unredacted_images=allow_unredacted_images)


def ingest_documents(
    sources: Iterable[Any],
    backend: SemanticBackend | None = None,
    *,
    ocr: Callable[[bytes, int], str] | None = None,
    allow_unredacted_images: bool = False,
) -> VerifiedFiscalDossier:
    """`sources`: rutas, pares `(nombre, bytes)` o `NormalizedDocument`."""
    documents = [normalize(source) for source in sources]
    if ocr is not None:
        documents = [apply_ocr(document, ocr) for document in documents]
    dossier = FiscalDossier(tuple(
        extract_document(d, backend, allow_unredacted_images=allow_unredacted_images) for d in documents
    ))
    return verify(documents, dossier.documents)


__all__ = [name for name in dir() if not name.startswith("_")]
