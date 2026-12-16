"""Fronteras de las dos ramas nuevas de la ruta vertical: cotizaciones e IVA.

Oráculo ciego (AGENTS.md §2, fase 4). Los casos se derivan del contrato congelado y de la letra de
la ley —arts. 19.2, 145.1, 147.1 y 147.2.e), 148.2 y 148.3 LGSS y arts. 90.1, 91, 92 y 99 LIVA— y
no de `engine/vertical_ss.py` ni de `engine/vertical_iva.py`, que este fichero no lee. Un caso que
falla se escala; no se ajusta.

Dos reglas de escritura:

1. **Ninguna cuota se escribe a mano.** La esperada se compone de los mismos hechos declarados
   (base × tipo) con enteros de céntimos, o se compara una relación: la cotización del techo no
   crece al añadir un céntimo, la anual es la mensual por los meses cotizados, el devengo del IVA se
   dobla cuando se dobla la contraprestación.
2. **Un estado sin importe no lleva ni cero ni dato vacío.** `UNAVAILABLE` y `NOT_APPLICABLE` se
   comprueban siempre con el importe a `None` y con el motivo escrito.

Los umbrales son parámetros del llamador (ADR 016 §1): la LPGE del ejercicio no está en `sources/`,
así que `u` lo aporta el caso y los cuatro puntos (`0`, `u-0.01`, `u`, `u+0.01`) se prueban igual
sobre ese valor declarado.

Todo es sintético: ningún importe es asesoramiento y nada de esto cierra cobertura.

Procedencia y dos reconciliaciones del integrador (no cambian ningún umbral ni ningún importe):
el fichero lo escribió un Oracle ciego en su propia rama (`t3/add-ss-iva-boundary-tests`,
commit `174a14e2a0fb210bd127c133528b2a9f091f7e9b`) sin leer la implementación. Al ejecutarlo contra
`engine/`, el integrador corrigió dos cosas que el contrato congelado dejaba sin fijar: la etiqueta
de la contingencia es la del módulo (`CommonContingencies`, no un nombre en castellano) y
`maximum_cap_applied` es la definición auditada del módulo —la base **supera** el tope—, de modo que
igualar el tope no levanta el indicador. Los dos cambios están explicados en el propio caso; la
frontera y las cuotas esperadas se conservan tal como las derivó el Oracle.
"""

from __future__ import annotations

import dataclasses
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]
ENGINE_DIR = REPO_ROOT / "engine"
if str(ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(ENGINE_DIR))
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import vertical_facts as facts  # noqa: E402
import vertical_iva as iva_module  # noqa: E402
import vertical_ss as ss_module  # noqa: E402
import vertical_states as states  # noqa: E402
from vertical_support import requires_backend  # noqa: E402

pytestmark = [pytest.mark.synthetic_non_decisional, requires_backend]


# --------------------------------------------------------------------------- #
# Parámetros de los umbrales (los aporta el caso: ADR 016 §1)
# --------------------------------------------------------------------------- #

# Base mínima y tope máximo del Régimen General: el contrato los recibe del llamador porque la
# cifra la fija la LPGE (arts. 148.3 y 148.2 LGSS, con art. 19.2). Los valores son sintéticos y
# redondos a propósito; el del tope es múltiplo de 100 céntimos para que base × tipo sea exacto.
BASE_MINIMA = 132_000
BASE_MAXIMA = 472_000
# SMI mensual sintético: solo se usa para la rama del art. 19.2 (`salario × 7/6`).
SALARIO_MINIMO = 118_400

# Tipos de cotización (art. 145.1 LGSS): contingencias comunes, empresario y trabajador.
TIPO_EMPRESARIO = "0.236"
TIPO_TRABAJADOR = "0.047"
CONTINGENCIAS = (("CommonContingencies", TIPO_EMPRESARIO, TIPO_TRABAJADOR, False),)
PROCEDENCIA_DE_LA_TABLA = "tabla sintética de bases y tipos (parámetro del llamador, ADR 016 §1)"

