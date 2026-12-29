"""Casos sintéticos en directorios privados, con el backend Catala compilado de Quod."""

from hashlib import sha256
from pathlib import Path
import stat
import sys

from fastapi import FastAPI, Security
from fastapi.testclient import TestClient
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from engine.accounting import Ledger, Posting
from engine.accounting.bridge_tax import export, quarter_drafts, vc, year_drafts
from engine.accounting.norma43 import parse_norma43, reconcile
from engine.accounting.pgc_es import PGC, account
from engine.api import create_app
from engine.api.auth import api_key
from engine.api.routes_accounting import router

ROOT = Path(__file__).resolve().parents[2]
pytestmark = pytest.mark.synthetic_non_decisional
catala = pytest.mark.skipif(not all(vc.available(p) for p in ("lirpf_2026", "iva_2026")),
                            reason=vc.build_command())
DAY = "2026-03-31"
BANK = "123456780123456789"
BASE = "/v1/contabilidad"
FACTS = dict(year=2026, prior_year_net_income_cents=2_000_000)
SALE = dict(day=DAY, kind="emitida", number="F1", party="C1", base_cents=100_000,
            rate_bps=2100, vat_cents=21_000, withheld_cents=15_000)
PURCHASE = dict(day=DAY, kind="recibida", number="P1", party="P1", base_cents=20_000,
                rate_bps=1000, vat_cents=2_000, code="623", withheld_cents=3_000)


@pytest.fixture
def ledger(tmp_path):
    with Ledger(tmp_path / "libro.db") as book:
        yield book


@pytest.fixture
def client(tmp_path):
    app = FastAPI()
    app.state.work_root = tmp_path
    app.include_router(router)
    with TestClient(app) as session:
        yield session


def test_catalogue():
    assert {k[0] for k in PGC} == set("1234567")
    assert account("572000001").nature == "deudora"
    assert account("281").nature == account("477").nature == "acreedora"
    assert account("129").root == "Equity"
    for code in ("", "572 ", " 572", "572.1", "５７２", "99", "999", "572"+"0"*10, 572, None):
        with pytest.raises(ValueError):
            account(code)


def test_persistence_permissions_and_beancount(tmp_path):
    path = tmp_path / "local.db"
    path.touch(mode=0o644)
    with Ledger(path) as book:
        assert stat.S_IMODE(path.stat().st_mode) == 0o600
        book.post(DAY, 'Material "A" \\ caja', [Posting("600", 3), Posting("572", credit=3)])
        book.post("2026-01-01", "Inicio", [Posting("572", 90_071_992_547_409_933),
                                          Posting("102", credit=90_071_992_547_409_933)])
        text = book.beancount()
        assert '2026-01-01 open Assets:PGC572 EUR' in text
        assert '2026-01-01 * "Inicio" ^asiento-2' in text
        assert r'Material \"A\" \\ caja' in text
        assert text.index("Inicio") < text.index("Material")
        assert "900719925474099.33 EUR" in text and "-0.03 EUR" in text
    with Ledger(path) as reopened:
        assert reopened.beancount() == text
    link = tmp_path / "link"
    link.symlink_to(path)
    with pytest.raises(OSError):
        Ledger(link)


@pytest.mark.parametrize("lines", [
    [], [Posting("572", 0)], [Posting("430", 2), Posting("705", credit=1)],
    [Posting("572", 1, 1)], [Posting("572", -1), Posting("102", credit=-1)],
    [Posting("572", 1.0), Posting("102", credit=1)], [Posting("572", True), Posting("102", credit=1)],
    [Posting("572", 2**63), Posting("102", credit=2**63)], [Posting("999", 1), Posting("572", credit=1)],
])
def test_bad_entry_no_writes(ledger, lines):
    with pytest.raises(ValueError):
        ledger.post(DAY, "Inválido", lines)
    assert not ledger.trial_balance()


