"""Configuración de las pruebas de trazabilidad (`scripts/trace_calculation.py`).

Deja importable el módulo desde `scripts/` (no es un paquete) y expone utilidades para cargar las
fixtures de la traza. Las fixtures guardan las rutas como `__ROOT__/…` para que las pruebas no
dependan del directorio desde el que se lance `pytest`.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "scripts"
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))


def load_fixture(name: str) -> object:
    """Carga una fixture JSON sustituyendo `__ROOT__` por la raíz real del repo."""
    text = (FIXTURES_DIR / name).read_text(encoding="utf-8")
    return json.loads(text.replace("__ROOT__", str(REPO_ROOT)))