# Tipos del IVA por clase (arts. 90.1, 91.1 y 91.2 LIVA, y el tipo cero). Se guardan como el mismo
# tipo de dato que el hecho declara para componer la cuota con enteros de céntimos.
TIPOS_DEL_IVA = {
    "GeneralRate": "0.21",
    "ReducedRate": "0.10",
    "SuperReducedRate": "0.04",
    "ZeroRate": "0.00",
}
CONTRAPRESTACION = 250_000  # 2.500,00: múltiplo de 100, producto exacto por cualquier tipo entero

CAMPOS_MONETARIOS_COTIZACION = (
    "monthly_base_cents",
    "monthly_computable_remuneration_cents",
    "monthly_employee_cents",
    "monthly_employer_cents",
    "annual_employee_cents",
    "annual_employer_cents",
    "annual_total_cents",
)
CAMPOS_MONETARIOS_IVA = ("taxable_base_cents", "accrued_cents", "supported_quota_limit_cents")

# Las cuatro fronteras de AGENTS.md §2 / §3 sobre un umbral `u` que aporta el caso.
FRONTERAS_POR_UMBRAL = ("cero", "umbral_menos_un_centimo", "umbral", "umbral_mas_un_centimo")


# --------------------------------------------------------------------------- #
# Hechos sintéticos y aritmética compuesta
# --------------------------------------------------------------------------- #


def _tipo_en_fraccion(tipo: str) -> tuple[int, int]:
    """`"0.047"` -> `(47, 1000)`: el tipo declarado como fracción exacta."""
    entera, _, decimales = tipo.partition(".")
    return int(entera + decimales), 10 ** len(decimales)


def _producto(base_cents: int, tipo: str) -> int:
    """`base × tipo` en céntimos, sin redondear: un solo producto, truncado al céntimo."""
    numerador, denominador = _tipo_en_fraccion(tipo)
    return base_cents * numerador // denominador


def _cuotas_admisibles(base_cents: int, tipo: str) -> frozenset[int]:
    """Los importes que admite un solo producto redondeado **una** vez al céntimo (ADR 003 §3.d).

    Si el producto es exacto hay un solo importe; si no, el céntimo de abajo o el de arriba. La
    prueba no elige por la implementación: acota.
    """
    numerador, denominador = _tipo_en_fraccion(tipo)
    producto = base_cents * numerador
    piso = producto // denominador
    if producto % denominador == 0:
        return frozenset({piso})
    return frozenset({piso, piso + 1})


def _siete_sextos(cents: int) -> frozenset[int]:
    """`cents × 7/6` del art. 19.2 LGSS, con un solo redondeo: el céntimo de abajo o el de arriba."""
    producto = cents * 7
    piso = producto // 6
    if producto % 6 == 0:
        return frozenset({piso})
    return frozenset({piso, piso + 1})


def _hechos_de_cotizacion(
    *,
    remuneracion_cents: int,
    base_minima_cents: int | None = BASE_MINIMA,
    base_maxima_cents: int | None = BASE_MAXIMA,
    salario_cents: int | None = None,
    renta_media_neta_cents: int | None = None,
    regimen: str = "general",
    procedencia_de_la_tabla: str = PROCEDENCIA_DE_LA_TABLA,
    meses_cotizados: int = 12,
) -> "facts.SocialSecurityFacts":
    """Hechos de cotización de un mes, con la remuneración devengada y percibida igual.

    Las dos remuneraciones del contrato se declaran con el mismo importe para que la base
    computable no dependa de cuál de las dos lee el módulo (art. 147.1 LGSS: la base es la
    remuneración total, devengada); y sin remuneraciones no mensuales ni excluidas, ni horas
    extraordinarias, para que la base computable sea exactamente la del mes.
    """
    return facts.SocialSecurityFacts(
        regime=regimen,
        monthly_interprofessional_wage_cents=salario_cents,
        minimum_base_from_budget_law_cents=base_minima_cents,
        entitled_monthly_remuneration_cents=remuneracion_cents,
        actually_received_monthly_remuneration_cents=remuneracion_cents,
        non_monthly_remunerations_cents=(),
        excluded_remunerations_cents=(),
        overtime_remuneration_cents=0,
        maximum_contribution_base_cents=base_maxima_cents,
        contributed_months=meses_cotizados,
        contingency_rates=CONTINGENCIAS,
        table_source=procedencia_de_la_tabla,
        monthly_average_net_income_cents=renta_media_neta_cents,
    )


