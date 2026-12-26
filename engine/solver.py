"""Motor de optimización de la carga total (Oleada 7, ``docs/PLAN.md``): Niveles 1 y 2 con presupuesto de caja.

El solver **no es de confianza**. Busca; no decide. Ninguna cifra sale de aquí sin que el pequeño
núcleo de ``cert_verifier`` la haya reevaluado por su cuenta (principio Rattle): el solver construye
un ``OptimizationCertificate`` con el ganador y lo pasa por ``cert_verifier.verify_certificate`` con el
catálogo legal de ``levers.build_legal_catalog``. Si el certificado falla, o ninguna combinación baja
estrictamente la carga total, el resultado es un ``NoRecommendation`` con los códigos de rechazo y
**ninguna cifra**: la salida es ``VerifiedRecommendation`` o ``NoRecommendation``, nunca un óptimo sin verificar.

**Producción frente a laboratorio.** ``solve`` es el contrato de laboratorio: ``coverage=None`` (su
valor por defecto) **no** cruza la matriz de ``docs/COVERAGE.md``. La vía de producción es
``solve_in_production``: la matriz es obligatoria —no existe el «sin cobertura»—, un módulo Catala que
la matriz no acredite como ``validado_aeat`` devuelve ``NoRecommendation`` con el código
``simulacion_incompleta`` y el inventario módulo -> estado, sin cifras y sin recorrer el espacio de
búsqueda, y una matriz ausente o vacía devuelve ``NoRecommendation`` con
``cobertura_obligatoria_en_produccion``. Lo que el certificado **no** atestigua es la optimalidad global:
acredita al céntimo las cifras del ganador, no que no exista otra combinación mejor fuera de los puntos
evaluados.

**Función objetivo.** ``LeverEvaluator``: asignación de palancas (``{nombre: valor}``, solo las no
neutras) -> ``Mapping[tb.Tax, int]`` con los céntimos de **cada impuesto cuantificado**. El solver
minimiza su suma (la carga total del ADR 010 §6), nunca un impuesto aislado: una palanca que baja el
IRPF 500 € pero sube las cotizaciones 600 € no mejora nada. ``ObjectiveModel`` fija, impuesto a
impuesto, la procedencia (``catala``, ``parametrico``, ``fuera_de_alcance``) con la que los importes
entran en los ``tb.Scenario`` del certificado; el catálogo y el trust budget salen de ahí. Cualquier
evaluador con ese contrato sirve: ``bridge_evaluator`` enchufa ``engine/bridge.py`` (backend C) y en
los tests se usa un evaluador determinista del mismo contrato.

**Nivel 1 (discreto exacto).** Enumeración exhaustiva del producto de las palancas discretas con poda
por incompatibilidad y por liquidez (``sum(cash_cost) <= available_liquidity_cents``; el coste de caja
no decrece al añadir palancas, así que podar una rama parcial es exacto).

**Nivel 2 (continuo por tramos).** Para cada combinación discreta factible, y para cada conjunto
máximo de palancas continuas mutuamente compatibles:

1. *Rejilla gruesa con rupturas inyectadas*: ``grid_points`` puntos uniformes, más cada punto de ruptura
   legal de la palanca (y los de ``SolverConfig.extra_breakpoints``: umbrales de escala o de tramo)
   con sus vecinos ±1 céntimo (un precipicio puede estar en ``<`` o en ``<=``), el tope legal y el
   **máximo que permite la liquidez restante**. Una rejilla uniforme sola se salta un salto de tramo; esto no.
2. *Refinamiento al céntimo*: búsqueda de Fibonacci sobre enteros (la versión exacta en ``int`` de la
   búsqueda dorada: sin deriva de coma flotante) en el intervalo entre candidatos vecinos de los
   ``refine_top`` mejores. Es exacta cuando la carga es unimodal en ese intervalo, que es lo que
   garantizan los puntos de ruptura (entre dos de ellos la escala es continua y convexa); con una
   meseta o un máximo local intermedio el resultado sigue siendo el mejor punto **evaluado**, pero no
   se afirma que sea el óptimo global: eso es lo que el certificado no atestigua. Como la cuota se
   redondea en cada operación, la carga tiene escalones de unos céntimos; un barrido final de
   ``polish_radius`` céntimos alrededor del mejor punto los absorbe y desempata por menor coste de caja
   (el total mínimo no depende del radio; el desempate por caja solo es exacto dentro de él).
3. *Presupuesto de caja compartido*: con varias palancas continuas se enumera el producto de sus
   candidatos (cada nivel con el máximo que deja la liquidez residual) si cabe en ``joint_limit``; si
   no, se asigna por ROI fiscal (``ahorro / coste de caja``, descendente). En ambos casos termina con
   descenso coordenado (cada palanca se reoptimiza con las demás fijas y la liquidez residual).

El orden de desempate es total y determinista: menor carga, menor coste de caja, menos palancas,
orden lexicográfico por nombre y valor. Solo stdlib más ``levers``, ``cert_verifier``,
``total_burden``, ``trust_budget`` y ``aeat_evidence_registry`` (para el registro por defecto).
"""

from __future__ import annotations

import dataclasses
import itertools
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from fractions import Fraction

import aeat_evidence_registry as registry
import cert_verifier as cv
import levers as lv
import total_burden as tb
import trust_budget as trust

NO_IMPROVEMENT = "sin_mejora_de_la_carga_total"
SOLVER_INCONSISTENT = "solver_inconsistente"
# Códigos de la vía de producción: sin matriz no hay nada que certificar, y con la matriz incompleta
# el resultado declara la simulación incompleta en vez de publicar cifras sin Wave Gate.
COVERAGE_REQUIRED = "cobertura_obligatoria_en_produccion"
SIMULATION_INCOMPLETE = "simulacion_incompleta"

# Asignación de palancas -> céntimos por impuesto cuantificado. Solo las palancas no neutras figuran en la asignación.
LeverEvaluator = Callable[[Mapping[str, int]], Mapping[tb.Tax, int]]
Assignment = dict[str, int]


class SolverError(RuntimeError):
    """El solver no puede continuar sin inventar un resultado (evaluador fuera de contrato, coste no monótono...)."""


