"""Contrato entre procesos de la CLI y contraste de los perfiles de 2025."""

from decimal import Decimal
import json
from pathlib import Path
import stat
import subprocess
import sys
from xml.etree import ElementTree as ET

import pytest
import xmlschema

import cli
import mcp_server as mcp
from test_mcp_server import case, call, NAMES, ROOT, XSD
from vertical_irpf_2025 import evaluate_irpf_2025


@pytest.fixture(scope="module")
def schema():
    return xmlschema.XMLSchema(XSD)


@pytest.fixture
def run(tmp_path, case, capsys, monkeypatch):
    monkeypatch.setenv("QUOD_MCP_ROOT", str(tmp_path))

    def invoke(*args, error=None, session="state.json", compact=False, process=False):
        argv = [str(arg) for arg in args]
        if session:
            argv += ["--session", str(tmp_path / session)]
        if not compact:
            argv += ["--format", "json"]
        if process:
            completed = subprocess.run([sys.executable, "-m", "engine.cli", *argv], cwd=ROOT, timeout=60,
                                       capture_output=True, text=True)
            status = completed.returncode
            out, err = completed.stdout, completed.stderr
        else:
            status = cli.main(argv)
            out, err = capsys.readouterr()
        assert bool(status) == bool(error), (out, err)
        assert not (out if error else err)
        text = (err if error else out).strip()
        for secret in ("00000000T", "PRUEBA FICTICIA", str(tmp_path), "confirmation_token"):
            assert secret not in text
        if compact:
            return text
        payload = json.loads(text)
        assert json.dumps(payload, ensure_ascii=False, separators=(",", ":")) == text
        if error:
            assert payload["codigo"] == error and payload["mensaje"]
        return payload

    return invoke


READ = ("leer", "--ccaa", "Madrid", "--declarante", "titular.json", "sueldo.json")


def test_session_between_processes(tmp_path, case, run, schema):
    path = tmp_path / "renta.xml"
    draft = run(*READ, *case["documentos"][1:], process=True)
    assert draft["session_id"] and draft["paginas"] == [1, 1, 1, 1]
    assert stat.S_IMODE((tmp_path / "state.json").stat().st_mode) == 0o600
    question, = draft["preguntas"]
    answer = question["question_id"] + "="
    assert question["codigo"] == "withholding_rate_mismatch" and "no_lo_se" in question["opciones"]
    for args in (("calcular",), ("xml", "--out", path)):
        run(*args, error="confirmacion_requerida", process=True)
    assert not path.exists()
    blocked = run("confirmar", "--answer", answer + "no_lo_se", "--confirmar", error="datos_bloqueados", process=True)
    assert blocked["estado"] == "bloqueado"
    run("confirmar", "--confirmar", error="datos_bloqueados", process=True)
    run("calcular", error="confirmacion_requerida")
    preview = run("confirmar", "--answer", answer + "si", process=True)
    assert preview["estado"] == "vista_previa"
    run("calcular", error="confirmacion_requerida")
    (tmp_path / "sueldo.json").unlink()
    confirmed = run("confirmar", "--confirmar", process=True)
    assert confirmed["estado"] == "confirmado" and confirmed["partidas"] == preview["partidas"]
    assert all(r["pagina"] == 1 and r["efecto_euros"].endswith(" €") for r in confirmed["partidas"])
    result = run("calcular", process=True)
    boxes = result["casillas_centimos"]
    assert boxes["0610"] == boxes["0595"] - 522800 == boxes["0670"] == confirmed["resultado_centimos"]
    assert boxes["0336"] == 0 and boxes["0324"] == 20000
    assert result["palancas"][0]["ahorro_centimos"] == 190
    assert run("xml", "--out", path, process=True)["validado_xsd"]
    schema.validate(path)
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    assert Decimal(ET.parse(path).findtext(".//CDIF")) * 100 == boxes["0610"]
    run("confirmar")
    run("xml", "--out", tmp_path / "nuevo.xml", error="confirmacion_requerida")


@pytest.mark.parametrize("extra", [
    ("--ejercicio", "2024"), ("--ccaa", "Aragón"), ("--perfil", "autónomo"), ("--no-residente",),
    ("--otras-rentas", "cripto"),
])
def test_outside(tmp_path, run, extra):
    run(*READ, *extra, error="fuera_de_alcance")
    assert not (tmp_path / "state.json").exists()


