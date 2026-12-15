"""Estrategias de Hypothesis del shard `isd` (Oleada 5, paquete `isd_2026`).

Cubre los cinco módulos estatales del ISD que la ruta vertical tiene
implementados y auditados —`W5-ISD-01` a `W5-ISD-05`— y solo esos: la capa
autonómica del impuesto (`Galicia_isd_*`, `Isd_madrid_*` de `ccaa_2026`) y los
stubs de la oleada no entran aquí, porque un módulo sin implementar no puede
producir un verde honesto.

Fronteras. `ISD_THRESHOLDS_CENTS` reúne los importes que el texto usa como
corte y `ISD_BOUNDARIES` los abre en los tres puntos de `AGENTS.md` §3.3 que
dependen del umbral —`u-0.01`, `u` y `u+0.01`—; el cuarto, `$0`, ya está en
`ISD_THRESHOLDS_CENTS`. Es la misma convención que aplica
`strategies._boundaries` a los umbrales de la Oleada 1:

- art. 21.2 ISD: límite inferior de cada uno de los 16 tramos de la tarifa
  estatal (7.993,46 … 797.555,08), que es donde la escala cambia de tipo;
- art. 22.2 ISD: techo de cada tramo de patrimonio preexistente
  (402.678,11 / 2.007.380,43 / 4.020.770,98), que es donde cambia el
  coeficiente multiplicador;
- art. 20.6 y 20.7 ISD: el corte de los 65 años del donante, que se sortea como
  entero (`completed_age`) con 64, 65 y 66 pegados al umbral.

Los importes se sortean con un solo `integer` mapeado —el truco de
`strategies._sample`, repetido aquí en `_sample` para no arrastrar el paquete
`lirpf_2026`—, así que cada perfil cuesta un sorteo por importe, y las
fronteras que se mezclan son solo las del ISD (más las que pida cada `scope`).

Dominios. Los *scope* del ISD reciben hechos del llamador (booleanos), importes
con signo y listas de reducciones. Los importes entran con signo a propósito
(`edge_class negative_money`): el art. 9.1.b) no acota la base en cero, el
art. 17 conserva el signo de la deuda y el art. 20.1 acota cada sumando. Los
contadores y las listas van de 0 a 3 elementos (`empty_and_singleton_list`),
que es el reparto del resto del fuzzing.
"""

from __future__ import annotations

from hypothesis import strategies as st

import _bridge

# Solo el paquete del shard: deja `catala_runtime` y `isd_2026` importables sin
# exigir los artefactos de las otras oleadas (ver `_bridge.ensure`).
_bridge.ensure(_bridge.ISD_PACKAGE)

from catala_runtime import Array, Bool, Integer, Money, Option, Unit  # noqa: E402

transfer_module = _bridge.isd_module("Isd_transfer_and_taxable_event")
taxpayer_module = _bridge.isd_module("Isd_donation_taxpayer")
taxable_base_module = _bridge.isd_module("Isd_donation_taxable_base")
reductions_module = _bridge.isd_module("Isd_donation_reductions")
tariff_module = _bridge.isd_module("Isd_state_tariff_and_tax")

IsdTransferNature = transfer_module.IsdTransferNature
IsdDonationTaxpayerKind = taxpayer_module.IsdDonationTaxpayerKind
IsdReductionOrigin = reductions_module.IsdReductionOrigin
IsdDonationReduction = reductions_module.IsdDonationReduction
IsdRelationshipGroup = tariff_module.IsdRelationshipGroup

# Art. 21.2 ISD: límite inferior de cada tramo de la escala estatal, en céntimos.
TARIFF_FLOORS_CENTS: tuple[int, ...] = (
    799_346,  # 7.993,46
    1_598_091,  # 15.980,91
    2_396_836,  # 23.968,36
    3_195_581,  # 31.955,81
    3_994_326,  # 39.943,26
    4_793_072,  # 47.930,72
    5_591_817,  # 55.918,17
    6_390_562,  # 63.905,62
    7_189_307,  # 71.893,07
    7_988_052,  # 79.880,52
    11_975_767,  # 119.757,67
    15_963_483,  # 159.634,83
    23_938_913,  # 239.389,13
    39_877_754,  # 398.777,54
    79_755_508,  # 797.555,08
)

