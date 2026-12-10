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

Paralelismo: `-n auto` de `pytest-xdist` reparte los 39 tests entre los núcleos y
NO toca ni los invariantes ni el número de ejemplos de cada test, así que un
fallo sigue siendo reproducible en serie con el mismo perfil. En los worktrees de
los agentes se usa siempre `QUOD_FUZZ_PROFILE=fast` y `-n auto`; el perfil
`default` (18 min) es solo para el cierre de la Wave Gate, nunca para iterar.

Tiempos medidos en el portátil de desarrollo (6 núcleos). Las tres primeras
cifras son de los 22 tests de la Oleada 1, que es con los que se midió el cierre
de la Wave Gate 3; la última es la tanda completa con la Oleada 2:

- `fast`, 200 ejemplos por test: 23 s en serie y 9 s con `-n auto` (la pared del
  `nix develop` añade ~2 s a cada ejecución de las dos).
- `ci`, 4.000 por test: 7 min 02 s en serie y 3 min 19 s con `-n auto` en los 6
  núcleos del portátil, que es lo que corre el paso de fuzzing de
  `.github/workflows/ci.yml` (`-n auto` sobre los 4 núcleos de `ubuntu-latest`).
- `default`, 10.000 por test: 18 min 00 s en serie con los 22 tests de la Oleada
  1. No se lanza en paralelo en la Wave Gate: el objetivo es dejar el
  contraejemplo encogido en `_target/hypothesis-examples/`.
- `fast` con los 39 tests (Oleada 1 + autonómica): 15-21 s con `-n auto`; el
  coste de la Oleada 2 lo dominan los dos tests de la cuota íntegra autonómica.

Los tests más lentos son el del mínimo personal y familiar y el del prorrateo
por persona (66 s y 61 s en el perfil `ci`), seguidos de las dos identidades del
Modelo 100 (53 s y 51 s): cada uno invoca varios `scope` que encadenan subscopes.
Con `-n auto` el cuello de botella deja de ser el reloj y pasa a ser el test más
lento de la tanda.

Los 17 tests de la Oleada 2 fuzzean los 16 módulos implementados de `ccaa_2026`
—Galicia W2-GA-01..08 y Madrid W2-M-01..08, ver el mapa de cobertura de la
sección «Oleada 2» de este fichero— con entradas válidas del runtime de Catala:
`Money` con signo, `Integer` fuera de dominio, `Bool`, `Date` en el aniversario
del devengo, `Option`, `Array` de 0 a 3 elementos y las enumeraciones con `Unit`
del paquete autonómico (`FilingMode`, `DisabilityLevel`), que son clases distintas
de las de `lirpf_2026`. Ningún test captura `Conflict`, `DivisionByZero` ni
`NoValue`: cualquiera de los tres hace fallar el test con su contraejemplo.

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

Fallos esperados hasta que se integren las correcciones de los tickets de la
Oleada 2 (ADR 003 §4.1): los tests de la capa autonómica que exigían el suelo en
cero de las deducciones y el del mínimo del ahorro no negativo fallan todavía
contra el código actual, a propósito y sin `xfail` ni invariantes rebajados:

- `test_galicia_minimum_allocation_...` y `test_madrid_gross_tax_...`: el mínimo
  del art. 56.2 que pasa a la base del ahorro puede salir negativo con base del
  ahorro negativa (falta `Money.max of $0, …`).
- `test_galicia_childcare_and_rent_deductions`, `..._assistance_and_internet_...`,
  `..._company_and_market_...` y `test_madrid_birth_and_adoption_deductions`: la
  deducción puede salir negativa con la base monetaria o el contador de hijos
  negativos (falta acotar la salida en `$0`).
- `test_regional_deductions_are_not_negative_with_out_of_domain_inputs` enumera
  los diez *scope* afectados con su importe.

Cuando las correcciones entren, esos siete tests tienen que pasar sin tocar este
fichero. El resto de la Oleada 2 (mínimos de Galicia y Madrid, W2-GA-03, W2-GA-04,
W2-M-06, W2-M-07, W2-M-08 y las dos escalas) ya está en verde.

