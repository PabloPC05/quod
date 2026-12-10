"""Configuración compartida del fuzzing de Quod.

Registra los perfiles de Hypothesis y deja importable el backend Python que
genera `clerk build`. Los tests se saltan si `_target/python` no existe.

Perfiles (`QUOD_FUZZ_PROFILE`):

- `default` — 10.000 ejemplos por test: es la ejecución completa de la Wave
  Gate 3 de `docs/PLAN.md` (18 min 00 s para los 22 tests de `test_invariants.py`
  en serie, medidos en el portátil de desarrollo, 6 núcleos).
- `ci` — 4.000 por test: el paso de CI de `.github/workflows/ci.yml` corre este
  perfil para no alargar cada PR, y el gate completo se lanza con el perfil
  `default`.
- `fast` — 200 ejemplos, para iterar en local mientras se escribe un test (20 s
  en serie).

`QUOD_FUZZ_EXAMPLES` redefine el techo de ejemplos de cualquier perfil, sin
tocar los invariantes ni las estrategias, y `HYPOTHESIS_PROFILE` funciona como
alias de `QUOD_FUZZ_PROFILE`.

Paralelismo (`pytest -n auto`, ver `flake.nix`): cada worker es un proceso con su
propia copia de este `conftest.py`, así que los perfiles y el bootstrap del
backend se registran una vez por worker. La base de ejemplos de Hypothesis sí es
compartida y va protegida con un `flock`, porque su implementación de directorio
no bloquea y varios procesos sobre el mismo árbol se pisan.
"""

from __future__ import annotations

import contextlib
import fcntl
import os
import threading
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
_DATABASE_LOCK = _bridge.TARGET_DIR.parent / "hypothesis-examples.lock"

_HEALTH_CHECKS = [
    HealthCheck.too_slow,
    HealthCheck.filter_too_much,
    HealthCheck.data_too_large,
]


class _LockedExampleDatabase(DirectoryBasedExampleDatabase):
    """Base de directorio segura entre los procesos de `pytest -n auto`.

    `DirectoryBasedExampleDatabase` no bloquea: dos workers que escriben o
    listan el mismo árbol a la vez pueden perder ejemplos que el otro acaba de
    guardar. Este envoltorio serializa los accesos con el `flock` de `fcntl`
    sobre un fichero hermano.

    El cerrojo es reentrante porque la propia clase base se llama a sí misma:
    `save` guarda además la clave en su entrada de metaclaves y `move` delega en
    `save`/`delete`. Pedir `flock` dos veces sobre descriptores distintos del
    mismo fichero bloquearía el proceso, así que se cuenta la profundidad y solo
    el primer nivel toma y suelta el cerrojo.
    """

    def __init__(self, path: Path, lock_path: Path) -> None:
        super().__init__(path)
        self._lock_path = lock_path
        # Estado del cerrojo por hilo: `depth` cuenta las llamadas anidadas de la
        # clase base y `handle` es el descriptor que tiene el `flock` tomado.
        self._state = threading.local()

    @contextlib.contextmanager
    def _locked(self):
        depth = getattr(self._state, "depth", 0)
        if depth == 0:
            self._state.handle = open(self._lock_path, "ab")
            fcntl.flock(self._state.handle.fileno(), fcntl.LOCK_EX)
        self._state.depth = depth + 1
        try:
            yield
        finally:
            self._state.depth = depth
            if depth == 0:
                fcntl.flock(self._state.handle.fileno(), fcntl.LOCK_UN)
                self._state.handle.close()
                self._state.handle = None

    def save(self, key: bytes, value: bytes) -> None:
        with self._locked():
            super().save(key, value)

    def delete(self, key: bytes, value: bytes) -> None:
        with self._locked():
            super().delete(key, value)

    def move(self, src: bytes, dest: bytes, value: bytes) -> None:
        with self._locked():
            super().move(src, dest, value)

    def fetch(self, key: bytes) -> list[bytes]:
        # Se materializa la lista para soltar el cerrojo al volver: el generador
        # de la clase base mantendría el fichero abierto entre `yield`s.
        with self._locked():
            return list(super().fetch(key))


def _database():
    try:
        _DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    except OSError:  # pragma: no cover - sistema de ficheros de solo lectura
        return None
    return _LockedExampleDatabase(_DATABASE_DIR, _DATABASE_LOCK)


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
    # Solo toca estado del proceso (sys.path, sys.modules y las `__repr__`): cada
    # worker de `pytest -n auto` lo hace sobre el suyo y no hay ficheros en juego.
    try:
        _bridge.bootstrap()
    except _bridge.TargetUnavailable:
        pass