def _caso_con_cotizacion(**kwargs) -> "facts.Case":
    """El caso sintético de la ruta, con los hechos de cotización que se declaren."""
    return dataclasses.replace(
        facts.synthetic_case(), social_security=_hechos_de_cotizacion(**kwargs)
    )


def _caso_con_iva(**kwargs) -> "facts.Case":
    """El caso sintético del canal factura (renta de actividad con IVA repercutido)."""
    return dataclasses.replace(facts.invoice_case(), iva=facts.IvaFacts(**kwargs))


def _remuneracion_en_la_frontera(nombre: str, umbral: int) -> int:
    """Los cuatro puntos de la frontera sobre el umbral `u`: `0`, `u-0.01`, `u` y `u+0.01`."""
    puntos = {
        "cero": 0,
        "umbral_menos_un_centimo": umbral - 1,
        "umbral": umbral,
        "umbral_mas_un_centimo": umbral + 1,
    }
    return puntos[nombre]


# --------------------------------------------------------------------------- #
# Estados sin importe: el importe es `None` y el motivo está escrito
# --------------------------------------------------------------------------- #


def _comprobar_cotizacion_sin_importe(cotizacion) -> None:
    assert cotizacion.state in (states.State.UNAVAILABLE, states.State.NOT_APPLICABLE), (
        f"un estado sin importe no puede ser `{cotizacion.state.value}`"
    )
    for campo in CAMPOS_MONETARIOS_COTIZACION:
        valor = getattr(cotizacion, campo)
        assert valor is None, (
            f"`{campo}` publica {valor} en `{cotizacion.state.value}`: un importe que no consta "
            "no es cero"
        )
    assert cotizacion.reason.strip(), "el estado sin importe tiene que decir su motivo"
    assert cotizacion.deductible_employment_expense_cents() is None, (
        "sin cotización acreditada no hay gasto deducible del art. 19.2.a) LIRPF que publicar"
    )


def _comprobar_iva_sin_importe(resultado) -> None:
    assert resultado.state in (states.State.UNAVAILABLE, states.State.NOT_APPLICABLE), (
        f"un estado sin importe no puede ser `{resultado.state.value}`"
    )
    for campo in CAMPOS_MONETARIOS_IVA:
        valor = getattr(resultado, campo)
        assert valor is None, (
            f"`{campo}` publica {valor} en `{resultado.state.value}`: un importe que no consta "
            "no es cero"
        )
    assert resultado.reason.strip(), "el estado sin importe tiene que decir su motivo"


# --------------------------------------------------------------------------- #
# Las cuatro fronteras por umbral
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize("frontera", FRONTERAS_POR_UMBRAL)
def test_la_base_minima_de_cotizacion_respeta_las_cuatro_fronteras(frontera):
    """Arts. 148.3 y 19.2 LGSS: `0`, `u-0.01`, `u` y `u+0.01` sobre la base mínima declarada."""
    remuneracion = _remuneracion_en_la_frontera(frontera, BASE_MINIMA)
    cotizacion = ss_module.assess(_caso_con_cotizacion(remuneracion_cents=remuneracion))

    assert cotizacion.state is states.State.DETERMINED
    # El suelo se muerde por debajo y en el umbral; un céntimo por encima se cotiza tal cual.
    assert cotizacion.monthly_base_cents == max(remuneracion, BASE_MINIMA)
    assert cotizacion.monthly_computable_remuneration_cents == remuneracion
    assert cotizacion.monthly_employee_cents in _cuotas_admisibles(
        max(remuneracion, BASE_MINIMA), TIPO_TRABAJADOR
    )
    assert cotizacion.monthly_employer_cents in _cuotas_admisibles(
        max(remuneracion, BASE_MINIMA), TIPO_EMPRESARIO
    )
    if remuneracion < BASE_MINIMA:
        assert cotizacion.minimum_cap_applied is True
    elif remuneracion > BASE_MINIMA:
        assert cotizacion.minimum_cap_applied is False
    # En la igualdad exacta el contrato fija la base y la cuota, no el valor del indicador.


