"""Escenarios sintéticos. Se ejecutan las cuotas Catala, sin dobles ni oráculos oficiales."""
from dataclasses import replace
from datetime import date

import pytest

import irpf_ccaa
import tax_optimizer as opt
import vertical_catala as vc
import vertical_coverage as coverage
import vertical_irpf as irpf
import vertical_patrimonio_isd as ip
import vertical_ports as ports
from vertical_facts import Case, Company, Compensation, Person, ShareTransmission
from vertical_socios_sl import SocioSLCase

pytestmark = pytest.mark.synthetic_non_decisional

END = date(2026, 12, 31)


def profile(code="GA", wages=3_500_000, savings=700_000):
    person = Person("socio", date(1960, 7, 1), code, "sintético", 2026)
    company = Company("empresa", True, "comun", 250_000_000)
    return Case(2026, END, person, company, movable_capital_income_cents=savings,
                compensation=Compensation("laboral", "servicios", False, True, END, END, END,
                                          wages, 0, 0) if wages else None)


def mix(code="GA", **changes):
    company = SocioSLCase(
        profile(code), annual_profit_before_salary_cents=10_000_000, share_capital_cents=300_000,
        legal_reserve_balance_cents=60_000, net_assets_cents=30_000_000, prior_year_losses_cents=0,
        freely_disposable_reserves_cents=0, research_and_development_assets_cents=0,
        participation_share="1", effective_control_family_holds_half=False,
        effective_control_presumptions_rebutted=False, effective_control_admin_proves=False,
        is_director=True, remuneration_system_set_in_bylaws=True,
        annual_director_remuneration_maximum_cents=8_000_000,
        net_turnover_previous_period_cents=250_000_000, entity_meets_article_101=True,
        reta_group7_minimum_base_cents=142_440)
    return replace(opt.SalaryPlan(company, 5_000_001, 2_000_000), **changes)


def sale(**changes):
    transfer = ShareTransmission(10, 100, date(2016, 7, 1), 1_000_000, 100, 300,
                                 date(2026, 6, 30), 10_000_003, 200, 12_000_000, 3_000_000, True)
    return opt.TransmissionPlan(profile(), replace(transfer, **changes))


def shield(**changes):
    portfolio = ip.WealthCase(
        assets_cents=100_000_000, shares_value_cents=90_000_000, shareholding_stake="0.05",
        shareholding_taxpayer_directs=True, shareholding_director_remuneration_cents=200_001,
        shareholding_personal_work_income_cents=400_000,
        shareholding_entity_net_equity_cents=100_000_000,
        shareholding_business_assets_net_debts_cents=100_000_000)
    return opt.WealthPlan(profile(wages=400_000, savings=0), replace(portfolio, **changes), (0, 5_000_000))


def galicia(**changes):
    return replace(opt.GaliciaPlan(
        profile(), END, 50_000_000, 10_000_000, 0, wealth_exemption_accredited=True,
        director_ceases_immediately=True, donee_keeps_exemption_ten_years=True,
        galician_civil_law_applicable=True), **changes)


def reserves(**changes):
    company = ports.CompanyTaxFacts(
        accounting_result_cents=10_000_000, net_turnover_previous_period_cents=250_000_000,
        adjustments_certified_complete=True, reversal_of_non_deductible_expense_applies=False,
        prior_period_loss_offset_cents=0, loss_offset_limit_certified=True,
        entity_meets_article_101=True, entity_is_newly_created=False,
        positive_base_period_ordinal_as_new_entity=0, entity_is_asset_holding=False,
        tax_period_start_date=date(2026, 1, 1), tax_period_end_date=END,
        entity_applies_article_105=False, net_tax_adjustments_certified_nil=True,
        entity_subject_to_article_30_bis=False)
    return opt.ReservePlan(replace(company, **changes), 1_000_000, 900_000)


@pytest.mark.parametrize("code", irpf_ccaa.supported_residences())
def test_mix_matches_real_state_and_regional_chain(code):
    plan = mix(code, total_cents=500_000)
    result = opt.optimize_salary_dividend_mix(plan)
    base = plan.company.irpf_case
    before = irpf.assess(base)
    after = irpf.assess(replace(base, movable_capital_income_cents=1_200_000))
    dividend, salary = result.s2.curve
    assert dividend.irpf_delta_cents == sum(
        after.value(k) - before.value(k) for k in ("state_net_tax_liability", "regional_net_tax_liability"))
    assert dividend.company_tax_savings_cents == 0
    assert salary.company_tax_savings_cents == 115_000
    assert salary.reta_delta_cents == 0
    assert result.provenance.level == "auditado"


