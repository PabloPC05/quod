"""Informe de la ruta vertical: términos por actor y ejercicio, comparación y huecos.

El informe es el objeto que se publica y el que el validador revisa. Se construye con hechos ya
calificados y **no ordena nada que esté incompleto**:

- Cada término lleva estado (`determined`, `conditional`, `unavailable`), su importe —solo si lo
  tiene— y su evidencia.
- Las retenciones y el IVA repercutido recuperable van en `flows`, fuera de la carga.
- La comparación entre escenarios solo se admite con el mismo resultado económico; si cambia el
  tiempo, se publica la diferencia y el orden queda pendiente del coste de caja.
- `Ordering.allowed` es `False` en cuanto un término del perímetro no está `determined`, con la lista
  de motivos. Un total incompleto nunca se presenta como el menor.
- **Subtotal no es total.** `subtotal_cents` suma lo cuantificado y se llama subtotal;
  `total_or_none` (y `total_cents`, su alias) devuelven `None` mientras quede un término
  `unavailable` o `conditional`. En `totals` del JSON los dos campos viajan juntos con `complete` y
  `blocking_taxes`, para que nadie lea una suma parcial como la carga del actor.

- **Presupuesto de supuestos.** `trust_budget` (`engine/trust_budget.py`) enumera qué supuestos
  `trusted` han tocado cada cifra: módulos que no están en `validado_aeat`, términos `unavailable` o
  `conditional`, evidencia sin caso de contraste oficial. Se **deriva** de los términos y de
  `docs/COVERAGE.md` en cada serialización, nunca se asigna, y `validate` rechaza el informe cuyo
  presupuesto no recoja un término que bloquea. `fully_validated_aeat` es `False` mientras quede
  uno solo.

Este módulo no calcula impuestos: reúne lo que `vertical_irpf` ejecutó, lo que los puertos
declararon y lo que los hechos dicen, y aplica las reglas de publicación.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from datetime import date, datetime, timezone
from decimal import Decimal
from fractions import Fraction

import trust_budget as trust
import vertical_catala as vc
import vertical_coverage as coverage
import vertical_delta as delta
import vertical_gaps as gaps
import vertical_irpf as irpf
import vertical_pazos as pazos
import vertical_ports as ports
import vertical_scenarios as scen
import vertical_states as states
from vertical_facts import Case

# Perímetro mínimo por tipo de actor: si falta un impuesto, se publica como `unavailable` con su
# motivo; no se omite (misma regla que `engine/total_burden.py`).
PERSON_TAXES = (
    "irpf_estatal",
    "irpf_autonomico",
    "cotizaciones_ss",
    "iva",
    "ip_itsgf",
    "isd",
    "itpajd",
    "tributos_locales",
)
COMPANY_TAXES = ("impuesto_sociedades", "iva", "tributos_locales")
IRPF = ("irpf_estatal", "irpf_autonomico")


@dataclass(frozen=True)
class Comparison:
    baseline: str
    candidate: str
    equivalent: bool
    differences: tuple[str, ...]
    timing_differences: tuple[str, ...]
    points: tuple[delta.DeltaPoint, ...]
    reasons: tuple[str, ...]

    @property
    def van(self) -> delta.DeltaPoint | None:
        """VAN conjunto en la misma estructura de importes y diferencia del contrato JSON."""
        return next((p for p in self.points if p.tax == "van"), None)

    def as_json(self) -> dict[str, object]:
        return {
            "baseline": self.baseline,
            "candidate": self.candidate,
            "equivalent": self.equivalent,
            "differences": list(self.differences),
            "timing_differences": list(self.timing_differences),
            "points": [p.as_json() for p in self.points],
            "reasons": list(self.reasons),
        }


@dataclass(frozen=True)
class Ordering:
    allowed: bool
    reasons: tuple[str, ...] = ()
    best: str | None = None

    def as_json(self) -> dict[str, object]:
        return {"allowed": self.allowed, "reasons": list(self.reasons), "best": self.best}


@dataclass
class Report:
    case: Case
    terms: tuple[states.Term, ...]
    flows: tuple[states.Flow, ...]
    scenarios: tuple[scen.Scenario, ...]
    comparisons: tuple[Comparison, ...]
    marginal: tuple[delta.MarginalPoint, ...]
    ordering: Ordering
    invariants: tuple[str, ...] = ()
    notes: tuple[str, ...] = ()
    generated_at: str = ""
    commit: str = ""
    limits: tuple[str, ...] = field(default_factory=tuple)

    # ------------------------------------------------------------------ #
    # Agregados
    # ------------------------------------------------------------------ #

    def exercises(self) -> tuple[int, ...]:
        return tuple(sorted({t.exercise for t in self.terms}))

    def actors(self) -> tuple[str, ...]:
        return tuple(sorted({t.actor for t in self.terms}))

    def actor_exercise_pairs(self) -> tuple[tuple[str, int], ...]:
        """Pares (actor, ejercicio) que el informe publica de verdad, sin producto cartesiano."""
        return tuple(sorted({(t.actor, t.exercise) for t in self.terms}))

    def terms_of(self, *, actor: str | None = None, exercise: int | None = None) -> tuple[states.Term, ...]:
        return tuple(
            t
            for t in self.terms
            if (actor is None or t.actor == actor) and (exercise is None or t.exercise == exercise)
        )

    def total_cents(self, *, actor: str | None = None, exercise: int | None = None) -> int | None:
        """Total del par: **`None`** si algún término no está determinado ni es una ausencia.

        Un subtotal parcial no es un total. Este método (y `total_or_none`, que es el mismo) devuelve
        `None` mientras quede un término `unavailable` o `conditional`: nadie puede leer una suma
        incompleta como la carga del actor. La suma de lo determinado se publica aparte, con el
        nombre que le corresponde, en `subtotal_cents`.
        """
        return self.total_or_none(actor=actor, exercise=exercise)

    def total_or_none(self, *, actor: str | None = None, exercise: int | None = None) -> int | None:
        """Total de la carga del par, o `None` si el perímetro no está completo."""
        terms = self.terms_of(actor=actor, exercise=exercise)
        if not terms:
            return None
        if any(t.state not in (states.State.DETERMINED, states.State.NOT_APPLICABLE) for t in terms):
            return None
        return self.subtotal_cents(actor=actor, exercise=exercise)

    def subtotal_cents(self, *, actor: str | None = None, exercise: int | None = None) -> int:
        """Suma de los términos **cuantificados** (parcial a propósito): no es el total.

        Se llama subtotal en todos los documentos y en el JSON, y no se suma a ninguna comparación
        como si fuera la carga completa: un `unavailable` no aporta cero, aporta un hueco.
        """
        return sum(
            t.amount_cents or 0
            for t in self.terms_of(actor=actor, exercise=exercise)
            if t.counted
        )

    def complete(self, *, actor: str, exercise: int) -> bool:
        """Si el perímetro del par está cerrado: todo `determined` o `not_applicable`."""
        terms = self.terms_of(actor=actor, exercise=exercise)
        return bool(terms) and all(
            t.state in (states.State.DETERMINED, states.State.NOT_APPLICABLE) for t in terms
        )

    def blocking_taxes(self, *, actor: str, exercise: int) -> tuple[str, ...]:
        """Los impuestos del par que impiden publicar un total, con su estado."""
        return tuple(
            f"{t.tax} ({t.state.value})"
            for t in self.terms_of(actor=actor, exercise=exercise)
            if t.state in (states.State.UNAVAILABLE, states.State.CONDITIONAL)
        )

    def state_of(self, *, actor: str | None = None, exercise: int | None = None) -> states.State:
        return states.aggregate_state(list(self.terms_of(actor=actor, exercise=exercise)))

    def trust_budget(
        self,
        *,
        actor: str | None = None,
        exercise: int | None = None,
        coverage: Mapping[str, str] | None = None,
    ) -> trust.TrustBudget:
        """Supuestos `trusted` que tocan los términos del par (o de todo el informe).

        Se recalcula en cada llamada desde los términos y desde `docs/COVERAGE.md`: no hay campo
        que asignar, así que un informe no puede declarar más validación de la que respaldan sus
        términos. `coverage` permite inyectar la matriz (por defecto, la real).
        """
        return trust_budget_of(self.terms_of(actor=actor, exercise=exercise), coverage=coverage)

    # ------------------------------------------------------------------ #
    # Serialización
    # ------------------------------------------------------------------ #

    def as_json(self) -> dict[str, object]:
        coverage_states = trust.load_coverage_states()
        return {
            "schema": "quod.vertical_route/1",
            "generated_at": self.generated_at,
            "commit": self.commit,
            "case": {
                "exercise": self.case.exercise,
                "accrual_date": self.case.accrual_date.isoformat(),
                "person": self.case.person.id,
                "company": self.case.company.id,
                "residence": self.case.person.residence,
                "notes": list(self.case.notes),
                "gaps": [g.as_json() for g in self.case.gaps()],
            },
            "actors": [
                {"id": self.case.person.id, "kind": "persona_fisica", "residence": self.case.person.residence},
                {"id": self.case.company.id, "kind": "sociedad", "residence": self.case.company.registered_office},
            ],
            "terms": [t.as_json() for t in self.terms],
            "flows": [f.as_json() for f in self.flows],
            "totals": [
                {
                    "actor": actor,
                    "exercise": exercise,
                    "state": self.state_of(actor=actor, exercise=exercise).value,
                    "subtotal_cents": self.subtotal_cents(actor=actor, exercise=exercise),
                    "total_cents": self.total_or_none(actor=actor, exercise=exercise),
                    "complete": self.complete(actor=actor, exercise=exercise),
                    "blocking_taxes": list(self.blocking_taxes(actor=actor, exercise=exercise)),
                    "trust_budget": self.trust_budget(
                        actor=actor, exercise=exercise, coverage=coverage_states
                    ).as_json(),
                }
                for actor, exercise in self.actor_exercise_pairs()
            ],
            "scenarios": [
                {
                    "id": s.id,
                    "name": s.name,
                    "classification": s.classification,
                    "admissible": s.admissible,
                    "rejection": list(s.rejection),
                    "conditions": list(s.conditions) + [
                        f"{e.reference} ({e.coverage_state}) · {e.detail}"
                        + (f" = {e.value_cents} céntimos" if e.value_cents is not None else "")
                        for e in s.evidence
                    ],
                    "taxes": list(s.taxes),
                    "signature": {
                        "cash": [list(item) for item in s.signature.cash],
                        "end_units": [list(item) for item in s.signature.end_units],
                        "channels": list(s.signature.channels),
                    },
                }
                for s in self.scenarios
            ],
            "comparisons": [c.as_json() for c in self.comparisons],
            "marginal": [m.as_json() for m in self.marginal],
            "ordering": self.ordering.as_json(),
            "invariants": list(self.invariants),
            "notes": list(self.notes),
            "limits": list(self.limits),
            "gaps": gaps.as_json(),
            "trust_budget": self.trust_budget(coverage=coverage_states).as_json(),
        }


# --------------------------------------------------------------------------- #
# Presupuesto de supuestos
# --------------------------------------------------------------------------- #


def term_assumptions(
    term: states.Term, *, coverage: Mapping[str, str] | None = None
) -> list[trust.TrustedAssumption]:
    """Supuestos `trusted` que introduce un término de la ruta.

    - `determined`: un supuesto por cada módulo `catala` de su evidencia que no esté en
      `validado_aeat` (o sin caso de contraste oficial); sin evidencia `catala`, el importe
      procede de un hecho o un contrato y no hay *scope* que lo valide.
    - `conditional`: la condición es un supuesto, y además los de sus módulos.
    - `unavailable`: la cifra falta; el hueco bloquea la certificación con su motivo y sus tickets.
    - `not_applicable`: la ausencia descansa en los hechos declarados; se anota pero no bloquea,
      porque no hay cifra que certificar.
    """
    ident = {"tax": term.tax, "actor": term.actor, "exercise": term.exercise}
    if term.state is states.State.UNAVAILABLE:
        return [
            trust.TrustedAssumption(
                category=trust.Category.OUT_OF_SCOPE,
                reason=term.reason,
                source=", ".join(term.blocked_by) if term.blocked_by else "docs/vertical/GAP_MATRIX.md",
                **ident,
            )
        ]
    if term.state is states.State.NOT_APPLICABLE:
        reference = next((e.reference for e in term.evidence if e.reference.strip()), "hechos del caso")
        return [
            trust.TrustedAssumption(
                category=trust.Category.CONDITIONAL_FACT,
                reason=f"ausencia afirmada por los hechos: {term.reason}",
                source=reference,
                blocks_validation=False,
                **ident,
            )
        ]
    out: list[trust.TrustedAssumption] = []
    if term.state is states.State.CONDITIONAL:
        out.append(
            trust.TrustedAssumption(
                category=trust.Category.CONDITIONAL_FACT,
                reason=term.condition,
                source=next((e.reference for e in term.evidence if e.reference.strip()), "hechos del caso"),
                **ident,
            )
        )
    catala_evidence = [e for e in term.evidence if e.kind == "catala"]
    if not catala_evidence:
        out.append(
            trust.TrustedAssumption(
                category=trust.Category.UNVALIDATED_AEAT,
                reason="sin evidencia de un *scope* ejecutado: el importe procede de un hecho o de un "
                "contrato declarados, no de un cálculo validado",
                source=", ".join(e.reference for e in term.evidence) or "docs/COVERAGE.md",
                **ident,
            )
        )
    seen: set[tuple[str, str]] = set()
    for evidence in catala_evidence:
        key = (evidence.module, evidence.scope)
        if key in seen:
            continue
        seen.add(key)
        assumption = trust.assess_catala_module(
            module=evidence.module,
            scope=evidence.scope,
            declared_state=evidence.coverage_state or None,
            golden_cases=evidence.golden_cases,
            coverage=coverage,
            **ident,
        )
        if assumption is not None:
            out.append(assumption)
    return out


def trust_budget_of(
    terms: tuple[states.Term, ...] | list[states.Term], *, coverage: Mapping[str, str] | None = None
) -> trust.TrustBudget:
    """Presupuesto de un conjunto de términos; `coverage=None` lee `docs/COVERAGE.md`."""
    matrix = trust.load_coverage_states() if coverage is None else coverage
    builder = trust.BudgetBuilder()
    for term in terms:
        builder.examine(term_assumptions(term, coverage=matrix))
    return builder.build()


def payload_trust_errors(
    payload: Mapping[str, object], *, coverage: Mapping[str, str] | None = None
) -> list[str]:
    """Incoherencias de un informe **publicado** (JSON) entre sus términos y su `trust_budget`.

    Un `fully_validated_aeat: true` es falso si algún término del par es `unavailable`,
    `conditional`, `determined` sin evidencia `catala`, o lleva evidencia `catala` de un módulo que
    no está en `validado_aeat` o sin casos de contraste oficiales, o si el presupuesto no es
    internamente coherente. Sirve para revisar un JSON ya escrito, sin reconstruir el informe.
    """
    errors: list[str] = []
    budgets: list[tuple[str, object, list[dict]]] = [
        ("trust_budget", payload.get("trust_budget"), list(payload.get("terms", [])))  # type: ignore[arg-type]
    ]
    for total in payload.get("totals", []):  # type: ignore[union-attr]
        pair = [
            t
            for t in payload.get("terms", [])  # type: ignore[union-attr]
            if t["actor"] == total["actor"] and t["exercise"] == total["exercise"]
        ]
        budgets.append((f"totals[{total['actor']}/{total['exercise']}].trust_budget", total.get("trust_budget"), pair))
    for name, raw, terms in budgets:
        if not isinstance(raw, dict):
            errors.append(f"{name}: falta el presupuesto de supuestos")
            continue
        try:
            budget = trust.TrustBudget.from_json(raw)
        except (KeyError, TypeError, ValueError) as error:
            errors.append(f"{name}: {error}")
            continue
        if not budget.fully_validated_aeat:
            continue
        for term in terms:
            if term["state"] in ("unavailable", "conditional"):
                errors.append(
                    f"{name}: `fully_validated_aeat` con {term['tax']} de {term['actor']} en "
                    f"{term['exercise']} `{term['state']}`"
                )
            catala_evidence = [e for e in term.get("evidence", []) if e.get("kind") == "catala"]
            if term["state"] == "determined" and not catala_evidence:
                errors.append(
                    f"{name}: `fully_validated_aeat` con {term['tax']} de {term['actor']} en "
                    f"{term['exercise']} `determined` sin evidencia `catala`"
                )
            for evidence in catala_evidence:
                assumption = trust.assess_catala_module(
                    tax=str(term["tax"]),
                    module=str(evidence.get("module") or ""),
                    scope=str(evidence.get("scope") or ""),
                    declared_state=evidence.get("coverage_state") or None,
                    golden_cases=evidence.get("golden_cases") or (),
                    coverage=coverage,
                    actor=str(term.get("actor") or ""),
                    exercise=term.get("exercise"),
                )
                if assumption is not None:
                    errors.append(
                        f"{name}: `fully_validated_aeat` con {term['tax']} de {term['actor']}: "
                        f"{assumption.reason}"
                    )
    return errors


# --------------------------------------------------------------------------- #
# Construcción
# --------------------------------------------------------------------------- #


def _zero_term(tax: str, actor: str, exercise: int, reason: str, blocked_by: tuple[str, ...] = ()) -> states.Term:
    evidence = (
        (states.Evidence(kind="contrato", reference=", ".join(blocked_by), detail=reason),)
        if blocked_by
        else ()
    )
    return states.Term(
        tax=tax,
        actor=actor,
        exercise=exercise,
        state=states.State.UNAVAILABLE,
        amount_cents=None,
        evidence=evidence,
        reason=reason,
        blocked_by=blocked_by,
    )


def _not_applicable(tax: str, actor: str, exercise: int, detail: str) -> states.Term:
    """Impuesto que no existe en el perímetro de estos hechos: no es un cero ni un desconocido."""
    return states.Term(
        tax=tax,
        actor=actor,
        exercise=exercise,
        state=states.State.NOT_APPLICABLE,
        amount_cents=None,
        evidence=(
            states.Evidence(kind="hecho", reference=f"hechos del caso, {detail}", detail=detail),
        ),
        reason=detail,
        label="sin hecho imponible en el perímetro del caso",
    )


def _projection(case: Case, year: int) -> Case:
    """Solo la venta. No repetir nóminas, pérdidas, reducciones ni retenciones de origen."""
    return Case(
        exercise=year, accrual_date=date(year, 12, 31), person=replace(case.person, exercise=year),
        company=case.company, transmission=case.transmission, collections=case.collections,
        deferred_price_election=case.deferred_price_election,
        deferred_gain_schedule_cents=case.deferred_gain_schedule_cents,
    )


def build(
    case: Case,
    *,
    company_tax: ports.CompanyTaxPort | None = None,
    gift_tax: ports.GiftTaxPort | None = None,
    increment_cents: int = 100_000,
    assess=irpf.assess,
) -> Report:
    """Los hechos activan los puertos de Catala salvo inyección explícita del llamador."""
    scenarios = scen.catalog(case)
    company_port = company_tax or (
        ports.CatalaCompanyTaxPort(case.company_tax_facts)
        if case.company_tax_facts is not None else ports.UnavailableCompanyTaxPort()
    )
    gift_port = gift_tax or (
        ports.CatalaGiftTaxPort(case.gift_tax_facts)
        if case.gift_tax_facts is not None else ports.UnavailableGiftTaxPort()
    )

    term_list: list[states.Term] = []
    flow_list: list[states.Flow] = []
    notes: list[str] = []
    invariants: list[str] = []

    blocked = case.gaps()
    irpf_blocked = tuple(g for g in blocked if {"irpf_estatal", "irpf_autonomico"} & set(g.blocks))

    # ------------------------------------------------------------------ #
    # Socio: IRPF real (o el hueco, si la cadena no se puede ejecutar)
    # ------------------------------------------------------------------ #
    assessment = None
    if irpf_blocked:
        for tax in ("irpf_estatal", "irpf_autonomico"):
            term_list.append(
                _zero_term(
                    tax,
                    case.person.id,
                    case.exercise,
                    "faltan hechos esenciales: " + "; ".join(f"{g.field}" for g in irpf_blocked),
                )
            )
        notes.append("la cadena del IRPF no se ejecutó: faltan hechos esenciales")
    else:
        try:
            assessment = assess(case)
            term_list.extend(assessment.terms)
            flow_list.extend(assessment.flows)
            invariants.extend(assessment.invariants)
            notes.extend(assessment.notes)
        except irpf.FactsIncomplete as error:
            for tax in ("irpf_estatal", "irpf_autonomico"):
                term_list.append(
                    _zero_term(tax, case.person.id, case.exercise, str(error), blocked_by=("hechos",))
                )
            notes.append(f"cadena del IRPF no ejecutada: {error}")
        except (vc.BridgeUnavailable, vc.ScopeError) as error:
            for tax in ("irpf_estatal", "irpf_autonomico"):
                term_list.append(
                    _zero_term(
                        tax,
                        case.person.id,
                        case.exercise,
                        f"la cadena de Catala no se pudo ejecutar: {error}",
                        blocked_by=("clerk-build",),
                    )
                )
            notes.append(f"cadena del IRPF no ejecutada: {error}")

    # Imputación temporal. Una proyección solo acredita los dos términos del IRPF.
    extra_exercises: dict[int, str] = {}
    projected_terms: tuple[states.Term, ...] = ()
    imputation_note: str | None = None
    deferred: irpf.Imputation | None = None
    try:
        if case.compensation is not None and case.compensation.exigibility_date is not None:
            imputation = irpf.impute_income(case, case.compensation.exigibility_date)
            if imputation.imputed_tax_year != case.exercise:
                extra_exercises[imputation.imputed_tax_year] = (
                    "art. 14.1 LIRPF: la retribución se imputa al ejercicio de exigibilidad "
                    f"({case.compensation.exigibility_date.isoformat()}); ese ejercicio no está "
                    "en los hechos aportados (G-04)"
                )
                imputation_note = imputation.detail
        deferred = irpf.installment_condition(case)
    except (vc.BridgeUnavailable, vc.ScopeError) as error:
        notes.append(f"imputación temporal no verificada por Catala: {error}")
    if deferred is not None and deferred.deferral_exceeds_one_year and case.collections is not None:
        later = sorted({day.year for day, _ in case.collections.instalments if day.year > case.exercise})
        invariants.append(
            "art. 14.2.d): aplazamiento superior a un año verificado por `TemporalImputation`"
        )
        if case.deferred_price_election is True:
            for exercise in later:
                if exercise in extra_exercises:
                    # Otra renta pendiente en ese mismo año impide liquidar solo la venta.
                    continue
                if case.scheduled_gain:
                    extra_exercises[exercise] = "G-04: no se pudo comprobar el reparto de la ganancia"
                    if assessment is None:
                        continue
                    try:
                        projection = assess(_projection(case, exercise))
                    except (irpf.FactsIncomplete, vc.BridgeUnavailable, vc.ScopeError) as error:
                        extra_exercises[exercise] = f"G-04: {error}"
                        continue
                    projected_terms += projection.terms
                    notes.append(f"{exercise} · proyección del IRPF de la venta con módulos de 2026, "
                                 "misma residencia y sin otras rentas ni deducciones del ejercicio de origen")
                    extra_exercises[exercise] = "el calendario solo acredita la ganancia del art. 14.2.d)"
                else:
                    extra_exercises[exercise] = (
                        "art. 14.2.d) LIRPF: la opción está ejercida y la condición del aplazamiento se "
                        "cumple, pero el reparto de la renta por períodos no está en la salida del "
                        "módulo (G-04)"
                    )
        elif case.deferred_price_election is None:
            for exercise in later:
                extra_exercises.setdefault(
                    exercise,
                    "art. 14.2.d) LIRPF: la opción de imputar por cobros la ejerce el "
                    "contribuyente y los hechos no dicen si se ejerció; además, aunque se "
                    "ejerciera, el reparto de la renta por períodos no está en la salida del "
                    "módulo (G-04)",
                )
        else:
            notes.append(
                "art. 14.2.d) descartado por el contribuyente: el precio aplazado no cambia la "
                f"imputación de {case.exercise} y no hay cuota que publicar en {', '.join(str(y) for y in later)}"
            )
    for exercise, reason in extra_exercises.items():
        # El perímetro de ese ejercicio se publica completo: si solo se nombraran los dos IRPF, el
        # resto de impuestos del socio se leería como inexistente en un ejercicio que no es el suyo.
        for tax in PERSON_TAXES:
            projected = next((t for t in projected_terms if t.exercise == exercise and t.tax == tax), None)
            if projected is not None:
                term_list.append(projected)
                continue
            extra_reason = reason
            if tax not in {"irpf_estatal", "irpf_autonomico"}:
                extra_reason = (
                    reason + f"; el perímetro de {exercise} no se acredita con los hechos de "
                    f"{case.exercise}"
                )
            term_list.append(
                _zero_term(tax, case.person.id, exercise, extra_reason, blocked_by=("G-04",))
            )
    if imputation_note:
        notes.append(imputation_note)

    # ------------------------------------------------------------------ #
    # Resto de impuestos del socio
    # ------------------------------------------------------------------ #
    compensation = case.compensation
    if (case.corporate_reta is not None and compensation is not None
            and compensation.contract_kind == "administrador" and compensation.work_performed
            and compensation.gross_cents is not None and compensation.social_security_cents == 0
            and compensation.exigibility_date and compensation.exigibility_date.year == case.exercise):
        try:
            contribution = pazos.CatalaCorporateRetaPort(case.corporate_reta).contribution(
                ports.PortRequest(case.person.id, case.exercise), compensation.gross_cents
            )
        except (vc.BridgeUnavailable, vc.ScopeError) as error:
            contribution = ports.PortResult(states.State.UNAVAILABLE, reason=str(error))
        term_list.append(contribution.as_term(
            "cotizaciones_ss", case.person.id, case.exercise, "RETA marginal anual del administrador"
        ))
    else:
        term_list.append(_zero_term(
            "cotizaciones_ss", case.person.id, case.exercise,
            "la cotización acreditada ya está dentro del gasto y no se suma otra vez. La cuota marginal "
            "exige hechos de administrador en RETA, retribución exigible y sin cotización ya incluida",
            blocked_by=("W4-SS-02", "W4-SS-03", "W4-SS-04", "W4-SS-07"),
        ))
    if case.professional_activity_applicable:
        term_list.append(
            _zero_term(
                "iva",
                case.person.id,
                case.exercise,
                "el canal factura activa IVA y sus módulos de deducción siguen en esqueleto",
                blocked_by=("W4-IVA-04", "W4-IVA-08"),
            )
        )
    else:
        term_list.append(
            _not_applicable(
                "iva",
                case.person.id,
                case.exercise,
                "el perímetro del caso no contiene entregas de bienes ni prestaciones de servicios",
            )
        )
    # Un impuesto del perímetro que los hechos no activan se publica `not_applicable`; uno que
    # depende de hechos que el caso no aporta se publica `unavailable`, nunca como cero.
    term_list.append(
        _not_applicable(
            "itpajd",
            case.person.id,
            case.exercise,
            "la única transmisión del perímetro es de participaciones, no de un bien sujeto a ITPAJD",
        )
    )
    for tax, reason in (
        (
            "ip_itsgf",
            "los hechos no acreditan patrimonio ni participaciones propias del IP/ITSGF: no se "
            "presume un patrimonio cero",
        ),
        (
            "tributos_locales",
            "los hechos no acreditan inmuebles ni actividad sujeta a tributos locales: no se "
            "presume la ausencia de base",
        ),
    ):
        term_list.append(_zero_term(tax, case.person.id, case.exercise, reason))

    gift_request = ports.PortRequest(
        actor=case.person.id,
        exercise=case.exercise,
        facts=(("gift_declared", str(case.gift is not None)),),
    )
    gift_scenario = scen.find(scenarios, "S5")
    if case.gift is None or not case.gift.separable_from_business or case.paid_work_under_sale_or_gift_label:
        gift_reason = (
            "los hechos no declaran una donación separable del negocio: sin acto gratuito no hay "
            "hecho imponible del ISD (G-02)"
        )
        term_list.append(_not_applicable("isd", case.person.id, case.exercise, gift_reason))
    elif not gift_scenario.admissible:
        term_list.append(_zero_term("isd", case.person.id, case.exercise, ", ".join(gift_scenario.rejection)))
    elif isinstance(gift_port, ports.CatalaGiftTaxPort) and (
        case.person.residence != "GA" or case.exercise != 2026
        or gift_port.facts.asset_value_cents not in (None, case.gift.amount_cents)
        or gift_port.facts.recipient_is_physical_person is False
        or gift_port.facts.recipient_is_legal_person is True
    ):
        term_list.append(_zero_term("isd", case.person.id, case.exercise,
                                    "importe, donatario o territorio incompatibles con la donación gallega de 2026"))
    else:
        gift_result = gift_port.gift_tax(gift_request)
        term_list.append(gift_result.as_term("isd", case.person.id, case.exercise, "ISD de la donación"))

    # ------------------------------------------------------------------ #
    # Sociedad
    # ------------------------------------------------------------------ #
    company_request = ports.PortRequest(
        actor=case.company.id,
        exercise=case.exercise,
        facts=(
            ("prior_year_net_turnover_cents", str(case.company.prior_year_net_turnover_cents)),
            ("registered_office", case.company.registered_office),
        ),
    )
    if isinstance(company_port, ports.CatalaCompanyTaxPort) and (
        case.company.registered_office != "comun" or case.exercise != 2026
        or (company_port.facts.tax_period_end_date and company_port.facts.tax_period_end_date.year != case.exercise)
        or (case.company.prior_year_net_turnover_cents is not None and
            company_port.facts.net_turnover_previous_period_cents not in (None, case.company.prior_year_net_turnover_cents))
    ):
        company_result = ports.PortResult(states.State.UNAVAILABLE,
                                          reason="territorio, período o cifra de negocios incompatibles con el IS del caso")
    else:
        company_result = company_port.company_tax(company_request)
    company_term = company_result.as_term(
        "impuesto_sociedades", case.company.id, case.exercise, "cuota líquida ordinaria del IS"
    )
    term_list.append(company_term)
    for item in company_result.determinations:
        if (item.name == "impuesto_sociedades.cuota_diferencial" and item.amount_cents is not None
                and company_term.amount_cents is not None):
            flow_list.append(states.Flow(
                case.company.id, case.exercise, "pago_a_cuenta", company_term.amount_cents - item.amount_cents,
                detail="retenciones, ingresos a cuenta y pagos fraccionados acreditados del IS",
            ))
    for tax, reason in (
        (
            "iva",
            "los hechos no aportan las liquidaciones de IVA de la sociedad: su cifra de negocios no "
            "es la base de un IVA que no se declara",
        ),
        (
            "tributos_locales",
            "los hechos no aportan inmuebles ni actividad de la sociedad sujeta a tributos locales",
        ),
    ):
        term_list.append(_zero_term(tax, case.company.id, case.exercise, reason))

    # ------------------------------------------------------------------ #
    # Escenarios, comparaciones y delta marginal
    # ------------------------------------------------------------------ #
    cash_case = replace(case, collections=None, deferred_price_election=False, deferred_gain_schedule_cents=None)
    combined_terms = tuple(term_list)
    baseline_terms: tuple[states.Term, ...] = ()
    if assessment is not None and (case.compensation is not None or case.discount_rate is not None or case.scheduled_gain):
        try:
            baseline_terms = assess(cash_case.with_compensation(None)).terms
            if case.scheduled_gain:
                # El primer par compara S1 con S1+S2. No mezclar la imputación de S3.
                combined_terms = assess(cash_case).terms + tuple(
                    t for t in term_list if t.exercise == case.exercise and t.tax not in IRPF
                )
        except (irpf.FactsIncomplete, vc.BridgeUnavailable, vc.ScopeError):  # pragma: no cover
            combined_terms = ()

    sale, both = scen.first_pair(case, scenarios)
    work = scen.find(scenarios, "S2")
    deferred_sale = scen.find(scenarios, "S3")
    deferred_work = scen.find(scenarios, "S4")

    comparisons: list[Comparison] = []
    # Primer par: venta directa frente a retribución real + transmisión. El resultado económico solo
    # es equivalente si los hechos lo permiten (misma caja por actor, mismas participaciones y mismo
    # canal); cuando no lo es, se publica la diferencia y no se ordena.
    comparisons.append(
        _compare_scenarios(sale, both, baseline_terms, combined_terms)
    )
    if case.discount_rate is None and not case.scheduled_gain:
        comparisons.append(_compare_scenarios(sale, deferred_sale, baseline_terms, ()))
    else:
        comparisons.append(_sale_comparison(
            case, sale, deferred_sale, baseline_terms, projected_terms, company_term, deferred, assess,
        ))
    # Misma retribución con distinta exigibilidad: el socio y la sociedad no coinciden de ejercicio.
    comparisons.append(_compare_scenarios(work, deferred_work, (), ()))

    marginal: tuple[delta.MarginalPoint, ...] = ()
    if assessment is not None:
        try:
            marginal = delta.marginal(case, increment_cents=increment_cents, assess=assess)
        except (irpf.FactsIncomplete, vc.BridgeUnavailable, vc.ScopeError) as error:  # pragma: no cover
            notes.append(f"delta marginal no calculado: {error}")

    ordering = ordering_for(tuple(term_list), comparisons)

    return Report(
        case=case,
        terms=tuple(term_list),
        flows=tuple(flow_list),
        scenarios=scenarios,
        comparisons=tuple(comparisons),
        marginal=marginal,
        ordering=ordering,
        invariants=tuple(invariants),
        notes=tuple(notes),
        generated_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        commit=vc.repo_commit(),
        limits=LIMITS,
    )


LIMITS: tuple[str, ...] = (
    "ninguna cadena está completa en `validado_aeat`: el informe escribe el estado de cada módulo tal cual",
    "no hay ningún ahorro recomendado ni una `Recommendation`: el informe publica cargas y huecos",
    "la evidencia no cita todavía ningún caso de contraste oficial identificable",
    "el perfil es sintético y genérico; no hay datos de personas ni sociedades reales",
    "la calificación jurídica de los hechos la fija el asesor, no este motor",
    "el total de un actor con un término `unavailable` no es comparable como «el menor»",
)


def _delta_points(
    baseline_terms: tuple[states.Term, ...], candidate_terms: tuple[states.Term, ...]
) -> tuple[delta.DeltaPoint, ...]:
    """Diferencia por término entre dos conjuntos de términos del mismo actor y ejercicio."""
    base = {(t.tax, t.actor, t.exercise): t for t in baseline_terms}
    cand = {(t.tax, t.actor, t.exercise): t for t in candidate_terms}
    points: list[delta.DeltaPoint] = []
    for key in sorted(set(base) | set(cand)):
        tax, actor, exercise = key
        b, c = base.get(key), cand.get(key)
        state = states.State.DETERMINED
        note = ""
        if b is None or c is None or b.state is states.State.UNAVAILABLE or c.state is states.State.UNAVAILABLE:
            state = states.State.UNAVAILABLE
            missing = "baseline" if b is None else ("candidato" if c is None else "término sin cifra")
            note = f"sin cifra en {missing}"
        elif b.state is states.State.NOT_APPLICABLE or c.state is states.State.NOT_APPLICABLE:
            state = states.State.UNAVAILABLE
            side = "baseline" if b.state is states.State.NOT_APPLICABLE else "candidato"
            note = f"el impuesto no existe en el perímetro del {side}: no hay delta comparable"
        elif b.state is states.State.CONDITIONAL or c.state is states.State.CONDITIONAL:
            state = states.State.CONDITIONAL
            note = "condición pendiente en uno de los dos lados"
        points.append(
            delta.DeltaPoint(
                tax=tax,
                actor=actor,
                exercise=exercise,
                baseline_cents=b.amount_cents if b else None,
                candidate_cents=c.amount_cents if c else None,
                state=state,
                note=note,
            )
        )
    return tuple(points)


def _sale_comparison(
    case: Case, sale: scen.Scenario, deferred_sale: scen.Scenario,
    baseline: tuple[states.Term, ...], projected: tuple[states.Term, ...],
    company: states.Term, condition: irpf.Imputation | None, assess,
) -> Comparison:
    """S1 y S3 excluyen el trabajo de S2. El IS declarado del ejercicio es común a ambos."""
    candidate: tuple[states.Term, ...] = ()
    plan = case.collections
    ready = (
        sale.admissible and deferred_sale.admissible and sale.signature.same_result_as(deferred_sale.signature)
        and condition is not None and condition.imputed_tax_year == case.exercise and plan is not None
        and (not condition.deferral_exceeds_one_year or case.deferred_price_election is False or case.scheduled_gain)
        and all(day.year >= case.exercise and type(cents) is int and cents > 0 for day, cents in plan.instalments)
    )
    expected = {("impuesto_sociedades", case.company.id, case.exercise)}
    if ready:
        years = {case.exercise}
        try:
            if case.scheduled_gain:
                years.update(day.year for day, _ in plan.instalments)
                candidate = assess(case.with_compensation(None)).terms + projected
                # El contrafactual al contado no tiene transmisión en años posteriores.
                for year in sorted(years - {case.exercise}):
                    empty = _projection(case, year)
                    baseline += assess(replace(empty, transmission=None, collections=None,
                                               deferred_price_election=False, deferred_gain_schedule_cents=None)).terms
            else:
                candidate = baseline
        except (irpf.FactsIncomplete, vc.BridgeUnavailable, vc.ScopeError):
            ready = False
        expected.update((tax, case.person.id, year) for year in years for tax in IRPF)
    baseline += (company,)
    candidate += (company,)
    for terms in (baseline, candidate):
        keys = {(t.tax, t.actor, t.exercise) for t in terms}
        if keys != expected or len(keys) != len(terms) or any(t.state is not states.State.DETERMINED for t in terms):
            ready = False
    if not ready or case.discount_rate is None:
        return _compare_scenarios(sale, deferred_sale, baseline, candidate, missing_sale_terms=not ready)
    factor = 1 + Fraction(Decimal(str(case.discount_rate)))

    def present_value(scenario: scen.Scenario, terms: tuple[states.Term, ...]) -> int:
        # La huella solo distingue ejercicios. Caja y cuotas se valoran al año de origen,
        # sin un segundo descuento de retenciones ni redondeo por flujo.
        receipts = sum(cents / factor ** (year - case.exercise) for _, year, cents in scenario.signature.cash)
        taxes = sum(t.amount_cents / factor ** (t.exercise - case.exercise) for t in terms)
        return round(receipts - taxes)

    van = delta.DeltaPoint(
        "van", f"{case.person.id} + {case.company.id}", case.exercise,
        present_value(sale, baseline), present_value(deferred_sale, candidate), states.State.DETERMINED,
        f"VAN de cobros menos IRPF e IS común, sin S2, al tipo anual declarado {case.discount_rate}",
    )
    return _compare_scenarios(sale, deferred_sale, baseline, candidate, van=van)


def _compare_scenarios(
    baseline: scen.Scenario,
    candidate: scen.Scenario,
    baseline_terms: tuple[states.Term, ...],
    candidate_terms: tuple[states.Term, ...],
    *,
    van: delta.DeltaPoint | None = None,
    missing_sale_terms: bool = False,
) -> Comparison:
    reasons: list[str] = []
    if not baseline.admissible or not candidate.admissible:
        reasons.append(
            "el escenario no es admisible con estos hechos: "
            + "; ".join(baseline.rejection + candidate.rejection)
        )
    equivalent = baseline.signature.same_result_as(candidate.signature)
    differences = baseline.signature.differences_from(candidate.signature) if not equivalent else ()
    timing = baseline.signature.timing_differences(candidate.signature)
    if not equivalent:
        reasons.append(
            "resultado económico distinto: se publica la diferencia, no se ordena"
        )
    if missing_sale_terms:
        reasons.append("G-09: faltan hechos o cuotas determinadas de S1 y S3 para calcular el VAN")
    elif timing and van is None:
        reasons.append(
            "mismo resultado con distinto reparto temporal y sin coste de caja declarado (G-09)"
        )
    points = _delta_points(baseline_terms, candidate_terms)
    if van is not None:
        points += (van,)
    if any(p.state is states.State.UNAVAILABLE for p in points):
        reasons.append("hay términos sin cifra en la comparación (G-01, G-02 o G-04)")
    return Comparison(
        baseline=baseline.id,
        candidate=candidate.id,
        equivalent=equivalent,
        differences=differences,
        timing_differences=timing,
        points=points,
        reasons=tuple(reasons),
    )


def ordering_for(terms: tuple[states.Term, ...], comparisons: list[Comparison]) -> Ordering:
    """El orden solo procede con todos los términos determinados y comparaciones cerradas."""
    reasons: list[str] = []
    for term in terms:
        if term.state is states.State.UNAVAILABLE:
            reasons.append(
                f"{term.tax} de {term.actor} en {term.exercise} está `unavailable`: "
                + (term.reason or "sin motivo")
            )
        elif term.state is states.State.CONDITIONAL:
            reasons.append(
                f"{term.tax} de {term.actor} en {term.exercise} es `conditional`: {term.condition}"
            )
    for comparison in comparisons:
        if comparison.reasons:
            reasons.append(f"{comparison.baseline} frente a {comparison.candidate}: " + "; ".join(comparison.reasons))
    unique = tuple(dict.fromkeys(reasons))
    return Ordering(allowed=not unique, reasons=unique, best=None)


# --------------------------------------------------------------------------- #
# Validación
# --------------------------------------------------------------------------- #


@dataclass
class ReportCheck:
    errors: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def validate(report: Report) -> ReportCheck:
    """Reglas de publicación que el informe tiene que cumplir (no son reglas de impuesto)."""
    check = ReportCheck()

    # 1. Términos: estado, importe y evidencia (el dataclass ya lo impide; se repite por contrato).
    for term in report.terms:
        if term.state is not states.State.DETERMINED and term.amount_cents is not None:
            check.errors.append(
                f"{term.tax}/{term.actor}/{term.exercise}: `{term.state.value}` con importe"
            )
        if term.state is states.State.DETERMINED and not term.evidence:
            check.errors.append(f"{term.tax}/{term.actor}/{term.exercise}: `determined` sin evidencia")

    # 1.bis. Clave única: un impuesto de un actor en un ejercicio se publica una sola vez. Dos
    # términos con la misma clave son un doble cómputo silencioso, no una suma.
    seen: dict[tuple[str, str, int], int] = {}
    for term in report.terms:
        key = (term.tax, term.actor, term.exercise)
        seen[key] = seen.get(key, 0) + 1
    for (tax, actor, exercise), count in sorted(seen.items()):
        if count > 1:
            check.errors.append(
                f"{tax}/{actor}/{exercise}: {count} términos con la misma clave (doble cómputo)"
            )

    # 2. Doble cómputo: retención y IVA recuperable no son carga.
    for flow in report.flows:
        if flow.concept in states.Flow.NON_BURDEN_CONCEPTS and flow.counted_in_burden:
            check.errors.append(
                f"{flow.concept} de {flow.actor} en {flow.exercise}: un flujo no se suma a la carga"
            )
        if any(
            t.tax == flow.concept and t.actor == flow.actor and t.exercise == flow.exercise
            for t in report.terms
        ):
            check.errors.append(
                f"{flow.concept} de {flow.actor} aparece a la vez como flujo y como término"
            )

    # 3. Un total no se ordena si está incompleto.
    if report.ordering.allowed:
        incomplete = [
            t
            for t in report.terms
            if t.state not in (states.State.DETERMINED, states.State.NOT_APPLICABLE)
        ]
        if incomplete:
            check.errors.append("se ordena un total con términos no determinados")
        for comparison in report.comparisons:
            if comparison.reasons or not comparison.equivalent:
                check.errors.append(
                    f"se ordena con la comparación {comparison.baseline}/{comparison.candidate} abierta"
                )

    # 4. Perímetro completo por **par (actor, ejercicio)**: un impuesto que falte se publica como
    #    `unavailable` o `not_applicable`, no se omite; y el perímetro de un ejercicio no se
    #    acredita con los términos de otro.
    for actor, exercise, required in _perimeter(report):
        present = {t.tax for t in report.terms if t.actor == actor and t.exercise == exercise}
        missing = sorted(set(required) - present)
        if missing:
            check.errors.append(
                f"{actor} en {exercise}: faltan términos del perímetro ({', '.join(missing)})"
            )

    # 5. Evidencia `catala` completa y sin rebajar la cobertura.
    sources = [(f"{t.tax}/{t.actor}/{t.exercise}", t.evidence) for t in report.terms]
    sources.extend((scenario.id, scenario.evidence) for scenario in report.scenarios)
    entries = coverage.load()
    for source, items in sources:
        for evidence in items:
            if evidence.kind != "catala":
                continue
            for name, value in (
                ("module", evidence.module),
                ("scope", evidence.scope),
                ("output", evidence.output),
                ("coverage_state", evidence.coverage_state),
                ("backend", evidence.backend),
            ):
                if not value:
                    check.errors.append(f"{source}: evidencia catala sin {name}")
            declared = coverage.state_of(evidence.module, entries) if evidence.module.startswith("src/") else None
            if declared is None:
                check.errors.append(
                    f"{source}: la evidencia cita `{evidence.module}`, "
                    "que no está en docs/COVERAGE.md"
                )
            elif declared != evidence.coverage_state:
                check.errors.append(
                    f"{source}: la evidencia declara "
                    f"`{evidence.coverage_state}` y docs/COVERAGE.md dice `{declared}`"
                )
            if evidence.module_sha256:
                actual = vc.module_sha256(_module_name(evidence.module))
                if actual and actual != evidence.module_sha256:
                    check.errors.append(
                        f"{source}: el sha256 de `{evidence.module}` no "
                        "coincide con el fichero (procedencia falsa)"
                    )
            elif evidence.kind == "catala":
                check.errors.append(
                    f"{source}: evidencia `catala` sin sha256 del módulo"
                )

    # 6. Delta: la diferencia se publica con su signo y tiene que ser la resta de sus dos bases.
    #    Un delta negativo no es un error de la ruta —una regla puede hacer caer la cuota—, pero
    #    tiene que ir nombrado como anomalía en vez de desaparecer.
    for point in report.marginal:
        for item in point.points:
            if item.state is states.State.DETERMINED:
                if item.delta_cents is None:
                    check.errors.append(
                        f"delta determinado sin diferencia en {item.tax} de {item.actor}"
                    )
                elif item.delta_cents != (item.candidate_cents or 0) - (item.baseline_cents or 0):
                    check.errors.append(
                        f"delta incoherente en {item.tax} de {item.actor}: no es candidato − base"
                    )
                elif item.delta_cents < 0 and not item.note.strip():
                    check.errors.append(
                        f"delta negativo en {item.tax} de {item.actor} sin anomalía declarada"
                    )

    # 7. Huecos: cada término `unavailable` nombra por qué falta y cada `not_applicable` el hecho
    #    del perímetro que lo excluye.
    for term in report.terms:
        if term.state is states.State.UNAVAILABLE and not (term.reason or term.blocked_by):
            check.errors.append(f"{term.tax}/{term.actor}/{term.exercise}: hueco sin motivo ni ticket")
        if term.state is states.State.NOT_APPLICABLE and not term.evidence:
            check.errors.append(
                f"{term.tax}/{term.actor}/{term.exercise}: `not_applicable` sin el hecho que lo excluye"
            )

    # 8. Presupuesto de supuestos: cada término que no es una cifra validada tiene que figurar en él,
    #    y `fully_validated_aeat` no puede ser verdadero con un hueco, una condición o un módulo que
    #    no esté en `validado_aeat`. El presupuesto se deriva, así que esto detecta un constructor o
    #    un cambio de `term_assumptions` que deje de recoger un bloqueo.
    matrix = trust.load_coverage_states()
    budget = report.trust_budget(coverage=matrix)
    blocked_keys = {(a.tax, a.actor, a.exercise) for a in budget.blocking()}
    for term in report.terms:
        needs_block = term.state in (states.State.UNAVAILABLE, states.State.CONDITIONAL) or any(
            e.kind == "catala" and e.coverage_state != trust.VALIDATED_STATE for e in term.evidence
        )
        if needs_block and (term.tax, term.actor, term.exercise) not in blocked_keys:
            check.errors.append(
                f"{term.tax}/{term.actor}/{term.exercise}: el término bloquea `validado_aeat` y el "
                "presupuesto de supuestos no lo recoge"
            )
    if budget.fully_validated_aeat and any(
        t.state in (states.State.UNAVAILABLE, states.State.CONDITIONAL) for t in report.terms
    ):
        check.errors.append("`fully_validated_aeat` verdadero con términos `unavailable` o `conditional`")

    return check


def _module_name(module_path: str) -> str:
    """Nombre del `> Module` a partir de su ruta, para recalcular su sha256."""
    for name, path in vc.module_index().items():
        if str(path.relative_to(vc.REPO_ROOT)) == module_path:
            return name
    return ""


def _perimeter(report: Report) -> list[tuple[str, int, tuple[str, ...]]]:
    """Perímetro exigido a cada par (actor, ejercicio).

    No se deduce de los términos publicados: los pares que **los hechos mandan** —la persona y la
    sociedad del caso en `case.exercise`— se exigen siempre, y además el perímetro completo de cada
    par extra que el informe publique. Si un constructor se olvida de la sociedad, o del ejercicio,
    `validate` lo dice en vez de darlo por bueno por vacuidad.
    """
    person = report.case.person.id
    company = report.case.company.id
    pairs: list[tuple[str, int]] = [
        (person, report.case.exercise),
        (company, report.case.exercise),
    ]
    for pair in report.actor_exercise_pairs():
        if pair not in pairs:
            pairs.append(pair)
    out: list[tuple[str, int, tuple[str, ...]]] = []
    for actor, exercise in pairs:
        taxes = PERSON_TAXES if actor == person else COMPANY_TAXES
        out.append((actor, exercise, taxes))
    return out


def coverage_snapshot() -> dict[str, str | None]:
    """Estado de los módulos que la ruta cita, para publicarlo junto al informe."""
    entries = coverage.load()
    out: dict[str, str | None] = {}
    for module in (
        "src/lirpf/2026/capital_gains_rules.catala_en.md",
        "src/lirpf/2026/exemptions_and_accrual.catala_en.md",
        "src/lirpf/2026/state_gross_tax.catala_en.md",
        "src/lirpf/2026/state_deductions.catala_en.md",
        "src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md",
        "src/ccaa/2026/galicia/galicia_scale.catala_en.md",
        "src/ccaa/2026/galicia/galicia_minimum.catala_en.md",
        "src/ccaa/2026/galicia/galicia_tax_liability.catala_en.md",
        "src/lis/2026/lis_taxable_base.catala_en.md",
    ):
        out[module] = coverage.state_of(module, entries)
    for name in (
        "Lis_tax_rate", "Lis_gross_tax", "Lis_net_tax", "Galicia_isd_ordinary_liquidation",
        pazos.SURCHARGE, pazos.INTEREST, pazos.CORPORATE, pazos.INCOME, pazos.CONTRIBUTION,
        pazos.DIVIDEND, "Lsc_interim_dividend", "Lsc_legal_reserve", "Lsc_own_shares",
        "Lsc_losses_and_dissolution",
    ):
        path = vc.relative_module_path(name)
        out[path] = coverage.state_of(path, entries)
    return out
