"""Modelo 100 de 2025. Exportación local de dos casos sintéticos de Renta WEB Open."""

from __future__ import annotations

from datetime import date
from functools import cache
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET

import xmlschema

import vertical_catala as vc
from vertical_irpf_2025 import evaluate_irpf_2025


_SPEC = Path(__file__).parent / "schema" / "modelo100" / "2025"
_XSD_SHA256 = "7b3b7921ba4f7c3c7ec5f3809a08f1d06eb8ed02cbd13e22326e2e410785a780"
# Territorio de Quod, tipo_CCAA del XSD y nombre de la escala de Catala.
_CASES = {
    "rwo_2025_madrid_30000": ("MD", "12", "Madrid"),
    "rwo_2025_galicia_30000": ("GA", "11", "Galicia"),
}


@cache
def _schema() -> xmlschema.XMLSchema:
    source = (_SPEC / "Renta2025.xsd").read_bytes()
    if sha256(source).hexdigest() != _XSD_SHA256:
        raise ValueError("La huella del XSD de Renta 2025 no coincide con la publicada en Quod")
    return xmlschema.XMLSchema(source, allow="none", defuse="always")


def validar_xml(xml: str | bytes) -> None:
    """Valida contenido en memoria contra el XSD fijado. Lanza ValueError si no cumple."""
    data = xml.encode("utf-8") if isinstance(xml, str) else xml
    try:
        # Un texto recibido por MCP nunca se interpreta como una ruta ni como una URL.
        document = xmlschema.XMLResource(BytesIO(data), allow="none", defuse="always")
        _schema().validate(document)
    except (xmlschema.XMLSchemaException, ET.ParseError) as exc:
        raise ValueError("XML no válido para el XSD de Renta 2025") from exc


def _amounts(parent: ET.Element, **fields: int) -> None:
    """Serializa céntimos enteros en el orden de xs:sequence."""
    for name, cents in fields.items():
        euros, fraction = divmod(abs(cents), 100)
        ET.SubElement(parent, name).text = f"{'-' if cents < 0 else ''}{euros}.{fraction:02d}"


def _state_scale(base: int) -> int:
    # Casillas 0528 y 0530 por separado, antes de restar una de otra.
    zero = vc.money(0)
    return int(vc.run(
        "State_gross_tax_2025", "StateGeneralScale2025", "lirpf_2025",
        general_taxable_base=vc.money(base), state_personal_and_family_allowance=zero,
        minimum_in_general_base=zero, food_annuities_to_children=zero,
        children_entitled_to_descendants_allowance=vc.boolean(False),
    ).general_base_gross_tax)


