"""Contraste al céntimo con las capturas oficiales Renta WEB Open 2025."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from vertical_irpf_2025 import evaluate_irpf_2025

ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = ROOT / "tests/golden_aeat/rwo_2025_cache/MANIFEST.json"
MANIFEST = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
OFFICIAL_BOXES = ("0505", "0545", "0546", "0570", "0571", "0595")
CASES = tuple(case for case in MANIFEST["cases"] if not case.get("capture_status"))


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["case_id"])
def test_cada_captura_oficial_coincide_al_centimo_en_python_y_c(case):
    expected = case["casillas_cents"]
    results = {
        backend: evaluate_irpf_2025(case, backend=backend)
        for backend in ("python", "c")
    }
    for backend, actual in results.items():
        for box in OFFICIAL_BOXES:
            assert box in expected, f"{case['case_id']}: falta casilla oficial {box} en MANIFEST"
            assert actual[box] == expected[box], (
                f"{case['case_id']} casilla {box} backend {backend}: "
                f"Catala={actual[box]} céntimos, Renta WEB Open={expected[box]} céntimos; "
                "tolerancia=0. Diagnosticar el scope Catala antes de cambiar esta aserción."
            )
    assert {box: results["python"][box] for box in OFFICIAL_BOXES} == {
        box: results["c"][box] for box in OFFICIAL_BOXES
    }, f"paridad Python/C rota para {case['case_id']}"


@pytest.mark.parametrize("backend", ("python", "c"))
def test_frontera_ahorro_300000_y_300000_01_conserva_el_redondeo_catala(backend):
    common = {"region": "MD", "gross_employment_cents": 3_000_000}
    at_limit = evaluate_irpf_2025({**common, "savings_income_cents": 30_000_000}, backend=backend)
    above = evaluate_irpf_2025({**common, "savings_income_cents": 30_000_001}, backend=backend)
    assert at_limit["0460"] == 30_000_000
    assert above["0460"] == 30_000_001
    # En el último tramo, el céntimo adicional produce 0,15 céntimos por escala (estatal y
    # autonómica). Cada scope Catala convierte a money al final y ambos redondean ese incremento a 0.
    for box in ("0545", "0546", "0570", "0571", "0585"):
        assert above[box] == at_limit[box], f"casilla {box}: redondeo del tramo final discrepante"


@pytest.mark.parametrize("backend", ("python", "c"))
def test_reduccion_de_plan_de_pensiones_de_1500_euros(backend):
    result = evaluate_irpf_2025(
        {"region": "MD", "gross_employment_cents": 3_000_000, "pension_reduction_cents": 150_000},
        backend=backend,
    )
    assert result["0435"] == 2_800_000
    assert result["0505"] == 2_650_000


@pytest.mark.parametrize(
    ("modality", "expected_reduction"),
    (("SpousesModality", 340_000), ("ParentAndChildrenModality", 215_000)),
)
@pytest.mark.parametrize("backend", ("python", "c"))
def test_reducciones_de_tributacion_conjunta_catala_2025(backend, modality, expected_reduction):
    result = evaluate_irpf_2025(
        {
            "region": "MD",
            "gross_employment_cents": 3_000_000,
            "filing_mode": "Joint",
            "family_unit_modality": modality,
        },
        backend=backend,
    )
    assert result["joint_reduction_2025"] == expected_reduction