@pytest.mark.parametrize("frontera", FRONTERAS_POR_UMBRAL)
def test_la_base_maxima_de_cotizacion_respeta_las_cuatro_fronteras(frontera):
    """Art. 148.2 LGSS: `0`, `u-0.01`, `u` y `u+0.01` sobre el tope máximo declarado."""
    remuneracion = _remuneracion_en_la_frontera(frontera, BASE_MAXIMA)
    cotizacion = ss_module.assess(
        _caso_con_cotizacion(remuneracion_cents=remuneracion, base_minima_cents=0)
    )

    assert cotizacion.state is states.State.DETERMINED
    assert cotizacion.monthly_base_cents == min(remuneracion, BASE_MAXIMA)
    assert cotizacion.monthly_employee_cents in _cuotas_admisibles(
        min(remuneracion, BASE_MAXIMA), TIPO_TRABAJADOR
    )
    assert cotizacion.monthly_employer_cents in _cuotas_admisibles(
        min(remuneracion, BASE_MAXIMA), TIPO_EMPRESARIO
    )
    # `maximum_cap_applied` es del módulo (`SsGeneralRegimeContributionBase`): dice si la base ya
    # elevada al mínimo **superaba** el tope, no si lo igualaba. En la igualdad exacta no hay corte
    # que aplicar y el módulo lo publica en `False`; la base y la cuota son las del umbral.
    assert cotizacion.maximum_cap_applied is (remuneracion > BASE_MAXIMA)


def test_la_base_minima_sin_cuantia_de_la_lpge_sale_del_salario_minimo_de_la_ley_19_2():
    """Art. 148.3 con art. 19.2 LGSS: sin cuantía expresa, el suelo es `SMI × 7/6`."""
    cotizacion = ss_module.assess(
        _caso_con_cotizacion(
            remuneracion_cents=0,
            base_minima_cents=None,
            salario_cents=SALARIO_MINIMO,
        )
    )

    assert cotizacion.state is states.State.DETERMINED
    # Un solo producto y un solo redondeo: el suelo cae en el céntimo de abajo o en el de arriba.
    assert cotizacion.monthly_base_cents in _siete_sextos(SALARIO_MINIMO)
    assert cotizacion.minimum_cap_applied is True


# --------------------------------------------------------------------------- #
# Regla 1: por debajo de la base mínima, muerde el suelo
# --------------------------------------------------------------------------- #


def test_una_remuneracion_por_debajo_de_la_base_minima_muerde_el_suelo_del_articulo_148_3():
    cotizacion = ss_module.assess(_caso_con_cotizacion(remuneracion_cents=BASE_MINIMA - 1))

    assert cotizacion.state is states.State.DETERMINED
    assert cotizacion.monthly_base_cents == BASE_MINIMA
    assert cotizacion.minimum_cap_applied is True
    assert cotizacion.monthly_employee_cents == _producto(BASE_MINIMA, TIPO_TRABAJADOR)
    assert cotizacion.monthly_employer_cents == _producto(BASE_MINIMA, TIPO_EMPRESARIO)


# --------------------------------------------------------------------------- #
# Regla 2: en la base mínima, se cotiza por ese umbral
# --------------------------------------------------------------------------- #


def test_la_remuneracion_igual_a_la_base_minima_cotiza_por_ese_umbral():
    en_el_umbral = ss_module.assess(_caso_con_cotizacion(remuneracion_cents=BASE_MINIMA))
    un_centimo_antes = ss_module.assess(_caso_con_cotizacion(remuneracion_cents=BASE_MINIMA - 1))

    assert en_el_umbral.monthly_base_cents == BASE_MINIMA
    assert en_el_umbral.monthly_employee_cents == _producto(BASE_MINIMA, TIPO_TRABAJADOR)
    # La cuota del umbral es la misma que la del suelo: el céntimo de menos no cambia nada.
    assert en_el_umbral.monthly_employee_cents == un_centimo_antes.monthly_employee_cents
    assert en_el_umbral.monthly_employer_cents == un_centimo_antes.monthly_employer_cents


# --------------------------------------------------------------------------- #
# Regla 3: un céntimo por encima de la base mínima ya no muerde el suelo
# --------------------------------------------------------------------------- #


