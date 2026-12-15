"""Caso ordinario de remuneración: cableado de los tres canales y fronteras de sus umbrales.

Lo que se comprueba aquí, y por qué vale:

1. **Los tres canales se ejecutan de verdad** contra el backend Python de `clerk build` y publican
   sus estados: la cotización del Régimen General y la retención del procedimiento general en el
   laboral, la calificación de la LSC y el gasto del art. 15 LIS en el de la administradora, y la
   retención del art. 95.1 con el IVA de la factura en el profesional.
2. **Los huecos son huecos**: la cuota de RETA (`Ss_reta_contribution`, esqueleto sin código) y la
   cuota deducible del IVA (`IvaDeductionRight`, esqueleto sin código) salen `unavailable` con su
   ticket, sin importe y sin que nadie las sustituya por un cero. Lo mismo la retención del
   art. 101.2, cuyo tipo publica W1-18 y cuyo importe no aplica ningún *scope*.
3. **Fronteras del umbral que se toca**, en los cuatro puntos de AGENTS.md §2 (`0`, `u − 0,01`, `u`,
   `u + 0,01`) y con dos umbrales distintos: el tope del art. 217.3 LSC y el suelo del segundo tramo
   de la escala estatal del art. 63.1 LIRPF (12.450,00). El tipo del tramo no se escribe en el test:
   se lee de la tabla que publica `State_general_scale`.
4. **El documento generado no se edita a mano**: el Markdown de `docs/vertical/` es la misma
   ejecución.

Son casos sintéticos y **no decisionales**: no cierran cobertura ni acreditan exactitud fiscal.
"""

from __future__ import annotations

from dataclasses import replace
from fractions import Fraction

import pytest

import vertical_catala as vc
import vertical_facts as facts
import vertical_irpf as irpf
import vertical_remuneration as remuneration
import vertical_states as states
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional, requires_backend]

EUR = remuneration.EUR


# --------------------------------------------------------------------------- #
# Estados honestos
# --------------------------------------------------------------------------- #


def test_los_tres_canales_publican_estados_sin_ceros_falsos() -> None:
    rep = remuneration.report()
    assert [channel.channel for channel in rep.channels] == list(remuneration.CHANNELS)

    for channel in rep.channels:
        for item in channel.magnitudes:
            if item.state is states.State.UNAVAILABLE:
                assert item.amount_cents is None
                assert item.reason.strip(), f"{channel.channel}/{item.concept}: hueco sin motivo"
                assert item.blocked_by, f"{channel.channel}/{item.concept}: hueco sin ticket"
            if item.state is states.State.NOT_APPLICABLE:
                assert item.amount_cents is None
                assert item.evidence, "el hecho que excluye el impuesto tiene que citarse"
            if item.state is states.State.DETERMINED:
                assert item.amount_cents is not None
                assert item.evidence[0].kind in states.EVIDENCE_KINDS
                assert item.evidence[0].reference


def test_la_cuota_de_reta_queda_bloqueada_por_el_esqueleto_de_ss_04() -> None:
    rep = remuneration.report()
    for channel_name in ("administrador", "profesional"):
        quota = rep.channel(channel_name).magnitude("ss_reta_cuota")
        assert quota is not None
        assert quota.state is states.State.UNAVAILABLE
        assert "W4-SS-04" in quota.blocked_by
        assert quota.amount_cents is None


def test_la_cuota_deducible_de_iva_queda_bloqueada_y_el_techo_formal_se_publica() -> None:
    channel = remuneration.report().channel("profesional")
    deducible = channel.magnitude("iva_soportado_deducible")
    techo = channel.magnitude("iva_soportado_techo_formal")
    assert deducible is not None and deducible.state is states.State.UNAVAILABLE
    assert "W4-IVA-05" in deducible.blocked_by
    assert techo is not None and techo.state is states.State.DETERMINED
    assert techo.amount_cents is not None and techo.amount_cents > 0


def test_el_iva_solo_aparece_donde_procede() -> None:
    rep = remuneration.report()
    for channel_name in ("laboral", "administrador"):
        iva = rep.channel(channel_name).magnitude("iva_repercutido")
        assert iva is not None and iva.state is states.State.NOT_APPLICABLE
        assert iva.amount_cents is None
    profesional = rep.channel("profesional")
    repercutido = profesional.magnitude("iva_repercutido")
    base = profesional.magnitude("iva_base_imponible")
    assert repercutido is not None and repercutido.state is states.State.DETERMINED
    assert base is not None and base.amount_cents is not None
    assert repercutido.amount_cents is not None and repercutido.amount_cents > 0
    # La base es lo facturado, no la renta neta de la actividad ni el IVA.
    assert base.amount_cents == 13_000 * EUR
    flujo = next(f for f in profesional.flows if f.concept == "iva_repercutido_recuperable")
    assert flujo.amount_cents == repercutido.amount_cents
    assert flujo.counted_in_burden is False


