#!/usr/bin/env python3
"""Borradores trazables de especificación por regla para el Planner (línea INV19).

Qué hace
--------
Cruza dos cosas que ya existen y que ninguna puede contradecir: el **artefacto de planificación
congelado** (el fragmento de una oleada con su `planner_freeze` y, por ticket, su
`catala_metadata`, sus `boundary_thresholds`, sus `edge_classes`, sus `produces`/`consumes` y su
`oracle_test_file`) y el **texto fijado** de `sources/` resuelto contra el `MANIFEST`. De ese cruce
sale, por cada **regla** —cada unidad del precepto: el artículo, un apartado o una letra— un
borrador de especificación en markdown con su evidencia `fichero:línea`, y un evento `inv_spec`
con la misma información en JSON.

No modela Derecho, no escribe nada y no ejecuta Catala. Su valor es lo que **no** hace:

- **no aprueba nada**: el estado de un borrador es `borrador`, `escalado` o `no_arrancable`; nunca
  `aprobado`. La autorización es del Planner y del Auditor (AGENTS.md §2 y §5.6);
- **no simplifica una regla ambigua**: si el texto trae un marcador de ambigüedad
  (`en su caso`, `podrá`, `reglamentariamente`, `a juicio de`…) la regla se transcribe literal, se
  marca `escalado` y `needs_adr`, y `simplificacion.permitida` sigue en `false`. Tampoco se
  autoriza a simplificar una regla limpia: este script no autoriza, solo describe;
- **no arranca sin spec congelada**: sin `planner_freeze` verificado (huella SHA-256 recalculada)
  ni `catala_metadata` de ticket, el borrador sale `no_arrancable` (AGENTS.md §5.1);
- **no atribuye una remisión a la norma más probable**: una cita sin norma expresa queda
  `norma: null` con su motivo, y solo se atribuye cuando la frase nombra una única norma o remite
  a la propia ley;
- **no inventa umbrales ni fronteras**: los límites son los del ticket y los puntos de frontera se
  derivan de ellos (`u-0.01`, `u`, `u+0.01` en dinero; `±0.01` en porcentaje). Un umbral que no se
  puede derivar se declara sin derivar;
- **no lee la implementación para el Oracle**: el bloque `oracle` se construye solo con el texto
  literal, la metadata congelada, los límites y las clases de entrada. El código del Coder no entra
  (AGENTS.md §5.2) y el borrador nombra los ficheros que el Oracle **no** puede ver.

Qué reutiliza (y qué no duplica)
--------------------------------
Nada de lo que ya está resuelto se reescribe aquí:

| Pieza | De dónde sale |
| :--- | :--- |
| Dónde están los fragmentos, `digest` de la spec congelada, `find_ticket` | `backlog_fragments.py` |
| `MANIFEST`, alias de norma, índice de preceptos y apartados, citas (`extract_refs`), instantáneas (`use_for`) | `lg_backlog.py` |
| `EDGE_CLASSES` (lista cerrada), `parse_money`, `format_money`, `boundary_points` | `check_boundaries.py` |
| Notas `<small>` del texto consolidado y sus fechas de efectos | `normative_impact.py` |

La línea LG19 (inventario, impacto, cola, grafo, monitor, integración) no se repite: este módulo
no cuenta preceptos, no calcula impacto y no encola tickets; consume sus eventos como evidencia
previa y nada más.

Contrato de eventos (común a los `scripts/lg_<nombre>.py`)
---------------------------------------------------------
`run(root: pathlib.Path, events: list[dict]) -> list[dict]`, offline y determinista. Cada evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"inv_spec"` |
| `boe_id` | identificador BOE de la entrada del `MANIFEST` que se cita, o `null` |
| `article` | identificador completo del precepto (`art-24`, `art-110`, `da-61`), sin apartado |
| `tax_year` | ejercicio de esa entrada (int) o `null` |
| `source_commit` | commit fijado de esa entrada en el `MANIFEST`, o `null` |
| `evidence` | lista de cadenas `fichero:línea …` con el hecho que sostiene cada afirmación |
| `review_required` | `true` siempre: un borrador no está aprobado y no se aprueba solo |
| `payload` | objeto con `source_id`, `unit_path` (lista de strings; vacía si la regla es el artículo) y los datos de la regla |

`run` acepta además eventos de otros módulos con `article`. No filtran la salida: se usan como
**evidencia previa** del precepto. Un evento de entrada que afirme `payload.estado` `aprobado` o
`validado`, o `payload.aprobado: true`, no promociona nada: se registra como `promocion_rechazada`
con su evidencia y el borrador sigue sin aprobar.

CLI (JSON por defecto)
----------------------
```bash
python3 scripts/lg_inv_spec.py borradores                     # todos los borradores del repo
python3 scripts/lg_inv_spec.py borradores --ticket W4-PF-01   # solo los de un ticket
python3 scripts/lg_inv_spec.py borradores --article RIRPF_439_2007#art-110 --summary
python3 scripts/lg_inv_spec.py --ejemplo --summary            # el ejemplo IRPF probado
```

Documentación de uso: `docs/lg_inv_spec.md`; tests: `tests/normative/test_lg_inv_spec.py`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Iterable, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments as bf  # noqa: E402  (hermanos del script, no un paquete)
import check_boundaries as cb  # noqa: E402
import lg_backlog as lgb  # noqa: E402
import normative_impact as ni  # noqa: E402

SCHEMA = "quod.lg.inv_spec/1"
EVENT_KIND = "inv_spec"
ROOT = Path(__file__).resolve().parents[1]
MANIFEST_REL = Path("sources") / "MANIFEST.json"

#: Estados posibles de un borrador. No hay `aprobado`: ese estado no lo escribe este módulo.
ESTADO_BORRADOR = "borrador"
ESTADO_ESCALADO = "escalado"
ESTADO_NO_ARRANCABLE = "no_arrancable"

# ------------------------------------------------------------------ vocabulario de los enunciados
#
# Las listas son vocabulario, no mecanismo: describen las frases con las que el BOE introduce una
# condición, un suelo, una excepción, una definición, un cálculo o una ambigüedad. Se copian aquí
# —y no se importan de `lg_backlog`— porque allí son detalle interno de su clasificación; lo que se
# reutiliza de aquel módulo es el índice de preceptos, las citas y las instantáneas.

CONDITION_PHRASES = (
    "cuando",
    "en el supuesto de",
    "en el caso de",
    "en caso de",
    "siempre que",
    "a condición de",
    "en tanto que",
)

LIMIT_PHRASES = (
    "no podrá ser inferior",
    "no podrá exceder",
    "no podrá superar",
    "no inferior a",
    "no superior a",
    "como mínimo",
    "como máximo",
    "con el límite de",
    "con el límite máximo de",
    "el límite de",
    "en ningún caso",
)

EXCEPTION_PHRASES = (
    "no obstante",
    "salvo",
    "excepto",
    "con excepción de",
    "exceptuando",
    "no será de aplicación",
    "no se aplicará",
    "sin perjuicio de",
    "siempre que no",
)

DEFINITION_PHRASES = (
    "se entiende por",
    "se entenderá por",
    "tendrá la consideración de",
    "tendrán la consideración de",
    "a los efectos de",
    "se considera",
    "se considerará",
)

CALCULATION_PHRASES = (
    "se obtendrá",
    "se minorará",
    "se incrementará",
    "se deducirá",
    "se calculará",
    "se aplicará",
    "resultará",
    "equivaldrá",
    "consistirá en",
)

AMBIGUITY_PHRASES = (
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

#: Ambigüedades que piden una decisión previa (ADR) y las que solo piden revisión. La severidad no
#: rebaja nada: solo decide `needs_adr`.
AMBIGUITY_SEVERITY = {
    "a juicio de": "alta",
    "discrecional": "alta",
    "análoga": "alta",
    "equitativa": "alta",
    "estimará": "alta",
    "según los criterios": "alta",
    "resolución del ministerio": "alta",
    "reglamentariamente": "media",
    "en su caso": "media",
    "cuando proceda": "media",
    "según se determine": "media",
    "podrá": "baja",
    "en la forma que": "baja",
}

#: Marcadores que empiezan la línea de un apartado o de una letra en el texto consolidado.
APARTADO_RE = re.compile(r"^(?P<n>\d{1,2})(?:\\)?\.(?:\s|$)")
LETRA_RE = re.compile(r"^(?P<l>[a-z])\d?\)(?:\s|$)")
NOTE_LINE_RE = re.compile(r"^>\s*<small>")
HEADING_LINE_RE = re.compile(r"^#{1,6}\s")

#: Apartado o letra que nombra una nota de efectos («Se modifica el apartado 3», «letra c) del
#: apartado 3»): una nota se cita en la regla que enmienda, no en todas las del precepto.
NOTE_LETRA_RE = re.compile(
    r"\bletra\s+(?P<letra>[a-z])\)?\s+del\s+apartado\s+(?P<ap>\d{1,2})", re.I
)
NOTE_APARTADO_RE = re.compile(r"\bapartado\s+(?P<ap>\d{1,2})(?:\.(?P<letra>[a-z])\)?)?", re.I)

#: Declaración de un `scope` dentro de la `catala-metadata` (los sub-scopes van comentados).
SCOPE_DECL_RE = re.compile(
    r"^(?P<indent>\s*)(?P<comment>#+\s*)?(?:declaration\s+)?scope\s+(?P<name>[A-Za-z][\w]*)\s*:"
)

#: Remisión a la propia norma: «de esta ley», «del presente reglamento», «de este artículo».
SELF_NORM_RE = re.compile(
    r"\b(?:esta|la\s+presente)\s+(?:ley|norma|disposici[oó]n)\b|\beste\s+reglamento\b"
    r"|\bde\s+este\s+art[ií]culo\b",
    re.I,
)

SENTENCE_BREAK_RE = re.compile(r"(?<=[.;:])\s+(?=[A-ZÁÉÍÓÚÑ«¿¡0-9])|\n")

PERCENT_RE = re.compile(r"^(?P<num>\d{1,3}(?:[.,]\d{1,2})?)\s*%$")

#: Especificación de artículo de un ticket, con apartado y letra opcionales: `110.1.b)`.
SPEC_ARTICLE_RE = re.compile(
    r"^(?P<art>\d{1,4})(?:\.(?P<ap>\d{1,3}))?(?:\.(?P<letra>[a-z]))?\)?"
)

#: Estados que afirman aprobación: no se aceptan de un evento de entrada.
APPROVED_STATES = frozenset(
    {"aprobado", "aprobada", "validado", "validada", "cerrado", "cerrada", "firmado", "firmada"}
)


# ----------------------------------------------------------------------------------- estructuras


@dataclass(frozen=True)
class Unit:
    """Una regla: el artículo entero o una unidad suya, con sus líneas absolutas del fichero."""

    path: tuple[str, ...]
    lines: tuple[tuple[int, str], ...]

    @property
    def text(self) -> str:
        return "\n".join(text for _, text in self.lines).strip()

    @property
    def line_start(self) -> int:
        return self.lines[0][0] if self.lines else 0

    @property
    def line_end(self) -> int:
        return self.lines[-1][0] if self.lines else 0

    @property
    def suffix(self) -> str:
        return ".".join(self.path)

    def line_of(self, needle: str) -> int | None:
        """Línea donde aparece `needle` dentro de la unidad (para `fichero:línea`).

        La frase puede cruzar el salto de línea con el que el texto consolidado parte el párrafo:
        se prueba el marcador entero y, si no, sus primeros tokens. Nunca se devuelve una línea
        por una palabra suelta de menos de cuatro letras, que casaría con cualquier parte.
        """
        words = needle.split()
        if not words:
            return None
        for size in (len(words), 3, 2, 1):
            if size > len(words):
                continue
            probe = " ".join(words[:size]).strip()
            if size == 1 and len(probe) < 4:
                break
            for number, text in self.lines:
                if probe in text:
                    return number
        return None


@dataclass(frozen=True)
class TicketRef:
    """Un ticket de un fragmento con su spec congelada, tal como está en disco."""

    fragment_rel: str
    fragment_data: dict[str, Any]
    ticket: dict[str, Any]
    line: int
    freeze_line: int = 0

    @property
    def id(self) -> str:
        return str(self.ticket.get("id") or "")

    @property
    def freeze(self) -> dict[str, Any]:
        value = self.fragment_data.get("planner_freeze")
        return value if isinstance(value, dict) else {}


@dataclass
class Resolved:
    """El precepto resuelto contra el `MANIFEST`: entrada que rige el ejercicio y sus reglas."""

    base: lgb.Norm
    entry: lgb.Norm
    precepto: lgb.Precepto
    units: list[Unit]
    file_rel: str
    not_units: list[Unit] = field(default_factory=list)
    notes: list[dict[str, Any]] = field(default_factory=list)
    evidence: list[str] = field(default_factory=list)
    base_file_rel: str = ""

    def view(self, unit: Unit) -> "Resolved":
        """Vista de la entrada que **transcribe** la unidad: la instantánea o, si falta, la base.

        Una unidad que la instantánea declara y no transcribe no se puede citar como redacción del
        ejercicio: su `source_id`, su `commit` y su `fichero` son los de la entrada base.
        """
        if not any(unit.path == other.path for other in self.not_units):
            return self
        return Resolved(
            base=self.base,
            entry=self.base,
            precepto=self.precepto,
            units=self.units,
            file_rel=self.base_file_rel or self.file_rel,
            not_units=self.not_units,
            notes=self.notes,
            evidence=self.evidence,
            base_file_rel=self.base_file_rel,
        )


class Context:
    """Estado de una ejecución: manifiesto, alias, ficheros leídos y preceptos ya resueltos."""

    def __init__(self, root: Path) -> None:
        self.root = Path(root)
        self.norms = lgb.load_manifest(self.root)
        self.by_id = {norm.id: norm for norm in self.norms}
        extra: list[tuple[str, str]] = []
        for path, data in bf.load_fragments(self.root):
            source_norm = data.get("source_norm")
            if isinstance(source_norm, str) and source_norm:
                extra.append((bf.fragment_slug(data, path), source_norm))
        self.aliases = lgb.alias_index(self.norms, extra)
        self.entries = lgb.source_entries_by_precepto(self.norms)
        self._lines: dict[str, list[str]] = {}
        self._preceptos: dict[str, dict[str, lgb.Precepto]] = {}
        self._notes: dict[str, list[dict[str, Any]]] = {}
        self._resolved: dict[tuple[str, str], "Resolved | None"] = {}
        self.manifest_lines = self._manifest_lines()

    # -- ficheros ---------------------------------------------------------------------------
    def rel_lines(self, relative: Path | str) -> list[str]:
        key = str(relative)
        if key not in self._lines:
            path = self.root / relative
            try:
                self._lines[key] = path.read_text(encoding="utf-8").splitlines()
            except OSError:
                self._lines[key] = []
        return self._lines[key]

    def _manifest_lines(self) -> dict[str, int]:
        """Línea del `MANIFEST` donde aparece cada id de norma (evidencia `fichero:línea`)."""
        if not (self.root / MANIFEST_REL).is_file():
            return {}
        lines = self.rel_lines(MANIFEST_REL)
        found: dict[str, int] = {}
        for norm in self.norms:
            needle = f'"{norm.id}"'
            for number, text in enumerate(lines, start=1):
                if needle in text:
                    found[norm.id] = number
                    break
        return found

    def file_rel(self, norm: lgb.Norm) -> str:
        return Path(norm.local_path).as_posix() if norm.local_path else ""

    # -- preceptos --------------------------------------------------------------------------
    def preceptos(self, norm: lgb.Norm) -> dict[str, lgb.Precepto]:
        if norm.id in self._preceptos:
            return self._preceptos[norm.id]
        relative = self.file_rel(norm)
        lines = self.rel_lines(relative) if relative else []
        indexed: dict[str, lgb.Precepto] = {}
        if lines:
            for precepto in lgb.index_preceptos("\n".join(lines)):
                indexed.setdefault(precepto.id, precepto)
        self._preceptos[norm.id] = indexed
        return indexed

    def notes(self, norm: lgb.Norm) -> list[dict[str, Any]]:
        if norm.id in self._notes:
            return self._notes[norm.id]
        relative = self.file_rel(norm)
        lines = self.rel_lines(relative) if relative else []
        self._notes[norm.id] = ni.extract_notes(lines) if lines else []
        return self._notes[norm.id]

    def units(self, norm: lgb.Norm, precepto: lgb.Precepto) -> list[Unit]:
        relative = self.file_rel(norm)
        lines = self.rel_lines(relative)
        if not lines:
            return []
        body = lines[precepto.line_start : precepto.line_end]
        return parse_units(body, precepto.line_start + 1)

    def resolve(self, base_id: str, precept_id: str) -> "Resolved | None":
        """Resuelve un precepto: entrada que rige el ejercicio, reglas y notas de vigencia."""
        key = (base_id, precept_id)
        if key in self._resolved:
            return self._resolved[key]
        base = self.by_id.get(base_id)
        resolved: Resolved | None = None
        if base is not None:
            entry = self.entries.get((base.id, precept_id), base)
            precepto = self.preceptos(entry).get(precept_id)
            if precepto is None and entry.id != base.id:
                # La instantánea declara el precepto y no lo transcribe: se lee el texto de la
                # entrada base, marcado como tal; nunca se presenta como redacción del ejercicio.
                entry = base
                precepto = self.preceptos(base).get(precept_id)
            if precepto is not None:
                resolved = self._build_resolved(base, entry, precepto)
        self._resolved[key] = resolved
        return resolved

    def _build_resolved(self, base: lgb.Norm, entry: lgb.Norm, precepto: lgb.Precepto) -> Resolved:
        units = self.units(entry, precepto)
        file_rel = self.file_rel(entry)
        evidence = [
            f"{file_rel}:{precepto.line_start}-{precepto.line_end} precepto {precepto.id} "
            f"(«{precepto.title}») de {entry.id}"
        ]
        not_units: list[Unit] = []
        if entry.id != base.id:
            evidence.append(
                f"{MANIFEST_REL.as_posix()}:{self.manifest_lines.get(entry.id, 0)} la instantánea "
                f"{entry.id} declara este precepto en su `use_for`"
            )
            base_precepto = self.preceptos(base).get(precepto.id)
            if base_precepto is not None:
                index = {unit.path for unit in units}
                not_units = [
                    unit for unit in self.units(base, base_precepto) if unit.path not in index
                ]
                if not_units:
                    evidence.append(
                        f"{self.file_rel(base)}:{base_precepto.line_start} la entrada base "
                        f"{base.id} trae {len(not_units)} unidad(es) que la instantánea no transcribe"
                    )
        notes: list[dict[str, Any]] = []
        seen_notes: set[tuple[str, int]] = set()
        entradas = (
            (entry, precepto),
            (base, self.preceptos(base).get(precepto.id)),
        )
        for norm, precepto_of_norm in entradas:
            if precepto_of_norm is None:
                continue
            rel = self.file_rel(norm)
            for note in self.notes(norm):
                if not precepto_of_norm.line_start <= note["line"] <= precepto_of_norm.line_end:
                    continue
                key = (rel, int(note["line"]))
                if key in seen_notes:
                    continue
                seen_notes.add(key)
                notes.append(dict(note, evidencia=f"{rel}:{note['line']}", entrada=norm.id))
        notes.sort(key=lambda item: (item["entrada"] != entry.id, item["line"]))
        return Resolved(
            base=base,
            entry=entry,
            precepto=precepto,
            units=units,
            file_rel=file_rel,
            not_units=not_units,
            notes=notes,
            evidence=evidence,
            base_file_rel=self.file_rel(base),
        )


# ------------------------------------------------------------------------------- descomposición


def parse_units(lines: Sequence[str], first_line: int) -> list[Unit]:
    """Descompone el cuerpo de un precepto en reglas: artículo, apartados y letras.

    Las notas `<small>` y los encabezados no son texto operativo: se quedan fuera de la regla y se
    emiten aparte (`payload.notas`). Un artículo sin marcadores de apartado es una sola regla con
    `path` vacío (`art-24`).
    """
    units: list[Unit] = []
    current_path: tuple[str, ...] = ()
    bucket: list[tuple[int, str]] = []

    def close() -> None:
        if bucket and any(text.strip() for _, text in bucket):
            units.append(Unit(current_path, tuple(bucket)))

    for offset, line in enumerate(lines):
        number = first_line + offset
        if NOTE_LINE_RE.match(line) or HEADING_LINE_RE.match(line):
            continue
        apartado = APARTADO_RE.match(line)
        if apartado:
            close()
            current_path = (apartado.group("n"),)
            bucket = [(number, line)]
            continue
        letra = LETRA_RE.match(line)
        if letra and current_path:
            close()
            current_path = current_path[:1] + (letra.group("l"),)
            bucket = [(number, line)]
            continue
        bucket.append((number, line))
    close()
    return units


def _sentence_at(text: str, position: int) -> str:
    """Frase que contiene `position`, para atribuir una remisión sin salir de su oración."""
    start = 0
    end = len(text)
    for match in SENTENCE_BREAK_RE.finditer(text):
        if match.end() <= position:
            start = match.end()
        else:
            end = match.start()
            break
    return text[start:end].strip()


def _mentions_unit(text: str, unit_path: Sequence[str], number: str) -> bool:
    """¿La especificación nombra exactamente esta unidad? `110.1` no nombra al `110.1.b)`."""
    if not text:
        return False
    if not unit_path:
        pattern = rf"(?<![\w.]){re.escape(number)}(?![\d.\w])"
    else:
        pattern = rf"(?<![\w.]){re.escape(number)}\.{re.escape('.'.join(unit_path))}(?![\w])"
    return re.search(pattern, text) is not None


# -------------------------------------------------------------------------------- spec congelada


def scope_blocks(metadata: str | None) -> list[dict[str, Any]]:
    """`scopes` declarados en una `catala-metadata`, con su bloque literal y su línea."""
    blocks: list[dict[str, Any]] = []
    if not metadata:
        return blocks
    open_block: dict[str, Any] | None = None
    for number, line in enumerate(metadata.splitlines(), start=1):
        match = SCOPE_DECL_RE.match(line)
        if match:
            if open_block is not None:
                open_block["texto"] = "\n".join(open_block.pop("_lineas")).strip()
                blocks.append(open_block)
            open_block = {
                "scope": match.group("name"),
                "linea": number,
                "comentado": bool(match.group("comment")),
                "_lineas": [line],
            }
            continue
        if open_block is not None:
            open_block["_lineas"].append(line)
    if open_block is not None:
        open_block["texto"] = "\n".join(open_block.pop("_lineas")).strip()
        blocks.append(open_block)
    return blocks


def _freeze_of_fragment(ticket: TicketRef) -> dict[str, Any]:
    """Bloque `freeze` del fragmento: huella declarada frente a huella recalculada."""
    freeze = ticket.freeze
    metadata = freeze.get("catala_metadata")
    declared = freeze.get("catala_metadata_sha256")
    block: dict[str, Any] = {
        "ambito": "fragmento",
        "fichero": ticket.fragment_rel,
        "estado": "ausente",
        "verificada": False,
        "catala_metadata_sha256": declared if isinstance(declared, str) else None,
        "recalculada": None,
        "frozen_at": freeze.get("frozen_at"),
        "scopes": [],
        "fuente": f"{ticket.fragment_rel} planner_freeze",
    }
    if isinstance(metadata, str) and metadata.strip():
        recalculada = bf.digest(metadata)
        block["recalculada"] = recalculada
        block["verificada"] = bool(declared) and recalculada == declared
        block["estado"] = "congelada" if block["verificada"] else "huella_no_casa"
        block["scopes"] = [item["scope"] for item in scope_blocks(metadata)]
    return block


def _freeze_of_ticket(ticket: TicketRef) -> dict[str, Any]:
    """Bloque `freeze` del ticket: su `catala_metadata` congelada y los scopes que declara."""
    metadata = ticket.ticket.get("catala_metadata")
    declared = ticket.ticket.get("catala_metadata_sha256")
    block: dict[str, Any] = {
        "ambito": "ticket",
        "fichero": ticket.fragment_rel,
        "estado": "ausente",
        "verificada": False,
        "catala_metadata_sha256": declared if isinstance(declared, str) else None,
        "recalculada": None,
        "fuente": f"{ticket.fragment_rel}:{ticket.line} ticket {ticket.id}",
        "scopes": [],
        "bloques": [],
    }
    if isinstance(metadata, str) and metadata.strip():
        recalculada = bf.digest(metadata)
        block["recalculada"] = recalculada
        block["verificada"] = bool(declared) and recalculada == declared
        block["estado"] = "congelada" if block["verificada"] else "huella_no_casa"
        scopes = [item for item in (ticket.ticket.get("scopes") or []) if isinstance(item, str)]
        block["bloques"] = _frozen_scope_blocks(scope_blocks(metadata), scopes)
        block["scopes"] = [item["scope"] for item in scope_blocks(metadata)]
    return block


def _frozen_scope_blocks(
    blocks: Sequence[dict[str, Any]], scopes: Sequence[str]
) -> list[dict[str, Any]]:
    """Bloques de la metadata congelada de los `scopes` que declara el ticket.

    La `catala-metadata` viaja una sola vez en el evento (`freeze.ticket.bloques`) y solo para los
    scopes del ticket: repetirla en cada bloque y en cada regla multiplicaba por seis el tamaño del
    volcado sin añadir un dato.
    """
    wanted = set(scopes)
    return [
        {"scope": block["scope"], "texto": block["texto"], "comentado": block["comentado"]}
        for block in blocks
        if not wanted or block["scope"] in wanted
    ]


# ----------------------------------------------------------------------------------- enunciados


#: Caché de frases: el texto sin acentos del marcador y, si lo pide, su patrón con límite de
#: palabra. Compilar 55 expresiones por cada regla del repo multiplicaba por ocho el coste del
#: recorrido sin cambiar una sola respuesta.
_PHRASE_CACHE: dict[str, tuple[str, "re.Pattern[str] | None"]] = {}


def _phrase_matcher(phrase: str) -> tuple[str, "re.Pattern[str] | None"]:
    cached = _PHRASE_CACHE.get(phrase)
    if cached is None:
        needle = lgb.strip_accents(phrase)
        pattern = None
        if needle and phrase[:1].isalpha() and not phrase.endswith(" "):
            # Se exige límite de palabra: «si» dentro de «así» no es una condición.
            pattern = re.compile(rf"(?<![\wáéíóúñ]){re.escape(needle)}(?![\wáéíóúñ])")
        cached = (needle, pattern)
        _PHRASE_CACHE[phrase] = cached
    return cached


def _phrases(lowered: str, phrases: Sequence[str]) -> list[str]:
    """Frases presentes en el texto ya normalizado, en el orden en que aparecen."""
    found: list[tuple[int, str]] = []
    for phrase in phrases:
        needle, pattern = _phrase_matcher(phrase)
        if not needle:
            continue
        if pattern is not None:
            match = pattern.search(lowered)
            if match is None:
                continue
            found.append((match.start(), phrase))
            continue
        position = lowered.find(needle)
        if position >= 0:
            found.append((position, phrase))
    found.sort()
    return [phrase for _, phrase in found]


def normalize(text: str) -> str:
    """Texto sin acentos y con los espacios colapsados.

    El consolidado parte los párrafos a mitad de frase, así que «no podrá ser inferior» puede venir
    en dos líneas: comparar sin colapsar los espacios perdería justo el marcador que importa.
    """
    return re.sub(r"\s+", " ", lgb.strip_accents(text)).strip()


#: Un «podrá» que forma parte de un suelo o un techo del texto no es discrecionalidad.
LIMIT_POWER_PHRASES = tuple(
    phrase for phrase in LIMIT_PHRASES if "podrá" in phrase
)


def _is_limit_power(lowered: str, phrase: str) -> bool:
    """¿El marcador aparece dentro de una expresión de suelo o techo del propio texto?"""
    if lgb.strip_accents(phrase) != "podra":
        return False
    return any(lgb.strip_accents(item) in lowered for item in LIMIT_POWER_PHRASES)


def enunciados(
    unit: Unit, resolved: Resolved, lowered: str | None = None
) -> list[dict[str, Any]]:
    """Enunciados de la regla: condición, límite, excepción, definición, cálculo y ambigüedad."""
    items: list[dict[str, Any]] = []
    lowered = normalize(unit.text) if lowered is None else lowered
    kind_of = (
        (CONDITION_PHRASES, "condicion"),
        (LIMIT_PHRASES, "limite"),
        (EXCEPTION_PHRASES, "excepcion"),
        (DEFINITION_PHRASES, "definicion"),
        (CALCULATION_PHRASES, "calculo"),
        (AMBIGUITY_PHRASES, "ambiguedad"),
    )
    for phrases, kind in kind_of:
        for phrase in _phrases(lowered, phrases):
            if kind == "ambiguedad" and _is_limit_power(lowered, phrase):
                # «no podrá ser inferior» es un suelo, no una facultad discrecional.
                continue
            line = unit.line_of(phrase) or unit.line_start
            item: dict[str, Any] = {
                "tipo": kind,
                "marcador": phrase,
                "evidencia": f"{resolved.file_rel}:{line} «{phrase}»",
            }
            if kind == "ambiguedad":
                item["severidad"] = AMBIGUITY_SEVERITY.get(phrase, "media")
            items.append(item)
    return items


def note_paths(text: str) -> list[tuple[str, ...]]:
    """Unidades que nombra una nota de efectos, de lo más específico a lo más general."""
    paths: list[tuple[str, ...]] = []
    for match in NOTE_LETRA_RE.finditer(text):
        path = (match.group("ap"), match.group("letra"))
        if path not in paths:
            paths.append(path)
    for match in NOTE_APARTADO_RE.finditer(text):
        apartado, letra = match.group("ap"), match.group("letra")
        path = (apartado,) + ((letra,) if letra else ())
        if path not in paths:
            paths.append(path)
    return paths


def note_applies(text: str, unit: Unit, units: Sequence[Unit]) -> bool:
    """¿La nota enmienda esta regla? Sin apartado nombrado, la nota es del precepto entero."""
    paths = note_paths(text)
    if not paths:
        return unit.path == (units[0].path if units else ())
    return any(unit.path[: len(path)] == path for path in paths)


def remisiones(unit: Unit, resolved: Resolved, aliases: dict[str, str]) -> list[dict[str, Any]]:
    """Remisiones del literal: destino, si la frase nombra la norma y con qué marcador."""
    out: list[dict[str, Any]] = []
    text = unit.text
    extraction = lgb.extract_refs(text)
    for ref in extraction.refs:
        sentence = _sentence_at(text, ref.position)
        line = unit.line_of(sentence) or unit.line_start
        own = SELF_NORM_RE.search(sentence) is not None
        named = [norm for _, _, norm, _ in lgb.detect_norm_mentions(sentence, aliases) if norm]
        unique = sorted(set(named))
        if own and not unique:
            target, motive = resolved.base.id, "la frase remite a la propia norma"
        elif len(unique) == 1:
            target, motive = unique[0], "la frase nombra una única norma"
        elif not unique:
            target, motive = None, "la frase no nombra la norma de la remisión"
        else:
            target, motive = None, "la frase nombra más de una norma"
        out.append(
            {
                "precepto": ref.id,
                "apartados": list(ref.apartados),
                "norma": target,
                "motivo": motive,
                "autonoma": bool(
                    re.search(r"\bde\s+este\s+art[ií]culo\b|\bel\s+apartado\b", sentence, re.I)
                ),
                "evidencia": f"{resolved.file_rel}:{line} remisión a {ref.id}",
                "oracion": sentence,
            }
        )
    for unparsed in extraction.unparsed:
        out.append(
            {
                "precepto": None,
                "apartados": [],
                "norma": None,
                "motivo": "cita sin resolver en el texto",
                "texto_sin_resolver": unparsed,
                "evidencia": f"{resolved.file_rel}:{unit.line_start} cita ilegible «{unparsed}»",
            }
        )
    return out


def excepciones(
    unit: Unit, resolved: Resolved, index: int, lowered: str | None = None
) -> list[dict[str, Any]]:
    """Excepciones y suelos del literal, con un `label` propuesto y nunca aplicado."""
    out: list[dict[str, Any]] = []
    lowered = normalize(unit.text) if lowered is None else lowered
    for tipo, phrases in (("excepcion", EXCEPTION_PHRASES), ("limite", LIMIT_PHRASES)):
        for phrase in _phrases(lowered, phrases):
            line = unit.line_of(phrase) or unit.line_start
            slug = re.sub(r"[^a-z0-9]+", "_", lgb.strip_accents(phrase)).strip("_")
            base = resolved.precepto.id.replace("-", "_")
            suffix = f"_{unit.suffix.replace('.', '_')}" if unit.path else ""
            out.append(
                {
                    "tipo": tipo,
                    "marcador": phrase,
                    "label_propuesto": f"{base}{suffix}_{slug}_{index}",
                    "propuesta": True,
                    "modelado": "label + exception (nunca una condición negativa artificial)",
                    "evidencia": f"{resolved.file_rel}:{line} «{phrase}»",
                }
            )
    return out


# ------------------------------------------------------------------------ límites y fronteras


#: Caché por umbral: el mismo ticket declara el mismo umbral para todas sus reglas.
_FRONTERAS_CACHE: dict[str, tuple[dict[str, Any], ...]] = {}


def fronteras(threshold: str) -> list[dict[str, Any]]:
    """Puntos de frontera derivados de un umbral: `u-0.01`, `u`, `u+0.01`.

    En dinero se reutilizan `check_boundaries.parse_money`, `format_money` y `boundary_points`; en
    porcentaje se derivan al mismo paso. Lo que no se puede derivar se declara sin derivar.
    """
    cached = _FRONTERAS_CACHE.get(threshold)
    if cached is None:
        cached = tuple(_fronteras_of(threshold))
        _FRONTERAS_CACHE[threshold] = cached
    return [dict(item) for item in cached]


def _fronteras_of(threshold: str) -> list[dict[str, Any]]:
    money = cb.parse_money(threshold)
    if money is not None:
        return [
            {"valor": cb.format_money(point), "derivado": True, "regla": "u±0.01"}
            for point in cb.boundary_points(threshold)
        ]
    percent = PERCENT_RE.match(threshold.strip())
    if percent:
        try:
            value = Decimal(percent.group("num").replace(",", "."))
        except InvalidOperation:  # pragma: no cover - el patrón ya excluye lo no numérico
            return []
        points = [value - Decimal("0.01"), value, value + Decimal("0.01")]
        return [
            {"valor": f"{point:.2f}".replace(".", ",") + " %", "derivado": True, "regla": "u±0.01"}
            for point in points
            if point >= 0
        ]
    return [
        {
            "valor": threshold,
            "derivado": False,
            "motivo": "el umbral no es dinero ni porcentaje: no se derivan puntos de frontera",
        }
    ]


def limites(ticket: TicketRef, unit: Unit, resolved: Resolved) -> list[dict[str, Any]]:
    """Umbrales del ticket, con su artículo y si nombran esta regla."""
    thresholds = ticket.ticket.get("boundary_thresholds") or []
    attributed = ticket.ticket.get("threshold_articles")
    out: list[dict[str, Any]] = []
    for threshold in thresholds:
        if not isinstance(threshold, str):
            continue
        article_text = (
            attributed.get(threshold) if isinstance(attributed, dict) else None
        )
        if isinstance(article_text, str):
            de_esta_unidad: bool | None = _mentions_unit(
                article_text, unit.path, resolved.precepto.number
            )
        else:
            article_text, de_esta_unidad = None, None
        relevante = de_esta_unidad is not False
        out.append(
            {
                "valor": threshold,
                "articulo": article_text,
                "de_esta_unidad": de_esta_unidad,
                "fronteras": fronteras(threshold) if relevante else [],
                "evidencia": f"{ticket.fragment_rel}:{ticket.line} ticket {ticket.id} "
                f"declara el umbral «{threshold}»",
            }
        )
    return out


def edge_classes(ticket: TicketRef) -> dict[str, Any]:
    """Clases de entrada del ticket, contrastadas con la lista cerrada de `check_boundaries`."""
    declared = [item for item in (ticket.ticket.get("edge_classes") or []) if isinstance(item, str)]
    known = [item for item in declared if item in cb.EDGE_CLASSES]
    unknown = [item for item in declared if item not in cb.EDGE_CLASSES]
    return {
        "declaradas": declared,
        "conocidas": known,
        "desconocidas": unknown,
        "strict": bool(ticket.ticket.get("edge_classes_strict")),
        "zero_divisor_fields": [
            item
            for item in (ticket.ticket.get("zero_divisor_fields") or [])
            if isinstance(item, str)
        ],
        "lista_cerrada": list(cb.EDGE_CLASSES),
        "evidencia": f"{ticket.fragment_rel}:{ticket.line} ticket {ticket.id} declara "
        f"edge_classes {declared}",
    }


# ------------------------------------------------------------------------------------- Oracle


def oracle(
    unit: Unit,
    resolved: Resolved,
    ticket: TicketRef,
    rule_limites: Sequence[dict[str, Any]],
    rule_edges: dict[str, Any],
    frozen: Sequence[dict[str, Any]],
) -> dict[str, Any]:
    """Vista independiente del Oracle: solo texto, spec congelada, límites y clases de entrada.

    No se lee `src/`: lo que el Oracle puede ver se construye con `sources/` y el artefacto
    congelado, y los ficheros del Coder se nombran como prohibidos (AGENTS.md §5.2).
    """
    cases: list[dict[str, Any]] = []
    for limit in rule_limites:
        if limit.get("de_esta_unidad") is False:
            continue
        for point in limit["fronteras"]:
            if not point.get("derivado"):
                continue
            cases.append(
                {
                    "clase": "frontera",
                    "umbral": limit["valor"],
                    "valor": point["valor"],
                    "origen": limit.get("articulo") or "umbral del ticket",
                    "evidencia": limit["evidencia"],
                }
            )
    for edge in rule_edges["declaradas"]:
        cases.append(
            {
                "clase": "edge_class",
                "umbral": None,
                "valor": edge,
                "origen": "edge_classes del ticket"
                + (" (strict)" if rule_edges["strict"] else ""),
                "evidencia": rule_edges["evidencia"],
            }
        )
    for divisor in rule_edges["zero_divisor_fields"]:
        cases.append(
            {
                "clase": "zero_divisor",
                "umbral": None,
                "valor": divisor,
                "origen": "zero_divisor_fields del ticket",
                "evidencia": rule_edges["evidencia"],
            }
        )
    forbidden = [
        path
        for path in (ticket.ticket.get("target_file"), ticket.ticket.get("test_file"))
        if isinstance(path, str)
    ]
    evidence = []
    if ticket.ticket.get("oracle_test_file"):
        evidence.append(
            f"{ticket.fragment_rel}:{ticket.line} ticket {ticket.id} declara su Oracle en "
            f"{ticket.ticket.get('oracle_test_file')}"
        )
    return {
        "puede_ver": {
            "literal": "payload.literal",
            "span": f"{resolved.file_rel}:{unit.line_start}-{unit.line_end}",
            "source_id": resolved.entry.id,
            "catala_metadata": [block["scope"] for block in frozen],
            "catala_metadata_texto": "payload.freeze.ticket.bloques",
            "limites": [limit["valor"] for limit in rule_limites],
            "edge_classes": rule_edges["declaradas"],
        },
        "no_puede_ver": forbidden,
        "calculo": (
            "a mano desde el BOE (texto literal y spec congelada); nunca desde el código del Coder"
        ),
        "fichero": ticket.ticket.get("oracle_test_file"),
        "casos": cases,
        "evidencia": evidence,
    }


# ----------------------------------------------------------------------------------- borrador


def _bullets(items: Iterable[str]) -> list[str]:
    return [f"- {item}" for item in items]


def render(
    rule_id: str,
    unit: Unit,
    resolved: Resolved,
    rule_enunciados: Sequence[dict[str, Any]],
    rule_limites: Sequence[dict[str, Any]],
    rule_dependencias: dict[str, Any],
    rule_excepciones: Sequence[dict[str, Any]],
    rule_edges: dict[str, Any],
    freeze_fragment: dict[str, Any],
    freeze_ticket: dict[str, Any],
    frozen: Sequence[dict[str, Any]],
    rule_oracle: dict[str, Any],
    ticket: TicketRef,
    estado: str,
    motivos: Sequence[str],
) -> str:
    """Borrador en markdown, con la evidencia de cada afirmación."""
    origen = (
        f" (instantánea de {resolved.base.id})"
        if resolved.entry.id != resolved.base.id
        else ""
    )
    ejercicio = (
        resolved.entry.tax_year if resolved.entry.tax_year is not None else "no declarado"
    )
    lines: list[str] = [
        f"### Borrador de especificación — {rule_id}",
        "",
        f"**Estado**: `{estado}` · **sin aprobar** · revisión del Planner obligatoria.",
        "",
        "#### 1. Fuente",
        "",
        f"- Norma: `{resolved.entry.id}`"
        f"{origen}"
        f", BOE `{resolved.entry.boe_id or 'no declarado'}`"
        f", ejercicio {ejercicio}.",
        f"- Commit fijado: `{resolved.entry.commit or 'no declarado'}`.",
        f"- Precepto: `{resolved.precepto.id}` «{resolved.precepto.title}».",
        f"- Unidad: `{unit.suffix or 'artículo completo'}` (`unit_path` = `{list(unit.path)}`).",
        f"- Líneas: `{resolved.file_rel}:{unit.line_start}-{unit.line_end}`.",
        "",
        "#### 2. Texto literal",
        "",
        "```text",
        unit.text,
        "```",
        "",
        "#### 3. Enunciados detectados",
        "",
    ]
    if rule_enunciados:
        lines.extend(
            _bullets(
                f"`{item['tipo']}` «{item['marcador']}» — {item['evidencia']}"
                + (f" (severidad {item['severidad']})" if item.get("severidad") else "")
                for item in rule_enunciados
            )
        )
    else:
        lines.append(
            "- ninguno: el literal no trae marcadores de condición, límite, excepción, "
            "definición ni cálculo."
        )
    lines.extend(["", "#### 4. Límites y fronteras", ""])
    if rule_limites:
        marca = {True: "de esta regla", False: "de otra regla del ticket", None: "sin atribuir"}
        for limit in rule_limites:
            puntos = ", ".join(
                f"`{point['valor']}`" if point.get("derivado") else f"`{point['valor']}` (sin derivar)"
                for point in limit["fronteras"]
            )
            frontera = f"fronteras: {puntos}" if puntos else "sin fronteras en esta regla"
            lines.append(
                f"- `{limit['valor']}` — {marca[limit.get('de_esta_unidad')]}; "
                f"{frontera}; {limit['evidencia']}"
            )
    else:
        lines.append("- el ticket no declara umbrales.")
    lines.extend(["", "#### 5. Clases de entrada", ""])
    if rule_edges["declaradas"]:
        lines.append(
            f"- {', '.join('`' + item + '`' for item in rule_edges['declaradas'])}"
            f"{' (strict)' if rule_edges['strict'] else ''} — {rule_edges['evidencia']}"
        )
        if rule_edges["desconocidas"]:
            lines.append(
                "- fuera de la lista cerrada de `check_boundaries.EDGE_CLASSES`: "
                + ", ".join(rule_edges["desconocidas"])
            )
    else:
        lines.append("- el ticket no declara clases de entrada.")
    lines.extend(["", "#### 6. Dependencias", ""])
    dependencias: list[str] = []
    for item in rule_dependencias.get("produces") or []:
        dependencias.append(
            f"produce `{item.get('scope')}.{item.get('name')}` : `{item.get('type')}`"
        )
    for item in rule_dependencias.get("consumes") or []:
        origin = item.get("from") or item.get("from_scope")
        donde = f"del ticket `{origin}`" if origin else "del llamador"
        dependencias.append(
            f"consume `{item.get('scope')}.{item.get('name')}` : `{item.get('type')}` ({donde})"
        )
    for item in rule_dependencias.get("depends_on") or []:
        dependencias.append(f"depende del ticket `{item}`")
    for item in rule_dependencias.get("remisiones") or []:
        target = item.get("precepto") or "cita sin resolver"
        norma = item.get("norma") or f"norma no expresa ({item.get('motivo')})"
        dependencias.append(f"remite a `{target}` de `{norma}` — {item.get('evidencia')}")
    lines.extend(_bullets(dependencias) if dependencias else ["- ninguna declarada ni detectada."])
    lines.extend(["", "#### 7. Excepciones", ""])
    if rule_excepciones:
        lines.extend(
            _bullets(
                f"`{item['tipo']}` «{item['marcador']}» → `label` propuesto "
                f"`{item['label_propuesto']}` ({item['modelado']}) — {item['evidencia']}"
                for item in rule_excepciones
            )
        )
    else:
        lines.append("- ninguna: el literal no abre excepción ni suelo.")
    ambiguas = [item for item in rule_enunciados if item["tipo"] == "ambiguedad"]
    lines.extend(["", "#### 8. Regla ambigua (no se simplifica)", ""])
    if ambiguas:
        lines.extend(
            _bullets(
                f"«{item['marcador']}» (severidad {item['severidad']}) — {item['evidencia']}"
                for item in ambiguas
            )
        )
        lines.append("")
        lines.append(
            "La regla se transcribe tal cual: no se colapsa a una condición ni a una expresión, y "
            "`simplificacion.permitida` queda en `false`."
        )
    else:
        lines.append(
            "- no se detecta ambigüedad en el literal; aun así, este módulo no autoriza "
            "simplificaciones (la decisión es del Planner)."
        )
    lines.extend(["", "#### 9. Spec congelada", ""])
    lines.append(
        f"- Fragmento `{freeze_fragment['fichero']}`: `{freeze_fragment['estado']}`"
        + (
            f", huella recalculada `{freeze_fragment['recalculada']}`"
            if freeze_fragment.get("recalculada")
            else " (sin `planner_freeze`)"
        )
    )
    lines.append(
        f"- Ticket `{ticket.id}`: `{freeze_ticket['estado']}`"
        + (
            f", huella recalculada `{freeze_ticket['recalculada']}`, scopes "
            + ", ".join(f"`{scope}`" for scope in freeze_ticket.get("scopes") or [])
            if freeze_ticket.get("recalculada")
            else " (sin `catala_metadata`)"
        )
    )
    if frozen:
        lines.extend(["", "```text"])
        lines.extend(block["texto"] for block in frozen)
        lines.append("```")
    lines.extend(["", "#### 10. Oracle independiente", ""])
    lines.append(f"- Fichero del Oracle: `{rule_oracle.get('fichero') or 'no declarado'}`.")
    lines.append(f"- Cálculo: {rule_oracle['calculo']}.")
    if rule_oracle["no_puede_ver"]:
        lines.append(
            "- No puede ver: " + ", ".join(f"`{path}`" for path in rule_oracle["no_puede_ver"]) + "."
        )
    if rule_oracle["casos"]:
        lines.extend(
            _bullets(
                f"`{case['clase']}` {case.get('umbral') or ''} → `{case['valor']}`".replace(
                    "  ", " "
                )
                for case in rule_oracle["casos"]
            )
        )
    else:
        lines.append("- sin casos derivables: el ticket no aporta umbrales ni clases de entrada.")
    lines.extend(["", "#### 11. Revisión", ""])
    lines.extend(_bullets(motivos) if motivos else ["- ninguna."])
    lines.append("")
    lines.append(
        "Este borrador no acredita nada por sí mismo: el Planner decide, el Coder implementa y el "
        "Auditor rechaza si el diff no casa con el texto literal."
    )
    return "\n".join(lines)


# ----------------------------------------------------------------------------------- eventos


def _tickets(root: Path) -> list[TicketRef]:
    """Tickets de todos los ficheros que declaran tickets, deduplicados por `id`."""
    seen: set[str] = set()
    out: list[TicketRef] = []
    for path in bf.ticket_source_paths(root):
        relative = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
            data = json.loads(text)
        except (OSError, ValueError):
            continue
        if not isinstance(data, dict):
            continue
        lines = text.splitlines()
        for ticket in data.get("tickets") or []:
            if not isinstance(ticket, dict):
                continue
            ticket_id = str(ticket.get("id") or "")
            if not ticket_id or ticket_id in seen:
                continue
            seen.add(ticket_id)
            needle = f'"{ticket_id}"'
            line = next(
                (number for number, value in enumerate(lines, start=1) if needle in value),
                0,
            )
            freeze_line = next(
                (
                    number
                    for number, value in enumerate(lines, start=1)
                    if '"planner_freeze"' in value
                ),
                0,
            )
            out.append(TicketRef(relative, data, ticket, line, freeze_line))
    return out


def _prior_evidence(events: Sequence[dict]) -> tuple[dict[str, list[dict]], list[dict]]:
    """Eventos de otros módulos: evidencia por precepto y promociones rechazadas."""
    evidence: dict[str, list[dict]] = {}
    rejected: list[dict] = []
    for event in events or []:
        if not isinstance(event, dict):
            continue
        payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
        state = payload.get("estado")
        approved = payload.get("aprobado") is True or (
            isinstance(state, str) and lgb.strip_accents(state) in APPROVED_STATES
        )
        record: dict = {
            "kind": event.get("kind"),
            "article": event.get("article"),
            "source_commit": event.get("source_commit"),
            "review_required": bool(event.get("review_required")),
            "evidence": [item for item in event.get("evidence") or [] if isinstance(item, str)],
        }
        if approved:
            rejected.append({**record, "estado_afirmado": state or "aprobado"})
            continue
        article = event.get("article")
        if isinstance(article, str) and article:
            evidence.setdefault(article, []).append(record)
    return evidence, rejected


def _spec_norm_and_rest(spec: str, aliases: dict[str, str]) -> tuple[str | None, str]:
    """Norma de una especificación de ticket y el resto que nombra el precepto.

    Es el mismo reparto por alias que hace `lg_backlog._parse_backlog_spec` (hasta tres palabras),
    separado de la lectura de las citas porque aquí sí se conserva la letra (`110.1.b)`).
    """
    parts = spec.split()
    for size in range(min(3, len(parts)), 0, -1):
        candidate = " ".join(parts[:size])
        norm_id = aliases.get(lgb.strip_accents(candidate).replace(" ", "_"))
        if norm_id:
            return norm_id, " ".join(parts[size:]).strip()
    return None, ""


def _refs_for_spec(ctx: Context, norm_id: str, rest: str) -> tuple[list[lgb.Ref], str | None]:
    """Preceptos de una especificación del ticket, con la interpretación usada si no es directa.

    Una especificación de ticket nombra letras (`110.1.b)`) que el analizador de `lg_backlog` deja
    fuera, y un rango de artículos (`13-16`) que aquel lee como «artículo 13, apartado 16». El
    rango solo se corrige cuando el texto fijado no tiene ese apartado: la interpretación se
    declara en el evento y nunca se hace en silencio.
    """
    text = rest.strip()
    dashed = re.match(r"^(?P<a>\d{1,4})-(?P<b>\d{1,3})$", text)
    if dashed:
        refs = lgb.parse_ref_spec(text)
        first, last = int(dashed.group("a")), int(dashed.group("b"))
        if refs and refs[0].apartados and 0 < first < last <= first + 60:
            resolved = ctx.resolve(norm_id, f"art-{first}")
            paths = {unit.path for unit in resolved.units} if resolved else set()
            if (refs[0].apartados[0],) not in paths:
                return (
                    [lgb.Ref("art", str(number)) for number in range(first, last + 1)],
                    "rango_de_articulos",
                )
        return refs, None
    article = SPEC_ARTICLE_RE.match(text)
    if article:
        apartados = tuple(
            item for item in (article.group("ap"), article.group("letra")) if item
        )
        return [lgb.Ref("art", article.group("art"), apartados)], None
    return lgb.parse_ref_spec(text), None


def drafts(
    root: Path,
    events: Sequence[dict] | None = None,
    tickets: Sequence[str] | None = None,
    articles: Sequence[str] | None = None,
) -> list[dict]:
    """Borradores de especificación por regla. Offline y sin escribir nada.

    Sin filtros recorre todos los tickets del repo; `tickets` limita por id y `articles` por
    `NORMA#art-N` (o `art-N`).
    """
    ctx = Context(Path(root))
    prior, rejected = _prior_evidence(list(events or []))
    wanted_tickets = set(tickets or ())
    wanted_articles = {item.split("#")[-1] for item in (articles or ())}
    out: list[dict] = []
    for ticket in _tickets(ctx.root):
        if wanted_tickets and ticket.id not in wanted_tickets:
            continue
        out.extend(_drafts_for_ticket(ctx, ticket, prior, rejected, wanted_articles))
    return out


def _drafts_for_ticket(
    ctx: Context,
    ticket: TicketRef,
    prior: dict[str, list[dict]],
    rejected: list[dict],
    wanted_articles: set[str],
) -> list[dict]:
    specs: list[str] = []
    for key in ("articles", "additional_articles"):
        for item in ticket.ticket.get(key) or []:
            if isinstance(item, str):
                specs.append(item)
    if not specs:
        return []
    freeze_fragment = _freeze_of_fragment(ticket)
    freeze_ticket = _freeze_of_ticket(ticket)
    frozen = list(freeze_ticket.get("bloques") or [])
    arrancable = bool(freeze_fragment["verificada"] or freeze_ticket["verificada"])
    seen: set[tuple[str, str, tuple[str, ...]]] = set()
    out: list[dict] = []
    for spec in specs:
        norm_id, rest = _spec_norm_and_rest(spec, ctx.aliases)
        if norm_id is None or not rest:
            out.append(_event_unspecified(ticket, spec, norm_id))
            continue
        refs, interpretation = _refs_for_spec(ctx, norm_id, rest)
        if not refs:
            out.append(_event_unspecified(ticket, spec, norm_id))
            continue
        for ref in refs:
            if wanted_articles and ref.id not in wanted_articles:
                continue
            resolved = ctx.resolve(norm_id, ref.id)
            if resolved is None:
                out.append(_event_missing_precept(ticket, spec, norm_id, ref))
                continue
            for unit in resolved.units + resolved.not_units:
                key = (norm_id, ref.id, unit.path)
                if key in seen:
                    continue
                seen.add(key)
                out.append(
                    _event(
                        ctx=ctx,
                        ticket=ticket,
                        spec=spec,
                        interpretation=interpretation,
                        resolved=resolved,
                        unit=unit,
                        prior=prior,
                        rejected=rejected,
                        freeze_fragment=freeze_fragment,
                        freeze_ticket=freeze_ticket,
                        frozen=frozen,
                        arrancable=arrancable,
                    )
                )
    return out


def _event(
    *,
    ctx: Context,
    ticket: TicketRef,
    spec: str,
    interpretation: str | None,
    resolved: Resolved,
    unit: Unit,
    prior: dict[str, list[dict]],
    rejected: list[dict],
    freeze_fragment: dict[str, Any],
    freeze_ticket: dict[str, Any],
    frozen: list[dict[str, Any]],
    arrancable: bool,
) -> dict:
    """Evento `inv_spec` de una regla: el borrador, su evidencia y sus motivos de revisión."""
    in_snapshot = not any(unit.path == other.path for other in resolved.not_units)
    # El texto que se cita es el de la entrada que lo transcribe: la instantánea o, si la
    # instantánea no trae la unidad, la base (y así se declara).
    view = resolved.view(unit)
    rule_id = f"{resolved.base.id}#{resolved.precepto.id}" + (
        f".{unit.suffix}" if unit.path else ""
    )
    lowered = normalize(unit.text)
    rule_enunciados = enunciados(unit, view, lowered)
    rule_excepciones = excepciones(unit, view, len(unit.path), lowered)
    rule_limites = limites(ticket, unit, view)
    rule_edges = edge_classes(ticket)
    rule_remisiones = remisiones(unit, view, ctx.aliases)
    rule_dependencias = {
        "produces": list(ticket.ticket.get("produces") or []),
        "consumes": list(ticket.ticket.get("consumes") or []),
        "depends_on": list(ticket.ticket.get("depends_on") or []),
        "remisiones": rule_remisiones,
    }
    rule_oracle = oracle(unit, view, ticket, rule_limites, rule_edges, frozen)
    declared = _mentions_unit(spec, unit.path, resolved.precepto.number)
    ambiguedades = [item for item in rule_enunciados if item["tipo"] == "ambiguedad"]
    needs_adr = any(item.get("severidad") == "alta" for item in ambiguedades)
    rule_notas = [
        note for note in resolved.notes if note_applies(note["texto"], unit, resolved.units)
    ]
    motivos: list[str] = ["el borrador no está aprobado: la autorización es del Planner"]
    if not arrancable:
        motivos.append("sin spec congelada verificada (AGENTS.md §5.1): no se arranca el ticket")
    if not in_snapshot:
        motivos.append(
            "la unidad no está transcrita en la instantánea del ejercicio: el texto se lee de la "
            "entrada base y no se presenta como redacción vigente"
        )
    if not declared:
        motivos.append(f"la especificación del ticket («{spec}») no nombra esta unidad")
    if interpretation:
        motivos.append(f"la especificación del ticket se interpretó como {interpretation}")
    if ambiguedades:
        motivos.append(
            "regla ambigua: " + ", ".join(f"«{item['marcador']}»" for item in ambiguedades)
        )
    if freeze_fragment["estado"] == "huella_no_casa" or freeze_ticket["estado"] == "huella_no_casa":
        motivos.append("la huella de la spec congelada no casa con el texto declarado")
    if rule_edges["desconocidas"]:
        motivos.append(
            "clases de entrada fuera de la lista cerrada: " + ", ".join(rule_edges["desconocidas"])
        )
    if rule_notas:
        motivos.append(
            f"la regla trae {len(rule_notas)} nota(s) de efectos que el Planner debe leer"
        )
    evidencia_previa = prior.get(resolved.precepto.id) or []
    if evidencia_previa:
        motivos.append("hay evidencia previa de otro módulo sobre este precepto")
    if not arrancable:
        estado = ESTADO_NO_ARRANCABLE
    elif ambiguedades or not in_snapshot:
        estado = ESTADO_ESCALADO
    else:
        estado = ESTADO_BORRADOR
    evidencia = list(resolved.evidence)
    evidencia.append(
        f"{view.file_rel}:{unit.line_start}-{unit.line_end} texto literal de "
        f"`{unit.suffix or resolved.precepto.id}`"
    )
    evidencia.append(
        f"{ticket.fragment_rel}:{ticket.line} ticket {ticket.id} declara la especificación «{spec}»"
    )
    propios = [limit for limit in rule_limites if limit.get("de_esta_unidad") is not False]
    evidencia.extend(limit["evidencia"] for limit in propios)
    otros = len(rule_limites) - len(propios)
    if otros:
        evidencia.append(
            f"{ticket.fragment_rel}:{ticket.line} ticket {ticket.id} declara {otros} umbral(es) "
            "que no nombran esta regla"
        )
    if freeze_fragment.get("recalculada"):
        evidencia.append(
            f"{freeze_fragment['fichero']}:{ticket.freeze_line} planner_freeze con huella "
            f"{freeze_fragment['recalculada']} ({freeze_fragment['estado']})"
        )
    if ticket.ticket.get("catala_metadata_sha256"):
        evidencia.append(
            f"{ticket.fragment_rel}:{ticket.line} ticket {ticket.id} catala_metadata "
            f"{ticket.ticket.get('catala_metadata_sha256')} ({freeze_ticket['estado']})"
        )
    evidencia.extend(
        f"{note['evidencia']} nota de efectos «{note['clase']}»" for note in rule_notas
    )
    rejected_records = [item for item in rejected if item.get("article") == resolved.precepto.id]
    for record in rejected_records:
        evidencia.append(
            f"evento {record['kind']} de entrada afirma «{record['estado_afirmado']}»: "
            "no se promociona"
        )
    payload: dict[str, Any] = {
        "schema": SCHEMA,
        "source_id": view.entry.id,
        "unit_path": list(unit.path),
        "rule_id": rule_id,
        "norma": {
            "id": resolved.base.id,
            "alias": resolved.base.alias,
            "boe_id": resolved.base.boe_id,
            "tax_year": resolved.base.tax_year,
            "commit": resolved.base.commit,
            "entrada": resolved.entry.id,
            "instantanea": resolved.entry.id != resolved.base.id,
            "entrada_del_texto": view.entry.id,
            "use_for": list(resolved.entry.use_for),
            "fichero": view.file_rel,
        },
        "precepto": {
            "id": resolved.precepto.id,
            "kind": resolved.precepto.kind,
            "number": resolved.precepto.number,
            "title": resolved.precepto.title,
            "line_start": resolved.precepto.line_start,
            "line_end": resolved.precepto.line_end,
        },
        "literal": unit.text,
        "literal_span": {
            "fichero": view.file_rel,
            "line_start": unit.line_start,
            "line_end": unit.line_end,
        },
        "transcrita_en_la_instantanea": in_snapshot,
        "enunciados": rule_enunciados,
        "limites": rule_limites,
        "edge_classes": rule_edges,
        "dependencias": rule_dependencias,
        "excepciones": rule_excepciones,
        "ambiguedades": ambiguedades,
        "notas": [
            {
                "linea": note["line"],
                "clase": note["clase"],
                "fecha": note.get("fecha"),
                "texto": note["texto"],
                "entrada": note.get("entrada"),
                "evidencia": note["evidencia"],
            }
            for note in rule_notas
        ],
        "ticket": {
            "id": ticket.id,
            "titulo": ticket.ticket.get("title"),
            "fragmento": ticket.fragment_rel,
            "modulo": ticket.ticket.get("module_name"),
            "target_file": ticket.ticket.get("target_file"),
            "test_file": ticket.ticket.get("test_file"),
            "oracle_test_file": ticket.ticket.get("oracle_test_file"),
            "scopes": list(ticket.ticket.get("scopes") or []),
            "especificacion": spec,
            "declarada_por_la_especificacion": declared,
            "interpretacion": interpretation,
        },
        "freeze": {"fragmento": freeze_fragment, "ticket": freeze_ticket},
        "oracle": rule_oracle,
        "estado": estado,
        "aprobado": False,
        "needs_adr": needs_adr,
        "simplificacion": {
            "permitida": False,
            "motivo": (
                "regla ambigua: prohibido simplificarla (AGENTS.md §1.2 y §5.14)"
                if ambiguedades
                else "este módulo no autoriza simplificaciones: transcribe el literal y la "
                "decisión es del Planner"
            ),
        },
        "revision": {"requiere": True, "motivos": motivos},
        "evidencia_previa": evidencia_previa,
        "promociones_rechazadas": rejected_records,
    }
    payload["borrador"] = render(
        rule_id=rule_id,
        unit=unit,
        resolved=view,
        rule_enunciados=rule_enunciados,
        rule_limites=rule_limites,
        rule_dependencias=rule_dependencias,
        rule_excepciones=rule_excepciones,
        rule_edges=rule_edges,
        freeze_fragment=freeze_fragment,
        freeze_ticket=freeze_ticket,
        frozen=frozen,
        rule_oracle=rule_oracle,
        ticket=ticket,
        estado=estado,
        motivos=motivos,
    )
    return {
        "kind": EVENT_KIND,
        "boe_id": view.entry.boe_id,
        "article": resolved.precepto.id,
        "tax_year": view.entry.tax_year,
        "source_commit": view.entry.commit,
        "evidence": evidencia,
        "review_required": True,
        "payload": payload,
    }


def _event_unspecified(ticket: TicketRef, spec: str, norm_id: str | None = None) -> dict:
    """Especificación que no se puede atribuir a un precepto: se declara, no se adivina."""
    reason = (
        "sin norma atribuible en el MANIFEST"
        if norm_id is None
        else f"sin precepto legible en la fuente fijada de {norm_id}"
    )
    return {
        "kind": EVENT_KIND,
        "boe_id": None,
        "article": None,
        "tax_year": None,
        "source_commit": None,
        "evidence": [
            f"{ticket.fragment_rel}:{ticket.line} ticket {ticket.id} declara «{spec}» {reason}"
        ],
        "review_required": True,
        "payload": {
            "schema": SCHEMA,
            "source_id": None,
            "unit_path": [],
            "rule_id": None,
            "ticket": {"id": ticket.id, "fragmento": ticket.fragment_rel, "especificacion": spec},
            "estado": ESTADO_ESCALADO,
            "aprobado": False,
            "needs_adr": True,
            "revision": {
                "requiere": True,
                "motivos": [f"la especificación no se puede leer como precepto: {reason}"],
            },
            "borrador": (
                f"### Borrador de especificación — {ticket.id} · «{spec}»\n\n"
                f"**Estado**: `{ESTADO_ESCALADO}` · **sin aprobar** · revisión del Planner "
                f"obligatoria.\n\nNo hay borrador por regla: {reason}. El Planner tiene que "
                "decidir el precepto antes de que se genere."
            ),
        },
    }


def _event_missing_precept(ticket: TicketRef, spec: str, norm_id: str, ref: lgb.Ref) -> dict:
    """Precepto declarado por el ticket que no está en la fuente fijada: no se inventa."""
    return {
        "kind": EVENT_KIND,
        "boe_id": None,
        "article": ref.id,
        "tax_year": None,
        "source_commit": None,
        "evidence": [
            f"{ticket.fragment_rel}:{ticket.line} ticket {ticket.id} declara «{spec}»",
            f"{MANIFEST_REL.as_posix()} no permite leer {ref.id} en {norm_id}",
        ],
        "review_required": True,
        "payload": {
            "schema": SCHEMA,
            "source_id": norm_id,
            "unit_path": [],
            "rule_id": f"{norm_id}#{ref.id}",
            "ticket": {"id": ticket.id, "fragmento": ticket.fragment_rel, "especificacion": spec},
            "estado": ESTADO_ESCALADO,
            "aprobado": False,
            "needs_adr": True,
            "revision": {
                "requiere": True,
                "motivos": [f"la fuente fijada de {norm_id} no trae el precepto {ref.id}"],
            },
            "borrador": (
                f"### Borrador de especificación — {norm_id}#{ref.id}\n\n"
                f"**Estado**: `{ESTADO_ESCALADO}` · **sin aprobar** · revisión del Planner "
                f"obligatoria.\n\nLa fuente fijada de {norm_id} no trae el precepto {ref.id}: no "
                "se escribe el texto ni la regla."
            ),
        },
    }


def _assert_sin_aprobacion(events: Sequence[dict]) -> None:
    """Ningún evento de este módulo puede salir aprobado, con o sin eventos de entrada."""
    for event in events:
        payload = event.get("payload") or {}
        if payload.get("aprobado") is not False:
            raise AssertionError("lg_inv_spec: un evento salió sin `aprobado: false`")
        if lgb.strip_accents(str(payload.get("estado"))) in APPROVED_STATES:
            raise AssertionError("lg_inv_spec: un evento salió con estado de aprobación")
        if not event.get("review_required"):
            raise AssertionError("lg_inv_spec: un evento salió sin revisión obligatoria")


def run(root: Path, events: list[dict]) -> list[dict]:
    """Borradores por regla del repo; los eventos de entrada solo aportan evidencia previa."""
    salida = drafts(root, events=events or [])
    _assert_sin_aprobacion(salida)
    return salida


# ---------------------------------------------------------------------------------- ejemplos


def ejemplos() -> list[dict[str, str]]:
    """El ejemplo IRPF probado: dos tickets reales del repo y qué demuestra cada uno."""
    return [
        {
            "ticket": "W4-PF-01",
            "fragmento": "docs/wave4_backlog/pagos_a_cuenta.json",
            "demuestra": (
                "IRPF (RIRPF art. 110): spec congelada verificada, límites con su artículo, "
                "clases de entrada strict y Oracle independiente sobre las reglas del precepto"
            ),
        },
        {
            "ticket": "W1-04",
            "fragmento": "docs/WAVE1_BACKLOG.json",
            "demuestra": (
                "IRPF (LIRPF art. 24, identificador `art-24` y `unit_path` vacío): redacción "
                "2026 de la instantánea `pre2027`, remisión al art. 85 y `no_arrancable` porque "
                "su fragmento no declara `planner_freeze`"
            ),
        },
    ]


def _summary(events: Sequence[dict]) -> dict[str, Any]:
    estados: dict[str, int] = {}
    for event in events:
        estado = str((event.get("payload") or {}).get("estado"))
        estados[estado] = estados.get(estado, 0) + 1
    return {
        "eventos": len(events),
        "review_required": sum(1 for event in events if event.get("review_required")),
        "por_estado": dict(sorted(estados.items())),
        "aprobados": sum(1 for event in events if (event.get("payload") or {}).get("aprobado")),
        "ambiguas": sum(1 for event in events if (event.get("payload") or {}).get("ambiguedades")),
        "tickets": len(
            {(event.get("payload") or {}).get("ticket", {}).get("id") for event in events}
        ),
        "ejemplos": ejemplos(),
    }


def _render_summary(document: dict[str, Any]) -> str:
    summary = document["summary"]
    lines = [
        f"lg_inv_spec: {summary['eventos']} borrador(es) de {summary['tickets']} ticket(s), "
        f"{summary['review_required']} con revisión obligatoria, {summary['aprobados']} aprobados",
        "estados: " + ", ".join(f"{key}={value}" for key, value in summary["por_estado"].items()),
        f"reglas ambiguas: {summary['ambiguas']}",
    ]
    for event in document["events"][:40]:
        payload = event["payload"]
        ticket = payload.get("ticket") or {}
        commit = str(event.get("source_commit") or "")
        lines.append(
            f"  [{payload.get('estado')}] {payload.get('rule_id')} "
            f"(unit_path={payload.get('unit_path')}) — {ticket.get('id')} "
            f"{payload.get('source_id')}@{commit[:8]}"
        )
    if len(document["events"]) > 40:
        lines.append(f"  … {len(document['events']) - 40} borrador(es) más")
    return "\n".join(lines)


def _cargar_eventos(texto: str) -> list[dict]:
    data = json.loads(texto)
    if isinstance(data, dict):
        if isinstance(data.get("events"), list):
            return data["events"]
        if "kind" in data:
            return [data]
        raise ValueError("el JSON no es un evento ni una lista de eventos")
    if isinstance(data, list):
        return data
    raise ValueError("el JSON debe ser un objeto o una lista de objetos")


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="INV19: borradores trazables de especificación por regla para el Planner "
        "(offline).",
    )
    parser.add_argument(
        "--root", default=".", help="raíz del repo (por defecto, el directorio actual)"
    )
    parser.add_argument(
        "comando", nargs="?", default="borradores", choices=("borradores",), help="qué emitir"
    )
    parser.add_argument("--ticket", action="append", help="id de ticket (varias veces)")
    parser.add_argument(
        "--article", action="append", help="NORMA#art-N (varias veces); filtra por precepto"
    )
    parser.add_argument("--ejemplo", action="store_true", help="el ejemplo IRPF probado del repo")
    parser.add_argument("--events", help="fichero JSON con eventos de entrada, o ‘-’ para stdin")
    parser.add_argument(
        "--sin-borrador",
        action="store_true",
        help="omite el markdown de cada regla (volcado masivo mucho más pequeño)",
    )
    parser.add_argument("--pretty", action="store_true", help="JSON indentado")
    parser.add_argument("--summary", action="store_true", help="resumen en texto")
    parser.add_argument("--check", action="store_true", help="sale 1 si algo pide revisión")
    args = parser.parse_args(argv)

    events: list[dict] = []
    if args.events:
        try:
            raw = (
                sys.stdin.read()
                if args.events == "-"
                else Path(args.events).read_text(encoding="utf-8")
            )
            events = _cargar_eventos(raw)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            print(f"lg_inv_spec: {exc}", file=sys.stderr)
            return 2

    tickets = list(args.ticket or [])
    if args.ejemplo and not tickets:
        tickets = [item["ticket"] for item in ejemplos()]
    if tickets or args.article:
        salida = drafts(
            Path(args.root), events=events, tickets=tickets or None, articles=args.article
        )
        _assert_sin_aprobacion(salida)
    else:
        salida = run(Path(args.root), events)
    if args.sin_borrador:
        for event in salida:
            (event.get("payload") or {}).pop("borrador", None)
    documento = {
        "schema": SCHEMA,
        "kind": EVENT_KIND,
        "events": salida,
        "summary": _summary(salida),
    }
    if args.summary:
        print(_render_summary(documento))
    else:
        print(json.dumps(documento, ensure_ascii=False, indent=2 if args.pretty else None))
    if args.check and documento["summary"]["review_required"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
