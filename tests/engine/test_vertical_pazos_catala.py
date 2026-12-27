"""Integración sintética de Pazos con los módulos compilados, sin evidencia oficial."""

import json
from dataclasses import replace
from datetime import date

import pytest

from scripts.tests import schema_lite

import vertical_catala as vc
import vertical_coverage as coverage
import vertical_facts as facts
import vertical_joint_smoke as smoke
import vertical_pazos as pazos
import vertical_report as reports
import vertical_scenarios as scenarios
import vertical_total_burden as gate
from vertical_states import State

SCHEMA = json.loads((vc.REPO_ROOT / "engine/schema/vertical_route_report.schema.json").read_text())

pytestmark = [
    pytest.mark.synthetic_non_decisional,
    pytest.mark.skipif(not vc.available(), reason="requiere clerk build"),
]


def checked(case):
    report = reports.build(case)
    assert reports.validate(report).errors == []
    payload = json.loads(json.dumps(report.as_json()))
    assert schema_lite.validate(payload, SCHEMA) == []
    assert reports.payload_trust_errors(payload) == []
    assert not report.ordering.allowed
    assert report.total_cents() is None
    assert not gate.recommendation_ready(report)
    assert not report.trust_budget().fully_validated_aeat
    return report


def term(report, tax):
    return next(t for t in report.terms if t.tax == tax and t.exercise == 2026)


def test_is_y_donacion_conservan_la_procedencia_de_cada_adaptador():
    alt = smoke.gift_alternative()
    case = replace(alt.case, company_tax_facts=alt.company,
                   gift=facts.GiftIntent(True, 4_000_000, 1, 70), gift_tax_facts=alt.gift)
    report = checked(case)
    company, gift = term(report, "impuesto_sociedades"), term(report, "isd")
    assert company.amount_cents == 3_375_000
    assert gift.amount_cents == 200_000
    assert scenarios.find(report.scenarios, "S5").signature.cash == (("socio_a", 2026, 4_000_000),)
    for t in company, gift:
        assert t.state is State.DETERMINED
        assert not gate.golden_cases_for(t)
        assert any(t.tax in b and "validado_aeat" in b for b in gate.gate_report(report))
        for item in t.evidence:
            if item.kind == "catala":
                assert item.coverage_state == coverage.state_of(item.module)
                assert item.module_sha256
    assert {e.coverage_state for e in company.evidence if e.kind == "catala"} == {"auditado", "pendiente"}
    assert {e.coverage_state for e in gift.evidence if e.kind == "catala"} == {"pendiente"}


def test_el_puerto_gallego_no_se_invoca_sin_acto_separable(monkeypatch):
    alt = smoke.gift_alternative()
    case = replace(alt.case, gift=facts.GiftIntent(False, 4_000_000, 1, 70), gift_tax_facts=alt.gift)
    monkeypatch.setattr("vertical_ports._galicia_ordinary_liquidation", lambda _: pytest.fail("ISD indebido"))
    assert term(checked(case), "isd").state is State.NOT_APPLICABLE
    case = replace(case, gift=replace(case.gift, separable_from_business=True))
    assert term(checked(replace(case, paid_work_under_sale_or_gift_label=True)), "isd").state is State.NOT_APPLICABLE
    assert term(checked(replace(case, gift=replace(case.gift, amount_cents=1))), "isd").state is State.UNAVAILABLE


def regularisation(**updates):
    return replace(pazos.RegularisationFacts(
        filing_deadline_date=date(2025, 6, 30), presentation_date=date(2026, 7, 30),
        amount_to_be_paid_cents=3_650_000, complete_months_of_delay=13,
        prior_administrative_requirement=False, paid_or_requested_deferral_at_presentation=True,
        surcharge_waiver_applies=False, surcharge_paid_within_voluntary_period=False,
        tax_debt_paid_within_voluntary_period=True, instalment_granted_with_guarantee=False,
        applicable_interest_rate="0.04",
    ), **updates)


@pytest.mark.parametrize("updates,recargo,interes", [
    ({}, 547_500, 12_000),
    ({"surcharge_paid_within_voluntary_period": True}, 410_625, 12_000),
    ({"presentation_date": date(2026, 6, 30), "complete_months_of_delay": 12,
      "applicable_interest_rate": None}, 474_500, 0),
    ({"presentation_date": date(2026, 7, 1), "complete_months_of_delay": 12}, 547_500, 400),
])
def test_s6_recargo_e_interes_al_centimo(synthetic_case, updates, recargo, interes):
    report = checked(replace(synthetic_case, paid_work_under_sale_or_gift_label=True,
                             regularisation=regularisation(**updates)))
    assert [s.id for s in report.scenarios if s.admissible] == ["S6"]
    s6 = scenarios.find(report.scenarios, "S6")
    assert s6.accessories.amount_cents == recargo + interes
    assert {d.name: d.amount_cents for d in s6.accessories.determinations} == {
        "reduced_surcharge_amount": recargo, "default_interest_amount": interes,
    }
    assert {e.coverage_state for e in s6.evidence} == {"auditado"}
    conditions = report.as_json()["scenarios"][5]["conditions"]
    assert any("default_interest_amount" in line and f"{interes} céntimos" in line for line in conditions)
    assert all(t.tax != "regularizacion" for t in report.terms)


@pytest.mark.parametrize("data", [None, regularisation(applicable_interest_rate=None),
                                  regularisation(prior_administrative_requirement=True),
                                  regularisation(prior_administrative_requirement=None)])