def test_four_books_atomicity_and_depreciation(ledger):
    ledger.invoice(**SALE)
    ledger.invoice(**PURCHASE)
    asset = ledger.invoice(DAY, "recibida", "P2", "Proveedor", 50_000, 2100, 10_500,
                           code="217", asset="Ordenador", in_service=DAY)
    ledger.depreciate(asset, DAY, 5_000)
    ledger.fund(DAY, "provision", "C1", "Exp.1", 600)
    ledger.fund(DAY, "suplido", "C1", "Just.1", 500)
    assert ledger.book("emitidas")[0]["total_cents"] == 106_000
    assert [r["total_cents"] for r in ledger.book("recibidas")] == [19_000, 60_500]
    assert ledger.book("bienes_inversion")[0]["description"] == "Ordenador"
    assert ledger.book("bienes_inversion")[0]["depreciated_cents"] == 5000
    assert [r["amount_cents"] for r in ledger.book("provisiones_suplidos")] == [600, 500]
    assert ledger.profit_loss() == dict(income=100_000, expenses=25_000, result=75_000)
    assert ledger.profit_loss("2026-04-01", "2026-12-31")["result"] == 0
    balance = ledger.trial_balance()
    assert balance["473"]["debit"] == 15_000 and balance["4751"]["credit"] == 3_000
    assert balance["472"]["balance"] == 12_500 and balance["477"]["balance"] == -21_000
    assert sum(r["balance"] for r in balance.values()) == 0
    before = ledger.beancount()
    with pytest.raises(ValueError, match="duplicado"):
        ledger.invoice(**(SALE | {"party": "Otro"}))
    with pytest.raises(ValueError):
        ledger.depreciate(asset, DAY, 45_001)
    with pytest.raises(ValueError):
        ledger.depreciate(asset, "2026-03-30", 1)
    assert before == ledger.beancount()


@pytest.mark.parametrize("bad", [
    dict(day="2026-02-29"), dict(code="629"), dict(rate_bps=2100.0), dict(number="\n"),
    dict(base_cents=True), dict(withheld_cents=100_001), dict(vat_cents=1.5), dict(kind="otra"),
])
def test_invoice_rejects_bad_input(ledger, bad):
    with pytest.raises(ValueError):
        ledger.invoice(**(SALE | bad))
    assert not ledger.book("emitidas") and not ledger.trial_balance()


@pytest.mark.parametrize("csv_text", [
    "\ufeffCódigo;Descripción;Debe;Haber;Saldo\n572001;Banco;1.234,56;2,00;1232,56\n100;Capital;;1232,56;-1232,56",
    'Account,Debit,Credit\n572001 Bank,1234.56,2\n100 Capital,0,1232.56',
    'codcuenta\tdebe\thaber\n572001\t1234,56\t2\n100\t0\t1232,56',
])
def test_import_export(ledger, csv_text):
    ledger.import_csv(DAY, csv_text)
    assert ledger.trial_balance()["572001"] == dict(debit=123456, credit=200, balance=123256, nature="deudora")
    assert "Assets:PGC572001  1234.56 EUR" in ledger.beancount()
    assert "Equity:PGC100  -1232.56 EUR" in ledger.beancount()


@pytest.mark.parametrize("bad", ["572;1;0", "572;1,001;0", "572;1e3;0", "572;1;0\n572;0;1", "999;1;1"])
def test_csv_rejected(ledger, bad):
    with pytest.raises(ValueError):
        ledger.import_csv(DAY, "Cuenta;Debe;Haber\n" + bad)
    assert not ledger.trial_balance()


def _signed(amount):
    return ("1" if amount < 0 else "2") + f"{abs(amount):014d}"


def _account(*amounts, bank=BANK, day="260331"):
    lines = [f"11{bank}260301260331{_signed(-100)}9783{'Titular':<29}"]
    for i, amount in enumerate(amounts):
        lines.append(f"22    5678{day}26040104000{_signed(amount)}{i:010d}{0:012d}{'transferencia':<16}")
        lines.extend(["2301" + "Descripción".ljust(76), "2302" + "Más detalle".ljust(76)])
    debits = [-a for a in amounts if a < 0]
    credits = [a for a in amounts if a > 0]
    lines.append(f"33{bank}{len(debits):05d}{sum(debits):014d}{len(credits):05d}{sum(credits):014d}"
                 f"{_signed(sum(amounts)-100)}978    ")
    return lines


def _file(lines):
    assert all(len(line) == 80 for line in lines)
    return "\r\n".join([*lines, "88" + "9"*18 + f"{len(lines):06d}" + " "*54]) + "\r\n"


def test_norma43_multiple_accounts_and_concepts():
    data = _file(_account(10, -20) + _account(300, bank="9"*18))
    movements = parse_norma43(data.encode("latin-1"))
    assert [m.amount_cents for m in movements] == [10, -20, 300]
    assert movements[0].concepts == ("Descripción", "", "Más detalle", "")
    assert movements[-1].account == "9"*18
    assert movements[0].value_day.isoformat() == "2026-04-01"


