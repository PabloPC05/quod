"""Contraste de la ruta IVA 303 contra las cinco filas oficiales fijadas."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import bridge
import pytest
import vertical_catala as vc
from vertical_iva_303 import assess

FIXTURE = Path(__file__).parents[1] / "golden_aeat" / "ref_aeat_iva_2026.jsonl"
EXPECTED_SHA256 = "da20fcb7b3ce732f65d1105edaac1ed39e45955ed85648435ae37151db1f2a6f"


def _rows():
    return [json.loads(line) for line in FIXTURE.read_text(encoding="utf-8").splitlines()]


def test_fixture_es_copia_exacta_de_la_referencia_oficial():
    assert hashlib.sha256(FIXTURE.read_bytes()).hexdigest() == EXPECTED_SHA256
    assert len(_rows()) == 5


@pytest.mark.parametrize("backend", [vc, bridge], ids=["python", "c"])
@pytest.mark.parametrize("row", _rows(), ids=lambda row: row["row"]["id"])
def test_ejecuta_cuotas_y_liquidacion_catala_sin_alterar_fixture(backend, row):
    result = assess(row, backend=backend)
    expected = row["row"]["boxes"]

    assert result.case_id == row["row"]["id"]
    if result.regime == "simplified":
        assert result.executed == {}
        assert result.official_boxes == {}
        assert set(result.gaps) == {
            "module-based accrued quota",
            "minimum quota",
            "annual-to-quarterly instalments",
            "box-level form mapping",
        }
        return

    assert set(result.scope_outputs) == {
        "Iva_tax_rate.IvaTaxAmount",
        "Iva_retail_surcharge_rate.IvaRetailSurchargeAmount",
        "Iva_period_settlement.IvaPeriodSettlement",
        "Iva_period_settlement.IvaSettlementFilingDeadline",
    }
    assert result.executed["accrued"] == expected["accrued"]
    assert result.executed["deductible"] == expected["deductible"]
    assert result.executed["result"] == expected["result"]
    assert result.executed["before_credit"] == expected["accrued"] - expected["deductible"]
    assert result.executed["filing_deadline_day"] == (30 if row["row"]["inputs"]["quarter"] == 4 else 20)
    assert "sales/output corrections" in result.gaps
    assert "purchase/input corrections" in result.gaps
    assert "boxes [01]-[09] by rate" in result.gaps

    matches = result.matching_boxes(expected)
    expected_count = {
        "vat-1-2026": 9,
        "vat-2-2026": 8,
        "vat-3-2026": 7,
        "vat-4-2026": 5,
    }[result.case_id]
    assert len(matches) == expected_count
    assert all(result.executed[name] == expected[name] for name in matches)


@pytest.mark.parametrize("backend", [vc, bridge], ids=["python", "c"])
def test_mapeo_explicito_a_casillas_303_y_paridad_de_salida(backend):
    results = [assess(row, backend=backend) for row in _rows()]
    assert results[-1].regime == "simplified"
    assert results[-1].official_boxes == {}

    for row, result in zip(_rows()[:4], results[:4], strict=True):
        boxes = result.official_boxes
        fixture_boxes = row["row"]["boxes"]
        assert set(boxes) == {
            *(f"{number:02d}" for number in range(1, 10)),
            "27", "28", "29", "45", "46", "64", "65", "66", "67", "68", "69", "70", "71",
        }
        assert boxes["27"] == fixture_boxes["accrued"]
        assert boxes["45"] == fixture_boxes["deductible"]
        assert boxes["46"] == fixture_boxes["accrued"] - fixture_boxes["deductible"]
        assert boxes["64"] == boxes["66"] == boxes["46"]
        assert boxes["65"] == 100
        assert boxes["67"] is None
        assert boxes["68"] is None
        assert boxes["70"] is None
        assert boxes["69"] == boxes["71"] == fixture_boxes["result"]

    # 2026 form instructions assign 21% to boxes 07-09 and 4% to 01-03.
    assert results[0].official_boxes["07"] == sum(_rows()[0]["row"]["inputs"]["sales"])
    assert results[0].official_boxes["08"] == 21
    assert results[0].official_boxes["09"] == results[0].executed["domestic_output"]
    assert all(results[0].official_boxes[box] is None for box in ("01", "02", "03", "04", "05", "06"))


@pytest.mark.parametrize("row", _rows()[:4], ids=lambda row: row["row"]["id"])
def test_python_y_c_producen_la_misma_liquidacion_y_casillas(row):
    python_result = assess(row, backend=vc)
    c_result = assess(row, backend=bridge)
    assert c_result.executed == python_result.executed
    assert c_result.official_boxes == python_result.official_boxes
