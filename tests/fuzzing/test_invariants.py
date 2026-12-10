"""Fuzzing de invariantes fiscales sobre el backend Python de `clerk build`.

Wave Gate 3 de `docs/PLAN.md`: ≥10.000 perfiles por ejecución completa sin
`ConflictError`, sin divisiones por cero y sin errores de evaluación, más las
invariantes que la ley impone aunque el caso sea extremo.

Ejecución (el `clerk build` previo es obligatorio: sin `_target/python` la
suite se salta, y en CI falla porque el paso define `QUOD_FUZZ_REQUIRE_TARGET`):

    LD_LIBRARY_PATH= nix develop --command bash -c \\
        'clerk build && python3 -m pytest tests/fuzzing'

Perfiles (ver `conftest.py`): `default` = 10.000 ejemplos por test —la
ejecución completa de la Wave Gate—, `ci` = 4.000 por test para el paso de CI y
`fast` = 200 para iterar. `QUOD_FUZZ_EXAMPLES` pone el techo que se quiera.

Tiempos medidos en el portátil de desarrollo (6 núcleos, con otros agentes de la
Wave Gate compilando en paralelo):

- `default`, 13 tests de 10.000 ejemplos: 10 min 13 s, exit 0. Los más lentos
  son `test_minimo_personal_allowances` (167 s) y
  `test_modelo100_core_identities` (117 s). Las estrategias gastan un solo
  sorteo de `integer` por importe para no multiplicar el coste, y los `xfail`
  cuya base de ejemplos ya guarda el contraejemplo fallan en el primero.
- `ci`, 4.000 por test: 4 min 26 s.
- `fast`, 200 por test: 20 s.

El runtime de Catala 1.3.2 llama `Conflict` al conflicto de definiciones (en el
backend OCaml es `ConflictError`). Ningún test lo captura: un conflicto, una
división por cero o un `NoValue` hacen fallar el test con el contraejemplo que
encoge Hypothesis.

Los tests marcados `xfail(strict=False)` reproducen fallos ya conocidos del
código actual; el orquestador los desmarcará cuando integre las correcciones en
paralelo. Cada uno cita el precepto y el contraejemplo mínimo que da Hypothesis.
"""

from __future__ import annotations

import os

import pytest

import _bridge

if not _bridge.target_available():
    _MISSING_TARGET = (
        "Falta `_target/python`; ejecuta "
        f"`{_bridge.build_command()}` antes del fuzzing."
    )
    # En CI el artefacto es obligatorio: un skip silencioso dejaría verde la
    # Wave Gate 3 sin haber fuzzeado nada.
    if os.environ.get("QUOD_FUZZ_REQUIRE_TARGET"):
        pytest.fail(_MISSING_TARGET, pytrace=False)
    pytest.skip(_MISSING_TARGET, allow_module_level=True)

from hypothesis import given, strategies as st  # noqa: E402

import strategies as gen  # noqa: E402
from catala_runtime import Bool, Decimal, Money  # noqa: E402

INDIVIDUAL_FILING = gen.INDIVIDUAL_FILING
JOINT_FILING = gen.JOINT_FILING
NOT_IN_FAMILY_UNIT = gen.NOT_IN_FAMILY_UNIT


def cents(value: Money) -> int:
    """Importe en céntimos (`Money` es un entero de céntimos en el runtime)."""
    return int(value)


def rebuild(instance, **overrides):
    """Copia una estructura de entrada cambiando solo los campos indicados."""
    fields = {name: getattr(instance, name) for name in instance.fields}
    fields.update(overrides)
    return type(instance)(**fields)


# --------------------------------------------------------------------------- #
# Base liquidable (arts. 48, 50 a 55)
# --------------------------------------------------------------------------- #


