"""Exact-cent comparison against the five AEAT Manual IVA 2026 scenarios.

The fourth general-regime rows must be completely calculated through Catala. The simplified
example stays explicitly uncalculated until Catala receives a producer for ministerial modules.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import bridge
import pytest
import vertical_catala as vc
from vertical_iva_303 import PACKAGE, assess

REFERENCE = Path(__file__).parents[1] / "golden_aeat" / "ref_aeat_iva_2026.jsonl"
REFERENCE_SHA256 = "da20fcb7b3ce732f65d1105edaac1ed39e45955ed85648435ae37151db1f2a6f"
BACKENDS = [
    pytest.param(vc, id="python"),
    pytest.param(
        bridge,
        id="c",
        marks=pytest.mark.skipif(not bridge.available(PACKAGE), reason="Catala C .so no disponible"),
    ),
]


def _official_rows():
    return [json.loads(line) for line in REFERENCE.read_text(encoding="utf-8").splitlines()]


def test_artefacto_externo_es_la_referencia_oficial_fijada():
    assert hashlib.sha256(REFERENCE.read_bytes()).hexdigest() == REFERENCE_SHA256
    rows = _official_rows()
    assert len(rows) == 5
    assert {item["row"]["year"] for item in rows} == {2026}
    assert {item["meta"]["edition"] for item in rows} == {"AEAT IVA 2026 30/09/2026"}


@pytest.mark.parametrize("backend", BACKENDS)
@pytest.mark.parametrize("item", _official_rows()[:4], ids=lambda item: item["row"]["id"])
def test_cuatro_casos_de_regimen_general_coinciden_al_centimo(backend, item):
    result = assess(item, backend=backend)
    expected = item["row"]["boxes"]

    assert result.regime == "general"
    assert set(expected) <= result.executed.keys()
    calculated = {name: result.executed[name] for name in expected}
    assert calculated == expected


@pytest.mark.parametrize("backend", BACKENDS)
def test_caso_simplificado_declara_sus_once_magnitudes_no_calculadas(backend):
    item = _official_rows()[4]
    result = assess(item, backend=backend)

    assert result.case_id == "vat-cafe-2026"
    assert result.regime == "simplified"
    assert result.executed == {}
    assert result.official_boxes == {}
    assert set(item["row"]["boxes"]) == {
        "quarterly_payment",
        "accrued",
        "minimum",
        "simplified",
        "annual",
        "q4_result",
        "initial_modules",
        "annual_input",
        "flat_expense",
        "advances",
    }
    assert result.gaps["module-based accrued quota"].startswith(
        "IvaSimplifiedAnnualSettlement accepts accrued_vat_and_retail_surcharge_from_modules"
    )
    assert result.gaps["minimum quota"].startswith(
        "The ministerial minimum_amount_fixed_by_the_minister is not supplied"
    )


@pytest.mark.parametrize("backend", BACKENDS)
def test_casillas_generales_son_paritarias_y_no_inventan_datos(backend):
    for item in _official_rows()[:4]:
        result = assess(item, backend=backend)
        assert result.official_boxes["27"] == item["row"]["boxes"]["accrued"]
        assert result.official_boxes["45"] == item["row"]["boxes"]["deductible"]
        assert result.official_boxes["46"] == result.executed["before_credit"]
        assert result.official_boxes["69"] == item["row"]["boxes"]["result"]
        assert result.official_boxes["71"] == item["row"]["boxes"]["result"]
        assert all(result.official_boxes[box] is None for box in ("68", "70"))
