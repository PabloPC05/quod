"""Detector de tipos marginales efectivos anómalos y de precipicios de umbral (Oleada 7, `docs/PLAN.md`).

Una palanca que baja el IRPF puede estar subiendo la carga total, y un contribuyente que gana un euro
más puede acabar con menos renta neta. Ninguna de las dos cosas se ve en una cuota, solo en su
**derivada discreta**: cuánto sube la carga total por la última unidad de renta. Este módulo la mide
re-ejecutando el evaluador (la misma cadena de Catala, dos veces por tramo) y no con un tipo escrito a
mano, igual que `vertical_delta.py`; la diferencia es que aquí se barre una ventana entera (por
defecto ±2.000 €) en vez de un único incremento, y que la magnitud es la **carga total** (todos los
impuestos y cotizaciones que devuelva el evaluador), no el IRPF aislado.

Contrato del evaluador: ``evaluate_at_income(income_cents) -> Mapping[total_burden.Tax, int]``, la
carga de cada impuesto en céntimos para esa renta. Con un solo impuesto mide el IRPF aislado; con
IRPF + RETA + IP/ITSGF, la carga total; con ``bridge.py`` o con ``vertical_irpf.assess`` detrás,
mide la cadena real. El módulo no sabe de impuestos: suma lo que recibe y exige que cada evaluación
devuelva los **mismos** impuestos (un impuesto que aparece y desaparece no se interpreta como cero).

Reglas que el módulo hace cumplir:

1. **Céntimos enteros y tasas exactas.** Rentas y cuotas son ``int`` de céntimos; todo tipo es un
   ``fractions.Fraction`` y nunca pasa por un ``float``. Los umbrales se rechazan si son ``float``.
2. **La clasificación es a escala de la rejilla.** Cada tramo entre dos puntos consecutivos
   (``step_cents``) se clasifica por su tipo efectivo ``Δcarga / Δrenta``: ``normal`` hasta
   ``anomaly_threshold`` (60 %), ``anomalous`` por encima, ``cliff`` desde ``cliff_threshold``
   (100 %: ganar más deja menos renta neta). Un salto de tramo de cotización que cuesta 72 € en un
   tramo de 100 € es ``anomalous``; la pérdida súbita de una reducción de 1.200 € es ``cliff``.
3. **Bisección discreta en céntimos.** En todo tramo no normal se bisecciona hasta la celda de un
   céntimo para localizar el umbral exacto. Si la celda final salta al menos ``min_jump_cents``, hay
   una discontinuidad en ese céntimo: ``jump_threshold_income_cents`` es **el último céntimo de renta
   antes del salto** (el ``u`` de los umbrales de frontera de Quod; ``u + 1`` ya lo paga). Si no hay
   salto, el tramo es una pendiente continua y no se inventa un umbral.
4. **Una discontinuidad dominante por tramo.** La bisección sigue la mitad con más variación de
   carga; es exacta cuando el salto domina lo que la parte continua aporta entre mitades (un
   precipicio o un salto de tramo lo hacen de sobra). Dos saltos en un mismo tramo de la rejilla
   exigen un ``step_cents`` menor para verlos por separado.
5. **Sin cifras inventadas.** El adaptador vertical (`analyze_vertical_case`) devuelve un
   ``MarginalUnavailable`` —sin una sola cifra— si la cadena no puede ejecutarse (residencia no
   cableada, hechos que faltan, término no determinado); jamás una cuota gallega para quien no
   reside en Galicia.

Salida: modelos inmutables que se serializan de forma determinista (``as_json`` → ``dict``,
``to_json`` → texto con claves ordenadas). Un tipo se publica como texto exacto (``"3/4"``) y como
decimal de seis cifras calculado con enteros; no hay ``float`` en el documento.

Solo usa la biblioteca estándar, ``total_burden`` (vocabulario de impuestos) y, para el adaptador, la
ruta vertical (`vertical_delta.with_general_increment` / `with_savings_increment`, `vertical_irpf`).
"""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from fractions import Fraction

import total_burden as tb
import vertical_delta as vdelta
import vertical_irpf as irpf
import vertical_states as states
from vertical_facts import Case

SCHEMA_ID = "quod.marginal_analysis/1"

NORMAL = "normal"
ANOMALOUS = "anomalous"
CLIFF = "cliff"
SEVERITIES = (NORMAL, ANOMALOUS, CLIFF)

