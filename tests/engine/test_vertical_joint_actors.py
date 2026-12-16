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
import subprocess
import sys
from datetime import date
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


# --------------------------------------------------------------------------- #
# Hallazgos del auditor de la ronda 2: fuente, devengo, promesa y registro
# --------------------------------------------------------------------------- #


def test_el_perimetro_del_isd_usa_los_terminos_de_la_fuente():
    """Hallazgo del auditor: «cuota líquida» y «cuota diferencial» del ISD no existen en la ley.

    El ISD liquida base imponible (art. 9) → base liquidable (art. 20) → cuota íntegra (art. 21) →
    cuota tributaria (art. 22), y sus únicas previsiones sobre la cuota son la deducción por doble
    imposición internacional (art. 23.1), las deducciones y bonificaciones que apruebe la comunidad
    (art. 23.2) y la bonificación del art. 23 bis. «Cuota líquida» y «cuota diferencial» son términos
    del IRPF (art. 79 LIRPF) y el impuesto no tiene retenciones: la ley no los usa ni una vez.
    """
    isd = (joint.REPO_ROOT / "sources/isd_29_1987/2026/BOE-A-1987-28141.md").read_text(
        encoding="utf-8"
    )
    for inexistente in ("cuota líquida", "cuota diferencial", "retenc", "retien"):
        assert inexistente not in isd.lower(), f"la ley del ISD no usa {inexistente!r}"
    for precepto in (
        "###### Artículo 20. Base liquidable.",
        "###### Artículo 21. Tarifa.",
        "###### Artículo 22. Cuota tributaria.",
        "###### Artículo 23. Deducción por doble imposición internacional.",
        "###### Artículo 23 bis. Bonificación de la cuota en Ceuta y Melilla.",
    ):
        assert precepto in isd

    perimetro = dict(joint.OUTSIDE_PERIMETER)
    clave = next(item for item in perimetro if "ISD" in item)
    motivo = perimetro[clave]
    assert clave == "deducciones y bonificaciones del ISD (la cuota tributaria a ingresar)"
    # La pieza ya no se nombra con vocabulario que la ley del impuesto no tiene.
    assert "cuota líquida y cuota diferencial del ISD" not in clave
    assert "ni usa los términos «cuota líquida» y «cuota diferencial»" in motivo
    assert "que son del IRPF (art. 79 LIRPF)" in motivo
    assert "no prevé retenciones" in motivo
    assert "las retenciones propias del impuesto" not in motivo
    for cita in ("art. 22 ISD", "art. 21 ISD", "art. 23.1 ISD", "art. 23.2 ISD", "art. 23 bis ISD"):
        assert cita in motivo, f"el perímetro cita {cita}"
    assert "cuota tributaria" in motivo and "cuota íntegra" in motivo

    # Y «Límites» deja de publicar la magnitud inexistente y nombra las deducciones y bonificaciones.
    limites = " ".join(joint.LIMITS)
    assert "cuota líquida del ISD" not in limites
    assert "las deducciones y bonificaciones del ISD (arts. 23 y 23 bis)" in limites
    # El término del ISD del socio no se rotula como algo que la ley no llama así.
    termino = joint._donor_term(2026)
    assert "cuota líquida" not in termino.reason


