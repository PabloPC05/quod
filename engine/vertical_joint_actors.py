"""Ejecución conjunta de la misma operación por actor y ejercicio, sobre los *scopes* ya fusionados.

La ruta vertical ya publica dos alternativas sueltas (`engine/vertical_joint_smoke.py`: retribución
del trabajo frente a donación genuina) en un solo ejercicio. Lo que faltaba es la lectura **conjunta**
que un caso real exige: la misma operación vista a la vez por los tres actores del perímetro —persona
física, sociedad y donante— y en los dos ejercicios del horizonte, con la caja declarada y su valor
actual neto, sin sumar totales incompletos y sin reordenar la cadena.

Qué publica, y qué no:

- **Términos por `(actor, ejercicio, impuesto)`**, con su estado y su evidencia: el IRPF estatal y
  autonómico del socio y el Impuesto sobre Sociedades salen de la cadena de Catala ejecutada; el ISD
  de la donación, también; el ISD del donante es `not_applicable` con su hecho (art. 5.b: el sujeto
  pasivo es el adquirente). Su IRPF no se publica: que la entrega de dinero no le genere una ganancia
  no lo acredita `sources/` —el art. 33.5.c LIRPF descarta la **pérdida**, no la ganancia— y el punto
  se declara en «Límites» en vez de afirmarse.
- **Caja declarada por actor y ejercicio** —hecho, no carga— y su **NVP** con un tipo de descuento
  *declarado* (`DISCOUNT_RATE`), aritmética exacta y un solo redondeo al final.
- **Ningún total**: el perímetro es parcial a propósito, así que `total_cents` es `None` en todas las
  filas y el `subtotal` solo suma lo determinado. Una carga incompleta no se presenta como carga, y
  la NVP de la carga no se publica mientras falte un ejercicio.
- **Ningún orden y ninguna `Recommendation`**: no hay dos opciones del mismo hecho que ordenar.

Tres reglas que el código hace mecánicas y que la prueba comprueba:

1. **Sin instantánea normativa del ejercicio, ni `determined` ni `not_applicable`.** Los ejercicios
   con *scopes* se derivan de `sources/MANIFEST.json` (`tax_year`), no de una lista escrita a mano:
   hoy solo 2026 está fijado, así que ningún término de 2027 se calcula con la ley de 2026 ni se
   rellena con la cifra del ejercicio anterior. Queda `unavailable`, con su motivo y su hueco (G-04).
   **La instantánea no basta: hacen falta hechos.** Un ejercicio modelado cuyos hechos no estén
   declarados (`DECLARED_FACT_EXERCISES`) se publica igual de vacío, porque reutilizar las fechas de
   2026 lo fecharía en un ejercicio que no es el suyo (art. 24.2 ISD, devengo de la donación).
2. **La cadena no se reordena.** Los términos de cada actor se publican en `CHAIN_ORDER`; el módulo
   lo comprueba y falla si alguien los ordena alfabéticamente (`irpf_autonomico` iría antes que
   `irpf_estatal`).
3. **El baseline es el de `main`, y se demuestra.** El delta se calcula contra
   `engine/vertical_joint_smoke.py` ejecutado tal cual, y `BaselineProof` registra que su *blob* de git
   coincide con `git rev-parse <main>:engine/vertical_joint_smoke.py` y que ningún otro fichero de
   `engine/` cambia en esta rama.

Nada de esto es una declaración ante la AEAT: el perfil es sintético, ningún módulo de la ruta está
en `validado_aeat` y no se emite ninguna `Recommendation`.
"""

from __future__ import annotations

import json
import subprocess
import sys
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent
if str(ENGINE_DIR) not in sys.path:  # pragma: no cover - depende de cómo se importe
    sys.path.insert(0, str(ENGINE_DIR))

import vertical_catala as vc  # noqa: E402
import vertical_facts as case_facts  # noqa: E402
import vertical_irpf as irpf  # noqa: E402
import vertical_joint_smoke as baseline_smoke  # noqa: E402
import vertical_ports as ports  # noqa: E402
import vertical_states as states  # noqa: E402

REPO_ROOT = ENGINE_DIR.parent
DOCUMENT = REPO_ROOT / "docs" / "vertical" / "JOINT_ACTORS.md"
MANIFEST = REPO_ROOT / "sources" / "MANIFEST.json"
BUILD_COMMAND = "LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build"
RUN_COMMAND = "LD_LIBRARY_PATH= nix develop --command python3 engine/vertical_joint_actors.py doc --write"

# Ficheros que esta rama añade a `engine/`: la prueba del baseline comprueba que el resto de módulos
# del motor es exactamente el de `main`, de modo que la ejecución del baseline es la de `main`.
BRANCH_ONLY_ENGINE_FILES: tuple[str, ...] = ("engine/vertical_joint_actors.py",)

EXERCISES: tuple[int, ...] = (2026, 2027)
BASE_EXERCISE = 2026
DISCOUNT_RATE = Fraction(6, 100)
DISCOUNT_TIMING = "flujo al cierre del ejercicio"

# Orden de la cadena. No es una lista de presentación: es la secuencia en la que la carga se
# publica, y ninguna tabla se ordena alfabéticamente.
CHAIN_ORDER: tuple[str, ...] = (
    "impuesto_sociedades",
    "irpf_estatal",
    "irpf_autonomico",
    "isd",
)

# Los identificadores que el contrato congela, en orden; el detalle (tipo y residencia) va aparte
# para que el perímetro se lea como una lista de actores y no como tres estructuras.
ACTORS: tuple[str, ...] = ("socio_a", "sociedad_x", "donante_d")

ACTOR_DETAILS: tuple[states.Actor, ...] = (
    states.Actor(id="socio_a", kind="persona_fisica", residence="GA"),
    states.Actor(id="sociedad_x", kind="sociedad", residence="comun"),
    states.Actor(id="donante_d", kind="persona_fisica", residence="GA"),
)

# Perímetro por actor: el mismo que la ruta publica para los hechos de esta operación. Se comprueba
# entero en cada ejercicio; un par omitido no se lee como «no hay impuesto».
JOINT_PERIMETER: dict[str, tuple[str, ...]] = {
    "socio_a": ("irpf_estatal", "irpf_autonomico", "isd"),
    "sociedad_x": ("impuesto_sociedades",),
    "donante_d": ("isd",),
}

# Hechos sintéticos de la operación, declarados (ninguno es una estimación).
SALARY_CENTS = 4_000_000
WITHHOLDING_CENTS = 800_000
SS_CENTS = 200_000
GIFT_CENTS = 4_000_000
ACCOUNTING_RESULT_CENTS = 9_000_000
NET_TURNOVER_CENTS = 120_000_000
TEST_ADJUSTMENT = ("W4-IS-03 (entrada de prueba sintética)", 500_000)
ACCRUAL_DATE = date(2026, 6, 30)

# Devengo declarado de la donación: art. 24.2 ISD («en las transmisiones lucrativas “inter vivos” el
# impuesto se devengará el día en que se cause o celebre el acto o contrato»). Es un hecho del perfil
# sintético, independiente del devengo de la retribución del trabajo (`ACCRUAL_DATE`) aunque en este
# perfil coincidan los dos días; `GIFT_EXERCISE` sale de esta fecha, y que el ejercicio se liquide
# exige además que esté en `DECLARED_FACT_EXERCISES`.
GIFT_ACCRUAL_DATE = date(2026, 6, 30)
GIFT_EXERCISE = GIFT_ACCRUAL_DATE.year
GIFT_ACCRUAL_REFERENCE = (
    "ISD art. 24.2: en las transmisiones lucrativas «inter vivos» el impuesto se devengará el día en "
    "que se cause o celebre el acto o contrato"
)

