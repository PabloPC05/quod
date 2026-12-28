"""IRPF foral 2026 individual para trabajo ordinario y ahorro, en céntimos.

La residencia y la edad al devengo vienen determinadas por el llamador. El ahorro
es rendimiento mobiliario neto ya clasificado. Se excluyen pérdidas, rendimientos
irregulares, otras rentas, reducciones de base y deducciones ajenas al perfil.
Solo se necesita el paquete ccaa_2026 de clerk build.
"""

from __future__ import annotations

import importlib
from dataclasses import dataclass
from typing import Any, Literal

import vertical_catala as vc
import vertical_coverage as coverage
from vertical_states import Evidence

Territory = Literal["BI", "NA", "VI"]
CoverageState = Literal["auditado", "contrastado"]
_PACKAGE = "ccaa_2026"


class UnsupportedForalTerritory(ValueError):
    """El territorio solicitado carece de una cadena foral conectada."""


def _nonnegative(name: str, value: int) -> None:
    if type(value) is not int or value < 0:
        raise ValueError(f"{name} debe ser un entero no negativo")


@dataclass(frozen=True)
class _EmploymentFacts:
    gross_employment_income_cents: int
    taxpayer_age: int
    social_security_contributions_cents: int = 0
    savings_income_cents: int = 0
    withholdings_cents: int = 0

    def __post_init__(self) -> None:
        _nonnegative("gross_employment_income_cents", self.gross_employment_income_cents)
        _nonnegative("taxpayer_age", self.taxpayer_age)
        _nonnegative("social_security_contributions_cents", self.social_security_contributions_cents)
        _nonnegative("savings_income_cents", self.savings_income_cents)
        _nonnegative("withholdings_cents", self.withholdings_cents)
        if self.social_security_contributions_cents > self.gross_employment_income_cents:
            raise ValueError("El perfil no admite cotizaciones superiores al salario")


@dataclass(frozen=True)
class _BasqueIrpfFacts(_EmploymentFacts):
    descendant_ages: tuple[int, ...] = ()
    ascendants_sharing_the_deduction: int = 1

    def __post_init__(self) -> None:
        super().__post_init__()
        for age in self.descendant_ages:
            _nonnegative("descendant_ages", age)
        _nonnegative("ascendants_sharing_the_deduction", self.ascendants_sharing_the_deduction)
        if not self.ascendants_sharing_the_deduction:
            raise ValueError("Se necesita al menos un ascendiente")


@dataclass(frozen=True)
class BizkaiaIrpfFacts(_BasqueIrpfFacts):
    """Descendientes convivientes sin rentas, declaración propia ni discapacidad."""


@dataclass(frozen=True)
class AlavaIrpfFacts(_BasqueIrpfFacts):
    """Devengo el 31 de diciembre, sin viudedad, discapacidad ni ventajas rurales.

    Descendientes convivientes en orden familiar, sin rentas, declaración propia
    ni obligación de declarar, con derecho por grado. Si hay descendientes, el
    llamador debe aportar el SMI anual (ADR 081).
    """

    minimum_wage_cents: int | None = None

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.minimum_wage_cents is not None:
            _nonnegative("minimum_wage_cents", self.minimum_wage_cents)
        if self.minimum_wage_cents == 0 or (self.descendant_ages and self.minimum_wage_cents is None):
            raise ValueError("Se requiere minimum_wage_cents positivo para la deducción familiar")


@dataclass(frozen=True)
class NavarraDescendant:
    """Descendiente soltero conviviente, sin discapacidad, del grado más cercano."""

    age: int
    ordinal: int
    under_three_or_adopted: bool
    income_cents: int = 0
    international_adoption: bool = False
    taxpayers_sharing_deduction: int = 1

    def __post_init__(self) -> None:
        _nonnegative("age", self.age)
        _nonnegative("income_cents", self.income_cents)
        _nonnegative("ordinal", self.ordinal)
        _nonnegative("taxpayers_sharing_deduction", self.taxpayers_sharing_deduction)
        if not self.ordinal or not self.taxpayers_sharing_deduction:
            raise ValueError("El ordinal y el número de contribuyentes deben ser positivos")
        if not all(type(v) is bool for v in (self.under_three_or_adopted, self.international_adoption)):
            raise TypeError("Las circunstancias del descendiente deben ser booleanas")


