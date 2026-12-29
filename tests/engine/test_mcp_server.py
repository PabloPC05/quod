"""Contrato de stdio, autorización y expedientes sintéticos de IRPF 2025."""

from datetime import date
from decimal import Decimal
import json
import os
from pathlib import Path
import subprocess
import sys
from xml.etree import ElementTree as ET
import zipfile

import pytest
import xmlschema

import mcp_server as mcp
from test_ingest_pipeline import doc
from vertical_irpf_2025 import evaluate_irpf_2025

ROOT = Path(__file__).resolve().parents[2]
XSD = ROOT / "engine/schema/modelo100/2025/Renta2025.xsd"
NAMES = ["leer_documentos", "confirmar_datos", "calcular_y_optimizar", "generar_xml"]


def request(method, **params):
    return {"jsonrpc": "2.0", "id": 0, "method": method, "params": params}


def call(server, name, args, error=None):
    response = server.dispatch(request("tools/call", name=name, arguments=args))
    result = response["result"]
    content = json.loads(result["content"][0]["text"])
    assert result["isError"] == bool(error), content
    assert content == json.loads(json.dumps(result["structuredContent"]))
    if error:
        assert content["codigo"] == error and content["mensaje"]
    return content


@pytest.fixture
def case(tmp_path):
    (tmp_path / "titular.json").write_text(json.dumps({
        "nif": "00000000T", "apellidos_nombre": "PRUEBA FICTICIA", "sexo": "M",
        "estado_civil": "1", "fecha_nacimiento": "1980-03-05",
    }))
    (tmp_path / "sueldo.json").write_text(json.dumps([
        {"salario bruto": "32.000,00", "seguridad social": "2.000,00", "retencion": "5.100,00"},
    ]))
    (tmp_path / "00000000T.csv").write_text(
        "Titular;NIF;Intereses;Retención\nPRUEBA FICTICIA;00000000T;100,00;14,00\nTOTAL;;100,00;14,00"
    )
    sheet = """<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>
    <row><c r="A1" t="inlineStr"><is><t>Dividendos</t></is></c>
    <c r="B1" t="inlineStr"><is><t>Retención</t></is></c>
    <c r="C1" t="inlineStr"><is><t>Gastos</t></is></c></row>
    <row><c r="A2"><v>400</v></c><c r="B2"><v>76</v></c><c r="C2"><v>10</v></c></row>
    </sheetData></worksheet>"""
    with zipfile.ZipFile(tmp_path / "dividendos.xlsx", "w") as archive:
        archive.writestr("xl/worksheets/sheet1.xml", sheet)
    _, pdf = doc("fondo.pdf", "Reembolso de fondos de inversión",
                 "ISIN  Fecha adquisición  Valor adquisición  Fecha transmisión  Valor transmisión  Retención",
                 "ES0000000001  01/05/2024  1.000,00  30/06/2025  1.200,00  38,00")
    (tmp_path / "fondo.pdf").write_bytes(pdf)
    return {"ccaa": "Madrid", "ejercicio": 2025, "perfil": "asalariado", "residente": True, "otras_rentas": [],
            "declarante": "titular.json", "documentos": ["sueldo.json", "00000000T.csv", "dividendos.xlsx", "fondo.pdf"]}


def test_stdio_real(tmp_path, case):
    messages = [
        "{", "[]", json.dumps(request("initialize", protocolVersion="2025-06-18", capabilities={},
                                      clientInfo={"name": "cliente", "version": "1"})),
        '{"jsonrpc":"2.0","method":"notifications/initialized"}',
        json.dumps(request("tools/list")), json.dumps(request("tools/call", name=NAMES[0], arguments=case)),
        json.dumps(request("tools/call", name="presentar")), json.dumps(request("resources/list")),
        json.dumps(request("ping")),
    ]
    completed = subprocess.run(
        [sys.executable, "-m", "engine.mcp_server"], input="\n".join(messages) + "\n",
        cwd=ROOT, env={**os.environ, "QUOD_MCP_ROOT": str(tmp_path)}, text=True,
        capture_output=True, check=True, timeout=30,
    )
    bad, batch, init, listing, draft, forbidden, unknown, ping = map(json.loads, completed.stdout.splitlines())
    assert bad["error"]["code"] == -32700 and batch["error"]["code"] == -32600
    assert init["id"] == 0 and init["result"]["protocolVersion"] == "2025-06-18"
    assert init["result"]["capabilities"] == {"tools": {}}
    assert [t["name"] for t in listing["result"]["tools"]] == NAMES
    assert draft["result"]["structuredContent"]["session_id"]
    assert forbidden["error"]["code"] == -32602 and unknown["error"]["code"] == -32601
    assert ping["result"] == {}
    for pii in ("00000000T", "PRUEBA FICTICIA", str(tmp_path)):
        assert pii not in completed.stdout + completed.stderr


