#!/usr/bin/env python3
"""Registro normativo versionado y grafo artículo→regla/test/ADR (prototipo).

Qué construye
-------------
A partir de `sources/MANIFEST.json` y de las fuentes fijadas en `sources/`, este script genera
un **registro** (una *instantánea* o *snapshot*, un JSON con etiqueta propia) que contiene:

- cada entrada del `MANIFEST` con su huella, su commit de origen y sus fechas, separadas por
  concepto (ver más abajo);
- el **índice de preceptos** de cada fuente (`Artículo 24`, `Disposición adicional sexagésima
  primera`, `Disposición final única`, …) con la huella del texto de cada precepto, para que el
  diff sea artículo a artículo y no fichero a fichero;
- las **notas de efectos** que el propio texto trae (las `<small>` de consolidación del BOE y
  las «Téngase en cuenta»), con la fecha que cada nota declara, si la declara;
- el **grafo** artículo→regla/scope→test→ADR deducido de las citas de `src/` y `docs/ADR/`,
  con la evidencia (`fichero:línea`), el modo de resolución y la confianza de cada vínculo;
- los **vínculos no resueltos**, siempre explícitos y con su motivo: una cita que no se puede
  atribuir a una fuente fijada no se adivina nunca, se lista.

Publicación, vigencia y efectos son tres cosas distintas
--------------------------------------------------------
El registro no mezcla las tres, porque el repo ya se ha equivocado por mezclarlas
(`sources/README.md` documenta que la versión fijada de la LIRPF trae en el cuerpo reformas con
efectos 1-1-2027):

| Concepto | De dónde sale | Si no hay evidencia |
| :--- | :--- | :--- |
| **Publicación** | `publication_date` del frontmatter de la fuente (y `official_journal`, `enactment_date`); en el `MANIFEST`, la huella, el `commit` y `source_updated_at` | campo `null` y `evidencia: "sin_dato"` |
| **Vigencia** | `source_effective_date` del `MANIFEST` (= `last_updated` del frontmatter) y `entry_into_force` del frontmatter; el mapeo precepto→instantánea de `snapshot_of`/`historical_of`/`use_for` | campo `null`: la vigencia **no se infiere** de la fecha de descarga, del `retrieved_at` ni del `mtime` del fichero |
| **Efectos** | la fecha literal que declare la nota (`«con efectos desde el 1 de enero de 2027»`, `1-1-2027`, `31-12-2012`) | `fecha: null` y `evidencia: "nota_sin_fecha"`: una nota que habla de efectos sin fecha no se fecha a ojo |

Reglas de honestidad que el script respeta y que sus tests comprueban:

1. Ninguna fecha se deduce. Solo se leen fechas ISO (`2027-01-01`), largas en castellano
   (`1 de enero de 2027`) o cortas con guiones (`1-1-2027`) del sitio donde están escritas.
2. `retrieved_at`, `source_updated_at` (marca de la consolidación en el origen) y el `mtime`
   del fichero **no** son fechas de efectos ni de vigencia; se guardan como contexto y así se
   etiquetan.
3. Una fuente sin estructura Markdown (la norma foral de Bizkaia, extraída de PDF) se registra
   con `preceptos: []` y `estructura: "sin_encabezados"`; sus cambios solo se ven a nivel de
   fichero y el informe lo dice, en vez de fingir un índice vacío.
4. Los vínculos no resueltos se emiten con motivo y evidencia; el diff nunca los cuenta como
   resueltos ni los omite del informe.

Cómo se resuelve una cita a su fuente (en este orden, y se anota cuál se usó)
-----------------------------------------------------------------------------
1. **Ruta explícita** (`confidence: "ruta_explicita"`): una mención `sources/…/fichero.md` en
   la misma línea o en los comentarios del campo citado.
2. **Alias en la misma línea** (`confidence: "alias"`): `LIRPF`, `Ley 35/2006`, `RIRPF`, `LIS`,
   `LIVA`, `LGT`, `CC`, … Si el alias apunta a una norma con instantánea y la instantánea
   declara ese precepto en su `use_for`, se resuelve a la instantánea (`confidence: "use_for"`),
   porque es la redacción vigente del ejercicio.
3. **Fuente única del módulo** (`confidence: "fuente_unica"`): si el módulo (o el módulo que el
   test usa) menciona una sola fuente fijada, la cita se le atribuye.
4. Si nada de lo anterior decide, la cita va a `vinculos_no_resueltos` con motivo
   `sin_fuente`, `fuente_ambigua`, `alias_no_fijado`, `precepto_no_indexado`,
   `fuente_sin_indice` u `ordinal_no_interpretable`. Nunca se elige «la fuente más probable».

CLI
---
```bash
# Construir (o refrescar) una instantánea. Incremental: reutiliza la extracción de las fuentes
# cuya huella SHA-256 no ha cambiado y el análisis de los ficheros de src/ que no se han tocado.
python3 scripts/normative_impact.py build --label 2026-12-14

# Diff entre dos instantáneas, con informe de impacto y vínculos no resueltos.
python3 scripts/normative_impact.py diff --base 2026-12-14 --head 2026-12-21
python3 scripts/normative_impact.py diff --base a.json --head b.json --format json

# Grafo de un artículo concreto y lista de instantáneas.
python3 scripts/normative_impact.py show --snapshot 2026-12-14 --article LIRPF_35_2006#art-24
python3 scripts/normative_impact.py list
python3 scripts/normative_impact.py verify --snapshot 2026-12-14   # deriva de huellas
```

Códigos de salida: `0` correcto; `1` impacto bloqueante con `--fail-on-impact` o deriva de
huellas en `verify`; `2` error de uso o instantánea inexistente.

Dónde se guarda
---------------
El registro es estado derivado y reconstruible, no fuente de verdad: por defecto vive en
`_target/normative_registry/` (directorio de build, ya excluido por `.gitignore`, `clerk.toml` y
`check_repo.py`), con `cache.json` (extracciones por SHA-256) y `snapshots/<etiqueta>.json`. La
documentación de uso está en `docs/NORMATIVE_IMPACT.md`; los tests, en `tests/normative/`.

Limitaciones conocidas (prototipo)
----------------------------------
- El grafo es de **citas**, no de semántica: que un módulo cite el art. 24 no demuestra que lo
  implemente, solo que lo invoca; el informe lo llama «impacto posible» y da la evidencia.
- El índice de preceptos reconoce los encabezados de legalize-es (`###### Artículo N.`,
  `###### Disposición adicional …`). Un fichero con otra estructura queda sin índice y se avisa.
- Solo se indexan ordinales escritos con los nombres que usa el BOE (tabla `ORDINAL_WORDS`); un
  ordinal en cifras romanas o una forma no tabulada va a vínculos no resueltos.
- `use_for` se interpreta con el mismo analizador de citas que el resto, así que una entrada
  `use_for` ilegible acaba en `no_interpretados` en vez de adivinar.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Sequence

SCHEMA = "quod.normative.registry/1"
SRC_SUFFIX = ".catala_en.md"
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY_DIRNAME = Path("_target") / "normative_registry"
MANIFEST_REL = Path("sources") / "MANIFEST.json"
SRC_REL = Path("src")
ADR_REL = Path("docs") / "ADR"

# ---------------------------------------------------------------- utilidades


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def strip_accents(text: str) -> str:
    """Minúsculas y sin acentos: las tablas de ordinales y alias se buscan normalizadas."""
    decomposed = unicodedata.normalize("NFD", text.lower())
    return "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")


def now_iso() -> str:
    from datetime import datetime, timezone

    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    """Escribe el JSON de forma atómica: fichero temporal en el mismo directorio y `os.replace`.

    Un `write_text` directo deja una instantánea truncada si el proceso muere a mitad, y ahí el
    registro deja de ser un artefacto fiable. El temporal se crea en el mismo directorio para que
    `os.replace` sea un renombrado real (mismo sistema de ficheros) y se borra si la escritura falla.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    handle, temporary = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise


def snapshot_digest(snapshot: dict[str, Any]) -> str:
    """Huella del contenido de una instantánea, sin su propio campo `content_sha256`."""
    payload = {key: value for key, value in snapshot.items() if key != "content_sha256"}
    return sha256_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))


def rel(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


# ------------------------------------------------------------------- fechas

MONTHS = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7,
    "agosto": 8, "septiembre": 9, "setiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12,
}

MONTH_LENGTHS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
ISO_DATE_RE = re.compile(r"\b(?P<y>\d{4})-(?P<m>\d{2})-(?P<d>\d{2})\b")
LONG_DATE_RE = re.compile(
    r"\b(?P<d>\d{1,2})\s+de\s+(?P<month>[a-záéíóúüñ]+)\s+de\s+(?P<y>\d{4})\b", re.IGNORECASE
)
SHORT_DATE_RE = re.compile(r"\b(?P<d>\d{1,2})-(?P<m>\d{1,2})-(?P<y>\d{4})\b")


def _iso(year: int, month: int, day: int) -> str | None:
    """Compone una fecha ISO solo si es una fecha real; si no, devuelve `None`."""
    if not (1 <= month <= 12 and 1 <= day <= 31 and 1900 <= year <= 2200):
        return None
    limit = MONTH_LENGTHS[month - 1]
    if month == 2 and ((year % 4 == 0 and year % 100 != 0) or year % 400 == 0):
        limit = 29
    if day > limit:
        return None
    return f"{year:04d}-{month:02d}-{day:02d}"


def parse_iso_date(value: str | None) -> str | None:
    """`2027-01-01` → `2027-01-01`. Cualquier otra cosa (o una fecha imposible) → `None`."""
    if not value:
        return None
    match = ISO_DATE_RE.fullmatch(str(value).strip())
    if not match:
        return None
    return _iso(int(match.group("y")), int(match.group("m")), int(match.group("d")))


def find_dates(text: str) -> list[dict[str, str]]:
    """Fechas escritas en `text`, con su forma original. Sin inventar ninguna.

    Reconoce las tres formas que usan el BOE y la documentación del repo: ISO (`2027-01-01`),
    larga en castellano (`1 de enero de 2027`) y corta con guiones (`1-1-2027`). Una fecha
    imposible (`31-02-2027`) se descarta: no es una fecha.
    """
    found: list[dict[str, str]] = []

    for match in ISO_DATE_RE.finditer(text):
        iso = _iso(int(match.group("y")), int(match.group("m")), int(match.group("d")))
        if iso:
            found.append({"fecha": iso, "texto": match.group(0)})
    for match in LONG_DATE_RE.finditer(text):
        month = MONTHS.get(strip_accents(match.group("month")))
        if month is None:
            continue
        iso = _iso(int(match.group("y")), month, int(match.group("d")))
        if iso:
            found.append({"fecha": iso, "texto": match.group(0)})
    for match in SHORT_DATE_RE.finditer(text):
        iso = _iso(int(match.group("y")), int(match.group("m")), int(match.group("d")))
        if iso:
            found.append({"fecha": iso, "texto": match.group(0)})
    return found


# --------------------------------------------------------------- ordinales

ORDINAL_WORDS: dict[str, int] = {
    "unica": 1, "unico": 1,
    "primera": 1, "primero": 1, "segunda": 2, "segundo": 2, "tercera": 3, "tercero": 3,
    "cuarta": 4, "cuarto": 4, "quinta": 5, "quinto": 5, "sexta": 6, "sexto": 6,
    "septima": 7, "septimo": 7, "octava": 8, "octavo": 8, "novena": 9, "noveno": 9,
    "decima": 10, "decimo": 10,
    "undecima": 11, "undecimo": 11, "duodecima": 12, "duodecimo": 12,
    "decimoprimera": 11, "decimoprimero": 11, "decimosegunda": 12, "decimosegundo": 12,
    "decimotercera": 13, "decimotercero": 13, "decimocuarta": 14, "decimocuarto": 14,
    "decimoquinta": 15, "decimoquinto": 15, "decimosexta": 16, "decimosexto": 16,
    "decimoseptima": 17, "decimoseptimo": 17, "decimoctava": 18, "decimoctavo": 18,
    "decimonovena": 19, "decimonoveno": 19,
    "vigesima": 20, "vigesimo": 20, "trigesima": 30, "trigesimo": 30,
    "cuadragesima": 40, "cuadragesimo": 40, "quincuagesima": 50, "quincuagesimo": 50,
    "sexagesima": 60, "sexagesimo": 60, "septuagesima": 70, "septuagesimo": 70,
    "octogesima": 80, "octogesimo": 80, "nonagesima": 90, "nonagesimo": 90,
    "centesima": 100, "centesimo": 100,
}
# Ordinales compuestos en una sola palabra («vigesimoprimera», «vigesimasexta», «vigesimoctava»…).
_COMPOUND_ORDINAL_TENS: dict[str, int] = {
    "decim": 10, "vigesim": 20, "trigesim": 30, "cuadragesim": 40,
    "quincuagesim": 50, "sexagesim": 60, "septuagesim": 70, "octogesim": 80, "nonagesim": 90,
}
_COMPOUND_ORDINAL_UNITS: dict[str, int] = {
    "primera": 1, "primero": 1, "segunda": 2, "segundo": 2, "tercera": 3, "tercero": 3,
    "cuarta": 4, "cuarto": 4, "quinta": 5, "quinto": 5, "sexta": 6, "sexto": 6,
    "septima": 7, "septimo": 7, "octava": 8, "octavo": 8, "novena": 9, "noveno": 9,
}
for _ten_prefix, _ten_value in _COMPOUND_ORDINAL_TENS.items():
    for _unit_suffix, _unit_value in _COMPOUND_ORDINAL_UNITS.items():
        ORDINAL_WORDS.setdefault(f"{_ten_prefix}o{_unit_suffix}", _ten_value + _unit_value)
        ORDINAL_WORDS.setdefault(f"{_ten_prefix}a{_unit_suffix}", _ten_value + _unit_value)
        if _unit_suffix.startswith("o"):
            ORDINAL_WORDS.setdefault(f"{_ten_prefix}{_unit_suffix}", _ten_value + _unit_value)

