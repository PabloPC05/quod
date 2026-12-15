"""Smoke conjunto: las dos alternativas sintéticas ejecutadas con el Catala real de `main`.

Lo que se comprueba, y por qué importa:

1. **Los módulos se ejecutan de verdad.** `Lis_taxable_base`, `Lis_tax_rate` y
   `Galicia_isd_ordinary_liquidation` salen de `_target/python`; el `sha256` registrado en
   `MODULE_SHA256` se compara con el del `.catala_en.md` real, de modo que una cifra del registro no
   se hereda de una ejecución anterior a un cambio del módulo.
2. **Una base no es una cuota y una ausencia no es un cero.** El término del IS está `unavailable`
   con la base y el tipo determinados; el ISD de la alternativa sin donación es `not_applicable` sin
   importe; el de la donación genuina es la cuota del adaptador.
3. **La equivalencia no se fuerza.** Las dos alternativas se comparan por hechos y el resultado es
   que no son equivalentes, con sus motivos; el orden no procede.
4. **El perímetro se publica entero.** Un par (actor, ejercicio, impuesto) omitido no se lee como
   «no hay impuesto»: el módulo lo rechaza.

Casos sintéticos, marcados `synthetic_non_decisional`: no cierran cobertura ni acreditan exactitud
fiscal, y sin `_target/python` las pruebas del backend se saltan.
"""

from __future__ import annotations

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


# --------------------------------------------------------------------------- #
# IS: la base y el tipo salen de Catala; la cuota sigue sin cifra
# --------------------------------------------------------------------------- #


@BACKEND_TESTS
def test_el_is_publica_base_y_tipo_y_deja_la_cuota_sin_cifra(joint: smoke.JointSmoke):
    for run, expected_base in (
        (joint.baseline(), 9_500_000),
        (joint.candidate(), 13_500_000),
    ):
        term = next(t for t in joint.terms_of(run, "sociedad_x") if t.tax == "impuesto_sociedades")
        assert term.state is states.State.UNAVAILABLE
        assert term.amount_cents is None
        assert term.blocked_by == ("W4-IS-07 (cuota íntegra)",)
        determinations = {item.name: item for item in run.determinations}
        assert determinations["impuesto_sociedades.taxable_base"].amount_cents == expected_base
        assert determinations["impuesto_sociedades.single_tax_rate"].rate_text == "1/4"
        # La evidencia del término cita los dos *scope* ejecutados y su estado de cobertura leído.
        references = {item.reference for item in term.evidence}
        assert "Lis_taxable_base.LisTaxableBase.outcome.amounts.taxable_base" in references
        assert "Lis_tax_rate.LisTaxRate.single_tax_rate" in references
        coverage = {item.coverage_state for item in term.evidence if item.kind == "catala"}
        assert "pendiente" in coverage, "la base está `pendiente` y el estado no se puede subir"


@BACKEND_TESTS
def test_el_delta_de_la_base_es_el_gasto_que_cambia(joint: smoke.JointSmoke):
    deltas = {item.name: item for item in joint.determination_deltas}
    base = deltas["impuesto_sociedades.taxable_base"]
    assert base.delta_cents == smoke.SALARY_CENTS
    assert base.baseline_cents == 9_500_000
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
        assert run.total_cents() is None
        assert run.total_blockers() == ("impuesto_sociedades de sociedad_x en 2026: unavailable",)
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