def test_el_donante_no_afirma_una_ganancia_que_la_fuente_no_acredita():
    """Hallazgo del auditor: «entregar dinero no le genera ganancia patrimonial» no tenía fuente.

    El art. 33.3 LIRPF enumera cinco supuestos y ninguno cubre una entrega de dinero «inter vivos»;
    el art. 33.5.c descarta la **pérdida** derivada de una liberalidad, no la ganancia, y ADR 012 §2
    y ADR 024 deciden que el donante sí tiene ganancia patrimonial (arts. 33.1, 34.1.a y 36). La
    afirmación se retira y el punto queda declarado en «Límites», sin inventar el precepto.
    """
    termino = joint._donor_term(2026)
    publicado = " ".join(
        [termino.reason, termino.label, *(item.detail for item in termino.evidence)]
    )
    assert "no le genera ganancia" not in publicado
    assert "ganancia patrimonial" not in termino.label
    # Lo que sí acredita `sources/`: el sujeto pasivo es el adquirente.
    assert "art. 5.b" in termino.reason
    assert "adquirente" in termino.reason
    assert "donatario" in termino.reason
    assert termino.state is states.State.NOT_APPLICABLE
    assert termino.amount_cents is None

    lirpf = (joint.REPO_ROOT / "sources/lirpf_35_2006/2026/BOE-A-2006-20764.md").read_text(
        encoding="utf-8"
    )
    bloque = lirpf[lirpf.index("###### Artículo 33. Concepto.") : lirpf.index("###### Artículo 34.")]
    # El dinero no aparece en el artículo: ninguna letra del 33.3 excluye la ganancia de donarlo.
    assert "dinero" not in bloque and "metálico" not in bloque
    assert "3\\. Se estimará que no existe ganancia o pérdida patrimonial" in bloque
    assert "5\\. No se computarán como pérdidas patrimoniales las siguientes:" in bloque
    assert "c) Las debidas a transmisiones lucrativas por actos ínter vivos o a liberalidades." in bloque

    # La decisión del repositorio es la contraria a la afirmación retirada, y se cita.
    adr = (joint.REPO_ROOT / "docs/ADR/012-dudas-planner-isd-donaciones.md").read_text(
        encoding="utf-8"
    )
    assert "Sí (arts. 33.1, 34.1.a) y 36)" in adr
    bloqueos = [limite for limite in joint.LIMITS if "IRPF del donante" in limite]
    assert len(bloqueos) == 1
    assert "retira" in bloqueos[0]
    assert "ADR 012" in bloqueos[0] and "33.5.c" in bloqueos[0]


def test_el_devengo_declarado_de_la_donacion_asigna_el_ejercicio(monkeypatch):
    """Hallazgo del auditor: el `isd` y la caja del donante se asignaban a 2026 sin fecha declarada.

    Art. 24.2 ISD: en las transmisiones lucrativas «inter vivos» el impuesto se devenga el día en que
    se cause o celebre el acto o contrato. La ley del ISD no conoce «ejercicios» —solo la fecha de
    devengo—, así que la fecha es el único anclaje: está declarada, viaja con el término y con la caja,
    y **entra en la derivación del ejercicio**, no en una lista aparte.
    """
    assert joint.GIFT_ACCRUAL_DATE == date(2026, 6, 30)
    assert joint.GIFT_EXERCISE == joint.GIFT_ACCRUAL_DATE.year == 2026
    assert joint.GIFT_EXERCISE in joint.EXERCISES
    # El devengo es una de las fechas de las que sale el ejercicio con hechos.
    assert joint.declared_fact_exercises() == (joint.GIFT_EXERCISE,)
    assert joint.DECLARED_FACT_EXERCISES == joint.declared_fact_exercises()

    isd = (joint.REPO_ROOT / "sources/isd_29_1987/2026/BOE-A-1987-28141.md").read_text(
        encoding="utf-8"
    )
    assert "el impuesto se devengará el día en que se cause o celebre el acto o contrato" in isd
    assert "###### Artículo 24. Devengo." in isd
    # La referencia que viaja con el término copia el tiempo verbal del BOE.
    assert "se devengará el día en que se cause o celebre" in joint.GIFT_ACCRUAL_REFERENCE

    posiciones = {(item.actor, item.exercise): item for item in joint.cash_positions()}
    detalle_2026 = " ".join(fact.detail for fact in posiciones[("donante_d", 2026)].facts)
    detalle_2027 = " ".join(fact.detail for fact in posiciones[("donante_d", 2027)].facts)
    assert "2026-06-30" in detalle_2026 and "art. 24.2" in detalle_2026
    assert "no es una segunda donación" in detalle_2027
    # La caja del contrato congelado (§3) no se mueve: solo se fecha.
    assert posiciones[("donante_d", 2026)].net_cents() == -joint.GIFT_CENTS
    assert posiciones[("donante_d", 2027)].net_cents() == -joint.GIFT_CENTS

    termino = joint._donor_term(2026)
    assert any(
        "devengo declarado" in item.reference and "2026-06-30" in item.reference
        for item in termino.evidence
    )
    # El puerto no lleva fecha: se declara en «Límites» en vez de suponerlo comprobado por la cadena.
    assert any(
        "GiftTaxFacts" in limite and "el puerto no lo recibe" in limite for limite in joint.LIMITS
    )

    # Y la fecha es de verdad la que manda: si el devengo cae en otro año que los demás hechos, el
    # módulo no elige uno de los dos, se detiene.
    monkeypatch.setattr(joint, "GIFT_ACCRUAL_DATE", date(2027, 1, 15))
    monkeypatch.setattr(joint, "GIFT_EXERCISE", 2027)
    with pytest.raises(ValueError, match="un solo ejercicio"):
        joint.declared_fact_exercises()