@pytest.mark.parametrize("region", ["MD", "GA"])
@pytest.mark.parametrize("row, tags", [
    ({"pension_contribution_cents": 150000},
     {"V01PP2ORGEA": 1500, "RGAP": 1500, "RSUMAD": 1500, "RGTOT": 1500, "JREDU12": 1500}),
    ({"listed_share_sale_cents": 750000, "listed_share_cost_cents": 500000, "listed_share_issuer": "TOTALENERGIES"},
     {"IT": 7500, "IA": 5000, "G2B_B": 5000, "G2B_C": 2500, "G2B_D": 2500, "G2B_RT0": 2500}),
    ({"donations_to_foundations_cents": 20000},
     {"IMPFAUP": 200, "FAUP": 200, "DEDAUP": 20, "DED3E": 10, "DED3A": 10}),
])
def test_extended_profiles(tmp_path, run, schema, region, row, tags):
    data = [{"salario bruto": 30000, "seguridad social": 1950, "retencion": 0}, row]
    (tmp_path / "datos.json").write_text(json.dumps(data))
    draft = run("leer", "--ccaa", region, "--declarante", "titular.json", "datos.json")
    assert "preguntas" not in draft and len(draft["partidas"]) == 2
    confirmed = run("confirmar", "--confirmar")
    assert confirmed["partidas"][1]["efecto_euros"] != "0,00 €"
    result = run("calcular")
    boxes = result["casillas_centimos"]
    expected = evaluate_irpf_2025(dict(region=region, gross_employment_cents=3000000,
                                      social_security_cents=195000, **row), backend="python")
    assert boxes["0670"] == expected["resultado"] == confirmed["resultado_centimos"]
    if "RGAP" in tags:
        assert boxes["0465"] == boxes["0468"] == 150000
        assert boxes["0670"] == {"MD": 418102, "GA": 434610}[region]
        assert result["palancas"][0]["palanca"] == "plan_individual"
    if "IT" in tags:
        assert boxes["0336"] == 250000 and boxes["0324"] == 0
        if region == "MD":
            assert boxes["0670"] == 507302
    if "FAUP" in tags:
        assert boxes["0724"] == result["palancas"][0]["ahorro_centimos"] == 2000
        if region == "MD":
            assert boxes["0670"] == 457802
    path = tmp_path / "renta.xml"
    run("xml", "--out", path)
    schema.validate(path)
    root = ET.parse(path)
    if "IT" in tags:
        assert root.findtext(".//G2B_A/ENTIDAD") == row["listed_share_issuer"]
    for tag, amount in tags.items():
        assert Decimal(root.findtext(".//" + tag)) == amount
    assert Decimal(root.findtext(".//RESULTADO")) * 100 == boxes["0670"]


@pytest.mark.parametrize("row, box, reason", [
    ({"sole_minor_birth_date": "2015-03-10"}, "0519", "menor"),
    ({"commercial_rent_cents": 600000}, "0153", "alquiler"),
    ({"listed_share_sale_cents": 750000, "listed_share_cost_cents": 500000}, "0336", "emisora"),
    ({"pension_contribution_cents": 150001}, "0468", "plan"),
])
def test_calculate_but_cannot_export_incomplete_data(tmp_path, run, row, box, reason):
    (tmp_path / "extra.json").write_text(json.dumps(row))
    run(*READ, "extra.json")
    run("confirmar", "--confirmar")
    boxes = run("calcular")["casillas_centimos"]
    assert boxes[box] == {"0519": 795000, "0153": 600000, "0336": 250000, "0468": 150000}[box]
    out = tmp_path / "renta.xml"
    failure = run("xml", "--out", out, error="xml_fuera_de_alcance")
    assert reason in failure["mensaje"] and not out.exists()


@pytest.mark.parametrize("region, row", [
    ("GA", {"sole_minor_birth_date": "2012-01-01"}), ("MD", {"sole_minor_birth_date": "2007-12-31"}),
    ("MD", {"listed_share_sale_cents": 5000}), ("MD", {"listed_share_sale_cents": 1, "listed_share_cost_cents": 2}),
    ("GA", {"pension_contribution_cents": -100}), ("GA", {"pension_contribution_cents": 123.45}),
    ("MD", {"commercial_rent_cents": 100, "gastos": 10}), ("GA", {"donativos": 100}),
])
def test_unsupported_profiles(tmp_path, run, region, row):
    (tmp_path / "extra.json").write_text(json.dumps(row))
    run(*READ, "extra.json", "--ccaa", region, error="fuera_de_alcance")


