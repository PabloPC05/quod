"""Estrategias de Hypothesis del fuzzing de Quod.

Perfiles realistas de contribuyente (rentas, edades, unidad familiar) con los
importes pegados a las fronteras de la ley: `0`, un céntimo, el céntimo
anterior y posterior de cada umbral de los arts. 48, 50, 52, 57 a 61, 63 a 66,
84 y 85 LIRPF. Las estrategias devuelven ya los valores del runtime de Catala
(`Money`, `Date`, `Bool`, `Option`, `Array`) para que los tests solo llamen al
scope.

Precondiciones legales que no se fuzzean (documentadas en `src/`):

- `tax_period_days > 0` (`Imputed_income`, arts. 12 y 13 LIRPF).
- `members_count >= 1` (`IncomeAttributionRegime`, art. 86 LIRPF).
- `taxpayers_sharing_minimum >= 1` en cada `Descendant` y en cada
  `Ascendant` (`Minimo_personal`, art. 61.1.ª): el prorrateo es por persona.
Se generan dentro de esos dominios; el cero sería error de quien llama.
"""

from __future__ import annotations

import datetime as dt

from hypothesis import strategies as st

import _bridge

_bridge.bootstrap()

from catala_runtime import (  # noqa: E402
    Array,
    Bool,
    Date,
    Decimal,
    Integer,
    Money,
    Option,
    Unit,
)

fiscal_types = _bridge.module("Fiscal_types")
joint_filing = _bridge.module("Joint_filing")
minimo_personal = _bridge.module("Minimo_personal")
capital_gains_exemptions = _bridge.module("Capital_gains_exemptions")
imputed_income = _bridge.module("Imputed_income")
state_deductions = _bridge.module("State_deductions")
state_gross_tax = _bridge.module("State_gross_tax")
tax_base_reductions = _bridge.module("Tax_base_reductions")
modelo100 = _bridge.module("Filing_obligation_and_modelo100")
period_en = _bridge.module("Period_en")

# Fecha de devengo del ejercicio y período impositivo (arts. 12 y 13 LIRPF).
ACCRUAL = dt.date(2026, 12, 31)
PERIOD_START = dt.date(2026, 1, 1)

# Umbrales legales en céntimos: importes de los arts. 52, 57 a 61, 63 a 66, 84.
# Se incluyen `u-0.01`, `u` y `u+0.01` de cada uno (AGENTS.md §4).
LEGAL_THRESHOLDS_CENTS: tuple[int, ...] = (
    0,
    1,
    99,
    100,
    101,
    99_900,
    100_000,  # 1.000 €
    100_100,
    115_000,  # 1.150 € (art. 57.2)
    140_000,  # 1.400 € (art. 57.2)
    150_000,  # 1.500 € (art. 52.1.b)
    180_000,  # 1.800 € (art. 61.2.ª)
    215_000,  # 2.150 € (art. 84.2.4.º)
    240_000,  # 2.400 € (art. 61.4.ª)
    300_000,  # 3.000 € (arts. 60 y 90.5)
    340_000,  # 3.400 € (art. 84.2.3.º)
    555_000,  # 5.550 € (art. 57.1)
    555_100,
    670_000,  # 5.550 + 1.150
    800_000,  # 8.000 € (art. 51.7)
    810_000,  # 5.550 + 1.150 + 1.400
    904_000,  # 9.040 € (DT 18.ª)
    1_150_000,
    1_245_000,  # 12.450 € (primer tramo, art. 63.1.1.º)
    1_245_100,
    1_244_900,
    1_400_000,
    2_020_000,  # 20.200 €
    2_150_000,
    2_400_000,
    2_425_000,  # 24.250 € (art. 53)
    3_520_000,  # 35.200 €
    6_000_000,  # 6.000 € y 60.000 € (tramos de las escalas)
    24_000_000,  # 240.000 €
    30_000_000,  # 300.000 €
)


def _sample(offset: int, span: int, special: list, convert):
    """Un solo sorteo de `integer` que cubre los valores especiales y el resto.

    `hypothesis` gasta un sorteo por cada estrategia encadenada y el fuzzing
    hace decenas de sorteos por ejemplo: con `one_of`, cada importe costaba dos
    sorteos y el perfil de 10.000 ejemplos se iba a varios minutos por test. Un
    `integer` mapeado mantiene las fronteras legales (las primeras posiciones
    del dominio) y el resto del rango —`offset + i`— con un único sorteo.
    """

    def convert_raw(value: int):
        if value < len(special):
            return convert(special[value])
        return convert(offset + value - len(special))

    return st.integers(min_value=0, max_value=len(special) + span - 1).map(convert_raw)


def money(min_cents: int = 0, max_cents: int = 50_000_000) -> st.SearchStrategy:
    """Importe en céntimos: umbrales legales ±1 céntimo y valores arbitrarios."""
    thresholds = [
        value for value in LEGAL_THRESHOLDS_CENTS if min_cents <= value <= max_cents
    ]
    return _sample(min_cents, max_cents - min_cents + 1, thresholds, Money)


def signed_money(max_cents: int = 50_000_000) -> st.SearchStrategy:
    """Importe con signo (pérdidas patrimoniales, bases imponibles negativas)."""
    return money(-max_cents, max_cents)


PERCENTAGES = [
    Decimal(0),
    Decimal(1),
    Decimal(1, 100),
    Decimal(15, 100),
    Decimal(25, 100),
    Decimal(50, 100),
    Decimal(75, 100),
    Decimal(85, 100),
    Decimal(100, 100),
]


def percentage() -> st.SearchStrategy:
    """Porcentaje como fracción decimal en [0, 1] con fronteras del 25 y el 50 %."""
    return st.integers(min_value=0, max_value=len(PERCENTAGES) + 101 - 1).map(
        lambda raw: PERCENTAGES[raw]
        if raw < len(PERCENTAGES)
        else Decimal(raw - len(PERCENTAGES), 100)
    )


def date_span(
    start: dt.date = PERIOD_START, end: dt.date = ACCRUAL
) -> st.SearchStrategy:
    return st.dates(min_value=start, max_value=end).map(
        lambda value: Date((value.year, value.month, value.day))
    )


def birth_date(min_age: int = 0, max_age: int = 100) -> st.SearchStrategy:
    """Fecha de nacimiento que da una edad cumplida entre `min_age` y `max_age`.

    La fecha de devengo es el 31 de diciembre, así que la edad cumplida es
    exactamente `2026 - año de nacimiento` (art. 61.3.ª y ADR 002).
    """
    return st.tuples(
        st.integers(min_value=min_age, max_value=max_age),
        st.integers(min_value=1, max_value=12),
        st.integers(min_value=1, max_value=28),
    ).map(lambda parts: Date((ACCRUAL.year - parts[0], parts[1], parts[2])))


def option(strategy: st.SearchStrategy) -> st.SearchStrategy:
    """`optional of t` de Catala: `Option(valor)` o `Option(None)`."""
    return st.one_of(st.none(), strategy).map(Option)


def _boolean() -> st.SearchStrategy:
    return st.booleans().map(Bool)


def enum(cls, code):
    """Valor de enumeración como lo construye el compilador: `(code, Unit)`.

    Sin el `Unit` el runtime compara `payload` con `None` y la igualdad de
    enumeraciones revienta con `TypeError`.
    """
    return cls(code, Unit())


