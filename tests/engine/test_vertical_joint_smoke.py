"""Smoke conjunto: las dos alternativas sintéticas ejecutadas con el Catala real de `main`.

Lo que se comprueba, y por qué importa:

1. **Los módulos se ejecutan de verdad.** `Lis_taxable_base`, `Lis_tax_rate`, `Lis_gross_tax`,
   `Lis_net_tax` y `Galicia_isd_ordinary_liquidation` salen de `_target/python`; el `sha256`
   registrado en `MODULE_SHA256` se compara con el del `.catala_en.md` real, de modo que una cifra
   del registro no se hereda de una ejecución anterior a un cambio del módulo.
2. **Una base no es una cuota y una cuota líquida no es la cuota a ingresar.** El término del IS es
   la cuota líquida ordinaria del art. 30.2 —el hecho sintético acredita el caso nulo— con la íntegra
   y la base publicadas aparte y con nombre propio; el ISD de la alternativa sin donación es
   `not_applicable` sin importe; el de la donación genuina es la cuota del adaptador. El total es
   `None` aunque todos los términos estén determinados, porque el perímetro es parcial.
3. **La equivalencia no se fuerza.** Las dos alternativas se comparan por hechos y el resultado es
   que no son equivalentes, con sus motivos; el orden no procede.
4. **El perímetro se publica entero.** Un par (actor, ejercicio, impuesto) omitido no se lee como
   «no hay impuesto»: el módulo lo rechaza.

Casos sintéticos, marcados `synthetic_non_decisional`: no cierran cobertura ni acreditan exactitud
fiscal, y sin `_target/python` las pruebas del backend se saltan.
"""

from __future__ import annotations

from datetime import date

import pytest

import vertical_catala as vc
import vertical_joint_smoke as smoke
import vertical_ports as ports
import vertical_states as states

pytestmark = pytest.mark.synthetic_non_decisional

BACKEND_TESTS = pytest.mark.skipif(
    not (vc.available("lis_2026") and vc.available("ccaa_2026")),
    reason="hace falta `_target/python` (nix develop + scripts/clerk_slot.sh clerk build)",
)


@pytest.fixture(scope="module")
def joint() -> smoke.JointSmoke:
    return smoke.build()


# --------------------------------------------------------------------------- #
# Registro de huellas y de la ejecución
# --------------------------------------------------------------------------- #


@BACKEND_TESTS
def test_las_huellas_registradas_son_las_del_fichero_real():
    """El registro no hereda una huella: si el módulo cambia, esta prueba lo dice."""
    for name, digest in smoke.MODULE_SHA256.items():
        assert vc.module_path(name) is not None, f"{name} no está en `src/`"
        assert vc.module_sha256(name) == digest, (
            f"{name} cambió: reejecuta `python3 engine/vertical_joint_smoke.py doc --write`"
        )


@BACKEND_TESTS
def test_el_documento_es_la_render_de_la_ejecucion_real(joint: smoke.JointSmoke):
    document = smoke.DOCUMENT
    assert document.is_file(), "falta docs/vertical/JOINT_SMOKE.md"
    assert document.read_text(encoding="utf-8") == smoke.render_markdown(joint), (
        "el registro no coincide con la ejecución; regenéralo con "
        "`python3 engine/vertical_joint_smoke.py doc --write`"
    )


