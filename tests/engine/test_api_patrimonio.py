"""Pruebas HTTP con el backend compilado. Los ejemplos no acreditan validación oficial."""

import hashlib
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.api import routes_patrimonio as routes
from engine.api.schemas_patrimonio import PATRIMONIO_SCHEMAS_CATALOG

app = FastAPI()
app.include_router(routes.router)
client = TestClient(app)
CATALOG = "/v1/catalogo/modulos"
EXECUTE = "/v1/catalogo/ejecutar"
TARGETS = tomllib.loads((ROOT / "clerk.toml").read_text())["target"]
CORPORATE = dict(package="itpajd_2026", module="Itpajd_notarial_and_corporate_duties",
                 scope="ItpajdCorporateDuty", inputs=dict(corporate_transaction="Dissolution",
                                                         delivered_assets_value={"euros": "123.45"},
                                                         contribution_base=0))


@pytest.fixture(scope="module")
def compiled():
    missing = [t["name"] for t in TARGETS if not routes.vc.available(t["name"])]
    if missing:
        subprocess.run(["scripts/clerk_slot.sh", "clerk", "build", *missing], cwd=ROOT, check=True)


def check_source(row):
    assert row["sha256"] == hashlib.sha256((ROOT / row["path"]).read_bytes()).hexdigest()
    assert row["coverage_state"] == routes.export.coverage.state_of(row["path"])


def test_openapi():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    assert len(schema["paths"]) == 5
    models = schema["components"]["schemas"]
    for name in PATRIMONIO_SCHEMAS_CATALOG:
        assert models[name]["additionalProperties"] is False
        assert all(field["description"] for field in models[name]["properties"].values())
    assert "Art. 9 Ley 19/1991" in models["Patrimonio714Request"]["properties"]["assets_cents"]["description"]
    assert "Art. 20.2.a Ley 29/1987" in models["IsdRequest"]["properties"]["relationship_group"]["description"]


def test_patrimonio_714_and_itsgf(compiled):
    response = client.post("/v1/patrimonio/714/liquidar", json=dict(
        assets_cents=100_000_000, irpf_gross_tax_cents=1_000_000, irpf_general_base_cents=5_000_000))
    assert response.status_code == 200
    data = response.json()
    assert data["year"] == 2026 and data["form_year"] == 2025
    assert data["boxes"]["55"] == data["values"]["ip_tax_due_cents"] == 73_287
    assert data["values"]["itsgf_tax_due_cents"] == 0
    assert {"IpGrossTax", "ItsgfTaxDue", "ProgressiveScale"} <= {row["scope"] for row in data["trace"]}
    check_source(next(row for row in data["trace"] if row["scope"] == "ItsgfTaxDue"))


@pytest.mark.parametrize("region,extra,cents,scope", [
    ("state", {}, 3_164_085, "IsdStateTariff"),
    ("madrid", dict(source_of_funds_documented=True), 31_621, "IsdMadridTariff"),
    ("andalucia", dict(source_of_funds_documented=True, delivery_date="2026-03-04"), 31_620,
     "IsdAndaluciaDonationBonus"),
    ("galicia", {}, 1_000_000, "GaliciaIsdOrdinaryLiquidation"),
])
def test_donation(compiled, region, extra, cents, scope):
    response = client.post("/v1/isd/liquidar", json=dict(
        region=region, amount_cents=20_000_000, relationship_group="GroupII", formalized_in_public_deed=True, **extra))
    assert response.status_code == 200
    data = response.json()
    assert data["model"] == "651" and data["region"] == region
    assert data["values"]["tax_due_cents"] == cents
    check_source(next(row for row in data["trace"] if row["scope"] == scope))


@pytest.mark.parametrize("region,extra,base,due", [
    ("state", dict(completed_age=31), 18_404_313, 2_825_001),
    ("madrid", dict(reduced_taxable_base_cents=18_000_000), 18_000_000, None),
    ("andalucia", {}, 0, 0),
    ("galicia", dict(completed_age=31), 0, 0),
])
def test_inheritance(compiled, region, extra, base, due):
    response = client.post("/v1/isd/liquidar", json=dict(
        operation="inheritance", region=region, amount_cents=20_000_000, relationship_group="GroupII", **extra))
    assert response.status_code == 200
    data = response.json()
    assert data["model"] == "650" and data["region"] == region
    assert data["values"]["reduced_taxable_base_cents"] == base
    assert data["values"]["tax_due_cents"] == due
    if region == "madrid":
        assert data["gaps"] and data["values"]["tax_before_bonification_cents"] == 2_737_121
    check_source(data["trace"][0])


