#!/usr/bin/env python3
"""Registra tickets cruzados de la Oleada 2 en la fusión del backlog y en `docs/COVERAGE.md`.

Era el paso manual del Integrador tras cada fusión (`HANDOFF_2C.md` §4.10: «después de
`--auto-merge` siempre hay que integrar»). El historial de `main` dice exactamente qué hacía
(commits «integra W2-…», p. ej. `4a4ad0bb` y `753a9fa6`):

1. **`docs/WAVE2_BACKLOG.json`**: añade al final de `tickets` una copia **literal** del ticket del
   fragmento del Planner (`docs/wave2_backlog/<ccaa>.json`). Las 212 entradas registradas hasta la
   2B son idénticas a las de su fragmento; si un ticket ya registrado difiere de su fragmento
   (recongelado), se sustituye en su sitio.
2. **`docs/COVERAGE.md`**: la fila del ticket (la que creó `scripts/wire_wave2.py` en `pendiente`)
   pasa a `auditado`. Nunca escribe `validado_aeat` (eso es de la Wave Gate, `AGENTS.md` §3) y
   nunca rebaja una fila que ya lo esté.

Qué tickets se registran lo decide quien llama, nunca el script por su cuenta: Illes Balears y La
Rioja tienen código y cierres en `main` y **no** están registrados porque se registran al cerrar su
comunidad. Por eso hay dos formas de uso y ninguna «registra todo lo que tenga código»:

    python3 scripts/integrate_wave2.py W2-NA-03 [W2-NA-04 …]   # tickets recién fusionados
    python3 scripts/integrate_wave2.py --ccaa illes_balears      # cierre de comunidad: todos o ninguno
    python3 scripts/integrate_wave2.py W2-NA-03 --check          # no escribe; 1 si falta algo

Un ticket solo se registra si su módulo tiene código efectivo y los cierres JSON del Coder y del
Oracle valen (las mismas puertas de `check_repo.py`). Con `--ccaa`, si uno solo de los tickets de la
comunidad no las pasa, no se registra ninguno. Es idempotente: la segunda pasada no cambia nada.

**Los fragmentos estatales no se funden aquí.** `docs/wave4_backlog/`, `docs/wave5_backlog/` y
`docs/wave6_backlog/` son su propia fuente de verdad (`docs/WAVE2_BACKLOG.json` es la fusión de la
Oleada 2 y solo de la Oleada 2), así que un ticket de esas oleadas es un no-op explícito: se informa
y se sale con 0, sin tocar la fusión ni `docs/COVERAGE.md`.

Código de salida: 0 si todo quedó (o ya estaba) registrado; 1 si algún ticket no se puede registrar
o, con `--check`, si hay algo por registrar; 2 si los argumentos no son válidos.
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (hermano del script, no un paquete)
import check_repo  # noqa: E402  (hermano del script, no un paquete)
import orchestrate_wave2  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
AGGREGATED_BACKLOG = Path("docs") / "WAVE2_BACKLOG.json"
COVERAGE = Path("docs") / "COVERAGE.md"
REPORTS_DIR = Path("docs") / "ticket_reports"
ROLES = ("coder", "oracle")
REGISTERED_STATE = "auditado"
PROTECTED_STATES = ("validado_aeat",)
DEFAULT_NOTE = (
    "Fusión mantenida por el Integrador: solo tickets auditados (Coder + Oracle cruzados). Los "
    "fragmentos completos del Planner están en docs/wave2_backlog/."
)


@dataclass
class Integration:
    """Lo que hay que cambiar (o el motivo por el que no se puede)."""

    registered: list[str] = field(default_factory=list)
    replaced: list[str] = field(default_factory=list)
    coverage: list[str] = field(default_factory=list)
    already: list[str] = field(default_factory=list)
    # Tickets de fragmentos de oleada ≠ 2: no se funden en `docs/WAVE2_BACKLOG.json` (no-op).
    no_op: list[str] = field(default_factory=list)
    problems: list[str] = field(default_factory=list)

    @property
    def changes(self) -> bool:
        return bool(self.registered or self.replaced or self.coverage)


def fragment_tickets(root: Path) -> dict[str, tuple[dict, dict]]:
    """Ticket → (ticket, backlog) de los fragmentos de la Oleada 2."""
    found: dict[str, tuple[dict, dict]] = {}
    for backlog in orchestrate_wave2.load_wave2(root):
        if not is_wave2_fragment(backlog):
            continue
        for ticket in backlog.get("tickets") or []:
            if isinstance(ticket, dict) and ticket.get("id"):
                found.setdefault(str(ticket["id"]), (ticket, backlog))
    return found


def fragment_wave(backlog: dict) -> str:
    """Oleada del fragmento (`2`, `4`, `5`…), o `""` si el backlog no es un fragmento."""
    return backlog_fragments.wave_of_dir(Path(str(backlog.get("path", ""))))


def is_wave2_fragment(backlog: dict) -> bool:
    """Si el backlog es un fragmento de la Oleada 2 (y no la fusión ni un fragmento estatal)."""
    return fragment_wave(backlog) == "2"


def state_tickets(root: Path) -> dict[str, dict]:
    """Ticket → backlog de los fragmentos estatales (oleada ≠ 2), que no se funden en WAVE2.

    `docs/wave4_backlog/`, `docs/wave5_backlog/` y `docs/wave6_backlog/` son su propia fuente de
    verdad: registrarlos en `docs/WAVE2_BACKLOG.json` mezclaría dos oleadas en una fusión que
    `check_repo.py` y `check_boundaries.py` leen como Oleada 2. Por eso el registro es un no-op.
    """
    found: dict[str, dict] = {}
    for backlog in orchestrate_wave2.load_wave2(root):
        wave = fragment_wave(backlog)
        if not wave or wave == "2":
            continue
        for ticket in backlog.get("tickets") or []:
            if isinstance(ticket, dict) and ticket.get("id"):
                found.setdefault(str(ticket["id"]), backlog)
    return found


def readiness_problems(root: Path, ticket: dict) -> list[str]:
    """Por qué el ticket aún no se puede registrar (vacío si se puede)."""
    ticket_id = str(ticket.get("id"))
    problems: list[str] = []
    if not check_repo.implemented_target_files(root, ticket):
        problems.append(f"{ticket_id}: su módulo no tiene código efectivo (solo el esqueleto)")
    for role in ROLES:
        path = root / REPORTS_DIR / f"{ticket_id}__{role}.json"
        problem = check_repo.closure_problem(path, ticket_id, role)
        if problem is not None:
            problems.append(f"{ticket_id}: el cierre del {role} {path.name} {problem}")
    return problems


def coverage_state_pattern(ticket_id: str) -> re.Pattern[str]:
    """Fila `| <id> | … | `<estado>` |` de `docs/COVERAGE.md`."""
    return re.compile(
        r"^(?P<head>\|\s*" + re.escape(ticket_id) + r"\s*\|.*\|\s*`)(?P<state>[^`]+)(?P<tail>`\s*\|\s*)$",
        re.MULTILINE,
    )


def plan_integration(
    root: Path, ticket_ids: list[str], *, all_or_nothing: bool = False
) -> tuple[Integration, dict, str]:
    """Calcula los cambios sin escribir: (informe, fusión nueva, COVERAGE nuevo)."""
    report = Integration()
    fragments = fragment_tickets(root)
    aggregated_path = root / AGGREGATED_BACKLOG
    if aggregated_path.is_file():
        aggregated = json.loads(aggregated_path.read_text(encoding="utf-8"))
    else:
        aggregated = {"wave": 2, "note": DEFAULT_NOTE, "tickets": []}
    tickets = aggregated.setdefault("tickets", [])
    by_id = {str(t.get("id")): index for index, t in enumerate(tickets) if isinstance(t, dict)}
    coverage_path = root / COVERAGE
    coverage = coverage_path.read_text(encoding="utf-8") if coverage_path.is_file() else ""

    state = state_tickets(root)
    selected: list[dict] = []
    for ticket_id in ticket_ids:
        if ticket_id in state:
            # Fragmento estatal: su fuente de verdad es el fragmento, no esta fusión.
            report.no_op.append(ticket_id)
            continue
        if ticket_id not in fragments:
            report.problems.append(f"{ticket_id}: no está en ningún docs/wave2_backlog/*.json")
            continue
        ticket, _backlog = fragments[ticket_id]
        problems = readiness_problems(root, ticket)
        if not coverage_state_pattern(ticket_id).search(coverage):
            problems.append(
                f"{ticket_id}: {COVERAGE.as_posix()} no tiene su fila "
                "(ejecuta antes `scripts/wire_wave2.py <ccaa>`)"
            )
        if problems:
            report.problems.extend(problems)
            continue
        selected.append(ticket)
    if all_or_nothing and report.problems:
        return report, aggregated, coverage

    for ticket in selected:
        ticket_id = str(ticket["id"])
        entry = copy.deepcopy(ticket)
        changed = False
        if ticket_id not in by_id:
            tickets.append(entry)
            by_id[ticket_id] = len(tickets) - 1
            report.registered.append(ticket_id)
            changed = True
        elif tickets[by_id[ticket_id]] != entry:
            tickets[by_id[ticket_id]] = entry
            report.replaced.append(ticket_id)
            changed = True
        pattern = coverage_state_pattern(ticket_id)
        match = pattern.search(coverage)
        if match and match.group("state") not in (REGISTERED_STATE, *PROTECTED_STATES):
            coverage = (
                coverage[: match.start("state")] + REGISTERED_STATE + coverage[match.end("state") :]
            )
            report.coverage.append(ticket_id)
            changed = True
        if not changed:
            report.already.append(ticket_id)
    return report, aggregated, coverage


def write_integration(root: Path, aggregated: dict, coverage: str) -> None:
    """Escribe la fusión (mismo formato que el Integrador: indent 2, sin escapar) y COVERAGE."""
    (root / AGGREGATED_BACKLOG).write_text(
        json.dumps(aggregated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (root / COVERAGE).write_text(coverage, encoding="utf-8")


def ccaa_ticket_ids(root: Path, ccaa: str) -> list[str]:
    """Tickets del fragmento con ese nombre, en el orden del Planner.

    El nombre es el `ccaa` de la Oleada 2 (`galicia`) o el `identifier` de un fragmento estatal
    (`sociedades`); en el segundo caso el registro será un no-op, pero tiene que informarlo en vez
    de decir que el fragmento no existe.
    """
    ids = [
        ticket_id
        for ticket_id, (_ticket, backlog) in fragment_tickets(root).items()
        if backlog.get("ccaa") == ccaa
    ]
    if ids:
        return ids
    return [
        ticket_id
        for ticket_id, backlog in state_tickets(root).items()
        if backlog.get("ccaa") == ccaa
    ]


def integrate(
    root: Path, ticket_ids: list[str], *, ccaa: str = "", check: bool = False
) -> tuple[int, Integration]:
    """Punto de entrada reutilizable (lo llama el `merge_worker` de la cola 2C)."""
    all_or_nothing = bool(ccaa)
    ids = list(dict.fromkeys(ticket_ids + (ccaa_ticket_ids(root, ccaa) if ccaa else [])))
    report, aggregated, coverage = plan_integration(root, ids, all_or_nothing=all_or_nothing)
    if ccaa and not ids:
        report.problems.append(f"no hay fragmento con tickets para '{ccaa}'")
    if report.problems:
        return 1, report
    if check:
        return (1 if report.changes else 0), report
    if report.changes:
        write_integration(root, aggregated, coverage)
    return 0, report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("tickets", nargs="*", help="tickets recién fusionados (W2-…)")
    parser.add_argument("--ccaa", default="", help="cierre de comunidad: registra todos o ninguno")
    parser.add_argument("--check", action="store_true", help="no escribe; 1 si hay algo por registrar")
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo")
    args = parser.parse_args(argv)
    if not args.tickets and not args.ccaa:
        print("ERROR: indica los tickets o `--ccaa <slug>` (nunca se registra todo)", file=sys.stderr)
        return 2
    code, report = integrate(args.root, list(args.tickets), ccaa=args.ccaa, check=args.check)
    for problem in report.problems:
        print(f"ERROR: {problem}", file=sys.stderr)
    verb = "por registrar" if args.check else "registrados"
    if report.registered:
        print(f"{AGGREGATED_BACKLOG.as_posix()}: {verb}: {', '.join(report.registered)}")
    if report.replaced:
        print(f"{AGGREGATED_BACKLOG.as_posix()}: recongelados ({verb}): {', '.join(report.replaced)}")
    if report.coverage:
        print(f"{COVERAGE.as_posix()}: `{REGISTERED_STATE}` ({verb}): {', '.join(report.coverage)}")
    if report.no_op:
        print(
            f"{AGGREGATED_BACKLOG.as_posix()}: no-op: {', '.join(report.no_op)} son de un fragmento "
            "de oleada ≠ 2 (docs/wave4_backlog/, docs/wave5_backlog/ …), que es su propia fuente de "
            "verdad; no se funden en la Oleada 2"
        )
    if report.already and not report.problems:
        print(f"ya registrados: {', '.join(report.already)}")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
