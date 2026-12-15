"""Configuración de las pruebas de la ruta vertical (`engine/vertical_*.py`).

Deja importables los módulos de `engine/` (no es un paquete: los scripts de `scripts/tests/` hacen lo
mismo con `total_burden`) y registra la marca `synthetic_non_decisional`, que identifica los casos que
usan perfiles inventados y **no** son evidencia fiscal ni cierran ninguna cobertura.

Las pruebas que necesitan el backend Python de `clerk build` se saltan si no existe (`_target/python`),
de modo que el checkout pelado sigue pasando el resto.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]
ENGINE_DIR = REPO_ROOT / "engine"
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
if str(ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(ENGINE_DIR))


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line(
        "markers",
        "synthetic_non_decisional: caso con perfil sintético; no es evidencia fiscal ni "
        "cierra cobertura",
    )


@pytest.fixture(scope="session")
def synthetic_case():
    import vertical_facts as facts

    return facts.synthetic_case()
