"""Acceso al backend Python que genera `clerk build` en `_target/python`.

`clerk build` deja un paquete por cada `[[target]]` de `clerk.toml` en
`_target/python` —`lirpf_2026` (Oleada 1), `ccaa_2026` (Oleada 2) e `isd_2026`
(Oleada 5), entre otros— más `libcatala` (el runtime de Catala 1.3.2). Los
módulos generados importan el runtime con imports relativos a su propio paquete
(`from . import Stdlib_en`), pero `clerk` solo copia el runtime dentro del
paquete en los artefactos de `clerk test`, no en los de `clerk build`. Este
módulo resuelve esa diferencia registrando cada módulo de `libcatala` como
submódulo de `lirpf_2026` y de `ccaa_2026`, sin tocar los artefactos
generados.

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
CCAA_PACKAGE = "ccaa_2026"
ISD_PACKAGE = "isd_2026"

# Los dos `[[target]]` de `clerk.toml` (`default_targets`) generan un paquete
# cada uno, y cada uno lleva su propia copia de `libcatala` y de los módulos
# compartidos (`Fiscal_types`, `Fiscal_math`, `Minimo_personal`…). Son clases
# distintas: el `DisabilityLevel` de `ccaa_2026` no es el de `lirpf_2026`.
_loaded: set[str] = set()


class TargetUnavailable(RuntimeError):
    """`clerk build` no ha generado todavía `_target/python`."""


def target_available() -> bool:
    return all(
        (TARGET_DIR / package / "__init__.py").is_file()
        for package in (PACKAGE, CCAA_PACKAGE)
    ) and (TARGET_DIR / "libcatala" / "catala_runtime.py").is_file()


def package_available(package: str) -> bool:
    """Si `clerk build` generó el paquete de un `[[target]]` concreto.

    `target_available()` cubre los dos paquetes históricos (`lirpf_2026` y
    `ccaa_2026`); un shard de un target estatal necesita además el suyo, porque un
    `_target/python` viejo sin él revienta al importar en vez de avisar.
    """
    return (TARGET_DIR / package / "__init__.py").is_file()


def build_command() -> str:
    return "LD_LIBRARY_PATH= nix develop --command clerk build"


def bootstrap() -> None:
    """Deja importables el runtime y todos los paquetes de `clerk build`. Idempotente.

    Además de `lirpf_2026` y `ccaa_2026`, cada `[[target]]` estatal de `clerk.toml`
    (`lis_2026`, `iva_2026`, `isd_2026`…) genera su propio paquete con el mismo
    `from . import Stdlib_en`; sin registrarlos, su fuzzing no llega ni a importar.
    """
    _register(PACKAGE)
    _register(CCAA_PACKAGE)
    for path in sorted(TARGET_DIR.iterdir()) if TARGET_DIR.is_dir() else ():
        if path.name != "libcatala" and (path / "__init__.py").is_file():
            _register(path.name)


def _register(package: str) -> None:
    """Registra los módulos de `libcatala` como submódulos del paquete dado."""
    if package in _loaded:
        return
    if not target_available():
        raise TargetUnavailable(
            f"No existe {TARGET_DIR / PACKAGE} ni {TARGET_DIR / CCAA_PACKAGE} "
            f"con {TARGET_DIR / 'libcatala'}; "
            f"ejecuta `{build_command()}` antes del fuzzing."
        )
    for path in (TARGET_DIR / "libcatala", TARGET_DIR):
        entry = str(path)
        if entry not in sys.path:
            sys.path.insert(0, entry)
    # El runtime generado usa imports relativos entre sus propios módulos
    # (`from . import Date_internal`), así que se carga primero como paquete.
    libcatala = importlib.import_module("libcatala")
    generated = importlib.import_module(package)
    for name in libcatala.__all__:
        module = importlib.import_module(f"libcatala.{name}")
        sys.modules[f"{package}.{name}"] = module
        setattr(generated, name, module)
    _install_readable_repr(importlib.import_module("catala_runtime"))
    _loaded.add(package)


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


def ccaa_module(name: str) -> ModuleType:
    """Módulo generado de la capa autonómica (`Galicia_scale`, `Madrid_minimum`…).

    Cada copia de `ccaa_2026` trae sus propios `Fiscal_types` y `Minimo_personal`,
    así que las enumeraciones y estructuras que reciben estos *scope* son las de
    este paquete y no las de `lirpf_2026`.
    """
    bootstrap()
    return importlib.import_module(f"{CCAA_PACKAGE}.{name}")


def isd_module(name: str) -> ModuleType:
    """Módulo generado del ISD estatal (`Isd_donation_reductions`, `Isd_state_tariff_and_tax`…).

    La Oleada 5 fija sus tipos en el propio paquete `isd_2026` (no en
    `Fiscal_types`), así que sus enumeraciones —`IsdTransferNature`,
    `IsdRelationshipGroup`…— son clases distintas de las de `lirpf_2026` y de las
    de `ccaa_2026`: el shard `isd` las toma siempre de aquí.
    """
    bootstrap()
    return importlib.import_module(f"{ISD_PACKAGE}.{name}")
