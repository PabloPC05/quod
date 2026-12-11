#!/usr/bin/env python3
"""Generador determinista de módulos autonómicos de la Oleada 2 (`docs/PLAN.md` §Oleada 2, mejora 3).

El Planner deja en `docs/wave2_backlog/<ccaa>.json` una `catala-metadata` congelada por ticket y las
líneas exactas de `sources/` de las que sale cada módulo. Todo lo que sea una tabla de escala, un
reparto del mínimo del art. 56.2 LIRPF o el cierre del art. 77 LIRPF se puede escribir a máquina sin
interpretar nada: la tabla está en el BOE fijado, la aritmética de la escala se cierra al céntimo y
las reglas de redondeo y de suelo están en `docs/ADR/003-convenciones-de-modelado.md`. Lo que exige
una lectura jurídica —requisitos de acceso, importes condicionados, incompatibilidades que elige el
contribuyente— no se genera: se deriva a un Coder.

Dos comandos:

- ``audit``: recorre los fragmentos de `docs/wave2_backlog/` y clasifica cada ticket en generable
  (plantilla `scale`, `minimum`, `settlement`, `percent_with_cap` o `fixed_per_unit`) o `custom`,
  con el motivo concreto cuando no lo es. **Regla fail-fast de PLAN.md:** ante cualquier
  particularidad o duda el ticket se clasifica `custom`; el generador no adivina reglas.
- ``generate <ticket_id> --out <dir>``: escribe el ``.catala_en.md`` completo del ticket en
  ``<dir>/<target_file>``, con la `catala-metadata` congelada tal cual, el texto legal copiado byte a
  byte desde `sources/` y el bloque `catala` de la plantilla.

Plantillas y su alcance (lo que NO cubren se clasifica `custom`):

===================  ==================================================================
`scale`              Los cuatro *scope* de la escala autonómica del registro común:
                     `*MinimumAllocation` (art. 56.2 LIRPF), `*GeneralScale` (arts. 74 y 75
                     LIRPF), `*SavingsScale` (art. 76 LIRPF) y `*GrossTax` (art. 73 LIRPF),
                     con las cinco sub-escalas `Fiscal_math.ProgressiveScale`. La tabla
                     autonómica y la del ahorro se leen de `sources/` y se verifican: cada
                     fila tiene que cerrar su columna «Cuota íntegra» al céntimo.
`settlement`         El cierre del art. 77.1 LIRPF de una comunidad con `gross_tax_scope`
                     (sub-*scope* de la escala), el 50 por ciento de los apartados 2 a 5 del
                     art. 68, una lista de deducciones autonómicas y el suelo del art. 77.2.
`minimum`            El mínimo personal y familiar autonómico en los cinco *scope* del
                     registro común (contribuyente, descendientes, ascendientes, discapacidad
                     y total) con las cuantías leídas del propio artículo del BOE.
`percent_with_cap`   Deducción de un solo porcentaje con un tope, declarada por el Planner en
                     `deduction_pattern` (hoy ningún fragmento lo declara).
`fixed_per_unit`     Deducción de una cuantía fija por unidad, declarada igual.
===================  ==================================================================

Reglas de modelado que aplica el generador (no son decisiones suyas: están fijadas en el repo):

- Escalas con `Fiscal_math.ProgressiveScale`; el redondeo lo hace `money` una sola vez por importe
  legal (ADR 003 §3.c.2 y §3.d.1) y las cadenas con más de un factor se arrastran en `decimal`.
- Suelos en `$0` solo donde la ley los manda (ADR 003 §4.1): el art. 75 LIRPF, el art. 77.2 LIRPF y
  toda deducción en cuota.
- Umbrales con el operador que fija ADR 003 §1.1; edades como años cumplidos (ADR 002 y §1.3).
- El fallecido del art. 61.4.ª sustituye la cuantía, no aumenta el mínimo (ADR 004 §4).

Uso:
    python3 scripts/generate_ccaa_modules.py audit [--ccaa galicia] [--json]
    python3 scripts/generate_ccaa_modules.py generate W2-AR-01 --out /ruta/temporal
    python3 scripts/generate_ccaa_modules.py generate W2-AR-01 --stdout

Código de salida: 0 si todo lo pedido se ha hecho; 1 si un ticket no es generable (y se dice por
qué) o si la tabla del BOE no cierra; 2 si el ticket no existe.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FRAGMENT_DIR = "docs/wave2_backlog"
MODULE_SUFFIX = ".catala_en.md"
SKIP_FRAGMENTS = {"schema.json"}

# Plantillas reconocidas por `audit`.
TEMPLATE_SCALE = "scale"
TEMPLATE_MINIMUM = "minimum"
TEMPLATE_SETTLEMENT = "settlement"
TEMPLATE_PERCENT_WITH_CAP = "percent_with_cap"
TEMPLATE_FIXED_PER_UNIT = "fixed_per_unit"
GENERABLE_TEMPLATES = (
    TEMPLATE_SCALE,
    TEMPLATE_MINIMUM,
    TEMPLATE_SETTLEMENT,
    TEMPLATE_PERCENT_WITH_CAP,
    TEMPLATE_FIXED_PER_UNIT,
)

# Un céntimo: tolerancia con la que se comprueba que la columna «Cuota íntegra» de una tabla cierra.
CENT = Decimal("0.01")


class GenerationError(Exception):
    """Un ticket no se puede generar sin inventar una regla (regla fail-fast de PLAN.md)."""


# --------------------------------------------------------------------------------------------
# La `catala-metadata` congelada
# --------------------------------------------------------------------------------------------

SCOPE_RE = re.compile(r"^declaration\s+scope\s+([A-Za-z0-9_.]+)\s*:\s*$")
FIELD_RE = re.compile(r"^(input|internal|output)\s+([A-Za-z0-9_]+)\s+content\s+(.+?)\s*$")
SUBSCOPE_RE = re.compile(r"^([A-Za-z0-9_]+)\s+scope\s+([A-Za-z0-9_.]+)\s*$")


@dataclass(frozen=True)
class Field:
    """Una línea de la `catala-metadata`: `input`/`internal`/`output` con su tipo o su sub-*scope*."""

    kind: str
    name: str
    type: str | None = None
    target: str | None = None


@dataclass
class Scope:
    """Un `declaration scope` de la `catala-metadata` congelada, con sus campos en orden."""

    name: str
    fields: list[Field] = field(default_factory=list)

    def of(self, kind: str) -> list[Field]:
        return [item for item in self.fields if item.kind == kind]

    @property
    def inputs(self) -> list[Field]:
        return self.of("input")

    @property
    def internals(self) -> list[Field]:
        return self.of("internal")

    @property
    def outputs(self) -> list[Field]:
        return self.of("output")

    @property
    def subscopes(self) -> list[Field]:
        return self.of("scope")

    def names(self, kind: str) -> list[str]:
        return [item.name for item in self.of(kind)]


def parse_metadata(text: str) -> list[Scope]:
    """Los `declaration scope` de una `catala-metadata`, en orden de declaración."""
    scopes: list[Scope] = []
    current: Scope | None = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        scope_match = SCOPE_RE.match(line)
        if scope_match is not None:
            current = Scope(scope_match.group(1))
            scopes.append(current)
            continue
        if current is None:
            continue
        field_match = FIELD_RE.match(line)
        if field_match is not None:
            current.fields.append(
                Field(field_match.group(1), field_match.group(2), type=field_match.group(3))
            )
            continue
        sub_match = SUBSCOPE_RE.match(line)
        if sub_match is not None:
            current.fields.append(
                Field("scope", sub_match.group(1), target=sub_match.group(2))
            )
    return scopes


# --------------------------------------------------------------------------------------------
# Importes, tipos y tablas del BOE
# --------------------------------------------------------------------------------------------

# «12.985,35», «12 450,00», «0», «570», «9,00 %», «En adelante», «–».
AMOUNT_RE = re.compile(r"^-?[\d.,\s\u00a0\u202f]+$")
SPACES_RE = re.compile(r"[\s\u00a0\u202f]")
THOUSANDS_ONLY_RE = re.compile(r"^-?\d{1,3}(?:\.\d{3})+$")


def parse_spanish_number(text: str) -> Decimal:
    """Importe o tipo del BOE a `Decimal`.

    El BOE español usa el punto como separador de millares y la coma como decimal («12.985,35»),
    pero algunas tablas autonómicas separan los millares con un espacio duro («12 450,00»), así que
    se eliminan los espacios y se decide el separador decimal por la forma del número.
    """
    cleaned = SPACES_RE.sub("", text.strip())
    if not cleaned:
        raise GenerationError("importe vacío")
    cleaned = cleaned.replace("€", "").replace("%", "").strip()
    if "," in cleaned:
        # Coma decimal: los puntos son separadores de millares.
        cleaned = cleaned.replace(".", "").replace(",", ".")
    elif THOUSANDS_ONLY_RE.match(cleaned):
        # Solo puntos y todos de millares («12.985» es doce mil novecientos ochenta y cinco).
        cleaned = cleaned.replace(".", "")
    try:
        return Decimal(cleaned)
    except InvalidOperation as error:  # pragma: no cover - depende de un BOE mal formado
        raise GenerationError(f"importe ilegible: «{text}»") from error


def parse_catala_money(text: str) -> Decimal:
    """Importe escrito como literal `money` de Catala (`$5,790.00`): coma de millares, punto decimal."""
    cleaned = SPACES_RE.sub("", str(text).strip()).lstrip("$").replace("€", "")
    if not cleaned:
        raise GenerationError("importe vacío")
    cleaned = cleaned.replace(",", "")
    try:
        return Decimal(cleaned)
    except InvalidOperation as error:  # pragma: no cover - depende de un backlog mal formado
        raise GenerationError(f"importe `money` ilegible: «{text}»") from error


def format_money(value: Decimal) -> str:
    """Literal `money` de Catala: `$12,985.35`, sin decimales cuando son cero (`$0`)."""
    quantized = value.quantize(CENT, rounding=ROUND_HALF_UP)
    negative = quantized < 0
    integral, _, decimals = f"{abs(quantized):.2f}".partition(".")
    integral = f"{int(integral):,}"
    body = integral if decimals == "00" else f"{integral}.{decimals}"
    return f"-${body}" if negative else f"${body}"


def format_rate(value: Decimal) -> str:
    """Literal de tipo de Catala sin ceros de cola: `9%`, `11.65%`, `14.9%`."""
    text = f"{value.normalize():f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return f"{text}%"


@dataclass(frozen=True)
class Bracket:
    """Un tramo de una tabla de escala del BOE, con las cuatro columnas de la tabla."""

    floor: Decimal
    quota: Decimal
    width: Decimal | None
    rate: Decimal


@dataclass(frozen=True)
class ScaleTable:
    """La tabla de una escala con su procedencia, para citarla en el módulo generado."""

    brackets: list[Bracket]
    origin: str

    def literals(self) -> list[str]:
        """Los `Fiscal_math.ScaleBracket` de la tabla, uno por línea."""
        rows: list[str] = []
        for bracket in self.brackets:
            width = (
                "Absent"
                if bracket.width is None
                else f"Present content {format_money(bracket.width)}"
            )
            rows.append(
                "    Fiscal_math.ScaleBracket { -- bracket_floor: "
                f"{format_money(bracket.floor)} -- bracket_width: {width}"
                f" -- applicable_rate: {format_rate(bracket.rate)} }};"
            )
        return rows


def source_reference(ref: str) -> tuple[str, int, int]:
    """`ruta:inicio-fin` del backlog a (ruta, primera línea, última línea)."""
    match = re.match(r"^(?P<path>[^\s:]+):(?P<start>\d+)-(?P<end>\d+)$", str(ref).strip())
    if match is None:
        raise GenerationError(f"`source_lines` no tiene la forma `ruta:inicio-fin`: «{ref}»")
    start, end = int(match.group("start")), int(match.group("end"))
    if start < 1 or end < start:
        raise GenerationError(f"rango de líneas imposible en «{ref}»")
    return match.group("path"), start, end


def read_source_slice(root: Path, ref: str) -> list[str]:
    """Las líneas citadas de `sources/`, sin tocar un solo carácter."""
    path, start, end = source_reference(ref)
    source = root / path
    if not source.is_file():
        raise GenerationError(f"la fuente citada no existe: {path}")
    lines = source.read_text(encoding="utf-8").splitlines()
    if end > len(lines):
        raise GenerationError(
            f"la fuente {path} tiene {len(lines)} líneas y se citan hasta la {end}"
        )
    return lines[start - 1 : end]


def parse_scale_table(lines: list[str], origin: str) -> ScaleTable:
    """Lee la tabla de cuatro columnas de una escala del BOE y verifica su aritmética.

    La columna «Cuota íntegra» de cada fila es la cuota acumulada en su límite superior, de modo que
    `cuota[i+1] - cuota[i]` tiene que ser exactamente `resto[i] × tipo[i]` —el argumento de ADR 003
    §1.2— y `base[i+1]` tiene que ser `base[i] + resto[i]`. Si la tabla no cierra, se aborta: sin esa
    comprobación, un error de transcripción del Planner se convertiría en código que compila.
    """
    header: list[str] | None = None
    rows: list[list[str]] = []
    for raw in lines:
        line = raw.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if all(set(cell) <= {"-", ":", " "} for cell in cells):
            continue  # fila de separación del Markdown
        if header is None:
            header = cells  # la primera fila con texto de una tabla es su cabecera
            continue
        rows.append(cells)
    if header is None or len(rows) < 2:
        raise GenerationError(f"no se ha encontrado una tabla de escala en {origin}")
    columns = _table_columns(header, origin)

    brackets: list[Bracket] = []
    column_base, column_quota, column_width, column_rate = columns
    for index, cells in enumerate(rows):
        if len(cells) <= max(columns):
            raise GenerationError(
                f"la fila {index + 1} de la tabla de {origin} tiene {len(cells)} columnas y la "
                "cabecera declara cuatro magnitudes"
            )
        base = cells[column_base]
        quota = cells[column_quota]
        width = cells[column_width]
        rate = cells[column_rate]
        floor = _first_column_amount(base, index, origin)
        quota_value = parse_spanish_number(quota)
        if width.lower().startswith("en adelante") or width in {"–", "-", "—"}:
            width_value = None
        else:
            width_value = parse_spanish_number(width)
        if not rate:
            raise GenerationError(f"la fila {index + 1} de la tabla de {origin} no declara tipo")
        brackets.append(
            Bracket(floor=floor, quota=quota_value, width=width_value, rate=parse_spanish_number(rate))
        )

    for index, bracket in enumerate(brackets[:-1]):
        if bracket.width is None:
            raise GenerationError(
                f"el tramo {index + 1} de {origin} es abierto y no es el último de la tabla"
            )
        following = brackets[index + 1]
        if following.floor != bracket.floor + bracket.width:
            raise GenerationError(
                f"la tabla de {origin} no es continua: el tramo {index + 2} empieza en "
                f"{following.floor} y el anterior acaba en {bracket.floor + bracket.width}"
            )
        expected = (bracket.width * bracket.rate / 100).quantize(CENT, rounding=ROUND_HALF_UP)
        actual = following.quota - bracket.quota
        if abs(actual - expected) > CENT:
            raise GenerationError(
                f"la columna «Cuota íntegra» de {origin} no cierra en el tramo {index + 1}: "
                f"{bracket.width} × {bracket.rate}% = {expected} y la tabla declara {actual}"
            )
    if brackets[-1].width is not None:
        raise GenerationError(f"la última fila de la tabla de {origin} no es «En adelante»")
    return ScaleTable(brackets=brackets, origin=origin)


def _table_columns(header: list[str], origin: str) -> tuple[int, int, int, int]:
    """Índices de las columnas «base liquidable», «cuota íntegra», «resto» y «tipo».

    Se resuelven por el texto de la cabecera porque las tablas del BOE no tienen todas las mismas
    columnas: Canarias antepone el número de tramo y Asturias rotula la base como «Resto base
    liquidable». Si falta alguna de las cuatro magnitudes, el ticket no es generable: sin la
    columna del tipo no hay escala y sin la de la cuota no se puede verificar el cierre.
    """
    lowered = [cell.lower() for cell in header]
    quota = next((index for index, cell in enumerate(lowered) if "cuota" in cell), None)
    width = next((index for index, cell in enumerate(lowered) if "resto" in cell), None)
    rate = next(
        (index for index, cell in enumerate(lowered) if "tipo" in cell or "porcentaje" in cell),
        None,
    )
    base = next(
        (
            index
            for index, cell in enumerate(lowered)
            if "base liquidable" in cell and "resto" not in cell
        ),
        None,
    )
    missing = [
        name
        for name, found in (
            ("base liquidable", base),
            ("cuota íntegra", quota),
            ("resto base liquidable", width),
            ("tipo aplicable", rate),
        )
        if found is None
    ]
    if missing:
        raise GenerationError(
            f"la cabecera de la tabla de {origin} no declara {missing}: {header}"
        )
    return base, quota, width, rate  # type: ignore[return-value]


def _first_column_amount(cell: str, index: int, origin: str) -> Decimal:
    """Primera columna de la tabla: `0,00`, `0` o un guion que vale cero (tablas de Asturias)."""
    if cell in {"–", "-", "—", ""}:
        if index != 0:
            raise GenerationError(
                f"la fila {index + 1} de la tabla de {origin} no declara base liquidable"
            )
        return Decimal("0")
    return parse_spanish_number(cell)


# --------------------------------------------------------------------------------------------
# Ticket, fragmento y resolución de nombres por papel
# --------------------------------------------------------------------------------------------


@dataclass
class Ticket:
    """Un ticket del backlog con el fragmento del que sale."""

    fragment_ccaa: str
    data: dict
    fragment: dict

    @property
    def id(self) -> str:
        return str(self.data.get("id") or "")

    @property
    def module(self) -> str:
        return str(self.data.get("module_name") or "")

    @property
    def title(self) -> str:
        return str(self.data.get("title") or self.module)

    @property
    def metadata(self) -> str:
        """La `catala-metadata` congelada: la del ticket o, en su defecto, la del fragmento."""
        own = self.data.get("catala_metadata")
        if isinstance(own, str) and own.strip():
            return own
        frozen = (self.fragment.get("planner_freeze") or {}).get("catala_metadata")
        return frozen if isinstance(frozen, str) else ""

    @property
    def source_lines(self) -> dict[str, str]:
        declared = self.data.get("source_lines")
        return declared if isinstance(declared, dict) else {}

    @property
    def target_file(self) -> str:
        return str(self.data.get("target_file") or "")

    def scopes(self) -> list[Scope]:
        return parse_metadata(self.metadata)


def load_fragments(root: Path) -> list[tuple[str, dict]]:
    """Los fragmentos del Planner, ordenados por comunidad."""
    fragments: list[tuple[str, dict]] = []
    for path in sorted((root / FRAGMENT_DIR).glob("*.json")):
        if path.name in SKIP_FRAGMENTS:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not data.get("tickets"):
            continue
        fragments.append((path.stem, data))
    return fragments


def iter_tickets(root: Path) -> list[Ticket]:
    """Todos los tickets de todos los fragmentos, en orden de fichero."""
    tickets: list[Ticket] = []
    for ccaa, fragment in load_fragments(root):
        for entry in fragment.get("tickets") or []:
            if isinstance(entry, dict) and entry.get("id"):
                tickets.append(Ticket(ccaa, entry, fragment))
    return tickets


def find_ticket(root: Path, ticket_id: str) -> Ticket:
    """El ticket pedido, o `KeyError` si no está en ningún fragmento."""
    for ticket in iter_tickets(root):
        if ticket.id == ticket_id:
            return ticket
    raise KeyError(ticket_id)


def suffix_role(name: str, suffixes: tuple[str, ...]) -> str | None:
    """Primer sufijo de `suffixes` con el que termina un nombre de campo, sin el prefijo autonómico."""
    for suffix in suffixes:
        if name == suffix or name.endswith("_" + suffix):
            return suffix
    return None


def find_field(scope: Scope, kind: str, suffix: str) -> Field | None:
    """El campo de `kind` cuyo nombre termina en `suffix` (el prefijo autonómico no importa)."""
    for item in scope.of(kind):
        if item.name == suffix or item.name.endswith("_" + suffix):
            return item
    return None


# --------------------------------------------------------------------------------------------
# Plantilla `scale`
# --------------------------------------------------------------------------------------------

# Sufijos que fijan el papel de cada campo en la plantilla de la escala. El prefijo autonómico
# (`regional_`, `state_`, o ninguno) es libre: los fragmentos usan los tres.
ALLOCATION_INPUTS = ("general_taxable_base", "savings_taxable_base")
MIN_GENERAL_SUFFIX = "minimum_in_general_base"
MIN_SAVINGS_SUFFIX = "minimum_in_savings_base"
ALLOWANCE_SUFFIX = "personal_and_family_allowance"
GENERAL_SCALE_SUFFIX = "general_scale"
GENERAL_GROSS_SUFFIX = "general_gross_tax"
GENERAL_RATE_SUFFIX = "general_average_tax_rate"
SAVINGS_SCALE_SUFFIX = "savings_scale"
SAVINGS_GROSS_SUFFIX = "savings_gross_tax"
REGIONAL_GROSS_SUFFIX = "regional_gross_tax"

GENERAL_SUBSCOPES = (
    "base_scale",
    "minimum_scale",
    "food_annuities_scale",
    "remaining_general_base_scale",
    "art_75_minimum_scale",
)
SAVINGS_SUBSCOPES = ("base_scale", "minimum_scale")
GENERAL_INTERNALS = (
    "art_75_applies",
    "food_annuities_allowance_increase",
    "art_75_minimum_subtraction_base",
)
SAVINGS_INTERNALS = ("regional_savings_scale_tax", "regional_savings_minimum_tax")
GROSS_SUBSCOPES = ("minimum_allocation_scope", "general_scale_scope", "savings_scale_scope")
ART_75_INCREASE = Decimal("1980")
PROGRESSIVE = "Fiscal_math.ProgressiveScale"


@dataclass
class ScaleRoles:
    """Nombres de la plantilla de la escala resueltos sobre la `catala-metadata` de un ticket."""

    allocation: str
    general: str
    savings: str
    gross: str
    allowance: str
    min_general: str
    min_savings: str
    general_scale: str
    general_gross: str
    general_rate: str
    savings_scale: str
    savings_gross: str
    regional_gross: str


def resolve_scale(scopes: list[Scope]) -> tuple[ScaleRoles | None, list[str]]:
    """Resuelve los papeles de la plantilla `scale` o explica por qué el ticket no la sigue."""
    by_name = {scope.name: scope for scope in scopes}
    reasons: list[str] = []
    allocation = _scope_by_suffix(scopes, "MinimumAllocation", reasons)
    general = _scope_by_suffix(scopes, "GeneralScale", reasons)
    savings = _scope_by_suffix(scopes, "SavingsScale", reasons)
    gross = _scope_by_suffix(scopes, "GrossTax", reasons)
    if reasons:
        return None, reasons
    assert allocation and general and savings and gross  # noqa: S101 - comprobado arriba

    if len(scopes) != 4:
        reasons.append(
            f"la plantilla `scale` son cuatro *scope* y el ticket declara {len(scopes)}: "
            + ", ".join(scope.name for scope in scopes)
        )
        return None, reasons

    allowance_field = find_field(allocation, "input", ALLOWANCE_SUFFIX)
    min_general_field = find_field(allocation, "output", MIN_GENERAL_SUFFIX)
    min_savings_field = find_field(allocation, "output", MIN_SAVINGS_SUFFIX)
    for field_found, label in (
        (allowance_field, "el mínimo personal y familiar autonómico"),
        (min_general_field, "la parte del mínimo en la base general"),
        (min_savings_field, "la parte del mínimo en la base del ahorro"),
    ):
        if field_found is None:
            reasons.append(f"`{allocation.name}` no declara {label}")
    if reasons:
        return None, reasons
    assert allowance_field and min_general_field and min_savings_field  # noqa: S101

    _require_names(
        allocation,
        "input",
        list(ALLOCATION_INPUTS) + [allowance_field.name],
        reasons,
    )
    _require_names(
        general,
        "input",
        [
            "general_taxable_base",
            allowance_field.name,
            min_general_field.name,
            "food_annuities_to_children",
            "children_entitled_to_descendants_allowance",
        ],
        reasons,
    )
    _require_names(savings, "input", ["savings_taxable_base", min_savings_field.name], reasons)
    _require_names(
        gross,
        "input",
        list(ALLOCATION_INPUTS)
        + [
            allowance_field.name,
            "food_annuities_to_children",
            "children_entitled_to_descendants_allowance",
        ],
        reasons,
    )
    _require_names(general, "internal", list(GENERAL_INTERNALS), reasons)
    _require_names(savings, "internal", list(SAVINGS_INTERNALS), reasons)
    _require_names(allocation, "internal", [], reasons, allow=("minimum_not_in_general_base",))

    general_scale = find_field(general, "output", GENERAL_SCALE_SUFFIX)
    general_gross = find_field(general, "output", GENERAL_GROSS_SUFFIX)
    general_rate = find_field(general, "output", GENERAL_RATE_SUFFIX)
    savings_scale = find_field(savings, "output", SAVINGS_SCALE_SUFFIX)
    savings_gross = find_field(savings, "output", SAVINGS_GROSS_SUFFIX)
    gross_general = find_field(gross, "output", GENERAL_GROSS_SUFFIX)
    gross_savings = find_field(gross, "output", SAVINGS_GROSS_SUFFIX)
    gross_total = find_field(gross, "output", REGIONAL_GROSS_SUFFIX)
    for found, label in (
        (general_scale, "la tabla de tramos de la base general (`list of Fiscal_math.ScaleBracket`)"),
        (general_gross, "la cuota de la base general"),
        (general_rate, "el tipo medio de la base general"),
        (savings_scale, "la tabla de tramos de la base del ahorro"),
        (savings_gross, "la cuota de la base del ahorro"),
        (gross_general, "la cuota general del art. 73"),
        (gross_savings, "la cuota del ahorro del art. 73"),
        (gross_total, "la cuota íntegra autonómica"),
    ):
        if found is None:
            reasons.append(f"falta la salida `{label}` en la plantilla congelada")
    if reasons:
        return None, reasons
    assert general_scale and general_gross and general_rate  # noqa: S101
    assert savings_scale and savings_gross and gross_general  # noqa: S101
    assert gross_savings and gross_total  # noqa: S101

    if general_scale.type != "list of Fiscal_math.ScaleBracket":
        reasons.append(f"`{general_scale.name}` no es `list of Fiscal_math.ScaleBracket`")
    if savings_scale.type != "list of Fiscal_math.ScaleBracket":
        reasons.append(f"`{savings_scale.name}` no es `list of Fiscal_math.ScaleBracket`")
    if general_rate.type != "optional of decimal":
        reasons.append(f"`{general_rate.name}` no es `optional of decimal`")

    _require_names(
        general,
        "output",
        [general_scale.name, general_gross.name, general_rate.name],
        reasons,
    )
    _require_names(savings, "output", [savings_scale.name, savings_gross.name], reasons)
    _require_names(
        gross,
        "output",
        [gross_general.name, gross_savings.name, gross_total.name],
        reasons,
    )
    _require_subscopes(general, PROGRESSIVE, GENERAL_SUBSCOPES, reasons)
    _require_subscopes(savings, PROGRESSIVE, SAVINGS_SUBSCOPES, reasons)
    _require_subscopes(
        gross,
        None,
        GROSS_SUBSCOPES,
        reasons,
        expected_targets=(
            allocation.name,
            general.name,
            savings.name,
        ),
    )
    _require_names(gross, "internal", [min_general_field.name, min_savings_field.name], reasons)

    if any(scope.name not in by_name for scope in (allocation, general, savings, gross)):
        reasons.append("los cuatro *scope* de la plantilla no son los que declara el ticket")
    if reasons:
        return None, reasons

    return (
        ScaleRoles(
            allocation=allocation.name,
            general=general.name,
            savings=savings.name,
            gross=gross.name,
            allowance=allowance_field.name,
            min_general=min_general_field.name,
            min_savings=min_savings_field.name,
            general_scale=general_scale.name,
            general_gross=general_gross.name,
            general_rate=general_rate.name,
            savings_scale=savings_scale.name,
            savings_gross=savings_gross.name,
            regional_gross=gross_total.name,
        ),
        [],
    )


def _scope_by_suffix(scopes: list[Scope], suffix: str, reasons: list[str]) -> Scope | None:
    found = [scope for scope in scopes if scope.name.endswith(suffix)]
    if len(found) != 1:
        reasons.append(
            f"no hay un único *scope* `*{suffix}` en la plantilla "
            f"(encontrados {len(found)}: {', '.join(scope.name for scope in found) or 'ninguno'})"
        )
        return None
    return found[0]


def _require_names(
    scope: Scope,
    kind: str,
    expected: list[str],
    reasons: list[str],
    *,
    allow: tuple[str, ...] = (),
) -> None:
    """El campo de `kind` de `scope` tiene que ser exactamente `expected` (o quedarse en `allow`)."""
    declared = scope.names(kind)
    accepted = [sorted(expected)] + ([sorted(allow)] if allow else [])
    if sorted(declared) not in accepted:
        options = " o ".join(str(option) for option in accepted)
        reasons.append(
            f"`{scope.name}` declara {kind}s {declared} y la plantilla admite {options}"
        )


def _require_subscopes(
    scope: Scope,
    target: str | None,
    expected: tuple[str, ...],
    reasons: list[str],
    *,
    expected_targets: tuple[str, ...] | None = None,
) -> None:
    declared = scope.names("scope")
    if sorted(declared) != sorted(expected):
        reasons.append(
            f"`{scope.name}` declara sub-*scope* {declared} y la plantilla espera {list(expected)}"
        )
        return
    for item in scope.subscopes:
        if target is not None and item.target != target:
            reasons.append(
                f"`{scope.name}.{item.name}` es `{item.target}` y la plantilla usa `{target}`"
            )
    if expected_targets is not None:
        targets = tuple(item.target for item in scope.subscopes)
        if targets != expected_targets:
            reasons.append(
                f"`{scope.name}` apunta a {list(targets)} y la plantilla espera "
                f"{list(expected_targets)}"
            )


# --------------------------------------------------------------------------------------------
# Plantilla `settlement` (cierre del art. 77.1 LIRPF)
# --------------------------------------------------------------------------------------------

SETTLEMENT_INPUTS = (
    "regional_personal_and_family_allowance",
    "state_personal_and_family_allowance",
    "general_taxable_base",
    "savings_taxable_base",
    "food_annuities_to_children",
    "children_entitled_to_descendants_allowance",
    "article_68_2_to_68_5_deductions",
    "regional_deductions",
)
SETTLEMENT_INTERNALS = (
    "regional_half_of_article_68_deductions",
    "regional_deductions_total",
    "regional_net_tax_liability_before_floor",
)
SETTLEMENT_OUTPUTS = (
    "regional_allowance_adjustment",
    "regional_general_gross_tax",
    "regional_savings_gross_tax",
    "regional_net_tax_liability",
)


@dataclass
class SettlementRoles:
    """Nombres de la plantilla del cierre resueltos sobre la `catala-metadata` de un ticket."""

    scope: str
    gross_scope: str
    gross_module: str
    gross_scope_name: str
    gross_inputs: list[str]
    general_gross: str
    savings_gross: str
    regional_gross: str


def resolve_settlement(
    scopes: list[Scope], ticket: Ticket, tickets: list[Ticket]
) -> tuple[SettlementRoles | None, list[str]]:
    """Resuelve los papeles del cierre o explica por qué el ticket no sigue la plantilla."""
    reasons: list[str] = []
    if len(scopes) != 1:
        return None, [
            f"la plantilla `settlement` es un solo *scope* y el ticket declara {len(scopes)}"
        ]
    scope = scopes[0]
    _require_names(scope, "input", list(SETTLEMENT_INPUTS), reasons)
    _require_names(scope, "internal", list(SETTLEMENT_INTERNALS), reasons)
    _require_names(scope, "output", list(SETTLEMENT_OUTPUTS), reasons)
    gross_field = next(
        (item for item in scope.subscopes if item.name == "gross_tax_scope"), None
    )
    if gross_field is None or not gross_field.target or "." not in gross_field.target:
        reasons.append("el *scope* no declara el sub-*scope* `gross_tax_scope` de la escala")
        return None, reasons
    if scope.names("scope") != ["gross_tax_scope"]:
        reasons.append(
            f"el *scope* declara sub-*scope* {scope.names('scope')} y la plantilla espera "
            "solo `gross_tax_scope`"
        )
    regional = find_field(scope, "input", "regional_deductions")
    if regional is None or regional.type != "list of money":
        reasons.append("`regional_deductions` no es `list of money`")
    if reasons:
        return None, reasons

    module, _, gross_scope_name = gross_field.target.partition(".")
    scale_ticket = next((item for item in tickets if item.module == module), None)
    if scale_ticket is None:
        reasons.append(
            f"el sub-*scope* apunta al módulo `{module}`, que no es un ticket del fragmento"
        )
        return None, reasons
    gross_scopes = [item for item in scale_ticket.scopes() if item.name == gross_scope_name]
    if not gross_scopes:
        reasons.append(f"`{module}` no declara el *scope* `{gross_scope_name}`")
        return None, reasons
    gross_scope = gross_scopes[0]
    gross_inputs = gross_scope.names("input")
    missing = [name for name in gross_inputs if name not in scope.names("input")]
    if missing:
        reasons.append(
            f"`{gross_scope_name}` recibe {missing} y el cierre no los declara como entrada"
        )
    general_gross = find_field(gross_scopes[0], "output", GENERAL_GROSS_SUFFIX)
    savings_gross = find_field(gross_scopes[0], "output", SAVINGS_GROSS_SUFFIX)
    regional_gross = find_field(gross_scopes[0], "output", REGIONAL_GROSS_SUFFIX)
    if not (general_gross and savings_gross and regional_gross):
        reasons.append(f"`{gross_scope_name}` no publica las tres cuotas del art. 73")
        return None, reasons
    if reasons:
        return None, reasons
    return (
        SettlementRoles(
            scope=scope.name,
            gross_scope="gross_tax_scope",
            gross_module=module,
            gross_scope_name=gross_scope_name,
            gross_inputs=gross_inputs,
            general_gross=general_gross.name,
            savings_gross=savings_gross.name,
            regional_gross=regional_gross.name,
        ),
        [],
    )


# --------------------------------------------------------------------------------------------
# Plantilla `minimum` (mínimo personal y familiar autonómico)
# --------------------------------------------------------------------------------------------

MINIMUM_SCOPES = (
    "TaxpayerAllowance",
    "DescendantsAllowance",
    "AscendantsAllowance",
    "DisabilityAllowance",
    "PersonalAndFamilyAllowance",
)
TAXPAYER_FIELDS = (("input", ["taxpayer_birth_date", "accrual_date"]),
                   ("internal", ["taxpayer_age"]),
                   ("output", ["regional_taxpayer_personal_allowance"]))
DESCENDANTS_FIELDS = (
    ("input", ["accrual_date", "allowance_generating_descendants"]),
    ("internal", ["regional_descendant_amounts", "regional_descendants_prorated_amounts"]),
    ("output", ["regional_descendants_allowance"]),
)
ASCENDANTS_FIELDS = (
    ("input", ["accrual_date", "allowance_generating_ascendants"]),
    ("internal", ["regional_ascendant_amounts", "regional_ascendants_prorated_amounts"]),
    ("output", ["regional_ascendants_allowance"]),
)
DISABILITY_FIELDS = (
    (
        "input",
        [
            "contributor_disability_level",
            "contributor_requires_assistance_or_reduced_mobility",
            "allowance_generating_descendants",
            "allowance_generating_ascendants",
        ],
    ),
    (
        "internal",
        [
            "contributor_disability_minimum",
            "contributor_assistance_expenses",
            "disability_descendants",
            "disability_ascendants",
            "descendants_prorated_disability_amounts",
            "ascendants_prorated_disability_amounts",
        ],
    ),
    (
        "output",
        [
            "regional_contributor_disability_allowance",
            "regional_descendants_disability_allowance",
            "regional_ascendants_disability_allowance",
            "regional_disability_allowance",
        ],
    ),
)
TOTAL_FIELDS = (
    (
        "input",
        [
            "regional_taxpayer_personal_allowance",
            "regional_descendants_allowance",
            "regional_ascendants_allowance",
            "regional_disability_allowance",
        ],
    ),
    ("output", ["regional_personal_and_family_allowance"]),
)

# Art. 61.4.ª LIRPF: la cuantía del descendiente o ascendiente fallecido sustituye la del mínimo
# (ADR 004 §4). Se fija aquí y `scripts/tests/` comprueba que sigue en el texto de `sources/`.
DEATH_AMOUNT_DESCENDANT = Decimal("2400")
DEATH_AMOUNT_ASCENDANT = Decimal("1150")

SPELLED_NUMBERS = {
    "un": 1, "uno": 1, "una": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5,
    "seis": 6, "siete": 7, "ocho": 8, "nueve": 9, "diez": 10,
}
NUMBER_TOKEN = r"(\d+|" + "|".join(SPELLED_NUMBERS) + r")"
MONEY_TOKEN = r"([\d][\d.,]*(?:\s[\d.,]+)*)"
ORDINALS = {"primer": 0, "segundo": 1, "tercer": 2, "cuarto": 3}


def _as_integer(token: str) -> int:
    if token.isdigit():
        return int(token)
    return SPELLED_NUMBERS[token]


@dataclass
class AllowanceAmounts:
    """Las cuantías del artículo autonómico del mínimo, ya ordenadas por su papel legal."""

    taxpayer: Decimal
    taxpayer_over_65: Decimal
    taxpayer_over_75: Decimal
    descendants: list[Decimal]
    descendant_under_3: Decimal
    ascendant: Decimal
    ascendant_over_75: Decimal
    disability: Decimal
    disability_severe: Decimal
    disability_assistance: Decimal
    family_disability: Decimal
    family_disability_severe: Decimal
    family_disability_assistance: Decimal
    age_over_65: int
    age_over_75: int
    age_under_3: int

    def all_amounts(self) -> list[Decimal]:
        return [
            self.taxpayer,
            self.taxpayer_over_65,
            self.taxpayer_over_75,
            *self.descendants,
            self.descendant_under_3,
            self.ascendant,
            self.ascendant_over_75,
            self.disability,
            self.disability_severe,
            self.disability_assistance,
            self.family_disability,
            self.family_disability_severe,
            self.family_disability_assistance,
        ]


def parse_allowance_amounts(lines: list[str], origin: str) -> AllowanceAmounts:
    """Lee las cuantías del artículo del mínimo por sus anclas literales.

    No se adivina ningún importe: cada cuantía sale de la frase que la introduce en el BOE
    («Con carácter general, X euros anuales», «X euros anuales por el primer descendiente»…). Si
    falta una sola ancla, el ticket no es generable: sin ella habría que suponer un importe.
    """
    found: dict[str, object] = {"descendants": {}}
    section = 0
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        heading = re.match(r"^([1-9])\s*\\?\.\s", line)
        if heading is not None:
            section = int(heading.group(1))
            continue
        if section == 1:
            _parse_taxpayer(line, found)
        elif section == 2:
            _parse_descendants(line, found)
        elif section == 3:
            _parse_ascendants(line, found)
        elif section == 4:
            _parse_disability(line, found)

    required = (
        "taxpayer",
        "taxpayer_over_65",
        "taxpayer_over_75",
        "descendant_under_3",
        "ascendant",
        "ascendant_over_75",
        "disability",
        "disability_severe",
        "disability_assistance",
        "family_disability",
        "family_disability_severe",
        "family_disability_assistance",
        "age_over_65",
        "age_over_75",
        "age_under_3",
    )
    missing = [key for key in required if key not in found]
    descendants = found["descendants"]
    assert isinstance(descendants, dict)
    if len(descendants) != 4:
        missing.append(f"descendants[{sorted(descendants)}]")
    if missing:
        raise GenerationError(
            "el artículo del mínimo de "
            f"{origin} no contiene el ancla literal de {', '.join(missing)}: no se generan "
            "cuantías que haya que suponer"
        )
    return AllowanceAmounts(
        taxpayer=found["taxpayer"],  # type: ignore[arg-type]
        taxpayer_over_65=found["taxpayer_over_65"],  # type: ignore[arg-type]
        taxpayer_over_75=found["taxpayer_over_75"],  # type: ignore[arg-type]
        descendants=[descendants[index] for index in range(4)],
        descendant_under_3=found["descendant_under_3"],  # type: ignore[arg-type]
        ascendant=found["ascendant"],  # type: ignore[arg-type]
        ascendant_over_75=found["ascendant_over_75"],  # type: ignore[arg-type]
        disability=found["disability"],  # type: ignore[arg-type]
        disability_severe=found["disability_severe"],  # type: ignore[arg-type]
        disability_assistance=found["disability_assistance"],  # type: ignore[arg-type]
        family_disability=found["family_disability"],  # type: ignore[arg-type]
        family_disability_severe=found["family_disability_severe"],  # type: ignore[arg-type]
        family_disability_assistance=found["family_disability_assistance"],  # type: ignore[arg-type]
        age_over_65=found["age_over_65"],  # type: ignore[arg-type]
        age_over_75=found["age_over_75"],  # type: ignore[arg-type]
        age_under_3=found["age_under_3"],  # type: ignore[arg-type]
    )


def _parse_taxpayer(line: str, found: dict[str, object]) -> None:
    match = re.search(rf"Con car[aá]cter general,\s*{MONEY_TOKEN}\s*euros anuales", line)
    if match is not None:
        found.setdefault("taxpayer", parse_spanish_number(match.group(1)))
    match = re.search(
        rf"edad superior a {NUMBER_TOKEN}\s*a[nñ]os,\s*el m[ií]nimo se aumentar[aá] en "
        rf"{MONEY_TOKEN}\s*euros anuales",
        line,
    )
    if match is not None:
        found.setdefault("age_over_65", _as_integer(match.group(1)))
        found.setdefault("taxpayer_over_65", parse_spanish_number(match.group(2)))
    match = re.search(
        rf"edad es superior a {NUMBER_TOKEN}\s*a[nñ]os,\s*el m[ií]nimo se aumentar[aá] "
        rf"adicionalmente en {MONEY_TOKEN}\s*euros anuales",
        line,
    )
    if match is not None:
        found.setdefault("age_over_75", _as_integer(match.group(1)))
        found.setdefault("taxpayer_over_75", parse_spanish_number(match.group(2)))


def _parse_descendants(line: str, found: dict[str, object]) -> None:
    match = re.search(rf"{MONEY_TOKEN}\s*euros anuales por el (\w+) descendiente", line)
    if match is not None and match.group(2) in ORDINALS:
        descendants = found["descendants"]
        assert isinstance(descendants, dict)
        descendants.setdefault(ORDINALS[match.group(2)], parse_spanish_number(match.group(1)))
    match = re.search(
        rf"menor de {NUMBER_TOKEN}\s*a[nñ]os,\s*el m[ií]nimo.*?se aumentar[aá] en "
        rf"{MONEY_TOKEN}\s*euros anuales",
        line,
    )
    if match is not None:
        found.setdefault("age_under_3", _as_integer(match.group(1)))
        found.setdefault("descendant_under_3", parse_spanish_number(match.group(2)))


def _parse_ascendants(line: str, found: dict[str, object]) -> None:
    match = re.search(rf"art[ií]culo 59 de la Ley 35/2006,[^.]*?{MONEY_TOKEN}\s*euros anuales", line)
    if match is not None:
        found.setdefault("ascendant", parse_spanish_number(match.group(1)))
    match = re.search(
        rf"mayor de {NUMBER_TOKEN}\s*a[nñ]os,\s*el m[ií]nimo.*?se aumentar[aá] en "
        rf"{MONEY_TOKEN}\s*euros anuales",
        line,
    )
    if match is not None:
        found.setdefault("age_over_75_ascendant", _as_integer(match.group(1)))
        found.setdefault("ascendant_over_75", parse_spanish_number(match.group(2)))


def _parse_disability(line: str, found: dict[str, object]) -> None:
    match = re.search(
        rf"{MONEY_TOKEN}\s*euros anuales cuando el contribuyente sea una persona con discapacidad "
        rf"y (?:de\s*)?{MONEY_TOKEN}\s*euros anuales",
        line,
    )
    if match is not None:
        found.setdefault("disability", parse_spanish_number(match.group(1)))
        found.setdefault("disability_severe", parse_spanish_number(match.group(2)))
    match = re.search(
        rf"{MONEY_TOKEN}\s*euros anuales por cada uno de los ascendientes o descendientes "
        rf"con discapacidad",
        line,
    )
    if match is not None:
        found.setdefault("family_disability", parse_spanish_number(match.group(1)))
    match = re.search(
        rf"{MONEY_TOKEN}\s*euros anuales por cada uno de los ascendientes o descendientes "
        rf"cuando acrediten",
        line,
    )
    if match is not None:
        found.setdefault("family_disability_severe", parse_spanish_number(match.group(1)))
    match = re.search(rf"los m[ií]nimos regulados en este apartado se aumentar[aá]n en "
                      rf"{MONEY_TOKEN}\s*euros anuales", line)
    if match is not None:
        key = "disability_assistance" if "apartado 1 del art" in line else "family_disability_assistance"
        if "apartado 1 del art" not in line and "apartado 2 del art" not in line:
            raise GenerationError(
                "no se puede atribuir el aumento del mínimo por discapacidad a un apartado concreto"
            )
        found.setdefault(key, parse_spanish_number(match.group(1)))


def resolve_minimum(scopes: list[Scope]) -> tuple[dict[str, str] | None, list[str]]:
    """Resuelve los nombres de la plantilla del mínimo o explica por qué el ticket no la sigue."""
    reasons: list[str] = []
    if len(scopes) != len(MINIMUM_SCOPES):
        return None, [
            f"la plantilla `minimum` son {len(MINIMUM_SCOPES)} *scope* y el ticket declara "
            f"{len(scopes)}"
        ]
    names: dict[str, str] = {}
    expected = (
        (MINIMUM_SCOPES[0], TAXPAYER_FIELDS),
        (MINIMUM_SCOPES[1], DESCENDANTS_FIELDS),
        (MINIMUM_SCOPES[2], ASCENDANTS_FIELDS),
        (MINIMUM_SCOPES[3], DISABILITY_FIELDS),
        (MINIMUM_SCOPES[4], TOTAL_FIELDS),
    )
    for index, (suffix, fields) in enumerate(expected):
        scope = scopes[index] if scopes[index].name.endswith(suffix) else None
        if scope is None:
            reasons.append(
                f"el *scope* {index + 1} es `{scopes[index].name}` y la plantilla espera uno "
                f"`*{suffix}`"
            )
            continue
        names[suffix] = scope.name
        if scope.subscopes:
            reasons.append(f"`{scope.name}` declara sub-*scope* y la plantilla del mínimo no usa")
        for kind, expected_names in fields:
            _require_names(scope, kind, expected_names, reasons)
    if reasons:
        return None, reasons
    return names, []


def check_declared_amounts(
    ticket: Ticket, amounts: AllowanceAmounts
) -> list[str]:
    """Contrasta las cuantías leídas del BOE con las que el Planner declaró en `fixed_amounts`.

    Son dos fuentes independientes de la misma cifra: si no coinciden, el fragmento y el texto
    fijado no dicen lo mismo y el ticket se deriva a un agente en lugar de generarse.
    """
    declared = ticket.data.get("fixed_amounts")
    if not declared:
        return []
    parsed: list[Decimal] = []
    for entry in declared:
        text = str(entry).strip()
        if not text.startswith("$"):
            return [
                f"`fixed_amounts` mezcla importes y otras magnitudes ({text!r}); no se puede "
                "contrastar la tabla del mínimo"
            ]
        parsed.append(parse_catala_money(text))
    computed = amounts.all_amounts()
    if len(parsed) != len(computed):
        return [
            f"`fixed_amounts` declara {len(parsed)} cuantías y el artículo del mínimo tiene "
            f"{len(computed)}: no se puede emparejar una a una"
        ]
    if sorted(parsed) != sorted(computed):
        difference = sorted(set(parsed) ^ set(computed))
        return [
            "las cuantías de `fixed_amounts` no coinciden con las del texto fijado "
            f"(difieren {[str(value) for value in difference]})"
        ]
    return []


# --------------------------------------------------------------------------------------------
# Clasificación: qué es generable y por qué lo demás no lo es
# --------------------------------------------------------------------------------------------


@dataclass
class Verdict:
    """El dictamen de `audit` sobre un ticket."""

    ticket_id: str
    ccaa: str
    module: str
    template: str | None
    reasons: list[str] = field(default_factory=list)

    @property
    def generable(self) -> bool:
        return self.template is not None


SCALE_SCOPE_SUFFIXES = ("MinimumAllocation", "GeneralScale", "SavingsScale", "GrossTax")
SETTLEMENT_SCOPE_SUFFIXES = ("TaxLiability", "Settlement")
MINIMUM_SCOPE_SUFFIXES = ("TaxpayerAllowance", "TaxpayerMinimum", "DescendantsAllowance",
                          "DescendantsMinimum", "AscendantsAllowance", "AscendantsMinimum",
                          "DisabilityAllowance", "DisabilityMinimum", "PersonalAndFamilyAllowance")


def ticket_family(scopes: list[Scope]) -> str | None:
    """A qué familia de plantilla aspira el ticket, mirando solo los nombres de sus *scope*."""
    names = [scope.name for scope in scopes]
    if any(name.endswith(SCALE_SCOPE_SUFFIXES) for name in names):
        return TEMPLATE_SCALE
    if any(name.endswith(SETTLEMENT_SCOPE_SUFFIXES) for name in names):
        return TEMPLATE_SETTLEMENT
    if any(name.endswith(MINIMUM_SCOPE_SUFFIXES) for name in names):
        return TEMPLATE_MINIMUM
    return None


def pick_source(ticket: Ticket, root: Path, suffixes: tuple[str, ...],
                excluded: tuple[str, ...] = ()) -> tuple[str, list[str]]:
    """La entrada de `source_lines` cuyo nombre contiene algún `suffix` y ninguno `excluded`."""
    matches = [
        (key, ref)
        for key, ref in ticket.source_lines.items()
        if any(marker in key for marker in suffixes)
        and not any(marker in key for marker in excluded)
    ]
    if not matches:
        raise GenerationError(
            f"`source_lines` no cita ninguna fuente con {list(suffixes)}"
            + (f" y sin {list(excluded)}" if excluded else "")
        )
    if len(matches) > 1:
        # Se prefiere la coincidencia exacta (la clave «escala_autonomica», p. ej.).
        exact = [(key, ref) for key, ref in matches if key in suffixes]
        if len(exact) != 1:
            raise GenerationError(
                "hay varias fuentes candidatas en `source_lines` "
                f"({[key for key, _ in matches]}): la plantilla no elige por su cuenta"
            )
        matches = exact
    key, ref = matches[0]
    return ref, read_source_slice(root, ref)


def require_literals(ticket: Ticket, root: Path, phrases: tuple[str, ...]) -> None:
    """Exige que un mismo bloque de `source_lines` contenga las frases que la plantilla implementa.

    Es la comprobación de que el módulo generado no implementa un precepto que el ticket no fijó: la
    plantilla del cierre reproduce el art. 77.1 y 77.2 LIRPF y ninguno se puede modelar sin su
    texto delante.
    """
    tried: list[str] = []
    for _key, ref in ticket.source_lines.items():
        lines = read_source_slice(root, ref)
        joined = " ".join(line.strip() for line in lines)
        tried.append(ref)
        if all(phrase in joined for phrase in phrases):
            return
    raise GenerationError(
        f"ninguna fuente de `source_lines` contiene {list(phrases)} (revisadas {tried})"
    )


def scale_sources(ticket: Ticket, root: Path) -> tuple[ScaleTable, ScaleTable, Decimal]:
    """Las dos tablas de la escala autonómica y el incremento del art. 75 LIRPF, ya verificados."""
    autonomous_ref, autonomous_lines = pick_source(
        ticket, root, ("escala",), excluded=("ahorro", "art_74", "art_75", "minimo")
    )
    savings_ref, savings_lines = pick_source(ticket, root, ("ahorro",))
    autonomous = parse_scale_table(autonomous_lines, autonomous_ref)
    savings = parse_scale_table(savings_lines, savings_ref)

    art_75_ref, art_75_lines = pick_source(ticket, root, ("anualidades",))
    increase: Decimal | None = None
    for line in art_75_lines:
        match = re.search(r"incrementado en ([\d][\d.,]*)\s*euros anuales", line)
        if match is not None:
            increase = parse_spanish_number(match.group(1))
    if increase is None:
        raise GenerationError(
            f"la fuente del art. 75 LIRPF ({art_75_ref}) no fija el incremento del mínimo en "
            "anualidades por alimentos"
        )
    return autonomous, savings, increase


def classify(ticket: Ticket, tickets: list[Ticket], root: Path) -> Verdict:
    """Dictamen de generabilidad de un ticket, con el motivo concreto cuando no lo es."""
    verdict = Verdict(ticket.id, ticket.fragment_ccaa, ticket.module, None)
    scopes = ticket.scopes()
    if not scopes:
        verdict.reasons.append("el ticket no tiene `catala-metadata` congelada")
        return verdict

    family = ticket_family(scopes)
    if family == TEMPLATE_SCALE:
        roles, reasons = resolve_scale(scopes)
        if roles is None:
            verdict.reasons.extend(reasons)
            return verdict
        try:
            scale_sources(ticket, root)
        except GenerationError as error:
            verdict.reasons.append(f"tabla del BOE no verificable: {error}")
            return verdict
        verdict.template = TEMPLATE_SCALE
        return verdict

    if family == TEMPLATE_SETTLEMENT:
        roles, reasons = resolve_settlement(scopes, ticket, tickets)
        if roles is None:
            verdict.reasons.extend(reasons)
            return verdict
        try:
            require_literals(
                ticket, root, ("apartados 2, 3, 4 y 5 del artículo 68", "no podrá ser negativo")
            )
        except GenerationError as error:
            verdict.reasons.append(f"texto del art. 77 LIRPF no fijado en el ticket: {error}")
            return verdict
        verdict.template = TEMPLATE_SETTLEMENT
        return verdict

    if family == TEMPLATE_MINIMUM:
        names, reasons = resolve_minimum(scopes)
        if names is None:
            verdict.reasons.extend(reasons)
            return verdict
        try:
            ref, lines = pick_source(ticket, root, ("minimo_autonomico", "minimo", "4_bis"))
            amounts = parse_allowance_amounts(lines, ref)
        except GenerationError as error:
            verdict.reasons.append(str(error))
            return verdict
        mismatch = check_declared_amounts(ticket, amounts)
        if mismatch:
            verdict.reasons.extend(mismatch)
            return verdict
        verdict.template = TEMPLATE_MINIMUM
        return verdict

    return _classify_deduction(ticket, scopes, verdict)


def _classify_deduction(ticket: Ticket, scopes: list[Scope], verdict: Verdict) -> Verdict:
    """Clasifica una deducción por el patrón que el Planner haya declarado en `deduction_pattern`.

    Ni el esquema del fragmento ni ningún ticket de hoy declaran ese campo, así que la plantilla
    existe pero no hay un solo ticket que la use: la deducción se clasifica `custom` porque, sin la
    declaración del Planner, no se puede saber si el tope de un importe recae sobre la base o sobre
    la deducción. Ese es exactamente el caso en que PLAN.md manda no inventar la regla.
    """
    declared = ticket.data.get("deduction_pattern")
    if not isinstance(declared, dict):
        verdict.reasons.append(
            "el fragmento no declara `deduction_pattern`: sin decir si el porcentaje y el tope "
            "recaen sobre la base o sobre la cuota, el patrón no es inequívoco"
        )
        return verdict
    kind = str(declared.get("kind") or "")
    if kind not in (TEMPLATE_PERCENT_WITH_CAP, TEMPLATE_FIXED_PER_UNIT):
        verdict.reasons.append(f"`deduction_pattern.kind` desconocido: «{kind}»")
        return verdict
    thresholds = [str(item) for item in ticket.data.get("boundary_thresholds") or []]
    reasons = _validate_deduction_pattern(scopes, declared, kind, thresholds)
    if reasons:
        verdict.reasons.extend(reasons)
        return verdict
    verdict.template = kind
    return verdict


def _validate_deduction_pattern(
    scopes: list[Scope], declared: dict, kind: str, thresholds: list[str]
) -> list[str]:
    """El patrón declarado tiene que encajar exactamente con la interfaz congelada del ticket."""
    reasons: list[str] = []
    if len(scopes) != 1:
        return [f"el patrón de deducción es de un solo *scope* y el ticket declara {len(scopes)}"]
    scope = scopes[0]
    if scope.internals or scope.subscopes:
        return [f"`{scope.name}` usa internos o sub-*scope*: no es el patrón exacto"]
    output = str(declared.get("output") or "")
    if output not in scope.names("output"):
        reasons.append(f"`{output}` no es una salida de `{scope.name}`")
    inputs = scope.inputs
    base_name = str(declared.get("base_input") or "")
    if kind == TEMPLATE_PERCENT_WITH_CAP:
        expected_type = "money"
    else:
        expected_type = "integer"
    if len(inputs) != 1:
        reasons.append(
            f"`{scope.name}` recibe {len(inputs)} entradas y el patrón exige una sola"
        )
    elif inputs[0].name != base_name or inputs[0].type != expected_type:
        reasons.append(
            f"la entrada de `{scope.name}` es `{inputs[0].name}:{inputs[0].type}` y el patrón "
            f"declara `{base_name}:{expected_type}`"
        )
    if len(scope.outputs) != 1:
        reasons.append(f"`{scope.name}` publica {len(scope.outputs)} salidas y el patrón exige una")
    elif scope.outputs[0].type != "money":
        reasons.append(f"`{output}` no es `money`")
    if kind == TEMPLATE_PERCENT_WITH_CAP:
        rate = str(declared.get("rate") or "")
        if not rate:
            reasons.append("el patrón no declara el porcentaje")
        elif rate not in thresholds:
            reasons.append(f"el porcentaje «{rate}» no figura en `boundary_thresholds`")
        cap = str(declared.get("cap") or "")
        if cap and cap not in thresholds:
            reasons.append(f"el tope «{cap}» no figura en `boundary_thresholds`")
    else:
        amount = str(declared.get("amount") or "")
        if not amount:
            reasons.append("el patrón no declara la cuantía por unidad")
        elif amount not in thresholds:
            reasons.append(f"la cuantía «{amount}» no figura en `boundary_thresholds`")
    return reasons


# --------------------------------------------------------------------------------------------
# Emisión del módulo
# --------------------------------------------------------------------------------------------


def module_header(ticket: Ticket) -> str:
    """Cabecera `> Module` / `> Using` del ticket, o la mínima si el fragmento no la declara."""
    header = str(ticket.data.get("module_header") or "").strip()
    if header:
        return header
    return f"> Module {ticket.module}\n> Using Fiscal_types"


def legal_text_section(ticket: Ticket, root: Path) -> str:
    """El texto legal de `source_lines`, copiado byte a byte, con su procedencia.

    Es la única fuente del módulo. `check_legal_text.py` compara cada párrafo con `sources/` y este
    bloque es el que le da la coincidencia exacta; el generador no reescribe ni un carácter.
    """
    blocks: list[str] = ["## Texto legal fijado", ""]
    blocks.append(
        "Cada bloque reproduce, sin cambios, las líneas que el Planner fijó en `source_lines` del\n"
        "ticket. El detalle de la norma (commit y SHA-256) está en `sources/MANIFEST.json`."
    )
    blocks.append("")
    seen: set[str] = set()
    for key, ref in ticket.source_lines.items():
        lines = [_neutralize(line) for line in read_source_slice(root, ref)]
        body = "\n".join(lines).rstrip("\n")
        if body in seen:
            continue
        seen.add(body)
        blocks.append(f"### `{key}` — `{ref}`")
        blocks.append("")
        blocks.append(body)
        blocks.append("")
    return "\n".join(blocks).rstrip("\n") + "\n"


def _neutralize(line: str) -> str:
    """Quita la marca de cita de las líneas que empiezan por `> `.

    En el markdown consolidado del BOE las notas de consolidación van como cita (`> <small>…`) y
    Catala lee cualquier línea que empiece por `>` como una directiva de módulo, así que rompería el
    fichero. Se convierten en una viñeta —el mismo convenio que los módulos auditados—, que
    `check_legal_text.py` vuelve a quitar antes de comparar con `sources/`.
    """
    stripped = line.lstrip()
    if stripped.startswith(">"):
        return "- " + stripped[1:].lstrip()
    return line


def metadata_section(ticket: Ticket) -> str:
    """La `catala-metadata` congelada, reproducida completa y sin cambios."""
    return (
        "## Interfaz pública\n"
        "\n"
        "La `catala-metadata` es la que congeló el Planner para el ticket "
        f"`{ticket.id}` y se reproduce completa y sin cambios.\n"
        "\n"
        "```catala-metadata\n"
        f"{ticket.metadata.rstrip(chr(10))}\n"
        "```\n"
    )


def preamble(ticket: Ticket, template: str, notes: list[str]) -> str:
    """Cabecera y párrafo de apertura del módulo generado."""
    return (
        f"{module_header(ticket)}\n"
        "\n"
        f"# {ticket.id} — {ticket.title}\n"
        "\n"
        "Módulo generado por `scripts/generate_ccaa_modules.py` con la plantilla "
        f"`{template}`. La tabla, las cuantías y los umbrales salen del texto fijado en `sources/`\n"
        "citado por el ticket; el reparto del mínimo, el redondeo único en `decimal` y los suelos\n"
        "en `$0` son las convenciones de `docs/ADR/003-convenciones-de-modelado.md` y\n"
        "`docs/ADR/004-dudas-planner-oleada-2a.md`, no decisiones de este script. Lo que la plantilla\n"
        "no cubre no se genera: el ticket se clasifica `custom` y lo escribe un Coder.\n"
        "\n"
        + "\n".join(notes)
        + ("\n" if notes else "")
    )


def emit_scale_module(ticket: Ticket, root: Path) -> str:
    """Módulo completo de la escala autonómica (arts. 56.2, 73, 74, 75 y 76 LIRPF)."""
    scopes = ticket.scopes()
    roles, reasons = resolve_scale(scopes)
    if roles is None:
        raise GenerationError("; ".join(reasons))
    autonomous, savings, art_75_increase = scale_sources(ticket, root)
    allocation = next(scope for scope in scopes if scope.name == roles.allocation)
    internal_rest = find_field(allocation, "internal", "minimum_not_in_general_base")

    text = [
        preamble(
            ticket,
            TEMPLATE_SCALE,
            [
                "Las dos tablas del BOE se han verificado fila a fila: la columna «Cuota íntegra»",
                "cierra al céntimo en todos los tramos, que es la prueba aritmética de que el límite",
                "de cada tramo pertenece al tramo inferior (ADR 003 §1.2).",
                "",
            ],
        )
    ]
    text.append(legal_text_section(ticket, root))
    text.append("")
    text.append(metadata_section(ticket))

    text.append(
        "## 1. Reparto del mínimo personal y familiar autonómico (art. 56.2 LIRPF)\n"
        "\n"
        "El art. 56.2 reparte el mínimo entre las dos bases liquidables: forma parte de la general\n"
        "cuando esta es superior a su importe, de la general por el importe de esta última y del\n"
        "ahorro por el resto cuando es inferior, y del ahorro entero cuando no hay base general. El\n"
        "reparto se calcula una sola vez y se pasa a las dos escalas como entrada.\n"
        "\n"
        "```catala\n"
        f"scope {roles.allocation}:\n"
        "  # Art. 56.2, párrafo primero: con base general superior al mínimo, el mínimo forma\n"
        "  # parte de ella.\n"
        "  label regional_minimum_in_general_base_rule_art_56_2\n"
        f"  definition {roles.min_general} equals\n"
        f"    {roles.allowance}\n"
        "\n"
        "  # Art. 56.2, párrafo segundo: con base general inferior al mínimo, este forma parte de\n"
        "  # ella solo por el importe de la base. El párrafo tercero (sin base general) es el caso\n"
        "  # de base cero y queda cubierto por esta misma regla. Una base negativa (arts. 48.a y\n"
        "  # 50.3 LIRPF) es el supuesto del párrafo tercero: el mínimo no puede formar parte de\n"
        "  # ella por un importe negativo (ADR 003 §4.1).\n"
        "  label regional_minimum_in_general_base_limited_by_general_base_art_56_2\n"
        "  exception regional_minimum_in_general_base_rule_art_56_2\n"
        f"  definition {roles.min_general}\n"
        f"  under condition {roles.allowance} > general_taxable_base\n"
        "  consequence equals Money.max of $0, general_taxable_base\n"
    )
    if internal_rest is not None:
        text.append(
            "  # Art. 56.2, párrafo segundo: «y de la base liquidable del ahorro por el resto».\n"
            f"  definition {internal_rest.name} equals\n"
            f"    {roles.allowance} - {roles.min_general}\n"
        )
        rest_expression = internal_rest.name
    else:
        rest_expression = f"({roles.allowance} - {roles.min_general})"
    text.append(
        "  # El resto no puede exceder de la base a la que se aplica y nunca es negativo: el\n"
        "  # suelo de $0 cierra los dos flancos (ADR 003 §4.1).\n"
        f"  definition {roles.min_savings} equals\n"
        "    Money.max of ($0,\n"
        f"                  (Money.min of {rest_expression}, savings_taxable_base))\n"
        "```\n"
    )

    general_literals = "\n".join(autonomous.literals())
    text.append(
        "## 2. Escala autonómica de la base liquidable general (arts. 74 y 75 LIRPF)\n"
        "\n"
        "El art. 74.1 aplica la escala dos veces: a toda la base liquidable general (número 1.º) y\n"
        "a la parte de esa base que corresponde al mínimo autonómico (número 2.º). La cuota es la\n"
        "diferencia entre las dos aplicaciones. El art. 75 añade la especialidad de las anualidades\n"
        "por alimentos: la escala se aplica por separado a las anualidades y al resto de la base, el\n"
        "mínimo de la minoración se incrementa y el resultado no puede ser negativo.\n"
        "\n"
        "```catala\n"
        f"scope {roles.general}:\n"
        "  # Tabla del BOE, tramo a tramo, con el límite de cada tramo en el tramo inferior.\n"
        f"  definition {roles.general_scale} equals [\n"
        f"{general_literals}\n"
        "  ]\n"
        "\n"
        "  # Art. 75: anualidades del art. 7.k satisfechas, hijos sin derecho al mínimo por\n"
        "  # descendientes del art. 58 e importe de las anualidades inferior a la base general.\n"
        "  # Las tres condiciones son literales del precepto.\n"
        "  definition art_75_applies equals\n"
        "    food_annuities_to_children > $0\n"
        "    and not children_entitled_to_descendants_allowance\n"
        "    and food_annuities_to_children < general_taxable_base\n"
        "\n"
        f"  # Art. 75: el mínimo se incrementa en {format_money(art_75_increase)} anuales.\n"
        f"  definition food_annuities_allowance_increase equals {format_money(art_75_increase)}\n"
        "\n"
        "  # Art. 75: parte de la base correspondiente al mínimo incrementado, sin exceder de la\n"
        "  # propia base (art. 74.1.2.º).\n"
        "  definition art_75_minimum_subtraction_base equals\n"
        "    Money.min of\n"
        f"      ({roles.allowance} + food_annuities_allowance_increase),\n"
        "      (Money.max of $0, general_taxable_base)\n"
        "\n"
        "  # Art. 74.1.1.º: la escala sobre toda la base liquidable general.\n"
        f"  definition base_scale.scale_brackets equals {roles.general_scale}\n"
        "  definition base_scale.base_amount equals general_taxable_base\n"
        "\n"
        "  # Art. 74.1.2.º: la escala sobre la parte de la base correspondiente al mínimo.\n"
        f"  definition minimum_scale.scale_brackets equals {roles.general_scale}\n"
        f"  definition minimum_scale.base_amount equals {roles.min_general}\n"
        "\n"
        "  # Art. 75: la escala sobre las anualidades y sobre el resto de la base.\n"
        f"  definition food_annuities_scale.scale_brackets equals {roles.general_scale}\n"
        "  definition food_annuities_scale.base_amount equals food_annuities_to_children\n"
        f"  definition remaining_general_base_scale.scale_brackets equals {roles.general_scale}\n"
        "  definition remaining_general_base_scale.base_amount equals\n"
        "    general_taxable_base - food_annuities_to_children\n"
        "\n"
        "  # Art. 75: la escala sobre el mínimo incrementado.\n"
        f"  definition art_75_minimum_scale.scale_brackets equals {roles.general_scale}\n"
        "  definition art_75_minimum_scale.base_amount equals art_75_minimum_subtraction_base\n"
        "\n"
        "  # Art. 74.1.1.º y 2.º: cuota de la escala sobre la base menos cuota de la escala sobre\n"
        "  # la parte correspondiente al mínimo. Son dos importes legales ya redondeados al céntimo\n"
        "  # por `Fiscal_math.ProgressiveScale`, así que la resta es exacta (ADR 003 §3.c.2).\n"
        "  label regional_general_gross_tax_rule_art_74_1\n"
        f"  definition {roles.general_gross} equals\n"
        "    base_scale.scale_gross_tax - minimum_scale.scale_gross_tax\n"
        "\n"
        "  # Art. 75: escala aplicada por separado, mínimo incrementado y suelo en $0 («sin que\n"
        "  # pueda resultar negativa como consecuencia de tal minoración», ADR 003 §4.1).\n"
        "  label food_annuities_specialty_art_75\n"
        "  exception regional_general_gross_tax_rule_art_74_1\n"
        f"  definition {roles.general_gross}\n"
        "  under condition art_75_applies\n"
        "  consequence equals\n"
        "    Money.max of $0,\n"
        "      (food_annuities_scale.scale_gross_tax\n"
        "        + remaining_general_base_scale.scale_gross_tax\n"
        "        - art_75_minimum_scale.scale_gross_tax)\n"
        "\n"
        "  # Art. 74.2: tipo medio general autonómico «expresado con dos decimales», como fracción\n"
        "  # en [0, 1] y `Absent` cuando no hay base (ADR 003 §3.e.2 y §3.e.4).\n"
        f"  definition {roles.general_rate} equals\n"
        "    if general_taxable_base <= $0 then Absent\n"
        "    else\n"
        "      Present content\n"
        "        (Decimal.round_to_decimal of\n"
        f"          ((decimal of {roles.general_gross}) / (decimal of general_taxable_base)), 4)\n"
        "```\n"
    )

    savings_literals = "\n".join(savings.literals())
    text.append(
        "## 3. Escala del ahorro (art. 76 LIRPF)\n"
        "\n"
        "El art. 76 no es competencia de la Comunidad Autónoma: su tabla es la del texto estatal\n"
        "fijado. Los números 1.º y 2.º siguen el esquema del art. 74.1 con la parte del mínimo\n"
        "autonómico que el art. 56.2 deja en la base del ahorro.\n"
        "\n"
        "```catala\n"
        f"scope {roles.savings}:\n"
        "  # Tabla del art. 76.1.º, tramo a tramo, tal como figura en el texto estatal fijado.\n"
        f"  definition {roles.savings_scale} equals [\n"
        f"{savings_literals}\n"
        "  ]\n"
        "\n"
        "  # Art. 76.1.1.º y 2.º: la escala sobre toda la base y sobre la parte del mínimo.\n"
        f"  definition base_scale.scale_brackets equals {roles.savings_scale}\n"
        "  definition base_scale.base_amount equals savings_taxable_base\n"
        f"  definition minimum_scale.scale_brackets equals {roles.savings_scale}\n"
        f"  definition minimum_scale.base_amount equals {roles.min_savings}\n"
        "\n"
        "  definition regional_savings_scale_tax equals base_scale.scale_gross_tax\n"
        "  definition regional_savings_minimum_tax equals minimum_scale.scale_gross_tax\n"
        "\n"
        "  # Art. 76.1.1.º y 2.º: la resta es exacta sobre dos importes de escala ya redondeados.\n"
        "  label regional_savings_gross_tax_rule_art_76_1\n"
        f"  definition {roles.savings_gross} equals\n"
        "    regional_savings_scale_tax - regional_savings_minimum_tax\n"
        "```\n"
    )

    text.append(
        "## 4. Cuota íntegra autonómica (art. 73 LIRPF)\n"
        "\n"
        "El art. 73 suma las dos cuotas. El reparto del mínimo se calcula una sola vez y se pasa a\n"
        "las dos escalas como entrada.\n"
        "\n"
        "```catala\n"
        f"scope {roles.gross}:\n"
        "  # Art. 56.2: reparto del mínimo autonómico entre las dos bases.\n"
        "  definition minimum_allocation_scope.general_taxable_base equals general_taxable_base\n"
        "  definition minimum_allocation_scope.savings_taxable_base equals savings_taxable_base\n"
        f"  definition minimum_allocation_scope.{roles.allowance} equals {roles.allowance}\n"
        "\n"
        f"  definition {roles.min_general} equals\n"
        f"    minimum_allocation_scope.{roles.min_general}\n"
        f"  definition {roles.min_savings} equals\n"
        f"    minimum_allocation_scope.{roles.min_savings}\n"
        "\n"
        "  # Arts. 74 y 75 sobre la base liquidable general.\n"
        "  definition general_scale_scope.general_taxable_base equals general_taxable_base\n"
        f"  definition general_scale_scope.{roles.allowance} equals {roles.allowance}\n"
        f"  definition general_scale_scope.{roles.min_general} equals {roles.min_general}\n"
        "  definition general_scale_scope.food_annuities_to_children equals\n"
        "    food_annuities_to_children\n"
        "  definition general_scale_scope.children_entitled_to_descendants_allowance equals\n"
        "    children_entitled_to_descendants_allowance\n"
        "\n"
        "  # Art. 76 sobre la base liquidable del ahorro.\n"
        "  definition savings_scale_scope.savings_taxable_base equals savings_taxable_base\n"
        f"  definition savings_scale_scope.{roles.min_savings} equals {roles.min_savings}\n"
        "\n"
        "  # Art. 73: la cuota íntegra autonómica es la suma de las cuantías de los arts. 74 y 76.\n"
        "  label regional_gross_tax_rule_art_73\n"
        f"  definition {roles.general_gross} equals\n"
        f"    general_scale_scope.{roles.general_gross}\n"
        f"  definition {roles.savings_gross} equals\n"
        f"    savings_scale_scope.{roles.savings_gross}\n"
        f"  definition {roles.regional_gross} equals\n"
        f"    {roles.general_gross} + {roles.savings_gross}\n"
        "```\n"
    )
    text.append(_MODELING_NOTES_SCALE)
    return "\n".join(text).rstrip("\n") + "\n"


_MODELING_NOTES_SCALE = """## Notas de modelado

