"""Puertos de Pazos para los accesorios de S6, la cotización marginal y los controles de S7."""

from __future__ import annotations

from dataclasses import MISSING, dataclass, fields
from datetime import date
from fractions import Fraction

import vertical_autonomos as reta
import vertical_catala as vc
from vertical_ports import Determination, PortIncoherent, PortRequest, PortResult
from vertical_states import Evidence, State

SURCHARGE = "Lgt_late_filing_surcharge"
INTEREST = "Lgt_late_payment_interest"
CORPORATE = "Ss_autonomo_societario"
INCOME = "Ss_reta_computable_income"
CONTRIBUTION = "Ss_reta_contribution"


def _amount(module: str, scope: str, result, output: str, detail: str) -> Determination:
    reading = vc.reading(module, scope, result, output)
    return Determination(output, State.DETERMINED, reading.value, evidence=(reading.evidence(detail),))


def _missing(facts) -> str:
    # El runtime convierte None en False en un booleano. Un dato desconocido no acredita
    # la ausencia de requerimiento, la falta de prueba en contrario ni el permiso de la junta.
    absent = [f.name for f in fields(facts) if f.default is MISSING and getattr(facts, f.name) is None]
    return "faltan hechos: " + ", ".join(absent) if absent else ""


def _date(day: date):
    return vc.date(day.year, day.month, day.day)


@dataclass(frozen=True)
class RegularisationFacts:
    """Autoliquidación extemporánea sin dispensa, con tipo uniforme en el tramo exigible."""

    filing_deadline_date: date
    presentation_date: date
    amount_to_be_paid_cents: int
    complete_months_of_delay: int
    prior_administrative_requirement: bool
    paid_or_requested_deferral_at_presentation: bool
    surcharge_waiver_applies: bool
    surcharge_paid_within_voluntary_period: bool
    tax_debt_paid_within_voluntary_period: bool
    instalment_granted_with_guarantee: bool
    applicable_interest_rate: str | None = None


@dataclass(frozen=True)
class CatalaRegularisationPort:
    facts: RegularisationFacts

    def regularisation(self, request: PortRequest) -> PortResult:
        f = self.facts
        if missing := _missing(f):
            return PortResult(State.UNAVAILABLE, reason=missing)
        if request.exercise != 2026 or f.presentation_date.year != request.exercise:
            return PortResult(State.UNAVAILABLE, reason="S6 exige una presentación en el ejercicio 2026")
        if f.amount_to_be_paid_cents <= 0 or f.complete_months_of_delay < 0:
            raise PortIncoherent("deuda o meses de retraso fuera de dominio")
        applies = vc.run(
            SURCHARGE, "LgtLateFilingSurchargeApplicability", "lgt_2026",
            prior_administrative_requirement=vc.boolean(f.prior_administrative_requirement),
            presented_after_statutory_deadline=vc.boolean(f.presentation_date > f.filing_deadline_date),
            paid_or_requested_deferral_at_presentation=vc.boolean(f.paid_or_requested_deferral_at_presentation),
        )
        if (not applies.late_filing_surcharge_applies.value or f.surcharge_waiver_applies
                or applies.enforcement_period_surcharges_also_chargeable.value):
            return PortResult(State.UNAVAILABLE, reason="fuera del supuesto ordinario del art. 27 LGT")
        deadline, presentation = _date(f.filing_deadline_date), _date(f.presentation_date)
        debt = vc.money(f.amount_to_be_paid_cents)
        gross = vc.run(
            SURCHARGE, "LgtLateFilingSurcharge", "lgt_2026",
            filing_deadline_date=deadline, presentation_date=presentation,
            complete_months_of_delay=vc.integer(f.complete_months_of_delay), amount_to_be_paid=debt,
        )
        net = vc.run(
            SURCHARGE, "LgtLateFilingSurchargeReduction", "lgt_2026",
            surcharge_amount=gross.late_filing_surcharge,
            surcharge_paid_within_voluntary_period=vc.boolean(f.surcharge_paid_within_voluntary_period),
            tax_debt_paid_within_voluntary_period=vc.boolean(f.tax_debt_paid_within_voluntary_period),
            instalment_granted_with_guarantee=vc.boolean(f.instalment_granted_with_guarantee),
        )
        surcharge = _amount(SURCHARGE, "LgtLateFilingSurchargeReduction", net,
                            "reduced_surcharge_amount", "recargo tras el art. 27.5 LGT")
        evidence = (
            _decision(SURCHARGE, "LgtLateFilingSurchargeApplicability", applies, "late_filing_surcharge_applies"),
            vc.reading(SURCHARGE, "LgtLateFilingSurcharge", gross, "late_filing_surcharge")
            .evidence("recargo íntegro del art. 27.2 LGT"),
            _decision(SURCHARGE, "LgtLateFilingSurcharge", gross, "interest_excluded_by_surcharge"),
        ) + surcharge.evidence
        segments = []
        if not gross.interest_excluded_by_surcharge.value:
            if f.applicable_interest_rate is None:
                return PortResult(State.UNAVAILABLE, reason="falta el tipo del tramo del art. 26 LGT",
                                  evidence=evidence, determinations=(surcharge,))
            if Fraction(f.applicable_interest_rate) < 0:
                raise PortIncoherent("tipo de demora negativo")
            start = vc.run(
                SURCHARGE, "LgtLateFilingSurchargeInterest", "lgt_2026",
                filing_deadline_date=deadline, liquidation_derived_from_late_declaration=vc.boolean(False),
            ).late_filing_interest_start_date
            first = date(start.value.year, start.value.month, start.value.day)
            # Los dos extremos cuentan, como en Test_W6LGT01_Interes_Un_Tramo
            # (1 de enero a 31 de diciembre = 365 días). El inicio lo fija Catala.
            days = (f.presentation_date - first).days + 1
            evidence += (vc.evidence(
                SURCHARGE, "LgtLateFilingSurchargeInterest", "late_filing_interest_start_date",
                f"desde {first} hasta {f.presentation_date}, {days} días al tipo declarado {f.applicable_interest_rate}",
            ),)
            segments.append(vc.module(INTEREST, "lgt_2026").LgtInterestRateSegment(
                segment_start_date=start, segment_end_date=presentation, segment_days=vc.integer(days),
                applicable_interest_rate=vc.decimal(f.applicable_interest_rate),
            ))
        amount = vc.run(INTEREST, "LgtDefaultInterestAmount", "lgt_2026",
                        default_interest_base=debt, interest_rate_segments=vc.array(segments))
        interest = _amount(INTEREST, "LgtDefaultInterestAmount", amount,
                           "default_interest_amount", "interés de demora hasta la presentación")
        return PortResult(State.DETERMINED, int(net.reduced_surcharge_amount) + int(amount.default_interest_amount),
                          evidence=evidence + interest.evidence, determinations=(surcharge, interest))