@pytest.fixture(scope="module")
def schema():
    return xmlschema.XMLSchema(XSD)


@pytest.mark.parametrize("region,code", [("Madrid", "12"), ("Galicia", "11")])
def test_full_flow(tmp_path, case, region, code, schema):
    server = mcp.Server(tmp_path)
    draft = call(server, NAMES[0], dict(case, ccaa=region))
    assert "resultado_centimos" not in draft and "confirmation_token" not in draft
    assert len(draft["partidas"]) == 3
    assert draft["cuadres"] and all(c["diferencia_centimos"] == 0 for c in draft["cuadres"])
    question, = draft["preguntas"]
    assert question["codigo"] == "withholding_rate_mismatch" and "no_lo_se" in question["opciones"]
    sid = {"session_id": draft["session_id"]}
    for name in NAMES[2:]:
        call(server, name, sid, "confirmacion_requerida")
    blocked = call(server, NAMES[1], {**sid, "confirmado": True,
                   "respuestas": {question["question_id"]: "no_lo_se"}}, "datos_bloqueados")
    assert blocked["estado"] == "bloqueado" and "confirmation_token" not in blocked
    call(server, NAMES[1], {**sid, "confirmado": True}, "datos_bloqueados")
    for name in NAMES[2:]:
        call(server, name, {**sid, "confirmation_token": "inventado"}, "confirmacion_requerida")
    preview = call(server, NAMES[1], {**sid, "confirmado": False, "respuestas": {question["question_id"]: "si"}})
    assert "confirmation_token" not in preview
    call(server, NAMES[2], sid, "confirmacion_requerida")
    confirmed = call(server, NAMES[1], {**sid, "confirmado": True})
    assert confirmed["partidas"] == preview["partidas"] and len(confirmed["partidas"]) == 4
    assert all(r["cita"] and r["pagina"] == 1 and r["efecto_euros"].endswith(" €") for r in confirmed["partidas"])
    assert "PRUEBA FICTICIA" not in str(confirmed) and "00000000T" not in str(confirmed)
    assert sum(r["efecto_centimos"] for r in confirmed["partidas"]) == confirmed["resultado_centimos"]
    auth = {**sid, "confirmation_token": confirmed["confirmation_token"]}
    # Un cambio en disco no sustituye los datos confirmados.
    (tmp_path / "sueldo.json").unlink()
    result = call(server, NAMES[2], auth)
    boxes = result["casillas_centimos"]
    assert boxes["0040"] == 49_000 and boxes["0324"] == 20_000 and boxes["0460"] == 69_000
    expected = evaluate_irpf_2025({
        "region": draft["ccaa"], "gross_employment_cents": 3_200_000, "social_security_cents": 200_000,
        "birth_date": date(1980, 3, 5), "savings_income_cents": 69_000, "withholdings_cents": 522_800,
    }, backend="python")
    assert confirmed["resultado_centimos"] == result["resultado_centimos"] == expected["resultado"]
    lever, = result["palancas"]
    assert lever["estado"] == "simulacion" and lever["ahorro_centimos"] == 190
    export = call(server, NAMES[3], auth)
    assert export["validado_xsd"] and not export["presentado"]
    path = tmp_path / export["archivo"]
    assert path.stat().st_mode & 0o077 == 0
    schema.validate(path)
    root = ET.parse(path)
    assert root.find("DatosEconomicos").get("codigoCADeclaracion") == code
    assert root.findtext(".//DPNIF_D") == "00000000T" and root.findtext(".//DPFNAC_D") == "05/03/1980"
    for tag, amount in {"IDII": 32000, "GSS": 2000, "IDRE": 5100, "IMP1DB11": 100, "IMP1DB13": 400,
                        "B1GD": 10, "VT1": 1200, "VAD1": 1000, "G2A_RT0": 200, "BIAHOH": 690,
                        "RET1": 5100, "RET2": 90, "RET8": 38, "PAGOS": 5228}.items():
        assert Decimal(root.findtext(".//" + tag)) == amount, tag
    assert Decimal(root.findtext(".//RESULTADO")) * 100 == result["resultado_centimos"]


