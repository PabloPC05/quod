"""Entrada local de Facturae y libros CSV. La lectura no escribe en el diario."""

from __future__ import annotations

import csv
import io
import re
import unicodedata
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP
from typing import Literal

from .ledger import Ledger, Posting, cents
from .pgc_es import account

Direction = Literal["emitida", "recibida"]
Source = Literal["auto", "facturascripts", "odoo", "holded", "a3"]
Kind = Literal["facturas_emitidas", "facturas_recibidas", "sumas_y_saldos"]
MAX_LENGTH = 8_200_000
_RATES = (0, 400, 1000, 2100)
_DIRECTIONS = {"facturas_emitidas": "emitida", "facturas_recibidas": "recibida"}
_NAMESPACES = {
    "3.2": "http://www.facturae.es/Facturae/2009/v3.2/Facturae",
    "3.2.1": "http://www.facturae.es/Facturae/2014/v3.2.1/Facturae",
    "3.2.2": "http://www.facturae.gob.es/formato/Versiones/Facturaev3_2_2.xml",
}


def _text(value: str) -> str:
    value = value.strip()
    if not value or not value.isprintable():
        raise ValueError("Se requiere texto visible en una línea")
    return value


def _date(value: str, *, csv_date: bool = False) -> str:
    try:
        if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
            return date.fromisoformat(value).isoformat()
        if csv_date and re.fullmatch(r"[0-9]{1,2}([/-])[0-9]{1,2}\1[0-9]{4}", value):
            return datetime.strptime(value.replace("-", "/"), "%d/%m/%Y").date().isoformat()
    except ValueError:
        pass
    raise ValueError("Fecha de expedición inválida")


def _hundredths(value: str) -> int:
    # Los ceros finales de los campos de ocho decimales no pierden información.
    if not re.fullmatch(r"[0-9]{1,17}(?:\.[0-9]{1,8})?", value):
        raise ValueError("Importe decimal inválido")
    scaled = Decimal(value) * 100
    if scaled != scaled.to_integral_value():
        raise ValueError("Precisión superior a la centésima")
    return cents(int(scaled))


def _quota(base: int, rate: int) -> int:
    return int((Decimal(base) * rate / 10000).to_integral_value(rounding=ROUND_HALF_UP))


def _check_quota(base: int, rate: int, amount: int):
    if rate > 10000 or _quota(base, rate) != amount:
        raise ValueError("La cuota no cuadra con su base y tipo")


def _one(parent: ET.Element, tag: str, *, optional=False) -> ET.Element | None:
    nodes = parent.findall(tag)
    if not nodes and optional:
        return None
    if len(nodes) != 1:
        raise ValueError(f"Se requiere un único elemento {tag}")
    return nodes[0]


def _value(parent: ET.Element, tag: str, default: str | None = None) -> str:
    node = _one(parent, tag, optional=default is not None)
    if node is None:
        return default
    if len(node):
        raise ValueError(f"Contenido inválido en {tag}")
    return _text(node.text or "")


def _party(node: ET.Element) -> tuple[str, str]:
    nif = _value(_one(node, "TaxIdentification"), "TaxIdentificationNumber")
    company = _one(node, "LegalEntity", optional=True)
    person = _one(node, "Individual", optional=True)
    if (company is None) == (person is None):
        raise ValueError("Identidad de la parte ambigua o ausente")
    if company is not None:
        return nif, _value(company, "CorporateName")
    name = [_value(person, "Name"), _value(person, "FirstSurname"), _value(person, "SecondSurname", "")]
    return nif, " ".join(name).strip()