TENS = {10, 20, 30, 40, 50, 60, 70, 80, 90, 100}
# Unidades que pueden seguir a una decena («sexagésima primera» = 61).
UNITS = {1, 2, 3, 4, 5, 6, 7, 8, 9}

# Numerales cardinales en letra (p. ej. Ley 16/1985: «Artículo diez», «Artículo setenta y nueve»).
CARDINAL_WORDS: dict[str, int] = {
    "uno": 1, "una": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6,
    "siete": 7, "ocho": 8, "nueve": 9, "diez": 10, "once": 11, "doce": 12, "trece": 13,
    "catorce": 14, "quince": 15, "dieciseis": 16, "diecisiete": 17, "dieciocho": 18,
    "diecinueve": 19, "veinte": 20, "veintiuno": 21, "veintiun": 21, "veintidos": 22,
    "veintitres": 23, "veinticuatro": 24, "veinticinco": 25, "veintiseis": 26,
    "veintisiete": 27, "veintiocho": 28, "veintinueve": 29, "treinta": 30, "cuarenta": 40,
    "cincuenta": 50, "sesenta": 60, "setenta": 70, "ochenta": 80, "noventa": 90,
}

# Multiplicadores latinos que usa el BOE (incluidas variantes de consolidación como «sexties»,
# «cuarter», «quinque», «quinques», «quindecies» / «quinquiesdecies», etc.).
LATIN_QUALIFIERS: tuple[str, ...] = (
    "quinquiesdecies", "quaterdecies", "sexiesdecies", "septiesdecies", "octiesdecies",
    "noviesdecies", "noniesdecies", "septendecies", "septdecies", "octodecies", "novodecies",
    "quindecies", "sexdecies", "terdecies", "duodecies", "undecies",
    "quatervicies", "duovicies", "tervicies", "quinvicies", "sexvicies", "septvicies",
    "octovicies", "novovicies", "unvicies", "vicies",
    "duotricies", "untricies", "tricies",
    "quinquies", "quinques", "quinque",
    "cuarter", "quater", "sexties", "sexies", "septies", "octies", "nonies", "decies",
    "bis", "ter",
)
LATIN_QUALIFIER_ALT = "|".join(sorted(LATIN_QUALIFIERS, key=len, reverse=True))


def _ordinal_word(token: str) -> int | None:
    """Valor de una palabra ordinal, ignorando el punto y la coma que la rodean."""
    return ORDINAL_WORDS.get(strip_accents(token).strip(".,;:()"))


def parse_ordinal_words(words: Sequence[str]) -> int | None:
    """`['sexagesima', 'primera']` → 61. `['centesima', 'decima', 'primera']` → 111. `['unica']` → 1."""
    total: int | None = None
    for word in words:
        value = _ordinal_word(word)
        if value is None:
            return None
        if total is None:
            total = value
        elif total == 100 and (value in TENS or 1 <= value <= 99):
            total += value
        elif total % 10 == 0 and 10 <= total <= 190 and value in UNITS:
            total += value
        else:
            return None
    return total


def parse_cardinal_words(words: Sequence[str]) -> int | None:
    """`['cincuenta', 'y', 'dos']` → 52. `['diez']` → 10. Fuera de la tabla → `None`."""
    cleaned = [strip_accents(w).strip(".,;:()") for w in words]
    if not cleaned:
        return None
    if len(cleaned) == 1 and cleaned[0] in CARDINAL_WORDS:
        return CARDINAL_WORDS[cleaned[0]]
    if len(cleaned) == 3 and cleaned[1] == "y" and cleaned[0] in CARDINAL_WORDS and cleaned[2] in CARDINAL_WORDS:
        tens, unit = CARDINAL_WORDS[cleaned[0]], CARDINAL_WORDS[cleaned[2]]
        if tens >= 30 and tens % 10 == 0 and 1 <= unit <= 9:
            return tens + unit
    return None


def ordinal_token_regex() -> str:
    """Alternancia de las palabras ordinales conocidas, de la más larga a la más corta."""
    names = sorted(ORDINAL_WORDS, key=len, reverse=True)
    return "(?:" + "|".join(re.escape(name) for name in names) + ")"


# --------------------------------------------------------------- preceptos

KIND_BY_HEADING = {
    "articulo": "art",
    "disposicion adicional": "da",
    "disposicion transitoria": "dt",
    "disposicion derogatoria": "dd",
    "disposicion final": "df",
}
ACRONYM_BY_KIND = {"art": "art.", "da": "DA", "dt": "DT", "dd": "DD", "df": "DF"}

PRECEPT_HEADING_RE = re.compile(
    r"^(?P<hashes>#{3,6})\s+(?P<label>Art[ií]culo|Disposici[oó]n)\s+(?P<rest>.+?)\s*$",
    re.IGNORECASE,
)
RANGE_HEADING_RE = re.compile(r"^(?P<a>\d{1,4})\s+a\s+(?P<b>\d{1,4})\b")
NUMBERED_RE = re.compile(
    rf"^(?P<num_str>\d{{1,4}}(?:-\d{{1,3}})?)(?:[\s-]+(?P<qualifier>{LATIN_QUALIFIER_ALT}))?\b"
)
QUALIFIER_TOKEN_RE = re.compile(rf"^(?P<qualifier>{LATIN_QUALIFIER_ALT})\b")
DEROGATED_LINE_RE = re.compile(
    r"^\s*\*{0,2}\(?(?:Derogad[oa]s?|Suprimid[oa]s?|Sin contenido|Dejad[oa]\s+sin\s+contenido)\)?\.?\*{0,2}\s*$",
    re.IGNORECASE,
)
NOTE_OPEN = "> <small>"
NOTE_CLOSE = "</small>"


def normalise_label(text: str) -> str:
    return strip_accents(text).strip().rstrip(".").strip()


def is_derogated_body(lines: Sequence[str]) -> bool:
    """True si el cuerpo del precepto (sin notas `<small>`) es únicamente derogado/suprimido."""
    content = [
        stripped
        for line in lines
        if (stripped := line.strip())
        and not stripped.startswith(NOTE_OPEN)
        and not stripped.startswith("<!--")
    ]
    if not content:
        return True
    return len(content) == 1 and bool(DEROGATED_LINE_RE.match(content[0]))


def parse_precept_heading(label: str, rest: str) -> dict[str, Any] | None:
    """Convierte el encabezado de un precepto del BOE en `{kind, number, key, title}`.

    `Artículo 24. Rendimiento en caso de parentesco.` → `{kind: "art", number: 24, key:
    "art-24", title: "Rendimiento en caso de parentesco."}`. `Artículo 612-1. …` → `art-612-1`.
    `Disposición adicional sexagésima primera. Deducción…` → `{kind: "da", number: 61, key:
    "da-61"}`. Si el ordinal no está en la tabla, `number` es `None` y la clave se compone del
    texto normalizado, de modo que el precepto sigue existiendo en el índice aunque una cita no
    pueda resolverlo.
    """
    heading = normalise_label(f"{label} {rest}")
    kind: str | None = None
    body = ""
    for prefix, candidate in KIND_BY_HEADING.items():
        if heading.startswith(prefix):
            kind = candidate
            body = heading[len(prefix):].strip()
            break
    if kind is None:
        return None

    title = rest.split(".", 1)[1].strip() if "." in rest else ""
    first_clause_raw = body.split(".", 1)[0]
    has_sic = bool(re.search(r"\[sic\]", first_clause_raw))
    body_clean = re.sub(r"\[sic\]", "", body).strip()

    number: int | None = None
    qualifier = ""
    key = ""

    range_heading = RANGE_HEADING_RE.match(body_clean)
    if range_heading and kind == "art":
        number = int(range_heading.group("a"))
        key = f"art-{range_heading.group('a')}-a-{range_heading.group('b')}"
    else:
        numbered = NUMBERED_RE.match(body_clean)
        if numbered:
            num_str = numbered.group("num_str")
            number = int(num_str.split("-")[0])
            qualifier = (numbered.group("qualifier") or "").lower()
            key = f"{kind}-{num_str}" + (f"-{qualifier}" if qualifier else "")
        else:
            first_clause = body_clean.split(".", 1)[0].strip()
            if not first_clause:
                # Encabezado escueto sin ordinal: «Disposición derogatoria.», «Disposición transitoria.»
                number = 1
                key = f"{kind}-unico"
            else:
                tokens = first_clause.split()
                words: list[str] = []
                idx = 0
                while idx < len(tokens) and _ordinal_word(tokens[idx]) is not None:
                    words.append(tokens[idx])
                    idx += 1
                number = parse_ordinal_words(words) if words else None
                if number is not None:
                    if idx < len(tokens):
                        qmatch = QUALIFIER_TOKEN_RE.match(strip_accents(tokens[idx]).strip(".,;:()"))
                        if qmatch:
                            qualifier = qmatch.group("qualifier").lower()
                    if strip_accents(words[0]).startswith("unic"):
                        key = f"{kind}-unico"
                    else:
                        key = f"{kind}-{number}"
                    if qualifier:
                        key += f"-{qualifier}"
                else:
                    cardinal = parse_cardinal_words(tokens[:3]) or parse_cardinal_words(tokens[:1])
                    if cardinal is not None:
                        number = cardinal
                        key = f"{kind}-{cardinal}"
                    else:
                        key = f"{kind}-?" + re.sub(r"[^a-z0-9]+", "-", first_clause).strip("-")

    if has_sic:
        key += "-sic"

    return {
        "kind": kind,
        "number": number,
        "qualifier": qualifier,
        "key": key,
        "title": title,
        "label": rest.rstrip("."),
    }


UNIQUE_LABEL = {"art": "art. único", "da": "DA única", "dt": "DT única", "dd": "DD única", "df": "DF única"}


def precept_citation_label(precept: dict[str, Any]) -> str:
    """Etiqueta corta del precepto: `art. 24`, `art. 612-1`, `DA 61`, `DF única`."""
    acronym = ACRONYM_BY_KIND[precept["kind"]]
    raw_key = precept["key"]
    body = raw_key.split("-", 1)[1] if "-" in raw_key else raw_key
    if precept.get("number") is None:
        return f"{acronym} {body}"
    if raw_key.endswith("-unico"):
        return UNIQUE_LABEL[precept["kind"]]
    if re.match(r"^\d+-\d+", body) or "-a-" in body:
        return f"{acronym} {body.replace('-a-', ' a ')}"
    suffix = f"-{precept['qualifier']}" if precept.get("qualifier") else ""
    return f"{acronym} {precept['number']}{suffix}"


# -------------------------------------------------------------- frontmatter


def parse_frontmatter(lines: Sequence[str]) -> dict[str, str]:
    """Campos escalares del frontmatter YAML de legalize-es. Sin PyYAML: son `clave: valor`."""
    if not lines or lines[0].strip() != "---":
        return {}
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        match = re.match(r"^(?P<key>[A-Za-z_0-9]+):\s*(?P<value>.*)$", line)
        if not match:
            continue
        value = match.group("value").strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        fields[match.group("key")] = value
    return fields


# -------------------------------------------------------------------- notas

NOTE_KIND_PATTERNS = (
    ("reforma", re.compile(r"\bse (?:modifica|añade|anade|deroga|suprime|da nueva redacción)\b", re.I)),
    ("tengase_en_cuenta", re.compile(r"\bt[ée]ngase en cuenta\b", re.I)),
    ("vigencia", re.compile(r"\b(?:entra en vigor|entrar[aá] en vigor|surte efectos|surtir[aá] efectos)\b", re.I)),
)


def classify_note(text: str) -> str:
    for kind, pattern in NOTE_KIND_PATTERNS:
        if pattern.search(text):
            return kind
    return "nota"