# --------------------------------------------------------------------------- #
# Modelo de la función objetivo
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class ObjectiveModel:
    """Procedencia de cada término de la carga total; los importes los pone el evaluador.

    ``terms`` lleva **un término por cada** ``tb.Tax`` (``total_burden`` exige la carga completa): los
    cuantificados con un importe de relleno (se sustituye en cada escenario) y los ``fuera_de_alcance``
    sin importe y con su motivo. Cada término se valida con ``tb.validate_term``.
    """

    terms: tuple[tb.ObjectiveTerm, ...]

    def __post_init__(self) -> None:
        taxes = [t.tax for t in self.terms]
        errors = [f"falta el término de {t.value}" for t in tb.Tax if t not in taxes]
        errors += [f"término repetido: {t.value}" for t in tb.Tax if taxes.count(t) > 1]
        for term in self.terms:
            errors += tb.validate_term(term)
        if errors:
            raise ValueError("modelo de la función objetivo inválido: " + "; ".join(errors))

    @property
    def quantified(self) -> frozenset[tb.Tax]:
        return frozenset(t.tax for t in self.terms if t.provenance is not tb.Provenance.FUERA_DE_ALCANCE)

    @property
    def out_of_scope(self) -> frozenset[tb.Tax]:
        return frozenset(t.tax for t in self.terms) - self.quantified

    def scenario(self, name: str, by_tax: Mapping[tb.Tax, int]) -> tb.Scenario:
        """Escenario con los importes de ``by_tax``; ``ValueError`` si no son exactamente los impuestos cuantificados."""
        if set(by_tax) != self.quantified:
            raise ValueError(f"el desglose de `{name}` no es el de los impuestos cuantificados")
        return tb.Scenario(name, tuple(
            t if t.provenance is tb.Provenance.FUERA_DE_ALCANCE else dataclasses.replace(t, amount_cents=by_tax[t.tax])
            for t in self.terms
        ))


# --------------------------------------------------------------------------- #
# Configuración y resultados
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class SolverConfig:
    grid_points: int = 9  # puntos uniformes por palanca continua y nivel (>= 2)
    extra_breakpoints: Mapping[str, tuple[int, ...]] = field(default_factory=dict)  # palanca -> umbrales en sus unidades
    refine_top: int = 3  # candidatos cuyo intervalo vecino se refina al céntimo
    joint_limit: int = 20_000  # tamaño máximo del producto de candidatos del modo conjunto
    max_discrete_combinations: int = 100_000  # tamaño máximo del producto discreto (antes de podar)
    max_rounds: int = 12  # vueltas máximas del descenso coordenado
    polish_radius: int = 64  # céntimos a cada lado del mejor punto que se recorren uno a uno (escalones del redondeo)

    def __post_init__(self) -> None:
        # Los enteros son enteros: `bool` es `int` en Python y un `float` arrastra redondeo binario
        # en una rejilla que se recorre en céntimos. Un `True` en `max_discrete_combinations` se
        # leería como 1 y una rejilla `9.0` como 9 sin que el llamador se entere.
        for name in (
            "grid_points",
            "refine_top",
            "joint_limit",
            "max_discrete_combinations",
            "max_rounds",
            "polish_radius",
        ):
            if type(getattr(self, name)) is not int:
                raise ValueError(
                    f"`{name}` debe ser un entero (céntimos o cuenta), no {type(getattr(self, name)).__name__}"
                )
        if self.grid_points < 2 or self.refine_top < 1 or self.joint_limit < 1 or self.max_rounds < 1:
            raise ValueError("configuración del solver fuera de rango")
        if self.max_discrete_combinations < 1 or self.polish_radius < 0:
            raise ValueError("`max_discrete_combinations` debe ser positivo y `polish_radius` no negativo")
        if not isinstance(self.extra_breakpoints, Mapping):
            raise ValueError("`extra_breakpoints` debe ser un mapa palanca -> tupla de enteros")
        for lever, values in self.extra_breakpoints.items():
            if not isinstance(lever, str) or not lever.strip():
                raise ValueError(f"`extra_breakpoints` lleva una palanca sin nombre: {lever!r}")
            if not isinstance(values, tuple) or not all(type(value) is int for value in values):
                raise ValueError(
                    f"`extra_breakpoints[{lever!r}]` debe ser una tupla de enteros en céntimos: {values!r}"
                )


@dataclass(frozen=True)
class SearchStats:
    evaluations: int = 0  # llamadas distintas al evaluador (la caché no cuenta)
    cache_hits: int = 0
    discrete_combinations: int = 0  # combinaciones del Nivel 1 que sobreviven a la poda
    pruned_incompatible: int = 0
    pruned_liquidity: int = 0
    continuous_sets: int = 0  # conjuntos de palancas continuas optimizados


@dataclass(frozen=True)
class LeverAction:
    """Qué hacer, hasta cuándo y con qué cita: una fila del futuro informe de trazabilidad."""

    name: str
    value: int
    cash_cost_cents: int
    legal_ref: str
    deadline: str
    affected_taxes: tuple[tb.Tax, ...]


@dataclass(frozen=True)
class VerifiedRecommendation:
    """Recomendación cuyo certificado ha pasado ``verify_certificate``: las cifras son las reevaluadas."""

    actions: tuple[LeverAction, ...]
    certificate: cv.OptimizationCertificate
    verification: cv.VerificationResult  # siempre ``ok``
    baseline_total_cents: int
    candidate_total_cents: int
    saving_cents: int
    cash_cost_cents: int
    available_liquidity_cents: int
    roi: Fraction | None  # saving / cash_cost si cash_cost > 0
    delta_by_tax_cents: Mapping[str, int]
    trust_budget: trust.TrustBudget
    report: dict  # forma de total_burden_report.schema.json, con su `trust_budget`
    stats: SearchStats
    ok: bool = True

    def roi_text(self, places: int = 4) -> str:
        """ROI como decimal exacto (aritmética entera, sin coma flotante); ``n/d`` sin coste de caja."""
        return format_fraction(self.roi, places)


@dataclass(frozen=True)
class NoRecommendation:
    """«Sin recomendación verificada»: ni una sola cifra, solo por qué."""

    codes: tuple[str, ...]
    messages: tuple[str, ...]
    stats: SearchStats
    trust_budget: trust.TrustBudget
    ok: bool = False


