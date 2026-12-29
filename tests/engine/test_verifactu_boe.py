"""Vectores públicos AEAT y pruebas sintéticas con el backend Python de Catala."""

import hashlib
import stat
import subprocess
import sys
from dataclasses import asdict, replace
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine import boe_exports as boe
from engine import verifactu as vf
from engine.api.routes_verifactu_boe import router
from engine.verifactu.xml_qr import NS

pytestmark = pytest.mark.synthetic_non_decisional

SYSTEM = vf.System("Productor", "A12345674", "Quod", "01", "1.0", "1", "S", "N", "N")
INVOICE = vf.Invoice("José & Hijos", "Servicio <mensual>", 10000, 2100, "Cliente", "12345678Z")
ALTA = dict(issuer_nif="89890001K", number="A&B /+Ñ", issue_date="01-01-2024",
            generated_at="2024-01-01T19:20:30+01:00", invoice_type="F1", tax_cents=2100, total_cents=12100)


def test_tres_vectores_del_documento_aeat_de_huella():
    a = vf.alta(**dict(ALTA, number="12345678/G33", tax_cents=1235, total_cents=12345))
    b = vf.alta(**dict(ALTA, number="12345679/G34", tax_cents=1235, total_cents=12345,
                       generated_at="2024-01-01T19:20:35+01:00"), previous=a)
    c = vf.anulacion(issuer_nif=b.issuer_nif, number=b.number, issue_date=b.issue_date,
                     generated_at="2024-01-01T19:20:40+01:00", previous=b)
    assert a.huella == "3C464DAF61ACB827C65FDA19F352A4E3BDC2C640E9E9FC4CC058073F38F12F60"
    assert b.huella == "F7B94CFD8924EDFF273501B01EE5153E4CE8F259766F88CF6ACB8935802A2B97"
    assert c.huella == "177547C0D57AC74748561D054A9CEC14B4C4EA23D1BEFD6F2E69E3A388F90C68"
    assert vf.verify_chain([a, b, c], expected_head=c.huella)
    assert vf.verify_chain([asdict(x) for x in (a, b, c)])
    assert not vf.verify_chain([a, b], expected_head=c.huella)
    for records in ([], [b], [a, c], [a, b, b], [c, b, a], [a, b, replace(c, tax_cents=0)],
                    [a, b, replace(c, huella="A" * 64)], [a, {}]):
        assert not vf.verify_chain(records)
    for field, altered in (("tax_cents", 1236), ("total_cents", 12346), ("invoice_type", "F2"),
                           ("issue_date", "02-01-2024"), ("previous_hash", "A" * 64),
                           ("number", "x"), ("generated_at", "2024-01-01T19:20:35+02:00")):
        bad = replace(b, **{field: altered})
        assert not vf.verify_chain([a, bad, c])
        assert not vf.verify_chain([a, replace(bad, huella=vf.fingerprint(bad)), c])


