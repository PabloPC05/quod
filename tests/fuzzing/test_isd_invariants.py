"""Fuzzing de invariantes del ISD estatal (Oleada 5, shard `isd`).

Ejercita los módulos estatales de donaciones y sucesiones del backend Python
de `clerk build` (`_target/python/isd_2026`), con las
propiedades que la ley impone *aunque el motor las viole*: fronteras de
requisitos y de parentesco, reducciones y suelo de la base liquidable,
coherencia entre bases, tarifa y coeficiente según grupo y patrimonio
preexistente, monotonicidad donde el texto la justifica, casos fuera de dominio
y reproducibilidad.

Lo que este shard **no** hace, a propósito:

- No reproduce el texto legal como oráculo. Ningún test recalcula la escala del
  art. 21.2, el 95 por 100 del art. 20.6 ni la tabla del art. 22.2 tramo a
  tramo: las propiedades son cotas, requisitos, monotonías y coherencias entre
  *scope*. Donde una constante legal aparece (el tipo máximo del 34 por 100, el
  coeficiente 1,0000 del primer tramo de los grupos I y II, el techo de
  402.678,11), se cita el precepto y se usa como frontera, no como fórmula.
- No fuzzea los módulos autonómicos del impuesto (`Galicia_isd_*`,
  `Isd_madrid_*` de `ccaa_2026`). Están implementados, pero **ningún shard los
  ejerce todavía**: no se declaran cubiertos en `ccaa.galicia` ni en
  `ccaa.madrid`, porque los tests de esos shards no los tocan. Es el límite más
  grande de esta tanda y va escrito aquí para que no se lea como cubierto.
- `tests/fuzzing/test_isd_shard_infra.py` falla si el
  mapa y la tabla de shards dejan de coincidir con el `[[target]] isd_2026`.
- No trata toda transferencia como donación: los arts. 3.1 ISD, 618 y 619 CC se
  comprueban como frontera de calificación (la entrega onerosa y el pago de una
  deuda exigible no son donación ni hecho imponible) y la cadena de liquidación
  solo se evalúa sobre títulos lucrativos.

Ejecución. El `clerk build` previo es obligatorio *cuando la ejecución pide el
shard `isd`*. Con `QUOD_FUZZ_REQUIRE_TARGET=1` (lo que debe usar cualquier
cierre) la falta del paquete `isd_2026` —o del runtime `libcatala`— es un fallo,
no un `skip`; sin la variable el módulo se salta con el comando de build en el
mensaje. Si `QUOD_FUZZ_SHARD` pide otro shard, el módulo se salta sin mirar el
artefacto: la deselección de `conftest.py` ocurre después de importar los
módulos, así que un requisito evaluado siempre tumbaba la recogida de `lirpf`
en un `_target/python` viejo sin `isd_2026`. El módulo saltado **no** cuenta
como obsoleto en la clasificación de shards (se contrasta con las funciones
`test_*` del AST, no solo con las recogidas), así que la suite no puede quedar
verde por un skip que oculte un test borrado.

    LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -c \\
        'clerk build && QUOD_FUZZ_SHARD=isd QUOD_FUZZ_PROFILE=fast \\
         QUOD_FUZZ_REQUIRE_TARGET=1 python3 -m pytest tests/fuzzing -n 2'

Perfiles (`tests/fuzzing/conftest.py`): `fast` = 200 ejemplos por test para
iterar, `ci` = 1.500 (el de cada push) y `default` = 10.000, que es el cierre de
la Wave Gate y el `schedule` nocturno. `QUOD_FUZZ_EXAMPLES` pone el techo que se
quiera. El recuento real de ejemplos por propiedad y por perfil lo imprime
`--hypothesis-show-statistics`, con la semilla fijada con `--hypothesis-seed` y
`-n 2` en el portátil de desarrollo (6 vCPU, compartido con los otros worktrees
del repositorio):

| Perfil | Ejemplos por propiedad | Propiedades que agotan su dominio | Tiempo del shard (`-n 2`) |
| :--- | ---: | :--- | ---: |
| `fast` | 200 | tres: 12, 256 y 512 ejemplos | 17 s |
| `ci` | 1.500 | las mismas tres | 108 s |
| `default` | 10.000 | las mismas tres | 506 s |

Las tres que agotan el dominio son las de entrada discreta pura —6 naturalezas
× 2 perceptores, 2⁸ combinaciones de calificación y 2⁹ con el perceptor—, así
que en los tres perfiles se cubren **todos** sus casos y no una muestra; las
otras propiedades consumen los 200, 1.500 y 10.000 ejemplos íntegros.

CI. La matriz de `.github/workflows/ci.yml` reparte solo `lirpf` y `ccaa`: este
shard **no** se ejecuta en CI y se lanza a mano con `scripts/clerk_slot.sh`. La
capa autonómica del impuesto (`Galicia_isd_*`, `Isd_madrid_*`) tampoco la ejerce
ningún shard todavía. Las dos cosas son límites, no coberturas.

Reproducibilidad. Hypothesis guarda los contraejemplos en
`_target/hypothesis-examples` (base de ejemplos compartida y protegida con
`flock` por `conftest.py`), así que un fallo encontrado con `-n 2` se reproduce
en serie con el mismo perfil y la misma semilla:

    QUOD_FUZZ_SHARD=isd QUOD_FUZZ_PROFILE=fast QUOD_FUZZ_REQUIRE_TARGET=1 \\
        python3 -m pytest tests/fuzzing/test_isd_invariants.py \\
        --hypothesis-seed=20261215

Criterio de reparto. Cada propiedad cita su precepto; `ISD_MODULES` de
`tests/fuzzing/isd_shard.py` dice qué tests ejerce cada módulo y
`tests/fuzzing/conftest.py` en qué shard corre cada test. Las dos listas tienen
que coincidir y cubrir todos los módulos del `[[target]] isd_2026` de
`clerk.toml`.
"""

from __future__ import annotations

from fractions import Fraction

from hypothesis import given, strategies as st

import _bridge
import isd_shard

isd_shard.require_target()

import isd_strategies as isd  # noqa: E402
from catala_runtime import Array, Bool, Decimal, Integer, Money, Option, Unit  # noqa: E402

transfer_module = isd.transfer_module
taxpayer_module = isd.taxpayer_module
taxable_base_module = isd.taxable_base_module
reductions_module = isd.reductions_module
tariff_module = isd.tariff_module


def cents(value: Money) -> int:
    """Importe en céntimos (`Money` es un entero de céntimos en el runtime)."""
    return int(value)


def flag(value: Bool) -> bool:
    """Booleano del runtime como `bool` de Python."""
    return bool(value)


def label(value) -> str:
    """Constructor de una enumeración del runtime, por su nombre legal."""
    return value.code.label


def ratio(value) -> Fraction:
    """Coeficiente del art. 22.2 ISD como fracción de Python, para comparar sin el runtime.

    `Decimal` del runtime es una `Fraction`, pero su `__gt__` y su `__eq__` son
    los de `Value` y lanzan `UncomparableValues` contra un `int` de Python.
    """
    return Fraction(value)


