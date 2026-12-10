"""Configuración compartida del fuzzing de Quod.

Registra los perfiles de Hypothesis y deja importable el backend Python que
genera `clerk build`. Los tests se saltan si `_target/python` no existe.

Perfiles (`QUOD_FUZZ_PROFILE`):

- `default` — 10.000 ejemplos por test: es la ejecución completa de la Wave
  Gate 3 de `docs/PLAN.md` (18 min 00 s para los 22 tests de `test_invariants.py`
  medidos en el portátil de desarrollo, 6 núcleos).
- `ci` — 4.000 por test (7 min 02 s con la misma máquina y los mismos tests): el
  paso de CI de `.github/workflows/ci.yml` corre este perfil para no alargar cada
  PR, y el gate completo se lanza con el perfil `default`.
- `fast` — 200 ejemplos, para iterar en local mientras se escribe un test (20 s).

`QUOD_FUZZ_EXAMPLES` redefine el techo de ejemplos de cualquier perfil, sin
tocar los invariantes ni las estrategias, y `HYPOTHESIS_PROFILE` funciona como
alias de `QUOD_FUZZ_PROFILE`.
"""

from __future__ import annotations

import os
from pathlib import Path

from hypothesis import HealthCheck, settings
from hypothesis.database import DirectoryBasedExampleDatabase

import _bridge

DEFAULT_EXAMPLES = 10_000
CI_EXAMPLES = 4_000
EXAMPLES = int(os.environ.get("QUOD_FUZZ_EXAMPLES", DEFAULT_EXAMPLES))

# La base de ejemplos vive en `_target/` (ya ignorado por git), de modo que un
# contraejemplo que encoge se reproduce en la siguiente ejecución sin ensuciar
# el árbol de trabajo.
_DATABASE_DIR = _bridge.TARGET_DIR.parent / "hypothesis-examples"

_HEALTH_CHECKS = [
    HealthCheck.too_slow,
    HealthCheck.filter_too_much,
    HealthCheck.data_too_large,
]


def _database():
    try:
        _DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    except OSError:  # pragma: no cover - sistema de ficheros de solo lectura
        return None
    return DirectoryBasedExampleDatabase(Path(_DATABASE_DIR))


def _profile(max_examples: int) -> settings:
    return settings(
        max_examples=max_examples,
        deadline=None,
        database=_database(),
        suppress_health_check=_HEALTH_CHECKS,
    )


settings.register_profile("default", _profile(EXAMPLES))
settings.register_profile("ci", _profile(min(EXAMPLES, CI_EXAMPLES)))
settings.register_profile("fast", _profile(min(EXAMPLES, 200)))
# `QUOD_FUZZ_PROFILE` manda; `HYPOTHESIS_PROFILE` se acepta como alias porque es
# el nombre que usa Hypothesis para lo mismo, y sin este alias un
# `HYPOTHESIS_PROFILE=fast` se cargaba y se pisaba acto seguido con `default`.
_PROFILES = ("default", "ci", "fast")
_PROFILE = os.environ.get("QUOD_FUZZ_PROFILE") or os.environ.get(
    "HYPOTHESIS_PROFILE", "default"
)
settings.load_profile(_PROFILE if _PROFILE in _PROFILES else "default")


def pytest_configure(config):
    try:
        _bridge.bootstrap()
    except _bridge.TargetUnavailable:
        pass