def test_xml_y_qr():
    a = vf.alta(**ALTA)
    b = vf.alta(**dict(ALTA, number="A-2", invoice_type="F2"), previous=a)
    c = vf.anulacion(issuer_nif=a.issuer_nif, number=a.number, issue_date=a.issue_date,
                     generated_at="2024-01-01T19:20:40+01:00", previous=b)
    ns = {"": NS}
    first = ET.fromstring(vf.record_xml(a, system=SYSTEM, invoice=INVOICE))
    assert first.tag == f"{{{NS}}}RegistroAlta"
    assert first.findtext("IDFactura/NumSerieFactura", namespaces=ns) == ALTA["number"]
    assert first.findtext("DescripcionOperacion", namespaces=ns) == INVOICE.description
    assert first.findtext("Encadenamiento/PrimerRegistro", namespaces=ns) == "S"
    assert first.findtext("Desglose/DetalleDesglose/CuotaRepercutida", namespaces=ns) == "21.00"
    assert first.findtext("Huella", namespaces=ns) == a.huella
    second = ET.fromstring(vf.record_xml(b, system=SYSTEM, invoice=vf.Invoice("Empresa", "Venta", 10000, 2100),
                                         previous=a))
    assert second.findtext("Encadenamiento/RegistroAnterior/Huella", namespaces=ns) == a.huella
    cancel = ET.fromstring(vf.record_xml(c, system=SYSTEM, previous=b))
    assert cancel.tag == f"{{{NS}}}RegistroAnulacion"
    assert cancel.findtext("IDFactura/NumSerieFacturaAnulada", namespaces=ns) == a.number
    assert cancel.findtext("Encadenamiento/RegistroAnterior/NumSerieFactura", namespaces=ns) == b.number
    assert cancel.find("ImporteTotal", ns) is None
    suffix = "/wlpl/TIKE-CONT/ValidarQR?nif=89890001K&numserie=A%26B%20%2F%2B%C3%91&fecha=01-01-2024&importe=121.00"
    assert vf.qr_url(a) == "https://prewww2.aeat.es" + suffix
    assert vf.qr_url(a, "produccion") == "https://www2.agenciatributaria.gob.es" + suffix
    with pytest.raises(ValueError):
        vf.record_xml(c, system=SYSTEM, previous=a)
    with pytest.raises(ValueError):
        vf.record_xml(a, system=SYSTEM, invoice=replace(INVOICE, base_cents=9999))
    with pytest.raises(ValueError):
        vf.qr_url(c)
    with pytest.raises(ValueError):
        vf.qr_url(a, "prod")


@pytest.mark.parametrize("changes", [dict(issue_date="29-02-2025"), dict(issue_date="2024-01-01"),
                                     dict(generated_at="2026-03-01T00:00:00"), dict(tax_cents=True),
                                     dict(total_cents=1.0), dict(number=" Serie"), dict(number="A\x00")])
def test_alta_invalida(changes):
    with pytest.raises(ValueError):
        vf.alta(**(ALTA | changes))


def test_centimos_negativos_y_serie_utf8():
    record = vf.alta(**dict(ALTA, invoice_type="R1", tax_cents=0, total_cents=-1))
    payload = ("IDEmisorFactura=89890001K&NumSerieFactura=A&B /+Ñ&FechaExpedicionFactura=01-01-2024"
               "&TipoFactura=R1&CuotaTotal=0.00&ImporteTotal=-0.01&Huella="
               "&FechaHoraHusoGenRegistro=2024-01-01T19:20:30+01:00")
    assert record.huella == hashlib.sha256(payload.encode()).hexdigest().upper()
    assert vf.qr_url(record).endswith("&importe=-0.01")
    with pytest.raises(ValueError):
        vf.alta(**dict(ALTA, issuer_nif="12345678Z"), previous=record)


@pytest.fixture(scope="module")
def compiled():
    packages = ("lirpf_2026", "iva_2026", "lgss_2026", "lis_2026")
    if not all(boe.vc.available(p) for p in packages):
        subprocess.run(["scripts/clerk_slot.sh", "clerk", "build", *packages], cwd=ROOT, check=True)


IDENTITY = dict(nif="12345678Z", name="Muñoz Pérez", first_name="Ángela", developer_nif="A12345674")
GROUP = dict(recipients=2, base_cents=123456, withheld_cents=23457)
LIS = dict(cnae="6200", applicable_tax_rate="0.25", net_turnover_previous_twelve_months_cents=200000000,
           entity_under_article_29_4_or_5=False, period_instalment_option_exercised=False)
DATA = {
    "111": dict(employment=GROUP, professionals=dict(recipients=1, base_cents=10000, withheld_cents=1500)),
    "115": GROUP,
    "303": dict(quarter=1, rate_bps=2100, sales=[100000, 20000], domestic_purchases=[20000]),
    "130": dict(gross_business_income_cents=1600000, deductible_business_expenses_cents=600000,
                quarter_net_income_cents=1000000, prior_year_net_income_cents=2000000, withheld_cents=10000),
    "202": dict(LIS, prior_period_gross_tax_cents=1000000, prior_period_deductions_and_bonuses_cents=50000,
                prior_period_withholdings_and_payments_on_account_cents=10000),
}