SolverOutcome = VerifiedRecommendation | NoRecommendation


# --------------------------------------------------------------------------- #
# Nivel 3: calendarios que abarcan varios ejercicios
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class MultiYearSchedule:
    """Una alternativa legal de calendario: valor de una palanca por ejercicio y caja consumida."""

    name: str
    values_by_year: Mapping[int, int]
    cash_cost_cents: int = 0

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("cada calendario necesita un nombre")
        if type(self.cash_cost_cents) is not int or self.cash_cost_cents < 0:
            raise ValueError("el coste de caja del calendario debe ser un entero no negativo")
        if not isinstance(self.values_by_year, Mapping) or any(
            type(year) is not int or type(value) is not int or value < 0
            for year, value in self.values_by_year.items()
        ):
            raise ValueError("values_by_year debe mapear ejercicios e importes enteros no negativos")


@dataclass(frozen=True)
class MultiYearLeverSpec:
    """Alternativas mutuamente excluyentes de calendario para una palanca multi-ejercicio."""

    name: str
    schedules: tuple[MultiYearSchedule, ...]

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.schedules:
            raise ValueError("la palanca multi-ejercicio necesita nombre y calendarios")
        if len({s.name for s in self.schedules}) != len(self.schedules):
            raise ValueError(f"calendarios repetidos en `{self.name}`")
        if not any(not s.values_by_year and s.cash_cost_cents == 0 for s in self.schedules):
            raise ValueError(f"`{self.name}` necesita una alternativa neutra sin coste")


@dataclass(frozen=True)
class MultiYearRecommendation:
    """Resultado de la búsqueda L3, con el desglose de cada impuesto en cada ejercicio."""

    schedules: tuple[tuple[str, str], ...]
    baseline_by_year: Mapping[int, Mapping[tb.Tax, int]]
    candidate_by_year: Mapping[int, Mapping[tb.Tax, int]]
    baseline_total_cents: int
    candidate_total_cents: int
    saving_cents: int
    cash_cost_cents: int
    available_liquidity_cents: int
    evaluations: int


MultiYearOutcome = MultiYearRecommendation | NoRecommendation
MultiYearEvaluator = Callable[[int, Mapping[str, int]], Mapping[tb.Tax, int]]


def solve_multiyear(
    model: ObjectiveModel,
    evaluate: MultiYearEvaluator,
    years: Sequence[int],
    specs: Iterable[MultiYearLeverSpec],
    *,
    available_liquidity_cents: int,
    max_combinations: int = 100_000,
    verifier_evaluate: MultiYearEvaluator | None = None,
) -> MultiYearOutcome:
    """Nivel 3 exhaustivo sobre calendarios legales y consecutivos.

    ``evaluate(year, assignment)`` debe delegar en las rutas verticales del ejercicio (p. ej.
    ``vertical_irpf_historical`` o ``vertical_irpf``); el solver solo suma sus salidas y nunca
    contiene fórmulas tributarias. La liquidez es el presupuesto común de todo el horizonte.
    Cada palanca ofrece calendarios completos para evitar modelar como dos decisiones independientes
    un desplazamiento que debe conservar el importe total.
    """
    ordered_years = tuple(years)
    if (len(ordered_years) < 2 or any(type(y) is not int for y in ordered_years)
            or ordered_years != tuple(sorted(set(ordered_years)))
            or any(b != a + 1 for a, b in zip(ordered_years, ordered_years[1:]))):
        raise ValueError("years debe contener al menos dos ejercicios consecutivos y crecientes")
    if type(available_liquidity_cents) is not int or available_liquidity_cents < 0:
        raise ValueError("available_liquidity_cents debe ser un entero no negativo")
    if type(max_combinations) is not int or max_combinations < 1:
        raise ValueError("max_combinations debe ser un entero positivo")
    if not isinstance(model, ObjectiveModel):
        raise TypeError("model debe ser ObjectiveModel")
    lever_specs = tuple(sorted(specs, key=lambda s: s.name))
    if len({s.name for s in lever_specs}) != len(lever_specs):
        raise ValueError("nombres de palanca multi-ejercicio repetidos")
    for spec in lever_specs:
        if not isinstance(spec, MultiYearLeverSpec):
            raise TypeError("cada elemento de specs debe ser MultiYearLeverSpec")
        for schedule in spec.schedules:
            if not set(schedule.values_by_year) <= set(ordered_years):
                raise ValueError(f"el calendario `{schedule.name}` cita un ejercicio fuera del horizonte")
    size = 1
    for spec in lever_specs:
        size *= len(spec.schedules)
        if size > max_combinations:
            raise SolverError(f"el espacio multi-ejercicio supera {max_combinations} combinaciones")

    evaluations = 0
    memo: dict[tuple[int, tuple[tuple[str, int], ...]], dict[tb.Tax, int]] = {}

    def assess(year: int, assignment: Mapping[str, int]) -> dict[tb.Tax, int]:
        nonlocal evaluations
        key = (year, tuple(sorted(assignment.items())))
        if key not in memo:
            try:
                result = evaluate(year, dict(assignment))
            except Exception as exc:  # noqa: BLE001 - los fallos verticales bloquean la recomendación
                raise SolverError(f"el evaluador vertical falló en {year} con {dict(assignment)!r}: {exc!r}") from exc
            memo[key] = _check_breakdown(model, result, assignment)
            evaluations += 1
        return memo[key]

    def plan_values(chosen: Sequence[MultiYearSchedule]) -> dict[int, Assignment]:
        out = {year: {} for year in ordered_years}
        for spec, schedule in zip(lever_specs, chosen):
            for year, value in schedule.values_by_year.items():
                out[year][spec.name] = value
        return out

    baseline = {year: assess(year, {}) for year in ordered_years}
    base_total = sum(sum(taxes.values()) for taxes in baseline.values())
    best_rank: tuple | None = None
    best_choice: tuple[MultiYearSchedule, ...] | None = None
    best_by_year: dict[int, dict[tb.Tax, int]] | None = None
    best_cash = 0
    for chosen in itertools.product(*(s.schedules for s in lever_specs)):
        cash = sum(schedule.cash_cost_cents for schedule in chosen)
        if cash > available_liquidity_cents:
            continue
        yearly = plan_values(chosen)
        by_year = {year: assess(year, yearly[year]) for year in ordered_years}
        total = sum(sum(taxes.values()) for taxes in by_year.values())
        rank = (total, cash, sum(bool(s.values_by_year) for s in chosen),
                tuple((spec.name, schedule.name) for spec, schedule in zip(lever_specs, chosen)))
        if best_rank is None or rank < best_rank:
            best_rank, best_choice, best_by_year, best_cash = rank, tuple(chosen), by_year, cash
    if best_rank is None or best_choice is None or best_by_year is None or best_rank[0] >= base_total:
        return NoRecommendation((NO_IMPROVEMENT,),
                                ("ningún calendario dentro del presupuesto reduce la carga total del horizonte",),
                                SearchStats(evaluations=evaluations), tb.scenario_trust_budget(
                                    model.scenario("baseline", {tax: sum(y[tax] for y in baseline.values())
                                                                  for tax in model.quantified})))
    # La salida publicada se vuelve a calcular sin la caché del buscador. En producción se puede
    # inyectar una instancia independiente del backend vertical, igual que en ``solve``.
    verify = verifier_evaluate or evaluate
    verified_baseline: dict[int, dict[tb.Tax, int]] = {}
    verified_candidate: dict[int, dict[tb.Tax, int]] = {}
    yearly = plan_values(best_choice)
    try:
        for year in ordered_years:
            verified_baseline[year] = _check_breakdown(model, verify(year, {}), {})
            verified_candidate[year] = _check_breakdown(model, verify(year, yearly[year]), yearly[year])
    except Exception as exc:  # noqa: BLE001 - no se publica una salida que no puede reevaluarse
        return NoRecommendation((SOLVER_INCONSISTENT,), (f"reevaluación multi-ejercicio fallida: {exc!r}",),
                                SearchStats(evaluations=evaluations), tb.scenario_trust_budget(
                                    model.scenario("baseline", {tax: sum(y[tax] for y in baseline.values())
                                                                  for tax in model.quantified})))
    if verified_baseline != baseline or verified_candidate != best_by_year:
        return NoRecommendation((SOLVER_INCONSISTENT,),
                                ("la reevaluación vertical no coincide con los resultados de la búsqueda",),
                                SearchStats(evaluations=evaluations), tb.scenario_trust_budget(
                                    model.scenario("baseline", {tax: sum(y[tax] for y in baseline.values())
                                                                  for tax in model.quantified})))
    return MultiYearRecommendation(
        schedules=tuple((spec.name, schedule.name) for spec, schedule in zip(lever_specs, best_choice)),
        baseline_by_year=verified_baseline, candidate_by_year=verified_candidate,
        baseline_total_cents=base_total, candidate_total_cents=best_rank[0],
        saving_cents=base_total - best_rank[0], cash_cost_cents=best_cash,
        available_liquidity_cents=available_liquidity_cents, evaluations=evaluations,
    )


