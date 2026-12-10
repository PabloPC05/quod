"""Acceso al backend Python que genera `clerk build` en `_target/python`.

`clerk build` deja dos paquetes en `_target/python`: `lirpf_2026` (los módulos
generados del proyecto) y `libcatala` (el runtime de Catala 1.3.2). Los módulos
generados importan el runtime con imports relativos a su propio paquete
(`from . import Stdlib_en`), pero `clerk` solo copia el runtime dentro del
paquete en los artefactos de `clerk test`, no en los de `clerk build`. Este
módulo resuelve esa diferencia registrando cada módulo de `libcatala` como
submódulo de `lirpf_2026`, sin tocar los artefactos generados.

El runtime usa además `import dates` en términos absolutos, así que
`_target/python/libcatala` debe estar en `sys.path`.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from types import ModuleType

REPO_ROOT = Path(__file__).resolve().parents[2]
TARGET_DIR = REPO_ROOT / "_target" / "python"
PACKAGE = "lirpf_2026"

_loaded = False


class TargetUnavailable(RuntimeError):
    """`clerk build` no ha generado todavía `_target/python`."""


def target_available() -> bool:
    return (TARGET_DIR / PACKAGE / "__init__.py").is_file() and (
        TARGET_DIR / "libcatala" / "catala_runtime.py"
    ).is_file()


def build_command() -> str:
    return "LD_LIBRARY_PATH= nix develop --command clerk build"


def bootstrap() -> None:
    """Deja `lirpf_2026` y el runtime importables. Idempotente."""
    global _loaded
    if _loaded:
        return
    if not target_available():
        raise TargetUnavailable(
            f"No existe {TARGET_DIR / PACKAGE} ni {TARGET_DIR / 'libcatala'}; "
            f"ejecuta `{build_command()}` antes del fuzzing."
        )
    for path in (TARGET_DIR / "libcatala", TARGET_DIR):
        entry = str(path)
        if entry not in sys.path:
            sys.path.insert(0, entry)
    # El runtime generado usa imports relativos entre sus propios módulos
    # (`from . import Date_internal`), así que se carga primero como paquete.
    libcatala = importlib.import_module("libcatala")
    package = importlib.import_module(PACKAGE)
    for name in libcatala.__all__:
        module = importlib.import_module(f"libcatala.{name}")
        sys.modules[f"{PACKAGE}.{name}"] = module
        setattr(package, name, module)
    _install_readable_repr(importlib.import_module("catala_runtime"))
    _loaded = True


def _install_readable_repr(runtime: ModuleType) -> None:
    """Hace legibles los contraejemplos que imprime Hypothesis.

    Las estructuras generadas no definen `__repr__`, así que Hypothesis
    reportaría `<...TaxableBasesIn object at 0x...>` en lugar del perfil que ha
    fallado. Las repr se instalan solo en este proceso (no se toca `_target/`).
    """
    runtime.Bool.__repr__ = lambda self: f"Bool({self.value})"
    runtime.Unit.__repr__ = lambda self: "Unit()"
    runtime.Option.__repr__ = lambda self: f"Option({self.value!r})"

    def struct_repr(self):
        fields = ", ".join(f"{name}={getattr(self, name)!r}" for name in self.fields)
        return f"{self.name}({fields})"

    runtime.CatalaStruct.__repr__ = struct_repr

    def enum_repr(self):
        return f"{self.name}.{self.code.label}"

    runtime.CatalaEnum.__repr__ = enum_repr


def module(name: str) -> ModuleType:
    """Módulo generado del proyecto (`Tax_bases_integration`, `Minimo_personal`…)."""
    bootstrap()
    return importlib.import_module(f"{PACKAGE}.{name}")