DEFAULT_WINDOW_CENTS = 200_000  # ±2.000 €
DEFAULT_STEP_CENTS = 10_000  # 100 €
DEFAULT_ANOMALY_THRESHOLD = Fraction(60, 100)
DEFAULT_CLIFF_THRESHOLD = Fraction(100, 100)
# Un salto menor es redondeo de la cuota en un céntimo de renta, no un precipicio. Con cada
# impuesto redondeado por separado, la pendiente continua aporta como mucho unos céntimos.
DEFAULT_MIN_JUMP_CENTS = 100  # 1 €
_ROUNDING_NOISE_CENTS = 1

MAX_GRID_POINTS = 100_000

# Un tipo efectivo por impuesto: la fracción exacta de ``delta_by_tax / delta_income``.
Evaluator = Callable[[int], Mapping[tb.Tax, int]]


# --------------------------------------------------------------------------- #
# Formato (sin float)
# --------------------------------------------------------------------------- #


def _decimal_text(value: Fraction, places: int = 6) -> str:
    """Decimal de ``places`` cifras con aritmética entera (redondeo al par, determinista)."""
    scale = 10**places
    scaled = round(value * scale)
    sign = "-" if scaled < 0 else ""
    whole, frac = divmod(abs(scaled), scale)
    return f"{sign}{whole}.{frac:0{places}d}"


def _rate_json(value: Fraction | None) -> dict[str, str] | None:
    if value is None:
        return None
    return {"exact": str(value), "decimal": _decimal_text(value)}


def _eur(cents: int) -> str:
    """Importe en euros con formato español (``22.000,00 €``)."""
    sign = "-" if cents < 0 else ""
    euros, rest = divmod(abs(cents), 100)
    return f"{sign}{euros:,}".replace(",", ".") + f",{rest:02d} €"


def _dumps(document: Mapping[str, object], indent: int | None) -> str:
    return json.dumps(document, sort_keys=True, ensure_ascii=False, indent=indent)


# --------------------------------------------------------------------------- #
# Validación de parámetros y de lo que devuelve el evaluador
# --------------------------------------------------------------------------- #


def _cents(name: str, value: object, *, minimum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} debe ser un entero de céntimos, no {type(value).__name__}")
    if value < minimum:
        raise ValueError(f"{name} debe ser >= {minimum}: {value}")
    return value


def _threshold(name: str, value: object) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(
            f"{name} debe ser un Fraction (o un entero): un float arrastra error binario en el umbral"
        )
    return Fraction(value)


def _thresholds(anomaly: object, cliff: object) -> tuple[Fraction, Fraction]:
    low = _threshold("anomaly_threshold", anomaly)
    high = _threshold("cliff_threshold", cliff)
    if low < 0 or high <= low:
        raise ValueError(
            f"hace falta 0 <= anomaly_threshold < cliff_threshold (recibidos {low} y {high})"
        )
    return low, high


def classify(rate: Fraction, anomaly_threshold: Fraction, cliff_threshold: Fraction) -> str:
    """``cliff`` desde el umbral de precipicio, ``anomalous`` por encima del anómalo, si no ``normal``."""
    if rate >= cliff_threshold:
        return CLIFF
    if rate > anomaly_threshold:
        return ANOMALOUS
    return NORMAL


class _Profile:
    """Evaluador con caché y validación: cada renta se evalúa una sola vez."""

    def __init__(self, evaluate: Evaluator) -> None:
        if not callable(evaluate):
            raise TypeError("evaluate_at_income debe ser invocable")
        self._evaluate = evaluate
        self._cache: dict[int, dict[str, int]] = {}
        self._keys: tuple[str, ...] | None = None

    @property
    def evaluations(self) -> int:
        return len(self._cache)

    def at(self, income_cents: int) -> dict[str, int]:
        cached = self._cache.get(income_cents)
        if cached is not None:
            return cached
        raw = self._evaluate(income_cents)
        if not isinstance(raw, Mapping) or not raw:
            raise ValueError(
                f"evaluate_at_income({income_cents}) debe devolver un Mapping[Tax, int] no vacío"
            )
        burden: dict[str, int] = {}
        for tax, amount in raw.items():
            key = tb.Tax(tax).value  # acepta Tax o su valor en texto; el resto lanza ValueError
            if isinstance(amount, bool) or not isinstance(amount, int):
                raise TypeError(
                    f"evaluate_at_income({income_cents})[{key}] debe ser un entero de céntimos, "
                    f"no {type(amount).__name__}"
                )
            if key in burden:
                raise ValueError(f"impuesto repetido en la evaluación: {key}")
            burden[key] = amount
        keys = tuple(sorted(burden))
        if self._keys is None:
            self._keys = keys
        elif keys != self._keys:
            raise ValueError(
                f"evaluate_at_income({income_cents}) devuelve los impuestos {list(keys)} y antes "
                f"{list(self._keys)}: un impuesto que aparece o desaparece no se interpreta como cero"
            )
        self._cache[income_cents] = {key: burden[key] for key in keys}
        return self._cache[income_cents]

    def total(self, income_cents: int) -> int:
        return sum(self.at(income_cents).values())

    def delta_by_tax(self, start: int, end: int) -> dict[str, int]:
        a, b = self.at(start), self.at(end)
        return {key: b[key] - a[key] for key in a}