def _taxes(node: ET.Element, *, withheld=False) -> dict[int, tuple[int, int]]:
    block = _one(node, "TaxesWithheld" if withheld else "TaxesOutputs", optional=withheld)
    if block is None:
        return {}
    result = {}
    for tax in block.findall("Tax"):
        if _value(tax, "TaxTypeCode") != ("04" if withheld else "01"):
            raise ValueError("Solo se admiten IVA y retención de IRPF")
        if tax.find("EquivalenceSurchargeAmount") is not None or tax.find("EquivalenceSurcharge") is not None:
            raise ValueError("Recargo de equivalencia fuera de alcance")
        rate = _hundredths(_value(tax, "TaxRate"))
        base = _hundredths(_value(_one(tax, "TaxableBase"), "TotalAmount"))
        quota = _one(tax, "TaxAmount", optional=rate == 0)
        amount = _hundredths(_value(quota, "TotalAmount")) if quota is not None else 0
        _check_quota(base, rate, amount)
        old_base, old_amount = result.get(rate, (0, 0))
        result[rate] = (old_base + base, old_amount + amount)
    if not result:
        raise ValueError("Desglose de impuestos vacío")
    return result


def _line_rounding(invoice: ET.Element, outputs: dict, withheld: dict, total: int) -> bool:
    """Prueba el céntimo sumando cuotas redondeadas por línea con las mismas bases por tipo."""
    items = _one(invoice, "Items", optional=True)
    if items is None:
        return False
    bases = defaultdict(int)
    line_total = 0
    for line in items.findall("InvoiceLine"):
        gross = _hundredths(_value(line, "GrossAmount"))
        taxes = _taxes(line)
        if sum(b for b, _ in taxes.values()) != gross:
            return False
        line_total += gross
        for retention, group in ((False, taxes), (True, _taxes(line, withheld=True))):
            for rate, (base, amount) in group.items():
                bases[retention, rate] += base
                line_total += -amount if retention else amount
    expected = {(retention, rate): b for retention, group in ((False, outputs), (True, withheld))
                for rate, (b, _) in group.items()}
    return bases == expected and line_total == total


def _xml_root(xml: str | bytes) -> tuple[ET.Element, str]:
    if len(xml) > MAX_LENGTH:
        raise ValueError("XML demasiado grande")
    if isinstance(xml, bytes):
        try:
            xml = xml.decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            raise ValueError("XML prohibido (se requiere UTF-8)") from exc
    # Una sola decodificación antes del filtro y del análisis. No aceptar UTF-16/32 como UTF-8.
    if "\x00" in xml or re.search(r"<!\s*(?:DOCTYPE|ENTITY)", xml, re.IGNORECASE):
        raise ValueError("XML prohibido (DOCTYPE, ENTITY o codificación inválida)")
    try:
        root = ET.fromstring(xml)
    except (ET.ParseError, UnicodeError) as exc:
        raise ValueError("XML inválido") from exc
    namespace, _, name = root.tag.rpartition("}")
    if name != "Facturae":
        raise ValueError("Se requiere raíz Facturae")
    # Los hijos pueden ir sin cualificar o en el espacio de la raíz. Nunca se
    # buscan datos fiscales recursivamente en Signature, Object o Extensions.
    if namespace:
        for node in root.iter():
            node.tag = node.tag.removeprefix(namespace + "}")
    return root, namespace.removeprefix("{")