@given(gen.taxable_bases_inputs(negative_bases=False))
def test_taxable_bases_reductions_are_bounded(inputs):
    """Art. 50.1 y 50.2: la reducción practicada nunca excede la solicitada.

    Además, ninguna reducción puede dejar la base liquidable por debajo de la
    base imponible: el art. 50.1 la minora «sin que pueda resultar negativa como
    consecuencia de dichas disminuciones».
    """
    result = gen.tax_base_reductions.taxable_bases(inputs)
    requested_general = (
        inputs.prevision_social_reduction_in
        + inputs.disability_plan_reduction_in
        + inputs.protected_patrimony_reduction_in
        + inputs.compensatory_pension_and_alimony_reduction_in
        + inputs.professional_athletes_mutuality_reduction_in
    )
    requested_savings = inputs.compensatory_pension_and_alimony_reduction_in

    applied_general = cents(result.general_reductions_applied)
    applied_savings = cents(result.reduction_applied_to_savings_base)

    assert applied_general >= 0
    assert applied_general <= cents(requested_general)
    assert applied_savings >= 0
    assert applied_savings <= cents(requested_savings)
    assert applied_savings <= cents(inputs.savings_tax_base_in)

    assert 0 <= cents(result.general_taxable_base) <= cents(inputs.general_tax_base_in)
    assert 0 <= cents(result.savings_taxable_base) <= cents(inputs.savings_tax_base_in)

    # Además de las reducciones de los arts. 51 a 55 y la DA 11.ª, la base pudo
    # bajar por la reducción por tributación conjunta del art. 84.2 (3.400 euros
    # como máximo), que este scope aplica «con carácter previo».
    joint_allowance = 340_000
    assert cents(result.general_taxable_base) >= (
        cents(inputs.general_tax_base_in) - cents(requested_general) - joint_allowance
    )
    assert cents(result.savings_taxable_base) >= (
        cents(inputs.savings_tax_base_in)
        - cents(requested_savings)
        - joint_allowance
    )
    # Art. 50.2: la base del ahorro solo se minora con el remanente del art. 55.
    assert cents(result.savings_taxable_base) <= (
        cents(inputs.savings_tax_base_in) - applied_savings
    )


@pytest.mark.xfail(
    strict=False,
    reason=(
        "Art. 50.1 y 50.3 LIRPF: `TaxableBases` aplica cada reducción con "
        "`Money.min of reducción, base` y, con base imponible general negativa, "
        "resta la propia base negativa, dejando la base liquidable en cero "
        "(Money(-1) -> Money(0)) y `general_reductions_applied` negativo. "
        "También afecta a la reducción por tributación conjunta de "
        "`Joint_filing`, que usa el mismo patrón."
    ),
)
@given(
    st.integers(min_value=-50_000_000, max_value=-1).map(Money),
    gen.money(1, 2_500_000),
)
def test_art_50_3_negative_general_base_is_not_raised_to_zero(
    general_tax_base, requested_reduction
):
    """Art. 50.1 y 50.3: una base imponible general negativa sigue negativa.

    Las reducciones de los arts. 51, 53, 54 y 55 no pueden aplicarse sobre una
    base imponible negativa: no hay base que reducir, y el saldo negativo es el
    que se compensa en los cuatro ejercicios siguientes (art. 50.3). Convertirlo
    en cero destruye la compensación.
    """
    inputs = gen.tax_base_reductions.TaxableBasesIn(
        general_tax_base_in=general_tax_base,
        savings_tax_base_in=Money(0),
        filing_mode_in=INDIVIDUAL_FILING,
        family_unit_modality_in=NOT_IN_FAMILY_UNIT,
        lives_with_parent_of_a_member_child_in=Bool(False),
        prevision_social_reduction_in=requested_reduction,
        disability_plan_reduction_in=requested_reduction,
        protected_patrimony_reduction_in=requested_reduction,
        compensatory_pension_and_alimony_reduction_in=requested_reduction,
        professional_athletes_mutuality_reduction_in=requested_reduction,
    )
    result = gen.tax_base_reductions.taxable_bases(inputs)

    assert result.general_taxable_base == general_tax_base
    assert cents(result.general_reductions_applied) == 0