@dataclass(frozen=True)
class NavarraIrpfFacts(_EmploymentFacts):
    """Trabajo activo. El IPREM anual es un dato externo si hay descendientes."""

    disability_level: Literal["None", "Between33And65", "AtLeast65"] = "None"
    descendants: tuple[NavarraDescendant, ...] = ()
    iprem_cents: int | None = None

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.iprem_cents is not None:
            _nonnegative("iprem_cents", self.iprem_cents)
        if self.descendants and not self.iprem_cents:
            raise ValueError("Se requiere iprem_cents para el mínimo familiar")


@dataclass(frozen=True)
class ForalIrpfResult:
    """Importes de los scopes. None identifica conceptos ajenos al territorio."""

    territory: Territory
    coverage_state: CoverageState
    trace: tuple[Evidence, ...]
    gross_employment_income_cents: int
    net_employment_income_cents: int
    general_tax_base_cents: int
    savings_tax_base_cents: int
    general_taxable_base_cents: int
    savings_taxable_base_cents: int
    general_gross_tax_cents: int
    savings_gross_tax_cents: int
    gross_tax_cents: int
    total_deductions_cents: int
    net_tax_cents: int
    differential_tax_cents: int
    employment_bonus_cents: int | None = None
    gross_tax_after_reduction_cents: int | None = None
    age_deduction_cents: int | None = None
    descendants_deduction_cents: int | None = None
    work_deduction_cents: int | None = None
    personal_minimum_deduction_cents: int | None = None
    family_minimum_deduction_cents: int | None = None


class _Chain:
    """Una lectura de la matriz por liquidación y evidencia por salida monetaria."""

    def __init__(self) -> None:
        vc.ensure(_PACKAGE)
        # Los constructores vc.money y vc.enum requieren además lirpf_2026.
        self.rt = importlib.import_module("catala_runtime")
        self.types = vc.module("Fiscal_types", _PACKAGE)
        self.money = vc.module("Money_en", _PACKAGE)
        self.entries = coverage.load()
        self.trace: list[Evidence] = []
        self._coverage_state: CoverageState | None = None

    @property
    def coverage_state(self) -> CoverageState:
        if self._coverage_state is None:
            raise vc.ScopeError("No se ha ejecutado ningún scope foral")
        return self._coverage_state

    def enum(self, cls: Any, label: str) -> Any:
        for member in cls.Code:
            if member.label == label:
                return cls(member, self.rt.Unit())
        raise ValueError(f"Variante desconocida de {cls.name}: {label!r}")

    def total(self, *amounts: Any) -> Any:
        return self.money.sum(self.rt.Array(amounts))

    def run(self, module: str, scope: str, **inputs: Any) -> Any:
        state = coverage.state_of(vc.relative_module_path(module), self.entries)
        if state != "auditado" and not (state == "contrastado" and module.startswith("Alava_")):
            raise vc.ScopeError(f"{module}: cobertura no admitida {state!r}")
        result = vc.run(module, scope, _PACKAGE, **inputs)
        # Una auditoría posterior en la cadena no eleva el estado de los demás módulos.
        if self._coverage_state is None or state == "contrastado":
            self._coverage_state = state
        for output in result.fields:
            value = getattr(result, output)
            if isinstance(value, self.rt.Money):
                run = vc.ScopeRun(module, scope, output, int(value), coverage_state=state)
                self.trace.append(run.evidence("IRPF foral individual 2026"))
        return result


def _alava_birth_date(rt: Any, age: int) -> Any:
    # Fecha representativa de la edad cumplida al 31 de diciembre, único devengo del perfil.
    return rt.Date((2026 - age, 12, 31))


