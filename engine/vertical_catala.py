"""Puente opcional al backend Python de `clerk build` (`_target/python`).

No reimplementa nada del puente que ya existe: usa `tests/fuzzing/_bridge.py` para registrar el
runtime y los paquetes del target, igual que `scripts/run_golden_aeat.py`, y aquí solo se añade lo
que la ruta vertical necesita: **evidencia** de cada *scope* ejecutado (módulo, *scope*, salida,
estado en `docs/COVERAGE.md`, `sha256` del `.catala_en.md` y *commit* del árbol).

Tres decisiones que se ven en el código:

1. **Opcional.** Sin `clerk build` el puente no existe: `available()` devuelve `False` y la ruta
   publica `unavailable` con el comando que falta. No se inventa ninguna cifra ni se sustituye el
   *scope* por una fórmula.
2. **Sin atajos de valor.** `Money` va en céntimos enteros, `Date` en `(año, mes, día)`, las
   enumeraciones por **etiqueta** (el compilador manglea `None` a `None__1`, así que se busca por
   `label`) y los `optional` con `Option(None)`/`Option(valor)`. Un tipo no soportado falla.
3. **El estado de cobertura se lee, no se escribe.** `evidence()` consulta `vertical_coverage`; un
   módulo que no esté en la matriz sale con `coverage_state=""` y el validador lo rechaza.
"""

from __future__ import annotations

import hashlib
import importlib
import subprocess
import sys
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from types import ModuleType
from typing import Any

import vertical_coverage as coverage

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src"
FUZZING_DIR = REPO_ROOT / "tests" / "fuzzing"
TARGET_DIR = REPO_ROOT / "_target" / "python"

PACKAGES = ("lirpf_2025", "ccaa_2025", "lirpf_2026", "ccaa_2026", "isd_2026", "lis_2026", "lsc_2026", "lgss_2026", "lgt_2026", "iva_2026")
LIRPF_PACKAGES = {2025: "lirpf_2025", 2026: "lirpf_2026"}
CCAA_PACKAGES = {2025: "ccaa_2025", 2026: "ccaa_2026"}
BACKEND = "python"


def lirpf_package_for_year(year: int) -> str:
    """Paquete LIRPF anual; un ejercicio no soportado falla cerrado."""
    try:
        return LIRPF_PACKAGES[int(year)]
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"ejercicio IRPF no soportado: {year!r}") from exc



class BridgeUnavailable(RuntimeError):
    """`clerk build` no ha generado el backend Python que este puente necesita."""


class ScopeError(RuntimeError):
    """El *scope* no existe en el paquete, o una entrada no es construible."""


def build_command() -> str:
    return "LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build"


# --------------------------------------------------------------------------- #
# Registro del backend (delegado en tests/fuzzing/_bridge.py)
# --------------------------------------------------------------------------- #


def _bridge_module() -> ModuleType:
    if str(FUZZING_DIR) not in sys.path:
        sys.path.insert(0, str(FUZZING_DIR))
    import _bridge  # noqa: PLC0415 (depende del sys.path de arriba)

    return _bridge


def available(package: str = "lirpf_2026") -> bool:
    """Si existe el runtime y el paquete pedido del build actual."""
    if not (TARGET_DIR / "libcatala" / "catala_runtime.py").is_file():
        return False
    return (TARGET_DIR / package / "__init__.py").is_file()


def ensure(package: str) -> None:
    if not available(package):
        raise BridgeUnavailable(
            f"falta `_target/python/{package}` o el runtime de `_target/python/libcatala`; "
            f"ejecuta `{build_command()}`"
        )
    _bridge_module().ensure(package)


@lru_cache(maxsize=None)
def _modules(package: str, name: str) -> ModuleType:
    ensure(package)
    return importlib.import_module(f"{package}.{name}")


def module(name: str, package: str = "lirpf_2026") -> ModuleType:
    """Módulo generado del proyecto (`Capital_gains_rules`, `Galicia_tax_liability`…)."""
    return _modules(package, name)


# --------------------------------------------------------------------------- #
# Índice de módulos de `src/` (para evidencia)
# --------------------------------------------------------------------------- #


@lru_cache(maxsize=None)
def module_index() -> dict[str, Path]:
    """Nombre de `> Module` → ruta del `.catala_en.md` (solo módulos de producción)."""
    index: dict[str, Path] = {}
    for path in sorted(SRC_DIR.rglob("*.catala_en.md")):
        if "tests" in path.parts:
            continue
        for line in path.read_text(encoding="utf-8").splitlines()[:12]:
            if line.startswith("> Module "):
                index.setdefault(line[len("> Module ") :].strip(), path)
                break
    return index


def module_path(name: str) -> Path | None:
    return module_index().get(name)


def module_sha256(name: str) -> str:
    path = module_path(name)
    if path is None:
        return ""
    return hashlib.sha256(path.read_bytes()).hexdigest()


@lru_cache(maxsize=1)
def repo_commit() -> str:
    try:
        out = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):  # pragma: no cover - entorno sin git
        return ""
    return out.stdout.strip() if out.returncode == 0 else ""


def relative_module_path(name: str) -> str:
    path = module_path(name)
    return "" if path is None else str(path.relative_to(REPO_ROOT))


# --------------------------------------------------------------------------- #
# Valores del runtime
# --------------------------------------------------------------------------- #


def _runtime() -> ModuleType:
    ensure("lirpf_2026")
    return importlib.import_module("catala_runtime")


def money(cents: int) -> Any:
    return _runtime().Money(int(cents))


def date(year: int, month: int, day: int) -> Any:
    return _runtime().Date((int(year), int(month), int(day)))


def boolean(value: bool) -> Any:
    return _runtime().Bool(bool(value))


def integer(value: int) -> Any:
    return _runtime().Integer(int(value))


