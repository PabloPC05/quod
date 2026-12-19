"""Delta marginal de la carga del socio, por actor, ejercicio e impuesto.

El número útil del caso no es «la cuota de un ejercicio» sino **cuánto sube la cuota por la última
unidad de renta**, y ese número no se escribe: se obtiene re-ejecutando la misma cadena de Catala con
el hecho incrementado. Aquí no hay una derivada analítica ni una tabla de tipos: hay dos ejecuciones
del *scope* y una resta.

Consecuencias que el módulo respeta:

- **No se suma la retención.** El término es la cuota líquida; la retención es un flujo que ya está
  dentro del cálculo (art. 99 LIRPF) y no se añade.
- **No se usa un tipo fijo.** El incremento puede caer en un tramo distinto de la escala estatal y de
  la gallega, y el mínimo personal se reparte entre la base general y la del ahorro; todo eso lo
  decide el *scope*, no este fichero.
- **Si un término no está determinado, no hay tasa.** Un delta que dependa de un término
  `unavailable` se publica sin tasa y con su motivo.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction

import vertical_irpf as irpf
import vertical_states as states
from vertical_facts import Case


@dataclass(frozen=True)
class DeltaPoint:
    """Cuota antes y después del incremento, con su diferencia."""

    tax: str
    actor: str
    exercise: int
    baseline_cents: int | None
    candidate_cents: int | None
    state: states.State
    note: str = ""

    @property
    def delta_cents(self) -> int | None:
        if self.baseline_cents is None or self.candidate_cents is None:
            return None
        return self.candidate_cents - self.baseline_cents

    def as_json(self) -> dict[str, object]:
        return {
            "tax": self.tax,
            "actor": self.actor,
            "exercise": self.exercise,
            "state": self.state.value,
            "baseline_cents": self.baseline_cents,
            "candidate_cents": self.candidate_cents,
            "delta_cents": self.delta_cents,
            "note": self.note,
        }


@dataclass(frozen=True)
class MarginalPoint:
    """Δcuota por Δrenta de un componente, en un ejercicio."""

    component: str
    increment_cents: int
    points: tuple[DeltaPoint, ...]
    notes: tuple[str, ...] = ()

    def rate(self, tax: str) -> Fraction | None:
        """Δcuota / Δrenta exacto, o `None` si el término no está determinado."""
        for point in self.points:
            if point.tax != tax:
                continue
            delta = point.delta_cents
            if point.state is not states.State.DETERMINED or delta is None:
                return None
            return Fraction(delta, self.increment_cents)
        return None

    def total_rate(self) -> Fraction | None:
        """Δcuota del IRPF del socio (estatal + autonómico) por Δrenta."""
        parts = [self.rate("irpf_estatal"), self.rate("irpf_autonomico")]
        if any(part is None for part in parts):
            return None
        return sum(parts, Fraction(0))

    def as_json(self) -> dict[str, object]:
        return {
            "component": self.component,
            "increment_cents": self.increment_cents,
            "points": [p.as_json() for p in self.points],
            "notes": list(self.notes),
            "rate_estatal": _rate_text(self.rate("irpf_estatal")),
            "rate_autonomico": _rate_text(self.rate("irpf_autonomico")),
            "rate_total": _rate_text(self.total_rate()),
        }


def _rate_text(rate: Fraction | None) -> str | None:
    if rate is None:
        return None
    return f"{float(rate):.6f}"


# --------------------------------------------------------------------------- #
# Variantes del caso (solo añaden un hecho; no cambian la calificación)
# --------------------------------------------------------------------------- #


def with_general_increment(case: Case, cents: int) -> Case:
    """Añade renta general al mismo hecho (mismo contrato, misma exigibilidad).

    Hay dos canales y la magnitud que entra al cálculo fiscal no es la misma:

    - **Nómina / administrador** (`laboral`, `administrador`): el IRPF parte del bruto del trabajo
      (`gross_cents`), así que basta incrementarlo.
    - **Factura** (renta de actividad, arts. 27-32 LIRPF): el IRPF parte de la renta **neta**
      declarada (`business_income_cents`) y no de los ingresos íntegros. Incrementar solo el bruto
      deja la base intacta y daría un marginal artificial del 0 %. El ingreso adicional se factura
      sin gasto deducible adicional, de modo que sube igual el bruto (los ingresos íntegros sobre
      los que se calcula la retención del art. 95.1 RIRPF) y la renta neta.
    """
    compensation = case.compensation
    if compensation is None or compensation.gross_cents is None:
        raise ValueError(
            "no hay hecho de trabajo: un incremento de renta general sin hecho no es un escenario"
        )
    if case.professional_activity_applicable:
        if case.business_income_cents is None:
            raise ValueError(
                "canal factura sin renta neta declarada (arts. 27-32 LIRPF): no hay base sobre la "
                "que incrementar la renta de actividad y no se asume cero"
            )
        return replace(
            case,
            compensation=replace(compensation, gross_cents=compensation.gross_cents + cents),
            business_income_cents=case.business_income_cents + cents,
        )
    return replace(
        case,
        compensation=replace(compensation, gross_cents=compensation.gross_cents + cents),
    )


def with_savings_increment(case: Case, cents: int) -> Case:
    """Añade rendimiento del capital mobiliario (intereses), que va a la base del ahorro."""
    return replace(case, movable_capital_income_cents=case.movable_capital_income_cents + cents)


COMPONENTS = ("general_income", "savings_income")


def marginal(
    case: Case,
    increment_cents: int = 100_000,
    components: tuple[str, ...] = COMPONENTS,
    *,
    assess=irpf.assess,
) -> tuple[MarginalPoint, ...]:
    """Δcuota por un incremento de renta, con la cadena real ejecutada dos veces por componente."""
    baseline = assess(case)
    base_by_tax = {t.tax: t.amount_cents for t in baseline.terms}

    out: list[MarginalPoint] = []
    for component in components:
        if component == "general_income":
            try:
                candidate_case = with_general_increment(case, increment_cents)
            except ValueError as error:
                out.append(
                    MarginalPoint(
                        component=component,
                        increment_cents=increment_cents,
                        points=tuple(
                            DeltaPoint(tax, case.person.id, case.exercise, base_by_tax.get(tax), None, states.State.UNAVAILABLE, str(error))
                            for tax in ("irpf_estatal", "irpf_autonomico")
                        ),
                        notes=(str(error),),
                    )
                )
                continue
        elif component == "savings_income":
            candidate_case = with_savings_increment(case, increment_cents)
        else:
            raise ValueError(f"componente desconocido: {component}")

        candidate = assess(candidate_case)
        cand_by_tax = {t.tax: t.amount_cents for t in candidate.terms}
        points = tuple(
            _delta_point(
                tax=tax,
                actor=case.person.id,
                exercise=case.exercise,
                baseline_cents=base_by_tax.get(tax),
                candidate_cents=cand_by_tax.get(tax),
            )
            for tax in ("irpf_estatal", "irpf_autonomico")
        )
        anomalies = tuple(
            f"{point.tax} cae {abs(point.delta_cents or 0) / 100:.2f} al subir la renta: se publica "
            "con su signo, sin suponer que un delta es siempre positivo"
            for point in points
            if point.state is states.State.DETERMINED and (point.delta_cents or 0) < 0
        )
        out.append(
            MarginalPoint(
                component=component,
                increment_cents=increment_cents,
                points=points,
                notes=(
                    "Δcuota calculado con dos ejecuciones de la misma cadena; no es un tipo fijo",
                    "la retención no se suma: minora la cuota diferencial y ya está en la cuota líquida",
                )
                + anomalies,
            )
        )
    return tuple(out)


def _delta_point(
    *,
    tax: str,
    actor: str,
    exercise: int,
    baseline_cents: int | None,
    candidate_cents: int | None,
) -> DeltaPoint:
    """Punto con su diferencia y su signo; un descenso se nombra, no se recorta a cero."""
    base_note = (
        "cuota líquida estatal con y sin el incremento"
        if tax == "irpf_estatal"
        else "cuota líquida autonómica gallega con y sin el incremento"
    )
    if baseline_cents is None or candidate_cents is None:
        return DeltaPoint(
            tax=tax,
            actor=actor,
            exercise=exercise,
            baseline_cents=baseline_cents,
            candidate_cents=candidate_cents,
            state=states.State.UNAVAILABLE,
            note=f"{base_note}: falta una de las dos cifras, así que no hay tasa",
        )
    delta = candidate_cents - baseline_cents
    note = base_note
    if delta < 0:
        note += f"; anomalía: la cuota cae {abs(delta) / 100:.2f} con más renta y se publica así"
    return DeltaPoint(
        tax=tax,
        actor=actor,
        exercise=exercise,
        baseline_cents=baseline_cents,
        candidate_cents=candidate_cents,
        state=states.State.DETERMINED,
        note=note,
    )
