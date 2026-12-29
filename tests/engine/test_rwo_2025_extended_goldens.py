"""Contraste sin red de los resúmenes y diálogos de Renta WEB Open 2025."""

from __future__ import annotations

import gzip
import hashlib
import json
import re
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from urllib.parse import parse_qs

import pytest

import particulares_optimizer_2025 as optimizer
import solver
import vertical_irpf_2025 as irpf

CACHE = Path(__file__).resolve().parents[1] / "golden_aeat/rwo_2025_extended_cache"
MANIFEST = json.loads((CACHE / "MANIFEST.json").read_bytes())
CASES = {case["case_id"]: case for case in MANIFEST["cases"]}
URL = "https://www2.agenciatributaria.gob.es/wlpl/PARE-RW25/OPEN/index.zul?TACCESO=COLAB&EJER=2025"
PENSION = "Por aportaciones y contribuciones a sistemas de previsión social (régimen general)."
SUMMARY = {
    "0025": "Rendimiento neto reducido",
    "0435": "Base imponible general",
    "0460": "Base imponible del ahorro",
    "0505": "Base liquidable general sometida a gravamen",
    "0510": "Base liquidable del ahorro",
    "0519": "Mínimo personal y familiar. Parte estatal",
    "0520": "Mínimo personal y familiar. Parte autonómica",
    "0545": "Cuota íntegra estatal",
    "0546": "Cuota íntegra autonómica",
    "0570": "Cuota líquida estatal incrementada",
    "0571": "Cuota líquida autonómica incrementada",
    "0585": "Cuota líquida incrementada total",
    "0595": "Cuota resultante de la autoliquidación",
    "0610": "Cuota diferencial",
    "0670": "Resultado de la declaración",
}


def _cents(amount):
    exact = Decimal(str(amount).replace(",", ".")) * 100
    assert exact == int(exact)
    return int(exact)