# Ejercicios cuyos hechos declara este módulo. **No es una lista escrita a mano**: se deriva de las
# fechas de los propios hechos (`declared_fact_exercises()`, más abajo), así que un ejercicio con
# instantánea normativa pero sin hechos propios se publica como hueco y nunca se rellena con las
# fechas de otro ejercicio. Se asigna al final del módulo, cuando los hechos ya existen.

# Motivo único del ejercicio sin instantánea: no se reescribe por término para que no se degrade en
# una frase distinta en cada fila.
UNMODELLED_REASON = (
    "el modelo de Catala fijado en `sources/MANIFEST.json` es la redacción de 2026: no hay *scopes* "
    "del ejercicio 2027, así que no se ejecuta la ley de 2026 como si fuera la de 2027 ni se copia la "
    "cifra del ejercicio anterior"
)
UNMODELLED_BLOCKED_BY: tuple[str, ...] = ("sources/MANIFEST.json", "G-04")

DONOR_REASON = (
    "el sujeto pasivo de la donación es el adquirente (art. 5.b ISD: «el donatario o el favorecido "
    "por ellas»), así que el donante no es contribuyente de este impuesto; su caja sí se publica. Su "
    "IRPF queda fuera del perímetro: `sources/` no transcribe ningún precepto que le excluya una "
    "ganancia —y ADR 012 §2 y ADR 024 deciden que la tiene (arts. 33.1, 34.1.a y 36 LIRPF) salvo en "
    "la donación del art. 20.6 ISD, por el art. 33.3.c LIRPF—, así que la ausencia de ganancia que se "
    "afirmaba aquí se retira y el punto se declara en «Límites»"
)


def _facts_gap_reason(exercise: int) -> str:
    """Motivo del ejercicio modelado cuyos hechos no están declarados.

    Se calcula sobre las fechas de los hechos, no sobre la lista publicada: aunque alguien declare un
    ejercicio en `DECLARED_FACT_EXERCISES`, el hueco sigue saliendo mientras los hechos no sean suyos.
    """
    declarados = ", ".join(str(item) for item in declared_fact_exercises())
    return (
        f"el ejercicio {exercise} tiene instantánea normativa pero los hechos declarados están "
        f"fechados en {declarados}: el caso del socio, el período del IS y el devengo de la donación "
        f"(art. 24.2 ISD) no se reutilizan para otra anualidad, porque fecharían el hecho en un "
        f"ejercicio que no es el suyo"
    )

# Perímetro deliberadamente parcial: mientras esta lista no esté vacía, ningún total se publica.
OUTSIDE_PERIMETER: tuple[tuple[str, str], ...] = (
    (
        "la instantánea normativa del ejercicio 2027",
        "`sources/MANIFEST.json` fija la redacción de 2026 y ningún módulo publica la de 2027, así "
        "que el segundo ejercicio del horizonte se queda sin cuota: G-04",
    ),
    (
        "cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2",
        "la ruta solo publica la líquida ordinaria cuando el hecho acredita que no procede ninguna "
        "bonificación ni deducción y que la entidad no tributa al art. 30 bis",
    ),
    (
        "pagos a cuenta y retenciones del IS (cuota a ingresar)",
        "arts. 40 y 41 LIS: el pago fraccionado —deuda tributaria en el art. 40.5— y la deducción de "
        "las retenciones, ingresos a cuenta y pagos fraccionados de la cuota líquida (art. 41) no "
        "tienen *scope*, así que la cuota líquida determinada no es la cuota a ingresar; el art. 17 "
        "LIS regula la valoración de las transmisiones lucrativas y societarias, no la liquidación "
        "del impuesto",
    ),
    (
        "cuota marginal de Seguridad Social (RETA y Régimen General)",
        "W4-SS-02, W4-SS-03 y W4-SS-07 siguen `pendiente`; la cotización acreditada está en la caja "
        "de la sociedad y en el rendimiento neto del trabajo, y de quién es —trabajador o empresa— "
        "es justo el punto que «Límites» declara bloqueado",
    ),
    (
        "IVA",
        "el perímetro no contiene entregas de bienes ni prestaciones de servicios del socio y los "
        "módulos de deducción siguen en esqueleto",
    ),
    (
        "deducciones y bonificaciones del ISD (la cuota tributaria a ingresar)",
        "el adaptador gallego publica la cuota tributaria del art. 22 ISD —la cuota íntegra del art. "
        "21 ISD, ya con la tarifa aplicable, por el coeficiente multiplicador— y no practica ninguna "
        "deducción ni bonificación: la deducción por doble imposición internacional (art. 23.1 ISD), "
        "las deducciones y bonificaciones que la comunidad puede aprobar (art. 23.2 ISD) y la "
        "bonificación del art. 23 bis ISD no tienen *scope*, así que la cuota publicada no es la "
        "cuota a ingresar; la ley del impuesto no prevé retenciones ni usa los términos «cuota "
        "líquida» y «cuota diferencial», que son del IRPF (art. 79 LIRPF)",
    ),
    (
        "IP/ITSGF, ITPAJD y tributos locales",
        "los hechos no acreditan patrimonio, inmuebles ni actividad sujeta a esos tributos",
    ),
)

# El perímetro no está cerrado por construcción: se deriva de la lista de arriba y no de una variable
# que alguien pueda poner a `True`.
PERIMETER_COMPLETE = not OUTSIDE_PERIMETER

LIMITS: tuple[str, ...] = (
    "ningún módulo está en `validado_aeat`: el estado que se publica es el de `docs/COVERAGE.md` del "
    "ejercicio, leído en el momento, y `auditado` es el techo",
    "el ejercicio 2027 no tiene instantánea normativa en este repositorio: sus términos fiscales son "
    "`unavailable`, también los del donante, porque afirmar una no sujeción en 2027 exige leer la ley "
    "de 2027",
    "el perímetro es parcial: los pagos a cuenta y las retenciones del IS (arts. 40 y 41), las "
    "deducciones y bonificaciones del ISD (arts. 23 y 23 bis) y la cuota marginal de Seguridad Social "
    "no están modelados, así que el subtotal no es la carga y el total no se publica",
    "el IRPF del donante queda fuera del perímetro y sin afirmar: el art. 5.b ISD sostiene que no es "
    "contribuyente del ISD, pero de la donación de dinero `sources/` no excluye ninguna ganancia "
    "—ninguna letra del art. 33.3 LIRPF cubre una entrega de dinero «inter vivos» y el art. 33.5.c "
    "LIRPF descarta la **pérdida**, no la ganancia—; ADR 012 §2 y ADR 024 deciden que el donante sí "
    "tiene ganancia patrimonial (arts. 33.1, 34.1.a y 36 LIRPF) salvo en la donación del art. 20.6 "
    "ISD, que es la excepción del art. 33.3.c LIRPF, y esa magnitud no tiene *scope* en esta ruta, "
    "así que la afirmación que se publicaba («no le genera ganancia patrimonial») se retira en vez de "
    "sostenerse sin fuente",
    "el devengo de la donación es un hecho declarado del perfil (`GIFT_ACCRUAL_DATE`, "
    f"{GIFT_ACCRUAL_DATE.isoformat()}, art. 24.2 ISD) y **el puerto no lo recibe**: `GiftTaxFacts` no "
    "tiene fecha y `PortRequest` solo lleva actor, ejercicio y hechos sueltos, así que la cadena "
    "gallega liquida la cuota sin comprobar la fecha; el ISD no conoce «ejercicios» —solo la fecha de "
    "devengo—, de modo que asignar el acto a su año es del llamador, y aquí se hace con "
    "`GIFT_EXERCISE` y se publica con el término",
    "la cotización de 2.000,00 del hecho es la misma que la cadena del IRPF recibe como gasto "
    "deducible del trabajo del socio (art. 19.2.a LIRPF) y la que sale de la caja de la sociedad "
    "(§3 del contrato congelado): `sources/` transcribe el art. 19.2.a sin decir si esas "
    "cotizaciones son las del trabajador o las de la empresa, el reparto se remite a la LPGE (LGSS "
    "art. 145.1) y ADR 016 lo trata como parámetro del llamador, así que la titularidad queda "
    "**bloqueada** y no se corrige ninguno de los dos lados —cambiar la caja cruzaría el contrato "
    "congelado y el esperado del Oracle ciego; quitar la deducción cambiaría los términos del IRPF "
    "y rompería el Δ=0 contra el baseline de `main`—",
    "la NVP se calcula sobre la caja declarada con un tipo de descuento que es un supuesto del perfil "
    "sintético (`DISCOUNT_RATE`), no un tipo del BOE; no se descuenta ningún hueco como si fuera cero",
    "la corrección del IS es una entrada de prueba, no la salida de su ticket `W4-IS-03`",
    "el perfil es sintético y genérico: no hay datos de personas ni de sociedades reales",
    "no se emite ninguna `Recommendation` y `ordering_allowed` es `False`: la ejecución compara la "
    "misma operación en dos ejercicios, no dos opciones del mismo hecho",
)