def _alava_family_deductions(
    chain: _Chain, facts: AlavaIrpfFacts, accrual: Any, income: Any,
) -> tuple[Any, Any]:
    rt = chain.rt
    zero, no = rt.Money(0), rt.Bool(False)
    if facts.minimum_wage_cents is None:
        # Sin descendientes ni discapacidad, no hay partidas familiares que aportar.
        return zero, zero
    family = vc.module("Alava_family_deductions", _PACKAGE)

    def member(age: int, *, taxpayer: bool = False) -> Any:
        return family.AlavaFamilyMember(
            relation=chain.enum(family.AlavaFamilyRelation, "Taxpayer" if taxpayer else "Descendant"),
            birth_date=_alava_birth_date(rt, age), deceased_on=rt.Option(None),
            coexists_with_taxpayer=rt.Bool(not taxpayer),
            annual_non_exempt_income=income if taxpayer else zero,
            other_family_unit_above_minimum_wage=no, files_own_tax_return=rt.Bool(taxpayer),
            must_file_tax_return=no, entitled_ascendant_degree=rt.Bool(not taxpayer),
            ascendants_sharing_the_deduction=rt.Integer(facts.ascendants_sharing_the_deduction),
            judicial_support_exclusive=no, judicial_support_shared=no,
            disability_percentage=rt.Decimal("0"), dependency_grade=rt.Integer(0),
            kinship_degree=rt.Integer(0 if taxpayer else 1), eligible_residential_care_paid=no,
            disability_deduction_assigned_here=no, taxpayers_sharing_the_deduction=rt.Integer(1),
        )

    members = [member(facts.taxpayer_age, taxpayer=True), *(member(a) for a in facts.descendant_ages)]
    result = chain.run(
        "Alava_family_deductions", "AlavaFamilyDeductions",
        accrual_date=accrual, family_members=rt.Array(members),
        minimum_wage=rt.Money(facts.minimum_wage_cents),
        residence_in_alava_municipality=rt.Bool(True), municipality_population=rt.Integer(0),
        main_interests_in_municipality=no,
    )
    return result.descendants_deduction, result.disability_or_dependency_deduction