def parse_facturae(xml: str | bytes) -> dict:
    """Extrae una factura en EUR. No autentica la firma ni evalúa referencias externas."""
    root, namespace = _xml_root(xml)
    header = _one(root, "FileHeader")
    version = _value(header, "SchemaVersion")
    if version not in _NAMESPACES or (namespace and namespace != _NAMESPACES[version]):
        raise ValueError("Versión de Facturae no admitida")
    batch = _one(header, "Batch", optional=True)
    if batch is not None and _value(batch, "InvoicesCount") != "1":
        raise ValueError("Solo se admite una factura")
    parties = _one(root, "Parties")
    issuer_nif, issuer_name = _party(_one(parties, "SellerParty"))
    recipient_nif, recipient_name = _party(_one(parties, "BuyerParty"))
    invoice = _one(_one(root, "Invoices"), "Invoice")
    identity = _one(invoice, "InvoiceHeader")
    issue = _one(invoice, "InvoiceIssueData")
    if _value(issue, "InvoiceCurrencyCode") != "EUR" or _value(issue, "TaxCurrencyCode", "EUR") != "EUR":
        raise ValueError("Solo se admite EUR")
    outputs = _taxes(invoice)
    withheld = _taxes(invoice, withheld=True)
    totals = _one(invoice, "InvoiceTotals")
    base = _hundredths(_value(totals, "TotalGrossAmountBeforeTaxes"))
    vat = _hundredths(_value(totals, "TotalTaxOutputs"))
    retention = _hundredths(_value(totals, "TotalTaxesWithheld", "0"))
    total = _hundredths(_value(totals, "InvoiceTotal"))
    if batch is not None:
        batch_amount = _one(batch, "TotalInvoicesAmount", optional=True)
        if (_value(batch, "InvoiceCurrencyCode", "EUR") != "EUR"
                or batch_amount is not None and _hundredths(_value(batch_amount, "TotalAmount")) != total):
            raise ValueError("El lote no cuadra con la factura en EUR")
    if (sum(b for b, _ in outputs.values()) != base or sum(q for _, q in outputs.values()) != vat
            or sum(q for _, q in withheld.values()) != retention or retention > base):
        raise ValueError("El desglose fiscal no cuadra con los totales")
    warnings = []
    difference = total - (base + vat - retention)
    if difference:
        if abs(difference) != 1 or not _line_rounding(invoice, outputs, withheld, total):
            raise ValueError("El total de la factura no cuadra")
        warnings.append(f"Redondeo acreditado por línea ({difference:+d} céntimo). Revisar antes de contabilizar.")
    return dict(schema_version=version, invoice_number=_value(identity, "InvoiceNumber"),
                series=_value(identity, "InvoiceSeriesCode", ""), issue_date=_date(_value(issue, "IssueDate")),
                issuer_nif=issuer_nif, issuer_name=issuer_name, recipient_nif=recipient_nif,
                recipient_name=recipient_name, tax_base_cents=base, vat_cents=vat,
                vat_rate_bps=next(iter(outputs)) if len(outputs) == 1 else None,
                vat_breakdown=[dict(vat_rate_bps=r, tax_base_cents=b, vat_cents=q)
                               for r, (b, q) in sorted(outputs.items())],
                withholding_cents=retention, total_cents=total, warnings=warnings)


def _ledger_row(*, day: str, direction: Direction, series: str, number: str, party: str,
                base: int, rate: int | None, vat: int, withheld: int, total: int) -> dict:
    if direction not in ("emitida", "recibida"):
        raise ValueError("Dirección de factura inválida")
    if type(rate) is not int or rate not in _RATES:
        raise ValueError("El diario exige un solo tipo de IVA admitido por factura")
    if (not cents(base) or cents(withheld) > base or not cents(total)
            or base + cents(vat) - withheld != total):
        raise ValueError("La factura no cuadra para el diario")
    _check_quota(base, rate, vat)
    reference = "/".join(filter(None, (series, _text(number))))
    return dict(day=day, kind=direction, number=_text(reference), party=_text(party),
                base_cents=base, rate_bps=rate, vat_cents=vat, withheld_cents=withheld)


def invoice_kwargs(invoice: dict, direction: Direction) -> dict:
    """Argumentos de Ledger.invoice sin modificar el total documentado."""
    side = "recipient" if direction == "emitida" else "issuer"
    return _ledger_row(day=invoice["issue_date"], direction=direction, series=invoice["series"],
                       number=invoice["invoice_number"], party=invoice[f"{side}_nif"] or invoice[f"{side}_name"],
                       base=invoice["tax_base_cents"], rate=invoice["vat_rate_bps"], vat=invoice["vat_cents"],
                       withheld=invoice["withholding_cents"], total=invoice["total_cents"])


