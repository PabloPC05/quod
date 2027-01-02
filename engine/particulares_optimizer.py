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

SUPPORTED_LEVERS = (
    "pension_plan_contribution", "pre2013_mortgage_amortization", "joint_filing",
    "minimum_allocation", "flexible_compensation", "reinvestment_exemption",
    "loss_compensation_choice", "tax_loss_harvesting",
)
UNSUPPORTED_LEVER_FACTS: dict[str, str] = {}


class MissingLeverFacts(ValueError):
    """Una palanca activa exige hechos que ``Case`` todavía no puede expresar."""

    def __init__(self, missing: Mapping[str, str]):
        self.missing = dict(missing)
        super().__init__("; ".join(f"{name}: {reason}" for name, reason in self.missing.items()))


def _require_transitional_patrimonial_facts(base_case: Case) -> None:
    """La palanca hipotecaria DT 18.ª exige los datos de la comprobación patrimonial.

    Sin el patrimonio inicial y final ya depurados (art. 70.2) ni los intereses y
    gastos de financiación del período, el art. 70.1 LIRPF en su redacción a
    31-12-2012 no se puede contrastar (ADR 085) y la amortización extraordinaria
    podría no aumentar la base deducible: se falla cerrado con el mecanismo de
    avisos del optimizador en vez de recomendar a ciegas.
    """
    if (base_case.primary_residence_transitional_patrimony_start_cents is None
            or base_case.primary_residence_transitional_patrimony_end_cents is None
            or base_case.primary_residence_transitional_interest_and_financing_expenses_cents is None):
        raise MissingLeverFacts({
            "pre2013_mortgage_amortization": (
                "Case no declara el patrimonio inicial y final depurados (art. 70.2) ni los "
                "intereses y gastos de financiación del período; sin ellos no se contrasta la "
                "comprobación patrimonial del art. 70.1 en su redacción a 31-12-2012 (ADR 085) "
                "y la amortización extra podría no aumentar la base de la deducción transitoria."
            )
        })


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

    # These three fields describe available opportunities. They are inactive in the baseline and
    # become facts in the candidate only when the corresponding lever is selected.
    changes: dict[str, object] = {
        "flexible_health_insurance_paid_cents": 0,
        "flexible_transport_paid_cents": 0,
        "reinvestment": None,
        "loss_compensation_loss": None,
        "loss_harvesting": None,
    }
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
        _require_transitional_patrimonial_facts(base_case)
        changes["primary_residence_transitional_amount_cents"] = (
            base_case.primary_residence_transitional_amount_cents + mortgage
        )

    if assignment.get("joint_filing", 0):
        if base_case.spouse_case is None:
            raise MissingLeverFacts({"joint_filing": "Case.spouse_case es necesario para evaluar ambas modalidades."})
        changes.update(filing_mode="Joint", family_unit_modality="SpousesModality")
    elif base_case.spouse_case is not None:
        changes.update(filing_mode="Individual", family_unit_modality="NotInFamilyUnit")

    allocation = assignment.get("minimum_allocation", 0)
    if allocation and (not base_case.descendants and not base_case.ascendants):
        raise MissingLeverFacts({"minimum_allocation": "faltan descendientes o ascendientes con mínimo concurrente."})
    if allocation and base_case.spouse_case is None:
        raise MissingLeverFacts({"minimum_allocation": "Case.spouse_case es necesario para comparar la atribución individual."})

    flexible = assignment.get("flexible_compensation", 0)
    if flexible:
        if base_case.compensation is None or base_case.compensation.contract_kind == "factura":
            raise MissingLeverFacts({"flexible_compensation": "se necesita retribución del trabajo y pacto en especie."})
        health_limit = (50_000 * max(0, base_case.flexible_health_insured_persons - base_case.flexible_health_insured_disabled_persons)
                        + 150_000 * base_case.flexible_health_insured_disabled_persons)
        health = min(flexible, health_limit, base_case.flexible_health_insurance_paid_cents)
        transport = min(flexible - health, base_case.flexible_transport_paid_cents)
        if health + transport < flexible:
            raise MissingLeverFacts({"flexible_compensation": "el importe supera los hechos de seguro y transporte aportados."})
        changes.update(flexible_health_insurance_paid_cents=health, flexible_transport_paid_cents=transport)

    if assignment.get("reinvestment_exemption", 0) and base_case.reinvestment is None:
        raise MissingLeverFacts({"reinvestment_exemption": "faltan los hechos de transmisión y reinversión de vivienda habitual."})
    if assignment.get("reinvestment_exemption", 0):
        facts = base_case.reinvestment
        assert facts is not None
        changes["primary_residence_reinvestment_exemption_cents"] = 0
        changes["reinvestment"] = facts

    if "loss_compensation_choice" in assignment:
        if assignment["loss_compensation_choice"] == 1:
            if base_case.loss_compensation_loss is None:
                raise MissingLeverFacts({"loss_compensation_choice": "faltan la pérdida por realizar y sus hechos de transmisión."})
            changes["loss_compensation_loss"] = base_case.loss_compensation_loss
    harvested = assignment.get("tax_loss_harvesting", 0)
    if harvested:
        if base_case.loss_harvesting is None:
            raise MissingLeverFacts({"tax_loss_harvesting": "faltan pérdida latente, fecha de transmisión y hechos de recompra."})
        changes["loss_harvesting"] = replace(
            base_case.loss_harvesting, capital_gain_or_loss_cents=-harvested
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
        spouse = transformed.spouse_case
        if spouse is None:
            assessment = _backend_evaluate(transformed, backend)
        else:
            if assignment.get("joint_filing", 0):
                joint_case = vertical_irpf._joint_case(transformed, spouse)
                assessment = _backend_evaluate(joint_case, backend)
            else:
                primary_case, spouse_case = transformed, spouse
                allocation = assignment.get("minimum_allocation")
                if allocation is not None:
                    if allocation == 1:
                        primary_case = replace(
                            primary_case,
                            descendants=tuple(replace(x, taxpayers_sharing_minimum=1) for x in primary_case.descendants),
                            ascendants=tuple(replace(x, taxpayers_sharing_minimum=1) for x in primary_case.ascendants),
                        )
                        spouse_case = replace(spouse_case, descendants=(), ascendants=())
                    elif allocation == 2:
                        primary_case = replace(primary_case, descendants=(), ascendants=())
                        spouse_case = replace(
                            spouse_case,
                            descendants=tuple(replace(x, taxpayers_sharing_minimum=1) for x in spouse_case.descendants),
                            ascendants=tuple(replace(x, taxpayers_sharing_minimum=1) for x in spouse_case.ascendants),
                        )
                    else:
                        primary_case = replace(
                            primary_case,
                            descendants=tuple(replace(x, taxpayers_sharing_minimum=2) for x in primary_case.descendants),
                            ascendants=tuple(replace(x, taxpayers_sharing_minimum=2) for x in primary_case.ascendants),
                        )
                        spouse_case = replace(
                            spouse_case,
                            descendants=tuple(replace(x, taxpayers_sharing_minimum=2) for x in spouse_case.descendants),
                            ascendants=tuple(replace(x, taxpayers_sharing_minimum=2) for x in spouse_case.ascendants),
                        )
                if backend == "c":
                    with bridge.as_backend():
                        assessments = (vertical_irpf.assess(primary_case), vertical_irpf.assess(spouse_case))
                else:
                    assessments = (vertical_irpf.assess(primary_case), vertical_irpf.assess(spouse_case))
                state_total = sum(a.value("state_net_tax_liability") or 0 for a in assessments)
                regional_total = sum(a.value("regional_net_tax_liability") or 0 for a in assessments)
                return {tb.Tax.IRPF_ESTATAL: state_total, tb.Tax.IRPF_AUTONOMICO: regional_total}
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
    if "joint_filing" in names and "minimum_allocation" in names:
        raise ValueError("joint_filing y minimum_allocation son incompatibles por definición legal")
    specs: list[lv.LeverSpec] = []
    if "pension_plan_contribution" in names:
        specs.append(lv.pension_plan_contribution())
    if "pre2013_mortgage_amortization" in names:
        if not (base_case.transitional_home_eligible and base_case.transitional_deduction_practiced_before_2013):
            raise MissingLeverFacts({
                "pre2013_mortgage_amortization": "faltan los hechos de elegibilidad DT 18.ª en Case."
            })
        _require_transitional_patrimonial_facts(base_case)
        specs.append(lv.pre2013_mortgage_amortization(
            regular_payments_cents=base_case.primary_residence_transitional_amount_cents
        ))
    if "joint_filing" in names:
        if base_case.spouse_case is None:
            raise MissingLeverFacts({"joint_filing": "Case.spouse_case es necesario para comparar ambas modalidades."})
        specs.append(replace(lv.joint_filing(), incompatible_with=()))
    if "minimum_allocation" in names:
        if base_case.spouse_case is None or not (base_case.descendants or base_case.ascendants):
            raise MissingLeverFacts({"minimum_allocation": "faltan spouse_case y mínimos familiares concurrentes."})
        specs.append(replace(lv.minimum_allocation(), incompatible_with=()))
    if "flexible_compensation" in names:
        if (base_case.flexible_health_insured_persons < 0
                or base_case.flexible_health_insured_disabled_persons < 0
                or base_case.flexible_health_insured_disabled_persons > base_case.flexible_health_insured_persons
                or base_case.flexible_health_insurance_paid_cents < 0
                or base_case.flexible_transport_paid_cents < 0):
            raise MissingLeverFacts({"flexible_compensation": "los importes y personas aseguradas deben ser coherentes y no negativos."})
        if base_case.flexible_health_insurance_paid_cents + base_case.flexible_transport_paid_cents <= 0:
            raise MissingLeverFacts({"flexible_compensation": "faltan importes pactados de seguro médico o transporte."})
        flexible_spec = lv.flexible_compensation(
            health_insured_persons=base_case.flexible_health_insured_persons,
            health_insured_disabled_persons=base_case.flexible_health_insured_disabled_persons,
            include_transport=base_case.flexible_transport_paid_cents > 0,
        )
        max_flexible = min(
            flexible_spec.max_value,
            base_case.flexible_health_insurance_paid_cents + base_case.flexible_transport_paid_cents,
        )
        specs.append(replace(
            flexible_spec, max_value=max_flexible,
            breakpoints_cents=tuple(b for b in flexible_spec.breakpoints_cents if b <= max_flexible),
        ))
    if "reinvestment_exemption" in names:
        if base_case.reinvestment is None:
            raise MissingLeverFacts({"reinvestment_exemption": "faltan los hechos de transmisión y reinversión."})
        specs.append(lv.reinvestment_exemption(reinvested_amount_cents=base_case.reinvestment.reinvested_amount_cents))
    if "loss_compensation_choice" in names:
        if base_case.loss_compensation_loss is None or base_case.loss_compensation_loss.capital_gain_or_loss_cents >= 0:
            raise MissingLeverFacts({"loss_compensation_choice": "faltan la pérdida por realizar y sus hechos de transmisión."})
        specs.append(lv.loss_compensation_choice())
    if "tax_loss_harvesting" in names:
        if base_case.loss_harvesting is None:
            raise MissingLeverFacts({"tax_loss_harvesting": "faltan los hechos de la pérdida latente."})
        if base_case.loss_harvesting.capital_gain_or_loss_cents >= 0:
            raise MissingLeverFacts({"tax_loss_harvesting": "la pérdida latente debe ser un saldo negativo."})
        specs.append(lv.tax_loss_harvesting(unrealised_loss_cents=abs(base_case.loss_harvesting.capital_gain_or_loss_cents)))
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

    Por defecto incluye aportaciones a pensiones; las demás se activan al pedirlas expresamente.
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