@BACKEND_TESTS
def test_la_cotizacion_patronal_no_se_presenta_dentro_de_la_caja_declarada(
    joint: smoke.JointSmoke,
):
    """La caja declarada de la sociedad es el salario y no lleva dentro la aportación patronal.

    El hallazgo era una contradicción del propio registro: tabulaba la aportación del empresario
    como coste de la sociedad y a la vez publicaba una caja de la sociedad que no la contenía, con
    un límite que decía que el coste de la Seguridad Social estaba «dentro de la caja de la
    sociedad». Las dos cifras son correctas y no se tocan —12.560,04 lo determinan la base y la
    tabla declaradas del perfil, y −40.000,00 es el salario declarado—; lo que se comprueba es que
    el enunciado diga la relación: la cuota se paga **además** del salario bruto y el coste en caja
    de la sociedad es la suma de las dos.
    """
    baseline = joint.baseline()
    company = baseline.alternative.case.company.id
    exercise = baseline.alternative.case.exercise
    declared = baseline.alternative.signature.total_by_actor_exercise()[(company, exercise)]
    filas = [
        flow
        for flow in baseline.flows
        if flow.concept == "cotizacion_ss" and flow.actor == company
    ]
    assert len(filas) == 1, "la aportación del empresario se publica una sola vez"
    employer = filas[0].amount_cents
    # 104.667 céntimos al mes (333.333 x 31,40 %) por los doce meses del ejercicio.
    assert employer == 1_256_004
    # La firma declarada es el salario, con su signo, y no incluye la cuota patronal.
    assert declared == -smoke.SALARY_CENTS
    assert declared != -(smoke.SALARY_CENTS + employer)
    document = smoke.render_markdown(joint)
    # La fila de caja del registro es la cifra que sale del motor, no una tecleada aparte.
    assert f"| A | {company} | {exercise} | cotizacion_ss | {smoke._eur(employer)} |" in document
    # El registro dice la relación donde el lector la lee: en los flujos y en la comparación. El
    # texto va partido en líneas, así que se compara sin los saltos de línea.
    texto = " ".join(document.split())
    assert "no está dentro de la caja declarada" in texto
    assert "no forma parte de esa firma" in texto
    assert smoke._eur(smoke.SALARY_CENTS + employer) in texto
    # La afirmación que se retiró no vuelve, ni con esta letra ni con la del perímetro: la cuota no
    # se presenta «dentro» de la caja de la sociedad ni «pagada en su caja».
    assert "dentro de la caja de la sociedad" not in texto
    assert "lo paga una sola vez en su caja" not in texto
    assert "en su caja" not in texto


# --------------------------------------------------------------------------- #
# IS: íntegra y líquida salen de Catala, por separado y con nombre propio
# --------------------------------------------------------------------------- #

@BACKEND_TESTS
def test_el_is_publica_integra_y_liquida_separadas_de_la_base(joint: smoke.JointSmoke):
    for run, expected_base, expected_tax in (
        (joint.baseline(), 8_243_996, 2_060_999),
        (joint.candidate(), 13_500_000, 3_375_000),
    ):
        term = next(t for t in joint.terms_of(run, "sociedad_x") if t.tax == "impuesto_sociedades")
        determinations = {item.name: item for item in run.determinations}
        # La base no es la cuota: cada magnitud lleva su nombre.
        assert determinations["impuesto_sociedades.taxable_base"].amount_cents == expected_base
        assert determinations["impuesto_sociedades.cuota_integra"].amount_cents == expected_tax
        assert determinations["impuesto_sociedades.cuota_liquida"].amount_cents == expected_tax
        # Con 1.200.000,00 de cifra de negocios rige el tipo único del art. 29.1: 25 % de la base.
        assert determinations["impuesto_sociedades.single_tax_rate"].rate_text == "1/4"
        assert not [
            name for name in determinations if name.startswith("impuesto_sociedades.applicable_scale")
        ]
        # El término es la cuota líquida —el hecho acredita el caso nulo del art. 30.2— y no la
        # cuota a ingresar: la diferencial y los pagos a cuenta siguen sin publicar.
        assert term.state is states.State.DETERMINED
        assert term.amount_cents == expected_tax
        assert term.blocked_by == ("cuota_diferencial_is",)
        # La evidencia del término cita los cuatro *scope* ejecutados y su estado de cobertura.
        references = {item.reference for item in term.evidence}
        assert "Lis_taxable_base.LisTaxableBase.outcome.amounts.taxable_base" in references
        assert "Lis_tax_rate.LisTaxRate.single_tax_rate" in references
        assert "Lis_gross_tax.LisGrossTax.outcome.gross_tax" in references
        assert "Lis_net_tax.LisNetTax.outcome.net_tax" in references
        coverage = {item.coverage_state for item in term.evidence if item.kind == "catala"}
        assert "pendiente" in coverage, "la base está `pendiente` y el estado no se puede subir"


