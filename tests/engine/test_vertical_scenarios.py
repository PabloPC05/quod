"""Catálogo de escenarios y huella económica (sin backend)."""

from __future__ import annotations

import dataclasses

import pytest

import vertical_facts as facts
import vertical_scenarios as scen

pytestmark = pytest.mark.synthetic_non_decisional


def ids(scenarios):
    return [s.id for s in scenarios]


def test_catalogo_cerrado_en_orden():
    catalog = scen.catalog(facts.synthetic_case())
    assert ids(catalog) == ["S1", "S2", "S3", "S4", "S5", "S6", "S7"]


def test_venta_y_retribucion_son_admisibles_con_estos_hechos():
    catalog = scen.catalog(facts.synthetic_case())
    assert scen.find(catalog, "S1").admissible is True
    assert scen.find(catalog, "S2").admissible is True
    assert scen.find(catalog, "S3").admissible is True
    assert scen.find(catalog, "S4").admissible is True


def test_donacion_sin_acto_gratuito_se_cae_por_admisibilidad():
    gift = scen.find(scen.catalog(facts.synthetic_case()), "S5")
    assert gift.admissible is False
    assert "acto gratuito" in " ".join(gift.rejection)


def test_donacion_no_separable_se_rechaza_aunque_se_declare():
    case = facts.synthetic_case().with_gift(
        facts.GiftIntent(separable_from_business=False, amount_cents=10_000_00, donee_relationship_degrees=3, donor_age=45)
    )
    gift = scen.find(scen.catalog(case), "S5")
    assert gift.admissible is False
    assert "no es separable" in " ".join(gift.rejection)


def test_donacion_separable_entra_pero_condicionada_al_puerto():
    case = facts.synthetic_case().with_gift(
        facts.GiftIntent(separable_from_business=True, amount_cents=10_000_00, donee_relationship_degrees=3, donor_age=45)
    )
    gift = scen.find(scen.catalog(case), "S5")
    assert gift.admissible is True
    assert "ISD" in " ".join(gift.conditions)


def test_encubrimiento_rechaza_todo_menos_regularizar():
    case = dataclasses.replace(facts.synthetic_case(), paid_work_under_sale_or_gift_label=True)
    catalog = scen.catalog(case)
    admissible = [s.id for s in catalog if s.admissible]
    assert admissible == ["S6"]
    rejection = " ".join(scen.find(catalog, "S1").rejection)
    assert "LGT arts. 13, 15 y 16" in rejection
    # La regularización es una opción, pero su coste completo depende del interés (W6-LGT-01).
    assert "W6-LGT-01" in " ".join(scen.find(catalog, "S6").conditions)


def test_venta_y_dividendos_no_se_comparan_sin_hechos_de_caja():
    dividend = scen.find(scen.catalog(facts.synthetic_case()), "S7")
    assert dividend.admissible is False
    assert "resultado económico equivalente" in " ".join(dividend.rejection)


def test_mismo_resultado_con_distinto_tiempo():
    catalog = scen.catalog(facts.synthetic_case())
    cash_sale, deferred = scen.find(catalog, "S1"), scen.find(catalog, "S3")
    assert cash_sale.signature.same_result_as(deferred.signature) is True
    assert deferred.signature.timing_differences(cash_sale.signature)
    assert deferred.signature.differences_from(cash_sale.signature) == ()


def test_pago_inmediato_y_aplazado_son_la_misma_operacion_con_distinta_liquidez():
    """El par prioritario: misma transmisión, mismo precio, mismos actores y misma titularidad.

    Lo único que cambia es cuándo se cobra —y con ello la liquidez de cada ejercicio—: el precio se
    cobra de una vez en S1 y repartido en dos ejercicios en S3. No se declara equivalencia entre las
    dos ni se ordena: mientras el tiempo no cueste nada modelado (G-09), el orden no procede.
    """
    case = facts.synthetic_case()
    catalog = scen.catalog(case)
    immediate, deferred = scen.find(catalog, "S1"), scen.find(catalog, "S3")
    price = case.transmission.price_cents
    year = case.transmission.transmission_date.year

    # Mismo negocio: la suma de los plazos es el precio pactado, no una cantidad nueva.
    assert immediate.signature.cash == ((case.person.id, year, price),)
    assert sum(amount for _, amount in case.collections.instalments) == price
    # Mismos actores y mismas participaciones al final del horizonte.
    assert deferred.signature.total_by_actor() == immediate.signature.total_by_actor()
    assert deferred.signature.end_units == immediate.signature.end_units
    assert deferred.signature.channels == immediate.signature.channels == ("venta",)
    # Varios ejercicios: la liquidez cambia aunque el total no.
    assert len({day.year for day, _ in case.collections.instalments}) > 1
    assert deferred.signature.total_by_actor_exercise() != immediate.signature.total_by_actor_exercise()
    # Ni equivalencia forzada ni orden: la diferencia es de tiempo y se publica como tal.
    assert deferred.signature.differences_from(immediate.signature) == ()
    assert deferred.signature.timing_differences(immediate.signature)


def test_venta_frente_a_venta_mas_retribucion_no_es_equivalente():
    catalog = scen.catalog(facts.synthetic_case())
    sale, work = scen.find(catalog, "S1"), scen.find(catalog, "S2")
    both = scen.combined(sale, work, "S1+S2", "venta y retribución")
    assert both.signature.same_result_as(sale.signature) is False
    assert both.signature.differences_from(sale.signature)


def test_escenarios_sin_hechos_no_inventan_huella():
    case = facts.synthetic_case().with_transmission(None)
    catalog = scen.catalog(case)
    assert scen.find(catalog, "S1").admissible is False
    assert scen.find(catalog, "S1").signature.cash == ()
    assert scen.find(catalog, "S3").admissible is False