def decimal(value: str) -> Any:
    """Fracción exacta del runtime, a partir de su texto (`"0.15"`), sin pasar por `float`."""
    return _runtime().Decimal(value)


def array(items: list[Any]) -> Any:
    return _runtime().Array(items)


def option(value: Any | None) -> Any:
    return _runtime().Option(value)


def enum(cls: Any, label: str) -> Any:
    """Variante de una enumeración generada, buscada por etiqueta (no por atributo)."""
    for member in cls.Code:
        if getattr(member, "label", None) == label or str(member) == label:
            return cls(member, _runtime().Unit())
    raise ScopeError(f"{getattr(cls, 'name', cls)} no tiene la variante {label!r}")


# --------------------------------------------------------------------------- #
# Ejecución con evidencia
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class ScopeRun:
    """Resultado de un *scope*: su salida y la evidencia que la respalda."""

    module: str
    scope: str
    output: str
    value: int | None
    is_money: bool = True
    coverage_state: str = ""
    rate_text: str = ""

    def evidence(self, detail: str) -> Any:
        import vertical_states as states

        return states.Evidence(
            kind="catala",
            reference=f"{self.module}.{self.scope}.{self.output}",
            detail=detail,
            module=relative_module_path(self.module) or self.module,
            scope=self.scope,
            output=self.output,
            coverage_state=self.coverage_state,
            backend=BACKEND,
            module_sha256=module_sha256(self.module),
            commit=repo_commit(),
            value_cents=self.value if self.is_money else None,
        )


def evidence(
    module_name: str,
    scope: str,
    output: str,
    detail: str,
    value_cents: int | None = None,
) -> Any:
    """Evidencia de una salida concreta, cuando el importe no es un campo plano del resultado.

    `ScopeRun` sirve para una salida monetaria de primer nivel; los resultados discriminados
    (`LisTaxableBaseOutcome`, `GaliciaIsdOrdinaryLiquidation`) llevan su cifra dentro de un
    `optional`, y quien la lee necesita la misma evidencia sin inventar un `ScopeRun`. La huella y
    el estado de cobertura se leen del fichero y de `docs/COVERAGE.md`, igual que en `reading`.
    """
    import vertical_coverage as coverage
    import vertical_states as states

    path = relative_module_path(module_name)
    return states.Evidence(
        kind="catala",
        reference=f"{module_name}.{scope}.{output}",
        detail=detail,
        module=path or module_name,
        scope=scope,
        output=output,
        coverage_state=coverage.state_of(path) or "",
        backend=BACKEND,
        module_sha256=module_sha256(module_name),
        commit=repo_commit(),
        value_cents=value_cents,
    )


def reading(module_name: str, scope: str, result: Any, output: str) -> ScopeRun:
    """Salida monetaria de una estructura ya calculada, con su estado de cobertura."""
    if not hasattr(result, output):
        raise ScopeError(f"{module_name}.{scope} no publica la salida {output!r}")
    state = coverage.state_of(relative_module_path(module_name))
    return ScopeRun(
        module=module_name,
        scope=scope,
        output=output,
        value=int(getattr(result, output)),
        coverage_state=state or "",
    )


def reading_decimal(module_name: str, scope: str, result: Any, output: str) -> ScopeRun:
    """Salida fraccionaria (un tipo) de una estructura ya calculada.

    El valor se guarda como la fracción exacta del runtime (`"7/100"`), no como `float`, para que
    el tipo que consume el siguiente *scope* sea el que publicó el anterior y no una aproximación.
    """
    if not hasattr(result, output):
        raise ScopeError(f"{module_name}.{scope} no publica la salida {output!r}")
    state = coverage.state_of(relative_module_path(module_name))
    value = getattr(result, output)
    if not hasattr(value, "to_json"):
        raise ScopeError(f"{module_name}.{scope}.{output} no es una fracción del runtime")
    return ScopeRun(
        module=module_name,
        scope=scope,
        output=output,
        value=None,
        is_money=False,
        coverage_state=state or "",
        rate_text=str(value.to_json()).strip('"'),
    )


def run(module_name: str, scope: str, package: str, **inputs: Any) -> Any:
    """Ejecuta un *scope* y devuelve su estructura de salida completa (sin evidencia).

    El backend generado nombra los campos de la estructura de entrada con sufijo `_in`
    (`tax_year_in`), mientras que el *scope* los llama `tax_year`. Aquí se aceptan los nombres del
    *scope* y se traducen; una entrada que no exista se rechaza con la lista de las que hay, en vez
    de ignorarse.
    """
    generated = module(module_name, package)
    function = getattr(generated, _snake(scope), None)
    if function is None:
        raise ScopeError(f"{package}.{module_name} no expone el *scope* {scope} ({_snake(scope)})")
    struct_name = f"{scope}In"
    struct = getattr(generated, struct_name, None)
    if struct is None:
        raise ScopeError(f"{module_name} no declara la estructura de entrada {struct_name}")
    fields = struct.fields
    by_scope_name = {key[:-3] if key.endswith("_in") else key: key for key in fields}
    unknown = sorted(set(inputs) - set(by_scope_name))
    if unknown:
        raise ScopeError(f"{module_name}.{scope}: entradas desconocidas: {', '.join(unknown)}")
    missing = sorted(set(by_scope_name) - set(inputs))
    if missing:
        raise ScopeError(f"{module_name}.{scope}: faltan entradas: {', '.join(missing)}")
    return function(struct(**{by_scope_name[name]: value for name, value in inputs.items()}))


def _snake(scope: str) -> str:
    out: list[str] = []
    for index, char in enumerate(scope):
        if char.isupper() and index and not scope[index - 1].isupper():
            out.append("_")
        out.append(char.lower())
    return "".join(out)