# --------------------------------------------------------------------------- #
# Caja declarada
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class CashFact:
    """Un movimiento de caja declarado por un actor en un ejercicio. No es carga, nunca se suma."""

    actor: str
    exercise: int
    concept: str
    amount_cents: int
    detail: str = ""

    def as_json(self) -> dict[str, object]:
        return {
            "actor": self.actor,
            "exercise": self.exercise,
            "concept": self.concept,
            "amount_cents": self.amount_cents,
            "detail": self.detail,
        }


def cash_facts() -> tuple[CashFact, ...]:
    """Caja de la operación: el mismo importe en cada ejercicio porque es la misma operación.

    Las tres filas son hechos declarados del perfil sintético. El signo dice la dirección del dinero
    para ese actor; ninguna de ellas es una cuota.
    """
    facts: list[CashFact] = []
    for exercise in EXERCISES:
        facts.append(
            CashFact(
                actor="socio_a",
                exercise=exercise,
                concept="salario_bruto",
                amount_cents=SALARY_CENTS,
                detail=(
                    "el socio cobra el salario bruto de la retribución del trabajo; la retención de "
                    "8.000,00 es un pago a cuenta y no se resta de esta caja"
                ),
            )
        )
        facts.append(
            CashFact(
                actor="sociedad_x",
                exercise=exercise,
                concept="salario_y_cotizacion",
                amount_cents=-(SALARY_CENTS + SS_CENTS),
                detail=(
                    "salario bruto y la cotización de 2.000,00 que la sociedad ingresa con él, una "
                    "sola vez en la caja (§3 del contrato congelado); de quién es esa cotización "
                    "—trabajador o empresa— no lo acredita `sources/` y queda declarado en «Límites»"
                ),
            )
        )
        facts.append(
            CashFact(
                actor="donante_d",
                exercise=exercise,
                concept="donacion_entregada",
                amount_cents=-GIFT_CENTS,
                detail=(
                    "entrega de la donación en efectivo, con devengo declarado el "
                    f"{GIFT_ACCRUAL_DATE.isoformat()} (art. 24.2 ISD): es su caja, no una cuota"
                    + (
                        ""
                        if exercise == GIFT_EXERCISE
                        else "; esta fila repite la misma operación en el horizonte, no es una "
                        "segunda donación"
                    )
                ),
            )
        )
    return tuple(facts)


@dataclass(frozen=True)
class CashPosition:
    """Caja de un actor en un ejercicio: suma con signo de sus flujos declarados."""

    actor: str
    exercise: int
    facts: tuple[CashFact, ...] = ()

    def net_cents(self) -> int | None:
        if not self.facts:
            return None
        return sum(fact.amount_cents for fact in self.facts)

    def as_json(self) -> dict[str, object]:
        return {
            "actor": self.actor,
            "exercise": self.exercise,
            "net_cents": self.net_cents(),
            "facts": [fact.as_json() for fact in self.facts],
        }


# --------------------------------------------------------------------------- #
# Valor actual neto
# --------------------------------------------------------------------------- #


def _discount_factor(exercise: int) -> Fraction:
    """(1 + r) ** -(e - base), exacto: el descuento no se hace con `float`."""
    exponent = exercise - BASE_EXERCISE
    factor = Fraction(1) + DISCOUNT_RATE
    if exponent >= 0:
        return Fraction(1) / factor**exponent
    return factor ** (-exponent)


def _round_half_up(value: Fraction) -> int:
    """Un solo redondeo, a céntimos, mitad hacia arriba en valor absoluto (regla declarada)."""
    sign = -1 if value < 0 else 1
    magnitude = abs(value)
    whole = magnitude.numerator // magnitude.denominator
    remainder = magnitude - whole
    rounded = whole + (1 if remainder >= Fraction(1, 2) else 0)
    return sign * rounded


@dataclass(frozen=True)
class NetPresentValue:
    """NVP de una serie (`caja` o `carga`) de un actor sobre el horizonte declarado."""

    actor: str
    series: str  # "caja" | "carga"
    per_exercise: tuple[tuple[int, int | None], ...]
    state: states.State
    value_cents: int | None
    reason: str = ""

    def as_json(self) -> dict[str, object]:
        return {
            "actor": self.actor,
            "series": self.series,
            "rate": f"{DISCOUNT_RATE.numerator}/{DISCOUNT_RATE.denominator}",
            "base_exercise": BASE_EXERCISE,
            "timing": DISCOUNT_TIMING,
            "per_exercise": [list(item) for item in self.per_exercise],
            "state": self.state.value,
            "value_cents": self.value_cents,
            "reason": self.reason,
        }


def net_present_value(actor: str, series: str, values: dict[int, int | None]) -> NetPresentValue:
    """NVP exacta, o `unavailable` si falta un ejercicio del horizonte.

    Una serie incompleta no produce un número: descontar un hueco como cero sería inventar la parte
    que falta, y presentar la suma de lo presente como valor actual neto sería contarla dos veces.
    """
    per_exercise = tuple((exercise, values.get(exercise)) for exercise in EXERCISES)
    missing = [exercise for exercise, value in per_exercise if value is None]
    if missing:
        return NetPresentValue(
            actor=actor,
            series=series,
            per_exercise=per_exercise,
            state=states.State.UNAVAILABLE,
            value_cents=None,
            reason=(
                f"sin NVP de la {series}: falta el valor de "
                + ", ".join(str(exercise) for exercise in missing)
                + " en el horizonte; un hueco no se descuenta como cero"
            ),
        )
    total = sum(
        Fraction(value) * _discount_factor(exercise) for exercise, value in per_exercise if value
    )
    return NetPresentValue(
        actor=actor,
        series=series,
        per_exercise=per_exercise,
        state=states.State.DETERMINED,
        value_cents=_round_half_up(total),
        reason="",
    )


# --------------------------------------------------------------------------- #
# Términos, carga y delta
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class ActorExerciseRun:
    """Un actor en un ejercicio: sus términos en `CHAIN_ORDER` y si la cadena se ejecutó."""

    actor: str
    exercise: int
    terms: tuple[states.Term, ...]
    notes: tuple[str, ...] = ()
    executed: bool = False

    def subtotal_cents(self) -> int:
        """Suma **solo** de los términos determinados. Se llama subtotal, no carga."""
        return sum(
            term.amount_cents or 0 for term in self.terms if term.state is states.State.DETERMINED
        )

    def determined_terms(self) -> tuple[states.Term, ...]:
        return tuple(term for term in self.terms if term.state is states.State.DETERMINED)

    def disappearing(self) -> tuple[states.Term, ...]:
        """Términos que necesitan una cifra para que la carga exista y no la tienen."""
        return tuple(
            term
            for term in self.terms
            if term.state in (states.State.UNAVAILABLE, states.State.CONDITIONAL)
        )

    def as_json(self) -> dict[str, object]:
        return {
            "actor": self.actor,
            "exercise": self.exercise,
            "executed": self.executed,
            "terms": [_term_json(term) for term in self.terms],
            "notes": list(self.notes),
        }


