"""No-vacuidad del 95 por 100 de los arts. 20.6 y 20.7 ISD, versionada.

La propiedad del shard afirma el importe del precepto al céntimo
(`test_isd_invariants.legal_95`). Este fichero demuestra que esa afirmación
muerde: sustituye la salida del motor por la que produciría otro porcentaje
—94, 96 y 100 por 100— o por una reducción mayor que lo donado, y exige que la
propiedad del shard lo cace. Antes esta evidencia era un script en proceso que
no quedaba en el repositorio; ahora es un test más del shard, así que una
relajación futura de la aserción (volver a una banda del 90 al 100 por 100, por
ejemplo) rompe aquí.

El mutante se aplica **solo en este proceso**, sobre el atributo del módulo
generado: no se toca `src/` ni `_target/`, y `monkeypatch` lo deshace al acabar
cada test. El control inicial comprueba que con el motor real las dos
propiedades pasan con el mismo caso, de modo que un fallo de los mutantes no
puede venir de un caso mal formado.

`@given` envuelve el cuerpo de la propiedad; para llamarla con un caso concreto
se usa `inner_test`, la función original que Hypothesis decora, y no se ejecuta
el muestreo.
"""

from __future__ import annotations

import pytest

import isd_shard

isd_shard.require_target()

import test_isd_invariants as invariants  # noqa: E402
from catala_runtime import Bool, Integer, Money  # noqa: E402

reductions_module = invariants.reductions_module

# Valor donado de los dos escenarios: importes redondos para que el porcentaje
# mutado no se confunda con el redondeo del céntimo.
FAMILY_VALUE_CENTS = 100_000  # $1.000,00 → reducción legal $950,00
HERITAGE_VALUE_CENTS = 200_000  # $2.000,00 → reducción legal $1.900,00

FAMILY_FUNCTION = "isd_family_business_donation_reduction"
FAMILY_FIELD = "family_business_reduction"
HERITAGE_FUNCTION = "isd_historical_heritage_donation_reduction"
HERITAGE_FIELD = "historical_heritage_reduction"


def family_business_input(**overrides):
    """Caso del art. 20.6 ISD con todas las condiciones cumplidas."""
    fields = {
        "donated_business_acquisition_value_in": Money(FAMILY_VALUE_CENTS),
        "donee_relationship_within_allowed_degrees_in": Bool(True),
        "donor_completed_age_in": Integer(65),
        "donor_permanent_absolute_or_greater_disability_in": Bool(False),
        "donor_ceased_director_functions_and_remuneration_in": Bool(True),
        "donee_keeps_assets_and_wealth_tax_exemption_in": Bool(True),
        "assets_covered_by_wealth_tax_business_exemption_in": Bool(True),
    }
    fields.update(overrides)
    return reductions_module.IsdFamilyBusinessDonationReductionIn(**fields)


def heritage_input(**overrides):
    """Caso del art. 20.7 ISD con todas las condiciones cumplidas."""
    fields = {
        "donated_cultural_assets_value_in": Money(HERITAGE_VALUE_CENTS),
        "donor_completed_age_in": Integer(65),
        "donor_permanent_absolute_or_greater_disability_in": Bool(False),
        "donee_keeps_assets_and_wealth_tax_exemption_in": Bool(True),
        "donee_relationship_within_allowed_degrees_in": Bool(True),
        "assets_covered_by_historical_heritage_protection_in": Bool(True),
    }
    fields.update(overrides)
    return reductions_module.IsdHistoricalHeritageDonationReductionIn(**fields)


def cents(value: Money) -> int:
    return int(value)


def body(test_function):
    """Cuerpo del test sin `@given`: la función que Hypothesis decora."""
    return test_function.hypothesis.inner_test


def family_property():
    return body(
        invariants.test_isd_family_business_reduction_requires_every_condition_of_article_20_6
    )


def heritage_property():
    return body(
        invariants.test_isd_historical_heritage_reduction_requires_the_conditions_of_article_20_7
    )


def mutate(monkeypatch, function_name: str, field: str, amount_cents: int) -> None:
    """Sustituye la salida del motor por la misma con `field` a `amount_cents`."""
    original = getattr(reductions_module, function_name)

    def mutated(inputs):
        result = original(inputs)
        fields = {name: getattr(result, name) for name in result.fields}
        fields[field] = Money(amount_cents)
        return type(result)(**fields)

    monkeypatch.setattr(reductions_module, function_name, mutated)


def _rejects(monkeypatch, percent: int) -> None:
    """Muta los dos *scope* al `percent` por 100 y exige que las propiedades fallen."""
    assert percent != invariants.LEGAL_REDUCTION_PERCENT

    mutate(
        monkeypatch,
        FAMILY_FUNCTION,
        FAMILY_FIELD,
        FAMILY_VALUE_CENTS * percent // 100,
    )
    # El mutante está puesto de verdad antes de exigir que se cace.
    family = getattr(reductions_module, FAMILY_FUNCTION)(family_business_input())
    assert cents(getattr(family, FAMILY_FIELD)) == FAMILY_VALUE_CENTS * percent // 100
    assert cents(getattr(family, FAMILY_FIELD)) != invariants.legal_95(
        FAMILY_VALUE_CENTS
    )
    with pytest.raises(AssertionError):
        family_property()(family_business_input())

    mutate(
        monkeypatch,
        HERITAGE_FUNCTION,
        HERITAGE_FIELD,
        HERITAGE_VALUE_CENTS * percent // 100,
    )
    heritage = getattr(reductions_module, HERITAGE_FUNCTION)(heritage_input())
    assert (
        cents(getattr(heritage, HERITAGE_FIELD))
        == HERITAGE_VALUE_CENTS * percent // 100
    )
    assert cents(getattr(heritage, HERITAGE_FIELD)) != invariants.legal_95(
        HERITAGE_VALUE_CENTS
    )
    with pytest.raises(AssertionError):
        heritage_property()(heritage_input())


def test_isd_non_vacuity_accepts_the_engine_reduction():
    """Control: con el motor real, las dos propiedades del 95 por 100 pasan."""
    family_property()(family_business_input())
    heritage_property()(heritage_input())

    # Y el importe del motor es el del precepto, no el de ningún mutante.
    family = reductions_module.isd_family_business_donation_reduction(
        family_business_input()
    )
    heritage = reductions_module.isd_historical_heritage_donation_reduction(
        heritage_input()
    )
    assert cents(family.family_business_reduction) == invariants.legal_95(
        FAMILY_VALUE_CENTS
    )
    assert cents(heritage.historical_heritage_reduction) == invariants.legal_95(
        HERITAGE_VALUE_CENTS
    )


def test_isd_non_vacuity_rejects_a_94_percent_reduction(monkeypatch):
    """Un motor al 94 por 100 del valor no pasa ninguna de las dos propiedades."""
    _rejects(monkeypatch, 94)


def test_isd_non_vacuity_rejects_a_96_percent_reduction(monkeypatch):
    """Un motor al 96 por 100 del valor no pasa ninguna de las dos propiedades."""
    _rejects(monkeypatch, 96)


def test_isd_non_vacuity_rejects_a_100_percent_reduction(monkeypatch):
    """Un motor que no aplicara reducción (el 100 por 100 del valor) tampoco pasa."""
    _rejects(monkeypatch, 100)


def test_isd_non_vacuity_rejects_a_reduction_above_the_donated_value(monkeypatch):
    """Una reducción mayor que lo donado —fuera del suelo del art. 20— se caza."""
    _rejects(monkeypatch, 101)
