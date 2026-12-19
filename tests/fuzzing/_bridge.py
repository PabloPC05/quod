"""Acceso al backend Python que genera `clerk build` en `_target/python`.

`clerk build` deja un paquete por cada `[[target]]` de `clerk.toml` en
`_target/python` —`lirpf_2026` (Oleada 1), `ccaa_2026` (Oleada 2) e `isd_2026`
(Oleada 5), entre otros— más `libcatala` (el runtime de Catala 1.3.2). Los
módulos generados importan el runtime con imports relativos a su propio paquete
(`from . import Stdlib_en`), pero `clerk` solo copia el runtime dentro del
paquete en los artefactos de `clerk test`, no en los de `clerk build`. Este
módulo resuelve esa diferencia registrando los módulos de `libcatala` como
submódulos del paquete del target que se va a importar, sin tocar los artefactos
generados.

El registro es **por target y bajo demanda**: `ensure(package)` deja importable
un paquete (runtime + ese paquete) y nada más. Antes se registraban todos los
paquetes de `_target/python` de golpe, lo que acoplaba cada shard a los demás
artefactos: un `_target/python` generado antes de existir `isd_2026` —o un build
parcial que solo trae el target que se quiere probar— hacía fallar la recogida
de un shard que no tenía nada que ver. `bootstrap()` se conserva para los
llamadores históricos y solo registra los dos paquetes de la Oleada 1 y 2 si
están presentes.
"""

from __future__ import annotations

import importlib
import sys
from collections.abc import Iterable
from pathlib import Path
from types import ModuleType

REPO_ROOT = Path(__file__).resolve().parents[2]
TARGET_DIR = REPO_ROOT / "_target" / "python"
PACKAGE = "lirpf_2026"
CCAA_PACKAGE = "ccaa_2026"
ISD_PACKAGE = "isd_2026"

# Los `[[target]]` de `clerk.toml` generan un paquete cada uno, y cada uno lleva
# su propia copia de `libcatala` y de los módulos compartidos (`Fiscal_types`,
# `Fiscal_math`, `Minimo_personal`…). Son clases distintas: el
# `DisabilityLevel` de `ccaa_2026` no es el de `lirpf_2026`. Por eso el registro
# se lleva por paquete y no en bloque.
_loaded: set[str] = set()


class TargetUnavailable(RuntimeError):
    """`clerk build` no ha generado todavía el artefacto que se pide."""


def build_command() -> str:
    return "LD_LIBRARY_PATH= nix develop --command clerk build"


def runtime_available() -> bool:
    """Si existe el runtime de Catala (`libcatala`) del build."""
    return (TARGET_DIR / "libcatala" / "catala_runtime.py").is_file()


def package_available(package: str) -> bool:
    """Si `clerk build` generó el paquete de un `[[target]]` concreto.

    `target_available()` cubre los dos paquetes históricos (`lirpf_2026` y
    `ccaa_2026`); un shard de otro target mira solo el suyo, porque un
    `_target/python` viejo sin él revienta al importar en vez de avisar.
    """
    return (TARGET_DIR / package / "__init__.py").is_file()


def target_available() -> bool:
    """El runtime y los dos paquetes históricos (`lirpf_2026` y `ccaa_2026`).

    Es la puerta de `tests/fuzzing/test_invariants.py`, que ejercita las dos
    capas a la vez (la mitad del art. 68 se contrasta entre las tres). Un shard
    de otro target no usa esta función: pide su paquete con `ensure()`.
    """
    return runtime_available() and all(
        package_available(package) for package in (PACKAGE, CCAA_PACKAGE)
    )


def missing_artifact(package: str) -> str:
    """Mensaje único de artefacto ausente, con el comando que lo genera."""
    return (
        f"Falta `{TARGET_DIR / package}` o el runtime `{TARGET_DIR / 'libcatala'}`; "
        f"ejecuta `{build_command()}` antes del fuzzing."
    )


def missing_artifacts(packages: Iterable[str]) -> list[str]:
    """Artefactos que faltan en `_target/python` para los paquetes pedidos.

    Devuelve `libcatala` si no está el runtime —sin él no importa ningún paquete— y el
    nombre de cada paquete sin artefacto. La usa la cabecera del fichero de fuzzing
    generado: la cola lee el código de salida de `pytest`, y un módulo que se salta no es
    un test fallido, así que el artefacto ausente tiene que verse en vez de dejar el
    fichero sin ejecutar.
    """
    missing = [] if runtime_available() else ["libcatala"]
    return missing + [package for package in packages if not package_available(package)]


def bootstrap() -> None:
    """Deja importables el runtime y los paquetes históricos que existan.

    Idempotente y **sin exigir los paquetes de otros targets**: cada shard pide
    el suyo con `ensure()` en el momento de importarlo. Así un `_target/python`
    viejo sin `isd_2026` no rompe el shard `lirpf`, y uno que solo trae
    `isd_2026` no rompe el shard `isd`.
    """
    for package in (PACKAGE, CCAA_PACKAGE):
        if runtime_available() and package_available(package):
            ensure(package)


def ensure(package: str) -> None:
    """Registra el runtime y el paquete del target pedido, y solo ese. Idempotente.

    Falla con `TargetUnavailable` si falta el runtime o el paquete: es la única
    comprobación de artefacto del shard que lo pide, y por eso cada `*_module()`
    la hace sobre su propio target.
    """
    if package in _loaded:
        return
    if not (runtime_available() and package_available(package)):
        raise TargetUnavailable(missing_artifact(package))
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
    ensure(PACKAGE)
    return importlib.import_module(f"{PACKAGE}.{name}")


def ccaa_module(name: str) -> ModuleType:
    """Módulo generado de la capa autonómica (`Galicia_scale`, `Madrid_minimum`…).

    Cada copia de `ccaa_2026` trae sus propios `Fiscal_types` y `Minimo_personal`,
    así que las enumeraciones y estructuras que reciben estos *scope* son las de
    este paquete y no las de `lirpf_2026`.
    """
    ensure(CCAA_PACKAGE)
    return importlib.import_module(f"{CCAA_PACKAGE}.{name}")


def isd_module(name: str) -> ModuleType:
    """Módulo generado del ISD estatal (`Isd_donation_reductions`, `Isd_state_tariff_and_tax`…).

    La Oleada 5 fija sus tipos en el propio paquete `isd_2026` (no en
    `Fiscal_types`), así que sus enumeraciones —`IsdTransferNature`,
    `IsdRelationshipGroup`…— son clases distintas de las de `lirpf_2026` y de las
    de `ccaa_2026`: el shard `isd` las toma siempre de aquí. Pide solo `isd_2026`
    (más el runtime), no los paquetes de las otras oleadas.
    """
    ensure(ISD_PACKAGE)
    return importlib.import_module(f"{ISD_PACKAGE}.{name}")