# Art. 22.2 ISD: techo de los tramos de patrimonio preexistente, en céntimos.
PREEXISTING_WEALTH_CEILINGS_CENTS: tuple[int, ...] = (
    40_267_811,  # 402.678,11
    200_738_043,  # 2.007.380,43
    402_077_098,  # 4.020.770,98
)

ISD_THRESHOLDS_CENTS: tuple[int, ...] = (
    0,
    1,
    99,
    100,
    101,
    *TARIFF_FLOORS_CENTS,
    *PREEXISTING_WEALTH_CEILINGS_CENTS,
)

# Los cuatro puntos de AGENTS.md §3.3 para cada umbral del impuesto.
ISD_BOUNDARIES: tuple[int, ...] = tuple(
    amount + delta for amount in ISD_THRESHOLDS_CENTS for delta in (-1, 0, 1)
)

# Grupos de parentesco del art. 22.2 ISD (`IsdRelationshipGroup`).
GROUP_I = IsdRelationshipGroup(IsdRelationshipGroup.Code.GroupI, Unit())
GROUP_II = IsdRelationshipGroup(IsdRelationshipGroup.Code.GroupII, Unit())
GROUP_III = IsdRelationshipGroup(IsdRelationshipGroup.Code.GroupIII, Unit())
GROUP_IV = IsdRelationshipGroup(IsdRelationshipGroup.Code.GroupIV, Unit())

GROUPS = (GROUP_I, GROUP_II, GROUP_III, GROUP_IV)

# Orígenes de la reducción (art. 48.1 de la Ley 22/2009).
STATE_ORIGIN = IsdReductionOrigin(IsdReductionOrigin.Code.State, Unit())
REGIONAL_OWN_ORIGIN = IsdReductionOrigin(IsdReductionOrigin.Code.RegionalOwn, Unit())
REGIONAL_IMPROVEMENT_ORIGIN = IsdReductionOrigin(
    IsdReductionOrigin.Code.RegionalImprovementOfStateReduction, Unit()
)

# Las naturalezas que el art. 3.1 ISD grava y las que deja fuera. Se declaran
# aquí como datos del texto —no como resultado del motor— para que los tests
# puedan afirmar sobre la sujeción sin copiar la tabla del módulo.
GRATUITOUS_NATURES: tuple[str, ...] = (
    "LucrativeInterVivos",
    "RemuneratoryInterVivos",
    "OtherGratuitousInterVivos",
    "SuccessionOrLifeInsurance",
)
NON_TAXED_NATURES: tuple[str, ...] = ("PayableServicePayment", "OnerousTransmission")
DONATION_NATURES: tuple[str, ...] = ("LucrativeInterVivos", "RemuneratoryInterVivos")

# Tope de importe de los escenarios del impuesto: 10.000.000 € por magnitud, que
# deja muy por encima el último tramo de patrimonio preexistente (4.020.770,98).
MAX_CENTS = 1_000_000_000


def _sample(
    offset: int, span: int, special: tuple[int, ...], convert
) -> st.SearchStrategy:
    """Un solo sorteo de `integer` que cubre las fronteras y el resto del rango.

    Es el mismo truco que `strategies._sample` de la Oleada 1 —un `integer`
    mapeado en vez de `one_of`—, pero se implementa aquí a propósito: importar
    `strategies` arrastraría el paquete `lirpf_2026` al shard `isd`, que solo
    debe exigir `isd_2026` (más el runtime). Hypothesis gasta un sorteo por
    estrategia encadenada y con `one_of` cada importe costaba dos.
    """

    def convert_raw(value: int):
        if value < len(special):
            return convert(special[value])
        return convert(offset + value - len(special))

    return st.integers(min_value=0, max_value=len(special) + span - 1).map(convert_raw)


def isd_money(
    min_cents: int = 0, max_cents: int = MAX_CENTS, extra: tuple[int, ...] = ()
) -> st.SearchStrategy:
    """Importe en céntimos con las fronteras del ISD (y las que pida el *scope*)."""
    thresholds = sorted(
        {
            value
            for value in (*ISD_BOUNDARIES, *extra)
            if min_cents <= value <= max_cents
        }
    )
    return _sample(min_cents, max_cents - min_cents + 1, tuple(thresholds), Money)


def isd_signed_money(
    max_cents: int = MAX_CENTS, extra: tuple[int, ...] = ()
) -> st.SearchStrategy:
    """Importe con signo: el ISD conserva el signo de las cargas, deudas y bases."""
    return isd_money(-max_cents, max_cents, extra)