1. **Precondiciones del llamador (ADR 003 §4.4).** Las dos bases son las de los arts. 50.1 y 50.2
   LIRPF y la general puede ser negativa (arts. 48.a y 50.3): el reparto del mínimo la acota a `$0`
   y `Fiscal_math.ProgressiveScale` no grava por debajo de `$0`, de modo que una base negativa da
   cuota cero. Un mínimo negativo o una tabla incoherente son errores de quien llama.
2. **Redondeo único.** Las cuotas salen de `Fiscal_math.ProgressiveScale` y su redondeo es el nativo
   de `money` en Catala 1.3.2; las restas y sumas posteriores son exactas sobre importes ya
   redondeados, así que no hay cadena en `decimal` que arrastrar (ADR 003 §3.c.2 y §3.d.1). El único
   redondeo propio del módulo es el del tipo medio, que es un tipo y no un importe.
3. **Art. 74.1.2.º.** La cuota es `escala(base) − escala(parte de la base correspondiente al
   mínimo)`, literalmente los números 1.º y 2.º del precepto. No se simplifica a
   `escala(base − mínimo)`: el texto manda aplicar la escala dos veces.
4. **Art. 76.** La escala del ahorro no se modula por Comunidad; la única intervención autonómica es
   la parte del mínimo del art. 56.3 que el art. 56.2 le atribuye, y entra como `input` ya repartida.
