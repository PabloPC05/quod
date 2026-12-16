"""Cadena real de IRPF estatal y gallego: de las rentas del caso a la cuota líquida.

Todo importe de este módulo lo produce un *scope* de Catala ya auditado (`docs/COVERAGE.md`):
rentas del trabajo (arts. 17-20), capital mobiliario (arts. 25-26), ganancia patrimonial con el
mínimo del art. 37.1.b) (arts. 33-37), integración y compensación (arts. 44-49), base liquidable
(arts. 50-55), mínimo personal (arts. 56-61), cuota íntegra estatal (arts. 62-66), cuota líquida
estatal (art. 67, con las deducciones de los arts. 68 y 69), cadena gallega (arts. 73-77 y Decreto
Legislativo 1/2011) y el integrador del
Modelo 100 (art. 96).

Aquí **no hay ninguna regla de impuesto**: ni un tipo, ni un tramo, ni un mínimo, ni un redondeo. El
módulo solo pone en orden los *scope* que ya existen, les pasa hechos y lee salidas. Las cuatro
comprobaciones que se publican (`invariants`) no son reglas nuevas: son identidades que los propios
*scope* declaran y que se contrastan para que una cadena mal cableada no pase por buena.

Límites que el módulo no resuelve y publica como tales:

- El reparto de la renta por períodos del art. 14.2.d) (precio aplazado) no está en la salida de
  `TemporalImputation`: el *scope* publica la condición y la fecha de imputación, no el importe de
  cada período. `installment_allocation()` lo dice en vez de prorratear por su cuenta.
- El tipo marginal de la sociedad y la cuota del IS no se calculan aquí: van por `vertical_ports`.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

import vertical_catala as vc
import vertical_states as states
from vertical_facts import Case

LIRPF = "lirpf_2026"
CCAA = "ccaa_2026"


class FactsIncomplete(RuntimeError):
    """Faltan hechos sin los cuales la cadena no se puede ejecutar sin inventar una cifra.

    No es un error de programación: el informe lo convierte en términos `unavailable` con el
    motivo, en vez de publicar un cero que nadie ha acreditado.
    """


def _zero() -> object:
    return vc.money(0)


def _enum(module_name: str, cls_name: str, label: str, package: str = LIRPF) -> object:
    generated = vc.module(module_name, package)
    return vc.enum(getattr(generated, cls_name), label)


@dataclass(frozen=True)
class Assessment:
    """Lo que la cadena determina para el socio en un ejercicio, con su evidencia."""

    actor: str
    exercise: int
    values: dict[str, vc.ScopeRun] = field(default_factory=dict)
    terms: tuple[states.Term, ...] = ()
    flows: tuple[states.Flow, ...] = ()
    notes: tuple[str, ...] = ()
    invariants: tuple[str, ...] = ()

    def value(self, name: str) -> int | None:
        run = self.values.get(name)
        return None if run is None else run.value


# --------------------------------------------------------------------------- #
# Imputación temporal (arts. 6, 7, 14 y 14.2.d)
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Imputation:
    """Lo que `Exemptions_and_accrual.TemporalImputation` decide sobre un hecho con fecha."""

    run: vc.ScopeRun
    imputed_tax_year: int
    within_tax_period: bool
    deferral_exceeds_one_year: bool
    detail: str


def _imputation_run(output: str, value: int | None) -> vc.ScopeRun:
    """Salida no monetaria de `TemporalImputation` con el estado de cobertura del módulo."""
    return vc.ScopeRun(
        module="Exemptions_and_accrual",
        scope="TemporalImputation",
        output=output,
        value=value,
        is_money=False,
        coverage_state=vc.coverage.state_of(vc.relative_module_path("Exemptions_and_accrual")) or "",
    )


def impute_income(case: Case, due_date: date) -> Imputation:
    """Imputación temporal de una renta del trabajo: manda la exigibilidad, no el cobro."""
    accrual = case.accrual_date
    result = vc.run(
        "Exemptions_and_accrual",
        "TemporalImputation",
        LIRPF,
        tax_year=vc.integer(case.exercise),
        deceased_on=vc.option(None),
        employment_or_capital_income_due_date=vc.date(due_date.year, due_date.month, due_date.day),
        is_capital_gain_or_loss=vc.boolean(False),
        capital_gain_alteration_date=vc.date(due_date.year, due_date.month, due_date.day),
        judicial_resolution_pending=vc.boolean(False),
        judicial_resolution_final_date=vc.date(accrual.year, accrual.month, accrual.day),
        public_aid_capital_gain=vc.boolean(False),
        public_aid_collection_date=vc.date(accrual.year, accrual.month, accrual.day),
        received_in_later_tax_period=vc.boolean(False),
        loses_contributor_status=vc.boolean(False),
        delivery_date=vc.date(due_date.year, due_date.month, due_date.day),
        last_installment_due_date=vc.date(due_date.year, due_date.month, due_date.day),
    )
    imputed = int(result.imputed_tax_year)
    return Imputation(
        run=_imputation_run("imputed_tax_year", imputed),
        imputed_tax_year=imputed,
        within_tax_period=bool(result.imputation_within_tax_period.value),
        deferral_exceeds_one_year=bool(result.installment_price_deferral_exceeds_one_year.value),
        detail=f"art. 14.1 y 14.2: exigibilidad {due_date.isoformat()} → ejercicio {imputed}",
    )


def installment_condition(case: Case) -> Imputation | None:
    """Condición del art. 14.2.d) sobre el precio aplazado, sin prorratear importes."""
    plan = case.collections
    if plan is None or plan.delivery_date is None or plan.last_installment_due_date is None:
        return None
    settlement = plan.last_installment_due_date
    accrual = case.accrual_date
    result = vc.run(
        "Exemptions_and_accrual",
        "TemporalImputation",
        LIRPF,
        tax_year=vc.integer(case.exercise),
        deceased_on=vc.option(None),
        employment_or_capital_income_due_date=vc.date(settlement.year, settlement.month, settlement.day),
        is_capital_gain_or_loss=vc.boolean(True),
        capital_gain_alteration_date=vc.date(
            case.transmission.transmission_date.year if case.transmission and case.transmission.transmission_date else accrual.year,
            case.transmission.transmission_date.month if case.transmission and case.transmission.transmission_date else accrual.month,
            case.transmission.transmission_date.day if case.transmission and case.transmission.transmission_date else accrual.day,
        ),
        judicial_resolution_pending=vc.boolean(False),
        judicial_resolution_final_date=vc.date(accrual.year, accrual.month, accrual.day),
        public_aid_capital_gain=vc.boolean(False),
        public_aid_collection_date=vc.date(accrual.year, accrual.month, accrual.day),
        received_in_later_tax_period=vc.boolean(False),
        loses_contributor_status=vc.boolean(False),
        delivery_date=vc.date(plan.delivery_date.year, plan.delivery_date.month, plan.delivery_date.day),
        last_installment_due_date=vc.date(settlement.year, settlement.month, settlement.day),
    )
    return Imputation(
        run=_imputation_run("installment_price_deferral_exceeds_one_year", None),
        imputed_tax_year=int(result.imputed_tax_year),
        within_tax_period=bool(result.imputation_within_tax_period.value),
        deferral_exceeds_one_year=bool(result.installment_price_deferral_exceeds_one_year.value),
        detail=(
            "art. 14.2.d): entrega "
            f"{plan.delivery_date.isoformat()} y último plazo {settlement.isoformat()}"
        ),
    )


@dataclass(frozen=True)
class Allocation:
    """Lo que `Deferred_price_allocation` publica para **un** ejercicio del art. 14.2.d).

    `status` es el estado discriminado del *scope*. Solo `DeferredAllocationComputed` e
    `IncomeImputedAtAlterationYear` publican importes; en el resto los cuatro campos monetarios son
    `None` y el consumidor no debe leer un cero: no lo hay.
    """

    run: vc.ScopeRun
    status: str
    imputable_cents: int | None
    through_cents: int | None
    pending_cents: int | None
    cash_collected_cents: int | None
    cash_gap_cents: int | None
    detail: str

    @property
    def publishes_amount(self) -> bool:
        return self.imputable_cents is not None


# Estados del *scope* que llevan importe, con el nombre que congela el ADR 060 §2.
ALLOCATION_STATES_WITH_AMOUNTS = (
    "DeferredAllocationComputed",
    "IncomeImputedAtAlterationYear",
)


def _allocation_run(output: str, value: int | None) -> vc.ScopeRun:
    """Salida del reparto con el estado de cobertura de su módulo."""
    return vc.ScopeRun(
        module="Deferred_price_allocation",
        scope="DeferredPriceIncomeAllocation",
        output=output,
        value=value,
        is_money=True,
        coverage_state=vc.coverage.state_of(
            vc.relative_module_path("Deferred_price_allocation")
        )
        or "",
    )


def deferred_price_allocation(
    case: Case, tax_year: int, total_income_cents: int | None
) -> Allocation | None:
    """Reparto por exigibilidad del art. 14.2.d) para `tax_year` (ADR 060).

    Devuelve `None` cuando no hay condición de `TemporalImputation` que pasar —sin entrega o sin
    calendario no hay operación a plazo y el *scope* no se puede ejecutar—: el llamador publica
    `unavailable` con su motivo. No se llama con una condición inventada ni con un cero.
    """
    plan = case.collections
    transmission = case.transmission
    if plan is None or plan.delivery_date is None or transmission is None:
        return None
    condition = installment_condition(case)
    if condition is None:
        return None
    if transmission.price_cents is None:
        return None
    generated = vc.module("Deferred_price_allocation", LIRPF)
    instalments = [
        generated.PriceInstalment(
            due_date=vc.date(day.year, day.month, day.day),
            instalment_amount=vc.money(amount),
        )
        for day, amount in plan.instalments
    ]
    collections = [
        generated.PriceCollection(
            collection_date=vc.date(day.year, day.month, day.day),
            collected_amount=vc.money(amount),
        )
        for day, amount in plan.collections
    ]
    delivery = plan.delivery_date
    result = vc.run(
        "Deferred_price_allocation",
        "DeferredPriceIncomeAllocation",
        LIRPF,
        tax_year=vc.integer(tax_year),
        total_income=vc.option(
            None if total_income_cents is None else vc.money(total_income_cents)
        ),
        total_price=vc.money(transmission.price_cents),
        delivery_date=vc.date(delivery.year, delivery.month, delivery.day),
        temporal_imputation_imputed_tax_year=vc.integer(condition.imputed_tax_year),
        temporal_imputation_deferral_exceeds_one_year=vc.boolean(
            condition.deferral_exceeds_one_year
        ),
        election=_enum(
            "Deferred_price_allocation",
            "DeferredAllocationElection",
            plan.deferred_price_election_label,
        ),
        instalments=vc.array(instalments),
        cash_calendar=_enum(
            "Deferred_price_allocation",
            "CashCalendarAccreditation",
            (
                "CashCalendarAccredited"
                if plan.cash_calendar_accredited
                else "CashCalendarNotAccredited"
            ),
        ),
        collections=vc.array(collections),
        bills_of_exchange_transmitted_before_maturity=vc.boolean(
            plan.bills_of_exchange_transmitted_before_maturity
        ),
        consideration_is_life_or_temporary_annuity=vc.boolean(
            plan.consideration_is_life_or_temporary_annuity
        ),
        loses_residence_before_full_imputation=vc.boolean(
            plan.loses_residence_before_full_imputation
        ),
    )
    outcome = result.outcome
    status = str(outcome.allocation_status.code)
    amounts = outcome.amounts.value
    if amounts is None:
        imputable = through = pending = cash = gap = None
    else:
        imputable = int(amounts.income_imputable_to_period)
        through = int(amounts.income_imputable_through_period)
        pending = int(amounts.income_pending_after_period)
        cash = (
            None
            if amounts.cash_collected_in_period.value is None
            else int(amounts.cash_collected_in_period.value)
        )
        gap = (
            None
            if amounts.cash_gap_through_period.value is None
            else int(amounts.cash_gap_through_period.value)
        )
    return Allocation(
        run=_allocation_run(
            f"outcome.amounts.income_imputable_to_period({tax_year})", imputable
        ),
        status=status,
        imputable_cents=imputable,
        through_cents=through,
        pending_cents=pending,
        cash_collected_cents=cash,
        cash_gap_cents=gap,
        detail=(
            f"art. 14.2.d) ADR 060: ejercicio {tax_year} con estado {status}; "
            f"la condición la decide TemporalImputation ({condition.detail})"
        ),
    )


# --------------------------------------------------------------------------- #
# Retención de la actividad profesional (W1-18 → W4-PF-03)
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class ProfessionalWithholding:
    """Retención del art. 95.1 RIRPF, calculada por dos *scope* auditados.

    `Withholdings.FixedWithholdings` (W1-18) entrega el tipo del artículo y
    `Pf_professional_activity_withholding` (W4-PF-03) resuelve el tramo de inicio y aplica el tipo
    una sola vez sobre los ingresos íntegros. Este módulo no escribe ningún porcentaje.
    """

    rate_run: vc.ScopeRun
    amount_run: vc.ScopeRun
    amount_cents: int
    detail: str


def professional_withholding(case: Case) -> ProfessionalWithholding:
    """Retención de la renta de actividad profesional del caso, con la cadena auditada."""
    compensation = case.compensation
    if compensation is None or compensation.gross_cents is None:
        raise FactsIncomplete("la retención de la actividad profesional exige los ingresos íntegros")
    facts = compensation.professional_withholding
    if facts is None:
        raise FactsIncomplete(
            "el tipo del art. 95.1 RIRPF exige los hechos que el contribuyente comunica al pagador "
            "(tramo de inicio, comunicación y supuesto del párrafo cuarto); no se supone el 15 %"
        )
    fixed = vc.run(
        "Withholdings",
        "FixedWithholdings",
        LIRPF,
        income_class=_enum("Withholdings", "WithholdingIncomeClass", "ProfessionalActivity"),
        payer_net_turnover=vc.money(case.company.prior_year_net_turnover_cents or 0),
        prior_year_arts_works_gross_income=_zero(),
        prior_year_economic_and_employment_gross_income=_zero(),
        seven_percent_intellectual_property_rate_applies=vc.boolean(False),
        professional_seven_percent_rate_applies=vc.boolean(facts.four_supports_seven_percent),
        pork_or_poultry_fattening_livestock=vc.boolean(False),
        capital_gain_not_computed_under_art_94_1_a=vc.boolean(False),
        income_obtained_in_ceuta_or_melilla_with_deduction=vc.boolean(facts.ceuta_or_melilla_deduction),
        payment_on_account_art_92_8=vc.boolean(False),
    )
    rate = vc.reading_decimal("Withholdings", "FixedWithholdings", fixed, "withholding_rate")
    applied = vc.run(
        "Pf_professional_activity_withholding",
        "PfProfessionalActivityWithholding",
        LIRPF,
        gross_income_paid=vc.money(compensation.gross_cents),
        withholding_rate=vc.decimal(rate.rate_text),
        tax_periods_since_activity_start=vc.integer(facts.start_up_tax_period_index),
        professional_activity_exercised_in_year_before_start=vc.boolean(
            facts.activity_exercised_in_year_before_start
        ),
        start_up_conditions_communicated_to_payer=vc.boolean(facts.start_up_conditions_communicated_to_payer),
        income_obtained_in_ceuta_or_melilla_with_deduction=vc.boolean(facts.ceuta_or_melilla_deduction),
    )
    amount = vc.reading(
        "Pf_professional_activity_withholding",
        "PfProfessionalActivityWithholding",
        applied,
        "withholding_amount",
    )
    return ProfessionalWithholding(
        rate_run=rate,
        amount_run=amount,
        amount_cents=int(amount.value or 0),
        detail=(
            "art. 95.1 RIRPF: tipo aplicado "
            f"{float(applied.applicable_withholding_rate):.4f} sobre los ingresos íntegros, con el "
            "tramo de inicio resuelto por W4-PF-03 y el tipo entregado por W1-18"
        ),
    )


# --------------------------------------------------------------------------- #
# Cadena completa
# --------------------------------------------------------------------------- #


def assess(case: Case) -> Assessment:
    """Ejecuta la cadena estatal y la gallega para el socio del caso en `case.exercise`."""
    person = case.person
    if person.birth_date is None:
        raise ValueError("la cadena del IRPF necesita la fecha de nacimiento (art. 57 LIRPF)")

    notes: list[str] = []
    values: dict[str, vc.ScopeRun] = {}

    # ------------------------------------------------------------------ #
    # 1. Rentas del trabajo (arts. 17-20) e imputación temporal
    # ------------------------------------------------------------------ #
    employment_cents = 0
    business_net_cents = 0
    withholding_cents: int | None = 0
    professional: ProfessionalWithholding | None = None
    social_security_flow_cents = 0
    company_ss_cents = 0
    imputation: Imputation | None = None
    if case.compensation is not None and case.professional_activity_applicable:
        # Canal factura: la renta es de actividad económica (arts. 27-32 LIRPF). Su neto lo declara
        # el hecho y la ruta no reimplementa la cadena de gastos ni las reducciones; sin el hecho,
        # cero no es un valor por defecto y la cuota se publica `unavailable`.
        if case.business_income_cents is None:
            raise FactsIncomplete(
                "el canal factura es renta de actividad económica y no consta su renta neta "
                "(arts. 27-32 LIRPF): no se asume cero ni se reutiliza el bruto como renta del trabajo"
            )
        accrual = case.compensation.accrual_date
        if accrual is None or accrual.year != case.exercise:
            raise FactsIncomplete(
                "la renta de actividad se imputa al ejercicio de su devengo y los hechos la sitúan "
                f"fuera de {case.exercise}: ese ejercicio no forma parte de los hechos aportados"
            )
        business_net_cents = case.business_income_cents
        professional = professional_withholding(case)
        withholding_cents = professional.amount_cents
        social_security_flow_cents = case.compensation.social_security_cents
        notes.append(
            "renta de actividad profesional declarada como neta (arts. 27-32 LIRPF); la retención "
            f"del art. 95.1 la calcula la cadena: {professional.detail}"
        )
    elif case.compensation is not None:
        imputation = impute_income(case, case.compensation.exigibility_date)
        if imputation.imputed_tax_year == case.exercise:
            employment_cents = case.compensation.gross_cents or 0
            withholding_cents = case.compensation.withholding_cents
            company_ss_cents = case.compensation.social_security_cents
            notes.append(
                f"retribución del trabajo imputada a {case.exercise} por exigibilidad "
                f"({case.compensation.exigibility_date.isoformat()})"
            )
        else:
            notes.append(
                "retribución del trabajo NO imputada a "
                f"{case.exercise}: el art. 14 la sitúa en {imputation.imputed_tax_year} "
                f"(exigibilidad {case.compensation.exigibility_date.isoformat()}); ese ejercicio "
                "no forma parte de los hechos aportados"
            )

    gross = vc.run(
        "Employment_gross",
        "GrossEmploymentIncome",
        LIRPF,
        monetary_compensations=vc.money(employment_cents),
        taxable_travel_and_subsistence_allowances=_zero(),
        reclassified_as_business_income=vc.boolean(False),
        in_kind_income=_zero(),
    )
    values["gross_employment_income"] = vc.reading(
        "Employment_gross", "GrossEmploymentIncome", gross, "gross_employment_income"
    )

    expenses = vc.run(
        "Employment_net",
        "DeductibleEmploymentExpenses",
        LIRPF,
        gross_employment_income=vc.money(employment_cents),
        social_security_contributions=vc.money(company_ss_cents),
        passive_rights_deductions=_zero(),
        orphan_school_contributions=_zero(),
        union_fees=_zero(),
        professional_college_fees=_zero(),
        legal_defence_expenses=_zero(),
        disability_level=_enum("Fiscal_types", "DisabilityLevel", "None"),
        active_worker=vc.boolean(employment_cents > 0),
        requires_assistance_or_reduced_mobility=vc.boolean(False),
        unemployed_registered_at_employment_office=vc.boolean(False),
        relocation_requires_change_of_residence=vc.boolean(False),
        relocation_period_offset=vc.option(None),
    )
    values["deductible_employment_expenses"] = vc.reading(
        "Employment_net", "DeductibleEmploymentExpenses", expenses, "deductible_employment_expenses"
    )

    reduction = vc.run(
        "Employment_net",
        "EmploymentIncomeReduction",
        LIRPF,
        gross_employment_income=vc.money(employment_cents),
        expenses_excluding_other_expenses=expenses.expenses_excluding_other_expenses,
        non_employment_income_excluding_exempt=_zero(),
    )
    values["employment_income_reduction"] = vc.reading(
        "Employment_net", "EmploymentIncomeReduction", reduction, "employment_income_reduction"
    )

    net_employment = vc.run(
        "Employment_net",
        "NetEmploymentIncome",
        LIRPF,
        gross_employment_income=vc.money(employment_cents),
        deductible_employment_expenses=expenses.deductible_employment_expenses,
        employment_income_reduction=reduction.employment_income_reduction,
    )
    values["net_employment_income"] = vc.reading(
        "Employment_net", "NetEmploymentIncome", net_employment, "net_employment_income"
    )

    # ------------------------------------------------------------------ #
    # 2. Ganancia patrimonial con el mínimo del art. 37.1.b)
    # ------------------------------------------------------------------ #
    gain_cents = 0
    if case.imputed_savings_capital_gain_cents is not None:
        # Art. 14.2.d) y ADR 060: la renta del ejercicio la publica el *scope* del reparto por
        # exigibilidad. No se recalcula aquí y no se suma a la ganancia de la alteración, que
        # pertenece a otro ejercicio (art. 14.1.c).
        gain_cents = case.imputed_savings_capital_gain_cents
        notes.append(
            "renta del ahorro imputada al ejercicio por el reparto del art. 14.2.d) "
            f"({gain_cents / 100:.2f}); la ganancia de la alteración no se añade a este ejercicio"
        )
    elif case.transmission is not None:
        t = case.transmission
        result = vc.run(
            "Capital_gains_rules",
            "CapitalGainOrLoss",
            LIRPF,
            asset_kind=_enum("Capital_gains_rules", "CapitalAssetKind", "UnlistedSecurity"),
            is_transmission=vc.boolean(True),
            acquisition_title=_enum("Capital_gains_rules", "TransferTitle", "Onerous"),
            transmission_title=_enum("Capital_gains_rules", "TransferTitle", "Onerous"),
            acquisition_amount=vc.money(t.acquisition_amount_cents or 0),
            isd_acquisition_value=_zero(),
            acquisition_market_value=_zero(),
            investment_and_improvement_costs=vc.money(t.investment_and_improvement_cents),
            acquisition_expenses_and_taxes=vc.money(t.acquisition_expenses_cents),
            amortizations=_zero(),
            transmission_amount=vc.money(t.price_cents or 0),
            isd_transmission_value=_zero(),
            normal_market_value=vc.money(t.price_cents or 0),
            transmission_expenses_and_taxes=vc.money(t.transmission_expenses_cents),
            quotation_value=_zero(),
            net_equity_value=vc.money(t.net_equity_portion_cents or 0),
            three_year_average_results=vc.money(t.three_year_average_portion_cents or 0),
            independent_parties_price_evidence=vc.boolean(t.independent_parties_price_evidence),
        )
        values["capital_gain_or_loss"] = vc.reading(
            "Capital_gains_rules", "CapitalGainOrLoss", result, "capital_gain_or_loss"
        )
        gain_cents = int(result.capital_gain_or_loss)
        notes.append(
            "ganancia patrimonial de la transmisión onerosa de participaciones no cotizadas "
            f"({gain_cents / 100:.2f}) con el mínimo del art. 37.1.b) aplicado por el módulo"
        )

    # ------------------------------------------------------------------ #
    # 3. Capital mobiliario (arts. 25-26): el caso no lo tiene
    # ------------------------------------------------------------------ #
    movable_gross = vc.run(
        "Movable_capital_income",
        "SavingsMovableCapital",
        LIRPF,
        profit_participation_income=_zero(),
        share_premium_distribution_amount=_zero(),
        share_acquisition_value=_zero(),
        share_premium_from_unlisted_securities=vc.boolean(False),
        equity_value_of_last_closed_year=_zero(),
        benefits_distributed_from_equity_reserves=_zero(),
        unavailable_reserves_generated_after_acquisition=_zero(),
        interest_income=vc.money(case.movable_capital_income_cents),
        price_deferral_consideration=_zero(),
        deferred_price_in_habitual_economic_activity=vc.boolean(False),
        debt_securities_transfer_value=_zero(),
        debt_securities_acquisition_value=_zero(),
        debt_securities_accessory_expenses=_zero(),
        transmission_by_reason_of_death=vc.boolean(False),
        gratuitous_inter_vivos_transmission=vc.boolean(False),
        capitalization_insurance_and_annuity_income=_zero(),
    )
    values["gross_savings_movable_capital_income"] = vc.reading(
        "Movable_capital_income", "SavingsMovableCapital", movable_gross, "gross_savings_movable_capital_income"
    )
    movable = vc.run(
        "Movable_capital_income",
        "NetMovableCapitalIncome",
        LIRPF,
        gross_movable_capital_income=movable_gross.gross_savings_movable_capital_income,
        gross_general_movable_capital_income=_zero(),
        administration_and_deposit_expenses=_zero(),
        assistance_technical_and_lease_expenses=_zero(),
        generation_period_exceeds_two_years=vc.boolean(False),
        irregularly_obtained_in_time=vc.boolean(False),
        accrued_in_single_tax_period=vc.boolean(False),
    )
    values["net_movable_capital_income"] = vc.reading(
        "Movable_capital_income", "NetMovableCapitalIncome", movable, "net_movable_capital_income"
    )

    # ------------------------------------------------------------------ #
    # 4. Bases imponibles (arts. 44-49)
    # ------------------------------------------------------------------ #
    general_base = vc.run(
        "Tax_bases_integration",
        "GeneralTaxBase",
        LIRPF,
        net_employment_income=net_employment.net_employment_income,
        net_real_estate_income=_zero(),
        net_general_movable_capital_income=_zero(),
        business_net_income_after_reductions=vc.money(business_net_cents),
        imputed_real_estate_income=_zero(),
        cfc_imputed_income=_zero(),
        image_rights_imputed_income=_zero(),
        tax_haven_iic_imputed_income=_zero(),
        corporate_transparency_imputed_income=_zero(),
        excess_related_party_income=_zero(),
        general_capital_gain_or_loss=_zero(),
        pending_capital_losses_from_prior_years=vc.money(case.pending_general_capital_losses_cents),
    )
    values["general_tax_base"] = vc.reading(
        "Tax_bases_integration", "GeneralTaxBase", general_base, "general_tax_base"
    )
    savings_base = vc.run(
        "Tax_bases_integration",
        "SavingsTaxBase",
        LIRPF,
        net_movable_capital_income=movable.net_movable_capital_income,
        excess_related_party_income=_zero(),
        savings_capital_gain_or_loss=vc.money(gain_cents),
        pending_movable_capital_income_loss_from_prior_years=vc.money(
            case.pending_movable_capital_losses_cents
        ),
        pending_savings_capital_loss_from_prior_years=vc.money(
            case.pending_savings_capital_losses_cents
        ),
    )
    values["savings_tax_base"] = vc.reading(
        "Tax_bases_integration", "SavingsTaxBase", savings_base, "savings_tax_base"
    )

    # ------------------------------------------------------------------ #
    # 5. Base liquidable (arts. 50-55) y mínimos (arts. 56-61 y Galicia)
    # ------------------------------------------------------------------ #
    taxable = vc.run(
        "Tax_base_reductions",
        "TaxableBases",
        LIRPF,
        general_tax_base=general_base.general_tax_base,
        savings_tax_base=savings_base.savings_tax_base,
        filing_mode=_enum("Fiscal_types", "FilingMode", "Individual"),
        family_unit_modality=_enum("Joint_filing", "FamilyUnitModality", "NotInFamilyUnit"),
        lives_with_parent_of_a_member_child=vc.boolean(False),
        prevision_social_reduction=_zero(),
        disability_plan_reduction=_zero(),
        protected_patrimony_reduction=_zero(),
        compensatory_pension_and_alimony_reduction=_zero(),
        professional_athletes_mutuality_reduction=_zero(),
    )
    values["general_taxable_base"] = vc.reading(
        "Tax_base_reductions", "TaxableBases", taxable, "general_taxable_base"
    )
    values["savings_taxable_base"] = vc.reading(
        "Tax_base_reductions", "TaxableBases", taxable, "savings_taxable_base"
    )

    birth = person.birth_date
    taxpayer_minimum = vc.run(
        "Minimo_personal",
        "TaxpayerPersonalAllowance",
        LIRPF,
        taxpayer_birth_date=vc.date(birth.year, birth.month, birth.day),
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
    )
    values["taxpayer_personal_allowance"] = vc.reading(
        "Minimo_personal", "TaxpayerPersonalAllowance", taxpayer_minimum, "taxpayer_personal_allowance"
    )

    # El caso no tiene descendientes ni ascendientes ni discapacidad: se piden al módulo igualmente
    # (con listas vacías y el grado `None`) para que el cero sea una salida, no una suposición.
    descendants = vc.run(
        "Minimo_personal",
        "DescendantsAllowance",
        LIRPF,
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
        descendants=vc.array([]),
    )
    ascendants = vc.run(
        "Minimo_personal",
        "AscendantsAllowance",
        LIRPF,
        period_start=vc.date(case.exercise, 1, 1),
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
        ascendants=vc.array([]),
    )
    disability = vc.run(
        "Minimo_personal",
        "DisabilityAllowance",
        LIRPF,
        period_start=vc.date(case.exercise, 1, 1),
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
        contributor_disability_level=_enum("Fiscal_types", "DisabilityLevel", "None"),
        contributor_requires_assistance_or_reduced_mobility=vc.boolean(False),
        descendants=vc.array([]),
        ascendants=vc.array([]),
    )

    galicia_taxpayer = vc.run(
        "Galicia_minimum",
        "GaliciaTaxpayerAllowance",
        CCAA,
        taxpayer_birth_date=vc.date(birth.year, birth.month, birth.day),
        accrual_date=vc.date(case.accrual_date.year, case.accrual_date.month, case.accrual_date.day),
    )
    galicia_minimum = vc.run(
        "Galicia_minimum",
        "GaliciaPersonalAndFamilyAllowance",
        CCAA,
        regional_taxpayer_personal_allowance=galicia_taxpayer.regional_taxpayer_personal_allowance,
        regional_descendants_allowance=_zero(),
        regional_ascendants_allowance=_zero(),
        regional_disability_allowance=_zero(),
    )
    values["regional_personal_and_family_allowance"] = vc.reading(
        "Galicia_minimum",
        "GaliciaPersonalAndFamilyAllowance",
        galicia_minimum,
        "regional_personal_and_family_allowance",
    )

    # ------------------------------------------------------------------ #
    # 6. Cuota gallega (arts. 73-77). Se le pasa el mínimo estatal SIN el ajuste del art. 56.3,
    #    porque el ajuste es justo la diferencia que el propio *scope* publica.
    # ------------------------------------------------------------------ #
    state_minimum_before_adjustment = vc.money(
        int(taxpayer_minimum.taxpayer_personal_allowance)
        + int(descendants.descendants_allowance)
        + int(ascendants.ascendants_allowance)
        + int(disability.disability_allowance)
    )
    galicia = vc.run(
        "Galicia_tax_liability",
        "GaliciaTaxLiability",
        CCAA,
        regional_personal_and_family_allowance=galicia_minimum.regional_personal_and_family_allowance,
        state_personal_and_family_allowance=state_minimum_before_adjustment,
        general_taxable_base=taxable.general_taxable_base,
        savings_taxable_base=taxable.savings_taxable_base,
        food_annuities_to_children=_zero(),
        children_entitled_to_descendants_allowance=vc.boolean(False),
        article_68_2_to_68_5_deductions=_zero(),
        regional_deductions=vc.array([]),
    )
    values["regional_allowance_adjustment"] = vc.reading(
        "Galicia_tax_liability", "GaliciaTaxLiability", galicia, "regional_allowance_adjustment"
    )
    values["regional_general_gross_tax"] = vc.reading(
        "Galicia_tax_liability", "GaliciaTaxLiability", galicia, "regional_general_gross_tax"
    )
    values["regional_savings_gross_tax"] = vc.reading(
        "Galicia_tax_liability", "GaliciaTaxLiability", galicia, "regional_savings_gross_tax"
    )
    values["regional_net_tax_liability"] = vc.reading(
        "Galicia_tax_liability", "GaliciaTaxLiability", galicia, "regional_net_tax_liability"
    )

    total_minimum = vc.run(
        "Minimo_personal",
        "TotalPersonalAndFamilyAllowance",
        LIRPF,
        taxpayer_personal_allowance=taxpayer_minimum.taxpayer_personal_allowance,
        descendants_allowance=descendants.descendants_allowance,
        ascendants_allowance=ascendants.ascendants_allowance,
        disability_allowance=disability.disability_allowance,
        regional_allowance_adjustment=galicia.regional_allowance_adjustment,
    )
    values["state_personal_and_family_allowance"] = vc.reading(
        "Minimo_personal",
        "TotalPersonalAndFamilyAllowance",
        total_minimum,
        "state_personal_and_family_allowance",
    )

    # ------------------------------------------------------------------ #
    # 7. Cuota íntegra y líquida estatal (arts. 62 a 67 y deducciones de los arts. 68 y 69)
    # ------------------------------------------------------------------ #
    state_gross = vc.run(
        "State_gross_tax",
        "StateGrossTax",
        LIRPF,
        general_taxable_base=taxable.general_taxable_base,
        savings_taxable_base=taxable.savings_taxable_base,
        state_personal_and_family_allowance=total_minimum.state_personal_and_family_allowance,
        food_annuities_to_children=_zero(),
        children_entitled_to_descendants_allowance=vc.boolean(False),
    )
    for name in ("general_base_gross_tax", "savings_base_gross_tax", "state_gross_tax"):
        values[name] = vc.reading("State_gross_tax", "StateGrossTax", state_gross, name)

    state_net = vc.run(
        "State_deductions",
        "StateNetTaxLiability",
        LIRPF,
        state_gross_tax=state_gross.state_gross_tax,
        article_68_1_and_68_6_deductions=_zero(),
        article_68_2_to_68_5_deductions=_zero(),
        energy_efficiency_housing_deduction=_zero(),
        electric_vehicle_and_charging_point_deduction=_zero(),
    )
    for name in ("state_net_tax_liability", "state_net_tax_liability_after_additional_state_deductions"):
        values[name] = vc.reading("State_deductions", "StateNetTaxLiability", state_net, name)

    # ------------------------------------------------------------------ #
    # 8. Integrador del Modelo 100 (art. 96): cierra la cuota diferencial
    # ------------------------------------------------------------------ #
    declaration = vc.run(
        "Filing_obligation_and_modelo100",
        "Modelo100StateReturn",
        LIRPF,
        net_employment_income=net_employment.net_employment_income,
        net_real_estate_income=_zero(),
        net_general_movable_capital_income=_zero(),
        business_net_income_after_reductions=vc.money(business_net_cents),
        imputed_real_estate_income=_zero(),
        cfc_imputed_income=_zero(),
        image_rights_imputed_income=_zero(),
        tax_haven_iic_imputed_income=_zero(),
        corporate_transparency_imputed_income=_zero(),
        excess_related_party_income=_zero(),
        general_capital_gain_or_loss=_zero(),
        pending_capital_losses_from_prior_years=vc.money(case.pending_general_capital_losses_cents),
        net_movable_capital_income=movable.net_movable_capital_income,
        savings_capital_gain_or_loss=vc.money(gain_cents),
        pending_movable_capital_income_loss_from_prior_years=vc.money(
            case.pending_movable_capital_losses_cents
        ),
        pending_savings_capital_loss_from_prior_years=vc.money(case.pending_savings_capital_losses_cents),
        filing_mode=_enum("Fiscal_types", "FilingMode", "Individual"),
        family_unit_modality=_enum("Joint_filing", "FamilyUnitModality", "NotInFamilyUnit"),
        lives_with_parent_of_a_member_child=vc.boolean(False),
        prevision_social_reduction=_zero(),
        disability_plan_reduction=_zero(),
        protected_patrimony_reduction=_zero(),
        compensatory_pension_and_alimony_reduction=_zero(),
        professional_athletes_mutuality_reduction=_zero(),
        state_personal_and_family_allowance=total_minimum.state_personal_and_family_allowance,
        food_annuities_to_children=_zero(),
        children_entitled_to_descendants_allowance=vc.boolean(False),
        article_68_1_and_68_6_deductions=_zero(),
        article_68_2_to_68_5_deductions=_zero(),
        energy_efficiency_housing_deduction=_zero(),
        electric_vehicle_and_charging_point_deduction=_zero(),
        regional_general_gross_tax=galicia.regional_general_gross_tax,
        regional_savings_gross_tax=galicia.regional_savings_gross_tax,
        regional_net_tax_liability=galicia.regional_net_tax_liability,
        foreign_tax_paid_general=_zero(),
        foreign_tax_paid_savings=_zero(),
        foreign_income_general=_zero(),
        foreign_income_savings=_zero(),
        positive_income_components_general=_zero(),
        positive_income_components_savings=_zero(),
        article_91_and_92_deductions=_zero(),
        withholdings_art_99_11=_zero(),
        prior_regime_payments_on_residence_change=_zero(),
        withholdings_and_payments_on_account=vc.money(withholding_cents or 0),
        maternity_deduction_against_final_tax_due=_zero(),
        large_family_and_disability_deduction_against_final_tax_due=_zero(),
    )
    for name in (
        "state_gross_tax",
        "state_net_tax_liability",
        "total_gross_tax",
        "total_net_tax_liability",
        "payments_on_account",
        "final_tax_due",
        "self_assessment_result",
    ):
        values[f"modelo100_{name}"] = vc.reading(
            "Filing_obligation_and_modelo100", "Modelo100StateReturn", declaration, name
        )

    # ------------------------------------------------------------------ #
    # 9. Identidades que la cadena tiene que cumplir (no son reglas nuevas)
    # ------------------------------------------------------------------ #
    invariants: list[str] = []
    general_gross = int(state_gross.general_base_gross_tax)
    savings_gross = int(state_gross.savings_base_gross_tax)
    state_total = int(state_gross.state_gross_tax)
    if general_gross + savings_gross != state_total:
        raise ValueError(
            "art. 62: la cuota íntegra estatal no es la suma de general y ahorro "
            f"({general_gross} + {savings_gross} != {state_total})"
        )
    invariants.append("art. 62: cuota íntegra estatal = cuota general + cuota del ahorro")

    total_net = int(state_net.state_net_tax_liability) + int(galicia.regional_net_tax_liability)
    if total_net != int(declaration.total_net_tax_liability):
        raise ValueError(
            "art. 79: la cuota líquida total no coincide con la del integrador "
            f"({total_net} != {int(declaration.total_net_tax_liability)})"
        )
    invariants.append("art. 79: cuota líquida total = estatal + autonómica (Modelo 100)")

    if int(declaration.total_gross_tax) != state_total + int(galicia.regional_general_gross_tax) + int(
        galicia.regional_savings_gross_tax
    ):
        raise ValueError("art. 62/73: la cuota íntegra total no coincide con las dos cadenas")
    invariants.append("arts. 62 y 73: cuota íntegra total = estatal + autonómica")

    if withholding_cents is None:
        notes.append(
            "la cuota diferencial no se cierra: falta la retención del art. 95.1 RIRPF y no se "
            "supone un tipo (W4-PF-03)"
        )
    elif int(declaration.final_tax_due) != total_net - withholding_cents:
        raise ValueError(
            "art. 79 y 99: la cuota diferencial no es la cuota líquida menos las retenciones "
            f"({int(declaration.final_tax_due)} != {total_net - withholding_cents})"
        )
    else:
        invariants.append("art. 79 con art. 99: cuota diferencial = cuota líquida − retenciones")

    # ------------------------------------------------------------------ #
    # 10. Términos (solo los dos IRPF: el resto va por `vertical_ports`)
    # ------------------------------------------------------------------ #
    basis = (
        f"base general {int(taxable.general_taxable_base) / 100:.2f} y base del ahorro "
        f"{int(taxable.savings_taxable_base) / 100:.2f}; mínimo estatal "
        f"{int(total_minimum.state_personal_and_family_allowance) / 100:.2f} y gallego "
        f"{int(galicia_minimum.regional_personal_and_family_allowance) / 100:.2f}"
    )
    terms = (
        states.Term(
            tax="irpf_estatal",
            actor=person.id,
            exercise=case.exercise,
            state=states.State.DETERMINED,
            amount_cents=int(state_net.state_net_tax_liability),
            evidence=(
                values["state_gross_tax"].evidence(f"art. 62-66: cuota íntegra estatal. {basis}"),
                values["state_net_tax_liability"].evidence(
                    "art. 67: cuota líquida estatal (deducciones de los arts. 68 y 69)"
                ),
            ),
            label="cuota líquida estatal (art. 67 LIRPF, con las deducciones de los arts. 68 y 69)",
        ),
        states.Term(
            tax="irpf_autonomico",
            actor=person.id,
            exercise=case.exercise,
            state=states.State.DETERMINED,
            amount_cents=int(galicia.regional_net_tax_liability),
            evidence=(
                values["regional_general_gross_tax"].evidence(f"art. 73-77 LIRPF y art. 4 del Decreto Legislativo 1/2011. {basis}"),
                values["regional_net_tax_liability"].evidence("art. 77: cuota líquida autonómica gallega"),
            ),
            label="cuota líquida autonómica de Galicia (arts. 73-77 LIRPF)",
        ),
    )

    flows: list[states.Flow] = []
    if withholding_cents:
        flows.append(
            states.Flow(
                actor=person.id,
                exercise=case.exercise,
                concept="retencion",
                amount_cents=withholding_cents,
                counted_in_burden=False,
                detail=(
                    "art. 99 LIRPF: minora la cuota diferencial; ya está dentro de la cuota líquida"
                    + (f" ({professional.detail})" if professional is not None else "")
                ),
            )
        )
    if social_security_flow_cents:
        # Canal factura: la cotización la paga el propio contribuyente y es un flujo de caja, no
        # una carga añadida. La cuota marginal de RETA sigue sin módulo (G-05): aquí solo se
        # publica el importe que los hechos acreditan.
        flows.append(
            states.Flow(
                actor=person.id,
                exercise=case.exercise,
                concept="cotizacion_ss",
                amount_cents=social_security_flow_cents,
                counted_in_burden=False,
                detail=(
                    "cotización acreditada por los hechos: es caja del actor y gasto de la actividad; "
                    "la cuota marginal de RETA sigue bloqueada (G-05)"
                ),
            )
        )
    if case.compensation is not None and case.compensation.invoice_recoverable_iva_cents:
        flows.append(
            states.Flow(
                actor=case.company.id,
                exercise=case.exercise,
                concept="iva_repercutido_recuperable",
                amount_cents=case.compensation.invoice_recoverable_iva_cents,
                counted_in_burden=False,
                detail="art. 24.2 LIRPF y arts. 92-104 LIVA: IVA deducible, no es coste del actor",
            )
        )

    return Assessment(
        actor=person.id,
        exercise=case.exercise,
        values=values,
        terms=terms,
        flows=tuple(flows),
        notes=tuple(notes),
        invariants=tuple(invariants),
    )