def test_s6_no_presume_coste_cero(synthetic_case, data):
    case = replace(synthetic_case, paid_work_under_sale_or_gift_label=True, regularisation=data)
    result = scenarios.find(scenarios.catalog(case), "S6").accessories
    assert result.state is State.UNAVAILABLE and result.amount_cents is None


def test_reta_dos_ejecuciones_con_tablas_2026_y_sin_doble_computo(synthetic_case):
    admin = replace(synthetic_case.compensation, contract_kind="administrador", social_security_cents=0,
                    gross_cents=2_400_000)
    reta = pazos.CorporateRetaFacts("0.25", True, False, False, False, 0, 2_400_000, 100_000)
    case = replace(synthetic_case, compensation=admin, corporate_reta=reta)
    result = term(checked(case), "cotizaciones_ss")
    assert result.state is State.DETERMINED
    assert {e.coverage_state for e in result.evidence} == {"auditado"}
    assert [e.value_cents for e in result.evidence if e.output == "monthly_quota"] == [38_088, 50_441]
    assert result.amount_cents == (50_441 - 38_088) * 12
    for other in (replace(case, corporate_reta=replace(reta, capital_share="0.24")),
                  replace(case, compensation=replace(admin, social_security_cents=100))):
        assert term(checked(other), "cotizaciones_ss").state is State.UNAVAILABLE


def test_s7_dividendo_y_limite_de_reparto(synthetic_case):
    dividend = pazos.DividendFacts(1_000_000, "0.25", 2_000_000, 0, 60_000, 2_300_000,
                                   300_000, 0, 0, 0, 250)
    case = replace(synthetic_case, corporate_action=dividend)
    s7 = scenarios.find(checked(case).scenarios, "S7")
    assert s7.admissible
    assert s7.signature.cash == (("socio_a", 2026, 250_000), ("sociedad_x", 2026, -1_000_000))
    assert {e.coverage_state for e in s7.evidence} == {"auditado"}
    blocked = replace(case, corporate_action=replace(dividend, research_and_development_assets_cents=1))
    denied = scenarios.find(scenarios.catalog(blocked), "S7")
    assert not denied.admissible and not denied.signature.cash
    cover = scenarios.find(scenarios.catalog(replace(case, paid_work_under_sale_or_gift_label=True)), "S7")
    assert not cover.admissible and not cover.evidence


@pytest.mark.parametrize("liquidity", [True, False])
def test_s7_dividendo_a_cuenta(synthetic_case, liquidity):
    action = pazos.InterimDividendFacts(100_000, "1", 200_000, 0, 0, 50_000, True, liquidity, 30)
    s7 = scenarios.find(checked(replace(synthetic_case, corporate_action=action)).scenarios, "S7")
    assert s7.admissible is liquidity
    assert bool(s7.signature.cash) is liquidity
    assert [e.scope for e in s7.evidence[:2]] == ["LscInterimDividendMaximum", "LscInterimDividendRequirement"]


@pytest.mark.parametrize("authorised", [True, False])
def test_s7_autocartera_sl(synthetic_case, authorised):
    action = pazos.OwnSharesFacts("AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves",
                                  authorised, True, True, 400_000, 900)
    s7 = scenarios.find(checked(replace(synthetic_case, corporate_action=action)).scenarios, "S7")
    assert s7.admissible is authorised
    assert s7.evidence[0].scope == "LscLimitedLiabilityOwnSharesAcquisition"
    assert s7.signature.total_by_actor() == ({"socio_a": 400_000, "sociedad_x": -400_000} if authorised else {})


def test_s7_reduccion_no_inventa_restitucion(synthetic_case):
    action = pazos.CapitalReductionFacts(True, 9_000_000, 5_000_000, True, 4_000_000, 800_000)
    s7 = scenarios.find(checked(replace(synthetic_case, corporate_action=action)).scenarios, "S7")
    assert not s7.admissible and not s7.signature.cash
    assert {e.output for e in s7.evidence} == {"mandatory_capital_reduction_due", "legal_reserve_condition_met"}
    assert all(e.coverage_state == "auditado" and "True" in e.detail for e in s7.evidence)


def test_s7_sin_hechos_completos_no_inventa_caja(synthetic_case):
    action = pazos.OwnSharesFacts("CapitalReductionAgreementExecution", False, False, False, None, 900)
    s7 = scenarios.find(scenarios.catalog(replace(synthetic_case, corporate_action=action)), "S7")
    assert not s7.admissible and not s7.signature.cash and not s7.evidence
    assert "price_cents" in s7.rejection[0]


def test_s6_y_s7_sin_backend(monkeypatch, synthetic_case):
    monkeypatch.setattr(vc, "available", lambda package: False)
    case = replace(synthetic_case, regularisation=regularisation(), paid_work_under_sale_or_gift_label=True)
    s6 = scenarios.find(scenarios.catalog(case), "S6")
    assert s6.accessories.state is State.UNAVAILABLE and s6.accessories.amount_cents is None
    action = pazos.OwnSharesFacts("CapitalReductionAgreementExecution", False, False, False, 400_000, 900)
    s7 = scenarios.find(scenarios.catalog(replace(synthetic_case, corporate_action=action)), "S7")
    assert not s7.admissible and not s7.signature.cash
    assert "clerk build" in s7.rejection[0]