@pytest.mark.parametrize("turnover,small,saving", [
    (90_000_000, True, 1_240_000), (250_000_000, True, 1_380_000),
    (1_500_000_000, False, 1_500_000)])
def test_exact_grid_and_tax_regimes(turnover, small, saving):
    plan = mix(total_cents=6_000_000, step_cents=2_500_000)
    company = replace(plan.company, net_turnover_previous_period_cents=turnover, entity_meets_article_101=small)
    result = opt.optimize_salary_dividend_mix(replace(plan, company=company))
    for scenario in (result.s2, result.s4):
        rows = scenario.curve
        assert [p.salary_cents for p in rows] == [0, 2_500_000, 5_000_000, 6_000_000]
        assert all(p.salary_cents + p.dividend_cents == plan.total_cents for p in rows)
        assert rows[-1].company_tax_savings_cents == saving
        cost = [p.net_joint_burden_cents for p in rows]
        assert scenario.optimum.net_joint_burden_cents == min(cost)
        assert scenario.savings_vs_all_dividend_cents == cost[0] - min(cost)
        assert scenario.savings_vs_all_salary_cents == cost[-1] - min(cost)
    assert result.s4.curve[-1].irpf_delta_cents < result.s2.curve[-1].irpf_delta_cents


def test_reta_counts_dividends_and_subtracts_the_existing_quota_once():
    result = opt.optimize_salary_dividend_mix(mix(reta="marginal"))
    costs = {p.reta_delta_cents for p in result.s2.curve}
    assert costs == {66_864}
    assert result.s4.curve[0].net_joint_burden_cents == result.s2.curve[0].net_joint_burden_cents
    for p in (*result.s2.curve, *result.s4.curve):
        assert p.net_joint_burden_cents == p.irpf_delta_cents + p.reta_delta_cents - p.company_tax_savings_cents
    assert "Ss_reta_contribution" in dict(result.provenance.modules)


def test_article_20_counts_non_employment_income_without_modifying_vertical():
    plan = mix(total_cents=2_000_000, step_cents=1_000_000)
    base = profile(wages=0, savings=0)
    result = opt.optimize_salary_dividend_mix(replace(plan, company=replace(plan.company, irpf_case=base)))
    both = result.s2.curve[1]
    # El dividendo excede el límite del art. 20. El sueldo no puede absorber la reducción.
    assert both.irpf_delta_cents > result.s2.curve[0].irpf_delta_cents // 2
    assert irpf.vc is vc


def test_lsc_rejects_both_endpoints_without_inventing_a_reference():
    plan = mix(total_cents=8_000_000)
    company = replace(plan.company, annual_director_remuneration_maximum_cents=6_000_000)
    result = opt.optimize_salary_dividend_mix(replace(plan, company=company))
    assert "273" in result.s2.curve[0].blocked_reason
    assert "217" in result.s2.curve[-1].blocked_reason
    assert not result.s2.optimum.blocked_reason
    assert result.s2.savings_vs_all_salary_cents is result.s2.savings_vs_all_dividend_cents is None


def test_only_market_range_can_win_and_projection_uses_exigibility():
    result = opt.optimize_salary_dividend_mix(mix(minimum_salary_cents=2_000_000,
                                                 maximum_salary_cents=2_000_000))
    assert result.s2.imputed_years == (2026,)
    assert result.s4.imputed_years == (2026, 2027)
    assert result.optimum.salary_cents == 2_000_000
    assert result.savings_vs_all_salary_cents is result.savings_vs_all_dividend_cents is None


def test_dividend_room_tracks_the_change_in_after_tax_profit():
    plan = mix(total_cents=5_000_000)
    company = replace(plan.company, net_assets_cents=4_500_000)
    result = opt.optimize_salary_dividend_mix(replace(plan, company=company))
    # 42.000 de holgura inicial. Un sueldo de 20.000 reduce esa holgura en 15.400.
    assert "273" in result.s2.curve[1].blocked_reason
    assert not result.s2.curve[2].blocked_reason


