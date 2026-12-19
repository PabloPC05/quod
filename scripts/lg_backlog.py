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

Cobertura medida (ronda 2)
--------------------------
`cobertura` no devuelve eventos: mide el inventario y publica, por norma, artículo y apartado,
**seis ejes separados** —cita, implementación parcial, completa, exclusión, ambigüedad y
validación— con **denominador explícito**, evidencia `fichero:línea` y límites. Los cuatro
primeros forman el eje de formalización, que es excluyente y exhaustivo sobre las unidades
indexadas (`planificado` y `sin_evidencia` completan la suma); ambigüedad y validación son ejes
propios que nunca se suman al de formalización.

- **Denominador.** Solo las fuentes base con índice suman unidades: una instantánea (`snapshot_of`)
  o una histórica (`historical_of`) no duplica preceptos; su redacción se atribuye a la fuente base
  (`source_entry`) y `instantaneas[]` publica los duplicados evitados.
- **Cita ancha.** `completa` incluye la evidencia de artículo entero; `completa estricta` exige
  evidencia de apartado en todos los apartados computables y es la tasa que no se puede inflar
  citando `art. N`.
- **Validación.** Se lee de `docs/COVERAGE.md` (con apartados y Golden AEAT) y no se deduce de la
  formalización; una fila que no resuelve a un precepto no acredita nada y se publica con su motivo.
- **Invariantes.** Los ejes deben sumar el denominador y ninguna unidad `completa`/`parcial` puede
  quedarse sin evidencia; si un invariante falla, la CLI sale con `1`.

```bash
python3 scripts/lg_backlog.py cobertura --root . --pretty
python3 scripts/lg_backlog.py cobertura --root . --nivel articulo --norma LIRPF_35_2006
python3 scripts/lg_backlog.py cobertura --root . --nivel todo --limite 500
python3 scripts/lg_backlog.py cobertura --root . --fail-under-completa 0.05
```

La documentación de la medición está en `docs/lg_cobertura.md` y las decisiones de la ronda 2 en
`docs/lg_cobertura_r2.md`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Sequence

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
    article_label: str = ""
    golden: int | None = None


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
        golden_index = columns.index("golden aeat") if "golden aeat" in columns else None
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
        golden: int | None = None
        if golden_index is not None and golden_index < len(cells):
            golden = _golden_count(cells[golden_index])
        rows.append(
            CoverageRow(
                line=position + 1,
                norm_id=norm_id,
                norm_label=norm_label,
                refs=refs,
                module=module,
                status=status,
                notes=notes,
                article_label=cells[article_index],
                golden=golden,
            )
        )
    return rows


def _golden_count(cell: str) -> int | None:
    """Casos Golden AEAT de una celda: `2` → 2; una celda vacía o no numérica → `None`."""
    match = re.search(r"\d+", strip_accents(cell).strip("`"))
    return int(match.group(0)) if match else None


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
# Cobertura: métricas con denominador, evidencia y límites
# --------------------------------------------------------------------------------------

COBERTURA_SCHEMA = "quod.lg.cobertura/1"

# Eje de formalización: excluyente y exhaustivo sobre las unidades indexadas. `cita` agrupa el
# estado `declarado_sin_formalizar` del inventario (una declaración es una cita declarativa) y el
# desglose por estado se publica aparte para no perder información.
COB_COMPLETA = "completa"
COB_PARCIAL = "parcial"
COB_CITA = "cita"
COB_EXCLUSION = "exclusion"
COB_PLANIFICADO = "planificado"
COB_SIN_EVIDENCIA = "sin_evidencia"

COBERTURA_EJES = (
    COB_COMPLETA,
    COB_PARCIAL,
    COB_CITA,
    COB_EXCLUSION,
    COB_PLANIFICADO,
    COB_SIN_EVIDENCIA,
)

_EJE_POR_ESTADO = {
    STATUS_FORMALIZED: COB_COMPLETA,
    STATUS_PARTIAL: COB_PARCIAL,
    STATUS_CITED: COB_CITA,
    STATUS_DECLARED: COB_CITA,
    STATUS_EXCLUDED: COB_EXCLUSION,
    STATUS_PLANNED: COB_PLANIFICADO,
    STATUS_UNCITED: COB_SIN_EVIDENCIA,
}

# Estado de un apartado en el inventario → eje de cobertura del apartado.
_EJE_APARTADO = {
    "formalizado": COB_COMPLETA,
    "cita_sin_formalizar": COB_CITA,
    "declarado_sin_formalizar": COB_CITA,
    "exclusion_justificada": COB_EXCLUSION,
    "sin_evidencia": COB_SIN_EVIDENCIA,
}

COBERTURA_NIVELES = ("norma", "articulo", "apartado", "todo")

# De más conservador a más fuerte: cuando dos filas de `COVERAGE.md` tocan la misma unidad, gana la
# más débil. Una métrica de cobertura nunca sube el estado que el repo declara.
_VALIDACION_ORDEN = ("pendiente", "en_curso", "contrastado", "auditado", "validado_aeat")

_EVIDENCIA_MUESTRA = 5
_EJEMPLOS_INCONSISTENCIA = 20
_RANGO_RE = re.compile(r"(?P<ini>\d{1,3})\s*[–—−-]\s*(?P<fin>\d{1,3})")
_RANGO_MAX = 60