@pytest.mark.parametrize("extra", [
    {"ejercicio": 2024}, {"ejercicio": 2026}, {"ccaa": "Cataluña"}, {"ccaa": "Bizkaia"},
    {"perfil": "autónomo"}, {"residente": False}, {"otras_rentas": ["inmueble", "alquiler"]},
    {"otras_rentas": ["criptoactivos"]}, {"actividad_economica": True}, {"residente": 1},
])
def test_scope(tmp_path, case, extra):
    error = call(mcp.Server(tmp_path), NAMES[0], {**case, **extra}, "fuera_de_alcance")
    assert "Madrid o Galicia" in error["alcance"] and "session_id" not in error


@pytest.mark.parametrize("data", [
    "Intereses;Retencion;Alquiler\n100;19;800", "Fecha;Intereses;Retencion\n2026-03-01;100;19",
    "Criptoactivos;Bruto\nBTC;100", "Salario bruto;Seguridad Social;Retencion;extra\n30000;1900;5000;100",
    "ISIN;Fecha;Operacion;Titulos;Importe\nES0000000001;2025-01-02;Venta;1;100",
    "Actividad económica;Intereses\nAutonomo;100",
])
def test_unsupported_document_even_with_eligible_profile(tmp_path, case, data):
    (tmp_path / "datos.csv").write_text(data)
    case["documentos"].append("datos.csv")
    call(mcp.Server(tmp_path), NAMES[0], case, "fuera_de_alcance")


def test_draft_never_calculates_and_discrepancies_remain_blocking(tmp_path, case, monkeypatch):
    (tmp_path / "00000000T.csv").write_text("Cuenta;Intereses;Retencion\nA;100;19\nTOTAL;101;19")
    monkeypatch.setattr("vertical_irpf_2025.evaluate_irpf_2025", lambda *a, **k: pytest.fail("liquidación prematura"))
    server = mcp.Server(tmp_path)
    draft = call(server, NAMES[0], case)
    q, = draft["preguntas"]
    assert q["codigo"] == "subtotal_mismatch"
    call(server, NAMES[1], {"session_id": draft["session_id"], "confirmado": True,
                            "respuestas": {q["question_id"]: "si"}}, "datos_bloqueados")


def test_tokens_are_session_specific_revocable_and_cannot_override_facts(tmp_path, case):
    server = mcp.Server(tmp_path)
    case["documentos"] = ["sueldo.json"]
    sid, other = (call(server, NAMES[0], case)["session_id"] for _ in range(2))
    for value in (1, "true", None):
        call(server, NAMES[1], {"session_id": sid, "confirmado": value}, "confirmacion_requerida")
    first = call(server, NAMES[1], {"session_id": sid, "confirmado": True})
    second = call(server, NAMES[1], {"session_id": other, "confirmado": True})
    auth = {"session_id": sid, "confirmation_token": first["confirmation_token"]}
    for name in NAMES[2:]:
        call(server, name, {}, "sesion_invalida")
        call(server, name, {**auth, "confirmation_token": second["confirmation_token"]}, "confirmacion_requerida")
        call(server, name, {**auth, "resultado": 0}, "fuera_de_alcance")
    call(server, NAMES[1], {"session_id": sid, "confirmado": False})
    for name in NAMES[2:]:
        call(server, name, auth, "confirmacion_requerida")
    assert not list(tmp_path.glob("*.xml"))


def test_loss_is_not_negative_interest(tmp_path, case, schema):
    (tmp_path / "datos.csv").write_text(
        "Intereses;Retención\n100,00;19,00\n"
        "ISIN;Fecha adquisición;Valor adquisición;Fecha reembolso;Reembolso;Retención\n"
        "ES0000000001;2024-01-01;1000,00;2025-03-10;800,00;0,00")
    case["documentos"] = ["sueldo.json", "datos.csv"]
    server = mcp.Server(tmp_path)
    sid = call(server, NAMES[0], case)["session_id"]
    confirmation = call(server, NAMES[1], {"session_id": sid, "confirmado": True})
    auth = {"session_id": sid, "confirmation_token": confirmation["confirmation_token"]}
    result = call(server, NAMES[2], auth)
    assert result["casillas_centimos"]["0460"] == 7500 and result["perdida_fondos_pendiente_centimos"] == 17500
    lever, = result["palancas"]
    assert lever["palanca"] == "compensacion_perdidas_fondos" and lever["ahorro_centimos"] > 0
    schema.validate(tmp_path / call(server, NAMES[3], auth)["archivo"])


