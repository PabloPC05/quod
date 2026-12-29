"""Contraste local del XML de Quod con el diseño y las capturas oficiales de 2025."""

from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest
import xmlschema

from modelo100_export import generar_xml, validar_xml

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