def _term_json(term: states.Term) -> dict[str, object]:
    return {
        "tax": term.tax,
        "actor": term.actor,
        "exercise": term.exercise,
        "state": term.state.value,
        "amount_cents": term.amount_cents,
        "label": term.label,
        "reason": term.reason,
        "condition": term.condition,
        "blocked_by": list(term.blocked_by),
        "evidence": [item.as_json() for item in term.evidence],
    }


@dataclass(frozen=True)
class BurdenPosition:
    """Carga de un actor en un ejercicio: subtotal de lo determinado y total (o `None`)."""

    actor: str
    exercise: int
    subtotal_cents: int
    total_cents: int | None
    blockers: tuple[str, ...] = ()
    note: str = ""

    def as_json(self) -> dict[str, object]:
        return {
            "actor": self.actor,
            "exercise": self.exercise,
            "subtotal_cents": self.subtotal_cents,
            "total_cents": self.total_cents,
            "blockers": list(self.blockers),
            "note": self.note,
        }


@dataclass(frozen=True)
class BaselineDelta:
    """Diferencia de un término entre la ejecución conjunta y el baseline de `main`."""

    tax: str
    actor: str
    exercise: int
    baseline_alternative: str | None
    baseline_cents: int | None
    joint_cents: int | None
    state: states.State
    note: str = ""

    @property
    def delta_cents(self) -> int | None:
        if self.baseline_cents is None or self.joint_cents is None:
            return None
        return self.joint_cents - self.baseline_cents

    def as_json(self) -> dict[str, object]:
        return {
            "tax": self.tax,
            "actor": self.actor,
            "exercise": self.exercise,
            "baseline_alternative": self.baseline_alternative,
            "baseline_cents": self.baseline_cents,
            "joint_cents": self.joint_cents,
            "delta_cents": self.delta_cents,
            "state": self.state.value,
            "note": self.note,
        }


@dataclass(frozen=True)
class BaselineProof:
    """Prueba de que el baseline ejecutado es el de `main` y no una copia de esta rama."""

    main_commit: str
    module: str
    module_sha256: str
    main_module_sha256: str
    unchanged_since_main: bool
    engine_files_only_this_branch: tuple[str, ...] = ()

    def as_json(self) -> dict[str, object]:
        return {
            "main_commit": self.main_commit,
            "module": self.module,
            "module_sha256": self.module_sha256,
            "main_module_sha256": self.main_module_sha256,
            "unchanged_since_main": self.unchanged_since_main,
            "engine_files_only_this_branch": list(self.engine_files_only_this_branch),
        }


@dataclass(frozen=True)
class Perimeter:
    """El perímetro que la ejecución comprueba entero, y lo que deja fuera a propósito."""

    taxes_by_actor: dict[str, tuple[str, ...]]
    complete: bool
    outside: tuple[tuple[str, str], ...]

    def as_json(self) -> dict[str, object]:
        return {
            "taxes_by_actor": {actor: list(taxes) for actor, taxes in self.taxes_by_actor.items()},
            "complete": self.complete,
            "outside": [{"item": item, "why": why} for item, why in self.outside],
        }


@dataclass(frozen=True)
class JointActors:
    """La ejecución completa: por actor y ejercicio, con caja, NVP, carga y delta."""

    runs: tuple[ActorExerciseRun, ...]
    cash: tuple[CashPosition, ...]
    npv: tuple[NetPresentValue, ...]
    burden: tuple[BurdenPosition, ...]
    deltas: tuple[BaselineDelta, ...]
    baseline: BaselineProof
    notes: tuple[str, ...] = ()
    limits: tuple[str, ...] = LIMITS
    ordering_allowed: bool = False

    @property
    def perimeter(self) -> Perimeter:
        return Perimeter(
            taxes_by_actor=dict(JOINT_PERIMETER),
            complete=PERIMETER_COMPLETE,
            outside=OUTSIDE_PERIMETER,
        )

    def run_of(self, actor: str, exercise: int) -> ActorExerciseRun:
        for run in self.runs:
            if run.actor == actor and run.exercise == exercise:
                return run
        raise KeyError(f"sin ejecución para {actor} en {exercise}")

    def npv_of(self, actor: str, series: str) -> NetPresentValue:
        for item in self.npv:
            if item.actor == actor and item.series == series:
                return item
        raise KeyError(f"sin NVP de {series} para {actor}")

    def as_json(self) -> dict[str, object]:
        return {
            "generated_by": "engine/vertical_joint_actors.py",
            "commit": vc.repo_commit(),
            "backend": vc.BACKEND,
            "build_command": BUILD_COMMAND,
            "module_sha256": module_sha256(),
            "actors": [actor.as_json() for actor in ACTOR_DETAILS],
            "exercises": list(EXERCISES),
            "base_exercise": BASE_EXERCISE,
            "modelled_exercises": list(MODELLED_EXERCISES),
            "discount": {
                "rate": f"{DISCOUNT_RATE.numerator}/{DISCOUNT_RATE.denominator}",
                "base_exercise": BASE_EXERCISE,
                "timing": DISCOUNT_TIMING,
                "rounding": "un solo redondeo al final, a céntimos, mitad hacia arriba",
                "nature": "supuesto declarado del perfil sintético, no un tipo del BOE",
            },
            "perimeter": self.perimeter.as_json(),
            "runs": [run.as_json() for run in self.runs],
            "cash": [item.as_json() for item in self.cash],
            "npv": [item.as_json() for item in self.npv],
            "burden": [item.as_json() for item in self.burden],
            "baseline": self.baseline.as_json(),
            "deltas": [item.as_json() for item in self.deltas],
            "ordering_allowed": self.ordering_allowed,
            "notes": list(self.notes),
            "limits": list(self.limits),
        }


# --------------------------------------------------------------------------- #
# Hechos del caso (declarados uno a uno)
# --------------------------------------------------------------------------- #


def _person() -> case_facts.Person:
    return case_facts.Person(
        id="socio_a",
        birth_date=date(1981, 3, 10),
        residence="GA",
        residence_evidence="certificado sintético de residencia fiscal",
        exercise=BASE_EXERCISE,
    )


def _company() -> case_facts.Company:
    return case_facts.Company(
        id="sociedad_x",
        unlisted=True,
        registered_office="comun",
        prior_year_net_turnover_cents=NET_TURNOVER_CENTS,
    )


def _case() -> case_facts.Case:
    """El caso del socio: la retribución del trabajo real, en el ejercicio modelado."""
    return case_facts.Case(
        exercise=BASE_EXERCISE,
        accrual_date=date(BASE_EXERCISE, 12, 31),
        person=_person(),
        company=_company(),
        compensation=case_facts.Compensation(
            contract_kind="laboral",
            functions="dirección financiera de la sociedad",
            exclusive=False,
            work_performed=True,
            accrual_date=ACCRUAL_DATE,
            exigibility_date=ACCRUAL_DATE,
            payment_date=ACCRUAL_DATE,
            gross_cents=SALARY_CENTS,
            withholding_cents=WITHHOLDING_CENTS,
            social_security_cents=SS_CENTS,
        ),
    )