# --------------------------------------------------------------------------- #
# Tributación conjunta (art. 84)
# --------------------------------------------------------------------------- #


@given(gen.joint_filing_reduction_inputs(negative_bases=False))
def test_joint_filing_reduction_is_bounded(inputs):
    """Art. 84.2.3.º y 4.º: cuantías cerradas y minoración nunca negativa."""
    result = gen.joint_filing.joint_filing_reduction(inputs)

    modality = inputs.family_unit_modality_in
    mode = inputs.filing_mode_in
    if mode == JOINT_FILING and modality == gen.SPOUSES_MODALITY:
        assert cents(result.joint_filing_reduction) == 340_000
    elif mode == JOINT_FILING and modality == gen.PARENT_AND_CHILDREN_MODALITY:
        expected = 0 if inputs.lives_with_parent_of_a_member_child_in else 215_000
        assert cents(result.joint_filing_reduction) == expected
    else:
        assert cents(result.joint_filing_reduction) == 0

    applied = cents(result.reduction_applied_to_general_base)
    applied_savings = cents(result.reduction_applied_to_savings_base)
    assert 0 <= applied <= cents(result.joint_filing_reduction)
    assert 0 <= applied_savings <= cents(result.joint_filing_reduction)
    assert applied <= cents(inputs.general_tax_base_in)
    assert applied_savings <= cents(inputs.savings_tax_base_in)
    assert cents(result.general_tax_base_after_joint_filing_reduction) == (
        cents(inputs.general_tax_base_in) - applied
    )
    assert cents(result.savings_tax_base_after_joint_filing_reduction) == (
        cents(inputs.savings_tax_base_in) - applied_savings
    )


@pytest.mark.xfail(
    strict=False,
    reason=(
        "Art. 84.2.3.º y 4.º LIRPF: `JointFilingReduction` aplica la reducción "
        "con `Money.min of reducción, base` y, con base imponible negativa, "
        "resta la propia base negativa: `Money(-1)` queda en `Money(0)` en "
        "lugar de conservarse para compensarla en los cuatro años siguientes."
    ),
)
@given(
    st.integers(min_value=-50_000_000, max_value=-1).map(Money),
    gen.money(0, 20_000_000),
)
def test_joint_filing_negative_base_is_not_raised_to_zero(general_tax_base, savings):
    """Art. 84.2.3.º y 4.º: la minoración tampoco puede anular una base negativa."""
    inputs = gen.joint_filing.JointFilingReductionIn(
        filing_mode_in=JOINT_FILING,
        family_unit_modality_in=gen.SPOUSES_MODALITY,
        general_tax_base_in=general_tax_base,
        savings_tax_base_in=savings,
        lives_with_parent_of_a_member_child_in=Bool(False),
    )
    result = gen.joint_filing.joint_filing_reduction(inputs)

    assert result.general_tax_base_after_joint_filing_reduction == general_tax_base
    assert cents(result.reduction_applied_to_general_base) == 0


# --------------------------------------------------------------------------- #
# Mínimo personal y familiar (arts. 56 a 61)
# --------------------------------------------------------------------------- #