def test_mixed_mcp_profiles_and_subtotals(tmp_path, case, schema):
    data = ("Titular;Aportación plan de pensiones individual\nA;150,50\nTOTAL;150,50\n"
            "Venta de acciones cotizadas;Coste de acciones cotizadas;Entidad emisora\n500;100;QUOD SA\n"
            "Donativos a fundaciones fuera de Ley 49/2002\n100")
    (tmp_path / "extra.csv").write_text(data)
    case["documentos"] = ["sueldo.json", "fondo.pdf", "extra.csv"]
    server = mcp.Server(tmp_path)
    draft = call(server, NAMES[0], case)
    assert draft["cuadres"][0]["diferencia_centimos"] == 0
    sid = {"session_id": draft["session_id"]}
    accepted = call(server, NAMES[1], {**sid, "confirmado": True})
    auth = {**sid, "confirmation_token": accepted["confirmation_token"]}
    boxes = call(server, NAMES[2], auth)["casillas_centimos"]
    assert boxes["0336"] == 40000 and boxes["0324"] == 20000 and boxes["0460"] == 60000
    assert boxes["0468"] == 15050 and boxes["0724"] == 1000
    schema.validate(tmp_path / call(server, NAMES[3], auth)["archivo"])
    (tmp_path / "extra.csv").write_text(data.replace("TOTAL;150,50", "TOTAL;150,51"))
    draft = call(server, NAMES[0], case)
    assert draft["preguntas"][0]["codigo"] == "subtotal_mismatch"


def test_compact_default_and_secure_files(run, tmp_path, monkeypatch, capsys):
    folder = tmp_path / "private"
    monkeypatch.setattr(cli, "DEFAULT_DIR", folder)
    text = run(*READ, compact=True, session=None)
    assert "1/p1 salario bruto=32000.00 ret=5100.00 SS=2000.00" in text
    sid = text.split()[0].split("=")[1]
    state = folder / f"{sid}.json"
    assert stat.S_IMODE(folder.stat().st_mode) == 0o700
    assert state.is_file()
    assert cli.main(["--session", sid, "confirmar", "--confirmar"]) == 0
    assert "confirmado" in capsys.readouterr().out
    assert "0670=" in run("calcular", session=state, compact=True)
    link = tmp_path / "output.xml"
    link.symlink_to(tmp_path / "sueldo.json")
    run("xml", "--out", link, session=state, error="destino_existente")
    assert json.loads(link.read_bytes())
    state.chmod(0o644)
    run("calcular", session=state, error="sesion_insegura")
    state.chmod(0o600)
    data = json.loads(state.read_bytes())
    data["ccaa"] = "GA"
    state.write_text(json.dumps(data))
    run("calcular", session=state, error="confirmacion_requerida")


def test_donation_rounding_and_base_limit(run, tmp_path, schema):
    (tmp_path / "donativo.json").write_text('{"donations_to_foundations_cents":20010}')
    run(*READ, "donativo.json")
    run("confirmar", "--confirmar")
    boxes = run("calcular")["casillas_centimos"]
    assert boxes["0552"] == boxes["0545"] - boxes["0570"] == 1001
    assert boxes["0553"] == boxes["0546"] - boxes["0571"] == 1000
    assert boxes["0724"] == 2001
    path = tmp_path / "donativo.xml"
    run("xml", "--out", path)
    schema.validate(path)
    root = ET.parse(path)
    assert root.findtext(".//DED3E") == "10.01" and root.findtext(".//DED3A") == "10.00"

    (tmp_path / "donativo.json").write_text('{"donations_to_foundations_cents":500000}')
    run(*READ, "donativo.json", session="otro")
    run("confirmar", "--confirmar", session="otro")
    path = tmp_path / "limitado.xml"
    run("xml", "--out", path, session="otro")
    schema.validate(path)
    root = ET.parse(path)
    assert root.findtext(".//IMPFAUP") == "5000.00"
    assert root.findtext(".//FAUP") == "2800.00" and root.findtext(".//DEDAUP") == "280.00"


