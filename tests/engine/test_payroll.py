"""Nóminas sintéticas contra los paquetes reales de Catala, sin acceso a la TGSS."""

import hashlib
from pathlib import Path
import stat
import subprocess
import sys

from fastapi import FastAPI
from fastapi.testclient import TestClient
import pytest

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine import payroll
from engine.api.routes_payroll import router
import vertical_catala as vc
import vertical_coverage

pytestmark = pytest.mark.synthetic_non_decisional
NAF = "280000000001"
CCC = "28000000001"
MONTH = "202601"
BASE = dict(employee_naf=NAF, period_yyyymm=MONTH, base_salary_cents=180_000,
            supplements_cents=20_000, contribution_group=5, professional_rate_bps=150,
            contract_type="indefinido", irpf_rate_bps=1500)
CALCULATE = "/v1/nominas/calcular"
BATCH = "/v1/nominas/lote-trimestre"


@pytest.fixture(scope="module", autouse=True)
def compiled():
    targets = ("lgss_2026", "lirpf_2026")
    if not all(vc.available(target) for target in targets):
        subprocess.run(["scripts/clerk_slot.sh", "clerk", "build", *targets], cwd=ROOT, check=True)


@pytest.fixture(scope="module")
def client():
    app = FastAPI()
    app.include_router(router)
    with TestClient(app) as session:
        yield session


def calculate(**changes):
    return payroll.calculate_monthly_payroll(**(BASE | changes))


def test_indefinido_y_evidencia():
    result = calculate()
    assert result["common_base_cents"] == result["professional_base_cents"] == 200_000
    assert result["employee_contributions_cents"] == {
        "common": 9400, "professional": 0, "unemployment": 3100, "fogasa": 0,
        "vocational_training": 200, "mei": 300, "solidarity": 0,
    }
    assert result["employer_contributions_cents"] == {
        "common": 47_200, "professional": 3000, "unemployment": 11_000, "fogasa": 400,
        "vocational_training": 1200, "mei": 1500, "solidarity": 0,
    }
    assert result["employee_total_cents"] == 13_000
    assert result["employer_total_cents"] == 64_300
    assert result["withholding_cents"] == 30_000
    assert result["net_cents"] == 157_000
    assert result["employer_cost_cents"] == 264_300
    trace = {entry["scope"]: entry for entry in result["trace"]}
    assert trace["SsGeneralRegimeContributionQuota"]["calls"] == 6
    assert trace["SsGeneralRegimeContributionQuota"]["module"] == "Ss_contribution_quota"
    for name in ("ComputableRemuneration", "MinimumContributionBase", "ContributionBase"):
        assert trace["SsGeneralRegime" + name]["module"] == "Ss_general_regime_contribution_base"
    for entry in trace.values():
        assert entry["coverage_state"] == vertical_coverage.state_of(entry["path"])
        assert entry["sha256"] == hashlib.sha256((ROOT / entry["path"]).read_bytes()).hexdigest()


def test_temporal_y_prima_individual():
    result = calculate(contract_type="temporal", professional_rate_bps=200)
    assert result["employee_contributions_cents"]["unemployment"] == 3200
    assert result["employer_contributions_cents"]["unemployment"] == 13_400
    assert result["employer_contributions_cents"]["professional"] == 4000
    assert result["net_cents"] == 156_900
    assert result["employer_cost_cents"] == 267_700


@pytest.mark.parametrize("group, minimum", [(1, 198930), (2, 164970), (3, 143520), (7, 142440), (11, 142440)])
def test_bases_minimas_independientes(group, minimum):
    row = calculate(base_salary_cents=120_000, supplements_cents=0, contribution_group=group)
    assert row["common_base_cents"] == minimum
    assert row["professional_base_cents"] == 142_440
    assert row["employer_contributions_cents"]["professional"] == 2137


@pytest.mark.parametrize("salary, base", [(510119, 510119), (510120, 510120), (510121, 510120), (600000, 510120)])
def test_tope_y_solidaridad(salary, base):
    row = calculate(base_salary_cents=salary, supplements_cents=0)
    assert row["common_base_cents"] == row["professional_base_cents"] == base
    assert row["gross_cents"] == salary
    if salary == 600_000:
        assert row["employee_contributions_cents"]["solidarity"] == 179
        assert row["employer_contributions_cents"]["solidarity"] == 894
        assert row["employee_contributions_cents"]["common"] == 23_976


@pytest.mark.parametrize("salary, employer, employee", [
    (561_131, 490, 97), (561_132, 490, 97), (561_133, 490, 97),
    (765_179, 2612, 525), (765_180, 2612, 526), (765_181, 2612, 526),
    (800_000, 3037, 610),
])
def test_solidaridad_por_tramos(salary, employer, employee):
    row = calculate(base_salary_cents=salary, supplements_cents=0)
    assert row["employer_contributions_cents"]["solidarity"] == employer
    assert row["employee_contributions_cents"]["solidarity"] == employee


def test_prorrata_y_cobro_separado():
    regular = calculate(annual_extra_pay_cents=360_000)
    monthly = calculate(annual_extra_pay_cents=360_000, prorated_extra_pay=True)
    june = calculate(annual_extra_pay_cents=360_000, extra_pay_paid_cents=180_000, period_yyyymm="202606")
    for row in (regular, monthly, june):
        assert row["common_base_cents"] == row["professional_base_cents"] == 230_000
        assert row["employee_total_cents"] == 14_950
        draft = payroll.build_cra_siltra_draft(CCC, row["period_yyyymm"], [row])
        assert draft["workers"][0]["concepts"] == {"0001": 200_000, "0004": 30_000}
    assert [r["gross_cents"] for r in (regular, monthly, june)] == [200_000, 230_000, 380_000]
    assert [r["withholding_cents"] for r in (regular, monthly, june)] == [30_000, 34_500, 57_000]
    assert calculate(annual_extra_pay_cents=360_007)["prorated_extra_pay_cents"] == 30_001


