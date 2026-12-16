"""Cotización y IVA cableados en el caso ordinario: la cadena real, no una cifra tecleada.

Lo que se comprueba, y por qué vale:

1. **La cotización del Régimen General la calculan los módulos.** `Ss_general_regime_contribution_base`
   (W4-SS-01) da la base del art. 147 acotada por los topes del art. 148 y `Ss_contribution_quota`
   (W4-SS-02) la cuota del art. 145 separada en aportación del trabajador y del empresario. La prueba
   no teclea ningún tipo: los declara en los hechos y comprueba la aritmética de cada umbral.
2. **Los tipos no viven en el motor.** Si la tabla declarada cambia, la cuota cambia con ella; si no
   hay tabla, no hay cuota (`unavailable`), nunca un cero.
3. **La aportación del trabajador es gasto del art. 19.2.a LIRPF** y entra en el rendimiento neto del
   trabajo por la cadena auditada, no por una resta de este fichero.
4. **El IVA devengado lo calcula `Iva_tax_rate`** (arts. 90 y 91 LIVA) desde la base del art. 78, y la
   deducción soportada se publica como hueco con sus tickets (W4-IVA-05 y W4-IVA-08), no como cero.
5. **Retención, cotización e IVA son conceptos distintos** y ninguno se suma a la carga.

Los casos son sintéticos y **no decisionales**: no cierran cobertura ni acreditan exactitud fiscal.
"""

from __future__ import annotations

import dataclasses

import pytest

import vertical_facts as facts
import vertical_irpf as irpf
import vertical_iva as iva_module
import vertical_ss as ss_module
import vertical_states as states
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional, requires_backend]


def _general_case(**changes) -> facts.Case:
    """Perfil sintético de Régimen General con los hechos de cotización por defecto."""
    return dataclasses.replace(facts.synthetic_case(), **changes)


def _with_remuneration(cents: int) -> facts.SocialSecurityFacts:
    base = facts.general_regime_synthetic_facts()
    return dataclasses.replace(
        base,
        entitled_monthly_remuneration_cents=cents,
        actually_received_monthly_remuneration_cents=cents,
    )


# --------------------------------------------------------------------------- #
# Régimen General: base, topes y cuota
# --------------------------------------------------------------------------- #


def test_la_cotizacion_del_regimen_general_la_calculan_los_modulos():
    outcome = ss_module.assess(facts.synthetic_case())
    assert outcome.state is states.State.DETERMINED
    # La remuneración mensual declarada (1.000,00) queda por debajo del tope mínimo del art. 148.3
    # con el art. 19.2 (1.200,00 + 1/6 = 1.400,00), así que muerde el mínimo.
    assert outcome.monthly_computable_remuneration_cents == 1_000_00
    assert outcome.monthly_base_cents == 1_400_00
    assert outcome.minimum_cap_applied is True
    assert outcome.maximum_cap_applied is False
    # La cuota sale de aplicar los tipos declarados a esa base: 1.400,00 x 6,35 % y x 31,40 %.
    assert outcome.monthly_employee_cents == 88_90
    assert outcome.monthly_employer_cents == 439_60
    assert outcome.annual_employee_cents == 88_90 * 12
    assert outcome.annual_employer_cents == 439_60 * 12
    # Y la evidencia cita el módulo, el scope, la salida y el estado de cobertura de cada paso.
    references = {item.reference for item in outcome.evidence}
    assert (
        "Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase.contribution_base"
        in references
    )
    assert "Ss_contribution_quota.SsGeneralRegimeContributionQuota.employee_contribution" in references
    for item in outcome.evidence:
        assert item.kind == "catala"
        assert item.coverage_state == "auditado"
        assert item.backend == "python"
        assert len(item.module_sha256) == 64
        assert item.commit