# --------------------------------------------------------------------------- #
# Modelos de salida
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class MarginalSegment:
    """Tramo entre dos rentas consecutivas de la rejilla, con su tipo efectivo exacto."""

    start_income_cents: int
    end_income_cents: int
    delta_income_cents: int
    delta_total_cents: int
    delta_by_tax_cents: dict[str, int] = field(hash=False)
    effective_rate: Fraction
    severity: str
    # Discontinuidad localizada por bisección dentro del tramo (ver reglas 3 y 4 del módulo).
    jump_threshold_income_cents: int | None = None
    jump_cents: int | None = None

    def __post_init__(self) -> None:
        if self.severity not in SEVERITIES:
            raise ValueError(f"severidad desconocida: {self.severity!r}")
        if self.delta_income_cents <= 0:
            raise ValueError("un tramo necesita una variación de renta positiva")
        if (self.jump_threshold_income_cents is None) != (self.jump_cents is None):
            raise ValueError("el umbral del salto y su importe se declaran juntos")
        object.__setattr__(self, "delta_by_tax_cents", dict(sorted(self.delta_by_tax_cents.items())))

    def rate_by_tax(self) -> dict[str, Fraction]:
        """Tipo efectivo de cada impuesto: puede ser normal en todos y anómalo en la suma."""
        return {
            tax: Fraction(delta, self.delta_income_cents) for tax, delta in self.delta_by_tax_cents.items()
        }

    @property
    def has_discontinuity(self) -> bool:
        return self.jump_threshold_income_cents is not None

    def as_json(self) -> dict[str, object]:
        return {
            "start_income_cents": self.start_income_cents,
            "end_income_cents": self.end_income_cents,
            "delta_income_cents": self.delta_income_cents,
            "delta_total_cents": self.delta_total_cents,
            "delta_by_tax_cents": dict(self.delta_by_tax_cents),
            "effective_rate": _rate_json(self.effective_rate),
            "rate_by_tax": {tax: _rate_json(rate) for tax, rate in self.rate_by_tax().items()},
            "severity": self.severity,
            "jump_threshold_income_cents": self.jump_threshold_income_cents,
            "jump_cents": self.jump_cents,
        }


@dataclass(frozen=True)
class TaxCliff:
    """Precipicio localizado.

    ``kind="jump"``: discontinuidad localizada al céntimo. ``threshold_income_cents`` es el **último**
    céntimo de renta antes del salto y ``first_income_over_cents`` (= umbral + 1) el primero que ya
    paga ``jump_cents`` de más. ``kind="slope"``: el tramo es ≥ 100 % pero continuo (varias
    retiradas solapadas); no hay un céntimo exacto, ``threshold_income_cents`` es el inicio del
    tramo en el que cada euro adicional ya cuesta al menos otro euro, ``first_income_over_cents``
    coincide con él y ``jump_cents`` es `0`: no hay salto que publicar (el coste por euro lo da
    ``effective_rate``). Publicar ahí el Δcarga del tramo entero multiplicaría por el número de
    céntimos del tramo lo que cuesta el primer céntimo.

    ``effective_rate`` es el tipo del tramo de la rejilla donde se detectó. ``direction`` es la posición
    del umbral respecto a la renta base y ``distance_from_base_cents`` su distancia absoluta: el margen
    que queda por arriba (``above``) o lo que habría que reducir la renta para volver por debajo
    (``below``).
    """

    threshold_income_cents: int
    first_income_over_cents: int
    jump_cents: int
    effective_rate: Fraction
    triggering_taxes: tuple[str, ...]
    direction: str
    distance_from_base_cents: int
    kind: str
    recommendation: str

    def __post_init__(self) -> None:
        if self.direction not in ("above", "below"):
            raise ValueError(f"dirección desconocida: {self.direction!r}")
        if self.kind not in ("jump", "slope"):
            raise ValueError(f"tipo de precipicio desconocido: {self.kind!r}")

    @property
    def exact(self) -> bool:
        return self.kind == "jump"

    def as_json(self) -> dict[str, object]:
        return {
            "threshold_income_cents": self.threshold_income_cents,
            "first_income_over_cents": self.first_income_over_cents,
            "jump_cents": self.jump_cents,
            "effective_rate": _rate_json(self.effective_rate),
            "triggering_taxes": list(self.triggering_taxes),
            "direction": self.direction,
            "distance_from_base_cents": self.distance_from_base_cents,
            "kind": self.kind,
            "recommendation": self.recommendation,
        }


