#!/usr/bin/env python3
"""Fronteras de los umbrales y clases de entrada obligatorias de los backlogs de Quod.

Recorre todo lo que declara tickets —las fusiones de oleada ``docs/WAVE*_BACKLOG.json``, los
fragmentos del Planner de todas las oleadas (``docs/wave2_backlog/``, ``docs/wave4_backlog/``,
``docs/wave5_backlog/``, ``docs/wave6_backlog/``) y ``docs/bloque0_backlog.json``, todo por
``backlog_fragments.py``, que es la única fuente de verdad sobre dónde están— y, por cada ticket,
comprueba dos cosas independientes. Un ticket que vive a la vez en su fragmento y en la fusión se
diagnostica una sola vez (índice por ``id``).

**1. Fronteras de los umbrales en dinero** (``AGENTS.md`` §3). Por cada ticket
con umbrales en dinero (``$…``), comprueba que sus ficheros de tests contienen los tres puntos
de frontera de ``AGENTS.md`` §3: ``u - 0.01``, ``u`` y ``u + 0.01``. Los importes se normalizan
a céntimos, de modo que ``$12,450``, ``$12,450.00``, ``$12450`` y ``$12,450,00`` cuentan igual.
Todo lo que falte se informa como **WARNING**: el backlog declara umbrales que no son fronteras
legales (edades, porcentajes, importes de referencia) y la cobertura exacta la decide el
Test & Oracle al cerrar la oleada. ``$0`` se prueba en ``$0`` y ``$0.01``: el punto inferior
sería un importe negativo, que no es una base liquidable.

**2. Clases de entrada obligatorias** (``AGENTS.md`` §5). Un ticket puede
declarar ``edge_classes`` con las clases cerradas de esta lista; cualquier otro nombre es un
**ERROR** (la lista es cerrada, para que el Planner de la Oleada 2 no invente categorías):

- ``negative_money``: al menos un importe negativo literal (``-$1,234.56``).
- ``zero_divisor``: al menos una ``definition <campo> equals`` con valor cero (``$0``, ``0`` o
  ``0.0``) sobre un campo cuyo nombre contiene una base, un divisor, un denominador, los
  cotitulares o alguno de los divisores habituales de la Oleada 2 (``…base``, ``…divisor``,
  ``…denominator``, ``…cotitular…``, ``…sharing…``, ``…month…``, ``…day…``, ``…period…``,
  ``…member…``, ``…share…``), que es el denominador que hay que blindar antes de dividir. Un
  ticket puede añadir sus propios divisores con ``zero_divisor_fields`` (lista de palabras que
  se suman a las de por defecto, p. ej. ``["installment", "dependant"]``): la lista por defecto
  no puede crecer sin límite y el Planner conoce los nombres reales de su módulo.
- ``empty_and_singleton_list``: al menos una lista vacía (``[]``) **y** al menos una lista de
  un solo elemento (``[$1,000.00]``, sin ``;``): los dos extremos del recorrido de una lista.
- ``boundary_dates``: al menos una fecha literal que sea fin de mes (``|2026-12-31|``,
  ``|2026-06-30|``, ``|2026-01-31|``) o el 29 de febrero de un año bisiesto (``|2024-02-29|``),
  que es donde se rompen los cómputos de plazos (ADR 003, divergencia D-2).

Una falta de ``edge_classes`` es **ERROR** si el ticket declara ``edge_classes_strict: true``
(estándar de la Oleada 2) y **WARNING** en caso contrario, para que un backlog en construcción
pueda adoptar la regla sin bloquear la tanda. Un ticket sin ``edge_classes`` no se comprueba, y
si no aparece ningún fichero de tickets la comprobación es un **ERROR**: sin backlog no hay nada
que verificar.

**Tickets que van por delante del código.** Un ticket cuyo ``target_file`` todavía no existe o es
un esqueleto sin código Catala no se comprueba: no puede llevar umbrales ni clases en unos tests
que aún no existen. Se resume en un solo aviso por fragmento, con sus tickets, y el día que el
módulo se implementa vuelve a exigirse. Eso es lo que permite leer los fragmentos del Planner de
las oleadas 4, 5 y 6 —y los esqueletos que el cableado deja en la 2— sin bloquear la CI por un
backlog que va por delante del código (``ADR 013``).

**Ficheros de tests:** ``test_file`` (una ruta) se mantiene por compatibilidad con
``docs/WAVE1_BACKLOG.json`` y ``test_files`` (lista) permite separar los tests del Coder y los
del Oracle. Si un ticket declara las dos claves, se comprueban todos los ficheros declarados: los
umbrales en dinero se dan por cubiertos si el conjunto de importes de todos los ficheros cubre
los tres puntos, y las clases de entrada se buscan en cualquiera de ellos.

Las evidencias se buscan dentro de los bloques ```` ```catala ```` de cada fichero (si el
fichero no tiene ninguno, en todo su texto), para que un enlace Markdown ``[texto](url)`` en la
prosa no cuente como lista de un elemento.
"""

