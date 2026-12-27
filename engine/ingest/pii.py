"""Capa 2: anonimizador local y reversible de PII antes de salir hacia un extractor externo.

Cubre identificadores, contactos y patrones de contratos, nombres y direcciones. La detección
contextual es heurística: no garantiza anonimizar nombres libres o domicilios sin indicadores.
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


_MARKER = re.compile(r"\[[A-Z]+_\d+\]")
_CONTRACT = re.compile(
    r"(?<![\w.,/])(?:\d{4}-\d\d-\d\d|\d{1,2}-\d{1,2}-\d{4})(?!\d)"
    r"|(?<![\w.,/-])(?P<number>\d+(?:[ -]\d+)+)(?![\w/-]|[.,]\d)"
)
_ADDRESS = re.compile(
    r"^[ \t]*(?:(?:domicilio|direccion|dirección)[ \t]*:[ \t]*)?"
    r"(?:(?:calle|cl|avda|avenida|plaza|pza|paseo|ronda|camino|traves[ií]a)\b\.?|c[ \t]*/)"
    r"[^\r\n]*?\b\d+[^\r\n]*|^[ \t]*\b\d{5}\b[ \t]+(?!eur\b|usd\b|gbp\b)[^\W\d_][^\r\n]*",
    re.I | re.M,
)
# Se conserva la etiqueta y se corta el nombre en cuanto empieza otro campo o concepto.
_NAME_WORD = (
    r"(?!(?i:nif|nie|dni|iban|isin|datos|informacion|información|rendimientos?|total(?:es)?|"
    r"saldo|intereses|retencion(?:es)?|retención|gastos|cuenta|contrato|fecha|importe|eur|fiscal|hola|titular(?:es)?)\b)"
    r"[A-ZÁÉÍÓÚÜÑ][^\W\d_]*(?:['’-][^\W\d_]+)*(?!\w|@|\.\w)"
)
_NAME = rf"{_NAME_WORD}(?:[ \t,/;&]+(?:(?:de|del|la|las|los|y)[ \t]+)*{_NAME_WORD})*"
_PERSON = re.compile(
    rf"(?P<label>\b(?i:titular(?:es)?|contribuyente|ordenante)[ \t]*:[ \t]*(?:\r?\n[ \t]*)?"
    rf"|\b(?i:hola)[ \t]+|{_NIF.pattern}[ \t]+|^[ \t]*)(?P<name>{_NAME})", re.M,
)
_BEFORE_NIF = re.compile(rf"[ \t,|;-]+(?:(?i:nif|nie|dni)[ \t]*:?[ \t]*)?({_NIF.pattern})")


def _mask_name(match: re.Match, token) -> str:
    label, name = match.groups()
    if not label.strip():
        following = _BEFORE_NIF.match(match.string, match.end())
        if not following or not valid_nif(following[1]):
            return match.group()
    elif label.strip().lower() == "hola" and not match.string[match.end():].lstrip().startswith(":"):
        return match.group()
    elif label.strip().lower() != "hola" and not label.strip().endswith(":") and not valid_nif(label.strip()):
        return match.group()
    return label + token("NOMBRE", name)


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
    if compact.startswith("ES"):
        return len(compact) == 24  # se enmascara aunque el dígito de control venga mal leído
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
        # Un marcador que ya estaba impreso no debe convertirse al restaurar en otro dato.
        text = _MARKER.sub(lambda m: self._token("LITERAL", m.group()), text)
        text = _ADDRESS.sub(lambda m: self._token("DIRECCION", m.group()), text)
        text = _PERSON.sub(lambda m: _mask_name(m, self._token), text)
        for kind, pattern, valid in (
            ("EMAIL", _EMAIL, None), ("IBAN", _IBAN, _valid_iban),
            ("NIF", _NIF, valid_nif), ("CONTRATO", _CONTRACT, None), ("TEL", _PHONE, None),
        ):
            def replace(match: re.Match, kind=kind, valid=valid) -> str:
                value, tail = match.group(), ""
                if kind == "CONTRATO" and (not match["number"] or len(re.sub(r"\D", "", value)) < 12):
                    return value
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
            originals = {token: original for original, token in self._tokens.items()}
            value = _MARKER.sub(
                lambda m: m.group() if m.group().startswith("[LITERAL_") else originals.get(m.group(), m.group()),
                value,
            )
            return re.sub(r"\[LITERAL_\d+\]", lambda m: originals.get(m.group(), m.group()), value)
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
