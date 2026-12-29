"""Evaluación por fila etiquetada, sin convertir avisos de otras filas en aciertos."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .firewall import VerifiedFiscalDossier
from .questions import clarification_questions
from .schema import Record


@dataclass(frozen=True)
class MisclassificationCase:
    """La verdad de referencia se etiqueta fuera del extractor, por operación."""

    dossier: VerifiedFiscalDossier
    proposed: Record
    expected_kind: str


def measure_silent_misclassification_leakage(cases: Iterable[MisclassificationCase]) -> int:
    """Cuenta propuestas erróneas que alcanzan la revisión final sin una señal sobre esa fila."""
    leaked = 0
    for case in cases:
        row, dossier = case.proposed, case.dossier
        if row.KIND == case.expected_kind:
            continue
        if not any(r.KIND == row.KIND and r.provenance == row.provenance for r in dossier.verified_records):
            continue
        if any(row in q.records for q in clarification_questions(dossier)):
            continue
        if any(i.severity in ("warning", "error") and i.record == row for i in dossier.issues):
            continue
        leaked += 1
    return leaked