def _tasa(numerador: int, denominador: int, denominador_id: str) -> dict[str, Any]:
    """Tasa con su numerador y su denominador a la vista; sin denominador no hay valor."""
    return {
        "valor": round(numerador / denominador, 4) if denominador else None,
        "numerador": numerador,
        "denominador": denominador,
        "denominador_id": denominador_id,
    }


def _referencias_de_fila(row: CoverageRow) -> tuple[list[Ref], list[str], list[str]]:
    """Referencias de una fila de `COVERAGE.md` con los rangos expandidos.

    Devuelve `(referencias, notas, motivos_de_no_expansion)`. Solo se expande el rango numérico
    (`Arts. 22–24` → `art-22`, `art-23`, `art-24`) y **solo** cuando la fila nombra una única
    norma: en una fila de dos normas (`Arts. 99–101 LIRPF; 74–112 RIRPF`) no se adivina a cuál
    pertenece cada tramo y se deja fuera, con su motivo.
    """

    referencias: list[Ref] = [
        Ref(ref.kind, ref.number, tuple(ref.apartados), ref.position) for ref in row.refs
    ]
    notas: list[str] = []
    motivos: list[str] = []
    etiqueta = row.article_label or ""
    if "/" in row.norm_label:
        if _RANGO_RE.search(etiqueta):
            motivos.append(f"etiqueta_multinorma_no_expandida:{etiqueta}")
        return referencias, notas, motivos
    for match in _RANGO_RE.finditer(etiqueta):
        inicio = int(match.group("ini"))
        fin = int(match.group("fin"))
        if fin < inicio or fin - inicio > _RANGO_MAX:
            motivos.append(f"rango_no_expandido:{match.group(0).strip()}")
            continue
        for numero in range(inicio, fin + 1):
            candidato = Ref("art", str(numero))
            if not any(
                existente.id == candidato.id and not existente.apartados
                for existente in referencias
            ):
                referencias.append(candidato)
        notas.append(f"rango_expandido:art-{inicio}..art-{fin}")
    return referencias, notas, motivos


def _rango_validacion(estado: str) -> int:
    """Fuerza relativa de un estado de validación; lo desconocido pesa como lo más débil."""
    return (
        _VALIDACION_ORDEN.index(estado)
        if estado in _VALIDACION_ORDEN
        else len(_VALIDACION_ORDEN)
    )


def _indice_validacion(
    rows: Sequence[CoverageRow],
) -> tuple[
    dict[tuple[str, str], dict[str, Any]],
    dict[tuple[str, str, str], dict[str, Any]],
    dict[str, Any],
]:
    """Validación declarada en `docs/COVERAGE.md`, por precepto y por apartado.

    La validación se lee de la fila: una fila con apartados (`Art. 4.2`) valida esos apartados y
    una fila sin apartados (`Art. 12`) valida el precepto entero. Una fila que no resuelve a
    ninguna referencia no valida nada y se publica con su motivo en el resumen.
    """

    por_unidad: dict[tuple[str, str], dict[str, Any]] = {}
    por_apartado: dict[tuple[str, str, str], dict[str, Any]] = {}
    resumen: dict[str, Any] = {
        "filas": len(rows),
        "filas_sin_unidades": [],
        "etiquetas_multinorma": [],
        "rangos_expandidos": 0,
        "filas_sin_norma": 0,
        "golden_casos": 0,
    }

    def _registrar(
        almacen: dict[Any, dict[str, Any]],
        clave: Any,
        row: CoverageRow,
        preciso: bool,
    ) -> None:
        entrada = almacen.setdefault(
            clave, {"estado": row.status or "desconocido", "lineas": [], "golden": None}
        )
        if _rango_validacion(row.status) < _rango_validacion(entrada["estado"]):
            entrada["estado"] = row.status
        if row.line not in entrada["lineas"]:
            entrada["lineas"].append(row.line)
        if row.golden is not None:
            entrada["golden"] = max(entrada["golden"] or 0, row.golden)
        entrada["por_apartado"] = bool(entrada.get("por_apartado")) or preciso

    for row in rows:
        if row.norm_id is None:
            resumen["filas_sin_norma"] += 1
            continue
        resumen["golden_casos"] += row.golden or 0
        referencias, notas, motivos = _referencias_de_fila(row)
        resumen["rangos_expandidos"] += len(notas)
        resumen["etiquetas_multinorma"].extend(motivos)
        if not referencias:
            resumen["filas_sin_unidades"].append(
                {
                    "linea": row.line,
                    "norma": row.norm_label,
                    "etiqueta": row.article_label,
                    "estado": row.status,
                    "motivo": motivos[0] if motivos else "etiqueta_sin_preceptos_interpretables",
                }
            )
            continue
        for ref in referencias:
            _registrar(por_unidad, (row.norm_id, ref.id), row, bool(ref.apartados))
            for apartado in ref.apartados:
                _registrar(por_apartado, (row.norm_id, ref.id, apartado), row, True)
    return por_unidad, por_apartado, resumen


def _precision_de_formalizacion(entry: dict[str, Any]) -> str | None:
    """`apartado` si toda la evidencia formaliza por apartado, `articulo` si toda es ancha."""
    precisiones = {
        apartado["evidence_precision"]
        for apartado in entry.get("apartados") or []
        if apartado.get("evidence_precision")
    }
    if not precisiones:
        return None
    if precisiones == {"apartado"}:
        return "apartado"
    if precisiones == {"articulo"}:
        return "articulo"
    return "mixto"