@given(
    total=gen.total_personal_and_family_allowance_inputs(),
    taxpayer=gen.taxpayer_personal_allowance_inputs(),
    disability=gen.disability_allowance_inputs(),
)
def test_minimo_personal_allowances(total, taxpayer, disability):
    """Arts. 56.3, 57.1 y 57.2 y 60: sumas exactas y mínimos no negativos."""
    total_result = gen.minimo_personal.total_personal_and_family_allowance(total)
    taxpayer_result = gen.minimo_personal.taxpayer_personal_allowance(taxpayer)
    disability_result = gen.minimo_personal.disability_allowance(disability)

    expected_state = (
        cents(total.taxpayer_personal_allowance_in)
        + cents(total.descendants_allowance_in)
        + cents(total.ascendants_allowance_in)
        + cents(total.disability_allowance_in)
    )
    assert cents(total_result.state_personal_and_family_allowance) == expected_state
    assert cents(total_result.state_personal_and_family_allowance) >= 0
    assert cents(total_result.total_personal_and_family_allowance) == (
        expected_state + cents(total.regional_allowance_adjustment_in)
    )

    # Art. 57: 5.550 euros; +1.150 con 65 años cumplidos; +1.400 con 75.
    age = 2026 - taxpayer.taxpayer_birth_date_in.value.year
    expected = 555_000
    if age >= 65:
        expected += 115_000
    if age >= 75:
        expected += 140_000
    assert cents(taxpayer_result.taxpayer_personal_allowance) == expected

    # Art. 60: 3.000 euros por discapacidad; 9.000 si es del 65 % o más;
    # 3.000 más por gastos de asistencia o movilidad reducida.
    level = disability.contributor_disability_level_in
    expected_contributor = 0
    if level == gen.DISABILITY_AT_LEAST_65:
        expected_contributor = 900_000 + 300_000
    elif level == gen.DISABILITY_33_TO_65:
        expected_contributor = 300_000
        if disability.contributor_requires_assistance_or_reduced_mobility_in:
            expected_contributor += 300_000
    assert cents(disability_result.contributor_disability_allowance) == expected_contributor

    for component in (
        disability_result.descendants_disability_allowance,
        disability_result.ascendants_disability_allowance,
        disability_result.disability_allowance,
    ):
        assert cents(component) >= 0
    assert cents(disability_result.disability_allowance) == (
        cents(disability_result.contributor_disability_allowance)
        + cents(disability_result.descendants_disability_allowance)
        + cents(disability_result.ascendants_disability_allowance)
    )
    # Art. 61.1.ª: el prorrateo no puede elevar el mínimo por encima de la suma
    # de los importes individuales (12.000 euros por persona como máximo).
    assert cents(disability_result.descendants_disability_allowance) <= (
        1_200_000 * len(disability.descendants_in)
    )
    assert cents(disability_result.ascendants_disability_allowance) <= (
        1_200_000 * len(disability.ascendants_in)
    )


# --------------------------------------------------------------------------- #
# Ganancias y pérdidas patrimoniales (arts. 38, 39 y DT 9.ª)
# --------------------------------------------------------------------------- #


@given(
    primary=gen.primary_residence_reinvestment_inputs(),
    annuity=gen.over65_annuity_reinvestment_inputs(),
    abatement=gen.abatement_coefficients_d_t9_inputs(),
    unjustified=gen.unjustified_capital_gain_inputs(),
)
def test_capital_gains_exemptions_bounds(primary, annuity, abatement, unjustified):
    """Arts. 38, 39 y DT 9.ª: la exención nunca supera la ganancia ni es negativa."""
    primary_result = gen.capital_gains_exemptions.primary_residence_reinvestment(primary)
    expected_total = cents(primary.transmission_value_in)
    if primary.third_party_financing_used_in:
        expected_total -= cents(primary.outstanding_loan_principal_in)
    assert cents(primary_result.total_amount_obtained) == expected_total
    exempt = cents(primary_result.exempt_capital_gain)
    assert 0 <= exempt <= cents(primary.capital_gain_in)
    if not (
        primary.new_home_is_primary_residence_in
        and primary.reinvestment_within_two_years_in
    ):
        assert exempt == 0

    annuity_result = gen.capital_gains_exemptions.over65_annuity_reinvestment(annuity)
    assert 0 <= cents(annuity_result.available_reinvestment_amount) <= 24_000_000
    assert 0 <= cents(annuity_result.eligible_reinvested_amount) <= cents(
        annuity_result.available_reinvestment_amount
    )
    assert 0 <= cents(annuity_result.exempt_capital_gain) <= cents(
        annuity.capital_gain_in
    )

    abatement_result = gen.capital_gains_exemptions.abatement_coefficients_d_t9(
        abatement
    )
    assert 0 <= cents(abatement_result.protected_transmission_value) <= cents(
        abatement.transmission_value_in
    )
    assert Decimal(0) <= abatement_result.applied_abatement_percentage <= Decimal(1)
    assert 0 <= cents(abatement_result.abatement_amount) <= cents(
        abatement.pre_2006_gain_in
    )
    assert cents(abatement_result.taxable_pre_2006_gain) == (
        cents(abatement.pre_2006_gain_in) - cents(abatement_result.abatement_amount)
    )

    unjustified_result = gen.capital_gains_exemptions.unjustified_capital_gain(
        unjustified
    )
    if unjustified.title_proven_before_prescription_period_in:
        assert cents(unjustified_result.unjustified_capital_gain) == 0
    else:
        assert cents(unjustified_result.unjustified_capital_gain) == (
            cents(unjustified.assets_or_rights_value_in)
            + cents(unjustified.nonexistent_liabilities_amount_in)
        )