from __future__ import annotations

import argparse
import calendar
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (hermano del script, no un paquete)

ROOT = Path(__file__).resolve().parents[1]

BACKLOG_GLOB = "WAVE*_BACKLOG.json"

MONEY_RE = re.compile(r"\$\s*(-?\d[\d.,]*)")

CATALA_FENCE_RE = re.compile(r"^```catala[ \t]*$(.*?)^```[ \t]*$", re.MULTILINE | re.DOTALL)

NEGATIVE_MONEY_RE = re.compile(r"(?:-[ \t]*\$[ \t]*\d|\(\$[ \t]*0(?:\.00)?[ \t]*-[ \t]*\$[ \t]*\d)")

ZERO_LITERAL = r"(?:\$\s*0(?:[.,]0{1,2})?|0(?:[.,]0+)?)"

ZERO_DIVISOR_RE = re.compile(
    r"^[ \t]*definition[ \t]+([A-Za-z_][\w.]*)[ \t]+equals[ \t]+" + ZERO_LITERAL + r"(?![\d.,])",
    re.MULTILINE,
)
# El divisor también puede ser un campo de una estructura dentro de una lista
# (`-- taxpayers_sharing_minimum: 0`), como en los mínimos por persona de la Oleada 2.
ZERO_DIVISOR_FIELD_RE = re.compile(
    r"--[ \t]*([A-Za-z_]\w*)[ \t]*:[ \t]*" + ZERO_LITERAL + r"(?![\d.,])"
)
# Palabras que identifican un denominador que hay que blindar antes de dividir. Se buscan como
# subcadena del nombre del campo en minúsculas, así que la forma singular cubre también el plural
# (`month` -> `months`, `day` -> `days`, `member` -> `members`).
ZERO_DIVISOR_FIELDS = (
    "base",
    "divisor",
    "denominator",
    "cotitular",
    "sharing",
    "month",
    "day",
    "period",
    "member",
    "share",
)

# Clave del backlog con la que un ticket añade divisores a los de por defecto.
ZERO_DIVISOR_FIELDS_KEY = "zero_divisor_fields"

EMPTY_LIST_RE = re.compile(r"\[\s*\]")
SINGLETON_LIST_RE = re.compile(r"(?<!#)\[(?!\s*\])([^\[\];]*)\]")

DATE_RE = re.compile(r"\|(\d{4})-(\d{2})-(\d{2})\||Date\.of_year_month_day of \((\d{4}),\s*(\d{1,2}),\s*(\d{1,2})\)")

EDGE_CLASSES = (
    "negative_money",
    "zero_divisor",
    "empty_and_singleton_list",
    "boundary_dates",
)

EDGE_CLASS_HINTS = {
    "negative_money": "un importe negativo -$…",
    "zero_divisor": (
        "una definition de base/divisor/meses/días/período/miembros/cotitulares a $0, 0 o 0.0 "
        "(los divisores propios del ticket, en 'zero_divisor_fields')"
    ),
    "empty_and_singleton_list": "una lista [] y otra de un solo elemento [ … ] sin ;",
    "boundary_dates": "una fecha de fin de mes o un 29 de febrero bisiesto",
}


def parse_money(token: str) -> int | None:
    """`$12,450.00` -> 1245000 céntimos. Acepta la coma decimal del BOE."""
    text = MONEY_RE.fullmatch(token.strip())
    if text is None:
        return None
    number = text.group(1).strip()
    negative = number.startswith("-")
    number = number.lstrip("-")
    if not number or not re.fullmatch(r"\d[\d.,]*", number):
        return None
    decimal_separator = "." if re.search(r"\.\d{1,2}$", number) else ("," if re.search(r",\d{1,2}$", number) else "")
    if decimal_separator:
        whole, fraction = number.rsplit(decimal_separator, 1)
        whole = re.sub(r"[.,]", "", whole)
        fraction = (fraction + "00")[:2]
    else:
        whole, fraction = re.sub(r"[.,]", "", number), "00"
    if not whole.isdigit() or not fraction.isdigit():
        return None
    cents = int(whole) * 100 + int(fraction)
    return -cents if negative else cents


