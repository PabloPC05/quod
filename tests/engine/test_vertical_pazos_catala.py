"""Integración sintética de Pazos con los módulos compilados, sin evidencia oficial."""

import json
from dataclasses import replace
from datetime import date
from decimal import Decimal

import pytest

from scripts.tests import schema_lite

import vertical_catala as vc
import vertical_coverage as coverage
import vertical_facts as facts
import vertical_joint_smoke as smoke
import vertical_irpf as irpf
import vertical_pazos as pazos
import vertical_ports as ports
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
    assert {e.reference.split(".")[0]: e.coverage_state for e in company.evidence if e.kind == "catala"} == {
        "Lis_taxable_base": "validado_aeat",
        "Lis_tax_rate": "validado_aeat",
        "Lis_gross_tax": "auditado",
        "Lis_net_tax": "auditado",
    }
    assert {e.coverage_state for e in gift.evidence if e.kind == "catala"} == {"auditado"}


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


def company_result(payments, **changes):
    alt = smoke.gift_alternative()
    company = replace(alt.company, payments_on_account=payments, **changes)
    return ports.CatalaCompanyTaxPort(company).company_tax(ports.PortRequest(alt.case.company.id, 2026))


def test_is_pagos_sobre_cuota_previa_y_retenciones_sin_doble_computo():
    prior = ports.PriorPeriodInstalment(180_000, 1_200_000, 150_000, 50_000)
    payments = ports.CompanyPayments(30_000, 600_000_000, False, False, (prior, prior, prior))
    result = company_result(payments)
    amounts = {d.name: d for d in result.determinations}
    assert amounts["impuesto_sociedades.cuota_liquida"].amount_cents == result.amount_cents == 3_375_000
    balance = amounts["impuesto_sociedades.cuota_diferencial"]
    assert balance.amount_cents == 2_805_000
    assert not result.blocked_by
    proof = [e for e in balance.evidence if e.scope == "LisPriorPeriodInstalmentPayment"]
    assert [e.value_cents for e in proof] == [180_000] * 3
    assert all(e.module_sha256 and e.coverage_state == "validado_aeat" for e in proof)
    alt = smoke.gift_alternative()
    report = checked(replace(alt.case, company_tax_facts=replace(alt.company, payments_on_account=payments)))
    assert report.subtotal_cents(actor=alt.case.company.id) == 3_375_000
    assert [(f.amount_cents, f.counted_in_burden) for f in report.flows if f.concept == "pago_a_cuenta"] == [
        (570_000, False)
    ]
    assert balance.evidence[-1] in term(report, "impuesto_sociedades").evidence


@pytest.mark.parametrize("turnover,option", [(600_000_000, True), (600_000_001, False)])
def test_is_modalidad_del_periodo_descuenta_los_pagos_anteriores(turnover, option):
    # Modelo 202, clave 17 (ADR 011 §8.1). Con el 25 % se aplican 17 puntos.
    # En euros, 7.000 × 17 % − 10 = 1.180 y 14.000 × 17 % − 30 − 1.180 = 1.170.
    payments = ports.CompanyPayments(3_200_000, turnover, False, option, (
        ports.PeriodInstalment(118_000, 700_000, 0, 1_000),
        ports.PeriodInstalment(117_000, 1_400_000, 0, 3_000),
    ))
    result = company_result(payments)
    assert [e.value_cents for e in result.evidence if e.scope == "LisPeriodInstalmentPayment"] == [118_000, 117_000]
    balance = result.determinations[-1]
    assert balance.name == "impuesto_sociedades.cuota_diferencial"
    assert balance.amount_cents == -60_000

    # Los pagos calculados con 125/7 puntos sin truncar deben rechazarse.
    with pytest.raises(ports.PortIncoherent, match="W4-IS-08"):
        company_result(replace(payments, instalments=(
            ports.PeriodInstalment(124_000, 700_000, 0, 1_000),
            ports.PeriodInstalment(123_000, 1_400_000, 0, 3_000),
        )))