def test_un_ejercicio_modelado_sin_hechos_propios_no_hereda_los_hechos_de_2026(monkeypatch):
    """Hallazgo del auditor: `modeled_exercises()` prometía más de lo que el código hacía.

    Ver 2027 en el `MANIFEST` no es liquidarlo. Sin hechos fechados en 2027, el ejercicio se publica
    como hueco —también el `isd`, cuyo devengo declarado es de 2026— y **editar la lista publicada no
    lo cambia**: el guarda se calcula sobre las fechas de los hechos, así que un año apuntado a mano
    no se liquida con las cifras ni con las fechas de 2026.
    """
    assert joint.DECLARED_FACT_EXERCISES == (joint.BASE_EXERCISE,)
    # La lista de ejercicios modelados sí se deriva del manifiesto, sin constantes a mano.
    assert joint.modeled_exercises() == (2026,)
    assert joint.MODELLED_EXERCISES == joint.modeled_exercises()

    monkeypatch.setattr(joint, "MODELLED_EXERCISES", (2026, 2027))

    def _huecos_de_2027() -> None:
        for actor in joint.ACTORS:
            run = joint.run_actor_exercise(actor, 2027)
            assert run.executed is False
            assert [term.tax for term in run.terms] == list(joint.JOINT_PERIMETER[actor])
            for term in run.terms:
                assert term.state is states.State.UNAVAILABLE
                assert term.amount_cents is None
                assert term.exercise == 2027
                assert "2027" in term.reason and "hechos" in term.reason
                assert "hechos del caso" in term.blocked_by
                # El devengo del ISD no explica el hueco del IRPF ni del IS: el motivo va por impuesto.
                if term.tax == "isd":
                    assert "ISD art. 24.2" in term.blocked_by
                    assert "devengo declarado de la donación" in term.reason
                    assert "2026-06-30" in term.reason
                else:
                    assert "ISD art. 24.2" not in term.blocked_by
                    assert "devengo declarado de la donación" not in term.reason
            assert run.subtotal_cents() == 0
            assert run.notes and "hechos" in run.notes[0]

    _huecos_de_2027()

    # Apuntar 2027 en la lista publicada no crea hechos: el hueco sigue saliendo igual.
    monkeypatch.setattr(joint, "DECLARED_FACT_EXERCISES", (2026, 2027))
    _huecos_de_2027()
    assert joint.declared_fact_exercises() == (2026,)

    # El ejercicio con hechos sigue ejecutándose: el hueco es de los hechos, no del horizonte.
    assert joint.run_actor_exercise("socio_a", 2026).executed is True