def _company_facts() -> ports.CompanyTaxFacts:
    """Hechos del IS declarados uno a uno: la certificación del agregado, la ausencia de reversión,
    el límite del art. 26.1, los dos cierres del período, la no aplicación del art. 105 y el caso nulo
    del art. 30.2. Un `None` sería «no consta» y el puerto no ejecutaría la cadena."""
    return ports.CompanyTaxFacts(
        accounting_result_cents=ACCOUNTING_RESULT_CENTS,
        net_turnover_previous_period_cents=NET_TURNOVER_CENTS,
        adjustments=(TEST_ADJUSTMENT,),
        adjustments_certified_complete=True,
        reversal_of_non_deductible_expense_applies=False,
        prior_period_loss_offset_cents=0,
        loss_offset_limit_certified=True,
        entity_meets_article_101=False,
        entity_is_newly_created=False,
        positive_base_period_ordinal_as_new_entity=0,
        entity_is_asset_holding=False,
        tax_period_start_date=date(BASE_EXERCISE, 1, 1),
        tax_period_end_date=date(BASE_EXERCISE, 12, 31),
        entity_applies_article_105=False,
        net_tax_adjustments_certified_nil=True,
        entity_subject_to_article_30_bis=False,
    )


def _gift_facts() -> ports.GiftTaxFacts:
    """Hechos de la donación genuina y separable: liberalidad, aceptación, ausencia de méritos y de
    contraprestación, título que no es sucesorio ni de seguro, parentesco del art. 20.2, patrimonio
    preexistente y competencia gallega acreditada."""
    return ports.GiftTaxFacts(
        asset_value_cents=GIFT_CENTS,
        deductible_charges_cents=0,
        deductible_debts_cents=0,
        relationship_group="GroupII",
        preexisting_wealth_cents=0,
        state_reductions=(),
        regional_reductions=(),
        regional_reductions_regulated=True,
        regional_regulation_applicable=True,
        regional_scale_approved=True,
        regional_coefficients_approved=True,
        donation_formalized_in_public_deed=True,
        liberality_proven=True,
        donee_acceptance_proven=True,
        merit_or_service_rendered_to_donor=False,
        service_constitutes_payable_debt=False,
        donee_bears_charge_below_value=False,
        onerous_consideration_paid=False,
        title_is_succession_or_life_insurance=False,
        assets_covered_by_article_20_6=False,
        recipient_is_legal_person=False,
        recipient_is_physical_person=True,
        real_obligation_to_contribute=False,
        real_estate_located_abroad=False,
        taxpayer_or_donor_not_resident=False,
    )


def declared_fact_exercises() -> tuple[int, ...]:
    """Ejercicios que cubren los hechos declarados, **leídos de los propios hechos**.

    El caso del socio (su `exercise` y sus tres fechas), el período del IS (sus dos cierres) y el
    devengo de la donación (art. 24.2 ISD) tienen que caer en el mismo año: si no caen, no hay un
    ejercicio que liquidar y el módulo lo dice en vez de elegir uno. Es lo que impide que un ejercicio
    nuevo se liquide con las fechas de 2026 solo porque alguien lo apunte en una lista.
    """
    case = _case()
    company = _company_facts()
    years = {
        case.exercise,
        case.accrual_date.year,
        case.compensation.accrual_date.year,
        case.compensation.exigibility_date.year,
        case.compensation.payment_date.year,
        company.tax_period_start_date.year,
        company.tax_period_end_date.year,
        GIFT_EXERCISE,
    }
    if len(years) != 1:
        raise ValueError(
            "los hechos declarados no caen en un solo ejercicio: "
            + ", ".join(str(year) for year in sorted(years))
        )
    return tuple(exercise for exercise in EXERCISES if exercise in years)


# Constante publicada: es la derivada de los hechos (hoy `(2026,)`). El guarda de `run_actor_exercise`
# no la usa —usa la función—, así que editar la lista no convierte un hueco en una cifra prestada.
DECLARED_FACT_EXERCISES: tuple[int, ...] = declared_fact_exercises()


# --------------------------------------------------------------------------- #
# Ejecución
# --------------------------------------------------------------------------- #


def modeled_exercises() -> tuple[int, ...]:
    """Ejercicios del horizonte con instantánea normativa fijada, leída de `sources/MANIFEST.json`.

    Se deriva del fichero y no de una constante escrita a mano: el día que entre la redacción de
    2027, esta función devuelve 2027 sin que haya que tocarla. Ver el ejercicio no es poder
    liquidarlo: hacen falta también **hechos declarados** para él (`DECLARED_FACT_EXERCISES`), y
    mientras no los haya el horizonte publica el hueco de ese ejercicio, no una cifra de 2026 con
    fecha de 2026. La promesa es la que el código cumple, y se comprueba en las pruebas.
    """
    try:
        payload = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return ()
    years = {
        int(norm["tax_year"])
        for norm in payload.get("norms", ())
        if isinstance(norm, dict) and norm.get("tax_year") is not None
    }
    return tuple(exercise for exercise in EXERCISES if exercise in years)


# Constante del contrato, derivada una vez del `MANIFEST`: hoy `(2026,)`.
MODELLED_EXERCISES: tuple[int, ...] = modeled_exercises()


def module_sha256() -> dict[str, str]:
    """Huella de los módulos que la ejecución toca, tomada del fichero real."""
    names = sorted(
        {
            "Lis_taxable_base",
            "Lis_tax_rate",
            "Lis_gross_tax",
            "Lis_net_tax",
            "Galicia_isd_ordinary_liquidation",
        }
    )
    return {name: vc.module_sha256(name) for name in names}


def _unmodelled_terms(actor: str, exercise: int) -> tuple[states.Term, ...]:
    """Sin instantánea del ejercicio no hay cadena: todas las piezas del actor quedan sin cifra."""
    return tuple(
        states.Term(
            tax=tax,
            actor=actor,
            exercise=exercise,
            state=states.State.UNAVAILABLE,
            amount_cents=None,
            reason=UNMODELLED_REASON,
            blocked_by=UNMODELLED_BLOCKED_BY,
            label="ejercicio sin instantánea normativa",
        )
        for tax in JOINT_PERIMETER[actor]
    )


def _donor_term(exercise: int) -> states.Term:
    return states.Term(
        tax="isd",
        actor="donante_d",
        exercise=exercise,
        state=states.State.NOT_APPLICABLE,
        amount_cents=None,
        reason=DONOR_REASON,
        evidence=(
            states.Evidence(
                kind="hecho",
                reference="hechos del caso: donación de dinero del ascendiente al socio",
                detail=DONOR_REASON,
            ),
            states.Evidence(
                kind="hecho",
                reference=f"devengo declarado de la donación: {GIFT_ACCRUAL_DATE.isoformat()}",
                detail=GIFT_ACCRUAL_REFERENCE,
            ),
        ),
        label="el donante no es contribuyente del ISD; su IRPF queda fuera del perímetro",
    )


def _undeclared_facts_terms(actor: str, exercise: int) -> tuple[states.Term, ...]:
    """Ejercicio modelado cuyos hechos no se declaran: hueco por término, sin heredar otro año."""
    return tuple(
        states.Term(
            tax=tax,
            actor=actor,
            exercise=exercise,
            state=states.State.UNAVAILABLE,
            amount_cents=None,
            reason=(
                _facts_gap_reason(exercise)
                + (
                    f"; el devengo declarado de la donación es el "
                    f"{GIFT_ACCRUAL_DATE.isoformat()}"
                    if tax == "isd"
                    else ""
                )
            ),
            blocked_by=("hechos del caso",) + (("ISD art. 24.2",) if tax == "isd" else ()),
            label="ejercicio modelado sin hechos declarados",
        )
        for tax in JOINT_PERIMETER[actor]
    )