def plain(value):
    """Estructura del runtime como dato de Python, para comparar dos salidas.

    `CatalaStruct` no define `__eq__` utilizable desde Python (devuelve un
    `Bool`), así que la comparación se hace sobre esta proyección: `Money` en
    céntimos, `Bool` en `bool`, `Option` en `None`/valor, enumeraciones por su
    constructor y listas como tuplas.
    """
    if isinstance(value, Option):
        return None if value.value is None else plain(value.value)
    if isinstance(value, Array):
        return tuple(plain(item) for item in value)
    if isinstance(value, Bool):
        return bool(value)
    if isinstance(value, Money):
        return int(value)
    if hasattr(value, "fields"):
        return {name: plain(getattr(value, name)) for name in value.fields}
    if hasattr(value, "code"):
        return value.code.label
    return value


def rebuild(instance, **overrides):
    """Copia una estructura de entrada cambiando solo los campos indicados."""
    fields = {name: getattr(instance, name) for name in instance.fields}
    fields.update(overrides)
    return type(instance)(**fields)


# Art. 20.6 y 20.7 ISD: «una reducción [...] del 95 por 100 del valor de
# adquisición». El porcentaje es del texto, no del motor: se recalcula aquí con
# aritmética entera y el redondeo al céntimo se hace en este fichero.
LEGAL_REDUCTION_PERCENT = 95


def legal_95(value_cents: int) -> int:
    """Reducción del 95 por 100 de un valor, en céntimos, con redondeo independiente.

    Implementación propia de la regla del precepto: el producto `valor * 95 %` se
    lleva a céntimos y se redondea **al más próximo, con el empate hacia arriba
    en valor absoluto**, que es el redondeo de `money * decimal` en el runtime de
    Catala 1.3.2 (`round` de `catala_runtime`) y la convención que `ADR 003 §3.d`
    deja como hipótesis del motor. El empate exacto de medio céntimo aparece en
    valores como 10, 30 o 50 céntimos, cuyo noventa y cinco por ciento cae en
    `x,5` (10 → 9,5 → 10; 30 → 28,5 → 29): ahí el texto legal no decide y la
    prueba fija la convención del motor para que un cambio de redondeo sea
    deliberado y no silencioso.

    El suelo del art. 20.6 (`Money.max of $0, …`) no es una regla de redondeo:
    un valor donado negativo deja la reducción en `$0`.
    """
    magnitude = (abs(value_cents) * LEGAL_REDUCTION_PERCENT + 50) // 100
    return 0 if value_cents < 0 else magnitude


# --------------------------------------------------------------------------- #
# W5-ISD-01 — hecho imponible y calificación de la entrega (art. 3.1 ISD,
# arts. 618, 619 y 623 CC)
# --------------------------------------------------------------------------- #


@given(isd.transfer_classification_inputs())
def test_isd_transfer_classification_does_not_treat_every_transfer_as_a_donation(
    inputs,
):
    """Arts. 3.1 ISD, 618, 619 y 623 CC: la calificación es una frontera, no un supuesto.

    Recorre el orden que fija el texto —título sucesorio, deuda exigible,
    contraprestación onerosa, donación remuneratoria, donación lucrativa y
    cláusula residual— y comprueba las dos cosas que un motor suele romper: que
    la entrega gratuita sin liberalidad acreditada **sí** está sujeta (art.
    3.1.b ISD) y que no toda transferencia es donación.
    """
    result = transfer_module.isd_transfer_classification(inputs)
    nature = label(result.transfer_nature)
    liberality = flag(inputs.liberality_proven_in)
    acceptance = flag(inputs.donee_acceptance_proven_in)
    merit = flag(inputs.merit_or_service_rendered_to_donor_in)
    payable_debt = flag(inputs.service_constitutes_payable_debt_in)
    charge_below_value = flag(inputs.donee_bears_charge_below_value_in)
    onerous = flag(inputs.onerous_consideration_paid_in)
    succession = flag(inputs.title_is_succession_or_life_insurance_in)

    if succession:
        # Arts. 3.1.a) y 3.1.c) ISD: la herencia y el seguro sobre la vida no se
        # califican como donación por omisión (ADR 012 §1, precisión 3).
        assert nature == "SuccessionOrLifeInsurance"
    elif merit and payable_debt:
        # Art. 619 CC, primera parte: la deuda exigible no es donación.
        assert nature == "PayableServicePayment"
        assert not flag(result.subject_to_inheritance_and_gift_tax)
    elif onerous:
        # Art. 3.1.b) ISD: con contraprestación onerosa la entrega no es «a título gratuito».
        assert nature == "OnerousTransmission"
        assert not flag(result.subject_to_inheritance_and_gift_tax)
    elif not acceptance:
        # Arts. 618 y 623 CC: sin aceptación no hay donación del Código Civil. Que la
        # entrega gratuita siga siendo hecho imponible por la cláusula residual del
        # art. 3.1.b) ISD es la lectura de ADR 024 §1, no una dicción literal del BOE.
        assert nature == "OtherGratuitousInterVivos"
        assert flag(result.subject_to_inheritance_and_gift_tax)
    elif merit and not payable_debt:
        # Art. 619 CC, primera parte: donación por méritos o servicios no exigibles.
        assert nature == "RemuneratoryInterVivos"
    elif liberality or charge_below_value:
        # Arts. 618 CC y 619 CC, segunda parte: liberalidad o gravamen inferior al valor.
        assert nature == "LucrativeInterVivos"
    else:
        # Art. 3.1.b) ISD: la entrega gratuita que no acredita liberalidad sigue sujeta.
        assert nature == "OtherGratuitousInterVivos"
        assert flag(result.subject_to_inheritance_and_gift_tax)


@given(isd.transfer_classification_inputs())
def test_isd_transfer_classification_income_and_gain_follow_the_subjection(inputs):
    """Art. 6.4 LIRPF y art. 33.3.c) LIRPF: renta del perceptor y ganancia del donante.

    El art. 6.4 LIRPF es la negación exacta de la sujeción al ISD, así que las
    dos salidas no pueden valer lo mismo; la ganancia del donante solo nace de
    una transmisión lucrativa (art. 33.1) y no existe en la donación de empresas
    del art. 20.6 ISD (art. 33.3.c).
    """
    result = transfer_module.isd_transfer_classification(inputs)
    nature = label(result.transfer_nature)
    subject = flag(result.subject_to_inheritance_and_gift_tax)
    income = flag(result.donee_income_subject_to_personal_income_tax)
    gain = flag(result.donor_capital_gain_subject_to_personal_income_tax)

    # Art. 6.4 LIRPF: la renta que se encuentra sujeta al ISD no está sujeta al IRPF.
    # El precepto dice esta dirección y solo esta, así que aquí se afirma la exclusión
    # mutua y no que el impuesto que no es ISD sea siempre renta del perceptor.
    assert not (subject and income)

    # Art. 33.3.c) LIRPF: la donación del art. 20.6 ISD no genera ganancia en el donante.
    if flag(inputs.assets_covered_by_article_20_6_in):
        assert not gain

    # Art. 33.1 LIRPF: la ganancia del donante exige una transmisión lucrativa y sujeta.
    if gain:
        assert nature in (
            "LucrativeInterVivos",
            "RemuneratoryInterVivos",
            "OtherGratuitousInterVivos",
        )
        assert subject

    # Art. 33.3.b) LIRPF: la adquisición por causa de muerte no genera ganancia en el
    # transmitente; la entrega onerosa y el pago de una deuda no son alteraciones lucrativas.
    if nature in ("SuccessionOrLifeInsurance", *isd.NON_TAXED_NATURES):
        assert not gain