@BACKEND_TESTS
def test_la_liquida_no_se_publica_sin_la_acreditacion_del_caso_nulo():
    """Sin el caso nulo acreditado, la íntegra se publica y la líquida no: no se rellena."""
    facts = _company_facts(net_tax_adjustments_certified_nil=None)
    result = ports.CatalaCompanyTaxPort(facts).company_tax(
        ports.PortRequest(actor="sociedad_x", exercise=2026)
    )
    assert result.state is states.State.UNAVAILABLE
    assert result.amount_cents is None
    assert result.blocked_by == ("cuota_liquida_is",)
    names = {item.name: item for item in result.determinations}
    assert names["impuesto_sociedades.taxable_base"].amount_cents == 1_000_000
    assert names["impuesto_sociedades.cuota_integra"].amount_cents == 190_000
    assert "impuesto_sociedades.cuota_liquida" not in names
    assert "net_tax_adjustments_certified_nil" in result.reason


@BACKEND_TESTS
def test_el_art_30_bis_deja_la_liquida_fuera_y_la_integra_publicada():
    facts = _company_facts(entity_subject_to_article_30_bis=True)
    result = ports.CatalaCompanyTaxPort(facts).company_tax(
        ports.PortRequest(actor="sociedad_x", exercise=2026)
    )
    assert result.state is states.State.UNAVAILABLE
    assert result.blocked_by == ("cuota_liquida_is",)
    names = {item.name: item for item in result.determinations}
    assert names["impuesto_sociedades.cuota_integra"].amount_cents == 190_000
    assert "impuesto_sociedades.cuota_liquida" not in names
    assert "Article30BisNotModeled" in result.reason


@BACKEND_TESTS
def test_la_base_negativa_no_es_una_base_desconocida():
    """Base negativa: base publicada con su importe y sin cuota; ningún hecho falta."""
    facts = _company_facts(accounting_result_cents=-500_000)
    result = ports.CatalaCompanyTaxPort(facts).company_tax(
        ports.PortRequest(actor="sociedad_x", exercise=2026)
    )
    assert result.state is states.State.UNAVAILABLE
    assert result.amount_cents is None
    # No falta ningún hecho: la ausencia de cuota es la del art. 26, no la de un dato.
    assert result.blocked_by == ()
    assert "art. 26" in result.reason or "arts. 10.1 y 26" in result.reason
    names = {item.name: item for item in result.determinations}
    assert names["impuesto_sociedades.taxable_base"].amount_cents == -500_000
    assert "impuesto_sociedades.cuota_integra" not in names
    # Y una base sin determinar sí nombra hechos y no publica ninguna magnitud.
    unknown = ports.CatalaCompanyTaxPort(
        _company_facts(adjustments_certified_complete=None)
    ).company_tax(ports.PortRequest(actor="sociedad_x", exercise=2026))
    assert unknown.blocked_by and unknown.determinations == ()


@BACKEND_TESTS
def test_la_cuota_cero_por_perdida_acreditada_es_una_cuota_determinada():
    """Resultado 10.000,00 compensado con 10.000,00 acreditados: base 0,00 y cuota 0,00."""
    facts = _company_facts(accounting_result_cents=1_000_000, prior_period_loss_offset_cents=1_000_000)
    result = ports.CatalaCompanyTaxPort(facts).company_tax(
        ports.PortRequest(actor="sociedad_x", exercise=2026)
    )
    assert result.state is states.State.DETERMINED
    assert result.amount_cents == 0
    names = {item.name: item for item in result.determinations}
    assert names["impuesto_sociedades.taxable_base"].amount_cents == 0
    assert names["impuesto_sociedades.cuota_integra"].amount_cents == 0
    assert names["impuesto_sociedades.cuota_liquida"].amount_cents == 0
    # La evidencia de la base cita la renta del período y la compensación del art. 26.1.
    detail = names["impuesto_sociedades.taxable_base"].evidence[0].detail
    assert "10,000.00" in detail and "compensación" in detail