def run_actor_exercise(actor: str, exercise: int) -> ActorExerciseRun:
    """Ejecuta el perímetro de un actor en un ejercicio, o publica el hueco del ejercicio.

    Dos huecos distintos y ninguno se rellena: sin instantánea normativa del ejercicio (G-04) y sin
    hechos fechados en él. La cadena solo corre cuando el ejercicio tiene las dos cosas.
    """
    if exercise not in MODELLED_EXERCISES:
        return ActorExerciseRun(
            actor=actor,
            exercise=exercise,
            terms=_unmodelled_terms(actor, exercise),
            notes=(UNMODELLED_REASON,),
            executed=False,
        )
    # Se comprueba contra los hechos y no contra la constante publicada: cambiar la lista no convierte
    # las fechas de 2026 en hechos de otro ejercicio.
    if exercise not in declared_fact_exercises():
        return ActorExerciseRun(
            actor=actor,
            exercise=exercise,
            terms=_undeclared_facts_terms(actor, exercise),
            notes=(_facts_gap_reason(exercise),),
            executed=False,
        )

    terms: list[states.Term] = []
    notes: list[str] = []

    if actor == "socio_a":
        try:
            assessment = irpf.assess(_case())
        except (irpf.FactsIncomplete, vc.BridgeUnavailable, vc.ScopeError) as error:
            terms.extend(
                states.Term(
                    tax=tax,
                    actor=actor,
                    exercise=exercise,
                    state=states.State.UNAVAILABLE,
                    amount_cents=None,
                    reason=f"la cadena del IRPF no se pudo ejecutar: {error}",
                    blocked_by=("clerk-build",),
                )
                for tax in ("irpf_estatal", "irpf_autonomico")
            )
            notes.append(f"IRPF no ejecutado: {error}")
        else:
            terms.extend(assessment.terms)
            notes.extend(assessment.notes)

        gift_result = ports.CatalaGiftTaxPort(_gift_facts()).gift_tax(
            ports.PortRequest(actor=actor, exercise=exercise)
        )
        terms.append(
            gift_result.as_term(
                "isd",
                actor,
                exercise,
                "cuota del ISD de la donación (adaptador gallego; sujeto pasivo del art. 5.b) "
                f"como hecho; devengo declarado el {GIFT_ACCRUAL_DATE.isoformat()})",
            )
        )
        if gift_result.amount_cents is not None:
            notes.append("la cuota del ISD sale del adaptador gallego; la base no se recalcula aquí")

    elif actor == "sociedad_x":
        company_result = ports.CatalaCompanyTaxPort(_company_facts()).company_tax(
            ports.PortRequest(actor=actor, exercise=exercise)
        )
        terms.append(
            company_result.as_term(
                "impuesto_sociedades",
                actor,
                exercise,
                "Impuesto sobre Sociedades del ejercicio (base, régimen de tipos, cuota íntegra y "
                "cuota líquida ordinaria; no es la cuota a ingresar)",
            )
        )

    elif actor == "donante_d":
        terms.append(_donor_term(exercise))
        notes.append(
            "la caja del donante se publica (entrega de la donación) y su cuota no existe: una "
            "ausencia afirmada no se suma ni se rellena con cero"
        )

    else:  # pragma: no cover - el perímetro es cerrado
        raise ValueError(f"actor fuera del perímetro: {actor}")

    ordered = _in_chain_order(actor, terms)
    _assert_terms_of_exercise(actor, exercise, ordered)
    return ActorExerciseRun(
        actor=actor,
        exercise=exercise,
        terms=ordered,
        notes=tuple(notes),
        executed=True,
    )


def _in_chain_order(actor: str, terms: list[states.Term]) -> tuple[states.Term, ...]:
    """Publica los términos en `CHAIN_ORDER` y falla si el orden no casa con el perímetro.

    No es cosmética: ordenar por nombre pondría `irpf_autonomico` antes que `irpf_estatal` y la
    lectura de la cadena dejaría de ser la de la liquidación.
    """
    expected = [tax for tax in CHAIN_ORDER if tax in JOINT_PERIMETER[actor]]
    published = [term.tax for term in terms]
    if sorted(published) != sorted(expected) or len(set(published)) != len(published):
        raise ValueError(
            f"el perímetro de {actor} no se publica entero: esperado {expected}, publicado {published}"
        )
    by_tax = {term.tax: term for term in terms}
    return tuple(by_tax[tax] for tax in expected)


def _assert_terms_of_exercise(actor: str, exercise: int, terms: tuple[states.Term, ...]) -> None:
    """Falla si algún término publicado no está fechado en el ejercicio que se pide.

    No es cosmética: la cadena del IRPF y los puertos ejecutan hoy los hechos del ejercicio base, así
    que un término que saliera sellado con otro año —o calculado con los hechos de 2026 y etiquetado
    2027— se leería como cifra buena del ejercicio pedido. Cuando etiqueta y run no casan, el módulo
    se detiene: publicar un hueco es correcto, publicar una cifra de otro ejercicio no.
    """
    ajenos = [f"{term.tax} en {term.exercise}" for term in terms if term.exercise != exercise]
    if ajenos:
        raise ValueError(
            f"{actor} en {exercise}: la cadena devolvió términos fechados en otro ejercicio "
            f"({', '.join(ajenos)}); no se publica una cifra de un año que no es el que se pide"
        )


def cash_positions() -> tuple[CashPosition, ...]:
    facts = cash_facts()
    positions: list[CashPosition] = []
    for exercise in EXERCISES:
        for actor in ACTORS:
            selected = tuple(
                fact for fact in facts if fact.actor == actor and fact.exercise == exercise
            )
            positions.append(CashPosition(actor=actor, exercise=exercise, facts=selected))
    return tuple(positions)


def burden_positions(runs: tuple[ActorExerciseRun, ...]) -> tuple[BurdenPosition, ...]:
    """Subtotal de lo determinado y total: `None` mientras el perímetro no esté cerrado."""
    positions: list[BurdenPosition] = []
    for run in runs:
        blockers = [
            f"{term.tax} de {run.actor} en {run.exercise}: {term.state.value}"
            for term in run.disappearing()
        ]
        if not PERIMETER_COMPLETE:
            blockers.append(
                "el perímetro es parcial: falta "
                + ", ".join(item for item, _ in OUTSIDE_PERIMETER)
                + "; el subtotal no es la carga total"
            )
        note = ""
        if not run.determined_terms():
            note = (
                "no hay ningún término determinado: el 0,00 del subtotal no es una cuota cero, es "
                "la ausencia de términos sumables"
            )
        positions.append(
            BurdenPosition(
                actor=run.actor,
                exercise=run.exercise,
                subtotal_cents=run.subtotal_cents(),
                total_cents=None if blockers else run.subtotal_cents(),
                blockers=tuple(blockers),
                note=note,
            )
        )
    return tuple(positions)


def _git(*args: str) -> str:
    try:
        completed = subprocess.run(
            ["git", "-C", str(REPO_ROOT), *args],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):  # pragma: no cover - entorno sin git
        return ""
    return completed.stdout.strip() if completed.returncode == 0 else ""


def _main_ref() -> str:
    """Ref de `main` contra la que se compara.

    Se prefiere `origin/main`, que es la rama del repositorio tal como está publicada, y solo si no
    hay remoto se usa `main` local: un `main` local retrasado no es el baseline de la PR. La ref
    elegida se escribe en el documento, no se adivina.
    """
    for ref in ("origin/main", "main"):
        if _git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"):
            return ref
    return "main"


def baseline_proof() -> BaselineProof:
    """Prueba mecánica de que el baseline ejecutado es el de `main`."""
    ref = _main_ref()
    module = "engine/vertical_joint_smoke.py"
    local = _git("hash-object", module)
    upstream = _git("rev-parse", f"{ref}:{module}")
    changed = tuple(
        line for line in _git("diff", "--name-only", ref, "--", "engine/").splitlines() if line
    )
    untouched = all(path in BRANCH_ONLY_ENGINE_FILES for path in changed)
    return BaselineProof(
        main_commit=_git("rev-parse", ref),
        module=module,
        module_sha256=local,
        main_module_sha256=upstream,
        unchanged_since_main=bool(local) and local == upstream and untouched,
        engine_files_only_this_branch=changed,
    )


