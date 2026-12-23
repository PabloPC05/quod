#!/usr/bin/env python3
"""Orquestador de tickets de la Fase III (infraestructura y tooling previo a Oleada 2)."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKLOG_PATH = ROOT / "docs" / "PHASE3_BACKLOG.json"


def load_backlog() -> dict:
    return json.loads(BACKLOG_PATH.read_text(encoding="utf-8"))


def find_ticket(data: dict, ticket_id: str) -> dict | None:
    return next((t for t in data["tickets"] if t["id"] == ticket_id), None)


def check_batch_disjoint(data: dict) -> list[str]:
    errors: list[str] = []
    by_batch: dict[str, list[tuple[str, str]]] = {}
    for t in data.get("tickets", []):
        batch = t["batch"]
        seen = by_batch.setdefault(batch, [])
        for path in t.get("allowed_files", []):
            for prev_id, prev_path in seen:
                if prev_id != t["id"] and (
                    path == prev_path
                    or (prev_path.endswith("/") and path.startswith(prev_path))
                    or (path.endswith("/") and prev_path.startswith(path))
                ):
                    errors.append(f"Colisión en {batch}: {t['id']} ({path}) vs {prev_id} ({prev_path})")
            seen.append((t["id"], path))
    return errors


def cmd_list(args: argparse.Namespace) -> int:
    data = load_backlog()
    errs = check_batch_disjoint(data)
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    for t in data["tickets"]:
        if args.batch and t["batch"] != args.batch:
            continue
        deps = ",".join(t["depends_on"]) if t["depends_on"] else "-"
        items = ",".join(t.get("plan_items", []))
        print(f"{t['id']} | {t['batch']:4s} | items:{items:18s} | deps:{deps:23s} | {t['title']}")
    return 0


def build_prompt(data: dict, ticket: dict) -> str:
    rules = "\n".join(f"- {r}" for r in data.get("contract_rules", []))
    files = "\n".join(f"- `{p}`" for p in ticket.get("allowed_files", []))
    deliverables = "\n".join(f"- {d}" for d in ticket.get("deliverables", []))
    checks = "\n".join(f"- `{c}`" for c in ticket.get("acceptance_checks", []))
    notes = "\n".join(f"- {n}" for n in ticket.get("notes", [])) or "- (ninguna)"
    decisions = "\n".join(f"- **{k}:** {v}" for k, v in data.get("decisions", {}).items())
    return f"""Proyecto Quod: Fase III (preparación de infraestructura y pipeline para Oleada 2).
Eres el agente asignado al ticket {ticket['id']} ({ticket['batch']}, puntos {', '.join(ticket.get('plan_items', []))}): {ticket['title']}.

Lee ANTES de escribir nada: `AGENTS.md`, `docs/PLAN.md` (histórico de oleadas), `docs/ADR/003-convenciones-de-modelado.md` y tu entrada en `docs/PHASE3_BACKLOG.json`.

Decisiones cerradas de Pablo:
{decisions}

Archivos exclusivos que puedes crear o editar (cualquier otro cambio hace fallar `verify-scope` y la entrega se rechaza):
{files}

Entregables obligatorios:
{deliverables}

Reglas del contrato:
{rules}

Notas del ticket:
{notes}

Comprobaciones obligatorias antes de terminar (todo en verde):
{checks}

Cierre:
- Commits en español en la rama de tu worktree; sin push ni PR.
- Informe final breve: cambios por archivo, salida resumida de cada comprobación, tiempos medidos si aplica y cualquier deuda o aviso para `F3-05`."""


def cmd_prompt(args: argparse.Namespace) -> int:
    data = load_backlog()
    ticket = find_ticket(data, args.ticket_id)
    if not ticket:
        print(f"Ticket no encontrado: {args.ticket_id}", file=sys.stderr)
        return 1
    print(build_prompt(data, ticket))
    return 0


def cmd_verify_scope(args: argparse.Namespace) -> int:
    data = load_backlog()
    ticket = find_ticket(data, args.ticket_id)
    if not ticket:
        print(f"Ticket no encontrado: {args.ticket_id}", file=sys.stderr)
        return 1

    allowed = ticket.get("allowed_files", [])
    out = subprocess.check_output(["git", "diff", "--name-only", f"{args.base}...HEAD"], text=True, cwd=ROOT)
    dirty = subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=all"], text=True, cwd=ROOT)
    changed = {line.strip() for line in out.splitlines() if line.strip()}
    changed |= {line[3:].strip() for line in dirty.splitlines() if line.strip()}

    def is_allowed(path: str) -> bool:
        return any(path == a or (a.endswith("/") and path.startswith(a)) for a in allowed)

    forbidden = sorted(p for p in changed if not is_allowed(p))
    if forbidden:
        print(f"ERROR [{ticket['id']}]: el agente tocó archivos fuera de su contrato:", file=sys.stderr)
        for f in forbidden:
            print(f"  - {f}", file=sys.stderr)
        return 1

    print(f"OK [{ticket['id']}]: cambios acotados a {allowed}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Orquestador Fase III de Quod")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="Lista los tickets de Fase III y verifica ausencia de colisiones")
    p_list.add_argument("--batch", help="Filtrar por tanda (F3-A, F3-B)")
    p_list.set_defaults(func=cmd_list)

    p_prompt = sub.add_parser("prompt", help="Genera el prompt cerrado de un ticket de Fase III")
    p_prompt.add_argument("ticket_id", help="Ej. F3-01")
    p_prompt.set_defaults(func=cmd_prompt)

    p_verify = sub.add_parser("verify-scope", help="Verifica que el worktree solo tocó sus archivos asignados")
    p_verify.add_argument("ticket_id", help="Ej. F3-01")
    p_verify.add_argument("--base", default="main", help="Rama o commit base (por defecto main)")
    p_verify.set_defaults(func=cmd_verify_scope)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
