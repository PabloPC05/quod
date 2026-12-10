"""Fuzzing de invariantes fiscales sobre el backend Python de `clerk build`.

Wave Gate 3 de `docs/PLAN.md`: ≥10.000 perfiles por ejecución completa sin
`ConflictError`, sin divisiones por cero y sin errores de evaluación, más las
invariantes que la ley impone aunque el caso sea extremo.

Ejecución (el `clerk build` previo es obligatorio: sin `_target/python` la
suite se salta, y en CI falla porque el paso define `QUOD_FUZZ_REQUIRE_TARGET`).

    LD_LIBRARY_PATH= nix develop --command bash -c \\
        'clerk build && python3 -m pytest tests/fuzzing -n auto'

Perfiles (ver `conftest.py`): `default` = 10.000 ejemplos por test —la
ejecución completa de la Wave Gate—, `ci` = 4.000 por test para el paso de CI y
`fast` = 200 para iterar. `QUOD_FUZZ_EXAMPLES` pone el techo que se quiera y
`HYPOTHESIS_PROFILE` funciona como alias de `QUOD_FUZZ_PROFILE`.

Paralelismo: `-n auto` de `pytest-xdist` reparte los 22 tests entre los núcleos y
NO toca ni los invariantes ni el número de ejemplos de cada test, así que un
fallo sigue siendo reproducible en serie con el mismo perfil. En los worktrees de
los agentes se usa siempre `QUOD_FUZZ_PROFILE=fast` y `-n auto`; el perfil
`default` (18 min) es solo para el cierre de la Wave Gate, nunca para iterar.

Tiempos medidos con los 22 tests de este fichero en el portátil de desarrollo
(6 núcleos), serie frente a `-n auto`:

- `fast`, 200 ejemplos por test: 23 s en serie y 9 s con `-n auto` (la pared del
  `nix develop` añade ~2 s a cada ejecución de las dos).
- `ci`, 4.000 por test: 7 min 02 s en serie y 3 min 19 s con `-n auto` en los 6
  núcleos del portátil, que es lo que corre el paso de fuzzing de
  `.github/workflows/ci.yml` (`-n auto` sobre los 4 núcleos de `ubuntu-latest`).
- `default`, 10.000 por test: 18 min 00 s en serie, exit 0 (21 passed y el
  `xfail` del art. 69.1). No se lanza en paralelo en la Wave Gate: el objetivo es
  dejar el contraejemplo encogido en `_target/hypothesis-examples/`.

Los tests más lentos son el del mínimo personal y familiar y el del prorrateo
por persona (66 s y 61 s en el perfil `ci`), seguidos de las dos identidades del
Modelo 100 (53 s y 51 s): cada uno invoca varios `scope` que encadenan subscopes.
Con `-n auto` el cuello de botella deja de ser el reloj y pasa a ser el test más
lento de la tanda.

Las estrategias gastan un solo sorteo de `integer` por importe para no
multiplicar el coste. Los invariantes cubren las bases de los arts. 48 a 55
—incluida la base general negativa del art. 50.3, que se conserva—, la reducción
por tributación conjunta del art. 84.2, el mínimo personal y familiar de los
arts. 56 a 61 (prorrateo por persona y edad del fallecido a la fecha de
fallecimiento), las ganancias excluidas de gravamen de los arts. 38 y 39, las
imputaciones de renta de los arts. 85 a 92, el límite del 10 por ciento del art.
69.1, la cuota íntegra estatal de los arts. 62 a 66 y las identidades del Modelo
100 de los arts. 79 y 80.

El runtime de Catala 1.3.2 llama `Conflict` al conflicto de definiciones (en el
backend OCaml es `ConflictError`). Ningún test lo captura: un conflicto, una
división por cero o un `NoValue` hacen fallar el test con el contraejemplo que
encoge Hypothesis.

Los tests marcados `xfail(strict=False)` reproducen fallos ya conocidos del
código actual; cada uno cita el precepto y el contraejemplo mínimo que da
Hypothesis. Fuera de ellos, un `xfail` que pase a `XPASS` es una corrección que
hay que desmarcar.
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
from catala_runtime import Array, Bool, Date, Decimal, Integer, Money, Option  # noqa: E402

INDIVIDUAL_FILING = gen.INDIVIDUAL_FILING
JOINT_FILING = gen.JOINT_FILING
NOT_IN_FAMILY_UNIT = gen.NOT_IN_FAMILY_UNIT
NO_DISABILITY = gen.NO_DISABILITY


def cents(value: Money) -> int:
    """Importe en céntimos (`Money` es un entero de céntimos en el runtime)."""
    return int(value)


def date(year: int, month: int, day: int) -> Date:
    return Date((year, month, day))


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

    # `general_reductions_applied` es la traza de las reducciones de los arts. 51
    # a 55 y la DA 11.ª, pero se obtiene por diferencia con la base que deja el
    # art. 84.2, que este *scope* aplica «con carácter previo». Por eso el techo
    # de la traza incluye la reducción por tributación conjunta (3.400 euros como
    # máximo, art. 84.2.3.º) cuando procede.
    joint_allowance = 340_000

    assert applied_general >= 0
    assert applied_general <= cents(requested_general) + joint_allowance
    assert applied_savings >= 0
    assert applied_savings <= cents(requested_savings)
    assert applied_savings <= cents(inputs.savings_tax_base_in)

    assert 0 <= cents(result.general_taxable_base) <= cents(inputs.general_tax_base_in)
    assert 0 <= cents(result.savings_taxable_base) <= cents(inputs.savings_tax_base_in)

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


@given(gen.taxable_bases_inputs(negative_bases=True))
def test_reductions_never_move_a_negative_general_base_towards_zero(inputs):
    """Art. 50.1 y 50.3: el signo de la base imponible general se conserva.

    La regla no es «la base liquidable general no puede ser negativa» —puede
    serlo si lo es la imponible, y el art. 50.3 la compensa en los cuatro años
    siguientes—, sino que ninguna minoración la acerque a cero desde abajo: con
    base imponible general negativa la reducción practicada es $0 y la base
    liquidable es idéntica a la imponible. Con base positiva, en cambio, el
    art. 50.1 impide que las reducciones la dejen negativa.
    """
    result = gen.tax_base_reductions.taxable_bases(inputs)

    base = cents(inputs.general_tax_base_in)
    taxable = cents(result.general_taxable_base)
    applied = cents(result.general_reductions_applied)

    if base <= 0:
        assert taxable == base
        assert applied == 0
        assert taxable >= base
    else:
        assert 0 <= taxable <= base
        assert 0 <= applied <= base

    savings_base = cents(inputs.savings_tax_base_in)
    savings_taxable = cents(result.savings_taxable_base)
    if savings_base <= 0:
        assert savings_taxable == savings_base
    else:
        assert 0 <= savings_taxable <= savings_base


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


def _shared_by(people, sharing_minimum: int):
    """Copia la lista de personas con el número de contribuyentes indicado."""
    return Array(
        [
            rebuild(person, taxpayers_sharing_minimum=Integer(sharing_minimum))
            for person in people
        ]
    )


@given(descendants=gen.descendants(), ascendants=gen.ascendants())
def test_personal_minimum_prorating_never_exceeds_the_integral_minimum(
    descendants, ascendants
):
    """Art. 61.1.ª: el prorrateo por persona nunca eleva el mínimo íntegro.

    Cada persona divide su propio importe entre sus contribuyentes con derecho
    (`taxpayers_sharing_minimum >= 1`), de modo que la suma prorrateada no puede
    superar la suma de los importes íntegros: la que resulta de atribuir cada
    persona a un único contribuyente.
    """
    descendant_inputs = gen.minimo_personal.DescendantsAllowanceIn(
        accrual_date_in=date(2026, 12, 31),
        descendants_in=descendants,
    )
    prorated = cents(
        gen.minimo_personal.descendants_allowance(
            descendant_inputs
        ).descendants_allowance
    )
    integral = cents(
        gen.minimo_personal.descendants_allowance(
            rebuild(descendant_inputs, descendants_in=_shared_by(descendants, 1))
        ).descendants_allowance
    )
    assert 0 <= prorated <= integral

    ascendant_inputs = gen.minimo_personal.AscendantsAllowanceIn(
        period_start_in=date(2026, 1, 1),
        accrual_date_in=date(2026, 12, 31),
        ascendants_in=ascendants,
    )
    prorated = cents(
        gen.minimo_personal.ascendants_allowance(ascendant_inputs).ascendants_allowance
    )
    integral = cents(
        gen.minimo_personal.ascendants_allowance(
            rebuild(ascendant_inputs, ascendants_in=_shared_by(ascendants, 1))
        ).ascendants_allowance
    )
    assert 0 <= prorated <= integral


@given(share=st.integers(min_value=1, max_value=4))
def test_descendant_minimum_is_divided_by_the_contributors_with_right(share):
    """Art. 61.1.ª: un descendiente de 10 años aporta 2.400 / n euros.

    Con un solo descendiente el importe íntegro del art. 58.1 es el del primer
    tramo (2.400 euros) y no hay aumentos del art. 58.2, así que la división por
    1, 2, 3 y 4 contribuyentes es exacta al céntimo.
    """
    descendant = gen.minimo_personal.Descendant(
        descendant_birth_date=date(2016, 6, 15),
        disability_level=NO_DISABILITY,
        requires_assistance_or_reduced_mobility=Bool(False),
        lives_with_taxpayer=Bool(True),
        non_exempt_annual_income=Money(0),
        files_declaration=Bool(False),
        declaration_income=Money(0),
        adoption_or_foster_care_increase_period=Bool(False),
        death_date=Option(None),
        taxpayers_sharing_minimum=Integer(share),
    )
    result = gen.minimo_personal.descendants_allowance(
        gen.minimo_personal.DescendantsAllowanceIn(
            accrual_date_in=date(2026, 12, 31),
            descendants_in=Array([descendant]),
        )
    )
    assert cents(result.descendants_allowance) * share == 240_000


@given(share=st.integers(min_value=1, max_value=4))
def test_ascendant_minimum_is_divided_by_the_contributors_with_right(share):
    """Art. 59.1 y 61.1.ª: un ascendiente de 70 años aporta 1.150 / n euros.

    El prorrateo se hace en `decimal` y se convierte a `money` una sola vez
    (ADR 003 §3.c.1), de modo que la parte puede quedar a menos de un céntimo
    del cociente exacto —1.150 / 3 = 383,33— pero nunca por encima del importe
    íntegro.
    """
    ascendant = gen.minimo_personal.Ascendant(
        ascendant_birth_date=date(1956, 6, 15),
        disability_level=NO_DISABILITY,
        requires_assistance_or_reduced_mobility=Bool(False),
        non_exempt_annual_income=Money(0),
        files_declaration=Bool(False),
        declaration_income=Money(0),
        cohabitation_period=gen.period_en.Period(
            begin=date(2026, 1, 1), end=date(2026, 12, 31)
        ),
        death_date=Option(None),
        taxpayers_sharing_minimum=Integer(share),
    )
    result = gen.minimo_personal.ascendants_allowance(
        gen.minimo_personal.AscendantsAllowanceIn(
            period_start_in=date(2026, 1, 1),
            accrual_date_in=date(2026, 12, 31),
            ascendants_in=Array([ascendant]),
        )
    )
    allowance = cents(result.ascendants_allowance)
    assert allowance <= 115_000
    assert abs(allowance * share - 115_000) <= share


def _descendant(birth: Date, death: Date | None) -> "gen.minimo_personal.Descendant":
    return gen.minimo_personal.Descendant(
        descendant_birth_date=birth,
        disability_level=NO_DISABILITY,
        requires_assistance_or_reduced_mobility=Bool(False),
        lives_with_taxpayer=Bool(True),
        non_exempt_annual_income=Money(0),
        files_declaration=Bool(False),
        declaration_income=Money(0),
        adoption_or_foster_care_increase_period=Bool(False),
        death_date=Option(death),
        taxpayers_sharing_minimum=Integer(1),
    )


def _descendants_allowance(*people) -> int:
    return cents(
        gen.minimo_personal.descendants_allowance(
            gen.minimo_personal.DescendantsAllowanceIn(
                accrual_date_in=date(2026, 12, 31),
                descendants_in=Array(list(people)),
            )
        ).descendants_allowance
    )


def _ascendant(
    birth: Date, death: Date | None, cohabitation_end: Date
) -> "gen.minimo_personal.Ascendant":
    return gen.minimo_personal.Ascendant(
        ascendant_birth_date=birth,
        disability_level=NO_DISABILITY,
        requires_assistance_or_reduced_mobility=Bool(False),
        non_exempt_annual_income=Money(0),
        files_declaration=Bool(False),
        declaration_income=Money(0),
        cohabitation_period=gen.period_en.Period(
            begin=date(2026, 1, 1), end=cohabitation_end
        ),
        death_date=Option(death),
        taxpayers_sharing_minimum=Integer(1),
    )


def _ascendants_allowance(*people) -> int:
    return cents(
        gen.minimo_personal.ascendants_allowance(
            gen.minimo_personal.AscendantsAllowanceIn(
                period_start_in=date(2026, 1, 1),
                accrual_date_in=date(2026, 12, 31),
                ascendants_in=Array(list(people)),
            )
        ).ascendants_allowance
    )


@given(st.integers(min_value=0, max_value=11))
def test_deceased_descendant_age_is_measured_at_the_death_date(month):
    """Art. 61.3.ª y 61.4.ª: la edad del descendiente fallecido se computa a su muerte.

    Un descendiente nacido el 1 de diciembre de 2001 cumple 25 años el 1 de
    diciembre de 2026, así que a la fecha de devengo ya no es «menor de
    veinticinco años» (art. 58.1) y vivo no genera el mínimo. Fallecido antes de
    su cumpleaños tiene 24 años y el art. 61.4.ª le da la cuantía de 2.400 euros;
    fallecido después de cumplirlos, 25, y no genera nada. La nota 4 del módulo
    fija la edad a la fecha de fallecimiento.
    """
    birth = date(2001, 12, 1)
    death = date(2026, 1 + month, 15)
    # 15 de enero a 15 de noviembre: 24 años; 15 de diciembre: 25.
    expected = 240_000 if month < 11 else 0

    assert _descendants_allowance(_descendant(birth, None)) == 0
    assert _descendants_allowance(_descendant(birth, death)) == expected


@given(st.integers(min_value=0, max_value=11))
def test_deceased_ascendant_age_is_measured_at_the_death_date(month):
    """Art. 59.1, 61.3.ª y 61.4.ª: la edad del ascendiente fallecido se computa a su muerte.

    Nacido el 15 de agosto de 1961, el ascendiente cumple 65 años el 15 de agosto
    de 2026. Fallecido antes de esa fecha —el 10 de abril, el ejemplo de la nota
    4 del módulo— tiene 64 años y no alcanza el «mayor de 65 años» del art. 59.1,
    de modo que no genera el mínimo de 1.150 euros, mientras que vivo sí lo
    genera. Computar el aniversario posterior al fallecimiento inventaría una
    edad que la persona nunca alcanzó.
    """
    birth = date(1961, 8, 15)
    death = date(2026, 1 + month, 10)
    # 10 de enero a 10 de agosto: 64 años; de 10 de septiembre en adelante: 65.
    expected = 0 if month <= 7 else 115_000

    assert _ascendants_allowance(_ascendant(birth, None, date(2026, 12, 31))) == 115_000
    assert _ascendants_allowance(_ascendant(birth, death, death)) == expected


def test_deceased_ascendant_over_65_keeps_the_art_59_1_minimum():
    """Art. 59.1 y 61.4.ª: quien muere ya mayor de 65 años sí genera el mínimo."""
    birth = date(1955, 1, 1)
    death = date(2026, 3, 1)
    assert _ascendants_allowance(_ascendant(birth, death, death)) == 115_000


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


@given(gen.startup_reinvestment_exemption_inputs())
def test_startup_reinvestment_exemption_bounds(inputs):
    """Art. 38.2, letras a) y b): ganancia elegible y exención no negativas.

    La letra a) excluye la exención «respecto de los valores que [...] permanezcan
    en el patrimonio del contribuyente», así que la ganancia elegible se minora en
    la parte retenida pero no puede bajar de cero: la exención recae sobre una
    ganancia y no se convierte en una pérdida.
    """
    result = gen.capital_gains_exemptions.startup_reinvestment_exemption(inputs)
    assert 0 <= cents(result.eligible_capital_gain) <= cents(inputs.capital_gain_in)
    assert 0 <= cents(result.exempt_capital_gain) <= cents(result.eligible_capital_gain)
    if (
        inputs.transmitted_to_related_party_in
        or not inputs.reinvestment_within_one_year_in
    ):
        assert cents(result.exempt_capital_gain) == 0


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
        # contribuyente ya obtuvo en un período en el que era contribuyente, con
        # el suelo en cero cuando la minoración excede la cantidad a imputar.
        deductible = 0
        if image_rights.image_rights_consideration_obtained_while_taxpayer_in:
            deductible = cents(
                image_rights.image_rights_consideration_obtained_by_taxpayer_in
            )
        expected = consideration + cents(
            image_rights.image_rights_payment_on_account_in
        ) - deductible
        assert imputed == max(0, expected)


@given(gen.image_rights_and_c_f_c_inputs())
def test_image_rights_imputed_income_is_not_negative(inputs):
    """Art. 92.3: la imputación por derechos de imagen no es negativa."""
    result = gen.imputed_income.image_rights_and_c_f_c(inputs)
    assert cents(result.image_rights_imputed_income) >= 0


# --------------------------------------------------------------------------- #
# Deducciones de la cuota líquida estatal (arts. 68.3 y 69.1)
# --------------------------------------------------------------------------- #


def _donations_base(inputs) -> int:
    """Base de las tres letras del art. 68.3, con el máximo del 68.3.c)."""
    return (
        cents(inputs.ley_49_2002_deduction_base_in)
        + cents(inputs.donations_to_foundations_and_public_utility_associations_in)
        + min(cents(inputs.political_party_dues_and_contributions_in), 60_000)
    )


@given(gen.donations_deduction_inputs(negative_bases=False))
def test_donations_deduction_respects_the_art_69_1_limit(inputs):
    """Art. 69.1: la base de las letras del art. 68.3 no excede el 10 % de la base.

    El techo se aplica al conjunto a) + b) + c) —«para cada una de ellas» son los
    apartados 3 y 5 del art. 68, no las letras del apartado 3— y la base de la
    letra c) entra ya acotada por su máximo de 600 euros. La deducción es la parte
    proporcional de cada letra sobre su base, de modo que sumar las tres tampoco
    puede superar el 10 por ciento.
    """
    result = gen.state_deductions.donations_deduction(inputs)

    base = _donations_base(inputs)
    contributor = cents(inputs.general_taxable_base_in) + cents(
        inputs.savings_taxable_base_in
    )
    # `contributor_taxable_base * 10%` redondea a céntimos: el techo exacto
    # difiere del cociente entero en menos de un céntimo.
    expected_limit = contributor // 10
    applied = cents(result.applied_deduction_base)
    assert abs(applied - min(base, expected_limit)) <= 1
    assert 0 <= applied <= base
    # Art. 68.3: la deducción de cada letra es un porcentaje de su base.
    assert cents(result.ley_49_2002_deduction) >= 0
    assert cents(result.donations_deduction) >= cents(result.ley_49_2002_deduction)
    assert cents(result.donations_deduction) <= base


@given(gen.donations_deduction_inputs(negative_bases=True))
def test_donations_deduction_is_not_negative_with_a_negative_taxable_base(inputs):
    """Art. 69.1: el techo del 10 % no puede generar una deducción negativa."""
    result = gen.state_deductions.donations_deduction(inputs)
    assert cents(result.applied_deduction_base) >= 0
    assert cents(result.donations_deduction) >= 0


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
    """Arts. 62, 79 y 80: sumas de cuotas y de bases, y suelo de la cuota líquida."""
    result = gen.modelo100.modelo100_state_return(inputs)

    # Art. 62: la cuota íntegra total suma las cuotas íntegras de los dos tipos de
    # renta, cada una con su parte estatal y su parte autonómica.
    regional_gross_tax = cents(inputs.regional_general_gross_tax_in) + cents(
        inputs.regional_savings_gross_tax_in
    )
    assert cents(result.total_gross_tax) == (
        cents(result.state_gross_tax) + regional_gross_tax
    )
    assert cents(result.total_gross_tax) == (
        cents(result.general_gross_tax) + cents(result.savings_gross_tax)
    )
    assert cents(result.total_taxable_base) == (
        cents(result.general_taxable_base) + cents(result.savings_taxable_base)
    )
    assert cents(result.state_gross_tax) >= 0
    # Art. 67.2: la cuota líquida estatal del art. 67 no es negativa, y las
    # deducciones de la DA 50.ª y de la DA 58.ª solo la reducen (nunca por debajo
    # de cero, mismo suelo).
    assert 0 <= cents(result.state_net_tax_liability) <= cents(result.state_gross_tax)
    assert cents(result.state_net_tax_liability) <= cents(
        result.state_net_tax_liability_art_67
    )
    assert cents(result.final_tax_due) == (
        cents(result.total_net_tax_liability) - cents(result.payments_on_account)
    )
    assert cents(result.self_assessment_result) == (
        cents(result.final_tax_due)
        - cents(inputs.maternity_deduction_against_final_tax_due_in)
        - cents(inputs.large_family_and_disability_deduction_against_final_tax_due_in)
    )
    # Art. 80.1.b) y 80.2: sin base liquidable positiva de un tipo de renta no hay
    # parte gravada en el extranjero ni tipo medio, así que la deducción de ese
    # tipo es cero (una base negativa no puede generar deducción por producto de
    # dos negativos).
    if cents(result.general_taxable_base) <= 0:
        assert cents(result.general_income_double_taxation_deduction) == 0
    if cents(result.savings_taxable_base) <= 0:
        assert cents(result.savings_income_double_taxation_deduction) == 0
    assert cents(result.international_double_taxation_deduction) >= 0
    # Art. 50.1: sin base imponible negativa, las reducciones no elevan la base.
    # Con base imponible general negativa (art. 50.3) la liquidable lo es también
    # y ninguna reducción la acerca a cero.
    general_base = cents(result.general_tax_base)
    if general_base >= 0:
        assert 0 <= cents(result.general_taxable_base) <= general_base
    else:
        assert cents(result.general_taxable_base) == general_base
    if cents(result.savings_tax_base) >= 0:
        assert 0 <= cents(result.savings_taxable_base) <= cents(result.savings_tax_base)


@given(gen.modelo100_state_return_inputs())
def test_modelo100_total_liability_is_state_plus_regional(inputs):
    """Art. 79: la cuota líquida total es la suma de la estatal y la autonómica.

    `state_net_tax_liability` es la cuota líquida estatal después de las
    deducciones de la DA 50.ª.6 y de la DA 58.ª.5, que el art. 79 suma; la del
    art. 67 se publica aparte como `state_net_tax_liability_art_67` (nota 6 del
    módulo).
    """
    result = gen.modelo100.modelo100_state_return(inputs)
    assert cents(result.total_net_tax_liability) == (
        cents(result.state_net_tax_liability) + cents(inputs.regional_net_tax_liability_in)
    )
