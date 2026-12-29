"""Contraste local del XML de Quod con el diseño y las capturas oficiales de 2025."""

from decimal import Decimal
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest
import xmlschema

from modelo100_export import Identificacion, XmlFueraDeAlcance, generar_xml, generar_xml_desde_hechos, validar_xml

ROOT = Path(__file__).resolve().parents[2]
SPEC = ROOT / "engine/schema/modelo100/2025"
CAPTURES = ROOT / "tests/golden_aeat/rwo_2025_cache"


@pytest.fixture(scope="module")
def official_schema():
    return xmlschema.XMLSchema(SPEC / "Renta2025.xsd")


@pytest.mark.parametrize("case_id,code", [("madrid_30000", "12"), ("galicia_30000", "11")])
def test_exporta_calculo_catala_contra_captura_y_diseno_oficial(case_id, code, official_schema):
    xml = generar_xml(f"rwo_2025_{case_id}", confirmed=True)
    official_schema.validate(xml)
    root = ET.fromstring(xml)
    capture = json.loads((CAPTURES / f"{case_id}.response.json").read_bytes(), parse_float=Decimal)
    data = capture["input_applied"]
    assert root.attrib == dict(modelo="100", ejercicio="2025", periodo="0A", versionxsd="1.02")
    assert root.find("OtraDeclaracion") is None
    assert root.find("DatosIngresoDevolucion") is None
    assert root.findtext(".//DPNIF_D") == data["declarante"]["nif"]
    assert root.findtext(".//DPFNAC_D") == data["declarante"]["fnac"]
    economic = root.find("DatosEconomicos")
    assert economic.attrib == dict(codigoCADeclaracion=code, TIPOTRIBUTACION="1")
    assert economic.find("TomaDatosAmpliada").attrib == dict(
        codigoCA=code, titular="2", nif=data["declarante"]["nif"],
    )
    for tag, box in (("IDII", "0003"), ("TPDIN", "0003"), ("GSS", "0013"), ("TPGSS", "0013")):
        assert Decimal(root.findtext(f".//{tag}")) == data["casillas"][box]

    summary = capture["resumen"]
    for tag, label in {
        "TPRDTO": "Rendimiento neto", "TPTOTAL": "Rendimiento neto reducido",
        "BIGRALH": "Base imponible general", "BLGGRAV": "Base liquidable general sometida a gravamen",
        "MPERFA": "Mínimo personal y familiar. Parte estatal",
        "MPERFAAU": "Mínimo personal y familiar. Parte autonómica",
        "CINTEST": "Cuota íntegra estatal", "CINTAUT": "Cuota íntegra autonómica",
        "CLIQEST": "Cuota líquida estatal", "CLIQAUT": "Cuota líquida autonómica",
        "CLEIN": "Cuota líquida estatal incrementada", "CLAIN": "Cuota líquida autonómica incrementada",
        "CLIQT": "Cuota líquida incrementada total", "CAUTLIQ": "Cuota resultante de la autoliquidación",
        "CDIF": "Cuota diferencial", "RESULTADO": "Resultado de la declaración",
        "RESINGDEV": "Resultado de la declaración",
    }.items():
        assert root.findtext(f".//{tag}") == f"{summary[label]:.2f}", tag


def test_diccionarios_oficiales_y_rutas_de_las_casillas():
    paths = set()
    for filename, digest in (
        ("diccionarioXSD_2025.properties", "227eb76546184338bbef260781e115c746fd971719173b3cda85035f9cd1264f"),
        ("diccionarioDlgXSD_2025.properties", "e0ef397a576ce90b47d05491db19b3f02c64ff2477dfeb8d759ad93a828a408a"),
    ):
        raw = (SPEC / filename).read_bytes()
        assert sha256(raw).hexdigest() == digest
        paths.update(line.partition("=[")[2].partition("]")[0] for line in raw.decode().splitlines())

    def check_paths(node, path):
        if not len(node):
            assert path in paths
        for child in node:
            check_paths(child, f"{path}/{child.tag}")

    root = ET.fromstring(generar_xml(confirmed=True))
    for section in ("DatosIdentificativos", "DatosEconomicos"):
        check_paths(root.find(section), "/" + section)


