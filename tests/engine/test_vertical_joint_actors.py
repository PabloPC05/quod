"""Ejecución conjunta por actor y ejercicio: contraste contra el Catala real y contra `main`.

Lo que se comprueba, y por qué importa:

1. **El ejercicio modelado se determina y el otro no.** 2026 sale de los *scopes* fusionados (IRPF
   estatal y gallego, IS y adaptador gallego del ISD); 2027 no tiene instantánea normativa en
   `sources/MANIFEST.json` y queda `unavailable` término a término, sin importe y con motivo. La
   lista de ejercicios se deriva del `MANIFEST`, no se escribe a mano.
2. **El donante no es contribuyente del ISD y su caja sí se publica.** El término es
   `not_applicable` sin importe (art. 5.b: el sujeto pasivo es el adquirente) y su caja de 40.000,00
   sale por el otro lado: una ausencia afirmada no es un cero y la caja no es una cuota.
3. **La NVP solo existe con la serie completa.** Con la caja declarada en los dos ejercicios y el
   tipo declarado del 6 %, la NVP es exacta al céntimo con un solo redondeo; con un ejercicio sin
   valor, no hay NVP: no se descuenta un hueco como si fuera cero.
4. **Ningún total y ninguna reordenación.** El perímetro es parcial, así que `total_cents` es `None`
   en todas las filas, el `subtotal` solo suma lo determinado y los términos de cada actor salen en
   `CHAIN_ORDER`, no en orden alfabético.
5. **El Δ contra `main` es cero donde el baseline tiene el par comparable** y es `None` donde no lo
   tiene (el donante, el ejercicio 2027): un término que el baseline no publica no es un Δ de cero.

Casos sintéticos, marcados `synthetic_non_decisional`: no cierran cobertura ni acreditan exactitud
fiscal, y sin `_target/python` las pruebas del backend se saltan.
"""

from __future__ import annotations

import hashlib
import re
from fractions import Fraction

import pytest

import vertical_catala as vc
import vertical_joint_actors as joint
import vertical_states as states

pytestmark = pytest.mark.synthetic_non_decisional

BACKEND_TESTS = pytest.mark.skipif(
    not (vc.available("lis_2026") and vc.available("ccaa_2026")),
    reason="hace falta `_target/python` (nix develop + scripts/clerk_slot.sh clerk build)",
)


@pytest.fixture(scope="module")
def joint_run() -> joint.JointActors:
    return joint.build()


# --------------------------------------------------------------------------- #
# Ejercicios y estados
# --------------------------------------------------------------------------- #


def test_los_ejercicios_modelados_salen_del_manifest():
    """La lista no se escribe a mano: se lee de `sources/MANIFEST.json`."""
    assert joint.EXERCISES == (2026, 2027)
    assert joint.modeled_exercises() == (2026,)


def test_un_ejercicio_sin_instantanea_no_se_calcula_ni_se_declara_no_aplicable():
    run = joint.run_actor_exercise("socio_a", 2027)
    assert run.executed is False
    assert [term.tax for term in run.terms] == ["irpf_estatal", "irpf_autonomico", "isd"]
    for term in run.terms:
        assert term.state is states.State.UNAVAILABLE
        assert term.amount_cents is None
        assert term.reason == joint.UNMODELLED_REASON
        assert "sources/MANIFEST.json" in term.blocked_by


def test_el_donante_en_2027_es_un_hueco_y_no_una_no_sujecion_afirmada():
    """Afirmar el art. 5.b) en 2027 exigiría leer la ley de 2027: sin instantánea, es un hueco."""
    run = joint.run_actor_exercise("donante_d", 2027)
    assert [term.state for term in run.terms] == [states.State.UNAVAILABLE]
    assert run.terms[0].amount_cents is None


# --------------------------------------------------------------------------- #
# Caja y valor actual neto
# --------------------------------------------------------------------------- #


