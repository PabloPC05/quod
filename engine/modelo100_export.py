"""Modelo 100 de 2025. Exportación local de declaraciones individuales y conjuntas de Madrid y Galicia."""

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
from vertical_irpf_2025 import (
    _inputs, _lease_reduction, _properties, _property_boxes, evaluate_irpf_2025, fund_gain_2025,
)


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


def generar_xml_desde_hechos(facts: dict, identity: Identificacion, *, confirmed: bool = False) -> str:
    """Calcula y valida localmente hechos explícitos de 2025, sin aceptar casillas calculadas.

    Cada inmueble requiere cadastral_reference y situation. Los familiares llevan
    apellidos_nombre, birth_date y vinculacion. El ascendiente necesita además nif.
    En conjunta con cónyuge, spouse contiene nif, apellidos_nombre, birth_date y sexo.
    """
    if confirmed is not True:
        raise PermissionError("Generar el XML requiere confirmación expresa (confirmed=True)")
    if not isinstance(facts.get("birth_date"), date) or facts.get("region") not in ("MD", "GA"):
        raise XmlFueraDeAlcance("Se requieren fecha de nacimiento y comunidad (MD o GA) del declarante")
    data = _inputs(facts)
    return _render(data, evaluate_irpf_2025(data, backend="python"), identity)


def _required(row, key, subject):
    value = row.get(key)
    if value is None or not str(value).strip():
        raise XmlFueraDeAlcance(f"XML de {subject} bloqueado. Falta {key}.")
    return str(value).strip()


def _date(value):
    if not isinstance(value, date):
        raise XmlFueraDeAlcance("Falta fecha identificativa")
    return value.strftime("%d/%m/%Y")


def _disability(parent, tag, person, prefix=""):
    level = person.get(prefix + "disability_level", "None")
    if level != "None":
        assistance = person.get(prefix + "requires_assistance_or_reduced_mobility", False)
        ET.SubElement(parent, tag).text = "3" if level == "AtLeast65" else ("2" if assistance else "1")


def _family(parent, facts, identity, joint):
    taxpayer = ET.SubElement(parent, "Declarante")
    if not joint:
        ET.SubElement(taxpayer, "INDV").text = "1"
    for name, value in (
        ("DPNIF_D", identity.nif), ("DP_APENOM_D", identity.apellidos_nombre),
        ("ECIVIL", identity.estado_civil), ("DPFNAC_D", _date(facts["birth_date"])), ("SEXO_D", identity.sexo),
    ):
        if not value or not value.strip():
            raise XmlFueraDeAlcance("Falta identificación del declarante")
        ET.SubElement(taxpayer, name).text = value
    _disability(taxpayer, "DPGMIN_D", facts, "contributor_")

    children = facts.get("descendants", ())
    if facts.get("sole_minor_birth_date"):
        raise XmlFueraDeAlcance("XML del menor bloqueado. Faltan identificación y vinculación del hijo.")
    if joint:
        modality = facts.get("family_unit_modality", "SpousesModality")
        if modality == "SpousesModality":
            spouse = facts.get("spouse") or {}
            if identity.estado_civil != "2" or not spouse:
                raise XmlFueraDeAlcance("Falta identificación del cónyuge o estado civil incompatible")
            node = ET.SubElement(parent, "Conyuge")
            ET.SubElement(node, "DPNIF_C").text = _required(spouse, "nif", "cónyuge")
            ET.SubElement(node, "DP_APENOM_C").text = _required(spouse, "apellidos_nombre", "cónyuge")
            ET.SubElement(node, "DPFNAC_C").text = _date(spouse.get("birth_date"))
            ET.SubElement(node, "SEXO_C").text = _required(spouse, "sexo", "cónyuge")
        elif modality != "ParentAndChildrenModality" or not children:
            raise XmlFueraDeAlcance("La conjunta monoparental requiere identificación de los hijos")
    if children:
        group = ET.SubElement(parent, "Hijos")
        for child in children:
            node = ET.SubElement(group, "Hijo")
            if child.get("nif"):
                ET.SubElement(node, "NIFDLG").text = child["nif"]
            ET.SubElement(node, "APENOMDLG").text = _required(child, "apellidos_nombre", "descendiente")
            ET.SubElement(node, "FNACDLG").text = _date(child.get("birth_date"))
            ET.SubElement(node, "VINCUDLG").text = _required(child, "vinculacion", "descendiente")
            _disability(node, "MINUSDLG", child)
            if child.get("sexo"):
                ET.SubElement(node, "SEXODLG").text = child["sexo"]
            if child.get("adoption_or_foster_care_increase_period"):
                ET.SubElement(node, "FADOPDLG").text = _date(child.get("adoption_date"))
            if child.get("death_date"):
                ET.SubElement(node, "FALLDLG").text = _date(child["death_date"])
    if facts.get("ascendants"):
        group = ET.SubElement(parent, "Ascendientes")
        for person in facts["ascendants"]:
            node = ET.SubElement(group, "Ascendiente")
            ET.SubElement(node, "DNIASDLG").text = _required(person, "nif", "ascendiente")
            ET.SubElement(node, "APENOMDLG_ASC").text = _required(person, "apellidos_nombre", "ascendiente")
            ET.SubElement(node, "ANOASDLG").text = _date(person.get("birth_date"))
            ET.SubElement(node, "VINASDLG").text = _required(person, "vinculacion", "ascendiente")
            _disability(node, "PCTMINASDLG", person)
            if person.get("taxpayers_sharing_minimum", 1) > 1:
                ET.SubElement(node, "CONVASDLG").text = str(person["taxpayers_sharing_minimum"])
            if person.get("death_date"):
                ET.SubElement(node, "FALLASDLG").text = _date(person["death_date"])