@pytest.mark.xfail(
    strict=False,
    reason=(
        "Art. 38.2.a) LIRPF: con valores homogéneos adquiridos, "
        "`eligible_capital_gain = capital_gain - "
        "retained_homogeneous_securities_capital_gain` puede quedar negativo y "
        "arrastra la exención: con capital_gain=Money(0), "
        "retained_homogeneous_securities_capital_gain=Money(1) y "
        "homogeneous_securities_acquired=true devuelve "
        "eligible_capital_gain=Money(-1) y exempt_capital_gain=Money(-1). La "
        "parte de la ganancia que permanece en el patrimonio se deduce de la "
        "ganancia, pero ni la base de la exención ni la exención pueden ser "
        "negativas."
    ),
)
@given(gen.startup_reinvestment_exemption_inputs())
def test_startup_reinvestment_exemption_bounds(inputs):
    """Art. 38.2 LIRPF: ganancia elegible y exención no negativas y acotadas."""
    result = gen.capital_gains_exemptions.startup_reinvestment_exemption(inputs)
    assert 0 <= cents(result.eligible_capital_gain) <= cents(inputs.capital_gain_in)
    assert 0 <= cents(result.exempt_capital_gain) <= cents(result.eligible_capital_gain)


# --------------------------------------------------------------------------- #
# Imputación de rentas (arts. 85, 89, 91 y 92)
# --------------------------------------------------------------------------- #


