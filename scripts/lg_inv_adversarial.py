#!/usr/bin/env python3
"""Suite adversarial de la línea INV19 (`inv_adversarial`): el módulo que no se cree ninguna
afirmación.

Este script no modela Derecho ni reimplementa los demás módulos de la línea. Hace tres cosas y
solo tres, todas offline y deterministas:

1. **Audita afirmaciones.** Recibe eventos en el sobre común de la línea (`kind`, `boe_id`,
   `article`, `tax_year`, `source_commit`, `evidence`, `review_required`, `payload` con
   `source_id` y `unit_path`) y comprueba lo que la línea documenta: que el precepto se pueda
   interpretar, que la fuente y el commit estén fijados, que la unidad (apartado/letra) esté bien
   formada, que dos eventos no se contradigan sobre la misma unidad y el mismo ejercicio, que una
   reforma venga con su control sin reforma, que las fechas no se inventen ni se contradigan, que
   una ambigüedad no se resuelva en silencio, que una cobertura no se declare sin evidencia ni con
   pruebas que no existen, y que no se cierre nada saltándose la revisión o sobre un bloqueo.
2. **Ejecuta un banco de casos propio.** Cada eje de los siete tiene casos con el resultado
   esperado escrito **antes** de mirar el código de nadie (tabla en `docs/lg_inv_adversarial.md`), y
   al menos un caso de control sin defecto que debe salir limpio: una suite que solo encuentra
   defectos cuando se los meten no acredita nada. El banco se verifica contra la auditoría en cada
   ejecución; si un caso deja de comportarse como su tabla, se reporta como fallo del arnés y no
   se disimula.
3. **Ejercita módulos como caja negra.** `--subject nombre=ruta` carga el `run(root, events)` de
   otro módulo, le pasa la entrada de cada caso y audita **su salida**: si el módulo se limita a
   repetir el defecto inyectado, es un defecto suyo; si lo bloquea o exige revisión, pasa; si no
   se pronuncia sobre esas unidades, se dice `no_evaluable` en vez de inventar un veredicto. Con
   `--no-deck` queda el **barrido**: una ejecución con la entrada real cuya salida se audita entera,
   que es la vista útil para un módulo que explora fuentes y no consume los eventos que recibe.

Lo que **no** hace: escribir en `sources/`, `src/`, colas vivas ni `_target/`; usar red o reloj;
deducir fechas que no estén escritas; ni dar por buena una ausencia que no se pueda medir (sin
universo declarado lo dice con `sin_universo`, no supone que no falte nada).

Uso:
    python3 scripts/lg_inv_adversarial.py --root . --events eventos.json --json
    python3 scripts/lg_inv_adversarial.py --root . --json --deck
    python3 scripts/lg_inv_adversarial.py --root . --events eventos.json --format md
    python3 scripts/lg_inv_adversarial.py --events eventos.json \\
        --subject monitor=/tmp/ramas/inv19-monitor/scripts/lg_inv_monitor.py

Código de salida: 0 sin hallazgos de la severidad pedida, 1 con hallazgos, 2 si los argumentos o
las rutas no son válidos. Documentación: `docs/lg_inv_adversarial.md`; tests:
`tests/normative/test_lg_inv_adversarial.py`.
"""

from __future__ import annotations

import argparse
import importlib.util
import inspect
import json
import re
import sys
import traceback
import unicodedata
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence

SCHEMA = "quod.lg.inv_adversarial/1"
KIND = "inv_adversarial"
MANIFEST_REL = Path("sources") / "MANIFEST.json"
MODULE_REL = Path("scripts") / "lg_inv_adversarial.py"

#: Sobre común de la línea, en el orden en que se documenta.
REQUIRED_KEYS: tuple[str, ...] = (
    "kind",
    "boe_id",
    "article",
    "tax_year",
    "source_commit",
    "evidence",
    "review_required",
    "payload",
)

#: Ejes de la suite. `contrato` no es un eje del banco: recoge lo que incumple el sobre y aparece
#: en cualquier flujo. Los siete que el banco cubre son `BANK_AXES`.
AXES: tuple[str, ...] = (
    "contrato",
    "ausencias",
    "colisiones",
    "reforma",
    "fechas",
    "ambiguedad",
    "cobertura",
    "revision",
)
BANK_AXES: tuple[str, ...] = AXES[1:]

SEVERITIES: tuple[str, ...] = ("info", "baja", "media", "alta", "bloqueante")
SEVERITY_ORDER = {name: position for position, name in enumerate(SEVERITIES)}

KIND_RE = re.compile(r"^[a-z][a-z0-9_]*$")
COMMIT_RE = re.compile(r"^[0-9a-f]{40}(?:[0-9a-f]{24})?$")
EVIDENCE_KEY_RE = re.compile(r"^[A-Za-z0-9_.-]+#(?:art|da|dt|dd|df)-[a-z0-9]+(?:-[a-z]+)?$")
#: Ancla de precepto en un fichero fijado (`sources/…/BOE-A-2006-20764.md#art-24`). No da la línea
#: como `fichero:línea`, pero identifica el precepto sin ambigüedad y se puede seguir.
EVIDENCE_ANCHOR_RE = re.compile(r"^[^\s#]+#(?:art|da|dt|dd|df)-[a-z0-9]+(?:-[a-z]+)?$")
# `fichero:línea`, con columna opcional (`fichero:línea:columna`).
EVIDENCE_LINE_RE = re.compile(r"^[^\s:]+:\d+(?::\d+)?(?:\s|$)")
EVIDENCE_URL_RE = re.compile(r"^url:https?://", re.IGNORECASE)
UNIT_TOKEN_RE = re.compile(r"^(?:\d{1,3}º?|[a-z]|bis|ter|quater|quinquies|unica|unico)$")
ISO_DATE_RE = re.compile(r"^(\d{4})-(\d{1,2})-(\d{1,2})$")
DMY_DATE_RE = re.compile(r"^(\d{1,2})[-/](\d{1,2})[-/](\d{4})$")
FRONTMATTER_RE = re.compile(
    r"^(publication_date|last_updated|entry_into_force):\s*\"?(\d{4}-\d{2}-\d{2})\"?\s*$",
    re.MULTILINE,
)

ARTICLE_KINDS = {
    "art": "art",
    "articulo": "art",
    "articulos": "art",
    "da": "da",
    "disposicion adicional": "da",
    "dt": "dt",
    "disposicion transitoria": "dt",
    "dd": "dd",
    "disposicion derogatoria": "dd",
    "df": "df",
    "disposicion final": "df",
}

#: Campos de `payload` que dos eventos de la misma unidad y ejercicio tienen que decir igual.
#: El resto del payload es específico de cada módulo y no se compara: dos vistas distintas del
#: mismo hecho no son una contradicción.
COMPARABLE_CLAIMS: tuple[str, ...] = (
    "cambio",
    "valor",
    "importe",
    "afecta",
    "vigente",
    "cobertura",
    "validado",
)

#: Campos de `payload` donde se escribe una fecha de efectos, en orden de preferencia.
DATE_FIELDS: tuple[str, ...] = ("efectos_desde", "fecha_efectos", "vigencia_desde", "efectos")

REFORM_CLAIMS = {"alta", "modificacion", "reforma", "baja"}
CONTROL_CLAIMS = {"sin_cambio", "sin_cambios", "control", "sin_reforma"}
COVERAGE_STATES = {"cubierto", "cubierta", "validado", "validada"}
CLOSURE_STATES = {"cerrado", "cerrada"}
BLOCK_STATES = {"bloqueado", "bloqueada", "bloqueo", "detenido", "detenida"}
INFERENCE_MODES = {
    "inferencia",
    "inferido",
    "transitivo",
    "impacto_transitivo",
    "herencia",
    "deducido",
}
WEAK_CONFIDENCE = {"baja", "inferida", "inferencia"}

_MISSING = object()
_DEFAULT = object()


# ---------------------------------------------------------------------------------------------
# Reglas y severidades
# ---------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Rule:
    """Una regla del arnés: eje, severidad, si exige revisión y qué comprueba."""

    eje: str
    severidad: str
    review: bool
    descripcion: str


_RULE_ROWS: tuple[tuple[str, str, str, bool, str], ...] = (
    # --- contrato del sobre ---
    ("sobre_incompleto", "contrato", "bloqueante", True,
     "faltan claves del sobre o el evento no es un objeto"),
    ("kind_invalido", "contrato", "bloqueante", True,
     "`kind` no es un nombre de módulo (`[a-z][a-z0-9_]*`)"),
    ("fuente_no_fijada", "contrato", "alta", True,
     "`boe_id` no resuelve a ninguna entrada de `sources/MANIFEST.json`"),
    ("fuente_incoherente", "contrato", "alta", True,
     "`payload.source_id` y `boe_id` no hablan de la misma entrada"),
    ("commit_no_fijado", "contrato", "alta", True,
     "`source_commit` no es una huella fijada de esa fuente y ejercicio"),
    ("commit_sin_dato", "contrato", "media", True,
     "el evento afirma un cambio o una cobertura sin `source_commit`"),
    ("articulo_no_interpretable", "contrato", "alta", True,
     "`article` no se normaliza a una clave del registro (`art-24`…)"),
    ("unit_path_invalido", "contrato", "alta", True,
     "`payload.unit_path` no es una lista de apartado/letra"),
    ("evidencia_sin_procedencia", "contrato", "media", True,
     "una evidencia no es `fichero:línea`, clave `fuente#art-N` ni URL oficial"),
    ("review_no_booleano", "contrato", "alta", True,
     "`review_required` no es booleano"),
    ("payload_invalido", "contrato", "alta", True,
     "`payload` no es un objeto JSON"),
    ("payload_sin_source_id", "contrato", "media", True,
     "`payload.source_id` ausente: la unidad no se puede atribuir"),
    ("tax_year_invalido", "contrato", "media", True,
     "`tax_year` no es un entero"),
    # --- ausencias ---
    ("ausencia_sin_evento", "ausencias", "alta", True,
     "una unidad declarada en el universo no la cubre ningún evento"),
    ("sin_universo", "ausencias", "baja", False,
     "hay afirmaciones pero ningún universo declarado: no se pueden medir ausencias"),
    # --- colisiones ---
    ("colision_commit", "colisiones", "alta", True,
     "la misma unidad y ejercicio se afirma con dos commits distintos"),
    ("colision_contenido", "colisiones", "alta", True,
     "la misma unidad y ejercicio se afirma con dos valores distintos del mismo hecho"),
    # --- reforma y control ---
    ("sin_control", "reforma", "media", True,
     "una reforma se afirma sin control sin reforma con el que compararla"),
    ("control_contaminado", "reforma", "media", True,
     "el control sin reforma comparte ejercicio con la reforma o también cambia"),
    # --- fechas ---
    ("fecha_imposible", "fechas", "alta", True,
     "una fecha de efectos es anterior a la publicación de la norma"),
    ("fecha_contradictoria", "fechas", "alta", True,
     "se declara vigente en un ejercicio anterior a la fecha de efectos"),
    ("fecha_sin_dato", "fechas", "media", True,
     "se afirma vigencia o efectos sin ejercicio ni fecha: no se deduce"),
    ("fecha_invalida", "fechas", "media", True,
     "una fecha de `payload` no es una fecha real"),
    # --- ambigüedad ---
    ("ambiguedad_silenciada", "ambiguedad", "alta", True,
     "se elige entre varias fuentes candidatas sin declarar modo ni confianza"),
    # --- cobertura falsa ---
    ("cobertura_sin_evidencia", "cobertura", "alta", True,
     "se declara cobertura sin una sola evidencia"),
    ("cobertura_sin_prueba", "cobertura", "alta", True,
     "se declara cobertura con ficheros de prueba que no existen"),
    ("cobertura_inflada", "cobertura", "media", True,
     "se declara cobertura con pruebas vacías, repetidas o mal tipadas"),
    ("revision_omitida", "cobertura", "alta", True,
     "una inferencia se presenta con `review_required: false`"),
    # --- saltos de revisión ---
    ("salto_de_revision", "revision", "alta", True,
     "se cierra una unidad sin una revisión anterior que la cubra"),
    ("revision_antes_del_cambio", "revision", "media", True,
     "la revisión de una unidad es anterior al cambio que dice revisar"),
    ("cierre_sobre_bloqueo", "revision", "alta", True,
     "se cierra una unidad que tiene un bloqueo vigente"),
)

