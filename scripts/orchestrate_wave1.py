#!/usr/bin/env python3
"""Orquestador de tickets de Oleada 1 para flotas de hasta 20 subagentes DeepSeek."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKLOG_PATH = ROOT / "docs" / "WAVE1_BACKLOG.json"


def load_backlog() -> dict:
    return json.loads(BACKLOG_PATH.read_text(encoding="utf-8"))


def cmd_list(args: argparse.Namespace) -> int:
    data = load_backlog()
    for t in data["tickets"]:
        if args.batch and t["batch"] != args.batch:
            continue
        deps = ",".join(t["depends_on"]) if t["depends_on"] else "-"
        print(f"{t['id']} | {t['batch']:7s} | deps:{deps:25s} | {str(t.get('module_name') or '-'):32s} | {t['title']}")
    return 0


def find_ticket(data: dict, ticket_id: str) -> dict | None:
    return next((t for t in data["tickets"] if t["id"] == ticket_id), None)


def allowed_paths(ticket: dict) -> list[str]:
    paths = [ticket.get("target_file"), ticket.get("test_file"), ticket.get("glossary_proposal_file")]
    paths += ticket.get("extra_files", [])
    return [p for p in paths if p]


def build_prompt(data: dict, ticket: dict) -> str:
    rules = "\n".join(f"- {r}" for r in data.get("contract_rules", []))
    notes = "\n".join(f"- {n}" for n in ticket.get("notes", [])) or "- (ninguna)"
    files = "\n".join(f"- `{p}`" for p in allowed_paths(ticket))
    scopes = "\n".join(f"- {s}" for s in ticket.get("scopes", [])) or "- (no aplica)"
    module = ticket.get("module_name")
    module_line = f"Módulo Catala `{module}` (el esqueleto ya existe y está registrado en `clerk.toml`; conserva su cabecera `> Module`)." if module else "Este ticket no crea módulo Catala."
    return f"""Proyecto Quod: formalización del IRPF español 2026 en Catala 1.3.2. Eres el Catala Coder del ticket {ticket['id']}: {ticket['title']}.

Lee ANTES de escribir nada, enteros: `AGENTS.md`, `docs/CATALA_1X_SPEC.md` (sintaxis comprobada contra el compilador instalado: síguela al pie de la letra; `$` para dinero, nunca `€`), `docs/GLOSSARY.md`, `src/core/fiscal_types.catala_en.md`, `docs/ADR/001-territorio-fiscal.md`, `sources/README.md` y, de `docs/WAVE1_BACKLOG.json`, tu ticket.

Textos legales: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (LIRPF) y `BOE-A-2007-6820.md` (RIRPF). Artículos del ticket: {', '.join(ticket['articles'])}.

{module_line}

Archivos que puedes crear o editar (cualquier otro cambio hace fallar `verify-scope` y la entrega se rechaza):
{files}

Scopes obligatorios:
{scopes}

Umbrales de frontera orientativos (los válidos son los del texto legal; cada umbral u lleva tests en 0, u-0.01, u y u+0.01): {', '.join(ticket.get('boundary_thresholds', [])) or '(no aplica)'}

Reglas del contrato:
{rules}

Notas del ticket:
{notes}

Reglas de cierre:
- Copia el texto del BOE literalmente desde `sources/` (cada párrafo legal debe existir byte a byte en el fichero fuente; compruébalo con un script antes de terminar). Prohibido resumir o parafrasear.
- `label`/`exception` para excepciones legales; prohibido `not cond_B` para silenciar conflictos.
- Nombres: los de `docs/GLOSSARY.md`; los nuevos, en inglés, propuestos en tu `docs/glossary_proposals/{ticket['id']}.md` (término BOE | identificador | artículo).
- Si hay ambigüedad legal real, no decidas en silencio: explícala en el informe y elige la opción más fiel al texto.
- Antes de terminar, todo en verde: `LD_LIBRARY_PATH= nix develop --command bash -c 'clerk typecheck && clerk test --backend ocaml && clerk test --backend python && clerk test --backend c && clerk build'`, `python3 scripts/check_repo.py` y `python3 scripts/orchestrate_wave1.py verify-scope {ticket['id']}`.
- Commits en español en la rama del worktree; sin push ni PR.

Informe final: scopes creados, cadena label/exception por artículo, umbrales probados (y si alguno del backlog no coincide con el texto), propuestas de glosario, salida resumida de los comandos y dudas abiertas."""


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

    allowed = allowed_paths(ticket)
    base = args.base
    out = subprocess.check_output(["git", "diff", "--name-only", f"{base}...HEAD"], text=True, cwd=ROOT)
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
    parser = argparse.ArgumentParser(description="Orquestador Oleada 1 de Quod")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="Lista los 20 tickets de Oleada 1")
    p_list.add_argument("--batch", help="Filtrar por batch (Batch-1, Batch-2, Batch-3)")
    p_list.set_defaults(func=cmd_list)

    p_prompt = sub.add_parser("prompt", help="Genera el prompt cerrado del ticket para el subagente")
    p_prompt.add_argument("ticket_id", help="Ej. W1-03")
    p_prompt.set_defaults(func=cmd_prompt)

    p_verify = sub.add_parser("verify-scope", help="Verifica que el worktree solo toco sus 2 archivos asignados")
    p_verify.add_argument("ticket_id", help="Ej. W1-03")
    p_verify.add_argument("--base", default="main", help="Rama o commit base del worktree (por defecto main)")
    p_verify.set_defaults(func=cmd_verify_scope)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
