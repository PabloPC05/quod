"""Camino real de Catala: la cadena del IRPF estatal y gallego con datos sintéticos.

Lo que se comprueba aquí, y por qué vale:

1. **Contraste contra un golden auditado.** La cadena del `engine/` reproduce al céntimo el caso
   gallego del Manual Práctico de Renta 2025 que ya fija `tests/golden_aeat` y que el módulo tiene
   transcrito en `src/lirpf/tests/test_golden_galicia.catala_en.md` (8.670,45 = 4.405,50 + 4.264,95).
   Si el cableado del motor estuviera mal, esta identidad no saldría.
2. **El mínimo del art. 37.1.b) muerde.** Con un precio pactado de 40.000,00 y un patrimonio neto
   prorrateado de 60.000,00, la ganancia es 49.800,00 y no 29.800,00: el suelo lo aplica el *scope*,
   no una fórmula de este repositorio. La prueba del precio entre partes independientes (art. 37.1.b,
   párrafo segundo, *in fine*) devuelve la resta simple, para que se vea que la rama se ejerce.
3. **Evidencia completa.** Cada término `determined` cita módulo, *scope*, salida, estado de
   `docs/COVERAGE.md` (`auditado`, nunca `validado_aeat`) y `sha256` del `.catala_en.md`.

Estos casos son sintéticos y **no decisionales**: no cierran cobertura ni acreditan exactitud fiscal.
"""

from __future__ import annotations

from datetime import date

import pytest

import vertical_catala as vc
import vertical_facts as facts
import vertical_irpf as irpf
import vertical_states as states
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional, requires_backend]


def _golden_case() -> facts.Case:
    """Caso de contraste: 35.200 netos de trabajo y 6.000 de capital mobiliario, 41 años.

    El bruto de 37.200,00 sin cotización deja el rendimiento neto en 35.200,00 porque el módulo
    deduce los 2.000,00 del art. 19.2.f) y no aplica la reducción del art. 20 (la base supera el
    umbral). No se teclea ninguna cuota: se comprueba la del golden.
    """
    compensation = facts.Compensation(
        contract_kind="laboral",
        functions="funciones sintéticas",
        exclusive=True,
        work_performed=True,
        accrual_date=date(2026, 12, 31),
        exigibility_date=date(2026, 12, 31),
        payment_date=date(2026, 12, 31),
        gross_cents=37_200_00,
        withholding_cents=0,
    )
    return facts.Case(
        exercise=2026,
        accrual_date=date(2026, 12, 31),
        person=facts.Person("socio_a", date(1985, 6, 15), "GA", "prueba sintética", 2026),
        company=facts.Company("sociedad_x", True, "comun", 900_000_00),
        compensation=compensation,
        # El golden del Manual no trae cotización: se declara que no hay, que es un cero acreditado
        # distinto de «no consta».
        social_security=facts.no_social_security(),
        movable_capital_income_cents=6_000_00,
    )


def test_la_cadena_reproduce_el_golden_gallego_al_centimo():
    assessment = irpf.assess(_golden_case())
    values = {name: run.value for name, run in assessment.values.items()}
    assert values["net_employment_income"] == 35_200_00
    assert values["general_tax_base"] == 35_200_00
    assert values["savings_tax_base"] == 6_000_00
    # Cifras del Manual de Renta 2025 (cap. 15, págs. 1120, 1127 y 1131) transcritas en el golden.
    assert values["general_base_gross_tax"] == 3_835_50
    assert values["savings_base_gross_tax"] == 570_00
    assert values["state_gross_tax"] == 4_405_50
    assert values["regional_general_gross_tax"] == 3_694_95
    assert values["regional_savings_gross_tax"] == 570_00
    assert values["regional_net_tax_liability"] == 4_264_95
    assert sum(t.amount_cents for t in assessment.terms) == 8_670_45


def test_minimo_del_art_37_1_b_muerde_y_la_prueba_lo_exceptua(synthetic_case):
    assessment = irpf.assess(synthetic_case)
    # Precio 40.000,00 por debajo del mínimo (60.000,00): la ganancia no es 40.000 − 10.200.
    assert assessment.values["capital_gain_or_loss"].value == 49_800_00

    with_evidence = synthetic_case.with_transmission(
        facts.ShareTransmission(
            **{
                **synthetic_case.transmission.__dict__,
                "independent_parties_price_evidence": True,
            }
        )
    )
    other = irpf.assess(with_evidence)
    # Art. 37.1.b), párrafo segundo, in fine: con prueba del precio entre partes independientes el
    # mínimo no se aplica y la ganancia es la resta real (40.000,00 − 10.200,00).
    assert other.values["capital_gain_or_loss"].value == 29_800_00


def test_evidencia_de_cada_termino_determinado(synthetic_case):
    assessment = irpf.assess(synthetic_case)
    determined = [t for t in assessment.terms if t.state is states.State.DETERMINED]
    assert {t.tax for t in determined} == {"irpf_estatal", "irpf_autonomico"}
    for term in determined:
        assert term.evidence
        for evidence in term.evidence:
            assert evidence.kind == "catala"
            assert evidence.module.startswith("src/")
            assert evidence.scope and evidence.output
            assert evidence.coverage_state == "auditado"
            assert len(evidence.module_sha256) == 64
            assert evidence.backend == "python"
            assert evidence.value_cents is not None


def test_la_retencion_es_flujo_y_no_se_suma(synthetic_case):
    assessment = irpf.assess(synthetic_case)
    assert [f.concept for f in assessment.flows] == [
        "retencion",
        "cotizacion_ss",
        "cotizacion_ss",
    ]
    assert assessment.flows[0].amount_cents == 1_800_00
    assert all(f.counted_in_burden is False for f in assessment.flows)
    assert all(t.tax not in {"retencion", "cotizacion_ss"} for t in assessment.terms)
    # La retención es un flujo del socio y la cotización patronal lo es de la sociedad: no se
    # confunden ni se suman. La cuota diferencial la cierra el integrador con la retención dentro.
    assert assessment.flows[1].actor == synthetic_case.person.id
    assert assessment.flows[2].actor == synthetic_case.company.id
    assert assessment.values["modelo100_self_assessment_result"].value == 7_770_72


def test_imputacion_temporal_decide_el_ejercicio(synthetic_case):
    from datetime import date as d

    en_ejercicio = irpf.impute_income(synthetic_case, d(2026, 3, 31))
    assert en_ejercicio.imputed_tax_year == 2026
    en_anterior = irpf.impute_income(synthetic_case, d(2025, 12, 31))
    assert en_anterior.imputed_tax_year == 2025
    assert en_anterior.detail.startswith("art. 14.1")


def test_condicion_del_precio_aplazado_la_fija_el_modulo(synthetic_case):
    condition = irpf.installment_condition(synthetic_case)
    assert condition is not None
    assert condition.deferral_exceeds_one_year is True


def test_el_puente_no_fabrica_cifras_sin_artefacto():
    """El puente no fabrica cifras si falta el build: `available()` es el único contrato."""
    assert vc.available("paquete_que_no_existe") is False
    with pytest.raises(vc.BridgeUnavailable):
        vc.ensure("paquete_que_no_existe")
