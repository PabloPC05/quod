"""Adaptador de la ruta vertical al contrato de carga total (`engine/total_burden.py`).

El adaptador **no rebaja la puerta** de ADR 010 §6: `total_burden` solo admite procedencia `catala`
para un impuesto con módulos en `validado_aeat` y, hoy, ninguna pieza de la ruta lo está. Por eso el
adaptador:

- convierte en `fuera_de_alcance` los términos `unavailable` (con su motivo, sin importe), que es
  exactamente lo que el contrato permite;
- **se niega** (`GateNotMet`) a convertir en `catala` un término `determined` cuyo módulo esté en
  `auditado`, en vez de subir su estado o de disfrazarlo de `parametrico`;
- **se niega** también a convertir un término `conditional`: una condición pendiente no es una cifra.

`gate_report()` devuelve esa lista de bloqueos sin lanzar, para que el informe la publique. Un test
con un término `validado_aeat` sintético comprueba que el mapeo funciona cuando la puerta se cumple;
ese caso es no decisional y no toca `src/`.
"""

from __future__ import annotations

import total_burden as tb

import vertical_report as report_module
import vertical_states as states

# Términos de la ruta que no son impuestos del enum de `total_burden`: se quedan fuera del informe
# de carga total y el adaptador los nombra, no los disfraza.
NON_ENUM_TAXES = ("regularizacion", "orden", "carga_total")


class GateNotMet(RuntimeError):
    """El informe no cumple la puerta de procedencia del contrato de carga total."""

    def __init__(self, blockers: list[str]) -> None:
        self.blockers = blockers
        super().__init__(
            "la ruta no puede publicarse con el contrato de carga total: " + "; ".join(blockers)
        )


def _golden_cases(module: str) -> tuple[str, ...]:
    return (f"COVERAGE:{module}",)


def gate_report(report: report_module.Report) -> list[str]:
    """Qué impide hoy publicar la ruta como informe de carga total, término a término."""
    blockers: list[str] = []
    for term in report.terms:
        if term.state is states.State.UNAVAILABLE:
            continue
        if term.tax not in {tax.value for tax in tb.Tax}:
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
    return blockers


def to_total_burden(report: report_module.Report) -> tb.Recommendation:
    """Convierte el informe si la puerta se cumple; si no, lanza `GateNotMet` con los bloqueos."""
    blockers = gate_report(report)
    if blockers:
        raise GateNotMet(blockers)

    def scenario(name: str) -> tb.Scenario:
        terms: list[tb.ObjectiveTerm] = []
        for tax in tb.Tax:
            matches = [t for t in report.terms if t.tax == tax.value]
            if not matches:
                terms.append(
                    tb.ObjectiveTerm(
                        tax=tax,
                        provenance=tb.Provenance.FUERA_DE_ALCANCE,
                        amount_cents=None,
                        out_of_scope_reason="el perímetro de la ruta no incluye este impuesto",
                    )
                )
                continue
            term = matches[0]
            if term.state is states.State.UNAVAILABLE:
                terms.append(
                    tb.ObjectiveTerm(
                        tax=tax,
                        provenance=tb.Provenance.FUERA_DE_ALCANCE,
                        amount_cents=None,
                        out_of_scope_reason=term.reason or "sin cuantificar en la ruta vertical",
                    )
                )
                continue
            catala = next((e for e in term.evidence if e.kind == "catala"), None)
            if catala is None:  # pragma: no cover - la puerta ya lo habría rechazado
                raise GateNotMet([f"{tax.value}: término determinado sin evidencia de *scope*"])
            terms.append(
                tb.ObjectiveTerm(
                    tax=tax,
                    provenance=tb.Provenance.CATALA,
                    amount_cents=term.amount_cents,
                    catala=tb.CatalaSource(
                        module=catala.module,
                        scope=catala.scope,
                        output=catala.output,
                        coverage_state=catala.coverage_state,
                        golden_cases=_golden_cases(catala.module),
                    ),
                )
            )
        return tb.Scenario(name, tuple(terms))

    recommendation = tb.Recommendation(
        baseline=scenario("ruta vertical: hechos del caso"),
        candidate=scenario("ruta vertical: hechos del caso (mismos hechos)"),
        levers=("venta de participaciones no cotizadas",),
        provenance_breakdown_shown=True,
        affected_out_of_scope=tuple(
            tax for tax in tb.Tax if any(t.tax == tax.value and t.state is states.State.UNAVAILABLE for t in report.terms)
        ),
    )
    check = tb.validate_recommendation(recommendation)
    if not check.ok:  # pragma: no cover - la puerta y el validador tienen que coincidir
        raise GateNotMet(check.errors)
    return recommendation