def test_tipo_estimado_anual_y_minimo_temporal():
    annual = dict(total_remuneration_cents=3_000_000, withholding_rate_base_cents=2_600_000,
                  personal_and_family_allowance_for_withholding_rate_cents=555_000)
    row = calculate(irpf_rate_bps=None, irpf_estimate=annual)
    assert row["irpf_rate_bps"] == 1637
    assert row["withholding_cents"] == 32_740
    scopes = {item["scope"] for item in row["trace"]}
    assert {"EmploymentWithholdingRate", "WithholdingExclusionLimit"} <= scopes
    annual.update(total_remuneration_cents=1_000_000, withholding_rate_base_cents=400_000)
    assert calculate(irpf_rate_bps=None, irpf_estimate=annual)["withholding_cents"] == 0
    short = calculate(contract_type="temporal", irpf_rate_bps=None,
                      irpf_estimate=annual | {"contract_under_one_year": True})
    assert short["withholding_cents"] == 4000


def test_modelo_111_cuenta_personas_y_pagos():
    rows = [
        calculate(), calculate(period_yyyymm="202602"),
        calculate(employee_naf="280000000002", irpf_rate_bps=0),
        calculate(period_yyyymm="202603", annual_extra_pay_cents=360_000, extra_pay_paid_cents=180_000),
    ]
    result = payroll.aggregate_model_111(rows)
    assert result["quarter"] == 1
    assert result["boxes"] == {"01": 2, "02": 980_000, "03": 117_000, "28": 117_000,
                               "29": 0, "30": 117_000}
    with pytest.raises(ValueError):
        payroll.build_cra_siltra_draft(CCC, MONTH, rows)
    for invalid in ([], [rows[0], rows[0]], [rows[0], calculate(period_yyyymm="202604")]):
        with pytest.raises(ValueError):
            payroll.aggregate_model_111(invalid)


def test_fichero_cra_privado_y_sin_sobrescritura(tmp_path):
    draft = payroll.build_cra_siltra_draft(CCC, MONTH, [calculate(annual_extra_pay_cents=360_000)])
    path = tmp_path / "ENE26.CRA"
    params = dict(red_authorization="00001234", process_version="WS123")
    for wrong in (False, 1, "true"):
        with pytest.raises(PermissionError):
            payroll.write_cra_siltra_draft(path, draft, **params, confirmed=wrong)
    assert not list(tmp_path.iterdir())
    payroll.write_cra_siltra_draft(path, draft, **params, confirmed=True)
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    content = path.read_bytes()
    lines = content.decode("ascii").split("\r\n")
    assert lines[-1] == "" and all(len(line) == 70 for line in lines[:-1])
    assert lines[0][:21] == "ETICRA12WS12300001234"
    assert lines[0][41:52] == "ENE26   CRA"
    assert lines[1][:24] == f"DDE0111{CCC}{MONTH}"
    assert [line.rstrip() for line in lines[2:-1]] == [f"TRB{NAF}", "CRE0001I000200000", "CRE0004I000030000"]
    with pytest.raises(FileExistsError):
        payroll.write_cra_siltra_draft(path, draft, **params, confirmed=True)
    assert path.read_bytes() == content and list(tmp_path.iterdir()) == [path]
    with pytest.raises(ValueError):
        payroll.write_cra_siltra_draft(tmp_path / "BAD.CRA", draft | {"company_ccc": "123\nTRB"},
                                       **params, confirmed=True)


def test_api_nominas_y_lote(client):
    assert set(client.get("/openapi.json").json()["paths"]) == {CALCULATE, BATCH}
    response = client.post(CALCULATE, json=BASE)
    assert response.status_code == 200
    assert response.json() == calculate()
    payload = {"company_ccc": CCC, "payrolls": [BASE, BASE | {"period_yyyymm": "202602"}]}
    response = client.post(BATCH, json=payload)
    assert response.status_code == 200
    result = response.json()
    assert result["model_111"]["boxes"]["01"] == 1
    assert result["model_111"]["boxes"]["30"] == 60_000
    assert {item["scope"]: item["calls"] for item in result["trace"]}["SsGeneralRegimeContributionQuota"] == 12
    assert [d["period_yyyymm"] for d in result["cra_siltra"]] == [MONTH, "202602"]
    assert client.post(BATCH, json=payload | {"payrolls": [BASE, BASE]}).status_code == 422
    assert client.post(BATCH, json=payload | {"output_path": "A.CRA"}).status_code == 422


@pytest.mark.parametrize("bad", [
    {"irpf_rate_bps": None}, {"irpf_rate_bps": True}, {"irpf_rate_bps": 10001},
    {"base_salary_cents": 10.1}, {"supplements_cents": -1}, {"professional_rate_bps": 0},
    {"employee_naf": "1234"}, {"contribution_group": 12}, {"period_yyyymm": "202613"},
    {"contract_type": "otro"}, {"annual_extra_pay_cents": 100, "prorated_extra_pay": True,
                                "extra_pay_paid_cents": 50},
])
def test_api_rechaza_datos_incoherentes(client, bad):
    assert client.post(CALCULATE, json=BASE | bad).status_code == 422


def test_sin_backend_no_hay_calculo(client, monkeypatch, tmp_path):
    monkeypatch.setattr(vc, "TARGET_DIR", tmp_path)
    assert client.post(CALCULATE, json=BASE).status_code == 503