def request_data(model):
    identity = IDENTITY if model != "202" else dict(IDENTITY, name="Empresa SL", first_name="", nif="B12345674")
    return dict(identity, period="1P" if model == "202" else "1T", data=DATA[model])


@pytest.mark.parametrize("model,length,scope,result_pos,amount", [
    ("111", 1346, None, 521, 24957),
    ("115", 846, None, 175, 23457),
    ("130", 946, "QuarterlyInstallmentsMod130", 415, 190000),
    ("303", 2944, "IvaPeriodSettlement", 1581 + 408, 21000),
    ("202", 1946, "LisPriorPeriodInstalmentPayment", 183, 169200),
])
def test_exportadores(compiled, tmp_path, model, length, scope, result_pos, amount):
    args = request_data(model)
    path = tmp_path / model
    for confirmation in (False, 1, "true"):
        with pytest.raises(PermissionError):
            boe.export_boe(model, **args, path=path, confirmed=confirmation)
        assert not path.exists()
    result = boe.export_boe(model, **args, path=path, confirmed=True)
    raw = path.read_bytes()
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    assert result["content"].encode("ascii") == raw
    assert len(raw) == result["byte_length"] == length
    assert result["model"] == model and result["period"] == args["period"]
    assert result["submitted"] is False and result["written"] is True
    assert result["sha256"] == hashlib.sha256(raw).hexdigest()
    assert boe.export_boe(model, **args) == dict(result, written=False)
    with pytest.raises(FileExistsError):
        boe.export_boe(model, **args, path=path, confirmed=True)
    assert path.read_bytes() == raw and list(tmp_path.iterdir()) == [path]
    code = f"T{model}02026{args['period']}0000"
    text = result["content"]
    assert text.startswith(f"<{code}><AUX>") and text.endswith(f"</{code}>")
    assert text[92:96] == "0001" and text[100:109] == IDENTITY["developer_nif"]
    assert text[322:328] == "</AUX>"
    page = text[328:-18]
    assert page.startswith(f"<T{model}01000> I" + args["nif"])
    if model != "202":
        assert "MUNOZ PEREZ" in page and "ANGELA" in page
        assert page[102:108] == "20261T"
    assert page[result_pos - 1:result_pos + 16] == f"{amount:017d}"
    if model == "303":
        assert page[325:364] == "000000000001200000210000000000000025200"
        assert page[1569:1592] == "</T30301000><T30303000>"
        assert page[1581 + 215:1581 + 220] == "10000"
    if model == "202":
        assert page[103:121] == "20261P010120266200"
        assert page[147:165] == "A00000000000940000"
        assert page[688:711] == "</T20201000><T20202000>"
    if model == "111":
        assert page[108:116] == "00000002" and page[192:200] == "00000001"
        assert page[486:503] == "00000000000024957"
    if model == "115":
        assert page[108:140] == "00000000000000200000000000123456"
    if scope:
        assert scope in {entry["scope"] for entry in result["catala_trace"]}
        for entry in result["catala_trace"]:
            source = (ROOT / entry["path"]).read_bytes()
            assert entry["sha256"] == hashlib.sha256(source).hexdigest()
            assert entry["calls"] > 0 and entry["coverage_state"]
    else:
        assert result["catala_trace"] == []


def test_signos_y_modalidades(compiled):
    def pages(model, data):
        return boe.export_boe(model, **dict(request_data(model), data=data))["content"][328:-18]

    iva = pages("303", dict(DATA["303"], sales=[]))
    assert iva[12] == "C" and iva[1018:1035] == "N0000000000004200"
    assert iva[1581 + 407:1581 + 424] == "N0000000000004200"
    empty = pages("303", dict(quarter=1, rate_bps=400))
    assert empty[12] == "N" and empty[1581 + 424] == "X"
    irpf = pages("130", dict(DATA["130"], withheld_cents=200001))
    assert irpf[210:227] == "N0000000000000001" and irpf[12] == "N"
    reduced = pages("130", dict(DATA["130"], prior_year_net_income_cents=900000))
    assert int(reduced[312:329]) == 10000 and int(reduced[414:431]) == 180000
    lis = pages("202", dict(LIS, period_instalment_option_exercised=True,
                            partial_period_taxable_base_cents=1000000, period_bonuses_cents=10000,
                            withholdings_and_payments_on_account_cents=1000, prior_instalments_of_the_period_cents=0))
    assert lis[147] == "B" and lis[729:734] == "01700"
    assert int(lis[802:819]) == 170000 and int(lis[1184:1201]) == 159000


