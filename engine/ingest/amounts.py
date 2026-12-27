"""Lectura de importes, cantidades y fechas escritos en formato español o con punto decimal."""

from __future__ import annotations

import re
from collections.abc import Iterator
from datetime import date
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation


def _normalise(text: str, *, quantity: bool = False) -> str | None:
    value = re.sub(r"[\s\u00a0€]|EUR", "", text)
    negative = value.startswith("-") or value.endswith("-") or (value.startswith("(") and value.endswith(")"))
    value = value.strip("+-()")
    if not re.fullmatch(r"\d+(?:[.,]\d+)*", value):
        return None
    last = max(value.rfind("."), value.rfind(","))
    if last >= 0:
        sep = value[last]
        other = "," if sep == "." else "."
        decimals = value[last + 1:]
        head = value[:last]
        if value.count(sep) > 1:  # separador de miles repetido
            value = value.replace(sep, "")
        elif other in head:  # el último separador es el decimal
            value = head.replace(other, "") + "." + decimals
        elif sep == "." and len(decimals) == 3 and head != "0":  # «1.234» → mil doscientos
            value = head + decimals
        elif sep == "," and len(decimals) == 3 and head != "0" and not quantity and len(head) <= 3:
            value = head + decimals  # «1,234» en formato anglosajón
        else:
            value = head + "." + decimals
    return ("-" if negative else "") + value


def parse_cents(text: str) -> int | None:
    value = _normalise(str(text))
    if value is None:
        return None
    try:
        return int((Decimal(value) * 100).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    except InvalidOperation:
        return None


def parse_quantity(text: str) -> str | None:
    """Cantidad de títulos sin signo, con punto decimal."""
    value = _normalise(str(text), quantity=True)
    return None if value is None else value.lstrip("-")


def parse_date(text: str) -> str | None:
    value = str(text).strip()[:10]
    match = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", value)
    if match:
        year, month, day = map(int, match.groups())
    else:
        match = re.fullmatch(r"(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})", value)
        if not match:
            return None
        day, month, year = map(int, match.groups())
    try:
        return date(year, month, day).isoformat()
    except ValueError:
        return None


_AMOUNT = re.compile(
    r"(?<![\w.,])("
    r"(?:\d{1,3}(?:\.\d{3})+,\d{1,2}|\d{1,3}(?:,\d{3})+\.\d{1,2}|\d+[.,]\d{1,2})(?!\d|[.,]\d|\s*%)"
    r"|(?:\d{1,3}(?:\.\d{3})+|\d+)(?=\s?(?:€|EUR\b)))"
)


def amount_tokens(text: str) -> Iterator[re.Match[str]]:
    """Importes con posición en orden de aparición, según las reglas de anclaje del cortafuegos."""
    return _AMOUNT.finditer(text)


def amounts_in_text(text: str) -> set[int]:
    """Importes (céntimos, sin signo) que aparecen literalmente en un texto.

    Un entero suelto no cuenta salvo que lleve divisa: fechas y ejercicios no anclan importes.
    """
    return {abs(value) for token in amount_tokens(text) if (value := parse_cents(token[1])) is not None}