def test_justificante_confirmation_privacy_and_formats(tmp_path, run):
    out = tmp_path / "00000000T"
    report = ("justificante", "--out-dir", out)
    run(*READ)
    run(*report, error="confirmacion_requerida")
    run("confirmar")
    run(*report, error="confirmacion_requerida")
    assert not out.exists()
    run("confirmar", "--confirmar")
    for day in ("2026-02-29", "20261229"):
        run(*report, "--fecha", day, error="datos_invalidos")
    assert not out.exists()
    result = run(*report, "--fecha", "2026-12-29", process=True)
    assert set(result) == {"tex_path", "md_path", "pdf_path", "pdf_engine", "coverage_state", "package_sha256"}
    assert result["coverage_state"] == "auditado" and result["pdf_engine"] in ("latex", "pymupdf_fallback")
    assert len(result["package_sha256"]) == 64
    for ext in ("tex", "md", "pdf"):
        path = out / result[ext + "_path"]
        assert path.suffix == "." + ext and stat.S_IMODE(path.stat().st_mode) == 0o600
        assert path.stat().st_size
    content = (out / result["md_path"]).read_text()
    assert "2026-12-29" in content and result["package_sha256"] in content
    compact = run(*report, compact=True)
    assert dict(line.split("=", 1) for line in compact.splitlines()) == result
    state = tmp_path / "state.json"
    data = json.loads(state.read_bytes())
    data["ccaa"] = "GA"
    state.write_text(json.dumps(data))
    run("justificante", "--out-dir", tmp_path / "otro", error="confirmacion_requerida")
    assert not (tmp_path / "otro").exists()


PROPOSE = (*READ, "banco.pdf", "--propuestas", "propuestas.json")
QUOTE = "Abono de intereses en cuenta  100,00  Ret. IRPF  14,00"
INTEREST = {"kind": "interest_income", "page": 1, "raw_quote": QUOTE, "gross_cents": 10000, "withholding_cents": 1400}


def proposal_files(tmp_path, *lines, rows=None, alias="documento-2.pdf"):
    from test_ingest_pipeline import doc

    _, pdf = doc("banco.pdf", "Certificado fiscal 2025", *lines)
    (tmp_path / "banco.pdf").write_bytes(pdf)
    (tmp_path / "propuestas.json").write_text(json.dumps({alias: rows if rows is not None else [INTEREST]}))


def test_proposals_replay_and_unknown(tmp_path, run):
    proposal_files(tmp_path, QUOTE, "Total intereses 100,00", "Total retenciones 14,00")
    draft = run(*PROPOSE, process=True)
    assert "resultado_centimos" not in draft and QUOTE not in str(draft)
    question, = draft["preguntas"]
    assert question["codigo"] == "withholding_rate_mismatch" and "no_lo_se" in question["opciones"]
    answer = question["question_id"] + "="
    (tmp_path / "propuestas.json").unlink()
    (tmp_path / "banco.pdf").unlink()
    blocked = run("confirmar", "--answer", answer + "no_lo_se", "--confirmar", error="datos_bloqueados")
    assert blocked["estado"] == "bloqueado"
    run("confirmar", "--confirmar", error="datos_bloqueados")
    run("calcular", error="confirmacion_requerida")
    preview = run("confirmar", "--answer", answer + "si")
    assert preview["partidas"][1]["centimos"] == {"gross_cents": 10000, "withholding_cents": 1400}
    run("calcular", error="confirmacion_requerida")
    run("confirmar", "--confirmar", process=True)
    assert run("calcular")["resultado_centimos"] == preview["resultado_centimos"]
    state = tmp_path / "state.json"
    data = json.loads(state.read_bytes())
    data["propuestas"]["documento-2.pdf"][0]["currency"] = "EUR"
    state.write_text(json.dumps(data))
    run("calcular", error="confirmacion_requerida")