@BACKEND_TESTS
def test_el_delta_de_la_base_es_el_coste_en_caja_de_la_sociedad(joint: smoke.JointSmoke):
    """La base no se queda con el salario: el Δ es el coste en caja completo de la sociedad.

    En A la sociedad paga el salario bruto y la aportación patronal; las dos son gasto devengado y
    contabilizado en el ejercicio y las dos bajan la base del art. 10, así que la diferencia de base
    frente a B es 40.000,00 + 12.560,04 y no el salario solo.
    """
    deltas = {item.name: item for item in joint.determination_deltas}
    base = deltas["impuesto_sociedades.taxable_base"]
    employer = smoke._employer_contribution_flow(joint.baseline())
    assert employer is not None
    assert base.delta_cents == smoke.SALARY_CENTS + employer.amount_cents
    assert base.baseline_cents == 8_243_996
    assert base.candidate_cents == 13_500_000


# --------------------------------------------------------------------------- #
# ISD: donación genuina sí, remuneración no
# --------------------------------------------------------------------------- #


@BACKEND_TESTS
def test_la_retribucion_no_se_convierte_en_donacion(joint: smoke.JointSmoke):
    term = next(t for t in joint.terms_of(joint.baseline(), "socio_a") if t.tax == "isd")
    assert term.state is states.State.NOT_APPLICABLE
    assert term.amount_cents is None
    assert term.blocked_by == ()
    assert not [item for item in joint.baseline().determinations if item.name.startswith("isd.")]


@BACKEND_TESTS
def test_la_donacion_genuina_se_liquida_con_el_adaptador_gallego(joint: smoke.JointSmoke):
    term = next(t for t in joint.terms_of(joint.candidate(), "socio_a") if t.tax == "isd")
    assert term.state is states.State.DETERMINED
    assert term.amount_cents == 200_000
    determinations = {item.name: item for item in joint.candidate().determinations}
    assert determinations["isd.taxable_base"].amount_cents == smoke.GIFT_CENTS
    assert determinations["isd.taxable_base_after_reductions"].amount_cents == smoke.GIFT_CENTS
    assert determinations["isd.gross_tax"].amount_cents == term.amount_cents
    # El sujeto pasivo es un hecho: W5-ISD-02 sigue `pendiente` y el término lo dice.
    assert term.blocked_by == ("W5-ISD-02 (sujeto pasivo)",)
    coverage = {item.coverage_state for item in term.evidence if item.kind == "catala"}
    assert coverage == {"pendiente"}


# --------------------------------------------------------------------------- #
# Totales, perímetro y comparación
# --------------------------------------------------------------------------- #


@BACKEND_TESTS
def test_el_total_es_ausente_y_el_subtotal_solo_suma_lo_determinado(joint: smoke.JointSmoke):
    for run in joint.alternatives:
        # El perímetro no está cerrado: el total es `Absent` aunque todos los términos estén
        # determinados, y el bloqueo lo dice con las piezas que faltan.
        assert run.total_cents() is None
        # Y no es porque falte una cifra: todos los términos presentes están cerrados.
        assert all(
            term.state in (states.State.DETERMINED, states.State.NOT_APPLICABLE)
            for term in run.terms
        )
        blockers = run.total_blockers()
        assert any("el perímetro es parcial" in blocker for blocker in blockers)
        determined = sum(
            term.amount_cents or 0 for term in run.terms if term.state is states.State.DETERMINED
        )
        assert run.subtotal_cents() == determined
        # Ni el ISD `not_applicable` ni la cuota del IS suman al subtotal.
        assert all(term.amount_cents is None for term in run.terms if not term.counted)


@BACKEND_TESTS
def test_el_perimetro_se_publica_entero_sin_pares_omitidos(joint: smoke.JointSmoke):
    for run in joint.alternatives:
        published = {(term.actor, term.tax) for term in run.terms}
        expected = {
            (actor, tax) for actor, taxes in smoke.SMOKE_PERIMETER.items() for tax in taxes
        }
        assert published == expected