"""


def emit_settlement_module(ticket: Ticket, root: Path, tickets: list[Ticket]) -> str:
    """Módulo completo del cierre de la comunidad (art. 77.1 y 77.2 LIRPF)."""
    roles, reasons = resolve_settlement(ticket.scopes(), ticket, tickets)
    if roles is None:
        raise GenerationError("; ".join(reasons))
    definitions = "".join(
        f"  definition {roles.gross_scope}.{name} equals\n    {name}\n" for name in roles.gross_inputs
    )
    text = [
        preamble(
            ticket,
            TEMPLATE_SETTLEMENT,
            [
                "La cuota íntegra autonómica no se recalcula aquí: la publica el módulo de la escala",
                "que el ticket cita como sub-`scope`.",
                "",
            ],
        )
    ]
    text.append(legal_text_section(ticket, root))
    text.append("")
    text.append(metadata_section(ticket))
    text.append(
        "## Cierre de la comunidad (arts. 56.3 y 77 LIRPF)\n"
        "\n"
        "El art. 77.1 disminuye la cuota íntegra autonómica en el 50 por ciento de las deducciones\n"
        "de los apartados 2 a 5 del art. 68 y en el importe de las deducciones autonómicas, y el\n"
        "art. 77.2 prohíbe que el resultado sea negativo. El ajuste del art. 56.3 es la diferencia\n"
        "con signo entre el mínimo autonómico y el estatal.\n"
        "\n"
        "```catala\n"
        f"scope {roles.scope}:\n"
        "  # Art. 73 LIRPF: la cuota íntegra la calcula el módulo de la escala con las dos bases, el\n"
        "  # mínimo autonómico y los datos del art. 75.\n"
        f"{definitions}"
        "\n"
        "  # Art. 73: las dos cuotas se publican por separado porque el art. 80.2 LIRPF las necesita\n"
        "  # para diferenciar el tipo de cada tipo de renta (ADR 003 §3.e.5).\n"
        f"  definition regional_general_gross_tax equals\n"
        f"    {roles.gross_scope}.{roles.general_gross}\n"
        f"  definition regional_savings_gross_tax equals\n"
        f"    {roles.gross_scope}.{roles.savings_gross}\n"
        "\n"
        "  # Art. 56.3 LIRPF: el mínimo se «incrementa o disminuye» respecto del estatal en los\n"
        "  # importes que aprueba la Comunidad. El ajuste es la diferencia, con su signo y sin\n"
        "  # recorte, porque el precepto admite los dos sentidos.\n"
        "  definition regional_allowance_adjustment equals\n"
        "    regional_personal_and_family_allowance - state_personal_and_family_allowance\n"
        "\n"
        "  # Art. 77.1.a): el 50 por ciento del agregado de los apartados 2 a 5 del art. 68. Una\n"
        "  # deducción es una minoración: el agregado se acota en $0 para que un importe fuera de\n"
        "  # dominio no la aumente (ADR 003 §4.1). El otro 50 por ciento lo resta el art. 67.1.b) a\n"
        "  # la cuota íntegra estatal.\n"
        "  definition regional_half_of_article_68_deductions equals\n"
        "    Money.max of $0, (article_68_2_to_68_5_deductions * 50%)\n"
        "\n"
        "  # Art. 77.1.b): el importe de las deducciones autonómicas. Cada sumando se acota en $0 por\n"
        "  # la misma razón, y la lista llega con las incompatibilidades ya resueltas por el\n"
        "  # llamador (ADR 004 §2).\n"
        "  definition regional_deductions_total equals\n"
        "    Money.sum of (map each amount among regional_deductions to\n"
        "      (Money.max of $0, amount))\n"
        "\n"
        "  # Art. 77.1: disminuir la cuota íntegra autonómica en la suma de las letras a) y b).\n"
        "  definition regional_net_tax_liability_before_floor equals\n"
        f"    {roles.gross_scope}.{roles.regional_gross}\n"
        "      - regional_half_of_article_68_deductions\n"
        "      - regional_deductions_total\n"
        "\n"
        "  label regional_net_tax_liability_rule_art_77_1\n"
        "  definition regional_net_tax_liability equals\n"
        "    regional_net_tax_liability_before_floor\n"
        "\n"
        "  # Art. 77.2: «El resultado de las operaciones a que se refiere el apartado anterior no\n"
        "  # podrá ser negativo».\n"
        "  label non_negative_rule_art_77_2\n"
        "  exception regional_net_tax_liability_rule_art_77_1\n"
        "  definition regional_net_tax_liability\n"
        "  under condition regional_net_tax_liability_before_floor < $0\n"
        "  consequence equals $0\n"
        "```\n"
    )
    text.append(_MODELING_NOTES_SETTLEMENT)
    return "\n".join(text).rstrip("\n") + "\n"


_MODELING_NOTES_SETTLEMENT = """## Notas de modelado