# ------------------------------------------------------- extracción fuente


@dataclass
class Extraction:
    """Resultado de analizar un fichero de `sources/` (lo que se cachea por SHA-256)."""

    sha256: str
    bytes: int
    frontmatter: dict[str, str]
    precepts: list[dict[str, Any]]
    notes: list[dict[str, Any]]
    structure: str
    warnings: list[dict[str, Any]] = field(default_factory=list)

    def as_dict(self) -> dict[str, Any]:
        return {
            "sha256": self.sha256,
            "bytes": self.bytes,
            "frontmatter": self.frontmatter,
            "precepts": self.precepts,
            "notes": self.notes,
            "structure": self.structure,
            "warnings": self.warnings,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "Extraction":
        return cls(
            sha256=payload["sha256"],
            bytes=payload["bytes"],
            frontmatter=payload.get("frontmatter", {}),
            precepts=payload.get("precepts", []),
            notes=payload.get("notes", []),
            structure=payload.get("structure", "sin_encabezados"),
            warnings=payload.get("warnings", []),
        )


def extract_notes(lines: Sequence[str]) -> list[dict[str, Any]]:
    """Notas `<small>` del texto, con las fechas que declaran (ninguna se deduce)."""
    notes: list[dict[str, Any]] = []
    for index, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped.startswith(NOTE_OPEN):
            continue
        text = stripped[len(NOTE_OPEN):]
        if text.endswith(NOTE_CLOSE):
            text = text[: -len(NOTE_CLOSE)]
        text = text.strip()
        if not text:
            continue
        dates = find_dates(text)
        notes.append(
            {
                "line": index,
                "texto": text,
                "clase": classify_note(text),
                "fecha": dates[0]["fecha"] if dates else None,
                "fechas": sorted({item["fecha"] for item in dates}),
                "evidencia": "fecha_en_la_nota" if dates else "nota_sin_fecha",
                "precepto": None,
            }
        )
    return notes


def extract_source(path: Path) -> Extraction:
    """Analiza una fuente fijada: frontmatter, índice de preceptos y notas de efectos.

    El texto se lee una vez y se recorre línea a línea; no se interpreta semánticamente nada:
    los preceptos salen de los encabezados y las fechas de efectos, de las notas.
    """
    raw = path.read_bytes()
    lines = raw.decode("utf-8").splitlines()
    frontmatter = parse_frontmatter(lines)

    headings: list[dict[str, Any]] = []
    for index, line in enumerate(lines, start=1):
        match = PRECEPT_HEADING_RE.match(line)
        if not match:
            continue
        parsed = parse_precept_heading(match.group("label"), match.group("rest"))
        if parsed is None:
            continue
        parsed["line"] = index
        parsed["level"] = len(match.group("hashes"))
        headings.append(parsed)

    precepts: list[dict[str, Any]] = []
    for position, heading in enumerate(headings):
        end = len(lines)
        if position + 1 < len(headings):
            end = headings[position + 1]["line"] - 1
        else:
            for index in range(heading["line"], len(lines)):
                candidate = lines[index]
                if re.match(r"^#{1,3}\s+\S", candidate):
                    end = index
                    break
        body_lines = lines[heading["line"]:end]
        body = "\n".join(body_lines)
        precepts.append(
            {
                **heading,
                "end_line": end,
                "lineas": end - heading["line"],
                "sha256": sha256_text(body),
                "derogated": is_derogated_body(body_lines),
            }
        )

    # Desambiguación determinista de claves duplicadas dentro de un mismo fichero (p. ej.
    # Real Decreto aprobatorio al inicio + Reglamento/Texto Refundido en el cuerpo): la última
    # aparición conserva la clave canónica y las anteriores reciben sufijo `-pre` (`-pre2`, …).
    positions_by_key: dict[str, list[int]] = {}
    for pos, precept in enumerate(precepts):
        positions_by_key.setdefault(precept["key"], []).append(pos)
    for base_key, positions in positions_by_key.items():
        if len(positions) <= 1:
            continue
        for ordinal, pos in enumerate(positions[:-1], start=1):
            suffix = "-pre" if ordinal == 1 else f"-pre{ordinal}"
            precepts[pos]["duplicate_of"] = base_key
            precepts[pos]["key"] = f"{base_key}{suffix}"

    notes = extract_notes(lines)
    for note in notes:
        for precept in precepts:
            if precept["line"] <= note["line"] <= precept["end_line"]:
                note["precepto"] = precept["key"]
                break

    structure = "con_encabezados" if precepts else "sin_encabezados"
    warnings: list[dict[str, Any]] = []
    if structure == "sin_encabezados":
        warnings.append(
            {
                "motivo": "sin_indice_de_preceptos",
                "detalle": (
                    "el fichero no trae encabezados de precepto reconocibles (¿extracción de PDF?): "
                    "los cambios solo se detectan por la huella del fichero completo"
                ),
            }
        )
    if not frontmatter:
        warnings.append(
            {"motivo": "sin_frontmatter", "detalle": "el fichero no trae frontmatter YAML con fechas"}
        )
    return Extraction(
        sha256=sha256_bytes(raw),
        bytes=len(raw),
        frontmatter=frontmatter,
        precepts=precepts,
        notes=notes,
        structure=structure,
        warnings=warnings,
    )


# ------------------------------------------------------------------ citas

SOURCE_PATH_RE = re.compile(r"sources/[A-Za-z0-9_./-]+\.(?:md|json)")
ALIAS_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bRIRPF\b|\bReal Decreto 439/2007\b"), "RIRPF_439_2007"),
    (re.compile(r"\bLIRPF\b|\bLey 35/2006\b"), "LIRPF_35_2006"),
    (re.compile(r"\bRIVA\b|\bReal Decreto 1624/1992\b"), "RIVA_1624_1992"),
    (re.compile(r"\bLIVA\b|\bLey 37/1992\b"), "LIVA_37_1992"),
    (re.compile(r"\bLIS\b|\bLey 27/2014\b"), "LIS_27_2014"),
    (re.compile(r"\bLGSS\b|\bReal Decreto Legislativo 8/2015\b"), "LGSS_8_2015"),
    (re.compile(r"\bRGR\b|\bReal Decreto 939/2005\b"), "RGR_939_2005"),
    (re.compile(r"\bRGAT\b|\bReal Decreto 1065/2007\b"), "RGAT_1065_2007"),
    (re.compile(r"\bLGT\b|\bLey 58/2003\b"), "LGT_58_2003"),
    (re.compile(r"\bLSC\b|\bLey de Sociedades de Capital\b"), "LSC_1_2010"),
    (re.compile(r"\bISD\b|\bLey 29/1987\b"), "ISD_29_1987"),
    (re.compile(r"\bLETA\b|\bLey 20/2007\b"), "LETA_20_2007"),
    (re.compile(r"C[oó]digo Civil|\bCC\b"), "CODIGO_CIVIL"),
    (re.compile(r"Ley 49/2002"), "LEY_49_2002_MECENAZGO"),
    (re.compile(r"\bIPREM\b|Ley 31/2022"), "LEY_31_2022_IPREM"),
    (re.compile(r"HFP/792/2023"), "ORDEN_HFP_792_2023_DIETAS"),
    (re.compile(r"HFP/793/2023"), "ORDEN_HFP_793_2023_VEHICULO"),
    (re.compile(r"Planes y Fondos de Pensiones|Real Decreto Legislativo 1/2002"), "RDL_1_2002_PLANES_PENSIONES"),
    (re.compile(r"Ley 22/2009"), "LEY_22_2009_FINANCIACION_CCAA"),
    (re.compile(r"Real Decreto Legislativo 13/2022|RDL 13/2022"), "RDL_13_2022_COTIZACION_AUTONOMOS"),
    (re.compile(r"C[oó]digo tributario de Catalu|Decreto Legislativo 1/2024"), "CCAA_CATALUNA"),
]

_ORDINALS = ordinal_token_regex()
ANCHOR_RE = re.compile(
    r"(?P<anchor>"
    r"\barts?\.(?=\s*(?:\d|[uú]nic|" + _ORDINALS + r"))"
    r"|\bArt[ií]culos?(?=\s*(?:\d|[uú]nic|" + _ORDINALS + r"))"
    r"|\bdisposici[oó]n(?:es)?\s+(?:adicional(?:es)?|transitoria(?:s)?|derogatoria(?:s)?|final(?:es)?)"
    r"(?=\s*(?:\d|[uú]nic|" + _ORDINALS + r"))"
    r"|\b(?:DA|DT|DD|DF)(?=\s*(?:\d|[uú]nic|" + _ORDINALS + r"))"
    r")",
    re.IGNORECASE,
)
NUMBER_CITE_RE = re.compile(
    r"(?P<number>\d{1,3})(?:\s*(?P<qualifier>bis|ter|quater))?"
    r"(?P<pin>(?:\.(?:\d{1,2}|[A-Za-z]|[ivex]{1,4}|[ºª]\d?|bis|ter|quater))*)",
)
SEPARATOR_RE = re.compile(r"\s*(?:,|;|\by\b|\be\b)\s*", re.IGNORECASE)
RANGE_RE = re.compile(r"(?P<a>\d{1,3})(?:\s*(?:bis|ter))?\s+a\s+(?P<b>\d{1,3})\b")


@dataclass(frozen=True)
class Citation:
    """Una cita a un precepto dentro de un texto del repo (prosa, comentario o ADR)."""

    raw: str
    kind: str
    key: str | None
    number: int | None
    pin: str
    line: int
    start: int
    end: int


def _kind_from_anchor(anchor: str) -> str:
    lowered = strip_accents(anchor)
    if lowered.startswith("art"):
        return "art"
    if "adicional" in lowered or lowered.startswith("da"):
        return "da"
    if "transitoria" in lowered or lowered.startswith("dt"):
        return "dt"
    if "derogatoria" in lowered or lowered.startswith("dd"):
        return "dd"
    return "df"


def _citation_key(kind: str, body: str) -> tuple[str | None, int | None, str, int]:
    """`24.1.a` → (`art-24`, 24, `.1.a`, 6). `sexagesima primera` → (`da-61`, 61, ``, 20)."""
    numbered = NUMBER_CITE_RE.match(body)
    if numbered:
        number = int(numbered.group("number"))
        # «150,00 €» no es el precepto 150: un número seguido de coma y dos dígitos es un importe.
        tail = body[numbered.end(): numbered.end() + 4]
        if re.match(r"^[.,]\d{2}\b", tail):
            return None, None, "", 0
        qualifier = (numbered.group("qualifier") or "").lower()
        key = f"{kind}-{number}" + (f"-{qualifier}" if qualifier else "")
        return key, number, numbered.group("pin") or "", len(numbered.group(0))
    words: list[str] = []
    consumed = 0
    for token in body.split():
        if _ordinal_word(token) is None:
            break
        words.append(token)
        consumed += len(token) + 1
    number = parse_ordinal_words(words) if words else None
    if number is None:
        return None, None, "", 0
    consumed = max(consumed - 1, 0)
    if strip_accents(words[0]).startswith("unic"):
        return f"{kind}-unico", 1, "", consumed
    return f"{kind}-{number}", number, "", consumed


def parse_citations(line: str, line_number: int) -> list[Citation]:
    """Citas a preceptos de una línea. Las listas (`arts. 51, 53 y 54`) se abren una a una."""
    citations: list[Citation] = []
    for match in ANCHOR_RE.finditer(line):
        kind = _kind_from_anchor(match.group("anchor"))
        tail_start = match.end()
        body = line[tail_start: tail_start + 140].lstrip(" :")
        offset = tail_start + (len(line[tail_start: tail_start + 140]) - len(body))

        rng = RANGE_RE.match(body)
        if rng and kind == "art":
            first, last = int(rng.group("a")), int(rng.group("b"))
            if 0 < last - first <= 30:
                for number in range(first, last + 1):
                    citations.append(
                        Citation(
                            raw=f"arts. {first} a {last}",
                            kind=kind,
                            key=f"art-{number}",
                            number=number,
                            pin="",
                            line=line_number,
                            start=offset,
                            end=offset + len(rng.group(0)),
                        )
                    )
                continue

        cursor = 0
        produced = 0
        while cursor < len(body) and produced < 12:
            if produced:
                separator = SEPARATOR_RE.match(body[cursor:])
                if separator is None:
                    break
                cursor += separator.end()
            piece = body[cursor:]
            if not piece:
                break
            key, number, pin, consumed = _citation_key(kind, piece)
            if key is None or consumed == 0 or (number is not None and number < 1):
                break
            citations.append(
                Citation(
                    raw=line[match.start(): offset + cursor + consumed].strip(),
                    kind=kind,
                    key=key,
                    number=number,
                    pin=pin,
                    line=line_number,
                    start=match.start(),
                    end=offset + cursor + consumed,
                )
            )
            produced += 1
            cursor += consumed
    return citations


