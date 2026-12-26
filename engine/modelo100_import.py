"""Importación determinista de casillas del Modelo 100.

El importador conserva las casillas declaradas para contrastarlas con la cadena de Quod. Solo
convierte a hechos del caso las casillas cuya semántica y correspondencia son inequívocas; la
liquidación importada nunca se usa como entrada para recalcularse a sí misma.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
import re
from types import MappingProxyType
from typing import Mapping

import vertical_facts


_BOX = re.compile(r"^\d{4}$")
_SPANISH_AMOUNT = re.compile(r"^[+-]?(?:\d+|\d{1,3}(?:\.\d{3})+)(?:,\d{1,2})?$")
_TEXT_CODE = re.compile(r"^\s*(?:\[(\d{4})\]|(\d{4}))(?!\d)")
_TEXT_AMOUNT = re.compile(
    r"([+-]?(?:\d+|\d{1,3}(?:\.\d{3})+)(?:,\d{1,2})?)\s*(?:€)?\s*$"
)

# Casillas que contienen magnitudes de la liquidación y sirven para contrastar resultados.
LIQUIDATED_BOXES = frozenset(
    {"0022", "0027", "0033", "0041", "0102", "0435", "0460", "0465", "0505",
     "0519", "0545", "0546", "0570", "0571", "0595", "0670"}
)

# Casillas fuera de la ruta de particulares soportada. Son señales explícitas de que el resultado
# requiere otra ruta o una revisión, no importes que se puedan aproximar como renta ordinaria.
OUT_OF_SCOPE_BOXES = frozenset(
    {"0165", "0166", "0167", "0168", "0169", "0170", "0171", "0172", "0173", "0174",
     "0175", "0176", "0177", "0178", "0179", "0180", "0181", "0182", "0183", "0184",
     "0185", "0186", "0187", "0188", "0189", "0190", "0524", "0525", "0526"}
)


def _amount_to_cents(value: object) -> int:
    """Convierte euros a céntimos exactos; nunca acepta ni produce `float`."""
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError("importe no válido: use texto decimal, Decimal o entero, nunca float")
    if isinstance(value, int):
        # Los enteros en los JSON del cliente AEAT son importes en euros.
        decimal_value = Decimal(value)
    elif isinstance(value, Decimal):
        decimal_value = value
    elif isinstance(value, str):
        raw = value.strip().replace("\u00a0", " ").removesuffix(" €").strip()
        if not raw or not _SPANISH_AMOUNT.fullmatch(raw):
            raise ValueError(f"importe español malformado: {value!r}")
        decimal_value = Decimal(raw.replace(".", "").replace(",", "."))
    else:
        raise ValueError(f"tipo de importe no admitido: {type(value).__name__}")
    if not decimal_value.is_finite():
        raise ValueError("el importe debe ser finito")
    cents = decimal_value * 100
    if cents != cents.to_integral_value():
        raise ValueError("el importe no puede tener fracciones inferiores a un céntimo")
    return int(cents)


def parse_modelo100_json(payload: Mapping[str, object]) -> dict[str, int]:
    """Lee un mapa de casillas o el objeto `{..., casillas: {...}}` de renta-open-cli.

    Los valores representan euros, como en la respuesta AEAT. Las claves deben ser códigos de
    casilla de cuatro dígitos; no se infieren importes de etiquetas ni de otras propiedades.
    """
    if not isinstance(payload, Mapping):
        raise TypeError("payload debe ser un Mapping")
    raw_boxes: object = payload.get("casillas", payload)
    if not isinstance(raw_boxes, Mapping):
        raise ValueError("casillas debe ser un objeto")
    parsed: dict[str, int] = {}
    for raw_code, value in raw_boxes.items():
        code = str(raw_code).strip()
        if not _BOX.fullmatch(code):
            raise ValueError(f"código de casilla no válido: {raw_code!r}")
        if code in parsed:
            raise ValueError(f"casilla duplicada: {code}")
        parsed[code] = _amount_to_cents(value)
    return parsed


def parse_modelo100_text(text: str) -> dict[str, int]:
    """Extrae pares explícitos `casilla importe` de un texto copiado del Modelo 100.

    Se reconocen códigos al inicio de línea, entre corchetes o en su propia celda. Puede haber un
    concepto entre la casilla y el importe si los separa `:`, `;`, `|` o `=`. Cada línea debe
    contener un único par; duplicados y líneas que parezcan contener una casilla pero no tengan
    importe legible se rechazan.
    """
    if not isinstance(text, str):
        raise TypeError("text debe ser str")
    parsed: dict[str, int] = {}
    for line_number, line in enumerate(text.splitlines(), 1):
        code_match = _TEXT_CODE.match(line)
        if code_match:
            code = code_match.group(1) or code_match.group(2)
            remainder = line[code_match.end():].strip()
            direct = re.fullmatch(r"(?:[:;|=]\s*)?(.+)", remainder)
            amount_match = _TEXT_AMOUNT.fullmatch(direct.group(1).strip()) if direct else None
            if not amount_match:
                # With a descriptive label, only a visible punctuation separator is accepted.
                labeled = re.fullmatch(r".+?\s*[:;|=]\s*(.+)", remainder)
                amount_match = _TEXT_AMOUNT.fullmatch(labeled.group(1).strip()) if labeled else None
            if not amount_match:
                raise ValueError(f"línea {line_number}: casilla sin importe reconocible")
            if code in parsed:
                raise ValueError(f"casilla duplicada en línea {line_number}: {code}")
            parsed[code] = _amount_to_cents(amount_match.group(1))
    return parsed


@dataclass(frozen=True)
class ImportResult:
    case: vertical_facts.Case
    declared_boxes: Mapping[str, int]
    missing_questionnaire_fields: tuple[str, ...]
    out_of_scope_boxes: tuple[str, ...]


def review_imported_modelo100(
    imported: ImportResult,
    *,
    voluntary_deadline: date,
    review_date: date,
    declared_tax_cents: int | None = None,
    backend: str = "python",
    **review_options: object,
):
    """Recalcula y revisa un Modelo 100 histórico (2022–2025) con las cadenas Catala.

    La casilla 0670 se usa como resultado declarado si el llamador no aporta otro importe. Los
    hechos históricos que admite `vertical_irpf_historical` se extraen del caso importado; las
    casillas de salida nunca se usan para producir la cuota recalculada.
    """
    if not isinstance(imported, ImportResult):
        raise TypeError("imported debe ser un ImportResult")
    if declared_tax_cents is None:
        try:
            declared_tax_cents = imported.declared_boxes["0670"]
        except KeyError as exc:
            raise ValueError("falta la casilla 0670 o declared_tax_cents") from exc
    case = imported.case
    compensation = case.compensation
    if case.person.birth_date is None:
        raise ValueError("falta la fecha de nacimiento para recalcular el Modelo 100 histórico")
    historical_facts = {
        "residence": case.person.residence,
        "birth_date": case.person.birth_date,
        "gross_employment_cents": 0 if compensation is None or compensation.gross_cents is None else compensation.gross_cents,
        "social_security_cents": 0 if compensation is None else compensation.social_security_cents,
        "savings_income_cents": case.movable_capital_income_cents,
    }
    import past_returns

    return past_returns.review_historical_return(
        case.exercise,
        historical_facts,
        declared_tax_cents=declared_tax_cents,
        voluntary_deadline=voluntary_deadline,
        review_date=review_date,
        backend=backend,
        **review_options,
    )


def import_to_case(
    parsed: Mapping[str, int],
    *,
    residence_code: str,
    exercise: int,
    birth_date: date,
    taxpayer_id: str = "taxpayer",
    residence_evidence: str = "declarada por el contribuyente",
    withholding_cents: int = 0,
    **questionnaire: object,
) -> ImportResult:
    """Construye un caso ejecutable con datos de identificación y hechos no fiscales.

    Las casillas `0003` (retribución dineraria) y `0013` (cotizaciones SS) son hechos de entrada
    usados por la ruta. Los demás valores se retienen como declaración para comparación. El
    cuestionario puede aportar explícitamente campos de `Case`; no se inventan los datos ausentes.
    """
    if not isinstance(parsed, Mapping):
        raise TypeError("parsed debe ser un Mapping")
    boxes: dict[str, int] = {}
    for code, cents in parsed.items():
        if not isinstance(code, str) or not _BOX.fullmatch(code):
            raise ValueError(f"código de casilla no válido: {code!r}")
        if isinstance(cents, bool) or not isinstance(cents, int):
            raise TypeError(f"el valor ya parseado de {code} debe ser céntimos enteros")
        boxes[code] = cents

    accrual = date(exercise, 12, 31)
    gross = boxes.get("0003")
    ss = boxes.get("0013", 0)
    compensation = None
    if gross is not None:
        compensation = vertical_facts.Compensation(
            contract_kind="laboral", functions="trabajo declarado en Modelo 100", exclusive=None,
            work_performed=True, accrual_date=accrual, exigibility_date=accrual,
            payment_date=accrual, gross_cents=gross, withholding_cents=withholding_cents,
            social_security_cents=ss,
        )

    known_questionnaire = {
        "transitional_home_eligible", "transitional_deduction_practiced_before_2013",
        "filing_mode", "family_unit_modality", "lives_with_parent_of_a_member_child",
        "movable_capital_income_cents", "rental_gross_cents", "business_income_cents",
        "prevision_social_reduction_cents", "donations_to_foundations_cents",
    }
    unknown = set(questionnaire) - known_questionnaire
    if unknown:
        raise TypeError("campos de cuestionario no admitidos: " + ", ".join(sorted(unknown)))
    case_kwargs = dict(questionnaire)
    case = vertical_facts.Case(
        exercise=exercise, accrual_date=accrual,
        person=vertical_facts.Person(
            id=taxpayer_id, birth_date=birth_date, residence=residence_code,
            residence_evidence=residence_evidence, exercise=exercise,
        ),
        company=vertical_facts.Company(
            id="no-company", unlisted=False, registered_office="comun",
            prior_year_net_turnover_cents=None,
        ),
        compensation=compensation,
        **case_kwargs,
    )
    missing = (
        "transitional_home_eligible (elegibilidad de vivienda habitual adquirida antes de 2013)",
        "transitional_deduction_practiced_before_2013 (deducción practicada antes de 2013)",
        "liquidez_disponible (capacidad de pago y calendario)",
        "deducciones_autonomicas_no_aplicadas (gastos y circunstancias que las habilitan)",
        "circunstancias_familiares (descendientes, ascendientes, discapacidad y convivencia)",
        "modalidad_declaracion_verificada (individual o conjunta y miembros de la unidad familiar)",
    )
    declared = {code: boxes[code] for code in boxes if code in LIQUIDATED_BOXES}
    out_of_scope = tuple(sorted(set(boxes) & OUT_OF_SCOPE_BOXES))
    return ImportResult(
        case=case,
        declared_boxes=MappingProxyType(declared),
        missing_questionnaire_fields=missing,
        out_of_scope_boxes=out_of_scope,
    )
