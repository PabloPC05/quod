#!/usr/bin/env python3
"""Inventario normativo por artículo y apartado y backlog del Planner (línea Legalize, LG19).

Qué hace
--------
Lee, sin red y sin escribir nada, las fuentes fijadas en `sources/MANIFEST.json`, los módulos
`.catala_en.md` de `src/`, la matriz `docs/COVERAGE.md` y los fragmentos de backlog de
`docs/wave*_backlog/` (más las fusiones de la raíz de `docs/`), y construye:

1. un **inventario por precepto y apartado**: cada artículo (`art-24`) y cada disposición
   (`da-61`, `dt-9`, `dd-2`, `df-1`) de cada norma fijada, con el estado de cada uno de sus
   apartados frente a los módulos que lo citan;
2. una **clasificación** de cada precepto por los ejes que el Planner necesita ver antes de
   congelar una spec: excepciones, transitorias, remisiones, procedimientos, definiciones,
   ambigüedades y exclusiones justificadas;
3. una lista de **tickets de Planner deduplicados**, con evidencia (`fichero:línea`), prioridad
   y dependencias.

La regla que gobierna el script es una sola: **no se da por formalizado lo meramente citado.**
Copiar el texto legal de un artículo a un módulo, mencionarlo en la prosa del fichero, listarlo
en `## Alcance del módulo`, en una tabla o en `docs/COVERAGE.md`, o citarlo en un test, no es
formalizarlo. Un precepto (o un apartado) solo cuenta como formalizado cuando aparece en el
comentario de un `scope` **implementado**: en el cuerpo de su bloque `catala` (junto a una
`definition`, `label`, `exception` o `output`) o en la docstring de su `declaration scope` /
`scope`. Todo lo demás es cita, y se etiqueta como tal con su `fichero:línea`.

Estados del inventario (campo `status` de cada precepto)
-------------------------------------------------------
| Estado | Significado | ¿Genera ticket? |
| :--- | :--- | :--- |
| `formalizado` | Todos los apartados computables tienen evidencia de formalización. | No |
| `formalizado_parcial` | Algunos apartados la tienen y otros no. | Sí, por los que faltan |
| `declarado_sin_formalizar` | Se declara en `## Alcance`, prosa, tabla o metadatos de un `scope` sin implementación, pero no hay evidencia de formalización. | Sí |
| `cita_sin_formalizar` | Solo aparece en texto legal copiado, en prosa no declarativa o en tests. | Sí |
| `planificado` | Sin formalizar, pero ya hay un ticket de una oleada que lo declara en `articles`. | No (deduplicado) |
| `exclusion_justificada` | El propio repo lo excluye con motivo: `no_computacional` en `COVERAGE`, o una frase de exclusión en el párrafo que lo cita. | No |
| `sin_citar` | La norma lo tiene y ningún fichero del repo lo menciona. | Solo con `--include-uncited` |

Ejes de clasificación (`gaps` de cada precepto)
-----------------------------------------------
`excepcion` (salvo, excepto, no obstante…), `transitoria` (es una DT o remite a una),
`remision` (cita otro precepto, propio o de otra norma fijada), `procedimiento` (plazos,
solicitudes, notificaciones, requerimientos), `definicion` («se entiende por», «tendrá la
consideración de», «a los efectos de…»), `ambiguedad` («en su caso», «reglamentariamente»,
«podrá», «cuando proceda», «a juicio de»…) y `exclusion_justificada` (frase de exclusión en el
párrafo). Una ambigüedad nunca crea un ticket por sí sola: sube `review_required` del ticket que
ya existe y deja la evidencia en el inventario.

Cómo se atribuye una cita a una norma
-------------------------------------
1. Si en la misma frase hay un alias fijado (`LIRPF`, `RIRPF`, `LIS`, `LIVA`, `LGT`, `LSC`,
   `CC`, `LGSS`, `Ley 35/2006`, `Decreto Legislativo 1/2011`…), gana el alias más próximo a la
   cita (`confianza: "alias"`).
2. Si el alias es una norma **no fijada** (`Ley 29/1994`, `Real Decreto-ley 7/2019`), la cita
   **no** se atribuye a la norma del módulo: va a las remisiones no resueltas con su motivo.
3. Si no hay alias, manda el ámbito del módulo (`confianza: "ambito_del_modulo"`): `src/lirpf/`
   es LIRPF, `src/ccaa/2026/<ccaa>/` es la norma de esa comunidad, etc.
4. Si nada de lo anterior decide (`src/core/`, tests ambiguos), la cita queda sin atribuir y se
   cuenta; nunca se elige «la norma más probable».

Tickets
-------
Clave de deduplicación: `(id de la norma, id del precepto)`. Dos módulos que citan el mismo
artículo producen **un** ticket con la evidencia de los dos, no dos. Un precepto ya declarado
por un ticket de una oleada existente tampoco produce ticket nuevo: queda `planificado`.

Campos del ticket (`payload.ticket` del evento): `id`, `ticket_type`, `status`, `priority`
(`alta`/`media`/`baja`), `priority_score`, `priority_reasons`, `depends_on` (ids de tickets),
`remisiones` (con su resolución), `apartados` (inventario apartado a apartado), `modules`,
`gaps`, `evidence`, `review_required`, `norm` y `precepto`. La documentación de uso está en
`docs/lg_backlog.md`.

Contrato común de la línea Legalize
-----------------------------------
```python
def run(root: pathlib.Path, events: list[dict]) -> list[dict]
```
`run` es puro y offline: no escribe, no descarga y no ejecuta Catala. Devuelve eventos con
`kind` (`"backlog"`, el nombre del módulo sin `lg_`), `boe_id`, `article`, `tax_year`,
`source_commit`, `evidence`, `review_required` y `payload`. Los datos que faltan van a `null`.
Los eventos de entrada de otros módulos `lg_*` se consumen como evidencia adicional del precepto
que declaran (`boe_id` + `article`) y se resumen en `inventory["incoming_events"]`.

CLI
---
```bash
python3 scripts/lg_backlog.py run       --root . --pretty
python3 scripts/lg_backlog.py inventory --root . --pretty
python3 scripts/lg_backlog.py tickets   --root . --pretty
python3 scripts/lg_backlog.py run --root . --events otros_eventos.json --fail-on-review
```

Códigos de salida: `0` correcto; `1` con `--fail-on-review` si algún evento pide revisión, o
con `--fail-on-gaps` si hay tickets; `2` error de uso o fichero de eventos ilegible.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Iterator, Sequence

SCHEMA = "quod.lg.backlog/1"
TICKET_SCHEMA = "quod.lg.backlog.ticket/1"
EVENT_KIND = "backlog"
MANIFEST_REL = Path("sources") / "MANIFEST.json"
COVERAGE_REL = Path("docs") / "COVERAGE.md"
SRC_REL = Path("src")
DOCS_REL = Path("docs")
MODULE_SUFFIX = ".catala_en.md"

# Estados del inventario.
STATUS_FORMALIZED = "formalizado"
STATUS_PARTIAL = "formalizado_parcial"
STATUS_DECLARED = "declarado_sin_formalizar"
STATUS_CITED = "cita_sin_formalizar"
STATUS_PLANNED = "planificado"
STATUS_EXCLUDED = "exclusion_justificada"
STATUS_UNCITED = "sin_citar"

TICKET_STATUSES = (STATUS_CITED, STATUS_DECLARED, STATUS_PARTIAL)

# Ejes de clasificación.
GAP_EXCEPTION = "excepcion"
GAP_TRANSITIONAL = "transitoria"
GAP_CROSS_REFERENCE = "remision"
GAP_PROCEDURE = "procedimiento"
GAP_DEFINITION = "definicion"
GAP_AMBIGUITY = "ambiguedad"
GAP_EXCLUSION = "exclusion_justificada"

GAP_ORDER = (
    GAP_EXCEPTION,
    GAP_TRANSITIONAL,
    GAP_CROSS_REFERENCE,
    GAP_PROCEDURE,
    GAP_DEFINITION,
    GAP_AMBIGUITY,
    GAP_EXCLUSION,
)

# Zonas de una mención dentro de un módulo. Solo las tres primeras formalizan, y solo si el
# `scope` al que pertenecen tiene implementación.
ZONE_BODY = "cuerpo_scope"
ZONE_DOCSTRING = "docstring_scope"
ZONE_METADATA = "metadatos_scope"
ZONE_DECLARATION = "alcance"
ZONE_PROSE = "prosa"
ZONE_TABLE = "tabla"
ZONE_LEGAL_TEXT = "texto_legal"
ZONE_COMMENT = "comentario_modulo"
ZONE_TEST = "test"

FORMALIZING_ZONES = (ZONE_BODY, ZONE_DOCSTRING, ZONE_METADATA)

_PRECEPT_KINDS = {
    "adicional": "da",
    "transitoria": "dt",
    "derogatoria": "dd",
    "final": "df",
}

_ACCENT_MAP = str.maketrans(
    "áéíóúàèìòùâêîôûäëïöüçñÁÉÍÓÚÀÈÌÒÙÂÊÎÔÛÄËÏÖÜÇÑ",
    "aeiouaeiouaeiouaeioucnaeiouaeiouaeiouaeioucn",
)


def strip_accents(text: str) -> str:
    """Minúsculas sin acentos y sin espacios sobrantes, para comparar palabras del BOE."""
    return unicodedata.normalize("NFKD", text.translate(_ACCENT_MAP)).lower().strip()


# --------------------------------------------------------------------------------------
# Ordinales de las disposiciones
# --------------------------------------------------------------------------------------

_ORDINAL_WORDS: dict[str, int] = {
    "primera": 1,
    "segunda": 2,
    "tercera": 3,
    "cuarta": 4,
    "quinta": 5,
    "sexta": 6,
    "septima": 7,
    "octava": 8,
    "novena": 9,
    "decima": 10,
    "undecima": 11,
    "duodecima": 12,
    "decimoprimera": 11,
    "decimosegunda": 12,
    "decimotercera": 13,
    "decimocuarta": 14,
    "decimoquinta": 15,
    "decimosexta": 16,
    "decimoseptima": 17,
    "decimoctava": 18,
    "decimonovena": 19,
    "vigesima": 20,
    "trigesima": 30,
    "cuadragesima": 40,
    "quincuagesima": 50,
    "sexagesima": 60,
    "septuagesima": 70,
    "octogesima": 80,
    "nonagesima": 90,
    "centesima": 100,
    "ducentesima": 200,
    "tricentesima": 300,
    "cuadringentesima": 400,
    "quingentesima": 500,
}

_ORDINAL_UNIQUE = {"unica", "unico"}


def parse_ordinal(words: str) -> int | str | None:
    """Número de un ordinal escrito («sexagésima primera» → 61, «única» → `"unica"`).

    Devuelve `None` si la forma no está en la tabla: un ordinal no interpretable nunca se
    adivina. Los ordinales compuestos del BOE son aditivos («centésima décima cuarta» = 114).
    """
    tokens = [strip_accents(token).strip(".,;:()[]") for token in words.split()]
    tokens = [token for token in tokens if token and token != "sic"]
    if not tokens:
        return None
    if len(tokens) == 1 and tokens[0] in _ORDINAL_UNIQUE:
        return "unica"
    total = 0
    for token in tokens:
        if token in _ORDINAL_UNIQUE:
            return None
        value = _ORDINAL_WORDS.get(token)
        if value is None:
            return None
        total += value
    return total or None


def ordinal_slug(value: int | str) -> str:
    """Sufijo estable de una disposición: `61`, `unica`."""
    return str(value)


# --------------------------------------------------------------------------------------
# Modelo de datos
# --------------------------------------------------------------------------------------


@dataclass
class Norm:
    """Una entrada de `sources/MANIFEST.json`."""

    id: str
    boe_id: str | None
    tax_year: int | None
    commit: str | None
    sha256: str | None
    local_path: str | None
    title: str | None = None
    snapshot_of: str | None = None
    historical_of: str | None = None
    use_for: tuple[str, ...] = ()
    alias: str = ""

    @property
    def role(self) -> str:
        if self.snapshot_of:
            return "snapshot"
        if self.historical_of:
            return "historical"
        return "base"

    @property
    def path(self) -> Path | None:
        return Path(self.local_path) if self.local_path else None


@dataclass
class Precepto:
    """Un artículo o disposición de una norma fijada, con sus apartados."""

    norm_id: str
    kind: str  # "art" | "da" | "dt" | "dd" | "df"
    number: str  # "24", "61", "unica", "3-bis"
    title: str
    text: str
    apartados: tuple[str, ...]
    line_start: int
    line_end: int

    @property
    def id(self) -> str:
        return f"{self.kind}-{self.number}"


@dataclass
class Ref:
    """Una cita a un precepto dentro de un texto."""

    kind: str
    number: str
    apartados: tuple[str, ...] = ()
    position: int = 0

    @property
    def id(self) -> str:
        return f"{self.kind}-{self.number}"


@dataclass
class Mention:
    """Una mención de un precepto dentro de un fichero del repo."""

    path: str
    line: int
    zone: str
    module: str | None
    scope: str | None
    scope_implemented: bool
    text: str
    ref: Ref
    exclusion: str | None = None
    norm_id: str | None = None
    confidence: str | None = None
    context: str = ""
    context_offset: int = 0


@dataclass
class CoverageRow:
    """Una fila de la tabla principal de `docs/COVERAGE.md`."""

    line: int
    norm_id: str | None
    norm_label: str
    refs: list[Ref]
    module: str | None
    status: str
    notes: str


@dataclass
class Bounded:
    """Un ticket de backlog existente que declara preceptos."""

    path: str
    ticket_id: str
    norm_id: str | None
    refs: list[Ref]


@dataclass
class IncomingEvent:
    """Resumen de un evento recibido de otro módulo `lg_*`."""

    kind: str
    boe_id: str | None
    article: str | None
    tax_year: int | None
    review_required: bool
    evidence: list[str] = field(default_factory=list)
    gaps: list[str] = field(default_factory=list)
    exclusion: str | None = None


@dataclass
class ScopeInfo:
    """Un `scope` de un módulo: si tiene implementación y si declara outputs."""

    name: str
    has_output: bool = False
    implemented: bool = False
    line: int = 0


@dataclass
class ModuleInfo:
    """Un módulo (o test) de `src/` y sus menciones."""

    path: str
    module: str | None
    using: list[str]
    scopes: dict[str, ScopeInfo]
    mentions: list[Mention]
    is_test: bool
    area: str


# --------------------------------------------------------------------------------------
# Manifest y alias de norma
# --------------------------------------------------------------------------------------

_ID_PREFIX_RE = re.compile(r"^(?P<prefix>[A-Z]+(?:_[A-Z]+)*?)(?:_\d|$)")
_TITLE_NUMBER_RE = re.compile(
    r"\b(?P<kind>Ley|Real Decreto Legislativo|Real Decreto-ley|Real Decreto|Decreto Legislativo|Decreto)"
    r"\s+(?P<num>\d{1,4})/(?P<year>\d{4})",
    re.I,
)
_ALIAS_OVERRIDES = {
    "CODIGO_CIVIL": "CC",
    "LEY_49_2002_MECENAZGO": "MECENAZGO",
    "RDL_1_2002_PLANES_PENSIONES": "PLANES_PENSIONES",
    "ORDEN_HFP_792_2023_DIETAS": "DIETAS",
    "ORDEN_HFP_793_2023_VEHICULO": "VEHICULO",
    "LEY_31_2022_IPREM": "IPREM",
    "LEY_22_2009_FINANCIACION_CCAA": "FINANCIACION_CCAA",
    "RDL_13_2022_COTIZACION_AUTONOMOS": "COTIZACION_AUTONOMOS",
    "LETA_20_2007": "LETA",
    "LEY_16_1985_PATRIMONIO_HISTORICO": "PATRIMONIO_HISTORICO",
}


def norm_alias(norm_id: str) -> str:
    """Alias corto y estable de una norma: `LIRPF_35_2006_PRE2027_A` → `LIRPF`."""
    base = re.sub(r"_(?:PRE\d{4}|PRE2027)_[A-Z]$", "", norm_id)
    if base in _ALIAS_OVERRIDES:
        return _ALIAS_OVERRIDES[base]
    if base.startswith("CCAA_"):
        return base[len("CCAA_") :]
    if base.startswith(("LEY_", "REAL_", "ORDEN_", "RDL_", "DECRETO_")):
        # Un alias como `LEY` casaría con cualquier «ley» del texto: se usa el id completo, que
        # no se compila como alias de texto y resuelve por el título oficial (`Ley 7/2020`).
        return base
    for prefix in ("LIRPF", "RIRPF", "LIVA", "LIS", "LGT", "LSC", "LGSS", "ITSGF", "LETA"):
        if base == prefix or base.startswith(prefix + "_"):
            return prefix
    match = _ID_PREFIX_RE.match(base)
    if match:
        return match.group("prefix")
    return base


def _manifest_title_aliases(title: str | None) -> list[str]:
    """Alias deducidos del título oficial («Ley 35/2006» → `LEY_35_2006`)."""
    if not title:
        return []
    aliases: list[str] = []
    for match in _TITLE_NUMBER_RE.finditer(title):
        kind = strip_accents(match.group("kind")).replace(" ", "_").replace("-", "_").upper()
        aliases.append(f"{kind}_{match.group('num')}_{match.group('year')}")
    return aliases


_FRONTMATTER_TITLE_RE = re.compile(r"^title:\s*\"?(?P<title>[^\"\n]+)\"?\s*$", re.M)


def _source_title(root: Path, local_path: str | None) -> str | None:
    """Título oficial leído de la fuente fijada cuando el `MANIFEST` no lo trae.

    Del frontmatter (`title:`) o de la primera cabecera `# `. Sirve para deducir alias como
    `Ley 35/2006`; un fichero ilegible deja el título en `None` en vez de inventarlo.
    """
    if not local_path:
        return None
    path = root / local_path
    if not path.is_file():
        return None
    try:
        with path.open(encoding="utf-8") as stream:
            head = stream.read(8192)
    except OSError:
        return None
    match = _FRONTMATTER_TITLE_RE.search(head)
    if match:
        return match.group("title").strip()
    for line in head.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return None


def load_manifest(root: Path) -> list[Norm]:
    """Entradas de `sources/MANIFEST.json`; lista vacía si no hay manifest."""
    path = root / MANIFEST_REL
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    norms: list[Norm] = []
    for entry in data.get("norms") or []:
        if not isinstance(entry, dict) or not entry.get("id"):
            continue
        tax_year = entry.get("tax_year")
        local_path = entry.get("local_path")
        norms.append(
            Norm(
                id=str(entry["id"]),
                boe_id=entry.get("boe_id"),
                tax_year=int(tax_year) if isinstance(tax_year, int) else None,
                commit=entry.get("commit"),
                sha256=entry.get("sha256"),
                local_path=local_path,
                title=entry.get("title") or _source_title(root, local_path),
                snapshot_of=entry.get("snapshot_of"),
                historical_of=entry.get("historical_of"),
                use_for=tuple(str(item) for item in entry.get("use_for") or []),
                alias=norm_alias(str(entry["id"])),
            )
        )
    return norms


def alias_index(norms: Sequence[Norm], extra: Sequence[tuple[str, str]] = ()) -> dict[str, str]:
    """Alias → id de norma. `extra` son pares (alias, id) de los fragmentos de backlog."""
    index: dict[str, str] = {}
    for norm in norms:
        candidates = {norm.alias, norm.id, *_manifest_title_aliases(norm.title)}
        for candidate in candidates:
            if candidate:
                index.setdefault(strip_accents(candidate).replace(" ", "_"), norm.id)
    for alias, norm_id in extra:
        key = strip_accents(alias).replace(" ", "_")
        if key and norm_id:
            index.setdefault(key, norm_id)
    return index


_GENERIC_NORM_RE = re.compile(
    r"\b(?P<kind>Ley|Real Decreto Legislativo|Real Decreto-ley|Real Decreto|Decreto Legislativo|Decreto)"
    r"\s+(?P<num>\d{1,4})/(?P<year>\d{4})",
    re.I,
)


_ALIAS_PATTERN_CACHE: dict[
    tuple[tuple[str, str], ...], tuple[tuple[str, re.Pattern[str], str], ...]
] = {}


def _alias_patterns(
    aliases: dict[str, str],
) -> tuple[tuple[str, re.Pattern[str], str], ...]:
    """Alias de texto compilados una sola vez, con su literal en minúsculas.

    Las claves con `_` son identificadores normalizados (`LEY_35_2006`), no texto que aparezca
    en un módulo: las resuelve `_GENERIC_NORM_RE` contra el índice, así que no se compilan.
    """
    key = tuple(sorted(aliases.items()))
    cached = _ALIAS_PATTERN_CACHE.get(key)
    if cached is not None:
        return cached
    compiled = tuple(
        (
            alias.lower(),
            re.compile(r"(?<![A-Za-z0-9])" + re.escape(alias) + r"(?![A-Za-z0-9])", re.I),
            norm_id,
        )
        for alias, norm_id in key
        if len(alias) >= 2 and "_" not in alias
    )
    if len(_ALIAS_PATTERN_CACHE) > 8:
        _ALIAS_PATTERN_CACHE.clear()
    _ALIAS_PATTERN_CACHE[key] = compiled
    return compiled


def detect_norm_mentions(text: str, aliases: dict[str, str]) -> list[tuple[int, int, str | None, str]]:
    """Menciones de norma en un texto: (inicio, fin, id fijado o `None`, literal).

    Un alias fijado gana a una mención genérica que empiece en la misma posición. Una norma
    genérica («Ley 29/1994») que no está en el `MANIFEST` se devuelve con id `None`: la cita
    queda sin atribuir, no se le asigna la norma del módulo.
    """
    mentions: list[tuple[int, int, str | None, str]] = []
    consumed: list[tuple[int, int]] = []
    for match in _GENERIC_NORM_RE.finditer(text):
        kind = strip_accents(match.group("kind")).replace(" ", "_").replace("-", "_").upper()
        candidate = f"{kind}_{match.group('num')}_{match.group('year')}".lower()
        norm_id = aliases.get(candidate)
        mentions.append((match.start(), match.end(), norm_id, match.group(0)))
        consumed.append((match.start(), match.end()))
    text_lower = text.lower()
    for literal, pattern, norm_id in _alias_patterns(aliases):
        if literal not in text_lower:
            continue
        for match in pattern.finditer(text):
            if any(start <= match.start() < end for start, end in consumed):
                continue
            mentions.append((match.start(), match.end(), norm_id, match.group(0)))
    mentions.sort()
    return mentions


def pick_norm(
    text: str,
    position: int,
    aliases: dict[str, str],
    fallback: str | None,
) -> tuple[str | None, str | None]:
    """Norma de una cita: alias más próximo, si no el ámbito del módulo.

    Devuelve `(norm_id, confianza)`. `fallback` es la norma del ámbito del fichero, o `None`.
    Un alias genérico no fijado deja la cita sin atribuir (`confianza: "norma_no_fijada"`).
    """
    mentions = detect_norm_mentions(text, aliases)
    if mentions:
        nearest = min(mentions, key=lambda item: abs(item[0] - position))
        if nearest[2] is None:
            return None, "norma_no_fijada"
        return nearest[2], "alias"
    if fallback:
        return fallback, "ambito_del_modulo"
    return None, "sin_norma"


# --------------------------------------------------------------------------------------
# Índice de preceptos de una fuente
# --------------------------------------------------------------------------------------

_PRECEPT_HEADING_RE = re.compile(
    r"^#{4,6}\s+"
    r"(?:(?:Artículo|Articulo|Artigo)\s+(?P<art>\d{1,3}(?:\s+(?:bis|ter|quater))?)"
    r"|(?:Disposición|Disposicion|Disposicao)\s+"
    r"(?P<kind>adicional|transitoria|derogatoria|final)\s+(?P<ord>[^.]+?))"
    r"(?:\.\s*(?P<title>.*))?$",
    re.I,
)

_APARTADO_RE = re.compile(r"^(?P<num>\d{1,2})\\?\.(?:\s|$)")


def _article_slug(number: str) -> str:
    return re.sub(r"\s+", "-", number.strip().lower())


def index_preceptos(text: str) -> list[Precepto]:
    """Preceptos de una fuente legal, con sus apartados numerados."""
    lines = text.splitlines()
    starts: list[int] = []
    for position, line in enumerate(lines):
        if _PRECEPT_HEADING_RE.match(line):
            starts.append(position)
    preceptos: list[Precepto] = []
    seen: set[str] = set()
    for offset, start in enumerate(starts):
        end = starts[offset + 1] if offset + 1 < len(starts) else len(lines)
        match = _PRECEPT_HEADING_RE.match(lines[start])
        if match is None:  # pragma: no cover - cubierto por la construcción de `starts`
            continue
        if match.group("art"):
            kind = "art"
            number = _article_slug(match.group("art"))
        else:
            ordinal = parse_ordinal(match.group("ord"))
            if ordinal is None:
                continue
            kind = _PRECEPT_KINDS[strip_accents(match.group("kind"))]
            number = ordinal_slug(ordinal)
        title = (match.group("title") or "").strip()
        body_lines = lines[start + 1 : end]
        apartados: list[str] = []
        for line in body_lines:
            apartado = _APARTADO_RE.match(line)
            if apartado and apartado.group("num") not in apartados:
                apartados.append(apartado.group("num"))
        identifier = f"{kind}-{number}"
        if identifier in seen:
            continue
        seen.add(identifier)
        preceptos.append(
            Precepto(
                norm_id="",
                kind=kind,
                number=number,
                title=title,
                text="\n".join(body_lines).strip(),
                apartados=tuple(apartados),
                line_start=start + 1,
                line_end=end,
            )
        )
    return preceptos


def source_preceptos(root: Path, norms: Sequence[Norm]) -> dict[str, list[Precepto]]:
    """Preceptos indexados por norma base; las instantáneas no duplican el índice."""
    result: dict[str, list[Precepto]] = {}
    for norm in norms:
        if norm.role != "base" or norm.path is None:
            continue
        path = root / norm.path
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        preceptos = index_preceptos(text)
        for precepto in preceptos:
            precepto.norm_id = norm.id
        result[norm.id] = preceptos
    return result


def _use_for_preceptos(norm: Norm) -> list[Ref]:
    """Preceptos que una instantánea declara en `use_for`."""
    return extract_refs(" ".join(norm.use_for)).refs


def source_entries_by_precepto(norms: Sequence[Norm]) -> dict[tuple[str, str], Norm]:
    """(norma base, id de precepto) → entrada del `MANIFEST` con la redacción vigente.

    Una instantánea `snapshot_of` que declare el precepto en su `use_for` es la redacción que
    rige el ejercicio; si no hay instantánea, manda la entrada base. El inventario lo expone
    como `source_entry`.
    """
    entries: dict[tuple[str, str], Norm] = {}
    for norm in norms:
        if norm.role != "snapshot" or not norm.snapshot_of:
            continue
        for ref in _use_for_preceptos(norm):
            entries.setdefault((norm.snapshot_of, ref.id), norm)
    return entries


# --------------------------------------------------------------------------------------
# Extracción de citas
# --------------------------------------------------------------------------------------

_ARTICLE_MARKER_RE = re.compile(r"\b(?:arts?\.|artículos?|articulos?|artigos?)\s+", re.I)
_ARTICLE_NUMBER_RE = re.compile(r"\d{1,3}(?:\.\d{1,2})?")
_ARTICLE_SEPARATOR_RE = re.compile(r"\s*(?:,|\by\b|\be\b|\ba\b|–|—|-)\s*")
_DISPOSICION_MARKER_RE = re.compile(
    r"\bdisposici[oó]n(?:es)?\s+(?P<kind>adicional|transitoria|derogatoria|final)(?:es)?\s+",
    re.I,
)
_DISPOSICION_WORDS_RE = re.compile(r"(?P<ord>[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+(?:\s+[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+){0,3})")
_SHORT_DISPOSICION_RE = re.compile(
    r"\b(?P<kind>DA|DT|DD|DF)\s*(?P<ord>\d{1,3}|[úu]nica)\b\.?\s*[.ªº]?", re.I
)
_SHORT_KINDS = {"DA": "da", "DT": "dt", "DD": "dd", "DF": "df"}


@dataclass
class RefExtraction:
    """Resultado de leer las citas de un texto."""

    refs: list[Ref] = field(default_factory=list)
    unparsed: list[str] = field(default_factory=list)


def _expand_article_body(body: str, position: int) -> list[Ref]:
    """Expande `68.1 a 68.9`, `22, 23 y 24`, `4, 5, 7 y 20 a 25`."""
    refs: list[Ref] = []
    parts = re.split(r"\s*(?:,|\by\b|\be\b)\s*", body.strip())
    for part in parts:
        part = part.strip().strip(".")
        if not part:
            continue
        range_match = re.match(
            r"^(?P<first>\d{1,3})(?:\.(?P<first_ap>\d{1,2}))?\s+a\s+"
            r"(?P<last>\d{1,3})(?:\.(?P<last_ap>\d{1,2}))?$",
            part,
        )
        if range_match:
            first = range_match.group("first")
            last = range_match.group("last")
            first_ap = range_match.group("first_ap")
            last_ap = range_match.group("last_ap")
            if first == last and first_ap and last_ap:
                low, high = int(first_ap), int(last_ap)
                if 0 <= low <= high <= 199:
                    refs.append(
                        Ref("art", first, tuple(str(value) for value in range(low, high + 1)), position)
                    )
                    continue
            low, high = int(first), int(last)
            if 0 < low <= high <= 999:
                refs.extend(Ref("art", str(value), (), position) for value in range(low, high + 1))
                continue
            return []
        single = re.match(r"^(?P<art>\d{1,3})(?:\.(?P<ap>\d{1,2}))?$", part)
        if single:
            apartado = single.group("ap")
            refs.append(
                Ref("art", single.group("art"), (apartado,) if apartado else (), position)
            )
            continue
        return []
    return refs


def _read_article_list(text: str, start: int) -> str | None:
    """Lee una lista de artículos desde `start` sin retroceso catastrófico.

    Devuelve el texto normalizado (`68.1 a 68.9`, `4, 5, 7 y 20 a 25`) o `None` si no hay
    ningún número. Se recorre a mano, no con una expresión regular repetida: las líneas del
    texto legal copiado son muy largas y una repetición anidada se vuelve exponencial.
    """
    first = _ARTICLE_NUMBER_RE.match(text, start)
    if first is None:
        return None
    pieces = [first.group(0)]
    cursor = first.end()
    while True:
        separator = _ARTICLE_SEPARATOR_RE.match(text, cursor)
        if separator is None:
            break
        following = _ARTICLE_NUMBER_RE.match(text, separator.end())
        if following is None:
            break
        pieces.append(separator.group(0).strip())
        pieces.append(following.group(0))
        cursor = following.end()
    return " ".join(pieces)


def extract_refs(text: str, default_norm: str | None = None) -> RefExtraction:
    """Citas a preceptos de un texto, sin atribuir norma (eso lo hace `pick_norm`)."""
    del default_norm
    result = RefExtraction()
    for marker in _ARTICLE_MARKER_RE.finditer(text):
        body = _read_article_list(text, marker.end())
        if body is None:
            continue
        refs = _expand_article_body(body, marker.start())
        if not refs:
            result.unparsed.append(body)
            continue
        result.refs.extend(refs)
    for marker in _DISPOSICION_MARKER_RE.finditer(text):
        kind = _PRECEPT_KINDS[strip_accents(marker.group("kind"))]
        tail = text[marker.end() :]
        match = _DISPOSICION_WORDS_RE.match(tail)
        if match is None:
            continue
        raw = match.group("ord")
        trimmed: list[str] = []
        for piece in raw.split():
            if strip_accents(piece) in {
                "de",
                "del",
                "que",
                "en",
                "a",
                "la",
                "el",
                "los",
                "las",
                "y",
                "e",
                "o",
                "u",
            }:
                break
            trimmed.append(piece)
        ordinal = parse_ordinal(" ".join(trimmed))
        if ordinal is None:
            result.unparsed.append(raw)
            continue
        result.refs.append(Ref(kind, ordinal_slug(ordinal), (), marker.start()))
    for match in _SHORT_DISPOSICION_RE.finditer(text):
        kind = _SHORT_KINDS[match.group("kind").upper()]
        ordinal_raw = strip_accents(match.group("ord"))
        if ordinal_raw in _ORDINAL_UNIQUE:
            result.refs.append(Ref(kind, "unica", (), match.start()))
        elif ordinal_raw.isdigit():
            result.refs.append(Ref(kind, ordinal_raw, (), match.start()))
    result.refs.sort(key=lambda ref: ref.position)
    return result


def parse_ref_spec(spec: str) -> list[Ref]:
    """Citas de una especificación de backlog: `24`, `101.11`, `DA 61`, `611-1`."""
    spec = spec.strip()
    if not spec:
        return []
    disposition = _SHORT_DISPOSICION_RE.search(spec)
    if disposition:
        ordinal_raw = strip_accents(disposition.group("ord"))
        kind = _SHORT_KINDS[disposition.group("kind").upper()]
        if ordinal_raw in _ORDINAL_UNIQUE:
            return [Ref(kind, "unica")]
        if ordinal_raw.isdigit():
            return [Ref(kind, ordinal_raw)]
        return []
    extraction = extract_refs(spec)
    if extraction.refs:
        return extraction.refs
    dashed = re.match(r"^(?P<art>\d{1,4})-(?P<ap>\d{1,3})$", spec)
    if dashed:
        return [Ref("art", dashed.group("art"), (dashed.group("ap"),))]
    single = re.match(r"^(?P<art>\d{1,3})(?:\.(?P<ap>\d{1,2}))?$", spec)
    if single:
        return [Ref("art", single.group("art"), (single.group("ap"),) if single.group("ap") else ())]
    return []


# --------------------------------------------------------------------------------------
# Módulos y tests de `src/`
# --------------------------------------------------------------------------------------

_MODULE_RE = re.compile(r"^>\s*Module\s+(?P<name>[A-Za-z][A-Za-z0-9_]*)", re.M)
_USING_RE = re.compile(r"^>\s*Using\s+(?P<name>[A-Za-z][A-Za-z0-9_]*)", re.M)
_FENCE_RE = re.compile(r"^\s*```(?P<lang>[A-Za-z0-9_-]*)")
_SCOPE_DECL_RE = re.compile(
    r"^\s*(?:declaration\s+)?scope\s+(?P<name>[A-Za-z][A-Za-z0-9_]*)\s*:"
)
_OUTPUT_RE = re.compile(r"^\s*output\s+[a-z_][A-Za-z0-9_]*\s+content\b")
_HEADING_RE = re.compile(r"^(?P<level>#{1,6})\s+(?P<text>.*)$")

# Frases que justifican no modelar algo. Solo cuentan en prosa o comentarios, nunca en el texto
# legal copiado: «no se aplicará» dentro de un artículo es Derecho, no una exclusión del modelo.
_DIGIT_RE = re.compile(r"\d")
_EXCLUSION_HINT_RE = re.compile(
    r"modela|alcance|computacional|exclu|implementa|formaliza|recoge|copiad", re.I
)

_EXCLUSION_RE = re.compile(
    r"(?:no\s+se\s+modela(?:n)?|no\s+modelad[oa]s?|"
    r"queda(?:n)?\s+copiad[oa]s?\s+pero\s+no\s+modelad[oa]s?|"
    r"fuera\s+del\s+alcance|no\s+forma\s+parte\s+del\s+alcance|"
    r"no\s+se\s+implementa|no\s+se\s+formaliza|no\s+computacional|"
    r"no\s+se\s+recoge|no\s+entra\s+en\s+el\s+alcance|"
    r"(?:se\s+excluye(?:n)?|excluid[oa]s?)\s+(?:del|de\s+la)\s+"
    r"(?:modelo|formalizaci[oó]n|alcance))",
    re.I,
)


def _module_area(relative: Path) -> str:
    parts = relative.parts
    if len(parts) >= 2 and parts[0] == "src":
        return parts[1]
    return ""


def module_files(root: Path) -> Iterator[Path]:
    """Todos los `.catala_en.md` versionados bajo `src/`."""
    base = root / SRC_REL
    if not base.is_dir():
        return
    for path in sorted(base.rglob(f"*{MODULE_SUFFIX}")):
        if path.is_file():
            yield path


def parse_module(root: Path, path: Path) -> ModuleInfo:
    """Parsea un `.catala_en.md` y devuelve sus menciones con zona y `scope`.

    Zonas que formalizan: el cuerpo de un `scope` implementado (`catala`), su docstring y los
    metadatos de un `scope` que luego tiene implementación. Una mención en la prosa, en una
    tabla, en `## Alcance del módulo` o en un test es cita, no formalización. El texto legal
    copiado no se lee como cita: es transcripción de la fuente y no dice nada del modelo.
    """
    relative = path.relative_to(root)
    rel_posix = relative.as_posix()
    is_test = "tests" in relative.parts
    area = _module_area(relative)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return ModuleInfo(rel_posix, None, [], {}, [], is_test, area)
    module_match = _MODULE_RE.search(text)
    module_name = module_match.group("name") if module_match else None
    using = [match.group("name") for match in _USING_RE.finditer(text)]

    scopes: dict[str, ScopeInfo] = {}
    mentions: list[Mention] = []
    fence: str | None = None
    current_scope: str | None = None
    section_stack: dict[int, str] = {}
    section_is_legal = False
    section_is_scope = False
    block: list[tuple[int, str]] = []
    block_mentions: list[Mention] = []
    block_kind: str | None = None

    def add_mentions(fragment: str, line_no: int, zone: str) -> list[Mention]:
        created: list[Mention] = []
        if not _DIGIT_RE.search(fragment) and "disposici" not in fragment.lower():
            return created
        for ref in extract_refs(fragment).refs:
            mention = Mention(
                path=rel_posix,
                line=line_no,
                zone=zone,
                module=module_name,
                scope=current_scope,
                scope_implemented=False,
                text=fragment.strip(),
                ref=ref,
            )
            mentions.append(mention)
            created.append(mention)
        return created

    def flush_block() -> None:
        nonlocal block, block_mentions, block_kind
        if block and block_kind is not None:
            parts: list[str] = []
            spans: dict[int, tuple[int, int]] = {}
            cursor = 0
            for line_no, fragment in block:
                spans.setdefault(line_no, (cursor, cursor + len(fragment)))
                parts.append(fragment)
                cursor += len(fragment) + 1
            joined = " ".join(parts)
            for mention in block_mentions:
                start, _ = spans.get(mention.line, (0, len(joined)))
                mention.context = joined
                mention.context_offset = start + mention.ref.position
            if block_mentions and _EXCLUSION_HINT_RE.search(joined):
                for mention in block_mentions:
                    # La exclusión se lee en la frase, no en la línea: una línea con dos frases
                    # («… (arts. 22, 23 y 24). Quedan copiados pero no modelados …») excluiría
                    # artículos que la frase anterior sí declara.
                    sentence, _ = _sentence_around(joined, mention.context_offset)
                    found = _EXCLUSION_RE.search(sentence)
                    if found:
                        mention.exclusion = found.group(0)
        block = []
        block_mentions = []
        block_kind = None

    def append_block(line_no: int, fragment: str, zone: str) -> None:
        nonlocal block_kind
        kind = "comment" if zone in (ZONE_BODY, ZONE_METADATA, ZONE_COMMENT) else "text"
        if block_kind is not None and block_kind != kind:
            flush_block()
        block_kind = kind
        block.append((line_no, fragment))

    for position, raw_line in enumerate(text.splitlines()):
        line_no = position + 1
        stripped = raw_line.strip()

        fence_match = _FENCE_RE.match(raw_line)
        if fence_match:
            flush_block()
            if fence is None:
                fence = fence_match.group("lang") or ""
            else:
                fence = None
            current_scope = None
            continue

        heading = _HEADING_RE.match(raw_line) if fence is None else None
        if heading:
            level = len(heading.group("level"))
            for deeper in [key for key in section_stack if key >= level]:
                del section_stack[deeper]
            section_stack[level] = heading.group("text").strip()
            section_path = strip_accents(
                " ".join(section_stack[key] for key in sorted(section_stack))
            )
            section_is_legal = "texto legal" in section_path
            section_is_scope = "alcance" in section_path
            current_scope = None
            flush_block()
            continue

        scope_match = _SCOPE_DECL_RE.match(raw_line) if fence is not None else None
        if scope_match:
            name = scope_match.group("name")
            if block_kind == "comment":
                for mention in block_mentions:
                    mention.scope = name
            flush_block()
            info = scopes.setdefault(name, ScopeInfo(name=name, line=line_no))
            if fence == "catala":
                info.implemented = True
                zone = ZONE_BODY
            else:
                zone = ZONE_METADATA
            current_scope = name
            add_mentions(raw_line, line_no, zone)
            continue

        if stripped == "":
            flush_block()
            continue

        if stripped.startswith("#"):
            body = stripped.lstrip("#").strip()
            if fence is None:
                zone = ZONE_PROSE
            elif current_scope is not None:
                zone = ZONE_METADATA if fence != "catala" else ZONE_BODY
            else:
                zone = ZONE_COMMENT
            append_block(line_no, body, zone)
            block_mentions.extend(add_mentions(body, line_no, zone))
            continue

        if fence is not None:
            flush_block()
            if current_scope is not None and _OUTPUT_RE.match(raw_line):
                scopes.setdefault(current_scope, ScopeInfo(name=current_scope)).has_output = True
                scopes[current_scope].implemented = scopes[current_scope].implemented or (
                    fence == "catala"
                )
            continue

        if section_is_legal:
            # El texto legal copiado es transcripción de la fuente: no es cita ni formalización.
            continue

        if stripped.startswith("|"):
            zone = ZONE_TABLE
        elif section_is_scope:
            zone = ZONE_DECLARATION
        else:
            zone = ZONE_PROSE
        append_block(line_no, stripped, zone)
        block_mentions.extend(add_mentions(stripped, line_no, zone))

    flush_block()

    for mention in mentions:
        if mention.scope is not None:
            info = scopes.get(mention.scope)
            mention.scope_implemented = bool(info and info.implemented)
        if is_test:
            mention.zone = ZONE_TEST
            mention.scope_implemented = False
            mention.exclusion = None

    return ModuleInfo(
        path=rel_posix,
        module=module_name,
        using=using,
        scopes=scopes,
        mentions=mentions,
        is_test=is_test,
        area=area,
    )


def load_modules(root: Path) -> list[ModuleInfo]:
    """Módulos y tests de `src/` parseados, ordenados por ruta."""
    return [parse_module(root, path) for path in module_files(root)]


# --------------------------------------------------------------------------------------
# COVERAGE y backlogs existentes
# --------------------------------------------------------------------------------------

_COVERAGE_STATUS_RE = re.compile(r"(?P<status>[a-z_]+)")
_BACKTICK_RE = re.compile(r"`([^`]+)`")


def _cell(row: str) -> list[str]:
    return [part.strip() for part in row.strip().strip("|").split("|")]


def parse_coverage(root: Path, aliases: dict[str, str]) -> list[CoverageRow]:
    """Filas de la tabla `Norma | Artículo | … | Estado` de `docs/COVERAGE.md`."""
    path = root / COVERAGE_REL
    if not path.is_file():
        return []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    rows: list[CoverageRow] = []
    columns: list[str] = []
    for position, line in enumerate(lines):
        if not line.strip().startswith("|"):
            columns = []
            continue
        cells = _cell(line)
        if not cells:
            continue
        first = strip_accents(cells[0])
        if first == "norma":
            columns = [strip_accents(item) for item in cells]
            continue
        if not columns or set(first) <= {":", "-"}:
            continue
        if "articulo" not in columns or "estado" not in columns:
            continue
        article_index = columns.index("articulo")
        status_index = columns.index("estado")
        module_index = columns.index("modulo catala") if "modulo catala" in columns else None
        notes_index = columns.index("notas") if "notas" in columns else None
        if article_index >= len(cells) or status_index >= len(cells):
            continue
        norm_label = cells[0]
        norm_id = None
        for alias in re.split(r"\s*/\s*", norm_label):
            candidate = aliases.get(strip_accents(alias).replace(" ", "_"))
            if candidate:
                norm_id = candidate
                break
        refs = parse_ref_spec(cells[article_index])
        module = None
        if module_index is not None and module_index < len(cells):
            backticks = _BACKTICK_RE.search(cells[module_index])
            module = backticks.group(1) if backticks else (cells[module_index] or None)
        status_match = _COVERAGE_STATUS_RE.search(cells[status_index].strip("`"))
        status = status_match.group("status") if status_match else ""
        notes = cells[notes_index] if notes_index is not None and notes_index < len(cells) else ""
        rows.append(
            CoverageRow(
                line=position + 1,
                norm_id=norm_id,
                norm_label=norm_label,
                refs=refs,
                module=module,
                status=status,
                notes=notes,
            )
        )
    return rows


def _backlog_paths(root: Path) -> list[Path]:
    paths: list[Path] = []
    docs = root / DOCS_REL
    if not docs.is_dir():
        return paths
    for candidate in sorted(docs.glob("wave*_backlog/*.json")):
        if candidate.is_file() and candidate.name != "schema.json":
            paths.append(candidate)
    for name in (
        "WAVE1_BACKLOG.json",
        "WAVE2_BACKLOG.json",
        "PHASE3_BACKLOG.json",
        "bloque0_backlog.json",
    ):
        candidate = docs / name
        if candidate.is_file():
            paths.append(candidate)
    return paths


def _fragment_aliases(root: Path) -> list[tuple[str, str]]:
    """Pares (alias de comunidad, id de norma) declarados por los fragmentos."""
    pairs: list[tuple[str, str]] = []
    for path in _backlog_paths(root):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(data, dict):
            continue
        source_norm = data.get("source_norm")
        if not isinstance(source_norm, str):
            continue
        for key in ("ccaa", "identifier"):
            value = data.get(key)
            if isinstance(value, str) and value:
                pairs.append((value, source_norm))
    return pairs


def parse_backlogs(root: Path, aliases: dict[str, str]) -> list[Bounded]:
    """Tickets de backlog existentes que declaran preceptos en `articles`."""
    entries: list[Bounded] = []
    for path in _backlog_paths(root):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(data, dict):
            continue
        rel = path.relative_to(root).as_posix()
        for ticket in data.get("tickets") or []:
            if not isinstance(ticket, dict):
                continue
            ticket_id = str(ticket.get("id") or "")
            specs: list[str] = []
            for key in ("articles", "additional_articles"):
                for item in ticket.get(key) or []:
                    if isinstance(item, str):
                        specs.append(item)
            for spec in specs:
                norm_id, refs = _parse_backlog_spec(spec, aliases)
                if norm_id is None or not refs:
                    continue
                entries.append(Bounded(rel, ticket_id, norm_id, refs))
    return entries


def _parse_backlog_spec(spec: str, aliases: dict[str, str]) -> tuple[str | None, list[Ref]]:
    """`LIRPF 101.11` → (`LIRPF_35_2006`, [art-101 ap. 11])."""
    spec = spec.strip()
    if not spec:
        return None, []
    parts = spec.split()
    for size in range(min(3, len(parts)), 0, -1):
        candidate = " ".join(parts[:size])
        norm_id = aliases.get(strip_accents(candidate).replace(" ", "_"))
        if norm_id:
            rest = " ".join(parts[size:]).strip()
            return norm_id, parse_ref_spec(rest)
    return None, []


# --------------------------------------------------------------------------------------
# Eventos de otros módulos lg_*
# --------------------------------------------------------------------------------------


def _normalise_incoming(events: Iterable[dict]) -> list[IncomingEvent]:
    """Eventos de entrada reducidos a lo que este módulo consume, sin inventar campos."""
    result: list[IncomingEvent] = []
    for event in events or []:
        if not isinstance(event, dict):
            continue
        payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
        gaps = payload.get("gaps") if isinstance(payload.get("gaps"), list) else []
        evidence = event.get("evidence") if isinstance(event.get("evidence"), list) else []
        tax_year = event.get("tax_year")
        result.append(
            IncomingEvent(
                kind=str(event.get("kind") or ""),
                boe_id=event.get("boe_id") if isinstance(event.get("boe_id"), str) else None,
                article=event.get("article") if isinstance(event.get("article"), str) else None,
                tax_year=tax_year if isinstance(tax_year, int) else None,
                review_required=bool(event.get("review_required")),
                evidence=[str(item) for item in evidence if isinstance(item, str)],
                gaps=[str(item) for item in gaps if isinstance(item, str)],
                exclusion=payload.get("exclusion") if isinstance(payload.get("exclusion"), str) else None,
            )
        )
    return result


# --------------------------------------------------------------------------------------
# Clasificación del texto de un precepto
# --------------------------------------------------------------------------------------

_EXCEPTION_PHRASES = (
    "salvo",
    "excepto",
    "excepción",
    "no obstante",
    "no se aplicará",
    "no será de aplicación",
    "siempre que no",
    "con excepción",
)
_TRANSITIONAL_PHRASES = ("disposición transitoria", "régimen transitorio")
_PROCEDURE_PHRASES = (
    "procedimiento",
    "plazo",
    "solicitud",
    "tramitación",
    "notificación",
    "requerimiento",
    "comunicación",
    "registro",
)
_DEFINITION_PHRASES = (
    "se entiende por",
    "se entenderá por",
    "tendrá la consideración de",
    "tendrán la consideración de",
    "a los efectos de",
    "se considera",
    "se considerará",
    "se denomina",
    "se denominará",
)
_AMBIGUITY_PHRASES = (
    "en su caso",
    "cuando proceda",
    "según se determine",
    "reglamentariamente",
    "podrá",
    "a juicio de",
    "discrecional",
    "análoga",
    "equitativa",
    "estimará",
    "según los criterios",
    "resolución del ministerio",
    "en la forma que",
)
_COMPUTABLE_PHRASES = (
    "escala",
    "tipo",
    "cuota",
    "base liquidable",
    "base imponible",
    "reducción",
    "deducción",
    "bonificación",
    "límite",
    "mínimo",
    "máximo",
    "coeficiente",
    "recargo",
    "porcentaje",
    "por ciento",
    "euros",
    "€",
    "tarifa",
)


def classify_precepto(precepto: Precepto) -> dict[str, Any]:
    """Ejes de un precepto: excepciones, transitorias, remisiones, procedimientos, etc."""
    text_lower = strip_accents(precepto.text)
    classification: dict[str, Any] = {gap: [] for gap in GAP_ORDER if gap != GAP_EXCLUSION}
    for phrase in _EXCEPTION_PHRASES:
        if strip_accents(phrase) in text_lower:
            classification[GAP_EXCEPTION].append(phrase)
    if precepto.kind == "dt":
        classification[GAP_TRANSITIONAL].append("disposición transitoria")
    else:
        for phrase in _TRANSITIONAL_PHRASES:
            if strip_accents(phrase) in text_lower:
                classification[GAP_TRANSITIONAL].append(phrase)
                break
    for phrase in _PROCEDURE_PHRASES:
        if strip_accents(phrase) in text_lower:
            classification[GAP_PROCEDURE].append(phrase)
    for phrase in _DEFINITION_PHRASES:
        if strip_accents(phrase) in text_lower:
            classification[GAP_DEFINITION].append(phrase)
    for phrase in _AMBIGUITY_PHRASES:
        if strip_accents(phrase) in text_lower:
            classification[GAP_AMBIGUITY].append(phrase)
    refs = extract_refs(precepto.text).refs
    own = {ref.id for ref in refs if ref.id == precepto.id}
    other_refs = [ref for ref in refs if ref.id not in own]
    classification[GAP_CROSS_REFERENCE] = sorted({ref.id for ref in other_refs})
    classification["_refs"] = other_refs
    classification["_computable"] = bool(
        re.search(r"\d+\s*(?:%|por\s+ciento|euros|€|puntos)", text_lower)
    ) or any(strip_accents(phrase) in text_lower for phrase in _COMPUTABLE_PHRASES)
    return classification


def _gaps_of(classification: dict[str, Any], extra: Sequence[str] = ()) -> list[str]:
    """Lista ordenada de ejes con contenido (los `gaps` del ticket y del inventario)."""
    present = {gap for gap in GAP_ORDER if gap != GAP_EXCLUSION and classification.get(gap)}
    present.update(gap for gap in extra if gap in GAP_ORDER)
    return [gap for gap in GAP_ORDER if gap in present]


# --------------------------------------------------------------------------------------
# Atribución de una cita a su norma
# --------------------------------------------------------------------------------------


_SENTENCE_BREAK_RE = re.compile(r"(?<=[.;])\s+(?=[A-ZÁÉÍÓÚÑ«¿¡])|\n|(?:^|\s)-\s")


def _sentence_around(text: str, position: int) -> tuple[str, int]:
    """Frase que contiene `position`, sin romper en abreviaturas como «art. 15»."""
    start = 0
    end = len(text)
    for match in _SENTENCE_BREAK_RE.finditer(text):
        if match.end() <= position:
            start = match.end()
        else:
            end = match.start()
            break
    return text[start:end], start


def _norm_for_ref(
    text: str,
    position: int,
    aliases: dict[str, str],
    fallback: str | None,
) -> tuple[str | None, str | None]:
    """Norma de una cita concreta: alias de su frase, si no el ámbito del fichero."""
    sentence, offset = _sentence_around(text, position)
    norm, confidence = pick_norm(sentence, position - offset, aliases, None)
    if norm is None and confidence == "norma_no_fijada":
        return None, confidence
    if norm is not None:
        return norm, confidence
    if fallback:
        return fallback, "ambito_del_modulo"
    return None, "sin_norma"


def _area_norm(area: str, module_name: str | None, norms: Sequence[Norm]) -> str | None:
    """Norma por defecto de un área de `src/`, si es única y demostrable."""
    mapping = {
        "lirpf": "LIRPF",
        "iva": "LIVA",
        "lis": "LIS",
        "lgt": "LGT",
        "lsc": "LSC",
        "lgss": "LGSS",
        "isd": "ISD",
    }
    if area == "ip" and module_name:
        prefix = "ITSGF" if module_name.lower().startswith("itsgf") else "IP"
        for norm in norms:
            if norm.role == "base" and norm.alias == prefix:
                return norm.id
        return None
    prefix = mapping.get(area)
    if not prefix:
        return None
    for norm in norms:
        if norm.role == "base" and norm.alias == prefix:
            return norm.id
    return None


# Prefijos que usan los tests de `src/ccaa/tests/` para nombrar su comunidad. Es un mapa de
# nombres de fichero, no de Derecho: solo sirve para atribuir la cita al ámbito que ya declara
# el `MANIFEST`.
_CCAA_TEST_PREFIXES = {
    "valencia": "comunitat_valenciana",
    "cataluna": "cataluna",
    "balears": "illes_balears",
    "baleares": "illes_balears",
    "rioja": "la_rioja",
    "mancha": "castilla_la_mancha",
    "leon": "castilla_y_leon",
    "asturias": "asturias",
    "canarias": "canarias",
    "cantabria": "cantabria",
    "extremadura": "extremadura",
    "galicia": "galicia",
    "madrid": "madrid",
    "murcia": "murcia",
    "aragon": "aragon",
    "navarra": "navarra",
    "andalucia": "andalucia",
    "bizkaia": "bizkaia",
}


def _ccaa_norm_for_module(path: str, norms: Sequence[Norm]) -> str | None:
    """Norma de la comunidad de un módulo `src/ccaa/2026/<ccaa>/…`."""
    parts = Path(path).parts
    if len(parts) < 4 or parts[0] != "src" or parts[1] != "ccaa":
        return None
    if parts[2] == "tests":
        # `src/ccaa/tests/test_<ccaa>_…`: la comunidad está en el nombre del test.
        name = parts[-1]
        for norm in norms:
            if norm.role != "base" or not norm.local_path:
                continue
            norm_parts = Path(norm.local_path).parts
            if "ccaa" not in norm_parts or len(norm_parts) <= 3:
                continue
            slug = norm_parts[3]
            if name.startswith(f"test_{slug}_"):
                return norm.id
        for prefix, slug in _CCAA_TEST_PREFIXES.items():
            if not name.startswith(f"test_{prefix}_"):
                continue
            for norm in norms:
                if norm.role != "base" or not norm.local_path:
                    continue
                norm_parts = Path(norm.local_path).parts
                if "ccaa" in norm_parts and len(norm_parts) > 3 and norm_parts[3] == slug:
                    return norm.id
        return None
    slug = parts[3]
    for norm in norms:
        if norm.role == "base" and norm.local_path:
            norm_parts = Path(norm.local_path).parts
            if "ccaa" in norm_parts and slug in norm_parts:
                return norm.id
    return None


# --------------------------------------------------------------------------------------
# Inventario
# --------------------------------------------------------------------------------------


def _apartados_of(precepto: Precepto) -> tuple[str, ...]:
    return precepto.apartados or ("unico",)


def _target_apartados(ref: Ref, precepto: Precepto) -> tuple[str, ...]:
    """Apartados que cubre una cita; todos si la cita es del artículo sin apartado."""
    if ref.apartados:
        return ref.apartados
    return _apartados_of(precepto)


def _coverage_exclusion_mention(row: CoverageRow) -> Mention:
    ref = row.refs[0] if row.refs else Ref("art", "0")
    return Mention(
        path="docs/COVERAGE.md",
        line=row.line,
        zone=ZONE_DECLARATION,
        module=row.module,
        scope=None,
        scope_implemented=False,
        text=f"{row.norm_label} {ref.id}: {row.notes or 'no_computacional'}".strip(),
        ref=ref,
        exclusion="no_computacional",
    )


def build_inventory(
    root: Path,
    events: Sequence[dict] | None = None,
    include_uncited: bool = False,
) -> dict[str, Any]:
    """Inventario completo, tickets y eventos. No escribe ni ejecuta nada externo."""
    root = Path(root)
    norms = load_manifest(root)
    incoming = _normalise_incoming(events or [])
    if not norms:
        return {
            "schema": SCHEMA,
            "generated_by": "scripts/lg_backlog.py",
            "norms": [],
            "preceptos": [],
            "tickets": [],
            "events": [],
            "review": [],
            "counts": {"norms": 0, "preceptos": 0, "tickets": 0},
            "incoming_events": {
                "received": len(incoming),
                "matched": 0,
                "ignored": len(incoming),
                "by_kind": _count_by_kind(incoming),
            },
            "limits": ["sources/MANIFEST.json ausente o ilegible: no hay inventario"],
        }

    aliases = alias_index(norms, _fragment_aliases(root))
    preceptos_by_norm = source_preceptos(root, norms)
    modules = load_modules(root)
    coverage = parse_coverage(root, aliases)
    backlogs = parse_backlogs(root, aliases)

    # Eventos de entrada por (boe_id, article).
    incoming_by_key: dict[tuple[str | None, str | None], list[IncomingEvent]] = {}
    for event in incoming:
        incoming_by_key.setdefault((event.boe_id, event.article), []).append(event)

    # Menciones por (norma, precepto).
    mentions: dict[tuple[str, str], list[Mention]] = {}
    unmatched_mentions = 0
    for module in modules:
        area_norm = _ccaa_norm_for_module(module.path, norms) or _area_norm(
            module.area, module.module, norms
        )
        for mention in module.mentions:
            context = mention.context or mention.text
            offset = mention.context_offset if mention.context else mention.ref.position
            norm_id, confidence = _norm_for_ref(context, offset, aliases, area_norm)
            mention.norm_id = norm_id
            mention.confidence = confidence
            if norm_id is None:
                unmatched_mentions += 1
                continue
            mentions.setdefault((norm_id, mention.ref.id), []).append(mention)

    area_by_norm: dict[str, str] = {}
    for module in modules:
        if module.is_test:
            continue
        for mention in module.mentions:
            if mention.norm_id and module.area:
                area_by_norm.setdefault(mention.norm_id, module.area)

    # Planificación existente y cobertura declarada.
    planned: dict[tuple[str, str], list[str]] = {}
    for entry in backlogs:
        for ref in entry.refs:
            planned.setdefault((entry.norm_id, ref.id), []).append(f"{entry.path}#{entry.ticket_id}")
    coverage_by_precepto: dict[tuple[str, str], list[CoverageRow]] = {}
    for row in coverage:
        if row.norm_id is None:
            continue
        for ref in row.refs:
            coverage_by_precepto.setdefault((row.norm_id, ref.id), []).append(row)

    snapshots = source_entries_by_precepto(norms)

    precepto_entries: list[dict[str, Any]] = []
    tickets: list[dict[str, Any]] = []
    excluded_entries: list[dict[str, Any]] = []
    review_entries: list[dict[str, Any]] = []

    for norm in norms:
        if norm.role != "base":
            continue
        for precepto in preceptos_by_norm.get(norm.id, []):
            apartados = _apartados_of(precepto)
            classification = classify_precepto(precepto)
            precepto_mentions = mentions.get((norm.id, precepto.id), [])
            coverage_rows = coverage_by_precepto.get((norm.id, precepto.id), [])
            planned_ids = sorted(set(planned.get((norm.id, precepto.id), [])))

            # Evidencia separada por precisión: una cita sin apartado habla del artículo entero
            # y una con apartado habla de ese apartado. Lo específico manda sobre lo general, en
            # las dos direcciones: una exclusión del 23.3 no la tapa una cita de «art. 23», y una
            # formalización del 23.1 no la tapa una exclusión de «art. 23».
            formalized_explicit: dict[str, list[Mention]] = {}
            formalized_wide: dict[str, list[Mention]] = {}
            excluded_explicit: dict[str, list[Mention]] = {}
            excluded_wide: dict[str, list[Mention]] = {}
            declared_explicit: dict[str, list[Mention]] = {}
            declared_wide: dict[str, list[Mention]] = {}
            cited_explicit: dict[str, list[Mention]] = {}
            cited_wide: dict[str, list[Mention]] = {}

            def _collect(
                bucket_explicit: dict[str, list[Mention]],
                bucket_wide: dict[str, list[Mention]],
                mention: Mention,
            ) -> None:
                target_bucket = bucket_explicit if mention.ref.apartados else bucket_wide
                for target in _target_apartados(mention.ref, precepto):
                    target_bucket.setdefault(target, []).append(mention)

            for mention in precepto_mentions:
                if mention.zone in FORMALIZING_ZONES and mention.scope_implemented:
                    _collect(formalized_explicit, formalized_wide, mention)
                elif mention.exclusion:
                    _collect(excluded_explicit, excluded_wide, mention)
                elif mention.zone in (ZONE_DECLARATION, ZONE_METADATA, ZONE_DOCSTRING):
                    _collect(declared_explicit, declared_wide, mention)
                else:
                    _collect(cited_explicit, cited_wide, mention)

            coverage_exclusions = [row for row in coverage_rows if row.status == "no_computacional"]
            coverage_exclusion_mentions = [
                _coverage_exclusion_mention(row) for row in coverage_exclusions
            ]

            def _merge(
                explicit: dict[str, list[Mention]],
                wide: dict[str, list[Mention]],
                subtracted: set[str],
            ) -> dict[str, list[Mention]]:
                merged: dict[str, list[Mention]] = {
                    apartado: list(values) for apartado, values in explicit.items()
                }
                for apartado, values in wide.items():
                    if apartado in explicit or apartado in subtracted:
                        continue
                    merged[apartado] = list(values)
                return merged

            formalized = _merge(
                formalized_explicit, formalized_wide, set(excluded_explicit)
            )
            excluded: dict[str, list[Mention]] = {
                apartado: list(values)
                for apartado, values in excluded_explicit.items()
                if apartado not in formalized
            }
            for apartado, values in excluded_wide.items():
                if apartado not in formalized and apartado not in excluded:
                    excluded[apartado] = list(values)
            declared = _merge(declared_explicit, declared_wide, set())
            cited = _merge(cited_explicit, cited_wide, set())

            if coverage_exclusions:
                for apartado in apartados:
                    if apartado not in formalized:
                        excluded.setdefault(apartado, []).extend(coverage_exclusion_mentions)

            effective = [apartado for apartado in apartados if apartado not in excluded]
            formalized_effective = [apartado for apartado in effective if apartado in formalized]
            missing = [apartado for apartado in effective if apartado not in formalized]
            exclusion_only = not effective and bool(excluded or coverage_exclusions)

            if effective and not missing:
                status = STATUS_FORMALIZED
            elif formalized_effective:
                status = STATUS_PARTIAL
            elif exclusion_only:
                status = STATUS_EXCLUDED
            elif planned_ids:
                status = STATUS_PLANNED
            elif declared or coverage_rows:
                status = STATUS_DECLARED
            elif cited:
                status = STATUS_CITED
            else:
                status = STATUS_UNCITED

            evidence: list[str] = []
            for mention in precepto_mentions:
                label = f"{mention.path}:{mention.line}"
                if label not in evidence:
                    evidence.append(label)
            for row in coverage_rows:
                label = f"docs/COVERAGE.md:{row.line}"
                if label not in evidence:
                    evidence.append(label)
            for planned_id in planned_ids:
                if planned_id not in evidence:
                    evidence.append(planned_id)
            incoming_for = incoming_by_key.get((norm.boe_id, precepto.id), [])
            for event in incoming_for:
                for item in event.evidence:
                    if item not in evidence:
                        evidence.append(item)

            gaps = _gaps_of(classification, (GAP_EXCLUSION,) if exclusion_only else ())
            exclusion_mentions = [
                mention for values in excluded.values() for mention in values
            ] + coverage_exclusion_mentions
            exclusion = None
            if exclusion_only:
                exclusion = {
                    "reason": "no_computacional"
                    if coverage_exclusions
                    else "frase_de_exclusion",
                    "evidence": sorted({f"{item.path}:{item.line}" for item in exclusion_mentions}),
                    "phrases": sorted(
                        {item.exclusion for item in exclusion_mentions if item.exclusion}
                    ),
                }

            entry_norm = snapshots.get((norm.id, precepto.id)) or norm
            entry: dict[str, Any] = {
                "norm_id": norm.id,
                "norm_alias": norm.alias,
                "boe_id": norm.boe_id,
                "tax_year": norm.tax_year,
                "id": precepto.id,
                "kind": precepto.kind,
                "number": precepto.number,
                "title": precepto.title,
                "line_start": precepto.line_start,
                "line_end": precepto.line_end,
                "source_entry": entry_norm.id,
                "status": status,
                "apartados": [
                    {
                        "id": apartado,
                        "status": (
                            "formalizado"
                            if apartado in formalized
                            else "exclusion_justificada"
                            if apartado in excluded
                            else "declarado_sin_formalizar"
                            if apartado in declared
                            else "cita_sin_formalizar"
                            if apartado in cited
                            else "sin_evidencia"
                        ),
                        "evidence_precision": (
                            "apartado"
                            if apartado in formalized_explicit
                            else "articulo"
                            if apartado in formalized_wide
                            else None
                        ),
                        "formalized_in": sorted(
                            {f"{item.path}:{item.line}" for item in formalized.get(apartado, [])}
                        ),
                        "excluded_by": sorted(
                            {f"{item.path}:{item.line}" for item in excluded.get(apartado, [])}
                        ),
                        "declared_in": sorted(
                            {f"{item.path}:{item.line}" for item in declared.get(apartado, [])}
                        ),
                        "cited_in": sorted(
                            {f"{item.path}:{item.line}" for item in cited.get(apartado, [])}
                        ),
                    }
                    for apartado in apartados
                ],
                "gaps": gaps,
                "classification": {
                    key: value for key, value in classification.items() if not key.startswith("_")
                },
                "modules": sorted(
                    {item.module or item.path for item in precepto_mentions if item.zone != ZONE_TEST}
                ),
                "planned": planned_ids,
                "coverage": [
                    {
                        "line": row.line,
                        "status": row.status,
                        "module": row.module,
                        "notes": row.notes,
                    }
                    for row in coverage_rows
                ],
                "exclusion": exclusion,
                "review_required": False,
                "evidence": evidence,
                "apartados_faltantes": missing,
            }

            entry["review_required"] = bool(
                classification.get(GAP_AMBIGUITY)
                and (status in TICKET_STATUSES or status == STATUS_FORMALIZED)
            ) or any(event.review_required for event in incoming_for)

            if exclusion_only:
                excluded_entries.append(entry)
            if entry["review_required"] and status not in TICKET_STATUSES:
                review_entries.append(
                    {
                        "norm_id": norm.id,
                        "id": precepto.id,
                        "status": status,
                        "gaps": gaps,
                        "evidence": sorted(
                            {
                                f"{item.path}:{item.line}"
                                for item in precepto_mentions
                                if item.zone in FORMALIZING_ZONES
                            }
                        ),
                    }
                )

            precepto_entries.append(entry)

            wants_ticket = status in TICKET_STATUSES or (
                include_uncited and status == STATUS_UNCITED
            )
            if not wants_ticket:
                continue

            score, reasons = _priority(
                entry=entry,
                classification=classification,
                precepto_mentions=precepto_mentions,
                status=status,
            )
            tickets.append(
                {
                    "id": ticket_id_for(norm, precepto),
                    "ticket_type": "apartado" if status == STATUS_PARTIAL else "precepto",
                    "status": status,
                    "priority": _priority_label(score),
                    "priority_score": score,
                    "priority_reasons": reasons,
                    "depends_on": [],
                    "remisiones": [],
                    "gaps": gaps,
                    "review_required": entry["review_required"],
                    "apartados_faltantes": missing,
                    "apartados": entry["apartados"],
                    "modules": entry["modules"],
                    "evidence": evidence,
                    "planned": planned_ids,
                    "exclusion": None,
                    "norm": {
                        "id": norm.id,
                        "alias": norm.alias,
                        "boe_id": norm.boe_id,
                        "tax_year": norm.tax_year,
                        "commit": entry_norm.commit,
                        "sha256": entry_norm.sha256,
                        "local_path": entry_norm.local_path,
                    },
                    "precepto": {
                        "id": precepto.id,
                        "kind": precepto.kind,
                        "number": precepto.number,
                        "title": precepto.title,
                        "line_start": precepto.line_start,
                        "line_end": precepto.line_end,
                        "source_entry": entry["source_entry"],
                    },
                    "proposed_area": area_by_norm.get(norm.id),
                }
            )

    tickets = _dedupe_tickets(tickets)
    _resolve_dependencies(tickets, preceptos_by_norm, aliases)

    events_out = [_ticket_event(ticket) for ticket in tickets]
    events_out.sort(
        key=lambda event: (
            event["boe_id"] or "",
            event["article"] or "",
            event["payload"]["ticket"]["id"],
        )
    )

    counts = {
        "norms": len(norms),
        "preceptos": len(precepto_entries),
        "tickets": len(tickets),
        "formalizado": sum(1 for item in precepto_entries if item["status"] == STATUS_FORMALIZED),
        "formalizado_parcial": sum(
            1 for item in precepto_entries if item["status"] == STATUS_PARTIAL
        ),
        "declarado_sin_formalizar": sum(
            1 for item in precepto_entries if item["status"] == STATUS_DECLARED
        ),
        "cita_sin_formalizar": sum(
            1 for item in precepto_entries if item["status"] == STATUS_CITED
        ),
        "planificado": sum(1 for item in precepto_entries if item["status"] == STATUS_PLANNED),
        "exclusion_justificada": len(excluded_entries),
        "sin_citar": sum(1 for item in precepto_entries if item["status"] == STATUS_UNCITED),
        "review_required": sum(1 for item in precepto_entries if item["review_required"]),
        "unmatched_mentions": unmatched_mentions,
        "incoming_events": len(incoming),
    }

    return {
        "schema": SCHEMA,
        "generated_by": "scripts/lg_backlog.py",
        "norms": [
            {
                "id": norm.id,
                "alias": norm.alias,
                "boe_id": norm.boe_id,
                "tax_year": norm.tax_year,
                "commit": norm.commit,
                "sha256": norm.sha256,
                "role": norm.role,
                "preceptos_indexados": len(preceptos_by_norm.get(norm.id, [])),
            }
            for norm in norms
        ],
        "preceptos": precepto_entries,
        "tickets": tickets,
        "events": events_out,
        "review": review_entries,
        "incoming_events": {
            "received": len(incoming),
            "matched": _count_incoming_matched(incoming, precepto_entries, norms),
            "ignored": len(incoming) - _count_incoming_matched(incoming, precepto_entries, norms),
            "by_kind": _count_by_kind(incoming),
        },
        "counts": counts,
        "limits": _limits(preceptos_by_norm, norms, unmatched_mentions),
    }


def _count_incoming_matched(
    incoming: Sequence[IncomingEvent],
    precepto_entries: Sequence[dict[str, Any]],
    norms: Sequence[Norm],
) -> int:
    by_boe = {norm.boe_id: norm.id for norm in norms if norm.role == "base" and norm.boe_id}
    keys = {(entry["norm_id"], entry["id"]) for entry in precepto_entries}
    matched = 0
    for event in incoming:
        norm_id = by_boe.get(event.boe_id or "")
        if norm_id and (norm_id, event.article or "") in keys:
            matched += 1
    return matched


def _count_by_kind(events: Sequence[IncomingEvent]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for event in events:
        counts[event.kind] = counts.get(event.kind, 0) + 1
    return dict(sorted(counts.items()))


def _limits(
    preceptos_by_norm: dict[str, list[Precepto]],
    norms: Sequence[Norm],
    unmatched: int,
) -> list[str]:
    limits: list[str] = []
    for norm in norms:
        if norm.role != "base" or norm.path is None:
            continue
        if not preceptos_by_norm.get(norm.id):
            limits.append(
                f"{norm.id}: fuente sin índice de preceptos (estructura distinta a legalize-es)"
            )
    if unmatched:
        limits.append(
            f"{unmatched} menciones no atribuibles a una norma fijada (sin alias ni ámbito "
            "demostrable); no se reparten a la norma del módulo"
        )
    limits.append(
        "El grafo es de citas: una cita no demuestra que el módulo implemente el precepto; por "
        "eso solo formalizan las menciones dentro de un scope implementado."
    )
    limits.append(
        "Las dependencias son remisiones textuales: un ciclo entre dos artículos que se citan "
        "mutuamente se conserva tal cual."
    )
    limits.append(
        "Un precepto que ningún fichero del repo menciona no genera ticket salvo con "
        "--include-uncited: el backlog no inventa trabajo que ninguna oleada haya pedido."
    )
    return limits


_PRIORITY_LABELS = ((6, "alta"), (3, "media"))


def _priority_label(score: int) -> str:
    for threshold, label in _PRIORITY_LABELS:
        if score >= threshold:
            return label
    return "baja"


def _priority(
    entry: dict[str, Any],
    classification: dict[str, Any],
    precepto_mentions: Sequence[Mention],
    status: str,
) -> tuple[int, list[str]]:
    """Prioridad determinista del ticket, con sus motivos en texto."""
    score = 0
    reasons: list[str] = []
    if status == STATUS_PARTIAL:
        score += 2
        reasons.append("formalización parcial: hay apartados del precepto sin evidencia")
    if any(
        mention.zone in (ZONE_DECLARATION, ZONE_METADATA, ZONE_DOCSTRING)
        for mention in precepto_mentions
    ):
        score += 2
        reasons.append("el repo declara el precepto sin formalizarlo")
    if classification.get("_computable"):
        score += 2
        reasons.append("el texto contiene magnitudes computables")
    if sum(1 for mention in precepto_mentions if mention.zone != ZONE_TEST) > 1:
        score += 1
        reasons.append("citado por más de un módulo")
    if entry.get("coverage"):
        score += 1
        reasons.append("figura en docs/COVERAGE.md")
    if classification.get(GAP_CROSS_REFERENCE):
        score += 1
        reasons.append("es destino de remisiones de otros preceptos")
    if classification.get(GAP_AMBIGUITY):
        score += 1
        reasons.append("contiene fórmulas ambiguas que piden revisión")
    if status == STATUS_UNCITED:
        score -= 2
        reasons.append("ningún fichero del repo lo menciona (solo con --include-uncited)")
    if classification.get(GAP_PROCEDURE) and not classification.get("_computable"):
        score -= 1
        reasons.append("es un precepto procedimental sin magnitudes")
    if not reasons:
        reasons.append("sin señal de prioridad")
    return score, reasons


def ticket_id_for(norm: Norm, precepto: Precepto) -> str:
    """Id estable del ticket: `LG19-<ALIAS>-<precepto>`."""
    alias = re.sub(r"[^A-Z0-9]+", "-", norm.alias.upper()).strip("-")
    return f"LG19-{alias}-{precepto.id}"


def _dedupe_tickets(tickets: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Un ticket por (norma, precepto); el resto se funde en el primero."""
    merged: dict[tuple[str, str], dict[str, Any]] = {}
    for ticket in tickets:
        key = (ticket["norm"]["id"], ticket["precepto"]["id"])
        if key not in merged:
            merged[key] = ticket
            continue
        current = merged[key]
        current["evidence"] = sorted(set(current["evidence"]) | set(ticket["evidence"]))
        current["modules"] = sorted(set(current["modules"]) | set(ticket["modules"]))
        current["planned"] = sorted(set(current["planned"]) | set(ticket["planned"]))
        current["review_required"] = current["review_required"] or ticket["review_required"]
        if ticket["priority_score"] > current["priority_score"]:
            current["priority_score"] = ticket["priority_score"]
            current["priority"] = ticket["priority"]
            current["priority_reasons"] = ticket["priority_reasons"]
    return [merged[key] for key in sorted(merged, key=lambda item: merged[item]["id"])]


