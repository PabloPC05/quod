"""Registro de evidencias AEAT **de prueba** para los tests que no versan sobre la evidencia.

`trust_budget.assess_catala_module` verifica cada referencia contra `tests/golden_aeat/`
(`engine/aeat_evidence_registry.py`). Los tests de `total_burden` y de `trust_budget` que ejercitan
otra cosa (la matriz de cobertura, los contadores…) usan módulos y nombres inventados; en vez de
atarlos a un caso real que no los cubre, inyectan este registro, que declara un único caso oficial
ficticio (`OFFICIAL_FIXTURE`) que cubre los módulos pedidos. Es solo para tests: nunca se importa
desde `engine/`.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "engine"))

import aeat_evidence_registry as reg  # noqa: E402

OFFICIAL_FIXTURE = "caso_oficial_fixture"


def case(ref, *, status=None, executable=True, covers=None):
    return reg.GoldenCase(
        ref=ref,
        case_id=ref,
        case_status=status,
        kind=reg.classify_status(status),
        executable=executable,
        covers={m: frozenset(s) for m, s in (covers or {}).items()},
    )


def official_registry(covers):
    """Registro con un caso oficial ficticio que cubre `covers` (`{módulo: {scopes}}`) y nada más."""
    return reg.GoldenRegistry((case(OFFICIAL_FIXTURE, covers=covers),))