def test_un_centimo_por_encima_de_la_base_minima_ya_no_muerde_el_suelo():
    cotizacion = ss_module.assess(_caso_con_cotizacion(remuneracion_cents=BASE_MINIMA + 1))

    assert cotizacion.minimum_cap_applied is False
    assert cotizacion.monthly_base_cents == BASE_MINIMA + 1
    assert cotizacion.monthly_employee_cents in _cuotas_admisibles(BASE_MINIMA + 1, TIPO_TRABAJADOR)


# --------------------------------------------------------------------------- #
# Regla 4: en la base máxima, muerde el techo
# --------------------------------------------------------------------------- #


def test_la_remuneracion_igual_a_la_base_maxima_muerde_el_techo_del_articulo_148_2():
    cotizacion = ss_module.assess(
        _caso_con_cotizacion(remuneracion_cents=BASE_MAXIMA, base_minima_cents=0)
    )

    assert cotizacion.state is states.State.DETERMINED
    assert cotizacion.monthly_base_cents == BASE_MAXIMA
    # Igualar el tope no es superarlo: la base es la máxima y no hay corte que aplicar, así que el
    # indicador del módulo queda en `False` (definición auditada de `maximum_cap_applied`).
    assert cotizacion.maximum_cap_applied is False
    assert cotizacion.monthly_employee_cents == _producto(BASE_MAXIMA, TIPO_TRABAJADOR)
    assert cotizacion.monthly_employer_cents == _producto(BASE_MAXIMA, TIPO_EMPRESARIO)


# --------------------------------------------------------------------------- #
# Regla 5: un céntimo por encima de la base máxima no sube la base ni la cuota
# --------------------------------------------------------------------------- #


def test_un_centimo_por_encima_de_la_base_maxima_no_sube_la_base_ni_la_cuota():
    en_el_techo = ss_module.assess(
        _caso_con_cotizacion(remuneracion_cents=BASE_MAXIMA, base_minima_cents=0)
    )
    un_centimo_mas = ss_module.assess(
        _caso_con_cotizacion(remuneracion_cents=BASE_MAXIMA + 1, base_minima_cents=0)
    )

    assert un_centimo_mas.monthly_base_cents == BASE_MAXIMA
    assert un_centimo_mas.maximum_cap_applied is True
    assert un_centimo_mas.monthly_employee_cents == en_el_techo.monthly_employee_cents
    assert un_centimo_mas.monthly_employer_cents == en_el_techo.monthly_employer_cents
    assert un_centimo_mas.annual_total_cents == en_el_techo.annual_total_cents


# --------------------------------------------------------------------------- #
# Regla 6: base cero con base mínima cero es un cero acreditado
# --------------------------------------------------------------------------- #


def test_base_cero_con_base_minima_cero_es_un_cero_acreditado_y_no_un_desconocido():
    cotizacion = ss_module.assess(
        _caso_con_cotizacion(remuneracion_cents=0, base_minima_cents=0)
    )

    assert cotizacion.state is states.State.DETERMINED
    assert cotizacion.monthly_base_cents == 0
    for campo in (
        "monthly_employee_cents",
        "monthly_employer_cents",
        "annual_employee_cents",
        "annual_employer_cents",
        "annual_total_cents",
    ):
        assert getattr(cotizacion, campo) == 0, (
            f"`{campo}` no es 0: con base cero y suelo cero la cuota es un cero acreditado"
        )


# --------------------------------------------------------------------------- #
# Regla 7: sin procedencia de la tabla, la cotización es `UNAVAILABLE`
# --------------------------------------------------------------------------- #


def test_sin_procedencia_de_la_tabla_la_cotizacion_es_indisponible_y_no_cero():
    cotizacion = ss_module.assess(
        _caso_con_cotizacion(remuneracion_cents=BASE_MINIMA, procedencia_de_la_tabla="")
    )

    _comprobar_cotizacion_sin_importe(cotizacion)
    assert cotizacion.state is states.State.UNAVAILABLE
    assert "tabla" in cotizacion.reason.lower(), (
        "el motivo tiene que decir que la tabla de bases y tipos no consta (ADR 016 §1)"
    )


# --------------------------------------------------------------------------- #
# Regla 8: el RETA sigue bloqueado por sus dos tickets
# --------------------------------------------------------------------------- #