def _property_xml(group, row):
    subject = "alquiler" if row["rented_days"] else "inmueble"
    reference = _required(row, "cadastral_reference", subject)
    situation = _required(row, "situation", subject)
    part = row["ownership_share"] * 10_000
    if part.denominator != 1:
        raise XmlFueraDeAlcance("El porcentaje de propiedad admite dos decimales")
    values = _property_boxes(vc, row)
    node = ET.SubElement(group, "Inmueble")
    _amounts(node, PC=part.numerator)
    ET.SubElement(node, "CURBA").text = "1"
    ET.SubElement(node, "CL").text = situation
    ET.SubElement(node, "RC").text = reference
    if row.get("address"):
        ET.SubElement(node, "CDIRECCION").text = row["address"]
    if "cadastral_value_cents" in row:
        _amounts(node, VACATOT=row["cadastral_value_cents"])
    if row["imputed_days"]:
        available = ET.SubElement(node, "DisposicionTitulares")
        ET.SubElement(available, "USODISP").text = "1"
        _amounts(available, C_VC=row["cadastral_value_cents"])
        ET.SubElement(available, "C_REV").text = "SI" if row.get("cadastral_value_revised") else "NO"
        ET.SubElement(available, "C_DIAS").text = str(row["imputed_days"])
        _amounts(available, C_RII=values["0089"])
    if not row["rented_days"]:
        return

    rented = ET.SubElement(node, "InmuebleArrendado")
    ET.SubElement(rented, "USOARR").text = "1"
    details = ET.SubElement(rented, "DatosArrendamiento")
    ET.SubElement(details, "C_DIASARR").text = str(row["rented_days"])
    construction = row.get("cadastral_value_excluding_land_cents", 0)
    cost = row.get("acquisition_cost_satisfied_cents", 0)
    if construction or cost:
        _amounts(details, VCC=construction, COSTEAD=cost)
    lease = ET.SubElement(rented, "Arrendamiento")
    kind = ET.SubElement(lease, "ElemTAR")
    ET.SubElement(kind, "TAR1" if row["dwelling_lease"] else "TAR2").text = "1"
    rate = 0
    if row["dwelling_lease"]:
        old = row.get("contract_signed_before_2023_05_26", False)
        ET.SubElement(ET.SubElement(lease, "ElemFAR"), "FAR1" if old else "FAR2").text = "1"
        # El porcentaje no es una salida del scope. Obtener el código del
        # diálogo aplicando el mismo contrato a un euro de neto positivo.
        rate = int(_lease_reduction(vc, row, vc.money(100)))
        code = {90: "RAR1", 70: "RAR2", 60: "RAR3"}.get(rate)
        if code and not old:
            ET.SubElement(ET.SubElement(lease, "ElemRAR"), code).text = "1"
    if row.get("contract_date"):
        ET.SubElement(lease, "TAFECHACONTRATO").text = _date(row["contract_date"])
    if row.get("tenant_nif"):
        ET.SubElement(lease, "TANIFARREND1").text = row["tenant_nif"]
    ET.SubElement(lease, "DIASARRAM").text = str(row["rented_days"])
    _amounts(lease, V02II=values["0102"])
    repair = row.get("repair_expenses_cents", 0)
    finance = row.get("financing_expenses_cents", 0)
    taxes = row.get("non_state_taxes_and_charges_cents", 0)
    services = row.get("third_party_personal_services_cents", 0)
    other = row.get("other_necessary_expenses_cents", 0)
    if repair or finance:
        _amounts(ET.SubElement(lease, "GastosReparacionConservacionEjercicio"), IMP6GCEM0=repair, IGFEM0=finance)
    _amounts(lease, V02TASA=taxes)
    if services:
        _amounts(ET.SubElement(lease, "ServiciosTerceros"), GAS3V02SERV=services)
    _amounts(lease, V02SALDO=values["0116"], V02OG=other)
    if row.get("tenant_is_relative_up_to_third_degree"):
        ET.SubElement(lease, "PORCF").text = "SI"
        _amounts(lease, V02RMF=values["0152"])
    if row.get("tenant_nif"):
        ET.SubElement(node, "CNIF1RNR").text = row["tenant_nif"]
    if row.get("contract_date"):
        ET.SubElement(node, "C_FECHACONTRATO1").text = _date(row["contract_date"])
    if rate:
        ET.SubElement(node, "C_TIPAR1").text = "1"
    _amounts(node, C_IIC=values["0102"])
    # Los dos campos de desglose son opcionales. Con un gasto agregado solo
    # constan el importe aplicado y el pendiente, sin inventar su distribución.
    if "financing_and_repair_expenses_cents" not in row:
        _amounts(node, C_GASFIN=finance, C_GRCEA=repair)
    _amounts(node, C_INTGRCEA=values["0107"],
             C_INTGRCEF=values["0108"], C_SERV=services, C_TASA=taxes, C_SALDO=values["0116"],
             C_VCC=construction, C_COSTEAD=cost, C_AMORT=values["0131"], C_OGD=other, C_RN=values["0149"],
             C_REDARR=values["0150"], C_RMC=values["0152"], C_RNR=values["0154"])
    if values["0108"]:
        annex = ET.SubElement(node, "InfAnexoC1")
        ET.SubElement(annex, "C1ICT").text = "2"
        ET.SubElement(annex, "C1ICRC").text = reference
        _amounts(annex, C1ICPFEM0=values["0108"])