def test_la_cotizacion_calculada_es_la_que_deduce_el_neto_del_trabajo() -> None:
    """La cotización de W4-SS-01 y W4-SS-02 es la que entra en el art. 19.2.a) LIRPF, no un cero."""
    channel = remuneration.employment_channel()
    case = remuneration.effective_case(channel)
    compensation = case.compensation
    assert compensation is not None and compensation.gross_cents is not None
    contribution = remuneration.general_regime_contribution(compensation.gross_cents // 12, channel.parameters)
    assert contribution.employee_annual_cents > 0
    assert compensation.social_security_cents == contribution.employee_annual_cents

    expenses = vc.run(
        "Employment_net",
        "DeductibleEmploymentExpenses",
        remuneration.LIRPF,
        gross_employment_income=vc.money(compensation.gross_cents),
        social_security_contributions=vc.money(contribution.employee_annual_cents),
        passive_rights_deductions=vc.money(0),
        orphan_school_contributions=vc.money(0),
        union_fees=vc.money(0),
        professional_college_fees=vc.money(0),
        legal_defence_expenses=vc.money(0),
        disability_level=remuneration._enum("Fiscal_types", "DisabilityLevel", "None", remuneration.LIRPF),
        active_worker=vc.boolean(True),
        requires_assistance_or_reduced_mobility=vc.boolean(False),
        unemployed_registered_at_employment_office=vc.boolean(False),
        relocation_requires_change_of_residence=vc.boolean(False),
        relocation_period_offset=vc.option(None),
    )
    reduction = vc.run(
        "Employment_net",
        "EmploymentIncomeReduction",
        remuneration.LIRPF,
        gross_employment_income=vc.money(compensation.gross_cents),
        expenses_excluding_other_expenses=expenses.expenses_excluding_other_expenses,
        non_employment_income_excluding_exempt=vc.money(0),
    )
    net = vc.run(
        "Employment_net",
        "NetEmploymentIncome",
        remuneration.LIRPF,
        gross_employment_income=vc.money(compensation.gross_cents),
        deductible_employment_expenses=expenses.deductible_employment_expenses,
        employment_income_reduction=reduction.employment_income_reduction,
    )
    report = remuneration.assess(channel)
    published = report.magnitude("irpf_net_employment_income")
    assert published is not None and published.amount_cents is not None
    assert published.amount_cents == int(net.net_employment_income)
    # Y el flujo de caja coincide con la cotización que el neto se ha deducido.
    flow = next(f for f in report.flows if f.concept == "cotizacion_ss")
    assert flow.amount_cents == contribution.employee_annual_cents
    assert flow.counted_in_burden is False


def test_retencion_cotizacion_e_iva_no_se_suman_a_la_carga() -> None:
    for channel in remuneration.report().channels:
        for flow in channel.flows:
            assert flow.concept in states.Flow.NON_BURDEN_CONCEPTS
            assert flow.counted_in_burden is False


def test_la_retribucion_de_la_administradora_se_compone_con_la_lsc() -> None:
    """Dentro del tope más lo percibible del art. 249.4; lo que la LSC deja fuera no se califica."""
    channel = remuneration.director_channel()
    qualification = remuneration.director_qualification(channel)
    within = qualification.total_annual_remuneration_cents - qualification.excess_cents
    effective = remuneration.effective_case(channel)
    assert effective.compensation is not None
    assert effective.compensation.gross_cents == within + (qualification.payable_executive_cents or 0)
    assert qualification.excess_cents == 0
    assert qualification.non_contractual_cents and qualification.non_contractual_cents > 0

    report = remuneration.assess(channel)
    outside = report.magnitude("lsc_cuantia_fuera_de_cobertura")
    assert outside is not None and outside.state is states.State.UNAVAILABLE
    assert outside.amount_cents is None
    retencion = report.magnitude("retencion_irpf")
    assert retencion is not None and retencion.state is states.State.UNAVAILABLE
    diferencial = report.magnitude("irpf_cuota_diferencial")
    assert diferencial is not None and diferencial.state is states.State.UNAVAILABLE


# --------------------------------------------------------------------------- #
# Frontera 1 — tope anual del art. 217.3 LSC
# --------------------------------------------------------------------------- #


def _director_with_total(total_cents: int, maximum_cents: int) -> remuneration.Channel:
    channel = remuneration.director_channel()
    assert channel.director is not None
    director = replace(
        channel.director,
        approved_annual_maximum_cents=maximum_cents,
        statutory_concepts=(("FixedAllowance", total_cents),),
    )
    return replace(channel, director=director)


@pytest.mark.parametrize(
    ("offset_cents", "within", "excess_cents"),
    [(-1, True, 0), (0, True, 0), (1, False, 1)],
)
def test_frontera_del_tope_aprobado_por_la_junta(
    offset_cents: int, within: bool, excess_cents: int
) -> None:
    maximum = 60_000 * EUR
    qualification = remuneration.director_qualification(_director_with_total(maximum + offset_cents, maximum))
    assert qualification.within_approved_maximum is within
    assert qualification.excess_cents == excess_cents
    assert qualification.total_annual_remuneration_cents == maximum + offset_cents


def test_el_exceso_sobre_el_tope_no_se_reparte_ni_se_suma_a_la_retribucion() -> None:
    maximum = 60_000 * EUR
    channel = _director_with_total(maximum + 100 * EUR, maximum)
    qualification = remuneration.director_qualification(channel)
    assert qualification.excess_cents == 100 * EUR
    effective = remuneration.effective_case(channel)
    assert effective.compensation is not None
    assert effective.compensation.gross_cents == maximum + (qualification.payable_executive_cents or 0)
    report = remuneration.assess(channel)
    outside = report.magnitude("lsc_cuantia_fuera_de_cobertura")
    assert outside is not None and outside.state is states.State.UNAVAILABLE


# ----------------------------------------------------------------------------- #
# Frontera 2 — cuantía del contrato del art. 249.4 LSC y datos fuera de dominio
# ----------------------------------------------------------------------------- #


@pytest.mark.parametrize(
    ("contract_cents", "payable_cents", "non_contractual_cents"),
    [
        (17_999 * EUR, 17_999 * EUR, 2_001 * EUR),
        (18_000 * EUR, 18_000 * EUR, 2_000 * EUR),
        (18_001 * EUR, 18_000 * EUR, 2_000 * EUR),
    ],
)
def test_frontera_de_la_cuantia_del_contrato_ejecutivo(
    contract_cents: int, payable_cents: int, non_contractual_cents: int
) -> None:
    channel = remuneration.director_channel()
    assert channel.director is not None
    variant = replace(channel, director=replace(channel.director, contractual_amount_cents=contract_cents))
    qualification = remuneration.director_qualification(variant)
    assert qualification.remuneration_status == "RemunerationDetermined"
    assert qualification.payable_executive_cents == payable_cents
    assert qualification.non_contractual_cents == non_contractual_cents


def test_un_dato_fuera_de_dominio_deja_las_dos_cuantias_ausentes() -> None:
    channel = remuneration.director_channel()
    assert channel.director is not None
    variant = replace(
        channel,
        director=replace(
            channel.director,
            unforeseeable_concepts_cents=channel.director.executive_functions_remuneration_cents + 1,
        ),
    )
    qualification = remuneration.director_qualification(variant)
    assert qualification.remuneration_status == "InputOutOfDomain"
    assert qualification.payable_executive_cents is None
    assert qualification.non_contractual_cents is None
    report = remuneration.assess(variant)
    percibible = report.magnitude("lsc_retribucion_ejecutiva_percibible")
    assert percibible is None, "un reparto no determinado no se publica como cuantía"


# --------------------------------------------------------------------------- #
# Frontera 3 — suelo del segundo tramo de la escala estatal (12.450,00)
# --------------------------------------------------------------------------- #


def _bracket_rate(floor_cents: int) -> Fraction:
    for floor, _, rate in remuneration.state_scale_brackets():
        if floor == floor_cents:
            return Fraction(rate)
    raise AssertionError(f"la escala publicada no tiene tramo con suelo {floor_cents}")


def test_la_frontera_de_la_escala_estatal_se_mide_en_el_centimo() -> None:
    scale = dict((floor, rate) for floor, _, rate in remuneration.state_scale_brackets())
    threshold = 12_450 * EUR
    assert threshold in scale, "el umbral tiene que ser un tramo de la escala publicada"
    first = Fraction(scale[0])
    second = Fraction(scale[threshold])
    assert first < second

    increment = 1_000 * EUR
    points = remuneration.bracket_boundary(threshold_cents=threshold, increment_cents=increment)
    assert [p.declared_base_cents for p in points] == [
        threshold - increment,
        threshold - 1,
        threshold,
        threshold + 1,
    ]
    # La base liquidable general del canal factura es la renta declarada: la frontera cae en el céntimo.
    assert all(p.general_taxable_base_cents == p.declared_base_cents for p in points)

    # `u − Δ` termina justo en el umbral y paga el tramo bajo; un céntimo más y paga el tramo alto.
    assert points[0].state_rate is not None and Fraction(points[0].state_rate) == first
    for point in points[1:]:
        assert point.state_rate is not None and Fraction(point.state_rate) == second


def test_el_marginal_sale_de_dos_ejecuciones_y_no_de_una_tabla() -> None:
    measurement = remuneration.marginal(remuneration.professional_channel(), increment_cents=1_000 * EUR)
    assert measurement.base_increment_cents == 1_000 * EUR
    for point in measurement.points:
        assert point["state"] == states.State.DETERMINED.value
        assert point["delta_cents"] == point["candidate_cents"] - point["baseline_cents"]
    # La base cruza el umbral: el tipo medido queda entre los dos tramos, no en uno de ellos.
    threshold = 12_450 * EUR
    base = measurement.baseline_base_cents
    assert base is not None and base < threshold < base + 1_000 * EUR
    first = Fraction(dict((floor, rate) for floor, _, rate in remuneration.state_scale_brackets())[0])
    second = Fraction(
        dict((floor, rate) for floor, _, rate in remuneration.state_scale_brackets())[threshold]
    )
    rate = measurement.rate_on_base("irpf_estatal")
    assert rate is not None and first < rate < second


def test_el_canal_laboral_mide_sobre_la_base_y_no_sobre_el_bruto() -> None:
    measurement = remuneration.marginal(remuneration.employment_channel(), increment_cents=1_000 * EUR)
    assert measurement.base_increment_cents is not None
    assert measurement.base_increment_cents < 1_000 * EUR, "la cotización se come parte del incremento"
    assert any("cotización" in note for note in measurement.notes)


# --------------------------------------------------------------------------- #
# Frontera 4 — tramo de inicio del art. 95.1 RIRPF (período de inicio y dos siguientes)
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize(
    ("period_index", "communicated", "exercised_before", "expected_rate", "expected_amount"),
    [
        (0, True, False, Fraction(7, 100), 910 * EUR),
        (2, True, False, Fraction(7, 100), 910 * EUR),
        (3, True, False, Fraction(15, 100), 1_950 * EUR),
        (2, False, False, Fraction(15, 100), 1_950 * EUR),
        (2, True, True, Fraction(15, 100), 1_950 * EUR),
    ],
)
def test_frontera_del_tramo_de_inicio_de_la_actividad_profesional(
    period_index: int,
    communicated: bool,
    exercised_before: bool,
    expected_rate: Fraction,
    expected_amount: int,
) -> None:
    channel = remuneration.professional_channel()
    compensation = channel.case.compensation
    assert compensation is not None and compensation.professional_withholding is not None
    facts_ = replace(
        compensation.professional_withholding,
        start_up_tax_period_index=period_index,
        start_up_conditions_communicated_to_payer=communicated,
        activity_exercised_in_year_before_start=exercised_before,
    )
    case = replace(channel.case, compensation=replace(compensation, professional_withholding=facts_))
    withholding = irpf.professional_withholding(case)
    assert withholding.amount_cents == expected_amount
    gross = compensation.gross_cents
    assert gross is not None
    assert Fraction(withholding.amount_cents, gross) == expected_rate


# --------------------------------------------------------------------------- #
# Documento e informe
# --------------------------------------------------------------------------- #


def test_el_documento_generado_no_se_edita_a_mano() -> None:
    rep = remuneration.report()
    assert remuneration.DOC_PATH.is_file(), "falta docs/vertical/REMUNERATION_ORDINARY.md"
    assert remuneration.DOC_PATH.read_text(encoding="utf-8") == remuneration.render_markdown(rep)


def test_el_informe_json_publica_los_estados_y_los_parametros() -> None:
    payload = remuneration.report().as_json()
    assert payload["synthetic"] is True
    assert [channel["channel"] for channel in payload["channels"]] == list(remuneration.CHANNELS)
    assert payload["parameters"]["nature"].startswith("parámetros sintéticos")
    for channel in payload["channels"]:
        for magnitude in channel["magnitudes"]:
            assert magnitude["state"] in {state.value for state in states.State}