def test_la_caja_declarada_por_actor_y_ejercicio():
    positions = {(item.actor, item.exercise): item for item in joint.cash_positions()}
    assert len(positions) == 6
    for exercise in joint.EXERCISES:
        assert positions[("socio_a", exercise)].net_cents() == joint.SALARY_CENTS
        assert positions[("sociedad_x", exercise)].net_cents() == -(
            joint.SALARY_CENTS + joint.SS_CENTS
        )
        assert positions[("donante_d", exercise)].net_cents() == -joint.GIFT_CENTS


def test_el_perimetro_no_atribuye_a_la_sociedad_la_cotizacion_del_socio():
    """Hallazgo del auditor: la caja no puede afirmar «a cargo de la sociedad» lo que el IRPF deduce
    del socio, y `sources/` no resuelve de quién es la cotización.

    El punto se declara **bloqueado** sin mover ningún esperado: la caja sigue siendo la del contrato
    congelado (§3) porque cambiarla cruzaría el esperado del Oracle ciego, y la cadena sigue
    recibiendo la cotización como gasto del trabajo porque quitarla rompería el Δ=0 contra `main`.
    """
    positions = {(item.actor, item.exercise): item for item in joint.cash_positions()}
    for exercise in joint.EXERCISES:
        # Los importes del contrato, sin tocar.
        assert positions[("socio_a", exercise)].net_cents() == joint.SALARY_CENTS
        assert positions[("sociedad_x", exercise)].net_cents() == -(
            joint.SALARY_CENTS + joint.SS_CENTS
        )
        detalles = " ".join(fact.detail for fact in positions[("sociedad_x", exercise)].facts)
        # Y la afirmación que el auditor señaló, retirada.
        assert "a cargo de la sociedad" not in detalles
        assert "`sources/`" in detalles and "Límites" in detalles
    # La cadena sigue pasando la cotización al rendimiento neto del trabajo: el punto no se tocó.
    assert joint._case().compensation.social_security_cents == joint.SS_CENTS
    # Y el bloqueo está publicado, con lo que falta y con los dos caminos que no se toman.
    bloqueos = [limite for limite in joint.LIMITS if "cotización de 2.000,00" in limite]
    assert len(bloqueos) == 1
    assert "bloqueada" in bloqueos[0]
    assert "art. 19.2.a LIRPF" in bloqueos[0]
    assert "LGSS art. 145.1" in bloqueos[0]
    # El texto legal del IRPF no atribuye las cotizaciones a nadie: es lo que falta por acreditar.
    lirpf = (joint.REPO_ROOT / "sources/lirpf_35_2006/2026/BOE-A-2006-20764.md").read_text(
        encoding="utf-8"
    )
    assert "a) Las cotizaciones a la Seguridad Social o a mutualidades generales obligatorias" in lirpf
    assert "a cargo del trabajador" not in lirpf
    assert "a cargo de la empresa" not in lirpf


def test_la_nvp_no_se_calcula_con_una_serie_incompleta():
    npv = joint.net_present_value("socio_a", "caja", {2026: joint.SALARY_CENTS})
    assert npv.state is states.State.UNAVAILABLE
    assert npv.value_cents is None
    assert "2027" in npv.reason
    assert npv.per_exercise == ((2026, joint.SALARY_CENTS), (2027, None))


def test_la_nvp_suma_la_caja_con_un_solo_redondeo_al_final():
    # +40.000,00 en 2026 y +40.000,00 en 2027 al 6 %: 4.000.000 + 4.000.000/1,06 =
    # 4.000.000 + 3.773.584,90566… = 7.773.584,90566… → un solo redondeo → 7.773.585 céntimos.
    npv = joint.net_present_value(
        "socio_a", "caja", {2026: joint.SALARY_CENTS, 2027: joint.SALARY_CENTS}
    )
    assert npv.state is states.State.DETERMINED
    assert npv.value_cents == 7_773_585