@dataclass(frozen=True)
class MarginalWindowSummary:
    """Derivada discreta bilateral exacta alrededor de la renta base (±``window_cents``).

    ``upward_rate`` es ``(C(base + w) − C(base)) / w``, ``downward_rate`` es
    ``(C(base) − C(base − w)) / w`` (``None`` si la base es 0 y no hay nada por debajo) y
    ``central_rate`` es ``(C(base + w) − C(base − w)) / (2w)``. Si la ventana inferior se recorta en
    0, las dos anchuras son distintas y cada tasa se divide por la suya.
    """

    base_income_cents: int
    window_cents: int
    lower_income_cents: int
    upper_income_cents: int
    burden_lower_cents: int
    burden_base_cents: int
    burden_upper_cents: int
    upward_rate: Fraction
    downward_rate: Fraction | None
    central_rate: Fraction
    upward_delta_by_tax_cents: dict[str, int] = field(hash=False)
    downward_delta_by_tax_cents: dict[str, int] = field(hash=False)
    upward_severity: str
    downward_severity: str | None

    def as_json(self) -> dict[str, object]:
        return {
            "base_income_cents": self.base_income_cents,
            "window_cents": self.window_cents,
            "lower_income_cents": self.lower_income_cents,
            "upper_income_cents": self.upper_income_cents,
            "burden_lower_cents": self.burden_lower_cents,
            "burden_base_cents": self.burden_base_cents,
            "burden_upper_cents": self.burden_upper_cents,
            "upward_rate": _rate_json(self.upward_rate),
            "downward_rate": _rate_json(self.downward_rate),
            "central_rate": _rate_json(self.central_rate),
            "upward_delta_by_tax_cents": dict(sorted(self.upward_delta_by_tax_cents.items())),
            "downward_delta_by_tax_cents": dict(sorted(self.downward_delta_by_tax_cents.items())),
            "upward_severity": self.upward_severity,
            "downward_severity": self.downward_severity,
        }


@dataclass(frozen=True)
class MarginalAnalysis:
    """Resultado del barrido: todos los tramos, y de ellos los anómalos y los precipicios.

    ``anomalies`` son los tramos ``anomalous`` (> 60 % y < 100 %) y ``cliffs`` los precipicios
    (``TaxCliff``, uno por tramo ``cliff``); son disjuntos. ``flagged_segments`` es la unión de los
    tramos marcados para quien quiera todo lo que supera el 60 %.
    """

    base_income_cents: int
    window_cents: int
    step_cents: int
    segments: tuple[MarginalSegment, ...]
    anomalies: tuple[MarginalSegment, ...]
    cliffs: tuple[TaxCliff, ...]
    max_effective_rate: Fraction | None
    window_summary: MarginalWindowSummary
    anomaly_threshold: Fraction = DEFAULT_ANOMALY_THRESHOLD
    cliff_threshold: Fraction = DEFAULT_CLIFF_THRESHOLD
    evaluations: int = 0
    notes: tuple[str, ...] = ()
    available: bool = field(default=True, init=False)

    @property
    def flagged_segments(self) -> tuple[MarginalSegment, ...]:
        return tuple(s for s in self.segments if s.severity != NORMAL)

    def as_json(self) -> dict[str, object]:
        return {
            "schema": SCHEMA_ID,
            "state": "available",
            "base_income_cents": self.base_income_cents,
            "window_cents": self.window_cents,
            "step_cents": self.step_cents,
            "anomaly_threshold": _rate_json(self.anomaly_threshold),
            "cliff_threshold": _rate_json(self.cliff_threshold),
            "max_effective_rate": _rate_json(self.max_effective_rate),
            "evaluations": self.evaluations,
            "window_summary": self.window_summary.as_json(),
            "segments": [s.as_json() for s in self.segments],
            "anomalies": [s.as_json() for s in self.anomalies],
            "cliffs": [c.as_json() for c in self.cliffs],
            "notes": list(self.notes),
        }

    def to_json(self, *, indent: int | None = 2) -> str:
        """Texto JSON determinista (claves ordenadas, sin ``float``)."""
        return _dumps(self.as_json(), indent)