def _baseline_alternatives() -> dict[str, baseline_smoke.AlternativeRun]:
    """El baseline, ejecutado tal cual: A (retribución del trabajo) y B (donación genuina)."""
    return {
        "A": baseline_smoke.run_alternative(baseline_smoke.salary_alternative()),
        "B": baseline_smoke.run_alternative(baseline_smoke.gift_alternative()),
    }


# Qué alternativa del baseline tiene el hecho comparable de cada impuesto. Declarado y con motivo:
# el IRPF del socio es la retribución del trabajo (la donación no es renta), el IS es el de A con el
# salario como gasto, y el hecho del ISD es la donación de B.
BASELINE_SOURCE: dict[str, str] = {
    "irpf_estatal": "A",
    "irpf_autonomico": "A",
    "impuesto_sociedades": "A",
    "isd": "B",
}


def deltas_against_baseline(
    runs: tuple[ActorExerciseRun, ...], baseline: dict[str, baseline_smoke.AlternativeRun]
) -> tuple[BaselineDelta, ...]:
    """Δ por término contra el baseline de `main`, sin leer una ausencia como cero."""
    by_key: dict[tuple[str, str, int, str], states.Term] = {}
    for alternative_id, run in baseline.items():
        for term in run.terms:
            by_key[(alternative_id, term.tax, term.actor, term.exercise)] = term

    deltas: list[BaselineDelta] = []
    for run in runs:
        for term in run.terms:
            source = BASELINE_SOURCE[term.tax]
            reference = by_key.get((source, term.tax, term.actor, term.exercise))
            joint_amount = term.amount_cents if term.state is states.State.DETERMINED else None
            base_amount = (
                reference.amount_cents
                if reference is not None and reference.state is states.State.DETERMINED
                else None
            )
            if reference is None:
                note = (
                    f"el baseline de `main` no publica el par ({term.actor}, {term.exercise}) para "
                    f"{term.tax}: la alternativa {source} no tiene ese actor; no hay Δ porque no hay "
                    "lado con el que comparar, y una ausencia no es un cero"
                )
                deltas.append(
                    BaselineDelta(
                        tax=term.tax,
                        actor=term.actor,
                        exercise=term.exercise,
                        baseline_alternative=None,
                        baseline_cents=None,
                        joint_cents=joint_amount,
                        state=states.State.UNAVAILABLE,
                        note=note,
                    )
                )
                continue
            if joint_amount is None or base_amount is None:
                sides = []
                if base_amount is None:
                    sides.append(f"baseline {source}: {reference.state.value}")
                if joint_amount is None:
                    sides.append(f"conjunta: {term.state.value}")
                deltas.append(
                    BaselineDelta(
                        tax=term.tax,
                        actor=term.actor,
                        exercise=term.exercise,
                        baseline_alternative=source,
                        baseline_cents=base_amount,
                        joint_cents=joint_amount,
                        state=states.State.UNAVAILABLE,
                        note=(
                            "sin Δ porque falta un importe en "
                            + "; ".join(sides)
                            + "; una ausencia no se lee como cero"
                        ),
                    )
                )
                continue
            deltas.append(
                BaselineDelta(
                    tax=term.tax,
                    actor=term.actor,
                    exercise=term.exercise,
                    baseline_alternative=source,
                    baseline_cents=base_amount,
                    joint_cents=joint_amount,
                    state=states.State.DETERMINED,
                    note="Δ del mismo término contra el baseline de `main`",
                )
            )
    return tuple(deltas)


# --------------------------------------------------------------------------- #
# Construcción
# --------------------------------------------------------------------------- #


def build() -> JointActors:
    """Ejecuta el perímetro conjunto y publica la lectura por actor y ejercicio."""
    runs = tuple(
        run_actor_exercise(actor, exercise) for exercise in EXERCISES for actor in ACTORS
    )
    cash = cash_positions()
    burden = burden_positions(runs)

    cash_npv = tuple(
        net_present_value(
            actor,
            "caja",
            {
                position.exercise: position.net_cents()
                for position in cash
                if position.actor == actor
            },
        )
        for actor in ACTORS
    )
    # La serie de carga es el total por ejercicio: mientras el total no se publique (perímetro
    # parcial), la NVP de la carga tampoco, y no se sustituye por la suma de lo determinado.
    burden_npv = tuple(
        net_present_value(
            actor,
            "carga",
            {
                position.exercise: position.total_cents
                for position in burden
                if position.actor == actor
            },
        )
        for actor in ACTORS
    )

    baseline = _baseline_alternatives()
    deltas = deltas_against_baseline(runs, baseline)

    notes = (
        "se ejecuta la misma operación para los tres actores del perímetro en los dos ejercicios del "
        "horizonte: la comparación es por (actor, ejercicio), no entre opciones del mismo hecho",
        "el ejercicio sin instantánea normativa se publica `unavailable` término a término, también "
        "para el donante: afirmar una no sujeción en 2027 exige leer la ley de 2027",
        "la caja y la carga son series distintas: ninguna caja se suma a una carga ni ninguna carga "
        "se resta de una caja",
        "no se publica ningún total mientras el perímetro sea parcial, y no hay orden ni "
        "`Recommendation`: la ejecución no propone nada",
    )

    return JointActors(
        runs=runs,
        cash=cash,
        npv=cash_npv + burden_npv,
        burden=burden,
        deltas=deltas,
        baseline=baseline_proof(),
        notes=notes,
    )


# --------------------------------------------------------------------------- #
# Publicación
# --------------------------------------------------------------------------- #


def _eur(cents: int | None) -> str:
    """Importe en euros con el formato del proyecto (miles con punto y céntimos con coma)."""
    if cents is None:
        return "—"
    sign = "-" if cents < 0 else ""
    units, rest = divmod(abs(cents), 100)
    return f"{sign}{units:,}".replace(",", ".") + f",{rest:02d}"


def _evidence_text(term: states.Term) -> str:
    if not term.evidence:
        return term.reason or "—"
    parts = []
    for item in term.evidence:
        if item.kind == "catala":
            parts.append(f"`{item.module}.{item.scope}.{item.output}` ({item.coverage_state})")
        else:
            parts.append(item.reference)
    return "; ".join(parts)