def test_la_nvp_de_la_carga_es_el_total_por_ejercicio_y_no_el_subtotal():
    """La serie de carga son los totales: si no se publican, no hay NVP que publicar."""
    npv = joint.net_present_value("socio_a", "carga", {2026: None, 2027: None})
    assert npv.state is states.State.UNAVAILABLE
    assert npv.value_cents is None


def test_el_redondeo_es_unico_y_mitad_hacia_arriba():
    assert joint._round_half_up(Fraction(5, 2)) == 3
    assert joint._round_half_up(Fraction(-5, 2)) == -3
    assert joint._round_half_up(Fraction(2_437_499, 100_000)) == 24
    # La suma exacta de la caja del socio antes de redondear: 412.000.000/53 céntimos.
    assert joint._round_half_up(Fraction(412_000_000, 53)) == 7_773_585


def test_el_factor_de_descuento_es_exacto_y_no_un_float():
    assert joint._discount_factor(2026) == Fraction(1)
    assert joint._discount_factor(2027) == Fraction(100, 106)


# --------------------------------------------------------------------------- #
# Cadena, totales y publicación
# --------------------------------------------------------------------------- #


def test_la_cadena_no_se_reordena(joint_run: joint.JointActors):
    for run in joint_run.runs:
        expected = [tax for tax in joint.CHAIN_ORDER if tax in joint.JOINT_PERIMETER[run.actor]]
        assert [term.tax for term in run.terms] == expected
        if len(expected) > 1:
            assert [term.tax for term in run.terms] != sorted(expected)


def test_el_orden_alfabetico_no_sale_publicado():
    """Aunque la entrada llegue ordenada por nombre, la cadena no se publica reordenada."""
    terms = list(joint.run_actor_exercise("socio_a", 2027).terms)
    alphabetical = sorted(terms, key=lambda term: term.tax)
    assert [term.tax for term in alphabetical] != [term.tax for term in terms]
    published = joint._in_chain_order("socio_a", alphabetical)
    assert [term.tax for term in published] == ["irpf_estatal", "irpf_autonomico", "isd"]


def test_un_perimetro_incompleto_se_rechaza():
    """Un par omitido no se lee como «no hay impuesto»."""
    terms = list(joint.run_actor_exercise("socio_a", 2027).terms)[:2]
    with pytest.raises(ValueError):
        joint._in_chain_order("socio_a", terms)


def test_los_pagos_a_cuenta_del_is_se_citan_contra_la_fuente():
    """Hallazgo del auditor: «arts. 17, 40 y 41» no sostenía la liquidación del IS.

    La cita se comprueba contra el BOE consolidado de `sources/`, no contra una lista heredada:
    el art. 40 es el pago fraccionado —deuda tributaria en el 40.5—, el art. 41 la deducción de las
    retenciones, ingresos a cuenta y pagos fraccionados de la cuota líquida, y el art. 17 la
    valoración de las transmisiones lucrativas y societarias, que no liquida el impuesto.
    """
    perimetro = dict(joint.OUTSIDE_PERIMETER)
    clave = next(item for item in perimetro if "pagos a cuenta" in item)
    motivo = perimetro[clave]
    assert "arts. 40 y 41" in motivo
    fuente = (joint.REPO_ROOT / "sources/lis_27_2014/2026/BOE-A-2014-12328.md").read_text(
        encoding="utf-8"
    )
    assert "###### Artículo 40. El pago fraccionado." in fuente
    assert (
        "###### Artículo 41. Deducción de las retenciones, ingresos a cuenta y pagos fraccionados."
        in fuente
    )
    assert "###### Artículo 17. Regla general y reglas especiales de valoración" in fuente
    # La LIS no usa «cuota diferencial»: es término del IRPF (art. 79 LIRPF), no del IS.
    assert "cuota diferencial" not in fuente
    assert "cuota diferencial" not in motivo
    # El art. 17 se nombra solo para descartarlo, no como precepto de la liquidación.
    assert "el art. 17 LIS regula la valoración" in motivo