def record_invoice(ledger: Ledger, invoice: dict, direction: Direction) -> int:
    return ledger.invoice(**invoice_kwargs(invoice, direction))


# El símbolo % distingue la columna de tipo de la de cuota.
def _key(label: str) -> str:
    label = unicodedata.normalize("NFKD", label.lower().replace("º", "o").replace("°", "o"))
    label = label.encode("ascii", "ignore").decode()
    return " ".join(re.findall(r"[a-z0-9]+|%", label))


_COMMON = {
    "number": ("numero", "no", "num", "factura", "n factura", "no factura", "numero de factura",
               "numero factura", "num factura", "no de factura", "n de factura", "n o factura", "number", "invoice number", "invoice no", "invoice"),
    "series": ("serie", "series", "invoice series"),
    "day": ("fecha", "fecha emision", "fecha de emision", "fecha factura", "fecha de factura",
            "fecha de la factura", "fecha expedicion", "fecha de expedicion", "date", "invoice date", "issue date"),
    "party": ("tercero", "razon social", "nombre", "party", "partner", "contacto", "contact"),
    "nif": ("nif", "cif", "nif cif", "cif nif", "dni", "vat number", "vat id", "tax id"),
    "base": ("base", "base imponible", "importe neto", "neto", "subtotal", "taxable base",
             "tax base", "net amount", "base imponible eur"),
    "rate": ("tipo", "tipo iva", "tipo de iva", "iva %", "% iva", "tipo iva %", "vat rate",
             "vat %", "vat rate %", "tax rate", "tax rate %"),
    "vat": ("iva", "cuota", "cuota iva", "cuota de iva", "importe iva", "total iva",
            "vat", "vat amount", "tax", "tax amount"),
    "withheld": ("retencion", "retenciones", "irpf", "retencion irpf", "importe irpf", "total irpf",
                 "withholding", "withholding tax", "withheld", "withholding amount"),
    "total": ("total", "importe", "importe total", "total factura", "total a pagar", "invoice total",
              "total amount", "amount total", "total eur"),
    "currency": ("moneda", "divisa", "currency", "currency code"),
}
_PROFILES = {
    "facturascripts": {
        "number": ("codigo", "codigo factura"), "series": ("codserie",),
        "nif": ("cifnif",), "party": ("nombrecliente", "nombreproveedor"), "vat": ("totaliva",), "withheld": ("totalirpf",),
        "rate": ("porcentajeiva", "porcentaje iva"),
    },
    "odoo": {
        "number": ("name", "move name"), "day": ("fecha factura recibo",
                                                  "fecha de factura recibo", "invoice bill date", "fecha de la factura recibo"),
        "party": ("partner id", "customer vendor", "cliente proveedor"),
        "nif": ("partner id vat", "partner vat", "partner tax id", "contacto nif", "empresa nif"),
        "base": ("untaxed amount", "amount untaxed", "importe sin impuestos", "total sin impuestos", "sin impuestos"),
        "vat": ("taxes", "amount tax", "impuestos"), "currency": ("currency id",),
    },
    "holded": {
        "number": ("num documento", "numero de documento", "numero documento", "no documento", "documento", "document number"),
        "party": ("nombre contacto", "nombre del contacto", "contacto nombre"), "nif": ("nif contacto",),
        "base": ("subtotal sin impuestos",), "vat": ("impuesto", "importe impuesto"),
    },
    "a3": {
        "number": ("num fra", "no fra", "n fra", "numfactura", "num doc"),
        "day": ("f factura", "fecha fra", "fechafactura"), "base": ("base imp", "baseimponible"),
        "vat": ("cuotaiva",), "withheld": ("ret", "retencion practicada"),
    },
}
_BALANCE = {
    "code": ("cuenta", "codigo", "cod cuenta", "codigo cuenta", "codigo de cuenta", "codcuenta",
             "no cuenta", "subcuenta", "account", "account code", "code", "account id code"),
    "debit": ("debe", "debe acumulado", "sumas debe", "total debe", "debito", "debit", "total debit"),
    "credit": ("haber", "haber acumulado", "sumas haber", "total haber", "credito", "credit", "total credit"),
    "balance": ("saldo", "saldo final", "saldo acumulado", "balance", "ending balance"),
    "debtor": ("saldo deudor", "deudor", "debit balance"),
    "creditor": ("saldo acreedor", "acreedor", "credit balance"),
    "currency": _COMMON["currency"],
}