def _evidencia_muestra(items: Iterable[str]) -> list[str]:
    """Primeras `_EVIDENCIA_MUESTRA` evidencias de una unidad, ordenadas y sin repetir."""
    return sorted({item for item in items if item})[:_EVIDENCIA_MUESTRA]


def _acumulador() -> dict[str, Any]:
    """Contadores de una norma o del total."""
    return {
        "preceptos": 0,
        "preceptos_computables": 0,
        "apartados": 0,
        "apartados_computables": 0,
        "por_eje": {eje: 0 for eje in COBERTURA_EJES},
        "por_estado_inventario": {},
        "apartados_por_eje": {eje: 0 for eje in COBERTURA_EJES},
        "precision": {
            "completa": {"apartado": 0, "articulo": 0, "mixto": 0},
            "parcial": {"apartado": 0, "articulo": 0, "mixto": 0},
        },
        "ambiguedad": 0,
        "planificado": 0,
        "validacion": {},
        "golden": 0,
        "evidencia_muestra": {},
    }


def _sumar_ambito(ambito: dict[str, Any], unidad: dict[str, Any]) -> None:
    """Suma una unidad al acumulador de una norma o del total."""
    ambito["preceptos"] += 1
    ambito["por_eje"][unidad["eje"]] += 1
    estado = unidad["estado_inventario"]
    ambito["por_estado_inventario"][estado] = ambito["por_estado_inventario"].get(estado, 0) + 1
    if unidad["eje"] != COB_EXCLUSION:
        ambito["preceptos_computables"] += 1
    if unidad["eje"] == COB_PLANIFICADO:
        ambito["planificado"] += 1
    if unidad["eje"] in (COB_COMPLETA, COB_PARCIAL) and unidad["precision"]:
        ambito["precision"][unidad["eje"]][unidad["precision"]] += 1
    if unidad["ambiguedad"]:
        ambito["ambiguedad"] += 1
    for apartado in unidad["apartados"]:
        ambito["apartados"] += 1
        ambito["apartados_por_eje"][apartado["eje"]] += 1
        if apartado["eje"] != COB_EXCLUSION:
            ambito["apartados_computables"] += 1
    if unidad["validacion"]:
        estado_validacion = unidad["validacion"]["estado"]
        ambito["validacion"][estado_validacion] = (
            ambito["validacion"].get(estado_validacion, 0) + 1
        )
        ambito["golden"] += unidad["validacion"].get("golden") or 0
    else:
        ambito["validacion"]["sin_declaracion"] = (
            ambito["validacion"].get("sin_declaracion", 0) + 1
        )
    muestras = ambito["evidencia_muestra"].setdefault(unidad["eje"], set())
    for item in unidad["evidencia"].get(unidad["eje"]) or []:
        muestras.add(item)


def _serializar_ambito(ambito: dict[str, Any]) -> dict[str, Any]:
    """Acumulador listo para JSON: conjuntos a listas ordenadas y tasas con denominador."""
    completo = ambito["por_eje"][COB_COMPLETA]
    return {
        "preceptos": ambito["preceptos"],
        "preceptos_computables": ambito["preceptos_computables"],
        "apartados": ambito["apartados"],
        "apartados_computables": ambito["apartados_computables"],
        "por_eje": dict(ambito["por_eje"]),
        "por_estado_inventario": dict(sorted(ambito["por_estado_inventario"].items())),
        "apartados_por_eje": dict(ambito["apartados_por_eje"]),
        "precision": {clave: dict(valor) for clave, valor in ambito["precision"].items()},
        "ambiguedad": ambito["ambiguedad"],
        "validacion": dict(sorted(ambito["validacion"].items())),
        "golden": ambito["golden"],
        "tasas": {
            "completa_preceptos": _tasa(
                completo, ambito["preceptos_computables"], "preceptos_computables"
            ),
            "completa_apartados": _tasa(
                ambito["apartados_por_eje"][COB_COMPLETA],
                ambito["apartados_computables"],
                "apartados_computables",
            ),
            "cita_preceptos": _tasa(
                ambito["por_eje"][COB_CITA],
                ambito["preceptos_computables"],
                "preceptos_computables",
            ),
        },
        "evidencia_muestra": {
            eje: sorted(items) for eje, items in sorted(ambito["evidencia_muestra"].items())
        },
    }