@pytest.mark.parametrize("model,changes", [
    ("111", dict(period="13")), ("115", dict(data=dict(GROUP, recipients=True))),
    ("115", dict(data=dict(GROUP, base_cents=10**17))), ("115", dict(name="A" * 61)),
    ("115", dict(year=2025)), ("115", dict(data=dict(GROUP, withheld_cents=-1))),
    ("303", dict(period="2T")), ("303", dict(data=dict(DATA["303"], carry=1))),
    ("130", dict(data=dict(DATA["130"], quarter_net_income_cents=100))),
    ("202", dict(data=dict(DATA["202"], period_instalment_option_exercised=True))),
])
def test_perfiles_invalidos(compiled, tmp_path, model, changes):
    with pytest.raises(ValueError):
        boe.export_boe(model, **(request_data(model) | changes), path=tmp_path / "out", confirmed=True)
    assert not list(tmp_path.iterdir())


@pytest.fixture
def client():
    app = FastAPI()
    app.include_router(router)
    with TestClient(app) as session:
        yield session


def test_api_cadena(client):
    url = "/v1/verifactu/alta"
    request = dict(ALTA, system=asdict(SYSTEM), invoice=asdict(INVOICE))
    a = client.post(url, json=request).raise_for_status().json()
    assert a["huella"] == a["record"]["huella"] and a["submitted"] is False
    assert ET.fromstring(a["xml"]).tag == f"{{{NS}}}RegistroAlta"
    assert "prewww2.aeat.es" in a["qr_url"]
    b = client.post(url, json=dict(request, previous=a["record"], number="A-2")).raise_for_status().json()
    assert b["record"]["previous_hash"] == a["huella"]
    records = [a["record"], b["record"]]
    verify = "/v1/verifactu/verificar-cadena"
    assert client.post(verify, json=dict(records=records)).json() == {"valid": True}
    records[0]["total_cents"] += 1
    assert client.post(verify, json=dict(records=records)).json() == {"valid": False}
    assert client.post(url, json=dict(request, previous=records[0])).status_code == 422
    assert client.post(url, json=dict(request, total_cents=12100.0)).status_code == 422


def test_api_boe(compiled, client, tmp_path, monkeypatch):
    base = "/v1/boe/exportar/"
    for model in DATA:
        result = client.post(base + model, json=request_data(model)).raise_for_status().json()
        assert result == boe.export_boe(model, **request_data(model))
    assert client.post(base + "999", json=request_data("111")).status_code == 422
    url = base + "115"
    request = dict(request_data("115"), filename="115.txt")
    monkeypatch.delenv("QUOD_BOE_DIR", raising=False)
    assert client.post(url, json=dict(request, confirmed=True)).status_code == 403
    monkeypatch.setenv("QUOD_BOE_DIR", str(tmp_path))
    assert client.post(url, json=request).status_code == 403
    assert client.post(url, json=dict(request, confirmed="true")).status_code == 422
    assert client.post(url, json=dict(request, confirmed=True, filename="../a.txt")).status_code == 422
    assert not list(tmp_path.iterdir())
    request["confirmed"] = True
    result = client.post(url, json=request).raise_for_status().json()
    assert result["written"] and (tmp_path / "115.txt").read_bytes() == result["content"].encode()
    assert client.post(url, json=request).status_code == 409
    target = tmp_path / "private"
    target.write_bytes(b"intacto")
    (tmp_path / "link.txt").symlink_to(target)
    assert client.post(url, json=dict(request, filename="link.txt")).status_code == 409
    assert target.read_bytes() == b"intacto"