# ------------------------------------------------------------- índice src

MODULE_RE = re.compile(r"^>\s*Module\s+(?P<name>[A-Za-z_][\w]*)\s*$")
USING_RE = re.compile(r"^>\s*Using\s+(?P<name>[A-Za-z_][\w]*)\s*$")
DECL_SCOPE_RE = re.compile(r"^\s*declaration\s+scope\s+(?P<name>[A-Za-z_][\w]*)\s*:")
FIELD_RE = re.compile(r"^\s*(?:input|internal|output|context)\s+(?P<name>[A-Za-z_][\w]*)\s+content\s+")
DEFINITION_RE = re.compile(r"^\s*definition\s+(?P<name>[A-Za-z_][\w]*)\s+equals\b")
COMMENT_RE = re.compile(r"^\s*#\s?(?P<text>.*)$")
FENCE_RE = re.compile(r"^\s*```(?P<lang>[\w-]*)\s*$")
SCOPE_REF_RE = re.compile(r"\b(?P<module>[A-Z][A-Za-z0-9_]*)\.(?P<scope>[A-Z][A-Za-z0-9_]*)\b")
ADR_REF_RE = re.compile(r"\bADR\s*(?P<number>\d{2,3})\b")


@dataclass
class FileIndex:
    """Lo que se extrae de un fichero de `src/` o `docs/ADR/` (cacheado por SHA-256)."""

    relpath: str
    kind: str  # "module" | "test" | "adr"
    module: str | None = None
    uses: list[str] = field(default_factory=list)
    scopes: list[str] = field(default_factory=list)
    fields: dict[str, list[str]] = field(default_factory=dict)  # "Scope.field" -> comentarios
    sources: list[dict[str, Any]] = field(default_factory=list)  # {path, line}
    citations: list[dict[str, Any]] = field(default_factory=list)  # cita + contexto
    scope_refs: list[dict[str, Any]] = field(default_factory=list)  # {module, scope, line}
    adr_refs: list[dict[str, Any]] = field(default_factory=list)  # {number, line}
    adr_number: str | None = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "relpath": self.relpath,
            "kind": self.kind,
            "module": self.module,
            "uses": self.uses,
            "scopes": self.scopes,
            "fields": self.fields,
            "sources": self.sources,
            "citations": self.citations,
            "scope_refs": self.scope_refs,
            "adr_refs": self.adr_refs,
            "adr_number": self.adr_number,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "FileIndex":
        return cls(
            relpath=payload["relpath"],
            kind=payload["kind"],
            module=payload.get("module"),
            uses=payload.get("uses", []),
            scopes=payload.get("scopes", []),
            fields=payload.get("fields", {}),
            sources=payload.get("sources", []),
            citations=payload.get("citations", []),
            scope_refs=payload.get("scope_refs", []),
            adr_refs=payload.get("adr_refs", []),
            adr_number=payload.get("adr_number"),
        )


def classify_repo_file(relpath: str) -> str:
    return "test" if "/tests/" in relpath else "module"


COMMENT_LINE_RE = re.compile(r"^\s+#")
HEADING_LINE_RE = re.compile(r"^#{1,6}\s")
BLOCK_MAX_CHARS = 240


def _line_blocks(lines: Sequence[str]) -> list[tuple[str, int]]:
    """Bloque de contexto de cada línea: `(texto, desplazamiento de la línea en el texto)`.

    Un bloque es un párrafo de prosa, un grupo de comentarios `#` o un encabezado suelto. Es el
    contexto mínimo con el que una cita puede traer su calificador cuando el calificador está en
    la línea de al lado («arts. 61 y 82» / «LIRPF»), sin abrir la puerta a mirar el fichero entero
    y sin inventar atribuciones.
    """
    blocks: list[tuple[str, int]] = [("", 0)] * len(lines)
    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if not stripped or FENCE_RE.match(line) or stripped.startswith(">"):
            index += 1
            continue
        if COMMENT_LINE_RE.match(line):
            start = index
            while index < len(lines) and COMMENT_LINE_RE.match(lines[index]):
                index += 1
        elif HEADING_LINE_RE.match(line):
            start = index
            index += 1
        else:
            start = index
            while index < len(lines):
                current = lines[index]
                current_stripped = current.strip()
                if (
                    not current_stripped
                    or FENCE_RE.match(current)
                    or current_stripped.startswith(">")
                    or COMMENT_LINE_RE.match(current)
                    or HEADING_LINE_RE.match(current)
                ):
                    break
                index += 1
        offsets: list[int] = []
        cursor = 0
        for position in range(start, index):
            offsets.append(cursor)
            cursor += len(lines[position]) + 1
        block_text = "\n".join(lines[start:index]).strip()
        if len(block_text) > BLOCK_MAX_CHARS:
            block_text = block_text[:BLOCK_MAX_CHARS]
        for position in range(start, index):
            blocks[position] = (block_text, min(offsets[position - start], len(block_text)))
    return blocks


def index_repo_file(path: Path, relpath: str, kind: str) -> FileIndex:
    """Analiza un módulo, un test o un ADR: cabecera, scopes, campos y citas con su contexto."""
    index = FileIndex(relpath=relpath, kind=kind)
    lines = path.read_text(encoding="utf-8").splitlines()
    blocks = _line_blocks(lines)

    if kind == "adr":
        match = re.match(r"^(?P<number>\d{3})-", path.name)
        index.adr_number = match.group("number") if match else None

    inside_fence = False
    fence_lang = ""
    current_scope: str | None = None
    comments: list[tuple[int, str]] = []

    def add_citation(citation: Citation, scope: str | None, field_name: str | None) -> None:
        # Solo lo que la resolución necesita (y la evidencia): el caché se guarda por fichero.
        block_text, line_offset = blocks[citation.line - 1]
        index.citations.append(
            {
                "raw": citation.raw[:120],
                "key": citation.key,
                "line": citation.line,
                "scope": scope,
                "field": field_name,
                "window": block_text,
                "pos": line_offset + citation.start,
            }
        )

    for number, line in enumerate(lines, start=1):
        fence = FENCE_RE.match(line)
        if fence:
            inside_fence = not inside_fence
            fence_lang = fence.group("lang") or ""
            comments = []
            if not inside_fence:
                current_scope = None
            continue

        module = MODULE_RE.match(line)
        if module and kind != "adr":
            index.module = module.group("name")
            continue
        using = USING_RE.match(line)
        if using and kind != "adr":
            index.uses.append(using.group("name"))
            continue

        if COMMENT_LINE_RE.match(line) and COMMENT_RE.match(line):
            text = COMMENT_RE.match(line).group("text").strip()  # type: ignore[union-attr]
            if text:
                comments.append((number, text))
                for scope_ref in SCOPE_REF_RE.finditer(text):
                    index.scope_refs.append(
                        {"module": scope_ref.group("module"), "scope": scope_ref.group("scope"), "line": number}
                    )
                for adr_ref in ADR_REF_RE.finditer(text):
                    index.adr_refs.append({"number": adr_ref.group("number"), "line": number})
                for citation in parse_citations(text, number):
                    add_citation(citation, current_scope, None)
            continue

        scope = DECL_SCOPE_RE.match(line)
        if scope:
            current_scope = scope.group("name")
            index.scopes.append(current_scope)
            comments = []
            continue

        if FIELD_RE.match(line) or (inside_fence and fence_lang == "catala" and DEFINITION_RE.match(line)):
            field_match = FIELD_RE.match(line) or DEFINITION_RE.match(line)
            assert field_match is not None
            name = field_match.group("name")
            qualified = f"{current_scope}.{name}" if current_scope else name
            index.fields.setdefault(qualified, [])
            for comment_line, comment_text in comments:
                index.fields[qualified].append(comment_text)
                for citation in parse_citations(comment_text, comment_line):
                    add_citation(citation, current_scope, qualified)
            comments = []
            continue

        if not inside_fence:
            for source_match in SOURCE_PATH_RE.finditer(line):
                index.sources.append({"path": source_match.group(0), "line": number})
            for citation in parse_citations(line, number):
                add_citation(citation, None, None)
        # `Modulo.Scope` cuenta dentro y fuera del bloque de código: en el código es donde el
        # test dice qué scope ejercita (`output … scope Modulo.Base`).
        if kind != "adr":
            for scope_ref in SCOPE_REF_RE.finditer(line):
                index.scope_refs.append(
                    {"module": scope_ref.group("module"), "scope": scope_ref.group("scope"), "line": number}
                )
        if not inside_fence:
            for adr_ref in ADR_REF_RE.finditer(line):
                index.adr_refs.append({"number": adr_ref.group("number"), "line": number})
    return index


# --------------------------------------------------------------- registro


LABEL_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


def validate_label(label: str) -> str:
    """Etiqueta de instantánea válida: nombre simple, sin rutas ni `..`.

    La etiqueta acaba siendo el nombre del fichero (`snapshots/<etiqueta>.json`), así que un valor
    como `../../x` escribiría fuera del registro. Se acepta letras, dígitos, punto, guion y guion
    bajo, empezando por letra o dígito.
    """
    if not LABEL_RE.fullmatch(label or ""):
        raise SystemExit(
            f"normative_impact: etiqueta de instantánea no válida: {label!r}; "
            "usa letras, dígitos, '.', '-' o '_' (máximo 64 caracteres)"
        )
    return label


class Registry:
    """Estado derivado: caché de extracciones + instantáneas versionadas."""

    def __init__(self, directory: Path) -> None:
        self.directory = directory
        self.cache_path = directory / "cache.json"
        self.snapshots_dir = directory / "snapshots"
        self.cache: dict[str, Any] = {"schema": SCHEMA, "sources": {}, "files": {}}
        if self.cache_path.exists():
            payload = read_json(self.cache_path)
            if payload.get("schema") == SCHEMA:
                self.cache = payload

    def save_cache(self) -> None:
        write_json(self.cache_path, self.cache)

    def snapshot_path(self, label: str) -> Path:
        return self.snapshots_dir / f"{validate_label(label)}.json"

    def load(self, label_or_path: str) -> dict[str, Any]:
        """Carga una instantánea por etiqueta o por ruta y comprueba su huella.

        La ruta explícita es una comodidad para revisar un fichero suelto (`--base /tmp/x.json`) y
        por eso no se restringe al directorio del registro; la **etiqueta** sí pasa por
        `validate_label`, que impide que un `--base ../../x` escriba o lea fuera del registro.
        """
        candidate = Path(label_or_path)
        if candidate.is_file():
            snapshot = read_json(candidate)
        else:
            path = self.snapshot_path(label_or_path)
            if not path.exists():
                raise SystemExit(
                    f"normative_impact: no existe la instantánea `{label_or_path}` en {self.snapshots_dir}"
                )
            snapshot = read_json(path)
        stored = snapshot.get("content_sha256")
        if stored is not None and stored != snapshot_digest(snapshot):
            raise SystemExit(
                f"normative_impact: la instantánea `{label_or_path}` no coincide con su huella "
                f"`content_sha256`: el fichero se editó o quedó truncado"
            )
        return snapshot

    def labels(self) -> list[str]:
        if not self.snapshots_dir.exists():
            return []
        return sorted(path.stem for path in self.snapshots_dir.glob("*.json"))


def build_snapshot(
    root: Path,
    label: str,
    registry: Registry,
) -> dict[str, Any]:
    """Construye una instantánea del registro. Incremental por SHA-256 de fuentes y de src/."""
    manifest = read_json(root / MANIFEST_REL)

    sources: dict[str, Any] = {}
    extracted = 0
    reused = 0
    missing: list[dict[str, Any]] = []

    for entry in manifest.get("norms", []):
        entry_id = entry["id"]
        local_path = entry.get("local_path")
        if not local_path:
            missing.append({"id": entry_id, "motivo": "sin_local_path"})
            continue
        path = root / local_path
        if not path.exists():
            missing.append({"id": entry_id, "motivo": "fichero_ausente", "local_path": local_path})
            continue
        digest = sha256_bytes(path.read_bytes())
        cached = registry.cache["sources"].get(digest)
        if cached is None:
            cached = extract_source(path).as_dict()
            registry.cache["sources"][digest] = cached
            extracted += 1
        else:
            reused += 1
        sources[entry_id] = describe_source(entry, Extraction.from_dict(cached), local_path, digest)

    alias_index = build_alias_index(sources)
    use_for_index = build_use_for_index(manifest, alias_index)
    files, files_parsed, files_reused = index_repo_files(root, registry)
    graph = build_graph(files, sources, use_for_index, alias_index)

    # La caché de fuentes solo conserva las extracciones que la instantánea usa.
    keep = {source["sha256"] for source in sources.values()}
    registry.cache["sources"] = {
        digest: payload for digest, payload in registry.cache["sources"].items() if digest in keep
    }

    snapshot = {
        "schema": SCHEMA,
        "label": label,
        "created_at": now_iso(),
        "manifest": {
            "source_repo": manifest.get("source_repo"),
            "pinned_commit": manifest.get("pinned_commit"),
            "normas": len(manifest.get("norms", [])),
        },
        "incremental": {
            "fuentes_extraidas": extracted,
            "fuentes_reutilizadas": reused,
            "ficheros_analizados": files_parsed,
            "ficheros_reutilizados": files_reused,
        },
        "sources": sources,
        "use_for": use_for_index,
        "graph": graph,
        "missing": missing,
    }
    # Huella del propio contenido: no se recalcula al leer una instantánea, así que verifica que el
    # fichero no se ha editado ni truncado. Es integridad, no firma: cualquiera puede recalcularla.
    snapshot["content_sha256"] = snapshot_digest(snapshot)
    return snapshot