def _unidad_de_cobertura(
    entry: dict[str, Any],
    validacion: dict[str, Any] | None,
    validacion_apartados: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Una unidad del inventario vista por los seis ejes, con su evidencia."""
    apartados = []
    for apartado in entry.get("apartados") or []:
        declarado = validacion_apartados.get(apartado["id"])
        apartados.append(
            {
                "id": apartado["id"],
                "estado": apartado["status"],
                "eje": _EJE_APARTADO.get(apartado["status"], COB_SIN_EVIDENCIA),
                "precision": apartado.get("evidence_precision"),
                "evidencia": _evidencia_muestra(apartado.get("formalized_in") or []),
                "validacion": declarado["estado"] if declarado else None,
            }
        )
    eje = _EJE_POR_ESTADO.get(entry["status"], COB_SIN_EVIDENCIA)
    evidencia: dict[str, list[str]] = {}
    if eje == COB_COMPLETA:
        evidencia[COB_COMPLETA] = sorted(
            {
                item
                for apartado in entry.get("apartados") or []
                if apartado["status"] == "formalizado"
                for item in apartado.get("formalized_in") or []
            }
        )
    elif eje == COB_PARCIAL:
        evidencia[COB_PARCIAL] = sorted(
            {
                item
                for apartado in entry.get("apartados") or []
                if apartado["status"] == "formalizado"
                for item in apartado.get("formalized_in") or []
            }
        )
    elif eje == COB_EXCLUSION:
        evidencia[COB_EXCLUSION] = sorted(
            {
                item
                for apartado in entry.get("apartados") or []
                if apartado["status"] == "exclusion_justificada"
                for item in apartado.get("excluded_by") or []
            }
        )
        if not evidencia[COB_EXCLUSION]:
            evidencia[COB_EXCLUSION] = list(entry.get("evidence") or [])[:1]
    else:
        evidencia[eje] = list(entry.get("evidence") or [])
    return {
        "norm_id": entry["norm_id"],
        "id": entry["id"],
        "titulo": entry.get("title") or "",
        "eje": eje,
        "estado_inventario": entry["status"],
        "precision": (
            _precision_de_formalizacion(entry)
            if eje in (COB_COMPLETA, COB_PARCIAL)
            else None
        ),
        "apartados": apartados,
        "ambiguedad": GAP_AMBIGUITY in (entry.get("gaps") or []),
        "validacion": validacion,
        "evidencia": evidencia,
        "source_entry": entry.get("source_entry"),
    }


def _medicion_huella(payload: dict[str, Any]) -> str:
    """Huella determinista de una sección publicada: dos ejecuciones iguales, misma huella."""
    canonico = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonico.encode("utf-8")).hexdigest()


def _fuentes_huella(fuentes: Sequence[dict[str, Any]]) -> str:
    """Huella de las fuentes fijadas que entran en el denominador."""
    lineas = [
        "|".join(
            [
                str(fuente["id"]),
                str(fuente["rol"]),
                str(fuente["sha256"] or ""),
                str(fuente["commit"] or ""),
                str(fuente["preceptos_indexados"]),
            ]
        )
        for fuente in fuentes
    ]
    return hashlib.sha256("\n".join(sorted(lineas)).encode("utf-8")).hexdigest()


def build_cobertura(
    root: Path,
    events: Sequence[dict] | None = None,
    *,
    include_uncited: bool = False,
    nivel: str = "norma",
    norma: str | None = None,
    limite: int = 0,
) -> dict[str, Any]:
    """Métricas de cobertura por norma, artículo y apartado, con denominador y evidencia.

    Se apoya en `build_inventory` (una sola lectura del corpus) y en las filas de
    `docs/COVERAGE.md` para el eje de validación. No escribe, no descarga y no ejecuta Catala.
    """
    if nivel not in COBERTURA_NIVELES:
        raise ValueError(f"nivel desconocido: {nivel}")
    root = Path(root)
    inventario = build_inventory(root, list(events or []), include_uncited=include_uncited)
    normas = load_manifest(root)
    alias = alias_index(normas, _fragment_aliases(root))
    validacion_unidades, validacion_apartados, validacion_resumen = _indice_validacion(
        parse_coverage(root, alias)
    )

    total = _acumulador()
    por_norma: list[dict[str, Any]] = []
    acumuladores: dict[str, dict[str, Any]] = {}
    unidades: list[dict[str, Any]] = []
    for entry in inventario["preceptos"]:
        norm_id = entry["norm_id"]
        clave = (norm_id, entry["id"])
        declarada = validacion_unidades.get(clave)
        apartados_validados = {
            apartado: validacion_apartados[(norm_id, entry["id"], apartado)]
            for apartado in (item["id"] for item in entry.get("apartados") or [])
            if (norm_id, entry["id"], apartado) in validacion_apartados
        }
        unidad = _unidad_de_cobertura(entry, declarada, apartados_validados)
        unidades.append(unidad)
        acumulador = acumuladores.setdefault(norm_id, _acumulador())
        _sumar_ambito(acumulador, unidad)
        _sumar_ambito(total, unidad)

    for norm in normas:
        if norm.id not in acumuladores:
            continue
        por_norma.append(
            {
                "norm_id": norm.id,
                "alias": norm.alias,
                "boe_id": norm.boe_id,
                "tax_year": norm.tax_year,
                "rol": norm.role,
                **_serializar_ambito(acumuladores[norm.id]),
            }
        )

    preceptos = total["preceptos"]
    apartados = total["apartados"]
    indexados = {
        item["id"]: item["preceptos_indexados"] for item in inventario["norms"]
    }
    excluidos = total["por_eje"][COB_EXCLUSION]
    apartados_excluidos = total["apartados_por_eje"][COB_EXCLUSION]
    completas = total["por_eje"][COB_COMPLETA]
    completas_estrictas = total["precision"][COB_COMPLETA]["apartado"]

    fuentes = [
        {
            "id": norm.id,
            "alias": norm.alias,
            "rol": norm.role,
            "snapshot_of": norm.snapshot_of,
            "historical_of": norm.historical_of,
            "sha256": norm.sha256,
            "commit": norm.commit,
            "preceptos_indexados": indexados.get(norm.id, 0),
            "suma_al_denominador": norm.role == "base" and indexados.get(norm.id, 0) > 0,
            "motivo": (
                "fuente_base_con_indice"
                if norm.role == "base" and indexados.get(norm.id, 0) > 0
                else "fuente_base_sin_indice"
                if norm.role == "base"
                else f"{norm.role}_no_suma"
            ),
        }
        for norm in normas
    ]

    instantaneas = []
    duplicados_evitados = 0
    for norm in normas:
        if norm.role == "base":
            continue
        atribuidos = sorted(
            {
                f"{entry['norm_id']}#{entry['id']}"
                for entry in inventario["preceptos"]
                if entry.get("source_entry") == norm.id
            }
        )
        duplicados_evitados += len(atribuidos)
        instantaneas.append(
            {
                "id": norm.id,
                "rol": norm.role,
                "snapshot_of": norm.snapshot_of,
                "historical_of": norm.historical_of,
                "use_for": list(norm.use_for),
                "preceptos_atribuidos": atribuidos,
                "suma_al_denominador": False,
                "motivo": (
                    "su redacción se atribuye a la fuente base sin sumar una segunda unidad"
                ),
            }
        )

    inconsistencias = _inconsistencias_cobertura(unidades, validacion_resumen)

    denominadores = {
        "normas_fijadas": len(normas),
        "normas_en_el_denominador": sum(1 for fuente in fuentes if fuente["suma_al_denominador"]),
        "preceptos": preceptos,
        "preceptos_computables": preceptos - excluidos,
        "preceptos_excluidos": excluidos,
        "apartados": apartados,
        "apartados_computables": apartados - apartados_excluidos,
        "apartados_excluidos": apartados_excluidos,
        "unidades_por_nivel": {
            "norma": len(por_norma),
            "articulo": preceptos,
            "apartado": apartados,
        },
        "instantaneas_no_contadas": len(instantaneas),
        "duplicados_evitados": duplicados_evitados,
    }

    tasas = {
        "completa_preceptos": _tasa(completas, preceptos, "preceptos_indexados"),
        "completa_preceptos_computables": _tasa(
            completas, preceptos - excluidos, "preceptos_computables"
        ),
        "completa_estricta_preceptos": _tasa(
            completas_estrictas, preceptos - excluidos, "preceptos_computables"
        ),
        "parcial_preceptos": _tasa(
            total["por_eje"][COB_PARCIAL], preceptos - excluidos, "preceptos_computables"
        ),
        "cita_preceptos": _tasa(
            total["por_eje"][COB_CITA], preceptos - excluidos, "preceptos_computables"
        ),
        "exclusion_preceptos": _tasa(excluidos, preceptos, "preceptos_indexados"),
        "planificado_preceptos": _tasa(
            total["por_eje"][COB_PLANIFICADO], preceptos - excluidos, "preceptos_computables"
        ),
        "sin_evidencia_preceptos": _tasa(
            total["por_eje"][COB_SIN_EVIDENCIA], preceptos, "preceptos_indexados"
        ),
        "completa_apartados": _tasa(
            total["apartados_por_eje"][COB_COMPLETA],
            apartados - apartados_excluidos,
            "apartados_computables",
        ),
        "completa_apartados_indexados": _tasa(
            total["apartados_por_eje"][COB_COMPLETA], apartados, "apartados_indexados"
        ),
        "ambiguedad_preceptos": _tasa(
            total["ambiguedad"], preceptos - excluidos, "preceptos_computables"
        ),
        "validado_aeat_preceptos": _tasa(
            total["validacion"].get("validado_aeat", 0), preceptos, "preceptos_indexados"
        ),
    }

    ambiguedad = {
        "preceptos": total["ambiguedad"],
        "apartados_en_preceptos_ambiguos": sum(
            len(unidad["apartados"]) for unidad in unidades if unidad["ambiguedad"]
        ),
        "por_eje": _contar(unidades, lambda unidad: unidad["ambiguedad"], "eje"),
        "tasa": tasas["ambiguedad_preceptos"],
        "regla": (
            "una ambigüedad no formaliza ni excluye por sí sola: sube review_required del ticket "
            "y se mide aparte del eje de formalización"
        ),
    }

    validacion = {
        "por_estado": total["validacion"],
        "apartados_declarados": len(validacion_apartados),
        "filas": validacion_resumen["filas"],
        "filas_sin_unidades": validacion_resumen["filas_sin_unidades"],
        "filas_sin_norma": validacion_resumen["filas_sin_norma"],
        "etiquetas_multinorma": sorted(set(validacion_resumen["etiquetas_multinorma"])),
        "rangos_expandidos": validacion_resumen["rangos_expandidos"],
        "golden_aeat": {
            "casos_declarados": validacion_resumen["golden_casos"],
            "unidades_con_golden": sum(
                1 for unidad in unidades if (unidad["validacion"] or {}).get("golden")
            ),
        },
        "tasa_validado_aeat": tasas["validado_aeat_preceptos"],
        "regla": (
            "la validación se declara en docs/COVERAGE.md y no se deduce de la formalización: "
            "`auditado` o `validado_aeat` sin fila no existen, y una unidad formalizada sin fila "
            "sigue `sin_declaracion`"
        ),
    }

    formalizacion = {
        "por_eje": dict(total["por_eje"]),
        "por_estado_inventario": dict(sorted(total["por_estado_inventario"].items())),
        "precision": {clave: dict(valor) for clave, valor in total["precision"].items()},
        "tickets": inventario["counts"]["tickets"],
        "review_required": inventario["counts"].get("review_required", 0),
    }

    invariantes = _invariantes_cobertura(
        total=total,
        preceptos=preceptos,
        apartados=apartados,
        unidades=unidades,
    )

    limite = max(0, int(limite))
    detalle: dict[str, Any] = {
        "nivel": nivel,
        "filtro_norma": norma,
        "limite": limite,
        "truncado": False,
        "nota_filtro": (
            "el filtro de norma recorta las listas de detalle; los totales y las tasas siguen "
            "siendo del corpus entero"
        ),
    }
    seleccion = [
        unidad
        for unidad in unidades
        if norma is None or unidad["norm_id"] == norma
    ]
    if nivel in ("articulo", "todo"):
        filas = [_fila_articulo(unidad) for unidad in seleccion]
        if limite:
            detalle["truncado"] = len(filas) > limite
            filas = filas[:limite]
        detalle["por_articulo"] = filas
    if nivel in ("apartado", "todo"):
        filas_apartado = [
            {
                "norm_id": unidad["norm_id"],
                "precepto": unidad["id"],
                "apartado": apartado["id"],
                "estado": apartado["estado"],
                "eje": apartado["eje"],
                "precision": apartado["precision"],
                "validacion": apartado["validacion"],
                "evidencia": apartado["evidencia"],
            }
            for unidad in seleccion
            for apartado in unidad["apartados"]
        ]
        if limite:
            detalle["truncado"] = detalle["truncado"] or len(filas_apartado) > limite
            filas_apartado = filas_apartado[:limite]
        detalle["por_apartado"] = filas_apartado

    if norma is not None:
        por_norma = [fila for fila in por_norma if fila["norm_id"] == norma]

    limites = list(inventario["limits"])
    limites.extend(
        [
            "El denominador son las unidades indexadas de las fuentes base fijadas: una "
            "instantánea (snapshot_of) o una histórica (historical_of) no suma una segunda "
            "unidad; su redacción se atribuye a la fuente base y queda listada en `instantaneas`.",
            f"`completa` es el `formalizado` del inventario: {completas} preceptos, de los que "
            f"{completas_estrictas} se sostienen con evidencia de apartado y "
            f"{completas - completas_estrictas} (o mixta) incluyen al menos una cita ancha de "
            "artículo entero. La tasa conservadora es `completa_estricta_preceptos`.",
            "La validación (`auditado`, `validado_aeat`) no se deduce de la formalización ni la "
            "formalización de la validación: se leen de filas distintas y se publican en ejes "
            "distintos.",
            "Una fila de `docs/COVERAGE.md` que no resuelve a ningún precepto no acredita nada: se "
            "publica en `validacion.filas_sin_unidades` con su motivo (rango multinorma o "
            "etiqueta no interpretable) en lugar de atribuirse a la norma más probable.",
            "La ambigüedad se detecta por fórmulas del texto legal (`podrá`, `en su caso`, "
            "`reglamentariamente`…): mide revisión pendiente, no imposibilidad de modelar.",
            "El eje de formalización de un apartado es el del inventario; `completa` de un "
            "precepto exige que todos sus apartados computables tengan evidencia de "
            "formalización, no que la evidencia sea bonita.",
        ]
    )

    return {
        "schema": COBERTURA_SCHEMA,
        "generated_by": "scripts/lg_backlog.py",
        "denominadores": denominadores,
        "formalizacion": formalizacion,
        "ambiguedad": ambiguedad,
        "validacion": validacion,
        "tasas": tasas,
        "por_norma": por_norma,
        "fuentes": fuentes,
        "instantaneas": instantaneas,
        "inconsistencias": inconsistencias,
        "invariantes": invariantes,
        "huella": {
            "fuentes": _fuentes_huella(fuentes),
            "medicion": _medicion_huella(
                {
                    "denominadores": denominadores,
                    "formalizacion": formalizacion["por_eje"],
                    "apartados": total["apartados_por_eje"],
                    "validacion": total["validacion"],
                    "ambiguedad": ambiguedad["preceptos"],
                    "precision": formalizacion["precision"],
                }
            ),
        },
        "limites": limites,
        "detalle": detalle,
    }


def _contar(
    unidades: Sequence[dict[str, Any]],
    condicion: Any,
    campo: str,
) -> dict[str, int]:
    """Cuenta unidades que cumplen `condicion`, agrupadas por `campo`."""
    conteo: dict[str, int] = {}
    for unidad in unidades:
        if not condicion(unidad):
            continue
        clave = str(unidad[campo])
        conteo[clave] = conteo.get(clave, 0) + 1
    return dict(sorted(conteo.items()))


def _fila_articulo(unidad: dict[str, Any]) -> dict[str, Any]:
    """Fila de detalle por artículo: el estado, su precisión y la evidencia que lo sostiene."""
    return {
        "norm_id": unidad["norm_id"],
        "id": unidad["id"],
        "titulo": unidad["titulo"],
        "eje": unidad["eje"],
        "estado_inventario": unidad["estado_inventario"],
        "precision": unidad["precision"],
        "ambiguedad": unidad["ambiguedad"],
        "validacion": unidad["validacion"],
        "apartados_total": len(unidad["apartados"]),
        "apartados_formalizados": sum(
            1 for apartado in unidad["apartados"] if apartado["eje"] == COB_COMPLETA
        ),
        "apartados_excluidos": sum(
            1 for apartado in unidad["apartados"] if apartado["eje"] == COB_EXCLUSION
        ),
        "apartados_faltantes": [
            apartado["id"]
            for apartado in unidad["apartados"]
            if apartado["eje"] not in (COB_COMPLETA, COB_EXCLUSION)
        ],
        "evidencia": _evidencia_muestra(unidad["evidencia"].get(unidad["eje"]) or []),
        "source_entry": unidad["source_entry"],
    }


def _area_de_evidencia(item: str) -> str:
    """Área de `src/` a la que pertenece una evidencia `fichero:línea`."""
    return "ccaa" if item.startswith("src/ccaa/") else "estatal"


def _area_de_la_norma(norm_id: str) -> str:
    """Área esperable de la evidencia de una norma: autonómica o estatal."""
    return "ccaa" if norm_id.startswith("CCAA_") else "estatal"


def _inconsistencias_cobertura(
    unidades: Sequence[dict[str, Any]],
    validacion_resumen: dict[str, Any],
) -> list[dict[str, Any]]:
    """Contradicciones entre lo declarado y lo medido, con su evidencia (no son puertas)."""
    inconsistencia: list[dict[str, Any]] = []

    sin_formalizar = [
        unidad
        for unidad in unidades
        if unidad["validacion"]
        and unidad["validacion"]["estado"] in ("auditado", "validado_aeat")
        and unidad["eje"] != COB_COMPLETA
    ]
    inconsistencia.append(
        {
            "id": "validacion_sin_formalizacion",
            "total": len(sin_formalizar),
            "detalle": (
                "unidades que `docs/COVERAGE.md` declara `auditado` o `validado_aeat` y que el "
                "inventario no mide como `completa`"
            ),
            "ejemplos": [
                {
                    "norm_id": unidad["norm_id"],
                    "id": unidad["id"],
                    "eje": unidad["eje"],
                    "validacion": unidad["validacion"]["estado"],
                    "evidencia": [
                        f"docs/COVERAGE.md:{linea}"
                        for linea in unidad["validacion"]["lineas"]
                    ],
                }
                for unidad in sin_formalizar[:_EJEMPLOS_INCONSISTENCIA]
            ],
        }
    )

    validadas_sin_unidad = [
        fila
        for fila in validacion_resumen["filas_sin_unidades"]
        if fila["estado"] == "validado_aeat"
    ]
    inconsistencia.append(
        {
            "id": "fila_validada_sin_unidades",
            "total": len(validadas_sin_unidad),
            "detalle": (
                "filas `validado_aeat` que no resuelven a ningún precepto indexado: la validación "
                "no se puede acreditar sobre una unidad inexistente"
            ),
            "ejemplos": validadas_sin_unidad[:_EJEMPLOS_INCONSISTENCIA],
        }
    )

    ancha = [
        unidad
        for unidad in unidades
        if unidad["eje"] == COB_COMPLETA and unidad["precision"] in ("articulo", "mixto")
    ]
    inconsistencia.append(
        {
            "id": "formalizacion_por_cita_ancha",
            "total": len(ancha),
            "detalle": (
                "preceptos `completa` con al menos una cita ancha de artículo entero: la "
                "formalización se apoya en una mención que no distingue apartados"
            ),
            "ejemplos": [
                {
                    "norm_id": unidad["norm_id"],
                    "id": unidad["id"],
                    "precision": unidad["precision"],
                    "evidencia": _evidencia_muestra(
                        unidad["evidencia"].get(COB_COMPLETA) or []
                    ),
                }
                for unidad in ancha[:_EJEMPLOS_INCONSISTENCIA]
            ],
        }
    )

    ambiguo_formalizado = [
        unidad
        for unidad in unidades
        if unidad["eje"] == COB_COMPLETA and unidad["ambiguedad"]
    ]
    inconsistencia.append(
        {
            "id": "ambiguedad_en_formalizado",
            "total": len(ambiguo_formalizado),
            "detalle": (
                "preceptos `completa` cuyo texto contiene fórmulas ambiguas: formalizar no cierra "
                "la revisión (`review_required`)"
            ),
            "ejemplos": [
                {"norm_id": unidad["norm_id"], "id": unidad["id"]}
                for unidad in ambiguo_formalizado[:_EJEMPLOS_INCONSISTENCIA]
            ],
        }
    )

    otra_area = []
    for unidad in unidades:
        if unidad["eje"] not in (COB_COMPLETA, COB_PARCIAL):
            continue
        # Se mira la evidencia completa del eje, no la muestra recortada de `por_articulo`:
        # decidir el área con cinco líneas de veinte atribuiría a otra área unidades que sí
        # tienen evidencia en la suya.
        evidencias = list(unidad["evidencia"].get(unidad["eje"]) or [])
        if not evidencias:
            continue
        areas = {_area_de_evidencia(item) for item in evidencias}
        if _area_de_la_norma(unidad["norm_id"]) not in areas:
            otra_area.append((unidad, evidencias[:_EVIDENCIA_MUESTRA]))
    inconsistencia.append(
        {
            "id": "evidencia_de_otra_area",
            "total": len(otra_area),
            "detalle": (
                "unidades `completa`/`parcial` cuya única evidencia de formalización está en "
                "módulos de la otra área (una norma estatal sostenida solo por `src/ccaa/`, o al "
                "revés): la atribución por alias de la misma frase puede estar llevando el "
                "artículo a la norma equivocada. Se publica con su evidencia y se revisa a mano; "
                "la medición no la reasigna"
            ),
            "ejemplos": [
                {
                    "norm_id": unidad["norm_id"],
                    "id": unidad["id"],
                    "eje": unidad["eje"],
                    "evidencia": evidencias,
                }
                for unidad, evidencias in otra_area[:_EJEMPLOS_INCONSISTENCIA]
            ],
        }
    )

    return inconsistencia


def _invariantes_cobertura(
    *,
    total: dict[str, Any],
    preceptos: int,
    apartados: int,
    unidades: Sequence[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Invariantes aritméticos de la medición: si uno falla, la cobertura no es publicable."""
    suma_ejes = sum(total["por_eje"].values())
    suma_apartados = sum(total["apartados_por_eje"].values())
    formalizadas = [
        unidad for unidad in unidades if unidad["eje"] in (COB_COMPLETA, COB_PARCIAL)
    ]
    sin_evidencia = [
        unidad
        for unidad in formalizadas
        if not any(apartado["evidencia"] for apartado in unidad["apartados"])
    ]
    citadas_con_formalizacion = [
        unidad
        for unidad in unidades
        if unidad["eje"] in (COB_CITA, COB_PLANIFICADO, COB_SIN_EVIDENCIA)
        and any(
            apartado["estado"] == "formalizado" for apartado in unidad["apartados"]
        )
    ]
    return [
        {
            "id": "ejes_suman_denominador",
            "ok": suma_ejes == preceptos,
            "detalle": f"{suma_ejes} unidades clasificadas frente a {preceptos} indexadas",
        },
        {
            "id": "apartados_suman_denominador",
            "ok": suma_apartados == apartados,
            "detalle": f"{suma_apartados} apartados clasificados frente a {apartados} indexados",
        },
        {
            "id": "formalizacion_tiene_evidencia",
            "ok": not sin_evidencia,
            "detalle": (
                f"{len(sin_evidencia)} unidades `completa`/`parcial` sin evidencia de "
                "formalización: la mera mención no formaliza"
            ),
        },
        {
            "id": "cita_no_es_formalizacion",
            "ok": not citadas_con_formalizacion,
            "detalle": (
                f"{len(citadas_con_formalizacion)} unidades citadas o planificadas con algún "
                "apartado formalizado (deberían ser `parcial`)"
            ),
        },
        {
            "id": "exclusion_no_suma_al_computable",
            "ok": total["preceptos"] - total["por_eje"][COB_EXCLUSION]
            == total["preceptos_computables"],
            "detalle": "las exclusiones justificadas quedan fuera del denominador computable",
        },
    ]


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


def cobertura(
    root: Path,
    events: list[dict] | None = None,
    *,
    include_uncited: bool = False,
    nivel: str = "norma",
    norma: str | None = None,
    limite: int = 0,
) -> dict[str, Any]:
    """Métricas de cobertura por norma, artículo y apartado, con denominadores y evidencia.

    Es medición, no backlog: no devuelve eventos. El contrato de eventos de la línea sigue
    siendo `run(root, events)`.
    """
    return build_cobertura(
        Path(root),
        events or [],
        include_uncited=include_uncited,
        nivel=nivel,
        norma=norma,
        limite=limite,
    )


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
        choices=("run", "inventory", "tickets", "cobertura"),
        help=(
            "run: eventos (por defecto); inventory: inventario completo; tickets: solo tickets; "
            "cobertura: métricas de cobertura con denominadores y evidencia"
        ),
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
        "--nivel",
        default="norma",
        choices=COBERTURA_NIVELES,
        help=(
            "detalle de `cobertura`: norma (por defecto), articulo, apartado o todo; los totales "
            "se publican siempre"
        ),
    )
    parser.add_argument(
        "--norma", default=None, help="`cobertura`: limita las listas de detalle a una norma"
    )
    parser.add_argument(
        "--limite",
        type=int,
        default=0,
        help="`cobertura`: máximo de filas de detalle por nivel (0 = sin límite)",
    )
    parser.add_argument(
        "--fail-under-completa",
        type=float,
        default=None,
        metavar="TASA",
        help=(
            "`cobertura`: sale con 1 si la tasa de cobertura completa sobre preceptos "
            "computables baja de TASA (0-1)"
        ),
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
    if args.command == "cobertura":
        try:
            metricas = build_cobertura(
                root,
                events,
                include_uncited=args.include_uncited,
                nivel=args.nivel,
                norma=args.norma,
                limite=args.limite,
            )
        except ValueError as error:
            return _usage_error(str(error))
        _dump(metricas, args.pretty)
        fallidos = [item for item in metricas["invariantes"] if not item["ok"]]
        if fallidos:
            print(
                "invariantes de cobertura incumplidos: "
                + "; ".join(f"{item['id']}: {item['detalle']}" for item in fallidos),
                file=sys.stderr,
            )
            return 1
        if args.fail_under_completa is not None:
            tasa = metricas["tasas"]["completa_preceptos_computables"]
            if tasa["valor"] is None or tasa["valor"] < args.fail_under_completa:
                print(
                    "cobertura completa por debajo del umbral: "
                    f"{tasa['numerador']}/{tasa['denominador']} "
                    f"(tasa {tasa['valor']}, mínimo {args.fail_under_completa})",
                    file=sys.stderr,
                )
                return 1
        return 0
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