1. **Art. 77.2 con `label`/`exception`, no con `Money.max`.** El apartado 2 es un supuesto de hecho
   propio con su consecuencia propia, no un recorte de la regla del apartado 1 (AGENTS.md §1.2).
2. **El 50 por ciento del art. 77.1.a) se lleva en `money`**, como fija la `catala-metadata`
   congelada: es un único producto sobre un importe legal. Con un agregado de un número impar de
   céntimos cada capa (estatal y autonómica) redondea su propia mitad (ADR 004 §9).
3. **Ninguna deducción fuera de dominio puede subir la cuota líquida** (ADR 003 §4.1): el agregado
   del art. 68 y cada elemento de `regional_deductions` se acotan en `$0` antes de restar.
4. **Las deducciones autonómicas no se invocan como sub-`scope`**: llegan ya calculadas como
   `list of money` con las incompatibilidades resueltas por el llamador (ADR 004 §2).
5. **Redondeo.** Todas las operaciones son sumas y restas de importes legales ya redondeados, salvo
   el 50 por ciento, que es un único producto; no hay cadena en `decimal` que arrastrar (ADR 003
   §3.c.2 y §3.d.1).
"""


def emit_minimum_module(ticket: Ticket, root: Path) -> str:
    """Módulo completo del mínimo personal y familiar autonómico."""
    names, reasons = resolve_minimum(ticket.scopes())
    if names is None:
        raise GenerationError("; ".join(reasons))
    ref, lines = pick_source(ticket, root, ("minimo_autonomico", "minimo", "4_bis"))
    amounts = parse_allowance_amounts(lines, ref)
    mismatch = check_declared_amounts(ticket, amounts)
    if mismatch:
        raise GenerationError("; ".join(mismatch))

    taxpayer = names[MINIMUM_SCOPES[0]]
    descendants = names[MINIMUM_SCOPES[1]]
    ascendants = names[MINIMUM_SCOPES[2]]
    disability = names[MINIMUM_SCOPES[3]]
    total = names[MINIMUM_SCOPES[4]]

    text = [
        preamble(
            ticket,
            TEMPLATE_MINIMUM,
            [
                "Las cuantías se han leído de las frases que las introducen en el artículo del BOE",
                "fijado y se han contrastado con las que el Planner declaró en `fixed_amounts`.",
                "",
            ],
        )
    ]
    text.append(legal_text_section(ticket, root))
    text.append("")
    text.append(metadata_section(ticket))
    text.append(_minimum_body(taxpayer, descendants, ascendants, disability, total, amounts))
    text.append(_MODELING_NOTES_MINIMUM.format(age_65=amounts.age_over_65,
                                               age_75=amounts.age_over_75,
                                               age_3=amounts.age_under_3))
    return "\n".join(text).rstrip("\n") + "\n"


def _minimum_body(
    taxpayer: str,
    descendants: str,
    ascendants: str,
    disability: str,
    total: str,
    amounts: AllowanceAmounts,
) -> str:
    """El bloque `catala` de los cinco *scope* del mínimo, con las cuantías del BOE."""
    base = format_money(amounts.taxpayer)
    over_65 = format_money(amounts.taxpayer + amounts.taxpayer_over_65)
    over_75 = format_money(amounts.taxpayer + amounts.taxpayer_over_65 + amounts.taxpayer_over_75)
    ordinals = "\n".join(
        f"              else if position = {index + 1} then {format_money(amount)}"
        for index, amount in enumerate(amounts.descendants[:-1])
    )
    last_descendant = format_money(amounts.descendants[-1])
    return (
        "## 1. Mínimo del contribuyente\n"
        "\n"
        "```catala\n"
        f"scope {taxpayer}:\n"
        "  # Art. 61.3.ª LIRPF: las circunstancias personales se determinan a la fecha de devengo.\n"
        "  definition taxpayer_age equals\n"
        "    (output of Fiscal_types.CompletedAge with {\n"
        "      -- birth_date: taxpayer_birth_date\n"
        "      -- reference_date: accrual_date\n"
        "    }).completed_age\n"
        "\n"
        "  # Cuantía general del mínimo del contribuyente.\n"
        "  label general_allowance\n"
        f"  definition regional_taxpayer_personal_allowance equals {base}\n"
        "\n"
        f"  # «Edad superior a {amounts.age_over_65} años» son {amounts.age_over_65} cumplidos o más (ADR 002\n"
        "  # y ADR 003 §1.3): el mínimo se aumenta.\n"
        "  label over_65_increase\n"
        "  exception general_allowance\n"
        "  definition regional_taxpayer_personal_allowance\n"
        f"  under condition taxpayer_age >= {amounts.age_over_65}\n"
        f"  consequence equals {over_65}\n"
        "\n"
        f"  # «Si la edad es superior a {amounts.age_over_75} años, el mínimo se aumentará adicionalmente»:\n"
        "  # el aumento se acumula sobre el anterior, no lo sustituye.\n"
        "  label over_75_additional_increase\n"
        "  exception over_65_increase\n"
        "  definition regional_taxpayer_personal_allowance\n"
        f"  under condition taxpayer_age >= {amounts.age_over_75}\n"
        f"  consequence equals {over_75}\n"
        "```\n"
        "\n"
        "## 2. Mínimo por descendientes\n"
        "\n"
        "El ordinal del precepto se materializa recorriendo las posiciones 1 a *n* de la lista de\n"
        "descendientes con derecho. `List.sequence of 1, (n + 1)` enumera los enteros de 1 a *n* —el\n"
        "extremo superior queda excluido—, de modo que una lista vacía da una lista vacía.\n"
        "\n"
        "```catala\n"
        f"scope {descendants}:\n"
        "  definition regional_descendant_amounts equals\n"
        "    map each position among\n"
        "      (List.sequence of 1, ((number of allowance_generating_descendants) + 1)) to\n"
        "      (let slot equals List.nth_element of allowance_generating_descendants, position in\n"
        "       match slot with pattern\n"
        "       # La rama `Absent` no se alcanza —el ordinal siempre existe en la lista— y solo\n"
        "       # cierra el tipo del `optional`.\n"
        "       -- Absent: $0\n"
        "       -- Present content d:\n"
        f"         (if d.death_date != Absent then {format_money(DEATH_AMOUNT_DESCENDANT)}\n"
        "          else\n"
        "            ((if position = 1 then "
        f"{format_money(amounts.descendants[0])}\n"
        f"{ordinals}\n"
        f"              else {last_descendant})\n"
        "             # Aumento por menor de "
        f"{amounts.age_under_3} años o por estar en la ventana de adopción o\n"
        "             # acogimiento del art. 58.2, párrafo segundo.\n"
        "             + (if d.adoption_or_foster_care_increase_period\n"
        "                   or (output of Fiscal_types.CompletedAge with {\n"
        "                         -- birth_date: d.descendant_birth_date\n"
        "                         -- reference_date: accrual_date\n"
        f"                       }}).completed_age < {amounts.age_under_3}\n"
        f"                then {format_money(amounts.descendant_under_3)} else $0))))\n"
        "\n"
        "  # Art. 61.1.ª: el prorrateo se hace por persona, con el número de contribuyentes con\n"
        "  # derecho a esa persona concreta, y el divisor se acota a 1. La división y la suma se\n"
        "  # arrastran en `decimal` y la conversión a `money` es única (ADR 003 §3.c.1).\n"
        "  definition regional_descendants_prorated_amounts equals\n"
        "    map each position among\n"
        "      (List.sequence of 1, ((number of allowance_generating_descendants) + 1)) to\n"
        "      (let slot equals List.nth_element of allowance_generating_descendants, position in\n"
        "       let amount_slot equals List.nth_element of regional_descendant_amounts, position in\n"
        "       match slot with pattern\n"
        "       -- Absent: 0.0\n"
        "       -- Present content d:\n"
        "         (match amount_slot with pattern\n"
        "          -- Absent: 0.0\n"
        "          -- Present content amount:\n"
        "            (decimal of amount)\n"
        "            / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))))\n"
        "\n"
        "  definition regional_descendants_allowance equals\n"
        "    $1.00 * (Decimal.sum of regional_descendants_prorated_amounts)\n"
        "```\n"
        "\n"
        "## 3. Mínimo por ascendientes\n"
        "\n"
        "```catala\n"
        f"scope {ascendants}:\n"
        "  definition regional_ascendant_amounts equals\n"
        "    map each a among allowance_generating_ascendants to\n"
        "      # Art. 61.4.ª LIRPF y ADR 004 §4: por el ascendiente fallecido la cuantía es la del\n"
        "      # art. 61.4.ª, que sustituye la del precepto autonómico porque este no fija cuantía\n"
        "      # propia para el fallecimiento.\n"
        f"      (if a.death_date != Absent then {format_money(DEATH_AMOUNT_ASCENDANT)}\n"
        "       else\n"
        "         # Cuantía general y aumento por mayor de "
        f"{amounts.age_over_75} años (años cumplidos, ADR 003 §1.3).\n"
        f"         {format_money(amounts.ascendant)}\n"
        "         + (if (output of Fiscal_types.CompletedAge with {\n"
        "                  -- birth_date: a.ascendant_birth_date\n"
        "                  -- reference_date: accrual_date\n"
        f"                }}).completed_age >= {amounts.age_over_75}\n"
        f"              then {format_money(amounts.ascendant_over_75)} else $0))\n"
        "\n"
        "  # Art. 61.1.ª: prorrateo por persona en `decimal`, con un único redondeo final y el\n"
        "  # divisor acotado a 1.\n"
        "  definition regional_ascendants_prorated_amounts equals\n"
        "    map each position among\n"
        "      (List.sequence of 1, ((number of allowance_generating_ascendants) + 1)) to\n"
        "      (let slot equals List.nth_element of allowance_generating_ascendants, position in\n"
        "       let amount_slot equals List.nth_element of regional_ascendant_amounts, position in\n"
        "       match slot with pattern\n"
        "       -- Absent: 0.0\n"
        "       -- Present content a:\n"
        "         (match amount_slot with pattern\n"
        "          -- Absent: 0.0\n"
        "          -- Present content amount:\n"
        "            (decimal of amount)\n"
        "            / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1)))))\n"
        "\n"
        "  definition regional_ascendants_allowance equals\n"
        "    $1.00 * (Decimal.sum of regional_ascendants_prorated_amounts)\n"
        "```\n"
        "\n"
        "## 4. Mínimo por discapacidad\n"
        "\n"
        "```catala\n"
        f"scope {disability}:\n"
        "  # El mínimo del contribuyente con discapacidad, con su cuantía agravada y el aumento por\n"
        "  # gastos de asistencia, que presupone el grado acreditado (art. 60.3 LIRPF).\n"
        "  label contributor_disability_minimum_base\n"
        "  definition contributor_disability_minimum equals $0\n"
        "\n"
        "  label contributor_disability_minimum_art_60\n"
        "  exception contributor_disability_minimum_base\n"
        "  definition contributor_disability_minimum\n"
        "  under condition contributor_disability_level != None\n"
        f"  consequence equals {format_money(amounts.disability)}\n"
        "\n"
        "  label contributor_severe_disability_minimum_art_60\n"
        "  exception contributor_disability_minimum_art_60\n"
        "  definition contributor_disability_minimum\n"
        "  under condition contributor_disability_level = AtLeast65\n"
        f"  consequence equals {format_money(amounts.disability_severe)}\n"
        "\n"
        "  label contributor_assistance_expenses_base\n"
        "  definition contributor_assistance_expenses equals $0\n"
        "\n"
        "  label contributor_assistance_expenses_art_60\n"
        "  exception contributor_assistance_expenses_base\n"
        "  definition contributor_assistance_expenses\n"
        "  under condition\n"
        "    contributor_disability_level != None\n"
        "    and contributor_requires_assistance_or_reduced_mobility\n"
        f"  consequence equals {format_money(amounts.disability_assistance)}\n"
        "\n"
        "  label contributor_severe_disability_assistance_art_60\n"
        "  exception contributor_assistance_expenses_art_60\n"
        "  definition contributor_assistance_expenses\n"
        "  under condition contributor_disability_level = AtLeast65\n"
        f"  consequence equals {format_money(amounts.disability_assistance)}\n"
        "\n"
        "  definition regional_contributor_disability_allowance equals\n"
        "    contributor_disability_minimum + contributor_assistance_expenses\n"
        "\n"
        "  # Solo generan el mínimo los ascendientes y descendientes que sean personas con\n"
        "  # discapacidad (art. 60.3 LIRPF).\n"
        "  definition disability_descendants equals\n"
        "    list of d among allowance_generating_descendants such that\n"
        "      d.disability_level != None\n"
        "\n"
        "  definition disability_ascendants equals\n"
        "    list of a among allowance_generating_ascendants such that\n"
        "      a.disability_level != None\n"
        "\n"
        "  # Cuantía por persona, cuantía agravada y aumento por gastos de asistencia con la doble\n"
        "  # condición del art. 60.2, párrafo segundo. El prorrateo del art. 61.1.ª se lleva en\n"
        "  # `decimal` hasta el único redondeo final.\n"
        "  definition descendants_prorated_disability_amounts equals\n"
        "    map each d among disability_descendants to\n"
        "      (decimal of\n"
        f"        ((if d.disability_level = AtLeast65 then {format_money(amounts.family_disability_severe)} else {format_money(amounts.family_disability)})\n"
        "         + (if d.disability_level = AtLeast65\n"
        "               or d.requires_assistance_or_reduced_mobility\n"
        f"            then {format_money(amounts.family_disability_assistance)} else $0)))\n"
        "      / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))\n"
        "\n"
        "  definition ascendants_prorated_disability_amounts equals\n"
        "    map each a among disability_ascendants to\n"
        "      (decimal of\n"
        f"        ((if a.disability_level = AtLeast65 then {format_money(amounts.family_disability_severe)} else {format_money(amounts.family_disability)})\n"
        "         + (if a.disability_level = AtLeast65\n"
        "               or a.requires_assistance_or_reduced_mobility\n"
        f"            then {format_money(amounts.family_disability_assistance)} else $0)))\n"
        "      / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1)))\n"
        "\n"
        "  definition regional_descendants_disability_allowance equals\n"
        "    $1.00 * (Decimal.sum of descendants_prorated_disability_amounts)\n"
        "\n"
        "  definition regional_ascendants_disability_allowance equals\n"
        "    $1.00 * (Decimal.sum of ascendants_prorated_disability_amounts)\n"
        "\n"
        "  # El mínimo por discapacidad suma el del contribuyente y los de sus ascendientes y\n"
        "  # descendientes; el del contribuyente no se prorratea (art. 61.1.ª).\n"
        "  definition regional_disability_allowance equals\n"
        "    regional_contributor_disability_allowance\n"
        "    + regional_descendants_disability_allowance\n"
        "    + regional_ascendants_disability_allowance\n"
        "```\n"
        "\n"
        "## 5. Mínimo personal y familiar autonómico (art. 56.3 LIRPF)\n"
        "\n"
        "```catala\n"
        f"scope {total}:\n"
        "  # Art. 56.3 LIRPF: el mínimo personal y familiar es la suma de los cuatro mínimos, aquí con\n"
        "  # las cuantías del precepto autonómico. Son cuatro importes legales ya redondeados.\n"
        "  label regional_personal_and_family_allowance_art_56_3\n"
        "  definition regional_personal_and_family_allowance equals\n"
        "    regional_taxpayer_personal_allowance\n"
        "    + regional_descendants_allowance\n"
        "    + regional_ascendants_allowance\n"
        "    + regional_disability_allowance\n"
        "```\n"
    )


_MODELING_NOTES_MINIMUM = """## Notas de modelado