def isd_option(strategy: st.SearchStrategy) -> st.SearchStrategy:
    """`optional of t` de Catala: `Option(valor)` o `Option(None)`."""
    return st.one_of(st.none(), strategy).map(Option)


def boolean() -> st.SearchStrategy:
    """Hecho del llamador (liberalidad acreditada, aceptación, parentesco…)."""
    return st.booleans().map(Bool)


# Edades que son frontera del art. 20.6.a) ISD, más tres fuera de dominio (0, 17 y -1).
_AGE_SPECIAL: tuple[int, ...] = (65, 64, 66, 0, 17, 100, -1)


def completed_age() -> st.SearchStrategy:
    """Años cumplidos del donante del art. 20.6.a) ISD: 64, 65 y 66 en la frontera.

    La edad llega ya calculada (`Fiscal_types.CompletedAge`), así que el dominio
    útil son los enteros alrededor de los 65 años del precepto; se añade un
    negativo para ejercitar el mismo vértice desde fuera de dominio. Un solo
    sorteo de `integer` cubre las fronteras y el resto del rango.
    """
    span = 121
    return st.integers(min_value=0, max_value=len(_AGE_SPECIAL) + span - 1).map(
        lambda raw: Integer(
            _AGE_SPECIAL[raw] if raw < len(_AGE_SPECIAL) else raw - len(_AGE_SPECIAL)
        )
    )


def nature() -> st.SearchStrategy:
    """Una de las seis naturalezas del art. 3.1 ISD (arts. 618 y 619 CC)."""
    return st.sampled_from(
        [
            IsdTransferNature(IsdTransferNature.Code.LucrativeInterVivos, Unit()),
            IsdTransferNature(IsdTransferNature.Code.RemuneratoryInterVivos, Unit()),
            IsdTransferNature(IsdTransferNature.Code.OtherGratuitousInterVivos, Unit()),
            IsdTransferNature(IsdTransferNature.Code.PayableServicePayment, Unit()),
            IsdTransferNature(IsdTransferNature.Code.OnerousTransmission, Unit()),
            IsdTransferNature(
                IsdTransferNature.Code.SuccessionOrLifeInsurance, Unit()
            ),
        ]
    )


def relationship_group() -> st.SearchStrategy:
    """Grupo de parentesco del art. 22.2 ISD."""
    return st.sampled_from(GROUPS)


@st.composite
def transfer_classification_inputs(draw):
    """`IsdTransferClassification`: los siete hechos de los arts. 618-619 CC y el del 33.3.c)."""
    return transfer_module.IsdTransferClassificationIn(
        liberality_proven_in=draw(boolean()),
        donee_acceptance_proven_in=draw(boolean()),
        merit_or_service_rendered_to_donor_in=draw(boolean()),
        service_constitutes_payable_debt_in=draw(boolean()),
        donee_bears_charge_below_value_in=draw(boolean()),
        onerous_consideration_paid_in=draw(boolean()),
        title_is_succession_or_life_insurance_in=draw(boolean()),
        assets_covered_by_article_20_6_in=draw(boolean()),
    )


@st.composite
def donation_taxable_event_inputs(draw):
    """`IsdDonationTaxableEvent`: la naturaleza ya calificada y el perceptor (art. 3.2)."""
    return transfer_module.IsdDonationTaxableEventIn(
        transfer_nature_in=draw(nature()),
        recipient_is_legal_person_in=draw(boolean()),
    )


@st.composite
def donation_taxpayer_inputs(draw):
    """`IsdDonationTaxpayer`: art. 5.b) y las dos presunciones del art. 4 ISD."""
    return taxpayer_module.IsdDonationTaxpayerIn(
        recipient_is_physical_person_in=draw(boolean()),
        wealth_decrease_recorded_by_administration_in=draw(boolean()),
        related_party_wealth_increase_within_prescription_in=draw(boolean()),
        onerous_acquisition_by_ascendant_as_minor_representative_in=draw(boolean()),
        minor_had_sufficient_prior_means_and_applied_them_in=draw(boolean()),
        presumption_communicated_before_liquidation_in=draw(boolean()),
        transferred_assets_and_rights_value_in=draw(isd_signed_money()),
    )


def declared_value() -> st.SearchStrategy:
    """`optional of money` del art. 9.2: el valor declarado, presente o no."""
    return isd_option(isd_signed_money())


def cadastral_reference_value() -> st.SearchStrategy:
    """`optional of money` del art. 9.3: el valor de referencia catastral certificado."""
    return isd_option(isd_signed_money())