def assess_alava_irpf(facts: AlavaIrpfFacts) -> ForalIrpfResult:
    if not isinstance(facts, AlavaIrpfFacts):
        raise TypeError("VI requiere AlavaIrpfFacts")
    chain = _Chain()
    rt = chain.rt
    zero, no = rt.Money(0), rt.Bool(False)
    accrual = rt.Date((2026, 12, 31))
    birth = _alava_birth_date(rt, facts.taxpayer_age)
    age = chain.run(
        "Fiscal_types", "CompletedAge", birth_date=birth, reference_date=accrual,
    ).completed_age
    savings = rt.Money(facts.savings_income_cents)
    pay = chain.run(
        "Alava_employment_pay", "AlavaEmploymentPay",
        ordinary_cash_pay=rt.Money(facts.gross_employment_income_cents),
        telework_reimbursement=zero, collective_agreement_limit=zero,
        market_value_of_telework_expenses=zero, other_taxable_benefits=zero,
        public_transport_under_agreement=zero, loan_interest_benefit=zero,
        qualifying_loan_interest_benefit=zero, shares_under_g=zero, shares_under_k=zero,
        housing_months=rt.Array([]),
    )
    gross = chain.run(
        "Alava_employment_income", "AlavaEmploymentGrossIncome",
        ordinary_employment_income=pay.ordinary_employment_income,
        employment_income_items=rt.Array([]), regulatory_limit_per_generation_year=zero,
    )
    net = chain.run(
        "Alava_employment_net", "AlavaEmploymentNetIncome",
        gross_employment_income=gross.gross_employment_income,
        social_security_contributions=rt.Money(facts.social_security_contributions_cents),
        mandatory_political_organization_contributions=zero, public_office_income=zero,
        public_office_is_main_income_source=no, included_in_information_return=no,
        relocation_date=rt.Option(None), taxpayer_age=age, three_years_outside_basque_country=no,
        three_year_residence_requirement_met=no, qualifying_job_change_in_time=no,
        qualification_level=rt.Integer(0), work_related_to_qualification=no,
        displaced_worker_regime=no, non_employment_income_in_tax_base=savings, active_worker=rt.Bool(True),
        disability_percentage=rt.Decimal("0"), mobility_limitation_percentage=rt.Decimal("0"),
    )
    listed = chain.run(
        "Alava_listed_securities", "AlavaListedSecuritiesSpecialLevy",
        transmission_value_of_listed_securities=zero, ordinary_listed_capital_gain_or_loss=zero,
        option_for_the_special_levy=no,
    )
    bases = chain.run(
        "Alava_income_integration", "AlavaIncomeIntegration",
        net_employment_income=net.net_employment_income, other_general_income_and_imputations=zero,
        net_business_income=zero, general_capital_gain_or_loss=zero,
        savings_income_balance=savings, other_savings_capital_gain_or_loss=zero,
        listed_gain_or_loss_in_savings=listed.listed_gain_or_loss_in_savings,
        prior_years_business_income_loss=zero, prior_years_general_capital_loss=zero,
        prior_years_savings_income_loss=zero, prior_years_savings_capital_loss=zero,
    )
    reductions = chain.run(
        "Alava_social_security_reductions", "AlavaSocialSecurityReductions",
        personal_contributions=zero, capital_benefit_limited_contributions=zero,
        integrated_capital_benefit_limit=zero, employment_contributions=zero,
        entrepreneur_contributions=zero, proportional_contributions=no,
        self_employed_contributions=zero, retired_before_period=no,
        spouse_general_income=zero, spouse_contributions=zero,
        spouse_retired_before_period=no, prior_personal_excess=zero, prior_employment_excess=zero,
        prior_self_employed_excess=zero, prior_spouse_excess=zero, retired_at_accrual=no,
        spouse_retired_at_accrual=no, disability_plans=rt.Array([]),
    )
    taxable = chain.run(
        "Alava_taxable_base", "AlavaTaxableBase",
        general_tax_base=bases.general_tax_base, savings_tax_base=bases.savings_tax_base,
        judicial_spousal_pension_paid=zero, judicial_non_child_alimony_paid=zero,
        social_security_reduction=reductions.social_security_reduction,
        disabled_person_reduction=reductions.disabled_person_reduction,
        prior_years_negative_general_taxable_base=zero,
    )
    general = chain.run(
        "Alava_scale", "AlavaGeneralScale", general_taxable_base=taxable.general_taxable_base,
        corporate_tax_rate=rt.Decimal("0"), business_gains_in_positive_net_income=zero,
        business_losses_already_deducted=zero, business_loss_offset=bases.business_loss_offset,
    )
    saving = chain.run(
        "Alava_scale", "AlavaSavingsScale", savings_taxable_base=taxable.savings_taxable_base,
    )
    tax = chain.run(
        "Alava_gross_tax", "AlavaGrossTax", general_gross_tax=general.general_gross_tax,
        savings_gross_tax=saving.savings_gross_tax,
        business_tax_reduction=general.business_tax_reduction,
        listed_securities_special_levy=listed.listed_securities_special_levy,
        habitual_residence_in_rural_area=no, rural_area_population=rt.Integer(0),
    )
    descendants, disability = _alava_family_deductions(
        chain, facts, accrual, chain.total(bases.general_tax_base, bases.savings_tax_base),
    )
    senior = chain.run(
        "Alava_age_deduction", "AlavaAgeDeduction", birth_date=birth, accrual_date=accrual,
        general_tax_base=bases.general_tax_base, savings_tax_base=bases.savings_tax_base,
        compensatory_pension_and_alimony_reduction=taxable.compensatory_pension_and_alimony_reduction,
        widow_or_widower=no, final_gender_violence_conviction=no, elect_widowhood_if_both=no,
    )
    liability = chain.run(
        "Alava_settlement", "AlavaTaxLiability", gross_tax=tax.gross_tax,
        descendants_deduction=descendants, disability_or_dependency_deduction=disability,
        age_deduction=senior.age_deduction, widowhood_deduction=senior.widowhood_deduction,
        other_admissible_deductions=zero, taxpayer_age=age, pending_descendant_deductions=rt.Array([]),
    )
    settlement = chain.run(
        "Alava_settlement", "AlavaSettlement", net_tax=liability.net_tax,
        withholdings=rt.Money(facts.withholdings_cents), payments_on_account=zero,
        instalment_payments=zero, special_withholdings=zero, acquired_residence_during_period=no,
        residence_change_withholdings_and_payments=zero,
        non_resident_tax_paid_on_residence_change=zero,
    )
    return ForalIrpfResult(
        territory="VI", coverage_state=chain.coverage_state, trace=tuple(chain.trace),
        gross_employment_income_cents=int(gross.gross_employment_income),
        net_employment_income_cents=int(net.net_employment_income),
        employment_bonus_cents=int(net.employment_bonus),
        general_tax_base_cents=int(bases.general_tax_base),
        savings_tax_base_cents=int(bases.savings_tax_base),
        general_taxable_base_cents=int(taxable.general_taxable_base),
        savings_taxable_base_cents=int(taxable.savings_taxable_base),
        general_gross_tax_cents=int(general.general_gross_tax),
        savings_gross_tax_cents=int(saving.savings_gross_tax),
        gross_tax_after_reduction_cents=int(tax.gross_tax_after_reduction),
        gross_tax_cents=int(tax.gross_tax),
        age_deduction_cents=int(senior.age_deduction),
        descendants_deduction_cents=int(descendants),
        total_deductions_cents=int(liability.total_deductions),
        net_tax_cents=int(liability.net_tax),
        differential_tax_cents=int(settlement.differential_tax),
    )


