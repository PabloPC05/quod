"""Conectores deterministas con documentos sintéticos y diario temporal."""

from decimal import Decimal
from pathlib import Path
import sys

from fastapi import FastAPI
from fastapi.testclient import TestClient
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from engine.accounting import Ledger
from engine.accounting.bridge_tax import quarter_drafts, vc
from engine.accounting.importers import balance_postings, import_erp_csv, parse_facturae, record_invoice
from engine.api.routes_importers import router

pytestmark = pytest.mark.synthetic_non_decisional

NS = {
    "3.2": "http://www.facturae.es/Facturae/2009/v3.2/Facturae",
    "3.2.1": "http://www.facturae.es/Facturae/2014/v3.2.1/Facturae",
    "3.2.2": "http://www.facturae.gob.es/formato/Versiones/Facturaev3_2_2.xml",
}
SIGNATURE = """<ds:Signature xmlns:ds="http://www.w3.org/2000/09/xmldsig#">
<ds:Object><x:QualifyingProperties xmlns:x="http://uri.etsi.org/01903/v1.3.2#"/>
<Invoices><Invoice><InvoiceHeader><InvoiceNumber>IGNORAR</InvoiceNumber></InvoiceHeader></Invoice></Invoices>
</ds:Object></ds:Signature>"""


def tax(rate, base, amount, code="01"):
    return f"""<Tax><TaxTypeCode>{code}</TaxTypeCode><TaxRate>{rate}</TaxRate>
    <TaxableBase><TotalAmount>{base}</TotalAmount></TaxableBase>
    <TaxAmount><TotalAmount>{amount}</TotalAmount></TaxAmount></Tax>"""


IVA = tax("21.00", "1000.00", "210.00")
IRPF = tax("15.00", "1000.00", "150.00", "04")


ADDRESS = """<AddressInSpain><Address>Calle A 1</Address><PostCode>28001</PostCode>
<Town>Madrid</Town><Province>Madrid</Province><CountryCode>ESP</CountryCode></AddressInSpain>"""