@given(isd.donation_taxable_event_inputs())
def test_isd_donation_taxable_event_never_charges_both_taxes(inputs):
    """Art. 3.2 ISD: la exclusión de las personas jurídicas es con destino, no acumulativa.

    Para el mismo incremento y el mismo sujeto, o se está sujeto al ISD o al
    Impuesto sobre Sociedades; y la remisión del art. 3.2 solo alcanza a los
    incrementos que el art. 3.1 grava.
    """
    result = transfer_module.isd_donation_taxable_event(inputs)
    nature = label(inputs.transfer_nature_in)
    legal_person = flag(inputs.recipient_is_legal_person_in)
    subject = flag(result.subject_to_inheritance_and_gift_tax)
    corporate = flag(result.subject_to_corporate_income_tax)

    # Art. 3.2 ISD: nunca las dos a la vez.
    assert not (subject and corporate)

    if nature in isd.NON_TAXED_NATURES:
        # Art. 3.1 ISD: lo que el número 1 no grava no puede excluirse por el número 2.
        assert not subject
        assert not corporate
    elif legal_person:
        # Art. 3.2 ISD: el incremento del art. 3.1 en una persona jurídica va a Sociedades.
        assert corporate
        assert not subject
    else:
        # Art. 5.b) y 3.1 ISD: con persona física, el título lucrativo está sujeto al ISD.
        assert subject
        assert not corporate


@given(isd.transfer_classification_inputs(), st.booleans())
def test_isd_classification_and_taxable_event_agree_on_the_subjection(
    classification_inputs, legal_person
):
    """Contrato `W5-ISD-01` → `IsdDonationTaxableEvent`: la sujeción no se contradice.

    El hecho imponible consume la naturaleza ya calificada; la única cosa que
    añade es la exclusión del art. 3.2 ISD. Cualquier otra diferencia entre los
    dos *scope* del mismo módulo rompe la ruta vertical.
    """
    classification = transfer_module.isd_transfer_classification(classification_inputs)
    event = transfer_module.isd_donation_taxable_event(
        transfer_module.IsdDonationTaxableEventIn(
            transfer_nature_in=classification.transfer_nature,
            recipient_is_legal_person_in=Bool(legal_person),
        )
    )
    assert flag(event.subject_to_inheritance_and_gift_tax) == (
        flag(classification.subject_to_inheritance_and_gift_tax) and not legal_person
    )


# --------------------------------------------------------------------------- #
# W5-ISD-02 — sujeto pasivo y presunciones (arts. 4, 4.3 y 5.b ISD)
# --------------------------------------------------------------------------- #


@given(isd.donation_taxpayer_inputs())
def test_isd_donation_taxpayer_contributor_and_the_two_presumptions(inputs):
    """Arts. 5.b), 4.1, 4.2 y 4.3 ISD: quién paga y cuándo la Administración presume.

    Las dos presunciones del art. 4 tienen requisitos distintos: la del 4.1 exige
    las dos señales del precepto y no cuantifica; la del 4.2 cuantifica «por el
    valor de los bienes o derechos transmitidos» y cae con la prueba del menor.
    """
    # ADR 042 §1 y Oracle R6/R8. Cada combinación se comprueba para ambos
    # perceptores, incluida la conjunción de persona jurídica y hechos del 4.2.
    first = _check_donation_taxpayer(inputs)
    second = _check_donation_taxpayer(rebuild(
        inputs, recipient_is_physical_person_in=Bool(not flag(inputs.recipient_is_physical_person_in))
    ))
    assert flag(first.presumption_of_lucrative_transmission) == flag(second.presumption_of_lucrative_transmission)


def _check_donation_taxpayer(inputs):
    result = taxpayer_module.isd_donation_taxpayer(inputs)
    physical = flag(inputs.recipient_is_physical_person_in)
    wealth_decrease = flag(inputs.wealth_decrease_recorded_by_administration_in)
    increase = flag(inputs.related_party_wealth_increase_within_prescription_in)
    minor_acquisition = flag(
        inputs.onerous_acquisition_by_ascendant_as_minor_representative_in
    )
    minor_prior_means = flag(
        inputs.minor_had_sufficient_prior_means_and_applied_them_in
    )
    communicated = flag(inputs.presumption_communicated_before_liquidation_in)
    transferred_value = cents(inputs.transferred_assets_and_rights_value_in)

    # Art. 5.b) ISD: el contribuyente es el donatario, y solo puede serlo una persona
    # física (con persona jurídica no hay contribuyente: art. 3.2 ISD).
    assert flag(result.obligation_to_pay_tax) == physical

    # Art. 4.1 ISD: la presunción exige la disminución acreditada y el incremento del
    # pariente dentro del plazo de prescripción del art. 25.
    article_4_1 = wealth_decrease and increase
    # Art. 4.2 ISD: la adquisición onerosa del ascendiente en nombre del menor, «a menos
    # que se pruebe la previa existencia de bienes o medios suficientes del menor».
    article_4_2 = minor_acquisition and not minor_prior_means

    assert flag(result.presumption_of_lucrative_transmission) == (
        article_4_1 or article_4_2
    )
    if minor_prior_means:
        # La prueba del menor rebate el supuesto del 4.2 y no toca el del 4.1.
        assert flag(result.presumption_of_lucrative_transmission) == article_4_1

    # Art. 4.2 ISD: la presunción cuantifica por el valor transmitido, con su signo (un
    # importe negativo es dato fuera de dominio del llamador y no se corrige).
    presumed_base = plain(result.presumed_taxable_base)
    if not physical:
        assert presumed_base is None
    elif article_4_2:
        assert presumed_base == transferred_value
    else:
        # Art. 4.1 ISD: presume el título y no fija importe, así que la base no se publica
        # como `$0` —un cero afirmaría una presunción de base nula— sino como ausente.
        assert presumed_base is None

    # Art. 4.2 ISD: el sujeto pasivo de la presunción es el descendiente menor; sin ella,
    # el donatario o favorecido del art. 5.b).
    if physical:
        assert label(result.taxpayer_kind) == (
            "MinorDescendantUnderArticle4Two" if article_4_2 else "DoneeOrFavouredParty"
        )
    else:
        assert label(result.taxpayer_kind) == "LegalEntityNotSubjectArticle3Two"

    # Art. 4.3 ISD: el trámite de audiencia se refiere a las presunciones ya existentes;
    # sin presunción no hay nada que comunicar y la salida es `true`.
    if article_4_1 or article_4_2:
        assert flag(result.presumption_duly_communicated) == communicated
    else:
        assert flag(result.presumption_duly_communicated)
    return result


# --------------------------------------------------------------------------- #
# W5-ISD-03 — base imponible (arts. 9.1.b, 9.2, 9.3, 16 y 17 ISD)
# --------------------------------------------------------------------------- #


