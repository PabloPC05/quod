"""Modelo 100 de 2025. Exportación local de expedientes individuales y casos sintéticos de Renta WEB Open."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from functools import cache
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET

import xmlschema

import vertical_catala as vc
from ingest.confirmation import ConfirmationPackage, Individual2025, finalize_irpf
from vertical_irpf_2025 import evaluate_irpf_2025, fund_gain_2025


_SPEC = Path(__file__).parent / "schema" / "modelo100" / "2025"
_XSD_SHA256 = "7b3b7921ba4f7c3c7ec5f3809a08f1d06eb8ed02cbd13e22326e2e410785a780"
# Ejemplos reproducibles del exportador original.
_CASES = {
    "rwo_2025_madrid_30000": "MD",
    "rwo_2025_galicia_30000": "GA",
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


class XmlFueraDeAlcance(ValueError):
    """El cálculo es posible, pero faltan datos para representar la declaración."""


@dataclass(frozen=True)
class Identificacion:
    nif: str
    apellidos_nombre: str
    sexo: str
    estado_civil: str


def _decimal(cents: int) -> str:
    euros, fraction = divmod(abs(cents), 100)
    return f"{'-' if cents < 0 else ''}{euros}.{fraction:02d}"


def _amounts(parent: ET.Element, **fields: int) -> None:
    """Serializa céntimos enteros en el orden de xs:sequence."""
    for name, cents in fields.items():
        ET.SubElement(parent, name).text = _decimal(cents)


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
    region = _CASES[case_id]
    facts = {
        "region": region, "birth_date": date(1990, 1, 1), "gross_employment_cents": 3_000_000,
        "social_security_cents": 195_000, "withholdings_cents": 0, "employment_withholding_cents": 0,
        "savings_income_cents": 0, "dividend_cents": 0, "custody_expenses_cents": 0,
        "interest_withholding_cents": 0, "fund_values": (), "fund_withholdings": (),
    }
    return _render(facts, evaluate_irpf_2025(facts, backend="python"),
                   Identificacion("12345678Z", "PRUEBA QUOD", "H", "1"))


def generar_xml_confirmado(package: ConfirmationPackage, identity: Identificacion, *, confirmed: bool = False) -> str:
    """Reverifica los documentos y reproduce la liquidación aceptada antes de exportar."""
    if not isinstance(package._case, Individual2025):
        raise ValueError("Se requiere una declaración individual de 2025")
    facts, boxes = finalize_irpf(package, confirmed=confirmed)
    return _render(facts, boxes, identity)


def _render(facts: dict, boxes: dict, identity: Identificacion) -> str:
    if facts.get("sole_minor_birth_date"):
        raise XmlFueraDeAlcance("XML del menor bloqueado. Faltan identificación y vinculación del hijo.")
    if "commercial_rent_cents" in facts:
        raise XmlFueraDeAlcance("XML del alquiler bloqueado. Faltan identificación y datos catastrales del inmueble.")
    sale = facts.get("listed_share_sale_cents")
    issuer = facts.get("listed_share_issuer", "").strip().upper()
    if sale is not None and not 1 <= len(issuer) <= 20:
        raise XmlFueraDeAlcance("XML de acciones bloqueado. Se requiere la entidad emisora (1 a 20 caracteres).")
    pension = boxes["0465"]
    if pension != boxes["0468"] or (pension and boxes["0435"] - boxes["0505"] != pension):
        raise XmlFueraDeAlcance("XML del plan bloqueado. Falta el tratamiento de aportaciones no aplicadas.")
    donation = facts.get("donations_to_foundations_cents", 0)
    code, community = {"MD": ("12", "Madrid"), "GA": ("11", "Galicia")}[facts["region"]]
    birth = facts["birth_date"]
    gross, contributions = facts["gross_employment_cents"], facts["social_security_cents"]
    employment_ret = facts["employment_withholding_cents"]
    funds_ret = sum(facts["fund_withholdings"])
    movable_ret = facts["withholdings_cents"] - employment_ret - funds_ret
    interest, dividend = facts["savings_income_cents"], facts["dividend_cents"]
    interest_ret, custody = facts["interest_withholding_cents"], facts["custody_expenses_cents"]
    net = boxes["0025"]
    base = boxes["0505"]
    state_min, regional_min = boxes["0519"], boxes["0520"]
    regional = vc.run(
        f"{community}_scale_2025", f"{community}GeneralScale2025", "ccaa_2025",
        general_taxable_base=vc.money(base), minimum_in_general_base=vc.money(boxes["0523"]),
    )

    root = ET.Element("Declaracion", modelo="100", ejercicio="2025", periodo="0A", versionxsd="1.02")
    aux = ET.SubElement(root, "Aux")
    ET.SubElement(aux, "Idioma").text = "E"
    ET.SubElement(aux, "VERSION").text = "QUOD"
    taxpayer = ET.SubElement(ET.SubElement(root, "DatosIdentificativos"), "Declarante")
    nif = identity.nif
    for name, value in (
        ("INDV", "1"), ("DPNIF_D", nif), ("DP_APENOM_D", identity.apellidos_nombre),
        ("ECIVIL", identity.estado_civil), ("DPFNAC_D", birth.strftime("%d/%m/%Y")), ("SEXO_D", identity.sexo),
    ):
        ET.SubElement(taxpayer, name).text = value

    economic = ET.SubElement(root, "DatosEconomicos", codigoCADeclaracion=code, TIPOTRIBUTACION="1")
    inputs = ET.SubElement(economic, "TomaDatosAmpliada", codigoCA=code, titular="2", nif=nif)
    work = ET.SubElement(inputs, "RdtoTrabajo")
    _amounts(ET.SubElement(work, "RendimientoTrabajo"), IDII=gross, IDRE=employment_ret, GSS=contributions)
    prior_net = gross - contributions
    _amounts(work, TPDIN=gross, TPING=gross, TPGSS=contributions, TPRNP=prior_net)

    if interest or dividend or custody:
        movable = ET.SubElement(ET.SubElement(inputs, "RdtoCapitalMobiliario"), "RdtoCapitalMobiliarioAhorro")
        for tag, amount, retained, expenses in (
            ("B11", interest, interest_ret, 0), ("B13", dividend, movable_ret - interest_ret, custody),
        ):
            if amount or retained or expenses:
                group = ET.SubElement(movable, tag, valor=_decimal(amount))
                _amounts(ET.SubElement(group, "Registro" + tag), **{
                    "IMP1D" + tag: amount, "IMP2D" + tag: retained, "IMP3D" + tag: expenses,
                })
        _amounts(movable, B1II=interest + dividend, B1GD=custody, B1RN=boxes["0040"], B1RNR=boxes["0040"])
    if facts["fund_values"]:
        funds = ET.SubElement(inputs, "GPFondos")
        for (cost, value), retained in zip(facts["fund_values"], facts["fund_withholdings"], strict=True):
            fund = ET.SubElement(funds, "Fondo")
            _amounts(fund, VT1=value, VAD1=cost, RET=retained, G2VTTF=value, G2VATF=cost)
            gain = fund_gain_2025(vc, cost, value)
            if gain >= 0:
                _amounts(fund, G2GANF=gain, G2A_R0=gain)
            else:
                _amounts(fund, G2PERF=-gain, G2A_R1=-gain)

    if sale is not None:
        cost = facts["listed_share_cost_cents"]
        equity = ET.SubElement(ET.SubElement(inputs, "GPAcciones"), "EntidadAccion")
        ET.SubElement(equity, "G2B_DE").text = issuer
        transactions = ET.SubElement(equity, "G2B_A", valor=_decimal(sale))
        ET.SubElement(transactions, "ENTIDAD").text = issuer
        _amounts(ET.SubElement(transactions, "TRANSACCION"), IT=sale, IA=cost)
        _amounts(equity, G2B_B=cost, G2B_C=boxes["0336"], G2B_D=boxes["0336"])
    if pension:
        social = ET.SubElement(ET.SubElement(inputs, "RedBaseImponible"), "RedPrevisionSocial")
        _amounts(ET.SubElement(social, "RedRegimenGeneral"),
                 V01PP2ORGEA=pension, RGAP=pension, RSUMAD=boxes["0468"])
    if donation:
        _amounts(ET.SubElement(ET.SubElement(inputs, "AnexoA"), "DeduccionDonativos"), IMPFAUP=donation)

    results = ET.SubElement(economic, "Resultados")
    _amounts(ET.SubElement(results, "RdtoTrabajoRes"), SUMTPRNP=prior_net,
             TPOGD=boxes["0019"], TPRDTO=net + boxes["0023"], TPRRT=boxes["0023"], TPTOTAL=net)
    if interest or dividend or custody:
        summary = ET.SubElement(results, "RdtoCapitalMobiliarioRes")
        _amounts(ET.SubElement(summary, "RdtoCapitalMobiliarioAhorroRes"), SUMB1RNR=boxes["0040"])
    if facts["fund_values"]:
        _amounts(ET.SubElement(results, "GPFondosRes"), G2A_RT0=boxes["0324"], G2A_RT1=boxes["0325"])
    if sale is not None:
        _amounts(ET.SubElement(results, "GPAccionesRes"), G2B_RT0=boxes["0336"])
    _amounts(ET.SubElement(results, "BaseImponibleRes"), SUMARDTO=net,
             BIGRALH=boxes["0435"], BIAHOH=boxes["0460"])
    if pension:
        _amounts(ET.SubElement(results, "RedBaseImponibleRes"), RGTOT=boxes["0468"], RGAPOREJ=pension)
    _amounts(ET.SubElement(results, "BaseLiquidableRes"), BIGRALJ=boxes["0435"],
             **({"JREDU12": boxes["0468"]} if pension else {}),
             BLGRAL=base, BLGGRAV=base, BIAHOJ=boxes["0460"], BLAHOJ=boxes["0510"])
    _amounts(ET.SubElement(results, "MinimoPerFamRes"), MPER=state_min, MPERAU=regional_min,
             MPERFA=state_min, MPERFAAU=regional_min, MBGRAL=boxes["0521"], MBAHO=boxes["0522"],
             MBGRALAU=boxes["0523"], MBAHOAU=boxes["0524"])

    tax = ET.SubElement(results, "CalculoImpuestoRes")
    state_net, regional_net = boxes["0570"], boxes["0571"]
    _amounts(
        ET.SubElement(tax, "GravamenesRes"),
        CEXGE1=_state_scale(base), CEXGA1=int(regional.base_scale_tax),
        CEXGE2=_state_scale(boxes["0521"]), CEXGA2=int(regional.minimum_scale_tax),
        CIGEST=boxes["0545"] - boxes["0540"], CIGAUT=boxes["0546"] - boxes["0541"],
        CIEEST=boxes["0540"], CIEAUT=boxes["0541"],
        CINTEST=boxes["0545"], CINTAUT=boxes["0546"],
        **({"DED3E": boxes["0552"], "DED3A": boxes["0553"]} if donation else {}),
        CLIQEST=state_net, CLIQAUT=regional_net, CLEIN=state_net, CLAIN=regional_net,
    )
    # La clave interna 0585 representa el total (AEAT 0587).
    total = boxes["0585"]
    _amounts(ET.SubElement(tax, "CuotaAutoliquidacionRes"), CLIQT=total, CAUTLIQ=boxes["0595"])
    _amounts(ET.SubElement(tax, "RetencionesRes"), RET1=employment_ret, RET2=movable_ret,
             RET8=funds_ret, PAGOS=facts["withholdings_cents"])
    _amounts(ET.SubElement(tax, "CuotaDiferencialRes"), CDIF=boxes["0610"])
    _amounts(tax, RESULTADO=boxes["0670"])
    _amounts(ET.SubElement(results, "IrpfCCAARes"), CLAINO=regional_net, IRPFCCAA=regional_net)
    if donation:
        _amounts(ET.SubElement(ET.SubElement(results, "AnexoARes"), "DeduccionDonativosRes"),
                 FAUP=boxes["donation_base"], DEDAUP=boxes["0724"])
    _amounts(ET.SubElement(results, "IngresoDevolucionRes"), RESINGDEV=boxes["0670"])

    xml = ET.tostring(root, encoding="utf-8", xml_declaration=True).decode("utf-8")
    validar_xml(xml)
    return xml
