#!/usr/bin/env python3
"""Comprobaciones estructurales deterministas de Quod (CI Layer 0)."""

from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"

MODULE_RE = re.compile(r"^>\s*Module\s+([A-Za-z0-9_]+)\s*$", re.MULTILINE)
DECL_RE = re.compile(
    r"^\s*declaration\s+(scope|structure|enumeration)\s+([A-Za-z0-9_]+)\s*:",
    re.MULTILINE,
)


def check_required_files(errors: list[str]) -> None:
    required = [
        "AGENTS.md",
        "CLAUDE.md",
        "clerk.toml",
        "docs/GLOSSARY.md",
        "docs/PLAN.md",
        "docs/COVERAGE.md",
        "sources/MANIFEST.json",
    ]
    for rel in required:
        if not (ROOT / rel).exists():
            errors.append(f"Falta archivo obligatorio: {rel}")

    claude_md = ROOT / "CLAUDE.md"
    if claude_md.exists() and not claude_md.is_symlink():
        errors.append("CLAUDE.md debe ser un enlace simbólico a AGENTS.md")

    manifest = ROOT / "sources/MANIFEST.json"
    if manifest.exists():
        try:
            json.loads(manifest.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"sources/MANIFEST.json no es JSON válido: {exc}")


def check_catala_modules_and_duplicates(errors: list[str]) -> None:
    clerk_data = tomllib.loads((ROOT / "clerk.toml").read_text(encoding="utf-8"))
    registered_modules: set[str] = set()
    test_dirs: list[Path] = []

    for target in clerk_data.get("target", []):
        registered_modules.update(target.get("modules", []))
        for tdir in target.get("tests", []):
            test_dirs.append((ROOT / tdir).resolve())

    declarations: dict[tuple[str, str], Path] = {}
    catala_files = sorted(SRC_DIR.rglob("*.catala_en.md"))
    if not catala_files:
        errors.append("No se encontró ningún archivo .catala_en.md en src/")
        return

    for path in catala_files:
        text = path.read_text(encoding="utf-8")
        resolved = path.resolve()
        is_test_file = any(tdir in resolved.parents for tdir in test_dirs)

        mod_match = MODULE_RE.search(text)
        if not is_test_file:
            if not mod_match:
                errors.append(f"Módulo sin cabecera `> Module ...`: {path.relative_to(ROOT)}")
            else:
                mod_name = mod_match.group(1)
                if mod_name not in registered_modules:
                    errors.append(
                        f"Módulo huérfano `{mod_name}` ({path.relative_to(ROOT)}): no está registrado en clerk.toml"
                    )

        for kind, name in DECL_RE.findall(text):
            key = (kind, name)
            if key in declarations:
                prev = declarations[key].relative_to(ROOT)
                curr = path.relative_to(ROOT)
                errors.append(f"Declaración duplicada `{kind} {name}` en {curr} (ya definida en {prev})")
            else:
                declarations[key] = path


def main() -> int:
    errors: list[str] = []
    check_required_files(errors)
    check_catala_modules_and_duplicates(errors)
    if errors:
        print("ERRORES DE VERIFICACIÓN EN QUOD:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("check_repo.py OK: estructura, módulos y declaraciones sin duplicados ni huérfanos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