def describe_source(
    entry: dict[str, Any],
    extraction: Extraction,
    local_path: str,
    digest: str,
) -> dict[str, Any]:
    """Ficha de una fuente con publicación, vigencia y efectos separados y con su evidencia."""
    frontmatter = extraction.frontmatter
    publication_date = parse_iso_date(frontmatter.get("publication_date"))
    entry_into_force = parse_iso_date(frontmatter.get("entry_into_force"))
    declared_effective = parse_iso_date(entry.get("source_effective_date"))
    last_updated = parse_iso_date(frontmatter.get("last_updated"))

    warnings: list[dict[str, Any]] = list(extraction.warnings)
    if declared_effective and last_updated and declared_effective != last_updated:
        warnings.append(
            {
                "motivo": "vigencia_divergente",
                "detalle": (
                    f"el MANIFEST declara source_effective_date {declared_effective} y el frontmatter "
                    f"last_updated {last_updated}"
                ),
            }
        )
    if entry.get("sha256") and entry["sha256"] != digest:
        warnings.append(
            {
                "motivo": "huella_divergente",
                "detalle": f"el MANIFEST declara {entry['sha256'][:12]}… y el fichero da {digest[:12]}…",
            }
        )
    if entry.get("bytes") and int(entry["bytes"]) != extraction.bytes:
        warnings.append(
            {
                "motivo": "tamano_divergente",
                "detalle": f"el MANIFEST declara {entry['bytes']} bytes y el fichero tiene {extraction.bytes}",
            }
        )

    return {
        "id": entry["id"],
        "boe_id": entry.get("boe_id"),
        "legalize_path": entry.get("legalize_path"),
        "title": entry.get("title") or frontmatter.get("title"),
        "tax_year": entry.get("tax_year"),
        "ccaa": entry.get("ccaa"),
        "local_path": local_path,
        "sha256": digest,
        "bytes": extraction.bytes,
        "commit": entry.get("commit"),
        "source_kind": entry.get("source_kind"),
        "snapshot_of": entry.get("snapshot_of"),
        "historical_of": entry.get("historical_of"),
        "use_for": entry.get("use_for", []),
        "estructura": extraction.structure,
        "publicacion": {
            "fecha": publication_date,
            "evidencia": "frontmatter.publication_date" if publication_date else "sin_dato",
            "journal": frontmatter.get("official_journal") or entry.get("official_journal"),
            "enactment_date": parse_iso_date(frontmatter.get("enactment_date")),
            "source_updated_at": entry.get("source_updated_at"),
            "commit": entry.get("commit"),
        },
        "vigencia": {
            "fecha": declared_effective or last_updated,
            "evidencia": (
                "MANIFEST.source_effective_date"
                if declared_effective
                else ("frontmatter.last_updated" if last_updated else "sin_dato")
            ),
            "entry_into_force": entry_into_force,
            "entry_into_force_evidencia": "frontmatter.entry_into_force" if entry_into_force else "sin_dato",
            "status": frontmatter.get("status") or frontmatter.get("legislative_status"),
        },
        # Contexto de la descarga: NO es fecha de efectos ni de vigencia.
        "contexto": {
            "retrieved_at": entry.get("retrieved_at"),
            "source_url": entry.get("source_url"),
        },
        "preceptos": [
            {
                "key": precept["key"],
                "kind": precept["kind"],
                "number": precept["number"],
                "qualifier": precept.get("qualifier", ""),
                "label": precept_citation_label(precept),
                "title": precept.get("title", ""),
                "line": precept["line"],
                "end_line": precept["end_line"],
                "sha256": precept["sha256"],
            }
            for precept in extraction.precepts
        ],
        "notas": extraction.notes,
        "avisos": warnings,
    }


def build_use_for_index(
    manifest: dict[str, Any],
    alias_index: tuple[re.Pattern[str], dict[str, str]],
) -> dict[str, Any]:
    """`use_for` de las instantáneas: qué precepto de qué norma sirve cada entrada del MANIFEST.

    Se interpreta con el mismo analizador de citas y el mismo índice de alias que el resto del
    script. Una entrada `use_for` ilegible no se adivina: queda en `no_interpretados`.
    """
    index: dict[str, Any] = {"preceptos": {}, "no_interpretados": []}
    for entry in manifest.get("norms", []):
        specs = entry.get("use_for") or []
        base = entry.get("snapshot_of") or entry.get("historical_of")
        for spec in specs:
            aliases = [source_id for _, source_id in _alias_hits(spec, alias_index)]
            citations = parse_citations(spec, 0)
            if not aliases or not citations:
                index["no_interpretados"].append({"id": entry["id"], "use_for": spec})
                continue
            for alias in aliases:
                for citation in citations:
                    if citation.key is None:
                        index["no_interpretados"].append({"id": entry["id"], "use_for": spec})
                        continue
                    target = base if base and alias == base else alias
                    index["preceptos"][f"{target}#{citation.key}"] = {
                        "instantanea": entry["id"],
                        "spec": spec,
                    }
    return index


def index_repo_files(root: Path, registry: Registry) -> tuple[dict[str, FileIndex], int, int]:
    """Índice de `src/` y `docs/ADR/`, incremental por SHA-256 de cada fichero."""
    files: dict[str, FileIndex] = {}
    parsed = 0
    reused = 0
    candidates: list[tuple[Path, str]] = [
        (path, classify_repo_file(rel(path, root))) for path in sorted((root / SRC_REL).rglob(f"*{SRC_SUFFIX}"))
    ]
    adr_dir = root / ADR_REL
    if adr_dir.exists():
        candidates.extend((path, "adr") for path in sorted(adr_dir.glob("*.md")))
    for path, kind in candidates:
        relpath = rel(path, root)
        digest = sha256_bytes(path.read_bytes())
        cached = registry.cache["files"].get(relpath)
        if cached and cached.get("sha256") == digest:
            reused += 1
            files[relpath] = FileIndex.from_dict(cached["index"])
            continue
        index = index_repo_file(path, relpath, kind)
        registry.cache["files"][relpath] = {"sha256": digest, "index": index.as_dict()}
        files[relpath] = index
        parsed += 1
    # Poda: la caché solo conserva los ficheros que siguen existiendo.
    registry.cache["files"] = {key: value for key, value in registry.cache["files"].items() if key in files}
    return files, parsed, reused


# ------------------------------------------------------------------ grafo


def build_graph(
    files: dict[str, FileIndex],
    sources: dict[str, Any],
    use_for_index: dict[str, Any],
    alias_index: tuple[re.Pattern[str], dict[str, str]],
) -> dict[str, Any]:
    """Grafo artículo→regla/test/ADR con evidencia y modo de resolución de cada vínculo."""
    modules: dict[str, Any] = {}
    tests: dict[str, Any] = {}
    adrs: dict[str, Any] = {}
    edges: dict[tuple[str, str, str], dict[str, Any]] = {}
    unresolved: list[dict[str, Any]] = []

    path_to_id = {source["local_path"]: source["id"] for source in sources.values()}
    hit_cache: dict[str, tuple[list[tuple[int, str]], list[tuple[int, str]]]] = {}
    scope_by_ccaa = {
        source["ccaa"]: source["id"] for source in sources.values() if source.get("ccaa") and not source.get("snapshot_of")
    }

    def add_edge(origin: str, target: str, kind: str, confidence: str, file: str, line: int, mode: str) -> None:
        key = (origin, target, kind)
        existing = edges.get(key)
        if existing:
            existing["count"] += 1
            return
        edges[key] = {
            "from": origin,
            "to": target,
            "kind": kind,
            "confidence": confidence,
            "modo": mode,
            "evidence": {"file": file, "line": line},
            "count": 1,
        }

    for relpath, index in files.items():
        if index.kind == "module":
            modules[index.module or relpath] = {
                "file": relpath,
                "scopes": sorted(set(index.scopes)),
                "campos": {name: sorted(values) for name, values in sorted(index.fields.items())},
            }
        elif index.kind == "test":
            tests[relpath] = {
                "uses": sorted(set(index.uses)),
                "scopes": sorted({ref["scope"] for ref in index.scope_refs}),
            }
        else:
            adrs[index.adr_number or relpath] = {"file": relpath}

    for relpath, index in files.items():
        if index.kind == "adr":
            origin = f"adr:{index.adr_number}" if index.adr_number else f"adr:{relpath}"
        else:
            origin = None

        module_name = index.module
        candidates = module_sources(index, path_to_id)
        inherited = test_modules_sources(index, files, path_to_id) if index.kind == "test" else []
        module_scope = module_scope_source(relpath, scope_by_ccaa) or test_scope_source(
            index, files, scope_by_ccaa
        )

        for citation in index.citations:
            if citation["key"] is None:
                unresolved.append(
                    {
                        "origen": relpath,
                        "linea": citation["line"],
                        "cita": citation["raw"],
                        "motivo": "ordinal_no_interpretable",
                    }
                )
                continue
            resolution = resolve_citation(
                citation,
                path_to_id=path_to_id,
                sources=sources,
                use_for_index=use_for_index,
                alias_index=alias_index,
                candidates=candidates,
                module_scope=module_scope,
                inherited=inherited,
                hit_cache=hit_cache,
            )
            if resolution["fuente"] is None:
                unresolved.append(
                    {
                        "origen": relpath,
                        "linea": citation["line"],
                        "cita": citation["raw"],
                        "motivo": resolution["motivo"],
                        "detalle": resolution.get("detalle", ""),
                    }
                )
                continue

            article_id = f"{resolution['fuente']}#{citation['key']}"
            if index.kind == "adr":
                add_edge(
                    origin or f"adr:{relpath}",
                    article_id,
                    "documenta",
                    resolution["confianza"],
                    relpath,
                    citation["line"],
                    resolution["modo"],
                )
                continue

            scope = citation.get("scope")
            field_name = citation.get("field")
            if index.kind == "test":
                target = f"test:{relpath}"
            elif module_name and scope and field_name:
                target = f"rule:{module_name}.{field_name}"
            elif module_name and scope:
                target = f"rule:{module_name}.{scope}"
            elif module_name:
                target = f"module:{module_name}"
            else:
                target = f"module:{relpath}"
            add_edge(
                article_id,
                target,
                "cita",
                resolution["confianza"],
                relpath,
                citation["line"],
                resolution["modo"],
            )

        if index.kind == "test":
            for ref in index.scope_refs:
                if ref["module"] in modules:
                    add_edge(
                        f"test:{relpath}",
                        f"rule:{ref['module']}.{ref['scope']}",
                        "cubre",
                        "mencion_explicita",
                        relpath,
                        ref["line"],
                        "scope_mencionado",
                    )

    unique_unresolved: dict[tuple[Any, ...], dict[str, Any]] = {}
    for entry in unresolved:
        unique_unresolved.setdefault(
            (entry["origen"], entry["linea"], entry["cita"], entry["motivo"], entry.get("detalle", "")), entry
        )

    return {
        "modules": modules,
        "tests": tests,
        "adrs": adrs,
        "edges": sorted(edges.values(), key=lambda edge: (edge["from"], edge["kind"], edge["to"])),
        "unresolved": list(unique_unresolved.values()),
    }


def module_scope_source(relpath: str, scope_by_ccaa: dict[str, str]) -> str | None:
    """Norma del ámbito de un módulo: `src/ccaa/2026/<ccaa>/…` → entrada del MANIFEST de esa CCAA."""
    parts = relpath.split("/")
    if len(parts) >= 4 and parts[0] == "src" and parts[1] == "ccaa" and parts[2] == "2026":
        return scope_by_ccaa.get(parts[3])
    return None


def test_scope_source(
    index: FileIndex, files: dict[str, FileIndex], scope_by_ccaa: dict[str, str]
) -> str | None:
    """Ámbito de un test: la comunidad de los módulos que declara con `> Using`, si es una sola."""
    slugs: set[str] = set()
    for name in index.uses:
        for other in files.values():
            if other.kind != "module" or other.module != name:
                continue
            parts = other.relpath.split("/")
            if len(parts) >= 4 and parts[0] == "src" and parts[1] == "ccaa" and parts[2] == "2026":
                slugs.add(parts[3])
    if len(slugs) == 1:
        return scope_by_ccaa.get(next(iter(slugs)))
    return None