1. **Se sustituyen cuantías, no supuestos.** El precepto autonómico fija los importes de los arts.
   57 a 60 LIRPF; los requisitos de derecho al mínimo —convivencia, rentas del descendiente, ventana
   de adopción o acogimiento del art. 58.2, ayuda de terceras personas del art. 60.1 y 60.2— siguen
   rigiendo sin cambios, así que el módulo recibe de `Minimo_personal` las listas ya depuradas y
   solo cambia los importes.
2. **Edad.** Se calcula con `Fiscal_types.CompletedAge` a la fecha de devengo (art. 61.3.ª LIRPF):
   «superior a {age_65} años» y «superior a {age_75} años» son años cumplidos o más (ADR 002 y
   ADR 003 §1.3).
3. **Ordinal de los descendientes.** El orden es el de la lista que aporta el llamador, criterio ya
   fijado en la nota 2 de `Minimo_personal` para el art. 58.1, que tampoco lo establece.
4. **Descendiente o ascendiente fallecido (ADR 004 §4).** El art. 61.4.ª LIRPF sustituye la cuantía
   del art. 58 o del 59 por la suya propia, porque el precepto autonómico no fija una cuantía para
   el fallecimiento. No alcanza al mínimo por discapacidad de ese familiar.
5. **Prorrateo y redondeo único (art. 61.1.ª LIRPF).** El importe de cada persona se divide entre los
   contribuyentes con derecho a ella, la división y la suma se llevan en `decimal` y la conversión a
   `money` es única (ADR 003 §3.c.1 y §3.d.1). El mínimo del contribuyente no se prorratea.
