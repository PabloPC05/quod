"""Contraste de capturas oficiales RWO 2025 con la cadena territorial Quod 2026.

La cadena `vertical_irpf_2025` no enruta estas diez CCAA. Se compara por tanto la captura de
2025 con el motor territorial 2026, y se fijan las diferencias exactas entre ejercicios sin
presentarlas como una validación al mismo ejercicio.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import replace
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

import vertical_facts as facts
import vertical_irpf

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "tests/golden_aeat/rwo_2025_10ccaa_cache"
MANIFEST_PATH = CACHE / "MANIFEST.json"
MANIFEST = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
BOXES = ("0519", "0520", "0545", "0546", "0570", "0571")
CASES = tuple(MANIFEST["cases"])

# Céntimos Quod 2026 menos RWO 2025; cero es coincidencia, cualquier diferencia falla.
EXPECTED_DELTAS = {
    "AR": {},
    "AS": {"0520": -55_500},
    "CN": {"0520": -5_600},
    "CB": {},
    "CM": {},
    "CL": {},
    "EX": {"0546": -3_662, "0571": -3_662},
    "IB": {},
    "MC": {},
    "LR": {},
}


def _quod_case(region: str):
    base = facts.synthetic_case()
    return replace(
        base,
        exercise=2026,
        accrual_date=date(2026, 12, 31),
        person=replace(
            base.person,
            birth_date=date(1985, 1, 1),
            residence=region,
            exercise=2026,
        ),
        transmission=None,
        collections=None,
        compensation=replace(
            base.compensation,
            accrual_date=date(2026, 12, 31),
            exigibility_date=date(2026, 12, 31),
            payment_date=date(2026, 12, 31),
            gross_cents=3_000_000,
            social_security_cents=195_000,
            withholding_cents=0,
        ),
    )


def _quod_boxes(region: str) -> dict[str, int]:
    result = vertical_irpf.assess(_quod_case(region))
    state_minimum = result.value("state_personal_and_family_allowance")
    regional_minimum = result.value("regional_personal_and_family_allowance")
    return {
        "0519": state_minimum,
        "0520": state_minimum if regional_minimum is None else regional_minimum,
        "0545": result.value("state_gross_tax"),
        "0546": result.value("regional_general_gross_tax"),
        "0570": result.value("state_net_tax_liability"),
        "0571": result.value("regional_net_tax_liability"),
    }


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["case_id"])
def test_captura_oficial_rwo_2025_conserva_entrada_respuesta_y_casillas(case):
    input_path = CACHE / case["input_file"]
    response_path = CACHE / case["response_file"]
    assert hashlib.sha256(input_path.read_bytes()).hexdigest() == case["input_sha256"]
    assert hashlib.sha256(response_path.read_bytes()).hexdigest() == case["response_sha256"]

    response = json.loads(response_path.read_text(encoding="utf-8"))
    assert response["ok"] is True
    assert response["source_exercise"] == 2025
    assert response["input_applied"]["casillas"] == {"0003": 30000, "0013": 1950}
    for box in BOXES:
        official_cents = int(Decimal(str(response["casillas"][box])) * 100)
        assert case["casillas_cents"][box] == official_cents


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["case_id"])
def test_delta_exacto_quod_2026_frente_a_rwo_2025_sin_tolerancia(case):
    assert case["source_exercise"] == 2025
    actual = _quod_boxes(case["code"])
    expected = case["quod_2026_casillas_cents"]
    official = case["casillas_cents"]
    deltas = {box: actual[box] - official[box] for box in BOXES}

    assert actual == expected, f"cambió la cadena Quod 2026 para {case['code']}"
    assert deltas == case["delta_quod_2026_minus_rwo_2025_cents"]
    assert {box: delta for box, delta in deltas.items() if delta} == EXPECTED_DELTAS[case["code"]]