@BACKEND_TESTS
def test_la_equivalencia_no_se_fuerza_y_no_se_ordena(joint: smoke.JointSmoke):
    assert joint.equivalent is False
    reasons = " ".join(joint.equivalence_reasons)
    assert "sociedad_x" in reasons
    assert "canal" in reasons


@BACKEND_TESTS
def test_el_delta_de_cuota_solo_existe_donde_las_dos_alternativas_tienen_cifra(
    joint: smoke.JointSmoke,
):
    for point in joint.deltas:
        if point.state is states.State.DETERMINED:
            assert point.baseline_cents is not None and point.candidate_cents is not None
            assert point.delta_cents == point.candidate_cents - point.baseline_cents
        else:
            assert point.delta_cents is None
            assert "no se lee como cero" in point.note


# --------------------------------------------------------------------------- #
# Hechos incoherentes: se rechazan, no se corrigen (sin backend)
# --------------------------------------------------------------------------- #


def _company_facts(**overrides) -> ports.CompanyTaxFacts:
    """Hechos del IS completos: todos los campos declarados y ninguno certificado por defecto."""
    base: dict[str, object] = dict(
        accounting_result_cents=1_000_000,
        net_turnover_previous_period_cents=90_000_000,
        adjustments=(),
        adjustments_certified_complete=True,
        reversal_of_non_deductible_expense_applies=False,
        prior_period_loss_offset_cents=0,
        loss_offset_limit_certified=True,
        entity_meets_article_101=False,
        entity_is_newly_created=False,
        positive_base_period_ordinal_as_new_entity=0,
        entity_is_asset_holding=False,
        tax_period_start_date=date(2026, 1, 1),
        tax_period_end_date=date(2026, 12, 31),
        entity_applies_article_105=False,
        net_tax_adjustments_certified_nil=True,
        entity_subject_to_article_30_bis=False,
    )
    base.update(overrides)
    return ports.CompanyTaxFacts(**base)  # type: ignore[arg-type]


def _gift_facts(**overrides) -> ports.GiftTaxFacts:
    """Hechos del ISD completos: la calificación va declarada, no presunta."""
    base: dict[str, object] = dict(
        asset_value_cents=4_000_000,
        deductible_charges_cents=0,
        deductible_debts_cents=0,
        relationship_group="GroupII",
        preexisting_wealth_cents=0,
        regional_reductions_regulated=True,
        regional_regulation_applicable=True,
        regional_scale_approved=True,
        regional_coefficients_approved=True,
        donation_formalized_in_public_deed=True,
        liberality_proven=True,
        donee_acceptance_proven=True,
        merit_or_service_rendered_to_donor=False,
        service_constitutes_payable_debt=False,
        donee_bears_charge_below_value=False,
        onerous_consideration_paid=False,
        title_is_succession_or_life_insurance=False,
        assets_covered_by_article_20_6=False,
        recipient_is_legal_person=False,
        recipient_is_physical_person=True,
        real_obligation_to_contribute=False,
        real_estate_located_abroad=False,
        taxpayer_or_donor_not_resident=False,
    )
    base.update(overrides)
    return ports.GiftTaxFacts(**base)  # type: ignore[arg-type]


def test_certificacion_desconocida_no_publica_una_base_inventada():
    """`adjustments_certified_complete=None` no es «completo»: el puerto no ejecuta la cadena."""
    facts = _company_facts(adjustments_certified_complete=None)
    assert "adjustments_certified_complete" in facts.missing_facts()
    result = ports.CatalaCompanyTaxPort(facts).company_tax(
        ports.PortRequest(actor="sociedad_x", exercise=2026)
    )
    assert result.state is states.State.UNAVAILABLE
    assert result.amount_cents is None
    assert result.determinations == ()
    assert "adjustments_certified_complete" in result.reason
    assert "W4-IS-03" in result.blocked_by


