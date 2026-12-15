"""Selección del shard de fuzzing (`QUOD_FUZZ_SHARD`): lectura y emparejamiento.

Un solo sitio para la regla que comparten `conftest.py` (qué se recoge),
`isd_shard.py` (qué backend exigir) y los módulos de invariantes (qué módulo
saltarse cuando la ejecución no lo incluye). Los ids son jerárquicos: `ccaa`
cubre `ccaa.galicia` y `ccaa.madrid`, y una comunidad concreta cubre su prefijo
`ccaa`. Sin la variable se pide la suite entera y todo entra.

Separar la lectura del entorno de la tabla `_TESTS_BY_SHARD` importa: el
requisito de artefacto de un shard (¿hay `isd_2026`?) y la recogida de sus
tests son dos decisiones distintas, y con un `_target/python` parcial un
requisito que se evalúa antes de la deselección tumba la ejecución de otro
shard que no tiene nada que ver.
"""

from __future__ import annotations

import os

SHARD_ENV = "QUOD_FUZZ_SHARD"


def requested() -> str | None:
    """Shard pedido por el entorno; `None` cuando se pide la suite entera."""
    value = os.environ.get(SHARD_ENV, "").strip()
    return value or None


def matches(requested_shard: str | None, shard: str) -> bool:
    """Si la selección `requested_shard` incluye el id `shard` (jerárquico)."""
    if requested_shard is None:
        return True
    return (
        shard == requested_shard
        or shard.startswith(f"{requested_shard}.")
        or requested_shard.startswith(f"{shard}.")
    )


def includes(shard: str) -> bool:
    """Si la ejecución en curso (`QUOD_FUZZ_SHARD`) incluye el id `shard`."""
    return matches(requested(), shard)