@given(isd.donation_asset_value_inputs())
def test_isd_donation_asset_value_respects_the_valuation_rules(inputs):
    """Arts. 9.2 y 9.3 ISD: valor de mercado, valor declarado y valor de referencia.

    El art. 9.2 toma el de mercado «salvo que el declarado sea superior»; el 9.3
    sustituye ese valor por el de referencia catastral en el inmueble, y solo
    baja al mayor de declarado y mercado cuando el de referencia no existe o no
    puede certificarse.
    """
    result = taxable_base_module.isd_donation_asset_value(inputs)
    value = cents(result.asset_value)
    market = cents(inputs.market_value_in)
    declared = plain(inputs.declared_value_in)
    reference = plain(inputs.cadastral_reference_value_in)
    real_estate = flag(inputs.assets_are_real_estate_in)

    reference_certifiable = real_estate and reference is not None

    if reference_certifiable:
        # Art. 9.3 ISD: el valor de referencia es la base, y el declarado manda si es mayor.
        assert value >= reference
        if declared is not None:
            assert value >= declared
    else:
        # Art. 9.2 ISD: el valor de mercado, salvo que el declarado sea superior.
        assert value >= market
        if declared is None:
            assert value == market
        elif declared > market:
            assert value == declared


@given(
    isd.donation_asset_value_inputs(),
    st.integers(min_value=0, max_value=10_000_000),
)
def test_isd_donation_asset_value_is_monotone_in_the_market_value(inputs, delta):
    """Art. 9.2 ISD: un valor de mercado mayor no puede rebajar la base imponible."""
    lower = taxable_base_module.isd_donation_asset_value(inputs)
    higher = taxable_base_module.isd_donation_asset_value(
        rebuild(inputs, market_value_in=Money(cents(inputs.market_value_in) + delta))
    )
    assert cents(higher.asset_value) >= cents(lower.asset_value)


@given(isd.donation_deductible_amounts_inputs())
def test_isd_donation_deductible_amounts_require_article_12_and_article_17(inputs):
    """Arts. 16 y 17 ISD: qué cargas y deudas se deducen, y cuál genera devolución.

    La carga exige los requisitos del art. 12 y la deuda, derecho real sobre los
    bienes transmitidos y asunción fehaciente. El párrafo segundo del art. 17
    abre la devolución solo a la deuda garantizada **no** asumida.
    """
    result = taxable_base_module.isd_donation_deductible_amounts(inputs)
    charges = cents(inputs.charges_amount_in)
    debts = cents(inputs.debts_amount_in)
    charges_meet_article_12 = flag(inputs.charges_meet_article_12_requirements_in)
    secured = flag(inputs.debts_secured_by_real_rights_on_donated_assets_in)
    assumed = flag(inputs.donee_feasibly_assumed_debt_payment_in)
    deductible_charges = cents(result.deductible_charges)
    deductible_debts = cents(result.deductible_debts)
    refundable = cents(result.non_deductible_debt_amount)

    # Art. 16 ISD: sin los requisitos del art. 12 no se deduce nada; con ellos se deduce
    # el importe acreditado, conservando su signo (ADR 003 §4.1 y ADR 031 §1).
    assert deductible_charges == (charges if charges_meet_article_12 else 0)

    # Art. 17 ISD, párrafo primero: sin derecho real sobre los bienes donados no hay
    # deuda deducible, y el párrafo segundo tampoco abre devolución a esa deuda.
    if not secured:
        assert deductible_debts == 0
        assert refundable == 0

    if secured and assumed:
        assert deductible_debts == debts
        assert refundable == 0
    elif secured and not assumed:
        # Art. 17, párrafo segundo ISD: deuda garantizada no asumida, con derecho a
        # devolución de la porción de cuota correspondiente.
        assert deductible_debts == 0
        assert refundable == debts



@given(isd.donation_taxable_base_inputs())
def test_isd_donation_taxable_base_is_the_net_value_and_keeps_its_sign(inputs):
    """Art. 9.1.b) ISD: valor neto, sin suelo en `$0` y nunca por encima del valor.

    El precepto minora el valor de lo adquirido por las cargas y deudas
    deducibles y no acota el resultado en cero: unas cargas que superan el valor
    son un dato fuera de dominio del llamador y el *scope* no las corrige
    (ADR 003 §4.1 y §4.4, ADR 031 §1).
    """
    result = taxable_base_module.isd_donation_taxable_base(inputs)
    asset = cents(inputs.asset_value_in)
    charges = cents(inputs.deductible_charges_in)
    debts = cents(inputs.deductible_debts_in)
    base = cents(result.taxable_base)

    if charges == 0 and debts == 0:
        # Art. 9.1.b) ISD: sin minoraciones el valor neto es el valor de lo donado.
        assert base == asset

    if charges >= 0 and debts >= 0:
        # Art. 9.1.b) ISD: deducir no puede aumentar el valor neto.
        assert base <= asset

    if asset - charges - debts < 0:
        # El texto no ordena acotar la base en `$0`: la base negativa se publica tal cual.
        assert base < 0


@given(
    isd.donation_taxable_base_inputs(),
    st.integers(min_value=0, max_value=10_000_000),
)
def test_isd_donation_taxable_base_never_grows_with_the_deductible_amounts(
    inputs, delta
):
    """Art. 9.1.b) ISD: más carga deducible no puede elevar la base imponible."""
    lower = taxable_base_module.isd_donation_taxable_base(inputs)
    higher = taxable_base_module.isd_donation_taxable_base(
        rebuild(
            inputs,
            deductible_charges_in=Money(cents(inputs.deductible_charges_in) + delta),
        )
    )
    assert cents(higher.taxable_base) <= cents(lower.taxable_base)


# --------------------------------------------------------------------------- #
# W5-ISD-04 — reducciones de la donación (arts. 20.1, 20.5, 20.6, 20.7 ISD y
# art. 48.1 de la Ley 22/2009).
# --------------------------------------------------------------------------- #


