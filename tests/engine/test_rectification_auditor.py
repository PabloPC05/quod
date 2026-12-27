"""Casos sintéticos. Ninguno aporta evidencia oficial de validación."""

from dataclasses import replace
from datetime import date, timedelta

import pytest

import vertical_catala as vc
from ingest import (
    DividendOrFixedIncomeRecord, EmploymentIncomeRecord, InterestIncomeRecord, MatchedLot,
    PendingConfirmation, SourceProvenance, VerifiedFiscalDossier,
)
from rectification_auditor import HistoricalReturnInput, audit_from_dossier, audit_historical_returns
from vertical_facts import Case, Company, Person

pytestmark = pytest.mark.synthetic_non_decisional
TODAY = date(2026, 12, 1)
BIRTH = date(1990, 1, 1)
DEADLINE = date(2027, 6, 30)
SOURCE = SourceProvenance("0" * 64, "sintetico.csv", 1, "datos sintéticos")


def entry(year=2022, region="GA", declared=600_000, **kwargs):
    facts = kwargs.pop("case", {"birth_date": BIRTH, "gross_employment_cents": 3_000_000})
    return HistoricalReturnInput(year, region, declared, facts, **kwargs)


def review(item, today=TODAY):
    return audit_historical_returns([item], as_of_date=today).findings[0]


@pytest.mark.parametrize("year,ga,md,state", [
    (2022, 537_765, 517_618, "validado_aeat"),
    (2023, 537_765, 514_012, "auditado"),
    (2024, 537_765, 514_012, "validado_aeat"),
    (2025, 537_765, 514_012, "auditado"),
])
@pytest.mark.parametrize("region", ["GA", "MD"])
def test_real_annual_chain_and_coverage(year, ga, md, state, region):
    quota = ga if region == "GA" else md
    finding = review(entry(year, region, quota + 1))
    assert finding.action == "rectificacion_art_120_3"
    assert finding.recomputed_quota_cents == quota
    assert finding.delta_cents == -1
    assert finding.recoverable_amount_cents == 1
    assert finding.surcharge_cents == finding.late_interest_cents == 0
    assert finding.provenance_state == state
    if year == 2025:
        assert any("validado_aeat" in note and "_scale" in note for note in finding.reasons)
        assert any("auditado" in note and "modelo100" in note for note in finding.reasons)


def test_prescribed_needs_no_irpf_chain_or_fabricated_quota():
    result = review(entry(2020, case={}))
    assert result.prescribed and result.action == "prescrito"
    assert result.prescription_deadline == date(2025, 6, 30)
    assert result.recomputed_quota_cents is result.delta_cents is None
    assert result.recoverable_amount_cents == 0
    assert result.provenance_state == "no_evaluado"


def test_interruption_in_extended_period_and_on_last_day():
    acts = (date(2029, 2, 3), date(2027, 6, 30), date(2022, 1, 1), date(2031, 1, 1))
    finding = review(entry(interruption_dates=acts), date(2030, 1, 1))
    assert finding.prescription_deadline == date(2033, 2, 3)
    assert not finding.prescribed
    assert finding.recoverable_amount_cents == 62_235
    assert finding.action == "rectificacion_art_120_3"


@pytest.mark.parametrize("remaining,urgent,expired", [
    (180, (), False), (179, (2022,), False), (0, (2022,), False), (-1, (), True),
])
def test_expiry_and_urgency_boundaries(remaining, urgent, expired):
    item = entry(interruption_dates=(date(2027, 7, 1),))
    report = audit_historical_returns([item], as_of_date=DEADLINE - timedelta(days=remaining))
    assert report.urgent_deadlines == urgent
    assert report.findings[0].prescribed is expired
    assert report.findings[0].days_remaining == max(0, remaining)