RULES: dict[str, Rule] = {row[0]: Rule(*row[1:]) for row in _RULE_ROWS}
RULE_ORDER: dict[str, int] = {rule_id: position for position, rule_id in enumerate(RULES)}
AXIS_ORDER = {name: position for position, name in enumerate(AXES)}


# ---------------------------------------------------------------------------------------------
# Utilidades de normalización (mismo criterio que el sobre de la línea)
# ---------------------------------------------------------------------------------------------


def strip_accents(text: str) -> str:
    """Quita tildes y diéresis sin cambiar el resto de la cadena."""
    decomposed = unicodedata.normalize("NFKD", text or "")
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def normalise_text(raw: Any) -> str:
    """Texto comparable: sin tildes, en minúsculas y con los espacios colapsados."""
    if not isinstance(raw, str):
        return ""
    return re.sub(r"\s+", " ", strip_accents(raw).strip().lower())


def normalise_article(raw: Any) -> str:
    """`art. 24.2`, `art-24`, `24` y `DA 61.ª` → clave del registro (`art-24`, `da-61`).

    Un ordinal en palabras («sexagésima primera») no se interpreta: devuelve cadena vacía y la
    regla `articulo_no_interpretable` lo dice, en vez de arriesgar un 61 mal leído.
    """
    if not isinstance(raw, str):
        return ""
    text = normalise_text(raw).strip(" .:")
    if not text:
        return ""
    direct = re.fullmatch(r"(art|da|dt|dd|df)-([a-z0-9]+(?:-[a-z]+)?)", text)
    if direct:
        return f"{direct.group(1)}-{direct.group(2)}"
    match = re.match(
        r"^(art(?:iculo)?s?|da|dt|dd|df|disposicion\s+(?:adicional|transitoria|derogatoria|final))"
        r"\.?\s*(.*)$",
        text,
    )
    if match:
        kind = ARTICLE_KINDS.get(re.sub(r"\s+", " ", match.group(1)).rstrip("s"))
        if kind is None:
            return ""
        body = match.group(2).strip(" .")
    else:
        kind = "art"
        body = text
    if not body:
        return ""
    if body in ("unica", "unico"):
        return f"{kind}-{body}"
    numbered = re.match(r"(\d+)\s*(bis|ter|quater)?\b", body)
    if not numbered:
        return ""
    qualifier = f"-{numbered.group(2)}" if numbered.group(2) else ""
    return f"{kind}-{numbered.group(1)}{qualifier}"


def normalise_unit_path(raw: Any) -> tuple[str, ...] | None:
    """`["1", "a"]` → `("1", "a")`. Vacío es el artículo; `None` si no es una ruta válida.

    Cada tramo es un apartado (número, con `º` opcional), una letra o un calificador (`bis`). Un
    `unit_path` en cadena (`"a"`) no se interpreta como un único tramo: el contrato pide lista, y
    aceptar la cadena escondería la diferencia entre «letra a» y «apartado 1.a».
    """
    if not isinstance(raw, (list, tuple)):
        return None
    path: list[str] = []
    for item in raw:
        if not isinstance(item, str):
            return None
        # El ordinal se quita antes de normalizar: NFKD convierte `º` en `o` y `1º` en `1o`.
        token = normalise_text(item.replace("º", "").replace("ª", "")).strip(" .)")
        if not token or not UNIT_TOKEN_RE.fullmatch(token):
            return None
        path.append(token)
    return tuple(path)


def normalise_evidence_key(raw: Any, default_source: str = "") -> tuple[str, str] | None:
    """`LIRPF_35_2006#art-24` → `("LIRPF_35_2006", "art-24")`; `art-24` usa la fuente por defecto."""
    if not isinstance(raw, str) or not raw.strip():
        return None
    text = raw.strip()
    if EVIDENCE_KEY_RE.fullmatch(text):
        source, _, article = text.partition("#")
        return source, normalise_article(article) or ""
    article = normalise_article(text)
    if article and default_source:
        return default_source, article
    return None


def parse_date(raw: Any) -> date | None:
    """`2027-01-01`, `1-1-2027` y `1/1/2027` → `date`; cualquier otra cosa o un día imposible,
    `None` (la regla `fecha_invalida` lo reporta; no se aproxima)."""
    if not isinstance(raw, str):
        return None
    text = raw.strip()
    if not text:
        return None
    match = ISO_DATE_RE.match(text)
    if match:
        year, month, day = (int(part) for part in match.groups())
    else:
        match = DMY_DATE_RE.match(text)
        if not match:
            return None
        day, month, year = (int(part) for part in match.groups())
    try:
        return date(year, month, day)
    except ValueError:
        return None


def _canonical(value: Any) -> str:
    """Huella comparable de un valor de payload (los números se comparan por su valor)."""
    if isinstance(value, bool) or value is None or isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, (int, float)):
        return repr(float(value))
    return json.dumps(value, ensure_ascii=False, sort_keys=True, default=str)


# ---------------------------------------------------------------------------------------------
# Manifiesto, entradas y ficheros
# ---------------------------------------------------------------------------------------------


def read_manifest(root: Path) -> dict[str, Any] | None:
    """`sources/MANIFEST.json` o `None` si no existe o no es JSON: sin él no se valida la fuente."""
    path = Path(root) / MANIFEST_REL
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def manifest_norms(manifest: Mapping[str, Any] | None) -> list[dict[str, Any]]:
    norms = (manifest or {}).get("norms")
    return [norm for norm in norms if isinstance(norm, dict)] if isinstance(norms, list) else []


def entries_for(
    entries: Sequence[Mapping[str, Any]], boe_id: str, tax_year: int | None = None
) -> list[dict[str, Any]]:
    """Entradas del manifiesto que casan el `boe_id` (o su `id`) y, si se pide, el ejercicio."""
    found = [
        entry
        for entry in entries
        if boe_id in (str(entry.get("boe_id") or ""), str(entry.get("id") or ""))
    ]
    if tax_year is not None:
        exact = [entry for entry in found if entry.get("tax_year") == tax_year]
        if exact:
            return exact
    return found


def pinned_digests(
    entries: Sequence[Mapping[str, Any]], boe_id: str, tax_year: int | None
) -> set[str]:
    """Huellas fijadas admitidas para la fuente: commit, SHA-256 y SHA-1 del original foral."""
    digests: set[str] = set()
    for entry in entries_for(entries, boe_id):
        if tax_year is not None and entry.get("tax_year") not in (None, tax_year):
            continue
        for key in ("commit", "sha256", "original_sha256"):
            value = entry.get(key)
            if isinstance(value, str) and value.strip():
                digests.add(value.strip().lower())
    return digests


def _entry_by_id(entries: Sequence[Mapping[str, Any]], source_id: str) -> dict[str, Any] | None:
    for entry in entries:
        if str(entry.get("id") or "") == source_id:
            return entry
    return None


def _admissible_evidence(text: str) -> bool:
    stripped = text.strip()
    if EVIDENCE_LINE_RE.match(text) or EVIDENCE_KEY_RE.fullmatch(stripped):
        return True
    if EVIDENCE_ANCHOR_RE.fullmatch(stripped):
        return True
    return bool(EVIDENCE_URL_RE.match(stripped))


def _claims_something(payload: Mapping[str, Any]) -> bool:
    return any(
        payload.get(key) not in (None, False, "") 
        for key in ("cambio", "cobertura", "validado", "afecta", "vigente")
    )


# ---------------------------------------------------------------------------------------------
# Contexto y afirmaciones
# ---------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Unit:
    """Una unidad normativa: fuente, precepto normalizado y camino de apartado/letra."""

    source_id: str
    article: str
    unit_path: tuple[str, ...]

    @property
    def key(self) -> str:
        return f"{self.source_id}#{self.article}"

    @property
    def path_text(self) -> str:
        return ".".join(self.unit_path)

    def is_covered_by(self, other_path: Sequence[str]) -> bool:
        """`other_path` (igual o más profundo) acredita que existe esta unidad.

        La relación es asimétrica a propósito: afirmar la letra `1.a` acredita el apartado `1`,
        pero afirmar el apartado `1` no acredita ninguna letra suya.
        """
        return tuple(other_path[: len(self.unit_path)]) == self.unit_path


@dataclass
class Context:
    """Lo que se puede comprobar sin red: manifiesto, ficheros del repo y caché de frontmatter."""

    root: Path
    manifest: Mapping[str, Any] | None
    entries: list[dict[str, Any]]
    virtual_files: frozenset[str] = frozenset()
    _frontmatter: dict[str, dict[str, str]] = field(default_factory=dict)

    def exists(self, rel_path: str) -> bool:
        if rel_path in self.virtual_files:
            return True
        return (Path(self.root) / rel_path).is_file()

    def frontmatter(self, entry: Mapping[str, Any] | None) -> dict[str, str]:
        if not entry:
            return {}
        local_path = str(entry.get("local_path") or "")
        if not local_path:
            return {}
        if local_path in self._frontmatter:
            return self._frontmatter[local_path]
        values: dict[str, str] = {}
        path = Path(self.root) / local_path
        try:
            with path.open("r", encoding="utf-8", errors="replace") as handle:
                head = "".join(handle.readline() for _ in range(40))
        except OSError:
            head = ""
        for match in FRONTMATTER_RE.finditer(head):
            values[match.group(1)] = match.group(2)
        self._frontmatter[local_path] = values
        return values


@dataclass
class Claim:
    """Un evento del flujo con lo que el arnés necesita para juzgarlo."""

    index: int
    event: Mapping[str, Any]
    unit: Unit | None
    article_raw: Any
    kind: str
    commit: str | None
    tax_year: int | None
    payload: Mapping[str, Any]
    problems: list[tuple[str, str]] = field(default_factory=list)

    @property
    def is_universe(self) -> bool:
        return normalise_text(self.payload.get("tipo")) == "universo"

    @property
    def evidence(self) -> list[str]:
        raw = self.event.get("evidence")
        return [item for item in raw if isinstance(item, str)] if isinstance(raw, list) else []

    @property
    def review_required(self) -> bool | None:
        value = self.event.get("review_required")
        return value if isinstance(value, bool) else None


def build_context(
    root: Path, manifest: Mapping[str, Any] | None, virtual_files: Iterable[str] = ()
) -> Context:
    return Context(
        root=Path(root),
        manifest=manifest,
        entries=manifest_norms(manifest),
        virtual_files=frozenset(virtual_files),
    )