def format_fraction(value: Fraction | None, places: int = 4) -> str:
    """Decimal con ``places`` decimales, redondeado al más cercano (mitades hacia arriba), solo con enteros."""
    if value is None:
        return "n/d"
    scale = 10**places
    scaled = (abs(value.numerator) * scale * 2 + value.denominator) // (value.denominator * 2)
    sign = "-" if value < 0 and scaled else ""
    if places == 0:
        return f"{sign}{scaled}"
    return f"{sign}{scaled // scale}.{scaled % scale:0{places}d}"


# --------------------------------------------------------------------------- #
# Búsqueda de Fibonacci sobre enteros (búsqueda dorada exacta en céntimos)
# --------------------------------------------------------------------------- #


def fibonacci_argmin(f: Callable[[int], int], lo: int, hi: int) -> int:
    """Menor ``x`` en ``[lo, hi]`` que minimiza ``f`` si ``f`` es unimodal sobre los enteros.

    Es la búsqueda dorada con los cocientes de Fibonacci: todo en ``int``, sin deriva de coma
    flotante, con ``O(log n)`` evaluaciones y reutilizando una de las dos en cada paso. Los últimos
    cuatro puntos se comparan uno a uno, de modo que el resultado es exacto al céntimo.
    """
    if lo > hi:
        raise ValueError("intervalo vacío")
    cache: dict[int, int] = {}

    def key(x: int) -> tuple[int, int]:
        if x > hi:
            return (1, 0)  # más allá del intervalo: +infinito
        if x not in cache:
            cache[x] = f(x)
        return (0, cache[x])

    n = hi - lo
    fib = [1, 1]
    while fib[-1] < n:
        fib.append(fib[-1] + fib[-2])
    k = len(fib) - 1
    a, b = lo, lo + fib[k]  # b - a == fib[k] >= n
    while b - a > 3:
        x1, x2 = a + fib[k - 2], a + fib[k - 1]
        if key(x1) <= key(x2):
            b = x2
        else:
            a = x1
        k -= 1
    return min(range(a, min(b, hi) + 1), key=lambda x: (key(x), x))


# --------------------------------------------------------------------------- #
# Búsqueda
# --------------------------------------------------------------------------- #


def _check_breakdown(model: ObjectiveModel, raw: object, assignment: Mapping[str, int]) -> dict[tb.Tax, int]:
    where = f"con {dict(assignment)!r}"
    if not isinstance(raw, Mapping):
        raise SolverError(f"el evaluador no devolvió un desglose por impuesto {where}: {raw!r}")
    if not all(isinstance(k, tb.Tax) for k in raw) or not all(type(v) is int for v in raw.values()):
        raise SolverError(f"el evaluador devolvió claves que no son `Tax` o importes no enteros {where}")
    if set(raw) != model.quantified:
        raise SolverError(f"el evaluador no devolvió exactamente los impuestos cuantificados {where}")
    return dict(raw)