def test_ningun_total_se_publica_mientras_el_perimetro_sea_parcial(joint_run: joint.JointActors):
    assert joint.PERIMETER_COMPLETE is False
    assert joint_run.perimeter.complete is False
    for position in joint_run.burden:
        assert position.total_cents is None
        assert position.blockers
    # El subtotal suma solo lo determinado y nunca se presenta como carga.
    for run in joint_run.runs:
        position = next(
            item for item in joint_run.burden if (item.actor, item.exercise) == (run.actor, run.exercise)
        )
        assert position.subtotal_cents == sum(
            term.amount_cents or 0 for term in run.terms if term.state is states.State.DETERMINED
        )


def test_no_hay_recommendation_ni_orden(joint_run: joint.JointActors):
    payload = joint_run.as_json()
    assert payload["ordering_allowed"] is False
    assert "recommendation" not in payload
    assert joint_run.ordering_allowed is False
    for key in (
        "generated_by",
        "commit",
        "backend",
        "build_command",
        "module_sha256",
        "actors",
        "exercises",
        "base_exercise",
        "modelled_exercises",
        "discount",
        "perimeter",
        "runs",
        "cash",
        "npv",
        "burden",
        "baseline",
        "deltas",
        "ordering_allowed",
        "notes",
        "limits",
    ):
        assert key in payload


def test_el_baseline_se_ejecuta_desde_main_y_se_demuestra():
    proof = joint.baseline_proof()
    assert proof.module == "engine/vertical_joint_smoke.py"
    assert proof.main_commit
    assert proof.module_sha256 == proof.main_module_sha256
    assert proof.unchanged_since_main is True
    for path in proof.engine_files_only_this_branch:
        assert path in joint.BRANCH_ONLY_ENGINE_FILES


# --------------------------------------------------------------------------- #
# Términos del ejercicio modelado (necesitan el backend)
# --------------------------------------------------------------------------- #


@BACKEND_TESTS
def test_2026_determina_los_tres_actores(joint_run: joint.JointActors):
    socio = joint_run.run_of("socio_a", 2026)
    assert [(term.tax, term.state, term.amount_cents) for term in socio.terms] == [
        ("irpf_estatal", states.State.DETERMINED, 398_350),
        ("irpf_autonomico", states.State.DETERMINED, 384_215),
        ("isd", states.State.DETERMINED, 200_000),
    ]
    sociedad = joint_run.run_of("sociedad_x", 2026)
    assert [(term.tax, term.amount_cents) for term in sociedad.terms] == [
        ("impuesto_sociedades", 2_375_000)
    ]
    donante = joint_run.run_of("donante_d", 2026)
    assert [(term.tax, term.state, term.amount_cents) for term in donante.terms] == [
        ("isd", states.State.NOT_APPLICABLE, None)
    ]
    assert donante.terms[0].evidence[0].kind == "hecho"


@BACKEND_TESTS
def test_los_terminos_determinados_citan_su_scope_y_su_huella(joint_run: joint.JointActors):
    for run in joint_run.runs:
        for term in run.terms:
            if term.state is not states.State.DETERMINED:
                continue
            catala = [item for item in term.evidence if item.kind == "catala"]
            assert catala, f"{term.tax} de {term.actor} sin evidencia catalana"
            for item in catala:
                assert item.module and item.scope and item.output
                # La huella es la del fichero real del módulo citado, no una etiqueta heredada.
                source = joint.REPO_ROOT / item.module
                assert item.module_sha256 == hashlib.sha256(source.read_bytes()).hexdigest()