def _resolve_dependencies(
    tickets: list[dict[str, Any]],
    preceptos_by_norm: dict[str, list[Precepto]],
    aliases: dict[str, str],
) -> None:
    """Rellena `depends_on` y `remisiones` con las citas del texto de cada precepto."""
    by_key: dict[tuple[str, str], dict[str, Any]] = {
        (ticket["norm"]["id"], ticket["precepto"]["id"]): ticket for ticket in tickets
    }
    for ticket in tickets:
        norm_id = ticket["norm"]["id"]
        precepto_id = ticket["precepto"]["id"]
        target = next(
            (item for item in preceptos_by_norm.get(norm_id, []) if item.id == precepto_id),
            None,
        )
        if target is None:
            continue
        seen: set[str] = set()
        dependencies: list[str] = []
        remisiones: list[dict[str, Any]] = []
        for ref in extract_refs(target.text).refs:
            if ref.id == precepto_id or ref.id in seen:
                continue
            seen.add(ref.id)
            dep_norm, confidence = _norm_for_ref(target.text, ref.position, aliases, norm_id)
            if dep_norm is None:
                remisiones.append(
                    {
                        "target": f"?#{ref.id}",
                        "ticket": None,
                        "reason": confidence or "sin_norma",
                    }
                )
                continue
            dep_ticket = by_key.get((dep_norm, ref.id))
            remisiones.append(
                {
                    "target": f"{dep_norm}#{ref.id}",
                    "ticket": dep_ticket["id"] if dep_ticket else None,
                    "reason": None if dep_ticket else "sin_ticket",
                }
            )
            if dep_ticket and dep_ticket["id"] not in dependencies:
                dependencies.append(dep_ticket["id"])
        ticket["depends_on"] = sorted(dependencies)
        ticket["remisiones"] = sorted(remisiones, key=lambda item: item["target"])