@dataclass(frozen=True)
class MarginalUnavailable:
    """El barrido no se pudo ejecutar: se nombra el motivo y no se publica ninguna cifra."""

    component: str
    reason: str
    blocked_by: tuple[str, ...] = ()
    state: states.State = field(default=states.State.UNAVAILABLE, init=False)
    available: bool = field(default=False, init=False)

    def __post_init__(self) -> None:
        if not self.reason.strip():
            raise ValueError("`unavailable` sin motivo")

    def as_json(self) -> dict[str, object]:
        return {
            "schema": SCHEMA_ID,
            "state": self.state.value,
            "component": self.component,
            "reason": self.reason,
            "blocked_by": list(self.blocked_by),
        }

    def to_json(self, *, indent: int | None = 2) -> str:
        return _dumps(self.as_json(), indent)


# --------------------------------------------------------------------------- #
# Barrido
# --------------------------------------------------------------------------- #


def _grid(base: int, window: int, step: int) -> list[int]:
    low, high = max(0, base - window), base + window
    if (high - low) // step + 3 > MAX_GRID_POINTS:
        raise ValueError(
            f"la rejilla tendría más de {MAX_GRID_POINTS} puntos: aumenta step_cents o reduce window_cents"
        )
    return sorted({*range(low, high + 1, step), base, high})


def _locate_jump(profile: _Profile, start: int, end: int) -> tuple[int, dict[str, int]]:
    """Bisección discreta: la celda de un céntimo ``[u, u + 1]`` con más variación de carga.

    En cada paso se conserva la mitad que acumula más variación (a igual variación, la izquierda); es
    ``O(log2(end − start))`` evaluaciones y devuelve ``u`` y el desglose por impuesto de la celda.
    """
    low, high = start, end
    while high - low > 1:
        mid = (low + high) // 2
        left = profile.total(mid) - profile.total(low)
        right = profile.total(high) - profile.total(mid)
        if right > left:
            low = mid
        else:
            high = mid
    return low, profile.delta_by_tax(low, high)


def _segment(
    profile: _Profile,
    start: int,
    end: int,
    *,
    anomaly_threshold: Fraction,
    cliff_threshold: Fraction,
    min_jump_cents: int,
    refine: bool,
) -> tuple[MarginalSegment, dict[str, int] | None]:
    by_tax = profile.delta_by_tax(start, end)
    delta_total = sum(by_tax.values())
    rate = Fraction(delta_total, end - start)
    severity = classify(rate, anomaly_threshold, cliff_threshold)
    jump_at: int | None = None
    jump_cents: int | None = None
    cell: dict[str, int] | None = None
    if refine and severity != NORMAL and end - start > 1:
        located, cell_by_tax = _locate_jump(profile, start, end)
        cell_total = sum(cell_by_tax.values())
        if cell_total >= min_jump_cents:
            jump_at, jump_cents, cell = located, cell_total, cell_by_tax
    segment = MarginalSegment(
        start_income_cents=start,
        end_income_cents=end,
        delta_income_cents=end - start,
        delta_total_cents=delta_total,
        delta_by_tax_cents=by_tax,
        effective_rate=rate,
        severity=severity,
        jump_threshold_income_cents=jump_at,
        jump_cents=jump_cents,
    )
    return segment, cell


def _cliff_recommendation(
    *,
    kind: str,
    threshold: int,
    jump_cents: int,
    base: int,
    direction: str,
    distance: int,
    taxes: tuple[str, ...],
) -> str:
    cause = ", ".join(taxes) if taxes else "la carga total"
    if kind == "slope":
        return (
            f"Desde {_eur(threshold)} cada euro adicional cuesta al menos otro euro de carga "
            f"({cause}): no hay un céntimo exacto de umbral; evita rentas por encima de ese punto "
            "salvo que compense por otra vía."
        )
    if direction == "above":
        if distance == 0:
            return (
                f"La renta base ({_eur(base)}) está justo en el umbral: un céntimo más añade "
                f"{_eur(jump_cents)} de carga ({cause}). No superes {_eur(threshold)}."
            )
        return (
            f"Margen de seguridad: mantén la renta en {_eur(threshold)} o menos. Hay {_eur(distance)} "
            f"de margen sobre la renta base ({_eur(base)}); el primer céntimo por encima añade "
            f"{_eur(jump_cents)} de carga ({cause})."
        )
    net = jump_cents - distance
    gain = (
        f"el ahorro neto sería de {_eur(net)}"
        if net > 0
        else f"reducir esa renta cuesta {_eur(-net)} más de lo que se ahorra"
    )
    return (
        f"La renta base ({_eur(base)}) ya supera el umbral de {_eur(threshold)} y paga {_eur(jump_cents)} "
        f"de más ({cause}). Volver a {_eur(threshold)} exige reducir la renta en {_eur(distance)}; {gain}."
    )