def test_symlink_cannot_escape_root(tmp_path, case):
    (tmp_path / "escape.csv").symlink_to(__file__)
    case["documentos"] = ["escape.csv"]
    call(mcp.Server(tmp_path), NAMES[0], case, "archivo_no_admitido")


@pytest.mark.parametrize("header, row", [
    ("ISIN;Intereses;Retención", "ES0000000001;100,00;19,00"),
    ("Intereses;Seguridad social;Retención", "100,00;0,00;19,00"),
    ("Bruto;Retención", "100,00;19,00"),
])
def test_ambiguous_columns_must_not_reclassify_income(tmp_path, case, header, row):
    (tmp_path / "otra.csv").write_text(f"{header}\n{row}")
    case["documentos"].append("otra.csv")
    call(mcp.Server(tmp_path), NAMES[0], case, "fuera_de_alcance")


def test_incomplete_payroll_pdf_cannot_supply_a_default_zero(tmp_path, case):
    _, pdf = doc("nomina.pdf", "Rendimientos del trabajo", "Retribuciones 30.000,00 retenciones 4.500,00")
    (tmp_path / "nomina.pdf").write_bytes(pdf)
    case["documentos"] = ["nomina.pdf"]
    server = mcp.Server(tmp_path)
    draft = call(server, NAMES[0], case)
    q, = draft["preguntas"]
    assert q["codigo"] == "missing_payroll_data" and "no_lo_se" in q["opciones"]
    call(server, NAMES[1], {"session_id": draft["session_id"], "confirmado": True,
                            "respuestas": {q["question_id"]: "si"}}, "datos_bloqueados")


def test_documented_zero_and_refund(tmp_path, case, schema):
    (tmp_path / "sueldo.json").write_text(json.dumps({
        "salario bruto": "12000,00", "seguridad social": "0,00", "retencion": "500,00",
    }))
    case["documentos"] = ["sueldo.json"]
    server = mcp.Server(tmp_path)
    draft = call(server, NAMES[0], case)
    assert not draft["preguntas"] and draft["partidas"][0]["centimos"]["social_security_cents"] == 0
    sid = draft["session_id"]
    result = call(server, NAMES[1], {"session_id": sid, "confirmado": True})
    auth = {"session_id": sid, "confirmation_token": result["confirmation_token"]}
    liquid = call(server, NAMES[2], auth)
    assert liquid["resultado_centimos"] == -50_000 and not liquid["palancas"]
    file = tmp_path / call(server, NAMES[3], auth)["archivo"]
    schema.validate(file)
    assert ET.parse(file).findtext(".//RESULTADO") == "-500.00"


def test_invalid_answers_and_denied_xml_are_not_persisted(tmp_path, case, monkeypatch):
    server = mcp.Server(tmp_path)
    case["documentos"] = ["sueldo.json"]
    draft = call(server, NAMES[0], case)
    sid = draft["session_id"]
    call(server, NAMES[1], {"session_id": sid, "confirmado": True, "respuestas": {"otra": "si"}},
         "respuesta_invalida")
    accepted = call(server, NAMES[1], {"session_id": sid, "confirmado": True})

    def reject(xml):
        raise ValueError("PRUEBA FICTICIA")

    monkeypatch.setattr(mcp.modelo, "validar_xml", reject)
    error = call(server, NAMES[3], {"session_id": sid, "confirmation_token": accepted["confirmation_token"]},
                 "datos_invalidos")
    assert "PRUEBA FICTICIA" not in str(error) and not list(tmp_path.glob("*.xml"))


@pytest.mark.parametrize("line", [
    "Comunidad Autónoma de residencia: Cataluña", "Ejercicio fiscal 2024", "Otro ingreso 132,77",
    "Rendimientos de actividades económicas", "No residente", "IRPF 2026",
])
def test_mixed_pdf_cannot_hide_unsupported_income(tmp_path, case, line):
    _, pdf = doc("mixto.pdf", line, "Cuenta  Intereses  Retención", "A  100,00  19,00")
    (tmp_path / "mixto.pdf").write_bytes(pdf)
    case["documentos"] = ["sueldo.json", "mixto.pdf"]
    call(mcp.Server(tmp_path), NAMES[0], case, "fuera_de_alcance")