def _ticket_event(ticket: dict[str, Any]) -> dict[str, Any]:
    """Evento del contrato común a partir de un ticket."""
    return {
        "kind": EVENT_KIND,
        "boe_id": ticket["norm"]["boe_id"],
        "article": ticket["precepto"]["id"],
        "tax_year": ticket["norm"]["tax_year"],
        "source_commit": ticket["norm"]["commit"],
        "evidence": list(ticket["evidence"]),
        "review_required": bool(ticket["review_required"]),
        "payload": {
            "schema": TICKET_SCHEMA,
            "ticket": ticket,
        },
    }


# --------------------------------------------------------------------------------------
# API pública
# --------------------------------------------------------------------------------------


def run(root: Path, events: list[dict] | None = None) -> list[dict]:
    """Eventos `backlog` del inventario. Offline y sin escribir nada.

    Cada evento es un ticket de Planner deduplicado. El inventario completo está en
    `build_inventory`; `tickets` devuelve solo la lista de tickets.
    """
    return build_inventory(Path(root), events or [])["events"]


def tickets(root: Path, events: list[dict] | None = None, include_uncited: bool = False) -> list[dict]:
    """Tickets de Planner del inventario, sin envolverlos en eventos."""
    return build_inventory(Path(root), events or [], include_uncited=include_uncited)["tickets"]


