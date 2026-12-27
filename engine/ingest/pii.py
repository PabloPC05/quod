"""Capa 2: anonimizador local y reversible de PII antes de salir hacia un extractor externo.

Cubre NIF/NIE (con letra de control), IBAN, correos y teléfonos. **No** reconoce nombres ni
direcciones. Importes, fechas, ISIN, divisas y conceptos quedan intactos.
"""

from __future__ import annotations

import re
from typing import Any

_LETTERS = "TRWAGMYFPDXBNJZSQVHLCKE"

_NIF = re.compile(
    r"(?<![A-Za-z0-9])(?:\d{2}\.?\d{3}\.?\d{3}|[XYZxyz][ -]?\d{7})[ -]?[A-Za-z](?![A-Za-z0-9])"
)
_IBAN = re.compile(r"(?<![A-Za-z0-9])[A-Z]{2}\d{2}(?:[ -]?[A-Z0-9]{4}){2,7}(?:[ -]?[A-Z0-9]{1,3})?(?![A-Za-z0-9])")
_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
_PHONE = re.compile(
    r"(?<![\w.,/-])(?:(?:\+|00)34[ -]?)?[6789]\d{2}(?:[ -]?\d{3}[ -]?\d{3}|[ -]\d{2}[ -]\d{2}[ -]\d{2})(?![\w]|[.,/]\d)"
)


def valid_nif(value: str) -> bool:
    compact = re.sub(r"[ .-]", "", value).upper()
    if not re.fullmatch(r"[XYZ\d]\d{7}[A-Z]", compact):
        return False
    number = compact[:-1].translate(str.maketrans("XYZ", "012"))
    return _LETTERS[int(number) % 23] == compact[-1]


def _valid_iban(value: str) -> bool:
    compact = re.sub(r"[ -]", "", value)
    if not 15 <= len(compact) <= 34:
        return False
    if compact.startswith("ES") and len(compact) == 24:
        return True  # se enmascara aunque el dígito de control venga mal leído
    moved = compact[4:] + compact[:4]
    return int("".join(str(int(c, 36)) for c in moved)) % 97 == 1


class Redactor:
    """Sustituye cada dato por un marcador estable (`[NIF_1]`, `[IBAN_1]`) y sabe deshacerlo."""

    def __init__(self) -> None:
        self._tokens: dict[str, str] = {}  # original → marcador
        self._counts: dict[str, int] = {}

    def _token(self, kind: str, original: str) -> str:
        if original not in self._tokens:
            self._counts[kind] = self._counts.get(kind, 0) + 1
            self._tokens[original] = f"[{kind}_{self._counts[kind]}]"
        return self._tokens[original]

    def redact(self, text: str) -> str:
        for kind, pattern, valid in (
            ("EMAIL", _EMAIL, None), ("IBAN", _IBAN, _valid_iban),
            ("NIF", _NIF, valid_nif), ("TEL", _PHONE, None),
        ):
            def replace(match: re.Match, kind=kind, valid=valid) -> str:
                value, tail = match.group(), ""
                # Un IBAN agrupado puede arrastrar la palabra siguiente: se recorta hasta validar.
                while valid and not valid(value):
                    cut = max(value.rfind(" "), value.rfind("-"))
                    if kind != "IBAN" or cut < 0:
                        return match.group()
                    value, tail = value[:cut], value[cut:] + tail
                return self._token(kind, value) + tail

            text = pattern.sub(replace, text)
        return text

    def restore(self, value: Any) -> Any:
        """Deshace los marcadores en textos, listas y diccionarios."""
        if isinstance(value, str):
            for original, token in self._tokens.items():
                value = value.replace(token, original)
            return value
        if isinstance(value, dict):
            return {k: self.restore(v) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            return type(value)(self.restore(v) for v in value)
        return value


def redact(text: str) -> tuple[str, Redactor]:
    redactor = Redactor()
    return redactor.redact(text), redactor


def restore(value: Any, redactor: Redactor) -> Any:
    return redactor.restore(value)
