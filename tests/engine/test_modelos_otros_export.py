"""Pruebas con Catala generado. Los casos sintéticos no acreditan validación oficial."""

import hashlib
import json
import stat
import subprocess
import sys
from pathlib import Path

import pytest

import modelos_otros_export as export
import vertical_coverage as coverage

ROOT = Path(__file__).resolve().parents[2]
IVA = {"quarter": 1, "rate_bps": 2100, "sales": [100000, 20000], "domestic_purchases": [20000]}
WEALTH = {"assets_cents": 100000000, "irpf_gross_tax_cents": 1000000, "irpf_general_base_cents": 5000000}
SELF = {"gross_business_income_cents": 3600000, "deductible_business_expenses_cents": 600000,
        "quarter_net_income_cents": 1000000, "prior_year_net_income_cents": 2000000,
        "withheld_cents": 10000}
GIFT = {"amount_cents": 20000000, "relationship_group": "GroupII", "formalized_in_public_deed": True}
MADRID = {**GIFT, "region": "madrid", "source_of_funds_documented": True}
ANDALUCIA = {**GIFT, "region": "andalucia", "source_of_funds_documented": True, "delivery_date": "2026-03-04"}


def cli(command, path, *args, ok=True):
    proc = subprocess.run([sys.executable, "-m", "engine.cli_impuestos", command, "--input", str(path), *args],
                          cwd=ROOT, capture_output=True, text=True, timeout=60)
    if ok:
        assert proc.returncode == 0, proc.stderr
        assert proc.stderr == ""
        return proc.stdout
    assert proc.returncode != 0
    assert proc.stdout == ""
    assert "Traceback" not in proc.stderr
    return proc.stderr


@pytest.fixture(scope="module")
def compiled():
    packages = ("lirpf_2026", "iva_2026", "ip_2026", "lgss_2026", "isd_2026", "ccaa_2026")
    if not all(export.vc.available(package) for package in packages):
        subprocess.run(["scripts/clerk_slot.sh", "clerk", "build", *packages], cwd=ROOT, check=True)


