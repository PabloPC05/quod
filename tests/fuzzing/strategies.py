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

Fronteras: `LEGAL_THRESHOLDS_CENTS` guarda los umbrales de la Oleada 1, que
comparten todos los tests, y `_boundaries(u)` devuelve `u-0.01`, `u` y `u+0.01`
—los tres puntos de `AGENTS.md` §3.3, con el `0` que ya está en el dominio— para
cada tope legal propio de un *scope* de la capa autonómica. `money(min, max,
extra)` mezcla los dos conjuntos sin tocar el de la Oleada 1.
"""

from __future__ import annotations

import datetime as dt

from hypothesis import strategies as st

import _bridge

# Las estrategias compartidas de la Oleada 1 y 2 viven en `lirpf_2026`; se
# registra ese paquete (y el runtime) y no los de los shards que no los usan.
_bridge.ensure(_bridge.PACKAGE)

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
tax_bases_integration = _bridge.module("Tax_bases_integration")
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


def _boundaries(*amount_cents: int) -> tuple[int, ...]:
    """Los cuatro puntos de frontera de AGENTS.md §3.3: `u-0.01`, `u` y `u+0.01`.

    Los umbrales de la Oleada 1 viven en `LEGAL_THRESHOLDS_CENTS`; los topes de las
    deducciones autonómicas de la Oleada 2A son de cada `scope` y cada estrategia
    los pide aquí. El cuarto punto, `$0`, lo aporta siempre el dominio de `money`.
    """
    return tuple(
        amount + delta for amount in amount_cents for delta in (-1, 0, 1)
    )


def money(
    min_cents: int = 0, max_cents: int = 50_000_000, extra: tuple[int, ...] = ()
) -> st.SearchStrategy:
    """Importe en céntimos: umbrales legales ±1 céntimo y valores arbitrarios.

    `extra` añade los umbrales propios del *scope* que se está fuzzeando —los topes
    de las deducciones autonómicas de la Oleada 2A— sin tocar los de la Oleada 1,
    que son compartidos por todos los tests.
    """
    thresholds = sorted(
        {
            value
            for value in (*LEGAL_THRESHOLDS_CENTS, *extra)
            if min_cents <= value <= max_cents
        }
    )
    return _sample(min_cents, max_cents - min_cents + 1, thresholds, Money)


def signed_money(
    max_cents: int = 50_000_000, extra: tuple[int, ...] = ()
) -> st.SearchStrategy:
    """Importe con signo (pérdidas patrimoniales, bases imponibles negativas)."""
    return money(-max_cents, max_cents, extra)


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
# Bases imponibles (arts. 48 y 49)
# --------------------------------------------------------------------------- #


@st.composite
def savings_tax_base_inputs(draw):
    """Entradas de `SavingsTaxBase` (art. 49): saldos del período con signo y
    pendientes de ejercicios anteriores no negativas, con los umbrales legales
    ±1 céntimo que fija `money`."""
    return tax_bases_integration.SavingsTaxBaseIn(
        net_movable_capital_income_in=draw(signed_money(20_000_000)),
        excess_related_party_income_in=draw(money(0, 2_000_000)),
        savings_capital_gain_or_loss_in=draw(signed_money(20_000_000)),
        pending_movable_capital_income_loss_from_prior_years_in=draw(
            money(0, 10_000_000)
        ),
        pending_savings_capital_loss_from_prior_years_in=draw(money(0, 10_000_000)),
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


@st.composite
def primary_residence_transitional_deduction_inputs(draw):
    """DT 18.ª.2 con la comprobación patrimonial del art. 70.1 a 31-12-2012 (ADR 085).

    Las cantidades satisfechas y la base máxima anual entran sin signo negativo
    (dominio de la ley: una base de deducción no es negativa, ADR 003 §4.1), con
    la frontera de los 9.040 € de la base máxima del art. 68.1 a 31-12-2012. Los
    tres datos patrimoniales son `optional of money` y se generan de forma
    independiente, de modo que el fuzzing cubre también las combinaciones
    parciales: con cualquiera ausente la comprobación no se aplica y la base no
    cambia. El patrimonio final se genera con signo libre respecto al inicial,
    porque el aumento (final − inicial) puede ser negativo: es el caso de
    patrimonio que disminuye, en el que solo cuentan los intereses (ADR 085).
    """
    return state_deductions.PrimaryResidenceTransitionalDeductionIn(
        housing_acquired_or_construction_amounts_paid_before_2013_in=draw(_boolean()),
        rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017_in=draw(_boolean()),
        disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017_in=draw(_boolean()),
        deduction_practiced_before_2013_in=draw(_boolean()),
        article_68_1_2_2012_wording_applied_in=draw(_boolean()),
        amounts_paid_in_the_period_in=draw(money(0, 2_000_000, extra=(904_000,))),
        transitional_housing_deduction_rate_in=draw(percentage()),
        maximum_annual_deduction_base_in=draw(money(0, 2_000_000, extra=(904_000,))),
        patrimony_at_period_start_in=draw(option(money(0, 100_000_000))),
        patrimony_at_period_end_in=draw(option(money(0, 100_000_000))),
        interest_and_financing_expenses_in=draw(option(money(0, 2_000_000))),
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


# --------------------------------------------------------------------------- #
# Oleada 2A — cierre de la capa autonómica: Galicia W2-GA-09..15 y Madrid
# W2-M-09..18
#
# Los diecisiete tickets de la tanda no declaran `zero_divisor_fields`, pero cuatro
# de sus *scope* dividen por un contador y lo protegen con `max of (…, 1)`:
# `GaliciaSchoolMaterialsDeduction` (`computable_family_members`),
# `MadridEducationExpensesDeduction` (`taxpayers_sharing_deduction`) y
# `MadridDeductionsIncomeLimits` (`family_unit_members`); `GaliciaEmptyDwelling*` y
# `MadridVacantHousingLeaseDeduction` multiplican por un contador acotado con
# `Integer.max of (…, 0)`. Las estrategias sortean el cero y los negativos en todos
# ellos, así que el `DivisionByZero` y la deducción negativa son alcanzables.
#
# Las `edge_classes` del ticket se reparten igual que en la Oleada 2:
# `negative_money` en las bases de deducción, las cuotas de referencia y las
# cuotas de titularidad; `empty_and_singleton_list` en las listas (`regional_deductions`,
# `students`, `study_loans`, `investments`); `boundary_dates` en las edades, que
# entran ya resueltas como `integer` y se sortean en su umbral exacto; y
# `zero_divisor` en los contadores anteriores.
# --------------------------------------------------------------------------- #

galicia_donations_and_agrarian = _bridge.ccaa_module(
    "Galicia_donations_and_agrarian_deductions"
)
galicia_energy = _bridge.ccaa_module("Galicia_energy_deductions")
galicia_heritage_and_village = _bridge.ccaa_module(
    "Galicia_heritage_and_village_deductions"
)
galicia_empty_dwelling = _bridge.ccaa_module("Galicia_empty_dwelling_deductions")
galicia_subsidy = _bridge.ccaa_module("Galicia_subsidy_deductions")
galicia_school_materials = _bridge.ccaa_module("Galicia_school_materials_deduction")
galicia_tax_liability = _bridge.ccaa_module("Galicia_tax_liability")
madrid_vacant_and_depopulation = _bridge.ccaa_module(
    "Madrid_vacant_and_depopulation_housing_deductions"
)
madrid_deferred_housing = _bridge.ccaa_module("Madrid_deferred_housing_deductions")
madrid_education = _bridge.ccaa_module("Madrid_education_deductions")
madrid_mortgage_interest = _bridge.ccaa_module("Madrid_mortgage_interest_deductions")
madrid_studies = _bridge.ccaa_module("Madrid_studies_deductions")
madrid_large_family = _bridge.ccaa_module("Madrid_large_family_deductions")
madrid_investment = _bridge.ccaa_module("Madrid_investment_deductions")
madrid_donations = _bridge.ccaa_module("Madrid_donations_deduction")
madrid_deduction_limits = _bridge.ccaa_module("Madrid_deduction_limits")
madrid_regional_settlement = _bridge.ccaa_module("Madrid_regional_settlement")

MADRID_LARGE_FAMILY_GENERAL = enum(
    madrid_large_family.MadridLargeFamilyCategory,
    madrid_large_family.MadridLargeFamilyCategory.Code.General,
)
MADRID_LARGE_FAMILY_SPECIAL = enum(
    madrid_large_family.MadridLargeFamilyCategory,
    madrid_large_family.MadridLargeFamilyCategory.Code.Special,
)


def _large_family_category() -> st.SearchStrategy:
    return st.sampled_from([MADRID_LARGE_FAMILY_GENERAL, MADRID_LARGE_FAMILY_SPECIAL])


# Cuotas de titularidad, de propiedad y de participación de los arts. 5.trece, 5.dieciocho,
# 5.veintitrés y 8 ter: 0, un céntimo, un cuarto, un medio, tres cuartos, la unidad y los dos
# fuera de dominio (negativa y superior a la unidad), que es donde el prorrateo invierte el
# signo si el `Decimal.max` del módulo no lo protege.
_OWNERSHIP_SHARES = (
    Decimal(0),
    Decimal(1, 100),
    Decimal(1, 4),
    Decimal(1, 2),
    Decimal(3, 4),
    Decimal(1),
    Decimal(-1, 4),
    Decimal(5, 4),
)


def ccaa_ownership_share() -> st.SearchStrategy:
    """`edge_class zero_divisor` y `negative_money`: cuota de titularidad en [0, 1]."""
    return st.sampled_from(_OWNERSHIP_SHARES)


# Tipos medios y porcentajes autonómicos: el 5, 10, 15, 20, 25 y 50 % de los artículos, el
# 100 % y los dos fuera de dominio (negativo y por encima de la unidad).
_CCAA_RATES = (
    Decimal(0),
    Decimal(1, 100),
    Decimal(5, 100),
    Decimal(10, 100),
    Decimal(15, 100),
    Decimal(20, 100),
    Decimal(25, 100),
    Decimal(50, 100),
    Decimal(1),
    Decimal(-1, 10),
    Decimal(3, 2),
)


def ccaa_rate() -> st.SearchStrategy:
    """Tipo medio autonómico (`regional_general_average_tax_rate`) y porcentajes."""
    return st.sampled_from(_CCAA_RATES)


# Miembros computables de la unidad familiar (art. 5.veinticinco.4): el divisor del cociente
# protegido con `Decimal.max of (…, 1.0)`, con el cero y los negativos de `zero_divisor`.
_MEMBERS = (
    Decimal(-1),
    Decimal(0),
    Decimal(1),
    Decimal(2),
    Decimal(3),
    Decimal(4),
    Decimal(1, 2),
)


def ccaa_computable_members() -> st.SearchStrategy:
    """`edge_class zero_divisor`: miembros computables y su medio miembro fuera de dominio."""
    return st.sampled_from(_MEMBERS)


def ccaa_threshold_counter(values: tuple[int, ...]) -> st.SearchStrategy:
    """Contador entero sorteado en las fronteras exactas del ticket."""
    return st.sampled_from(values).map(Integer)


# --------------------------------------------------------------------------- #
# W2-GA-09 — donaciones para investigación e inversión agraria (arts. 5.Doce y 5.Quince)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_research_donations_deduction_inputs(draw):
    """Art. 5.Doce: 25 % de los donativos con el tope del 10 % de la cuota íntegra."""
    return galicia_donations_and_agrarian.GaliciaResearchDonationsDeductionIn(
        donation_deduction_base_in=draw(signed_money(4_000_000)),
        # «dicha cuota» es la cuota íntegra autonómica completa (art. 73 LIRPF): entra con
        # signo para ejercitar el suelo en cero de ADR 003 §4.1 sobre el tope.
        regional_gross_tax_in=draw(signed_money(3_000_000)),
    )


@st.composite
def galicia_agrarian_company_investment_deduction_inputs(draw):
    """Art. 5.Quince: 20 % de la base con el límite conjunto de 20.000 euros."""
    return galicia_donations_and_agrarian.GaliciaAgrarianCompanyInvestmentDeductionIn(
        investment_deduction_base_in=draw(
            signed_money(4_000_000, _boundaries(2_000_000))
        ),
        requirements_met_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# W2-GA-10 — climatización renovable y eficiencia energética (arts. 5.Trece y 5.Dieciocho)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_renewable_climatization_deduction_inputs(draw):
    """Art. 5.Trece: 5 % de la instalación con el tope de 280 euros por sujeto pasivo.

    El tope se alcanza con 5.600 euros de base y la cuota de titularidad a la unidad, así que
    la frontera del importe se sortea en los 560.000 céntimos de base.
    """
    return galicia_energy.GaliciaRenewableClimatizationDeductionIn(
        installation_deduction_base_in=draw(
            signed_money(1_000_000, _boundaries(560_000))
        ),
        ownership_share_in=draw(ccaa_ownership_share()),
        requirements_met_in=draw(_boolean()),
    )


@st.composite
def galicia_energy_efficiency_works_deduction_inputs(draw):
    """Art. 5.Dieciocho: 15 % de la obra con base máxima de 9.000 euros más honorarios."""
    return galicia_energy.GaliciaEnergyEfficiencyWorksDeductionIn(
        # El tope de 9.000 euros acota la base; el de 150 euros, los honorarios y las tasas.
        works_deduction_base_in=draw(signed_money(2_000_000, _boundaries(900_000))),
        certificate_fees_and_rates_in=draw(signed_money(40_000, _boundaries(15_000))),
        ownership_share_in=draw(ccaa_ownership_share()),
        requirements_met_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# W2-GA-11 — centros históricos y aldeas modelo (arts. 5.Catorce y 5.Veinte)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_historic_centre_rehabilitation_deduction_inputs(draw):
    """Art. 5.Catorce: 15 % de la rehabilitación con el tope de 9.000 euros."""
    return (
        galicia_heritage_and_village.GaliciaHistoricCentreRehabilitationDeductionIn(
            # El tope de 9.000 euros se alcanza con 60.000 euros de base.
            rehabilitation_deduction_base_in=draw(
                signed_money(20_000_000, _boundaries(6_000_000))
            ),
            requirements_met_in=draw(_boolean()),
        )
    )


@st.composite
def galicia_model_village_housing_deduction_inputs(draw):
    """Art. 5.Veinte: 15 % con base máxima de 9.000 o de 4.500 euros según el destino."""
    return galicia_heritage_and_village.GaliciaModelVillageHousingDeductionIn(
        acquisition_deduction_base_in=draw(
            signed_money(2_000_000, _boundaries(450_000, 900_000))
        ),
        housing_is_habitual_residence_in=draw(_boolean()),
        requirements_met_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# W2-GA-12 — viviendas vacías (arts. 5.Veintidós y 5.Veintitrés)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_empty_dwelling_refurbishment_deduction_inputs(draw):
    """Art. 5.Veintidós: 15 % de la adecuación con base máxima anual de 3.000 o 6.000 euros."""
    return galicia_empty_dwelling.GaliciaEmptyDwellingRefurbishmentDeductionIn(
        works_deduction_base_in=draw(
            signed_money(2_000_000, _boundaries(300_000, 600_000))
        ),
        # Art. 5.Veintidós.5: dos o tres viviendas elevan el tope; una sola lo deja en 3.000.
        dwellings_leased_in_period_in=draw(
            ccaa_threshold_counter((-1, 0, 1, 2, 3, 4))
        ),
        requirements_met_in=draw(_boolean()),
        regional_gross_tax_in=draw(signed_money(1_000_000)),
    )


@st.composite
def galicia_empty_dwelling_lease_deduction_inputs(draw):
    """Art. 5.Veintitrés: 500 euros por vivienda, con el tope de la cuota íntegra."""
    return galicia_empty_dwelling.GaliciaEmptyDwellingLeaseDeductionIn(
        # Art. 5.Veintitrés.1.d): «un máximo de tres viviendas»; 3 es la frontera.
        vacant_dwellings_leased_in=draw(ccaa_threshold_counter((-1, 0, 1, 2, 3, 4))),
        ownership_share_in=draw(ccaa_ownership_share()),
        # Art. 5.Veintitrés.1: la renta mensual no puede superar los 700 euros.
        monthly_rent_in=draw(money(0, 150_000, _boundaries(70_000))),
        requirements_met_in=draw(_boolean()),
        regional_gross_tax_in=draw(signed_money(500_000)),
    )


# --------------------------------------------------------------------------- #
# W2-GA-13 — subvenciones y ayudas (arts. 5.dieciséis, 5.diecisiete y 5.diecinueve)
# --------------------------------------------------------------------------- #


@st.composite
def _subsidy_deduction_inputs(draw, scope):
    """Los tres *scope* del ticket comparten forma: base de la subvención y tipo medio."""
    return scope(
        subsidy_deduction_base_in=draw(signed_money(1_000_000)),
        # `optional of decimal`: el tipo medio solo existe si hay cuota general positiva.
        regional_general_average_tax_rate_in=draw(option(ccaa_rate())),
    )


def galicia_forest_fire_subsidy_deduction_inputs():
    return _subsidy_deduction_inputs(
        galicia_subsidy.GaliciaForestFireSubsidyDeductionIn
    )


def galicia_als_subsidy_deduction_inputs():
    return _subsidy_deduction_inputs(galicia_subsidy.GaliciaAlsSubsidyDeductionIn)


def galicia_thalidomide_aid_deduction_inputs():
    return _subsidy_deduction_inputs(galicia_subsidy.GaliciaThalidomideAidDeductionIn)


# --------------------------------------------------------------------------- #
# W2-GA-14 — material escolar y becas (art. 5.Veinticinco)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_school_materials_expense(draw):
    """Un descendiente del art. 5.Veinticinco con su gasto deducible y su beca."""
    return galicia_school_materials.GaliciaSchoolMaterialsExpense(
        # El tope de 105 euros por descendiente se alcanza con 700 euros de gasto.
        deductible_expense=draw(signed_money(200_000, _boundaries(70_000))),
        public_scholarship_for_same_school_year=draw(_boolean()),
    )


@st.composite
def galicia_school_materials_deduction_inputs(draw):
    """Art. 5.Veinticinco: 15 % del gasto, tope por descendiente y renta per cápita."""
    return galicia_school_materials.GaliciaSchoolMaterialsDeductionIn(
        descendants_in=Array(
            draw(st.lists(galicia_school_materials_expense(), max_size=3))
        ),
        # Art. 5.Veinticinco.4: la frontera es la renta per cápita de 30.000 euros.
        family_income_in=draw(signed_money(4_000_000, _boundaries(3_000_000))),
        computable_family_members_in=draw(ccaa_computable_members()),
    )


# --------------------------------------------------------------------------- #
# W2-GA-15 — liquidación autonómica de Galicia (art. 77 LIRPF)
# --------------------------------------------------------------------------- #


@st.composite
def galicia_tax_liability_inputs(draw):
    """Art. 77: cuota íntegra autonómica menos la mitad del art. 68 y las deducciones."""
    return galicia_tax_liability.GaliciaTaxLiabilityIn(
        regional_personal_and_family_allowance_in=draw(signed_money(3_000_000)),
        state_personal_and_family_allowance_in=draw(signed_money(3_000_000)),
        general_taxable_base_in=draw(money(0, 60_000_000)),
        savings_taxable_base_in=draw(money(0, 30_000_000)),
        food_annuities_to_children_in=draw(money(0, 9_000_000)),
        children_entitled_to_descendants_allowance_in=draw(_boolean()),
        article_68_2_to_68_5_deductions_in=draw(signed_money(2_000_000)),
        # `edge_class empty_and_singleton_list`: la lista de deducciones autonómicas va de 0
        # a 3 importes y puede traer importes fuera de dominio.
        regional_deductions_in=Array(draw(st.lists(signed_money(1_000_000), max_size=3))),
    )


# --------------------------------------------------------------------------- #
# W2-M-09 — viviendas vacías y cambio de residencia (arts. 8 ter, 10 bis y 10 ter)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_vacant_housing_lease_deduction_inputs(draw):
    """Art. 8 ter: 1.000 euros por inmueble prorrateados por la cuota de propiedad."""
    return madrid_vacant_and_depopulation.MadridVacantHousingLeaseDeductionIn(
        leased_dwellings_count_in=draw(ccaa_threshold_counter((-1, 0, 1, 2, 3, 4, 5, 6))),
        property_ownership_share_in=draw(ccaa_ownership_share()),
        # Art. 8 ter.2.c): «un máximo de cinco inmuebles»; 5 es la frontera cerrada.
        owned_dwelling_count_in=draw(ccaa_threshold_counter((-1, 0, 4, 5, 6, 7))),
        lease_requirements_met_in=draw(_boolean()),
    )


@st.composite
def madrid_depopulation_residence_change_deduction_inputs(draw):
    """Art. 10 bis: 1.000 euros por el cambio de residencia a un municipio pequeño."""
    return (
        madrid_vacant_and_depopulation.MadridDepopulationResidenceChangeDeductionIn(
            # «Menores de treinta y cinco años»: 34, 35 y 36.
            taxpayer_age_in=draw(ccaa_threshold_counter((-1, 0, 34, 35, 36, 60))),
            # «Inferior a 2.500 habitantes»: 2.499, 2.500 y 2.501.
            municipality_population_in=draw(
                ccaa_threshold_counter((0, 2_499, 2_500, 2_501, 5_000))
            ),
            residence_maintained_in=draw(_boolean()),
            articles_10_to_13_bis_income_limit_met_in=draw(_boolean()),
        )
    )


# --------------------------------------------------------------------------- #
# W2-M-10 — deducciones diferidas de vivienda (arts. 10 ter y 13)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_depopulation_housing_acquisition_deduction_inputs(draw):
    """Art. 10 ter: el 10 % del precio, en décimas partes y con tope de 1.546,50 euros."""
    return (
        madrid_deferred_housing.MadridDepopulationHousingAcquisitionDeductionIn(
            taxpayer_age_in=draw(ccaa_threshold_counter((-1, 0, 34, 35, 36, 60))),
            # El tope de 1.546,50 euros se alcanza con 154.650 euros de precio de adquisición.
            acquisition_price_in=draw(
                signed_money(20_000_000, _boundaries(15_465_000))
            ),
            municipality_population_in=draw(
                ccaa_threshold_counter((0, 2_499, 2_500, 2_501, 5_000))
            ),
            residence_maintained_in=draw(_boolean()),
            articles_10_to_13_bis_income_limit_met_in=draw(_boolean()),
        )
    )


@st.composite
def madrid_birth_or_adoption_housing_deduction_inputs(draw):
    """Art. 13: la misma décima parte del art. 10 ter, solo con el límite de renta."""
    return madrid_deferred_housing.MadridBirthOrAdoptionHousingDeductionIn(
        acquisition_price_in=draw(signed_money(20_000_000, _boundaries(15_465_000))),
        articles_10_to_13_bis_income_limit_met_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# W2-M-11 — gastos de educación y empleados del hogar (arts. 11 y 11 bis)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_student_education_expenses(draw):
    """Un alumno del art. 11 con su escolaridad, su uniforme y sus becas."""
    return madrid_education.MadridStudentEducationExpenses(
        # El tope de 927,90 euros del 15 % se alcanza con 6.186 euros de escolaridad.
        schooling_and_languages_amount=draw(
            signed_money(1_000_000, _boundaries(618_600))
        ),
        school_uniform_amount=draw(signed_money(200_000)),
        first_cycle_infant_education=draw(_boolean()),
        grants_covering_expenses=draw(signed_money(500_000)),
        taxpayers_sharing_deduction=draw(ccaa_sharing_counter()),
    )


@st.composite
def madrid_education_expenses_deduction_inputs(draw):
    """Art. 11: 15 % de escolaridad y 5 % de uniforme, con tope por alumno y por ciclo."""
    return madrid_education.MadridEducationExpensesDeductionIn(
        # `edge_class empty_and_singleton_list`: de 0 a 3 alumnos.
        students_in=Array(draw(st.lists(madrid_student_education_expenses(), max_size=3))),
        articles_10_to_13_bis_income_limit_met_in=draw(_boolean()),
    )


@st.composite
def madrid_household_employee_contributions_deduction_inputs(draw):
    """Art. 11 bis: 25 % o 40 % de las cotizaciones, con tope de 463,95 o 618,60 euros."""
    return madrid_education.MadridHouseholdEmployeeContributionsDeductionIn(
        # Los dos topes se alcanzan con 1.855,80 y 1.546,50 euros de cotizaciones.
        household_employee_contributions_in=draw(
            signed_money(400_000, _boundaries(154_650, 185_580))
        ),
        large_family_titleholder_in=draw(_boolean()),
        articles_10_to_13_bis_income_limit_met_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# W2-M-12 — intereses de préstamos hipotecarios (arts. 10 y 12)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_mortgage_cost_increase_deduction_inputs(draw):
    """Art. 10: 25 % del exceso de intereses con tope de 300 euros."""
    return madrid_mortgage_interest.MadridMortgageCostIncreaseDeductionIn(
        interest_paid_in=draw(signed_money(500_000)),
        interest_at_december_2022_euribor_in=draw(signed_money(500_000)),
        # Art. 10.1: precio de adquisición máximo de 390.000 euros.
        acquisition_price_in=draw(
            signed_money(45_000_000, _boundaries(39_000_000))
        ),
        articles_10_to_13_bis_income_limit_met_in=draw(_boolean()),
        article_12_deduction_applied_in=draw(_boolean()),
    )


@st.composite
def madrid_young_mortgage_interest_deduction_inputs(draw):
    """Art. 12: 25 % de los intereses pagados por menores de 31 años, tope 1.031 euros."""
    return madrid_mortgage_interest.MadridYoungMortgageInterestDeductionIn(
        # «No podrán superar los 30 años» de edad: 29, 30 y 31 son las tres fronteras.
        taxpayer_age_in=draw(ccaa_threshold_counter((-1, 0, 29, 30, 31, 60))),
        interest_paid_in=draw(signed_money(500_000, _boundaries(412_400))),
    )


# --------------------------------------------------------------------------- #
# W2-M-13 — intereses de préstamos de estudios y jóvenes estudiantes (arts. 12 bis y 12 ter)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_study_loan(draw):
    """Un préstamo de estudios del art. 12 bis y su entidad concedente."""
    return madrid_studies.MadridStudyLoan(
        interest_paid=draw(signed_money(150_000)),
        granted_by_credit_entity=draw(_boolean()),
    )


@st.composite
def madrid_studies_loan_interest_deduction_inputs(draw):
    """Art. 12 bis: los intereses de los préstamos de estudios concedidos por una entidad."""
    return madrid_studies.MadridStudiesLoanInterestDeductionIn(
        # `edge_class empty_and_singleton_list`: de 0 a 3 préstamos.
        study_loans_in=Array(draw(st.lists(madrid_study_loan(), max_size=3))),
    )


@st.composite
def madrid_young_studies_deduction_inputs(draw):
    """Art. 12 ter: 50 % de las tasas, con tope de 400 euros y 300 días cotizados."""
    return madrid_studies.MadridYoungStudiesDeductionIn(
        # «Menores de 30 años»: 29, 30 y 31; los 300 días de alta, en su frontera.
        taxpayer_age_in=draw(ccaa_threshold_counter((-1, 0, 29, 30, 31, 45))),
        # El tope de 400 euros se alcanza con 800 euros de tasas.
        registration_fees_paid_in=draw(signed_money(200_000, _boundaries(80_000))),
        social_security_registered_days_in=draw(
            ccaa_threshold_counter((-1, 0, 299, 300, 301, 365))
        ),
        full_course_enrolled_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# W2-M-14 — familia numerosa (arts. 13 bis y 14)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_large_family_deduction_inputs(draw):
    """Art. 13 bis: el 50 % (general) o el 100 % (especial) de la cuota íntegra autonómica."""
    return madrid_large_family.MadridLargeFamilyDeductionIn(
        # El tope de la categoría general se alcanza con 12.372 euros de cuota al 50 % y el de
        # la especial con 6.186 euros al 100 %.
        regional_gross_tax_in=draw(
            signed_money(20_000_000, _boundaries(618_600, 1_237_200))
        ),
        large_family_category_in=draw(_large_family_category()),
        filing_mode_in=draw(_ccaa_filing_mode()),
    )


@st.composite
def madrid_low_income_large_family_deduction_inputs(draw):
    """Art. 14: el 10 % de la cuota íntegra autonómica remanente, con base imponible máxima.

    Las dos magnitudes que minoran la cuota son sumas de deducciones ya formadas —«el resto de
    deducciones autonómicas» y la parte estatal que el art. 77.1.a) LIRPF imputa a la cuota
    autonómica (nota 4 del módulo)—, así que su dominio legal es el de los importes no negativos
    (ADR 003 §4.1) y el módulo no las acota: un negativo las restaría, y la deducción del art. 14
    superaría el 10 % de la cuota íntegra. La cuota íntegra sí entra con signo, que es la clase
    `negative_money` del ticket y el dato que el módulo acota en `$0` (nota 5).
    """
    return madrid_large_family.MadridLowIncomeLargeFamilyDeductionIn(
        regional_gross_tax_in=draw(signed_money(30_000_000)),
        other_regional_deductions_in=draw(money(0, 10_000_000)),
        state_deductions_against_regional_gross_tax_in=draw(
            money(0, 10_000_000)
        ),
        general_tax_base_in=draw(signed_money(30_000_000)),
        savings_tax_base_in=draw(signed_money(10_000_000)),
        # Art. 14: al menos dos descendientes con derecho; la suma de bases no pasa de 24.744 €.
        entitled_descendants_count_in=draw(
            ccaa_threshold_counter((-1, 0, 1, 2, 3, 4))
        ),
    )


# --------------------------------------------------------------------------- #
# W2-M-15 — inversiones (arts. 15, 17 y 17 bis)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_entity_investment(draw):
    """Una inversión del art. 15 en una entidad nueva, universitaria o de investigación."""
    return madrid_investment.MadridEntityInvestment(
        investment_amount=draw(signed_money(3_000_000)),
        university_or_research_entity=draw(_boolean()),
        requirements_met=draw(_boolean()),
    )


@st.composite
def madrid_new_entity_investment_deduction_inputs(draw):
    """Art. 15: 40 % en entidades nuevas y 50 % en universitarias, con dos cestas topadas."""
    return madrid_investment.MadridNewEntityInvestmentDeductionIn(
        # `edge_class empty_and_singleton_list`: de 0 a 3 inversiones.
        investments_in=Array(draw(st.lists(madrid_entity_investment(), max_size=3))),
    )


@st.composite
def madrid_mab_investment_deduction_inputs(draw):
    """Art. 17: 20 % de la inversión en el MAB, con tope de 10.310 euros."""
    return madrid_investment.MadridMabInvestmentDeductionIn(
        # El tope de 10.310 euros se alcanza con 51.550 euros de inversión.
        investment_amount_in=draw(signed_money(8_000_000, _boundaries(5_155_000))),
        requirements_met_in=draw(_boolean()),
    )


@st.composite
def madrid_new_resident_investment_deduction_inputs(draw):
    """Art. 17 bis: 20 % del valor de adquisición, con la incompatibilidad del número 5."""
    return madrid_investment.MadridNewResidentInvestmentDeductionIn(
        acquisition_value_in=draw(signed_money(8_000_000)),
        requirements_met_in=draw(_boolean()),
        articles_15_and_17_deductions_applied_in=draw(_boolean()),
    )


# --------------------------------------------------------------------------- #
# W2-M-16 — donaciones (art. 16)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_donations_deduction_inputs(draw):
    """Art. 16: 15 % de las donaciones con el límite del 10 % de la base del art. 18.1."""
    return madrid_donations.MadridDonationsDeductionIn(
        donations_to_foundations_in=draw(signed_money(2_000_000)),
        donations_to_sports_clubs_in=draw(signed_money(2_000_000)),
        # La calcula `MadridDeductionsIncomeLimits` (W2-M-17); entra con signo por ADR 003 §4.1.
        donations_base_limit_in=draw(signed_money(1_000_000)),
    )


# --------------------------------------------------------------------------- #
# W2-M-17 — límites de renta de las deducciones (art. 18)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_deductions_income_limits_inputs(draw):
    """Art. 18.1: los cuatro límites de renta y la base de las donaciones del art. 16."""
    return madrid_deduction_limits.MadridDeductionsIncomeLimitsIn(
        # 26.414,22 y 37.322,20 euros (individual y conjunta) son las dos fronteras del
        # art. 18.1.a) y b): se sortean en el importe exacto y en sus dos céntimos vecinos.
        general_tax_base_in=draw(
            signed_money(4_000_000, _boundaries(2_641_422, 3_732_220))
        ),
        savings_tax_base_in=draw(signed_money(2_000_000)),
        # 61.860 euros (art. 18.1.c) y 30.930 euros por miembro (art. 18.1.d).
        family_unit_tax_bases_sum_in=draw(
            signed_money(8_000_000, _boundaries(3_093_000, 6_186_000))
        ),
        filing_mode_in=draw(_ccaa_filing_mode()),
        # `edge_class zero_divisor`: el divisor del art. 18.1.d se protege con `max of (…, 1)`.
        family_unit_members_in=draw(ccaa_threshold_counter((-2, 0, 1, 2, 3, 4, 5))),
        general_taxable_base_in=draw(signed_money(4_000_000)),
        savings_taxable_base_in=draw(signed_money(2_000_000)),
    )


# --------------------------------------------------------------------------- #
# W2-M-18 — liquidación autonómica de Madrid (art. 77 LIRPF)
# --------------------------------------------------------------------------- #


@st.composite
def madrid_regional_settlement_inputs(draw):
    """Art. 77.1.a): cuota íntegra autonómica menos la mitad del art. 68 y las deducciones."""
    return madrid_regional_settlement.MadridRegionalSettlementIn(
        general_base_regional_gross_tax_in=draw(signed_money(30_000_000)),
        savings_base_regional_gross_tax_in=draw(signed_money(10_000_000)),
        regional_personal_and_family_allowance_in=draw(signed_money(3_000_000)),
        state_personal_and_family_allowance_in=draw(signed_money(3_000_000)),
        article_68_2_to_68_5_deductions_in=draw(signed_money(2_000_000)),
        total_regional_deductions_in=draw(signed_money(5_000_000)),
    )