def module_sources(index: FileIndex, path_to_id: dict[str, str]) -> list[str]:
    ids: list[str] = []
    for source in index.sources:
        source_id = path_to_id.get(source["path"])
        if source_id and source_id not in ids:
            ids.append(source_id)
    return ids


def test_modules_sources(index: FileIndex, files: dict[str, FileIndex], path_to_id: dict[str, str]) -> list[str]:
    """Fuentes que usan los módulos que el test declara con `> Using` (contexto, no resolución)."""
    ids: list[str] = []
    for name in index.uses:
        for other in files.values():
            if other.kind == "module" and other.module == name:
                for source_id in module_sources(other, path_to_id):
                    if source_id not in ids:
                        ids.append(source_id)
    return ids


def build_alias_index(
    sources: dict[str, Any],
) -> tuple[re.Pattern[str], dict[str, str]]:
    """Un solo regex con un grupo por norma: los alias estáticos más los del título oficial.

    Devuelve `(patrón, grupo→id)`. Un único barrido por ventana sustituye a decenas de
    comprobaciones y deja la posición del acierto, que es lo que decide la cita cuando el bloque
    nombra dos normas.
    """
    pairs: list[tuple[str, str]] = [(pattern.pattern, source_id) for pattern, source_id in ALIAS_PATTERNS]
    official = re.compile(
        r"^(?P<pref>Ley|Real Decreto Legislativo|Real Decreto-ley|Real Decreto|Decreto Legislativo"
        r"|Decreto-Legislativo|Decreto Foral Legislativo|Decreto Foral|Norma Foral|Decreto|Orden)\s+"
        r"(?P<num>(?:[A-Z]+/)?\d+/\d{4})\b"
    )
    for source in sources.values():
        if source.get("snapshot_of") or source.get("historical_of"):
            continue
        match = official.match((source.get("title") or "").strip())
        if not match:
            continue
        parts = [re.escape(part) for part in match.group(0).replace("-", " ").split()]
        pairs.append((r"\b" + r"[\s-]+".join(parts) + r"\b", source["id"]))

    alternatives: list[str] = []
    group_to_id: dict[str, str] = {}
    for position, (pattern, source_id) in enumerate(pairs):
        group = f"a{position}"
        alternatives.append(f"(?P<{group}>{pattern})")
        group_to_id[group] = source_id
    return re.compile("|".join(alternatives), re.IGNORECASE), group_to_id


# Raíces que puede llevar cualquier alias: pre-filtro barato antes del regex grande.
ALIAS_STEMS = (
    "lirpf", "rirpf", "liva", "riva", "lis", "lgt", "rgr", "rgat", "lgss", "lsc", "isd", "leta",
    "iprem", "ley", "real decreto", "decreto", "norma foral", "orden", "código", "codigo",
)


def _alias_hits(window: str, alias_index: tuple[re.Pattern[str], dict[str, str]]) -> list[tuple[int, str]]:
    """Apariciones de alias en `window` con su posición: `[(offset, id), …]`."""
    lowered = window.lower()
    if not any(stem in lowered for stem in ALIAS_STEMS):
        return []
    pattern, group_to_id = alias_index
    hits: list[tuple[int, str]] = []
    for match in pattern.finditer(window):
        group = match.lastgroup
        if group and group in group_to_id:
            hits.append((match.start(), group_to_id[group]))
    return hits


def _window_hits(
    window: str,
    path_to_id: dict[str, str],
    alias_index: tuple[re.Pattern[str], dict[str, str]],
    cache: dict[str, tuple[list[tuple[int, str]], list[tuple[int, str]]]],
) -> tuple[list[tuple[int, str]], list[tuple[int, str]]]:
    """Rutas y alias de una ventana, memorizados: muchas citas comparten párrafo."""
    cached = cache.get(window)
    if cached is None:
        path_hits: list[tuple[int, str]] = []
        for match in SOURCE_PATH_RE.finditer(window):
            source_id = path_to_id.get(match.group(0))
            if source_id:
                path_hits.append((match.start(), source_id))
        cached = (path_hits, _alias_hits(window, alias_index))
        cache[window] = cached
    return cached


def _nearest(hits: Sequence[tuple[int, str]], position: int) -> str:
    """Id del acierto más próximo a la cita: el último por delante o, si no hay, el primero por detrás."""
    before = [hit for hit in hits if hit[0] <= position]
    chosen = max(before, key=lambda hit: hit[0]) if before else min(hits, key=lambda hit: hit[0])
    return chosen[1]


def _effective_target(source_id: str, key: str | None, use_for_index: dict[str, Any]) -> str:
    """Dónde vive de verdad la redacción del precepto: `use_for` manda sobre la entrada principal."""
    if key is None:
        return source_id
    mapping = use_for_index["preceptos"].get(f"{source_id}#{key}")
    return mapping["instantanea"] if mapping else source_id


def _declared_for(source_id: str, key: str | None, sources: dict[str, Any], use_for_index: dict[str, Any]) -> bool:
    """Una instantánea (`snapshot_of`/`historical_of`) solo cubre los preceptos de su `use_for`.

    Fuera de ese conjunto no representa la redacción vigente del ejercicio: para esos preceptos
    manda la entrada principal. Sin esta regla, cualquier artículo de la LIRPF de 2012 competiría
    con el de 2026 por el mero hecho de existir en los dos ficheros.
    """
    source = sources.get(source_id) or {}
    if not (source.get("snapshot_of") or source.get("historical_of")):
        return True
    return f"{source_id}#{key}" in use_for_index["preceptos"]


def _source_has_precept(source: dict[str, Any] | None, key: str | None) -> bool:
    if source is None or key is None:
        return False
    if source.get("estructura") == "sin_encabezados":
        return False
    return key in {precept["key"] for precept in source.get("preceptos", [])}


def resolve_citation(
    citation: dict[str, Any],
    *,
    path_to_id: dict[str, str],
    sources: dict[str, Any],
    use_for_index: dict[str, Any],
    alias_index: tuple[re.Pattern[str], dict[str, str]],
    candidates: Sequence[str],
    module_scope: str | None,
    inherited: Sequence[str],
    hit_cache: dict[str, tuple[list[tuple[int, str]], list[tuple[int, str]]]],
) -> dict[str, Any]:
    """Decide a qué fuente fijada pertenece una cita, o por qué no se puede decidir.

    Orden: ruta explícita en el bloque (la más próxima a la cita), alias de norma en el bloque
    (el más próximo), fuente del módulo que contiene el precepto, norma del ámbito del módulo
    (`src/ccaa/2026/<ccaa>/`) y, en los tests, las fuentes del módulo que usan. Nada de esto
    elige «la más probable»: si quedan dos, la cita va a vínculos no resueltos.
    """
    window = citation.get("window") or ""
    position = citation.get("pos") or 0

    path_hits, alias_hits = _window_hits(window, path_to_id, alias_index, hit_cache)

    # 1. Ruta explícita de una fuente fijada; si el bloque menciona varias, la más próxima.
    if path_hits:
        mode = "ruta_explicita" if len({hit[1] for hit in path_hits}) == 1 else "ruta_proxima"
        return _resolved(_nearest(path_hits, position), citation, sources, use_for_index, mode)

    # 2. Alias de norma (incluidos los derivados del título oficial) en el bloque.
    if alias_hits:
        return _resolved(_nearest(alias_hits, position), citation, sources, use_for_index, "alias")

    key = citation["key"]

    # 3. Fuentes del propio módulo, ya resueltas por `use_for` y con el precepto dentro.
    pairs: list[tuple[str, str]] = []
    for source_id in candidates:
        if not _declared_for(source_id, key, sources, use_for_index):
            continue
        target = _effective_target(source_id, key, use_for_index)
        if _source_has_precept(sources.get(target), key) and target not in {pair[1] for pair in pairs}:
            pairs.append((source_id, target))
    if len(pairs) > 1:
        scope_target = _effective_target(module_scope, key, use_for_index) if module_scope else None
        if scope_target in {pair[1] for pair in pairs}:
            # Convención declarada: dentro de `src/ccaa/2026/<ccaa>/` la norma de esa comunidad es
            # la lectura por defecto cuando el precepto existe en ella; la confianza lo dice.
            return _resolved(module_scope or "", citation, sources, use_for_index, "ambito_del_modulo")
    if len(pairs) == 1:
        return _resolved(pairs[0][0], citation, sources, use_for_index, "fuente_unica_del_precepto")
    if len(pairs) > 1:
        return {"fuente": None, "motivo": "fuente_ambigua", "detalle": ", ".join(pair[1] for pair in pairs)}
    if candidates:
        return {
            "fuente": None,
            "motivo": "precepto_no_indexado",
            "detalle": f"{key} no está en ninguna de las fuentes que cita el módulo ({', '.join(candidates)})",
        }

    # 4. Norma del ámbito del módulo (`src/ccaa/2026/<ccaa>/`).
    if module_scope and _source_has_precept(
        sources.get(_effective_target(module_scope, key, use_for_index)), key
    ):
        return _resolved(module_scope, citation, sources, use_for_index, "ambito_del_modulo")

    # 5. Tests: fuentes de los módulos que el test usa.
    inherited_pairs: list[tuple[str, str]] = []
    for source_id in inherited:
        if not _declared_for(source_id, key, sources, use_for_index):
            continue
        target = _effective_target(source_id, key, use_for_index)
        if _source_has_precept(sources.get(target), key) and target not in {pair[1] for pair in inherited_pairs}:
            inherited_pairs.append((source_id, target))
    if len(inherited_pairs) == 1:
        return _resolved(inherited_pairs[0][0], citation, sources, use_for_index, "heredado_del_modulo")
    if len(inherited_pairs) > 1:
        return {"fuente": None, "motivo": "fuente_ambigua", "detalle": ", ".join(pair[1] for pair in inherited_pairs)}
    return {"fuente": None, "motivo": "sin_fuente", "detalle": ""}


def _resolved(
    source_id: str,
    citation: dict[str, Any],
    sources: dict[str, Any],
    use_for_index: dict[str, Any],
    mode: str,
) -> dict[str, Any]:
    """Comprueba que el precepto exista en la fuente y aplica `use_for` cuando toca."""
    key = citation["key"]
    target = source_id
    confidence = mode
    mapping = use_for_index["preceptos"].get(f"{source_id}#{key}")
    if mapping:
        target = mapping["instantanea"]
        confidence = "use_for"
    source = sources.get(target)
    if source is None:
        return {"fuente": None, "motivo": "fuente_no_fijada", "detalle": target}
    if source.get("estructura") == "sin_encabezados":
        return {"fuente": None, "motivo": "fuente_sin_indice", "detalle": target}
    if not _source_has_precept(source, key):
        return {"fuente": None, "motivo": "precepto_no_indexado", "detalle": f"{target}#{key}"}
    return {"fuente": target, "modo": mode, "confianza": confidence}


# ------------------------------------------------------------------- diff

CLASIFICATION_ORDER = ("vigencia", "efectos", "publicacion", "sin_indice_de_preceptos")

# De dónde sale cada fecha del registro, para que el informe no atribuya el campo a otra fuente.
FIELD_EVIDENCE = {
    "publicacion.fecha": "frontmatter.publication_date",
    "publicacion.journal": "frontmatter.official_journal",
    "publicacion.enactment_date": "frontmatter.enactment_date",
    "publicacion.source_updated_at": "MANIFEST.source_updated_at",
    "publicacion.commit": "MANIFEST.commit",
    "vigencia.fecha": "MANIFEST.source_effective_date",
    "vigencia.entry_into_force": "frontmatter.entry_into_force",
    "vigencia.status": "frontmatter.status",
}