def _make_cliff(
    segment: MarginalSegment, cell: dict[str, int] | None, base: int
) -> TaxCliff:
    if segment.has_discontinuity and cell is not None:
        kind = "jump"
        threshold = segment.jump_threshold_income_cents
        jump = segment.jump_cents
        taxes = tuple(sorted(tax for tax, delta in cell.items() if delta > _ROUNDING_NOISE_CENTS))
    else:
        kind = "slope"
        threshold = segment.start_income_cents
        # Pendiente continua: no hay salto que publicar. `jump_cents` es `0` y no el Δcarga del
        # tramo —que se lee como si el primer céntimo costara miles de euros—; el tipo efectivo
        # del tramo sigue en `effective_rate` y el desglose por impuesto, en el segmento.
        jump = 0
        taxes = tuple(sorted(tax for tax, delta in segment.delta_by_tax_cents.items() if delta > 0))
    assert threshold is not None and jump is not None
    direction = "above" if threshold >= base else "below"
    distance = abs(threshold - base)
    return TaxCliff(
        threshold_income_cents=threshold,
        first_income_over_cents=threshold + 1 if kind == "jump" else threshold,
        jump_cents=jump,
        effective_rate=segment.effective_rate,
        triggering_taxes=taxes,
        direction=direction,
        distance_from_base_cents=distance,
        kind=kind,
        recommendation=_cliff_recommendation(
            kind=kind,
            threshold=threshold,
            jump_cents=jump,
            base=base,
            direction=direction,
            distance=distance,
            taxes=taxes,
        ),
    )


def _summary(
    profile: _Profile,
    base: int,
    window: int,
    *,
    anomaly_threshold: Fraction,
    cliff_threshold: Fraction,
) -> MarginalWindowSummary:
    lower, upper = max(0, base - window), base + window
    up_delta = profile.delta_by_tax(base, upper)
    down_delta = profile.delta_by_tax(lower, base)
    up_rate = Fraction(sum(up_delta.values()), upper - base)
    down_rate = Fraction(sum(down_delta.values()), base - lower) if base > lower else None
    central = Fraction(profile.total(upper) - profile.total(lower), upper - lower)
    return MarginalWindowSummary(
        base_income_cents=base,
        window_cents=window,
        lower_income_cents=lower,
        upper_income_cents=upper,
        burden_lower_cents=profile.total(lower),
        burden_base_cents=profile.total(base),
        burden_upper_cents=profile.total(upper),
        upward_rate=up_rate,
        downward_rate=down_rate,
        central_rate=central,
        upward_delta_by_tax_cents=up_delta,
        downward_delta_by_tax_cents=down_delta,
        upward_severity=classify(up_rate, anomaly_threshold, cliff_threshold),
        downward_severity=(
            None if down_rate is None else classify(down_rate, anomaly_threshold, cliff_threshold)
        ),
    )


def marginal_window_summary(
    evaluate_at_income: Evaluator,
    base_income_cents: int,
    *,
    window_cents: int = DEFAULT_WINDOW_CENTS,
    anomaly_threshold: Fraction = DEFAULT_ANOMALY_THRESHOLD,
    cliff_threshold: Fraction = DEFAULT_CLIFF_THRESHOLD,
) -> MarginalWindowSummary:
    """Derivada discreta bilateral exacta en ``±window_cents`` (tres evaluaciones: -w, 0, +w)."""
    base = _cents("base_income_cents", base_income_cents, minimum=0)
    window = _cents("window_cents", window_cents, minimum=1)
    low, high = _thresholds(anomaly_threshold, cliff_threshold)
    return _summary(
        _Profile(evaluate_at_income), base, window, anomaly_threshold=low, cliff_threshold=high
    )


