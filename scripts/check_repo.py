#!/usr/bin/env python3
"""Comprobaciones estructurales deterministas de Quod (CI Layer 0).

Incluye las comprobaciones mecánicas de docs/PLAN.md §3.E punto 6: texto literal del BOE,
ausencia de redacción con efectos 2027, fronteras de los umbrales del backlog y aviso de
las condiciones `not`. Los ERROR bloquean; los WARNING solo informan.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_boundaries  # noqa: E402  (hermano del script, no un paquete)
import check_legal_text  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"

MODULE_RE = re.compile(r"^>\s*Module\s+([A-Za-z0-9_]+)\s*$", re.MULTILINE)
DECL_RE = re.compile(
    r"^\s*declaration\s+(scope|structure|enumeration)\s+([A-Za-z0-9_]+)\s*:",
    re.MULTILINE,
)
COMMIT_RE = re.compile(r"[0-9a-f]{40}")
SHA256_RE = re.compile(r"[0-9a-f]{64}")


def check_required_files(errors: list[str]) -> None:
    required = [
        "AGENTS.md",
        "CLAUDE.md",
        "clerk.toml",
        "docs/GLOSSARY.md",
        "docs/PLAN.md",
        "docs/COVERAGE.md",
        "sources/MANIFEST.json",
        "docs/CATALA_1X_SPEC.md",
        "docs/WAVE1_BACKLOG.json",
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


def check_sources_manifest(errors: list[str]) -> None:
    """Toda norma de sources/ debe estar fijada a un commit y a una huella, y existir en disco."""
    manifest = ROOT / "sources/MANIFEST.json"
    if not manifest.exists():
        return
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return

    norms = data.get("norms")
    if not isinstance(norms, list) or not norms:
        errors.append("sources/MANIFEST.json no declara ninguna norma en 'norms'")
        return

    for norm in norms:
        label = norm.get("id") or norm.get("local_path") or "<sin id>"
        if not COMMIT_RE.fullmatch(str(norm.get("commit") or "")):
            errors.append(f"{label}: 'commit' debe ser el SHA de 40 hex del commit fijado, no una rama")
        if not SHA256_RE.fullmatch(str(norm.get("sha256") or "")):
            errors.append(f"{label}: 'sha256' debe ser un SHA-256 de 64 hex")
        local = norm.get("local_path")
        if not local:
            errors.append(f"{label}: falta 'local_path'")
        elif not (ROOT / local).is_file():
            errors.append(f"{label}: falta el fichero fijado {local}")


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




def check_wave1_backlog(errors: list[str]) -> None:
    backlog_path = ROOT / "docs/WAVE1_BACKLOG.json"
    if not backlog_path.exists():
        errors.append("Falta docs/WAVE1_BACKLOG.json")
        return
    try:
        data = json.loads(backlog_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"docs/WAVE1_BACKLOG.json no es JSON valido: {exc}")
        return

    seen_files: set[str] = set()
    seen_modules: set[str] = set()
    for t in data.get("tickets", []):
        tid = t.get("id", "?")
        for key in ("target_file", "test_file"):
            f = t.get(key)
            if f in seen_files:
                errors.append(f"Colision de archivo en WAVE1_BACKLOG.json ({tid}): {f}")
            elif f:
                seen_files.add(f)
        mod = t.get("module_name")
        if mod in seen_modules:
            errors.append(f"Colision de modulo en WAVE1_BACKLOG.json ({tid}): {mod}")
        elif mod:
            seen_modules.add(mod)


def check_legal_and_boundaries(
    errors: list[str], warnings: list[str], *, literal_text: bool = True
) -> None:
    """Comprobaciones mecánicas del plan (§3.E.6): texto legal, redacción 2027 y fronteras."""
    legal_errors, legal_warnings = check_legal_text.run(ROOT, literal_text=literal_text)
    errors.extend(legal_errors)
    warnings.extend(legal_warnings)

    boundary_errors, boundary_warnings = check_boundaries.run(ROOT)
    errors.extend(boundary_errors)
    warnings.extend(boundary_warnings)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Comprobaciones deterministas de Quod.")
    parser.add_argument(
        "--skip-legal-text",
        action="store_true",
        help="omite la comparación párrafo a párrafo contra sources/ (es la comprobación lenta)",
    )
    args = parser.parse_args(argv)

    errors: list[str] = []
    warnings: list[str] = []
    check_required_files(errors)
    check_sources_manifest(errors)
    check_catala_modules_and_duplicates(errors)
    check_wave1_backlog(errors)
    check_legal_and_boundaries(errors, warnings, literal_text=not args.skip_legal_text)

    for warning in warnings:
        print(f"WARNING - {warning}")
    if errors:
        print("ERRORES DE VERIFICACIÓN EN QUOD:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(
        "check_repo.py OK: estructura, módulos y declaraciones sin duplicados ni huérfanos; "
        f"texto legal y fronteras en regla ({len(warnings)} avisos)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