def test_strict_requests(compiled):
    for payload in ({"assets_cents": True}, {"assets_cents": 10, "unknown": 2}, {"assets_cents": "42"}):
        assert client.post("/v1/patrimonio/714/liquidar", json=payload).status_code == 422
    case = dict(amount_cents=100, relationship_group="GroupII", region="madrid")
    for extra in (dict(operation="inheritance"), dict(formalized_in_public_deed=True), dict(completed_age=19)):
        assert client.post("/v1/isd/liquidar", json=case | extra).status_code == 422


def test_catalog_and_filters():
    expected = {(target["name"], module) for target in TARGETS for module in target["modules"]}
    response = client.get(CATALOG)
    assert response.status_code == 200
    rows = response.json()
    assert len(rows) == len(expected)
    assert {(m["package"], m["module"]) for m in rows} == expected
    assert len({m["module"] for m in rows}) >= 725
    assert all(m["scopes"] and m["coverage_state"] for m in rows)
    assert {"lirpf_2026", "ccaa_2026", "itpajd_2026", "iivtnu_2026", "lgt_2026", "isd_2026",
            "ip_2026", "lis_2026", "iva_2026", "lgss_2026", "lsc_2026"} <= {m["package"] for m in rows}
    row = next(m for m in rows if m["module"] == CORPORATE["module"])
    check_source(row)
    query = dict(q="itpajdCORPORATEduty", package="itpajd_2026", estado=row["coverage_state"])
    assert client.get(CATALOG, params=query).json() == [row]
    assert client.get(CATALOG, params=query | {"estado": "desconocido"}).json() == []
    assert client.get(CATALOG, params=query | {"package": "ccaa_2026"}).json() == []


def test_module_details():
    data = client.get(f"{CATALOG}/itpajd_2026/{CORPORATE['module']}").json()
    signature = next(s for s in data["scopes"] if s["scope"] == CORPORATE["scope"])
    assert signature["inputs"] == dict(corporate_transaction="ItpajdCorporateTransaction",
                                       delivered_assets_value="money", contribution_base="money")
    assert signature["outputs"]["corporate_duty"] == "money"
    assert "Dissolution" in data["enumerations"]["ItpajdCorporateTransaction"]
    core = client.get(f"{CATALOG}/lirpf_2026/Fiscal_math").json()
    assert core["structures"]["ScaleBracket"]["bracket_width"] == "optional of money"
    assert client.get(f"{CATALOG}/lgt_2026/{CORPORATE['module']}").status_code == 404


def test_all_registered_signatures_match_compiler(compiled):
    for item in routes._catalog().values():
        module = routes.vc.module(item.module, item.package)
        for signature in item.scopes:
            name = signature.scope
            cls = routes._input_class(module, name)
            assert set(cls.fields) == {key + "_in" for key in signature.inputs}
            assert callable(getattr(module, routes.vc._snake(name)))
            assert getattr(module, name.replace("_", "")).fields.keys() == signature.outputs.keys()