def generar_xml(case_id: str = "rwo_2025_madrid_30000", *, confirmed: bool = False) -> str:
    """Devuelve el XML validado de un caso sintético. No escribe, firma ni envía nada."""
    if confirmed is not True:
        raise PermissionError("Generar el XML requiere confirmación expresa (confirmed=True)")
    if case_id not in _CASES:
        raise ValueError("Caso fuera del alcance del exportador de Renta 2025")
    region, code, community = _CASES[case_id]
    birth = date(1990, 1, 1)
    gross, contributions = 3_000_000, 195_000
    boxes = evaluate_irpf_2025({
        "region": region, "birth_date": birth, "gross_employment_cents": gross,
        "social_security_cents": contributions, "filing_mode": "Individual",
    }, backend="python")
    # Solo trabajo, sin reducciones, ahorro, retenciones, deducciones ni incrementos.
    net = boxes["0025"]
    base = boxes["0505"]
    state_min, regional_min = boxes["0519"], boxes["0520"]
    regional = vc.run(
        f"{community}_scale_2025", f"{community}GeneralScale2025", "ccaa_2025",
        general_taxable_base=vc.money(base), minimum_in_general_base=vc.money(regional_min),
    )

    root = ET.Element("Declaracion", modelo="100", ejercicio="2025", periodo="0A", versionxsd="1.02")
    aux = ET.SubElement(root, "Aux")
    ET.SubElement(aux, "Idioma").text = "E"
    ET.SubElement(aux, "VERSION").text = "QUOD"
    taxpayer = ET.SubElement(ET.SubElement(root, "DatosIdentificativos"), "Declarante")
    nif = "12345678Z"
    for name, value in (
        ("INDV", "1"), ("DPNIF_D", nif), ("DP_APENOM_D", "PRUEBA QUOD"),
        ("ECIVIL", "1"), ("DPFNAC_D", birth.strftime("%d/%m/%Y")), ("SEXO_D", "H"),
    ):
        ET.SubElement(taxpayer, name).text = value

    economic = ET.SubElement(root, "DatosEconomicos", codigoCADeclaracion=code, TIPOTRIBUTACION="1")
    inputs = ET.SubElement(economic, "TomaDatosAmpliada", codigoCA=code, titular="2", nif=nif)
    work = ET.SubElement(inputs, "RdtoTrabajo")
    _amounts(ET.SubElement(work, "RendimientoTrabajo"), IDII=gross, IDRE=0, GSS=contributions)
    prior_net = gross - contributions
    _amounts(work, TPDIN=gross, TPING=gross, TPGSS=contributions, TPRNP=prior_net)

    results = ET.SubElement(economic, "Resultados")
    _amounts(ET.SubElement(results, "RdtoTrabajoRes"), SUMTPRNP=prior_net,
             TPOGD=prior_net - net, TPRDTO=net, TPTOTAL=net)
    _amounts(ET.SubElement(results, "BaseImponibleRes"), SUMARDTO=net,
             BIGRALH=boxes["0435"], BIAHOH=boxes["0460"])
    _amounts(ET.SubElement(results, "BaseLiquidableRes"), BIGRALJ=boxes["0435"],
             BLGRAL=base, BLGGRAV=base, BIAHOJ=boxes["0460"], BLAHOJ=boxes["0510"])
    _amounts(ET.SubElement(results, "MinimoPerFamRes"), MPER=state_min, MPERAU=regional_min,
             MPERFA=state_min, MPERFAAU=regional_min, MBGRAL=state_min, MBGRALAU=regional_min)

    tax = ET.SubElement(results, "CalculoImpuestoRes")
    state_net, regional_net = boxes["0570"], boxes["0571"]
    _amounts(
        ET.SubElement(tax, "GravamenesRes"),
        CEXGE1=_state_scale(base), CEXGA1=int(regional.base_scale_tax),
        CEXGE2=_state_scale(state_min), CEXGA2=int(regional.minimum_scale_tax),
        CIGEST=boxes["0545"], CIGAUT=boxes["0546"],
        CINTEST=boxes["0545"], CINTAUT=boxes["0546"],
        CLIQEST=state_net, CLIQAUT=regional_net, CLEIN=state_net, CLAIN=regional_net,
    )
    # Las claves internas 0585 y 0595 representan total y diferencial (AEAT 0587 y 0610).
    total = boxes["0585"]
    _amounts(ET.SubElement(tax, "CuotaAutoliquidacionRes"), CLIQT=total, CAUTLIQ=total)
    _amounts(ET.SubElement(tax, "RetencionesRes"), RET1=0, PAGOS=0)
    _amounts(ET.SubElement(tax, "CuotaDiferencialRes"), CDIF=boxes["0595"])
    _amounts(tax, RESULTADO=boxes["0670"])
    _amounts(ET.SubElement(results, "IrpfCCAARes"), CLAINO=regional_net, IRPFCCAA=regional_net)
    _amounts(ET.SubElement(results, "IngresoDevolucionRes"), RESINGDEV=boxes["0670"])

    xml = ET.tostring(root, encoding="utf-8", xml_declaration=True).decode("utf-8")
    validar_xml(xml)
    return xml