def _read(case, kind):
    raw = (CACHE / case[kind + "_file"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == case[kind + "_sha256"]
    return json.loads(gzip.decompress(raw) if kind == "trace" else raw, parse_float=Decimal)


def _control(filename):
    raw = (CACHE.parent / filename).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == MANIFEST["control_sha256"][filename]
    return json.loads(raw, parse_float=Decimal)


def _dialog_fields(trace):
    # Los uuid cambian por sesión. Resolverlos contra los widgets recibidos antes del evento.
    widgets, fields = {}, {}
    for request in trace["requests"]:
        assert request["status"] == 200
        args = parse_qs(request.get("request_body", ""))
        for key, (uuid,) in args.items():
            if key.startswith("uuid_") and uuid in widgets:
                event = json.loads(args[key.replace("uuid_", "data_")][0])
                if "value" in event or "" in event:
                    fields[widgets[uuid]] = event.get("value", event.get(""))
        for uuid, name in re.findall(r"'(\w+)',\{[^{}\n]*?\bid:'(\w+)'", request["response_body"]):
            widgets[uuid] = name
    return fields


def test_manifest_cubre_los_ocho_perfiles():
    assert MANIFEST["source_exercise"] == 2025
    assert len(MANIFEST["cases"]) == 8
    assert set(CASES) == {
        "madrid_plan", "galicia_plan", "madrid_optimo", "galicia_optimo",
        "madrid_hijo", "madrid_donativo", "madrid_acciones", "madrid_alquiler",
    }


@pytest.mark.parametrize("name", CASES)
@pytest.mark.parametrize("backend", ("python", "c"))
def test_casillas_contra_resumen_oficial(name, backend):
    case = CASES[name]
    raw, response, trace = (_read(case, kind) for kind in ("input", "response", "trace"))
    assert response["ok"] and not response["cached"] and response["source_exercise"] == 2025
    assert trace["endpoint_url"] == MANIFEST["endpoint_url"] == URL
    assert trace["minimum_delay_ms"] == MANIFEST["minimum_delay_ms"] == 2500
    assert len(trace["requests"]) == case["request_count"]
    assert response["input_applied"]["declarante"] == raw["declarante"]
    assert raw["casillas"] == {"0003": 30000, "0013": 1950}
    assert raw["individual"] is True
    fields = _dialog_fields(trace)
    facts = irpf._inputs(raw)
    summary = response["resumen"]
    expected = {box: _cents(summary[label]) for box, label in SUMMARY.items()}
    for box in ("0505", "0519", "0520", "0545", "0546", "0570", "0571", "0595"):
        assert expected[box] == _cents(response["casillas"][box])
    expected["0609"] = _cents(summary["Retenciones y demás pagos a cuenta"])
    assert expected["0609"] == 0
    if name.endswith(("_plan", "_optimo")):
        amount = 150_000 if name.endswith("_plan") else 149_997
        assert _cents(fields["V01PP2ORGEA"]) == _cents(raw["aportacion_plan_pensiones"]) == amount
        assert _cents(response["input_applied"]["casillas"]["0465"]) == amount
        expected["0468"] = _cents(summary[PENSION])
        assert expected["0468"] == amount
        assert irpf._inputs(response["input_applied"]) == facts
    elif name == "madrid_hijo":
        assert fields["vincuhmendlg"] == "B" and fields["vencadhmendlg"] == "MADRID"
        facts["sole_minor_birth_date"] = datetime.strptime(fields["FNACHMENDLG"], "%d/%m/%Y").date()
    elif name == "madrid_acciones":
        facts["listed_share_sale_cents"] = _cents(fields["IT"])
        facts["listed_share_cost_cents"] = _cents(fields["IA"])
        expected["0336"] = _cents(summary["Ganancias patrimoniales reducidas no exentas"])
    elif name == "madrid_alquiler":
        assert fields["TAR2"] is True and fields["PCDLG"] == "100,00"
        assert fields["DIASARR"] == fields["DIASARRAM"] == "365"
        facts["commercial_rent_cents"] = _cents(fields["V02II"])
        expected["0153"] = _cents(summary["Suma de rendimientos netos reducidos del capital inmobiliario"])
    elif name == "madrid_donativo":
        facts["donations_to_foundations_cents"] = _cents(fields["IMPFAUP"])

    actual = irpf.evaluate_irpf_2025(facts, backend=backend)
    if name == "madrid_donativo":
        for part, gross, net in (("estatal", "0545", "0570"), ("autonómica", "0546", "0571")):
            assert actual[gross] - actual[net] == _cents(summary[f"Por donativos y otras aportaciones parte {part}"])
    for box, official in expected.items():
        delta = actual[box] - official
        assert delta == 0, f"{name} {box} RWO={official} Quod={actual[box]} Δ={delta} céntimos"


@pytest.mark.parametrize("region", ("galicia", "madrid"))
@pytest.mark.parametrize("backend", ("python", "c"))
def test_ahorro_certificado_contra_dos_simulaciones_oficiales(region, backend):
    baseline = _control(f"rwo_2025_cache/{region}_30000.response.json")
    optimum = _read(CASES[region + "_optimo"], "response")
    before = _cents(baseline["resumen"]["Cuota diferencial"])
    after = _cents(optimum["resumen"]["Cuota diferencial"])
    case = _read(CASES[region + "_optimo"], "input")
    contribution = _cents(case.pop("aportacion_plan_pensiones"))
    assert baseline["input_applied"]["casillas"] == case["casillas"]
    assert baseline["input_applied"]["declarante"] == case["declarante"]
    result = optimizer.optimize_irpf_2025_in_production(case, backend=backend)
    assert isinstance(result, solver.VerifiedRecommendation) and result.verification.ok
    assert [(a.name, a.value) for a in result.actions] == [("pension_plan_contribution", contribution)]
    assert result.baseline_total_cents == before
    assert result.candidate_total_cents == after
    assert result.saving_cents == result.certificate.declared_saving_cents == before - after > 0
    assert any(f"rwo_2025_{region}_plan" in term.catala.golden_cases
               for term in result.certificate.baseline.terms if term.catala)
    full = _read(CASES[region + "_plan"], "input")
    assert optimizer._lever_specs(full, ("pension_plan_contribution",))[0].max_value == 0


@pytest.mark.parametrize("backend", ("python", "c"))
def test_con_retenciones_la_cuota_diferencial_es_distinta_de_la_autoliquidacion(backend):
    # Control anterior con retenciones. En las ocho capturas nuevas 0595 y 0610 coinciden.
    capture = _control("rwo_2025_secondary_cache/interest_0027_withholding_152.response.json")
    result = irpf.evaluate_irpf_2025(capture["input_applied"], backend=backend)
    summary = capture["resumen"]
    assert result["0595"] == _cents(summary[SUMMARY["0595"]])
    assert result["0609"] == _cents(summary["Retenciones y demás pagos a cuenta"]) > 0
    assert result["0610"] == _cents(summary[SUMMARY["0610"]]) == result["0595"] - result["0609"]