def test_el_regimen_de_autonomos_esta_bloqueado_por_sus_dos_tickets_en_blocked_by():
    cotizacion = ss_module.assess(
        _caso_con_cotizacion(
            remuneracion_cents=BASE_MINIMA,
            regimen="reta",
            renta_media_neta_cents=BASE_MINIMA,
        )
    )

    _comprobar_cotizacion_sin_importe(cotizacion)
    assert cotizacion.state is states.State.UNAVAILABLE
    assert {"W4-SS-04", "W4-SS-05"} <= set(cotizacion.blocked_by), (
        f"`blocked_by` no nombra los dos tickets del RETA: {cotizacion.blocked_by}"
    )


# --------------------------------------------------------------------------- #
# Regla 9: un caso sin hechos de cotización no se rellena con cero
# --------------------------------------------------------------------------- #


def test_un_caso_sin_hechos_de_cotizacion_no_rellena_la_cuota_con_cero():
    caso = dataclasses.replace(facts.synthetic_case(), social_security=None)
    cotizacion = ss_module.assess(caso)

    _comprobar_cotizacion_sin_importe(cotizacion)
    assert cotizacion.state is states.State.UNAVAILABLE
    assert cotizacion.blocked_by, "el hueco tiene que nombrar lo que lo bloquea"


# --------------------------------------------------------------------------- #
# Regla 10: el canal laboral no devenga IVA
# --------------------------------------------------------------------------- #


def test_el_canal_laboral_no_devenga_iva_y_no_publica_flujos():
    caso = dataclasses.replace(facts.synthetic_case(), iva=None)
    assert caso.compensation.contract_kind == "laboral", "la premisa del caso es el canal laboral"

    resultado = iva_module.assess(caso)

    _comprobar_iva_sin_importe(resultado)
    assert resultado.state is states.State.NOT_APPLICABLE
    assert resultado.flows() == (), "un impuesto que no existe en el perímetro no publica flujos"


# --------------------------------------------------------------------------- #
# Regla 11: el canal factura devenga el IVA y deja la deducción en esqueleto
# --------------------------------------------------------------------------- #


def test_el_canal_factura_devenga_el_iva_y_deja_el_derecho_a_deducir_en_esqueleto():
    caso = _caso_con_iva(rate_class="GeneralRate", consideration_cents=CONTRAPRESTACION)
    resultado = iva_module.assess(caso)

    # La base imponible es la contraprestación declarada y la cuota, el producto por el tipo de la
    # clase (art. 90.1 LIVA); la esperada se compone del hecho, no se escribe.
    assert resultado.taxable_base_cents == CONTRAPRESTACION
    assert resultado.accrued_cents == _producto(CONTRAPRESTACION, TIPOS_DEL_IVA["GeneralRate"])

    termino = resultado.term(caso.person.id, caso.exercise)
    assert termino.actor == caso.person.id
    assert termino.exercise == caso.exercise
    assert termino.state is states.State.UNAVAILABLE, (
        "el derecho a deducir y su ejercicio son esqueleto: el término no puede darse por cerrado"
    )
    assert {"W4-IVA-05", "W4-IVA-08"} <= set(termino.blocked_by), (
        f"`blocked_by` no nombra los dos tickets del IVA deducible: {termino.blocked_by}"
    )
    assert termino.amount_cents is None, "un término indisponible no lleva importe ni un cero"
    assert termino.reason.strip(), "el término indisponible tiene que decir su motivo"


@pytest.mark.parametrize("clase_de_tipo", sorted(TIPOS_DEL_IVA))
def test_el_devengo_del_iva_sigue_el_tipo_de_la_clase_declarada(clase_de_tipo):
    caso = _caso_con_iva(rate_class=clase_de_tipo, consideration_cents=CONTRAPRESTACION)
    resultado = iva_module.assess(caso)

    assert resultado.taxable_base_cents == CONTRAPRESTACION
    assert resultado.accrued_cents == _producto(CONTRAPRESTACION, TIPOS_DEL_IVA[clase_de_tipo])
    assert resultado.rate_text.strip(), "el IVA devengado tiene que publicar el tipo que aplica"