6. **Listas vacías.** Sin descendientes ni ascendientes con derecho el mínimo es `$0`.
"""


def emit_deduction_module(ticket: Ticket, root: Path) -> str:
    """Módulo de una deducción de patrón exacto declarado por el Planner."""
    scopes = ticket.scopes()
    declared = ticket.data.get("deduction_pattern")
    if not isinstance(declared, dict):
        raise GenerationError("el ticket no declara `deduction_pattern`")
    kind = str(declared.get("kind") or "")
    thresholds = [str(item) for item in ticket.data.get("boundary_thresholds") or []]
    reasons = _validate_deduction_pattern(scopes, declared, kind, thresholds)
    if reasons:
        raise GenerationError("; ".join(reasons))
    scope = scopes[0]
    output = str(declared["output"])
    base = str(declared["base_input"])
    if kind == TEMPLATE_PERCENT_WITH_CAP:
        rate = parse_spanish_number(str(declared["rate"]))
        cap = str(declared.get("cap") or "")
        expression = f"{base} * {format_rate(rate)}"
        if cap:
            cap_literal = "$" + str(cap).lstrip("$")
            expression = f"Money.min of ({expression}), {cap_literal}"
        body_lines = [
            "  # Un solo producto sobre el importe satisfecho (un redondeo al céntimo) y el tope",
            "  # legal; el resultado no puede ser negativo (ADR 003 §3.d.1 y §4.1).",
            "  label deduction_rule",
            f"  definition {output} equals",
            f"    Money.max of $0, ({expression})",
        ]
        rate_line = f"  # Porcentaje del precepto: {format_rate(rate)}."
    else:
        amount = "$" + str(declared["amount"]).lstrip("$")
        body_lines = [
            "  # Cuantía por unidad aplicada en un solo producto y suelo en $0 (ADR 003 §3.d.1 y §4.1).",
            "  label deduction_rule",
            f"  definition {output} equals",
            f"    Money.max of $0, ({amount} * (decimal of {base}))",
        ]
        rate_line = f"  # Cuantía por unidad: {amount}."
    text = [preamble(ticket, kind, ["La deducción sigue un patrón repetido de forma exacta, tal como"
                                    " el Planner lo declaró en `deduction_pattern`.\n"])]
    text.append(legal_text_section(ticket, root))
    text.append("")
    text.append(metadata_section(ticket))
    text.append(
        "## La deducción\n"
        "\n"
        "```catala\n"
        f"scope {scope.name}:\n"
        f"{rate_line}\n"
        + "\n".join(body_lines)
        + "\n```\n"
    )
    return "\n".join(text).rstrip("\n") + "\n"


def generate_module(ticket: Ticket, tickets: list[Ticket], root: Path) -> str:
    """El `.catala_en.md` completo del ticket, o `GenerationError` si no es generable."""
    verdict = classify(ticket, tickets, root)
    if not verdict.generable:
        raise GenerationError("; ".join(verdict.reasons))
    if verdict.template == TEMPLATE_SCALE:
        return emit_scale_module(ticket, root)
    if verdict.template == TEMPLATE_SETTLEMENT:
        return emit_settlement_module(ticket, root, tickets)
    if verdict.template == TEMPLATE_MINIMUM:
        return emit_minimum_module(ticket, root)
    return emit_deduction_module(ticket, root)


# --------------------------------------------------------------------------------------------
# Comandos
# --------------------------------------------------------------------------------------------


def run_audit(root: Path, ccaa: str | None, as_json: bool) -> int:
    """Clasifica los tickets de los fragmentos y devuelve el recuento real de generables."""
    tickets = [ticket for ticket in iter_tickets(root) if ccaa in (None, ticket.fragment_ccaa)]
    if not tickets:
        print("no hay fragmentos que auditar", file=sys.stderr)
        return 1
    verdicts = [classify(ticket, tickets, root) for ticket in tickets]
    if as_json:
        payload = {
            "total": len(verdicts),
            "generable": sum(1 for verdict in verdicts if verdict.generable),
            "por_plantilla": _by_template(verdicts),
            "tickets": [
                {
                    "id": verdict.ticket_id,
                    "ccaa": verdict.ccaa,
                    "module": verdict.module,
                    "template": verdict.template,
                    "generable": verdict.generable,
                    "reasons": verdict.reasons,
                }
                for verdict in verdicts
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    widths = (10, 9, 46, 17)
    header = (
        f"{'COMUNIDAD':<{widths[0]}} {'TICKET':<{widths[1]}} {'MÓDULO':<{widths[2]}} "
        f"{'PLANTILLA':<{widths[3]}} MOTIVO"
    )
    print(header)
    print("-" * len(header))
    for verdict in verdicts:
        template = verdict.template or "custom"
        reason = "" if verdict.generable else _shorten("; ".join(verdict.reasons), 150)
        print(
            f"{verdict.ccaa:<{widths[0]}} {verdict.ticket_id:<{widths[1]}} "
            f"{verdict.module:<{widths[2]}} {template:<{widths[3]}} {reason}"
        )
    print()
    counts = _by_template(verdicts)
    generable = sum(1 for verdict in verdicts if verdict.generable)
    print(
        f"RESUMEN: {len(verdicts)} tickets en {len({verdict.ccaa for verdict in verdicts})} "
        f"fragmentos; {generable} generables "
        f"({', '.join(f'{name}: {count}' for name, count in sorted(counts.items())) or 'ninguno'}) "
        f"y {len(verdicts) - generable} derivados a un Coder."
    )
    return 0


def _by_template(verdicts: list[Verdict]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for verdict in verdicts:
        if verdict.template:
            counts[verdict.template] = counts.get(verdict.template, 0) + 1
    return counts


def _shorten(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[: limit - 1] + "…"


def run_generate(root: Path, ticket_id: str, out_dir: Path | None, to_stdout: bool) -> int:
    """Genera el módulo de un ticket y lo escribe en `<out>/<target_file>` (o por pantalla)."""
    tickets = iter_tickets(root)
    try:
        ticket = find_ticket(root, ticket_id)
    except KeyError:
        print(f"el ticket {ticket_id} no está en ningún fragmento de {FRAGMENT_DIR}", file=sys.stderr)
        return 2
    try:
        text = generate_module(ticket, tickets, root)
    except GenerationError as error:
        print(f"{ticket_id} no es generable: {error}", file=sys.stderr)
        return 1
    if to_stdout or out_dir is None:
        sys.stdout.write(text)
        return 0
    if not ticket.target_file:
        print(f"{ticket_id} no declara `target_file`", file=sys.stderr)
        return 1
    destination = out_dir / ticket.target_file
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    print(f"{ticket_id}: {destination} ({len(text.splitlines())} líneas)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generador determinista de módulos autonómicos de la Oleada 2."
    )
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este)")
    subparsers = parser.add_subparsers(dest="command", required=True)

    audit = subparsers.add_parser("audit", help="clasifica los tickets de todos los fragmentos")
    audit.add_argument("--ccaa", help="limita la auditoría a una comunidad")
    audit.add_argument("--json", action="store_true", help="salida JSON")

    generate = subparsers.add_parser("generate", help="genera el módulo de un ticket")
    generate.add_argument("ticket_id", help="identificador del ticket (`W2-AR-01`, …)")
    generate.add_argument(
        "--out", type=Path, help="directorio raíz donde escribir `<target_file>`"
    )
    generate.add_argument(
        "--stdout", action="store_true", help="escribe el módulo por la salida estándar"
    )

    args = parser.parse_args(argv)
    root = args.root
    if args.command == "audit":
        return run_audit(root, args.ccaa, args.json)
    return run_generate(root, args.ticket_id, args.out, args.stdout)


if __name__ == "__main__":
    raise SystemExit(main())