@pytest.mark.parametrize("request_data,expected", [
    (CORPORATE, dict(corporate_duty=123, corporate_taxable_base=12_345, corporate_exemption_applies=False,
                     subject_to_corporate_duty=True)),
    (dict(package="lgt_2026", module="Lgt_enforcement_surcharges", scope="LgtEnforcementSurcharge",
          inputs=dict(mutual_assistance_debt=False, unpaid_in_voluntary_period_amount={"cents": 10_000},
                      paid_before_enforcement_notice=True, paid_before_reduced_enforcement_deadline=True)),
     dict(enforcement_surcharge_type="Executive", applicable_surcharge_percentage="1/20",
          enforcement_surcharge_amount=500)),
    (dict(package="ccaa_2026", module="Isd_andalucia_inheritance_bonus", scope="IsdAndaluciaInheritanceBonus",
          inputs=dict(current_tax_exact="100", relationship_group="GroupII", state_deductions=0)),
     dict(regional_bonus_amount=9_900, net_tax=100)),
    (dict(package="ccaa_2026", module="Isd_castilla_y_leon_common", scope="IsdCastillaYLeonBreach",
          inputs=dict(breach_date="2026-01-31")), dict(supplementary_deadline="2026-02-28")),
    (dict(package="lirpf_2026", module="Fiscal_math", scope="ProgressiveScale",
          inputs=dict(base_amount=12500, scale_brackets=[dict(bracket_floor=0, bracket_width=None,
                                                              applicable_rate="0.10")])),
     dict(scale_gross_tax=1250)),
    (dict(package="lirpf_2026", module="Fiscal_types", scope="TaxPeriod",
          inputs=dict(tax_year=2026, deceased_on="2026-04-04")),
     dict(period_start="2026-01-01", period_end="2026-04-04", accrual_date="2026-04-04")),
])
def test_execute(compiled, request_data, expected):
    response = client.post(EXECUTE, json=request_data)
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["outputs"] == expected
    detail = client.get(f"{CATALOG}/{data['package']}/{data['module']}").json()
    assert data["sha256"] == detail["sha256"]
    assert data["coverage_state"] == detail["coverage_state"]
    assert client.post(EXECUTE, json=request_data).content == response.content


def test_nested_enumeration(compiled):
    request = dict(package="ip_2026", module="Ip_taxpayer", scope="IpTaxpayerObligation", inputs=dict(
        residence_territory={"ForalRegime": {"Basque": "Alava"}}, opt_to_keep_personal_obligation=False,
        holds_assets_situated_in_spain=False, shares_spanish_real_estate_ratio=0, is_state_representative_abroad=False))
    response = client.post(EXECUTE, json=request)
    assert response.status_code == 200, response.text
    assert response.json()["outputs"]["taxes_worldwide_wealth"] is True


def test_reject_before_loading_backend(monkeypatch):
    monkeypatch.setattr(routes.vc, "ensure", lambda *_: pytest.fail("No debe cargarse el backend"))
    for override in (dict(package="os"), dict(module="__init__"), dict(module="../ip_2026"),
                     dict(package="ip_2026"), dict(scope="__getattr__"), dict(scope="ItpajdNotarialDutyIn")):
        assert client.post(EXECUTE, json=CORPORATE | override).status_code == 404
    for extra in (dict(inputs={}), dict(inputs=CORPORATE["inputs"] | {"__class__": 0}), dict(unexpected=True)):
        assert client.post(EXECUTE, json=CORPORATE | extra).status_code == 422


@pytest.mark.parametrize("changes", [
    dict(corporate_transaction="__class__"), dict(delivered_assets_value=True),
    dict(delivered_assets_value="12.34"), dict(delivered_assets_value={"euros": "0.001"}),
    dict(delivered_assets_value={"euros": "1e10000000"}), dict(delivered_assets_value=-1),
])
def test_invalid_inputs_and_catala_assertions(compiled, changes, capsys):
    payload = CORPORATE | {"inputs": CORPORATE["inputs"] | changes}
    assert client.post(EXECUTE, json=payload).status_code == 422
    assert capsys.readouterr() == ("", "")


def test_duration_codec(compiled):
    with routes._backend("ip_2026") as rt:
        value = {"years": 1, "months": 3, "days": 7}
        assert routes._output(rt, routes._convert(rt, rt.Duration, value)) == value
        with pytest.raises(ValueError):
            routes._convert(rt, rt.Duration, value | {"days": True})


def test_catalog_available_without_compiled_backend(monkeypatch):
    monkeypatch.setattr(routes.vc, "available", lambda *_: False)
    assert client.get(CATALOG, params={"package": "ip_2026"}).status_code == 200
    assert client.post(EXECUTE, json=CORPORATE).status_code == 503
    assert client.post("/v1/patrimonio/714/liquidar", json={"assets_cents": 0}).status_code == 503