def test_actual_2023_filing_deadline_can_override_default():
    report = audit_historical_returns([entry(2023)], as_of_date=TODAY)
    assert any("01/07/2024" in w for w in report.warnings)
    finding = review(entry(2023, filing_deadline=date(2024, 7, 1)))
    assert finding.prescription_deadline == date(2028, 7, 1)


@pytest.mark.parametrize("day,surcharge,interest", [
    (date(2025, 6, 30), 0, 0), (date(2025, 7, 1), 1_000, 0),
    (date(2026, 6, 30), 13_000, 0), (date(2026, 7, 1), 15_000, 11),
    (date(2026, 7, 30), 15_000, 334),
])
def test_article_27_and_first_interest_day(day, surcharge, interest, monkeypatch):
    scopes = []
    run = vc.run

    def trace(module, scope, package, **inputs):
        scopes.append(scope)
        return run(module, scope, package, **inputs)

    monkeypatch.setattr(vc, "run", trace)
    report = audit_historical_returns([entry(2024, declared=437_765)], as_of_date=day)
    finding = report.findings[0]
    assert finding.action == "complementaria_art_27"
    assert finding.delta_cents == 100_000 and finding.recoverable_amount_cents == 0
    assert (finding.surcharge_cents, finding.late_interest_cents) == (surcharge, interest)
    assert report.total_additional_payable_cents == 100_000 + surcharge + interest
    assert "LgtPrescriptionPeriod" in scopes and "LgtPrescriptionStartDate" in scopes
    if surcharge:
        assert "LgtLateFilingSurcharge" in scopes
    if interest:
        assert "LgtDefaultInterestAmount" in scopes


def test_signed_differentials_totals_and_no_change():
    report = audit_historical_returns([
        entry(2020), entry(2022, declared=-62_235, withholdings_cents=600_000),
        entry(2024, declared=437_765), entry(2025, "MA", -85_900, withholdings_cents=600_000),
    ], as_of_date=date(2026, 7, 1))
    assert [f.action for f in report.findings] == [
        "prescrito", "sin_diferencia", "complementaria_art_27", "rectificacion_art_120_3",
    ]
    assert report.total_recoverable_cents == 88
    assert report.total_additional_payable_cents == 115_011


def test_case_age_at_accrual_and_joint_comparison_stays_separate():
    person = Person("a", BIRTH, "MD", "sintética", 2025)
    spouse = Case(2025, date(2025, 12, 31), replace(person, id="b"), Company("x", True, "comun", None))
    primary = replace(spouse, person=person, movable_capital_income_cents=3_000_000)
    separate = review(entry(2025, "MD", case=primary))
    couple = replace(primary, spouse_case=spouse)
    finding = review(entry(2025, "MD", case=couple))
    joint = review(entry(2025, "MD", case=couple, filing_mode_declared="conjunta"))
    assert finding.recoverable_amount_cents == separate.recoverable_amount_cents
    assert finding.alternative_joint_savings_cents == separate.recomputed_quota_cents - joint.recomputed_quota_cents
    assert finding.alternative_joint_savings_cents > 0
    older = replace(primary, person=replace(person, birth_date=date(1950, 12, 31)))
    aged = review(entry(2025, "MD", case=older))
    assert aged.recomputed_quota_cents < separate.recomputed_quota_cents
    assert any("75 años" in reason for reason in aged.reasons)


def test_dossier_filters_year_and_uses_verified_amounts_and_withholdings_once():
    dossier = VerifiedFiscalDossier(records=(
        EmploymentIncomeRecord(provenance=SOURCE, gross_cents=3_000_000, withholding_cents=500_000),
        InterestIncomeRecord(provenance=SOURCE, gross_cents=100_000, withholding_cents=19_000,
                             event_date="2024-12-29", holders_count=2),
        InterestIncomeRecord(provenance=SOURCE, gross_cents=250_000, event_date="2023-12-29"),
    ), pending_confirmations=(PendingConfirmation("confirmar_origen", "Pendiente"),))
    report = audit_from_dossier(2024, "GA", 50_000, dossier, as_of_date=TODAY, birth_date=BIRTH)
    assert report.findings[0].recomputed_quota_cents == 37_765
    assert report.total_recoverable_cents == 12_235
    assert "confirmar_origen" in report.warnings
    assert any("Cotitularidad" in note for note in report.warnings)


