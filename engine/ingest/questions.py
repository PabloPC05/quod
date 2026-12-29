"""Preguntas sobre lo que figura en el justificante. Una corrección requiere nueva evidencia."""

from __future__ import annotations

from dataclasses import dataclass, replace
from hashlib import sha256
from typing import Mapping

from .coherence import euros
from .firewall import PendingConfirmation, VerifiedFiscalDossier, _verify
from .schema import Record


@dataclass(frozen=True)
class ClarificationQuestion:
    question_id: str
    code: str
    question: str
    options: tuple[str, ...]
    records: tuple[Record, ...]
    file_name: str

    @property
    def labels(self) -> tuple[str, ...]:
        return tuple(_LABELS[option] for option in self.options)


_LABELS = {
    "si": "Sí", "no": "No", "no_lo_se": "No lo sé",
    "total_contract": "Importe total del contrato", "prorated_per_holder": "Solo mi parte",
    "intereses": "Cobré intereses", "dividendos": "Cobré dividendos",
    "venta": "Vendí o reembolsé títulos",
    "traspaso": "Traspasé la inversión",
}
_PROMPTS = {
    "ownership_basis_unknown": "¿El importe corresponde al contrato entero o solo a tu parte?",
    "missing_acquisition": "¿Tienes el justificante de compra con fecha e importe?",
    "fifo_quantity_missing": "¿Consta en el justificante cuántos títulos vendiste?",
    "acquisition_after_disposal": "¿Coinciden las fechas de compra y venta con las del justificante?",
    "outside_tax_year": "¿Es esa la fecha de la operación en tu extracto?",
    "subtotal_mismatch": "¿Incluye el extracto más movimientos de esa categoría?",
    "missing_payroll_data": "¿Tienes un certificado de trabajo con ambas cifras?",
    "missing_withholding": "¿Tienes un justificante de la retención del banco?",
    "withholding_rate_mismatch": "¿Coincide la retención indicada con la del justificante?",
    "art80_double_taxation": "¿Te retuvieron ese importe en el extranjero?",
    "fx_conversion_required": "¿Figura también el importe en euros en tu extracto?",
    "unverifiable_ocr": "¿Tienes una copia legible de esta página?",
    "ungrounded_value": "¿Aparece ese importe en otra página del documento?",
    "quote_not_found": "¿Aparece ese movimiento en otra página del documento?",
}


def _question(item: PendingConfirmation) -> ClarificationQuestion:
    rows = item.affected or ((item.record,) if item.record else ())
    prefix = item.file_name
    if item.record:
        ref = item.record.provenance
        amount = euros(getattr(item.record, item.record.PRIMARY))
        if item.record.currency != "EUR":
            amount = amount.replace("€", item.record.currency)
        prefix += f", pág. {ref.page}, {amount}"
    options = ("si", "no")
    if item.code in ("classification_mismatch", "unexpected_acquisition"):
        prompt = "¿Qué operación hiciste?"
        options = ("intereses", "dividendos", "venta", "traspaso")
    else:
        prompt = _PROMPTS[item.code]
        if item.code == "ownership_basis_unknown":
            options = ("total_contract", "prorated_per_holder")
    key = sha256(repr(item).encode()).hexdigest()[:20]
    return ClarificationQuestion(key, item.code, f"{prefix}. {item.question} {prompt}",
                                 (*options, "no_lo_se"), rows, item.file_name)


def clarification_questions(dossier: VerifiedFiscalDossier) -> tuple[ClarificationQuestion, ...]:
    """Solo dudas vinculadas a la ingesta. Los avisos técnicos del puente no son preguntas."""
    return tuple(dict.fromkeys(_question(p) for p in dossier.pending_confirmations
                               if p.code in _PROMPTS or p.code in ("classification_mismatch", "unexpected_acquisition")))


def apply_clarifications(
    dossier: VerifiedFiscalDossier, answers: Mapping[str, str],
) -> VerifiedFiscalDossier:
    """Respuestas por question_id. Solo reparto y retención documentada admiten cierre sin otro extracto."""
    if not answers:
        return dossier
    review = dossier._review
    if review is None:
        raise ValueError("Para aclarar datos se requiere el expediente procedente de verify.")
    questions = {q.question_id: q for q in clarification_questions(dossier)}
    decisions = {(code, row): answer for code, row, answer in review.decisions}
    unknown_totals = set(review.unknown_totals)
    for key, answer in answers.items():
        question = questions.get(key)
        if question is None or answer not in question.options:
            raise ValueError("Pregunta o respuesta no válida para este expediente.")
        if not question.records:
            if answer == "no_lo_se":
                unknown_totals.add(question.file_name)
            else:
                unknown_totals.discard(question.file_name)
        for row in question.records:
            decisions[question.code, row] = answer
    updated = replace(review, unknown_totals=frozenset(unknown_totals),
                      decisions=tuple((code, row, answer) for (code, row), answer in decisions.items()))
    return _verify(updated, dossier.tax_year)
