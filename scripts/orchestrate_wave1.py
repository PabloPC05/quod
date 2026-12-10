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
        print(f"{t['id']} | {t['batch']:7s} | deps:{deps:25s} | {t['module_name']:32s} | {t['title']}")
    return 0


def cmd_prompt(args: argparse.Namespace) -> int:
    data = load_backlog()
    ticket = next((t for t in data["tickets"] if t["id"] == args.ticket_id), None)
    if not ticket:
        print(f"Ticket no encontrado: {args.ticket_id}", file=sys.stderr)
        return 1

    wt_dir = f"../quod-wt-{ticket['id'].lower()}"
    branch = f"feat/{ticket['id'].lower()}-{ticket['module_name'].lower()}"
    print(f"# === COMANDO DE WORKTREE AISLADO ({ticket['id']}) ===")
    print(f"git worktree add -b {branch} {wt_dir} main\n")
    print(f"# === PROMPT PARA SUBAGENTE DEEPSEEK ({ticket['id']}) ===")
    print(f"""Implementa el ticket {ticket['id']}: {ticket['title']}.

Contexto obligatorio (lee estos archivos antes de escribir nada):
1. `AGENTS.md` y `docs/CATALA_1X_SPEC.md` (reglas de sintaxis Catala 1.x y prohibiciones).
2. `docs/GLOSSARY.md` y `src/core/fiscal_types.catala_en.md` (nombres y tipos canonicos).
3. Textos legales en `sources/lirpf_35_2006/2026/` para: {', '.join(ticket['articles'])}.

Archivos exclusivos que puedes crear/editar (PROHIBIDO tocar otros archivos):
- Modulo Catala (`> Module {ticket['module_name']}`): `{ticket['target_file']}`
- Tests nativos Catala: `{ticket['test_file']}`

Scopes obligatorios a declarar:
{chr(10).join('- ' + s for s in ticket['scopes'])}

Umbrales de frontera obligatorios en `#[test]` (probar 0, umbral - 0.01, umbral, umbral + 0.01):
{', '.join(ticket['boundary_thresholds'])}

Reglas de cierre:
- Copia el texto del BOE literalmente desde `sources/` sin resumir ni alterar una coma.
- Usa `label` y `exception` para excepciones legales; prohibido `not cond_B` para ocultar conflictos.
- Ejecuta `clerk typecheck && clerk test` antes de terminar. No modifiques `clerk.toml` ni `docs/COVERAGE.md`.""")
    return 0


def cmd_verify_scope(args: argparse.Namespace) -> int:
    data = load_backlog()
    ticket = next((t for t in data["tickets"] if t["id"] == args.ticket_id), None)
    if not ticket:
        print(f"Ticket no encontrado: {args.ticket_id}", file=sys.stderr)
        return 1

    allowed = {ticket["target_file"], ticket["test_file"]}
    out = subprocess.check_output(["git", "diff", "--name-only", "main...HEAD"], text=True)
    untracked = subprocess.check_output(["git", "ls-files", "--others", "--exclude-standard"], text=True)
    changed = {line.strip() for line in (out + "\n" + untracked).splitlines() if line.strip()}

    forbidden = sorted(changed - allowed)
    if forbidden:
        print(f"ERROR [{ticket['id']}]: el agente toco archivos fuera de su contrato:", file=sys.stderr)
        for f in forbidden:
            print(f"  - {f}", file=sys.stderr)
        return 1

    print(f"OK [{ticket['id']}]: cambios estrictamente acotados a {sorted(allowed)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Orquestador Oleada 1 de Quod")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="Lista los 20 tickets de Oleada 1")
    p_list.add_argument("--batch", help="Filtrar por batch (Batch-1, Batch-2, Batch-3)")
    p_list.set_defaults(func=cmd_list)

    p_prompt = sub.add_parser("prompt", help="Genera comando worktree y prompt cerrado para DeepSeek")
    p_prompt.add_argument("ticket_id", help="Ej. W1-03")
    p_prompt.set_defaults(func=cmd_prompt)

    p_verify = sub.add_parser("verify-scope", help="Verifica que el worktree solo toco sus 2 archivos asignados")
    p_verify.add_argument("ticket_id", help="Ej. W1-03")
    p_verify.set_defaults(func=cmd_verify_scope)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