def test_reversion_desconocida_no_certifica_el_agregado():
    """Sin declaración de la reversión no se puede afirmar que no aplica ni certificar el agregado."""
    facts = _company_facts(reversal_of_non_deductible_expense_applies=None)
    assert "reversal_of_non_deductible_expense_applies" in facts.missing_facts()
    result = ports.CatalaCompanyTaxPort(facts).company_tax(
        ports.PortRequest(actor="sociedad_x", exercise=2026)
    )
    assert result.state is states.State.UNAVAILABLE
    assert result.amount_cents is None
    assert result.determinations == ()
    assert "reversal_of_non_deductible_expense_applies" in result.reason
    assert "W4-IS-11" in result.blocked_by

    # Y declararla aplicable con el agregado completo sigue siendo una contradicción.
    with pytest.raises(ports.PortIncoherent):
        _company_facts(reversal_of_non_deductible_expense_applies=True)


def test_sin_limite_del_art_26_1_acreditado_no_hay_base():
    facts = _company_facts(loss_offset_limit_certified=None)
    assert "loss_offset_limit_certified" in facts.missing_facts()
    result = ports.CatalaCompanyTaxPort(facts).company_tax(
        ports.PortRequest(actor="sociedad_x", exercise=2026)
    )
    assert result.state is states.State.UNAVAILABLE
    assert result.amount_cents is None
    assert "W4-IS-05" in result.blocked_by


def test_un_periodo_de_366_dias_con_el_29_de_febrero_es_de_doce_meses():
    """2028 es bisiesto: 2028-01-01 a 2028-12-31 son 366 días inclusive y siguen siendo doce meses."""
    facts = _company_facts(
        tax_period_start_date=date(2028, 1, 1),
        tax_period_end_date=date(2028, 12, 31),
    )
    assert facts.tax_period_days == 366
    assert facts.missing_facts() == ()


def test_un_periodo_de_366_dias_sin_el_29_de_febrero_excede_de_doce_meses():
    with pytest.raises(ports.PortIncoherent):
        _company_facts(
            tax_period_start_date=date(2027, 1, 1),
            tax_period_end_date=date(2028, 1, 1),
        )
    # Un año natural no bisiesto son 365 días y sí es un período del art. 27.
    assert (
        _company_facts(
            tax_period_start_date=date(2027, 1, 1),
            tax_period_end_date=date(2027, 12, 31),
        ).tax_period_days
        == 365
    )


def test_un_periodo_desordenado_o_de_mas_de_366_dias_se_rechaza():
    with pytest.raises(ports.PortIncoherent):
        _company_facts(
            tax_period_start_date=date(2026, 12, 31),
            tax_period_end_date=date(2026, 1, 1),
        )
    with pytest.raises(ports.PortIncoherent):
        _company_facts(
            tax_period_start_date=date(2028, 1, 1),
            tax_period_end_date=date(2029, 1, 2),
        )
    # Sin las dos fechas no hay días: es un hueco, no un ejercicio natural de 365 de oficio.
    assert _company_facts(tax_period_end_date=None).tax_period_days is None
    assert "tax_period_end_date" in _company_facts(tax_period_end_date=None).missing_facts()


def test_la_donacion_sin_calificacion_declarada_no_se_liquida():
    """Sin liberalidad, aceptación o parentesco declarados no se presume la donación."""
    facts = _gift_facts(liberality_proven=None)
    assert facts.missing_facts() == ("liberality_proven",)
    result = ports.CatalaGiftTaxPort(facts).gift_tax(
        ports.PortRequest(actor="socio_a", exercise=2026)
    )
    assert result.state is states.State.UNAVAILABLE
    assert result.amount_cents is None
    assert result.determinations == ()
    assert "liberality_proven" in result.reason
    assert "W5-ISD-01" in result.blocked_by

    # El grupo de parentesco no tiene valor por defecto: `None` es «no consta», no `GroupII`.
    assert ports.GiftTaxFacts().relationship_group is None
    assert "relationship_group" in ports.GiftTaxFacts().missing_facts()


