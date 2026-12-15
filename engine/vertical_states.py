"""Estados, términos y evidencia de la ruta vertical (Pazos).

La ruta vertical no publica una cifra suelta: publica **términos** con su estado y su evidencia.
Los tres estados son cerrados y no se degradan entre sí:

- ``DETERMINED``: el importe está calculado (por un *scope* de Catala ejecutado o por un hecho
  declarado que es un dato, no una estimación) y se conoce la procedencia exacta.
- ``CONDITIONAL``: el importe existe solo si se cumple una condición declarada (una opción del
  contribuyente, una prueba documental pendiente). Lleva importe condicionado y la condición.
- ``UNAVAILABLE``: **no hay importe**. Falta un módulo, un contrato o un hecho esencial, y el
  término se nombra con su motivo y los tickets que lo bloquean. Nunca se suma.
- ``NOT_APPLICABLE``: el impuesto **no existe en el perímetro de estos hechos** (ni entrega de
  bienes, ni inmueble, ni acto gratuito) y no hay importe porque no hay hecho imponible. No es un
  cero acreditado (``DETERMINED`` con importe 0) ni un desconocido (``UNAVAILABLE``): es una
  ausencia afirmada con su hecho y su motivo. Tampoco se suma.

Reglas que este módulo hace cumplir y que el validador de ``vertical_report`` comprueba:

1. Un término ``UNAVAILABLE`` o ``NOT_APPLICABLE`` no lleva importe; un término ``DETERMINED`` lo
   lleva y cita evidencia.
2. La evidencia de un cálculo ``catala`` lleva módulo, *scope*, salida, estado de
   ``docs/COVERAGE.md``, backend, ``sha256`` del ``.catala_en.md`` y *commit* del árbol. Un
   cálculo ejecutado no es un módulo validado: ``auditado`` se escribe tal cual.
3. Retenciones y pagos a cuenta, y el IVA repercutido recuperable, son **flujos**: se publican
   con ``kind="flujo"`` y jamás se suman a la carga. Ver ``Flow``.
4. Un total solo puede ordenarse si todos sus términos están ``DETERMINED``; el orden es del
   consumidor, no de este módulo (que solo dice si procede).

No hay aquí ninguna regla de impuesto: los importes ``catala`` los produce el *scope* y los
``declarado`` son hechos del caso. Este fichero solo describe cómo se publica lo que ya está
calculado.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class State(str, Enum):
    DETERMINED = "determined"
    CONDITIONAL = "conditional"
    UNAVAILABLE = "unavailable"
    NOT_APPLICABLE = "not_applicable"


# Procedencia de la evidencia. ``catala`` es un *scope* ejecutado; ``hecho`` es un dato del caso
# (una fecha, un importe pactado, una prueba documental); ``cobertura`` es la fila de
# ``docs/COVERAGE.md`` que dice en qué estado está el módulo; ``contrato`` es un puerto que
# devuelve el hueco en vez de una cifra.
EVIDENCE_KINDS = ("catala", "hecho", "cobertura", "contrato")


@dataclass(frozen=True)
class Evidence:
    """De dónde sale un término. Inmutable: la evidencia no se reescribe al agregar."""

    kind: str
    reference: str
    detail: str = ""
    module: str = ""
    scope: str = ""
    output: str = ""
    coverage_state: str = ""
    backend: str = ""
    module_sha256: str = ""
    commit: str = ""
    value_cents: int | None = None
    # Identificadores de los casos de contraste **reales** que respaldan la salida (manual de la
    # AEAT, caso del repositorio con su huella). Vacío no es «no importa»: es «no hay evidencia
    # oficial identificable», y `vertical_total_burden` lo publica así.
    golden_cases: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if self.kind not in EVIDENCE_KINDS:
            raise ValueError(f"procedencia de evidencia desconocida: {self.kind!r}")
        if not self.reference.strip():
            raise ValueError("la evidencia necesita una referencia legible")

    def as_json(self) -> dict[str, object]:
        return {
            "kind": self.kind,
            "reference": self.reference,
            "detail": self.detail,
            "module": self.module,
            "scope": self.scope,
            "output": self.output,
            "coverage_state": self.coverage_state,
            "backend": self.backend,
            "module_sha256": self.module_sha256,
            "commit": self.commit,
            "value_cents": self.value_cents,
            "golden_cases": list(self.golden_cases),
        }


@dataclass(frozen=True)
class Term:
    """Una magnitud de la carga total, de un actor, en un ejercicio y de un impuesto."""

    tax: str
    actor: str
    exercise: int
    state: State
    amount_cents: int | None
    evidence: tuple[Evidence, ...] = ()
    blocked_by: tuple[str, ...] = ()
    reason: str = ""
    condition: str = ""
    label: str = ""

    def __post_init__(self) -> None:
        if self.state in (State.UNAVAILABLE, State.NOT_APPLICABLE) and self.amount_cents is not None:
            raise ValueError(
                f"{self.tax}/{self.actor}/{self.exercise}: `{self.state.value}` no lleva importe"
            )
        if self.state is State.DETERMINED and self.amount_cents is None:
            raise ValueError(f"{self.tax}/{self.actor}/{self.exercise}: `determined` exige importe")
        if self.state is State.UNAVAILABLE and not self.reason.strip():
            raise ValueError(f"{self.tax}/{self.actor}/{self.exercise}: `unavailable` sin motivo")
        if self.state is State.NOT_APPLICABLE and not self.reason.strip():
            raise ValueError(f"{self.tax}/{self.actor}/{self.exercise}: `not_applicable` sin motivo")
        if self.state is State.CONDITIONAL and not self.condition.strip():
            raise ValueError(f"{self.tax}/{self.actor}/{self.exercise}: `conditional` sin condición")
        if self.state is not State.UNAVAILABLE and not self.evidence:
            raise ValueError(
                f"{self.tax}/{self.actor}/{self.exercise}: `{self.state.value}` sin evidencia"
            )

    @property
    def counted(self) -> bool:
        """Si el término entra en la suma de carga. Solo `determined` y `conditional` suman."""
        return self.state in (State.DETERMINED, State.CONDITIONAL)

    def as_json(self) -> dict[str, object]:
        return {
            "tax": self.tax,
            "actor": self.actor,
            "exercise": self.exercise,
            "state": self.state.value,
            "amount_cents": self.amount_cents,
            "label": self.label,
            "reason": self.reason,
            "condition": self.condition,
            "blocked_by": list(self.blocked_by),
            "evidence": [e.as_json() for e in self.evidence],
        }


@dataclass(frozen=True)
class Flow:
    """Movimiento de caja que **no** es carga: retención, IVA recuperable, cobro del precio.

    Se publica para que el lector vea la caja, pero ``counted_in_burden`` tiene que ser ``False``
    para una retención o un IVA repercutido recuperable: minora la cuota diferencial o es un flujo
    del actor, no un coste añadido. El validador lo rechaza si se marca lo contrario.
    """

    actor: str
    exercise: int
    concept: str
    amount_cents: int
    counted_in_burden: bool = False
    detail: str = ""

    # Conceptos que nunca son carga: si aparecen sumados, el informe está mal.
    NON_BURDEN_CONCEPTS = (
        "retencion",
        "pago_a_cuenta",
        "cotizacion_ss",
        "iva_repercutido_recuperable",
        "iva_soportado_deducible",
        "cobro_precio",
        "entrega_caja",
    )

    def as_json(self) -> dict[str, object]:
        return {
            "actor": self.actor,
            "exercise": self.exercise,
            "concept": self.concept,
            "amount_cents": self.amount_cents,
            "counted_in_burden": self.counted_in_burden,
            "detail": self.detail,
        }


@dataclass(frozen=True)
class Actor:
    """Contribuyente del perímetro. El socio y la sociedad son actores distintos."""

    id: str
    kind: str  # "persona_fisica" | "sociedad"
    residence: str = ""  # "GA" para Galicia; "comun" para la sociedad

    def as_json(self) -> dict[str, object]:
        return {"id": self.id, "kind": self.kind, "residence": self.residence}


@dataclass
class TermSet:
    """Términos de un actor en un ejercicio, con su agregado condicionado."""

    terms: list[Term] = field(default_factory=list)

    def add(self, term: Term) -> None:
        self.terms.append(term)

    def total_cents(self) -> int:
        return sum(t.amount_cents or 0 for t in self.terms if t.counted)

    def complete(self) -> bool:
        return all(t.state in (State.DETERMINED, State.NOT_APPLICABLE) for t in self.terms) and bool(
            self.terms
        )

    def by_tax(self) -> dict[str, Term]:
        return {t.tax: t for t in self.terms}

    def unavailable(self) -> list[Term]:
        return [t for t in self.terms if t.state is State.UNAVAILABLE]


def aggregate_state(terms: list[Term]) -> State:
    """Estado del agregado: el peor de sus términos.

    Un total con un hueco no es un total: si algo es ``UNAVAILABLE`` el conjunto lo es, y si algo
    es ``CONDITIONAL`` el conjunto no es ``DETERMINED``. ``NOT_APPLICABLE`` no degrada el agregado
    —el impuesto no existe en el perímetro—, pero si **todo** el conjunto no es aplicable se dice
    así en vez de publicar un cero.
    """
    if not terms:
        return State.UNAVAILABLE
    if any(t.state is State.UNAVAILABLE for t in terms):
        return State.UNAVAILABLE
    if any(t.state is State.CONDITIONAL for t in terms):
        return State.CONDITIONAL
    if all(t.state is State.NOT_APPLICABLE for t in terms):
        return State.NOT_APPLICABLE
    return State.DETERMINED