def test_dossier_2025_uses_annual_wash_sale_and_loss_scopes():
    lot = MatchedLot("XX0000000000", "1", "2024-03-01", "2025-02-01", 100_000, 60_000)
    dividend = DividendOrFixedIncomeRecord(provenance=SOURCE, gross_cents=2_001_000, custody_expenses_cents=1_000)
    dossier = VerifiedFiscalDossier(records=(dividend,), lots=(lot,))

    def audit(lot):
        return audit_from_dossier(2025, "GA", 500_000, replace(dossier, lots=(lot,)),
                                  as_of_date=TODAY, birth_date=BIRTH).findings[0]

    loss = audit(lot)
    deferred = audit(replace(lot, repurchase_date="2025-02-02"))
    assert loss.recomputed_quota_cents == review(entry(2025, case={
        "savings_income_cents": 1_960_000, "birth_date": BIRTH,
    })).recomputed_quota_cents
    assert loss.recomputed_quota_cents < deferred.recomputed_quota_cents
    assert any("recompra" in reason for reason in deferred.reasons)
    with pytest.raises(ValueError, match="solo 2025"):
        audit_from_dossier(2024, "GA", 500_000, dossier, as_of_date=TODAY)


@pytest.mark.parametrize("case", [{"region": "MD"}, {"gross_employment_cents": 1.5},
                                  {"exercise": 2024}, {"unrouted_cents": 10}])
def test_invalid_or_unrouted_facts_fail_closed(case):
    with pytest.raises((TypeError, ValueError)):
        review(entry(case=case))


def test_open_year_without_a_chain_cannot_be_substituted():
    with pytest.raises(ValueError, match="sin cadena"):
        review(entry(2020, interruption_dates=(date(2024, 3, 1),)))
    with pytest.raises(ValueError, match="sin cadena"):
        review(entry(2022, "AN"))


@pytest.mark.parametrize("region", ["GA", "MD"])
def test_disability_and_deductions_use_annual_settlement(region):
    facts = {"birth_date": BIRTH, "savings_income_cents": 3_000_000}
    base = review(entry(2025, region, case=facts))
    disabled = review(entry(2025, region, case={**facts, "disability_level": "Between33And65"}))
    assert disabled.recomputed_quota_cents < base.recomputed_quota_cents
    assert any("discapacidad" in reason for reason in disabled.reasons)
    work = {"birth_date": BIRTH, "gross_employment_cents": 3_000_000}
    before = review(entry(2025, region, case=work))
    after = review(entry(2025, region, case={
        **work, "donations_to_foundations_cents": 100_000, "regional_deductions_cents": [10_000],
    }))
    assert before.recomputed_quota_cents - after.recomputed_quota_cents == 20_000
    assert any("donativos" in reason for reason in after.reasons)
    assert any("autonómicas" in reason for reason in after.reasons)


def test_disability_recomputes_active_worker_expenses_and_minimum():
    facts = {"birth_date": BIRTH, "gross_employment_cents": 3_000_000}
    base = review(entry(2025, case=facts))
    result = review(entry(2025, case={**facts, "disability_level": "AtLeast65"}))
    assert 0 < result.recomputed_quota_cents < base.recomputed_quota_cents
    assert any("trabajador activo" in reason for reason in result.reasons)


def test_empty_dossier_is_not_a_zero_quota():
    with pytest.raises(ValueError, match="rentas verificadas"):
        audit_from_dossier(2025, "MD", 500_000, VerifiedFiscalDossier(), as_of_date=TODAY)