@BACKEND_TESTS
def test_el_regimen_de_escala_no_publica_el_tipo_unico_testigo():
    """Con la escala aplicable, el 25 por ciento del *scope* es testigo y no se certifica."""
    facts = _company_facts(net_turnover_previous_period_cents=90_000_000)
    result = ports.CatalaCompanyTaxPort(facts).company_tax(
        ports.PortRequest(actor="sociedad_x", exercise=2026)
    )
    names = {item.name: item for item in result.determinations}
    assert "impuesto_sociedades.single_tax_rate" not in names
    limit = names["impuesto_sociedades.applicable_scale.first_bracket_limit"]
    assert limit.amount_cents == 5_000_000  # 50.000,00 al 19 %
    assert names["impuesto_sociedades.applicable_scale.first_bracket_rate"].rate_text == "19/100"
    assert names["impuesto_sociedades.applicable_scale.second_bracket_rate"].rate_text == "21/100"
    # El último tramo es «en adelante»: no se publica un límite que la escala no fija.
    assert "impuesto_sociedades.applicable_scale.second_bracket_limit" not in names
    # Con base 10.000,00 y la escala de micropymes, la cuota es 10.000,00 × 19 % = 1.900,00: el
    # tipo del ejercicio no es el 25 por ciento testigo de `LisTaxRate`.
    assert names["impuesto_sociedades.cuota_integra"].amount_cents == 190_000
    assert result.state is states.State.DETERMINED
    assert result.amount_cents == 190_000
    # La evidencia de la cuota íntegra dice que el régimen aplicado fue la escala.
    gross = names["impuesto_sociedades.cuota_integra"].evidence[0]
    assert "escala del art. 29.1" in gross.detail


@BACKEND_TESTS
def test_la_aportacion_patronal_entra_en_la_base_imponible_del_is(joint: smoke.JointSmoke):
    """El hallazgo del auditor: la cuota patronal se publicaba como coste y no entraba en la base.

    La aportación del empresario es gasto de personal devengado y contabilizado en el ejercicio
    (arts. 11.1 y 11.3.1.º LIS) y no está en la lista cerrada de no deducibles del art. 15 LIS, así
    que la base del art. 10.3 LIS se determina sobre el resultado contable que ya la lleva. La
    prueba no toca ninguna cifra declarada: compone la base pieza a pieza con el importe que publica
    el motor de cotización.
    """
    run = joint.baseline()
    employer = smoke._employer_contribution_flow(run)
    assert employer is not None
    assert employer.amount_cents == 1_256_004
    declared = run.alternative.company.accounting_result_cents
    assert declared == smoke.ACCOUNTING_RESULT_BEFORE_EMPLOYER_CONTRIBUTION_CENTS
    corrections = smoke.TEST_ADJUSTMENT[1]
    determinations = {item.name: item for item in run.determinations}
    base = determinations["impuesto_sociedades.taxable_base"].amount_cents
    cuota = determinations["impuesto_sociedades.cuota_integra"].amount_cents
    # La base es el resultado contable con la cuota dentro, más las correcciones certificadas.
    assert base == declared - employer.amount_cents + corrections
    # Y el defecto del hallazgo es exactamente esa cuota: sin contabilizarla la base sería 95.000,00
    # y la cuota 23.750,00, no 82.439,96 y 20.609,99.
    assert base != declared + corrections
    assert (declared + corrections) - base == employer.amount_cents
    assert base == 8_243_996
    assert cuota == base // 4
    assert determinations["impuesto_sociedades.cuota_liquida"].amount_cents == cuota
    # El registro publica la composición y el motivo, no solo el resultado.
    document = smoke.render_markdown(joint)
    assert (
        f"| A | {smoke._eur(declared)} | {smoke._eur(-employer.amount_cents)} | "
        f"{smoke._eur(corrections)} | {smoke._eur(base)} |"
    ) in document
    texto = " ".join(document.split())
    assert "art. 15 LIS, así que baja la base" in texto
    assert "11.3.1.º LIS" in texto
    assert "baja la base del art. 10 LIS como gasto de personal" in texto