Los tests marcados `xfail(strict=False)` reproducen fallos ya conocidos del
código actual; cada uno cita el precepto y el contraejemplo mínimo que da
Hypothesis. Fuera de ellos, un `xfail` que pase a `XPASS` es una corrección que
hay que desmarcar.
"""

from __future__ import annotations

import datetime as dt
import os
from fractions import Fraction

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


# --------------------------------------------------------------------------- #
# Oleada 2 — capa autonómica: Galicia (W2-GA-01..08) y Madrid (W2-M-01..08)
#
# Los 16 módulos implementados de `ccaa_2026` tienen su estrategia en
# `strategies.py` y su test aquí. Mapa de cobertura ticket -> test:
#
# | Ticket   | Módulo                                    | Test                                        |
# | :------- | :---------------------------------------- | :------------------------------------------ |
# | W2-GA-01 | `Galicia_scale`                           | `test_galicia_minimum_allocation_*`,         |
# |          |                                           | `test_galicia_gross_tax_*`, `..._monotone`   |
# | W2-GA-02 | `Galicia_minimum`                         | `test_galicia_taxpayer_minimum_by_age`,      |
# |          |                                           | `test_galicia_family_minimums_*`             |
# | W2-GA-03 | `Galicia_birth_deduction`                 | `test_galicia_birth_or_adoption_deduction`   |
# | W2-GA-04 | `Galicia_family_deductions`               | `test_galicia_family_and_foster_care_*`      |
# | W2-GA-05 | `Galicia_care_and_rent_deductions`        | `test_galicia_childcare_and_rent_*`          |
# | W2-GA-06 | `Galicia_assistance_and_internet_*`       | `test_galicia_assistance_and_internet_*`     |
# | W2-GA-07 | `Galicia_new_company_deductions`          | `test_galicia_company_and_market_*`          |
# | W2-GA-08 | `Galicia_market_and_project_deductions`   | `test_galicia_company_and_market_*`          |
# | W2-M-01  | `Madrid_regional_gross_tax`               | `test_madrid_gross_tax_*`, `..._monotone`    |
# | W2-M-02  | `Madrid_taxpayer_and_ascendants_minimum`  | `test_madrid_minimums_are_non_negative_*`    |
# | W2-M-03  | `Madrid_descendants_minimum`              | `test_madrid_minimums_are_non_negative_*`    |
# | W2-M-04  | `Madrid_disability_minimum`               | `test_madrid_minimums_are_non_negative_*`    |
# | W2-M-05  | `Madrid_birth_and_adoption_deductions`    | `test_madrid_birth_and_adoption_*`           |
# | W2-M-06  | `Madrid_foster_care_deductions`           | `test_madrid_foster_care_deductions`         |
# | W2-M-07  | `Madrid_housing_lease_deductions`         | `test_madrid_lease_and_expenses_*`           |
# | W2-M-08  | `Madrid_ascendants_and_selfemployment_*`  | `test_madrid_ascendants_care_and_..._*`      |
#
# La regla que comparten las diecinueve deducciones en cuota de la capa
# autonómica (diez tickets de la Oleada 2) —ADR 003 §4.1, «Regla de las
# deducciones»—: una deducción en cuota es una minoración y su importe **nunca
# es negativo**, así que el suelo en `$0` se comprueba en todas, también con las
# bases monetarias y los contadores negativos de las estrategias. No es una
# excepción a la conservación del signo de las bases de los arts. 48.a y 50.3, que
# se sigue midiendo en los tests de la Oleada 1.
# --------------------------------------------------------------------------- #

ACCRUAL_YEAR = gen.ACCRUAL.year
CCAA_INDIVIDUAL_FILING = gen.CCAA_INDIVIDUAL_FILING
CCAA_NO_DISABILITY = gen.CCAA_NO_DISABILITY
CCAA_DISABILITY_AT_LEAST_65 = gen.CCAA_DISABILITY_AT_LEAST_65


def rounded_cents(value: Fraction) -> int:
    """Redondeo al céntimo del runtime de Catala 1.3.2.

    `catala_runtime.round` redondea la mitad **alejándose de cero**
    (`(2n + d) // (2d)` sobre el valor absoluto), no al par como el `round` de
    Python. Se reproduce sobre `Fraction` exacta para que los importes esperados
    de los tests no dependan del backend: si el redondeo cambiara, fallarían en
    lugar de adaptarse.
    """
    magnitude = abs(Fraction(value))
    rounded = (2 * magnitude.numerator + magnitude.denominator) // (
        2 * magnitude.denominator
    )
    return int(rounded) if value >= 0 else -int(rounded)


def accrued_age(birth: Date) -> int:
    """Edad cumplida a la fecha de devengo (31 de diciembre).

    Las estrategias de la Oleada 2 solo generan cumpleaños del 1 de enero, del 15
    de junio y del 31 de diciembre —el propio día del devengo—, más el 29 de
    febrero de 1960, que en 2026 se recorta al 28: en los cuatro casos el
    aniversario ya ha llegado y la edad es la diferencia de años (art. 61.3.ª
    LIRPF y ADR 002).
    """
    return ACCRUAL_YEAR - birth.value.year


def sharing_divisor(counter: Integer) -> int:
    """`Integer.max of (contador, 1)`: el divisor protegido del prorrateo."""
    return max(int(counter), 1)


# --------------------------------------------------------------------------- #
# W2-GA-01 — cuota íntegra autonómica de Galicia (arts. 56.2 y 73 a 76 LIRPF)
# --------------------------------------------------------------------------- #


@given(gen.galicia_minimum_allocation_inputs())
def test_galicia_minimum_allocation_never_exceeds_each_taxable_base(inputs):
    """W2-GA-01 · art. 56.2 LIRPF: reparto del mínimo autonómico entre las bases.

    Los tres párrafos del art. 56.2 son un solo reparto continuo: el mínimo forma
    parte de la base general por el importe de esta y, por el resto, de la del
    ahorro. Una base general negativa (arts. 48.a y 50.3) es el supuesto del
    párrafo tercero —«cuando no exista base liquidable general»— y una base del
    ahorro negativa no puede convertir la parte del mínimo que se le atribuye en
    un importe negativo: el mínimo se acota a la parte positiva de cada base
    (ADR 003 §4.1).
    """
    result = gen.galicia_scale.galicia_minimum_allocation(inputs)

    general_base = cents(inputs.general_taxable_base_in)
    savings_base = cents(inputs.savings_taxable_base_in)
    allowance = cents(inputs.regional_personal_and_family_allowance_in)

    in_general = cents(result.regional_minimum_in_general_base)
    in_savings = cents(result.regional_minimum_in_savings_base)

    assert in_general == min(allowance, max(0, general_base))
    assert in_general >= 0
    assert in_savings >= 0
    assert in_savings <= max(0, savings_base)
    assert in_savings <= allowance - in_general


@given(gen.galicia_gross_tax_inputs())
def test_galicia_gross_tax_is_non_negative_and_sums_the_two_bases(inputs):
    """W2-GA-01 · arts. 73 a 76: cuota autonómica no negativa y suma por bases.

    La escala del art. 4 del Decreto Legislativo 1/2011 solo grava importes
    positivos (`Fiscal_math.ProgressiveScale`) y la cuota del art. 74.1.2.º resta
    dos aplicaciones de esa misma escala sobre bases ordenadas, así que la cuota
    de cada base es no negativa aunque la base liquidable lo sea. La del ahorro
    (art. 76) tampoco puede serlo con la parte del mínimo que reparte el art.
    56.2. Sin base de ningún tipo no hay cuota.
    """
    result = gen.galicia_scale.galicia_gross_tax(inputs)

    general = cents(result.regional_general_gross_tax)
    savings = cents(result.regional_savings_gross_tax)
    assert general >= 0
    assert savings >= 0
    # Art. 73: la cuota íntegra autonómica es la suma de las dos cuotas.
    assert cents(result.regional_gross_tax) == general + savings

    # Art. 76: la cuota del ahorro es la escala menos la cuota del mínimo, con la
    # parte del mínimo que el art. 56.2 atribuye a la base del ahorro.
    allocation = gen.galicia_scale.galicia_minimum_allocation(
        gen.galicia_scale.GaliciaMinimumAllocationIn(
            general_taxable_base_in=inputs.general_taxable_base_in,
            savings_taxable_base_in=inputs.savings_taxable_base_in,
            regional_personal_and_family_allowance_in=(
                inputs.regional_personal_and_family_allowance_in
            ),
        )
    )
    savings_scale = gen.galicia_scale.galicia_savings_scale(
        gen.galicia_scale.GaliciaSavingsScaleIn(
            savings_taxable_base_in=inputs.savings_taxable_base_in,
            regional_minimum_in_savings_base_in=(
                allocation.regional_minimum_in_savings_base
            ),
        )
    )
    assert cents(savings_scale.regional_savings_gross_tax) >= 0

    if (
        cents(inputs.general_taxable_base_in) <= 0
        and cents(inputs.savings_taxable_base_in) <= 0
    ):
        assert cents(result.regional_gross_tax) == 0


# --------------------------------------------------------------------------- #
# W2-M-01 — cuota íntegra autonómica de Madrid (arts. 56.2 y 73 a 76 LIRPF)
# --------------------------------------------------------------------------- #


@given(gen.madrid_gross_tax_inputs())
def test_madrid_gross_tax_minimums_and_non_negative(inputs):
    """W2-M-01 · arts. 56.2, 73, 74 y 76 LIRPF con la escala de la Ley 5/2024.

    `MadridGrossTax` calcula el mínimo autonómico del art. 2 de la Ley 5/2024 y
    lo reparte con el art. 56.2 LIRPF antes de aplicar las dos escalas, así que
    el suelo no negativo y el tope de cada base se comprueban aquí una sola vez
    para los tres *scope* del ticket.
    """
    result = gen.madrid_regional_gross_tax.madrid_gross_tax(inputs)

    general_base = cents(inputs.general_taxable_base_in)
    savings_base = cents(inputs.savings_taxable_base_in)
    allowance = cents(result.regional_personal_and_family_allowance)
    minimum_general = cents(result.minimum_in_general_base)
    minimum_savings = cents(result.minimum_in_savings_base)

    # Arts. 2 y 2 ter de la Ley 5/2024: el mínimo autonómico suma sus cuatro
    # componentes (contribuyente, descendientes, ascendientes y discapacidad).
    assert allowance == (
        cents(inputs.regional_taxpayer_personal_allowance_in)
        + cents(inputs.regional_descendants_allowance_in)
        + cents(inputs.regional_ascendants_allowance_in)
        + cents(inputs.regional_disability_allowance_in)
    )
    assert allowance >= 0

    # Art. 56.2, con la base general negativa como «no existe base liquidable
    # general» y la del ahorro acotada a su parte positiva (ADR 003 §4.1).
    assert minimum_general == min(allowance, max(0, general_base))
    assert minimum_general >= 0
    assert minimum_savings >= 0
    assert minimum_savings <= max(0, savings_base)
    assert minimum_savings <= allowance - minimum_general

    general = cents(result.regional_general_gross_tax)
    savings = cents(result.regional_savings_gross_tax)
    assert general >= 0
    assert savings >= 0
    assert cents(result.regional_gross_tax) == general + savings
    if general_base <= 0 and savings_base <= 0:
        assert cents(result.regional_gross_tax) == 0

    # Los dos *scope* de escala publican su propia cuota: ninguna es negativa.
    savings_scale = gen.madrid_regional_gross_tax.madrid_savings_scale(
        gen.madrid_regional_gross_tax.MadridSavingsScaleIn(
            savings_taxable_base_in=inputs.savings_taxable_base_in,
            minimum_in_savings_base_in=result.minimum_in_savings_base,
        )
    )
    assert cents(savings_scale.savings_base_regional_gross_tax) >= 0
    general_scale = gen.madrid_regional_gross_tax.madrid_general_scale(
        gen.madrid_regional_gross_tax.MadridGeneralScaleIn(
            general_taxable_base_in=inputs.general_taxable_base_in,
            minimum_in_general_base_in=result.minimum_in_general_base,
            food_annuities_to_children_in=inputs.food_annuities_to_children_in,
            children_entitled_to_descendants_allowance_in=(
                inputs.children_entitled_to_descendants_allowance_in
            ),
        )
    )
    assert cents(general_scale.general_base_regional_gross_tax) >= 0


@given(
    galicia=gen.galicia_gross_tax_inputs(with_food_annuities=False),
    madrid=gen.madrid_gross_tax_inputs(with_food_annuities=False),
    delta=st.integers(min_value=1, max_value=1_000_000),
)
def test_regional_gross_tax_is_monotone_without_food_annuities(
    galicia, madrid, delta
):
    """W2-GA-01 y W2-M-01 · arts. 63, 66, 74 y 76 LIRPF: la escala no baja.

    Se excluyen las anualidades por alimentos (art. 75 LIRPF): su régimen aplica
    la escala por separado con el mínimo incrementado en 1.980 euros y suelo en
    cero, y puede rebajar la cuota al cruzar `anualidades < base liquidable
    general`. Es una discontinuidad de la ley, no de la escala, así que la
    monotonía se mide solo sobre la escala autonómica de cada Comunidad.
    """
    _assert_cuota_is_monotone(gen.galicia_scale.galicia_gross_tax, galicia, delta)
    _assert_cuota_is_monotone(
        gen.madrid_regional_gross_tax.madrid_gross_tax, madrid, delta
    )


def _assert_cuota_is_monotone(scope, inputs, delta):
    """Un céntimo más de base de cada tipo nunca rebaja la cuota autonómica."""
    base_result = scope(inputs)
    for field in ("general_taxable_base_in", "savings_taxable_base_in"):
        bigger = scope(
            rebuild(inputs, **{field: Money(cents(getattr(inputs, field)) + delta)})
        )
        assert cents(bigger.regional_gross_tax) >= cents(
            base_result.regional_gross_tax
        )


# --------------------------------------------------------------------------- #
# W2-GA-02 — mínimo personal y familiar autonómico de Galicia (art. 4 bis)
# --------------------------------------------------------------------------- #


@given(
    taxpayer=gen.galicia_taxpayer_allowance_inputs(),
    total=gen.galicia_personal_and_family_allowance_inputs(),
)
def test_galicia_taxpayer_minimum_by_age(taxpayer, total):
    """W2-GA-02 · art. 4 bis.uno: 5.789 euros y los dos incrementos por edad.

    El mínimo del contribuyente es el del art. 4 bis.uno.a) con los incrementos
    de la letra b) a partir de 65 y de 75 años cumplidos a la fecha de devengo, y
    el mínimo total (art. 56.3 LIRPF) suma los cuatro componentes sin tocar su
    signo, que es no negativo por construcción.
    """
    result = gen.galicia_minimum.galicia_taxpayer_allowance(taxpayer)
    age = accrued_age(taxpayer.taxpayer_birth_date_in)

    expected = 578_900
    if age >= 65:
        expected += 119_900
    if age >= 75:
        expected += 146_000
    assert cents(result.regional_taxpayer_personal_allowance) == expected
    assert cents(result.regional_taxpayer_personal_allowance) >= 0

    total_result = gen.galicia_minimum.galicia_personal_and_family_allowance(total)
    assert cents(total_result.regional_personal_and_family_allowance) == (
        cents(total.regional_taxpayer_personal_allowance_in)
        + cents(total.regional_descendants_allowance_in)
        + cents(total.regional_ascendants_allowance_in)
        + cents(total.regional_disability_allowance_in)
    )
    assert cents(total_result.regional_personal_and_family_allowance) >= 0


def galicia_descendants_expected(descendants) -> int:
    """Importe del art. 4 bis.dos: peso por posición, incremento y prorrateo.

    Es la suma de los importes íntegros divididos entre los contribuyentes con
    derecho de cada persona (`Integer.max of (…, 1)`), con un solo redondeo al
    céntimo al final, como el `$1.00 * (Decimal.sum of …)` del módulo.
    """
    total = Fraction(0)
    for position, descendant in enumerate(descendants, start=1):
        if descendant.death_date.value is not None:
            # Art. 61.4.ª LIRPF: 2.400 euros si el hijo ha fallecido.
            amount = 240_000
        else:
            amount = {1: 250_300, 2: 281_600, 3: 417_200}.get(position, 469_400)
            if (
                descendant.adoption_or_foster_care_increase_period
                or accrued_age(descendant.descendant_birth_date) < 3
            ):
                amount += 292_000
        total += Fraction(amount, sharing_divisor(descendant.taxpayers_sharing_minimum))
    return rounded_cents(total)


def galicia_ascendants_expected(ascendants) -> int:
    """Importe del art. 4 bis.tres: 1.199 euros y +1.460 a partir de 75 años."""
    total = Fraction(0)
    for ascendant in ascendants:
        if ascendant.death_date.value is not None:
            # Art. 61.4.ª LIRPF: 1.150 euros si el ascendiente ha fallecido.
            amount = 115_000
        else:
            amount = 119_900
            if accrued_age(ascendant.ascendant_birth_date) >= 75:
                amount += 146_000
        total += Fraction(amount, sharing_divisor(ascendant.taxpayers_sharing_minimum))
    return rounded_cents(total)


def galicia_disability_expected(disability) -> tuple[int, int, int, int]:
    """Art. 4 bis.cuatro: mínimo por discapacidad del contribuyente y de los suyos."""
    level = disability.contributor_disability_level_in
    minimum = 0
    if level == CCAA_DISABILITY_AT_LEAST_65:
        minimum = 938_700
    elif level != CCAA_NO_DISABILITY:
        minimum = 312_900
    assistance = 0
    if level == CCAA_DISABILITY_AT_LEAST_65:
        assistance = 312_900
    elif (
        level != CCAA_NO_DISABILITY
        and disability.contributor_requires_assistance_or_reduced_mobility_in
    ):
        assistance = 312_900
    contributor = minimum + assistance

    def relatives(people) -> int:
        total = Fraction(0)
        for person in people:
            if person.disability_level == CCAA_NO_DISABILITY:
                continue
            amount = (
                938_700
                if person.disability_level == CCAA_DISABILITY_AT_LEAST_65
                else 312_900
            )
            if (
                person.disability_level == CCAA_DISABILITY_AT_LEAST_65
                or person.requires_assistance_or_reduced_mobility
            ):
                amount += 312_900
            total += Fraction(amount, sharing_divisor(person.taxpayers_sharing_minimum))
        return rounded_cents(total)

    descendants = relatives(disability.allowance_generating_descendants_in)
    ascendants = relatives(disability.allowance_generating_ascendants_in)
    return contributor, descendants, ascendants, contributor + descendants + ascendants


def _fixed_descendant(sharing: int = 1):
    """Descendiente de juguete de seis años, sin discapacidad ni fallecimiento."""
    return gen.ccaa_minimo_personal.Descendant(
        descendant_birth_date=date(2020, 6, 15),
        disability_level=CCAA_NO_DISABILITY,
        requires_assistance_or_reduced_mobility=Bool(False),
        lives_with_taxpayer=Bool(True),
        non_exempt_annual_income=Money(0),
        files_declaration=Bool(False),
        declaration_income=Money(0),
        adoption_or_foster_care_increase_period=Bool(False),
        death_date=Option(None),
        taxpayers_sharing_minimum=Integer(sharing),
    )


@given(
    descendants=gen.galicia_descendants_allowance_inputs(),
    ascendants=gen.galicia_ascendants_allowance_inputs(),
    disability=gen.galicia_disability_allowance_inputs(),
)
def test_galicia_family_minimums_prorate_and_add_up(descendants, ascendants, disability):
    """W2-GA-02 · arts. 4 bis.dos a 4 bis.cuatro: mínimos por familia y discapacidad.

    Los tres mínimos son no negativos, se prorratean por persona con el divisor
    protegido (`Integer.max of (taxpayers_sharing_minimum, 1)`, `edge_class
    zero_divisor`) y sus componentes suman exactamente el total. Las tres clases
    de lista (`empty_and_singleton_list`) caen dentro del mismo importe esperado,
    que se calcula desde el texto y no desde la implementación.
    """
    descendant_result = gen.galicia_minimum.galicia_descendants_allowance(descendants)
    descendant_cents = cents(descendant_result.regional_descendants_allowance)
    assert descendant_cents >= 0
    assert descendant_cents == galicia_descendants_expected(
        descendants.allowance_generating_descendants_in
    )

    ascendant_result = gen.galicia_minimum.galicia_ascendants_allowance(ascendants)
    ascendant_cents = cents(ascendant_result.regional_ascendants_allowance)
    assert ascendant_cents >= 0
    assert ascendant_cents == galicia_ascendants_expected(
        ascendants.allowance_generating_ascendants_in
    )

    disability_result = gen.galicia_minimum.galicia_disability_allowance(disability)
    contributor, of_descendants, of_ascendants, total = galicia_disability_expected(
        disability
    )
    assert cents(disability_result.regional_contributor_disability_allowance) == (
        contributor
    )
    assert cents(disability_result.regional_descendants_disability_allowance) == (
        of_descendants
    )
    assert cents(disability_result.regional_ascendants_disability_allowance) == (
        of_ascendants
    )
    assert cents(disability_result.regional_disability_allowance) == total
    assert 0 <= contributor <= total

    # Lista vacía: sin personas a cargo el mínimo es cero, no un importe latente.
    empty = gen.galicia_minimum.GaliciaDescendantsAllowanceIn(
        accrual_date_in=date(2026, 12, 31),
        allowance_generating_descendants_in=Array([]),
    )
    assert (
        cents(
            gen.galicia_minimum.galicia_descendants_allowance(
                empty
            ).regional_descendants_allowance
        )
        == 0
    )

    # Lista de un solo elemento: el importe íntegro del primer hijo (2.503 euros)
    # y su mitad con dos contribuyentes; con el contador a cero el divisor
    # protegido lo deja en el importe íntegro en lugar de lanzar la división.
    for sharing, expected in ((1, 250_300), (2, 125_150), (0, 250_300), (-3, 250_300)):
        singleton = gen.galicia_minimum.GaliciaDescendantsAllowanceIn(
            accrual_date_in=date(2026, 12, 31),
            allowance_generating_descendants_in=Array([_fixed_descendant(sharing)]),
        )
        assert (
            cents(
                gen.galicia_minimum.galicia_descendants_allowance(
                    singleton
                ).regional_descendants_allowance
            )
            == expected
        )


# --------------------------------------------------------------------------- #
# W2-M-02, W2-M-03 y W2-M-04 — mínimos autonómicos de Madrid (arts. 2 a 2 quater)
# --------------------------------------------------------------------------- #


def madrid_descendants_expected(descendants) -> int:
    """Art. 2 bis de la Ley 5/2024: peso por posición, incremento y prorrateo."""
    total = Fraction(0)
    for position, descendant in enumerate(descendants, start=1):
        if descendant.death_date.value is not None:
            amount = 240_000
        else:
            amount = {1: 257_585, 2: 289_783, 3: 440_000}.get(position, 495_000)
            if (
                descendant.adoption_or_foster_care_increase_period
                or accrued_age(descendant.descendant_birth_date) < 3
            ):
                amount += 300_516
        total += Fraction(amount, sharing_divisor(descendant.taxpayers_sharing_minimum))
    return rounded_cents(total)


def madrid_ascendants_expected(ascendants) -> int:
    """Art. 2 ter de la Ley 5/2024: 1.234,26 euros y +1.502,58 desde 75 años."""
    total = Fraction(0)
    for ascendant in ascendants:
        if ascendant.death_date.value is not None:
            # Art. 61.4.ª LIRPF: 1.150 euros si el ascendiente ha fallecido.
            amount = 115_000
        else:
            amount = 123_426
            if accrued_age(ascendant.ascendant_birth_date) >= 75:
                amount += 150_258
        total += Fraction(amount, sharing_divisor(ascendant.taxpayers_sharing_minimum))
    return rounded_cents(total)


def madrid_disability_expected(disability):
    """Art. 2 quater: mínimo del contribuyente, gastos de asistencia y allegados."""
    level = disability.taxpayer_disability_level_in
    if level == CCAA_DISABILITY_AT_LEAST_65:
        taxpayer = 965_944
    elif level != CCAA_NO_DISABILITY:
        taxpayer = 321_981
    else:
        taxpayer = 0
    if level == CCAA_DISABILITY_AT_LEAST_65:
        assistance = 321_981
    elif (
        level != CCAA_NO_DISABILITY
        and disability.taxpayer_requires_assistance_or_reduced_mobility_in
    ):
        assistance = 321_981
    else:
        assistance = 0

    relatives = Fraction(0)
    for person in list(disability.allowance_generating_descendants_in) + list(
        disability.allowance_generating_ascendants_in
    ):
        if person.disability_level == CCAA_NO_DISABILITY:
            continue
        amount = (
            965_944
            if person.disability_level == CCAA_DISABILITY_AT_LEAST_65
            else 321_981
        )
        if (
            person.disability_level == CCAA_DISABILITY_AT_LEAST_65
            or person.requires_assistance_or_reduced_mobility
        ):
            amount += 321_981
        relatives += Fraction(amount, sharing_divisor(person.taxpayers_sharing_minimum))

    # El módulo redondea una sola vez la suma completa de los tres bloques.
    return rounded_cents(taxpayer + assistance + relatives)


@given(
    taxpayer=gen.madrid_taxpayer_allowance_inputs(),
    ascendants=gen.madrid_ascendants_allowance_inputs(),
    descendants=gen.madrid_descendants_allowance_inputs(),
    disability=gen.madrid_disability_allowance_inputs(),
)
def test_madrid_minimums_are_non_negative_and_add_up(
    taxpayer, ascendants, descendants, disability
):
    """W2-M-02, W2-M-03 y W2-M-04 · arts. 2, 2 bis, 2 ter y 2 quater de la Ley 5/2024.

    Los cuatro mínimos de Madrid son no negativos, prorratean con el divisor
    protegido y no dependen del signo de la base liquidable. Los dos mínimos con
    lista (descendientes y ascendientes) devuelven cero con la lista vacía y el
    importe íntegro del primer elemento con la de un solo contribuyente.
    """
    taxpayer_result = gen.madrid_taxpayer_minimum.madrid_taxpayer_personal_allowance(
        taxpayer
    )
    age = accrued_age(taxpayer.taxpayer_birth_date_in)
    expected = 595_665
    if age >= 65:
        expected += 123_426
    if age >= 75:
        expected += 150_258
    assert cents(taxpayer_result.regional_taxpayer_personal_allowance) == expected
    assert cents(taxpayer_result.regional_taxpayer_personal_allowance) >= 0

    ascendant_result = gen.madrid_taxpayer_minimum.madrid_ascendants_allowance(
        ascendants
    )
    ascendant_cents = cents(ascendant_result.regional_ascendants_allowance)
    assert ascendant_cents >= 0
    assert ascendant_cents == madrid_ascendants_expected(
        ascendants.allowance_generating_ascendants_in
    )

    descendant_result = gen.madrid_descendants_minimum.madrid_descendants_allowance(
        descendants
    )
    descendant_cents = cents(descendant_result.regional_descendants_allowance)
    assert descendant_cents >= 0
    assert descendant_cents == madrid_descendants_expected(
        descendants.allowance_generating_descendants_in
    )

    disability_result = gen.madrid_disability_minimum.madrid_disability_allowance(
        disability
    )
    assert cents(disability_result.regional_disability_allowance) == (
        madrid_disability_expected(disability)
    )
    assert cents(disability_result.regional_disability_allowance) >= 0

    # `edge_class empty_and_singleton_list` en el mínimo por descendientes.
    empty = gen.madrid_descendants_minimum.MadridDescendantsAllowanceIn(
        accrual_date_in=date(2026, 12, 31),
        allowance_generating_descendants_in=Array([]),
    )
    assert (
        cents(
            gen.madrid_descendants_minimum.madrid_descendants_allowance(
                empty
            ).regional_descendants_allowance
        )
        == 0
    )
    for sharing, expected_singleton in ((1, 257_585), (2, 128_793), (0, 257_585)):
        # 257.585 / 2 = 128.792,5 céntimos: el runtime redondea la mitad hacia
        # arriba en valor absoluto, así que el reparto da 128.793.
        singleton = gen.madrid_descendants_minimum.MadridDescendantsAllowanceIn(
            accrual_date_in=date(2026, 12, 31),
            allowance_generating_descendants_in=Array([_fixed_descendant(sharing)]),
        )
        assert (
            cents(
                gen.madrid_descendants_minimum.madrid_descendants_allowance(
                    singleton
                ).regional_descendants_allowance
            )
            == expected_singleton
        )


# --------------------------------------------------------------------------- #
# W2-GA-03 — deducción por nacimiento o adopción de hijos (art. 5.dos)
# --------------------------------------------------------------------------- #


def galicia_birth_base_amount(inputs) -> int:
    """Importe del art. 5.dos.1 antes del coeficiente y del reparto entre padres.

    Devuelve el importe en céntimos que la ley asigna al período según la base
    del art. 5.dos: 300 euros (360 con parto múltiple) hasta 22.000 euros y 360,
    1.200 o 2.400 según la posición del hijo por debajo de ese umbral; por encima
    de 22.000 euros la deducción desaparece a partir del segundo período cuando
    la base supera los 31.000 (art. 5.dos.2).
    """
    base = cents(inputs.tax_base_minus_personal_and_family_allowance_in)
    periods = int(inputs.periods_since_birth_or_adoption_in)
    position = int(inputs.child_position_among_qualifying_children_in)

    # Art. 5.dos.2: la deducción se aplica en el período del nacimiento y en los
    # dos siguientes. Fuera de ese dominio —incluido un contador negativo— el
    # importe es cero y nunca negativo.
    if periods > 2 or periods < 0:
        return 0
    if base >= 2_200_001:
        if periods >= 1 and base > 3_100_000:
            return 0
        return 36_000 if (inputs.multiple_birth_in and periods == 0) else 30_000
    if position >= 3:
        return 240_000
    if position >= 2:
        return 120_000
    return 36_000


@given(gen.galicia_birth_or_adoption_deduction_inputs())
def test_galicia_birth_or_adoption_deduction(inputs):
    """W2-GA-03 · art. 5.dos del Decreto Legislativo 1/2011.

    Cubre las dos clases `edge` del ticket: el prorrateo con `zero_divisor`
    (`Integer.max of (taxpayers_sharing_deduction, 1)`, sin excepción con el
    contador a cero o negativo) y el importe nunca negativo de ADR 003 §4.1 con
    las dos bases del art. 5.dos y un contador de períodos fuera de dominio.
    """
    result = gen.galicia_birth_deduction.galicia_birth_or_adoption_deduction(inputs)
    deduction = cents(result.birth_or_adoption_deduction)

    amount = galicia_birth_base_amount(inputs)
    coefficient = Fraction(1)
    if int(inputs.municipality_population_in) < 5_000 or (
        inputs.municipality_from_merger_or_incorporation_in
    ):
        coefficient = Fraction(12, 10)
    if inputs.child_disability_level_in != CCAA_NO_DISABILITY:
        coefficient *= 2
    share = Fraction(1, sharing_divisor(inputs.taxpayers_sharing_deduction_in))

    assert deduction >= 0
    assert deduction == max(0, rounded_cents(Fraction(amount) * coefficient * share))
    # Tope legal: 2.400 euros del tercer hijo, 1,2 del municipio pequeño y 2,0 de
    # la discapacidad, sin reparto (art. 5.dos.1).
    assert deduction <= 576_000
    if amount == 0:
        assert deduction == 0


# --------------------------------------------------------------------------- #
# W2-GA-04 — deducciones por hijos y por acogimiento (art. 5.tres y 5.cuatro)
# --------------------------------------------------------------------------- #


@given(
    children=gen.galicia_children_family_deduction_inputs(),
    foster=gen.galicia_foster_care_deduction_inputs(),
)
def test_galicia_family_and_foster_care_deductions(children, foster):
    """W2-GA-04 · arts. 5.tres y 5.cuatro: 250 euros por hijo y acogimiento.

    `edge_class zero_divisor` en los dos contadores de reparto, `negative_money`
    en los topes y contadores negativos fuera de dominio (`qualifying_children_count`,
    `fostered_minors_count`, `preadoptive_fostered_minors_adopted_in_period`): la
    salida nunca es negativa y el tope del art. 5.tres.2.b) —250 euros por cada
    hijo a partir del tercero— no se supera.
    """
    result = gen.galicia_family_deductions.galicia_children_family_deduction(children)
    share = Fraction(1, sharing_divisor(children.taxpayers_sharing_deduction_in))
    coefficient = (
        2 if children.taxpayer_or_descendant_disability_at_least_65_in else 1
    )

    # Art. 5.tres.1: 250 euros por el segundo descendiente que genere el mínimo.
    expected_two = 0
    if int(children.descendants_generating_allowance_in) == 2:
        expected_two = rounded_cents(Fraction(25_000) * share * coefficient)
    assert cents(result.two_descendants_family_deduction) == max(0, expected_two)
    assert 0 <= cents(result.two_descendants_family_deduction) <= 50_000

    qualifying = int(children.qualifying_children_count_in)
    # Art. 5.tres.2.a): «familias de hasta dos hijos/as» exige al menos uno; con
    # un contador fuera de dominio (0 o negativo) el tramo no da derecho a nada.
    if not children.large_family_title_in or qualifying < 1:
        expected_large = 0
    else:
        amount = 40_000 if children.large_family_special_category_in else 25_000
        if qualifying > 2:
            amount += 25_000 * (qualifying - 2)
        expected_large = rounded_cents(Fraction(amount) * share * coefficient)
    assert cents(result.large_family_deduction) == max(0, expected_large)
    assert 0 <= cents(result.large_family_deduction) <= (
        80_000 + 50_000 * max(qualifying - 2, 0)
    )

    # Art. 5.cuatro: 300 euros por menor acogido, sin contar los ya adoptados.
    foster_result = gen.galicia_family_deductions.galicia_foster_care_deduction(foster)
    remaining = max(
        max(int(foster.fostered_minors_count_in), 0)
        - max(int(foster.preadoptive_fostered_minors_adopted_in_period_in), 0),
        0,
    )
    expected_foster = rounded_cents(
        Fraction(30_000) * remaining * Fraction(
            1, sharing_divisor(foster.taxpayers_sharing_deduction_in)
        )
    )
    assert cents(foster_result.foster_care_deduction) == max(0, expected_foster)
    assert 0 <= cents(foster_result.foster_care_deduction) <= (
        30_000 * max(int(foster.fostered_minors_count_in), 0)
    )


# --------------------------------------------------------------------------- #
# W2-GA-05 — guardería y alquiler de vivienda habitual (art. 5.cinco y 5.siete)
# --------------------------------------------------------------------------- #


@given(
    childcare=gen.galicia_childcare_deduction_inputs(),
    rent=gen.galicia_primary_residence_rent_deduction_inputs(),
)
def test_galicia_childcare_and_rent_deductions(childcare, rent):
    """W2-GA-05 · arts. 5.cinco y 5.siete: 30 % de guardería y 10 o 20 % del alquiler.

    Los dos *scope* tienen la misma forma —un porcentaje del importe satisfecho
    con tope y reparto entre contribuyentes— y los dos reciben bases monetarias y
    bases liquidables con signo (`negative_money`), así que se comprueban juntos:
    la deducción nunca es negativa (ADR 003 §4.1), nunca supera el tope legal
    (600 y 400 euros de guardería; 1.200 y 600 del alquiler con discapacidad) ni
    el importe satisfecho, y los requisitos booleanos se respetan en las dos
    polaridades. `boundary_dates` entra en la fecha de nacimiento (35 años) y en
    la fecha del contrato (`> |2003-01-01|`).
    """
    result = gen.galicia_care_and_rent.galicia_childcare_deduction(childcare)
    share = Fraction(1, sharing_divisor(childcare.taxpayers_sharing_deduction_in))
    children = int(childcare.children_aged_three_or_less_in)
    limit = 2_200_000 if childcare.filing_mode_in == CCAA_INDIVIDUAL_FILING else 3_100_000
    entitled = (
        children >= 1
        and childcare.both_parents_registered_in_social_security_in
        and childcare.household_employee_registered_in_social_security_in
        and cents(childcare.tax_base_minus_personal_and_family_allowance_in) <= limit
    )
    if entitled:
        maximum = 60_000 if children >= 2 else 40_000
        expected = rounded_cents(
            min(
                Fraction(maximum) * share,
                Fraction(cents(childcare.childcare_deduction_base_in))
                * Fraction(3, 10)
                * share,
            )
        )
    else:
        expected = 0
    assert cents(result.childcare_deduction) == max(0, expected)
    assert 0 <= cents(result.childcare_deduction) <= 60_000

    rent_result = gen.galicia_care_and_rent.galicia_primary_residence_rent_deduction(
        rent
    )
    rent_share = Fraction(1, sharing_divisor(rent.taxpayers_sharing_deduction_in))
    disability = 2 if rent.tenant_disability_level_in != CCAA_NO_DISABILITY else 1
    minor_children = int(rent.minor_children_count_in)
    entitled = (
        accrued_age(rent.taxpayer_birth_date_in) <= 35
        and rent.lease_contract_date_in.value > dt.date(2003, 1, 1)
        and rent.deposit_or_denunciation_evidence_in
        and cents(rent.tax_base_before_minimum_reductions_in) <= 2_200_000
    )
    if entitled:
        maximum = (60_000 if minor_children >= 2 else 30_000) * disability
        rate = Fraction(2, 10) if minor_children >= 2 else Fraction(1, 10)
        expected = rounded_cents(
            min(
                Fraction(maximum) * rent_share,
                Fraction(cents(rent.rent_deduction_base_in))
                * rate
                * disability
                * rent_share,
            )
        )
    else:
        expected = 0
    assert cents(rent_result.primary_residence_rent_deduction) == max(0, expected)
    assert 0 <= cents(rent_result.primary_residence_rent_deduction) <= 120_000


# --------------------------------------------------------------------------- #
# W2-GA-06 — asistencia a mayores y banda ancha (art. 5.seis y 5.ocho)
# --------------------------------------------------------------------------- #


@given(
    senior=gen.galicia_disabled_senior_assistance_deduction_inputs(),
    internet=gen.galicia_high_speed_internet_deduction_inputs(),
)
def test_galicia_assistance_and_internet_deductions(senior, internet):
    """W2-GA-06 · arts. 5.seis y 5.ocho: 10 % de asistencia y 30 % de banda ancha.

    Las dos son un porcentaje del importe satisfecho con tope (600 y 100 euros) y
    sin reparto, con cinco requisitos acumulativos en el art. 5.seis (65 años,
    discapacidad del 65 %, asistencia, límite de base por modalidad y no ser
    usuario de residencia pública) que se comprueban en las dos polaridades.
    `boundary_dates` entra en la fecha de nacimiento; la base del gasto y la base
    liquidable van con signo (`negative_money`), así que el suelo en cero de ADR
    003 §4.1 es lo que separa un gasto negativo de una deducción negativa.
    """
    result = gen.galicia_assistance.galicia_disabled_senior_assistance_deduction(
        senior
    )
    limit = 2_200_000 if senior.filing_mode_in == CCAA_INDIVIDUAL_FILING else 3_100_000
    entitled = (
        accrued_age(senior.taxpayer_birth_date_in) >= 65
        and senior.taxpayer_disability_level_in == CCAA_DISABILITY_AT_LEAST_65
        and senior.requires_assistance_or_reduced_mobility_in
        and cents(senior.tax_base_minus_personal_and_family_allowance_in) <= limit
        and not senior.public_or_concerted_residence_user_in
    )
    if entitled:
        expected = rounded_cents(
            min(
                Fraction(60_000),
                Fraction(cents(senior.third_party_assistance_deduction_base_in))
                * Fraction(1, 10),
            )
        )
    else:
        expected = 0
    assert cents(result.disabled_senior_assistance_deduction) == max(0, expected)
    assert 0 <= cents(result.disabled_senior_assistance_deduction) <= 60_000

    internet_result = gen.galicia_assistance.galicia_high_speed_internet_deduction(
        internet
    )
    entitled = (
        internet.contract_subscribed_in_period_in
        and internet.line_for_sole_household_use_in
        and not internet.provider_change_or_previous_lines_in
    )
    if entitled:
        expected = rounded_cents(
            min(
                Fraction(10_000),
                Fraction(cents(internet.internet_deduction_base_in))
                * Fraction(3, 10),
            )
        )
    else:
        expected = 0
    assert cents(internet_result.high_speed_internet_deduction) == max(0, expected)
    assert 0 <= cents(internet_result.high_speed_internet_deduction) <= 10_000


# --------------------------------------------------------------------------- #
# W2-GA-07 y W2-GA-08 — empresa nueva, mercado y proyectos (art. 5.nueve a 5.veintiuno)
# --------------------------------------------------------------------------- #


@given(
    investment=gen.galicia_new_company_investment_deduction_inputs(),
    financing=gen.galicia_new_company_financing_deduction_inputs(),
    expansion=gen.galicia_expansion_market_deduction_inputs(),
    project=gen.galicia_special_interest_project_deduction_inputs(),
)
def test_galicia_company_and_market_deductions(investment, financing, expansion, project):
    """W2-GA-07 y W2-GA-08 · arts. 5.nueve, 5.diez, 5.once y 5.veintiuno.

    Las cuatro deducciones de inversión comparten la misma estructura: un
    porcentaje de la base con tope, condicionado a `requirements_met` (o a
    `participation_and_entity_requirements_met`) en las dos polaridades. Con la
    base monetaria negativa (`negative_money`) el porcentaje da un importe
    negativo, así que el suelo en cero de ADR 003 §4.1 es el que se comprueba
    aquí, junto con los topes legales de 9.000, 35.000 + 20.000, 4.000 (repartido
    en cuatro ejercicios, un cuarto cada uno) y 10.000 euros al 20 %.
    """
    innovative = investment.innovative_technology_or_university_entity_in
    base = cents(investment.investment_deduction_base_in)
    if not investment.participation_and_entity_requirements_met_in:
        expected = 0
    elif innovative:
        expected = min(900_000, rounded_cents(Fraction(base) * Fraction(45, 100)))
    else:
        expected = min(600_000, rounded_cents(Fraction(base) * Fraction(3, 10)))
    result = gen.galicia_new_company.galicia_new_company_investment_deduction(
        investment
    )
    assert cents(result.new_company_investment_deduction) == max(0, expected)
    assert 0 <= cents(result.new_company_investment_deduction) <= 900_000

    base = cents(financing.investment_deduction_base_in)
    loaned = cents(financing.loaned_or_guaranteed_deduction_base_in)
    innovative = financing.innovative_technology_or_university_entity_in
    if not financing.participation_and_entity_requirements_met_in:
        expected = 0
    elif innovative:
        investment_part = max(
            0, min(3_500_000, rounded_cents(Fraction(base) * Fraction(45, 100)))
        )
        loan_part = max(
            0, min(2_000_000, rounded_cents(Fraction(loaned) * Fraction(3, 10)))
        )
        expected = investment_part + loan_part
    else:
        # Las dos bases se acotan en cero antes de sumarse: una base fuera de
        # dominio no resta de la otra (ADR 003 §4.1).
        expected = min(
            2_000_000,
            rounded_cents(Fraction(max(base, 0) + max(loaned, 0)) * Fraction(3, 10)),
        )
    result = gen.galicia_new_company.galicia_new_company_financing_deduction(financing)
    assert cents(result.new_company_financing_deduction) == max(0, expected)
    assert 0 <= cents(result.new_company_financing_deduction) <= 5_500_000

    # Art. 5.once: la «deducción total» se arrastra en `decimal` (15 % con tope de
    # 4.000 euros) y se prorratea en cuatro con un único redondeo final (ADR 004 §7).
    base = cents(expansion.investment_deduction_base_in)
    total = min(Fraction(base) * Fraction(15, 100), Fraction(400_000))
    expected = (
        rounded_cents(total * Fraction(1, 4)) if expansion.requirements_met_in else 0
    )
    result = gen.galicia_market_and_project.galicia_expansion_market_investment_deduction(
        expansion
    )
    assert cents(result.expansion_market_investment_deduction) == max(0, expected)
    assert 0 <= cents(result.expansion_market_investment_deduction) <= 100_000

    # Art. 5.veintiuno: el 20 % de la inversión con tope de base de 10.000 euros.
    base = cents(project.investment_deduction_base_in)
    expected = 0
    if project.requirements_met_in:
        expected = rounded_cents(Fraction(min(base, 1_000_000)) * Fraction(2, 10))
    result = gen.galicia_market_and_project.galicia_special_interest_project_investment_deduction(
        project
    )
    assert cents(result.special_interest_project_investment_deduction) == max(
        0, expected
    )
    assert 0 <= cents(result.special_interest_project_investment_deduction) <= 200_000


# --------------------------------------------------------------------------- #
# W2-M-05 — nacimiento, adopción y adopción internacional (arts. 4 y 5)
# --------------------------------------------------------------------------- #


@given(
    birth=gen.madrid_birth_or_adoption_deduction_inputs(),
    international=gen.madrid_international_adoption_deduction_inputs(),
)
def test_madrid_birth_and_adoption_deductions(birth, international):
    """W2-M-05 · arts. 4 y 5 de la Ley 5/2024: 721,70 euros por hijo.

    El importe es un producto por el contador de hijos, así que un contador
    negativo saldría negativo: ADR 003 §4.1 exige el suelo en cero. El reparto
    entre los dos padres solo se aplica en tributación individual y con
    convivencia con ambos (`zero_divisor` en `taxpayers_sharing_deduction`), y
    los dos límites de renta del art. 18.1 se comprueban en las dos polaridades.
    """
    result = gen.madrid_birth_and_adoption.madrid_birth_or_adoption_deduction(birth)
    divisor = 1
    if (
        birth.lives_with_both_parents_in
        and birth.filing_mode_in == CCAA_INDIVIDUAL_FILING
    ):
        divisor = sharing_divisor(birth.taxpayers_sharing_deduction_in)
    coefficient = Fraction(int(birth.children_count_in), divisor)
    if birth.multiple_birth_or_adoption_in and birth.first_period_in:
        coefficient *= 2
    if not (
        birth.article_4_income_limit_met_in and birth.family_unit_income_limit_met_in
    ):
        expected = 0
    else:
        expected = rounded_cents(Fraction(72_170) * coefficient)

    deduction = cents(result.birth_or_adoption_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    # Art. 4.2: el parto múltiple duplica el importe; nunca supera 721,70 euros
    # por hijo y por el coeficiente máximo del reparto sin división.
    assert deduction <= 144_340 * max(int(birth.children_count_in), 0)

    international_result = (
        gen.madrid_birth_and_adoption.madrid_international_adoption_deduction(
            international
        )
    )
    divisor = 1
    if (
        international.lives_with_both_adoptive_parents_in
        and international.filing_mode_in == CCAA_INDIVIDUAL_FILING
    ):
        divisor = sharing_divisor(international.taxpayers_sharing_deduction_in)
    coefficient = Fraction(int(international.adopted_children_count_in), divisor)
    if international.lives_with_both_adoptive_parents_in:
        coefficient *= Fraction(3, 2)
    expected = rounded_cents(Fraction(72_170) * coefficient)
    deduction = cents(international_result.international_adoption_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    assert deduction <= 108_255 * max(int(international.adopted_children_count_in), 0)


# --------------------------------------------------------------------------- #
# W2-M-06 — acogimiento familiar y de mayores (arts. 6 y 7)
# --------------------------------------------------------------------------- #


@given(
    minors=gen.madrid_family_foster_care_deduction_inputs(),
    persons=gen.madrid_unpaid_elderly_foster_care_deduction_inputs(),
)
def test_madrid_foster_care_deductions(minors, persons):
    """W2-M-06 · arts. 6 y 7 de la Ley 5/2024: 618,60 a 1.546,50 euros por acogido.

    `edge_class empty_and_singleton_list` en las dos listas y `zero_divisor` en
    el reparto por acogido. El filtro de los arts. 6.1 y 7.1 (más de 183 días,
    edad o discapacidad, grado de parentesco y no haber recibido subvención)
    decide qué personas cuentan, y un contador de días negativo solo puede dejar
    la deducción en cero.
    """
    qualifying = [
        minor
        for minor in minors.fostered_minors_in
        if int(minor.foster_care_days) > 183 and not minor.adopted_during_period
    ]
    total = Fraction(0)
    for position, minor in enumerate(qualifying, start=1):
        amount = 61_860 if position == 1 else 77_325 if position == 2 else 92_790
        total += Fraction(
            amount, sharing_divisor(minor.taxpayers_sharing_deduction)
        )
    result = gen.madrid_foster_care.madrid_family_foster_care_deduction(minors)
    deduction = cents(result.family_foster_care_deduction)
    expected = 0 if not minors.articles_6_7_8_income_limit_met_in else rounded_cents(total)
    assert deduction == expected
    assert 0 <= deduction <= 92_790 * len(minors.fostered_minors_in)

    eligible = [
        person
        for person in persons.fostered_persons_in
        if int(person.foster_care_days) > 183
        and (int(person.age) >= 65 or person.disability_level != CCAA_NO_DISABILITY)
        and not person.received_regional_grants
        and (
            int(person.age) < 65
            or int(person.relationship_degree) < 1
            or int(person.relationship_degree) > 4
        )
    ]
    total = sum(
        (
            Fraction(154_650, sharing_divisor(person.taxpayers_sharing_deduction))
            for person in eligible
        ),
        Fraction(0),
    )
    result = gen.madrid_foster_care.madrid_unpaid_elderly_foster_care_deduction(
        persons
    )
    deduction = cents(result.unpaid_elderly_foster_care_deduction)
    expected = (
        0 if not persons.articles_6_7_8_income_limit_met_in else rounded_cents(total)
    )
    assert deduction == expected
    assert 0 <= deduction <= 154_650 * len(persons.fostered_persons_in)


# --------------------------------------------------------------------------- #
# W2-M-07 — arrendamiento de vivienda habitual y gastos de arrendamiento (art. 8)
# --------------------------------------------------------------------------- #


@given(
    lease=gen.madrid_primary_residence_lease_deduction_inputs(),
    expenses=gen.madrid_lease_expenses_deduction_inputs(),
)
def test_madrid_lease_and_expenses_deductions(lease, expenses):
    """W2-M-07 · arts. 8 y 8 bis de la Ley 5/2024: 30 % y 10 % con topes.

    Los dos *scope* acotan su resultado con `Money.max of $0, …` —el único suelo
    en cero que el texto legal no pide expresamente pero que ADR 003 §4.1 fija
    para toda deducción en cuota—, así que aquí se comprueba también que un
    importe satisfecho negativo (`negative_money`) no produce una deducción
    negativa. La base del art. 8 compara el alquiler con el 20 % de las dos bases
    liquidables juntas, y las dos bases entran con signo.
    """
    result = gen.madrid_housing_lease.madrid_primary_residence_lease_deduction(lease)
    tax_bases = cents(lease.general_tax_base_in) + cents(lease.savings_tax_base_in)
    rent = cents(lease.rent_amounts_paid_in)
    entitled = (
        int(lease.taxpayer_age_in) < 40
        and Fraction(rent) > Fraction(tax_bases) * Fraction(2, 10)
        and lease.articles_6_7_8_income_limit_met_in
        and lease.family_unit_income_limit_met_in
    )
    expected = 0
    if entitled:
        expected = max(
            0, min(123_720, rounded_cents(Fraction(rent) * Fraction(3, 10)))
        )
    deduction = cents(result.primary_residence_lease_deduction)
    assert deduction == expected
    assert 0 <= deduction <= 123_720

    expenses_result = gen.madrid_housing_lease.madrid_lease_expenses_deduction(
        expenses
    )
    amount = cents(expenses.lease_expenses_amount_in)
    expected = max(0, min(15_465, rounded_cents(Fraction(amount) * Fraction(1, 10))))
    assert cents(expenses_result.lease_expenses_deduction) == expected
    assert 0 <= cents(expenses_result.lease_expenses_deduction) <= 15_465


# --------------------------------------------------------------------------- #
# W2-M-08 — cuidado de ascendientes y jóvenes autónomos (arts. 7 bis y 16)
# --------------------------------------------------------------------------- #


@given(
    care=gen.madrid_ascendants_care_deduction_inputs(),
    selfemployment=gen.madrid_young_selfemployment_deduction_inputs(),
)
def test_madrid_ascendants_care_and_young_selfemployment_deductions(
    care, selfemployment
):
    """W2-M-08 · arts. 7 bis y 16 de la Ley 5/2024: 515,50 euros y 1.031 euros.

    El art. 7 bis protege el contador de ascendientes con `Integer.max of (…, 0)`
    y solo divide cuando hay más de un contribuyente con derecho, así que el
    `zero_divisor` del ticket no puede lanzar la división; el art. 16 solo admite
    la deducción con los cuatro requisitos cumplidos, que se comprueban en las
    dos polaridades.
    """
    result = (
        gen.madrid_ascendants_and_selfemployment.madrid_ascendants_care_deduction(care)
    )
    count = max(int(care.entitled_ascendants_count_in), 0)
    amount = Fraction(51_550) * count
    sharing = int(care.taxpayers_sharing_deduction_in)
    if sharing > 1:
        amount /= sharing
    deduction = cents(result.ascendants_care_deduction)
    assert deduction == max(0, rounded_cents(amount))
    assert 0 <= deduction <= 51_550 * count

    selfemployment_result = (
        gen.madrid_ascendants_and_selfemployment.madrid_young_self_employment_deduction(
            selfemployment
        )
    )
    entitled = (
        int(selfemployment.taxpayer_age_in) < 35
        and selfemployment.first_census_registration_in
        and selfemployment.activity_mainly_in_madrid_in
        and selfemployment.registered_for_one_year_in
    )
    assert cents(selfemployment_result.young_selfemployment_deduction) == (
        103_100 if entitled else 0
    )


# --------------------------------------------------------------------------- #
# Contrato de las deducciones autonómicas (ADR 003 §4.1)
# --------------------------------------------------------------------------- #


def test_regional_deductions_are_not_negative_with_out_of_domain_inputs():
    """Las diecinueve deducciones en cuota de la capa autonómica no son negativas.

    ADR 003 §4.1, «Regla de las deducciones»: toda deducción en cuota es una
    minoración y su importe nunca es negativo; si una entrada fuera de dominio
    (cantidad satisfecha o base de la deducción negativa, contador de hijos o de
    ascendientes negativo) diera un resultado negativo, la salida se acota en
    `$0`. El caso se construye a mano —sin `@given`— para que el defecto, si lo
    hay, se reporte siempre y con la lista exacta de *scope* afectados.

    Cubre W2-GA-03, W2-GA-04, W2-GA-05, W2-GA-06, W2-GA-07, W2-GA-08, W2-M-05,
    W2-M-06, W2-M-07 y W2-M-08.
    """
    negative = {
        "W2-GA-05 GaliciaChildcareDeduction": cents(
            gen.galicia_care_and_rent.galicia_childcare_deduction(
                gen.galicia_care_and_rent.GaliciaChildcareDeductionIn(
                    childcare_deduction_base_in=Money(-1_000_000),
                    children_aged_three_or_less_in=Integer(1),
                    both_parents_registered_in_social_security_in=Bool(True),
                    household_employee_registered_in_social_security_in=Bool(True),
                    tax_base_minus_personal_and_family_allowance_in=Money(0),
                    filing_mode_in=CCAA_INDIVIDUAL_FILING,
                    taxpayers_sharing_deduction_in=Integer(0),
                )
            ).childcare_deduction
        ),
        "W2-GA-05 GaliciaPrimaryResidenceRentDeduction": cents(
            gen.galicia_care_and_rent.galicia_primary_residence_rent_deduction(
                gen.galicia_care_and_rent.GaliciaPrimaryResidenceRentDeductionIn(
                    rent_deduction_base_in=Money(-1_000_000),
                    minor_children_count_in=Integer(3),
                    taxpayer_birth_date_in=date(1995, 6, 15),
                    accrual_date_in=date(2026, 12, 31),
                    lease_contract_date_in=date(2018, 6, 15),
                    deposit_or_denunciation_evidence_in=Bool(True),
                    tax_base_before_minimum_reductions_in=Money(0),
                    tenant_disability_level_in=CCAA_NO_DISABILITY,
                    filing_mode_in=CCAA_INDIVIDUAL_FILING,
                    taxpayers_sharing_deduction_in=Integer(0),
                )
            ).primary_residence_rent_deduction
        ),
        "W2-GA-06 GaliciaDisabledSeniorAssistanceDeduction": cents(
            gen.galicia_assistance.galicia_disabled_senior_assistance_deduction(
                gen.galicia_assistance.GaliciaDisabledSeniorAssistanceDeductionIn(
                    taxpayer_birth_date_in=date(1956, 6, 15),
                    accrual_date_in=date(2026, 12, 31),
                    taxpayer_disability_level_in=CCAA_DISABILITY_AT_LEAST_65,
                    requires_assistance_or_reduced_mobility_in=Bool(True),
                    third_party_assistance_deduction_base_in=Money(-1_000_000),
                    tax_base_minus_personal_and_family_allowance_in=Money(0),
                    filing_mode_in=CCAA_INDIVIDUAL_FILING,
                    public_or_concerted_residence_user_in=Bool(False),
                )
            ).disabled_senior_assistance_deduction
        ),
        "W2-GA-06 GaliciaHighSpeedInternetDeduction": cents(
            gen.galicia_assistance.galicia_high_speed_internet_deduction(
                gen.galicia_assistance.GaliciaHighSpeedInternetDeductionIn(
                    internet_deduction_base_in=Money(-1_000_000),
                    contract_subscribed_in_period_in=Bool(True),
                    line_for_sole_household_use_in=Bool(True),
                    provider_change_or_previous_lines_in=Bool(False),
                )
            ).high_speed_internet_deduction
        ),
        "W2-GA-07 GaliciaNewCompanyInvestmentDeduction": cents(
            gen.galicia_new_company.galicia_new_company_investment_deduction(
                gen.galicia_new_company.GaliciaNewCompanyInvestmentDeductionIn(
                    investment_deduction_base_in=Money(-1_000_000),
                    participation_and_entity_requirements_met_in=Bool(True),
                    innovative_technology_or_university_entity_in=Bool(False),
                )
            ).new_company_investment_deduction
        ),
        "W2-GA-07 GaliciaNewCompanyFinancingDeduction": cents(
            gen.galicia_new_company.galicia_new_company_financing_deduction(
                gen.galicia_new_company.GaliciaNewCompanyFinancingDeductionIn(
                    investment_deduction_base_in=Money(-1_000_000),
                    loaned_or_guaranteed_deduction_base_in=Money(-1_000_000),
                    participation_and_entity_requirements_met_in=Bool(True),
                    innovative_technology_or_university_entity_in=Bool(False),
                )
            ).new_company_financing_deduction
        ),
        "W2-GA-08 GaliciaExpansionMarketInvestmentDeduction": cents(
            gen.galicia_market_and_project.galicia_expansion_market_investment_deduction(
                gen.galicia_market_and_project.GaliciaExpansionMarketInvestmentDeductionIn(
                    investment_deduction_base_in=Money(-1_000_000),
                    requirements_met_in=Bool(True),
                )
            ).expansion_market_investment_deduction
        ),
        "W2-GA-08 GaliciaSpecialInterestProjectInvestmentDeduction": cents(
            gen.galicia_market_and_project.galicia_special_interest_project_investment_deduction(
                gen.galicia_market_and_project.GaliciaSpecialInterestProjectInvestmentDeductionIn(
                    investment_deduction_base_in=Money(-1_000_000),
                    requirements_met_in=Bool(True),
                )
            ).special_interest_project_investment_deduction
        ),
        "W2-M-05 MadridBirthOrAdoptionDeduction (contador)": cents(
            gen.madrid_birth_and_adoption.madrid_birth_or_adoption_deduction(
                gen.madrid_birth_and_adoption.MadridBirthOrAdoptionDeductionIn(
                    children_count_in=Integer(-2),
                    multiple_birth_or_adoption_in=Bool(False),
                    first_period_in=Bool(True),
                    lives_with_both_parents_in=Bool(True),
                    filing_mode_in=CCAA_INDIVIDUAL_FILING,
                    taxpayers_sharing_deduction_in=Integer(0),
                    article_4_income_limit_met_in=Bool(True),
                    family_unit_income_limit_met_in=Bool(True),
                )
            ).birth_or_adoption_deduction
        ),
        "W2-M-05 MadridInternationalAdoptionDeduction (contador)": cents(
            gen.madrid_birth_and_adoption.madrid_international_adoption_deduction(
                gen.madrid_birth_and_adoption.MadridInternationalAdoptionDeductionIn(
                    adopted_children_count_in=Integer(-2),
                    lives_with_both_adoptive_parents_in=Bool(True),
                    filing_mode_in=CCAA_INDIVIDUAL_FILING,
                    taxpayers_sharing_deduction_in=Integer(0),
                )
            ).international_adoption_deduction
        ),
        "W2-M-07 MadridPrimaryResidenceLeaseDeduction": cents(
            gen.madrid_housing_lease.madrid_primary_residence_lease_deduction(
                gen.madrid_housing_lease.MadridPrimaryResidenceLeaseDeductionIn(
                    taxpayer_age_in=Integer(30),
                    rent_amounts_paid_in=Money(-1_000_000),
                    general_tax_base_in=Money(-3_000_000),
                    savings_tax_base_in=Money(-3_000_000),
                    articles_6_7_8_income_limit_met_in=Bool(True),
                    family_unit_income_limit_met_in=Bool(True),
                )
            ).primary_residence_lease_deduction
        ),
        "W2-M-07 MadridLeaseExpensesDeduction": cents(
            gen.madrid_housing_lease.madrid_lease_expenses_deduction(
                gen.madrid_housing_lease.MadridLeaseExpensesDeductionIn(
                    lease_expenses_amount_in=Money(-1_000_000)
                )
            ).lease_expenses_deduction
        ),
    }

    out_of_domain_counters = {
        "W2-GA-03 GaliciaBirthOrAdoptionDeduction (períodos)": cents(
            gen.galicia_birth_deduction.galicia_birth_or_adoption_deduction(
                gen.galicia_birth_deduction.GaliciaBirthOrAdoptionDeductionIn(
                    periods_since_birth_or_adoption_in=Integer(-3),
                    multiple_birth_in=Bool(False),
                    child_position_among_qualifying_children_in=Integer(-1),
                    tax_base_minus_personal_and_family_allowance_in=Money(0),
                    municipality_population_in=Integer(4_000),
                    municipality_from_merger_or_incorporation_in=Bool(False),
                    taxpayers_sharing_deduction_in=Integer(-2),
                    child_disability_level_in=CCAA_NO_DISABILITY,
                )
            ).birth_or_adoption_deduction
        ),
        "W2-GA-04 GaliciaChildrenFamilyDeduction": cents(
            gen.galicia_family_deductions.galicia_children_family_deduction(
                gen.galicia_family_deductions.GaliciaChildrenFamilyDeductionIn(
                    descendants_generating_allowance_in=Integer(2),
                    large_family_title_in=Bool(True),
                    large_family_special_category_in=Bool(False),
                    qualifying_children_count_in=Integer(-3),
                    taxpayer_or_descendant_disability_at_least_65_in=Bool(False),
                    taxpayers_sharing_deduction_in=Integer(-2),
                )
            ).large_family_deduction
        ),
        "W2-GA-04 GaliciaFosterCareDeduction": cents(
            gen.galicia_family_deductions.galicia_foster_care_deduction(
                gen.galicia_family_deductions.GaliciaFosterCareDeductionIn(
                    fostered_minors_count_in=Integer(2),
                    preadoptive_fostered_minors_adopted_in_period_in=Integer(-3),
                    taxpayers_sharing_deduction_in=Integer(-2),
                )
            ).foster_care_deduction
        ),
        "W2-M-06 MadridFamilyFosterCareDeduction (días)": cents(
            gen.madrid_foster_care.madrid_family_foster_care_deduction(
                gen.madrid_foster_care.MadridFamilyFosterCareDeductionIn(
                    fostered_minors_in=Array(
                        [
                            gen.madrid_foster_care.MadridFosteredMinor(
                                foster_care_days=Integer(-5),
                                adopted_during_period=Bool(False),
                                taxpayers_sharing_deduction=Integer(-2),
                            )
                        ]
                    ),
                    articles_6_7_8_income_limit_met_in=Bool(True),
                )
            ).family_foster_care_deduction
        ),
        "W2-M-06 MadridUnpaidElderlyFosterCareDeduction (días)": cents(
            gen.madrid_foster_care.madrid_unpaid_elderly_foster_care_deduction(
                gen.madrid_foster_care.MadridUnpaidElderlyFosterCareDeductionIn(
                    fostered_persons_in=Array(
                        [
                            gen.madrid_foster_care.MadridFosteredPerson(
                                age=Integer(70),
                                disability_level=CCAA_NO_DISABILITY,
                                foster_care_days=Integer(-5),
                                received_regional_grants=Bool(False),
                                relationship_degree=Integer(2),
                                taxpayers_sharing_deduction=Integer(-2),
                            )
                        ]
                    ),
                    articles_6_7_8_income_limit_met_in=Bool(True),
                )
            ).unpaid_elderly_foster_care_deduction
        ),
        "W2-M-08 MadridAscendantsCareDeduction": cents(
            gen.madrid_ascendants_and_selfemployment.madrid_ascendants_care_deduction(
                gen.madrid_ascendants_and_selfemployment.MadridAscendantsCareDeductionIn(
                    entitled_ascendants_count_in=Integer(-2),
                    taxpayers_sharing_deduction_in=Integer(3),
                )
            ).ascendants_care_deduction
        ),
    }

    negative_deductions = {
        name: value for name, value in negative.items() if value < 0
    }
    assert not negative_deductions, (
        "ADR 003 §4.1: una deducción en cuota no puede ser negativa; importes "
        f"negativos con la base monetaria fuera de dominio: {negative_deductions}"
    )
    negative_counters = {
        name: value for name, value in out_of_domain_counters.items() if value < 0
    }
    assert not negative_counters, (
        "un contador fuera de dominio no puede producir una deducción negativa; "
        f"importes negativos: {negative_counters}"
    )