def assess_bizkaia_irpf(facts: BizkaiaIrpfFacts) -> ForalIrpfResult:
    if not isinstance(facts, BizkaiaIrpfFacts):
        raise TypeError("BI requiere BizkaiaIrpfFacts")
    chain = _Chain()
    rt = chain.rt
    zero, no = rt.Money(0), rt.Bool(False)
    age = rt.Integer(facts.taxpayer_age)
    savings = rt.Money(facts.savings_income_cents)
    employment = vc.module("Bizkaia_employment_income", _PACKAGE)
    # El scope no distingue un tipo «salario». La marca periódica activa la integración íntegra.
    salary = employment.BizkaiaEmploymentIncomeItem(
        kind=chain.enum(employment.BizkaiaEmploymentIncomeKind, "IrregularEmploymentIncome"),
        gross_amount=rt.Money(facts.gross_employment_income_cents),
        generation_period_years=rt.Integer(1), notoriously_irregular=no,
        periodic_or_recurring=rt.Bool(True), stock_option_exercise=no,
    )
    gross = chain.run(
        "Bizkaia_employment_income", "BizkaiaEmploymentGrossIncome",
        taxpayer_age=age, employment_income_items=rt.Array([salary]),
        first_contribution_more_than_two_years_ago=no, premiums_more_than_two_years_ago=no,
        premiums_more_than_five_years_ago=no, more_than_eight_years_since_first_premium=no,
        disability_degree_qualifies=no, regulatory_limit_per_generation_year=zero,
    )
    net = chain.run(
        "Bizkaia_employment_net", "BizkaiaEmploymentNetIncome",
        gross_employment_income=gross.gross_employment_income,
        social_security_contributions=rt.Money(facts.social_security_contributions_cents),
        mandatory_political_organization_contributions=zero, public_office_is_main_income_source=no,
        non_employment_income_in_tax_base=savings,
        disability_level=chain.enum(chain.types.DisabilityLevel, "None"), reduced_mobility=no,
    )
    bases = chain.run(
        "Bizkaia_income_integration", "BizkaiaIncomeIntegration",
        net_employment_income=net.net_employment_income, net_business_income=zero,
        net_real_estate_income=zero, net_movable_capital_income=zero,
        capital_gain_or_loss=zero, imputed_income=zero, savings_income_balance=savings,
        savings_capital_gain_or_loss_balance=zero, prior_years_business_income_loss=zero,
        prior_years_general_capital_loss=zero, prior_years_savings_income_loss=zero,
        prior_years_savings_capital_loss=zero,
    )
    taxable = chain.run(
        "Bizkaia_taxable_base", "BizkaiaTaxableBase",
        general_tax_base=bases.general_tax_base, savings_tax_base=bases.savings_tax_base,
        compensatory_pension_and_alimony_payments=zero, payer_and_recipient_live_together=no,
        social_security_reduction=zero, disabled_person_reduction=zero,
        joint_filing_reduction=zero, prior_years_negative_general_taxable_base=zero,
    )
    general = chain.run(
        "Bizkaia_scale", "BizkaiaGeneralScale", general_taxable_base=taxable.general_taxable_base,
    )
    saving = chain.run(
        "Bizkaia_scale", "BizkaiaSavingsScale", savings_taxable_base=taxable.savings_taxable_base,
    )
    tax = chain.run(
        "Bizkaia_scale", "BizkaiaGrossTax", general_gross_tax=general.general_gross_tax,
        savings_gross_tax=saving.savings_gross_tax, listed_securities_special_levy=zero,
    )
    senior = chain.run(
        "Bizkaia_age_deduction", "BizkaiaAgeDeduction", taxpayer_age=age,
        tax_base=chain.total(bases.general_tax_base, bases.savings_tax_base),
        joint_filing_elected=no,
    )
    family = vc.module("Bizkaia_descendants_deduction", _PACKAGE)
    children = [
        family.BizkaiaDescendant(
            age=rt.Integer(child_age), coexists_with_taxpayer=rt.Bool(True),
            income_above_minimum_wage=no, files_own_tax_return=no,
            generates_disability_deduction=no, shares_family_unit_with_high_income=no,
            alimony_paid=zero, alimony_ordinal_amount=zero,
        )
        for child_age in facts.descendant_ages
    ]
    descendants = chain.run(
        "Bizkaia_descendants_deduction", "BizkaiaDescendantsDeduction",
        # El scope usa el indicador de renta de cada descendiente (aquí, sin rentas).
        descendants=rt.Array(children), minimum_wage=zero,
        ascendants_sharing_the_deduction=rt.Integer(facts.ascendants_sharing_the_deduction),
    )
    deductions = chain.total(senior.age_deduction, descendants.descendants_deduction)
    liability = chain.run(
        "Bizkaia_tax_liability", "BizkaiaTaxLiability", gross_tax=tax.gross_tax,
        general_scale_gross_tax=general.general_gross_tax, total_deductions=deductions,
    )
    settlement = chain.run(
        "Bizkaia_settlement", "BizkaiaSettlement", net_tax=liability.net_tax,
        withholdings_and_payments_on_account=rt.Money(facts.withholdings_cents),
        non_resident_tax_paid_on_residence_change=zero,
        territory=chain.enum(chain.types.BasqueHistoricalTerritory, "Bizkaia"),
    )
    return ForalIrpfResult(
        territory="BI", coverage_state=chain.coverage_state, trace=tuple(chain.trace),
        gross_employment_income_cents=int(gross.gross_employment_income),
        net_employment_income_cents=int(net.net_employment_income),
        employment_bonus_cents=int(net.employment_bonus),
        general_tax_base_cents=int(bases.general_tax_base),
        savings_tax_base_cents=int(bases.savings_tax_base),
        general_taxable_base_cents=int(taxable.general_taxable_base),
        savings_taxable_base_cents=int(taxable.savings_taxable_base),
        general_gross_tax_cents=int(general.general_gross_tax),
        savings_gross_tax_cents=int(saving.savings_gross_tax),
        gross_tax_cents=int(tax.gross_tax),
        gross_tax_after_reduction_cents=int(liability.gross_tax_after_reduction),
        age_deduction_cents=int(senior.age_deduction),
        descendants_deduction_cents=int(descendants.descendants_deduction),
        total_deductions_cents=int(deductions),
        net_tax_cents=int(liability.net_tax),
        differential_tax_cents=int(settlement.differential_tax),
    )