def factura(version="3.2.2", *, signature="", outputs=IVA, withheld=IRPF,
            base="1000.00", vat="210.00", retention="150.00", total="1060.00", items=None):
    retention_xml = f"<TaxesWithheld>{withheld}</TaxesWithheld>" if withheld else ""
    if items is None:
        # Facturae 3.2 requiere seis decimales en los importes de línea.
        cost = format(Decimal(base), ".6f")
        items = f"""<Items><InvoiceLine><ItemDescription>Servicio</ItemDescription><Quantity>1.00</Quantity>
        <UnitPriceWithoutTax>{cost}</UnitPriceWithoutTax><TotalCost>{cost}</TotalCost>
        <GrossAmount>{cost}</GrossAmount>{retention_xml}<TaxesOutputs>{outputs}</TaxesOutputs>
        </InvoiceLine></Items>"""
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<fe:Facturae xmlns:fe="{NS[version]}">
<FileHeader><SchemaVersion>{version}</SchemaVersion><Modality>I</Modality><InvoiceIssuerType>EM</InvoiceIssuerType>
<Batch><BatchIdentifier>12345678ZF007</BatchIdentifier><InvoicesCount>1</InvoicesCount>
<TotalInvoicesAmount><TotalAmount>{total}</TotalAmount></TotalInvoicesAmount>
<TotalOutstandingAmount><TotalAmount>{total}</TotalAmount></TotalOutstandingAmount>
<TotalExecutableAmount><TotalAmount>{total}</TotalAmount></TotalExecutableAmount>
<InvoiceCurrencyCode>EUR</InvoiceCurrencyCode></Batch></FileHeader>
<Parties>
<SellerParty><TaxIdentification><PersonTypeCode>F</PersonTypeCode><ResidenceTypeCode>R</ResidenceTypeCode>
<TaxIdentificationNumber>12345678Z</TaxIdentificationNumber></TaxIdentification>
<Individual><Name>Ana</Name><FirstSurname>León</FirstSurname><SecondSurname>Gil</SecondSurname>{ADDRESS}</Individual>
</SellerParty>
<BuyerParty><TaxIdentification><PersonTypeCode>J</PersonTypeCode><ResidenceTypeCode>R</ResidenceTypeCode>
<TaxIdentificationNumber>B12345678</TaxIdentificationNumber></TaxIdentification>
<LegalEntity><CorporateName>Ejemplo &amp; Cía</CorporateName>{ADDRESS}</LegalEntity></BuyerParty>
</Parties>
<Invoices><Invoice>
<InvoiceHeader><InvoiceNumber>007</InvoiceNumber><InvoiceSeriesCode>F</InvoiceSeriesCode>
<InvoiceDocumentType>FC</InvoiceDocumentType><InvoiceClass>OO</InvoiceClass></InvoiceHeader>
<InvoiceIssueData><IssueDate>2026-03-01</IssueDate><InvoiceCurrencyCode>EUR</InvoiceCurrencyCode>
<TaxCurrencyCode>EUR</TaxCurrencyCode><LanguageName>es</LanguageName></InvoiceIssueData>
<TaxesOutputs>{outputs}</TaxesOutputs>{retention_xml}
<InvoiceTotals><TotalGrossAmount>{base}</TotalGrossAmount>
<TotalGrossAmountBeforeTaxes>{base}</TotalGrossAmountBeforeTaxes>
<TotalTaxOutputs>{vat}</TotalTaxOutputs><TotalTaxesWithheld>{retention}</TotalTaxesWithheld>
<InvoiceTotal>{total}</InvoiceTotal><TotalOutstandingAmount>{total}</TotalOutstandingAmount>
<TotalExecutableAmount>{total}</TotalExecutableAmount></InvoiceTotals>{items}
</Invoice></Invoices>{signature}</fe:Facturae>"""


@pytest.mark.parametrize("version", NS)
@pytest.mark.parametrize("signature", ["", SIGNATURE])
def test_facturae_versions(version, signature):
    assert parse_facturae(factura(version, signature=signature).encode()) == dict(
        schema_version=version, invoice_number="007", series="F", issue_date="2026-03-01",
        issuer_nif="12345678Z", issuer_name="Ana León Gil", recipient_nif="B12345678",
        recipient_name="Ejemplo & Cía", tax_base_cents=100000, vat_rate_bps=2100,
        vat_breakdown=[dict(tax_base_cents=100000, vat_rate_bps=2100, vat_cents=21000)],
        vat_cents=21000, withholding_cents=15000, total_cents=106000, warnings=[])


def multi():
    return factura(outputs=IVA + tax("10", "50", "5") + tax("10", "20", "2"),
                   withheld="", base="1070", vat="217", retention="0", total="1287")


def test_multi_default_namespace(tmp_path):
    xml = multi().replace("fe:Facturae", "Facturae").replace("xmlns:fe=", "xmlns=")
    invoice = parse_facturae(xml)
    assert invoice["vat_rate_bps"] is None
    assert invoice["vat_breakdown"] == [
        dict(vat_rate_bps=1000, tax_base_cents=7000, vat_cents=700),
        dict(vat_rate_bps=2100, tax_base_cents=100000, vat_cents=21000)]
    assert invoice["total_cents"] == 128700
    assert invoice["withholding_cents"] == 0
    with Ledger(tmp_path / "test.db") as ledger:
        with pytest.raises(ValueError, match="un solo tipo"):
            record_invoice(ledger, invoice, "emitida")
        assert ledger.book("emitidas") == []


@pytest.mark.parametrize("payload", [
    "<!DOCTYPE Facturae>", '<!DOCTYPE Facturae [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>',
    '<!ENTITY x "a">', "<!-- <!ENTITY -->", "<!DoCtYpE Facturae>",
])
def test_dtd_and_entity_blocked(payload):
    xml = factura().replace("<fe:Facturae", payload + "<fe:Facturae")
    for value in (xml, xml.encode(), xml.encode("utf-16-le")):
        with pytest.raises(ValueError, match="XML prohibido"):
            parse_facturae(value)


@pytest.mark.parametrize(("old", "new"), [
    ("1060.00", "1060.01"), ("1060.00", "1059.98"), ("1060.00", "1060.001"),
    ("210.00", "209.99"), ("150.00", "149.99"), ("21.00", "10.00"),
    ("1000.00", "NaN"), ("1000.00", "1e3"), ("1000.00", "-1000.00"),
    ("2026-03-01", "2026-02-29"), ("EUR", "USD"), ("3.2.2", "3.1"),
    ("<InvoicesCount>1", "<InvoicesCount>2"), ("<Invoice>", "<Invoice/><Invoice>"),
    ("<InvoiceNumber>", "<InvoiceNumber>9</InvoiceNumber><InvoiceNumber>"),
    ("<TaxTypeCode>04", "<TaxTypeCode>02"), ("</Invoice>", ""), ("<InvoiceTotals>", "<X>"),
    ("<TotalTaxOutputs>210.00", "<TotalTaxOutputs>211.00"),
    ("<TotalTaxesWithheld>150.00", "<TotalTaxesWithheld>151.00"),
    ("<TotalGrossAmountBeforeTaxes>1000.00", "<TotalGrossAmountBeforeTaxes>900.00"),
])
def test_bad_xml(old, new):
    with pytest.raises(ValueError):
        parse_facturae(factura().replace(old, new))


def test_rounding_requires_reproducible_line_evidence(tmp_path):
    line = f"""<InvoiceLine><GrossAmount>0.03</GrossAmount>
        <TaxesOutputs>{tax('21', '0.03', '0.01')}</TaxesOutputs></InvoiceLine>"""
    # Cada línea arroja 0,0063 €, dos cuotas de 0,01 € frente a 0,01 € en conjunto.
    args = dict(outputs=tax("21", "0.06", "0.01"), base="0.06", vat="0.01",
                withheld="", retention="0", total="0.08")
    items = f"<Items>{line}{line}</Items>"
    invoice = parse_facturae(factura(items=items, **args))
    assert invoice["total_cents"] == 8
    assert "+1 céntimo" in invoice["warnings"][0]
    with Ledger(tmp_path / "test.db") as book, pytest.raises(ValueError, match="no cuadra"):
        record_invoice(book, invoice, "emitida")
    for invalid in ("", "<Items><InvoiceLine><GrossAmount>0.08</GrossAmount></InvoiceLine></Items>",
                    items.replace("0.03", "0.04"), items.replace("0.01", "0.00")):
        with pytest.raises(ValueError):
            parse_facturae(factura(items=invalid, **args))
    with pytest.raises(ValueError):
        parse_facturae(factura(items=items, **(args | {"total": "0.09"})))


FS = ("Código;Fecha;CIFNIF;Neto;TotalIVA;TotalIRPF;Total\r\n"
      "F/007;01/03/2026;B12345678;1.000,00;210,00;150,00;1.060,00\r\n")
ODOO = ('Number,Invoice/Bill Date,Partner,Untaxed Amount,Taxes,Total,Currency\n'
        'BILL/5,2026-03-02,"García, S.L.",200.00,20.00,220.00,EUR\n')
HOLDED = ("Nº Documento;Fecha;Contacto;Subtotal;IVA %;IVA;Total\n"
          "V1;1-3-2026;Peña;1.234,56;21%;259,26;1.493,82\n")
A3 = ("Subcuenta;Descripción;Debe;Haber;Saldo\n"
      "57200001;Bancos;1.234,56;10,00;1.224,56\n70500001;Servicios;0;1.224,56;-1.224,56\n")
SALES = "facturas_emitidas"
BILLS = "facturas_recibidas"
BALANCE = "sumas_y_saldos"


@pytest.mark.parametrize(("source", "csv", "kind", "number", "party", "base", "rate", "vat", "withheld"), [
    ("facturascripts", FS.encode("utf-8-sig"), SALES, "F/007", "B12345678", 100000, 2100, 21000, 15000),
    ("odoo", ODOO, BILLS, "BILL/5", "García, S.L.", 20000, 1000, 2000, 0),
    ("holded", HOLDED.encode("iso-8859-1"), SALES, "V1", "Peña", 123456, 2100, 25926, 0),
    ("a3", 'Nº Fra.,F. factura,NIF,Base Imp.,% IVA,Cuota IVA,Total\n'
           '008,01/03/2026,A1,"1,234.56",21,259.26,1493.82', SALES, "008", "A1", 123456, 2100, 25926, 0),
])
def test_invoice_csv(source, csv, kind, number, party, base, rate, vat, withheld):
    report = import_erp_csv(csv, kind=kind, source_hint=source)
    assert report == import_erp_csv(csv, kind=kind)
    assert report["balanced"] and report["imported_lines"] == [2] and not report["rejected"]
    assert report["records"] == [dict(day="2026-03-02" if kind == BILLS else "2026-03-01",
                                      kind="recibida" if kind == BILLS else "emitida", party=party,
                                      number=number, base_cents=base, rate_bps=rate,
                                      vat_cents=vat, withheld_cents=withheld)]
    assert report["totals"]["total_cents"] == base + vat - withheld


def test_pgc_import(tmp_path):
    report = import_erp_csv(A3.encode("iso-8859-1"), source_hint="a3", kind=BALANCE)
    assert report["totals"] == dict(debit=123456, credit=123456, balance=0)
    assert report["balanced"] and report["imported_lines"] == [2, 3]
    with Ledger(tmp_path / "test.db") as ledger:
        ledger.post("2026-01-01", "Apertura", balance_postings(report))
        assert ledger.trial_balance() == {
            r["code"]: {k: v for k, v in r.items() if k != "code"} for r in report["records"]}


def test_pgc_rejections_and_imbalance():
    data = ("Account Code,Debit,Credit,Debit Balance,Credit Balance\n"
            "572,12,,12,\n705,,10,,10\n572,12,,12,\n999,12,,12,\n430,10,,5,\n")
    report = import_erp_csv(data, kind=BALANCE, source_hint="odoo")
    assert [r["line"] for r in report["rejected"]] == [4, 5, 6]
    assert report["totals"]["balance"] == 200 and not report["balanced"]
    for raw in (data, A3.split("705")[0], A3 + "700;Venta;1;0;0\n"):
        with pytest.raises(ValueError):
            balance_postings(import_erp_csv(raw, kind=BALANCE))


@pytest.mark.parametrize("value", ["1.234", "1,234", "1.23,45", "1e3", "NaN", "-1", "", "inf",
                                    "1000000000000000000000000000000"])
def test_bad_numbers(value):
    report = import_erp_csv(FS.replace("1.000,00", value), kind=SALES)
    assert not report["balanced"] and not report["records"]
    assert report["rejected"][0]["line"] == 2


def test_csv_rejected_lines_and_duplicates():
    text = (HOLDED + "\n" + HOLDED.splitlines()[1] + "\n"
            "V2;31/02/2026;Madrid;100;21;21;121\n"
            "V3;01/02/2026;Madrid;100;21;21;120,99\n"
            "V4;01/02/2026;Madrid;100;21;20;120\n"
            "V5;01/02/2026;Madrid;100;21;20\n"
            'V6;01/02/2026;"sin\ncerrar')
    report = import_erp_csv(text, kind=SALES)
    assert report["imported_lines"] == [2] and not report["balanced"]
    assert [r["line"] for r in report["rejected"]] == [4, 5, 6, 7, 8, 9]
    assert "duplicado" in report["rejected"][0]["error"]
    assert not import_erp_csv(ODOO.replace("EUR", "USD"), kind=BILLS)["balanced"]
    assert not import_erp_csv(FS.replace("1.000,00;210,00;150,00;1.060,00", "0.01;0;0;0.01"),
                              kind=SALES)["balanced"]


@pytest.mark.parametrize("raw", ["", "???", FS.replace("Neto", "Total"), FS.replace("Neto", "Neto;Base"),
                                 FS.replace("Fecha", "Vencimiento"), b"\xef\xbb\xbf\xff", FS + "\x00"])
def test_csv_bad_header_or_encoding(raw):
    with pytest.raises(ValueError):
        import_erp_csv(raw, kind=SALES)


@pytest.mark.skipif(not all(vc.available(p) for p in ("lirpf_2026", "iva_2026")), reason=vc.build_command())
def test_ledger_catala(tmp_path):
    with Ledger(tmp_path / "test.db") as ledger:
        sale = record_invoice(ledger, parse_facturae(factura()), "emitida")
        purchase = ledger.invoice(**import_erp_csv(ODOO, kind=BILLS)["records"][0])
        report = quarter_drafts(ledger, year=2026, quarter=1, prior_year_net_income_cents=2000000)
        assert report["entry_ids"] == [sale, purchase]
        vat, income = report["iva303"], report["autonomos130"]
        assert vat["trace"] and income["trace"]
        assert [vat["boxes"][k] for k in ("07", "09", "28", "29", "71")] == [100000, 21000, 20000, 2000, 19000]
        assert [income["boxes"][k] for k in ("01", "02", "03", "06", "19")] == [100000, 20000, 80000, 15000, 1000]


@pytest.fixture
def client(tmp_path):
    app = FastAPI()
    app.state.work_root = tmp_path
    app.include_router(router)
    with TestClient(app) as session:
        yield session


XML_URL = "/v1/importar/facturae"
CSV_URL = "/v1/importar/erp-csv"


def test_api_preview_and_persistence(client, tmp_path):
    body = dict(xml=factura(), direction="recibida", db_path="libro.db")
    preview = client.post(XML_URL, json=body)
    assert preview.status_code == 200 and preview.json()["entry_id"] is None
    assert preview.json()["invoice"] == parse_facturae(factura())
    assert not list(tmp_path.iterdir())
    body["persistir"] = True
    assert client.post(XML_URL, json=body).json()["entry_id"] == 1
    assert client.post(XML_URL, json=body).status_code == 422
    with Ledger(tmp_path / "libro.db") as ledger:
        [row] = ledger.book("recibidas")
        assert (row["number"], row["party"], row["total_cents"]) == ("F/007", "12345678Z", 106000)


def test_api_rejects_bad_requests_before_write(client, tmp_path):
    body = dict(xml=factura(), direction="emitida", persistir=True)
    for change in (dict(db_path="../escape.db"), dict(db_path="/tmp/escape.db"), dict(xml=multi()),
                   dict(direction="otra"), dict(persistir="true"), dict(xml="<!DOCTYPE x>"), dict(extra=1)):
        assert client.post(XML_URL, json=body | change).status_code == 422
    assert not list(tmp_path.iterdir())
    assert client.post(XML_URL, json=body).status_code == 200
    assert (tmp_path / "contabilidad.sqlite3").is_file()


def test_api_csv(client, tmp_path):
    body = dict(csv=FS + "mal\n", kind=SALES, source_hint="facturascripts")
    result = client.post(CSV_URL, json=body)
    assert result.status_code == 200 and result.json()["rejected"][0]["line"] == 3
    assert not result.json()["balanced"] and result.json()["imported_lines"] == [2]
    assert client.post(CSV_URL, json=dict(csv=A3, kind=BALANCE)).json()["balanced"]
    for change in (dict(source_hint="otro"), dict(csv="mal"), dict(kind="otro"), dict(persistir=True)):
        assert client.post(CSV_URL, json=body | change).status_code == 422
    assert not list(tmp_path.iterdir())


def test_exempt_no_series_and_batch():
    exempt = tax("0", "1000", "0").replace("<TaxAmount><TotalAmount>0</TotalAmount></TaxAmount>", "")
    xml = factura(outputs=exempt, withheld="", vat="0", retention="0", total="1000")
    xml = xml.replace("<InvoiceSeriesCode>F</InvoiceSeriesCode>", "")
    invoice = parse_facturae(xml)
    assert invoice["vat_rate_bps"] == invoice["vat_cents"] == 0
    assert invoice["series"] == ""
    with pytest.raises(ValueError, match="lote"):
        parse_facturae(xml.replace("1000", "1001", 1))
    with pytest.raises(ValueError, match="Versión"):
        parse_facturae(xml.replace(NS["3.2.2"], NS["3.2.1"]))


def test_decimal_precision_and_date():
    xml = factura().replace("1000.00", "1000.00000000")
    assert parse_facturae(xml)["tax_base_cents"] == 100000
    row = "Fecha;Número;NIF;Base;% IVA;IVA;Total\n1/1/2026;A;C;90071992547409,93;0;0;90071992547409,93"
    assert import_erp_csv(row, kind=SALES)["records"][0]["base_cents"] == 9007199254740993


def test_csv_empty_balance_and_duplicate_purchase_numbers():
    assert not import_erp_csv("Cuenta;Debe;Haber\n572;0;0", kind=BALANCE)["balanced"]
    text = ("Serie;Número;Fecha;Proveedor;NIF proveedor;Base;IVA;Total\n"
            "P;001;01/01/2026;A;123;10;2.10;12.10\nP;001;02/01/2026;B;456;10;2.10;12.10")
    report = import_erp_csv(text, kind=BILLS)
    assert report["balanced"]
    assert [(r["number"], r["party"]) for r in report["records"]] == [("P/001", "123"), ("P/001", "456")]


def test_api_requires_work_root_only_for_writes():
    app = FastAPI()
    app.include_router(router)
    body = dict(xml=factura(), direction="emitida")
    with TestClient(app) as session:
        assert session.post(XML_URL, json=body).status_code == 200
        assert session.post(XML_URL, json=body | {"persistir": True}).status_code == 503