@dataclass(frozen=True)
class CorporateRetaFacts:
    """Socio administrador en alta ordinaria todo 2026, con elección de base mínima en ambos casos."""

    capital_share: str
    performs_direction_and_management_functions: bool
    family_holds_at_least_half_of_the_capital: bool
    presumptions_rebutted: bool
    administration_proves_effective_control: bool
    equity_profit_distributions_cents: int
    baseline_work_income_cents: int
    general_regime_group_7_minimum_base_cents: int


@dataclass(frozen=True)
class CatalaCorporateRetaPort:
    facts: CorporateRetaFacts

    def contribution(self, request: PortRequest, additional_work_income_cents: int) -> PortResult:
        f = self.facts
        if missing := _missing(f):
            return PortResult(State.UNAVAILABLE, reason=missing)
        if request.exercise != 2026:
            return PortResult(State.UNAVAILABLE, reason="las tablas RETA corresponden a 2026")
        if not 0 <= Fraction(f.capital_share) <= 1 or f.general_regime_group_7_minimum_base_cents <= 0:
            raise PortIncoherent("participación o base mínima del grupo 7 fuera de dominio")
        control = vc.run(
            CORPORATE, "SsCorporateAutonomoControlTest", reta.LGSS,
            capital_share=vc.decimal(f.capital_share),
            performs_direction_and_management_functions=vc.boolean(f.performs_direction_and_management_functions),
            family_holds_at_least_half_of_the_capital=vc.boolean(f.family_holds_at_least_half_of_the_capital),
            presumptions_rebutted=vc.boolean(f.presumptions_rebutted),
            administration_proves_effective_control=vc.boolean(f.administration_proves_effective_control),
        )
        evidence = (_decision(CORPORATE, "SsCorporateAutonomoControlTest", control, "compulsorily_included_in_reta"),)
        if not control.compulsorily_included_in_reta.value:
            return PortResult(State.UNAVAILABLE, reason="sin inclusión obligatoria en RETA, falta el régimen aplicable",
                              evidence=evidence)
        before, base_evidence = self._monthly(f.baseline_work_income_cents, "sin la retribución")
        after, paid_evidence = self._monthly(f.baseline_work_income_cents + additional_work_income_cents,
                                             "con la retribución")
        return PortResult(State.DETERMINED, (after - before) * 12,
                          evidence=evidence + base_evidence + paid_evidence)

    def _monthly(self, work_income: int, detail: str) -> tuple[int, tuple[Evidence, ...]]:
        f = self.facts
        income = vc.run(
            CORPORATE, "SsCorporateAutonomoComputableIncome", reta.LGSS,
            capital_share=vc.decimal(f.capital_share), is_director=vc.boolean(True),
            equity_profit_distributions=vc.money(f.equity_profit_distributions_cents),
            work_income_from_the_entity=vc.money(work_income),
        )
        deduction = vc.run(
            INCOME, "SsRetaGenericExpenseDeduction", reta.LGSS,
            computable_income=income.computable_income, autonomous_worker_under_article_305_2_b_or_e=vc.boolean(True),
            days_registered_in_special_regime=vc.integer(365),
        )
        average = vc.run(INCOME, "SsRetaMonthlyAverageIncome", reta.LGSS,
                         annual_net_computable_income=deduction.net_computable_income,
                         months_of_the_regularised_period=vc.integer(12))
        table = reta.OFFICIAL_RETA_2026_GENERAL_TABLE
        bracket = vc.run(
            CONTRIBUTION, "SsRetaContributionBracket", reta.LGSS,
            monthly_average_net_income=average.monthly_average_net_income,
            general_table_brackets=reta._brackets(vc, table, "python"),
            reduced_table_brackets=reta._brackets(vc, reta.OFFICIAL_RETA_2026_REDUCED_TABLE, "python"),
            general_regime_minimum_contribution_base=vc.money(table[0].floor_cents),
        ).applicable_bracket
        group7 = vc.money(f.general_regime_group_7_minimum_base_cents)
        base = vc.run(
            CONTRIBUTION, "SsRetaContributionBase", reta.LGSS,
            chosen_contribution_base=bracket.minimum_contribution_base, applicable_bracket=bracket,
            general_regime_group_7_minimum_base=group7,
            first_general_table_bracket_minimum_base=vc.money(table[0].minimum_base_cents),
            autonomous_worker_under_article_305_2_b_e_or_k=vc.boolean(True),
            days_registered_in_special_regime=vc.integer(365), ex_officio_registration=vc.boolean(False),
        )
        floor = vc.run(CORPORATE, "SsCorporateAutonomoContributionFloor", reta.LGSS,
                       general_regime_group_7_minimum_base=group7, days_registered_in_special_regime=vc.integer(365),
                       chosen_contribution_base=base.contribution_base)
        if floor.definitive_base.value is None:
            raise PortIncoherent("el suelo societario no determina la base")
        quota = vc.run(CONTRIBUTION, "SsRetaMonthlyQuota", reta.LGSS,
                       contribution_base=floor.definitive_base.value,
                       contingency_rates=reta._rates(vc, reta.OFFICIAL_RETA_2026_RATES, "python"))
        return int(quota.monthly_quota), (
            vc.reading(CORPORATE, "SsCorporateAutonomoComputableIncome", income, "computable_income").evidence(detail),
            vc.reading(INCOME, "SsRetaMonthlyAverageIncome", average, "monthly_average_net_income").evidence(detail),
            vc.reading(CONTRIBUTION, "SsRetaContributionBase", base, "contribution_base").evidence(detail),
            vc.evidence(CORPORATE, "SsCorporateAutonomoContributionFloor", "definitive_base", detail,
                        int(floor.definitive_base.value)),
            vc.reading(CONTRIBUTION, "SsRetaMonthlyQuota", quota, "monthly_quota").evidence(detail),
        )