def test_las_horas_extraordinarias_entran_por_la_lista_de_exclusiones_del_contrato():
    """Art. 147.2.e): guarda del canal que queda, no del campo que se retiró.

    Los hechos de cotización ofrecían un campo propio para las horas extraordinarias que ninguna
    línea del motor ni de las pruebas leía: declararlas por ahí dejaba la base general
    computándolas y la cuota de accidentes de trabajo sin ellas, en silencio. La retirada la
    demuestra `test_los_hechos_de_cotizacion_no_ofrecen_un_canal_muerto_para_las_horas_extraordinarias`
    —que sí falla contra el código anterior—; esta prueba fija el canal que sobrevive, el del
    contrato congelado (la lista de exclusiones con la letra `Overtime`), y pasa igual antes y
    después del cambio porque ese canal ya era el único vivo: 2.000,00 de remuneración con 250,00
    de horas extraordinarias dejan la base general en 1.750,00 y vuelven a entrar en la base de las
    contingencias que las llevan (art. 147.2.e) y art. 19.4, párrafos segundo y tercero).
    """
    base = facts.general_regime_synthetic_facts()
    con_horas_extra = dataclasses.replace(
        base,
        entitled_monthly_remuneration_cents=2_000_00,
        actually_received_monthly_remuneration_cents=2_000_00,
        excluded_remunerations_cents=((250_00, "Overtime"),),
    )
    outcome = ss_module.assess(_general_case(social_security=con_horas_extra))
    assert outcome.state is states.State.DETERMINED
    # La base general las deja fuera: 2.000,00 - 250,00.
    assert outcome.monthly_computable_remuneration_cents == 1_750_00
    assert outcome.monthly_base_cents == 1_750_00
    # Y la cuota las recoge solo donde el tipo declarado las admite, con la tabla del perfil:
    # empresario 1.750,00 x (0,236 + 0,015 + 0,055 + 0,002 + 0,006) = 549,50 y
    # 250,00 x (0,015 + 0,055 + 0,002 + 0,006) = 19,50 → 569,00; trabajador 1.750,00 x 0,047 +
    # 2.000,00 x (0,0155 + 0,001) = 82,25 + 33,00 = 115,25.
    assert outcome.monthly_employer_cents == 569_00
    assert outcome.monthly_employee_cents == 115_25
    assert outcome.annual_total_cents == (569_00 + 115_25) * 12


def test_los_hechos_de_cotizacion_no_ofrecen_un_canal_muerto_para_las_horas_extraordinarias():
    """El campo retirado no vuelve por la puerta de atrás: declararlo falla en vez de ignorarse."""
    hechos = facts.SocialSecurityFacts(regime="general")
    assert not hasattr(hechos, "overtime_remuneration_cents")
    with pytest.raises(TypeError):
        facts.SocialSecurityFacts(regime="general", overtime_remuneration_cents=0)


def test_una_tabla_declarada_distinta_da_otra_cuota():
    """El motor no escribe tipos: los mismos hechos con otra tabla dan otra cuota."""
    base = facts.general_regime_synthetic_facts()
    doble = dataclasses.replace(
        base,
        contingency_rates=tuple(
            dataclasses.replace(rate, employee_rate=str(float(rate.employee_rate) * 2))
            for rate in base.contingency_rates
        ),
    )
    normal = ss_module.assess(facts.synthetic_case())
    doblada = ss_module.assess(_general_case(social_security=doble))
    assert doblada.monthly_employee_cents == normal.monthly_employee_cents * 2
    # La del empresario no se mueve: la tabla se aplica por partes y la prueba cambia solo una.
    assert doblada.monthly_employer_cents == normal.monthly_employer_cents


def test_sin_tabla_declarada_no_hay_cuota_ni_cero():
    base = facts.general_regime_synthetic_facts()
    sin_tabla = dataclasses.replace(base, table_source="", contingency_rates=())
    outcome = ss_module.assess(_general_case(social_security=sin_tabla))
    assert outcome.state is states.State.UNAVAILABLE
    assert outcome.monthly_base_cents is None
    assert outcome.annual_total_cents is None
    assert "ADR 016" in outcome.reason
    assert "tabla" in outcome.reason.lower()


def test_el_reta_no_se_publica_con_un_cero():
    outcome = ss_module.assess(facts.invoice_case())
    assert outcome.state is states.State.UNAVAILABLE
    assert outcome.annual_total_cents is None
    assert {"W4-SS-04", "W4-SS-05"} <= set(outcome.blocked_by)
    assert "art. 308.1" in outcome.reason


def test_sin_hechos_de_cotizacion_la_cadena_no_supone_el_gasto():
    """Un cero no es un valor por defecto: sin cotización declarada el IRPF no se cierra."""
    case = dataclasses.replace(facts.synthetic_case(), social_security=None)
    with pytest.raises(irpf.FactsIncomplete):
        irpf.assess(case)
    # Pero declarada como inexistente sí es un cero acreditado.
    sin_cotizacion = dataclasses.replace(case, social_security=facts.no_social_security())
    outcome = ss_module.assess(sin_cotizacion)
    assert outcome.state is states.State.NOT_APPLICABLE
    assert outcome.annual_total_cents is None