def render_markdown(joint: JointActors | None = None) -> str:
    """Registro en Markdown de la ejecución, con sus estados y sus límites."""
    joint = joint or build()
    lines = [
        "# Ejecución conjunta por actor y ejercicio (persona física, sociedad y donante)",
        "",
        "Registro generado por `engine/vertical_joint_actors.py`. **Nada de esto es evidencia fiscal "
        "ni una declaración ante la AEAT**: el perfil es sintético, ningún módulo está en "
        "`validado_aeat` y la ejecución no ordena ni recomienda.",
        "",
        "## 1. Qué se compara",
        "",
        "La **misma operación** —retribución real del trabajo más donación genuina y separable del",
        "ascendiente— declarada en los dos ejercicios del horizonte y publicada por actor y ejercicio:",
        "",
        "| Actor | Tipo | Residencia |",
        "| :--- | :--- | :--- |",
    ]
    for actor in ACTOR_DETAILS:
        lines.append(f"| `{actor.id}` | {actor.kind} | {actor.residence} |")
    lines += [
        "",
        f"Ejercicios: {', '.join(str(exercise) for exercise in EXERCISES)}; con instantánea "
        f"normativa fijada: {', '.join(str(exercise) for exercise in MODELLED_EXERCISES) or 'ninguno'} "
        "(`sources/MANIFEST.json`); con hechos declarados para liquidar: "
        f"{', '.join(str(exercise) for exercise in DECLARED_FACT_EXERCISES) or 'ninguno'} "
        "(`DECLARED_FACT_EXERCISES`). La instantánea habilita el ejercicio; los hechos lo liquidan.",
        "",
        "Devengo declarado de la donación: "
        f"{GIFT_ACCRUAL_DATE.isoformat()} (art. 24.2 ISD). La fila de 2027 de la caja repite la misma "
        "operación en el horizonte —no es una segunda donación— y el término `isd` solo se liquida en "
        "el ejercicio de su devengo.",
        "",
        "No hay dos opciones del mismo hecho: el eje es `(actor, ejercicio)` y por eso no hay nada que "
        "ordenar.",
        "",
        "## 2. Huellas de la ejecución",
        "",
        "| Dato | Valor |",
        "| :--- | :--- |",
        f"| *commit* | `{vc.repo_commit()}` |",
        f"| backend | `{vc.BACKEND}` |",
        f"| *build* | `{BUILD_COMMAND}` |",
    ]
    for name, digest in module_sha256().items():
        lines.append(f"| `sha256` de `{name}` | `{digest}` |")
    lines += [
        "",
        "## 3. Caja declarada y su valor actual neto",
        "",
        f"Tipo de descuento **declarado**: {DISCOUNT_RATE.numerator}/{DISCOUNT_RATE.denominator} "
        f"({DISCOUNT_TIMING}, base {BASE_EXERCISE}). Es un supuesto del perfil sintético, no un tipo "
        "del BOE. Aritmética exacta y un solo redondeo al final, a céntimos.",
        "",
        "| Actor | Ejercicio | Concepto | Importe | Signo |",
        "| :--- | :---: | :--- | ---: | :--- |",
    ]
    for position in joint.cash:
        for fact in position.facts:
            sign = "entra" if fact.amount_cents >= 0 else "sale"
            lines.append(
                f"| `{fact.actor}` | {fact.exercise} | `{fact.concept}` | "
                f"{_eur(abs(fact.amount_cents))} | {sign} |"
            )
    lines += [
        "",
        "| Actor | " + " | ".join(str(exercise) for exercise in EXERCISES) + " | NVP (caja) | Estado |",
        "| :--- | " + " | ".join("---:" for _ in EXERCISES) + " | ---: | :--- |",
    ]
    for actor in ACTORS:
        nets = {
            position.exercise: position.net_cents()
            for position in joint.cash
            if position.actor == actor
        }
        npv = joint.npv_of(actor, "caja")
        lines.append(
            f"| `{actor}` | "
            + " | ".join(_eur(nets.get(exercise)) for exercise in EXERCISES)
            + f" | {_eur(npv.value_cents)} | `{npv.state.value}` |"
        )
    lines += [
        "",
        "La NVP se calcula solo si la caja de **todos** los ejercicios del horizonte está declarada;",
        "una serie incompleta no produce número. La caja no incluye cuotas: las cuotas son la otra",
        "serie y no se restan de aquí.",
        "",
        "## 4. NVP de la carga: por qué no se publica",
        "",
        "| Actor | NVP (carga) | Estado | Motivo |",
        "| :--- | ---: | :--- | :--- |",
    ]
    for actor in ACTORS:
        npv = joint.npv_of(actor, "carga")
        lines.append(
            f"| `{actor}` | {_eur(npv.value_cents)} | `{npv.state.value}` | {npv.reason or '—'} |"
        )
    lines += [
        "",
        "La serie de carga es el **total** por ejercicio: mientras el total no se publique (perímetro",
        "parcial), la NVP de la carga tampoco, y no se sustituye por la suma de lo determinado.",
        "",
        "## 5. Términos por actor y ejercicio",
        "",
        "| Actor | Ejercicio | Impuesto | Estado | Importe | Evidencia |",
        "| :--- | :---: | :--- | :--- | ---: | :--- |",
    ]
    for run in joint.runs:
        for term in run.terms:
            lines.append(
                f"| `{term.actor}` | {term.exercise} | {term.tax} | `{term.state.value}` | "
                f"{_eur(term.amount_cents)} | {_evidence_text(term)} |"
            )
    lines += [
        "",
        "## 6. Subtotal y total",
        "",
        "| Actor | Ejercicio | Subtotal (solo lo determinado) | Total | Bloqueos | Nota |",
        "| :--- | :---: | ---: | ---: | :--- | :--- |",
    ]
    for position in joint.burden:
        lines.append(
            f"| `{position.actor}` | {position.exercise} | {_eur(position.subtotal_cents)} | "
            f"{_eur(position.total_cents)} | "
            + ("; ".join(position.blockers) if position.blockers else "ninguno")
            + " | "
            + (position.note or "—")
            + " |"
        )
    lines += [
        "",
        "El **total** es `Absent` (`None`) mientras el perímetro no esté cerrado o quede un término sin",
        "cifra: un hueco no es un cero y la suma de lo presente no es la carga total. El **subtotal**",
        "suma solo lo determinado y no se presenta como carga.",
        "",
        "La columna «Nota» publica el `BurdenPosition.note` de cada fila: un subtotal de 0,00 sin ningún",
        "término determinado lo dice ahí, para que no se lea como una cuota cero.",
        "",
        "## 7. Delta contra el baseline real de `main`",
        "",
        f"Baseline: `{joint.baseline.module}` (alternativas A y B), ejecutado tal cual.",
        "",
        "| Dato | Valor |",
        "| :--- | :--- |",
        f"| ref de `main` usada | `{_main_ref()}` |",
        f"| *commit* de `main` | `{joint.baseline.main_commit}` |",
        f"| *blob* local de `{joint.baseline.module}` | `{joint.baseline.module_sha256}` |",
        f"| *blob* en `main` | `{joint.baseline.main_module_sha256}` |",
        f"| ¿baseline sin cambios desde `main`? | {'sí' if joint.baseline.unchanged_since_main else 'no'} |",
        f"| ficheros de `engine/` distintos de `main` | "
        + (", ".join(f"`{path}`" for path in joint.baseline.engine_files_only_this_branch) or "ninguno")
        + " |",
        "",
        "| Actor | Ejercicio | Impuesto | Baseline | Baseline (A/B) | Conjunta | Δ | Estado |",
        "| :--- | :---: | :--- | :--- | ---: | ---: | ---: | :--- |",
    ]
    for item in joint.deltas:
        lines.append(
            f"| `{item.actor}` | {item.exercise} | {item.tax} | "
            f"{item.baseline_alternative or '—'} | {_eur(item.baseline_cents)} | "
            f"{_eur(item.joint_cents)} | {_eur(item.delta_cents)} | `{item.state.value}` |"
        )
    lines += [
        "",
        "El Δ es `None` cuando falta un lado, y su estado es `unavailable` con el motivo: un término",
        "que el baseline no publica no es un Δ de cero.",
        "",
        "## 8. Perímetro: parcial a propósito",
        "",
        "| Pieza fuera del perímetro | Por qué no está |",
        "| :--- | :--- |",
    ]
    lines += [f"| {item} | {why} |" for item, why in OUTSIDE_PERIMETER]
    lines += [
        "",
        "## 9. Límites",
        "",
    ]
    lines += [f"- {limit}" for limit in joint.limits]
    lines += [
        "",
        "## 10. Cómo se regenera",
        "",
        "```bash",
        BUILD_COMMAND,
        RUN_COMMAND,
        "```",
        "",
        "El contrato congelado de esta ejecución —lo que el Oracle ciego lee— está en",
        "[`JOINT_ACTORS_CONTRACT.md`](JOINT_ACTORS_CONTRACT.md).",
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    command = args[0] if args else "run"
    if command == "run":
        print(json.dumps(build().as_json(), indent=2, ensure_ascii=False))
        return 0
    if command in {"summary", "doc"}:
        content = render_markdown()
        if command == "doc" and "--write" in args[1:]:
            DOCUMENT.parent.mkdir(parents=True, exist_ok=True)
            DOCUMENT.write_text(content, encoding="utf-8")
            print(f"escrito {DOCUMENT.relative_to(REPO_ROOT)}")
            return 0
        print(content, end="")
        return 0
    print(f"comando desconocido: {command}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