def scan_marginal_profile(
    evaluate_at_income: Evaluator,
    base_income_cents: int,
    *,
    window_cents: int = DEFAULT_WINDOW_CENTS,
    step_cents: int = DEFAULT_STEP_CENTS,
    anomaly_threshold: Fraction = DEFAULT_ANOMALY_THRESHOLD,
    cliff_threshold: Fraction = DEFAULT_CLIFF_THRESHOLD,
    min_jump_cents: int = DEFAULT_MIN_JUMP_CENTS,
    refine: bool = True,
) -> MarginalAnalysis:
    """Barre ``[max(0, base − window), base + window]`` en pasos de ``step_cents`` y clasifica cada tramo.

    ``base_income_cents`` y los extremos siempre son puntos de la rejilla. Con ``refine`` (por
    defecto) cada tramo ``anomalous`` o ``cliff`` se bisecciona en céntimos para localizar el umbral
    exacto; ``refine=False`` solo clasifica a escala de la rejilla. El evaluador se llama una vez por
    renta distinta (``MarginalAnalysis.evaluations``).
    """
    base = _cents("base_income_cents", base_income_cents, minimum=0)
    window = _cents("window_cents", window_cents, minimum=1)
    step = _cents("step_cents", step_cents, minimum=1)
    jump_floor = _cents("min_jump_cents", min_jump_cents, minimum=2)
    low, high = _thresholds(anomaly_threshold, cliff_threshold)

    profile = _Profile(evaluate_at_income)
    points = _grid(base, window, step)

    segments: list[MarginalSegment] = []
    cliffs: list[TaxCliff] = []
    for start, end in zip(points, points[1:]):
        segment, cell = _segment(
            profile,
            start,
            end,
            anomaly_threshold=low,
            cliff_threshold=high,
            min_jump_cents=jump_floor,
            refine=refine,
        )
        segments.append(segment)
        if segment.severity == CLIFF:
            cliffs.append(_make_cliff(segment, cell, base))

    summary = _summary(profile, base, window, anomaly_threshold=low, cliff_threshold=high)
    return MarginalAnalysis(
        base_income_cents=base,
        window_cents=window,
        step_cents=step,
        segments=tuple(segments),
        anomalies=tuple(s for s in segments if s.severity == ANOMALOUS),
        cliffs=tuple(cliffs),
        max_effective_rate=max((s.effective_rate for s in segments), default=None),
        window_summary=summary,
        anomaly_threshold=low,
        cliff_threshold=high,
        evaluations=profile.evaluations,
        notes=(
            "Δcarga/Δrenta por re-ejecución del evaluador; no es un tipo fijo ni una derivada analítica",
            "clasificación a escala de la rejilla; el umbral exacto sale de bisecar en céntimos",
        ),
    )


# --------------------------------------------------------------------------- #
# Adaptador de la ruta vertical (`vertical_facts.Case`)
# --------------------------------------------------------------------------- #

_VERTICAL_TAXES = {
    "irpf_estatal": tb.Tax.IRPF_ESTATAL,
    "irpf_autonomico": tb.Tax.IRPF_AUTONOMICO,
}


class _Unavailable(Exception):
    """Interno: la cadena no puede dar una cifra en algún punto del barrido."""

    def __init__(self, reason: str, blocked_by: tuple[str, ...] = ()) -> None:
        super().__init__(reason)
        self.reason = reason
        self.blocked_by = blocked_by


def _vertical_axis(case: Case, component: str) -> tuple[int, Callable[[int], Case]]:
    """Renta base del componente y la función que fija el caso a una renta dada.

    El eje es la renta **absoluta** del componente (bruto del trabajo / ingresos íntegros facturados
    para ``general_income``; rendimiento del capital mobiliario para ``savings_income``). Cada punto
    se obtiene incrementando el caso base con ``vertical_delta`` —por tanto con el canal factura de
    la PR #109 (sube el bruto y la renta neta)— en ``renta − base``, que puede ser negativo.
    """
    if component == "general_income":
        try:
            vdelta.with_general_increment(case, 0)
        except ValueError as error:
            missing = (
                "business_income_cents"
                if case.professional_activity_applicable
                else "compensation.gross_cents"
            )
            raise _Unavailable(str(error), (missing,)) from error
        assert case.compensation is not None and case.compensation.gross_cents is not None
        base = case.compensation.gross_cents
        return base, lambda income: vdelta.with_general_increment(case, income - base)
    if component == "savings_income":
        base = case.movable_capital_income_cents
        return base, lambda income: vdelta.with_savings_increment(case, income - base)
    raise ValueError(f"componente desconocido: {component} (válidos: {', '.join(vdelta.COMPONENTS)})")