class _Search:
    """Estado de una búsqueda: evaluador con caché y cuenta de llamadas. Nada de aquí se certifica."""

    def __init__(
        self,
        specs: Mapping[str, lv.LeverSpec],
        model: ObjectiveModel,
        evaluate: LeverEvaluator,
        liquidity: int,
        config: SolverConfig,
    ) -> None:
        self.specs = specs
        self.model = model
        self.evaluate = evaluate
        self.liquidity = liquidity
        self.config = config
        self.discrete = [specs[n] for n in sorted(specs) if specs[n].is_discrete]
        self.continuous = [specs[n] for n in sorted(specs) if not specs[n].is_discrete]
        self._memo: dict[tuple[tuple[str, int], ...], dict[tb.Tax, int]] = {}
        self._candidates: dict[tuple[str, int], tuple[int, ...]] = {}
        self.evaluations = 0
        self.cache_hits = 0
        self.pruned_incompatible = 0
        self.pruned_liquidity = 0
        self.discrete_combinations = 0
        self.continuous_sets = 0

    # ---------------------------------------------------------------- evaluación

    def normalized(self, assignment: Mapping[str, int]) -> Assignment:
        return {n: v for n, v in sorted(assignment.items()) if not self.specs[n].is_neutral(v)}

    def by_tax(self, assignment: Mapping[str, int]) -> dict[tb.Tax, int]:
        clean = self.normalized(assignment)
        key = tuple(clean.items())
        hit = self._memo.get(key)
        if hit is not None:
            self.cache_hits += 1
            return hit
        try:
            raw = self.evaluate(dict(clean))
        except SolverError:
            raise
        except Exception as exc:  # noqa: BLE001 - un evaluador que falla no puede producir una recomendación
            raise SolverError(f"el evaluador falló con {clean!r}: {exc!r}") from exc
        self.evaluations += 1
        value = _check_breakdown(self.model, raw, clean)
        self._memo[key] = value
        return value

    def total(self, assignment: Mapping[str, int]) -> int:
        return sum(self.by_tax(assignment).values())

    def cash(self, assignment: Mapping[str, int]) -> int:
        return sum(self.specs[n].cash_cost_cents(v) for n, v in assignment.items())

    def rank(self, assignment: Mapping[str, int]) -> tuple:
        """Orden total: carga, caja, número de palancas, nombre/valor. Menor es mejor."""
        clean = self.normalized(assignment)
        return (self.total(clean), self.cash(clean), len(clean), tuple(clean.items()))

    # ---------------------------------------------------------------- Nivel 1

    def discrete_combinations_feasible(self) -> list[tuple[Assignment, int]]:
        size = 1
        for spec in self.discrete:
            size *= len(spec.allowed_values)
            if size > self.config.max_discrete_combinations:
                raise SolverError(
                    f"el espacio discreto supera {self.config.max_discrete_combinations} combinaciones: "
                    "reduce las palancas o sube `max_discrete_combinations`"
                )
        out: list[tuple[Assignment, int]] = []

        def walk(i: int, assignment: Assignment, cash: int) -> None:
            if i == len(self.discrete):
                out.append((dict(assignment), cash))
                return
            spec = self.discrete[i]
            for value in spec.allowed_values:
                if spec.is_neutral(value):
                    walk(i + 1, assignment, cash)
                    continue
                if any(other in spec.incompatible_with or spec.name in self.specs[other].incompatible_with for other in assignment):
                    self.pruned_incompatible += 1
                    continue
                spent = cash + spec.cash_cost_cents(value)
                if spent > self.liquidity:
                    self.pruned_liquidity += 1
                    continue
                assignment[spec.name] = value
                walk(i + 1, assignment, spent)
                del assignment[spec.name]

        walk(0, {}, 0)
        self.discrete_combinations = len(out)
        return out

    # ---------------------------------------------------------------- Nivel 2

    def max_feasible(self, spec: lv.LeverSpec, residual: int) -> int:
        """Mayor valor del dominio cuyo coste de caja cabe en ``residual`` (bisección: el coste no decrece)."""
        lo, hi = spec.min_value, spec.max_value
        if spec.cash_cost_cents(hi) <= residual:
            return hi
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if spec.cash_cost_cents(mid) <= residual:
                lo = mid
            else:
                hi = mid
        return lo

    def candidates(self, spec: lv.LeverSpec, residual: int) -> tuple[int, ...]:
        """Rejilla gruesa + rupturas legales (±1 céntimo) + tope + máximo que permite la liquidez."""
        cache_key = (spec.name, residual)
        cached = self._candidates.get(cache_key)
        if cached is not None:
            return cached
        top = self.max_feasible(spec, residual)
        lo = spec.min_value
        values = {lo, top, spec.max_value}
        steps = self.config.grid_points - 1
        values.update(lo + (top - lo) * i // steps for i in range(self.config.grid_points))
        for b in (*spec.breakpoints_cents, *self.config.extra_breakpoints.get(spec.name, ())):
            values.update((b - 1, b, b + 1))
        feasible = tuple(sorted(v for v in values if lo <= v <= top))
        costs = [spec.cash_cost_cents(v) for v in feasible]
        if costs != sorted(costs):
            raise SolverError(f"el coste de caja de `{spec.name}` no es monótono: la poda por liquidez no sería exacta")
        self._candidates[cache_key] = feasible
        return feasible

    def optimize_single(self, fixed: Mapping[str, int], spec: lv.LeverSpec, residual: int) -> Assignment:
        """Mejor valor de ``spec`` con el resto fijo y ``residual`` de liquidez; nunca peor que el valor actual."""
        base = {n: v for n, v in fixed.items() if n != spec.name}

        def with_value(v: int) -> Assignment:
            return {**base, spec.name: v}

        cands = sorted(set(self.candidates(spec, residual)) | {spec.min_value})
        ranked = sorted(cands, key=lambda v: self.rank(with_value(v)))
        best = with_value(ranked[0])
        for v in ranked[: self.config.refine_top]:
            i = cands.index(v)
            lo, hi = cands[max(0, i - 1)], cands[min(len(cands) - 1, i + 1)]
            if hi - lo < 2:
                continue
            found = fibonacci_argmin(lambda x: self.total(with_value(x)), lo, hi)
            trial = with_value(found)
            if self.rank(trial) < self.rank(best):
                best = trial
        best = self._polish(best, spec, residual)
        if spec.name in fixed and self.rank(fixed) < self.rank(best):
            return dict(fixed)  # el valor actual ya era mejor que cualquier candidato
        return self.normalized(best)

    def _polish(self, best: Assignment, spec: lv.LeverSpec, residual: int) -> Assignment:
        """Recorre céntimo a céntimo el entorno del mejor punto.

        La cuota se calcula con redondeos por operación, así que la carga tiene «escalones» de unos
        céntimos y una búsqueda por comparación de dos puntos puede errar por poco; este barrido
        (``polish_radius``) los absorbe y, entre valores de igual carga, se queda con el de menor coste de caja.
        """
        radius = self.config.polish_radius
        if radius == 0:
            return best
        center = best.get(spec.name, spec.min_value)
        top = self.max_feasible(spec, residual)
        base = {n: v for n, v in best.items() if n != spec.name}
        winner = best
        for x in range(max(spec.min_value, center - radius), min(top, center + radius) + 1):
            trial = {**base, spec.name: x}
            if self.rank(trial) < self.rank(winner):
                winner = trial
        return winner

    def _coordinate_descent(self, active: Sequence[lv.LeverSpec], assignment: Assignment, budget: int) -> Assignment:
        current = self.normalized(assignment)
        for _ in range(self.config.max_rounds):
            changed = False
            for spec in active:
                others = {n: v for n, v in current.items() if n != spec.name}
                spent_by_others = self.cash({n: v for n, v in others.items() if n in {s.name for s in active}})
                residual = budget - spent_by_others
                if residual < 0:
                    continue
                trial = self.optimize_single(current, spec, residual)
                if self.rank(trial) < self.rank(current):
                    current, changed = trial, True
            if not changed:
                break
        return current

    def _product_search(self, active: Sequence[lv.LeverSpec], fixed: Assignment, budget: int) -> Assignment:
        best: list[Assignment | None] = [None]

        def walk(i: int, assignment: Assignment, residual: int) -> None:
            if i == len(active):
                if best[0] is None or self.rank(assignment) < self.rank(best[0]):
                    best[0] = dict(assignment)
                return
            spec = active[i]
            for value in self.candidates(spec, residual):
                spent = spec.cash_cost_cents(value)
                if not spec.is_neutral(value):
                    assignment[spec.name] = value
                walk(i + 1, assignment, residual - spent)
                assignment.pop(spec.name, None)

        walk(0, dict(fixed), budget)
        assert best[0] is not None
        return best[0]

    def _roi_greedy(self, active: Sequence[lv.LeverSpec], fixed: Assignment, budget: int) -> Assignment:
        """Reparte la liquidez por ROI fiscal (ahorro/caja) de cada palanca en solitario, de mayor a menor."""
        start_total = self.total(fixed)
        scored: list[tuple[tuple, lv.LeverSpec]] = []
        for spec in active:
            solo = self.optimize_single(fixed, spec, budget)
            saving, cost = start_total - self.total(solo), self.cash({spec.name: solo.get(spec.name, spec.min_value)})
            if saving <= 0:
                continue
            roi_key = (0, 0) if cost == 0 else (1, -Fraction(saving, cost))
            scored.append(((roi_key, spec.name), spec))
        current = dict(fixed)
        for _, spec in sorted(scored, key=lambda item: item[0]):
            residual = budget - self.cash({n: v for n, v in current.items() if n != spec.name and n not in fixed})
            current = self.optimize_single(current, spec, residual)
        return current

    def optimize_continuous(self, fixed: Assignment, active: Sequence[lv.LeverSpec], budget: int) -> Assignment:
        """Nivel 2 sobre un conjunto de palancas continuas compatibles, con ``budget`` de liquidez compartido."""
        self.continuous_sets += 1
        if not active:
            return dict(fixed)
        if len(active) == 1:
            return self.optimize_single(fixed, active[0], budget)
        size = 1
        for spec in active:
            size *= len(self.candidates(spec, budget))
        start = (
            self._product_search(active, fixed, budget)
            if size <= self.config.joint_limit
            else self._roi_greedy(active, fixed, budget)
        )
        return self._coordinate_descent(active, start, budget)

    def maximal_compatible_sets(self, specs: Sequence[lv.LeverSpec]) -> list[list[lv.LeverSpec]]:
        """Subconjuntos máximos sin pares incompatibles (basta: una palanca en neutro cabe en cualquier conjunto)."""
        n = len(specs)
        clash = [
            [
                specs[j].name in specs[i].incompatible_with or specs[i].name in specs[j].incompatible_with
                for j in range(n)
            ]
            for i in range(n)
        ]
        independent = [
            mask
            for mask in range(1, 1 << n)
            if not any(clash[i][j] for i in range(n) for j in range(i + 1, n) if mask >> i & 1 and mask >> j & 1)
        ]
        maximal = [m for m in independent if not any(o != m and o & m == m for o in independent)]
        return [[specs[i] for i in range(n) if m >> i & 1] for m in maximal] or [[]]

    def best(self) -> Assignment:
        winner: Assignment = {}
        for fixed, spent in self.discrete_combinations_feasible():
            usable = [
                s for s in self.continuous
                if not any(o in s.incompatible_with or s.name in self.specs[o].incompatible_with for o in fixed)
            ]
            for active in self.maximal_compatible_sets(usable):
                candidate = self.optimize_continuous(fixed, active, self.liquidity - spent)
                if self.rank(candidate) < self.rank(winner):
                    winner = self.normalized(candidate)
        return winner

    def stats(self) -> SearchStats:
        return SearchStats(
            self.evaluations, self.cache_hits, self.discrete_combinations,
            self.pruned_incompatible, self.pruned_liquidity, self.continuous_sets,
        )


# --------------------------------------------------------------------------- #
# Certificado y verificación
# --------------------------------------------------------------------------- #


def verifier_evaluator(evaluate: LeverEvaluator) -> cv.Evaluator:
    """Adapta un ``LeverEvaluator`` al ``cert_verifier.Evaluator``: ``(escenario, palancas) -> céntimos por impuesto``."""

    def run(_scenario: tb.Scenario, levers: tuple[cv.AppliedLever, ...]) -> Mapping[tb.Tax, int]:
        return evaluate({lever.name: lever.value for lever in levers})

    return run


def verification_context_from_repo() -> tuple[Mapping[str, str], registry.GoldenRegistry]:
    """``(coverage, golden_registry)`` reales: la matriz de ``docs/COVERAGE.md`` y ``tests/golden_aeat/``.

    Es lo que debe pasar un llamador de producción; sin ello el verificador no cruza la cobertura.
    """
    return trust.load_coverage_states(), registry.default_registry()


def coverage_gaps(model: ObjectiveModel, coverage: Mapping[str, str]) -> dict[str, str]:
    """Módulos Catala del modelo que la matriz **no** acredita como ``validado_aeat``: módulo -> estado.

    Un módulo ausente de la matriz entra como ``"ausente"``: no declarar el estado no es un estado. Un
    modelo sin términos Catala no tiene huecos: no hay cobertura que cruzar.
    """
    gaps: dict[str, str] = {}
    for term in model.terms:
        if term.provenance is not tb.Provenance.CATALA or term.catala is None:
            continue
        state = coverage.get(term.catala.module)
        if state != trust.VALIDATED_STATE:
            gaps[term.catala.module] = state or "ausente"
    return gaps


def _coverage_message(gaps: Mapping[str, str]) -> str:
    shown = ", ".join(f"`{module}`: `{gaps[module]}`" for module in sorted(gaps))
    return (
        f"simulación incompleta: `docs/COVERAGE.md` no acredita como `{trust.VALIDATED_STATE}` los "
        f"módulos Catala del modelo ({shown}); sin Wave Gate (AGENTS.md §3) no hay cifra de producción "
        "que certificar"
    )


def _no_recommendation(search: _Search, baseline: tb.Scenario, coverage: Mapping[str, str] | None,
                       codes: Iterable[str], messages: Iterable[str]) -> NoRecommendation:
    return NoRecommendation(
        tuple(codes), tuple(messages), search.stats(), tb.scenario_trust_budget(baseline, coverage=coverage)
    )


def solve(
    model: ObjectiveModel,
    evaluate: LeverEvaluator,
    specs: Iterable[lv.LeverSpec],
    *,
    available_liquidity_cents: int,
    coverage: Mapping[str, str] | None = None,
    golden_registry: registry.GoldenRegistry | None = None,
    verifier_evaluate: LeverEvaluator | None = None,
    config: SolverConfig | None = None,
    require_coverage: bool = False,
) -> SolverOutcome:
    """Minimiza la carga total y devuelve una recomendación **verificada** o «sin recomendación verificada».

    ``verifier_evaluate`` es el evaluador con el que el verificador reevalúa baseline y candidato; por
    defecto ``evaluate`` sin la caché del solver (cada reevaluación llama de nuevo). Lo ideal en
    producción es una instancia independiente del backend Catala. ``coverage`` y ``golden_registry`` se
    pasan tal cual a ``verify_certificate`` (véase ``verification_context_from_repo``).

    ``coverage=None`` es el contrato de **laboratorio**: no cruza la matriz y una recomendación puede
    salir sin contraste de cobertura. ``require_coverage=True`` (que pone ``solve_in_production``, no se
    pasa a mano) cierra ese hueco: carga la matriz real si no se le da una, y si no hay matriz o algún
    módulo Catala del modelo no está ``validado_aeat`` devuelve ``NoRecommendation`` con
    ``COVERAGE_REQUIRED`` o ``SIMULATION_INCOMPLETE`` —sin cifras y sin recorrer el espacio de búsqueda—
    en lugar de certificar sobre una simulación incompleta.
    """
    if type(available_liquidity_cents) is not int or available_liquidity_cents < 0:
        raise ValueError("`available_liquidity_cents` debe ser un entero no negativo (céntimos)")
    if not isinstance(model, ObjectiveModel):
        raise TypeError("`model` debe ser un `ObjectiveModel`")
    by_name = lv.index_by_name(specs)  # CatalogError ante un catálogo incoherente
    catalog = lv.build_legal_catalog(by_name.values())
    config = config or SolverConfig()
    unknown = sorted(set(config.extra_breakpoints) - set(by_name))
    if unknown:
        raise ValueError(f"`extra_breakpoints` cita palancas fuera del catálogo: {', '.join(unknown)}")
    if require_coverage:
        coverage = trust.load_coverage_states() if coverage is None else coverage
        if golden_registry is None:
            golden_registry = registry.default_registry()

    search = _Search(by_name, model, evaluate, available_liquidity_cents, config)
    baseline_by_tax = search.by_tax({})
    baseline = model.scenario("baseline", baseline_by_tax)
    if require_coverage:
        if not coverage:  # `{}`: la matriz existe vacía o no existe; producción no la inventa
            return _no_recommendation(
                search, baseline, coverage, (COVERAGE_REQUIRED,),
                ("producción exige la matriz de `docs/COVERAGE.md`: sin estados de cobertura no hay "
                 "recomendación que certificar",),
            )
        gaps = coverage_gaps(model, coverage)
        if gaps:
            return _no_recommendation(search, baseline, coverage, (SIMULATION_INCOMPLETE,),
                                      (_coverage_message(gaps),))
    winner = search.best()
    if not winner or search.total(winner) >= sum(baseline_by_tax.values()):
        return _no_recommendation(
            search, baseline, coverage, (NO_IMPROVEMENT,),
            ("ninguna combinación de palancas dentro del dominio legal y de la liquidez baja estrictamente la carga total",),
        )
    spent = search.cash(winner)
    if spent > available_liquidity_cents:  # no debería ocurrir: se comprueba por si falla la poda
        return _no_recommendation(search, baseline, coverage, (SOLVER_INCONSISTENT,),
                                  (f"el ganador consume {spent} > {available_liquidity_cents}",))

    candidate_by_tax = search.by_tax(winner)
    candidate = model.scenario("candidate", candidate_by_tax)
    applied = tuple(by_name[n].applied(v) for n, v in winner.items())
    affected_out = tuple(sorted(
        {t for n in winner for t in by_name[n].affected_taxes} & model.out_of_scope, key=lambda t: t.value))
    certificate = cv.OptimizationCertificate(
        baseline=baseline,
        candidate=candidate,
        levers=applied,
        cash_cost_cents=spent,
        available_liquidity_cents=available_liquidity_cents,
        declared_baseline_total_cents=sum(baseline_by_tax.values()),
        declared_candidate_total_cents=sum(candidate_by_tax.values()),
        declared_saving_cents=sum(baseline_by_tax.values()) - sum(candidate_by_tax.values()),
        provenance_breakdown_shown=True,  # el resultado lleva el desglose por procedencia (`report`)
        affected_out_of_scope=affected_out,
    )
    verification = cv.verify_certificate(
        certificate,
        verifier_evaluator(verifier_evaluate or evaluate),
        legal_levers=catalog,
        coverage=coverage,
        golden_registry=golden_registry,
    )
    if not verification.ok or verification.verified is None:
        return _no_recommendation(search, baseline, coverage, verification.codes, verification.messages)

    verified = verification.verified
    recommendation = tb.Recommendation(baseline, candidate, tuple(a.name for a in applied), True, affected_out)
    return VerifiedRecommendation(
        actions=tuple(
            LeverAction(a.name, a.value, by_name[a.name].cash_cost_cents(a.value), by_name[a.name].legal_ref,
                        by_name[a.name].deadline, by_name[a.name].affected_taxes)
            for a in applied
        ),
        certificate=certificate,
        verification=verification,
        baseline_total_cents=verified.baseline_total_cents,
        candidate_total_cents=verified.candidate_total_cents,
        saving_cents=verified.saving_cents,
        cash_cost_cents=spent,
        available_liquidity_cents=available_liquidity_cents,
        roi=Fraction(verified.saving_cents, spent) if spent > 0 else None,
        delta_by_tax_cents=verified.delta_by_tax_cents,
        trust_budget=tb.recommendation_trust_budget(recommendation, coverage=coverage),
        report=tb.recommendation_to_json(recommendation, coverage=coverage),
        stats=search.stats(),
    )


def solve_in_production(
    model: ObjectiveModel,
    evaluate: LeverEvaluator,
    specs: Iterable[lv.LeverSpec],
    *,
    available_liquidity_cents: int,
    coverage: Mapping[str, str] | None = None,
    golden_registry: registry.GoldenRegistry | None = None,
    verifier_evaluate: LeverEvaluator | None = None,
    config: SolverConfig | None = None,
) -> SolverOutcome:
    """Vía de producción: la cobertura es obligatoria y la simulación incompleta se declara.

    ``coverage=None`` **no** desactiva el cruce: significa «la matriz real de ``docs/COVERAGE.md``»
    (``verification_context_from_repo``), de modo que un llamador no puede obtener una recomendación de
    producción olvidándose del argumento —el hueco que dejaba el defecto ``None`` de ``solve``—. Los tres
    únicos resultados posibles son:

    - ``VerifiedRecommendation``: todos los módulos Catala del modelo están ``validado_aeat`` en la matriz,
      los ``golden_cases`` se acreditan contra ``tests/golden_aeat/`` y el certificado pasa por
      ``verify_certificate``;
    - ``NoRecommendation`` con ``COVERAGE_REQUIRED``: la matriz no existe o está vacía (despliegue sin
      cobertura: no se certifica nada);
    - ``NoRecommendation`` con ``SIMULATION_INCOMPLETE``: algún módulo Catala del modelo no está
      ``validado_aeat``. El mensaje enumera módulo -> estado real y no se publica ninguna cifra ni se
      recorre el espacio de búsqueda: se evalúa el baseline (para el trust budget) y nada más.
    """
    return solve(
        model,
        evaluate,
        specs,
        available_liquidity_cents=available_liquidity_cents,
        coverage=coverage,
        golden_registry=golden_registry,
        verifier_evaluate=verifier_evaluate,
        config=config,
        require_coverage=True,
    )


# --------------------------------------------------------------------------- #
# Adaptador de engine/bridge.py
# --------------------------------------------------------------------------- #


def bridge_evaluator(
    case_for: Callable[[Mapping[str, int]], object],
    *,
    evaluate: Callable[[object], object] | None = None,
    state_output: str = "state_net_tax_liability",
    regional_output: str = "regional_net_tax_liability",
    other_taxes: Callable[[Mapping[str, int]], Mapping[tb.Tax, int]] | None = None,
) -> LeverEvaluator:
    """``LeverEvaluator`` sobre el backend C: ``bridge.evaluate(caso)`` -> IRPF estatal y autonómico.

    ``case_for(asignación)`` construye el caso (el perfil con las palancas aplicadas) que ``bridge.evaluate``
    ejecuta; este adaptador solo lee de su ``Assessment`` las dos cuotas líquidas (``Assessment.value``,
    céntimos). ``other_taxes(asignación)`` aporta los impuestos paramétricos (p. ej. cotizaciones) que el
    ``ObjectiveModel`` marque como cuantificados. ``evaluate`` permite inyectar cualquier otro evaluador
    con el mismo contrato (un doble determinista en los tests); por defecto es ``bridge.evaluate``, que
    se importa al primer uso y falla con ``BridgeUnavailable`` si no hay ``_target/c``. Una cuota ausente
    (``None``) es un error, no un 0.
    """

    def run(assignment: Mapping[str, int]) -> Mapping[tb.Tax, int]:
        evaluator = evaluate
        if evaluator is None:
            import bridge  # noqa: PLC0415 - perezoso: ``ctypes`` y el backend C solo hacen falta aquí

            evaluator = bridge.evaluate
        assessment = evaluator(case_for(assignment))
        state, regional = assessment.value(state_output), assessment.value(regional_output)  # type: ignore[attr-defined]
        if state is None or regional is None:
            raise SolverError(f"el puente no devolvió `{state_output}` o `{regional_output}` con {dict(assignment)!r}")
        out: dict[tb.Tax, int] = {tb.Tax.IRPF_ESTATAL: state, tb.Tax.IRPF_AUTONOMICO: regional}
        if other_taxes is not None:
            extra = other_taxes(assignment)
            clash = sorted(tb.Tax(tax).value for tax in extra if tb.Tax(tax) in out)
            if clash:  # un `update` silencioso cambiaría la cuota del puente sin avisar
                raise SolverError(
                    f"`other_taxes` no puede redefinir las cuotas que devuelve el puente: {', '.join(clash)}"
                )
            out.update({tb.Tax(tax): amount for tax, amount in extra.items()})
        return out

    return run