def test_is_ausencia_de_pagos_declarada_y_hechos_desconocidos():
    payments = ports.CompanyPayments(10_000, 0, False, False, ())
    assert company_result(payments).determinations[-1].amount_cents == 3_365_000
    for missing in (None, replace(payments, withholdings_and_payments_on_account_cents=None),
                    replace(payments, period_instalment_option_exercised=None), replace(payments, instalments=None)):
        result = company_result(missing)
        assert result.amount_cents == 3_375_000
        assert "cuota_diferencial_is" in result.blocked_by
        assert result.determinations[-1].name == "impuesto_sociedades.cuota_liquida"
    result = company_result(payments, net_tax_adjustments_certified_nil=None)
    assert result.state is State.UNAVAILABLE
    assert result.determinations[-1].name == "impuesto_sociedades.cuota_integra"


@pytest.mark.parametrize("paid", [119_001, 125_001])
def test_is_no_acredita_pagos_discordantes_ni_aplica_tipo_testigo(paid):
    payments = ports.CompanyPayments(0, 120_000_000, False, True, (
        ports.PeriodInstalment(paid, 700_000, 0, 0),
    ))
    with pytest.raises(ports.PortIncoherent, match="W4-IS-08"):
        company_result(payments)
    with pytest.raises(ports.PortIncoherent, match="modalidad"):
        company_result(replace(payments, period_instalment_option_exercised=False))
    result = company_result(payments, net_turnover_previous_period_cents=90_000_000)
    assert "W4-IS-08" in result.blocked_by and "tipo único" in result.reason
    assert result.determinations[-1].name == "impuesto_sociedades.cuota_liquida"


def deferred_case(case, **changes):
    alt = smoke.gift_alternative()
    # La ganancia fiscal de 49.800 procede del mínimo del art. 37.1.b), no del precio de 40.000.
    return replace(replace(case, deferred_price_election=True, company=alt.case.company,
                           company_tax_facts=alt.company,
                           deferred_gain_schedule_cents=((2026, 2_490_000), (2027, 2_490_000))), **changes)


def test_s3_liquida_cada_ejercicio_y_solo_repite_la_venta(synthetic_case):
    case = deferred_case(synthetic_case)
    report = checked(case)
    for year, expected in ((2026, [220_946, 218_675]), (2027, [202_725, 200_454])):
        terms = [t for t in report.terms_of(exercise=year) if t.tax.startswith("irpf_")]
        assert [t.amount_cents for t in terms] == expected
        for t in terms:
            assert t.state is State.DETERMINED
            assert any(e.scope == "TemporalImputation" and e.coverage_state == "auditado" for e in t.evidence)
            assert any(e.scope == "CapitalGainOrLoss" and e.value_cents == 4_980_000 for e in t.evidence)
            assert any(e.kind == "hecho" and e.value_cents == 2_490_000 for e in t.evidence)
    assert [(f.exercise, f.amount_cents) for f in report.flows] == [(2026, 180_000)]
    assert len(report.terms_of(exercise=2027)) == len(reports.PERSON_TAXES)
    assert report.subtotal_cents(exercise=2027) == 403_179
    assert report.total_cents(exercise=2027) is None
    assert any("2027" in n and "2026" in n for n in report.notes)
    assert report.comparisons[1].van is None
    assert any("G-09" in reason for reason in report.comparisons[1].reasons)


def test_s3_agrupa_vencimientos_y_descuenta_hasta_el_tercer_ejercicio(synthetic_case):
    plan = replace(synthetic_case.collections, instalments=(
        (date(2026, 6, 30), 1_000_000), (date(2026, 7, 1), 1_000_000),
        (date(2027, 12, 31), 1_000_000), (date(2028, 1, 1), 1_000_000),
    ))
    case = deferred_case(synthetic_case, collections=plan, discount_rate=Decimal("0.1"),
                         deferred_gain_schedule_cents=((2026, 2_490_000), (2027, 1_245_000), (2028, 1_245_000)))
    report = checked(case)
    assert report.exercises() == (2026, 2027, 2028)
    for year in (2027, 2028):
        assert len([t for t in report.terms_of(exercise=year) if t.state is State.DETERMINED]) == 2
    van = report.comparisons[1].van
    assert van.candidate_cents == round(
        2_000_000 - 403_179 - 3_375_000
        + (1_000_000 - report.subtotal_cents(exercise=2027)) / Decimal("1.1")
        + (1_000_000 - report.subtotal_cents(exercise=2028)) / Decimal("1.21")
    )


