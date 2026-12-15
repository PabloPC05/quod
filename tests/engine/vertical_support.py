"""Utilidades compartidas de las pruebas de la ruta vertical.

El módulo tiene nombre propio y no se llama `conftest` a propósito: `pytest` importa el `conftest.py`
de cada directorio como módulo de primer nivel, así que `from conftest import …` acaba resolviendo el
`conftest` de otro piloto —el de `tests/trace`, por ejemplo— cuando se ejecutan varios directorios en
la misma sesión.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
ENGINE_DIR = REPO_ROOT / "engine"

if str(ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(ENGINE_DIR))


def backend_available() -> bool:
    """Si el backend Python de `clerk build` trae los dos paquetes que la ruta ejercita."""
    import vertical_catala as vc

    return vc.available("lirpf_2026") and vc.available("ccaa_2026")


requires_backend = pytest.mark.skipif(
    not backend_available(),
    reason="hace falta `_target/python` (nix develop + scripts/clerk_slot.sh clerk build)",
)