@dataclass(frozen=True)
class DividendFacts:
    """Reparto ordinario de una SL, con resultado después de impuestos."""

    distributed_amount_cents: int
    partner_share_in_share_capital: str
    profit_of_the_year_cents: int
    freely_disposable_reserves_cents: int
    legal_reserve_balance_cents: int
    net_assets_cents: int
    share_capital_cents: int
    prior_years_losses_cents: int
    profit_directly_recognised_in_net_assets_cents: int
    research_and_development_assets_cents: int
    end_units: int


@dataclass(frozen=True)
class InterimDividendFacts:
    distributed_amount_cents: int
    partner_share_in_share_capital: str
    results_since_last_financial_year_end_cents: int
    prior_years_losses_cents: int
    mandatory_reserve_endowment_cents: int
    estimated_tax_payable_cents: int
    agreed_by_general_meeting_or_directors: bool
    sufficient_liquidity_statement: bool
    end_units: int


@dataclass(frozen=True)
class OwnSharesFacts:
    """Adquisición de participaciones propias de la SL al socio por precio acreditado."""

    acquisition_case: str
    authorised_by_general_meeting: bool
    charged_to_profits_or_freely_disposable_reserves: bool
    separated_excluded_or_restricted_shareholding: bool
    price_cents: int
    end_units: int