def inventory(
    root: Path, events: list[dict] | None = None, include_uncited: bool = False
) -> dict[str, Any]:
    """Inventario completo (preceptos, tickets, eventos y contadores)."""
    return build_inventory(Path(root), events or [], include_uncited=include_uncited)


# --------------------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------------------


def _load_events(path: str | None) -> list[dict]:
    if not path:
        return []
    if path == "-":
        try:
            data = json.load(sys.stdin)
        except ValueError as error:
            raise SystemExit(_usage_error(f"eventos ilegibles en stdin: {error}"))
    else:
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            raise SystemExit(_usage_error(f"eventos ilegibles en {path}: {error}"))
    if isinstance(data, dict):
        data = data.get("events") or []
    if not isinstance(data, list):
        raise SystemExit(_usage_error("el fichero de eventos debe ser una lista JSON"))
    return [item for item in data if isinstance(item, dict)]


def _usage_error(message: str) -> int:
    print(message, file=sys.stderr)
    return 2


def _dump(data: Any, pretty: bool) -> None:
    print(
        json.dumps(
            data,
            ensure_ascii=False,
            indent=2 if pretty else None,
            sort_keys=False,
        )
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_backlog.py",
        description="Inventario normativo por artículo y apartado y backlog del Planner (LG19).",
    )
    parser.add_argument(
        "command",
        nargs="?",
        default="run",
        choices=("run", "inventory", "tickets"),
        help="run: eventos (por defecto); inventory: inventario completo; tickets: solo tickets",
    )
    parser.add_argument(
        "--root", default=".", help="raíz del repo (por defecto, el directorio actual)"
    )
    parser.add_argument(
        "--events", default=None, help="JSON con eventos de otros módulos lg_* ('-' para stdin)"
    )
    parser.add_argument("--pretty", action="store_true", help="JSON con indentación")
    parser.add_argument(
        "--include-uncited",
        action="store_true",
        help="genera tickets también para preceptos que ningún fichero del repo menciona",
    )
    parser.add_argument(
        "--fail-on-review",
        action="store_true",
        help="sale con 1 si algún evento devuelto tiene review_required",
    )
    parser.add_argument(
        "--fail-on-gaps",
        action="store_true",
        help="sale con 1 si hay tickets (huecos de formalización)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    if not root.is_dir():
        return _usage_error(f"raíz inexistente: {root}")
    try:
        events = _load_events(args.events)
    except SystemExit as error:
        return int(error.code) if isinstance(error.code, int) else 2
    data = build_inventory(root, events, include_uncited=args.include_uncited)
    if args.command == "inventory":
        output: Any = data
    elif args.command == "tickets":
        output = data["tickets"]
    else:
        output = data["events"]
    _dump(output, args.pretty)
    if args.command == "run":
        if args.fail_on_review and any(event["review_required"] for event in data["events"]):
            return 1
        if args.fail_on_gaps and data["tickets"]:
            return 1
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