def _render(facts: dict, boxes: dict, identity: Identificacion) -> str:
    facts = {"fund_values": (), "fund_withholdings": (), "dividend_cents": 0,
             "custody_expenses_cents": 0, "interest_withholding_cents": 0, **facts}
    joint = facts.get("filing_mode") == "Joint"
    properties = _properties(facts)
    sale = facts.get("listed_share_sale_cents")
    issuer = facts.get("listed_share_issuer", "").strip().upper()
    if sale is not None and not 1 <= len(issuer) <= 20:
        raise XmlFueraDeAlcance("XML de acciones bloqueado. Se requiere la entidad emisora (1 a 20 caracteres).")
    pension = boxes["0465"]
    if pension != boxes["0468"] or (pension and boxes["0435"] - boxes["0491"] - boxes["0505"] != pension):
        raise XmlFueraDeAlcance("XML del plan bloqueado. Falta el tratamiento de aportaciones no aplicadas.")
    donation = facts.get("donations_to_foundations_cents", 0)
    code, community = {"MD": ("12", "Madrid"), "GA": ("11", "Galicia")}[facts["region"]]
    gross, contributions = facts["gross_employment_cents"], facts["social_security_cents"]
    funds_ret = sum(facts["fund_withholdings"])
    interest, dividend = facts["savings_income_cents"], facts["dividend_cents"]
    employment_ret = facts.get("employment_withholding_cents")
    if employment_ret is None:
        if (interest or dividend) and facts["withholdings_cents"] != funds_ret:
            raise XmlFueraDeAlcance("Falta el desglose de las retenciones del trabajo y capital mobiliario")
        employment_ret = facts["withholdings_cents"] - funds_ret
    movable_ret = facts["withholdings_cents"] - employment_ret - funds_ret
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
    _family(ET.SubElement(root, "DatosIdentificativos"), facts, identity, joint)
    nif = identity.nif
    economic = ET.SubElement(root, "DatosEconomicos", codigoCADeclaracion=code, TIPOTRIBUTACION="2" if joint else "1")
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
    if properties:
        group = ET.SubElement(inputs, "Inmuebles")
        for row in properties:
            _property_xml(group, row)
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
    if properties:
        _amounts(ET.SubElement(results, "InmueblesRes"), IRIM=boxes["0155"], RNCIT=boxes["0156"])
    if facts["fund_values"]:
        _amounts(ET.SubElement(results, "GPFondosRes"), G2A_RT0=boxes["0324"], G2A_RT1=boxes["0325"])
    if sale is not None:
        _amounts(ET.SubElement(results, "GPAccionesRes"), G2B_RT0=boxes["0336"])
    _amounts(ET.SubElement(results, "BaseImponibleRes"), SUMARDTO=boxes["0435"],
             BIGRALH=boxes["0435"], BIAHOH=boxes["0460"])
    if pension or joint:
        reductions = ET.SubElement(results, "RedBaseImponibleRes")
        if joint:
            _amounts(reductions, REDCONJUNTA=boxes["0461"])
        if pension:
            _amounts(reductions, RGTOT=boxes["0468"], RGAPOREJ=pension)
    _amounts(ET.SubElement(results, "BaseLiquidableRes"), BIGRALJ=boxes["0435"],
             **({"JREDU11": boxes["0491"]} if joint else {}),
             **({"JREDU12": boxes["0468"]} if pension else {}),
             BLGRAL=base, BLGGRAV=base, BIAHOJ=boxes["0460"],
             **({"JREDU21": boxes["0506"]} if joint else {}), BLAHOJ=boxes["0510"])
    _amounts(ET.SubElement(results, "MinimoPerFamRes"), MPER=boxes["0511"], MPERAU=boxes["0512"],
             MDES=boxes["0513"], MDESAU=boxes["0514"], MASC=boxes["0515"], MASCAU=boxes["0516"],
             MDIS=boxes["0517"], MDISAU=boxes["0518"],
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