@given(
    real_estate=gen.imputed_real_estate_income_inputs(),
    attribution=gen.income_attribution_regime_inputs(),
    image_rights=gen.image_rights_and_c_f_c_inputs(),
)
def test_imputed_income_bounds(real_estate, attribution, image_rights):
    """Arts. 85, 89, 91 y 92: importes imputados no negativos y prorrateos exactos."""
    real_estate_result = gen.imputed_income.imputed_real_estate_income(real_estate)
    assert cents(real_estate_result.imputed_real_estate_income) >= 0
    imputable = (
        real_estate.is_urban_estate_in
        or real_estate.is_rustic_estate_with_non_essential_constructions_in
    ) and not (
        real_estate.affected_to_economic_activity_in
        or real_estate.generates_capital_income_in
        or real_estate.is_habitual_dwelling_in
        or real_estate.is_non_built_land_in
        or real_estate.under_construction_or_not_susceptible_of_use_in
    )
    if not imputable:
        assert cents(real_estate_result.imputed_real_estate_income) == 0

    attribution_result = gen.imputed_income.income_attribution_regime(attribution)
    applies = attribution.is_income_attribution_entity_in and not (
        attribution.is_agrarian_transformation_company_in
    )
    assert attribution_result.income_attribution_applies == Bool(applies)
    if applies:
        if not attribution.attribution_pacts_recorded_in:
            assert attribution_result.attribution_share == Decimal(
                1, cents(attribution.members_count_in)
            )
        else:
            assert attribution_result.attribution_share == (
                attribution.pact_attribution_share_in
            )
        assert cents(attribution_result.attributed_income) == cents(
            attribution.entity_total_income_in * attribution_result.attribution_share
        )
        assert cents(attribution_result.member_withholding_share) == cents(
            attribution.withholding_on_entity_income_in
            * attribution_result.attribution_share
        )
    else:
        assert cents(attribution_result.attributed_income) == 0

    image_rights_result = gen.imputed_income.image_rights_and_c_f_c(image_rights)
    assert cents(image_rights_result.cfc_imputed_income) >= 0
    assert cents(image_rights_result.cfc_imputed_income) <= cents(
        image_rights.non_resident_entity_total_income_in
    )

    # Art. 92.1: cesión, relación laboral y obtención por la empleadora.
    conditions_met = (
        image_rights.image_rights_ceded_or_authorised_in
        and image_rights.employment_relationship_with_paying_entity_in
        and image_rights.image_rights_obtained_by_employer_or_related_entity_in
    )
    # Art. 92.2: no procede la imputación si el rendimiento del trabajo no es
    # inferior al 85 % de su suma con la contraprestación.
    employment_income = cents(image_rights.employment_income_from_paying_entity_in)
    consideration = cents(image_rights.image_rights_consideration_paid_by_entity_in)
    threshold_met = employment_income * 100 >= 85 * (employment_income + consideration)
    imputed = cents(image_rights_result.image_rights_imputed_income)
    if not conditions_met or threshold_met:
        assert imputed == 0
    else:
        # Art. 92.3: contraprestación más ingreso a cuenta, minorado en lo que el
        # contribuyente ya obtuvo en un período en el que era contribuyente.
        deductible = 0
        if image_rights.image_rights_consideration_obtained_while_taxpayer_in:
            deductible = cents(
                image_rights.image_rights_consideration_obtained_by_taxpayer_in
            )
        assert imputed == consideration + cents(
            image_rights.image_rights_payment_on_account_in
        ) - deductible


@pytest.mark.xfail(
    strict=False,
    reason=(
        "Art. 92.3 LIRPF: la cantidad a imputar por derechos de imagen se minora "
        "en la contraprestación obtenida por el contribuyente, y el resultado "
        "puede quedar negativo (Money(-98)). Una renta imputada no puede restar "
        "de la base; el precepto no fija suelo en cero y la AEAT no admite "
        "importes negativos en la casilla."
    ),
)
@given(gen.image_rights_and_c_f_c_inputs())
def test_image_rights_imputed_income_is_not_negative(inputs):
    """Art. 92.3 LIRPF: la imputación por derechos de imagen no es negativa."""
    result = gen.imputed_income.image_rights_and_c_f_c(inputs)
    assert cents(result.image_rights_imputed_income) >= 0


# --------------------------------------------------------------------------- #
# Cuota íntegra estatal (arts. 56.2 y 62 a 66)
# --------------------------------------------------------------------------- #


@given(gen.state_gross_tax_inputs())
def test_state_gross_tax_minimums_and_non_negative(inputs):
    """Arts. 56.2, 62, 63 y 66: mínimos no negativos y cuota íntegra no negativa."""
    result = gen.state_gross_tax.state_gross_tax(inputs)

    general_base = cents(inputs.general_taxable_base_in)
    savings_base = cents(inputs.savings_taxable_base_in)
    allowance = cents(inputs.state_personal_and_family_allowance_in)

    minimum_general = cents(result.minimum_in_general_base)
    assert minimum_general == min(allowance, general_base)
    assert minimum_general >= 0
    assert 0 <= cents(result.minimum_in_savings_base) <= min(
        allowance - minimum_general, savings_base
    )
    assert cents(result.state_gross_tax) >= 0


