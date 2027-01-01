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

Paralelismo: `-n auto` de `pytest-xdist` reparte los 57 tests entre los núcleos y
NO toca ni los invariantes ni el número de ejemplos de cada test, así que un
fallo sigue siendo reproducible en serie con el mismo perfil. En los worktrees de
los agentes se usa siempre `QUOD_FUZZ_PROFILE=fast` y `-n auto`; el perfil
`default` (18 min) es solo para el cierre de la Wave Gate, nunca para iterar.

Tiempos medidos en el portátil de desarrollo (6 núcleos). Las tres primeras
cifras son de los 22 tests de la Oleada 1, que es con los que se midió el cierre
de la Wave Gate 3; las dos últimas son la tanda completa:

- `fast`, 200 ejemplos por test: 23 s en serie y 9 s con `-n auto` (la pared del
  `nix develop` añade ~2 s a cada ejecución de las dos).
- `ci`, 4.000 por test: 7 min 02 s en serie y 3 min 19 s con `-n auto` en los 6
  núcleos del portátil, que es lo que corre el paso de fuzzing de
  `.github/workflows/ci.yml` (`-n auto` sobre los 4 núcleos de `ubuntu-latest`).
- `default`, 10.000 por test: 18 min 00 s en serie con los 22 tests de la Oleada
  1. No se lanza en paralelo en la Wave Gate: el objetivo es dejar el
  contraejemplo encogido en `_target/hypothesis-examples/`.
- `fast` con los 39 tests (Oleadas 1 y 2): 15-21 s con `-n auto`; el coste de la
  Oleada 2 lo dominan los dos tests de la cuota íntegra autonómica.
- `fast` con los 57 tests (Oleadas 1, 2 y 2A): 16,84 s con `-n auto`, y los 18
  tests nuevos solos 6,16 s: las deducciones en cuota de la Oleada 2A son un
  producto y un tope, no la escala autonómica.

Los tests más lentos son el del mínimo personal y familiar y el del prorrateo
por persona (66 s y 61 s en el perfil `ci`), seguidos de las dos identidades del
Modelo 100 (53 s y 51 s): cada uno invoca varios `scope` que encadenan subscopes.
Con `-n auto` el cuello de botella deja de ser el reloj y pasa a ser el test más
lento de la tanda.

Los 35 tests de las Oleadas 2 y 2A fuzzean los 33 módulos implementados de
`ccaa_2026` —Galicia W2-GA-01..15 y Madrid W2-M-01..18, ver los mapas de cobertura
de las secciones «Oleada 2» y «Oleada 2A» de este fichero— con entradas válidas
del runtime de Catala: `Money` con signo, `Integer` fuera de dominio, `Bool`,
`Date` en el aniversario del devengo, `Option`, `Array` de 0 a 3 elementos y las
enumeraciones con `Unit` del paquete autonómico (`FilingMode`, `DisabilityLevel`,
`MadridLargeFamilyCategory`), que son clases distintas de las de `lirpf_2026`.
Ningún test captura `Conflict`, `DivisionByZero` ni `NoValue`: cualquiera de los
tres hace fallar el test con su contraejemplo.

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

Fallos que documentó la integración de la Oleada 2 (ADR 003 §4.1) y que ya están
corregidos: los tests de la capa autonómica que exigían el suelo en cero de las
deducciones y el del mínimo del ahorro no negativo fallaban contra el código de
entonces, a propósito y sin `xfail` ni invariantes rebajados. Las correcciones
entraron sin tocar este fichero, que es lo que se pedía:

- `test_galicia_minimum_allocation_...` y `test_madrid_gross_tax_...`: el mínimo
  del art. 56.2 que pasa a la base del ahorro podía salir negativo con base del
  ahorro negativa (faltaba `Money.max of $0, …`).
- `test_galicia_childcare_and_rent_deductions`, `..._assistance_and_internet_...`,
  `..._company_and_market_...` y `test_madrid_birth_and_adoption_deductions`: la
  deducción podía salir negativa con la base monetaria o el contador de hijos
  negativos (faltaba acotar la salida en `$0`).
- `test_regional_deductions_are_not_negative_with_out_of_domain_inputs` enumera
  los diez *scope* que estaban afectados con su importe.

Los 18 tests de la Oleada 2A (W2-GA-09..15 y W2-M-09..18) cierran la capa
autonómica y también están en verde: cubren los 17 módulos que faltaban con un
test por módulo, con las cuatro fronteras de cada umbral construidas a mano en
`strategies.py` (`_boundaries`) y con la invariante del ADR 004 §9 al final del
fichero. Los totales del perfil `fast` son 57 tests: 39 de las Oleadas 1 y 2 más
los 18 nuevos.