def test_la_aportacion_del_trabajador_es_gasto_del_art_19_2_a():
    case = facts.synthetic_case()
    outcome = ss_module.assess(case)
    assert outcome.deductible_employment_expense_cents() == outcome.annual_employee_cents
    assessment = irpf.assess(case)
    # El gasto deducible incluye la cotización del trabajador calculada por los módulos.
    assert assessment.values["deductible_employment_expenses"].value >= outcome.annual_employee_cents
    # Y la retención no se confunde con ella: son dos flujos de conceptos distintos.
    concepts = [flow.concept for flow in assessment.flows]
    assert concepts.count("cotizacion_ss") == 2
    assert concepts.count("retencion") == 1


def test_la_cotizacion_no_es_un_termino_de_carga():
    assessment = irpf.assess(facts.synthetic_case())
    assert not [term for term in assessment.terms if term.tax == "cotizaciones_ss"]
    term = assessment.social_security.term("socio_a", 2026)
    assert term.state is states.State.UNAVAILABLE
    assert term.amount_cents is None
    assert term.evidence


# --------------------------------------------------------------------------- #
# IVA: devengado calculado y deducción con su hueco
# --------------------------------------------------------------------------- #


def test_el_iva_devengado_lo_calcula_el_modulo_del_tipo():
    reading = iva_module.assess(facts.invoice_case())
    assert reading.taxable_base_cents == 13_000_00
    assert reading.rate_text == "21/100"
    assert reading.accrued_cents == 2_730_00
    # La deducción soportada no se publica: sus dos módulos son esqueleto.
    assert reading.state is states.State.UNAVAILABLE
    assert set(reading.blocked_by) == {"W4-IVA-05", "W4-IVA-08"}


def test_el_iva_no_es_carga_y_no_se_mezcla_con_la_retencion():
    assessment = irpf.assess(facts.invoice_case())
    flows = {flow.concept: flow for flow in assessment.flows}
    assert flows["iva_repercutido_recuperable"].counted_in_burden is False
    assert flows["retencion"].counted_in_burden is False
    assert flows["iva_repercutido_recuperable"].actor == facts.invoice_case().company.id
    assert flows["retencion"].actor == facts.invoice_case().person.id
    assert not [term for term in assessment.terms if term.tax in {"iva", "retencion"}]


def test_sin_operacion_sujeta_el_iva_no_es_cero_es_no_aplicable():
    reading = iva_module.assess(facts.synthetic_case())
    assert reading.state is states.State.NOT_APPLICABLE
    assert reading.accrued_cents is None
    assert reading.flows() == ()


def test_una_base_de_cero_no_inventa_cuota():
    case = facts.invoice_case()
    iva_facts = dataclasses.replace(case.iva, consideration_cents=0)
    reading = iva_module.assess(dataclasses.replace(case, iva=iva_facts))
    assert reading.taxable_base_cents == 0
    assert reading.accrued_cents == 0
    # Un devengado de cero no genera flujo de caja, pero la deducción sigue sin cerrarse.
    assert reading.flows() == ()
    assert reading.state is states.State.UNAVAILABLE


def test_sin_contraprestacion_el_iva_no_se_supone():
    case = facts.invoice_case()
    reading = iva_module.assess(
        dataclasses.replace(case, iva=dataclasses.replace(case.iva, consideration_cents=None))
    )
    assert reading.state is states.State.UNAVAILABLE
    assert reading.accrued_cents is None
    assert "art. 78" in reading.reason


def test_el_informe_publica_los_dos_impuestos_con_su_estado():
    import vertical_report as report_module

    report = report_module.build(facts.invoice_case())
    terms = {term.tax: term for term in report.terms_of(actor=report.case.person.id)}
    assert terms["cotizaciones_ss"].state is states.State.UNAVAILABLE
    assert terms["cotizaciones_ss"].amount_cents is None
    assert terms["iva"].state is states.State.UNAVAILABLE
    assert terms["iva"].amount_cents is None
    assert {"W4-IVA-05", "W4-IVA-08"} <= set(terms["iva"].blocked_by)
    check = report_module.validate(report)
    assert check.ok, check.errors