def test_la_composicion_de_la_base_no_admite_una_cifra_que_ignore_la_cuota():
    """La guarda del smoke: si la base no es resultado contable + correcciones, no se publica.

    Sin la guarda, restar la cuota del resultado contable y publicar una base que no la refleje
    dejaría el registro afirmando dos cosas incompatibles del mismo gasto.
    """
    facts = smoke._company_facts(1_000_000)
    charged = smoke._company_facts_after_employer_contribution(facts, 100_000)
    assert charged.accounting_result_cents == 900_000
    # Sin cuota determinada no se resta nada: el resultado contable se publica tal cual.
    assert smoke._company_facts_after_employer_contribution(facts, None) is facts
    corrections = smoke.TEST_ADJUSTMENT[1]

    def result_with_base(cents: int) -> ports.PortResult:
        return ports.PortResult(
            state=states.State.DETERMINED,
            amount_cents=cents,
            determinations=(
                ports.Determination(
                    name="impuesto_sociedades.taxable_base",
                    state=states.State.DETERMINED,
                    amount_cents=cents,
                ),
            ),
        )

    smoke._check_company_base_composition(charged, result_with_base(900_000 + corrections))
    with pytest.raises(ValueError):
        smoke._check_company_base_composition(charged, result_with_base(1_000_000 + corrections))


@BACKEND_TESTS
def test_la_cotizacion_se_cuenta_una_sola_vez(joint: smoke.JointSmoke):
    """La caja de la sociedad es el salario; la cotización sale como flujo calculado, no como carga."""
    salary_run = joint.baseline()
    cash = dict(
        ((actor, exercise), cents)
        for actor, exercise, cents in salary_run.alternative.signature.cash
    )
    assert cash[("sociedad_x", smoke.EXERCISE)] == -smoke.SALARY_CENTS
    assert not [t for t in salary_run.terms if t.tax == "cotizaciones_ss"]
    flows = [f for f in salary_run.flows if f.concept == "cotizacion_ss"]
    # Dos aportaciones, dos actores: la del trabajador y la del empresario, las dos calculadas.
    assert len(flows) == 2
    assert all(f.counted_in_burden is False for f in flows)
    assert {f.actor for f in flows} == {"socio_a", "sociedad_x"}
    assert all(f.amount_cents > 0 for f in flows)
    subtotal = salary_run.subtotal_cents()
    assert subtotal == sum(
        term.amount_cents or 0 for term in salary_run.terms if term.state is states.State.DETERMINED
    )
    # El flujo de cotización no entra en el subtotal (no es carga) y la cuota líquida del IS sí,
    # porque es un término determinado del perímetro; la cuota líquida es la del art. 30.2 sobre la
    # base que ya descontó la aportación patronal.
    assert subtotal == 2_823_636
    # B no tiene salario ni cotización: su caja no incluye la sociedad.
    gift_cash = dict(
        ((actor, exercise), cents)
        for actor, exercise, cents in joint.candidate().alternative.signature.cash
    )
    assert ("sociedad_x", smoke.EXERCISE) not in gift_cash
    assert not joint.candidate().flows


def test_los_hechos_del_is_no_declaran_completo_un_agregado_con_reversion():
    with pytest.raises(ports.PortIncoherent):
        ports.CompanyTaxFacts(
            accounting_result_cents=1_000,
            net_turnover_previous_period_cents=1_000,
            reversal_of_non_deductible_expense_applies=True,
            adjustments_certified_complete=True,
        )


def test_los_hechos_de_la_donacion_no_admiten_importes_negativos():
    with pytest.raises(ports.PortIncoherent):
        ports.GiftTaxFacts(asset_value_cents=-1)
    with pytest.raises(ports.PortIncoherent):
        ports.GiftTaxFacts(asset_value_cents=1_000, deductible_debts_cents=-1)
    with pytest.raises(ports.PortIncoherent):
        ports.GiftTaxFacts(asset_value_cents=1_000, preexisting_wealth_cents=-1)


def test_una_reduccion_negativa_o_con_origen_imposible_se_rechaza():
    with pytest.raises(ports.PortIncoherent):
        ports.ReductionFact(reduction_amount_cents=-1)
    with pytest.raises(ports.PortIncoherent):
        ports.ReductionFact(reduction_amount_cents=1_000, origin="Propia")
    with pytest.raises(ports.PortIncoherent):
        ports.ReductionFact(
            reduction_amount_cents=1_000,
            origin="RegionalOwn",
            replaced_state_reduction_cents=500,
        )
