"""Adaptador de la ruta vertical al contrato de carga total (`engine/total_burden.py`).

El adaptador **no rebaja la puerta** de ADR 010 §6 y, desde la revisión de esta ruta, tampoco
convierte el informe en una `Recommendation`: el contrato de carga total publica **una fila por
impuesto**, y la ruta publica un término por impuesto, actor y ejercicio. Elegir una de las filas
—lo que hacía `matches[0]`— perdía cuotas del mismo impuesto de otro actor o de otro ejercicio, así
que el adaptador:

- agrupa **por impuesto sin perder ningún término**: si un impuesto aparece en más de un par
  (actor, ejercicio), se niega a elegir uno y lo dice con los pares concretos;
- convierte en `fuera_de_alcance` lo que el contrato sí puede nombrar sin cifra (`unavailable` y
  `not_applicable`), con su motivo;
- **se niega** a convertir en `catala` un término `determined` cuyo módulo esté en `auditado`, en
  vez de subir su estado o disfrazarlo de `parametrico`;
- **se niega** también a convertir un término `conditional`: una condición pendiente no es una
  cifra;
- **no fabrica** los casos de contraste: `golden_cases_for` lee identificadores reales de la
  evidencia y devuelve vacío cuando no los hay. Un nombre de módulo no es un caso golden.

`gate_report()` y `recommendation_blockers()` devuelven esas listas sin lanzar, para que el informe
las publique. `recommendation_ready()` es la respuesta corta: hoy siempre `False`, porque no hay dos
escenarios reales completos ni evidencia oficial identificable.
"""

from __future__ import annotations

import total_burden as tb

import vertical_report as report_module
import vertical_states as states

# Términos de la ruta que no son impuestos del enum de `total_burden`: se quedan fuera del informe
# de carga total y el adaptador los nombra, no los disfraza.
NON_ENUM_TAXES = ("regularizacion", "orden", "carga_total")

ENUM_TAXES = frozenset(tax.value for tax in tb.Tax)


class GateNotMet(RuntimeError):
    """El informe no cumple la puerta de procedencia del contrato de carga total."""

    def __init__(self, blockers: list[str]) -> None:
        self.blockers = blockers
        super().__init__(
            "la ruta no puede publicarse con el contrato de carga total: " + "; ".join(blockers)
        )


def golden_cases_for(term: states.Term) -> tuple[str, ...]:
    """Casos de contraste **reales** que la evidencia del término declara.

    No se deduce del nombre del módulo: un módulo auditado no es un caso golden. Si la evidencia no
    trae identificadores, la lista vuelve vacía y la puerta lo nombra.
    """
    out: list[str] = []
    for evidence in term.evidence:
        if evidence.kind == "catala":
            out.extend(evidence.golden_cases)
    return tuple(dict.fromkeys(item for item in out if item.strip()))


def perimeter_terms(report: report_module.Report) -> dict[str, tuple[states.Term, ...]]:
    """Términos del informe agrupados por impuesto del enum, **sin perder** actor ni ejercicio."""
    grouped: dict[str, list[states.Term]] = {}
    for term in report.terms:
        if term.tax not in ENUM_TAXES:
            continue
        grouped.setdefault(term.tax, []).append(term)
    return {tax: tuple(terms) for tax, terms in sorted(grouped.items())}


def gate_report(report: report_module.Report) -> list[str]:
    """Qué impide hoy publicar la ruta como informe de carga total, término a término."""
    blockers: list[str] = []
    grouped = perimeter_terms(report)

    for tax in sorted(ENUM_TAXES - set(grouped)):
        blockers.append(
            f"{tax}: el perímetro de la ruta no publica este impuesto; el contrato exige nombrarlo "
            "como `fuera_de_alcance` y la ruta no inventa su motivo"
        )

    for tax, terms in grouped.items():
        pairs = sorted({(term.actor, term.exercise) for term in terms})
        if len(pairs) > 1:
            detail = ", ".join(f"{actor} en {exercise}" for actor, exercise in pairs)
            blockers.append(
                f"{tax}: el contrato publica una fila por impuesto y la ruta tiene {len(pairs)} "
                f"pares (actor, ejercicio) [{detail}]; sumarlos o elegir uno perdería cuotas"
            )
            continue
        term = terms[0]
        if term.state in (states.State.UNAVAILABLE, states.State.NOT_APPLICABLE):
            continue
        if term.state is states.State.CONDITIONAL:
            blockers.append(
                f"{term.tax} de {term.actor}: `conditional` ({term.condition}); una condición no es cifra"
            )
            continue
        coverage_states = {e.coverage_state for e in term.evidence if e.kind == "catala"}
        if not coverage_states:
            blockers.append(f"{term.tax} de {term.actor}: sin evidencia de un *scope* ejecutado")
            continue
        if coverage_states - {"validado_aeat"}:
            blockers.append(
                f"{term.tax} de {term.actor}: módulo en "
                f"{', '.join(sorted(coverage_states))} y el contrato exige `validado_aeat` (G-06)"
            )
            continue
        if not golden_cases_for(term):
            blockers.append(
                f"{term.tax} de {term.actor}: sin caso de contraste identificable en la evidencia; "
                "el nombre del módulo no es un golden"
            )
    return blockers


def recommendation_blockers(report: report_module.Report) -> list[str]:
    """Qué falta para emitir una `Recommendation` del contrato de carga total.

    Tres condiciones, ninguna negociable con esta ruta: (1) la puerta de procedencia por término,
    (2) **dos escenarios completos y reales** que comparar —no dos copias del mismo informe— y
    (3) evidencia oficial identificable en cada término determinado.
    """
    blockers = list(gate_report(report))

    complete = [
        scenario
        for scenario in report.scenarios
        if scenario.admissible and scenario.case is not None and scenario.rejection == ()
    ]
    if len(complete) < 2:
        blockers.append(
            "faltan dos escenarios completos y reales: la comparación de una propuesta exige dos "
            f"resultados económicos distintos con hechos propios; hay {len(complete)} admisible(s)"
            + (f" ({', '.join(s.id for s in complete)})" if complete else "")
        )

    without_golden = sorted(
        {
            term.tax
            for term in report.terms
            if term.state is states.State.DETERMINED and not golden_cases_for(term)
        }
    )
    if without_golden:
        blockers.append(
            "sin evidencia oficial identificable en "
            + ", ".join(without_golden)
            + ": ningún término cita un caso de contraste oficial"
        )
    return list(dict.fromkeys(blockers))


def recommendation_ready(report: report_module.Report) -> bool:
    """Si la ruta puede emitir una `Recommendation`; hoy, con este perímetro, nunca."""
    return not recommendation_blockers(report)