def test_second_page_and_ordinary_territory_header(tmp_path, case):
    from test_ingest_pipeline import at, make_pdf

    (tmp_path / "cuenta.pdf").write_bytes(make_pdf(
        at(40, 710, "Comunidad Autónoma de Madrid"),
        at(40, 720, "Cuenta  Intereses  Retención") + at(40, 706, "A  100,00  19,00"),
    ))
    case["documentos"] = ["sueldo.json", "cuenta.pdf"]
    server = mcp.Server(tmp_path)
    draft = call(server, NAMES[0], case)
    accepted = call(server, NAMES[1], {"session_id": draft["session_id"], "confirmado": True})
    assert accepted["partidas"][1]["pagina"] == 2 and "100,00" in accepted["partidas"][1]["cita"]


@pytest.mark.parametrize("before,after", [
    (("CaixaBank - Información fiscal. Ejercicio 2025", "Inmuebles: sin datos", "Hipoteca",
      "Capital amortizado  Intereses", "0,00 €  0,00 €"),
     ("Nota informativa: consulte el régimen de los no residentes.",)),
    (("Bestinver - Certificado de participaciones", "Traspasos  0,00 €", "Planes de pensiones: sin movimientos"),
     ("La normativa sobre traspasos se detalla al dorso.",)),
    (("MyInvestor - Información fiscal", "Renta fija", "Cupones  Retención", "0,00  0,00"),
     ("Aviso legal: no aplicable a no residentes ni a autónomos.", "Hipotecas e inmuebles")),
    (("Traspasos", "TOTAL  0,00 €", "Fecha de emisión 01/04/2026"), ("Inmuebles  0,00 €",)),
])
def test_pdf_empty_sections_do_not_change_account(tmp_path, case, before, after):
    _, pdf = doc("banco.pdf", *before, "Cuenta  Intereses  Retención", "A  100,00  19,00",
                 "Total  100,00  19,00", *after)
    (tmp_path / "banco.pdf").write_bytes(pdf)
    server = mcp.Server(tmp_path)
    draft = call(server, NAMES[0], dict(case, documentos=["sueldo.json", "banco.pdf"]))
    assert not draft["preguntas"] and not draft["incidencias"]
    assert [row["tipo"] for row in draft["partidas"]] == ["employment_income", "interest_income"]
    accepted = call(server, NAMES[1], {"session_id": draft["session_id"], "confirmado": True})
    assert accepted["partidas"][1]["centimos"] == {"gross_cents": 10000, "withholding_cents": 1900}


@pytest.mark.parametrize("lines", [
    ("Hipoteca 0,00 €  Intereses 0,01 €",), ("Total traspasos 250,00",),
    ("Actividades económicas", "Bruto  Retención", "400,00  76,00"),
    ("Criptoactivos", "Rendimiento íntegro  Retención", "A  100,00  19,00"),
    ("Alquileres", "Dirección  Importe", "Local  850"),
    ("Renta fija", "ISIN  Fecha", "ES0000000001  01/05/2025"),
    ("Planes de pensiones", "Aportaciones  0,00", "Rescate  3.000,00"),
    ("No residentes", "Bruto  Retención", "A  80,00  15,20"),
    ("Aviso legal: BTC 10,00 €",), ("Total otros cobros 83,50",),
    ("Inmuebles: sin datos", "Otros conceptos 123,45"),
    ("Cupón 150,00  Retención 28,50",), ("Traspaso 100 €",),
    ("Trabajo por cuenta propia", "Bruto  Retención", "100  0"),
    ("No-residentes", "Bruto  Retención", "100,00  19,00"), ("Venta 0,001254 BTC",),
])
def test_pdf_unsupported_operations_and_unclassified_totals(tmp_path, case, lines):
    _, pdf = doc("mixto.pdf", "Cuenta  Intereses  Retención", "A  100,00  19,00", *lines)
    (tmp_path / "mixto.pdf").write_bytes(pdf)
    call(mcp.Server(tmp_path), NAMES[0], dict(case, documentos=["sueldo.json", "mixto.pdf"]), "fuera_de_alcance")


def test_excluded_table_continues_on_next_page(tmp_path, case):
    from test_ingest_pipeline import at, make_pdf

    (tmp_path / "mixto.pdf").write_bytes(make_pdf(
        at(40, 710, "Criptoactivos"), at(40, 720, "Bruto  Retención") + at(40, 706, "A  100,00  19,00"),
    ))
    call(mcp.Server(tmp_path), NAMES[0], dict(case, documentos=["sueldo.json", "mixto.pdf"]), "fuera_de_alcance")