def test_el_devengo_del_iva_es_proporcional_a_la_contraprestacion_declarada():
    uno = iva_module.assess(
        _caso_con_iva(rate_class="ReducedRate", consideration_cents=CONTRAPRESTACION)
    )
    doble = iva_module.assess(
        _caso_con_iva(rate_class="ReducedRate", consideration_cents=2 * CONTRAPRESTACION)
    )

    assert doble.taxable_base_cents == 2 * CONTRAPRESTACION
    assert doble.accrued_cents == 2 * uno.accrued_cents


def test_el_iva_sin_contraprestacion_declarada_no_se_cierra_con_un_cero():
    resultado = iva_module.assess(_caso_con_iva(consideration_cents=None))

    assert resultado.accrued_cents is None, "sin contraprestación declarada no hay cuota ni cero"
    assert resultado.state is not states.State.DETERMINED, (
        "un devengo sin base no es un cero acreditado"
    )


# --------------------------------------------------------------------------- #
# Regla 12: ningún estado sin importe publica un cero
# --------------------------------------------------------------------------- #


def test_ningun_estado_indisponible_publica_un_cero_ni_un_motivo_vacio():
    casos = {
        "sin procedencia de la tabla": ss_module.assess(
            _caso_con_cotizacion(remuneracion_cents=BASE_MINIMA, procedencia_de_la_tabla="")
        ),
        "regimen de autonomos": ss_module.assess(
            _caso_con_cotizacion(
                remuneracion_cents=BASE_MINIMA,
                regimen="reta",
                renta_media_neta_cents=BASE_MINIMA,
            )
        ),
        "caso sin hechos de cotizacion": ss_module.assess(
            dataclasses.replace(facts.synthetic_case(), social_security=None)
        ),
        "canal laboral sin iva": iva_module.assess(
            dataclasses.replace(facts.synthetic_case(), iva=None)
        ),
    }

    for nombre, resultado in casos.items():
        assert resultado.state in (states.State.UNAVAILABLE, states.State.NOT_APPLICABLE), nombre
        assert resultado.reason.strip(), f"{nombre}: el estado sin importe no dice su motivo"
        campos = (
            CAMPOS_MONETARIOS_COTIZACION
            if isinstance(resultado, ss_module.SocialSecurity)
            else CAMPOS_MONETARIOS_IVA
        )
        for campo in campos:
            valor = getattr(resultado, campo)
            assert valor is None, (
                f"{nombre}: `{campo}` publica {valor} en `{resultado.state.value}`"
            )
        termino = resultado.term("socio_a", 2026)
        assert termino.amount_cents is None, f"{nombre}: el término publica un importe"


# --------------------------------------------------------------------------- #
# Relaciones de la anualización y del reparto empresario/trabajador
# --------------------------------------------------------------------------- #


def test_la_cotizacion_anual_es_la_mensual_por_los_meses_cotizados():
    for meses in (12, 6):
        cotizacion = ss_module.assess(
            _caso_con_cotizacion(remuneracion_cents=BASE_MINIMA, meses_cotizados=meses)
        )

        assert cotizacion.state is states.State.DETERMINED
        assert cotizacion.annual_employee_cents == cotizacion.monthly_employee_cents * meses
        assert cotizacion.annual_employer_cents == cotizacion.monthly_employer_cents * meses
        assert (
            cotizacion.annual_total_cents
            == cotizacion.annual_employee_cents + cotizacion.annual_employer_cents
        )


def test_la_cotizacion_del_empresario_supera_la_del_trabajador_con_los_tipos_declarados():
    cotizacion = ss_module.assess(_caso_con_cotizacion(remuneracion_cents=BASE_MINIMA))

    # Los tipos declarados (0.236 y 0.047) son el hecho; la relación se comprueba sobre ellos.
    assert _tipo_en_fraccion(TIPO_EMPRESARIO) > _tipo_en_fraccion(TIPO_TRABAJADOR)
    assert cotizacion.monthly_employer_cents > cotizacion.monthly_employee_cents > 0
    assert (
        cotizacion.monthly_employer_cents - cotizacion.monthly_employee_cents
        == _producto(BASE_MINIMA, TIPO_EMPRESARIO) - _producto(BASE_MINIMA, TIPO_TRABAJADOR)
    )
