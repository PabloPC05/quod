"""Contrato de `Fiscal_types.TaxPeriod`: la frontera de `deceased_on` se rechaza en el *scope*.

El `assertion` que exige la precondición no publica ninguna salida cuando falla, así que un
`#[test]` de Catala no puede fijar la rama negativa: los tests de
`src/core/tests/test_fiscal_types.catala_en.md` consultan `TaxPeriodPrecondition`. Lo que se prueba
aquí es lo que ellos no pueden: que **`TaxPeriod` rechaza** la entrada, con el proceso real y su
código de salida.

Estos tests necesitan el binario `catala` del devShell. Sin él se saltan, para que la suite siga
sirviendo en un checkout pelado.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
MODULE = REPO_ROOT / "src" / "core" / "fiscal_types.catala_en.md"
INCLUDE_DIRS = ["src/core"]
CATALA = shutil.which("catala")

# Código con el que `catala interpret` aborta cuando un `assertion` no se cumple.
ASSERTION_FAILED = 123

pytestmark = pytest.mark.skipif(
    CATALA is None, reason="hace falta `catala` en el PATH (LD_LIBRARY_PATH= nix develop …)"
)


def interpret(tax_year: int, deceased_on: object) -> subprocess.CompletedProcess:
    """Ejecuta `TaxPeriod` de verdad, con el JSON de entrada tal y como lo espera el compilador.

    La ruta del módulo se resuelve desde el propio fichero de tests, no desde el directorio de
    trabajo, así que el test vale se lance desde donde se lance.
    """
    payload = {"tax_year": tax_year, "deceased_on": deceased_on}
    return subprocess.run(
        [
            CATALA,
            "interpret",
            "--disable-warnings",
            "-F",
            "json",
            *[arg for directory in INCLUDE_DIRS for arg in ("-I", str(REPO_ROOT / directory))],
            "-s",
            "TaxPeriod",
            "--input",
            json.dumps(payload),
            str(MODULE),
        ],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )


@pytest.mark.parametrize("deceased_on,label", [
    ({"Present": "2025-12-31"}, "víspera del ejercicio"),
    ({"Present": "2027-01-01"}, "día siguiente al ejercicio"),
])
def test_tax_period_rechaza_un_fallecimiento_fuera_del_ejercicio(
    deceased_on: dict, label: str
) -> None:
    """La rama negativa se prueba contra el *scope* real, no contra un `#[test]` paralelo."""
    result = interpret(2026, deceased_on)
    assert result.returncode == ASSERTION_FAILED, (
        f"{label}: `TaxPeriod` tendría que abortar con {ASSERTION_FAILED} y salió "
        f"{result.returncode}: {result.stderr.strip()[:300]}"
    )
    assert "Assertion failed" in result.stderr
    assert "deceased_on cae fuera de tax_year" in result.stderr.replace("\n", " ")
    # Un `assertion` que falla no deja leer ninguna salida del scope.
    assert not result.stdout.strip()


@pytest.mark.parametrize("deceased_on,period_end", [
    ({"Present": "2026-01-01"}, "2026-01-01"),
    ({"Present": "2026-12-31"}, "2026-12-31"),
    ("Absent", "2026-12-31"),
])
def test_tax_period_acepta_el_ejercicio(deceased_on: object, period_end: str) -> None:
    """Control positivo: los dos extremos del ejercicio y el ejercicio sin fallecimiento."""
    result = interpret(2026, deceased_on)
    assert result.returncode == 0, result.stderr.strip()[:300]
    outputs = json.loads(result.stdout.strip())
    assert outputs["period_start"] == "2026-01-01"
    assert outputs["period_end"] == period_end
    assert outputs["accrual_date"] == period_end