@BACKEND_TESTS
def test_la_nvp_de_la_caja_del_horizonte(joint_run: joint.JointActors):
    assert joint_run.npv_of("socio_a", "caja").value_cents == 7_773_585
    assert joint_run.npv_of("sociedad_x", "caja").value_cents == -8_162_264
    assert joint_run.npv_of("donante_d", "caja").value_cents == -7_773_585
    for actor in joint.ACTORS:
        assert joint_run.npv_of(actor, "carga").state is states.State.UNAVAILABLE


@BACKEND_TESTS
def test_el_delta_contra_main_es_cero_donde_el_baseline_tiene_el_par(joint_run: joint.JointActors):
    determined = [item for item in joint_run.deltas if item.state is states.State.DETERMINED]
    assert {(item.tax, item.actor, item.exercise) for item in determined} == {
        ("irpf_estatal", "socio_a", 2026),
        ("irpf_autonomico", "socio_a", 2026),
        ("isd", "socio_a", 2026),
        ("impuesto_sociedades", "sociedad_x", 2026),
    }
    for item in determined:
        assert item.delta_cents == 0
        assert item.baseline_cents == item.joint_cents
    # El mapa declarado: el IRPF y el IS se comparan con A, el ISD con B.
    assert {item.tax: item.baseline_alternative for item in determined} == {
        "irpf_estatal": "A",
        "irpf_autonomico": "A",
        "isd": "B",
        "impuesto_sociedades": "A",
    }


@BACKEND_TESTS
def test_una_ausencia_en_el_baseline_no_es_un_delta_de_cero(joint_run: joint.JointActors):
    by_key = {(item.tax, item.actor, item.exercise): item for item in joint_run.deltas}
    donante = by_key[("isd", "donante_d", 2026)]
    assert donante.state is states.State.UNAVAILABLE
    assert donante.baseline_cents is None
    assert donante.delta_cents is None
    assert "no publica el par" in donante.note
    for exercise in (2027,):
        item = by_key[("impuesto_sociedades", "sociedad_x", exercise)]
        assert item.state is states.State.UNAVAILABLE
        assert item.delta_cents is None


@BACKEND_TESTS
def test_el_documento_se_genera_con_la_ejecucion_real():
    content = joint.render_markdown()
    assert "Ejecución conjunta por actor y ejercicio" in content
    assert "NVP (caja)" in content
    assert "no publica el par" in content or "Perímetro" in content
    assert "Recommendation" in content


_COMMIT_ROW = re.compile(r"(\| \*commit\* \| `)[0-9a-f]{40}(` \|)")


def _sin_huella_de_commit(texto: str) -> str:
    return _COMMIT_ROW.sub(r"\1—\2", texto)


def test_el_registro_graba_un_commit_que_contiene_el_modulo_publicado():
    """Hallazgo del auditor: el registro grababa `7e9be9ae` con el head en `eea09b5f`.

    La huella grabada tiene que ser la de un *commit* cuyo `engine/vertical_joint_actors.py` sea
    exactamente el que se publica: si alguien cambia el módulo y no regenera con `doc --write`, esta
    prueba falla en vez de dejar el registro anclado a una revisión que ya no existe.
    """
    documento = joint.DOCUMENT.read_text(encoding="utf-8")
    coincidencia = _COMMIT_ROW.search(documento)
    assert coincidencia, "el registro no graba un commit"
    commit = coincidencia.group(0).split("`")[1]
    en_el_commit = joint._git("rev-parse", f"{commit}:engine/vertical_joint_actors.py")
    if not en_el_commit:
        pytest.skip(f"git no resuelve {commit} en este clon: no se puede comprobar la huella")
    assert en_el_commit == joint._git("hash-object", "engine/vertical_joint_actors.py")


@BACKEND_TESTS
def test_el_registro_es_reproducible_salvo_la_huella_del_commit():
    """El registro no se escribe a mano: se regenera y solo cambia la línea del *commit*."""
    documento = joint.DOCUMENT.read_text(encoding="utf-8")
    assert _sin_huella_de_commit(documento) == _sin_huella_de_commit(joint.render_markdown())