def test_reta_rejects_unsupported_previous_income_and_absent_control():
    with pytest.raises(ValueError, match="constar en IRPF"):
        opt.optimize_salary_dividend_mix(mix(reta="marginal", baseline_reta_dividends_cents=700_001))
    plan = mix(reta="marginal")
    with pytest.raises(ValueError, match="sin inclusión obligatoria"):
        opt.optimize_salary_dividend_mix(replace(plan, company=replace(plan.company, participation_share="0.1")))


def test_share_sale_price_floor_proof_dates_and_rounding():
    result = opt.optimize_share_transmission(sale())
    assert len(result.rows) == 20
    for row in result.rows:
        assert row.collections.total_cents == 10_000_003
        assert sum(row.annual_gains_cents) == row.gain_cents
        assert row.gain_cents == (8_999_403 if row.independent_price_proven else 13_999_400)
        assert len(row.collections.instalments) == len(row.annual_irpf_deltas_cents)
    actual = [r for r in result.rows if r.with_base_income]
    assert result.max_savings_cents == actual[0].irpf_delta_cents - min(r.irpf_delta_cents for r in actual)
    assert result.optimum.independent_price_proven
    assert result.optimum.with_base_income
    assert result.max_savings_cents > 0
    assert actual[0].irpf_delta_cents != result.rows[10].irpf_delta_cents


def test_proof_not_accredited_and_exactly_one_year_excluded():
    result = opt.optimize_share_transmission(sale(transmission_date=END, independent_parties_price_evidence=False))
    assert {len(r.annual_gains_cents) for r in result.rows} == {1, 3, 4, 5}
    assert not result.optimum.independent_price_proven
    assert result.conditional_max_savings_cents > result.max_savings_cents
    assert all(not r.available for r in result.rows if r.independent_price_proven)


@pytest.mark.parametrize("stake,group,fee,eligible", [
    ("0.05", "0", 200_000, False), ("0.05", "0", 200_001, True),
    ("0.0499", "0.1999", 200_001, False), ("0.01", "0.20", 200_001, True)])
def test_wealth_stake_and_strict_remuneration(stake, group, fee, eligible):
    result = opt.optimize_wealth_shield(shield(
        shareholding_stake=stake, shareholding_family_stake=group, shareholding_director_remuneration_cents=fee))
    assert result.eligible is eligible
    assert result.exempt_cents == (90_000_000 if eligible else 0)
    low, high = result.curve
    assert (low.savings_cents > 0) is eligible
    assert low.without_exemption.ip_reduction_cents > high.without_exemption.ip_reduction_cents
    assert abs(low.without_exemption.ip_reduction_cents * 5 - low.without_exemption.ip_gross_tax_cents * 4) <= 2


def test_partial_exemption_nonproducing_assets_and_entity_condition():
    plan = shield(shareholding_business_assets_net_debts_cents=50_000_000,
                  assets_not_producing_irpf_cents=5_000_000, ip_tax_on_nonproducing_assets_cents=10_000)
    result = opt.optimize_wealth_shield(plan)
    assert result.exempt_cents == 45_000_000
    # ADR 086: los excesos son 719.036 y 729.036 céntimos; ambos superan el tope
    # íntegro 80 % × 729.036 = 583.228,8, redondeado a 583.229. La exclusión de
    # 10.000 céntimos minoraba el antiguo tope parcial a 575.229, pero no este.
    assert (result.curve[0].without_exemption.ip_reduction_cents
            == 583_229
            == opt.optimize_wealth_shield(shield()).curve[0].without_exemption.ip_reduction_cents)
    assert not opt.optimize_wealth_shield(replace(plan, asset_management_days=91)).eligible


def test_high_wealth_itsgf_with_supplied_ip_bonus():
    plan = shield(assets_cents=600_000_000, regional_ip_tax_bonus_cents=10_000_000)
    point = opt.optimize_wealth_shield(plan).curve[0]
    assert point.with_exemption.ip_tax_due_cents == 0
    assert point.with_exemption.itsgf_reduction_cents > 0
    assert point.without_exemption.itsgf_tax_due_cents > point.with_exemption.itsgf_tax_due_cents > 0


def test_ip_filing_conflict_is_never_silenced():
    vc.ensure("ip_2026")
    from catala_runtime import Conflict
    with pytest.raises(Conflict, match="ip_filing_obligation"):
        opt.optimize_wealth_shield(shield(assets_cents=600_000_000))


