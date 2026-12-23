"""Optimización experimental de palancas de IRPF sobre la cadena Catala vertical.

Este adaptador solo transforma hechos declarados del ``Case``. La liquidación estatal y
autonómica la calculan ``vertical_irpf`` y ``bridge``; aquí no se replica ninguna fórmula fiscal.
Las palancas cuyo hecho constitutivo no forma parte de ``Case`` se cierran con
``MissingLeverFacts`` hasta que el llamador pueda aportar ese hecho por una interfaz tipada.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from typing import Iterable, Mapping

import bridge
import cert_verifier as cv
import irpf_ccaa
import levers as lv
import solver
import total_burden as tb
import vertical_irpf
from vertical_facts import Case

SUPPORTED_LEVERS = ("pension_plan_contribution", "pre2013_mortgage_amortization")
UNSUPPORTED_LEVER_FACTS = {
    "flexible_compensation": "Case no contiene el pacto de retribución flexible ni el desglose de seguro/transporte exento.",
    "reinvestment_exemption": "Case no contiene la transmisión de vivienda habitual ni el importe efectivamente reinvertido.",
    "loss_compensation_choice": "Case no contiene pérdidas por realizar ni la opción temporal del art. 49.",
    "tax_loss_harvesting": "Case no contiene pérdidas latentes, ganancias compensables ni hechos sobre recompra de valores homogéneos.",
    "joint_filing": "Case no contiene la identidad, rentas y hechos fiscales de los demás miembros de la unidad familiar.",
    "minimum_allocation": "Case no contiene los familiares con derecho al mínimo ni los hechos que determinan su atribución.",
}


class MissingLeverFacts(ValueError):
    """Una palanca activa exige hechos que ``Case`` todavía no puede expresar."""

    def __init__(self, missing: Mapping[str, str]):
        self.missing = dict(missing)
        super().__init__("; ".join(f"{name}: {reason}" for name, reason in self.missing.items()))


def _backend_evaluate(case: Case, backend: str):
    if backend == "python":
        return vertical_irpf.assess(case)
    if backend == "c":
        return bridge.evaluate(case)
    raise ValueError("backend debe ser 'c' o 'python'")


def _transform_case(base_case: Case, assignment: Mapping[str, int]) -> Case:
    missing = {name: UNSUPPORTED_LEVER_FACTS[name] for name, value in assignment.items()
               if value != 0 and name in UNSUPPORTED_LEVER_FACTS}
    if missing:
        raise MissingLeverFacts(missing)

    changes: dict[str, object] = {}
    pension = assignment.get("pension_plan_contribution", 0)
    if pension:
        changes["prevision_social_reduction_cents"] = base_case.prevision_social_reduction_cents + pension

    mortgage = assignment.get("pre2013_mortgage_amortization", 0)
    if mortgage:
        if not (base_case.transitional_home_eligible and base_case.transitional_deduction_practiced_before_2013):
            raise MissingLeverFacts({
                "pre2013_mortgage_amortization": (
                    "Case no acredita vivienda habitual elegible y deducción practicada antes de 2013 "
                    "(DT 18.ª.1); no se presupone el derecho transitorio."
                )
            })
        if not base_case.primary_residence_transitional_rate or base_case.primary_residence_transitional_rate == "0":
            raise MissingLeverFacts({
                "pre2013_mortgage_amortization": "Case no declara el tipo de deducción transitoria aplicable."
            })
        changes["primary_residence_transitional_amount_cents"] = (
            base_case.primary_residence_transitional_amount_cents + mortgage
        )

    unknown = set(assignment) - set(SUPPORTED_LEVERS) - set(UNSUPPORTED_LEVER_FACTS)
    if unknown:
        raise ValueError(f"palancas desconocidas: {', '.join(sorted(unknown))}")
    return replace(base_case, **changes) if changes else base_case


def make_irpf_lever_evaluator(
    base_case: Case,
    *,
    backend: str = "c",
):
    """Devuelve un evaluador ``asignación -> cuotas IRPF en céntimos`` con Catala real.

    La llamada sin palancas establece el baseline. Cada evaluación construye un nuevo ``Case`` y
    delega íntegramente el cálculo en la cadena vertical con el backend seleccionado.
    """
    if not isinstance(base_case, Case):
        raise TypeError("base_case debe ser vertical_facts.Case")
    if backend not in ("c", "python"):
        raise ValueError("backend debe ser 'c' o 'python'")

    def evaluate(assignment: Mapping[str, int]) -> dict[tb.Tax, int]:
        transformed = _transform_case(base_case, assignment)
        assessment = _backend_evaluate(transformed, backend)
        state = assessment.value("state_net_tax_liability")
        regional = assessment.value("regional_net_tax_liability")
        if not isinstance(state, int) or isinstance(state, bool) or not isinstance(regional, int) or isinstance(regional, bool):
            raise ValueError("la cadena Catala no devolvió ambas cuotas IRPF cuantificadas")
        return {tb.Tax.IRPF_ESTATAL: int(state), tb.Tax.IRPF_AUTONOMICO: int(regional)}

    return evaluate


def _lever_specs(base_case: Case, enabled_levers: Iterable[str]) -> tuple[lv.LeverSpec, ...]:
    names = tuple(enabled_levers)
    unknown = set(names) - set(SUPPORTED_LEVERS) - set(UNSUPPORTED_LEVER_FACTS)
    if unknown:
        raise ValueError(f"palancas desconocidas: {', '.join(sorted(unknown))}")
    blocked = {name: UNSUPPORTED_LEVER_FACTS[name] for name in names if name in UNSUPPORTED_LEVER_FACTS}
    if blocked:
        raise MissingLeverFacts(blocked)
    specs: list[lv.LeverSpec] = []
    if "pension_plan_contribution" in names:
        specs.append(lv.pension_plan_contribution())
    if "pre2013_mortgage_amortization" in names:
        if not (base_case.transitional_home_eligible and base_case.transitional_deduction_practiced_before_2013):
            raise MissingLeverFacts({
                "pre2013_mortgage_amortization": "faltan los hechos de elegibilidad DT 18.ª en Case."
            })
        specs.append(lv.pre2013_mortgage_amortization(
            regular_payments_cents=base_case.primary_residence_transitional_amount_cents
        ))
    return tuple(specs)


def _objective_model(case: Case) -> solver.ObjectiveModel:
    route = irpf_ccaa.ROUTES.get(case.person.residence.strip().upper())
    if route is None:
        raise ValueError(f"territorio no cableado para IRPF: {case.person.residence!r}")
    # CatalaSource requires the validated provenance contract for a lab model. Production still
    # checks the real matrix through solve_in_production; it cannot be bypassed by these descriptors.
    state = tb.CatalaSource(
        "State_deductions", "StateNetTaxLiability", "state_net_tax_liability", "validado_aeat",
        ("aeat_caso_practico_trabajo",),
    )
    regional = tb.CatalaSource(route.module, route.scope, "regional_net_tax_liability", "validado_aeat",
                               ("aeat_caso_practico_trabajo",))
    terms = [
        tb.ObjectiveTerm(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 0, catala=state),
        tb.ObjectiveTerm(tb.Tax.IRPF_AUTONOMICO, tb.Provenance.CATALA, 0, catala=regional),
    ]
    for tax in tb.Tax:
        if tax not in (tb.Tax.IRPF_ESTATAL, tb.Tax.IRPF_AUTONOMICO):
            terms.append(tb.ObjectiveTerm(tax, tb.Provenance.FUERA_DE_ALCANCE, None,
                                          out_of_scope_reason="fuera del evaluador IRPF de particulares"))
    return solver.ObjectiveModel(tuple(terms))


@dataclass(frozen=True)
class ParticularOptimization:
    """Resultado de la búsqueda y resumen; si no está verificado no se publican cuotas óptimas."""

    outcome: solver.SolverOutcome
    baseline_by_tax_cents: Mapping[tb.Tax, int] | None
    optimum_by_tax_cents: Mapping[tb.Tax, int] | None
    saving_cents: int | None
    cash_cost_cents: int | None
    active_levers: tuple[dict[str, object], ...]
    legal_citations: tuple[str, ...]
    unavailable_levers: Mapping[str, str]


def optimize_particular(
    base_case: Case,
    *,
    liquidity_cents: int,
    enabled_levers: Iterable[str] | None = None,
    backend: str = "c",
    production: bool = False,
    coverage: Mapping[str, str] | None = None,
) -> ParticularOptimization:
    """Busca una recomendación IRPF, verifica el certificado y devuelve un resumen estructurado.

    Por defecto solo incluye palancas cuyos requisitos puede expresar ``Case``. Solicitar otra
    palanca falla cerradamente con el listado del hecho que falta.
    """
    if enabled_levers is None:
        names = ("pension_plan_contribution",)
        if base_case.transitional_home_eligible and base_case.transitional_deduction_practiced_before_2013:
            names += ("pre2013_mortgage_amortization",)
    else:
        names = tuple(enabled_levers)
    specs = _lever_specs(base_case, names)
    evaluate = make_irpf_lever_evaluator(base_case, backend=backend)
    model = _objective_model(base_case)
    solve_fn = solver.solve_in_production if production else solver.solve
    outcome = solve_fn(model, evaluate, specs, available_liquidity_cents=liquidity_cents, coverage=coverage)

    if isinstance(outcome, solver.VerifiedRecommendation):
        baseline = {term.tax: int(term.amount_cents) for term in outcome.certificate.baseline.terms
                    if term.amount_cents is not None}
        optimum = {term.tax: int(term.amount_cents) for term in outcome.certificate.candidate.terms
                   if term.amount_cents is not None}
        actions = tuple({"name": action.name, "value": action.value,
                         "cash_cost_cents": action.cash_cost_cents,
                         "legal_ref": action.legal_ref, "deadline": action.deadline}
                        for action in outcome.actions)
        citations = tuple(action.legal_ref for action in outcome.actions)
        return ParticularOptimization(outcome, baseline, optimum, outcome.saving_cents,
                                      outcome.cash_cost_cents, actions, citations, UNSUPPORTED_LEVER_FACTS)
    return ParticularOptimization(outcome, None, None, None, None, (), (), UNSUPPORTED_LEVER_FACTS)


def _main() -> int:
    from vertical_facts import synthetic_case

    parser = argparse.ArgumentParser(description="Optimiza palancas IRPF del caso vertical sintético")
    parser.add_argument("--residence", choices=tuple(irpf_ccaa.ROUTES), default="GA")
    parser.add_argument("--liquidity-cents", type=int, default=150_000)
    parser.add_argument("--backend", choices=("c", "python"), default="c")
    parser.add_argument("--production", action="store_true")
    args = parser.parse_args()
    case = replace(synthetic_case(), person=replace(synthetic_case().person, residence=args.residence))
    result = optimize_particular(case, liquidity_cents=args.liquidity_cents,
                                 backend=args.backend, production=args.production)
    if isinstance(result.outcome, solver.VerifiedRecommendation):
        print(f"ahorro={result.saving_cents} céntimos; caja={result.cash_cost_cents} céntimos; "
              f"palancas={result.active_levers}")
    else:
        print(f"sin recomendación: {result.outcome.codes}: {result.outcome.messages}")
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