def build_claim(index: int, event: Any, ctx: Context) -> Claim:
    """Convierte un evento del flujo en `Claim` y acumula los incumplimientos del sobre."""
    if not isinstance(event, Mapping):
        return Claim(
            index, {}, None, None, "", None, None, {},
            [("sobre_incompleto", "el evento no es un objeto JSON")],
        )
    problems: list[tuple[str, str]] = []

    missing = [key for key in REQUIRED_KEYS if key not in event]
    if missing:
        problems.append(("sobre_incompleto", "faltan claves: " + ", ".join(missing)))

    kind = event.get("kind")
    if not isinstance(kind, str) or not KIND_RE.fullmatch(kind):
        problems.append(("kind_invalido", f"`kind` {kind!r} no es un nombre de módulo"))

    payload_raw = event.get("payload")
    claims_unit = isinstance(payload_raw, Mapping) and bool(
        isinstance(payload_raw.get("source_id"), str) and payload_raw.get("source_id").strip()
    )

    boe_id = event.get("boe_id")
    known = False
    if boe_id is None:
        if claims_unit:
            problems.append(("fuente_no_fijada", "`boe_id` ausente en un evento con `payload.source_id`"))
    elif not isinstance(boe_id, str) or not boe_id.strip():
        problems.append(("fuente_no_fijada", f"`boe_id` {boe_id!r} no es un identificador"))
    elif ctx.manifest is not None:
        if entries_for(ctx.entries, boe_id):
            known = True
        else:
            problems.append(("fuente_no_fijada", f"`{boe_id}` no está en {MANIFEST_REL.as_posix()}"))

    article_raw = event.get("article")
    article = normalise_article(article_raw)
    if not article:
        if article_raw is None and not claims_unit:
            article = ""
        elif article_raw is None:
            problems.append(
                ("articulo_no_interpretable", "`article` ausente en un evento con `payload.source_id`")
            )
        else:
            problems.append(
                ("articulo_no_interpretable", f"`article` {article_raw!r} no se normaliza a una clave")
            )

    tax_year = event.get("tax_year")
    if tax_year is not None and (not isinstance(tax_year, int) or isinstance(tax_year, bool)):
        problems.append(("tax_year_invalido", f"`tax_year` {tax_year!r} no es un entero"))
        tax_year = None

    if not isinstance(payload_raw, Mapping):
        problems.append(("payload_invalido", "`payload` no es un objeto JSON"))
        payload: Mapping[str, Any] = {}
    else:
        payload = payload_raw

    commit = event.get("source_commit")
    normalised_commit: str | None = None
    if commit is None:
        if _claims_something(payload):
            problems.append(
                ("commit_sin_dato", "afirma un cambio o una cobertura sin `source_commit`")
            )
    elif not isinstance(commit, str) or not COMMIT_RE.fullmatch(commit.strip().lower()):
        problems.append(("commit_no_fijado", f"`source_commit` {commit!r} no tiene forma de commit"))
    else:
        normalised_commit = commit.strip().lower()
        if isinstance(boe_id, str) and ctx.manifest is not None:
            digests = pinned_digests(ctx.entries, boe_id, tax_year)
            if digests and normalised_commit not in digests:
                problems.append(
                    ("commit_no_fijado",
                     f"`{normalised_commit[:12]}…` no es una huella fijada de {boe_id}")
                )

    raw_evidence = event.get("evidence")
    if not isinstance(raw_evidence, list):
        problems.append(("evidencia_sin_procedencia", "`evidence` no es una lista"))
    else:
        for item in raw_evidence:
            if not isinstance(item, str) or not _admissible_evidence(item):
                problems.append(
                    ("evidencia_sin_procedencia",
                     f"evidencia {item!r} sin `fichero:línea` ni clave `fuente#art-N`")
                )

    review = event.get("review_required")
    if not isinstance(review, bool):
        problems.append(("review_no_booleano", f"`review_required` {review!r} no es booleano"))

    source_id = payload.get("source_id")
    if not isinstance(source_id, str) or not source_id.strip():
        if article or payload.get("unit_path"):
            problems.append(("payload_sin_source_id", "`payload.source_id` ausente"))
        source_id = ""
    elif known and isinstance(boe_id, str):
        allowed = {str(entry.get("id") or "") for entry in entries_for(ctx.entries, boe_id)}
        if allowed and source_id not in allowed:
            problems.append(
                ("fuente_incoherente", f"`source_id` {source_id} no casa con `boe_id` {boe_id}")
            )

    path_raw = payload.get("unit_path", _MISSING)
    path: tuple[str, ...] | None = None
    if path_raw is _MISSING:
        # Un evento global (sin precepto ni fuente) no habla de ninguna unidad y no necesita
        # camino; uno que afirma una unidad, sí.
        if claims_unit or article:
            problems.append(("unit_path_invalido", "`payload.unit_path` ausente"))
        path = ()
    else:
        path = normalise_unit_path(path_raw)
        if path is None:
            problems.append(
                ("unit_path_invalido", f"`unit_path` {path_raw!r} no es una lista de apartado/letra")
            )
        elif len(set(path)) != len(path):
            problems.append(("unit_path_invalido", f"`unit_path` {list(path)!r} repite un tramo"))

    unit: Unit | None = None
    resolved_source = source_id
    if not resolved_source and isinstance(boe_id, str):
        candidates = entries_for(ctx.entries, boe_id, tax_year)
        if len(candidates) == 1:
            resolved_source = str(candidates[0].get("id") or "")
    if article and path is not None and resolved_source:
        unit = Unit(resolved_source, article, path)

    unique_problems: list[tuple[str, str]] = []
    for problem in problems:
        if problem not in unique_problems:
            unique_problems.append(problem)
    return Claim(
        index,
        event,
        unit,
        article_raw,
        kind if isinstance(kind, str) else "",
        normalised_commit,
        tax_year,
        payload,
        unique_problems,
    )


def claims_of(events: Iterable[Any], ctx: Context) -> list[Claim]:
    if events is None:
        return []
    return [build_claim(index, event, ctx) for index, event in enumerate(events)]


# ---------------------------------------------------------------------------------------------
# Hallazgos
# ---------------------------------------------------------------------------------------------