def _columns(kind: Kind, source: Source) -> dict[str, str]:
    if source != "auto" and source not in _PROFILES:
        raise ValueError("Origen CSV desconocido")
    if kind == "sumas_y_saldos":
        tables = [_BALANCE]
    elif kind in _DIRECTIONS:
        parties = (("cliente", "customer", "client") if kind == "facturas_emitidas"
                   else ("proveedor", "vendor", "supplier"))
        side = {"party": parties + tuple(f"nombre {p}" for p in parties),
                "nif": tuple(f"{p} {k}" for p in parties for k in ("vat", "nif", "tax id"))
                       + tuple(f"{k} {p}" for p in parties for k in ("nif", "cif", "nif cif"))}
        tables = [_COMMON, side]
        tables.extend(_PROFILES.values() if source == "auto" else [_PROFILES[source]])
    else:
        raise ValueError("Tipo de libro desconocido")
    return {key: field for table in tables for field, aliases in table.items() for key in aliases}


def _csv_text(data: str | bytes) -> str:
    if len(data) > MAX_LENGTH:
        raise ValueError("CSV demasiado grande")
    if isinstance(data, bytes):
        try:
            data = data.decode("utf-8-sig")
        except UnicodeDecodeError:
            if data.startswith(b"\xef\xbb\xbf"):
                raise ValueError("UTF-8 con BOM inválido") from None
            data = data.decode("iso-8859-1")
    if "\x00" in data:
        raise ValueError("CSV con caracteres nulos")
    return data.removeprefix("\ufeff")


def _reader(data: str, kind: Kind, source: Source):
    aliases = _columns(kind, source)
    required = {"code", "debit", "credit"} if kind == "sumas_y_saldos" else {"number", "day", "base", "vat", "total"}
    candidates = []
    for delimiter in (";", ","):
        reader = csv.reader(io.StringIO(data, newline=""), delimiter=delimiter, strict=True)
        try:
            labels = next(reader, [])
        except csv.Error:
            continue
        keys = [aliases.get(_key(label)) for label in labels]
        used = [k for k in keys if k]
        if not required.issubset(used) or len(used) != len(set(used)):
            continue
        if kind in _DIRECTIONS and not {"party", "nif"}.intersection(used):
            continue
        candidates.append((reader, keys))
    if len(candidates) != 1:
        raise ValueError("Cabecera CSV incompleta, duplicada o ambigua")
    return candidates[0]


def _amount(raw: str, *, signed=False) -> int:
    negative = signed and raw.startswith("-")
    value = raw[1:] if negative else raw
    if re.fullmatch(r"[0-9]{1,3}(?:\.[0-9]{3})+,[0-9]{1,2}", value):
        value = value.replace(".", "")
    elif re.fullmatch(r"[0-9]{1,3}(?:,[0-9]{3})+\.[0-9]{1,2}", value):
        value = value.replace(",", "")
    elif not re.fullmatch(r"[0-9]+(?:[.,][0-9]{1,2})?", value):
        raise ValueError("Importe CSV vacío, ambiguo o inválido")
    amount = _hundredths(value.replace(",", "."))
    return -amount if negative else amount