def test_xsd_exige_justificantes_para_rectificar():
    # Solo prueba la estructura de la página 3 con justificantes ficticios.
    root = ET.fromstring(generar_xml(confirmed=True))
    other = ET.fromstring("""
        <OtraDeclaracion>
          <AutoliquidacionRectificativa>
            <OTRADECLARACION>1</OTRADECLARACION>
            <ZAUTORE>1</ZAUTORE>
            <DatosDeclaracionPrevia>
              <JUSTFDLG>0000000000000</JUSTFDLG>
              <INGPREVIOS>100.00</INGPREVIOS>
              <PAGOSPRE>100.00</PAGOSPRE>
            </DatosDeclaracionPrevia>
          </AutoliquidacionRectificativa>
          <PJUSTIFICANTEOD>0000000000000</PJUSTIFICANTEOD>
        </OtraDeclaracion>""")
    root.insert(2, other)
    validar_xml(ET.tostring(root))
    for tag in ("JUSTFDLG", "PJUSTIFICANTEOD"):
        parent = other.find(f".//{tag}/..")
        field = parent.find(tag)
        parent.remove(field)
        with pytest.raises(ValueError, match="XSD"):
            validar_xml(ET.tostring(root))
        parent.insert(0, field)


@pytest.mark.parametrize("confirmed", [False, None, 1, "true"])
def test_exige_confirmacion_booleana_explicita(confirmed):
    with pytest.raises(PermissionError, match="confirmed=True"):
        generar_xml(confirmed=confirmed)


def test_sin_confirmacion_o_caso_fuera_de_alcance():
    with pytest.raises(PermissionError):
        generar_xml()
    with pytest.raises(ValueError, match="fuera del alcance"):
        generar_xml("rwo_2025_madrid_30000_pension_150001", confirmed=True)


def test_rechaza_otro_ejercicio_y_xml_inseguro():
    xml = generar_xml(confirmed=True)
    for invalid in (
        xml.replace('ejercicio="2025"', 'ejercicio="2024"'),
        xml.replace("4598.02", "4598,02"),
        '<!DOCTYPE x [<!ENTITY x SYSTEM "file:///example">]><x>&x;</x>',
        "https://example.invalid/declaracion.xml",
    ):
        with pytest.raises(ValueError, match="XSD"):
            validar_xml(invalid)


def _extended_xml(facts, married=False):
    identity = Identificacion("12345678Z", "PRUEBA QUOD", "H", "2" if married else "1")
    return generar_xml_desde_hechos({
        "region": "MD", "birth_date": date(1980, 1, 1), "gross_employment_cents": 4_000_000, **facts,
    }, identity, confirmed=True)


def test_inmuebles_arrendados_imputacion_y_anexo_c1(official_schema):
    xml = _extended_xml({"properties": [
        {"cadastral_reference": "1234567AB1234C0001DE", "situation": "1",
         "rent_cents": 1_000_000, "rented_days": 292, "imputed_days": 73,
         "ownership_share": "0.5", "cadastral_value_cents": 10_000_000, "cadastral_value_revised": True,
         "financing_expenses_cents": 50_000, "repair_expenses_cents": 30_000, "other_necessary_expenses_cents": 20_000,
         "claimed_amortization_cents": 300_000, "acquisition_cost_satisfied_cents": 10_000_000,
         "tenant_nif": "00000000T", "contract_date": date(2025, 1, 1), "qualifying_social_housing_arrangement": True},
        {"cadastral_reference": "1234567AB1234C0002DE", "situation": "1",
         "commercial_rent_cents": 100_000, "financing_expenses_cents": 110_000},
    ]})
    official_schema.validate(xml)
    root = ET.fromstring(xml)
    first, second = root.findall(".//Inmueble")
    assert first.findtext("PC") == "50.00"
    assert first.findtext("DisposicionTitulares/C_RII") == "110.00"
    assert first.findtext("DisposicionTitulares/C_REV") == "SI"
    assert first.findtext(".//ElemRAR/RAR2") == "1"
    assert first.findtext("C_RN") == "6000.00"
    assert first.findtext("C_REDARR") == "4200.00"
    assert first.findtext("C_AMORT") == "3000.00"
    assert second.findtext(".//TAR2") == "1"
    assert second.findtext("C_INTGRCEF") == second.findtext("InfAnexoC1/C1ICPFEM0") == "100.00"
    assert root.findtext(".//InmueblesRes/IRIM") == "110.00"
    assert root.findtext(".//InmueblesRes/RNCIT") == "1800.00"
    assert root.findtext(".//SUMARDTO") == root.findtext(".//BIGRALH") == "39910.00"


