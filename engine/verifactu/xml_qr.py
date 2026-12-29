"""Registros individuales del esquema SuministroInformacion y URL de cotejo."""

from dataclasses import dataclass
from urllib.parse import quote, urlencode
from xml.etree import ElementTree as ET

from .chain import Record, _amount, _nif, _text, fingerprint

NS = ("https://www2.agenciatributaria.gob.es/static_files/common/internet/dep/"
      "aplicaciones/es/aeat/tike/cont/ws/SuministroInformacion.xsd")
_HOST = {"preproduccion": "prewww2.aeat.es", "produccion": "www2.agenciatributaria.gob.es"}


@dataclass(frozen=True)
class System:
    producer_name: str
    producer_nif: str
    name: str
    identifier: str
    version: str
    installation: str
    verifactu_only: str
    multi_taxpayer: str
    multiple_taxpayers_in_use: str


@dataclass(frozen=True)
class Invoice:
    issuer_name: str
    description: str
    base_cents: int
    rate_bps: int
    recipient_name: str | None = None
    recipient_nif: str | None = None


def qr_url(record: Record, environment: str = "preproduccion") -> str:
    if environment not in _HOST or record.kind != "alta" or record.huella != fingerprint(record):
        raise ValueError("Se requiere un alta íntegra y un entorno de cotejo válido")
    query = urlencode(dict(nif=record.issuer_nif, numserie=record.number, fecha=record.issue_date,
                           importe=_amount(record.total_cents)), quote_via=quote)
    return f"https://{_HOST[environment]}/wlpl/TIKE-CONT/ValidarQR?{query}"


def _fields(parent, **fields):
    for key, value in fields.items():
        ET.SubElement(parent, key).text = value


def _invoice(root, record, invoice):
    if invoice is None or record.invoice_type not in ("F1", "F2"):
        raise ValueError("El XML admite facturas ordinarias F1 y simplificadas F2")
    _fields(root, NombreRazonEmisor=_text(invoice.issuer_name, 120), TipoFactura=record.invoice_type,
            DescripcionOperacion=_text(invoice.description, 500))
    if record.invoice_type == "F1":
        recipient = ET.SubElement(ET.SubElement(root, "Destinatarios"), "IDDestinatario")
        _fields(recipient, NombreRazon=_text(invoice.recipient_name, 120), NIF=_nif(invoice.recipient_nif))
    elif invoice.recipient_name is not None or invoice.recipient_nif is not None:
        raise ValueError("El perfil F2 no incluye destinatario")
    base = _amount(invoice.base_cents)
    rate = _amount(invoice.rate_bps)
    if (invoice.rate_bps not in (0, 400, 1000, 2100)
            or invoice.base_cents + record.tax_cents != record.total_cents
            or abs(invoice.base_cents * invoice.rate_bps - record.tax_cents * 10000) > 5000):
        raise ValueError("Desglose de IVA incompatible con la cuota o el total")
    detail = ET.SubElement(ET.SubElement(root, "Desglose"), "DetalleDesglose")
    _fields(detail, Impuesto="01", ClaveRegimen="01", CalificacionOperacion="S1",
            TipoImpositivo=rate, BaseImponibleOimporteNoSujeto=base, CuotaRepercutida=_amount(record.tax_cents))
    _fields(root, CuotaTotal=_amount(record.tax_cents), ImporteTotal=_amount(record.total_cents))


def record_xml(record: Record, *, system: System, invoice: Invoice | None = None,
               previous: Record | None = None) -> str:
    if record.huella != fingerprint(record):
        raise ValueError("Huella incorrecta")
    root = ET.Element("RegistroAlta" if record.kind == "alta" else "RegistroAnulacion", xmlns=NS)
    _fields(root, IDVersion="1.0")
    _fields(ET.SubElement(root, "IDFactura"), **record.identity())
    if record.kind == "alta":
        _invoice(root, record, invoice)
    elif invoice is not None:
        raise ValueError("La anulación no contiene detalle de factura")
    link = ET.SubElement(root, "Encadenamiento")
    if previous is None and not record.previous_hash:
        _fields(link, PrimerRegistro="S")
    elif (previous is not None and previous.issuer_nif == record.issuer_nif
          and record.previous_hash == previous.huella == fingerprint(previous)):
        _fields(ET.SubElement(link, "RegistroAnterior"), IDEmisorFactura=previous.issuer_nif,
                NumSerieFactura=previous.number, FechaExpedicionFactura=previous.issue_date,
                Huella=previous.huella)
    else:
        raise ValueError("El registro anterior debe coincidir con el encadenamiento")
    flags = (system.verifactu_only, system.multi_taxpayer, system.multiple_taxpayers_in_use)
    if any(flag not in ("S", "N") for flag in flags) or flags[1:] == ("N", "S"):
        raise ValueError("Indicadores de sistema inválidos")
    _fields(ET.SubElement(root, "SistemaInformatico"), NombreRazon=_text(system.producer_name, 120),
            NIF=_nif(system.producer_nif), NombreSistemaInformatico=_text(system.name, 30),
            IdSistemaInformatico=_text(system.identifier, 2), Version=_text(system.version, 50),
            NumeroInstalacion=_text(system.installation, 100), TipoUsoPosibleSoloVerifactu=flags[0],
            TipoUsoPosibleMultiOT=flags[1], IndicadorMultiplesOT=flags[2])
    _fields(root, FechaHoraHusoGenRegistro=record.generated_at, TipoHuella="01", Huella=record.huella)
    return ET.tostring(root, encoding="unicode")