@pytest.mark.synthetic_non_decisional
@pytest.mark.parametrize("command,data,model,box,cents,scopes", [
    ("iva303", IVA, "303", "71", 21000, {"IvaPeriodSettlement", "IvaTaxAmount", "IvaSettlementFilingDeadline"}),
    ("patrimonio714", WEALTH, "714", "55", 73287, {"IpGrossTax", "ItsgfTaxDue", "ProgressiveScale"}),
    ("autonomos", SELF, "130", "19", 190000, {"DirectBusinessNetIncome", "QuarterlyInstallmentsMod130",
                                             "SsRetaMonthlyQuota", "IvaTaxAmount"}),
    ("isd", MADRID, "651", "26", 31621, {"IsdMadridInterVivosBonification", "IsdMadridTariff",
                                         "IsdMadridCashDonationReduction", "IsdMadridMultiplierCoefficient"}),
    ("isd", ANDALUCIA, "651", "152", 31620, {"IsdAndaluciaDonationScale", "IsdAndaluciaDonationTariff",
                                             "IsdAndaluciaDonationBonus"}),
    ("isd", {**GIFT, "region": "galicia"}, "651", "32", 1000000,
     {"GaliciaIsdOrdinaryLiquidation", "GaliciaIsdTariff", "GaliciaIsdMultiplierCoefficient"}),
    ("isd", {**GIFT, "region": "state"}, "651", "44", 3164085, {"IsdStateTariff", "IsdMultiplierCoefficient"}),
])
def test_cli_real_deterministic_private_export(compiled, tmp_path, command, data, model, box, cents, scopes):
    path, out = tmp_path / "input.json", tmp_path / "out.json"
    path.write_text(json.dumps(data))
    assert "--confirmar" in cli(command, path, "--out", out, ok=False)
    assert not out.exists()
    compact = cli(command, path, "--format", "compact", "--out", out, "--confirmar")
    assert len(compact.splitlines()) == 1 and len(compact) < 160
    assert compact.startswith(f"{model}/2026") and str(cents) in compact
    assert stat.S_IMODE(out.stat().st_mode) == 0o600
    raw = cli(command, path, "--format", "json")
    assert out.read_bytes() == raw.encode()
    path.write_text(json.dumps(data, sort_keys=True, indent=2))
    assert raw == cli(command, path, "--format", "json")
    report = json.loads(raw)
    assert raw == json.dumps(report, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
    assert report["model"] == model and report["year"] == 2026 and report["status"] == "borrador_parcial"
    assert report["boxes"][box] == cents and None in report["boxes"].values()
    assert scopes <= {entry["scope"] for entry in report["trace"]}
    states = coverage.load()
    for entry in report["trace"]:
        source = (ROOT / entry["path"]).read_bytes()
        assert entry["sha256"] == hashlib.sha256(source).hexdigest()
        assert f'> Module {entry["module"]}\n'.encode() in source
        assert f'declaration scope {entry["scope"]}:'.encode() in source
        assert entry["coverage_state"] == states[entry["path"]].state
        assert entry["calls"] > 0


def test_casillas_y_limites(compiled):
    report = export.draft("iva303", IVA)
    assert report["boxes"]["08"] == 21 and report["boxes"]["27"] == 25200
    assert report["boxes"]["45"] == 4200 and report["boxes"]["01"] is None
    assert next(t for t in report["trace"] if t["scope"] == "IvaTaxAmount")["calls"] == 8
    zero = export.draft("iva303", {**IVA, "rate_bps": 0})["boxes"]
    assert zero["150"] == 120000 and zero["152"] == 0 and zero["29"] is None
    credit = export.draft("iva303", {**IVA, "sales": []})["boxes"]
    assert credit["71"] == -4200 and credit["72"] == 4200
    wealth = export.draft("patrimonio714", WEALTH)
    assert wealth["form_year"] == 2025 and wealth["boxes"]["27"] == 30000000
    assert wealth["values"]["ip_filing_obligation"] is True
    assert export.draft("autonomos", SELF)["values"]["irpf_activity_net_income"] == 2850000
    for extra, obliged in [({"withheld_percentage": "0.70"}, False), ({"withheld_cents": 300000}, True)]:
        report = export.draft("autonomos", SELF | extra)
        assert report["values"]["mod130_obliged"] is obliged
        assert report["values"]["mod130_payment"] == 0 and report["boxes"]["19"] is None
    madrid = export.draft("isd", dict(MADRID, amount_cents=30000000, eligible_purpose=True, destination_in_deed=True))
    assert madrid["boxes"]["05"] == 25000000 and madrid["boxes"]["06"] == 5000000
    assert madrid["boxes"]["26"] == 4944
    assert export.draft("isd", dict(ANDALUCIA, source_of_funds_documented=False))["boxes"]["271"] == 0


def test_iva_manual_aeat_primer_trimestre(compiled):
    source = ROOT / "tests/golden_aeat/ref_aeat_iva_2026.jsonl"
    row = json.loads(source.read_text().splitlines()[0])["row"]
    report = export.draft("iva303", row["inputs"])
    boxes = report["boxes"]
    for key, expected in row["boxes"].items():
        assert report["values"][key] == expected
    assert boxes["23"] == "5.20" and boxes["24"] == row["boxes"]["surcharge"]
    assert boxes["46"] == row["boxes"]["before_credit"] and boxes["71"] == row["boxes"]["result"]
    assert {t["coverage_state"] for t in report["trace"]} == {"validado_aeat"}
    with pytest.raises(ValueError, match="recargo"):
        export.draft("iva303", dict(row["inputs"], surcharge_bps=140))


def test_galicia_no_confunde_cuota_con_ingreso(compiled):
    source = ROOT / "tests/golden_aeat/isd_galicia_official/donaciones_2026.json"
    case = next(c for c in json.loads(source.read_text())["cases"] if c["id"] == "iii_sobre_limite")
    data = case["inputs"]
    report = export.draft("isd", dict(region="galicia", amount_cents=data["asset_value"],
                                      relationship_group=data["relationship_group"],
                                      formalized_in_public_deed=data["public_deed"],
                                      preexisting_wealth_cents=data["preexisting_wealth"]))
    assert report["boxes"]["32"] == case["expected"]["tax_liability"]
    assert all(report["boxes"][box] is None for box in ("33", "34", "38"))


@pytest.mark.parametrize("command,data", [
    ("iva303", {**IVA, "quarter": 0}), ("iva303", {**IVA, "scope": "vat_simplified"}),
    ("iva303", {**IVA, "sales": [100.01]}), ("patrimonio714", {"assets_cents": True}),
    ("isd", {**GIFT, "region": "inexistente"}), ("isd", {**GIFT, "region": "madrid"}),
    ("autonomos", {**SELF, "withheld_percentage": 0.7}), ("autonomos", {}),
])
def test_invalid_input_never_writes(tmp_path, command, data):
    path, out = tmp_path / "in", tmp_path / "out"
    path.write_text(json.dumps(data))
    cli(command, path, "--out", out, "--confirmar", ok=False)
    assert not out.exists()


def test_explicit_confirmation_and_no_overwrite(tmp_path):
    out = tmp_path / "out"
    for flag in (False, 1, "sí"):
        with pytest.raises(PermissionError):
            export.write_draft(out, {}, confirmed=flag)
    assert not out.exists()
    path = tmp_path / "input"
    path.write_text('{"quarter":1,"quarter":2,"rate_bps":2100}')
    assert "--confirmar" in cli("iva303", path, "--out", out, "--conf", ok=False)
    assert "repetido" in cli("iva303", path, "--out", out, "--confirmar", ok=False)
    assert not out.exists()
    out.write_text("original")
    link = tmp_path / "link"
    link.symlink_to(out)
    for dest in (out, link):
        with pytest.raises(FileExistsError):
            export.write_draft(dest, {}, confirmed=True)
    assert out.read_text() == "original"


def test_missing_coverage_blocks_export_and_restores_profile(compiled, monkeypatch):
    profile = sys.getprofile()
    monkeypatch.setattr(coverage, "load", lambda: {})
    with pytest.raises(ValueError, match="cobertura"):
        export.draft("iva303", IVA)
    assert sys.getprofile() is profile