@pytest.mark.parametrize("line,pos,value", [
    (0, 20, "260230"), (0, 32, "0"), (0, 47, "840"), (1, 10, "260401"), (1, 16, "260231"),
    (1, 27, "3"), (1, 41, "X"), (1, 41, "1"), (2, 2, "02"), (2, 0, "24"),
    (-1, 2, "9"), (-1, 24, "2"), (-1, 38, "2"), (-1, 43, "2"), (-1, 57, "2"),
    (-1, 58, "1"), (-1, 72, "2"), (-1, 73, "840"),
])
def test_tampering_rejected(ledger, line, pos, value):
    ledger.invoice(**SALE)
    lines = _account(106000, -10)
    lines[line] = lines[line][:pos] + value + lines[line][pos+len(value):]
    with pytest.raises(ValueError):
        reconcile(ledger, _file(lines))
    assert ledger.book("emitidas")[0]["payment_id"] is None


def test_invalid_sequence():
    lines = _account(10)
    for data in (_file(lines[:-1]), _file(lines[1:]), _file(lines).replace("000005 ", "000006 "),
                 _file(lines)[:-82], _file(lines)[1:], _file(lines + lines[-1:]), _file(lines*2) + "\n"):
        with pytest.raises(ValueError):
            parse_norma43(data)


def test_reconcile_both_signs_date_and_replay(ledger):
    sale = ledger.invoice(**SALE)
    purchase = ledger.invoice(**PURCHASE)
    data = _file(_account(106_000, -19_000, -106_000, 19_000, day="260324"))
    assert all(r["status"] == "sin_coincidencia" for r in reconcile(ledger, data, 6))
    result = reconcile(ledger, data, 7)
    assert [m["invoice_id"] for m in result] == [sale, purchase, None, None]
    assert [m["status"] for m in result[:2]] == ["conciliado"]*2
    assert ledger.trial_balance()["572"]["balance"] == 87_000
    assert ledger.trial_balance()["410"]["balance"] == ledger.trial_balance()["430"]["balance"] == 0
    before = ledger.beancount()
    ledger.invoice(**(SALE | {"number": "F2"}))
    assert reconcile(ledger, data)[0]["status"] == "ya_conciliado"
    assert ledger.book("emitidas")[1]["payment_id"] is None
    assert ledger.beancount().count("Norma 43") == before.count("Norma 43") == 2


def test_reconcile_two_way_ambiguity(ledger):
    ledger.invoice(**SALE)
    results = reconcile(ledger, _file(_account(106_000, 106_000)))
    assert [r["status"] for r in results] == ["dudoso", "dudoso"]
    ledger.invoice(**(SALE | {"number": "F2"}))
    result, = reconcile(ledger, _file(_account(106_000)))
    assert result["status"] == "dudoso" and result["candidates"] == [1, 2]
    assert "572" not in ledger.trial_balance()


@catala
def test_catala_mixed_rates_annual_periods_and_evidence(ledger):
    ledger.invoice(**SALE)
    ledger.invoice(**PURCHASE)
    asset = ledger.invoice(DAY, "recibida", "A", "P", 50_000, 2100, 10_500,
                           code="217", asset="Ordenador", in_service=DAY)
    ledger.depreciate(asset, DAY, 5_000)
    ledger.fund(DAY, "suplido", "C1", "R", 500)
    ledger.invoice("2026-04-01", "emitida", "F2", "C1", 200_000, 400, 8_000)
    ledger.invoice("2025-12-31", "emitida", "F0", "C1", 500_000, 2100, 105_000)
    q1, q2, q3, q4 = year_drafts(ledger, previous_installments_cents=(0, 0, 40_000, 40_000), **FACTS)
    assert q1["iva303"]["boxes"] == {"07": 100000, "08": 21, "09": 21000, "27": 21000,
                                     "28": 20000, "29": 2000, "30": 50000, "31": 10500,
                                     "45": 12500, "46": 8500, "71": 8500}
    assert q1["autonomos130"]["boxes"] == {"01": 100000, "02": 25000, "03": 75000, "05": 0,
                                           "06": 15000, "19": None}
    assert q2["iva303"]["values"]["result"] == 8000
    assert q2["autonomos130"]["boxes"]["19"] == 40000
    assert q3["autonomos130"]["values"]["mod130_payment"] == q4["iva303"]["values"]["result"] == 0
    assert q1 == quarter_drafts(ledger, quarter=1, **FACTS)
    assert q1["books_sha256"] != q2["books_sha256"]
    assert q1["sha256"] == sha256(export.canonical_json({k:v for k,v in q1.items() if k != "sha256"}).encode()).hexdigest()
    trace = q1["iva303"]["trace"] + q1["autonomos130"]["trace"]
    assert {"IvaPeriodSettlement", "IvaTaxAmount", "QuarterlyInstallmentsMod130",
            "DirectBusinessNetIncome"} <= {r["scope"] for r in trace}
    for record in trace:
        assert sha256((ROOT / record["path"]).read_bytes()).hexdigest() == record["sha256"]