INDIVIDUAL_FILING = enum(fiscal_types.FilingMode, fiscal_types.FilingMode.Code.Individual)
JOINT_FILING = enum(fiscal_types.FilingMode, fiscal_types.FilingMode.Code.Joint)
SPOUSES_MODALITY = enum(
    joint_filing.FamilyUnitModality, joint_filing.FamilyUnitModality.Code.SpousesModality
)
PARENT_AND_CHILDREN_MODALITY = enum(
    joint_filing.FamilyUnitModality,
    joint_filing.FamilyUnitModality.Code.ParentAndChildrenModality,
)
NOT_IN_FAMILY_UNIT = enum(
    joint_filing.FamilyUnitModality, joint_filing.FamilyUnitModality.Code.NotInFamilyUnit
)
NO_DISABILITY = enum(
    fiscal_types.DisabilityLevel, fiscal_types.DisabilityLevel.Code.None__1
)
DISABILITY_33_TO_65 = enum(
    fiscal_types.DisabilityLevel, fiscal_types.DisabilityLevel.Code.Between33And65
)
DISABILITY_AT_LEAST_65 = enum(
    fiscal_types.DisabilityLevel, fiscal_types.DisabilityLevel.Code.AtLeast65
)


def _filing_mode() -> st.SearchStrategy:
    return st.sampled_from([INDIVIDUAL_FILING, JOINT_FILING])


def _family_unit_modality() -> st.SearchStrategy:
    return st.sampled_from(
        [SPOUSES_MODALITY, PARENT_AND_CHILDREN_MODALITY, NOT_IN_FAMILY_UNIT]
    )


def _disability_level() -> st.SearchStrategy:
    return st.sampled_from(
        [NO_DISABILITY, DISABILITY_33_TO_65, DISABILITY_AT_LEAST_65]
    )


# --------------------------------------------------------------------------- #
# Minimums (arts. 56 a 61)
# --------------------------------------------------------------------------- #


def taxpayers_sharing_minimum() -> st.SearchStrategy:
    """Art. 61.1.ª: contribuyentes con derecho al mínimo de una persona (≥ 1)."""
    return st.integers(min_value=1, max_value=4).map(Integer)


def descendant() -> st.SearchStrategy:
    @st.composite
    def _descendant(draw):
        birth = draw(birth_date(0, 30))
        birth_day = dt.date(
            birth.value.year, birth.value.month, birth.value.day
        )
        death = draw(
            st.one_of(
                st.none(),
                st.dates(min_value=birth_day, max_value=ACCRUAL),
            )
        )
        return minimo_personal.Descendant(
            descendant_birth_date=birth,
            disability_level=draw(_disability_level()),
            requires_assistance_or_reduced_mobility=draw(_boolean()),
            lives_with_taxpayer=draw(_boolean()),
            non_exempt_annual_income=draw(money(0, 2_000_000)),
            files_declaration=draw(_boolean()),
            declaration_income=draw(money(0, 500_000)),
            adoption_or_foster_care_increase_period=draw(_boolean()),
            death_date=Option(
                None
                if death is None
                else Date((death.year, death.month, death.day))
            ),
            taxpayers_sharing_minimum=draw(taxpayers_sharing_minimum()),
        )

    return _descendant()


def ascendant() -> st.SearchStrategy:
    @st.composite
    def _ascendant(draw):
        birth = draw(birth_date(50, 110))
        birth_day = dt.date(birth.value.year, birth.value.month, birth.value.day)
        death = draw(
            st.one_of(st.none(), st.dates(min_value=birth_day, max_value=ACCRUAL))
        )
        begin = draw(date_span(PERIOD_START, ACCRUAL))
        end = draw(date_span(dt.date(begin.value.year, begin.value.month, begin.value.day), ACCRUAL))
        return minimo_personal.Ascendant(
            ascendant_birth_date=birth,
            disability_level=draw(_disability_level()),
            requires_assistance_or_reduced_mobility=draw(_boolean()),
            non_exempt_annual_income=draw(money(0, 2_000_000)),
            files_declaration=draw(_boolean()),
            declaration_income=draw(money(0, 500_000)),
            cohabitation_period=period_en.Period(begin=begin, end=end),
            death_date=Option(
                None if death is None else Date((death.year, death.month, death.day))
            ),
            taxpayers_sharing_minimum=draw(taxpayers_sharing_minimum()),
        )

    return _ascendant()


def descendants() -> st.SearchStrategy:
    return st.lists(descendant(), max_size=5).map(Array)


def ascendants() -> st.SearchStrategy:
    return st.lists(ascendant(), max_size=5).map(Array)


@st.composite
def total_personal_and_family_allowance_inputs(draw):
    return minimo_personal.TotalPersonalAndFamilyAllowanceIn(
        taxpayer_personal_allowance_in=draw(money(0, 900_000)),
        descendants_allowance_in=draw(money(0, 1_500_000)),
        ascendants_allowance_in=draw(money(0, 1_500_000)),
        disability_allowance_in=draw(money(0, 3_000_000)),
        regional_allowance_adjustment_in=draw(signed_money(300_000)),
    )


@st.composite
def taxpayer_personal_allowance_inputs(draw):
    return minimo_personal.TaxpayerPersonalAllowanceIn(
        taxpayer_birth_date_in=draw(birth_date(0, 100)),
        accrual_date_in=Date((ACCRUAL.year, ACCRUAL.month, ACCRUAL.day)),
    )


@st.composite
def disability_allowance_inputs(draw):
    return minimo_personal.DisabilityAllowanceIn(
        period_start_in=Date((PERIOD_START.year, PERIOD_START.month, PERIOD_START.day)),
        accrual_date_in=Date((ACCRUAL.year, ACCRUAL.month, ACCRUAL.day)),
        contributor_disability_level_in=draw(_disability_level()),
        contributor_requires_assistance_or_reduced_mobility_in=draw(_boolean()),
        descendants_in=draw(descendants()),
        ascendants_in=draw(ascendants()),
    )


# --------------------------------------------------------------------------- #
# Unidad familiar (arts. 82 a 84)
# --------------------------------------------------------------------------- #