@pytest.mark.parametrize("schedule", [
    (), ((2026, 4_980_000),), ((2026, 2_490_000), (2027, 2_490_001)),
    ((2026, 2_490_001), (2027, 2_489_999)), ((2026, 2_490_000), (2028, 2_490_000)),
    ((2026, 0), (2026, 2_490_000), (2027, 2_490_000)),
])
def test_s3_rechaza_repartos_que_no_concilian(synthetic_case, schedule):
    case = deferred_case(synthetic_case, deferred_gain_schedule_cents=schedule, discount_rate=0.05)
    report = checked(case)
    assert all(t.state is State.UNAVAILABLE for t in report.terms if t.tax.startswith("irpf_"))
    assert report.comparisons[1].van is None


def test_s3_un_ano_exacto_no_activa_la_opcion(synthetic_case):
    plan = replace(synthetic_case.collections, instalments=(
        (date(2026, 6, 30), 2_000_000), (date(2027, 6, 30), 2_000_000),
    ))
    with pytest.raises(irpf.FactsIncomplete, match="G-04"):
        irpf.assess(deferred_case(synthetic_case, collections=plan))


@pytest.mark.parametrize("rate,expected", [(Decimal("0.05"), -257_397), (0.05, -257_397), (0.0, -181_358)])
def test_s1_s3_van_anual_sin_retribucion_ni_orden_global(synthetic_case, rate, expected):
    report = checked(deferred_case(synthetic_case, discount_rate=rate))
    comparison = report.comparisons[1]
    assert comparison.equivalent and comparison.timing_differences and not comparison.reasons
    assert comparison.van.baseline_cents == 4_000_000 - 464_175 - 461_904 - 3_375_000
    assert comparison.van.candidate_cents == expected
    assert comparison.van.delta_cents == expected + 301_079
    assert comparison.van.as_json() in report.as_json()["comparisons"][1]["points"]
    assert reports.ordering_for((), [comparison]).allowed


@pytest.mark.parametrize("changes", [
    {"company_tax_facts": None}, {"deferred_gain_schedule_cents": None},
    {"deferred_price_election": None}, {"paid_work_under_sale_or_gift_label": True},
])
def test_s1_s3_con_tipo_pero_sin_todos_los_hechos(synthetic_case, changes):
    report = checked(deferred_case(synthetic_case, discount_rate=0.05, **changes))
    comparison = report.comparisons[1]
    assert comparison.van is None and comparison.reasons
    assert not reports.ordering_for((), [comparison]).allowed


@pytest.mark.parametrize("rate", [-1.0, -1.5, float("inf"), Decimal("NaN")])
def test_van_rechaza_tipo_fuera_de_dominio(synthetic_case, rate):
    with pytest.raises(ValueError, match="discount_rate"):
        replace(synthetic_case, discount_rate=rate)


def test_s3_descarta_opcion_y_descuenta_solo_los_cobros(synthetic_case):
    case = deferred_case(synthetic_case, deferred_price_election=False, deferred_gain_schedule_cents=None,
                         discount_rate=Decimal("0.25"))
    report = checked(case)
    assert report.exercises() == (2026,)
    comparison = report.comparisons[1]
    assert not comparison.reasons
    assert comparison.van.delta_cents == -400_000
    assert all(p.delta_cents == 0 for p in comparison.points if p.tax != "van")


def test_s3_sin_cuota_autonomica_futura_bloquea_van(synthetic_case):
    def partial(case):
        assessment = irpf.assess(case)
        if case.exercise == 2027 and case.transmission is not None:
            return replace(assessment, terms=assessment.terms[:1])
        return assessment

    report = reports.build(deferred_case(synthetic_case, discount_rate=0.05), assess=partial)
    assert reports.validate(report).ok
    assert not report.ordering.allowed
    assert report.comparisons[1].van is None
    assert any("G-09" in reason for reason in report.comparisons[1].reasons)
    regional = next(t for t in report.terms_of(exercise=2027) if t.tax == "irpf_autonomico")
    assert regional.state is State.UNAVAILABLE