@given(isd.family_business_reduction_inputs())
def test_isd_family_business_reduction_requires_every_condition_of_article_20_6(
    inputs,
):
    """Art. 20.6 ISD: la reducción del 95 por 100 exige el parentesco y las tres letras.

    Se comprueban los requisitos como frontera —todas las condiciones concurren
    («siempre que concurran las condiciones siguientes»)— y el importe **al
    céntimo**: el 95 por 100 del valor de adquisición se recalcula en
    `legal_95()` con aritmética entera y el redondeo al céntimo se hace aquí, no
    se toma del motor. Una banda del 90 al 100 por 100 dejaba pasar los mutantes
    del 94, del 96 y del 100 por 100.
    """
    result = reductions_module.isd_family_business_donation_reduction(inputs)
    applies = flag(result.family_business_reduction_applies)
    reduction = cents(result.family_business_reduction)
    value = cents(inputs.donated_business_acquisition_value_in)
    age = int(inputs.donor_completed_age_in)
    relationship = flag(inputs.donee_relationship_within_allowed_degrees_in)
    wealth_tax_exemption = flag(
        inputs.assets_covered_by_wealth_tax_business_exemption_in
    )
    disability = flag(inputs.donor_permanent_absolute_or_greater_disability_in)
    ceased = flag(inputs.donor_ceased_director_functions_and_remuneration_in)
    keeps = flag(inputs.donee_keeps_assets_and_wealth_tax_exemption_in)

    # Art. 20.6 ISD: parentesco del donatario, letras a) (65 años **o** incapacidad), b) y c).
    assert applies == (
        relationship
        and wealth_tax_exemption
        and (age >= 65 or disability)
        and ceased
        and keeps
    )

    # Art. 20.6 ISD: «en favor del cónyuge, descendientes o adoptados» es parte del
    # supuesto; fuera de esos grados no hay reducción (ADR 031 §3.1 y §3.2).
    if not relationship:
        assert not applies
        assert reduction == 0

    # Art. 20.6.a) ISD: «sesenta y cinco o más años» o incapacidad permanente absoluta
    # o de gran invalidez; con 64 años cumplidos y sin incapacidad no hay reducción.
    if age < 65 and not disability:
        assert not applies
        assert reduction == 0

    # Art. 20.6, oración principal, y letras b) y c): sin la exención del art. 4.8 de la
    # Ley 19/1991, sin cesar en la dirección o sin mantener lo adquirido, tampoco.
    if not wealth_tax_exemption or not ceased or not keeps:
        assert reduction == 0

    # Art. 20.6 ISD: «una reducción [...] del 95 por 100 del valor de adquisición».
    # Con las condiciones cumplidas el importe es ese producto al céntimo; sin
    # ellas, cero. El valor legal exacto —no una banda— es lo que descarta los
    # porcentajes vecinos.
    expected = legal_95(value)
    assert reduction == (expected if applies else 0)


@given(isd.historical_heritage_reduction_inputs())
def test_isd_historical_heritage_reduction_requires_the_conditions_of_article_20_7(
    inputs,
):
    """Art. 20.7 ISD: la misma reducción, con las letras a) y c) y los requisitos propios.

    El apartado 7 no exige el cese en las funciones de dirección del 20.6.b) —no lo
    nombra— y añade el parentesco del donatario y que los bienes estén integrados
    en el Patrimonio Histórico. El importe se recalcula al céntimo con el mismo
    95 por 100 del apartado 6 (`legal_95`), que el precepto extiende a estos bienes.
    """
    result = reductions_module.isd_historical_heritage_donation_reduction(inputs)
    applies = flag(result.historical_heritage_reduction_applies)
    reduction = cents(result.historical_heritage_reduction)
    value = cents(inputs.donated_cultural_assets_value_in)
    age = int(inputs.donor_completed_age_in)
    relationship = flag(inputs.donee_relationship_within_allowed_degrees_in)
    protection = flag(inputs.assets_covered_by_historical_heritage_protection_in)
    disability = flag(inputs.donor_permanent_absolute_or_greater_disability_in)
    keeps = flag(inputs.donee_keeps_assets_and_wealth_tax_exemption_in)

    # Art. 20.7 ISD, que se remite al 20.6.a) y c): edad o incapacidad, y mantenimiento.
    assert applies == (
        relationship and protection and (age >= 65 or disability) and keeps
    )

    # Art. 20.7 ISD: sin estar integrados en el Patrimonio Histórico no hay reducción,
    # aunque el donatario sea el cónyuge o un descendiente.
    if not protection:
        assert not applies
        assert reduction == 0

    if not relationship or (age < 65 and not disability) or not keeps:
        assert not applies
        assert reduction == 0

    # Art. 20.7 ISD: el 95 por 100 del valor de los bienes culturales, al céntimo
    # (misma regla de redondeo que el apartado 6); sin condiciones, cero.
    assert reduction == (legal_95(value) if applies else 0)


@given(isd.family_business_reduction_pair_inputs())
def test_isd_family_business_reduction_is_monotone_in_the_donated_value(inputs):
    """Art. 20.6 ISD: con los mismos hechos, un valor mayor nunca reduce menos.

    Invariante metamórfico: el 95 por 100 es creciente en el valor de
    adquisición, así que duplicar el hecho y subir el importe no puede rebajar
    la reducción —y el redondeo al céntimo no puede moverla en más de un
    céntimo por cada céntimo de valor añadido—. La calificación (`applies`) no
    depende del importe: solo de los hechos del llamador.
    """
    lower, higher = inputs
    lower_result = reductions_module.isd_family_business_donation_reduction(lower)
    higher_result = reductions_module.isd_family_business_donation_reduction(higher)
    lower_reduction = cents(lower_result.family_business_reduction)
    higher_reduction = cents(higher_result.family_business_reduction)
    lower_value = cents(lower.donated_business_acquisition_value_in)
    higher_value = cents(higher.donated_business_acquisition_value_in)

    assert flag(lower_result.family_business_reduction_applies) == flag(
        higher_result.family_business_reduction_applies
    )
    assert lower_value <= higher_value
    assert lower_reduction <= higher_reduction
    # Un céntimo más de valor añade como mucho un céntimo de reducción (95 %).
    assert higher_reduction - lower_reduction <= higher_value - lower_value


@given(isd.donation_base_reductions_inputs())
def test_isd_donation_reductions_never_make_the_liquidable_base_negative(inputs):
    """Art. 20 ISD: la base liquidable no puede ser negativa ni superar la imponible.

    Es el suelo que el precepto sí manda —a diferencia del art. 9.1.b)—: la
    liquidable se queda en `$0` cuando las reducciones agotan la imponible, y el
    orden del art. 20.1 (Estado y después Comunidad) no puede subirla.
    """
    result = reductions_module.isd_donation_taxable_base_reductions(inputs)
    before = cents(inputs.taxable_base_before_reductions_in)
    after_state = cents(result.taxable_base_after_state_reductions)
    base = cents(result.taxable_base)

    # Art. 20 ISD: ni la base liquidable ni el paso intermedio pueden ser negativos.
    assert base >= 0
    assert after_state >= 0

    # Art. 20.1 ISD: las reducciones minoran; la liquidable nunca supera la imponible.
    assert base <= max(0, before)

    # Art. 20.1 ISD: las autonómicas se practican sobre lo que dejan las estatales.
    assert base <= after_state

    if before <= 0:
        # Sin base imponible positiva no hay nada que reducir: la liquidable es `$0`.
        assert base == 0

    if not inputs.state_reductions_in and not inputs.regional_reductions_in:
        # Art. 20.5 ISD: sin reducciones que practicar, la liquidable coincide con la
        # imponible cuando esta es positiva.
        assert base == max(0, before)


@given(isd.donation_base_reductions_inputs())
def test_isd_donation_reductions_ignore_regional_lists_that_do_not_apply(inputs):
    """Art. 20.5 ISD: las reducciones autonómicas solo se practican si son aplicables.

    «Si la Comunidad Autónoma no hubiese regulado las reducciones [...] o no
    resultase aplicable a los sujetos pasivos la normativa propia de la
    Comunidad, la base liquidable coincidirá, en todo caso, con la imponible»,
    salvo los apartados 6 y 7, que son estatales.
    """
    result = reductions_module.isd_donation_taxable_base_reductions(inputs)
    applies = flag(result.regional_reductions_apply)

    # Art. 20.5 ISD y art. 48.1 de la Ley 22/2009: las dos condiciones, a la vez.
    assert applies == (
        flag(inputs.regional_reductions_regulated_in)
        and flag(inputs.regional_regulation_applicable_in)
    )

    if not applies:
        # Sin reducciones autonómicas practicables, la lista autonómica no toca la base.
        without_regional = reductions_module.isd_donation_taxable_base_reductions(
            rebuild(inputs, regional_reductions_in=Array([]))
        )
        assert cents(result.taxable_base) == cents(without_regional.taxable_base)
        assert cents(result.taxable_base_after_state_reductions) == cents(
            without_regional.taxable_base_after_state_reductions
        )