def test_conjunta_monoparental_familia_y_minimos(official_schema):
    xml = _extended_xml({
        "region": "GA", "filing_mode": "Joint", "family_unit_modality": "ParentAndChildrenModality",
        "contributor_disability_level": "Between33And65", "contributor_requires_assistance_or_reduced_mobility": True,
        "descendants": [
            {"birth_date": date(2016, 1, 1), "apellidos_nombre": "PRUEBA MAYOR", "vinculacion": "B"},
            {"birth_date": date(2024, 1, 1), "apellidos_nombre": "PRUEBA MENOR", "vinculacion": "B",
             "disability_level": "AtLeast65"},
        ],
        "ascendants": [{"birth_date": date(1945, 1, 1), "apellidos_nombre": "PRUEBA ASCENDIENTE",
                        "vinculacion": "D", "nif": "00000000T", "disability_level": "Between33And65"}],
    })
    official_schema.validate(xml)
    root = ET.fromstring(xml)
    assert root.find("DatosEconomicos").get("TIPOTRIBUTACION") == "2"
    assert root.find(".//INDV") is None
    assert len(root.findall(".//Hijo")) == 2
    assert root.findtext(".//DPGMIN_D") == "2"
    assert root.findtext(".//MINUSDLG") == "3"
    assert root.findtext(".//PCTMINASDLG") == "1"
    assert root.findtext(".//REDCONJUNTA") == root.findtext(".//JREDU11") == "2150.00"
    assert root.findtext(".//MPER") == "5550.00"
    assert root.findtext(".//MDESAU") == "8239.00"
    assert root.findtext(".//MASCAU") == "2659.00"
    assert root.findtext(".//MDIS") == "21000.00"
    assert root.findtext(".//MPERFA") == "37000.00"


def test_conjunta_conyuges_y_remanente(official_schema):
    xml = _extended_xml({
        "filing_mode": "Joint", "family_unit_modality": "SpousesModality",
        "gross_employment_cents": 0, "savings_income_cents": 500_000,
        "spouse": {"apellidos_nombre": "PRUEBA DOS", "sexo": "M", "nif": "00000000T", "birth_date": date(1980, 2, 1)},
    }, married=True)
    official_schema.validate(xml)
    root = ET.fromstring(xml)
    assert root.findtext(".//DPNIF_C") == "00000000T"
    assert root.findtext(".//JREDU11") == "0.00"
    assert root.findtext(".//JREDU21") == root.findtext(".//REDCONJUNTA") == "3400.00"
    assert root.findtext(".//BLAHOJ") == "1600.00"


@pytest.mark.parametrize("facts, missing", [
    ({"residential_rent_cents": 1_000_000}, "cadastral_reference"),
    ({"imputed_days": 365, "cadastral_value_cents": 1_000_000, "cadastral_reference": "ABC"}, "situation"),
    ({"descendants": [{"birth_date": date(2024, 1, 1)}]}, "apellidos_nombre"),
    ({"descendants": [{"birth_date": date(2024, 1, 1), "apellidos_nombre": "PRUEBA"}]}, "vinculacion"),
    ({"ascendants": [{"birth_date": date(1945, 1, 1)}]}, "nif"),
    ({"filing_mode": "Joint", "family_unit_modality": "SpousesModality"}, "cónyuge"),
    ({"filing_mode": "Joint", "family_unit_modality": "ParentAndChildrenModality"}, "hijos"),
])
def test_bloquea_identificacion_incompleta(facts, missing):
    with pytest.raises(XmlFueraDeAlcance, match=missing):
        _extended_xml(facts)


def test_xml_desde_hechos_requiere_confirmacion():
    with pytest.raises(PermissionError):
        generar_xml_desde_hechos({}, Identificacion("12345678Z", "PRUEBA", "M", "1"))


def test_xml_no_inventa_el_desglose_del_gasto_agregado(official_schema):
    xml = _extended_xml({
        "cadastral_reference": "1234567AB1234C0001DE", "situation": "1",
        "residential_rent_cents": 1_000_000, "financing_and_repair_expenses_cents": 125_000,
        "withholdings_cents": 500_000,
    })
    official_schema.validate(xml)
    root = ET.fromstring(xml)
    assert root.findtext(".//C_INTGRCEA") == "1250.00"
    assert root.find(".//C_GASFIN") is None and root.find(".//C_GRCEA") is None
    assert root.findtext(".//RET1") == "5000.00"
    assert root.findtext(".//RNCIT") == "4375.00"