@st.composite
def joint_filing_reduction_inputs(draw, negative_bases: bool = True):
    general = (
        signed_money(50_000_000) if negative_bases else money(0, 50_000_000)
    )
    savings = (
        signed_money(20_000_000) if negative_bases else money(0, 20_000_000)
    )
    return joint_filing.JointFilingReductionIn(
        filing_mode_in=draw(_filing_mode()),
        family_unit_modality_in=draw(_family_unit_modality()),
        general_tax_base_in=draw(general),
        savings_tax_base_in=draw(savings),
        lives_with_parent_of_a_member_child_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# Base liquidable (arts. 50 a 55)
# --------------------------------------------------------------------------- #


@st.composite
def taxable_bases_inputs(draw, negative_bases: bool = True):
    general = (
        signed_money(50_000_000) if negative_bases else money(0, 50_000_000)
    )
    savings = (
        signed_money(20_000_000) if negative_bases else money(0, 20_000_000)
    )
    return tax_base_reductions.TaxableBasesIn(
        general_tax_base_in=draw(general),
        savings_tax_base_in=draw(savings),
        filing_mode_in=draw(_filing_mode()),
        family_unit_modality_in=draw(_family_unit_modality()),
        lives_with_parent_of_a_member_child_in=draw(_boolean()),
        prevision_social_reduction_in=draw(money(0, 1_500_000)),
        disability_plan_reduction_in=draw(money(0, 2_425_000)),
        protected_patrimony_reduction_in=draw(money(0, 1_000_000)),
        compensatory_pension_and_alimony_reduction_in=draw(money(0, 2_500_000)),
        professional_athletes_mutuality_reduction_in=draw(money(0, 100_000)),
    )


# --------------------------------------------------------------------------- #
# Ganancias patrimoniales (arts. 38, 39 y DT 9.ª)
# --------------------------------------------------------------------------- #


@st.composite
def primary_residence_reinvestment_inputs(draw):
    transmission_value = draw(money(0, 60_000_000))
    return capital_gains_exemptions.PrimaryResidenceReinvestmentIn(
        transmission_value_in=transmission_value,
        third_party_financing_used_in=draw(_boolean()),
        outstanding_loan_principal_in=draw(money(0, 30_000_000)),
        capital_gain_in=draw(money(0, 40_000_000)),
        reinvested_amount_in=draw(money(0, 60_000_000)),
        new_home_is_primary_residence_in=draw(_boolean()),
        reinvestment_within_two_years_in=draw(_boolean()),
    )


@st.composite
def startup_reinvestment_exemption_inputs(draw):
    return capital_gains_exemptions.StartupReinvestmentExemptionIn(
        capital_gain_in=draw(money(0, 10_000_000)),
        total_amount_obtained_in=draw(money(0, 10_000_000)),
        reinvested_amount_in=draw(money(0, 10_000_000)),
        homogeneous_securities_acquired_in=draw(_boolean()),
        retained_homogeneous_securities_capital_gain_in=draw(money(0, 5_000_000)),
        transmitted_to_related_party_in=draw(_boolean()),
        reinvestment_within_one_year_in=draw(_boolean()),
    )


@st.composite
def over65_annuity_reinvestment_inputs(draw):
    return capital_gains_exemptions.Over65AnnuityReinvestmentIn(
        taxpayer_age_in=Integer(draw(st.integers(60, 100))),
        capital_gain_in=draw(money(0, 40_000_000)),
        total_amount_obtained_in=draw(money(0, 40_000_000)),
        reinvested_amount_in=draw(money(0, 40_000_000)),
        previous_reinvested_amount_in=draw(money(0, 24_250_000)),
        annuity_conditions_met_in=draw(_boolean()),
        annuity_rights_advanced_in=draw(_boolean()),
    )


DT9_ASSET_TYPES = [
    enum(capital_gains_exemptions.DT9AssetType, code)
    for code in (
        capital_gains_exemptions.DT9AssetType.Code.RealEstate,
        capital_gains_exemptions.DT9AssetType.Code.ListedShares,
        capital_gains_exemptions.DT9AssetType.Code.OtherAssets,
    )
]


@st.composite
def abatement_coefficients_d_t9_inputs(draw):
    return capital_gains_exemptions.AbatementCoefficientsDT9In(
        transmission_value_in=draw(money(0, 60_000_000)),
        pre_2006_gain_in=draw(money(0, 60_000_000)),
        previous_transmissions_value_from_2015_in=draw(money(0, 60_000_000)),
        years_of_prior_holding_in=Integer(draw(st.integers(0, 40))),
        asset_type_in=draw(st.sampled_from(DT9_ASSET_TYPES)),
    )


@st.composite
def unjustified_capital_gain_inputs(draw):
    return capital_gains_exemptions.UnjustifiedCapitalGainIn(
        assets_or_rights_value_in=draw(money(0, 60_000_000)),
        nonexistent_liabilities_amount_in=draw(money(0, 20_000_000)),
        title_proven_before_prescription_period_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# Imputaciones de renta (arts. 85 a 92)
# --------------------------------------------------------------------------- #


@st.composite
def imputed_real_estate_income_inputs(draw):
    return imputed_income.ImputedRealEstateIncomeIn(
        is_urban_estate_in=draw(_boolean()),
        is_rustic_estate_with_non_essential_constructions_in=draw(_boolean()),
        affected_to_economic_activity_in=draw(_boolean()),
        generates_capital_income_in=draw(_boolean()),
        is_habitual_dwelling_in=draw(_boolean()),
        is_non_built_land_in=draw(_boolean()),
        under_construction_or_not_susceptible_of_use_in=draw(_boolean()),
        cadastral_value_in=draw(option(money(0, 60_000_000))),
        cadastral_value_notified_in=draw(_boolean()),
        value_verified_by_administration_in=draw(money(0, 60_000_000)),
        acquisition_or_consideration_value_in=draw(money(0, 60_000_000)),
        periods_since_collective_valuation_in_force_in=draw(
            option(st.integers(0, 30).map(Integer))
        ),
        imputed_days_in=Integer(draw(st.integers(0, 366))),
        # Arts. 12 y 13 LIRPF: el período impositivo dura 365 o 366 días.
        tax_period_days_in=Integer(draw(st.sampled_from([365, 366]))),
        is_shared_use_right_in=draw(_boolean()),
        shared_use_right_annual_days_in=Integer(draw(st.integers(0, 365))),
        shared_use_right_acquisition_price_in=draw(money(0, 60_000_000)),
    )


@st.composite
def income_attribution_regime_inputs(draw):
    return imputed_income.IncomeAttributionRegimeIn(
        is_income_attribution_entity_in=draw(_boolean()),
        is_agrarian_transformation_company_in=draw(_boolean()),
        entity_total_income_in=draw(signed_money(20_000_000)),
        # Art. 86 LIRPF: la entidad tiene al menos un socio o partícipe.
        members_count_in=Integer(draw(st.integers(1, 10))),
        attribution_pacts_recorded_in=draw(_boolean()),
        pact_attribution_share_in=draw(percentage()),
        withholding_on_entity_income_in=draw(money(0, 5_000_000)),
        country_has_convention_with_information_exchange_clause_in=draw(_boolean()),
        foreign_positive_income_in=draw(money(0, 5_000_000)),
        foreign_negative_income_in=draw(money(0, 5_000_000)),
        exercises_economic_activity_in=draw(_boolean()),
    )


@st.composite
def image_rights_and_c_f_c_inputs(draw):
    return imputed_income.ImageRightsAndCFCIn(
        entity_participation_in=draw(percentage()),
        taxes_paid_by_non_resident_entity_in=draw(money(0, 5_000_000)),
        taxes_due_under_corporate_tax_rules_in=draw(money(0, 5_000_000)),
        non_resident_entity_total_income_in=draw(money(0, 50_000_000)),
        entity_has_material_and_personal_means_in=draw(_boolean()),
        accredited_group_means_or_valid_economic_motives_in=draw(_boolean()),
        positive_income_from_sources_art_91_3_in=draw(money(0, 20_000_000)),
        positive_income_from_source_art_91_3_i_in=draw(money(0, 20_000_000)),
        participation_in_results_in=draw(percentage()),
        eu_or_eea_entity_with_accredited_activity_or_iic_in=draw(_boolean()),
        image_rights_ceded_or_authorised_in=draw(_boolean()),
        employment_relationship_with_paying_entity_in=draw(_boolean()),
        image_rights_obtained_by_employer_or_related_entity_in=draw(_boolean()),
        employment_income_from_paying_entity_in=draw(money(0, 20_000_000)),
        image_rights_consideration_paid_by_entity_in=draw(money(0, 20_000_000)),
        image_rights_payment_on_account_in=draw(money(0, 2_000_000)),
        image_rights_consideration_obtained_by_taxpayer_in=draw(money(0, 20_000_000)),
        image_rights_consideration_obtained_while_taxpayer_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# Deducciones de la cuota líquida estatal (arts. 68 y 69)
# --------------------------------------------------------------------------- #


@st.composite
def donations_deduction_inputs(draw, negative_bases: bool = True):
    """Art. 68.3 con el límite del art. 69.1.

    Las bases entran con signo por defecto: `DonationsDeduction` recibe «la base
    liquidable del contribuyente» (arts. 50 y 51) y la general puede ser negativa
    (art. 50.3). `negative_bases=False` deja solo el dominio en el que la ley
    describe el límite: el 10 por ciento de una base liquidable positiva.
    """
    general = signed_money(50_000_000) if negative_bases else money(0, 50_000_000)
    savings = signed_money(20_000_000) if negative_bases else money(0, 20_000_000)
    return state_deductions.DonationsDeductionIn(
        ley_49_2002_deduction_base_in=draw(money(0, 2_000_000)),
        ley_49_2002_effective_rate_in=draw(percentage()),
        donations_to_foundations_and_public_utility_associations_in=draw(
            money(0, 2_000_000)
        ),
        political_party_dues_and_contributions_in=draw(money(0, 700_000)),
        general_taxable_base_in=draw(general),
        savings_taxable_base_in=draw(savings),
    )


# --------------------------------------------------------------------------- #
# Cuota íntegra estatal (arts. 62 a 66)
# --------------------------------------------------------------------------- #


@st.composite
def state_gross_tax_inputs(draw, with_food_annuities: bool = True):
    """Art. 64 fuera por defecto solo cuando se mide la monotonía de la escala.

    Las anualidades por alimentos activan la especialidad del art. 64 (escala
    aplicada por separado con el mínimo incrementado en 1.980 euros y suelo en
    cero), que puede hacer bajar la cuota al cruzar el umbral
    `anualidades < base liquidable general`: es una discontinuidad de la ley, no
    de la escala de los arts. 63.1 y 66.1.
    """
    annuities = money(0, 9_000_000) if with_food_annuities else st.just(Money(0))
    return state_gross_tax.StateGrossTaxIn(
        general_taxable_base_in=draw(money(0, 60_000_000)),
        savings_taxable_base_in=draw(money(0, 30_000_000)),
        state_personal_and_family_allowance_in=draw(money(0, 2_000_000)),
        food_annuities_to_children_in=draw(annuities),
        children_entitled_to_descendants_allowance_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# Modelo 100 (art. 96 y casillas de la AEAT)
# --------------------------------------------------------------------------- #


@st.composite
def modelo100_state_return_inputs(draw):
    return modelo100.Modelo100StateReturnIn(
        net_employment_income_in=draw(money(0, 15_000_000)),
        net_real_estate_income_in=draw(signed_money(3_000_000)),
        net_general_movable_capital_income_in=draw(signed_money(2_000_000)),
        business_net_income_after_reductions_in=draw(signed_money(10_000_000)),
        imputed_real_estate_income_in=draw(money(0, 1_000_000)),
        cfc_imputed_income_in=draw(money(0, 2_000_000)),
        image_rights_imputed_income_in=draw(money(0, 2_000_000)),
        tax_haven_iic_imputed_income_in=draw(money(0, 1_000_000)),
        corporate_transparency_imputed_income_in=draw(money(0, 1_000_000)),
        excess_related_party_income_in=draw(money(0, 1_000_000)),
        general_capital_gain_or_loss_in=draw(signed_money(10_000_000)),
        pending_capital_losses_from_prior_years_in=draw(money(0, 5_000_000)),
        net_movable_capital_income_in=draw(signed_money(3_000_000)),
        savings_capital_gain_or_loss_in=draw(signed_money(10_000_000)),
        pending_movable_capital_income_loss_from_prior_years_in=draw(money(0, 3_000_000)),
        pending_savings_capital_loss_from_prior_years_in=draw(money(0, 5_000_000)),
        filing_mode_in=draw(_filing_mode()),
        family_unit_modality_in=draw(_family_unit_modality()),
        lives_with_parent_of_a_member_child_in=draw(_boolean()),
        prevision_social_reduction_in=draw(money(0, 1_500_000)),
        disability_plan_reduction_in=draw(money(0, 2_425_000)),
        protected_patrimony_reduction_in=draw(money(0, 1_000_000)),
        compensatory_pension_and_alimony_reduction_in=draw(money(0, 2_500_000)),
        professional_athletes_mutuality_reduction_in=draw(money(0, 100_000)),
        state_personal_and_family_allowance_in=draw(money(0, 2_000_000)),
        food_annuities_to_children_in=draw(money(0, 9_000_000)),
        children_entitled_to_descendants_allowance_in=draw(_boolean()),
        article_68_1_and_68_6_deductions_in=draw(money(0, 1_000_000)),
        article_68_2_to_68_5_deductions_in=draw(money(0, 1_000_000)),
        energy_efficiency_housing_deduction_in=draw(money(0, 300_000)),
        electric_vehicle_and_charging_point_deduction_in=draw(money(0, 300_000)),
        regional_general_gross_tax_in=draw(money(0, 20_000_000)),
        regional_savings_gross_tax_in=draw(money(0, 20_000_000)),
        regional_net_tax_liability_in=draw(money(0, 18_000_000)),
        # Art. 80.2: cada terna (impuesto pagado, renta extranjera y componentes
        # positivos) es la de su tipo de renta; el *scope* invoca el art. 80 una
        # vez por tipo y suma las dos deducciones (nota 7 del módulo).
        foreign_tax_paid_general_in=draw(money(0, 2_000_000)),
        foreign_tax_paid_savings_in=draw(money(0, 2_000_000)),
        foreign_income_general_in=draw(money(0, 10_000_000)),
        foreign_income_savings_in=draw(money(0, 10_000_000)),
        positive_income_components_general_in=draw(money(0, 20_000_000)),
        positive_income_components_savings_in=draw(money(0, 20_000_000)),
        article_91_and_92_deductions_in=draw(money(0, 2_000_000)),
        withholdings_art_99_11_in=draw(money(0, 2_000_000)),
        prior_regime_payments_on_residence_change_in=draw(money(0, 1_000_000)),
        withholdings_and_payments_on_account_in=draw(money(0, 10_000_000)),
        maternity_deduction_against_final_tax_due_in=draw(money(0, 1_200_000)),
        large_family_and_disability_deduction_against_final_tax_due_in=draw(
            money(0, 1_200_000)
        ),
    )


# --------------------------------------------------------------------------- #
# Oleada 2 — capa autonómica (Galicia W2-GA-01..08 y Madrid W2-M-01..08)
#
# `ccaa_2026` genera su propia copia de `Fiscal_types` y de `Minimo_personal`, así
# que las enumeraciones (`FilingMode`, `DisabilityLevel`) y las estructuras
# (`Descendant`, `Ascendant`) de estas estrategias son las del paquete autonómico
# y no las de `lirpf_2026`: mezclarlas hace saltar `TypeError` en la comparación.
#
# Las cuatro clases `edge` de los tickets se reparten por todas ellas:
#
# - `negative_money`: los importes de base y las bases liquidables entran con
#   signo (`signed_money`), que es lo que ejercita los guardas de ADR 003 §4.1
#   sobre las deducciones en cuota.
# - `zero_divisor`: los contadores de reparto (`taxpayers_sharing_minimum`,
#   `taxpayers_sharing_deduction`) sortean 0 y negativos además de 1, 2 y 3.
# - `empty_and_singleton_list`: las listas de descendientes, ascendientes y
#   personas acogidas van de 0 a 3 elementos.
# - `boundary_dates`: las fechas de nacimiento caen en un umbral de edad y en el
#   borde del aniversario (1 de enero, 31 de diciembre —el día del devengo— y 29
#   de febrero), que es donde `Fiscal_types.CompletedAge` decide la edad.
# --------------------------------------------------------------------------- #

ccaa_fiscal_types = _bridge.ccaa_module("Fiscal_types")
ccaa_minimo_personal = _bridge.ccaa_module("Minimo_personal")
ccaa_period_en = _bridge.ccaa_module("Period_en")
galicia_scale = _bridge.ccaa_module("Galicia_scale")
galicia_minimum = _bridge.ccaa_module("Galicia_minimum")
galicia_birth_deduction = _bridge.ccaa_module("Galicia_birth_deduction")
galicia_family_deductions = _bridge.ccaa_module("Galicia_family_deductions")
galicia_care_and_rent = _bridge.ccaa_module("Galicia_care_and_rent_deductions")
galicia_assistance = _bridge.ccaa_module("Galicia_assistance_and_internet_deductions")
galicia_new_company = _bridge.ccaa_module("Galicia_new_company_deductions")
galicia_market_and_project = _bridge.ccaa_module("Galicia_market_and_project_deductions")
madrid_regional_gross_tax = _bridge.ccaa_module("Madrid_regional_gross_tax")
madrid_taxpayer_minimum = _bridge.ccaa_module("Madrid_taxpayer_and_ascendants_minimum")
madrid_descendants_minimum = _bridge.ccaa_module("Madrid_descendants_minimum")
madrid_disability_minimum = _bridge.ccaa_module("Madrid_disability_minimum")
madrid_birth_and_adoption = _bridge.ccaa_module("Madrid_birth_and_adoption_deductions")
madrid_foster_care = _bridge.ccaa_module("Madrid_foster_care_deductions")
madrid_housing_lease = _bridge.ccaa_module("Madrid_housing_lease_deductions")
madrid_ascendants_and_selfemployment = _bridge.ccaa_module(
    "Madrid_ascendants_and_selfemployment_deductions"
)

CCAA_INDIVIDUAL_FILING = enum(
    ccaa_fiscal_types.FilingMode, ccaa_fiscal_types.FilingMode.Code.Individual
)
CCAA_JOINT_FILING = enum(
    ccaa_fiscal_types.FilingMode, ccaa_fiscal_types.FilingMode.Code.Joint
)
CCAA_NO_DISABILITY = enum(
    ccaa_fiscal_types.DisabilityLevel, ccaa_fiscal_types.DisabilityLevel.Code.None__1
)
CCAA_DISABILITY_33_TO_65 = enum(
    ccaa_fiscal_types.DisabilityLevel,
    ccaa_fiscal_types.DisabilityLevel.Code.Between33And65,
)
CCAA_DISABILITY_AT_LEAST_65 = enum(
    ccaa_fiscal_types.DisabilityLevel,
    ccaa_fiscal_types.DisabilityLevel.Code.AtLeast65,
)


def _ccaa_filing_mode() -> st.SearchStrategy:
    return st.sampled_from([CCAA_INDIVIDUAL_FILING, CCAA_JOINT_FILING])


def _ccaa_disability_level() -> st.SearchStrategy:
    return st.sampled_from(
        [CCAA_NO_DISABILITY, CCAA_DISABILITY_33_TO_65, CCAA_DISABILITY_AT_LEAST_65]
    )


def ccaa_sharing_counter() -> st.SearchStrategy:
    """Contador de contribuyentes del reparto: 1, 2, 3, 0 y negativos.

    `edge_class zero_divisor`. Hace de `taxpayers_sharing_minimum` (arts. 58 y 59
    LIRPF) y de `taxpayers_sharing_deduction` (art. 5 del Decreto Legislativo
    1/2011 y arts. 4, 5, 6, 7 y 7 bis de la Ley 5/2024 de Madrid). Los cuatro
    módulos de mínimos y las deducciones prorrateadas protegen el cociente con
    `Integer.max of (…, 1)` o con `> 1`, así que el cero y el negativo no pueden
    lanzar `DivisionByZero` ni invertir el signo del importe.
    """
    return st.sampled_from([0, -2, 1, 2, 3]).map(Integer)


# Edades que son umbral de la ley: 65 y 75 de los arts. 57, 58 y 59 LIRPF y del
# art. 4 bis del Decreto Legislativo 1/2011; 35 del art. 5.siete de Galicia; 40
# del art. 8 de Madrid; y 3, que decide el incremento por hijo menor de tres años.
_AGE_THRESHOLDS = (0, 2, 3, 17, 18, 34, 35, 36, 39, 40, 41, 64, 65, 66, 74, 75, 76)
# El aniversario del devengo (31 de diciembre) y los dos extremos del año: la edad
# cumplida se decide en el día exacto y `CompletedAge` recorta el 29 de febrero.
_ANNIVERSARY_EDGES = ((1, 1), (6, 15), (12, 31))


def boundary_birth_date() -> st.SearchStrategy:
    """`edge_class boundary_dates`: umbral de edad y borde del aniversario.

    Un solo sorteo que devuelve una fecha de nacimiento cuya edad cumplida a la
    fecha de devengo es exactamente un umbral de la ley (o el año anterior o
    posterior) con el día en el 1 de enero, el 31 de diciembre —el propio día del
    devengo— o el 29 de febrero, el único aniversario que no existe en todos los
    años.
    """
    dates = [
        Date((ACCRUAL.year - age, month, day))
        for age in _AGE_THRESHOLDS
        for month, day in _ANNIVERSARY_EDGES
    ]
    # 29 de febrero de 1960: en 2026 el aniversario se recorta al 28 y la edad
    # cumplida es 66, no 65.
    dates.append(Date((1960, 2, 29)))
    return st.sampled_from(dates)


# Edad de los descendientes con el corte de los tres años (art. 58.1 LIRPF) y de
# los ascendientes con el corte de los 75 (art. 59.2 LIRPF).
_DESCENDANT_AGES = (0, 1, 2, 3, 4, 10, 17, 18, 25, 30)
_ASCENDANT_AGES = (65, 66, 74, 75, 76, 80, 90, 100)


def _ccaa_birth_date_for(ages: tuple[int, ...]) -> st.SearchStrategy:
    return st.tuples(
        st.sampled_from(ages), st.sampled_from(_ANNIVERSARY_EDGES)
    ).map(lambda parts: Date((ACCRUAL.year - parts[0], parts[1][0], parts[1][1])))


@st.composite
def ccaa_descendant(draw):
    """`Minimo_personal.Descendant` del paquete autonómico (art. 58 LIRPF)."""
    birth = draw(_ccaa_birth_date_for(_DESCENDANT_AGES))
    birth_day = dt.date(birth.value.year, birth.value.month, birth.value.day)
    death = draw(
        st.one_of(st.none(), st.dates(min_value=birth_day, max_value=ACCRUAL))
    )
    return ccaa_minimo_personal.Descendant(
        descendant_birth_date=birth,
        disability_level=draw(_ccaa_disability_level()),
        requires_assistance_or_reduced_mobility=draw(_boolean()),
        lives_with_taxpayer=draw(_boolean()),
        non_exempt_annual_income=draw(money(0, 2_000_000)),
        files_declaration=draw(_boolean()),
        declaration_income=draw(money(0, 500_000)),
        adoption_or_foster_care_increase_period=draw(_boolean()),
        death_date=Option(
            None if death is None else Date((death.year, death.month, death.day))
        ),
        taxpayers_sharing_minimum=draw(ccaa_sharing_counter()),
    )


@st.composite
def ccaa_ascendant(draw):
    """`Minimo_personal.Ascendant` del paquete autonómico (art. 59 LIRPF)."""
    birth = draw(_ccaa_birth_date_for(_ASCENDANT_AGES))
    birth_day = dt.date(birth.value.year, birth.value.month, birth.value.day)
    death = draw(
        st.one_of(st.none(), st.dates(min_value=birth_day, max_value=ACCRUAL))
    )
    begin = draw(date_span(PERIOD_START, ACCRUAL))
    end = draw(
        date_span(dt.date(begin.value.year, begin.value.month, begin.value.day), ACCRUAL)
    )
    return ccaa_minimo_personal.Ascendant(
        ascendant_birth_date=birth,
        disability_level=draw(_ccaa_disability_level()),
        requires_assistance_or_reduced_mobility=draw(_boolean()),
        non_exempt_annual_income=draw(money(0, 2_000_000)),
        files_declaration=draw(_boolean()),
        declaration_income=draw(money(0, 500_000)),
        cohabitation_period=ccaa_period_en.Period(begin=begin, end=end),
        death_date=Option(
            None if death is None else Date((death.year, death.month, death.day))
        ),
        taxpayers_sharing_minimum=draw(ccaa_sharing_counter()),
    )


def ccaa_descendants() -> st.SearchStrategy:
    """Lista de 0 a 3 descendientes (`edge_class empty_and_singleton_list`)."""
    return st.lists(ccaa_descendant(), max_size=3).map(Array)


def ccaa_ascendants() -> st.SearchStrategy:
    """Lista de 0 a 3 ascendientes (`edge_class empty_and_singleton_list`)."""
    return st.lists(ccaa_ascendant(), max_size=3).map(Array)


# --------------------------------------------------------------------------- #
# W2-GA-01 y W2-M-01 — cuota íntegra autonómica (arts. 56.2, 73 a 76 LIRPF)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_minimum_allocation_inputs(draw, negative_bases: bool = True):
    """W2-GA-01 · art. 56.2 LIRPF con las dos bases liquidables de los dos signos."""
    general = signed_money(60_000_000) if negative_bases else money(0, 60_000_000)
    savings = signed_money(30_000_000) if negative_bases else money(0, 30_000_000)
    return galicia_scale.GaliciaMinimumAllocationIn(
        general_taxable_base_in=draw(general),
        savings_taxable_base_in=draw(savings),
        # Art. 4 bis del Decreto Legislativo 1/2011: mínimo autonómico, que es
        # una salida no negativa de `Galicia_minimum` (W2-GA-02).
        regional_personal_and_family_allowance_in=draw(money(0, 3_000_000)),
    )


@st.composite
def galicia_gross_tax_inputs(
    draw, negative_bases: bool = True, with_food_annuities: bool = True
):
    """W2-GA-01 · arts. 73 a 76 LIRPF, con la especialidad del art. 75 opcional.

    `with_food_annuities=False` deja las anualidades a cero para medir la
    monotonía de la escala: el art. 75 aplica la escala por separado con el
    mínimo incrementado en 1.980 euros, y ese régimen rompe la monotonía al
    cruzar `anualidades < base liquidable general` (es una discontinuidad de la
    ley, no de la escala).
    """
    general = signed_money(60_000_000) if negative_bases else money(0, 60_000_000)
    savings = signed_money(30_000_000) if negative_bases else money(0, 30_000_000)
    annuities = money(0, 9_000_000) if with_food_annuities else st.just(Money(0))
    return galicia_scale.GaliciaGrossTaxIn(
        general_taxable_base_in=draw(general),
        savings_taxable_base_in=draw(savings),
        regional_personal_and_family_allowance_in=draw(money(0, 3_000_000)),
        food_annuities_to_children_in=draw(annuities),
        children_entitled_to_descendants_allowance_in=draw(_boolean()),
    )


@st.composite
def madrid_gross_tax_inputs(
    draw, negative_bases: bool = True, with_food_annuities: bool = True
):
    """W2-M-01 · arts. 73, 74 y 76 LIRPF con la escala de la Ley 5/2024."""
    general = signed_money(60_000_000) if negative_bases else money(0, 60_000_000)
    savings = signed_money(30_000_000) if negative_bases else money(0, 30_000_000)
    annuities = money(0, 9_000_000) if with_food_annuities else st.just(Money(0))
    return madrid_regional_gross_tax.MadridGrossTaxIn(
        general_taxable_base_in=draw(general),
        savings_taxable_base_in=draw(savings),
        regional_taxpayer_personal_allowance_in=draw(money(0, 900_000)),
        regional_descendants_allowance_in=draw(money(0, 1_500_000)),
        regional_ascendants_allowance_in=draw(money(0, 1_500_000)),
        regional_disability_allowance_in=draw(money(0, 3_000_000)),
        food_annuities_to_children_in=draw(annuities),
        children_entitled_to_descendants_allowance_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# W2-GA-02 — mínimo personal y familiar autonómico de Galicia (art. 4 bis)
# --------------------------------------------------------------------------- #


def _accrual() -> Date:
    return Date((ACCRUAL.year, ACCRUAL.month, ACCRUAL.day))


@st.composite
def galicia_taxpayer_allowance_inputs(draw):
    return galicia_minimum.GaliciaTaxpayerAllowanceIn(
        taxpayer_birth_date_in=draw(boundary_birth_date()),
        accrual_date_in=_accrual(),
    )


@st.composite
def galicia_descendants_allowance_inputs(draw):
    return galicia_minimum.GaliciaDescendantsAllowanceIn(
        accrual_date_in=_accrual(),
        allowance_generating_descendants_in=draw(ccaa_descendants()),
    )


@st.composite
def galicia_ascendants_allowance_inputs(draw):
    return galicia_minimum.GaliciaAscendantsAllowanceIn(
        accrual_date_in=_accrual(),
        allowance_generating_ascendants_in=draw(ccaa_ascendants()),
    )


@st.composite
def galicia_disability_allowance_inputs(draw):
    return galicia_minimum.GaliciaDisabilityAllowanceIn(
        contributor_disability_level_in=draw(_ccaa_disability_level()),
        contributor_requires_assistance_or_reduced_mobility_in=draw(_boolean()),
        allowance_generating_descendants_in=draw(ccaa_descendants()),
        allowance_generating_ascendants_in=draw(ccaa_ascendants()),
    )


@st.composite
def galicia_personal_and_family_allowance_inputs(draw):
    return galicia_minimum.GaliciaPersonalAndFamilyAllowanceIn(
        regional_taxpayer_personal_allowance_in=draw(money(0, 900_000)),
        regional_descendants_allowance_in=draw(money(0, 1_500_000)),
        regional_ascendants_allowance_in=draw(money(0, 1_500_000)),
        regional_disability_allowance_in=draw(money(0, 3_000_000)),
    )


# --------------------------------------------------------------------------- #
# W2-M-02, W2-M-03 y W2-M-04 — mínimos autonómicos de Madrid (arts. 2 y 2 quater)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_taxpayer_allowance_inputs(draw):
    return madrid_taxpayer_minimum.MadridTaxpayerPersonalAllowanceIn(
        taxpayer_birth_date_in=draw(boundary_birth_date()),
        accrual_date_in=_accrual(),
    )


@st.composite
def madrid_ascendants_allowance_inputs(draw):
    return madrid_taxpayer_minimum.MadridAscendantsAllowanceIn(
        accrual_date_in=_accrual(),
        allowance_generating_ascendants_in=draw(ccaa_ascendants()),
    )


@st.composite
def madrid_descendants_allowance_inputs(draw):
    return madrid_descendants_minimum.MadridDescendantsAllowanceIn(
        accrual_date_in=_accrual(),
        allowance_generating_descendants_in=draw(ccaa_descendants()),
    )


@st.composite
def madrid_disability_allowance_inputs(draw):
    return madrid_disability_minimum.MadridDisabilityAllowanceIn(
        taxpayer_disability_level_in=draw(_ccaa_disability_level()),
        taxpayer_requires_assistance_or_reduced_mobility_in=draw(_boolean()),
        allowance_generating_ascendants_in=draw(ccaa_ascendants()),
        allowance_generating_descendants_in=draw(ccaa_descendants()),
    )


# --------------------------------------------------------------------------- #
# W2-GA-03 — deducción por nacimiento o adopción (art. 5.dos)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_birth_or_adoption_deduction_inputs(draw):
    return galicia_birth_deduction.GaliciaBirthOrAdoptionDeductionIn(
        # Arts. 5.dos.1 y 5.dos.2: el período del nacimiento y los dos siguientes.
        periods_since_birth_or_adoption_in=Integer(draw(st.integers(-1, 4))),
        multiple_birth_in=draw(_boolean()),
        child_position_among_qualifying_children_in=Integer(
            draw(st.integers(-1, 4))
        ),
        # Bases del art. 5.dos: 22.000 y 31.000 euros, con los dos signos.
        tax_base_minus_personal_and_family_allowance_in=draw(
            signed_money(40_000_000)
        ),
        municipality_population_in=Integer(draw(st.integers(0, 60_000))),
        municipality_from_merger_or_incorporation_in=draw(_boolean()),
        taxpayers_sharing_deduction_in=draw(ccaa_sharing_counter()),
        child_disability_level_in=draw(_ccaa_disability_level()),
    )


# --------------------------------------------------------------------------- #
# W2-GA-04 — deducciones por hijos y por acogimiento (art. 5.tres y 5.cuatro)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_children_family_deduction_inputs(draw):
    return galicia_family_deductions.GaliciaChildrenFamilyDeductionIn(
        descendants_generating_allowance_in=Integer(draw(st.integers(-1, 5))),
        large_family_title_in=draw(_boolean()),
        large_family_special_category_in=draw(_boolean()),
        # Contador sin cota legal superior en el art. 5.tres.2.b): cada hijo a
        # partir del tercero suma 250 euros.
        qualifying_children_count_in=Integer(draw(st.integers(-1, 6))),
        taxpayer_or_descendant_disability_at_least_65_in=draw(_boolean()),
        taxpayers_sharing_deduction_in=draw(ccaa_sharing_counter()),
    )


@st.composite
def galicia_foster_care_deduction_inputs(draw):
    return galicia_family_deductions.GaliciaFosterCareDeductionIn(
        fostered_minors_count_in=Integer(draw(st.integers(-1, 5))),
        preadoptive_fostered_minors_adopted_in_period_in=Integer(
            draw(st.integers(-1, 5))
        ),
        taxpayers_sharing_deduction_in=draw(ccaa_sharing_counter()),
    )


# --------------------------------------------------------------------------- #
# W2-GA-05 — guardería y alquiler de vivienda habitual (art. 5.cinco y 5.siete)
# --------------------------------------------------------------------------- #

# Art. 5.siete: el contrato de arrendamiento anterior al 1 de enero de 2003 no da
# derecho; el del propio día tampoco (`> |2003-01-01|`).
_LEASE_CONTRACT_DATES = (
    Date((2002, 12, 31)),
    Date((2003, 1, 1)),
    Date((2003, 1, 2)),
    Date((2018, 6, 15)),
    Date((2026, 12, 31)),
)


@st.composite
def galicia_childcare_deduction_inputs(draw):
    return galicia_care_and_rent.GaliciaChildcareDeductionIn(
        childcare_deduction_base_in=draw(signed_money(6_000_000)),
        children_aged_three_or_less_in=Integer(draw(st.integers(-1, 4))),
        both_parents_registered_in_social_security_in=draw(_boolean()),
        household_employee_registered_in_social_security_in=draw(_boolean()),
        tax_base_minus_personal_and_family_allowance_in=draw(
            signed_money(40_000_000)
        ),
        filing_mode_in=draw(_ccaa_filing_mode()),
        taxpayers_sharing_deduction_in=draw(ccaa_sharing_counter()),
    )


@st.composite
def galicia_primary_residence_rent_deduction_inputs(draw):
    return galicia_care_and_rent.GaliciaPrimaryResidenceRentDeductionIn(
        rent_deduction_base_in=draw(signed_money(6_000_000)),
        minor_children_count_in=Integer(draw(st.integers(-1, 4))),
        taxpayer_birth_date_in=draw(boundary_birth_date()),
        accrual_date_in=_accrual(),
        lease_contract_date_in=draw(st.sampled_from(_LEASE_CONTRACT_DATES)),
        deposit_or_denunciation_evidence_in=draw(_boolean()),
        tax_base_before_minimum_reductions_in=draw(signed_money(40_000_000)),
        tenant_disability_level_in=draw(_ccaa_disability_level()),
        filing_mode_in=draw(_ccaa_filing_mode()),
        taxpayers_sharing_deduction_in=draw(ccaa_sharing_counter()),
    )


# --------------------------------------------------------------------------- #
# W2-GA-06 — asistencia a mayores y banda ancha (art. 5.seis y 5.ocho)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_disabled_senior_assistance_deduction_inputs(draw):
    return galicia_assistance.GaliciaDisabledSeniorAssistanceDeductionIn(
        taxpayer_birth_date_in=draw(boundary_birth_date()),
        accrual_date_in=_accrual(),
        taxpayer_disability_level_in=draw(_ccaa_disability_level()),
        requires_assistance_or_reduced_mobility_in=draw(_boolean()),
        third_party_assistance_deduction_base_in=draw(signed_money(6_000_000)),
        tax_base_minus_personal_and_family_allowance_in=draw(
            signed_money(40_000_000)
        ),
        filing_mode_in=draw(_ccaa_filing_mode()),
        public_or_concerted_residence_user_in=draw(_boolean()),
    )


@st.composite
def galicia_high_speed_internet_deduction_inputs(draw):
    return galicia_assistance.GaliciaHighSpeedInternetDeductionIn(
        internet_deduction_base_in=draw(signed_money(2_000_000)),
        contract_subscribed_in_period_in=draw(_boolean()),
        line_for_sole_household_use_in=draw(_boolean()),
        provider_change_or_previous_lines_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# W2-GA-07 y W2-GA-08 — empresa nueva, mercado y proyectos (art. 5.nueve a 5.veintiuno)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_new_company_investment_deduction_inputs(draw):
    return galicia_new_company.GaliciaNewCompanyInvestmentDeductionIn(
        investment_deduction_base_in=draw(signed_money(40_000_000)),
        participation_and_entity_requirements_met_in=draw(_boolean()),
        innovative_technology_or_university_entity_in=draw(_boolean()),
    )


@st.composite
def galicia_new_company_financing_deduction_inputs(draw):
    return galicia_new_company.GaliciaNewCompanyFinancingDeductionIn(
        investment_deduction_base_in=draw(signed_money(40_000_000)),
        loaned_or_guaranteed_deduction_base_in=draw(signed_money(40_000_000)),
        participation_and_entity_requirements_met_in=draw(_boolean()),
        innovative_technology_or_university_entity_in=draw(_boolean()),
    )


@st.composite
def galicia_expansion_market_deduction_inputs(draw):
    return galicia_market_and_project.GaliciaExpansionMarketInvestmentDeductionIn(
        investment_deduction_base_in=draw(signed_money(40_000_000)),
        requirements_met_in=draw(_boolean()),
    )


@st.composite
def galicia_special_interest_project_deduction_inputs(draw):
    return (
        galicia_market_and_project.GaliciaSpecialInterestProjectInvestmentDeductionIn(
            investment_deduction_base_in=draw(signed_money(40_000_000)),
            requirements_met_in=draw(_boolean()),
        )
    )


# --------------------------------------------------------------------------- #
# W2-M-05 — nacimiento, adopción y adopción internacional (arts. 4 y 5)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_birth_or_adoption_deduction_inputs(draw):
    return madrid_birth_and_adoption.MadridBirthOrAdoptionDeductionIn(
        # Contador de hijos: el art. 4.1 lo multiplica por 721,70 euros.
        children_count_in=Integer(draw(st.integers(-1, 4))),
        multiple_birth_or_adoption_in=draw(_boolean()),
        first_period_in=draw(_boolean()),
        lives_with_both_parents_in=draw(_boolean()),
        filing_mode_in=draw(_ccaa_filing_mode()),
        taxpayers_sharing_deduction_in=draw(ccaa_sharing_counter()),
        article_4_income_limit_met_in=draw(_boolean()),
        family_unit_income_limit_met_in=draw(_boolean()),
    )


@st.composite
def madrid_international_adoption_deduction_inputs(draw):
    return madrid_birth_and_adoption.MadridInternationalAdoptionDeductionIn(
        adopted_children_count_in=Integer(draw(st.integers(-1, 4))),
        lives_with_both_adoptive_parents_in=draw(_boolean()),
        filing_mode_in=draw(_ccaa_filing_mode()),
        taxpayers_sharing_deduction_in=draw(ccaa_sharing_counter()),
    )


# --------------------------------------------------------------------------- #
# W2-M-06 — acogimiento familiar y de mayores (arts. 6 y 7)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_fostered_minor(draw):
    return madrid_foster_care.MadridFosteredMinor(
        # Art. 6.1: más de 183 días de acogimiento en el período.
        foster_care_days=Integer(draw(st.integers(-1, 366))),
        adopted_during_period=draw(_boolean()),
        taxpayers_sharing_deduction=draw(ccaa_sharing_counter()),
    )


@st.composite
def madrid_fostered_person(draw):
    return madrid_foster_care.MadridFosteredPerson(
        age=Integer(draw(st.integers(0, 100))),
        disability_level=draw(_ccaa_disability_level()),
        foster_care_days=Integer(draw(st.integers(-1, 366))),
        received_regional_grants=draw(_boolean()),
        # Art. 7.1: grado de parentesco del 1 al 4.
        relationship_degree=Integer(draw(st.integers(-1, 6))),
        taxpayers_sharing_deduction=draw(ccaa_sharing_counter()),
    )


@st.composite
def madrid_family_foster_care_deduction_inputs(draw):
    return madrid_foster_care.MadridFamilyFosterCareDeductionIn(
        fostered_minors_in=Array(draw(st.lists(madrid_fostered_minor(), max_size=3))),
        articles_6_7_8_income_limit_met_in=draw(_boolean()),
    )


@st.composite
def madrid_unpaid_elderly_foster_care_deduction_inputs(draw):
    return madrid_foster_care.MadridUnpaidElderlyFosterCareDeductionIn(
        fostered_persons_in=Array(draw(st.lists(madrid_fostered_person(), max_size=3))),
        articles_6_7_8_income_limit_met_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# W2-M-07 — arrendamiento de vivienda habitual (art. 8)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_primary_residence_lease_deduction_inputs(draw):
    return madrid_housing_lease.MadridPrimaryResidenceLeaseDeductionIn(
        # Art. 8: menos de 40 años.
        taxpayer_age_in=Integer(draw(st.integers(-1, 60))),
        rent_amounts_paid_in=draw(signed_money(6_000_000)),
        general_tax_base_in=draw(signed_money(60_000_000)),
        savings_tax_base_in=draw(signed_money(30_000_000)),
        articles_6_7_8_income_limit_met_in=draw(_boolean()),
        family_unit_income_limit_met_in=draw(_boolean()),
    )


@st.composite
def madrid_lease_expenses_deduction_inputs(draw):
    return madrid_housing_lease.MadridLeaseExpensesDeductionIn(
        lease_expenses_amount_in=draw(signed_money(6_000_000)),
    )


# --------------------------------------------------------------------------- #
# W2-M-08 — cuidado de ascendientes y jóvenes autónomos (arts. 7 bis y 16)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_ascendants_care_deduction_inputs(draw):
    return madrid_ascendants_and_selfemployment.MadridAscendantsCareDeductionIn(
        entitled_ascendants_count_in=Integer(draw(st.integers(-1, 4))),
        taxpayers_sharing_deduction_in=draw(ccaa_sharing_counter()),
    )


@st.composite
def madrid_young_selfemployment_deduction_inputs(draw):
    return madrid_ascendants_and_selfemployment.MadridYoungSelfEmploymentDeductionIn(
        taxpayer_age_in=Integer(draw(st.integers(-1, 60))),
        first_census_registration_in=draw(_boolean()),
        activity_mainly_in_madrid_in=draw(_boolean()),
        registered_for_one_year_in=draw(_boolean()),
    )