@st.composite
def donation_asset_value_inputs(draw):
    """`IsdDonationAssetValue`: arts. 9.1.b, 9.2 y 9.3 ISD."""
    return taxable_base_module.IsdDonationAssetValueIn(
        market_value_in=draw(isd_signed_money()),
        declared_value_in=draw(declared_value()),
        assets_are_real_estate_in=draw(boolean()),
        cadastral_reference_value_in=draw(cadastral_reference_value()),
    )


@st.composite
def donation_deductible_amounts_inputs(draw):
    """`IsdDonationDeductibleAmounts`: cargas del art. 16 y deudas del art. 17 ISD."""
    return taxable_base_module.IsdDonationDeductibleAmountsIn(
        charges_amount_in=draw(isd_signed_money()),
        charges_meet_article_12_requirements_in=draw(boolean()),
        debts_amount_in=draw(isd_signed_money()),
        debts_secured_by_real_rights_on_donated_assets_in=draw(boolean()),
        donee_feasibly_assumed_debt_payment_in=draw(boolean()),
    )


@st.composite
def donation_taxable_base_inputs(draw):
    """`IsdDonationTaxableBase`: el valor neto del art. 9.1.b) y sus dos minoraciones."""
    return taxable_base_module.IsdDonationTaxableBaseIn(
        asset_value_in=draw(isd_signed_money()),
        deductible_charges_in=draw(isd_signed_money()),
        deductible_debts_in=draw(isd_signed_money()),
    )


def reduction(
    amount: st.SearchStrategy | None = None,
    replaced: st.SearchStrategy | None = None,
    origin: st.SearchStrategy | None = None,
) -> st.SearchStrategy:
    """`IsdDonationReduction` del art. 20 ISD con importe, origen y sustitución sorteados.

    `replaced_state_reduction_amount` es `Absent` en las reducciones propias y en
    las estatales y `Present` en la mejora autonómica del art. 48.1.a) de la Ley
    22/2009; por eso se sortea con `option` y no con un importe fijo.
    """
    return st.builds(
        IsdDonationReduction,
        reduction_amount=(
            isd_signed_money(max_cents=200_000_000) if amount is None else amount
        ),
        reduction_origin=(
            st.sampled_from(
                [STATE_ORIGIN, REGIONAL_OWN_ORIGIN, REGIONAL_IMPROVEMENT_ORIGIN]
            )
            if origin is None
            else origin
        ),
        replaced_state_reduction_amount=(
            isd_option(isd_signed_money(max_cents=200_000_000))
            if replaced is None
            else replaced
        ),
    )


def reductions(entry: st.SearchStrategy | None = None) -> st.SearchStrategy:
    """Lista de reducciones de 0 a 3 elementos (`edge_class empty_and_singleton_list`)."""
    return st.lists(
        reduction() if entry is None else entry, min_size=0, max_size=3
    ).map(Array)


@st.composite
def donation_base_reductions_inputs(draw):
    """`IsdDonationTaxableBaseReductions`: art. 20 ISD y art. 48.1 de la Ley 22/2009."""
    return reductions_module.IsdDonationTaxableBaseReductionsIn(
        regional_reductions_regulated_in=draw(boolean()),
        regional_regulation_applicable_in=draw(boolean()),
        taxable_base_before_reductions_in=draw(isd_signed_money()),
        state_reductions_in=draw(reductions()),
        regional_reductions_in=draw(reductions()),
    )


@st.composite
def state_tariff_inputs(draw):
    """`IsdStateTariff`: la escala estatal del art. 21 frente a la autonómica del art. 21.1."""
    return tariff_module.IsdStateTariffIn(
        taxable_base_in=draw(isd_signed_money()),
        regional_scale_approved_in=draw(boolean()),
        regional_regulation_applicable_in=draw(boolean()),
        real_obligation_to_contribute_in=draw(boolean()),
        real_estate_located_abroad_in=draw(boolean()),
        taxpayer_or_donor_not_resident_in=draw(boolean()),
    )


@st.composite
def multiplier_coefficient_inputs(draw):
    """`IsdMultiplierCoefficient`: art. 22 ISD (grupo, patrimonio preexistente y cuota)."""
    return tariff_module.IsdMultiplierCoefficientIn(
        relationship_group_in=draw(relationship_group()),
        preexisting_wealth_in=draw(isd_signed_money()),
        regional_coefficients_approved_in=draw(boolean()),
        regional_regulation_applicable_in=draw(boolean()),
        gross_tax_in=draw(isd_signed_money()),
    )