@given(
    st.integers(min_value=0, max_value=200_000_000),
    st.integers(min_value=0, max_value=200_000_000),
    st.integers(min_value=0, max_value=200_000_000),
)
def test_isd_donation_reductions_add_up_regardless_of_the_article_20_1_order(
    before_cents, state_cents, regional_cents
):
    """Art. 20.1 ISD: primero el Estado y después la Comunidad, con el mismo total.

    El orden del precepto reparte la minoración, no la multiplica: la base
    liquidable solo depende de la suma de reducciones practicables y del tope de
    la base imponible. Dos repartos del mismo total tienen que dar el mismo
    resultado, y ninguno puede dejar la base por debajo de `$0`.
    """
    split = reductions_module.isd_donation_taxable_base_reductions(
        isd.base_reductions(
            before_cents,
            state=(isd.reduction_of(state_cents, isd.STATE_ORIGIN),),
            regional=(isd.reduction_of(regional_cents, isd.REGIONAL_OWN_ORIGIN),),
        )
    )
    all_state = reductions_module.isd_donation_taxable_base_reductions(
        isd.base_reductions(
            before_cents,
            state=(isd.reduction_of(state_cents + regional_cents, isd.STATE_ORIGIN),),
        )
    )

    assert cents(split.taxable_base) == cents(all_state.taxable_base)
    assert cents(split.taxable_base) == max(
        0, before_cents - state_cents - regional_cents
    )


@given(
    st.integers(min_value=0, max_value=200_000_000),
    st.integers(min_value=0, max_value=200_000_000),
    st.integers(min_value=0, max_value=200_000_000),
    st.integers(min_value=0, max_value=200_000_000),
)
def test_isd_regional_improvement_replaces_the_state_reduction_of_the_community(
    before_cents, state_cents, regional_cents, replaced_cents
):
    """Art. 48.1.a) de la Ley 22/2009: la mejora autonómica sustituye, no acumula.

    Lo que la reducción autonómica declara como importe estatal sustituido deja
    de restarse como reducción estatal: aumentar ese importe nunca puede bajar
    la base liquidable, y sin normativa autonómica aplicable el dato se ignora.
    """
    def result(replaced: int | None, regional_applies: bool) -> int:
        return cents(
            reductions_module.isd_donation_taxable_base_reductions(
                isd.base_reductions(
                    before_cents,
                    state=(isd.reduction_of(state_cents, isd.STATE_ORIGIN),),
                    regional=(
                        isd.reduction_of(
                            regional_cents,
                            isd.REGIONAL_IMPROVEMENT_ORIGIN,
                            replaced,
                        ),
                    ),
                    regional_applies=regional_applies,
                )
            ).taxable_base
        )

    # Art. 48.1.a): la mejora sustituye a la reducción estatal en esa Comunidad.
    assert result(replaced_cents, True) >= result(None, True)

    # Art. 20.5 ISD: si la normativa autonómica no se aplica, la sustitución no existe.
    assert result(replaced_cents, False) == result(None, False)


# --------------------------------------------------------------------------- #
# W5-ISD-05 — tarifa estatal y coeficiente multiplicador (arts. 21 y 22 ISD)
# --------------------------------------------------------------------------- #


@given(isd.state_tariff_inputs())
def test_isd_state_tariff_only_applies_in_the_cases_of_articles_21_2_and_21_3(inputs):
    """Arts. 21.2 y 21.3 ISD: cuándo rige la escala estatal y qué cuota publica.

    La escala estatal rige si la Comunidad no aprobó la suya, si su normativa no
    resulta aplicable o en los tres supuestos del art. 21.3 (obligación real,
    inmueble en el extranjero y no residentes). Cuando rige la autonómica, este
    *scope* publica `$0` como «la tarifa estatal no rige».
    """
    result = tariff_module.isd_state_tariff(inputs)
    gross = cents(result.gross_tax)
    base = cents(inputs.taxable_base_in)

    state_tariff_applies = (
        not flag(inputs.regional_scale_approved_in)
        or not flag(inputs.regional_regulation_applicable_in)
        or flag(inputs.real_obligation_to_contribute_in)
        or flag(inputs.real_estate_located_abroad_in)
        or flag(inputs.taxpayer_or_donor_not_resident_in)
    )

    # Art. 21 ISD: la cuota íntegra de una escala nunca es negativa.
    assert gross >= 0

    if not state_tariff_applies:
        # Art. 21.1 ISD: la cuota es la de la escala autonómica, que no publica este scope.
        assert gross == 0

    if base <= 0:
        # Ninguna escala progresiva grava una base liquidable no positiva.
        assert gross == 0

    # Art. 21.2 ISD: la tabla del BOE tiene 16 tramos y el último deja la amplitud en
    # blanco («En adelante»), que es `Absent` en `state_scale`.
    assert len(result.state_scale) == 16
    assert plain(result.state_scale[-1].bracket_width) is None

    if state_tariff_applies and base > 0:
        # Art. 21.2 ISD: el tipo del primer tramo es el 7,65 por 100 y el del último el
        # 34 por 100, y una escala progresiva de tipos no decrecientes tiene siempre un
        # tipo medio entre los dos. Las dos cotas encierran la cuota sin recalcular la
        # tabla; el margen de 16 céntimos cubre el redondeo al céntimo de cada uno de
        # los 16 tramos (ADR 003 §3.c y §3.d).
        assert gross <= base * 34 // 100 + 16
        assert gross >= base * 765 // 10000 - 16


@given(isd.state_tariff_inputs(), st.integers(min_value=0, max_value=50_000_000))
def test_isd_state_tariff_is_monotone_in_the_taxable_base(inputs, delta):
    """Art. 21.2 ISD: una base liquidable mayor no puede pagar menos cuota íntegra.

    La escala es progresiva por tramos y todos sus tipos son positivos, así que
    la cuota es no decreciente en la base; el fallo típico de una transcripción es
    un tramo mal encadenado, que rompe la monotonía.
    """
    lower = tariff_module.isd_state_tariff(inputs)
    higher = tariff_module.isd_state_tariff(
        rebuild(
            inputs, taxable_base_in=Money(cents(inputs.taxable_base_in) + delta)
        )
    )
    assert cents(higher.gross_tax) >= cents(lower.gross_tax)