@given(
    gen.state_gross_tax_inputs(with_food_annuities=False),
    st.integers(min_value=1, max_value=1_000_000),
)
def test_state_gross_tax_is_monotone_in_the_general_base(inputs, delta):
    """Arts. 63.1 y 66.1: más base liquidable nunca da menos cuota íntegra.

    Se excluyen las anualidades por alimentos: el art. 64 aplica la escala por
    separado con el mínimo incrementado en 1.980 euros y suelo en cero, y ese
    régimen puede rebajar la cuota al cruzar `anualidades < base`, como
    reproduce el contraejemplo base=0,99 €, anualidades=0,99 € y delta=0,01 €.
    """
    bigger = rebuild(
        inputs, general_taxable_base_in=Money(cents(inputs.general_taxable_base_in) + delta)
    )
    base_result = gen.state_gross_tax.state_gross_tax(inputs)
    bigger_result = gen.state_gross_tax.state_gross_tax(bigger)
    assert cents(bigger_result.state_gross_tax) >= cents(base_result.state_gross_tax)

    wider = rebuild(
        inputs, savings_taxable_base_in=Money(cents(inputs.savings_taxable_base_in) + delta)
    )
    wider_result = gen.state_gross_tax.state_gross_tax(wider)
    assert cents(wider_result.state_gross_tax) >= cents(base_result.state_gross_tax)


# --------------------------------------------------------------------------- #
# Modelo 100 (arts. 79 y 80)
# --------------------------------------------------------------------------- #


@given(gen.modelo100_state_return_inputs())
def test_modelo100_core_identities(inputs):
    """Arts. 79 y 80: sumas de cuotas y de bases, y suelo de la cuota líquida."""
    result = gen.modelo100.modelo100_state_return(inputs)

    assert cents(result.total_gross_tax) == (
        cents(result.state_gross_tax) + cents(inputs.regional_gross_tax_in)
    )
    assert cents(result.total_taxable_base) == (
        cents(result.general_taxable_base) + cents(result.savings_taxable_base)
    )
    assert cents(result.state_gross_tax) >= 0
    assert 0 <= cents(result.state_net_tax_liability) <= cents(result.state_gross_tax)
    assert cents(result.final_tax_due) == (
        cents(result.total_net_tax_liability) - cents(result.payments_on_account)
    )
    assert cents(result.self_assessment_result) == (
        cents(result.final_tax_due)
        - cents(inputs.maternity_deduction_against_final_tax_due_in)
        - cents(inputs.large_family_and_disability_deduction_against_final_tax_due_in)
    )
    # Art. 50.1: sin base imponible negativa, las reducciones no elevan la base.
    if cents(result.general_tax_base) >= 0:
        assert 0 <= cents(result.general_taxable_base) <= cents(result.general_tax_base)
    if cents(result.savings_tax_base) >= 0:
        assert 0 <= cents(result.savings_taxable_base) <= cents(result.savings_tax_base)


@pytest.mark.xfail(
    strict=False,
    reason=(
        "Modelo 100: `total_net_tax_liability` se calcula con "
        "`state_net_tax_liability_after_additional_state_deductions` (DA 50.ª y "
        "58.ª) mientras que el output `state_net_tax_liability` es la cuota "
        "líquida estatal anterior a esas deducciones, así que la identidad del "
        "art. 79 se rompe en cuanto hay deducción por eficiencia energética o "
        "por vehículo eléctrico > 0 (Money(8) frente a Money(9) + Money(0))."
    ),
)
@given(gen.modelo100_state_return_inputs())
def test_modelo100_total_liability_is_state_plus_regional(inputs):
    """Art. 79: la cuota líquida total es la suma de la estatal y la autonómica."""
    result = gen.modelo100.modelo100_state_return(inputs)
    assert cents(result.total_net_tax_liability) == (
        cents(result.state_net_tax_liability) + cents(inputs.regional_net_tax_liability_in)
    )
