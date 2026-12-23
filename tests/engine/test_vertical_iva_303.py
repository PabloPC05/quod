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
def test_salidas_catala_y_huecos_se_reportan_sin_inventar_cifras(backend, row):
    result = assess(row, backend=backend)
    expected = row["row"]["boxes"]

    assert result.case_id == row["row"]["id"]
    if result.regime == "simplified":
        assert result.executed == {}
        assert set(result.gaps) == {
            "module-based accrued quota",
            "minimum quota",
            "annual-to-quarterly instalments",
            "box-level form mapping",
        }
        return

    # La ruta publica exclusivamente resultados producidos por scopes Catala.
    assert set(result.scope_outputs) == {
        "Iva_tax_rate.IvaTaxAmount",
        "Iva_retail_surcharge_rate.IvaRetailSurchargeAmount",
    }
    assert set(result.executed) == {
        "domestic_output", "intra_eu_output", "surcharge", "domestic_input", "import_input",
    }
    assert "sales/output corrections" in result.gaps
    assert "purchase/input corrections" in result.gaps
    assert "period settlement" in result.gaps
    assert "box-level form mapping" in result.gaps

    matches = result.matching_boxes(expected)
    expected_count = {
        "vat-1-2026": 5,
        "vat-2-2026": 5,
        "vat-3-2026": 4,
        "vat-4-2026": 2,
    }[result.case_id]
    assert len(matches) == expected_count
    assert all(result.executed[name] == expected[name] for name in matches)


@pytest.mark.parametrize("backend", [vc, bridge], ids=["python", "c"])
def test_resumen_de_contraste_identifica_el_alcance_real_de_las_45_casillas(backend):
    results = [assess(row, backend=backend) for row in _rows()]
    executable_outputs = sum(len(result.executed) for result in results)
    comparable_values = sum(
        len(set(result.executed) & set(row["row"]["boxes"]))
        for result, row in zip(results, _rows(), strict=True)
    )
    matching_fixture_values = sum(
        len(result.matching_boxes(row["row"]["boxes"]))
        for result, row in zip(results, _rows(), strict=True)
    )

    # Se ejecutan 20 salidas por backend (5 en cada uno de los cuatro casos generales).
    # De ellas, 17 tienen una casilla con el mismo nombre en el fixture: 16 coinciden
    # al céntimo y una discrepa. Tres salidas carecen de casilla de comparación.
    # No se acredita cobertura de 45/45: el fixture no aporta una tabla de número de casilla
    # y los scopes Catala no implementan las correcciones, el cierre ni los módulos del café.
    assert executable_outputs == 20
    assert comparable_values == 17
    assert matching_fixture_values == 16
    assert results[-1].regime == "simplified"
    assert results[-1].executed == {}