def _csv_invoice(row: dict, direction: Direction) -> dict:
    base, vat, total = (_amount(row[k]) for k in ("base", "vat", "total"))
    withheld = _amount(row.get("withheld") or "0")
    if row.get("rate"):
        rate = _amount(row["rate"].removesuffix("%").strip())
    else:
        matches = [r for r in _RATES if _quota(base, r) == vat]
        if len(matches) != 1:
            raise ValueError("Falta un tipo de IVA inequívoco")
        rate = matches[0]
    party = row.get("nif") or row.get("party")
    if not party:
        raise ValueError("Falta la contraparte")
    return _ledger_row(day=_date(row["day"], csv_date=True), direction=direction,
                       series=row.get("series", ""), number=row["number"], party=party,
                       base=base, rate=rate, vat=vat, withheld=withheld, total=total)


def _csv_balance(row: dict) -> dict:
    code = _text(row["code"]).split(" ", 1)[0]
    nature = account(code).nature
    if not row["debit"] and not row["credit"]:
        raise ValueError("Faltan debe y haber")
    debit, credit = (_amount(row[k] or "0") for k in ("debit", "credit"))
    balance = debit - credit
    if "balance" in row and _amount(row["balance"], signed=True) != balance:
        raise ValueError("Saldo distinto de debe menos haber")
    for key, amount in (("debtor", max(balance, 0)), ("creditor", max(-balance, 0))):
        if key in row and _amount(row[key] or "0") != amount:
            raise ValueError("Saldo deudor o acreedor incorrecto")
    return dict(code=code, debit=debit, credit=credit, balance=balance, nature=nature)


def import_erp_csv(data: str | bytes, *, kind: Kind, source_hint: Source = "auto") -> dict:
    """Previsualiza el lote. records e imported_lines tienen el mismo orden."""
    reader, keys = _reader(_csv_text(data), kind, source_hint)
    records, imported, rejected = [], [], []
    seen = set()
    balance = kind == "sumas_y_saldos"
    while True:
        line = reader.line_num + 1
        try:
            values = next(reader)
        except StopIteration:
            break
        except csv.Error:
            rejected.append(dict(line=line, error="Sintaxis CSV inválida"))
            continue
        if not values:
            continue
        try:
            if len(values) != len(keys):
                raise ValueError("Número de columnas incorrecto")
            row = {k: v.strip() for k, v in zip(keys, values) if k}
            if row.get("currency", "EUR").upper() != "EUR":
                raise ValueError("Solo se admite EUR")
            if balance:
                record = _csv_balance(row)
                key = record["code"]
            else:
                record = _csv_invoice(row, _DIRECTIONS[kind])
                key = (record["number"], record["party"] if record["kind"] == "recibida" else "")
            if key in seen:
                raise ValueError("Registro duplicado")
            seen.add(key)
            records.append(record)
            imported.append(line)
        except ValueError as exc:
            rejected.append(dict(line=line, error=str(exc)))
    fields = ("debit", "credit") if balance else ("base_cents", "vat_cents", "withheld_cents")
    totals = {k: sum(record[k] for record in records) for k in fields}
    if balance:
        totals["balance"] = totals["debit"] - totals["credit"]
    else:
        totals["total_cents"] = totals["base_cents"] + totals["vat_cents"] - totals["withheld_cents"]
    balanced = bool(records) and not rejected and (not balance or (totals["balance"] == 0 and totals["debit"] > 0))
    return dict(kind=kind, delimiter=reader.dialect.delimiter, records=records, imported_lines=imported,
                rejected=rejected, totals=totals, balanced=balanced)


def balance_postings(report: dict) -> list[Posting]:
    """Convierte únicamente balances completos. Ledger.post vuelve a validar el asiento."""
    if report["kind"] != "sumas_y_saldos" or not report["balanced"]:
        raise ValueError("Balance descuadrado o incompleto")
    return [Posting(row["code"], **{side: row[side]}) for row in report["records"]
            for side in ("debit", "credit") if row[side]]