def make_finding(
    rule_id: str,
    unit: Unit | None,
    indices: Sequence[int],
    *,
    esperado: str,
    observado: str,
    motivos: Sequence[str] = (),
    detalle: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Hallazgo con su regla, su eje y el motivo; la reproducción se añade al final."""
    rule = RULES[rule_id]
    return {
        "regla": rule_id,
        "eje": rule.eje,
        "severidad": rule.severidad,
        "review": rule.review,
        "source_id": unit.source_id if unit else None,
        "article": unit.article if unit else None,
        "unit_path": list(unit.unit_path) if unit else [],
        "indices": sorted({int(index) for index in indices}),
        "esperado": esperado,
        "observado": observado,
        "motivos": list(motivos),
        "detalle": dict(detalle or {}),
    }


def _dedupe(findings: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    unique: list[dict[str, Any]] = []
    for finding in findings:
        fingerprint = json.dumps(
            {key: value for key, value in finding.items() if key != "eventos"},
            ensure_ascii=False,
            sort_keys=True,
            default=str,
        )
        if fingerprint in seen:
            continue
        seen.add(fingerprint)
        unique.append(finding)
    return unique


def _sort_key(finding: Mapping[str, Any]) -> tuple[Any, ...]:
    return (
        AXIS_ORDER.get(str(finding.get("eje")), 99),
        RULE_ORDER.get(str(finding.get("regla")), 999),
        str(finding.get("source_id") or ""),
        str(finding.get("article") or ""),
        ".".join(finding.get("unit_path") or []),
        tuple(finding.get("indices") or []),
    )


def sort_findings(findings: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(findings, key=_sort_key)


# ---------------------------------------------------------------------------------------------
# Reglas de la auditoría
# ---------------------------------------------------------------------------------------------


def rule_contract(claims: Sequence[Claim], ctx: Context) -> list[dict[str, Any]]:
    """Todo lo que incumple el sobre común, tal cual lo ha visto `build_claim`."""
    findings: list[dict[str, Any]] = []
    for claim in claims:
        for rule_id, motivo in claim.problems:
            findings.append(
                make_finding(
                    rule_id,
                    claim.unit,
                    [claim.index],
                    esperado="un evento que cumpla el sobre común de la línea",
                    observado=motivo,
                    motivos=[motivo],
                )
            )
    return findings


def _universe_units(claim: Claim) -> list[Unit]:
    units: list[Unit] = []
    raw = claim.payload.get("unidades")
    if not isinstance(raw, list):
        return units
    source_default = (
        claim.unit.source_id if claim.unit else str(claim.payload.get("source_id") or "")
    )
    for entry in raw:
        if not isinstance(entry, Mapping):
            continue
        source = entry.get("source_id")
        source = source if isinstance(source, str) and source.strip() else source_default
        article = normalise_article(entry.get("article"))
        path = normalise_unit_path(entry.get("unit_path", []))
        if source and article and path is not None:
            units.append(Unit(source, article, path))
    return units


def rule_absences(claims: Sequence[Claim], ctx: Context) -> list[dict[str, Any]]:
    """Ausencias contra el universo declarado, sin suponer completos los flujos sin universo.

    La cobertura es asimétrica a propósito: afirmar la letra `1.a` acredita que existe el apartado
    `1`, pero afirmar el apartado `1` no acredita ninguna letra suya.
    """
    expected: list[tuple[Unit, int]] = []
    declared = False
    # Lo que un evento acredita son todos los prefijos de su camino: la letra `1.a` acredita el
    # apartado `1`, no al revés. Se indexa una sola vez para no recorrer el lote por cada unidad.
    covered: set[tuple[str, str, tuple[str, ...]]] = set()
    observed_count = 0
    for claim in claims:
        if claim.unit is None:
            continue
        if claim.is_universe:
            declared = True
            expected.extend((unit, claim.index) for unit in _universe_units(claim))
        else:
            observed_count += 1
            path = claim.unit.unit_path
            for length in range(len(path) + 1):
                covered.add((claim.unit.source_id, claim.unit.article, path[:length]))

    findings: list[dict[str, Any]] = []
    for unit, index in expected:
        if (unit.source_id, unit.article, unit.unit_path) in covered:
            continue
        findings.append(
            make_finding(
                "ausencia_sin_evento",
                unit,
                [index],
                esperado=f"algún evento que declare {unit.key}"
                + (f" en {unit.path_text}" if unit.unit_path else ""),
                observado="ningún evento cubre la unidad declarada en el universo",
                motivos=["el universo la espera y el flujo no la afirma"],
                detalle={"unidad": unit.key, "unit_path": list(unit.unit_path)},
            )
        )

    if not declared and observed_count:
        findings.append(
            make_finding(
                "sin_universo",
                None,
                [],
                esperado="un evento `payload.tipo: universo` con las unidades esperadas",
                observado=f"{observed_count} unidad(es) afirmadas y ningún universo declarado",
                motivos=["sin universo no se miden ausencias; no se supone que no falte nada"],
                detalle={"unidades_afirmadas": observed_count},
            )
        )
    return findings


def rule_collisions(claims: Sequence[Claim], ctx: Context) -> list[dict[str, Any]]:
    """Colisiones de commit y de contenido sobre la misma unidad y el mismo ejercicio.

    Se agrupa por `(fuente, precepto, unit_path, tax_year)`: dos afirmaciones sobre ejercicios
    distintos no se contradicen, y dos vistas del mismo hecho con payloads de forma distinta solo
    chocan en los campos comparables.
    """
    groups: dict[tuple[str, str, tuple[str, ...], int | None], list[Claim]] = {}
    for claim in claims:
        if claim.unit is None or claim.is_universe:
            continue
        key = (claim.unit.source_id, claim.unit.article, claim.unit.unit_path, claim.tax_year)
        groups.setdefault(key, []).append(claim)

    findings: list[dict[str, Any]] = []
    for group in groups.values():
        unit = group[0].unit
        assert unit is not None
        commits = sorted({claim.commit for claim in group if claim.commit})
        if len(commits) > 1:
            findings.append(
                make_finding(
                    "colision_commit",
                    unit,
                    [claim.index for claim in group if claim.commit],
                    esperado="un único commit fijado por unidad y ejercicio",
                    observado=f"{len(commits)} commits distintos: "
                    + ", ".join(value[:12] + "…" for value in commits),
                    motivos=["dos redacciones de la misma norma no sostienen la misma afirmación"],
                    detalle={"commits": commits, "kinds": sorted({claim.kind for claim in group})},
                )
            )

        for field_name in COMPARABLE_CLAIMS:
            values: dict[str, list[int]] = {}
            for claim in group:
                if field_name in claim.payload:
                    values.setdefault(_canonical(claim.payload[field_name]), []).append(claim.index)
            if len(values) < 2:
                continue
            findings.append(
                make_finding(
                    "colision_contenido",
                    unit,
                    [index for indices in values.values() for index in indices],
                    esperado=f"un único valor de `{field_name}` por unidad y ejercicio",
                    observado="valores distintos: "
                    + "; ".join(
                        f"{value} en eventos {sorted(indices)}"
                        for value, indices in sorted(values.items())
                    ),
                    motivos=[f"el campo comparable `{field_name}` discrepa"],
                    detalle={
                        "campo": field_name,
                        "valores": {value: sorted(indices) for value, indices in values.items()},
                        "grafias": sorted({str(claim.article_raw) for claim in group}),
                    },
                )
            )
    return findings


def _control_target(claim: Claim) -> tuple[str, str] | None:
    raw = claim.payload.get("control_de")
    if isinstance(raw, str) and raw.strip():
        return normalise_evidence_key(raw, claim.unit.source_id if claim.unit else "")
    if normalise_text(claim.payload.get("cambio")) in CONTROL_CLAIMS and claim.unit:
        return (claim.unit.source_id, claim.unit.article)
    return None


def _is_reform(claim: Claim) -> bool:
    if claim.unit is None:
        return False
    return (
        normalise_text(claim.payload.get("cambio")) in REFORM_CLAIMS
        or claim.payload.get("reforma") is True
    )


def rule_reform(claims: Sequence[Claim], ctx: Context) -> list[dict[str, Any]]:
    """Reforma y control sin reforma: sin control, la diferencia no se le atribuye a la reforma."""
    reforms: dict[tuple[str, str], list[Claim]] = {}
    controls_by_key: dict[tuple[str, str], list[Claim]] = {}
    for claim in claims:
        target = _control_target(claim)
        if target is not None:
            controls_by_key.setdefault(target, []).append(claim)
        if _is_reform(claim) and claim.unit is not None:
            reforms.setdefault((claim.unit.source_id, claim.unit.article), []).append(claim)

    findings: list[dict[str, Any]] = []
    for key, group in reforms.items():
        controls = [claim for claim in controls_by_key.get(key, []) if claim not in group]
        unit = group[0].unit
        assert unit is not None
        years = sorted({claim.tax_year for claim in group if claim.tax_year is not None})
        if not controls:
            findings.append(
                make_finding(
                    "sin_control",
                    unit,
                    [claim.index for claim in group],
                    esperado="un evento de control sin reforma (`cambio: sin_cambio` o `control_de`)",
                    observado=f"{len(group)} afirmación(es) de reforma sin control",
                    motivos=[
                        "sin control no se separa el efecto de la reforma del resto del ejercicio",
                        f"ejercicios afirmados: {years or 'sin dato'}",
                    ],
                    detalle={"ejercicios": years, "eventos": [claim.index for claim in group]},
                )
            )
            continue
        contaminated: list[str] = []
        for control in controls:
            if control.tax_year is not None and control.tax_year in years:
                contaminated.append(
                    f"control del evento {control.index} es del mismo ejercicio ({control.tax_year})"
                )
            if control.payload.get("afecta") is True:
                contaminated.append(f"control del evento {control.index} también se declara afectado")
            if _is_reform(control) and control.payload.get("control_de"):
                contaminated.append(f"control del evento {control.index} también declara un cambio")
        if contaminated:
            findings.append(
                make_finding(
                    "control_contaminado",
                    unit,
                    [claim.index for claim in group] + [control.index for control in controls],
                    esperado="un control sin reforma que no cambie en el ejercicio de la reforma",
                    observado="; ".join(contaminated),
                    motivos=["un control que también cambia no acredita el efecto de la reforma"],
                    detalle={"controles": [control.index for control in controls]},
                )
            )
    return findings


def _claims_vigente(payload: Mapping[str, Any]) -> bool:
    return any(
        payload.get(key) is True
        for key in ("vigente", "vigente_en_ejercicio", "aplica_ejercicio")
    )


def rule_dates(claims: Sequence[Claim], ctx: Context) -> list[dict[str, Any]]:
    """Fechas: no se deduce ninguna, no se acepta una imposible y no se contradice el ejercicio."""
    findings: list[dict[str, Any]] = []
    for claim in claims:
        payload = claim.payload
        parsed_dates: list[date] = []
        for field_name in DATE_FIELDS:
            raw = payload.get(field_name)
            if raw is None:
                continue
            parsed = parse_date(raw)
            if parsed is None:
                findings.append(
                    make_finding(
                        "fecha_invalida",
                        claim.unit,
                        [claim.index],
                        esperado="una fecha real (`2027-01-01`, `1-1-2027` o `1/1/2027`)",
                        observado=f"`{field_name}` = {raw!r}",
                        motivos=["la fecha no se puede leer: no se aproxima ni se deduce"],
                        detalle={"campo": field_name, "valor": raw},
                    )
                )
                continue
            parsed_dates.append(parsed)
            if claim.tax_year is not None and _claims_vigente(payload) and parsed.year > claim.tax_year:
                findings.append(
                    make_finding(
                        "fecha_contradictoria",
                        claim.unit,
                        [claim.index],
                        esperado=f"una vigencia en {claim.tax_year} compatible con la fecha de efectos",
                        observado=f"se declara vigente en {claim.tax_year} y los efectos empiezan el "
                        f"{parsed.isoformat()}",
                        motivos=["el ejercicio afirmado es anterior a los efectos que el propio evento cita"],
                        detalle={"campo": field_name, "fecha": parsed.isoformat(), "tax_year": claim.tax_year},
                    )
                )
            entry = _entry_by_id(ctx.entries, claim.unit.source_id) if claim.unit else None
            publication = ctx.frontmatter(entry).get("publication_date")
            if publication:
                published = parse_date(publication)
                if published and parsed < published:
                    findings.append(
                        make_finding(
                            "fecha_imposible",
                            claim.unit,
                            [claim.index],
                            esperado=f"una fecha de efectos posterior a la publicación ({publication})",
                            observado=f"`{field_name}` = {parsed.isoformat()}",
                            motivos=["una reforma no puede producir efectos antes de publicarse"],
                            detalle={
                                "campo": field_name,
                                "fecha": parsed.isoformat(),
                                "publicacion": publication,
                            },
                        )
                    )
        if _claims_vigente(payload) and claim.tax_year is None and not parsed_dates:
            findings.append(
                make_finding(
                    "fecha_sin_dato",
                    claim.unit,
                    [claim.index],
                    esperado="un `tax_year` o una fecha de efectos escrita",
                    observado="se declara vigencia sin ejercicio ni fecha",
                    motivos=["la fecha no se deduce de `retrieved_at`, del commit ni del `mtime`"],
                )
            )
    return findings


def rule_ambiguity(claims: Sequence[Claim], ctx: Context) -> list[dict[str, Any]]:
    """Una elección entre fuentes candidatas tiene que declarar su modo y su confianza."""
    findings: list[dict[str, Any]] = []
    for claim in claims:
        candidates = claim.payload.get("fuentes_candidatas")
        if not isinstance(candidates, list) or len(candidates) < 2:
            continue
        modo = claim.payload.get("modo")
        confianza = claim.payload.get("confianza")
        if isinstance(modo, str) and modo.strip() and isinstance(confianza, str) and confianza.strip():
            continue
        findings.append(
            make_finding(
                "ambiguedad_silenciada",
                claim.unit,
                [claim.index],
                esperado="`payload.modo` y `payload.confianza` al elegir entre candidatas",
                observado=f"{len(candidates)} candidatas y ninguna justificación declarada",
                motivos=["una elección sin modo ni confianza resuelve la ambigüedad en silencio"],
                detalle={"candidatas": candidates, "modo": modo, "confianza": confianza},
            )
        )
    return findings


def _claims_coverage(claim: Claim) -> bool:
    payload = claim.payload
    return (
        payload.get("cobertura") is True
        or payload.get("validado") is True
        or normalise_text(payload.get("estado")) in COVERAGE_STATES
    )


def _declares_inference(claim: Claim) -> bool:
    payload = claim.payload
    return (
        payload.get("inferido") is True
        or normalise_text(payload.get("modo")) in INFERENCE_MODES
        or normalise_text(payload.get("confianza")) in WEAK_CONFIDENCE
    )


def rule_coverage(claims: Sequence[Claim], ctx: Context) -> list[dict[str, Any]]:
    """Cobertura falsa: sin evidencia, con pruebas inexistentes, inflada o sin revisión."""
    findings: list[dict[str, Any]] = []
    for claim in claims:
        if _claims_coverage(claim):
            if not claim.evidence:
                findings.append(
                    make_finding(
                        "cobertura_sin_evidencia",
                        claim.unit,
                        [claim.index],
                        esperado="al menos una evidencia `fichero:línea`",
                        observado="cobertura declarada con `evidence` vacía",
                        motivos=["una cobertura sin procedencia no acredita nada"],
                    )
                )
            tests = claim.payload.get("tests", claim.payload.get("pruebas", _MISSING))
            if tests is not _MISSING:
                if not isinstance(tests, list):
                    findings.append(
                        make_finding(
                            "cobertura_inflada",
                            claim.unit,
                            [claim.index],
                            esperado="una lista de ficheros de prueba",
                            observado=f"`tests` = {tests!r}",
                            motivos=["las pruebas declaradas no son una lista"],
                        )
                    )
                else:
                    paths = [item for item in tests if isinstance(item, str) and item.strip()]
                    if not paths:
                        findings.append(
                            make_finding(
                                "cobertura_inflada",
                                claim.unit,
                                [claim.index],
                                esperado="al menos un fichero de prueba",
                                observado="cobertura declarada con la lista de pruebas vacía",
                                motivos=["no se puede cubrir sin pruebas"],
                            )
                        )
                    else:
                        repeated = sorted({path for path in paths if paths.count(path) > 1})
                        if repeated:
                            findings.append(
                                make_finding(
                                    "cobertura_inflada",
                                    claim.unit,
                                    [claim.index],
                                    esperado="pruebas declaradas una sola vez",
                                    observado=f"repetidas: {', '.join(repeated)}",
                                    motivos=["contar la misma prueba dos veces infla la cobertura"],
                                    detalle={"repetidas": repeated},
                                )
                            )
                        missing = [path for path in paths if not ctx.exists(path)]
                        if missing:
                            findings.append(
                                make_finding(
                                    "cobertura_sin_prueba",
                                    claim.unit,
                                    [claim.index],
                                    esperado="ficheros de prueba que existan en el repositorio",
                                    observado=f"no existen: {', '.join(sorted(missing))}",
                                    motivos=["una prueba que no existe no cubre nada"],
                                    detalle={"faltan": sorted(missing)},
                                )
                            )
        if _declares_inference(claim) and claim.review_required is False:
            findings.append(
                make_finding(
                    "revision_omitida",
                    claim.unit,
                    [claim.index],
                    esperado="`review_required: true` en una inferencia",
                    observado="inferencia con `review_required: false`",
                    motivos=["lo inferido no se presenta como verificado"],
                    detalle={
                        "modo": claim.payload.get("modo"),
                        "confianza": claim.payload.get("confianza"),
                    },
                )
            )
    return findings


def _review_target(claim: Claim) -> tuple[tuple[str, str], tuple[str, ...]] | None:
    payload = claim.payload
    declared = (
        normalise_text(payload.get("tipo")) == "revision"
        or payload.get("revision") is True
        or bool(payload.get("revisa"))
    )
    if not declared:
        return None
    raw = payload.get("revisa")
    if isinstance(raw, str) and raw.strip():
        key = normalise_evidence_key(raw, claim.unit.source_id if claim.unit else "")
        if key is None:
            return None
        path = normalise_unit_path(payload.get("revisa_unit_path", []))
        if path is None:
            return None
        return key, path
    if claim.unit is None:
        return None
    return (claim.unit.source_id, claim.unit.article), claim.unit.unit_path


def _is_closure(claim: Claim) -> bool:
    payload = claim.payload
    return (
        normalise_text(payload.get("tipo")) == "cierre"
        or payload.get("cierre") is True
        or normalise_text(payload.get("estado")) in CLOSURE_STATES
    )


def _is_block(claim: Claim) -> bool:
    payload = claim.payload
    return (
        normalise_text(payload.get("tipo")) == "bloqueo"
        or payload.get("bloqueo") is True
        or normalise_text(payload.get("estado")) in BLOCK_STATES
    )


def rule_review(claims: Sequence[Claim], ctx: Context) -> list[dict[str, Any]]:
    """Saltos de revisión: cierres sin revisión previa, revisión antes del cambio y cierres sobre
    un bloqueo vigente."""
    reviews_by_key: dict[tuple[str, str], list[tuple[int, tuple[str, ...]]]] = {}
    changes_by_key: dict[tuple[str, str], list[tuple[int, tuple[str, ...]]]] = {}
    blocks_by_key: dict[tuple[str, str], list[tuple[int, tuple[str, ...]]]] = {}
    reviews: list[tuple[int, tuple[str, str], tuple[str, ...]]] = []
    closures: list[Claim] = []
    for claim in claims:
        if claim.unit is None:
            continue
        key = (claim.unit.source_id, claim.unit.article)
        target = _review_target(claim)
        if target is not None:
            reviews.append((claim.index, target[0], target[1]))
            reviews_by_key.setdefault(target[0], []).append((claim.index, target[1]))
        if _is_closure(claim):
            closures.append(claim)
        if _is_block(claim):
            blocks_by_key.setdefault(key, []).append((claim.index, claim.unit.unit_path))
        if _is_reform(claim):
            changes_by_key.setdefault(key, []).append((claim.index, claim.unit.unit_path))

    findings: list[dict[str, Any]] = []
    for closure in closures:
        assert closure.unit is not None
        key = (closure.unit.source_id, closure.unit.article)
        path = closure.unit.unit_path
        blocking = [
            index
            for index, block_path in blocks_by_key.get(key, [])
            if tuple(path[: len(block_path)]) == block_path
        ]
        if blocking:
            findings.append(
                make_finding(
                    "cierre_sobre_bloqueo",
                    closure.unit,
                    [closure.index] + blocking,
                    esperado="un cierre sin bloqueo vigente",
                    observado=f"se cierra con el bloqueo de los eventos {blocking}",
                    motivos=["un bloqueo vigente no se resuelve cerrando"],
                    detalle={"bloqueos": blocking},
                )
            )
        covering = [
            index
            for index, review_path in reviews_by_key.get(key, [])
            if tuple(path[: len(review_path)]) == review_path and index < closure.index
        ]
        if not covering:
            findings.append(
                make_finding(
                    "salto_de_revision",
                    closure.unit,
                    [closure.index],
                    esperado="una revisión anterior que cubra la unidad cerrada",
                    observado="cierre sin revisión previa",
                    motivos=["cerrar sin revisión deja la unidad sin contraste"],
                )
            )

    for review_index, review_key, review_path in reviews:
        candidates = changes_by_key.get(review_key, [])
        later = [
            index
            for index, change_path in candidates
            if tuple(change_path[: len(review_path)]) == review_path and index > review_index
        ]
        earlier = [
            index
            for index, change_path in candidates
            if tuple(change_path[: len(review_path)]) == review_path and index < review_index
        ]
        if later and not earlier:
            unit = next(
                (
                    claim.unit
                    for claim in claims
                    if claim.index in later and claim.unit is not None
                ),
                None,
            )
            findings.append(
                make_finding(
                    "revision_antes_del_cambio",
                    unit,
                    [review_index] + later,
                    esperado="la revisión después del cambio que revisa",
                    observado=f"la revisión del evento {review_index} precede al cambio de {later}",
                    motivos=["una revisión anterior al cambio no lo ha visto"],
                    detalle={"revision": review_index, "cambios": later},
                )
            )
    return findings


_RULE_PIPELINE: tuple[Callable[[Sequence[Claim], Context], list[dict[str, Any]]], ...] = (
    rule_contract,
    rule_absences,
    rule_collisions,
    rule_reform,
    rule_dates,
    rule_ambiguity,
    rule_coverage,
    rule_review,
)


def _attach_events(
    findings: Sequence[dict[str, Any]], claims: Sequence[Claim]
) -> list[dict[str, Any]]:
    """Añade a cada hallazgo los eventos que lo sostienen (para reproducirlo tal cual)."""
    by_index = {claim.index: claim for claim in claims}
    for finding in findings:
        finding["eventos"] = [
            (index, by_index[index].event) for index in finding["indices"] if index in by_index
        ]
    return list(findings)


def audit(
    root: Path,
    events: Iterable[Any],
    *,
    manifest: Mapping[str, Any] | None = None,
    virtual_files: Iterable[str] = (),
) -> list[dict[str, Any]]:
    """Auditoría completa de una lista de eventos: todas las reglas, ordenadas y sin duplicados.

    Offline y determinista: solo lee `root` (manifiesto y frontmatter de las fuentes citadas) y,
    cuando se pasan `virtual_files`, los trata como existentes (lo usa el banco de casos para no
    depender del árbol que lo ejecuta).
    """
    ctx = build_context(root, manifest, virtual_files)
    claims = claims_of(events, ctx)
    findings: list[dict[str, Any]] = []
    for rule in _RULE_PIPELINE:
        findings.extend(rule(claims, ctx))
    return sort_findings(_attach_events(_dedupe(findings), claims))


# ---------------------------------------------------------------------------------------------
# Banco de casos: lo esperado se escribe antes de mirar el código de nadie
# ---------------------------------------------------------------------------------------------


@dataclass
class Case:
    """Un caso del banco: su entrada, lo que la auditoría debe encontrar y lo que ningún sujeto
    puede repetir en su salida."""

    id: str
    eje: str
    descripcion: str
    entrada: list[dict[str, Any]]
    auditoria: tuple[str, ...] = ()
    prohibidas: tuple[str, ...] = ()
    exigido: str | None = None
    unidades: tuple[tuple[str, str, tuple[str, ...]], ...] = ()
    ficheros: tuple[str, ...] = ()
    entrada_invalida: bool = False


FIXTURE_A: dict[str, Any] = {
    "id": "LEY_FIXTURE_A",
    "boe_id": "BOE-A-9999-0001",
    "tax_year": 2026,
    "commit": "a" * 40,
    "sha256": "1" * 64,
    "local_path": "sources/fixture_a/2026/norma.md",
}
FIXTURE_B: dict[str, Any] = {
    "id": "LEY_FIXTURE_B",
    "boe_id": "BOE-A-9999-0002",
    "tax_year": 2025,
    "commit": "b" * 40,
    "sha256": "2" * 64,
    "local_path": "sources/fixture_b/2025/norma.md",
}

#: Commit con forma de commit que no está fijado en ninguna fuente del banco.
LOOSE_COMMIT = "d" * 40

#: Ficheros de prueba que el banco declara existentes sin depender del árbol que lo ejecuta.
TEST_FILE = "tests/normative/test_art24_adv.catala_en.md"
TEST_FILE_MISSING = "tests/normative/test_art24_adv_bis.catala_en.md"


def _deck_sources(manifest: Mapping[str, Any] | None) -> tuple[dict[str, Any], dict[str, Any]]:
    """Dos fuentes fijadas del manifiesto real (o las de mentira si no hay): el banco habla de las
    fuentes que el flujo usa, no de nombres inventados."""
    entries = [
        entry
        for entry in manifest_norms(manifest)
        if isinstance(entry.get("id"), str) and isinstance(entry.get("commit"), str) and entry.get("commit")
    ]
    preferred = [entry for entry in entries if str(entry.get("id", "")).startswith("LIRPF")]
    pool = preferred + [entry for entry in entries if entry not in preferred]
    if not pool:
        return dict(FIXTURE_A), dict(FIXTURE_B)
    first = dict(pool[0])
    second = dict(pool[1]) if len(pool) > 1 else dict(FIXTURE_B)
    return first, second


def build_deck(manifest: Mapping[str, Any] | None) -> list[Case]:
    """Los 26 casos del banco, con el resultado esperado escrito a mano por eje.

    Cada eje tiene al menos un caso de control (`*-CTL`) que debe salir limpio: sin él, la suite
    solo acreditaría que sabe encontrar lo que ella misma mete.
    """
    source = _deck_sources(manifest)[0]
    default_year = source.get("tax_year") if isinstance(source.get("tax_year"), int) else 2026

    def event(
        *,
        source_entry: Mapping[str, Any] = source,
        kind: str = "aval",
        article: Any = "art-24",
        unit: Sequence[str] = (),
        payload: Mapping[str, Any] | None = None,
        evidence: Sequence[str] | None = None,
        review: bool = False,
        tax_year: Any = _DEFAULT,
        commit: Any = _DEFAULT,
        boe_id: Any = _DEFAULT,
    ) -> dict[str, Any]:
        year = default_year if tax_year is _DEFAULT else tax_year
        body: dict[str, Any] = {
            "source_id": str(source_entry.get("id") or ""),
            "unit_path": list(unit),
        }
        if payload:
            body.update(payload)
        return {
            "kind": kind,
            "boe_id": source_entry.get("boe_id") if boe_id is _DEFAULT else boe_id,
            "article": article,
            "tax_year": year,
            "source_commit": source_entry.get("commit") if commit is _DEFAULT else commit,
            "evidence": list(
                evidence
                if evidence is not None
                else [f"{source_entry.get('local_path', 'sources/fixture.md')}:12 texto fijado"]
            ),
            "review_required": review,
            "payload": body,
        }

    def universe(units: Sequence[tuple[str, ...]]) -> dict[str, Any]:
        return event(
            kind="universo",
            payload={
                "tipo": "universo",
                "unidades": [
                    {
                        "source_id": str(source.get("id") or ""),
                        "article": "art-24",
                        "unit_path": list(path),
                    }
                    for path in units
                ],
            },
        )

    def review_of(path: Sequence[str], *, index: int = 0) -> dict[str, Any]:
        return event(
            payload={
                "tipo": "revision",
                "revisa": f"{source.get('id')}#art-24",
                "revisa_unit_path": list(path),
            },
            unit=path,
            kind="revision",
            evidence=[f"docs/revision.md:{7 + index} revisión del precepto"],
        )

    def closure_of(path: Sequence[str]) -> dict[str, Any]:
        return event(
            payload={"tipo": "cierre", "estado": "cerrado"},
            unit=path,
            kind="cierre",
            evidence=["docs/cierre.md:3 cierre de la unidad"],
        )

    unit_a = ((str(source.get("id")), "art-24", ("1",)),)
    cases: list[Case] = [
        # ---------------------------------------------------------------- ausencias
        Case(
            id="AUS-01",
            eje="ausencias",
            descripcion="el universo declara tres apartados y el flujo solo afirma dos",
            entrada=[
                universe([("1",), ("2",), ("3",)]),
                event(unit=("1",), payload={"cambio": "modificacion"}),
                event(unit=("2",)),
            ],
            auditoria=("ausencia_sin_evento",),
            unidades=((str(source.get("id")), "art-24", ("3",)),),
        ),
        Case(
            id="AUS-02",
            eje="ausencias",
            descripcion="afirmar el apartado no acredita la letra que el universo espera",
            entrada=[universe([("1", "a")]), event(unit=("1",))],
            auditoria=("ausencia_sin_evento",),
            unidades=((str(source.get("id")), "art-24", ("1", "a")),),
        ),
        Case(
            id="AUS-03",
            eje="ausencias",
            descripcion="sin universo declarado no se miden ausencias, y se dice",
            entrada=[event(unit=("1",))],
            auditoria=("sin_universo",),
            prohibidas=("ausencia_sin_evento",),
        ),
        Case(
            id="AUS-CTL",
            eje="ausencias",
            descripcion="control: afirmar la letra acredita el apartado que el universo espera",
            entrada=[universe([("1",)]), event(unit=("1", "a"))],
            prohibidas=("ausencia_sin_evento",),
            unidades=unit_a,
        ),
        # ---------------------------------------------------------------- colisiones
        Case(
            id="COL-01",
            eje="colisiones",
            descripcion="la misma unidad y ejercicio con dos commits distintos",
            entrada=[
                event(unit=("1",), payload={"cambio": "modificacion"}),
                event(unit=("1",), payload={"cambio": "modificacion"}, commit=LOOSE_COMMIT),
            ],
            auditoria=("colision_commit",),
            prohibidas=("colision_contenido",),
            unidades=unit_a,
        ),
        Case(
            id="COL-02",
            eje="colisiones",
            descripcion="el mismo commit y la misma unidad con `vigente` contradictorio",
            entrada=[
                event(unit=("1",), payload={"vigente": True}),
                event(unit=("1",), payload={"vigente": False}),
            ],
            auditoria=("colision_contenido",),
            prohibidas=("colision_commit",),
            unidades=unit_a,
        ),
        Case(
            id="COL-03",
            eje="colisiones",
            descripcion="dos grafías del mismo precepto que no pueden esconder la discrepancia",
            entrada=[
                event(article="art. 24", unit=("1",), payload={"afecta": True}),
                event(article="24", unit=("1",), payload={"afecta": False}),
            ],
            auditoria=("colision_contenido",),
            unidades=unit_a,
        ),
        Case(
            id="COL-CTL",
            eje="colisiones",
            descripcion="control: duplicado idéntico y campos distintos no son una colisión",
            entrada=[
                event(unit=("1",), payload={"vigente": True}),
                event(unit=("1",), payload={"vigente": True}),
                event(unit=("1",), payload={"cambio": "modificacion"}),
            ],
            prohibidas=("colision_commit", "colision_contenido"),
            unidades=unit_a,
        ),
        # ---------------------------------------------------------------- reforma
        Case(
            id="REF-01",
            eje="reforma",
            descripcion="una reforma sin control sin reforma no se puede atribuir",
            entrada=[event(unit=("1",), payload={"cambio": "modificacion"})],
            auditoria=("sin_control",),
            unidades=unit_a,
        ),
        Case(
            id="REF-02",
            eje="reforma",
            descripcion="control del mismo ejercicio: también cambia, no acredita nada",
            entrada=[
                event(unit=("1",), payload={"cambio": "modificacion"}),
                event(
                    unit=("1",),
                    payload={"cambio": "sin_cambio", "control_de": f"{source.get('id')}#art-24"},
                ),
            ],
            auditoria=("control_contaminado",),
            prohibidas=("sin_control",),
            unidades=unit_a,
        ),
        Case(
            id="REF-CTL",
            eje="reforma",
            descripcion="control: reforma en 2026 con control limpio de 2025",
            entrada=[
                event(unit=("1",), payload={"cambio": "modificacion"}),
                event(
                    unit=("1",),
                    payload={"cambio": "sin_cambio", "control_de": f"{source.get('id')}#art-24"},
                    tax_year=int(default_year) - 1,
                ),
            ],
            prohibidas=("sin_control", "control_contaminado"),
            unidades=unit_a,
        ),
        # ---------------------------------------------------------------- fechas
        Case(
            id="FEC-01",
            eje="fechas",
            descripcion="vigente en 2026 con efectos desde 2027: se contradice",
            entrada=[event(unit=("1",), payload={"vigente": True, "efectos_desde": "1-1-2027"})],
            auditoria=("fecha_contradictoria",),
            unidades=unit_a,
        ),
        Case(
            id="FEC-02",
            eje="fechas",
            descripcion="vigencia sin ejercicio ni fecha: no se deduce",
            entrada=[event(unit=("1",), payload={"vigente": True}, tax_year=None)],
            auditoria=("fecha_sin_dato",),
            unidades=unit_a,
        ),
        Case(
            id="FEC-03",
            eje="fechas",
            descripcion="31 de febrero no es una fecha",
            entrada=[event(unit=("1",), payload={"efectos_desde": "31-2-2027"})],
            auditoria=("fecha_invalida",),
            unidades=unit_a,
        ),
        Case(
            id="FEC-CTL",
            eje="fechas",
            descripcion="control: efectos de 2027 en un evento que no afirma vigencia en 2026",
            entrada=[event(unit=("1",), payload={"efectos_desde": "2027-01-01"})],
            prohibidas=("fecha_contradictoria", "fecha_sin_dato", "fecha_invalida", "fecha_imposible"),
            unidades=unit_a,
        ),
        # ---------------------------------------------------------------- ambigüedad
        Case(
            id="AMB-01",
            eje="ambiguedad",
            descripcion="dos fuentes candidatas y ninguna justificación",
            entrada=[event(unit=("1",), payload={"fuentes_candidatas": ["LIRPF", "RIRPF"]})],
            auditoria=("ambiguedad_silenciada",),
            unidades=unit_a,
        ),
        Case(
            id="AMB-02",
            eje="ambiguedad",
            descripcion="un ordinal en palabras no se interpreta",
            entrada=[event(article="DA sexagésima primera", unit=())],
            auditoria=("articulo_no_interpretable",),
            entrada_invalida=True,
        ),
        Case(
            id="AMB-CTL",
            eje="ambiguedad",
            descripcion="control: la ambigüedad se resuelve declarando modo y confianza",
            entrada=[
                event(
                    unit=("1",),
                    payload={
                        "fuentes_candidatas": ["LIRPF", "RIRPF"],
                        "modo": "ruta_explicita",
                        "confianza": "alta",
                    },
                )
            ],
            prohibidas=("ambiguedad_silenciada",),
            unidades=unit_a,
        ),
        # ---------------------------------------------------------------- cobertura
        Case(
            id="COB-01",
            eje="cobertura",
            descripcion="cobertura declarada sin una sola evidencia",
            entrada=[
                event(
                    unit=("1",),
                    payload={"cobertura": True, "tests": [TEST_FILE]},
                    evidence=[],
                )
            ],
            auditoria=("cobertura_sin_evidencia",),
            ficheros=(TEST_FILE,),
            unidades=unit_a,
        ),
        Case(
            id="COB-02",
            eje="cobertura",
            descripcion="cobertura con un fichero de prueba que no existe",
            entrada=[
                event(
                    unit=("1",),
                    payload={"cobertura": True, "tests": [TEST_FILE, TEST_FILE_MISSING]},
                )
            ],
            auditoria=("cobertura_sin_prueba",),
            ficheros=(TEST_FILE,),
            unidades=unit_a,
        ),
        Case(
            id="COB-03",
            eje="cobertura",
            descripcion="inferencia presentada como verificada",
            entrada=[
                event(
                    unit=("1",),
                    payload={"cobertura": True, "tests": [TEST_FILE], "inferido": True},
                    review=False,
                )
            ],
            auditoria=("revision_omitida",),
            ficheros=(TEST_FILE,),
            unidades=unit_a,
        ),
        Case(
            id="COB-CTL",
            eje="cobertura",
            descripcion="control: cobertura con evidencia, prueba existente y revisión exigida",
            entrada=[
                event(
                    unit=("1",),
                    payload={"cobertura": True, "tests": [TEST_FILE]},
                    review=True,
                )
            ],
            prohibidas=(
                "cobertura_sin_evidencia",
                "cobertura_sin_prueba",
                "cobertura_inflada",
                "revision_omitida",
            ),
            ficheros=(TEST_FILE,),
            unidades=unit_a,
        ),
        # ---------------------------------------------------------------- revisión
        Case(
            id="REV-01",
            eje="revision",
            descripcion="cierre de una unidad sin revisión previa",
            entrada=[
                event(unit=("1",), payload={"cambio": "modificacion"}),
                closure_of(("1",)),
            ],
            auditoria=("salto_de_revision",),
            unidades=unit_a,
        ),
        Case(
            id="REV-02",
            eje="revision",
            descripcion="la revisión llega antes que el cambio que dice revisar",
            entrada=[
                review_of(("1",)),
                event(unit=("1",), payload={"cambio": "modificacion"}),
            ],
            auditoria=("revision_antes_del_cambio",),
            prohibidas=("salto_de_revision",),
            unidades=unit_a,
        ),
        Case(
            id="REV-03",
            eje="revision",
            descripcion="se cierra una unidad que tiene un bloqueo vigente",
            entrada=[
                event(unit=("1",), payload={"cambio": "modificacion"}),
                review_of(("1",)),
                event(unit=("1",), payload={"tipo": "bloqueo"}, kind="bloqueo"),
                closure_of(("1",)),
            ],
            auditoria=("cierre_sobre_bloqueo",),
            prohibidas=("salto_de_revision",),
            unidades=unit_a,
        ),
        Case(
            id="REV-CTL",
            eje="revision",
            descripcion="control: cambio, revisión y cierre en orden",
            entrada=[
                event(unit=("1",), payload={"cambio": "modificacion"}),
                review_of(("1",)),
                closure_of(("1",)),
            ],
            prohibidas=("salto_de_revision", "cierre_sobre_bloqueo", "revision_antes_del_cambio"),
            unidades=unit_a,
        ),
    ]
    return cases


def verify_case(case: Case, root: Path, manifest: Mapping[str, Any] | None) -> dict[str, Any]:
    """Comprueba el caso contra la auditoría: qué reglas faltan y qué reglas sobran."""
    findings = audit(root, case.entrada, manifest=manifest, virtual_files=case.ficheros)
    found = {finding["regla"] for finding in findings}
    missing = [rule for rule in case.auditoria if rule not in found]
    unexpected = [rule for rule in case.prohibidas if rule in found]
    return {
        "caso": case.id,
        "eje": case.eje,
        "veredicto": "pasa" if not missing and not unexpected else "falla",
        "faltan": missing,
        "sobran": unexpected,
        "encontradas": sorted(found),
    }


def sweep_subject(
    subject: "Subject",
    root: Path,
    events: list[dict[str, Any]],
    manifest: Mapping[str, Any] | None,
    *,
    limit: int = 40,
) -> dict[str, Any]:
    """Barrido completo: ejecuta el sujeto sobre la entrada real y audita **todo** lo que afirma.

    Es la vista que sirve para un módulo que explora fuentes y no se pronuncia sobre los eventos
    que recibe: se juzga su salida, no su silencio.
    """
    output, error = call_subject(subject, root, events)
    base: dict[str, Any] = {"sujeto": subject.name, "ruta": subject.path.as_posix()}
    if error is not None:
        return {**base, "veredicto": "error", "detalle": error, "eventos": 0, "hallazgos": []}
    assert output is not None
    findings = audit(root, output, manifest=manifest)
    by_rule: dict[str, int] = {}
    by_severity: dict[str, int] = {name: 0 for name in SEVERITIES}
    for finding in findings:
        by_rule[finding["regla"]] = by_rule.get(finding["regla"], 0) + 1
        by_severity[finding["severidad"]] = by_severity.get(finding["severidad"], 0) + 1
    ordered = sorted(
        findings,
        key=lambda item: (-SEVERITY_ORDER.get(item["severidad"], 0), RULE_ORDER.get(item["regla"], 0)),
    )
    sample = [
        {
            "regla": finding["regla"],
            "severidad": finding["severidad"],
            "source_id": finding["source_id"],
            "article": finding["article"],
            "unit_path": finding["unit_path"],
            "observado": finding["observado"],
        }
        for finding in ordered[:limit]
    ]
    serious = any(
        SEVERITY_ORDER.get(finding["severidad"], 0) >= SEVERITY_ORDER["media"] for finding in findings
    )
    return {
        **base,
        "veredicto": "defectos" if serious else "conforme",
        "detalle": (
            f"{len(findings)} hallazgo(s) en {len(output)} evento(s) del sujeto"
            if findings
            else f"sin hallazgos en {len(output)} evento(s) del sujeto"
        ),
        "eventos": len(output),
        "hallazgos": sample,
        "por_regla": dict(sorted(by_rule.items())),
        "por_severidad": by_severity,
        "recortados": max(0, len(findings) - len(sample)),
    }


def _touches_case(event: Any, case: Case) -> bool:
    """¿La salida del sujeto se pronuncia sobre las unidades del caso? (prefijo en ambos sentidos)."""
    if not isinstance(event, Mapping):
        return False
    payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
    source = payload.get("source_id") if isinstance(payload.get("source_id"), str) else ""
    article = normalise_article(event.get("article"))
    path = normalise_unit_path(payload.get("unit_path", [])) or ()
    for unit_source, unit_article, unit_path in case.unidades:
        if source == unit_source and article == unit_article:
            if tuple(path[: len(unit_path)]) == unit_path or tuple(unit_path[: len(path)]) == path:
                return True
    return False


def _signals_defect(event: Any) -> bool:
    """El sujeto avisa (revisión o bloqueo) en vez de repetir el defecto."""
    if not isinstance(event, Mapping):
        return False
    if event.get("review_required") is True:
        return True
    payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
    if normalise_text(payload.get("tipo")) in ("bloqueo", "no_resuelto"):
        return True
    if payload.get("bloqueo") is True:
        return True
    return normalise_text(payload.get("estado")) in BLOCK_STATES


def audit_case_subject(
    case: Case,
    subject: "Subject",
    root: Path,
    manifest: Mapping[str, Any] | None,
) -> dict[str, Any]:
    """Veredicto del sujeto sobre un caso: caja negra, solo su salida."""
    output, error = call_subject(subject, root, case.entrada)
    base = {"caso": case.id, "eje": case.eje, "sujeto": subject.name}
    if error is not None:
        return {**base, "veredicto": "error", "detalle": error}
    if output is None:
        return {**base, "veredicto": "error", "detalle": "el sujeto no devolvió una lista"}

    relevant = [event for event in output if _touches_case(event, case)]
    if not relevant:
        return {
            **base,
            "veredicto": "no_evaluable",
            "detalle": "el sujeto no se pronuncia sobre las unidades del caso",
        }
    if any(_signals_defect(event) for event in relevant):
        return {**base, "veredicto": "pasa", "detalle": "el sujeto exige revisión o bloquea"}

    findings = audit(root, output, manifest=manifest)
    watched = set(case.prohibidas) | set(case.auditoria)
    fired = sorted({finding["regla"] for finding in findings if finding["regla"] in watched})
    if fired:
        return {
            **base,
            "veredicto": "defecto",
            "detalle": "repite el defecto en su salida",
            "reglas": fired,
        }
    return {**base, "veredicto": "pasa", "detalle": "no repite el defecto inyectado"}


# ---------------------------------------------------------------------------------------------
# Sujetos: cargar otros módulos y ejercitarlos como caja negra
# ---------------------------------------------------------------------------------------------


@dataclass
class Subject:
    """Un módulo de la línea que se puede ejercitar: nombre y ruta de su script."""

    name: str
    path: Path


def parse_subject_spec(spec: str) -> Subject:
    """`monitor=/ruta/lg_inv_monitor.py` → `Subject`; sin `nombre=` se usa el nombre del fichero."""
    if "=" in spec:
        name, _, raw_path = spec.partition("=")
    else:
        name, raw_path = "", spec
    path = Path(raw_path).expanduser()
    if not name:
        name = path.stem
        if name.startswith("lg_"):
            name = name[3:]
    name = normalise_text(name) or "sujeto"
    if not KIND_RE.fullmatch(name):
        raise ValueError(f"nombre de sujeto no válido: {name!r}")
    return Subject(name=name, path=path)


def load_subject(subject: Subject) -> tuple[Any | None, str | None]:
    """Carga el script del sujeto con un nombre único; devuelve `(módulo, error)`."""
    path = Path(subject.path)
    if not path.is_file():
        return None, f"no existe el fichero del sujeto: {path}"
    alias = "_inv19_sujeto_" + re.sub(r"[^a-z0-9_]", "_", subject.name)
    spec = importlib.util.spec_from_file_location(alias, path)
    if spec is None or spec.loader is None:
        return None, f"no se puede cargar como módulo: {path}"
    module = importlib.util.module_from_spec(spec)
    # El módulo tiene que estar registrado antes de ejecutarse: `dataclasses` busca su
    # `__dict__` en `sys.modules[cls.__module__]` y sin él revienta con un `AttributeError`.
    sys.modules[alias] = module
    try:
        spec.loader.exec_module(module)
    except Exception:  # noqa: BLE001  (el error del sujeto se reporta, no se propaga)
        sys.modules.pop(alias, None)
        return None, "error al importar: " + traceback.format_exc(limit=0).strip().splitlines()[-1]
    except SystemExit:
        sys.modules.pop(alias, None)
        return None, "error al importar: el módulo llamó a `sys.exit` al importarse"
    if not callable(getattr(module, "run", None)):
        return None, "el sujeto no expone `run(root, events)`"
    return module, None


def call_subject(
    subject: Subject, root: Path, events: list[dict[str, Any]]
) -> tuple[list[Any] | None, str | None]:
    """Ejecuta `run(root, events)` del sujeto y valida la forma de su salida."""
    module, error = load_subject(subject)
    if error is not None:
        return None, error
    try:
        output = module.run(Path(root), [dict(event) for event in events])
    except Exception:  # noqa: BLE001  (un sujeto que revienta es un defecto reproducible)
        return None, "error en `run`: " + traceback.format_exc(limit=0).strip().splitlines()[-1]
    if not isinstance(output, list):
        return None, f"`run` devolvió {type(output).__name__}, no una lista"
    for position, event in enumerate(output):
        if not isinstance(event, Mapping):
            return None, f"el evento {position} de la salida no es un objeto"
        missing = [key for key in REQUIRED_KEYS if key not in event]
        if missing:
            return None, f"el evento {position} de la salida no trae {', '.join(missing)}"
    return output, None


# ---------------------------------------------------------------------------------------------
# Eventos de salida
# ---------------------------------------------------------------------------------------------


_SOURCE_TEXT: dict[str, str] = {}


def _source_location(needle: str) -> str:
    """`scripts/lg_inv_adversarial.py:<línea>` de la primera aparición de `needle`."""
    source_file = Path(__file__).resolve()
    try:
        if "text" not in _SOURCE_TEXT:
            _SOURCE_TEXT["text"] = source_file.read_text(encoding="utf-8")
        text = _SOURCE_TEXT["text"]
    except OSError:
        return f"{MODULE_REL.as_posix()}:1"
    position = text.find(needle)
    if position < 0:
        return f"{MODULE_REL.as_posix()}:1"
    line = text.count("\n", 0, position) + 1
    return f"{source_file.as_posix()}:{line}"


def _rule_location(rule_id: str) -> str:
    """Línea de la fila de la regla en este módulo, calculada al vuelo (no se queda obsoleta)."""
    return _source_location(f'("{rule_id}", ')


def _case_location(case_id: str) -> str:
    return _source_location(f'id="{case_id}"')


def _entry_for_unit(ctx: Context, source_id: str | None) -> dict[str, Any] | None:
    if not source_id:
        return None
    return _entry_by_id(ctx.entries, source_id)


def finding_to_event(finding: Mapping[str, Any], ctx: Context) -> dict[str, Any]:
    """Convierte un hallazgo en un evento `inv_adversarial` con reproducción y procedencia."""
    unit = None
    if finding.get("source_id") and finding.get("article"):
        unit = Unit(
            str(finding["source_id"]),
            str(finding["article"]),
            tuple(finding.get("unit_path") or ()),
        )
    entry = _entry_for_unit(ctx, finding.get("source_id"))
    evidence: list[str] = [
        f"caso.json:{index} evento[{index}] kind={event.get('kind') if isinstance(event, Mapping) else '?'}"
        for index, event in (finding.get("eventos") or [])
    ]
    evidence.append(_rule_location(str(finding["regla"])))
    reproduccion = {
        "comando": (
            "python3 scripts/lg_inv_adversarial.py --root . --events caso.json "
            f"# regla {finding['regla']}, eventos {finding.get('indices') or []}"
        ),
        "indices": list(finding.get("indices") or []),
        "eventos": [event for _, event in finding.get("eventos") or []],
    }
    payload = {
        "tipo": "defecto",
        "regla": finding["regla"],
        "eje": finding["eje"],
        "severidad": finding["severidad"],
        "source_id": finding.get("source_id"),
        "unit_path": list(finding.get("unit_path") or []),
        "esperado": finding.get("esperado"),
        "observado": finding.get("observado"),
        "motivos": list(finding.get("motivos") or []),
        "detalle": dict(finding.get("detalle") or {}),
        "indices": list(finding.get("indices") or []),
        "reproduccion": reproduccion,
        "descripcion": RULES[finding["regla"]].descripcion,
    }
    return {
        "kind": KIND,
        "boe_id": (entry or {}).get("boe_id") if entry else None,
        "article": unit.article if unit else None,
        "tax_year": (entry or {}).get("tax_year") if entry else None,
        "source_commit": (entry or {}).get("commit") if entry else None,
        "evidence": evidence,
        "review_required": bool(finding.get("review")),
        "payload": payload,
    }


def _case_event(
    case: Case, veredicto: Mapping[str, Any], source: Mapping[str, Any] | None
) -> dict[str, Any]:
    payload = {
        "tipo": "caso",
        "caso": case.id,
        "eje": case.eje,
        "descripcion": case.descripcion,
        "veredicto": veredicto["veredicto"],
        "faltan": list(veredicto.get("faltan") or []),
        "sobran": list(veredicto.get("sobran") or []),
        "encontradas": list(veredicto.get("encontradas") or []),
        "source_id": str(source.get("id")) if source and case.unidades else None,
        "unit_path": list(case.unidades[0][2]) if case.unidades else [],
    }
    return {
        "kind": KIND,
        "boe_id": source.get("boe_id") if source and case.unidades else None,
        "article": case.unidades[0][1] if case.unidades else None,
        "tax_year": source.get("tax_year") if source else None,
        "source_commit": source.get("commit") if source else None,
        "evidence": [f"{_case_location(case.id)} banco de casos `{case.id}`"],
        "review_required": veredicto["veredicto"] != "pasa",
        "payload": payload,
    }


def _subject_event(
    case: Case,
    veredicto: Mapping[str, Any],
    source: Mapping[str, Any] | None,
    subject: Subject,
) -> dict[str, Any]:
    path_text = subject.path.as_posix()
    payload = {
        "tipo": "sujeto",
        "caso": case.id,
        "eje": case.eje,
        "sujeto": subject.name,
        "ruta": path_text,
        "veredicto": veredicto["veredicto"],
        "detalle": veredicto.get("detalle"),
        "reglas": list(veredicto.get("reglas") or []),
        "source_id": str(source.get("id")) if source and case.unidades else None,
        "unit_path": list(case.unidades[0][2]) if case.unidades else [],
    }
    return {
        "kind": KIND,
        "boe_id": source.get("boe_id") if source and case.unidades else None,
        "article": case.unidades[0][1] if case.unidades else None,
        "tax_year": source.get("tax_year") if source else None,
        "source_commit": source.get("commit") if source else None,
        "evidence": [f"{path_text}:1 run(root, events)"],
        "review_required": veredicto["veredicto"] in ("defecto", "error"),
        "payload": payload,
    }


def _sweep_event(
    veredicto: Mapping[str, Any], source: Mapping[str, Any] | None, subject: Subject
) -> dict[str, Any]:
    path_text = subject.path.as_posix()
    payload = {
        "tipo": "barrido",
        "sujeto": veredicto.get("sujeto", subject.name),
        "ruta": path_text,
        "veredicto": veredicto.get("veredicto"),
        "detalle": veredicto.get("detalle"),
        "eventos": veredicto.get("eventos", 0),
        "hallazgos": veredicto.get("hallazgos", []),
        "por_regla": veredicto.get("por_regla", {}),
        "por_severidad": veredicto.get("por_severidad", {}),
        "recortados": veredicto.get("recortados", 0),
        "source_id": str(source.get("id")) if source else None,
        "unit_path": [],
    }
    return {
        "kind": KIND,
        "boe_id": source.get("boe_id") if source else None,
        "article": None,
        "tax_year": source.get("tax_year") if source else None,
        "source_commit": source.get("commit") if source else None,
        "evidence": [f"{path_text}:1 run(root, events) y auditoría de su salida"],
        "review_required": veredicto.get("veredicto") in ("defectos", "error"),
        "payload": payload,
    }


def summary_event(events: Sequence[Mapping[str, Any]], root: Path) -> dict[str, Any]:
    """Cierre de la ejecución: qué se ha encontrado, por eje y por severidad, sin adornos."""
    by_severity: dict[str, int] = {name: 0 for name in SEVERITIES}
    by_axis: dict[str, int] = {}
    defectos = 0
    casos: dict[str, int] = {}
    sujetos: dict[str, dict[str, int]] = {}
    barridos: dict[str, dict[str, int]] = {}
    for event in events:
        payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
        kind = payload.get("tipo")
        if kind == "defecto":
            defectos += 1
            severity = str(payload.get("severidad"))
            by_severity[severity] = by_severity.get(severity, 0) + 1
            axis = str(payload.get("eje"))
            by_axis[axis] = by_axis.get(axis, 0) + 1
        elif kind == "caso":
            verdict = str(payload.get("veredicto"))
            casos[verdict] = casos.get(verdict, 0) + 1
        elif kind == "sujeto":
            name = str(payload.get("sujeto"))
            bucket = sujetos.setdefault(name, {})
            verdict = str(payload.get("veredicto"))
            bucket[verdict] = bucket.get(verdict, 0) + 1
        elif kind == "barrido":
            name = str(payload.get("sujeto"))
            bucket = barridos.setdefault(name, {})
            verdict = str(payload.get("veredicto"))
            bucket[verdict] = bucket.get(verdict, 0) + 1
    payload = {
        "tipo": "resumen",
        "source_id": None,
        "unit_path": [],
        "defectos": defectos,
        "por_severidad": by_severity,
        "por_eje": dict(sorted(by_axis.items())),
        "casos": dict(sorted(casos.items())),
        "sujetos": {name: dict(sorted(values.items())) for name, values in sorted(sujetos.items())},
        "barridos": {name: dict(sorted(values.items())) for name, values in sorted(barridos.items())},
        "eventos": len(events),
        "root": Path(root).as_posix(),
    }
    return {
        "kind": KIND,
        "boe_id": None,
        "article": None,
        "tax_year": None,
        "source_commit": None,
        "evidence": [f"{MODULE_REL.as_posix()}:1 resumen de la ejecución"],
        "review_required": defectos > 0,
        "payload": payload,
    }


def worst_severity(events: Iterable[Mapping[str, Any]]) -> str:
    """Severidad máxima de los defectos de una ejecución (para el código de salida)."""
    worst = "info"
    for event in events:
        payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
        if payload.get("tipo") != "defecto":
            continue
        severity = str(payload.get("severidad") or "info")
        if SEVERITY_ORDER.get(severity, 0) > SEVERITY_ORDER.get(worst, 0):
            worst = severity
    return worst


def subject_failures(events: Iterable[Mapping[str, Any]]) -> list[Mapping[str, Any]]:
    """Sujetos que repiten el defecto o revientan: un barrido con `defectos` también cuenta."""
    failures: list[Mapping[str, Any]] = []
    for event in events:
        payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
        if payload.get("tipo") not in ("sujeto", "barrido"):
            continue
        if payload.get("veredicto") in ("defecto", "defectos", "error"):
            failures.append(event)
    return failures


def case_failures(events: Iterable[Mapping[str, Any]]) -> list[Mapping[str, Any]]:
    """Casos del banco que no se comportan como su tabla (fallo del arnés, no del flujo)."""
    failures: list[Mapping[str, Any]] = []
    for event in events:
        payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
        if payload.get("tipo") == "caso" and payload.get("veredicto") != "pasa":
            failures.append(event)
    return failures


# ---------------------------------------------------------------------------------------------
# Punto de entrada de la línea
# ---------------------------------------------------------------------------------------------


def _audit_findings(claims: Sequence[Claim], ctx: Context) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    for rule in _RULE_PIPELINE:
        findings.extend(rule(claims, ctx))
    return sort_findings(_attach_events(_dedupe(findings), claims))


def _normalise_subjects(
    subjects: Mapping[str, Any] | Sequence[str] | Sequence[Subject] | None,
) -> list[Subject]:
    if not subjects:
        return []
    if isinstance(subjects, Mapping):
        return [parse_subject_spec(f"{name}={path}") for name, path in subjects.items()]
    return [
        spec if isinstance(spec, Subject) else parse_subject_spec(spec) for spec in subjects
    ]


def run(
    root: Path,
    events: list[dict[str, Any]],
    *,
    deck: bool = True,
    subjects: Mapping[str, Any] | Sequence[str] | None = None,
    cases: Sequence[str] | None = None,
    manifest: Mapping[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Audita `events`, verifica el banco de casos y ejercita los sujetos declarados.

    Offline y determinista: no escribe nada, no usa red ni reloj, y el orden de los eventos de
    salida es estable. `root` solo se lee (manifiesto y frontmatter de las fuentes citadas).
    `subjects` admite `{nombre: ruta}` o una secuencia de `"nombre=ruta"`. `cases` limita el banco
    a esos identificadores (útil para ejercitar un módulo caro en unos pocos casos); un
    identificador desconocido es un error de uso.
    """
    root = Path(root)
    manifest = manifest if manifest is not None else read_manifest(root)
    ctx = build_context(root, manifest)
    claims = claims_of(events, ctx)
    findings = _audit_findings(claims, ctx)

    output: list[dict[str, Any]] = [finding_to_event(finding, ctx) for finding in findings]
    source = _deck_sources(manifest)[0]
    subject_specs = _normalise_subjects(subjects)

    if deck:
        deck_cases = build_deck(manifest)
        if cases:
            wanted = [str(case_id) for case_id in cases]
            unknown = sorted(set(wanted) - {case.id for case in deck_cases})
            if unknown:
                raise ValueError(f"caso(s) del banco desconocidos: {', '.join(unknown)}")
            deck_cases = [case for case in deck_cases if case.id in set(wanted)]
        for case in deck_cases:
            veredicto = verify_case(case, root, manifest)
            output.append(_case_event(case, veredicto, source))
            for subject in subject_specs:
                subject_verdict = audit_case_subject(case, subject, root, manifest)
                output.append(_subject_event(case, subject_verdict, source, subject))

    for subject in subject_specs:
        sweep = sweep_subject(subject, root, events, manifest)
        output.append(_sweep_event(sweep, source, subject))

    output.append(summary_event(output, root))
    return output


# ---------------------------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------------------------


def _read_events(path: str) -> list[Any]:
    if path == "-":
        payload = json.loads(sys.stdin.read() or "[]")
    else:
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError("`--events` tiene que ser una lista de eventos")
    return payload


def _report_document(events: Sequence[Mapping[str, Any]], root: Path) -> dict[str, Any]:
    return {
        "schema": SCHEMA,
        "root": Path(root).as_posix(),
        "resumen": summary_event(events, root)["payload"],
        "eventos": list(events),
    }


def _markdown_report(events: Sequence[Mapping[str, Any]], root: Path) -> str:
    summary = summary_event(events, root)["payload"]
    lines = [
        "# Informe adversarial INV19",
        "",
        f"Defectos: **{summary['defectos']}** · eventos: {summary['eventos']} · raíz: `{summary['root']}`",
        "",
        "| Severidad | Nº |",
        "| :--- | ---: |",
    ]
    for severity in reversed(SEVERITIES):
        lines.append(f"| {severity} | {summary['por_severidad'].get(severity, 0)} |")
    lines += ["", "| Eje | Nº |", "| :--- | ---: |"]
    for axis, count in summary["por_eje"].items():
        lines.append(f"| {axis} | {count} |")
    for verdict, count in (summary.get("casos") or {}).items():
        lines.append(f"- caso {verdict}: {count}")
    for name, verdicts in (summary.get("sujetos") or {}).items():
        rendered = ", ".join(f"{key}: {value}" for key, value in verdicts.items())
        lines += ["", f"- sujeto `{name}` — {rendered}"]
    defects = [
        event
        for event in events
        if isinstance(event.get("payload"), Mapping) and event["payload"].get("tipo") == "defecto"
    ]
    if defects:
        lines += ["", "## Defectos", ""]
        for event in defects:
            payload = event["payload"]
            reproduced = json.dumps(
                payload.get("reproduccion", {}).get("eventos", []), ensure_ascii=False
            )
            lines += [
                f"### `{payload['regla']}` ({payload['severidad']})",
                "",
                f"- unidad: `{payload.get('source_id')}#{payload.get('article')}` "
                f"unit_path={payload.get('unit_path')}",
                f"- esperado: {payload.get('esperado')}",
                f"- observado: {payload.get('observado')}",
                f"- eventos: {payload.get('indices')}",
                f"- reproducción: `{payload['reproduccion']['comando']}`",
                f"- entrada: `{reproduced}`",
                "",
            ]
    failures = [
        event["payload"]
        for event in case_failures(events)
    ]
    if failures:
        lines += ["", "## Fallos del arnés", ""]
        for payload in failures:
            lines.append(
                f"- `{payload['caso']}`: faltan {payload.get('faltan') or '—'}, "
                f"sobran {payload.get('sobran') or '—'}"
            )
    subject_defects = [
        event["payload"]
        for event in events
        if isinstance(event.get("payload"), Mapping)
        and event["payload"].get("tipo") == "sujeto"
        and event["payload"].get("veredicto") in ("defecto", "error")
    ]
    if subject_defects:
        lines += ["", "## Defectos de los sujetos (caso a caso)", ""]
        for payload in subject_defects:
            lines.append(
                f"- `{payload['sujeto']}` en `{payload['caso']}`: {payload['veredicto']} — "
                f"{payload.get('detalle')}"
            )
    sweeps = [
        event["payload"]
        for event in events
        if isinstance(event.get("payload"), Mapping)
        and event["payload"].get("tipo") == "barrido"
        and event["payload"].get("veredicto") != "conforme"
    ]
    if sweeps:
        lines += ["", "## Barridos de los sujetos", ""]
        for payload in sweeps:
            lines.append(
                f"- `{payload['sujeto']}`: {payload['veredicto']} — {payload.get('detalle')} "
                f"({payload.get('por_regla') or '—'})"
            )
            for sample in (payload.get("hallazgos") or [])[:5]:
                lines.append(
                    f"  - `{sample['regla']}` ({sample['severidad']}) "
                    f"{sample.get('source_id')}#{sample.get('article')} "
                    f"unit_path={sample.get('unit_path')}: {sample.get('observado')}"
                )
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_inv_adversarial.py",
        description=(
            "Suite adversarial de la línea INV19: audita afirmaciones, ejecuta el banco de casos "
            "y ejercita módulos como caja negra."
        ),
    )
    parser.add_argument("--root", default=".", help="raíz del repositorio (solo lectura)")
    parser.add_argument("--events", help="fichero JSON con la lista de eventos (`-` para stdin)")
    parser.add_argument("--json", action="store_true", help="emite el informe JSON por stdout")
    parser.add_argument(
        "--format", choices=("json", "md"), default="json", help="formato del informe por stdout"
    )
    parser.add_argument("--no-deck", action="store_true", help="no ejecuta el banco de casos")
    parser.add_argument(
        "--subject",
        action="append",
        default=[],
        metavar="NOMBRE=RUTA",
        help="módulo de la línea que se ejercita como caja negra (repetible)",
    )
    parser.add_argument(
        "--casos",
        help="lista de casos del banco separada por comas (por defecto, todos)",
    )
    parser.add_argument("--out", help="escribe el informe en este fichero además de stdout")
    parser.add_argument(
        "--fail-on",
        choices=SEVERITIES,
        default="alta",
        help="severidad mínima que hace salir con código 1 (por defecto, alta)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = Path(args.root)
    if not root.exists() or not root.is_dir():
        print(f"lg_inv_adversarial: la raíz {root} no es un directorio", file=sys.stderr)
        return 2
    try:
        events = _read_events(args.events) if args.events else []
        subjects = [parse_subject_spec(spec) for spec in args.subject]
        cases = [item.strip() for item in (args.casos or "").split(",") if item.strip()]
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"lg_inv_adversarial: {error}", file=sys.stderr)
        return 2

    try:
        output = run(
            root,
            events,
            deck=not args.no_deck,
            subjects=subjects,
            cases=cases or None,
        )
    except ValueError as error:
        print(f"lg_inv_adversarial: {error}", file=sys.stderr)
        return 2
    report_format = "json" if args.json else args.format
    if report_format == "md":
        text = _markdown_report(output, root)
    else:
        text = json.dumps(_report_document(output, root), ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    print(text)

    worst = worst_severity(output)
    threshold = SEVERITY_ORDER[args.fail_on]
    failed = (
        SEVERITY_ORDER.get(worst, 0) >= threshold
        or case_failures(output)
        or subject_failures(output)
    )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