Los tests marcados `xfail(strict=False)` reproducen fallos ya conocidos del
código actual —hoy no hay ninguno—; cada uno cita el precepto y el contraejemplo
mínimo que da Hypothesis. Fuera de ellos, un `xfail` que pase a `XPASS` es una
corrección que hay que desmarcar.
"""

from __future__ import annotations

import datetime as dt
import os
from fractions import Fraction

import pytest

import _bridge
import shard_selection

# Un shard que no incluye `lirpf` ni `ccaa` (por ejemplo `isd`) no tiene por qué
# arrastrar el artefacto de las dos capas históricas: el módulo se salta antes de
# mirarlo, igual que `test_isd_invariants.py` se salta cuando la ejecución no
# pide `isd`. La deselección de `conftest.py` llega después de importar los
# módulos, así que el requisito se evalúa aquí y por shard.
if not (shard_selection.includes("lirpf") or shard_selection.includes("ccaa")):
    pytest.skip(
        f"`{shard_selection.SHARD_ENV}={shard_selection.requested()}` no incluye "
        "`lirpf` ni `ccaa`: sus propiedades no se ejecutan en esta selección.",
        allow_module_level=True,
    )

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
# Bases imponibles (arts. 48 y 49)
# --------------------------------------------------------------------------- #


@given(gen.savings_tax_base_inputs())
def test_savings_tax_base_conserves_losses_and_never_goes_negative(inputs):
    """Art. 49.1 y 49.2 (ADR 087): conservación de pérdidas y base no negativa.

    Las pérdidas iniciales de cada letra (saldo negativo del período más lo
    pendiente de ejercicios anteriores) se reparten entre lo compensado y lo
    arrastrado a los cuatro años siguientes: ninguna se pierde ni se compensa
    dos veces. Lo compensado es lo que consume de los saldos positivos del
    período, así que, en céntimos exactos,

        base + pérdidas iniciales = saldos positivos del período + pendientes

    además de `0 <= base <= saldos positivos del período` y de que cada letra no
    arrastra más de lo que tenía. El límite conjunto del 25 por ciento y el orden
    de compensación que lo reparten entre período y pendientes quedan fijados en
    los tests Catala del módulo (ADR 087), no aquí.
    """
    result = gen.tax_bases_integration.savings_tax_base(inputs)

    movable_period = cents(inputs.net_movable_capital_income_in) - cents(
        inputs.excess_related_party_income_in
    )
    savings_period = cents(inputs.savings_capital_gain_or_loss_in)
    pending_movable = cents(
        inputs.pending_movable_capital_income_loss_from_prior_years_in
    )
    pending_savings = cents(inputs.pending_savings_capital_loss_from_prior_years_in)

    positive_period = max(0, movable_period) + max(0, savings_period)
    losses_movable = max(0, -movable_period) + pending_movable
    losses_savings = max(0, -savings_period) + pending_savings

    base = cents(result.savings_tax_base)
    carried_movable = cents(result.pending_movable_capital_income_loss_carried_forward)
    carried_savings = cents(result.pending_savings_capital_loss_carried_forward)

    assert base >= 0
    assert base <= positive_period
    assert carried_movable >= 0 and carried_savings >= 0
    # Cada letra arrastra a lo sumo lo que tenía al empezar el período.
    assert carried_movable <= losses_movable
    assert carried_savings <= losses_savings
    # Conservación: pérdidas iniciales = compensadas (saldos positivos
    # consumidos) + pendientes arrastradas.
    assert base + losses_movable + losses_savings == (
        positive_period + carried_movable + carried_savings
    )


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


@given(gen.primary_residence_transitional_deduction_inputs())
def test_transitional_home_deduction_base_respects_the_patrimonial_limit(inputs):
    """DT 18.ª.2 y art. 70.1 a 31-12-2012 (ADR 085): la base respeta los dos topes.

    Con los tres datos patrimoniales presentes, la base coincide exactamente con
    `min(base sin comprobación; max(0; aumento) + intereses y gastos de
    financiación)`; con cualquiera de ellos ausente, con la base sin
    comprobación (`min(cantidades; base máxima anual)`), que es el contrato de
    «sin dato no cambia el importe y el llamador avisa». Todas las operaciones
    son sumas, restas y `min`/`max` sobre céntimos, exactas en `money`, de modo
    que la igualdad se afirma al céntimo. El aumento puede ser negativo
    (patrimonio que disminuye): se acota en $0 antes de sumar los intereses,
    que no entran en la comprobación.
    """
    result = gen.state_deductions.primary_residence_transitional_deduction(inputs)

    amounts = cents(inputs.amounts_paid_in_the_period_in)
    maximum = cents(inputs.maximum_annual_deduction_base_in)
    base_before = min(amounts, maximum)
    start = inputs.patrimony_at_period_start_in.value
    end = inputs.patrimony_at_period_end_in.value
    interest = inputs.interest_and_financing_expenses_in.value
    if start is not None and end is not None and interest is not None:
        limited = max(0, cents(end) - cents(start)) + max(0, cents(interest))
        expected = min(base_before, limited)
    else:
        expected = base_before
    base = cents(result.primary_residence_transitional_deduction_base)
    assert base == expected
    assert 0 <= base <= base_before
    # La deducción es la base por el tipo (o $0 cuando falta algún requisito de
    # la DT 18.ª.1), nunca negativa (ADR 003 §4.1).
    assert cents(result.primary_residence_transitional_deduction) >= 0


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
def test_modelo100_negative_additional_state_deductions_do_not_raise_the_liability(inputs):
    """DA 50.ª.6 y DA 58.ª.5 · arts. 67.2 y 79: una deducción en cuota negativa no sube la cuota.

    Los dos sumandos de las deducciones adicionales son deducciones en cuota y su importe nunca
    es negativo (ADR 003 §4.1), así que cada uno se acota en `$0` por separado y un importe
    negativo fuera de dominio —la cantidad satisfecha no puede serlo— no minora al otro. Sin el
    acotado, −500,00 € de la DA 50.ª y 300,00 € de la DA 58.ª sobre una cuota líquida del art. 67
    de 1.000,00 € dan 1.200,00 € en lugar de 700,00 €, y la cuota líquida estatal llega a superar
    la cuota íntegra. La estrategia del Modelo 100 sortea las dos adicionales no negativas, así
    que el caso fuera de dominio se construye reescribiendo esas dos entradas.
    """
    # Los dos sumandos negativos: no hay deducción adicional que practicar y la cuota no se mueve.
    both_negative = rebuild(
        inputs,
        energy_efficiency_housing_deduction_in=Money(-50_000),
        electric_vehicle_and_charging_point_deduction_in=Money(-50_000),
    )
    result = gen.modelo100.modelo100_state_return(both_negative)
    assert cents(result.state_net_tax_liability) == cents(
        result.state_net_tax_liability_art_67
    )

    # Uno negativo y el otro positivo: resta solo el positivo, sin que el negativo lo reduzca.
    mixed = rebuild(
        inputs,
        energy_efficiency_housing_deduction_in=Money(-50_000),
        electric_vehicle_and_charging_point_deduction_in=Money(30_000),
    )
    mixed_result = gen.modelo100.modelo100_state_return(mixed)
    art_67 = cents(mixed_result.state_net_tax_liability_art_67)
    assert art_67 - cents(mixed_result.state_net_tax_liability) == min(art_67, 30_000)
    assert 0 <= cents(mixed_result.state_net_tax_liability) <= cents(
        mixed_result.state_gross_tax
    )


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


# --------------------------------------------------------------------------- #
# Oleada 2A — cierre de la capa autonómica: Galicia (W2-GA-09..15) y
# Madrid (W2-M-09..18)
#
# Los diecisiete tickets de la tanda cierran la capa autonómica: las deducciones
# que faltaban de Galicia, las deducciones de Madrid de los arts. 8 ter a 17 bis,
# los límites de renta del art. 18 y las dos liquidaciones autonómicas del art. 77
# LIRPF. Cada test calcula el importe esperado a mano desde las entradas —nunca
# desde la salida— y comprueba, además del valor exacto, las tres invariantes que
# el Gate exige a todos ellos:
#
# - Importe no negativo (ADR 003 §4.1): toda deducción en cuota es una minoración.
# - Tope legal del *scope* respetado, con las fronteras de `_boundaries` en
#   `strategies.py` y los contadores sorteados en su umbral exacto.
# - Cero `Conflict`, cero `DivisionByZero` y cero `NoValue`: ningún test los
#   captura, así que cualquiera de los tres hace fallar el test con su
#   contraejemplo encogido.
#
# La última sección es la invariante del ADR 004 §9: la mitad del art. 68 que
# practican las tres capas con el mismo agregado.
#
# Mapa de cobertura ticket -> módulo -> test (los nombres de módulo son los de
# `src/ccaa/2026/{galicia,madrid}/<snake_case>.catala_en.md`):
#
# | Ticket    | Módulo                               | Test                                |
# | :-------- | :----------------------------------- | :---------------------------------- |
# | W2-GA-09  | Galicia_donations_and_agrarian_*     | test_galicia_donations_and_*        |
# | W2-GA-10  | Galicia_energy_deductions            | test_galicia_energy_deductions      |
# | W2-GA-11  | Galicia_heritage_and_village_*       | test_galicia_heritage_and_*         |
# | W2-GA-12  | Galicia_empty_dwelling_deductions    | test_galicia_empty_dwelling_*       |
# | W2-GA-13  | Galicia_subsidy_deductions           | test_galicia_subsidy_deductions     |
# | W2-GA-14  | Galicia_school_materials_deduction   | test_galicia_school_materials_*     |
# | W2-GA-15  | Galicia_tax_liability                | test_galicia_tax_liability          |
# | W2-M-09   | Madrid_vacant_and_depopulation_*     | test_madrid_vacant_and_depo_*       |
# | W2-M-10   | Madrid_deferred_housing_deductions   | test_madrid_deferred_housing_*      |
# | W2-M-11   | Madrid_education_deductions          | test_madrid_education_deductions    |
# | W2-M-12   | Madrid_mortgage_interest_deductions  | test_madrid_mortgage_interest_*     |
# | W2-M-13   | Madrid_studies_deductions            | test_madrid_studies_deductions      |
# | W2-M-14   | Madrid_large_family_deductions       | test_madrid_large_family_*          |
# | W2-M-15   | Madrid_investment_deductions         | test_madrid_investment_deductions   |
# | W2-M-16   | Madrid_donations_deduction           | test_madrid_donations_deduction     |
# | W2-M-17   | Madrid_deduction_limits              | test_madrid_deductions_income_*     |
# | W2-M-18   | Madrid_regional_settlement           | test_madrid_regional_settlement     |
# | ADR §9    | State_deductions + las dos cuotas    | test_adr_004_9_article_68_halves_*  |
# --------------------------------------------------------------------------- #

MADRID_LARGE_FAMILY_GENERAL = gen.MADRID_LARGE_FAMILY_GENERAL


def half_of(value: int) -> Fraction:
    """La mitad legal de un importe en céntimos, sin redondear (art. 77.1.a).

    La ley manda restar «el 50 por ciento del importe total de las deducciones»: con
    un agregado impar la mitad es medio céntimo, y cada capa la redondea con el
    convenio de su spec congelada (ADR 004 §9).
    """
    return Fraction(value, 2)


# --------------------------------------------------------------------------- #
# W2-GA-09 — donaciones para investigación e inversión agraria (arts. 5.Doce y 5.Quince)
# --------------------------------------------------------------------------- #


@given(
    donations=gen.galicia_research_donations_deduction_inputs(),
    agrarian=gen.galicia_agrarian_company_investment_deduction_inputs(),
)
def test_galicia_donations_and_agrarian_deductions(donations, agrarian):
    """W2-GA-09 · arts. 5.Doce.1 y 5.Quince.1 del Decreto Legislativo 1/2011.

    El art. 5.Doce es el 25 % de los donativos con el tope del 10 % de la cuota íntegra
    autonómica: dos importes que la ley nombra por separado y cuyo menor se aplica (notas
    1 y 2 del módulo), así que la cuota entra con signo para ejercitar el suelo en cero.
    El art. 5.Quince es el 20 % de la inversión con el límite conjunto de 20.000 euros,
    condicionado a los requisitos de las letras a) a c) del número 2.
    """
    result = gen.galicia_donations_and_agrarian.galicia_research_donations_deduction(
        donations
    )
    base = Fraction(cents(donations.donation_deduction_base_in))
    quota = Fraction(cents(donations.regional_gross_tax_in))
    limit = rounded_cents(quota * Fraction(10, 100))
    expected = min(rounded_cents(base * Fraction(25, 100)), limit)
    deduction = cents(result.research_donations_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    # El tope del 10 % de la cuota acota el importe por arriba (art. 5.Doce.1).
    assert deduction <= max(0, limit)

    agrarian_result = (
        gen.galicia_donations_and_agrarian.galicia_agrarian_company_investment_deduction(
            agrarian
        )
    )
    base = Fraction(cents(agrarian.investment_deduction_base_in))
    expected = 0
    if agrarian.requirements_met_in:
        expected = min(2_000_000, rounded_cents(base * Fraction(20, 100)))
    deduction = cents(agrarian_result.agrarian_company_investment_deduction)
    assert deduction == max(0, expected)
    assert 0 <= deduction <= 2_000_000


# --------------------------------------------------------------------------- #
# W2-GA-10 — climatización renovable y eficiencia energética (arts. 5.Trece y 5.Dieciocho)
# --------------------------------------------------------------------------- #


@given(
    climatization=gen.galicia_renewable_climatization_deduction_inputs(),
    efficiency=gen.galicia_energy_efficiency_works_deduction_inputs(),
)
def test_galicia_energy_deductions(climatization, efficiency):
    """W2-GA-10 · arts. 5.Trece y 5.Dieciocho del Decreto Legislativo 1/2011.

    El art. 5.Trece es el 5 % de la instalación por la cuota de participación en la
    comunidad, con el tope de 280 euros por sujeto pasivo aplicado al importe ya
    prorrateado (nota 2). El art. 5.Dieciocho suma dos importes con redondeo propio: el
    15 % de la base acotada en 9.000 euros y los honorarios y tasas con el límite único de
    150 euros prorrateado por la cuota de titularidad (notas 4 a 6).
    """
    # La cuota de titularidad es un porcentaje: el módulo la acota en [0, 1] para que un dato
    # fuera de dominio no eleve la deducción por encima de su tope (ADR 003 §4.4).
    share = min(max(Fraction(climatization.ownership_share_in), Fraction(0)), Fraction(1))
    base = Fraction(cents(climatization.installation_deduction_base_in))
    expected = 0
    if climatization.requirements_met_in:
        expected = rounded_cents(min(Fraction(28_000), base * Fraction(5, 100) * share))
    result = gen.galicia_energy.galicia_renewable_climatization_deduction(climatization)
    deduction = cents(result.renewable_climatization_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    # Art. 5.Trece.1: «con un límite de 280 euros por sujeto pasivo».
    assert deduction <= 28_000

    share = min(max(Fraction(efficiency.ownership_share_in), Fraction(0)), Fraction(1))
    works = Fraction(cents(efficiency.works_deduction_base_in))
    fees = Fraction(cents(efficiency.certificate_fees_and_rates_in))
    works_part = rounded_cents(
        Fraction(max(0, min(cents(efficiency.works_deduction_base_in), 900_000)))
        * Fraction(15, 100)
    )
    fees_part = rounded_cents(max(Fraction(0), min(Fraction(15_000), fees) * share))
    expected = 0
    if efficiency.requirements_met_in:
        expected = works_part + fees_part
    result = gen.galicia_energy.galicia_energy_efficiency_works_deduction(efficiency)
    deduction = cents(result.energy_efficiency_works_deduction)
    assert deduction == expected
    assert deduction >= 0
    # Art. 5.Dieciocho.1: el 15 % de 9.000 euros más los 150 de honorarios y tasas.
    assert deduction <= 135_000 + 15_000


# --------------------------------------------------------------------------- #
# W2-GA-11 — centros históricos y aldeas modelo (arts. 5.Catorce y 5.Veinte)
# --------------------------------------------------------------------------- #


@given(
    heritage=gen.galicia_historic_centre_rehabilitation_deduction_inputs(),
    village=gen.galicia_model_village_housing_deduction_inputs(),
)
def test_galicia_heritage_and_village_deductions(heritage, village):
    """W2-GA-11 · arts. 5.Catorce y 5.Veinte del Decreto Legislativo 1/2011.

    Las dos son el 15 % de una base, pero acotan cosas distintas: el art. 5.Catorce el
    importe de la deducción —«con un límite de 9.000 euros»— y el art. 5.Veinte la base
    —9.000 euros si la vivienda es la habitual y 4.500 en otro caso— (notas 1 y 2).
    """
    base = Fraction(cents(heritage.rehabilitation_deduction_base_in))
    expected = 0
    if heritage.requirements_met_in:
        expected = min(900_000, rounded_cents(base * Fraction(15, 100)))
    result = (
        gen.galicia_heritage_and_village.galicia_historic_centre_rehabilitation_deduction(
            heritage
        )
    )
    deduction = cents(result.historic_centre_rehabilitation_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    assert deduction <= 900_000

    base = cents(village.acquisition_deduction_base_in)
    maximum_base = 900_000 if village.housing_is_habitual_residence_in else 450_000
    expected = 0
    if village.requirements_met_in:
        expected = rounded_cents(
            Fraction(min(base, maximum_base)) * Fraction(15, 100)
        )
    result = gen.galicia_heritage_and_village.galicia_model_village_housing_deduction(
        village
    )
    deduction = cents(result.model_village_housing_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    # Art. 5.Veinte.1: 15 % de 9.000 euros como máximo.
    assert deduction <= 135_000


# --------------------------------------------------------------------------- #
# W2-GA-12 — viviendas vacías (arts. 5.Veintidós y 5.Veintitrés)
# --------------------------------------------------------------------------- #


@given(
    refurbishment=gen.galicia_empty_dwelling_refurbishment_deduction_inputs(),
    lease=gen.galicia_empty_dwelling_lease_deduction_inputs(),
)
def test_galicia_empty_dwelling_deductions(refurbishment, lease):
    """W2-GA-12 · arts. 5.Veintidós y 5.Veintitrés del Decreto Legislativo 1/2011.

    El art. 5.Veintidós devuelve el 15 % de la adecuación con la base máxima anual de
    3.000 euros —6.000 si conviven dos o tres viviendas— y el art. 5.Veintitrés entrega
    500 euros por vivienda. Las dos prohiben que la deducción deje negativa la cuota
    íntegra autonómica, así que el importe se acota también por la cuota de referencia y
    se mantiene no negativo (ADR 003 §4.1).
    """
    dwellings = int(refurbishment.dwellings_leased_in_period_in)
    maximum_base = 600_000 if dwellings >= 2 else 300_000 if dwellings == 1 else 0
    base = cents(refurbishment.works_deduction_base_in)
    quota = cents(refurbishment.regional_gross_tax_in)
    expected = 0
    if refurbishment.requirements_met_in:
        expected = min(
            rounded_cents(Fraction(min(base, maximum_base)) * Fraction(15, 100)), quota
        )
    result = (
        gen.galicia_empty_dwelling.galicia_empty_dwelling_refurbishment_deduction(
            refurbishment
        )
    )
    deduction = cents(result.empty_dwelling_refurbishment_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    # Art. 5.Veintidós.5: el 15 % de la base máxima anual de 6.000 euros.
    assert deduction <= 90_000

    count = max(int(lease.vacant_dwellings_leased_in), 0)
    # La cuota de titularidad se acota en [0, 1] en el módulo (ADR 003 §4.4).
    share = min(max(Fraction(lease.ownership_share_in), Fraction(0)), Fraction(1))
    quota = cents(lease.regional_gross_tax_in)
    expected = 0
    if lease.requirements_met_in and cents(lease.monthly_rent_in) <= 70_000:
        expected = min(
            rounded_cents(Fraction(50_000 * count) * max(Fraction(0), share)), quota
        )
    result = gen.galicia_empty_dwelling.galicia_empty_dwelling_lease_deduction(lease)
    deduction = cents(result.empty_dwelling_lease_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    # Art. 5.Veintitrés.1: 500 euros por vivienda y «un máximo de tres viviendas».
    assert deduction <= 50_000 * count
    if count <= 3 and Fraction(0) <= share <= 1:
        assert deduction <= 150_000
    # «La deducción no podrá dejar negativa la cuota íntegra autonómica».
    assert deduction <= max(0, quota)


# --------------------------------------------------------------------------- #
# W2-GA-13 — subvenciones y ayudas (arts. 5.dieciséis, 5.diecisiete y 5.diecinueve)
# --------------------------------------------------------------------------- #


@given(
    fire=gen.galicia_forest_fire_subsidy_deduction_inputs(),
    als=gen.galicia_als_subsidy_deduction_inputs(),
    thalidomide=gen.galicia_thalidomide_aid_deduction_inputs(),
)
def test_galicia_subsidy_deductions(fire, als, thalidomide):
    """W2-GA-13 · arts. 5.dieciséis, 5.diecisiete y 5.diecinueve del Decreto Legislativo 1/2011.

    Las tres deducciones —incendios forestales, ELA y talidomida— comparten forma: el tipo
    medio autonómico aplicado a la subvención recibida, sin derecho a nada cuando no hay
    tipo medio (`Absent` del `optional of decimal`) y con el suelo en cero de ADR 003 §4.1
    sobre el producto.
    """
    scopes = (
        (
            gen.galicia_subsidy.galicia_forest_fire_subsidy_deduction,
            fire,
            "forest_fire_subsidy_deduction",
        ),
        (
            gen.galicia_subsidy.galicia_als_subsidy_deduction,
            als,
            "als_subsidy_deduction",
        ),
        (
            gen.galicia_subsidy.galicia_thalidomide_aid_deduction,
            thalidomide,
            "thalidomide_aid_deduction",
        ),
    )
    for scope, inputs, field in scopes:
        rate = inputs.regional_general_average_tax_rate_in.value
        expected = 0
        if rate is not None:
            expected = rounded_cents(
                Fraction(cents(inputs.subsidy_deduction_base_in)) * Fraction(rate)
            )
        deduction = cents(getattr(scope(inputs), field))
        assert deduction == max(0, expected)
        assert deduction >= 0
        if rate is None:
            assert deduction == 0


# --------------------------------------------------------------------------- #
# W2-GA-14 — material escolar y becas (art. 5.Veinticinco)
# --------------------------------------------------------------------------- #


@given(gen.galicia_school_materials_deduction_inputs())
def test_galicia_school_materials_deduction(inputs):
    """W2-GA-14 · art. 5.Veinticinco del Decreto Legislativo 1/2011.

    El 15 % del gasto deducible de cada descendiente —el tope de 105 euros y la exclusión
    de la beca son por descendiente, ADR 004 §8— sumado después de acotar cada importe, y
    todo el *scope* sin derecho cuando la renta per cápita pasa de 30.000 euros. El
    divisor `computable_family_members` es el `zero_divisor` del ticket y el módulo lo
    protege con `Decimal.max of (…, 1.0)`.
    """
    divisor = max(Fraction(inputs.computable_family_members_in), Fraction(1))
    per_capita = Fraction(cents(inputs.family_income_in), 100) / divisor
    expected = 0
    if per_capita <= Fraction(30_000):
        expected = sum(
            (
                max(
                    0,
                    min(
                        10_500,
                        rounded_cents(
                            Fraction(cents(descendant.deductible_expense))
                            * Fraction(15, 100)
                        ),
                    ),
                )
                for descendant in inputs.descendants_in
                if not descendant.public_scholarship_for_same_school_year
            ),
            0,
        )
    result = gen.galicia_school_materials.galicia_school_materials_deduction(inputs)
    deduction = cents(result.school_materials_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    # Art. 5.Veinticinco: 105 euros por descendiente es el techo de todo el *scope*.
    assert deduction <= 10_500 * len(inputs.descendants_in)


# --------------------------------------------------------------------------- #
# W2-GA-15 — liquidación autonómica de Galicia (art. 77 LIRPF)
# --------------------------------------------------------------------------- #


@given(gen.galicia_tax_liability_inputs())
def test_galicia_tax_liability(inputs):
    """W2-GA-15 · arts. 73, 77 y 79 LIRPF y art. 4 del Decreto Legislativo 1/2011.

    La cuota líquida autonómica es la cuota íntegra del art. 73 menos la mitad del agregado
    del art. 68 —con un solo redondeo al céntimo, ADR 004 §9— y las deducciones autonómicas
    de la Comunidad, y nunca negativa (art. 77.2). El ajuste del mínimo autonómico es una
    minoración de la cuota estatal, no una deducción: conserva el signo de la diferencia.
    """
    result = gen.galicia_tax_liability.galicia_tax_liability(inputs)
    general = cents(result.regional_general_gross_tax)
    savings = cents(result.regional_savings_gross_tax)
    # Art. 73: las dos cuotas son las del *scope* de escala del W2-GA-01 con las mismas bases.
    scale = gen.galicia_scale.galicia_gross_tax(
        gen.galicia_scale.GaliciaGrossTaxIn(
            general_taxable_base_in=inputs.general_taxable_base_in,
            savings_taxable_base_in=inputs.savings_taxable_base_in,
            regional_personal_and_family_allowance_in=(
                inputs.regional_personal_and_family_allowance_in
            ),
            food_annuities_to_children_in=inputs.food_annuities_to_children_in,
            children_entitled_to_descendants_allowance_in=(
                inputs.children_entitled_to_descendants_allowance_in
            ),
        )
    )
    assert general == cents(scale.regional_general_gross_tax)
    assert savings == cents(scale.regional_savings_gross_tax)
    gross_tax = general + savings
    assert gross_tax >= 0

    aggregate = cents(inputs.article_68_2_to_68_5_deductions_in)
    half = max(0, rounded_cents(half_of(aggregate)))
    deductions = sum(
        (max(0, cents(amount)) for amount in inputs.regional_deductions_in), 0
    )
    net = cents(result.regional_net_tax_liability)
    assert net == max(0, gross_tax - half - deductions)
    assert net >= 0
    assert net <= max(0, gross_tax - half)
    if gross_tax - half - deductions > 0:
        # Sin tocar el suelo del art. 77.2, la mitad practicada es exactamente la legal.
        assert gross_tax - net - deductions == half

    assert cents(result.regional_allowance_adjustment) == (
        cents(inputs.regional_personal_and_family_allowance_in)
        - cents(inputs.state_personal_and_family_allowance_in)
    )


# --------------------------------------------------------------------------- #
# W2-M-09 — viviendas vacías y cambio de residencia (arts. 8 ter, 10 bis y 10 ter)
# --------------------------------------------------------------------------- #


@given(
    vacant=gen.madrid_vacant_housing_lease_deduction_inputs(),
    residence=gen.madrid_depopulation_residence_change_deduction_inputs(),
)
def test_madrid_vacant_and_depopulation_deductions(vacant, residence):
    """W2-M-09 · arts. 8 ter y 10 bis de la Ley 5/2024.

    El art. 8 ter entrega 1.000 euros por inmueble prorrateados por la cuota de propiedad
    —un producto, no un cociente (nota 1)— y solo con un máximo de cinco inmuebles; el
    art. 10 bis otros 1.000 euros por trasladar la residencia a un municipio de menos de
    2.500 habitantes siendo menor de 35 años. `zero_divisor` entra por los dos contadores:
    el de inmuebles arrendados y el de inmuebles en propiedad.
    """
    count = int(vacant.leased_dwellings_count_in)
    # La cuota de propiedad se acota en [0, 1] en el módulo (ADR 003 §4.4).
    share = min(max(Fraction(vacant.property_ownership_share_in), Fraction(0)), Fraction(1))
    entitled = vacant.lease_requirements_met_in and int(vacant.owned_dwelling_count_in) <= 5
    expected = rounded_cents(Fraction(100_000) * count * share) if entitled else 0
    result = (
        gen.madrid_vacant_and_depopulation.madrid_vacant_housing_lease_deduction(vacant)
    )
    deduction = cents(result.vacant_housing_lease_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    # Art. 8 ter.1: 1.000 euros por inmueble, sin que el prorrateo legal lo eleve.
    if Fraction(0) <= share <= 1:
        assert deduction <= 100_000 * max(count, 0)

    entitled = (
        int(residence.taxpayer_age_in) < 35
        and int(residence.municipality_population_in) < 2_500
        and residence.residence_maintained_in
        and residence.articles_10_to_13_bis_income_limit_met_in
    )
    result = (
        gen.madrid_vacant_and_depopulation.madrid_depopulation_residence_change_deduction(
            residence
        )
    )
    assert cents(result.depopulation_residence_change_deduction) == (
        100_000 if entitled else 0
    )


# --------------------------------------------------------------------------- #
# W2-M-10 — deducciones diferidas de vivienda (arts. 10 ter y 13)
# --------------------------------------------------------------------------- #


@given(
    depopulation=gen.madrid_depopulation_housing_acquisition_deduction_inputs(),
    birth=gen.madrid_birth_or_adoption_housing_deduction_inputs(),
)
def test_madrid_deferred_housing_deductions(depopulation, birth):
    """W2-M-10 · arts. 10 ter y 13 de la Ley 5/2024: el 10 % del precio en décimas partes.

    Las dos deducciones prorratean el 10 % del precio de adquisición «por décimas partes»
    y aplican el tope anual de 1.546,50 euros a la décima, no a la deducción total (nota
    3). El art. 10 ter añade los requisitos del cambio de residencia del art. 10 bis.
    """
    tenth = Fraction(cents(depopulation.acquisition_price_in)) * Fraction(10, 100) / 10
    entitled = (
        int(depopulation.taxpayer_age_in) < 35
        and int(depopulation.municipality_population_in) < 2_500
        and depopulation.residence_maintained_in
        and depopulation.articles_10_to_13_bis_income_limit_met_in
    )
    expected = 0
    if entitled:
        expected = max(0, min(154_650, rounded_cents(tenth)))
    result = (
        gen.madrid_deferred_housing.madrid_depopulation_housing_acquisition_deduction(
            depopulation
        )
    )
    deduction = cents(result.depopulation_housing_acquisition_deduction)
    assert deduction == expected
    assert 0 <= deduction <= 154_650

    tenth = Fraction(cents(birth.acquisition_price_in)) * Fraction(10, 100) / 10
    expected = 0
    if birth.articles_10_to_13_bis_income_limit_met_in:
        expected = max(0, min(154_650, rounded_cents(tenth)))
    result = (
        gen.madrid_deferred_housing.madrid_birth_or_adoption_housing_deduction(birth)
    )
    deduction = cents(result.birth_or_adoption_housing_deduction)
    assert deduction == expected
    assert 0 <= deduction <= 154_650


# --------------------------------------------------------------------------- #
# W2-M-11 — gastos de educación y empleados del hogar (arts. 11 y 11 bis)
# --------------------------------------------------------------------------- #


@given(
    education=gen.madrid_education_expenses_deduction_inputs(),
    contributions=gen.madrid_household_employee_contributions_deduction_inputs(),
)
def test_madrid_education_deductions(education, contributions):
    """W2-M-11 · arts. 11 y 11 bis de la Ley 5/2024.

    El art. 11 deduce el 15 % de la escolaridad y el 5 % del uniforme por alumno, con el
    tope de 1.031 euros en el primer ciclo de infantil y de 927,90 o 412,40 euros en los
    demás casos, descontando las becas y prorrateando por el número de contribuyentes con
    derecho —el `zero_divisor` del ticket— antes del único redondeo de la suma. El art.
    11 bis deduce el 25 % (40 % con título de familia numerosa) de las cotizaciones, con
    tope de 463,95 o 618,60 euros.
    """
    total = Fraction(0)
    for student in education.students_in:
        schooling = Fraction(cents(student.schooling_and_languages_amount))
        uniform = Fraction(cents(student.school_uniform_amount))
        grants = Fraction(cents(student.grants_covering_expenses))
        schooling_base = max(Fraction(0), schooling - grants)
        if student.first_cycle_infant_education:
            uniform_base = Fraction(0)
        else:
            uniform_base = max(
                Fraction(0), uniform - max(Fraction(0), grants - max(Fraction(0), schooling))
            )
        percentage = (
            Fraction(15, 100) * schooling_base + Fraction(5, 100) * uniform_base
        )
        if student.first_cycle_infant_education:
            limit = Fraction(103_100)
        elif schooling_base > 0:
            limit = Fraction(92_790)
        else:
            limit = Fraction(41_240)
        total += min(limit, percentage) / Fraction(
            sharing_divisor(student.taxpayers_sharing_deduction)
        )
    expected = 0
    if education.articles_10_to_13_bis_income_limit_met_in:
        expected = rounded_cents(total)
    result = gen.madrid_education.madrid_education_expenses_deduction(education)
    deduction = cents(result.education_expenses_deduction)
    assert deduction == max(0, expected)
    assert deduction >= 0
    assert deduction <= 103_100 * len(education.students_in)

    rate = (
        Fraction(40, 100)
        if contributions.large_family_titleholder_in
        else Fraction(25, 100)
    )
    cap = 61_860 if contributions.large_family_titleholder_in else 46_395
    expected = 0
    if contributions.articles_10_to_13_bis_income_limit_met_in:
        expected = max(
            0,
            min(
                cap,
                rounded_cents(
                    Fraction(cents(contributions.household_employee_contributions_in))
                    * rate
                ),
            ),
        )
    result = (
        gen.madrid_education.madrid_household_employee_contributions_deduction(
            contributions
        )
    )
    deduction = cents(result.household_employee_contributions_deduction)
    assert deduction == expected
    assert 0 <= deduction <= 61_860


# --------------------------------------------------------------------------- #
# W2-M-12 — intereses de préstamos hipotecarios (arts. 10 y 12)
# --------------------------------------------------------------------------- #


@given(
    increase=gen.madrid_mortgage_cost_increase_deduction_inputs(),
    young=gen.madrid_young_mortgage_interest_deduction_inputs(),
)
def test_madrid_mortgage_interest_deductions(increase, young):
    """W2-M-12 · arts. 10 y 12 de la Ley 5/2024: el 25 % de los intereses.

    El art. 10 deduce el 25 % del exceso de intereses sobre el Euríbor de diciembre de
    2022, con el tope de 300 euros, el precio de adquisición máximo de 390.000 euros y sin
    compatibilidad con la deducción del art. 12 (número 4), que es la excepción que
    prevalece. El art. 12 deduce el 25 % de los intereses pagados por menores de 31 años,
    con el tope de 1.031 euros. `negative_money` entra por los dos intereses.
    """
    excess = Fraction(
        cents(increase.interest_paid_in)
        - cents(increase.interest_at_december_2022_euribor_in)
    )
    entitled = (
        cents(increase.acquisition_price_in) <= 39_000_000
        and increase.articles_10_to_13_bis_income_limit_met_in
        and not increase.article_12_deduction_applied_in
    )
    expected = 0
    if entitled:
        expected = max(0, min(30_000, rounded_cents(excess * Fraction(25, 100))))
    result = (
        gen.madrid_mortgage_interest.madrid_mortgage_cost_increase_deduction(increase)
    )
    deduction = cents(result.mortgage_cost_increase_deduction)
    assert deduction == expected
    assert 0 <= deduction <= 30_000

    expected = 0
    if int(young.taxpayer_age_in) <= 30:
        expected = max(
            0,
            min(
                103_100,
                rounded_cents(
                    Fraction(cents(young.interest_paid_in)) * Fraction(25, 100)
                ),
            ),
        )
    result = gen.madrid_mortgage_interest.madrid_young_mortgage_interest_deduction(
        young
    )
    deduction = cents(result.young_mortgage_interest_deduction)
    assert deduction == expected
    assert 0 <= deduction <= 103_100


# --------------------------------------------------------------------------- #
# W2-M-13 — préstamos de estudios y jóvenes estudiantes (arts. 12 bis y 12 ter)
# --------------------------------------------------------------------------- #


@given(
    loans=gen.madrid_studies_loan_interest_deduction_inputs(),
    young=gen.madrid_young_studies_deduction_inputs(),
)
def test_madrid_studies_deductions(loans, young):
    """W2-M-13 · arts. 12 bis y 12 ter de la Ley 5/2024.

    El art. 12 bis deduce los intereses de los préstamos de estudios concedidos por una
    entidad de crédito, con la suma acotada en cero prestatario a prestatario; el art.
    12 ter, el 50 % de las tasas del curso con el tope de 400 euros, para menores de 30
    años con 300 días de alta en la Seguridad Social y matrícula de curso completo.
    `empty_and_singleton_list` entra por la lista de préstamos.
    """
    total = sum(
        (
            max(Fraction(0), Fraction(cents(loan.interest_paid)))
            for loan in loans.study_loans_in
            if loan.granted_by_credit_entity
        ),
        Fraction(0),
    )
    result = gen.madrid_studies.madrid_studies_loan_interest_deduction(loans)
    deduction = cents(result.studies_loan_interest_deduction)
    assert deduction == max(0, rounded_cents(total))
    assert deduction >= 0
    assert deduction <= sum(
        (max(0, cents(loan.interest_paid)) for loan in loans.study_loans_in), 0
    )

    entitled = (
        int(young.taxpayer_age_in) < 30
        and int(young.social_security_registered_days_in) >= 300
        and young.full_course_enrolled_in
    )
    expected = 0
    if entitled:
        expected = max(
            0,
            min(
                40_000,
                rounded_cents(
                    Fraction(cents(young.registration_fees_paid_in)) * Fraction(50, 100)
                ),
            ),
        )
    result = gen.madrid_studies.madrid_young_studies_deduction(young)
    deduction = cents(result.young_studies_deduction)
    assert deduction == expected
    assert 0 <= deduction <= 40_000


# --------------------------------------------------------------------------- #
# W2-M-14 — familia numerosa (arts. 13 bis y 14)
# --------------------------------------------------------------------------- #


@given(
    large_family=gen.madrid_large_family_deduction_inputs(),
    low_income=gen.madrid_low_income_large_family_deduction_inputs(),
)
def test_madrid_large_family_deductions(large_family, low_income):
    """W2-M-14 · arts. 13 bis y 14 de la Ley 5/2024.

    El art. 13 bis deduce el 50 % (categoría general) o el 100 % (especial) de la cuota
    íntegra autonómica, con los topes de 6.186, 12.372 y 24.744 euros según categoría y
    modalidad. El art. 14 deduce el 10 % de la cuota íntegra autonómica que queda después
    de las demás deducciones, con al menos dos descendientes y bases imponibles que no
    pasen de 24.744 euros. El `negative_money` del ticket entra por la cuota íntegra, que
    el módulo acota en `$0` (nota 5).

    Las dos magnitudes que minoran la cuota en el art. 14 entran sin signo porque son sumas
    de deducciones ya formadas (nota 4) y el módulo no las acota: con una deducción estatal
    de −100.000,00 € y una cuota de `$0` el art. 14 deduce 10.000,00 €, diez puntos por
    encima del 10 % de la cuota. Es un dato fuera del dominio del llamador (ADR 003 §4.1 y
    §4.4), así que la invariante del techo se mide en el dominio legal, que es el que la
    estrategia sortea.
    """
    general = large_family.large_family_category_in == MADRID_LARGE_FAMILY_GENERAL
    individual = large_family.filing_mode_in == CCAA_INDIVIDUAL_FILING
    rate = Fraction(50, 100) if general else Fraction(1)
    if general:
        cap = 618_600 if individual else 1_237_200
    else:
        cap = 1_237_200 if individual else 2_474_400
    expected = max(
        0,
        min(
            cap,
            rounded_cents(Fraction(cents(large_family.regional_gross_tax_in)) * rate),
        ),
    )
    result = gen.madrid_large_family.madrid_large_family_deduction(large_family)
    deduction = cents(result.large_family_deduction)
    assert deduction == expected
    assert 0 <= deduction <= 2_474_400

    remaining = max(
        Fraction(0),
        Fraction(cents(low_income.regional_gross_tax_in))
        - Fraction(cents(low_income.other_regional_deductions_in))
        - Fraction(cents(low_income.state_deductions_against_regional_gross_tax_in)),
    )
    entitled = int(low_income.entitled_descendants_count_in) >= 2 and (
        cents(low_income.general_tax_base_in) + cents(low_income.savings_tax_base_in)
    ) <= 2_474_400
    expected = 0
    if entitled:
        expected = max(0, rounded_cents(remaining * Fraction(10, 100)))
    result = gen.madrid_large_family.madrid_low_income_large_family_deduction(low_income)
    deduction = cents(result.low_income_large_family_deduction)
    assert deduction == expected
    assert deduction >= 0
    # Art. 14: el 10 % de la cuota íntegra autonómica, que es el techo de la deducción.
    assert deduction <= max(0, rounded_cents(Fraction(cents(low_income.regional_gross_tax_in)) * Fraction(10, 100)))


# --------------------------------------------------------------------------- #
# W2-M-15 — inversiones (arts. 15, 17 y 17 bis)
# --------------------------------------------------------------------------- #


@given(
    entities=gen.madrid_new_entity_investment_deduction_inputs(),
    mab=gen.madrid_mab_investment_deduction_inputs(),
    resident=gen.madrid_new_resident_investment_deduction_inputs(),
)
def test_madrid_investment_deductions(entities, mab, resident):
    """W2-M-15 · arts. 15, 17 y 17 bis de la Ley 5/2024.

    El art. 15 separa las inversiones en entidades nuevas —40 %, con una cesta de 9.279
    euros— de las universitarias o de investigación —50 %, con otra de 12.372 euros— y
    suma las dos cestas ya topadas. El art. 17 deduce el 20 % de la inversión en el MAB
    con tope de 10.310 euros y el art. 17 bis el 20 % del valor de adquisición de la
    vivienda habitual, sin límite propio pero incompatible con las deducciones de los
    arts. 15 y 17 (número 5), que es la excepción que prevalece.
    """
    general_basket = Fraction(0)
    research_basket = Fraction(0)
    for investment in entities.investments_in:
        if not investment.requirements_met:
            continue
        amount = max(Fraction(0), Fraction(cents(investment.investment_amount)))
        if investment.university_or_research_entity:
            research_basket += amount * Fraction(50, 100)
        else:
            general_basket += amount * Fraction(40, 100)
    expected = max(0, min(927_900, rounded_cents(general_basket))) + max(
        0, min(1_237_200, rounded_cents(research_basket))
    )
    result = gen.madrid_investment.madrid_new_entity_investment_deduction(entities)
    deduction = cents(result.new_entity_investment_deduction)
    assert deduction == expected
    assert 0 <= deduction <= 927_900 + 1_237_200

    expected = 0
    if mab.requirements_met_in:
        expected = max(
            0,
            min(
                1_031_000,
                rounded_cents(
                    Fraction(cents(mab.investment_amount_in)) * Fraction(20, 100)
                ),
            ),
        )
    result = gen.madrid_investment.madrid_mab_investment_deduction(mab)
    deduction = cents(result.mab_investment_deduction)
    assert deduction == expected
    assert 0 <= deduction <= 1_031_000

    expected = 0
    if resident.requirements_met_in and not resident.articles_15_and_17_deductions_applied_in:
        expected = max(
            0,
            rounded_cents(
                Fraction(cents(resident.acquisition_value_in)) * Fraction(20, 100)
            ),
        )
    result = gen.madrid_investment.madrid_new_resident_investment_deduction(resident)
    deduction = cents(result.new_resident_investment_deduction)
    assert deduction == expected
    assert deduction >= 0


# --------------------------------------------------------------------------- #
# W2-M-16 — donaciones (art. 16)
# --------------------------------------------------------------------------- #


@given(gen.madrid_donations_deduction_inputs())
def test_madrid_donations_deduction(inputs):
    """W2-M-16 · art. 16 de la Ley 5/2024: el 15 % de las donaciones.

    La base es la suma de las donaciones a fundaciones y a clubes deportivos, cada una
    acotada en cero y el conjunto acotado por el límite del 10 % de la base liquidable que
    calcula `MadridDeductionsIncomeLimits` (W2-M-17). La deducción nunca es negativa
    (ADR 003 §4.1) y `negative_money` entra por los tres importes.
    """
    donated = max(Fraction(0), Fraction(cents(inputs.donations_to_foundations_in))) + max(
        Fraction(0), Fraction(cents(inputs.donations_to_sports_clubs_in))
    )
    base = max(
        Fraction(0), min(donated, Fraction(cents(inputs.donations_base_limit_in)))
    )
    expected = max(0, rounded_cents(base * Fraction(15, 100)))
    result = gen.madrid_donations.madrid_donations_deduction(inputs)
    deduction = cents(result.donations_deduction)
    assert deduction == expected
    assert deduction >= 0
    # Art. 16: el 15 % del límite del art. 18.1 es el techo de la deducción.
    assert deduction <= max(
        0, rounded_cents(Fraction(cents(inputs.donations_base_limit_in)) * Fraction(15, 100))
    )


# --------------------------------------------------------------------------- #
# W2-M-17 — límites de renta de las deducciones (art. 18)
# --------------------------------------------------------------------------- #


@given(gen.madrid_deductions_income_limits_inputs())
def test_madrid_deductions_income_limits(inputs):
    """W2-M-17 · art. 18.1 de la Ley 5/2024: los cuatro límites de renta y la base del art. 16.

    Las cinco salidas son comparaciones con importes legales cerrados —26.414,22, 37.322,20,
    30.930 y 61.860 euros— y el 10 % de la base liquidable del contribuyente, y ninguna
    divide por cero: el límite por miembro del art. 18.1.d protege el divisor con
    `Integer.max of (…, 1)`, que es el `zero_divisor` del ticket.
    """
    contribution = cents(inputs.general_tax_base_in) + cents(
        inputs.savings_tax_base_in
    )
    individual = inputs.filing_mode_in == CCAA_INDIVIDUAL_FILING
    result = gen.madrid_deduction_limits.madrid_deductions_income_limits(inputs)

    assert bool(result.articles_6_7_8_income_limit_met) == (
        contribution <= (2_641_422 if individual else 3_732_220)
    )
    assert bool(result.article_4_income_limit_met) == (
        contribution <= (3_093_000 if individual else 3_732_220)
    )
    family_unit = cents(inputs.family_unit_tax_bases_sum_in)
    assert bool(result.family_unit_income_limit_met) == (family_unit <= 6_186_000)
    members = max(int(inputs.family_unit_members_in), 1)
    assert bool(result.articles_10_to_13_bis_income_limit_met) == (
        family_unit <= 3_093_000 * members
    )

    contributor = cents(inputs.general_taxable_base_in) + cents(
        inputs.savings_taxable_base_in
    )
    expected_limit = max(0, rounded_cents(Fraction(contributor) * Fraction(10, 100)))
    assert cents(result.donations_base_limit) == expected_limit
    assert cents(result.donations_base_limit) >= 0
    # Los cinco límites de renta son importes legales: el de la base de donaciones nunca
    # supera el 10 % de una base liquidable positiva.
    assert cents(result.donations_base_limit) <= max(
        0, rounded_cents(Fraction(contributor) * Fraction(1, 10))
    )


# --------------------------------------------------------------------------- #
# W2-M-18 — liquidación autonómica de Madrid (art. 77 LIRPF)
# --------------------------------------------------------------------------- #


@given(gen.madrid_regional_settlement_inputs())
def test_madrid_regional_settlement(inputs):
    """W2-M-18 · arts. 73, 77 y 79 LIRPF y arts. 1 y 2 de la Ley 5/2024.

    La cuota líquida autonómica es la cuota íntegra del art. 73 —la suma de las dos bases,
    que entra ya calculada por W2-M-01— menos la mitad del agregado del art. 68 y el total
    de las deducciones autonómicas, y nunca negativa (art. 77.2). La mitad se arrastra en
    `decimal` y entra en el único redondeo de la cuota líquida (ADR 004 §9).
    """
    result = gen.madrid_regional_settlement.madrid_regional_settlement(inputs)
    general = cents(result.regional_general_gross_tax)
    savings = cents(result.regional_savings_gross_tax)
    assert general == cents(inputs.general_base_regional_gross_tax_in)
    assert savings == cents(inputs.savings_base_regional_gross_tax_in)
    # Art. 73: la cuota íntegra autonómica es la suma de las dos cuotas.
    gross_tax = cents(result.regional_gross_tax)
    assert gross_tax == general + savings

    half = half_of(max(0, cents(inputs.article_68_2_to_68_5_deductions_in)))
    deductions = half + Fraction(max(0, cents(inputs.total_regional_deductions_in)))
    net = cents(result.regional_net_tax_liability)
    assert net == max(0, rounded_cents(Fraction(gross_tax) - deductions))
    assert net >= 0
    assert net <= max(0, gross_tax)
    assert cents(result.regional_allowance_adjustment) == (
        cents(inputs.regional_personal_and_family_allowance_in)
        - cents(inputs.state_personal_and_family_allowance_in)
    )


# --------------------------------------------------------------------------- #
# ADR 004 §9 — la mitad del art. 68 en las tres capas
# --------------------------------------------------------------------------- #


@given(
    aggregate=gen.money(0, 2_000_000),
    gross=gen.money(2_000_000, 6_000_000),
)
def test_adr_004_9_article_68_halves_agree_across_layers(aggregate, gross):
    """ADR 004 §9 · art. 67.1.b) y 77.1.a) LIRPF: la mitad se redondea en cada capa.

    Con el mismo agregado del art. 68, `State_deductions` (W1-16, `lirpf_2026`) y
    `GaliciaTaxLiability` (W2-GA-15) llevan la mitad en `money`: `agregado * 50 %` con un
    solo redondeo al céntimo y alejándose de cero, así que dan **el mismo céntimo**.
    `MadridRegionalSettlement` (W2-M-18) la lleva en `decimal`, como fija su spec
    congelada, y el medio céntimo entra en el único redondeo de su cuota líquida: su mitad
    se separa **como mucho un céntimo** de la legal.

    Con un agregado impar las dos mitades practicadas suman un céntimo más que el importe
    legal —0,01 € la estatal y 0,01 € la autonómica gallega—, que es la limitación del
    reparto entre capas que el ADR documenta y no corrige. Las tres igualdades se miden
    por diferencia contra la cuota líquida de cada capa, con una cuota íntegra holgada para
    que no toque el suelo del art. 67.2 ni el del art. 77.2.

    El agregado entra sin signo porque es una suma de deducciones aplicadas y su dominio es
    el de los importes no negativos (ADR 003 §4.1), igual que en
    `modelo100_state_return_inputs`. Un agregado negativo —dato fuera de dominio— lo acotan
    en `$0` tanto `StateNetTaxLiability` (desde `3a60190`) como `GaliciaTaxLiability`, de
    modo que nunca sube la cuota líquida por encima de la íntegra.
    """
    legal_half = half_of(max(0, cents(aggregate)))

    state = gen.state_deductions.state_net_tax_liability(
        gen.state_deductions.StateNetTaxLiabilityIn(
            state_gross_tax_in=gross,
            article_68_1_and_68_6_deductions_in=Money(0),
            article_68_2_to_68_5_deductions_in=aggregate,
            energy_efficiency_housing_deduction_in=Money(0),
            electric_vehicle_and_charging_point_deduction_in=Money(0),
        )
    )
    half_state = cents(gross) - cents(state.state_net_tax_liability)
    assert half_state == rounded_cents(legal_half)
    assert abs(half_state - legal_half) <= Fraction(1, 2)

    galicia = gen.galicia_tax_liability.galicia_tax_liability(
        gen.galicia_tax_liability.GaliciaTaxLiabilityIn(
            regional_personal_and_family_allowance_in=Money(0),
            state_personal_and_family_allowance_in=Money(0),
            # Cuota íntegra autonómica holgada: con 600.000 euros de base general la escala
            # del art. 4 del Decreto Legislativo 1/2011 supera con holgura la mitad máxima.
            general_taxable_base_in=Money(60_000_000),
            savings_taxable_base_in=Money(0),
            food_annuities_to_children_in=Money(0),
            children_entitled_to_descendants_allowance_in=Bool(False),
            article_68_2_to_68_5_deductions_in=aggregate,
            regional_deductions_in=Array([]),
        )
    )
    galicia_gross_tax = cents(galicia.regional_general_gross_tax) + cents(
        galicia.regional_savings_gross_tax
    )
    half_galicia = galicia_gross_tax - cents(galicia.regional_net_tax_liability)
    assert cents(galicia.regional_net_tax_liability) > 0
    assert half_galicia == half_state

    madrid = gen.madrid_regional_settlement.madrid_regional_settlement(
        gen.madrid_regional_settlement.MadridRegionalSettlementIn(
            general_base_regional_gross_tax_in=gross,
            savings_base_regional_gross_tax_in=Money(0),
            regional_personal_and_family_allowance_in=Money(0),
            state_personal_and_family_allowance_in=Money(0),
            article_68_2_to_68_5_deductions_in=aggregate,
            total_regional_deductions_in=Money(0),
        )
    )
    assert cents(madrid.regional_gross_tax) == cents(gross)
    assert cents(madrid.regional_net_tax_liability) == max(
        0, rounded_cents(Fraction(cents(gross)) - legal_half)
    )
    half_madrid = Fraction(cents(gross)) - Fraction(
        cents(madrid.regional_net_tax_liability)
    )
    assert abs(half_madrid - legal_half) <= 1

    # La consecuencia que el ADR documenta: con un agregado impar las dos mitades en
    # `money` suman un céntimo más que el importe legal del art. 68.
    assert abs(half_state + half_galicia - max(0, cents(aggregate))) <= 1