def test_galicia_state_reduction_and_successor_gap():
    result = opt.compare_galicia_transfer_vehicles(galicia())
    assert result.ordinary.isd_cents == 3_100_000
    assert result.ordinary.donor_irpf_delta_cents > 0
    assert result.family.reduction_cents == 47_500_000
    assert result.family.isd_cents == 125_000
    assert result.family.donor_irpf_delta_cents == result.pact.donor_irpf_delta_cents == 0
    assert result.pact.total_cents is result.pact.isd_cents is None
    assert result.succession_group_ii_limit_cents == 100_000_000
    assert result.pact.reason and result.provenance.gaps


@pytest.mark.parametrize("immediate", [True, False])
def test_galician_99_never_stacks_or_implies_state_irpf_exclusion(immediate):
    result = opt.compare_galicia_transfer_vehicles(galicia(
        director_ceases_immediately=immediate, director_ceases_within_year=True,
        galician_management_or_domicile=True, management_kept_five_years=True,
        activity_over_two_years=True, regional_reduction_requested=True))
    assert result.state_eligible is immediate
    assert result.regional_eligible
    assert result.family.reduction_cents == 49_500_000
    assert result.family.isd_cents == 25_000
    assert result.family.donor_irpf_delta_cents == (0 if immediate else result.ordinary.donor_irpf_delta_cents)


def test_no_family_or_galician_civil_right():
    result = opt.compare_galicia_transfer_vehicles(galicia(
        wealth_exemption_accredited=False, galician_civil_law_applicable=False))
    assert result.family.total_cents is result.pact.total_cents is None
    assert result.family.reason and result.pact.reason


def test_reserves_tax_from_port_and_unmodeled_article_105():
    reference, level, cap, both = opt.simulate_lis_reserves(reserves()).rows
    assert reference.company_tax_cents == 2_300_000
    assert cap.company_tax_cents == 2_070_000
    assert cap.savings_cents == 230_000
    assert level.equivalent_base_delta_cents == 207_000
    assert both.equivalent_base_tax_cents == 1_863_000
    for r in (level, both):
        assert r.savings_cents is r.company_tax_cents is None
        assert "Article105AdjustmentNotModeled" in r.reason


@pytest.mark.parametrize("plan", [
    reserves(entity_meets_article_101=False), reserves(adjustments_certified_complete=None),
    replace(reserves(), equalization_cents=900_001), replace(reserves(), capitalization_cents=2_000_001)])
def test_missing_certification_or_out_of_range_reserves(plan):
    with pytest.raises(ValueError):
        opt.simulate_lis_reserves(plan)


def test_rejects_simulation_bad_steps_and_missing_valuation():
    plan = mix()
    disguised = replace(plan.company.irpf_case, paid_work_under_sale_or_gift_label=True)
    with pytest.raises(ValueError, match="art. 16"):
        opt.optimize_salary_dividend_mix(replace(plan, company=replace(plan.company, irpf_case=disguised)))
    with pytest.raises(ValueError):
        opt.optimize_salary_dividend_mix(mix(step_cents=0))
    with pytest.raises(ValueError):
        opt.optimize_share_transmission(sale(three_year_average_portion_cents=None))


def test_optimize_all_ranks_only_available_savings_and_preserves_coverage():
    inputs = dict(salary=mix(), transmission=sale(), wealth=shield(),
                  galicia=galicia(wealth_exemption_accredited=False), reserves=reserves())
    result = opt.optimize_all(**inputs)
    assert result == opt.optimize_all(**inputs)
    assert len(result.ranking) == 5
    assert result.ranking[-1].lever == "galicia" and result.ranking[-1].savings_cents is None
    savings = [r.savings_cents for r in result.ranking[:-1]]
    assert savings == sorted(savings, reverse=True)
    entries = coverage.load()
    for r in result.ranking:
        assert r.provenance.requirements
        assert r.provenance.level != "validado_aeat"
        assert any(state == "auditado" for _, state in r.provenance.modules)
        for module, state in r.provenance.modules:
            assert state == coverage.state_of(vc.relative_module_path(module), entries)
    assert result.reserves.provenance.level == result.galicia.provenance.level == "auditado"
    assert result.transmission.provenance.level == "auditado"
