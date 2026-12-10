#!/usr/bin/env python3
"""Fronteras de los umbrales del backlog de Quod (docs/PLAN.md §3.E, punto 6).

Por cada ticket de ``docs/WAVE1_BACKLOG.json`` con umbrales en dinero (``$…``), comprueba
que su ``test_file`` contiene los tres puntos de frontera de AGENTS.md §3: ``u - 0.01``,
``u`` y ``u + 0.01``. Los importes se normalizan a céntimos, de modo que ``$12,450``,
``$12,450.00``, ``$12450`` y ``$12,450,00`` cuentan igual.

Todo lo que falte se informa como **WARNING**, no como error: el backlog declara umbrales
que no son fronteras legales (edades, porcentajes, importes de referencia) y la cobertura
exacta la decide el Test & Oracle al cerrar la oleada. ``$0`` se prueba en ``$0`` y
``$0.01``: el punto inferior sería un importe negativo, que no es una base liquidable.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MONEY_RE = re.compile(r"\$\s*(-?\d[\d.,]*)")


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


def tickets_with_money_thresholds(backlog: dict) -> list[tuple[dict, list[str]]]:
    selected: list[tuple[dict, list[str]]] = []
    for ticket in backlog.get("tickets", []):
        money = [t for t in ticket.get("boundary_thresholds") or [] if str(t).strip().startswith("$")]
        if money:
            selected.append((ticket, money))
    return selected


def check_boundaries(root: Path, errors: list[str], warnings: list[str], *, stats: dict | None = None) -> None:
    started = time.perf_counter()
    backlog_path = root / "docs" / "WAVE1_BACKLOG.json"
    if not backlog_path.exists():
        errors.append("Falta docs/WAVE1_BACKLOG.json: no hay umbrales de frontera que comprobar")
        return
    try:
        backlog = json.loads(backlog_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"docs/WAVE1_BACKLOG.json no es JSON válido: {exc}")
        return

    covered = 0
    for ticket, money in tickets_with_money_thresholds(backlog):
        ticket_id = ticket.get("id", "?")
        test_file = ticket.get("test_file")
        if not test_file:
            warnings.append(f"{ticket_id}: declara umbrales en dinero y no declara 'test_file'")
            continue
        amounts = test_file_amounts(root / test_file)
        if not (root / test_file).is_file():
            warnings.append(f"{ticket_id}: no existe el fichero de tests {test_file}")
            continue
        missing: list[str] = []
        for threshold in money:
            points = boundary_points(str(threshold))
            if not points:
                warnings.append(f"{ticket_id}: umbral '{threshold}' no se puede interpretar como importe en euros")
                continue
            for point in points:
                if point not in amounts:
                    missing.append(format_money(point))
        if missing:
            warnings.append(
                f"{ticket_id}: fronteras incompletas en {test_file}: falta "
                + ", ".join(dict.fromkeys(missing))
                + f" (umbrales del backlog: {', '.join(money)})"
            )
        else:
            covered += 1

    if stats is not None:
        stats["tickets_con_umbrales"] = len(tickets_with_money_thresholds(backlog))
        stats["tickets_fronteras_completas"] = covered
        stats["segundos_fronteras"] = time.perf_counter() - started


def run(root: Path = ROOT, *, stats: dict | None = None) -> tuple[list[str], list[str]]:
    """Devuelve (errores, avisos) de la comprobación de fronteras."""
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
        f"{stats.get('tickets_con_umbrales', 0)} tickets con las tres fronteras cubiertas "
        f"({stats.get('segundos_fronteras', 0.0):.2f}s)."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