def format_money(cents: int) -> str:
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}${cents // 100:,}.{cents % 100:02d}"


def boundary_points(threshold: str) -> list[int]:
    """Los tres puntos de frontera de un umbral en dinero (el inferior, si no es negativo)."""
    cents = parse_money(threshold)
    if cents is None:
        return []
    points = [cents - 1, cents, cents + 1]
    return [point for point in points if point >= 0]


def test_file_amounts(path: Path) -> set[int]:
    if not path.is_file():
        return set()
    amounts: set[int] = set()
    for match in MONEY_RE.finditer(path.read_text(encoding="utf-8")):
        cents = parse_money(match.group(0))
        if cents is not None:
            amounts.add(cents)
    return amounts


def backlog_paths(root: Path) -> list[Path]:
    """Todo fichero que declara tickets: fusiones, fragmentos de todas las oleadas y bloque 0.

    Sin `backlog_fragments` los fragmentos de las oleadas 4, 5 y 6 y el bloque 0 quedaban sin
    comprobar: declaraban umbrales y clases de entrada y nadie los miraba (`ADR 013`).
    """
    return backlog_fragments.ticket_source_paths(root)


def module_has_code(text: str) -> bool:
    """El módulo tiene un bloque ```` ```catala ```` con código efectivo.

    Es la misma regla que la puerta de cierres de `check_repo.has_effective_catala`: la
    `catala-metadata` congelada no es código y el esqueleto que escribe el cableado no
    implementa nada. Se repite aquí, en seis líneas, para no invertir el orden de los módulos
    (`check_repo` importa este, no al revés).
    """
    for block in CATALA_FENCE_RE.findall(text):
        for line in block.splitlines():
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                return True
    return False


def pending_backlog(root: Path, ticket: dict) -> bool:
    """El ticket todavía no tiene módulo implementado: el backlog va por delante del código.

    Un ticket sin implementar no puede llevar sus umbrales ni sus clases de entrada en unos tests
    que todavía no existen, así que no se comprueba: se resume en un aviso por fragmento y vuelve
    a exigirse el día que el módulo se implementa. Un ticket sin `target_file` de módulo —los
    backlogs de fase, los que solo tocan `sources/`— se sigue exigiendo como antes.
    """
    target = ticket.get("target_file")
    if not isinstance(target, str) or not target.strip().startswith("src/"):
        return False
    path = root / target.strip()
    if not path.is_file():
        return True
    return not module_has_code(path.read_text(encoding="utf-8"))


def money_thresholds(ticket: dict) -> list[str]:
    return [str(t) for t in ticket.get("boundary_thresholds") or [] if str(t).strip().startswith("$")]


def ticket_test_files(ticket: dict) -> list[str]:
    """Rutas de los tests del ticket: `test_file` y/o `test_files`, sin repetir."""
    declared: list[str] = []
    single = ticket.get("test_file")
    if isinstance(single, str) and single.strip():
        declared.append(single.strip())
    many = ticket.get("test_files") or []
    if isinstance(many, str):
        many = [many]
    if isinstance(many, list):
        declared.extend(entry.strip() for entry in many if isinstance(entry, str) and entry.strip())
    return list(dict.fromkeys(declared))


def catala_code(text: str) -> str:
    """Solo los bloques ```catala del fichero; si no hay ninguno, todo el texto."""
    blocks = CATALA_FENCE_RE.findall(text)
    return "\n".join(blocks) if blocks else text


def edge_classes_of(ticket: dict, where: str, errors: list[str]) -> list[str]:
    """Normaliza `edge_classes`; un nombre fuera de la lista cerrada es un ERROR."""
    raw = ticket.get("edge_classes")
    if raw is None:
        return []
    if isinstance(raw, str):
        raw = [raw]
    if not isinstance(raw, list):
        errors.append(f"{where}: 'edge_classes' debe ser una lista de clases, no {type(raw).__name__}")
        return []
    names: list[str] = []
    for entry in raw:
        name = str(entry).strip()
        if not name:
            continue
        if name not in EDGE_CLASSES:
            errors.append(
                f"{where}: clase de entrada desconocida '{name}' "
                f"(clases cerradas: {', '.join(EDGE_CLASSES)})"
            )
            continue
        if name not in names:
            names.append(name)
    return names


def zero_divisor_fields_of(ticket: dict) -> tuple[str, ...]:
    """Divisores del ticket: los de por defecto más los que añada `zero_divisor_fields`."""
    extra = ticket.get(ZERO_DIVISOR_FIELDS_KEY) or []
    if isinstance(extra, str):
        extra = [extra]
    if not isinstance(extra, list):
        return ZERO_DIVISOR_FIELDS
    added = [str(item).strip().lower() for item in extra]
    return tuple(dict.fromkeys(ZERO_DIVISOR_FIELDS + tuple(item for item in added if item)))


def has_zero_divisor(code: str, fields: tuple[str, ...] = ZERO_DIVISOR_FIELDS) -> bool:
    for regex in (ZERO_DIVISOR_RE, ZERO_DIVISOR_FIELD_RE):
        for match in regex.finditer(code):
            field = match.group(1).rsplit(".", 1)[-1].lower()
            if any(keyword in field for keyword in fields):
                return True
    return False


def has_empty_and_singleton_list(code: str) -> bool:
    return EMPTY_LIST_RE.search(code) is not None and SINGLETON_LIST_RE.search(code) is not None


def has_boundary_date(code: str) -> bool:
    """Una fecha literal que sea fin de mes (incluye el 29 de febrero bisiesto)."""
    for match in DATE_RE.finditer(code):
        values = match.groups()
        year, month, day = (int(group) for group in (values[:3] if values[0] else values[3:]))
        if not 1 <= month <= 12:
            continue
        if day == calendar.monthrange(year, month)[1]:
            return True
    return False


def edge_class_present(
    edge_class: str,
    code: str,
    *,
    zero_divisor_fields: tuple[str, ...] = ZERO_DIVISOR_FIELDS,
) -> bool:
    if edge_class == "negative_money":
        return NEGATIVE_MONEY_RE.search(code) is not None
    if edge_class == "zero_divisor":
        return has_zero_divisor(code, zero_divisor_fields)
    if edge_class == "empty_and_singleton_list":
        return has_empty_and_singleton_list(code)
    if edge_class == "boundary_dates":
        return has_boundary_date(code)
    return False


def existing_test_files(root: Path, files: list[str]) -> tuple[list[str], list[str]]:
    existing = [name for name in files if (root / name).is_file()]
    missing = [name for name in files if name not in existing]
    return existing, missing


def check_money_boundaries(
    ticket: dict, where: str, root: Path, warnings: list[str]
) -> bool:
    """Comprueba los tres puntos de cada umbral en dinero. Devuelve si están todos."""
    money = money_thresholds(ticket)
    if not money:
        return False
    files = ticket_test_files(ticket)
    if not files:
        warnings.append(f"{where}: declara umbrales en dinero y no declara 'test_file' ni 'test_files'")
        return False
    existing, missing_files = existing_test_files(root, files)
    for name in missing_files:
        warnings.append(f"{where}: no existe el fichero de tests {name}")
    if not existing:
        return False
    amounts: set[int] = set()
    for name in existing:
        amounts |= test_file_amounts(root / name)
    missing: list[str] = []
    for threshold in money:
        points = boundary_points(threshold)
        if not points:
            warnings.append(f"{where}: umbral '{threshold}' no se puede interpretar como importe en euros")
            continue
        for point in points:
            if point not in amounts:
                missing.append(format_money(point))
    if missing:
        warnings.append(
            f"{where}: fronteras incompletas en {', '.join(existing)}: falta "
            + ", ".join(dict.fromkeys(missing))
            + f" (umbrales del backlog: {', '.join(money)})"
        )
        return False
    return True


def check_edge_classes(
    ticket: dict, where: str, root: Path, errors: list[str], warnings: list[str]
) -> bool:
    """Comprueba las `edge_classes` declaradas. Devuelve si están todas cubiertas."""
    edges = edge_classes_of(ticket, where, errors)
    if not edges:
        return False
    report = errors if ticket.get("edge_classes_strict", False) else warnings
    files = ticket_test_files(ticket)
    if not files:
        report.append(
            f"{where}: declara 'edge_classes' ({', '.join(edges)}) y no declara "
            "'test_file' ni 'test_files'"
        )
        return False
    existing, missing_files = existing_test_files(root, files)
    for name in missing_files:
        report.append(f"{where}: no existe el fichero de tests {name}")
    if not existing:
        return False
    code = "\n".join(catala_code((root / name).read_text(encoding="utf-8")) for name in existing)
    fields = zero_divisor_fields_of(ticket)
    absent = [
        edge_class
        for edge_class in edges
        if not edge_class_present(edge_class, code, zero_divisor_fields=fields)
    ]
    if absent:
        report.append(
            f"{where}: sin evidencia de las clases de entrada "
            + ", ".join(f"{edge_class} ({EDGE_CLASS_HINTS[edge_class]})" for edge_class in absent)
            + f" en {', '.join(existing)}"
        )
        return False
    return True


def check_backlog(
    root: Path,
    path: Path,
    errors: list[str],
    warnings: list[str],
    stats: dict,
    seen: set[str],
) -> None:
    """Comprueba los tickets de un fichero; `seen` evita diagnosticar dos veces el mismo ticket.

    Un ticket vive a la vez en su fragmento del Planner y en la fusión de su oleada: sin el
    índice por `id`, cada hueco saldría dos veces.
    """
    rel = path.relative_to(root).as_posix()
    try:
        backlog = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{rel} no es JSON válido: {exc}")
        return
    if not isinstance(backlog, dict) or not isinstance(backlog.get("tickets"), list):
        errors.append(f"{rel} no declara la lista 'tickets'")
        return

    pending: list[str] = []
    for ticket in backlog["tickets"]:
        if not isinstance(ticket, dict):
            errors.append(f"{rel}: entrada de 'tickets' que no es un objeto JSON")
            continue
        ticket_id = str(ticket.get("id") or "")
        if ticket_id and ticket_id in seen:
            continue
        if ticket_id:
            seen.add(ticket_id)
        if pending_backlog(root, ticket):
            # Sin módulo no hay tests donde buscar la evidencia: el hueco lo informa
            # `check_repo.check_backlogs` (el fichero de tests declarado aún no existe) y aquí se
            # resume para que se vea que el fragmento se ha leído.
            pending.append(ticket_id or "?")
            stats["tickets_sin_modulo"] += 1
            continue
        where = f"{rel}:{ticket.get('id', '?')}"
        if money_thresholds(ticket):
            stats["tickets_con_umbrales"] += 1
            if check_money_boundaries(ticket, where, root, warnings):
                stats["tickets_fronteras_completas"] += 1
        if ticket.get("edge_classes"):
            stats["tickets_con_edge_classes"] += 1
            if check_edge_classes(ticket, where, root, errors, warnings):
                stats["tickets_edge_classes_completas"] += 1
    if pending:
        warnings.append(
            f"{rel}: {len(pending)} ticket(s) sin módulo implementado en src/, así que sus "
            f"umbrales y clases de entrada todavía no se pueden exigir (el backlog va por delante "
            f"del código): {', '.join(pending)}"
        )


def check_boundaries(root: Path, errors: list[str], warnings: list[str], *, stats: dict | None = None) -> None:
    started = time.perf_counter()
    counters = {
        "backlogs": 0,
        "tickets_sin_modulo": 0,
        "tickets_con_umbrales": 0,
        "tickets_fronteras_completas": 0,
        "tickets_con_edge_classes": 0,
        "tickets_edge_classes_completas": 0,
    }

    paths = backlog_paths(root)
    if not paths:
        errors.append(
            f"No hay ningún backlog docs/{BACKLOG_GLOB} en docs/ "
            "(falta al menos docs/WAVE1_BACKLOG.json): no hay umbrales de frontera que comprobar"
        )
        if stats is not None:
            stats.update(counters)
            stats["segundos_fronteras"] = time.perf_counter() - started
        return

    counters["backlogs"] = len(paths)
    seen: set[str] = set()
    for path in paths:
        check_backlog(root, path, errors, warnings, counters, seen)

    if stats is not None:
        stats.update(counters)
        stats["segundos_fronteras"] = time.perf_counter() - started


def run(root: Path = ROOT, *, stats: dict | None = None) -> tuple[list[str], list[str]]:
    """Devuelve (errores, avisos) de la comprobación de fronteras y clases de entrada."""
    errors: list[str] = []
    warnings: list[str] = []
    check_boundaries(root, errors, warnings, stats=stats)
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
    args = parser.parse_args(argv)

    stats: dict = {}
    errors, warnings = run(args.root, stats=stats)
    for warning in warnings:
        print(f"WARNING - {warning}")
    for error in errors:
        print(f"ERROR - {error}", file=sys.stderr)
    print(
        f"check_boundaries.py {('ERRORES' if errors else 'OK')}: "
        f"{stats.get('tickets_fronteras_completas', 0)}/"
        f"{stats.get('tickets_con_umbrales', 0)} tickets con las tres fronteras cubiertas, "
        f"{stats.get('tickets_edge_classes_completas', 0)}/"
        f"{stats.get('tickets_con_edge_classes', 0)} tickets con sus clases de entrada cubiertas, "
        f"{stats.get('tickets_sin_modulo', 0)} sin módulo todavía, "
        f"en {stats.get('backlogs', 0)} fichero(s) de tickets "
        f"({stats.get('segundos_fronteras', 0.0):.2f}s)."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