@catala
def test_catala_rounding_and_mismatch(ledger):
    for number in ("1", "2"):
        ledger.invoice(DAY, "emitida", number, "C", 3, 2100, 1)
    result = quarter_drafts(ledger, quarter=1, professional_activity=True, withheld_income_bps=7000, **FACTS)
    assert result["iva303"]["values"]["accrued"] == 2
    assert result["autonomos130"]["values"]["mod130_obliged"] is False
    ledger.invoice(DAY, "emitida", "3", "C", 100, 2100, 20)
    with pytest.raises(ValueError, match="difiere"):
        quarter_drafts(ledger, quarter=1, **FACTS)


def test_invalid_tax_period(ledger):
    for args in ({"quarter": True}, {"quarter": 1, "professional_activity": True}, {"quarter": 2}, {"quarter": 0}, {"quarter": 1, "year": 2025},
                 {"quarter": 1, "previous_installments_cents": 10}):
        with pytest.raises(ValueError):
            quarter_drafts(ledger, **(FACTS | args))


def test_api(client, tmp_path):
    path = BASE + "/asientos"
    payload = dict(day=DAY, description="Apertura", postings=[dict(code="572", debit=1), dict(code="100", credit=1)])
    assert client.post(path, json=payload).json() == {"entry_id": 1}
    for value in (True, 1.0, "1", 2):
        payload["postings"][0]["debit"] = value
        assert client.post(path, json=payload).status_code == 422
    assert client.post(BASE + "/facturas", json=SALE | {"path": "/tmp/x"}).status_code == 422
    assert client.post(BASE + "/facturas", json=SALE).json() == {"entry_id": 2}
    assert client.post(BASE + "/facturas", json=SALE).status_code == 422
    statement = _file(_account(106_000))
    path = BASE + "/norma43/conciliar"
    assert client.post(path, json={"data": statement[:-82]}).status_code == 422
    assert client.post(path, json={"data": statement}).json()[0]["status"] == "conciliado"
    response = client.post(BASE + "/beancount/exportar")
    assert "diario.beancount" in response.headers["content-disposition"]
    assert "Income:PGC705  -1000.00 EUR" in response.text
    assert stat.S_IMODE((tmp_path / "contabilidad.sqlite3").stat().st_mode) == 0o600


@catala
def test_api_catala(client):
    assert client.post(BASE + "/facturas", json=SALE).is_success
    response = client.post(BASE + "/impuestos/trimestre", json=FACTS | {"quarter": 1})
    assert response.status_code == 200
    report = response.json()
    assert report["iva303"]["values"]["amount_to_pay"] == 21000
    assert report["autonomos130"]["values"]["mod130_payment"] == 5000
    digest = report.pop("sha256")
    assert digest == sha256(export.canonical_json(report).encode()).hexdigest()


def test_api_authentication_and_missing_backend(tmp_path, monkeypatch):
    app = create_app(token="test-accounting", work_root=tmp_path)
    app.include_router(router, dependencies=[Security(api_key)])
    with TestClient(app) as session:
        path = BASE + "/facturas"
        assert session.post(path, json=SALE).status_code == 401
        assert not (tmp_path / "contabilidad.sqlite3").exists()
        session.headers["X-Quod-Token"] = "test-accounting"
        assert session.post(path, json=SALE).status_code == 200
        monkeypatch.setattr(vc, "TARGET_DIR", tmp_path / "sin-target")
        response = session.post(BASE + "/impuestos/trimestre", json=FACTS | {"quarter": 1})
        assert response.status_code == 503
        assert "clerk build" in response.json()["detail"]


@catala
def test_catala_losses_and_simplified_expenses(ledger):
    ledger.invoice(**PURCHASE)
    loss = quarter_drafts(ledger, quarter=1, **FACTS)
    assert loss["iva303"]["values"]["amount_to_compensate"] == 2000
    assert loss["autonomos130"]["boxes"]["03"] == -20000
    ledger.invoice(**SALE)
    simplified = quarter_drafts(ledger, quarter=1, simplified=True, **FACTS)
    assert simplified["autonomos130"]["boxes"]["03"] == 76000
    assert simplified["autonomos130"]["boxes"]["19"] == 200
