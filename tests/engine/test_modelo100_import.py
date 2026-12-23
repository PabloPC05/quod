from datetime import date
from decimal import Decimal

import pytest

import modelo100_import as modelo100
import vertical_irpf


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("12.345,67", 1_234_567),
        ("-123,45", -12_345),
        ("0", 0),
        ("0,00", 0),
        ("+1.234,5", 123_450),
        (Decimal("12.34"), 1_234),
        (123, 12_300),
    ],
)
def test_json_importa_importes_espanoles_a_centimos(raw, expected):
    assert modelo100.parse_modelo100_json({"0003": raw}) == {"0003": expected}


@pytest.mark.parametrize("raw", ["12,345", "1.23,45", "12.34", "--1,00", "", "NaN", 1.25, True])
def test_json_rechaza_importes_malformados_o_float(raw):
    with pytest.raises(ValueError):
        modelo100.parse_modelo100_json({"0003": raw})


def test_json_admite_formato_renta_open_cli_y_rechaza_claves_ajenas():
    payload = {"resumen": {"Rendimientos": 123.45}, "casillas": {"0003": "12.345,67", "0670": "-123,45"}}
    assert modelo100.parse_modelo100_json(payload) == {"0003": 1_234_567, "0670": -12_345}
    with pytest.raises(ValueError, match="código de casilla"):
        modelo100.parse_modelo100_json({"0003": "1,00", "xyz": "0,00"})


def test_texto_modelo100_extrae_casillas_miles_negativos_y_ceros():
    text = """Resumen de declaración
[0003] Retribuciones dinerarias: 12.345,67
0013 | 1.234,56
0670    -123,45
0505: 0,00
"""
    assert modelo100.parse_modelo100_text(text) == {
        "0003": 1_234_567,
        "0013": 123_456,
        "0670": -12_345,
        "0505": 0,
    }


@pytest.mark.parametrize(
    "text",
    ["[0003] sin importe", "0003: 12,345", "0003: 1.23,45", "0003: 1,00\n0003: 2,00"],
)
def test_texto_rechaza_pares_malformados_o_duplicados(text):
    with pytest.raises(ValueError):
        modelo100.parse_modelo100_text(text)


@pytest.mark.parametrize("text", [None, 42])
def test_texto_exige_str(text):
    with pytest.raises(TypeError):
        modelo100.parse_modelo100_text(text)


def test_import_texto_modelo100_crea_case_y_evalua_la_cadena_real():
    parsed = modelo100.parse_modelo100_text("0003: 50.000,00\n0013: 3.000,00\n0670: 4.321,00")
    imported = modelo100.import_to_case(
        parsed, residence_code="MD", exercise=2026, birth_date=date(1980, 5, 4),
        withholding_cents=400_000,
    )

    assert imported.case.compensation.gross_cents == 5_000_000
    assert imported.case.compensation.social_security_cents == 300_000
    assert imported.declared_boxes == {"0670": 432_100}
    assessment = vertical_irpf.assess(imported.case)
    assert assessment.value("gross_employment_income") == 5_000_000
    assert assessment.value("modelo100_final_tax_due") is not None


def test_import_json_renta_open_conserva_casillas_liquidadas_y_senala_fuera_de_alcance():
    parsed = modelo100.parse_modelo100_json(
        {"casillas": {"0003": "30.000,00", "0013": "1.800,00", "0435": "25.400,00",
                      "0545": "2.100,00", "0670": "450,00", "0524": "80,00"}}
    )
    imported = modelo100.import_to_case(
        parsed, residence_code="CT", exercise=2026, birth_date=date(1975, 1, 1),
        transitional_home_eligible=True,
    )

    assert imported.declared_boxes == {"0435": 2_540_000, "0545": 210_000, "0670": 45_000}
    assert imported.out_of_scope_boxes == ("0524",)
    assert imported.case.transitional_home_eligible is True
    assert imported.missing_questionnaire_fields
    assert any("liquidez_disponible" in field for field in imported.missing_questionnaire_fields)
    assert any("circunstancias_familiares" in field for field in imported.missing_questionnaire_fields)


def test_import_result_es_inmutable_y_no_infiere_deducciones():
    imported = modelo100.import_to_case(
        {"0003": 2_000_000, "0545": 100_000}, residence_code="AN", exercise=2026,
        birth_date=date(1990, 2, 1),
    )
    assert imported.case.primary_residence_transitional_amount_cents == 0
    with pytest.raises(TypeError):
        imported.declared_boxes["0545"] = 0
    with pytest.raises((AttributeError, TypeError)):
        imported.out_of_scope_boxes += ("x",)
