"""Esperados del Oracle ciego para WORK-G — ejecución conjunta por actor y ejercicio.

Fuente **única** de estos esperados: ``docs/vertical/JOINT_ACTORS_CONTRACT.md``
(sha256 ``aa04cc499ba0697e5deb8d9a100d4ca1d7d8d5af6844e256937fd126d1123f69``), más
``sources/MANIFEST.json`` (sha256
``f4e5d43380acd3cb71d531a65ffdcbb48ed2704a55cf97600c3858d69c86e79a``) para
``MODELLED_EXERCISES`` (§2) y ``docs/COVERAGE.md``. Ningún importe de esta prueba se ha
copiado del registro ni del código: la NVP se deriva a mano de §3 y §4, y el resto son
estados y cardinalidades que el contrato fija.

Solo se usa la interfaz congelada del §7. Los nombres de los campos de ``Term`` son los que
el §7 declara (``tax``, ``actor``, ``exercise``, ``state``, ``amount_cents``, ``reason``,
``blocked_by``, ``evidence``); el contrato no fija si se leen como atributo o como clave de
``as_json()``, así que los accesos pasan por ``_field``/``_term``, que aceptan las dos formas.

Datos sintéticos y genéricos. Esto no es asesoramiento fiscal ni una declaración: es una
prueba de contrato.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
import sys

import pytest

pytestmark = pytest.mark.synthetic_non_decisional

try:  # el conftest de tests/engine ya pone engine/ en sys.path
    import vertical_joint_actors as joint
except ModuleNotFoundError:  # ejecución suelta desde otro directorio
    _here = Path(__file__).resolve()
    for _cand in (
        _here.parent.parent / "engine",          # tests/engine/../../engine
        _here.parent / "engine",
    ):
        if (_cand / "vertical_joint_actors.py").is_file():
            sys.path.insert(0, str(_cand))
            break
    import vertical_joint_actors as joint


# --------------------------------------------------------------------------- #
# Constantes del contrato (§2, §3, §4) que la prueba necesita
# --------------------------------------------------------------------------- #

EXERCISES = (2026, 2027)
BASE_EXERCISE = 2026
DISCOUNT_RATE = Fraction(6, 100)
DISCOUNT_TIMING = "flujo al cierre del ejercicio"
CHAIN_ORDER = ("impuesto_sociedades", "irpf_estatal", "irpf_autonomico", "isd")

PERIMETER = {
    "socio_a": ("irpf_estatal", "irpf_autonomico", "isd"),
    "sociedad_x": ("impuesto_sociedades",),
    "donante_d": ("isd",),
}
ACTORS = ("socio_a", "sociedad_x", "donante_d")

# §3 caja declarada: (concepto, céntimos, signo) por actor, idéntica en los dos ejercicios.
CASH_FACTS = {
    "socio_a": ("salario_bruto", 4_000_000, +1),
    "sociedad_x": ("salario_y_cotizacion", 4_200_000, -1),
    "donante_d": ("donacion_entregada", 4_000_000, -1),
}
CASH_NET = {actor: sign * cents for actor, (_c, cents, sign) in CASH_FACTS.items()}

# §4 NVP(caja) derivada a mano (ver INFORME.md, §2):
#   factor_2026 = 1, factor_2027 = 1/(1+6/100) = 50/53
#   socio_a    : 4000000 + 4000000*50/53 = 412000000/53 = 7773584.905660377... -> 7773585
#   sociedad_x : -(4200000 + 4200000*50/53) = -432600000/53 = -8162264.150943396... -> -8162264
#   donante_d  : -(4000000 + 4000000*50/53) = -412000000/53 = -7773584.905660377... -> -7773585
NVP_CAJA_EXACT = {
    "socio_a": Fraction(412_000_000, 53),
    "sociedad_x": Fraction(-432_600_000, 53),
    "donante_d": Fraction(-412_000_000, 53),
}
NVP_CAJA_CENTS = {
    "socio_a": 7_773_585,
    "sociedad_x": -8_162_264,
    "donante_d": -7_773_585,
}

TERM_FIELDS = (
    "tax",
    "actor",
    "exercise",
    "state",
    "amount_cents",
    "reason",
    "blocked_by",
    "evidence",
)

# §6 mapa declarado de comparación: impuesto -> alternativa del baseline.
BASELINE_ALTERNATIVE = {
    "irpf_estatal": "A",
    "irpf_autonomico": "A",
    "impuesto_sociedades": "A",
    "isd": "B",
}

JSON_KEYS = {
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
}


# --------------------------------------------------------------------------- #
# Utilidades tolerantes a atributo o a clave de as_json()
# --------------------------------------------------------------------------- #

_MISSING = object()


def _payload(obj):
    """``as_json()`` del objeto si lo tiene; el propio objeto si ya es un dict."""
    if isinstance(obj, dict):
        return obj
    as_json = getattr(obj, "as_json", None)
    if callable(as_json):
        out = as_json()
        if isinstance(out, dict):
            return out
    return None


def _field(obj, name):
    """Campo del objeto: primero atributo, luego clave de ``as_json()``."""
    value = getattr(obj, name, _MISSING)
    if value is not _MISSING and not callable(value):
        return value
    payload = _payload(obj)
    if payload is not None and name in payload:
        return payload[name]
    raise AttributeError(f"{type(obj).__name__} no publica el campo {name!r} del §7")


def _term(term, name):
    if isinstance(term, dict):
        return term.get(name)
    return _field(term, name)


def _label(value):
    """Etiqueta textual de un estado/serie, sea ``str`` o enumeración."""
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    for attr in ("value", "name"):
        inner = getattr(value, attr, None)
        if isinstance(inner, str):
            return inner
    return str(value)


def _state(carrier, name="state"):
    """Último componente en minúsculas: ``State.DETERMINED`` -> ``determined``."""
    return _label(_field(carrier, name) if not isinstance(carrier, dict) else carrier.get(name)).strip().lower().split(".")[-1]


def _term_state(term):
    return _label(_term(term, "state")).strip().lower().split(".")[-1]


def _mashed(value):
    """Texto plano de un campo que puede ser ``str``, tupla, lista o dict."""
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    if isinstance(value, (list, tuple, set, frozenset)):
        return " ".join(_mashed(v) for v in value)
    if isinstance(value, dict):
        return " ".join(_mashed(v) for v in value.values())
    return str(value)


def _perimeter_complete(perimeter):
    """§7 escribe ``.complete(False)``: acepta atributo booleano o método sin argumentos."""
    raw = getattr(perimeter, "complete", _MISSING)
    if raw is _MISSING:
        payload = _payload(perimeter) or {}
        raw = payload.get("complete", _MISSING)
    if raw is _MISSING:
        raise AttributeError("perimeter.complete no está publicado (§7)")
    if callable(raw):
        return raw()
    return raw


def _series_label(npv_obj):
    raw = getattr(npv_obj, "series", _MISSING)
    if raw is _MISSING or callable(raw):
        payload = _payload(npv_obj) or {}
        raw = payload.get("series", _MISSING)
    return _label(raw).strip().lower()


def _run_for(runs, actor, exercise):
    found = [r for r in runs if _field(r, "actor") == actor and int(_field(r, "exercise")) == exercise]
    assert len(found) == 1, f"§1/§3: falta o sobra la ejecución ({actor}, {exercise}): {len(found)}"
    return found[0]


def _terms_of(run):
    terms = _field(run, "terms")
    return tuple(terms)


def _term_by_tax(run, tax):
    found = [t for t in _terms_of(run) if _term(t, "tax") == tax]
    assert len(found) == 1, f"falta o sobra el término {tax!r} en {_field(run, 'actor')}/{_field(run, 'exercise')}"
    return found[0]


def _npv_for(npv_entries, actor, series):
    return [n for n in npv_entries if _field(n, "actor") == actor and _series_label(n) == series]


def _half_up(x: Fraction) -> int:
    """Redondeo único a céntimos, mitad hacia arriba (§4)."""
    sign = -1 if x < 0 else 1
    a = abs(x)
    q, rem = divmod(a.numerator, a.denominator)
    if 2 * rem >= a.denominator:
        q += 1
    return sign * q


# --------------------------------------------------------------------------- #
# Fixture
# --------------------------------------------------------------------------- #


@pytest.fixture(scope="module")
def j():
    return joint.build()


# --------------------------------------------------------------------------- #
# Constantes congeladas (§2) — el contrato las fija literalmente
# --------------------------------------------------------------------------- #


def test_constants_exercises():
    assert tuple(joint.EXERCISES) == EXERCISES, "§2: EXERCISES es (2026, 2027), en orden"
    assert joint.BASE_EXERCISE == BASE_EXERCISE, "§2: BASE_EXERCISE es 2026"


def test_constants_discount():
    assert Fraction(joint.DISCOUNT_RATE) == DISCOUNT_RATE, "§2: DISCOUNT_RATE = 6/100"
    assert joint.DISCOUNT_TIMING == DISCOUNT_TIMING, "§2: DISCOUNT_TIMING congelado"


def test_constants_chain_order_literal():
    assert tuple(joint.CHAIN_ORDER) == CHAIN_ORDER, "§2: CHAIN_ORDER congelado, no alfabético"
    # y la prueba de que no es el orden alfabético
    assert list(CHAIN_ORDER) != sorted(CHAIN_ORDER)


def test_constants_perimeter_literal():
    assert tuple(joint.ACTORS) == ACTORS, "§2: los tres actores, con esos nombres"
    perimeter = {k: tuple(v) for k, v in dict(joint.JOINT_PERIMETER).items()}
    assert perimeter == {k: tuple(v) for k, v in PERIMETER.items()}, "§2: JOINT_PERIMETER congelado"


def test_runs_cover_the_actor_exercise_grid(j):
    """§1/§3: la publicación es por actor y ejercicio del horizonte: 3 x 2 = 6 ejecuciones."""
    pairs = {(_field(r, "actor"), int(_field(r, "exercise"))) for r in j.runs}
    expected = {(a, e) for a in ACTORS for e in EXERCISES}
    assert pairs == expected, f"§1: se publica cada (actor, ejercicio); faltan {expected - pairs}"
    assert len(tuple(j.runs)) == len(expected)


def test_each_run_publishes_the_term_fields_of_the_contract(j):
    """§7: los términos exponen los campos de ``states.Term``; §2: el perímetro entero."""
    for run in j.runs:
        actor, exercise = _field(run, "actor"), int(_field(run, "exercise"))
        terms = _terms_of(run)
        taxes = tuple(_term(t, "tax") for t in terms)
        assert set(taxes) == set(PERIMETER[actor]), f"§2: el perímetro de {actor} se publica entero: {taxes}"
        assert len(taxes) == len(set(taxes)), f"§2: sin términos duplicados en {actor}/{exercise}"
        for term in terms:
            for name in TERM_FIELDS:
                _term(term, name)  # AttributeError si el campo del §7 no está publicado
            assert _term(term, "actor") == actor
            assert int(_term(term, "exercise")) == exercise


# --------------------------------------------------------------------------- #
# (a) NVP(caja) por actor — §4, aritmética exacta y un solo redondeo
# --------------------------------------------------------------------------- #

# Derivación (INFORME.md §2): factor(e) = 1/(1+6/100)^(e-2026) => 2026: 1; 2027: 50/53.
#   socio_a    (entra 4.000.000,00 en 2026 y en 2027)
#              4.000.000 + 4.000.000 * 50/53 = 4.000.000 + 200.000.000/53 = 412.000.000/53
#              = 7.773.584,905660377... céntimos  -> 7.773.585
#   sociedad_x (sale 4.200.000,00 en 2026 y en 2027)
#              -(4.200.000 + 4.200.000 * 50/53) = -(222.600.000 + 210.000.000)/53
#              = -432.600.000/53 = -8.162.264,150943396... céntimos -> -8.162.264
#   donante_d  (sale 4.000.000,00 en 2026 y en 2027)
#              -(4.000.000 + 4.000.000 * 50/53) = -412.000.000/53
#              = -7.773.584,905660377... céntimos -> -7.773.585


@pytest.mark.parametrize("actor", ACTORS)
def test_nvp_caja_is_derived_from_contract_sections_3_and_4(j, actor):
    """§4: NVP(caja) = Σ x_e/(1+r)^(e-2026) con x de §3; un único redondeo al final."""
    entries = _npv_for(j.npv, actor, "caja")
    assert len(entries) == 1, f"§4: una NVP de caja por actor; {actor} publica {len(entries)}"
    entry = entries[0]

    # derivación completa hecha aquí, con Fraction, para no copiar ninguna cifra
    exact = sum(
        Fraction(CASH_NET[actor]) / (1 + DISCOUNT_RATE) ** (exercise - BASE_EXERCISE)
        for exercise in EXERCISES
    )
    assert exact == NVP_CAJA_EXACT[actor], "aritmética del Oracle: la suma exacta es la del informe"

    assert _state(entry) == "determined", f"§4: la caja de {actor} está declarada en todo el horizonte"
    value = _field(entry, "value_cents")
    assert value is not None, f"§4: NVP(caja) determined de {actor} lleva importe"
    assert int(value) == NVP_CAJA_CENTS[actor], f"§4: NVP(caja) de {actor} exacta al céntimo"
    assert int(value) == _half_up(exact), "§4: un solo redondeo, mitad hacia arriba"


def test_nvp_caja_keeps_the_sign_of_the_cash_series():
    """§3: el signo de la caja es el de los flujos; la NVP no cambia de signo."""
    assert NVP_CAJA_CENTS["socio_a"] > 0, "socio_a entra caja"
    assert NVP_CAJA_CENTS["sociedad_x"] < 0, "sociedad_x sale caja"
    assert NVP_CAJA_CENTS["donante_d"] < 0, "donante_d sale caja"
    assert NVP_CAJA_CENTS["donante_d"] == -NVP_CAJA_CENTS["socio_a"], "misma cuantía, signo contrario"
    # comprobación cruzada por sumandos: 2026 sin descontar + 2027 = -(4.200.000 + 3.962.264)
    assert NVP_CAJA_CENTS["sociedad_x"] == -(4_200_000 + 3_962_264)
    assert NVP_CAJA_CENTS["socio_a"] == 4_000_000 + 3_773_585


def test_nvp_carga_is_never_determined(j):
    """§4: NVP(carga) es determined solo si todas las cuotas lo están; hoy no lo están."""
    cargas = [n for n in j.npv if _series_label(n) == "carga"]
    assert cargas, "§4: la serie de carga se publica"
    for entry in cargas:
        assert _state(entry) != "determined", f"§4: NVP(carga) de {_field(entry, 'actor')} no puede estar determinada"
        assert _field(entry, "value_cents") is None, "§4: una serie incompleta nunca produce un número"


# --------------------------------------------------------------------------- #
# (b) Caja neta por actor y ejercicio, con su signo — §3
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize("actor", ACTORS)
@pytest.mark.parametrize("exercise", EXERCISES)
def test_cash_net_per_actor_and_exercise(j, actor, exercise):
    """§3: la misma operación en los dos ejercicios, con el mismo importe y el mismo signo."""
    found = [c for c in j.cash if _field(c, "actor") == actor and int(_field(c, "exercise")) == exercise]
    assert len(found) == 1, f"§3: falta o sobra la caja de ({actor}, {exercise})"
    position = found[0]
    # §3, literal por actor: concepto, céntimos y signo de la caja declarada
    concept, cents, sign = {
        "socio_a": ("salario_bruto", 4_000_000, +1),
        "sociedad_x": ("salario_y_cotizacion", 4_200_000, -1),
        "donante_d": ("donacion_entregada", 4_000_000, -1),
    }[actor]
    assert CASH_FACTS[actor] == (concept, cents, sign)
    assert int(position.net_cents()) == sign * cents, f"§3: caja neta de {actor} en {exercise} con signo"


def test_cash_is_the_same_operation_in_both_exercises(j):
    """§3: «los mismos importes porque es la misma operación»."""
    for actor in ACTORS:
        nets = [int(c.net_cents()) for c in j.cash if _field(c, "actor") == actor]
        assert len(nets) == len(EXERCISES)
        assert len(set(nets)) == 1, f"§3: la caja de {actor} no cambia entre ejercicios: {nets}"


# --------------------------------------------------------------------------- #
# (c) Términos fiscales de 2027: unavailable y sin importe — §5 regla 1
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize("actor", ACTORS)
def test_2027_tax_terms_are_unavailable_without_amount(j, actor):
    """§5.1: sin instantánea normativa (MODELLED_EXERCISES = (2026,)) no hay cifra ni copia de 2026."""
    run = _run_for(j.runs, actor, 2027)
    terms = _terms_of(run)
    assert {_term(t, "tax") for t in terms} == set(PERIMETER[actor])
    for term in terms:
        tax = _term(term, "tax")
        assert _term_state(term) == "unavailable", f"§5.1: {tax} de {actor} en 2027 es unavailable"
        assert _term(term, "amount_cents") is None, f"§5.1/§5.3: {tax} de {actor} en 2027 no lleva importe"
        blocked = _mashed(_term(term, "blocked_by"))
        assert "MANIFEST.json" in blocked, f"§5.1: blocked_by de {tax} nombra la instantánea: {blocked!r}"
        assert "G-04" in blocked, f"§5.1: blocked_by de {tax} nombra el hueco G-04: {blocked!r}"
        assert _mashed(_term(term, "reason")).strip(), f"§5: un unavailable lleva motivo"


def test_2027_does_not_reuse_the_2026_chain(j):
    """§5.1: no se copia la cifra de 2026 al ejercicio siguiente."""
    for actor in ACTORS:
        terms_2026 = {_term(t, "tax"): _term(t, "amount_cents") for t in _terms_of(_run_for(j.runs, actor, 2026))}
        for tax, amount_2026 in terms_2026.items():
            term_2027 = _term_by_tax(_run_for(j.runs, actor, 2027), tax)
            assert _term(term_2027, "amount_cents") is None, f"§5.1: {tax} de {actor} en 2027 no hereda 2026"
            if amount_2026 is not None:
                assert _term_state(term_2027) == "unavailable"


# --------------------------------------------------------------------------- #
# (d) El isd del donante en 2026: not_applicable y sin importe — §5 regla 2
# --------------------------------------------------------------------------- #


def test_isd_of_the_donor_in_2026_is_not_applicable_without_amount(j):
    """§5.2: el donante de dinero no es sujeto pasivo del ISD (art. 5.b) ni gana patrimonio."""
    term = _term_by_tax(_run_for(j.runs, "donante_d", 2026), "isd")
    assert _term_state(term) == "not_applicable"
    assert _term(term, "amount_cents") is None, "§5.2/§5.3: un not_applicable no lleva importe"
    assert _mashed(_term(term, "reason")).strip(), "§5: un not_applicable lleva el hecho que lo excluye"


def test_the_not_applicable_reason_names_the_excluding_fact(j):
    """§5.2: el término lleva «ese hecho y ese motivo» (sujeto pasivo del art. 5.b ISD).

    El contrato no congela la redacción, así que se acepta cualquiera de las fórmulas con que
    se puede nombrar el hecho; si la ejecución usa otra, esta comprobación falla por redacción
    y no por estado (ver INFORME.md, ambigüedad A-5).
    """
    term = _term_by_tax(_run_for(j.runs, "donante_d", 2026), "isd")
    text = _mashed([_term(term, "reason"), _term(term, "evidence"), _term(term, "blocked_by")]).lower()
    assert any(token in text for token in ("5.b", "adquirente", "sujeto pasivo")), (
        f"§5.2: el motivo del not_applicable nombra el hecho del art. 5.b ISD; publicado: {text!r}"
    )


# --------------------------------------------------------------------------- #
# (e) Ningún total con perímetro parcial; subtotal = suma de determined — §5.4
# --------------------------------------------------------------------------- #


def test_perimeter_is_declared_partial(j):
    """§5.4: la ejecución declara el perímetro parcial con sus piezas de fuera."""
    assert _perimeter_complete(j.perimeter) is False, "§5.4: hoy el perímetro no está cerrado"
    outside = _field(j.perimeter, "outside")
    assert len(tuple(outside)) > 0, "§5.4: las piezas de fuera se publican, no se omiten"


def test_no_total_is_published_while_the_perimeter_is_partial(j):
    """§5.4: ``total_cents`` es None y ``blockers`` dice por qué."""
    burdens = tuple(j.burden)
    assert burdens, "§5.4: la carga por (actor, ejercicio) se publica"
    pairs = {(_field(b, "actor"), int(_field(b, "exercise"))) for b in burdens}
    assert pairs == {(a, e) for a in ACTORS for e in EXERCISES}
    for burden in burdens:
        actor, exercise = _field(burden, "actor"), int(_field(burden, "exercise"))
        assert _field(burden, "total_cents") is None, f"§5.4: ningún total se publica ({actor}, {exercise})"
        assert _mashed(_field(burden, "blockers")).strip(), f"§5.4: {actor}/{exercise} dice por qué no hay total"
    payload = _payload(j)
    if payload is not None:
        for entry in payload["burden"]:
            assert entry["total_cents"] is None, "§5.4: tampoco el JSON publica un total"


def test_subtotal_sums_only_determined_terms(j):
    """§5.4: ``subtotal_cents`` suma solo los términos determined del actor en el ejercicio."""
    for burden in j.burden:
        actor, exercise = _field(burden, "actor"), int(_field(burden, "exercise"))
        run = _run_for(j.runs, actor, exercise)
        determined = [
            _term(t, "amount_cents")
            for t in _terms_of(run)
            if _term_state(t) == "determined"
        ]
        subtotal = _field(burden, "subtotal_cents")
        if determined:
            assert all(amount is not None for amount in determined), "§5: un determined lleva cifra"
            assert subtotal is not None, f"§5.4: {actor}/{exercise} tiene términos determined y no publica subtotal"
            assert int(subtotal) == sum(int(a) for a in determined), (
                f"§5.4: subtotal de {actor}/{exercise} = suma de determined"
            )
        else:
            # Ambigüedad A-2: con cero términos determined el contrato no dice si el subtotal
            # es 0 (suma vacía) o None (una ausencia no es un cero). Se aceptan las dos.
            assert subtotal is None or int(subtotal) == 0, (
                f"§5.4: {actor}/{exercise} sin términos determined no puede publicar subtotal {subtotal!r}"
            )


def test_absent_states_never_carry_an_amount(j):
    """§5 regla 3: una ausencia no es un cero; el 0 solo aparece como determined acreditado."""
    for run in j.runs:
        for term in _terms_of(run):
            state = _term_state(term)
            assert state in ("determined", "unavailable", "not_applicable"), f"§5: estado desconocido {state!r}"
            amount = _term(term, "amount_cents")
            if state == "determined":
                assert amount is not None, f"§5: {_term(term, 'tax')} determined sin importe"
            else:
                assert amount is None, f"§5.3: {_term(term, 'tax')} {state} con importe {amount!r}"


# --------------------------------------------------------------------------- #
# (f) Sin orden y sin recomendación — §5 regla 5
# --------------------------------------------------------------------------- #


def test_ordering_is_never_allowed(j):
    assert _field(j, "ordering_allowed") is False, "§5.5: ordering_allowed es False siempre"
    assert _payload(j)["ordering_allowed"] is False, "§5.5: también en el JSON"


def test_no_recommendation_key_anywhere(j):
    """§5.5: no existe ninguna clave ``recommendation`` en la salida."""
    payload = _payload(j)
    assert payload is not None, "§7: as_json() devuelve un dict"

    def walk(node, path="$"):
        if isinstance(node, dict):
            for key, value in node.items():
                assert str(key).lower() != "recommendation", f"§5.5: clave recommendation en {path}.{key}"
                walk(value, f"{path}.{key}")
        elif isinstance(node, (list, tuple)):
            for index, value in enumerate(node):
                walk(value, f"{path}[{index}]")

    walk(payload)


def test_as_json_publishes_exactly_the_frozen_keys(j):
    """§7: ``as_json()`` es un dict con la lista de claves congelada."""
    keys = set(_payload(j))
    assert keys == JSON_KEYS, f"§7: claves de más {keys - JSON_KEYS} / de menos {JSON_KEYS - keys}"


# --------------------------------------------------------------------------- #
# (g) El orden de los términos es CHAIN_ORDER, no alfabético — §5 regla 6
# --------------------------------------------------------------------------- #


def test_terms_of_each_actor_follow_chain_order(j):
    """§5.6: los términos de cada actor se publican en CHAIN_ORDER."""
    for run in j.runs:
        actor = _field(run, "actor")
        expected = tuple(tax for tax in CHAIN_ORDER if tax in PERIMETER[actor])
        published = tuple(_term(t, "tax") for t in _terms_of(run))
        assert published == expected, f"§5.6: orden de {actor} en {_field(run, 'exercise')}: {published} != {expected}"


def test_the_expected_order_is_not_alphabetical(j):
    """§5.6: la comprobación anterior no puede pasar por casualidad con un sorted().

    Solo ``socio_a`` tiene dos términos que el orden alfabético invertiría
    (``irpf_autonomico`` antes de ``irpf_estatal``); ``sociedad_x`` y ``donante_d`` publican un
    único término y ahí no hay orden que discrimine.
    """
    for actor in ACTORS:
        expected = tuple(tax for tax in CHAIN_ORDER if tax in PERIMETER[actor])
        if len(expected) < 2:
            assert expected == tuple(sorted(expected)), "§2: un solo término no discrimina orden"
            continue
        assert expected != tuple(sorted(expected)), f"§5.6: el orden de {actor} no es el alfabético"
    assert tuple(tax for tax in CHAIN_ORDER if tax in PERIMETER["socio_a"]) == (
        "irpf_estatal",
        "irpf_autonomico",
        "isd",
    )


def test_json_terms_keep_chain_order(j):
    """§5.6: el JSON tampoco reordena alfabéticamente."""
    payload = _payload(j)
    for entry in payload["runs"]:
        actor = entry["actor"]
        expected = [tax for tax in CHAIN_ORDER if tax in PERIMETER[actor]]
        assert [t["tax"] for t in entry["terms"]] == expected


# --------------------------------------------------------------------------- #
# (h) Δ de 2026 — §6
# --------------------------------------------------------------------------- #


def _deltas(j, exercise):
    return [d for d in j.deltas if int(_field(d, "exercise")) == exercise]


def test_deltas_2026_are_zero_for_comparable_terms(j):
    """§6: los términos de 2026 del socio y de la sociedad coinciden con su alternativa: Δ = 0."""
    comparable = {
        ("socio_a", "irpf_estatal"),
        ("socio_a", "irpf_autonomico"),
        ("socio_a", "isd"),
        ("sociedad_x", "impuesto_sociedades"),
    }
    seen = set()
    for delta in _deltas(j, 2026):
        actor, tax = _field(delta, "actor"), _field(delta, "tax")
        if (actor, tax) not in comparable:
            continue
        seen.add((actor, tax))
        state = _state(delta)
        assert state == "determined", f"§6: Δ de {tax} de {actor} en 2026 está determinado"
        assert _field(delta, "delta_cents") is not None, f"§6: Δ de {tax} de {actor} lleva cifra"
        assert int(_field(delta, "delta_cents")) == 0, f"§6: Δ de {tax} de {actor} en 2026 es 0"
        assert int(_field(delta, "joint_cents")) == int(_field(delta, "baseline_cents")), (
            f"§6: Δ = joint − baseline = 0 implica los dos lados iguales para {tax} de {actor}"
        )
        assert _field(delta, "baseline_alternative") == BASELINE_ALTERNATIVE[tax], (
            f"§6: {tax} se compara con la alternativa {BASELINE_ALTERNATIVE[tax]}"
        )
    assert seen == comparable, f"§6: faltan Δ comparables de 2026: {comparable - seen}"


def test_deltas_of_the_donor_are_unavailable(j):
    """§6: el donante no es actor del baseline; Δ unavailable, no Δ = 0."""
    deltas = [d for d in j.deltas if _field(d, "actor") == "donante_d"]
    assert deltas, "§6: el Δ del donante se publica y dice que falta el lado del baseline"
    for delta in deltas:
        assert _state(delta) == "unavailable", "§6: «el baseline no publica al donante como actor»"
        assert _field(delta, "delta_cents") is None, "§6: sin un lado no hay Δ"
        assert _mashed(_field(delta, "note")).strip(), "§6: el Δ unavailable lleva el motivo"


def test_deltas_2027_are_unavailable(j):
    """§6: el ejercicio 2027 no existe en el baseline; Δ unavailable."""
    deltas = _deltas(j, 2027)
    assert deltas, "§6: los Δ de 2027 se publican como unavailable"
    for delta in deltas:
        assert _state(delta) == "unavailable", "§6: «el baseline no publica 2027»"
        assert _field(delta, "delta_cents") is None
        assert _mashed(_field(delta, "note")).strip(), "§6: el Δ unavailable lleva el motivo"


def test_every_delta_points_at_a_published_joint_term(j):
    """§6: un Δ sin término conjunto sería un Δ inventado."""
    matrix = {
        (_term(t, "tax"), _field(r, "actor"), int(_field(r, "exercise")))
        for r in j.runs
        for t in _terms_of(r)
    }
    for delta in j.deltas:
        key = (_field(delta, "tax"), _field(delta, "actor"), int(_field(delta, "exercise")))
        assert key in matrix, f"§6: el Δ {key} no tiene término conjunto"
        assert _field(delta, "tax") in BASELINE_ALTERNATIVE, "§6: todo impuesto comparado está en el mapa"


# --------------------------------------------------------------------------- #
# (i) MODELLED_EXERCISES derivado de sources/MANIFEST.json — §2
# --------------------------------------------------------------------------- #


def _repo_root() -> Path:
    module_file = getattr(joint, "__file__", None)
    if module_file:
        candidate = Path(module_file).resolve().parents[1]
        if (candidate / "sources" / "MANIFEST.json").is_file():
            return candidate
    for candidate in (Path(__file__).resolve().parents[2], Path.cwd()):
        if (candidate / "sources" / "MANIFEST.json").is_file():
            return candidate
    raise AssertionError("no se encuentra sources/MANIFEST.json para derivar MODELLED_EXERCISES (§2)")


def test_modelled_exercises_are_derived_from_the_manifest():
    """§2: ``tax_year`` de las normas ∩ EXERCISES; hoy (2026,)."""
    manifest_path = _repo_root() / "sources" / "MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    years = {int(norm["tax_year"]) for norm in manifest["norms"] if "tax_year" in norm}
    assert years == {2012, 2026}, f"MANIFEST.json: los ejercicios con instantánea son {sorted(years)}"
    derived = tuple(sorted(years & set(EXERCISES)))
    assert derived == (2026,), "§2: la intersección con el horizonte deja solo 2026"
    assert tuple(joint.MODELLED_EXERCISES) == derived, (
        f"§2: MODELLED_EXERCISES es el derivado del manifiesto; publicado {joint.MODELLED_EXERCISES}"
    )
    assert 2027 not in tuple(joint.MODELLED_EXERCISES), "§2: 2027 no tiene instantánea y no se modela"


# --------------------------------------------------------------------------- #
# Extras del §7 que el contrato fija sin ambigüedad
# --------------------------------------------------------------------------- #


def test_baseline_proof_is_the_main_module(j):
    """§6: el baseline se ejecuta sin modificar; su huella es la de ``main``."""
    baseline = j.baseline
    assert _field(baseline, "unchanged_since_main") is True, "§6: el baseline no se ha modificado"
    assert _field(baseline, "module_sha256") == _field(baseline, "main_module_sha256"), (
        "§6: git hash-object coincide con git rev-parse main:engine/vertical_joint_smoke.py"
    )
    assert _field(baseline, "module") == "engine/vertical_joint_smoke.py"


def test_render_markdown_returns_text(j):
    """§7: ``render_markdown(j)`` devuelve el Markdown del registro."""
    text = joint.render_markdown(j)
    assert isinstance(text, str) and text.strip()