def _navarra_family_minimum(chain: _Chain, facts: NavarraIrpfFacts, income: Any) -> Any:
    rt = chain.rt
    zero, no = rt.Money(0), rt.Bool(False)
    amounts = []
    for child in facts.descendants:
        deduction = chain.run(
            "Navarre_personal_and_family_minimum_deduction", "NavarreFamilyMinimumDeduction",
            ascendant_completed_age=rt.Integer(0), ascendant_income=zero,
            ascendant_gives_right_to_disability_deduction=no,
            descendant_completed_age=rt.Integer(child.age),
            descendant_ordinal=rt.Integer(child.ordinal),
            descendant_income=rt.Money(child.income_cents),
            descendant_under_three_or_adopted=rt.Bool(child.under_three_or_adopted),
            international_adoption=rt.Bool(child.international_adoption),
            relative_disability_level=chain.enum(chain.types.DisabilityLevel, "None"),
            relative_income=rt.Money(child.income_cents),
            taxpayer_income_including_exempt=income,
            taxpayers_sharing_deduction=rt.Integer(child.taxpayers_sharing_deduction),
            closest_degree_holder_income=zero, taxpayer_is_closest_degree_holder=rt.Bool(True),
            iprem=rt.Money(facts.iprem_cents),
        )
        amounts.append(deduction.family_minimum_deduction)
    return chain.total(*amounts)


