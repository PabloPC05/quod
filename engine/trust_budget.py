"""Presupuesto de supuestos (*trust budget*): qué se da por bueno sin validar en cada informe.

Una gestoría con revisión humana obligatoria no puede leer una cifra de liquidación u optimización
sin saber **qué supuestos no demostrados la han tocado**. Este módulo fija el vocabulario y el
agregado, a la manera de la disciplina de trazabilidad de supuestos de Rattle: la frontera
``trusted`` no se infiere ni se resume, se enumera.

Un :class:`TrustedAssumption` es una cosa concreta que el informe da por buena sin que Quod la haya
validado al céntimo contra la AEAT. Hay cinco categorías cerradas (:class:`Category`):

- ``unvalidated_aeat``: la cifra sale de un módulo Catala que no está en ``validado_aeat`` de
  ``docs/COVERAGE.md`` (``auditado``, ``en_curso``, ``pendiente``…), no figura en la matriz o no
  hay *scope* ejecutado que la respalde.
- ``parametric_estimate``: la cifra es una estimación con un parámetro declarado (tipo efectivo,
  cuota fija…), no un cálculo.
- ``out_of_scope``: el término existe en la carga total pero no se cuantifica (``fuera_de_alcance``
  en ``total_burden``; ``unavailable`` en la ruta vertical). Lo no cuantificado es un supuesto: el
  informe presume que no cambia la conclusión.
- ``conditional_fact``: la cifra depende de un hecho o condición que el caso no acredita (término
  ``conditional``), o la ausencia de un impuesto descansa en los hechos declarados (término
  ``not_applicable``, que no bloquea porque no hay cifra que certificar).
- ``synthetic_golden_only``: el módulo figura como ``validado_aeat`` pero la evidencia no cita ningún
  caso de contraste **verificable**: una referencia solo cuenta si existe en ``tests/golden_aeat/``,
  es un ejemplo oficial de la AEAT (no sintético ni construido), ejecuta aserciones y cubre el módulo
  evaluado (``engine/aeat_evidence_registry.py``). Un nombre de módulo, un texto libre o un caso de
  otro módulo no son un golden.

Cada supuesto dice si **bloquea la certificación** ``validado_aeat`` (``blocks_validation``). Todos
bloquean salvo la ausencia afirmada por los hechos (``conditional_fact`` de un ``not_applicable``);
:class:`TrustedAssumption` rechaza construir un supuesto de otra categoría que no bloquee, de modo
que una estimación paramétrica no se puede declarar inocua.

:class:`TrustBudget` agrega los supuestos de una ejecución. ``fully_validated_aeat`` **no es un
campo que se asigne**: se deriva (``terms_examined > 0`` y ``blocking_count == 0``). Un informe que
no examinó ningún término no está validado por vacuidad, y :meth:`TrustBudget.from_json` rechaza un
documento que afirme ``fully_validated_aeat: true`` con supuestos bloqueantes o con contadores que no
casan con la lista.

Este módulo no conoce ``total_burden`` ni ``vertical_*``: cada adaptador traduce sus propios
términos a supuestos (``total_burden.trust_assumptions_for_term``,
``vertical_report.term_assumptions``) con las funciones de aquí. Solo usa la biblioteca estándar.

``load_coverage_states`` es el helper opcional que lee ``docs/COVERAGE.md`` para cruzar el estado
declarado por la evidencia con el estado real de la matriz. Es tolerante: ancla cada fila en la ruta
``src/…catala_en.md`` y, si la celda anterior es un nombre de módulo, lo indexa también; el estado
más débil gana si un módulo aparece dos veces. No depende de ningún otro módulo de ``engine/``.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

import aeat_evidence_registry as registry

SCHEMA_ID = "quod.trust_budget/1"

REPO_ROOT = Path(__file__).resolve().parents[1]
COVERAGE_PATH = REPO_ROOT / "docs" / "COVERAGE.md"

VALIDATED_STATE = "validado_aeat"

# De más débil a más fuerte. `no_computacional` (y cualquier estado desconocido) no respalda una
# cifra: se trata como más débil que `pendiente`.
# `contrastado` = Coder + Oracle ciegos cruzados, sin Blind Auditor todavía; `auditado` = con él.
_STATE_RANK = {"pendiente": 0, "en_curso": 1, "contrastado": 2, "auditado": 3, VALIDATED_STATE: 4}
_STATES = ("pendiente", "en_curso", "contrastado", "auditado", VALIDATED_STATE, "no_computacional")


class Category(str, Enum):
    UNVALIDATED_AEAT = "unvalidated_aeat"
    PARAMETRIC_ESTIMATE = "parametric_estimate"
    OUT_OF_SCOPE = "out_of_scope"
    CONDITIONAL_FACT = "conditional_fact"
    SYNTHETIC_GOLDEN_ONLY = "synthetic_golden_only"


_CATEGORY_ORDER = {category: index for index, category in enumerate(Category)}


@dataclass(frozen=True)
class TrustedAssumption:
    """Una cosa que el informe da por buena sin validación al céntimo contra la AEAT."""

    tax: str
    category: Category
    reason: str
    source: str
    blocks_validation: bool = True
    module: str = ""
    scope: str = ""
    actor: str = ""
    exercise: int | None = None
    context: str = ""  # escenario o fila del informe a la que afecta (p. ej. "baseline")

    def __post_init__(self) -> None:
        if not isinstance(self.category, Category):
            object.__setattr__(self, "category", Category(self.category))
        for name in ("tax", "reason", "source"):
            if not str(getattr(self, name)).strip():
                raise ValueError(f"supuesto sin `{name}`: un supuesto anónimo no es auditable")
        if self.category is not Category.CONDITIONAL_FACT and not self.blocks_validation:
            raise ValueError(
                f"{self.tax}: un supuesto `{self.category.value}` siempre bloquea la certificación "
                "`validado_aeat`; solo la ausencia afirmada por los hechos puede no bloquear"
            )

    def sort_key(self) -> tuple:
        return (
            self.tax,
            self.actor,
            -1 if self.exercise is None else self.exercise,
            self.context,
            _CATEGORY_ORDER[self.category],
            self.module,
            self.scope,
            self.reason,
            self.source,
            not self.blocks_validation,
        )

    def as_json(self) -> dict[str, object]:
        return {
            "tax": self.tax,
            "category": self.category.value,
            "module": self.module,
            "scope": self.scope,
            "actor": self.actor,
            "exercise": self.exercise,
            "context": self.context,
            "reason": self.reason,
            "source": self.source,
            "blocks_validation": self.blocks_validation,
        }

    @classmethod
    def from_json(cls, raw: Mapping[str, object]) -> "TrustedAssumption":
        exercise = raw.get("exercise")
        if exercise is not None and (isinstance(exercise, bool) or not isinstance(exercise, int)):
            raise ValueError("`exercise` debe ser entero o null")
        return cls(
            tax=str(raw["tax"]),
            category=Category(raw["category"]),
            reason=str(raw["reason"]),
            source=str(raw["source"]),
            blocks_validation=_as_bool(raw["blocks_validation"], "blocks_validation"),
            module=str(raw.get("module", "")),
            scope=str(raw.get("scope", "")),
            actor=str(raw.get("actor", "")),
            exercise=exercise,
            context=str(raw.get("context", "")),
        )


def _as_bool(value: object, name: str) -> bool:
    if not isinstance(value, bool):
        raise ValueError(f"`{name}` debe ser booleano")
    return value


@dataclass(frozen=True)
class TrustBudget:
    """Supuestos `trusted` de una ejecución, ordenados y sin duplicados."""

    assumptions: tuple[TrustedAssumption, ...] = ()
    terms_examined: int = 0

    def __post_init__(self) -> None:
        if isinstance(self.terms_examined, bool) or not isinstance(self.terms_examined, int) or self.terms_examined < 0:
            raise ValueError("`terms_examined` debe ser un entero no negativo")
        unique = sorted(set(self.assumptions), key=TrustedAssumption.sort_key)
        object.__setattr__(self, "assumptions", tuple(unique))

    # ------------------------------------------------------------------ #
    # Agregados derivados (nunca se asignan)
    # ------------------------------------------------------------------ #

    @property
    def assumption_count(self) -> int:
        return len(self.assumptions)

    @property
    def blocking_count(self) -> int:
        return sum(1 for a in self.assumptions if a.blocks_validation)

    @property
    def fully_validated_aeat(self) -> bool:
        """Verdadero solo si se examinó algún término y ningún supuesto bloquea la certificación."""
        return self.terms_examined > 0 and self.blocking_count == 0

    def by_category(self) -> dict[str, int]:
        counts = {category.value: 0 for category in Category}
        for assumption in self.assumptions:
            counts[assumption.category.value] += 1
        return counts

    def blocking(self) -> tuple[TrustedAssumption, ...]:
        return tuple(a for a in self.assumptions if a.blocks_validation)

    def touching(self, *, actor: str | None = None, exercise: int | None = None) -> tuple[TrustedAssumption, ...]:
        return tuple(
            a
            for a in self.assumptions
            if (actor is None or a.actor == actor) and (exercise is None or a.exercise == exercise)
        )

    def merge(self, *others: "TrustBudget") -> "TrustBudget":
        budgets = (self, *others)
        return TrustBudget(
            tuple(a for budget in budgets for a in budget.assumptions),
            sum(budget.terms_examined for budget in budgets),
        )

    # ------------------------------------------------------------------ #
    # Serialización
    # ------------------------------------------------------------------ #

    def as_json(self) -> dict[str, object]:
        return {
            "schema": SCHEMA_ID,
            "fully_validated_aeat": self.fully_validated_aeat,
            "terms_examined": self.terms_examined,
            "assumption_count": self.assumption_count,
            "blocking_count": self.blocking_count,
            "by_category": self.by_category(),
            "assumptions": [a.as_json() for a in self.assumptions],
        }

    def dumps(self, *, indent: int | None = 2) -> str:
        return json.dumps(self.as_json(), indent=indent, ensure_ascii=False, sort_keys=False)

    @classmethod
    def from_json(cls, raw: Mapping[str, object]) -> "TrustBudget":
        """Carga y **verifica** un presupuesto publicado: los campos derivados tienen que casar.

        Un documento que declara ``fully_validated_aeat: true`` con un supuesto bloqueante, o
        contadores que no corresponden a su lista, se rechaza con ``ValueError`` en vez de aceptarse.
        """
        if raw.get("schema") != SCHEMA_ID:
            raise ValueError(f"esquema desconocido: {raw.get('schema')!r} (se esperaba {SCHEMA_ID})")
        budget = cls(
            tuple(TrustedAssumption.from_json(item) for item in _as_list(raw["assumptions"])),
            _as_int(raw["terms_examined"], "terms_examined"),
        )
        problems = budget.mismatches(raw)
        if problems:
            raise ValueError("presupuesto incoherente: " + "; ".join(problems))
        return budget

    def mismatches(self, raw: Mapping[str, object]) -> list[str]:
        """Campos derivados de `raw` que no coinciden con los recalculados desde su lista."""
        problems: list[str] = []
        expected: dict[str, object] = {
            "fully_validated_aeat": self.fully_validated_aeat,
            "assumption_count": self.assumption_count,
            "blocking_count": self.blocking_count,
            "by_category": self.by_category(),
        }
        for name, value in expected.items():
            if raw.get(name) != value:
                problems.append(f"`{name}` declara {raw.get(name)!r} y la lista implica {value!r}")
        return problems


def _as_list(value: object) -> list:
    if not isinstance(value, list):
        raise ValueError("`assumptions` debe ser una lista")
    return value


def _as_int(value: object, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"`{name}` debe ser entero")
    return value


# --------------------------------------------------------------------------- #
# Constructores compartidos por los adaptadores
# --------------------------------------------------------------------------- #


def state_rank(state: str | None) -> int:
    """Fortaleza de un estado de `COVERAGE.md`; `-1` para lo desconocido o `no_computacional`."""
    return _STATE_RANK.get(state or "", -1)


def weaker_state(*states: str | None) -> str | None:
    """El estado más débil de los dados (los `None` no cuentan); `None` si no hay ninguno."""
    known = [s for s in states if s]
    return min(known, key=state_rank) if known else None


def is_synthetic_golden(case_id: str) -> bool:
    """Un caso de contraste que se declara sintético no es evidencia de la AEAT.

    Solo descarta por nombre; **no acredita nada**. La acreditación es la verificación positiva
    contra el registro (``assess_catala_module`` / ``aeat_evidence_registry``).
    """
    lowered = case_id.lower()
    return "synthetic" in lowered or "sintetic" in lowered or "sintétic" in lowered


def assess_catala_module(
    *,
    tax: str,
    module: str,
    scope: str = "",
    declared_state: str | None,
    golden_cases: Iterable[str] = (),
    coverage: Mapping[str, str] | None = None,
    actor: str = "",
    exercise: int | None = None,
    context: str = "",
    golden_registry: registry.GoldenRegistry | None = None,
) -> TrustedAssumption | None:
    """Supuesto que introduce un cálculo `catala`, o `None` si está validado y con contraste real.

    ``validado_aeat`` exige al menos una referencia de ``golden_cases`` **verificada contra el
    registro** (``golden_registry``; por defecto el real de ``tests/golden_aeat/``): que exista, sea
    un ejemplo oficial de la AEAT (no sintético), ejecute aserciones y cubra el módulo y el *scope*
    evaluados. Una referencia inventada, sintética o de otro módulo no acredita nada, y el supuesto
    bloqueante enumera por qué se rechazó cada una.

    Si se aporta ``coverage`` (``load_coverage_states``), se cruza el estado declarado por la
    evidencia con el de la matriz y manda **el más débil**: una evidencia que dice
    ``validado_aeat`` sobre un módulo que la matriz tiene en ``auditado`` no certifica nada, y un
    módulo que la matriz no declara se trata como no validado.
    """
    common = dict(tax=tax, module=module, scope=scope, actor=actor, exercise=exercise, context=context)
    where = f"{module}.{scope}" if scope else module
    live = coverage.get(module) if coverage is not None else None
    if coverage is not None and live is None:
        return TrustedAssumption(
            category=Category.UNVALIDATED_AEAT,
            reason=f"`{where}` no figura en docs/COVERAGE.md: sin estado declarado no hay validación",
            source=f"docs/COVERAGE.md ({module}: ausente)",
            **common,
        )
    effective = weaker_state(declared_state, live)
    if effective != VALIDATED_STATE:
        shown = effective or "sin estado"
        note = ""
        if declared_state and live and declared_state != live:
            note = f" (la evidencia declara `{declared_state}` y la matriz `{live}`: manda el más débil)"
        return TrustedAssumption(
            category=Category.UNVALIDATED_AEAT,
            reason=f"`{where}` está en `{shown}`, no en `{VALIDATED_STATE}`{note}",
            source=f"docs/COVERAGE.md ({module}: {shown})",
            **common,
        )
    cases = [case.strip() for case in golden_cases if case.strip()]
    reg = golden_registry if golden_registry is not None else registry.default_registry()
    verdicts = reg.verify(cases, module=module, scope=scope)
    if any(v.ok for v in verdicts):
        return None
    if cases:
        rejected = "; ".join(v.reason for v in verdicts)
        reason = (
            f"`{where}` figura como `{VALIDATED_STATE}` pero ninguna referencia acredita validación AEAT "
            f"({rejected})"
        )
    else:
        reason = (
            f"`{where}` figura como `{VALIDATED_STATE}` pero la evidencia no cita ningún caso de contraste "
            "oficial identificable"
        )
    return TrustedAssumption(
        category=Category.SYNTHETIC_GOLDEN_ONLY,
        reason=reason,
        source=f"docs/COVERAGE.md ({module}: {VALIDATED_STATE}); AGENTS.md §3",
        **common,
    )


# --------------------------------------------------------------------------- #
# Estados reales de docs/COVERAGE.md
# --------------------------------------------------------------------------- #

_PATH_CELL = re.compile(r"^`?(src/[^`|\s]+\.catala_en\.md)`?$")
_NAME_CELL = re.compile(r"^`([A-Z][A-Za-z0-9_]*)`$")


def parse_coverage_states(text: str) -> dict[str, str]:
    """Estado por ruta de módulo **y** por nombre de módulo, leído de las tablas de la matriz.

    Cada fila se ancla en su celda ``src/….catala_en.md``; el estado es la primera celda posterior
    que sea exactamente un estado de la matriz, y el nombre de módulo (si lo hay) es la celda
    inmediatamente anterior a la ruta. Si un módulo aparece en varias filas gana el estado más débil.
    """
    states: dict[str, str] = {}

    def record(key: str, state: str) -> None:
        previous = states.get(key)
        states[key] = state if previous is None else (weaker_state(previous, state) or state)

    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        for index, cell in enumerate(cells):
            path_match = _PATH_CELL.match(cell)
            if not path_match:
                continue
            state = next((c.strip("`") for c in cells[index + 1 :] if c.strip("`") in _STATES), None)
            if state is None:
                break
            record(path_match.group(1), state)
            if index > 0:
                name_match = _NAME_CELL.match(cells[index - 1])
                if name_match:
                    record(name_match.group(1), state)
            break
    return states


def load_coverage_states(path: Path | str | None = None) -> dict[str, str]:
    """Estados de `docs/COVERAGE.md` (o de `path`); vacío si el fichero no existe."""
    target = Path(path) if path is not None else COVERAGE_PATH
    if not target.is_file():
        return {}
    return parse_coverage_states(target.read_text(encoding="utf-8"))


@dataclass
class BudgetBuilder:
    """Acumulador para los adaptadores: cuenta términos examinados y reúne sus supuestos."""

    assumptions: list[TrustedAssumption] = field(default_factory=list)
    terms_examined: int = 0

    def examine(self, assumptions: Iterable[TrustedAssumption | None]) -> None:
        self.terms_examined += 1
        self.assumptions.extend(a for a in assumptions if a is not None)

    def build(self) -> TrustBudget:
        return TrustBudget(tuple(self.assumptions), self.terms_examined)
