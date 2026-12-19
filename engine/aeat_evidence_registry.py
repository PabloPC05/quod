"""Registro verificable de la evidencia AEAT: qué casos de ``tests/golden_aeat/`` existen de verdad.

``trust_budget.assess_catala_module`` solo podía descartar por lista negra (un nombre con
«synthetic»). Cualquier otra cadena —``"NO_EXISTE"``, un caso de otro módulo, un texto libre— pasaba
por evidencia oficial. Este módulo invierte la carga de la prueba: una referencia **acredita** la
validación AEAT de un módulo solo si, a la vez,

1. **existe** en ``tests/golden_aeat/`` (por nombre de fichero o por su ``id``);
2. tiene **estado oficial**: ``case_status`` ausente o ``official_aeat_example``. Cualquier otro valor
   (``synthetic_hand_computed_from_boe``, ``construido con las tablas…``, un caso propio de frontera)
   es evidencia de otra cosa, no un ejemplo publicado por la AEAT;
3. es **ejecutable**: un caso ``execution.status == "documented"`` transcribe cifras pero no ejecuta
   ninguna aserción, así que no valida nada;
4. **cubre el módulo** evaluado (y su *scope*, si se indica): el módulo y el *scope* se leen de las
   claves de ``expected_boxes`` (``[Módulo.]Scope[_alias][.variante].campo``, la gramática de
   ``scripts/run_golden_aeat.py``) resueltas contra las declaraciones de ``src/``. Las entradas
   (``inputs``) no cuentan: un módulo que solo alimenta al caso no está contrastado por él.

Solo biblioteca estándar. El esquema (``tests/golden_aeat/schema.json``) lo valida a fondo
``run_golden_aeat.py``; aquí se comprueban las claves obligatorias y los tipos de las que se usan, y
un fichero ilegible o que no las cumpla **no se registra** (queda en :attr:`GoldenRegistry.errors`):
un caso roto no puede ser evidencia.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
GOLDEN_DIR = REPO_ROOT / "tests" / "golden_aeat"
SRC_DIR = REPO_ROOT / "src"

OFFICIAL_STATUS = "official_aeat_example"
REQUIRED_KEYS = ("id", "tax_year", "source_exercise", "source", "inputs", "expected_boxes")

# Tipos de caso. Solo `official` acredita validación AEAT.
KIND_OFFICIAL = "official"
KIND_SYNTHETIC = "synthetic"
KIND_UNOFFICIAL = "unofficial"  # construido con tablas, propio de frontera…: no es un ejemplo de la AEAT

_MODULE_DECL = re.compile(r"^> Module ([A-Z][A-Za-z0-9_]*)\s*$", re.MULTILINE)
_SCOPE_DECL = re.compile(r"^declaration scope ([A-Z][A-Za-z0-9_]*)\s*:", re.MULTILINE)
_WILDCARD = "*"  # `Módulo.campo`: cubre el módulo sin saber qué *scope*


def classify_status(case_status: object) -> str:
    """`official` (sin estado o el oficial), `synthetic` o `unofficial` según `case_status`."""
    if case_status is None:
        return KIND_OFFICIAL
    text = str(case_status).strip()
    if text == OFFICIAL_STATUS:
        return KIND_OFFICIAL
    lowered = text.lower()
    if "synthetic" in lowered or "sintetic" in lowered or "sintétic" in lowered:
        return KIND_SYNTHETIC
    return KIND_UNOFFICIAL


@dataclass(frozen=True)
class SourceIndex:
    """Módulos y *scopes* declarados en ``src/``: lo justo para resolver claves de un golden."""

    scopes: Mapping[str, frozenset[str]] = field(default_factory=dict)  # scope -> módulos que lo declaran
    module_names: Mapping[str, str] = field(default_factory=dict)  # ruta relativa -> nombre de módulo

    @classmethod
    def from_directory(cls, src_dir: Path = SRC_DIR, root: Path = REPO_ROOT) -> "SourceIndex":
        scopes: dict[str, set[str]] = {}
        names: dict[str, str] = {}
        for path in sorted(src_dir.rglob("*.catala_en.md")):
            text = path.read_text(encoding="utf-8")
            match = _MODULE_DECL.search(text)
            if match is None:
                continue
            module = match.group(1)
            names[path.relative_to(root).as_posix()] = module
            for scope in _SCOPE_DECL.findall(text):
                scopes.setdefault(scope, set()).add(module)
        return cls({k: frozenset(v) for k, v in scopes.items()}, names)

    @property
    def modules(self) -> frozenset[str]:
        return frozenset(self.module_names.values())

    def resolve_key(self, key: str) -> tuple[str, str] | None:
        """``(módulo, scope)`` de una clave ``[Módulo.]Scope[_alias][.variante].campo``; `None` si no resuelve.

        ``Módulo.campo`` (sin *scope*) devuelve ``(módulo, "*")``: cubre el módulo, no se sabe qué *scope*.
        """
        parts = key.split(".")
        if len(parts) < 2 or any(not part.strip() for part in parts):
            return None
        head = parts[:-1]
        for position in range(len(head) - 1, -1, -1):
            name = head[position]
            scope = name if name in self.scopes else None
            if scope is None:
                base, sep, suffix = name.rpartition("_")
                if sep and suffix and base in self.scopes:
                    scope = base
            if scope is None:
                continue
            prefix = head[:position]
            owners = self.scopes[scope]
            if prefix:
                return (prefix[0], scope) if len(prefix) == 1 and prefix[0] in owners else None
            return (next(iter(owners)), scope) if len(owners) == 1 else None
        if len(head) == 1 and head[0] in self.modules:
            return (head[0], _WILDCARD)
        return None


@dataclass(frozen=True)
class GoldenCase:
    """Un caso de ``tests/golden_aeat/``: cómo se cita, de qué clase es y qué módulos contrasta."""

    ref: str  # nombre del fichero sin `.json`
    case_id: str
    case_status: str | None
    kind: str
    executable: bool
    covers: Mapping[str, frozenset[str]]  # módulo -> scopes con casillas asertadas
    path: str = ""

    @property
    def official(self) -> bool:
        return self.kind == KIND_OFFICIAL


@dataclass(frozen=True)
class Verdict:
    """Resultado de comprobar una referencia: ``ok`` solo si existe, es oficial, ejecuta y cubre."""

    reference: str
    ok: bool
    reason: str
    case: GoldenCase | None = None


@dataclass(frozen=True)
class GoldenRegistry:
    cases: tuple[GoldenCase, ...] = ()
    errors: Mapping[str, str] = field(default_factory=dict)  # fichero -> por qué no se registró
    module_names: Mapping[str, str] = field(default_factory=dict)  # ruta de módulo -> nombre

    def __post_init__(self) -> None:
        index: dict[str, list[GoldenCase]] = {}
        for case in self.cases:
            for ident in {case.ref, case.case_id}:
                if ident:
                    index.setdefault(ident, []).append(case)
        object.__setattr__(self, "_index", index)

    @staticmethod
    def normalize(reference: str) -> str:
        ref = reference.strip().replace("\\", "/")
        if ref.startswith("tests/golden_aeat/"):
            ref = ref[len("tests/golden_aeat/") :]
        return ref[: -len(".json")] if ref.endswith(".json") else ref

    def lookup(self, reference: str) -> GoldenCase | None:
        """El caso citado por nombre de fichero o por ``id``; `None` si no existe o es ambiguo."""
        found = {c.ref: c for c in self._index.get(self.normalize(reference), ())}  # type: ignore[attr-defined]
        return next(iter(found.values())) if len(found) == 1 else None

    def _canonical_module(self, module: str) -> set[str]:
        keys = {module}
        if module in self.module_names:
            keys.add(self.module_names[module])
        return keys

    def check(self, reference: str, *, module: str, scope: str = "") -> Verdict:
        """¿Acredita ``reference`` la validación AEAT de ``module`` (y de ``scope``, si se da)?"""
        normalized = self.normalize(reference)
        if not normalized:
            return Verdict(reference, False, "referencia vacía")
        found = self._index.get(normalized, ())  # type: ignore[attr-defined]
        if len({c.ref for c in found}) > 1:
            return Verdict(reference, False, f"`{reference}` es ambigua: la comparten varios casos de tests/golden_aeat/")
        case = self.lookup(reference)
        if case is None:
            return Verdict(reference, False, f"`{reference}` no existe en tests/golden_aeat/")
        if case.kind == KIND_SYNTHETIC:
            return Verdict(reference, False, f"`{reference}` es sintético (case_status: {case.case_status})", case)
        if case.kind != KIND_OFFICIAL:
            return Verdict(
                reference, False,
                f"`{reference}` no es un ejemplo oficial de la AEAT (case_status: {_short(case.case_status)})", case,
            )
        if not case.executable:
            return Verdict(reference, False, f"`{reference}` es solo documental: no ejecuta ninguna aserción", case)
        covered = None
        for key in self._canonical_module(module):
            if key in case.covers:
                covered = case.covers[key]
                break
        if covered is None:
            shown = ", ".join(sorted(case.covers)) or "ninguno"
            return Verdict(reference, False, f"`{reference}` no cubre el módulo `{module}` (cubre: {shown})", case)
        if scope and _WILDCARD not in covered and not any(scope == s for s in covered):
            shown = ", ".join(sorted(covered))
            return Verdict(reference, False, f"`{reference}` cubre `{module}` pero no el scope `{scope}` (cubre: {shown})", case)
        return Verdict(reference, True, "oficial, ejecutable y cubre el módulo", case)

    def verify(self, references: Iterable[str], *, module: str, scope: str = "") -> tuple[Verdict, ...]:
        refs = [r.strip() for r in references if r and r.strip()]
        return tuple(self.check(r, module=module, scope=scope) for r in refs)


def _short(text: object, limit: int = 60) -> str:
    value = str(text)
    return value if len(value) <= limit else value[: limit - 1] + "…"


def _expect(raw: Mapping[str, object], key: str, kind: type | tuple[type, ...]) -> None:
    value = raw.get(key)
    if isinstance(value, bool) or not isinstance(value, kind) or value in ("", {}):
        raise ValueError(f"clave `{key}` ausente o de tipo inválido")


def case_from_json(raw: object, ref: str, index: SourceIndex, path: str = "") -> GoldenCase:
    """`GoldenCase` de un documento ya leído; lanza ``ValueError`` si incumple el contrato mínimo."""
    if not isinstance(raw, dict):
        raise ValueError("el caso no es un objeto JSON")
    for key in REQUIRED_KEYS:
        if key not in raw:
            raise ValueError(f"falta la clave obligatoria `{key}`")
    _expect(raw, "id", str)
    _expect(raw, "inputs", dict)
    _expect(raw, "expected_boxes", dict)
    status = raw.get("case_status")
    if status is not None and (not isinstance(status, str) or not status.strip()):
        raise ValueError("`case_status` debe ser un texto no vacío")
    execution = raw.get("execution")
    documented = isinstance(execution, dict) and execution.get("status") == "documented"
    covers: dict[str, set[str]] = {}
    for key in raw["expected_boxes"]:
        resolved = index.resolve_key(str(key))
        if resolved is not None:
            covers.setdefault(resolved[0], set()).add(resolved[1])
    return GoldenCase(
        ref=ref,
        case_id=raw["id"],
        case_status=status,
        kind=classify_status(status),
        executable=not documented,
        covers={m: frozenset(s) for m, s in covers.items()},
        path=path,
    )


def load_registry(golden_dir: Path | str = GOLDEN_DIR, src_dir: Path | str | None = None) -> GoldenRegistry:
    """Indexa los ``*.json`` de ``golden_dir`` (menos ``schema.json``) contra las declaraciones de ``src/``."""
    golden = Path(golden_dir)
    if src_dir is None:
        src_dir = SRC_DIR if golden.resolve() == GOLDEN_DIR.resolve() else golden.parent.parent / "src"
    root = Path(src_dir).resolve().parent
    index = SourceIndex.from_directory(Path(src_dir), root) if Path(src_dir).is_dir() else SourceIndex()
    cases: list[GoldenCase] = []
    errors: dict[str, str] = {}
    if golden.is_dir():
        for path in sorted(golden.glob("*.json")):
            if path.name == "schema.json":
                continue
            try:
                raw = json.loads(path.read_text(encoding="utf-8"))
                cases.append(case_from_json(raw, path.stem, index, path.name))
            except (OSError, ValueError) as exc:  # JSONDecodeError es ValueError
                errors[path.name] = str(exc)
    return GoldenRegistry(tuple(cases), errors, index.module_names)


@lru_cache(maxsize=1)
def default_registry() -> GoldenRegistry:
    """El registro real de ``tests/golden_aeat/``, leído una vez por proceso."""
    return load_registry()