def assess_navarra_irpf(facts: NavarraIrpfFacts) -> ForalIrpfResult:
    if not isinstance(facts, NavarraIrpfFacts):
        raise TypeError("NA requiere NavarraIrpfFacts")
    chain = _Chain()
    rt = chain.rt
    zero, no = rt.Money(0), rt.Bool(False)
    age = rt.Integer(facts.taxpayer_age)
    disability = chain.enum(chain.types.DisabilityLevel, facts.disability_level)
    gross = chain.run(
        "Navarre_employment_gross", "NavarreEmploymentGrossIncome",
        salary_and_complements=rt.Money(facts.gross_employment_income_cents),
        in_kind_income=zero, public_pension_received=zero, director_fees=zero,
        scholarship_under_labour_relation=zero, alimony_annuity_received=zero,
    )
    net = chain.run(
        "Navarre_employment_net", "NavarreEmploymentNet",
        employment_income_gross=gross.employment_income_gross,
        social_security_contributions=rt.Money(facts.social_security_contributions_cents),
        professional_body_fees=zero, legal_defence_expenses=zero,
        irregular_employment_income=zero, generation_period_years=rt.Decimal("1"),
    )
    base = chain.run(
        "Navarre_tax_bases", "NavarreGeneralTaxBase",
        net_employment_income=net.net_employment_income, net_real_estate_income=zero,
        net_movable_capital_income=zero, net_business_income=zero,
        capital_gain_or_loss_balance=zero, attributed_and_imputed_income=zero,
        prior_years_negative_capital_balance=zero,
    )
    savings = chain.run(
        "Navarre_tax_bases", "NavarreSavingsTaxBase",
        savings_mobiliary_income=rt.Money(facts.savings_income_cents),
        savings_capital_variation=zero, prior_years_negative_savings_balance=zero,
    )
    taxable = chain.run(
        "Navarre_taxable_base_reductions", "NavarreTaxableBases",
        general_tax_base=base.general_tax_base, savings_tax_base=savings.savings_tax_base,
        prior_years_negative_taxable_base=zero, pension_plan_contributions=zero,
        employer_contributions=zero, mutualidad_contributions=zero,
        severe_dependency_insurance_premiums=zero, employer_collective_dependency_premiums=zero,
        net_employment_and_business_income=net.net_employment_income,
        participant_completed_age=age, company_employment_income=gross.employment_income_gross,
        sectoral_plan_contributions=zero, spouse_contributions=zero, spouse_net_income=zero,
        spousal_compensation_payments=zero, alimony_annuities_not_for_children=zero,
    )
    # NavarreGrossTax llama internamente a las escalas y solo publica su suma.
    general_inputs = dict(
        general_taxable_base=taxable.general_taxable_base, alimentary_annuities_to_children=zero,
        shared_custody=no, child_has_disability_at_least_33=no, annuity_justified_by_bank_document=no,
    )
    general = chain.run("Navarre_scale", "NavarreGeneralScale", **general_inputs)
    saving = chain.run(
        "Navarre_scale", "NavarreSavingsScale", savings_taxable_base=taxable.savings_taxable_base,
    )
    tax = chain.run(
        "Navarre_scale", "NavarreGrossTax", **general_inputs,
        savings_taxable_base=taxable.savings_taxable_base,
    )
    work = chain.run(
        "Navarre_work_and_activity_deduction", "NavarreWorkDeduction",
        net_employment_income=net.net_employment_income, disability_level=disability,
        active_worker=rt.Bool(True), general_scale_brackets=general.general_scale_brackets,
    )
    # Sin exenciones, pérdidas ni reducciones, las dos bases recogen toda la renta.
    income = chain.total(base.general_tax_base, savings.savings_tax_base)
    personal = chain.run(
        "Navarre_personal_and_family_minimum_deduction", "NavarrePersonalMinimumDeduction",
        taxpayer_completed_age=age, disability_level=disability, taxpayer_income=income,
    )
    family = _navarra_family_minimum(chain, facts, income)
    deductions = chain.run(
        "Navarre_deductions_limits", "NavarreDeductionsAgainstGrossTax",
        work_deduction=work.work_deduction, business_activity_deduction=zero,
        personal_minimum_deduction=personal.personal_minimum_deduction,
        family_minimum_deduction=family, housing_lease_deduction=zero,
        union_dues_deduction=zero, political_party_deduction=zero, care_deduction=zero,
        employee_shareholding_deduction=zero, renewable_energy_deduction=zero,
        electric_vehicle_deduction=zero, charging_point_deduction=zero,
        energy_efficiency_deduction=zero, primary_residence_investment_deduction=zero,
        assisted_relative_deduction=zero,
    )
    liability = chain.run(
        "Navarre_tax_liability", "NavarreTaxLiability", gross_tax=tax.gross_tax,
        total_deductions=deductions.total_deductions, double_taxation_deduction=zero,
        withholdings_and_payments_on_account=rt.Money(facts.withholdings_cents),
        installment_payments=zero, transparency_and_image_rights_deductions=zero,
        nonresident_tax_paid_on_residence_change=zero,
    )
    return ForalIrpfResult(
        territory="NA", coverage_state=chain.coverage_state, trace=tuple(chain.trace),
        gross_employment_income_cents=int(gross.employment_income_gross),
        net_employment_income_cents=int(net.net_employment_income),
        general_tax_base_cents=int(base.general_tax_base),
        savings_tax_base_cents=int(savings.savings_tax_base),
        general_taxable_base_cents=int(taxable.general_taxable_base),
        savings_taxable_base_cents=int(taxable.savings_taxable_base),
        general_gross_tax_cents=int(general.general_gross_tax),
        savings_gross_tax_cents=int(saving.savings_gross_tax),
        gross_tax_cents=int(tax.gross_tax),
        work_deduction_cents=int(work.work_deduction),
        personal_minimum_deduction_cents=int(personal.personal_minimum_deduction),
        family_minimum_deduction_cents=int(family),
        total_deductions_cents=int(deductions.total_deductions),
        net_tax_cents=int(liability.net_tax_liability),
        differential_tax_cents=int(liability.differential_tax_due),
    )


def assess_foral_irpf(
    territory: Territory | Literal["SS"], facts: AlavaIrpfFacts | BizkaiaIrpfFacts | NavarraIrpfFacts,
) -> ForalIrpfResult:
    if territory == "VI" and isinstance(facts, AlavaIrpfFacts):
        return assess_alava_irpf(facts)
    if territory == "BI" and isinstance(facts, BizkaiaIrpfFacts):
        return assess_bizkaia_irpf(facts)
    if territory == "NA" and isinstance(facts, NavarraIrpfFacts):
        return assess_navarra_irpf(facts)
    if territory in ("BI", "NA", "VI"):
        raise TypeError(f"Datos incompatibles con {territory}: {type(facts).__name__}")
    if territory == "SS":
        raise UnsupportedForalTerritory("IRPF foral 2026 no disponible para SS (Gipuzkoa)")
    raise ValueError(f"Territorio foral desconocido: {territory}")