@st.composite
def family_business_reduction_inputs(draw):
    """`IsdFamilyBusinessDonationReduction`: art. 20.6 ISD (empresa familiar donada)."""
    return reductions_module.IsdFamilyBusinessDonationReductionIn(
        donee_relationship_within_allowed_degrees_in=draw(boolean()),
        donated_business_acquisition_value_in=draw(
            isd_signed_money(max_cents=200_000_000)
        ),
        donor_completed_age_in=draw(completed_age()),
        donor_permanent_absolute_or_greater_disability_in=draw(boolean()),
        donor_ceased_director_functions_and_remuneration_in=draw(boolean()),
        donee_keeps_assets_and_wealth_tax_exemption_in=draw(boolean()),
        assets_covered_by_wealth_tax_business_exemption_in=draw(boolean()),
    )


@st.composite
def historical_heritage_reduction_inputs(draw):
    """`IsdHistoricalHeritageDonationReduction`: art. 20.7 ISD (bienes culturales donados)."""
    return reductions_module.IsdHistoricalHeritageDonationReductionIn(
        donated_cultural_assets_value_in=draw(isd_signed_money(max_cents=200_000_000)),
        donor_completed_age_in=draw(completed_age()),
        donor_permanent_absolute_or_greater_disability_in=draw(boolean()),
        donee_keeps_assets_and_wealth_tax_exemption_in=draw(boolean()),
        donee_relationship_within_allowed_degrees_in=draw(boolean()),
        assets_covered_by_historical_heritage_protection_in=draw(boolean()),
    )


@st.composite
def family_business_reduction_pair_inputs(draw):
    """Dos hechos del art. 20.6 ISD con los mismos requisitos y más valor donado.

    Para la monotonía del 95 por 100: los dos escenarios comparten los cinco
    hechos del llamador (parentesco, exención del art. 4.8 de la Ley 19/1991,
    edad o incapacidad, cese y mantenimiento) y solo cambia el valor de
    adquisición, que en el segundo es igual o mayor. Así la propiedad compara la
    reducción de los dos sin que la calificación pueda cambiar por el importe.
    """
    facts = {
        "donee_relationship_within_allowed_degrees_in": draw(boolean()),
        "donor_completed_age_in": draw(completed_age()),
        "donor_permanent_absolute_or_greater_disability_in": draw(boolean()),
        "donor_ceased_director_functions_and_remuneration_in": draw(boolean()),
        "donee_keeps_assets_and_wealth_tax_exemption_in": draw(boolean()),
        "assets_covered_by_wealth_tax_business_exemption_in": draw(boolean()),
    }
    value = draw(isd_signed_money(max_cents=200_000_000))
    delta = draw(st.integers(min_value=0, max_value=200_000_000))
    return (
        reductions_module.IsdFamilyBusinessDonationReductionIn(
            donated_business_acquisition_value_in=value, **facts
        ),
        reductions_module.IsdFamilyBusinessDonationReductionIn(
            donated_business_acquisition_value_in=Money(int(value) + delta), **facts
        ),
    )


def reduction_of(
    amount_cents: int,
    origin: IsdReductionOrigin = STATE_ORIGIN,
    replaced_cents: int | None = None,
) -> IsdDonationReduction:
    """Reducción con importes fijos, para las propiedades que comparan dos escenarios."""
    return IsdDonationReduction(
        reduction_amount=Money(amount_cents),
        reduction_origin=origin,
        replaced_state_reduction_amount=Option(
            None if replaced_cents is None else Money(replaced_cents)
        ),
    )


def base_reductions(
    before_cents: int,
    state: tuple[IsdDonationReduction, ...] = (),
    regional: tuple[IsdDonationReduction, ...] = (),
    regional_applies: bool = True,
) -> reductions_module.IsdDonationTaxableBaseReductionsIn:
    """Entrada de `IsdDonationTaxableBaseReductions` armada a mano para una comparación."""
    return reductions_module.IsdDonationTaxableBaseReductionsIn(
        regional_reductions_regulated_in=Bool(regional_applies),
        regional_regulation_applicable_in=Bool(regional_applies),
        taxable_base_before_reductions_in=Money(before_cents),
        state_reductions_in=Array(state),
        regional_reductions_in=Array(regional),
    )