@dataclass(frozen=True)
class CapitalReductionFacts:
    is_public_limited_company: bool
    share_capital_cents: int
    net_assets_cents: int
    financial_year_elapsed_without_recovery: bool
    new_share_capital_cents: int
    legal_reserve_balance_cents: int


CorporateActionFacts = DividendFacts | InterimDividendFacts | OwnSharesFacts | CapitalReductionFacts
LSC = "lsc_2026"
DIVIDEND = "Lsc_dividend_distribution"


@dataclass(frozen=True)
class CorporateDecision:
    channel: str
    evidence: tuple[Evidence, ...]
    reason: str = ""
    partner_cash_cents: int | None = None
    company_outflow_cents: int | None = None
    end_units: int | None = None


def _decision(module: str, scope: str, result, output: str) -> Evidence:
    return vc.evidence(module, scope, output, f"{output} = {getattr(result, output).value}")


def corporate_action(f: CorporateActionFacts) -> CorporateDecision:
    """S7 separa el control mercantil, la caja acreditada y la liquidación fiscal."""
    if missing := _missing(f):
        return CorporateDecision("operación societaria", (), missing)
    if isinstance(f, CapitalReductionFacts):
        if not 0 < f.new_share_capital_cents < f.share_capital_cents or f.legal_reserve_balance_cents < 0:
            raise PortIncoherent("capital o reserva fuera de dominio")
        due = vc.run(
            "Lsc_losses_and_dissolution", "LscMandatoryCapitalReduction", LSC,
            is_public_limited_company=vc.boolean(f.is_public_limited_company),
            share_capital=vc.money(f.share_capital_cents), net_assets=vc.money(f.net_assets_cents),
            financial_year_elapsed_without_recovery=vc.boolean(f.financial_year_elapsed_without_recovery),
        )
        reserve = vc.run(
            "Lsc_legal_reserve", "LscLegalReserveAfterCapitalReduction", LSC,
            new_share_capital=vc.money(f.new_share_capital_cents),
            legal_reserve_balance=vc.money(f.legal_reserve_balance_cents),
        )
        return CorporateDecision("reduccion", (
            _decision("Lsc_losses_and_dissolution", "LscMandatoryCapitalReduction", due,
                      "mandatory_capital_reduction_due"),
            _decision("Lsc_legal_reserve", "LscLegalReserveAfterCapitalReduction", reserve,
                      "legal_reserve_condition_met"),
        ), "los arts. 326 y 327 no determinan la restitución de aportaciones ni su caja")
    if f.end_units < 0:
        raise PortIncoherent("participaciones finales negativas")
    if isinstance(f, OwnSharesFacts):
        if f.price_cents < 0:
            raise PortIncoherent("precio de adquisición negativo")
        module, scope = "Lsc_own_shares", "LscLimitedLiabilityOwnSharesAcquisition"
        result = vc.run(
            module, scope, LSC,
            acquisition_case=vc.enum(vc.module(module, LSC).LscOwnSharesAcquisitionCase, f.acquisition_case),
            authorised_by_general_meeting=vc.boolean(f.authorised_by_general_meeting),
            charged_to_profits_or_freely_disposable_reserves=vc.boolean(f.charged_to_profits_or_freely_disposable_reserves),
            separated_excluded_or_restricted_shareholding=vc.boolean(f.separated_excluded_or_restricted_shareholding),
        )
        evidence = (_decision(module, scope, result, "acquisition_permitted"),)
        if not result.acquisition_permitted.value:
            return CorporateDecision("autocartera", evidence, "adquisición no permitida por la LSC")
        return CorporateDecision("autocartera", evidence, partner_cash_cents=f.price_cents,
                                 company_outflow_cents=f.price_cents, end_units=f.end_units)

    if not 0 < Fraction(f.partner_share_in_share_capital) <= 1 or f.distributed_amount_cents <= 0:
        raise PortIncoherent("participación o reparto fuera de dominio")
    if f.prior_years_losses_cents < 0:
        raise PortIncoherent("pérdidas previas negativas")
    if isinstance(f, DividendFacts):
        if f.share_capital_cents <= 0 or min(
            f.freely_disposable_reserves_cents, f.legal_reserve_balance_cents, f.research_and_development_assets_cents,
        ) < 0:
            raise PortIncoherent("capital, reserva o activo de I+D fuera de dominio")
        reserve = vc.run("Lsc_legal_reserve", "LscLegalReserveEndowment", LSC,
                         profit_of_the_year=vc.money(f.profit_of_the_year_cents),
                         share_capital=vc.money(f.share_capital_cents),
                         legal_reserve_balance=vc.money(f.legal_reserve_balance_cents))
        limit = vc.run(
            DIVIDEND, "LscDividendDistributionLimit", LSC,
            profit_of_the_year=vc.money(f.profit_of_the_year_cents),
            freely_disposable_reserves=vc.money(f.freely_disposable_reserves_cents),
            legal_reserve_endowment=reserve.legal_reserve_endowment, net_assets=vc.money(f.net_assets_cents),
            share_capital=vc.money(f.share_capital_cents), prior_years_losses=vc.money(f.prior_years_losses_cents),
            profit_directly_recognised_in_net_assets=vc.money(f.profit_directly_recognised_in_net_assets_cents),
        )
        rd = vc.run(DIVIDEND, "LscResearchAndDevelopmentDistributionLimit", LSC,
                    research_and_development_assets=vc.money(f.research_and_development_assets_cents),
                    available_reserves=vc.money(f.freely_disposable_reserves_cents))
        evidence = (
            vc.reading("Lsc_legal_reserve", "LscLegalReserveEndowment", reserve, "legal_reserve_endowment")
            .evidence("dotación de reserva legal"),
            vc.reading(DIVIDEND, "LscDividendDistributionLimit", limit, "distributable_profit")
            .evidence("límite del reparto"),
            _decision(DIVIDEND, "LscResearchAndDevelopmentDistributionLimit", rd, "distribution_permitted"),
        )
        if not rd.distribution_permitted.value or f.distributed_amount_cents > int(limit.distributable_profit):
            return CorporateDecision("dividendo", evidence, "reparto incompatible con el art. 273 LSC")
    else:
        if min(f.mandatory_reserve_endowment_cents, f.estimated_tax_payable_cents) < 0:
            raise PortIncoherent("reserva o impuesto estimado negativo")
        module = "Lsc_interim_dividend"
        maximum = vc.run(
            module, "LscInterimDividendMaximum", LSC,
            results_since_last_financial_year_end=vc.money(f.results_since_last_financial_year_end_cents),
            prior_years_losses=vc.money(f.prior_years_losses_cents),
            mandatory_reserve_endowment=vc.money(f.mandatory_reserve_endowment_cents),
            estimated_tax_payable=vc.money(f.estimated_tax_payable_cents),
        )
        decision = vc.run(
            module, "LscInterimDividendRequirement", LSC,
            interim_dividend_amount=vc.money(f.distributed_amount_cents),
            interim_dividend_maximum=maximum.interim_dividend_maximum,
            agreed_by_general_meeting_or_directors=vc.boolean(f.agreed_by_general_meeting_or_directors),
            sufficient_liquidity_statement=vc.boolean(f.sufficient_liquidity_statement),
        )
        evidence = (
            vc.reading(module, "LscInterimDividendMaximum", maximum, "interim_dividend_maximum")
            .evidence("límite del dividendo a cuenta"),
            _decision(module, "LscInterimDividendRequirement", decision, "interim_dividend_admissible"),
        )
        if not decision.interim_dividend_admissible.value:
            return CorporateDecision("dividendo", evidence, "dividendo a cuenta no admisible")
    share = vc.decimal(f.partner_share_in_share_capital)
    payment = vc.run(DIVIDEND, "LscDividendDistribution", LSC,
                     distributed_amount=vc.money(f.distributed_amount_cents), is_limited_liability_company=vc.boolean(True),
                     partner_share_in_share_capital=share, partner_paid_in_share=share)
    evidence += (vc.reading(DIVIDEND, "LscDividendDistribution", payment, "partner_dividend")
                 .evidence("dividendo del socio"),)
    return CorporateDecision("dividendo", evidence, partner_cash_cents=int(payment.partner_dividend),
                             company_outflow_cents=f.distributed_amount_cents, end_units=f.end_units)