def _casos_recolectados(*rutas: str) -> int:
    """Casos que `pytest` recolecta en esos ficheros, contados por el propio `pytest`.

    Se recolecta y no se ejecuta: una ejecución anidada volvería a llamar a esta misma prueba. Lo que
    demuestra la recolección es el recuento, y para eso exige colección limpia (`returncode` 0 y
    ninguna línea de error): un import roto imprime el recuento y un error a la vez.
    """
    try:
        completado = subprocess.run(
            [sys.executable, "-m", "pytest", "--collect-only", "-q", "--tb=no", *rutas],
            cwd=str(joint.REPO_ROOT),
            capture_output=True,
            text=True,
            timeout=300,
            check=False,
        )
    except subprocess.TimeoutExpired as error:  # pragma: no cover - solo en máquinas muy lentas
        pytest.fail(f"la recolección de {rutas} no terminó en 300 s: {error}")
    assert completado.returncode == 0, (completado.stdout[-2000:], completado.stderr[-2000:])
    assert " error" not in completado.stdout.lower(), completado.stdout[-2000:]
    encontrado = re.search(r"(\d+) tests? collected", completado.stdout)
    assert encontrado, (completado.stdout[-2000:], completado.stderr[-2000:])
    return int(encontrado.group(1))


def test_la_evidencia_del_oracle_cuenta_los_casos_que_se_recolectan():
    """Hallazgo del auditor: el informe del Oracle publicaba «41 de 41» y «21 del Coder: 62 passed».

    Los recuentos se contrastan con la colección real de los dos ficheros: si alguien añade o quita un
    caso y no actualiza la evidencia, esta prueba falla en vez de publicar un número viejo. Lo que
    demuestra es el recuento; el verde lo demuestra el pase ejecutado de la tarea, que este mismo
    recuento no sustituye.
    """
    oracle = _casos_recolectados("tests/engine/test_vertical_joint_actors_oracle.py")
    coder = _casos_recolectados("tests/engine/test_vertical_joint_actors.py")
    informe = (joint.REPO_ROOT / "docs" / "vertical" / "JOINT_ACTORS_ORACLE.md").read_text(
        encoding="utf-8"
    )
    encontrado = re.search(
        r"(\d+) de (\d+) casos en verde.*?junto a\s+los\s+(\d+) del Coder: `(\d+) passed`",
        informe,
        re.S,
    )
    assert encontrado, "el informe del Oracle no publica el recuento de casos ejecutados"
    verdes, del_oracle, del_coder, pasados = (int(grupo) for grupo in encontrado.groups())
    assert (verdes, del_oracle) == (oracle, oracle)
    assert del_coder == coder
    assert pasados == oracle + coder


def test_el_registro_publica_la_nota_del_subtotal():
    """Hallazgo del auditor: la tabla §6 no tenía columna para `BurdenPosition.note`.

    El 0,00 del donante en 2026 es un subtotal sin términos sumables, no una cuota cero, y eso tiene
    que leerse en el registro publicado, no solo en el JSON.
    """
    contenido = joint.render_markdown()
    cabecera = [
        linea for linea in contenido.splitlines() if linea.startswith("| Actor | Ejercicio | Subtotal")
    ]
    assert len(cabecera) == 1
    assert "Nota" in [celda.strip() for celda in cabecera[0].split("|")]
    seccion = contenido.split("## 6. Subtotal y total", 1)[1].split("## 7.", 1)[0]
    filas = [linea for linea in seccion.splitlines() if linea.startswith("| `donante_d` | 2026 |")]
    assert len(filas) == 1
    celdas = [celda.strip() for celda in filas[0].strip("|").split("|")]
    assert len(celdas) == 6
    assert "no es una cuota cero" in celdas[-1]
    # La columna es el dato del `BurdenPosition`, no una frase escrita en la tabla.
    burden = {(item.actor, item.exercise): item for item in joint.build().burden}
    assert celdas[-1] == burden[("donante_d", 2026)].note
    # Y una fila con términos determinados no inventa nota.
    fila_socio = [
        linea for linea in seccion.splitlines() if linea.startswith("| `socio_a` | 2026 |")
    ]
    assert fila_socio
    assert fila_socio[0].strip("|").split("|")[-1].strip() == "—"