def _precept_map(source: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {precept["key"]: precept for precept in source.get("preceptos", [])}


def _notes_signature(notes: Sequence[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {note["texto"]: note for note in notes}


def diff_snapshots(base: dict[str, Any], head: dict[str, Any]) -> dict[str, Any]:
    """Diff de dos instantáneas con impacto por precepto y vínculos no resueltos explícitos."""
    base_sources = base.get("sources", {})
    head_sources = head.get("sources", {})

    added = sorted(set(head_sources) - set(base_sources))
    removed = sorted(set(base_sources) - set(head_sources))
    common = sorted(set(base_sources) & set(head_sources))

    fuentes: list[dict[str, Any]] = []
    publicacion: list[dict[str, Any]] = []
    vigencia: list[dict[str, Any]] = []
    efectos: list[dict[str, Any]] = []
    preceptos: list[dict[str, Any]] = []

    for source_id in added:
        head_source = head_sources[source_id]
        fuentes.append({"id": source_id, "cambio": "alta", "estructura": head_source["estructura"]})
        publicacion.append(
            {
                "id": source_id,
                "cambio": "alta",
                "publicacion": head_source["publicacion"]["fecha"],
                "vigencia": head_source["vigencia"]["fecha"],
                "evidencia": head_source["publicacion"]["evidencia"],
            }
        )
        preceptos.extend(
            {
                "id": source_id,
                "precepto": precept["key"],
                "label": precept["label"],
                "cambio": "alta",
                "clasificaciones": ["publicacion"],
            }
            for precept in head_source.get("preceptos", [])
        )

    for source_id in removed:
        fuentes.append({"id": source_id, "cambio": "baja", "estructura": base_sources[source_id]["estructura"]})

    for source_id in common:
        base_source = base_sources[source_id]
        head_source = head_sources[source_id]
        changes = [
            fieldname
            for fieldname in ("sha256", "bytes", "commit", "estructura", "local_path", "tax_year")
            if base_source.get(fieldname) != head_source.get(fieldname)
        ]
        if changes:
            fuentes.append({"id": source_id, "cambio": "modificacion", "campos": changes})

        # Publicación y vigencia: dos listas separadas, cada fila con su evidencia.
        for concept, bucket in (("publicacion", publicacion), ("vigencia", vigencia)):
            before = base_source.get(concept, {})
            after = head_source.get(concept, {})
            for fieldname in sorted(set(before) | set(after)):
                if fieldname in ("evidencia", "entry_into_force_evidencia", "retrieved_at"):
                    continue
                if before.get(fieldname) != after.get(fieldname):
                    bucket.append(
                        {
                            "id": source_id,
                            "cambio": "modificacion",
                            "campo": f"{concept}.{fieldname}",
                            "antes": before.get(fieldname),
                            "despues": after.get(fieldname),
                            "evidencia": FIELD_EVIDENCE.get(
                                f"{concept}.{fieldname}", after.get("evidencia") or before.get("evidencia")
                            ),
                        }
                    )

        for fieldname in ("use_for", "snapshot_of", "historical_of", "source_kind"):
            if base_source.get(fieldname) != head_source.get(fieldname):
                vigencia.append(
                    {
                        "id": source_id,
                        "cambio": "modificacion",
                        "campo": f"manifest.{fieldname}",
                        "antes": base_source.get(fieldname),
                        "despues": head_source.get(fieldname),
                        "evidencia": "MANIFEST",
                    }
                )

        before_notes = _notes_signature(base_source.get("notas", []))
        after_notes = _notes_signature(head_source.get("notas", []))
        for text in sorted(set(after_notes) - set(before_notes)):
            efectos.append(_effect_row(source_id, after_notes[text], "alta"))
        for text in sorted(set(before_notes) - set(after_notes)):
            efectos.append(_effect_row(source_id, before_notes[text], "baja"))

        before_precepts = _precept_map(base_source)
        after_precepts = _precept_map(head_source)
        vigencia_changed = any(item["id"] == source_id for item in vigencia)
        for key in sorted(set(before_precepts) | set(after_precepts)):
            before = before_precepts.get(key)
            after = after_precepts.get(key)
            if before is None and after is not None:
                preceptos.append(
                    {
                        "id": source_id,
                        "precepto": key,
                        "label": after.get("label"),
                        "cambio": "alta",
                        "clasificaciones": ["publicacion"],
                    }
                )
            elif after is None and before is not None:
                preceptos.append(
                    {
                        "id": source_id,
                        "precepto": key,
                        "label": before.get("label"),
                        "cambio": "baja",
                        "clasificaciones": ["publicacion"],
                    }
                )
            elif before is not None and after is not None and before.get("sha256") != after.get("sha256"):
                dated = [
                    entry
                    for entry in efectos
                    if entry["id"] == source_id and entry.get("precepto") == key and entry.get("fecha")
                ]
                undated = [
                    entry
                    for entry in efectos
                    if entry["id"] == source_id and entry.get("precepto") == key and not entry.get("fecha")
                ]
                labels = ["publicacion"]
                if dated:
                    labels.append("efectos")
                if vigencia_changed:
                    labels.append("vigencia")
                preceptos.append(
                    {
                        "id": source_id,
                        "precepto": key,
                        "label": after.get("label"),
                        "cambio": "modificacion",
                        "lineas_antes": before.get("end_line", 0) - before.get("line", 0),
                        "lineas_despues": after.get("end_line", 0) - after.get("line", 0),
                        "clasificaciones": [label for label in CLASIFICATION_ORDER if label in labels],
                        "efectos_con_fecha": sorted({entry["fecha"] for entry in dated if entry.get("fecha")}),
                        "notas_sin_fecha": sorted({entry["nota"] for entry in undated}),
                    }
                )

    impacto = _impact_rows(base, head, preceptos)
    unresolved_head = head.get("graph", {}).get("unresolved", [])
    unresolved_base = base.get("graph", {}).get("unresolved", [])
    base_keys = {
        (entry.get("origen"), entry.get("linea"), entry.get("cita"), entry.get("motivo"))
        for entry in unresolved_base
    }

    return {
        "schema": SCHEMA,
        "base": {"label": base.get("label"), "created_at": base.get("created_at")},
        "head": {"label": head.get("label"), "created_at": head.get("created_at")},
        "resumen": {
            "fuentes_altas": len(added),
            "fuentes_bajas": len(removed),
            "fuentes_modificadas": len([item for item in fuentes if item["cambio"] == "modificacion"]),
            "preceptos_modificados": len([item for item in preceptos if item["cambio"] == "modificacion"]),
            "preceptos_altos": len([item for item in preceptos if item["cambio"] == "alta"]),
            "preceptos_bajas": len([item for item in preceptos if item["cambio"] == "baja"]),
            "notas_de_efectos": len(efectos),
            "vinculos_de_impacto": sum(len(row["vinculos"]) for row in impacto),
            "vinculos_no_resueltos": len(unresolved_head),
            "vinculos_no_resueltos_nuevos": len(
                [
                    entry
                    for entry in unresolved_head
                    if (entry.get("origen"), entry.get("linea"), entry.get("cita"), entry.get("motivo"))
                    not in base_keys
                ]
            ),
        },
        "fuentes": fuentes,
        "publicacion": publicacion,
        "vigencia": vigencia,
        "efectos": efectos,
        "preceptos": preceptos,
        "impacto": impacto,
        "vinculos_no_resueltos": {
            "total": len(unresolved_head),
            "por_motivo": _count_by_motive(unresolved_head),
            "entradas": unresolved_head,
        },
        "grafo": _count_edges_by_kind(head.get("graph", {}).get("edges", [])),
    }


def _effect_row(source_id: str, note: dict[str, Any], change: str) -> dict[str, Any]:
    return {
        "id": source_id,
        "cambio": change,
        "precepto": note.get("precepto"),
        "nota": note.get("texto"),
        "fecha": note.get("fecha"),
        "evidencia": note.get("evidencia"),
        "clase": note.get("clase"),
        "linea": note.get("line"),
    }


def _related_articles(article_id: str, use_for_index: dict[str, Any]) -> list[str]:
    """Artículos equivalentes al cambiado según `use_for` (principal ↔ instantánea).

    El grafo resuelve una cita al fichero donde vive la redacción vigente (`use_for`), así que el
    precepto que cambia en el fichero principal aparece enlazado bajo la instantánea. Sin esta
    traducción el informe diría que una reforma del art. 24 no toca ningún módulo, que es falso.
    """
    related = [article_id]
    if "#" not in article_id:
        return related
    mapping = use_for_index.get("preceptos", {}).get(article_id)
    if mapping:
        related.append(f"{mapping['instantanea']}#{article_id.split('#', 1)[1]}")
    for spec_id, payload in use_for_index.get("preceptos", {}).items():
        if spec_id == article_id:
            continue
        if f"{payload['instantanea']}#{spec_id.split('#', 1)[1]}" == article_id:
            related.append(spec_id)
    return related


def _impact_rows(
    base: dict[str, Any], head: dict[str, Any], preceptos: Sequence[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Para cada precepto cambiado, reglas/tests/ADR que lo citan en el grafo (impacto posible)."""
    base_edges = base.get("graph", {}).get("edges", [])
    head_edges = head.get("graph", {}).get("edges", [])
    base_use_for = base.get("use_for", {})
    rows: list[dict[str, Any]] = []
    for change in preceptos:
        article_id = f"{change['id']}#{change['precepto']}"
        related = _related_articles(article_id, base_use_for)
        links: list[dict[str, Any]] = []
        for edge in base_edges:
            if edge["from"] in related and edge["kind"] == "cita":
                links.append({"nodo": edge["to"], "evidencia": edge["evidence"], "modo": edge["modo"]})
            elif edge["to"] in related and edge["kind"] == "documenta":
                links.append({"nodo": edge["from"], "evidencia": edge["evidence"], "modo": edge["modo"]})
        linked_nodes = {link["nodo"] for link in links}
        new_links: list[dict[str, Any]] = []
        for edge in head_edges:
            if edge["from"] in related and edge["kind"] == "cita" and edge["to"] not in linked_nodes:
                new_links.append({"nodo": edge["to"], "evidencia": edge["evidence"], "modo": edge["modo"]})
            elif edge["to"] in related and edge["kind"] == "documenta" and edge["from"] not in linked_nodes:
                new_links.append({"nodo": edge["from"], "evidencia": edge["evidence"], "modo": edge["modo"]})
        tests = sorted(
            {
                edge["from"]
                for edge in head_edges
                if edge["kind"] == "cubre" and edge["to"] in linked_nodes | {link["nodo"] for link in new_links}
            }
        )
        if links or new_links or tests:
            rows.append(
                {
                    "articulo": article_id,
                    "articulos_equivalentes": related,
                    "precepto": change.get("label"),
                    "cambio": change["cambio"],
                    "clasificaciones": change.get("clasificaciones", []),
                    "vinculos": links,
                    "vinculos_nuevos": new_links,
                    "tests": tests,
                }
            )
    return rows


def _count_by_motive(unresolved: Sequence[dict[str, Any]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for entry in unresolved:
        motive = entry.get("motivo", "desconocido")
        counts[motive] = counts.get(motive, 0) + 1
    return dict(sorted(counts.items()))


def _count_edges_by_kind(edges: Sequence[dict[str, Any]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for edge in edges:
        counts[edge["kind"]] = counts.get(edge["kind"], 0) + 1
    return dict(sorted(counts.items()))


# ----------------------------------------------------------------- informe


def _fmt(value: Any) -> str:
    if value is None or value == "":
        return "—"
    if isinstance(value, bool):
        return "sí" if value else "no"
    if isinstance(value, (list, tuple)):
        return ", ".join(_fmt(item) for item in value) if value else "—"
    return str(value)


def format_report_markdown(report: dict[str, Any], *, max_unresolved: int = 5) -> str:
    """Informe legible del diff: publicación, vigencia, efectos, impacto y no resueltos."""
    lines: list[str] = []
    base_label = report["base"]["label"] or "(sin etiqueta)"
    head_label = report["head"]["label"] or "(sin etiqueta)"
    lines.append(f"# Informe de impacto normativo — `{base_label}` → `{head_label}`")
    lines.append("")
    lines.append(
        "Tres conceptos separados: **publicación** (qué texto se publicó y cambió), **vigencia** "
        "(qué evidencia de fecha de entrada en vigor cambió) y **efectos** (qué notas fechadas del "
        "texto cambiaron). Ninguna fecha se ha deducido: cada fila dice de dónde sale."
    )
    lines.append("")

    resumen = report["resumen"]
    lines.append(
        "| Fuentes altas | Fuentes bajas | Fuentes modificadas | Preceptos modificados | Notas de efectos "
        "| Vínculos de impacto | Vínculos no resueltos |\n"
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
    )
    lines.append(
        f"| {resumen['fuentes_altas']} | {resumen['fuentes_bajas']} | {resumen['fuentes_modificadas']} "
        f"| {resumen['preceptos_modificados']} | {resumen['notas_de_efectos']} | {resumen['vinculos_de_impacto']} "
        f"| {resumen['vinculos_no_resueltos']} |"
    )
    lines.append("")

    lines.append("## 1. Publicación")
    lines.append("")
    altas = [item for item in report["publicacion"] if "publicacion" in item]
    cambios = [item for item in report["publicacion"] if "campo" in item]
    if altas:
        lines.append("| Norma | Cambio | `publication_date` | `source_effective_date` | Evidencia |")
        lines.append("| :--- | :--- | :--- | :--- | :--- |")
        for item in altas:
            lines.append(
                f"| `{item['id']}` | alta | {_fmt(item['publicacion'])} | {_fmt(item['vigencia'])} "
                f"| `{_fmt(item['evidencia'])}` |"
            )
        lines.append("")
    if cambios:
        lines.append("| Norma | Campo | Antes | Después | Evidencia |")
        lines.append("| :--- | :--- | :--- | :--- | :--- |")
        for item in cambios:
            lines.append(
                f"| `{item['id']}` | `{item['campo']}` | {_fmt(item['antes'])} | {_fmt(item['despues'])} "
                f"| `{_fmt(item['evidencia'])}` |"
            )
        lines.append("")
    if not altas and not cambios:
        lines.append("Sin cambios de publicación.")
        lines.append("")
    if report["fuentes"]:
        lines.append("| Norma | Cambio | Campos |")
        lines.append("| :--- | :--- | :--- |")
        for item in report["fuentes"]:
            lines.append(f"| `{item['id']}` | {item['cambio']} | {_fmt(item.get('campos'))} |")
        lines.append("")

    lines.append("## 2. Vigencia")
    lines.append("")
    if report["vigencia"]:
        lines.append("| Norma | Campo | Antes | Después | Evidencia |")
        lines.append("| :--- | :--- | :--- | :--- | :--- |")
        for item in report["vigencia"]:
            lines.append(
                f"| `{item['id']}` | `{item['campo']}` | {_fmt(item['antes'])} | {_fmt(item['despues'])} "
                f"| `{_fmt(item['evidencia'])}` |"
            )
    else:
        lines.append("Sin cambios de vigencia. Ninguna fecha de vigencia se ha inferido.")
    lines.append("")

    lines.append("## 3. Efectos")
    lines.append("")
    if report["efectos"]:
        lines.append("| Norma | Precepto | Cambio | Fecha de la nota | Evidencia | Nota |")
        lines.append("| :--- | :--- | :--- | :--- | :--- | :--- |")
        for item in report["efectos"]:
            note = item["nota"].replace("|", "\\|")
            if len(note) > 150:
                note = note[:147] + "…"
            lines.append(
                f"| `{item['id']}` | `{_fmt(item['precepto'])}` | {item['cambio']} | {_fmt(item['fecha'])} "
                f"| `{item['evidencia']}` | {note} |"
            )
    else:
        lines.append("Sin notas de efectos nuevas ni retiradas.")
    lines.append("")

    lines.append("## 4. Impacto posible en el modelo (artículo → regla/test/ADR)")
    lines.append("")
    lines.append(
        "El grafo se construye sobre **citas**, así que estas filas son impacto *posible*: el módulo "
        "invoca el precepto, no necesariamente lo implementa. Cada vínculo lleva su evidencia."
    )
    lines.append("")
    if report["impacto"]:
        lines.append("| Artículo | Cambio | Clasificación | Vínculos | Tests |")
        lines.append("| :--- | :--- | :--- | :--- | :--- |")
        for row in report["impacto"]:
            nodes = ", ".join(f"`{link['nodo']}`" for link in row["vinculos"])
            fresh = ", ".join(f"`{link['nodo']}`" for link in row["vinculos_nuevos"])
            if fresh:
                nodes = f"{nodes} + nuevos: {fresh}" if nodes else f"nuevos: {fresh}"
            tests = ", ".join(f"`{test}`" for test in row["tests"])
            lines.append(
                f"| `{row['articulo']}` | {row['cambio']} | {_fmt(row['clasificaciones'])} | {nodes or '—'} "
                f"| {tests or '—'} |"
            )
    else:
        lines.append("Ningún precepto modificado está vinculado a un módulo, test o ADR.")
    lines.append("")

    lines.append("## 5. Vínculos no resueltos")
    lines.append("")
    unresolved = report["vinculos_no_resueltos"]
    if unresolved["total"]:
        lines.append("| Motivo | N |")
        lines.append("| :--- | ---: |")
        for motive, count in unresolved["por_motivo"].items():
            lines.append(f"| `{motive}` | {count} |")
        lines.append("")
        lines.append("Ejemplos (el JSON del informe lleva la lista completa):")
        lines.append("")
        shown = 0
        for motive in unresolved["por_motivo"]:
            for entry in [item for item in unresolved["entradas"] if item.get("motivo") == motive][:max_unresolved]:
                if shown >= max_unresolved * 3:
                    break
                shown += 1
                detail = f" — {entry['detalle']}" if entry.get("detalle") else ""
                lines.append(f"- `{motive}` en `{entry['origen']}:{entry['linea']}`: «{entry['cita']}»{detail}")
        lines.append("")
    else:
        lines.append("Ninguno: todas las citas del grafo se atribuyen a una fuente fijada.")
        lines.append("")

    lines.append("## 6. Grafo")
    lines.append("")
    lines.append(f"Aristas por tipo en la instantánea head: {_fmt(report['grafo'])}.")
    lines.append("")
    return "\n".join(lines)


# -------------------------------------------------------------------- CLI


def _registry_for(root: Path, registry_dir: str | None) -> Registry:
    directory = Path(registry_dir) if registry_dir else root / DEFAULT_REGISTRY_DIRNAME
    return Registry(directory)


def cmd_build(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    registry = _registry_for(root, args.registry_dir)
    path = registry.snapshot_path(args.label)
    if path.exists() and not args.force:
        print(f"normative_impact: la instantánea `{args.label}` ya existe en {path}; usa --force", file=sys.stderr)
        return 2
    snapshot = build_snapshot(root, args.label, registry)
    write_json(path, snapshot)
    registry.save_cache()
    if args.json:
        print(
            json.dumps(
                {
                    "label": snapshot["label"],
                    "snapshot": str(path),
                    "incremental": snapshot["incremental"],
                    "fuentes": len(snapshot["sources"]),
                    "aristas": len(snapshot["graph"]["edges"]),
                    "vinculos_no_resueltos": len(snapshot["graph"]["unresolved"]),
                    "avisos": sum(len(source["avisos"]) for source in snapshot["sources"].values()),
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        incremental = snapshot["incremental"]
        print(f"instantánea `{snapshot['label']}` → {path}")
        print(
            f"  fuentes: {len(snapshot['sources'])} "
            f"(extraídas {incremental['fuentes_extraidas']}, reutilizadas {incremental['fuentes_reutilizadas']})"
        )
        print(
            f"  src/ y ADR: {len(snapshot['graph']['modules'])} módulos, {len(snapshot['graph']['tests'])} tests, "
            f"{len(snapshot['graph']['adrs'])} ADR (analizados {incremental['ficheros_analizados']}, "
            f"reutilizados {incremental['ficheros_reutilizados']})"
        )
        print(
            f"  grafo: {len(snapshot['graph']['edges'])} aristas; "
            f"vínculos no resueltos: {len(snapshot['graph']['unresolved'])}"
        )
    return 0


def cmd_diff(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    registry = _registry_for(root, args.registry_dir)
    report = diff_snapshots(registry.load(args.base), registry.load(args.head))
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(format_report_markdown(report))
    if args.fail_on_impact:
        for item in report["preceptos"]:
            if item["cambio"] != "modificacion" or "vigencia" in item["clasificaciones"] or "efectos" in item["clasificaciones"]:
                return 1
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    registry = _registry_for(root, args.registry_dir)
    labels = registry.labels()
    if args.json:
        print(json.dumps({"registry_dir": str(registry.directory), "labels": labels}, ensure_ascii=False, indent=2))
        return 0
    if not labels:
        print(f"normative_impact: no hay instantáneas en {registry.directory}")
        return 0
    print(registry.directory)
    for label in labels:
        payload = registry.load(label)
        print(f"  {label}  ({len(payload.get('sources', {}))} fuentes, {payload.get('created_at')})")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    registry = _registry_for(root, args.registry_dir)
    snapshot = registry.load(args.snapshot)
    edges = snapshot.get("graph", {}).get("edges", [])
    if args.article:
        wanted = args.article
        rows = [edge for edge in edges if edge["from"] == wanted or edge["to"] == wanted]
        if args.json:
            print(json.dumps({"article": wanted, "vinculos": rows}, ensure_ascii=False, indent=2))
            return 0 if rows else 1
        if not rows:
            print(f"normative_impact: `{wanted}` no aparece en el grafo de `{args.snapshot}`", file=sys.stderr)
            return 1
        print(f"{wanted} — {len(rows)} vínculos en `{args.snapshot}`")
        for edge in rows:
            direction = "→" if edge["from"] == wanted else "←"
            other = edge["to"] if edge["from"] == wanted else edge["from"]
            print(
                f"  {direction} [{edge['kind']}] {other} "
                f"({edge['confidence']}, {edge['evidence']['file']}:{edge['evidence']['line']}, ×{edge['count']})"
            )
        return 0
    payload = {
        "label": snapshot.get("label"),
        "created_at": snapshot.get("created_at"),
        "sources": len(snapshot.get("sources", {})),
        "modules": len(snapshot.get("graph", {}).get("modules", {})),
        "tests": len(snapshot.get("graph", {}).get("tests", {})),
        "adrs": len(snapshot.get("graph", {}).get("adrs", {})),
        "aristas_por_tipo": _count_edges_by_kind(edges),
        "vinculos_no_resueltos": _count_by_motive(snapshot.get("graph", {}).get("unresolved", [])),
        "incremental": snapshot.get("incremental", {}),
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"instantánea `{payload['label']}` ({payload['created_at']})")
        print(f"  fuentes: {payload['sources']}")
        print(f"  grafo: {payload['modules']} módulos, {payload['tests']} tests, {payload['adrs']} ADR")
        print(f"  aristas: {_fmt(payload['aristas_por_tipo'])}")
        print(f"  no resueltos: {_fmt(payload['vinculos_no_resueltos'])}")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    """Comprueba que las fuentes siguen dando la huella registrada (deriva del corpus fijado)."""
    root = Path(args.root).resolve()
    registry = _registry_for(root, args.registry_dir)
    snapshot = registry.load(args.snapshot)
    drift: list[dict[str, Any]] = []
    for source in snapshot.get("sources", {}).values():
        path = root / source["local_path"]
        if not path.exists():
            drift.append({"id": source["id"], "motivo": "fichero_ausente", "local_path": source["local_path"]})
            continue
        digest = sha256_bytes(path.read_bytes())
        if digest != source["sha256"]:
            drift.append(
                {"id": source["id"], "motivo": "huella_distinta", "registrada": source["sha256"], "actual": digest}
            )
    if args.json:
        print(json.dumps({"snapshot": snapshot.get("label"), "deriva": drift}, ensure_ascii=False, indent=2))
    elif not drift:
        print(f"sin deriva: las {len(snapshot.get('sources', {}))} fuentes de `{snapshot.get('label')}` coinciden")
    else:
        print(f"deriva en {len(drift)} fuentes de `{snapshot.get('label')}`:")
        for item in drift:
            print(f"  {item['id']}: {item['motivo']}")
    return 0 if not drift else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="normative_impact.py",
        description=(
            "Registro normativo versionado (sources/MANIFEST.json), grafo artículo→regla/test/ADR "
            "y diff de impacto entre instantáneas. No edita fuentes ni src."
        ),
    )
    parser.add_argument("--root", default=str(ROOT), help="raíz del repo (por defecto, la de este script)")
    parser.add_argument(
        "--registry-dir", default=None, help="directorio del registro (por defecto _target/normative_registry)"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    build = sub.add_parser("build", help="construye o refresca una instantánea del registro")
    build.add_argument("--label", required=True, help="etiqueta de la instantánea (por ejemplo 2026-12-14)")
    build.add_argument("--force", action="store_true", help="sobrescribe la instantánea si ya existe")
    build.add_argument("--json", action="store_true")
    build.set_defaults(func=cmd_build)

    diff = sub.add_parser("diff", help="informe de impacto entre dos instantáneas")
    diff.add_argument("--base", required=True, help="etiqueta o ruta de la instantánea base")
    diff.add_argument("--head", required=True, help="etiqueta o ruta de la instantánea head")
    diff.add_argument("--format", choices=("markdown", "json"), default="markdown")
    diff.add_argument("--fail-on-impact", action="store_true", help="sale con 1 si hay impacto de vigencia o efectos")
    diff.set_defaults(func=cmd_diff)

    listing = sub.add_parser("list", help="lista las instantáneas del registro")
    listing.add_argument("--json", action="store_true")
    listing.set_defaults(func=cmd_list)

    show = sub.add_parser("show", help="resumen de una instantánea o el grafo de un artículo")
    show.add_argument("--snapshot", required=True)
    show.add_argument("--article", default=None, help="identificador `NORMA#art-24`")
    show.add_argument("--json", action="store_true")
    show.set_defaults(func=cmd_show)

    verify = sub.add_parser("verify", help="comprueba que las fuentes siguen coincidiendo con sus huellas")
    verify.add_argument("--snapshot", required=True)
    verify.add_argument("--json", action="store_true")
    verify.set_defaults(func=cmd_verify)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