@given(
    isd.multiplier_coefficient_inputs(),
    st.sampled_from(isd.GROUPS),
    st.sampled_from(isd.GROUPS),
)
def test_isd_multiplier_coefficient_grows_with_the_distance_of_the_relationship(
    inputs, first_group, second_group
):
    """Art. 22.2 ISD: el coeficiente depende del grupo de parentesco y del patrimonio.

    Con el mismo patrimonio preexistente y la misma cuota íntegra, un grupo más
    lejano nunca paga menos: la tabla del precepto crece del grupo I al IV. En el
    primer tramo de patrimonio (hasta 402.678,11) los grupos I y II se quedan en
    1,0000, que es el ancla literal del precepto.
    """
    def coefficient(group):
        return tariff_module.isd_multiplier_coefficient(
            rebuild(inputs, relationship_group_in=group)
        ).multiplier_coefficient

    first = ratio(coefficient(first_group))
    second = ratio(coefficient(second_group))

    # Art. 22.2 ISD: el coeficiente multiplicador es siempre positivo.
    assert first > 0
    assert second > 0

    # El runtime no deja usar sus enumeraciones como clave de un `dict`, así que el
    # orden del art. 22.2 se resuelve por el nombre del constructor.
    order = [label(group) for group in isd.GROUPS]
    if order.index(label(first_group)) < order.index(label(second_group)):
        # Art. 22.1 y 22.2 ISD: a mayor distancia en el parentesco, mayor coeficiente.
        assert first <= second

    # Art. 22.2 ISD, tabla estatal: en el primer tramo de patrimonio preexistente
    # —hasta 402.678,11— los grupos I y II se quedan en 1,0000 y los otros dos, por
    # encima; es el ancla literal del primer tramo, no una fórmula recalculada.
    if cents(inputs.preexisting_wealth_in) <= 40_267_811:
        tiers = [ratio(coefficient(group)) for group in isd.GROUPS]
        assert tiers[0] == tiers[1]
        assert tiers[2] >= tiers[1]
        assert tiers[3] >= tiers[2]


@given(
    isd.multiplier_coefficient_inputs(),
    st.integers(min_value=0, max_value=100_000_000),
)
def test_isd_multiplier_coefficient_never_decreases_with_preexisting_wealth(
    inputs, delta
):
    """Art. 22.2 ISD: la tabla de tramos del patrimonio preexistente es no decreciente.

    Un patrimonio preexistente mayor nunca puede abaratar el coeficiente; el
    techo mal transcrito de un tramo sí lo abarataría y este test lo caza.
    """
    lower = tariff_module.isd_multiplier_coefficient(inputs)
    higher = tariff_module.isd_multiplier_coefficient(
        rebuild(
            inputs,
            preexisting_wealth_in=Money(cents(inputs.preexisting_wealth_in) + delta),
        )
    )
    assert ratio(higher.multiplier_coefficient) >= ratio(lower.multiplier_coefficient)


@given(isd.multiplier_coefficient_inputs())
def test_isd_multiplier_liability_bounds_and_the_excess_of_the_state_table(inputs):
    """Arts. 22.1 y 22.2 ISD: cuota tributaria, reducción del exceso y sus cotas.

    La cuota del art. 22.1 es la íntegra por el coeficiente y nunca negativa; la
    reducción del exceso del párrafo último del art. 22.2 solo opera cuando rige
    la tabla estatal de coeficientes y no puede dejar la cuota por debajo de cero
    ni por encima del producto sin reducir.
    """
    result = tariff_module.isd_multiplier_coefficient(inputs)
    liability = cents(result.tax_liability)
    with_multiplier = cents(result.tax_with_multiplier)
    excess = cents(result.excess_reduction)

    # Art. 22.1 y 22.2 ISD: la cuota tributaria nunca es negativa.
    assert liability >= 0
    assert excess >= 0

    # Art. 22.2 ISD: con la tabla autonómica aprobada y aplicable no hay reducción estatal
    # del exceso, porque la regla que rige es la de la Comunidad (ADR 031 §5.3).
    if flag(inputs.regional_coefficients_approved_in) and flag(
        inputs.regional_regulation_applicable_in
    ):
        assert excess == 0

    if with_multiplier >= 0:
        # Art. 22.2 ISD: el exceso minora el producto, no lo aumenta.
        assert liability <= with_multiplier


@given(
    isd.multiplier_coefficient_inputs(),
    st.integers(min_value=0, max_value=100_000_000),
)
def test_isd_multiplier_liability_never_drops_when_the_gross_tax_grows(inputs, delta):
    """Art. 22.1 ISD: una cuota íntegra mayor no puede dar una cuota tributaria menor.

    El coeficiente del art. 22.2 es mayor que el inmediato inferior, así que la
    cuota crece con la íntegra incluso en la zona donde opera la reducción del
    exceso. El margen de dos céntimos cubre los dos productos que redondean una
    sola vez al céntimo (ADR 003 §3.c.2).
    """
    lower = tariff_module.isd_multiplier_coefficient(inputs)
    higher = tariff_module.isd_multiplier_coefficient(
        rebuild(inputs, gross_tax_in=Money(cents(inputs.gross_tax_in) + delta))
    )
    assert cents(higher.tax_liability) >= cents(lower.tax_liability) - 2


@given(
    st.sampled_from(isd.GROUPS),
    st.integers(min_value=0, max_value=2_000_000),
    st.sampled_from(isd.PREEXISTING_WEALTH_CEILINGS_CENTS),
)
def test_isd_multiplier_excess_reduction_keeps_the_liability_continuous(
    group, gross_cents, ceiling_cents
):
    """Art. 22.2 ISD, párrafo último: la cuota no salta al cambiar de tramo.

    La reducción del exceso existe para que, al cruzar el techo de un tramo de
    patrimonio preexistente, la cuota tributaria crezca como mucho el importe en
    que el patrimonio excede del techo —un céntimo aquí— y no de golpe por el
    salto del coeficiente. Sin la regla, el salto sería
    `cuota_íntegra × (coeficiente − coeficiente anterior)`: con una cuota de
    1.000 € y el grupo IV, 100 €. Es la propiedad que distingue «la regla está
    leída» de «la regla no está», y la que el propio módulo cita como prueba.
    """
    def liability(wealth_cents: int) -> int:
        return cents(
            tariff_module.isd_multiplier_coefficient(
                tariff_module.IsdMultiplierCoefficientIn(
                    relationship_group_in=group,
                    preexisting_wealth_in=Money(wealth_cents),
                    regional_coefficients_approved_in=Bool(False),
                    regional_regulation_applicable_in=Bool(False),
                    gross_tax_in=Money(gross_cents),
                )
            ).tax_liability
        )

    # El importe exactamente igual al techo pertenece al tramo inferior (ADR 003 §1.2),
    # así que el céntimo siguiente es el que cruza. El margen de dos céntimos cubre los
    # dos productos que redondean al céntimo por separado (ADR 003 §3.c.2).
    below = liability(ceiling_cents)
    above = liability(ceiling_cents + 1)
    assert 0 <= above - below <= 2


# --------------------------------------------------------------------------- #
# Ruta vertical (W5-ISD-03 → W5-ISD-04 → W5-ISD-05) y reproducibilidad
# --------------------------------------------------------------------------- #