def _vertical_evaluator(
    case: Case,
    component: str,
    assess: Callable[[Case], object],
    extra_burden: Callable[[int], Mapping[tb.Tax, int]] | None,
) -> tuple[int, Evaluator]:
    base, case_at = _vertical_axis(case, component)

    def evaluate(income: int) -> Mapping[tb.Tax, int]:
        try:
            assessment = assess(case_at(income))
        except irpf.FactsIncomplete as error:
            raise _Unavailable(str(error)) from error
        by_tax = {term.tax: term for term in assessment.terms}  # type: ignore[attr-defined]
        burden: dict[tb.Tax, int] = {}
        for name, tax in _VERTICAL_TAXES.items():
            term = by_tax.get(name)
            if term is None or term.state is not states.State.DETERMINED or term.amount_cents is None:
                why = "no consta" if term is None else term.reason or term.state.value
                raise _Unavailable(f"{name} no está determinado en la renta {income}: {why}", (name,))
            burden[tax] = term.amount_cents
        if extra_burden is not None:
            for tax, amount in extra_burden(income).items():
                if tb.Tax(tax) in burden:
                    raise ValueError(f"extra_burden no puede redefinir {tb.Tax(tax).value}")
                burden[tb.Tax(tax)] = amount
        return burden

    return base, evaluate


def analyze_vertical_case(
    case: Case,
    *,
    component: str = "general_income",
    window_cents: int = DEFAULT_WINDOW_CENTS,
    step_cents: int = DEFAULT_STEP_CENTS,
    assess: Callable[[Case], object] = irpf.assess,
    extra_burden: Callable[[int], Mapping[tb.Tax, int]] | None = None,
    anomaly_threshold: Fraction = DEFAULT_ANOMALY_THRESHOLD,
    cliff_threshold: Fraction = DEFAULT_CLIFF_THRESHOLD,
    min_jump_cents: int = DEFAULT_MIN_JUMP_CENTS,
    refine: bool = True,
) -> MarginalAnalysis | MarginalUnavailable:
    """Barrido marginal de un caso de la ruta vertical (IRPF estatal + autonómico del socio).

    ``assess`` es la cadena (por defecto ``vertical_irpf.assess``; vale cualquier invocable con su
    contrato, p. ej. uno respaldado por ``bridge.py``). ``extra_burden(income)`` suma otros impuestos
    o cotizaciones (RETA, IP/ITSGF…) sobre el mismo eje de renta; no puede redefinir el IRPF.

    Devuelve ``MarginalUnavailable`` —sin cifras— si el caso está fuera del perímetro de la cadena
    (residencia distinta de Galicia, sociedad cotizada, participaciones incoherentes: no se llama a la
    cadena), si falta un hecho (``FactsIncomplete``, canal factura sin renta neta…) o si algún término
    del IRPF no queda ``determined``. Un fallo de programación (un ``ValueError`` del barrido o un
    componente desconocido) se propaga: no se confunde con un bloqueo del caso.
    """
    if component not in vdelta.COMPONENTS:
        raise ValueError(f"componente desconocido: {component} (válidos: {', '.join(vdelta.COMPONENTS)})")
    gaps = case.route_scope_gaps()
    if gaps:
        return MarginalUnavailable(
            component=component,
            reason=(
                "supuesto fuera del perímetro de la cadena ejecutable (no se emite ninguna cifra): "
                + "; ".join(f"{gap.field}: {gap.why}" for gap in gaps)
            ),
            blocked_by=tuple(sorted({gap.field for gap in gaps})),
        )
    if case.person.birth_date is None:
        return MarginalUnavailable(
            component=component,
            reason="art. 57 y 61.3.ª LIRPF: sin fecha de nacimiento no hay mínimo personal y no se emite cuota",
            blocked_by=("person.birth_date",),
        )
    try:
        base, evaluate = _vertical_evaluator(case, component, assess, extra_burden)
        evaluate(base)  # el caso base se ejecuta primero: un hecho que falta no deja barrido a medias
        return scan_marginal_profile(
            evaluate,
            base,
            window_cents=window_cents,
            step_cents=step_cents,
            anomaly_threshold=anomaly_threshold,
            cliff_threshold=cliff_threshold,
            min_jump_cents=min_jump_cents,
            refine=refine,
        )
    except _Unavailable as blocked:
        return MarginalUnavailable(component=component, reason=blocked.reason, blocked_by=blocked.blocked_by)