@pytest.mark.parametrize("changes,error", [
    ({"raw_quote": "Falso 100,00 14,00"}, "propuestas_invalidas"),
    ({"page": 2}, "propuestas_invalidas"), ({"raw_quote": ""}, "fuera_de_alcance"),
    ({"gross_cents": 10001}, "fuera_de_alcance"), ({"gross_cents": 10000.0}, "fuera_de_alcance"),
    ({"withholding_cents": 0}, "fuera_de_alcance"), ({"resultado_centimos": 0}, "fuera_de_alcance"),
    ({"confirmation_token": "aceptado"}, "fuera_de_alcance"), ({"section_subtotal_cents": 10000}, "fuera_de_alcance"),
    ({"file_sha256": "falso"}, "fuera_de_alcance"), ({"holders_count": 3}, "fuera_de_alcance"),
])
def test_proposals_untrusted_fields(tmp_path, run, changes, error):
    proposal_files(tmp_path, QUOTE, rows=[{**INTEREST, **changes}])
    run(*PROPOSE, error=error)
    assert not (tmp_path / "state.json").exists()


@pytest.mark.parametrize("alias", ["documento-1.json", "documento-3.pdf", "banco.pdf"])
def test_proposals_must_reference_input_pdf(tmp_path, run, alias):
    proposal_files(tmp_path, QUOTE, alias=alias)
    run(*PROPOSE, error="propuestas_invalidas")


@pytest.mark.parametrize("extra", [
    "Criptoactivos 100,00", "Otros ingresos 0,01", QUOTE, "Total sin clasificar 2,00", "TOTAL 0,00",
])
def test_proposals_cannot_omit_other_amounts(tmp_path, run, extra):
    proposal_files(tmp_path, QUOTE, extra)
    run(*PROPOSE, error="fuera_de_alcance")


def test_proposals_cannot_duplicate_rows(tmp_path, run):
    proposal_files(tmp_path, QUOTE, rows=[INTEREST, INTEREST])
    run(*PROPOSE, error="fuera_de_alcance")


@pytest.mark.parametrize("quote,total,code", [
    (QUOTE, "Total intereses 101,00", "subtotal_mismatch"),
    ("Dividendos 100,00  Retención 14,00", "Total intereses 100,00", "classification_mismatch"),
])
def test_proposed_mismatch_cannot_be_confirmed(tmp_path, run, quote, total, code):
    proposal_files(tmp_path, quote, total, rows=[dict(INTEREST, raw_quote=quote)])
    draft = run(*PROPOSE)
    assert code in {q["codigo"] for q in draft["preguntas"]}
    run("confirmar", "--confirmar", error="datos_bloqueados")


def test_proposals_confined_to_root(tmp_path, run):
    (tmp_path / "propuestas.json").symlink_to(__file__)
    run(*PROPOSE, error="archivo_no_admitido")


def test_proposals_cover_multiple_pdfs_and_reconcile_table(tmp_path, run):
    header = "Cuenta  Intereses  Retención"
    line = "A  100,00  19,00"
    proposal_files(tmp_path, header, line, "TOTAL  100,00  19,00")
    fund = ("Reembolso de fondos de inversión\n"
            "ISIN  Fecha adquisición  Valor adquisición  Fecha transmisión  Valor transmisión  Retención\n"
            "ES0000000001  01/05/2024  1.000,00  30/06/2025  1.200,00  38,00")
    (tmp_path / "propuestas.json").write_text(json.dumps({
        "documento-2.pdf": [dict(INTEREST, raw_quote=header + "\n" + line, withholding_cents=1900)],
        "documento-3.pdf": [{"kind": "security_disposal", "page": 1, "raw_quote": fund,
                             "isin": "ES0000000001", "acquisition_date": "2024-05-01",
                             "acquisition_value_cents": 100000, "disposal_date": "2025-06-30",
                             "disposal_value_cents": 120000, "withholding_cents": 3800}],
    }))
    draft = run(*READ, "banco.pdf", "fondo.pdf", "--propuestas", "propuestas.json")
    assert [row["tipo"] for row in draft["partidas"]] == ["employment_income", "interest_income", "reembolso_fondo"]
    assert "preguntas" not in draft
    run("calcular", error="confirmacion_requerida")
    run("confirmar", "--confirmar")
    boxes = run("calcular")["casillas_centimos"]
    assert boxes["0040"] == 10000 and boxes["0324"] == 20000
    assert boxes["0460"] == 30000


def test_proposal_cannot_relabel_income_as_balance(tmp_path, run):
    proposal_files(tmp_path, QUOTE, rows=[{
        "kind": "account_balance", "page": 1, "raw_quote": QUOTE,
        "balance_dec31_cents": 10000, "q4_average_balance_cents": 1400,
    }])
    run(*PROPOSE, error="fuera_de_alcance")