def _liability(market_cents: int, charges_cents: int, reduction_cents: int) -> int:
    """Cuota tributaria de una donación a lo largo de la ruta vertical del impuesto.

    Encadena los cinco módulos como lo hace el llamador: valor del bien (art. 9),
    valor neto (art. 9.1.b), reducciones del art. 20 con la tabla estatal y tarifa
    estatal con el coeficiente del grupo I (arts. 21 y 22). No recalcula ninguna
    tabla: cada paso es la llamada al *scope* que la publica.
    """
    asset = taxable_base_module.isd_donation_asset_value(
        taxable_base_module.IsdDonationAssetValueIn(
            market_value_in=Money(market_cents),
            declared_value_in=Option(None),
            assets_are_real_estate_in=Bool(False),
            cadastral_reference_value_in=Option(None),
        )
    )
    net = taxable_base_module.isd_donation_taxable_base(
        taxable_base_module.IsdDonationTaxableBaseIn(
            asset_value_in=asset.asset_value,
            deductible_charges_in=Money(charges_cents),
            deductible_debts_in=Money(0),
        )
    )
    reduced = reductions_module.isd_donation_taxable_base_reductions(
        isd.base_reductions(
            cents(net.taxable_base),
            state=(isd.reduction_of(reduction_cents, isd.STATE_ORIGIN),),
        )
    )
    tariff = tariff_module.isd_state_tariff(
        tariff_module.IsdStateTariffIn(
            taxable_base_in=reduced.taxable_base,
            regional_scale_approved_in=Bool(False),
            regional_regulation_applicable_in=Bool(False),
            real_obligation_to_contribute_in=Bool(False),
            real_estate_located_abroad_in=Bool(False),
            taxpayer_or_donor_not_resident_in=Bool(False),
        )
    )
    multiplier = tariff_module.isd_multiplier_coefficient(
        tariff_module.IsdMultiplierCoefficientIn(
            relationship_group_in=isd.GROUP_I,
            preexisting_wealth_in=Money(0),
            regional_coefficients_approved_in=Bool(False),
            regional_regulation_applicable_in=Bool(False),
            gross_tax_in=tariff.gross_tax,
        )
    )
    return cents(multiplier.tax_liability)


@given(
    st.integers(min_value=0, max_value=500_000_000),
    st.integers(min_value=0, max_value=200_000_000),
    st.integers(min_value=0, max_value=200_000_000),
)
def test_isd_vertical_route_is_monotone_from_the_net_value_to_the_liability(
    market_cents, charges_cents, reduction_cents
):
    """Arts. 9, 20, 21 y 22 ISD: la cadena completa no premia a quien deduce más.

    Más cargas deducibles o más reducción practicada nunca pueden aumentar la
    cuota de la donación, y la cuota nunca es negativa. Es la propiedad que
    protege la ruta vertical completa, no un módulo aislado.
    """
    reference = _liability(market_cents, 0, 0)
    with_charges = _liability(market_cents, charges_cents, 0)
    with_reduction = _liability(market_cents, 0, reduction_cents)

    assert reference >= 0
    # Art. 9.1.b) y art. 20 ISD: deducir de la base no puede encarecer la donación.
    assert with_charges <= reference
    assert with_reduction <= reference


@given(isd.donation_base_reductions_inputs())
def test_isd_scopes_are_deterministic_and_reproducible(inputs):
    """Los *scope* del ISD son funciones puras del llamador, dos veces igual.

    Un resultado que cambie entre dos llamadas idénticas —estado escondido,
    orden de evaluación, mutación de la entrada— hace irreproducible cualquier
    contraejemplo que encuentre el fuzzing, así que la reproducibilidad se prueba
    como una propiedad más.
    """
    first = reductions_module.isd_donation_taxable_base_reductions(inputs)

    # Otra llamada intercalada sobre el mismo paquete, para descartar estado compartido.
    family_business = reductions_module.isd_family_business_donation_reduction(
        reductions_module.IsdFamilyBusinessDonationReductionIn(
            donee_relationship_within_allowed_degrees_in=Bool(True),
            donated_business_acquisition_value_in=Money(100_000_00),
            donor_completed_age_in=Integer(65),
            donor_permanent_absolute_or_greater_disability_in=Bool(False),
            donor_ceased_director_functions_and_remuneration_in=Bool(True),
            donee_keeps_assets_and_wealth_tax_exemption_in=Bool(True),
            assets_covered_by_wealth_tax_business_exemption_in=Bool(True),
        )
    )
    assert flag(family_business.family_business_reduction_applies)

    second = reductions_module.isd_donation_taxable_base_reductions(inputs)

    # Y una copia nueva de la misma entrada, construida campo a campo.
    third = reductions_module.isd_donation_taxable_base_reductions(rebuild(inputs))

    assert plain(first) == plain(second)
    assert plain(first) == plain(third)


@given(estate=isd.isd_money(), addition=isd.isd_money(), share=st.integers(0, 100))
def test_isd_inheritance_share_and_individual_additions(estate, addition, share):
    """Art. 9.1.a LISD. La adición individual no se prorratea con el caudal."""
    module = _bridge.isd_module("Isd_inheritance_taxable_base")
    result = module.isd_inheritance_taxable_base(module.IsdInheritanceTaxableBaseIn(
        gross_estate_in=estate, household_effects_basis_in=Money(0),
        declared_household_effects_in=Option(None), proven_household_effects_in=Option(None),
        surviving_spouse_home_cadastral_value_in=Option(None), proven_spouse_allocation_in=Option(None),
        common_additions_in=Money(0), deductible_charges_in=Money(0), deductible_debts_in=Money(0),
        deductible_expenses_in=Money(0), inheritance_share_in=Decimal(share, 100),
        individual_additions_in=addition, accumulated_life_insurance_in=Money(0),
    ))
    assert cents(result.household_effects) == 0
    assert cents(result.net_estate) == cents(estate)
    assert cents(result.taxable_base) == (cents(estate) * share + 50) // 100 + cents(addition)


@given(base=isd.isd_money(), group=isd.relationship_group(), age=st.integers(0, 20))
def test_isd_inheritance_reductions_and_floor(base, group, age):
    """Art. 20.2.a LISD. Reducción por parentesco sin otras reducciones."""
    module = _bridge.isd_module("Isd_inheritance_reductions")
    disability = _bridge.isd_module("Fiscal_types").DisabilityLevel
    result = module.isd_inheritance_reductions(module.IsdInheritanceReductionsIn(
        taxable_base_in=base, relationship_group_in=group, completed_age_in=Integer(age),
        taxpayer_disability_level_in=disability(disability.Code.None__1, Unit()),
        eligible_life_insurance_in=Money(0), transitional_insurance_relief_applies_in=Bool(False),
        exceptional_life_insurance_in=Money(0), habitual_home_value_in=Money(0),
        home_direct_relative_or_spouse_in=Bool(False), collateral_relative_in=Bool(False),
        cohabitation_years_in=Integer(0), home_retention_met_in=Bool(False),
        exempt_business_value_in=Money(0), business_relative_eligible_in=Bool(False),
        business_retention_met_in=Bool(False),
    ))
    reduction = {
        "GroupI": min(4_785_859, 1_595_687 + (21 - age) * 399_072),
        "GroupII": 1_595_687, "GroupIII": 799_346, "GroupIV": 0,
    }[label(group)]
    assert cents(result.relationship_reduction) == reduction
    assert cents(result.taxable_base_after_state_reductions) == max(0, cents(base) - reduction)
