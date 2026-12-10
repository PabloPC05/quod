#!/usr/bin/env python3
"""Comprobaciones estructurales deterministas de Quod (CI Layer 0).

Incluye las comprobaciones mecánicas de docs/PLAN.md §3.E punto 6: texto literal del BOE,
ausencia de redacción con efectos 2027, fronteras de los umbrales del backlog y aviso de
las condiciones `not`. Los ERROR bloquean; los WARNING solo informan.

Desde `F3-05` también engancha aquí, para que la CI (que solo ejecuta este script) no pueda
olvidarse de ellas:

- `generate_symbol_index.py --check`: `docs/SYMBOLS_INDEX.md` está al día.
- `collect_reports.py --strict`: los cierres de `docs/ticket_reports/` validan y ninguno deja
  una duda que exija ADR, una duda de gravedad alta o una comprobación en rojo.

Los backlogs se leen todos (`docs/WAVE*_BACKLOG.json`): la Oleada 1 y la Oleada 2 tienen el
mismo contrato de forma. Cada ticket declara sus ficheros de tests con `test_file` (una ruta),
`test_files` (lista) o el par de la Oleada 2 `test_file` + `oracle_test_file`, y ninguno de
ellos puede repetirse entre tickets ni confundirse con el del Oracle.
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
import collect_reports  # noqa: E402
import generate_symbol_index  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"
BACKLOG_GLOB = "WAVE*_BACKLOG.json"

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
        "docs/SYMBOLS_INDEX.md",
        "docs/ticket_reports/schema.json",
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




def declared_test_files(ticket: dict) -> list[str]:
    """Ficheros de tests de un ticket: `test_file`, `oracle_test_file` y `test_files`."""
    declared: list[str] = []
    for key in ("test_file", "oracle_test_file"):
        value = ticket.get(key)
        if isinstance(value, str) and value.strip():
            declared.append(value.strip())
    many = ticket.get("test_files") or []
    if isinstance(many, str):
        many = [many]
    if isinstance(many, list):
        declared.extend(entry.strip() for entry in many if isinstance(entry, str) and entry.strip())
    return list(dict.fromkeys(declared))


def declared_target_files(ticket: dict) -> list[str]:
    """Ficheros que el ticket crea o edita, además de sus tests: `target_file` y `target_files`."""
    declared: list[str] = []
    single = ticket.get("target_file")
    if isinstance(single, str) and single.strip():
        declared.append(single.strip())
    many = ticket.get("target_files") or []
    if isinstance(many, str):
        many = [many]
    if isinstance(many, list):
        declared.extend(entry.strip() for entry in many if isinstance(entry, str) and entry.strip())
    return list(dict.fromkeys(declared))


def check_backlogs(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Forma de todos los `docs/WAVE*_BACKLOG.json`: sin colisiones y con sus tests declarados."""
    paths = sorted(path for path in (root / "docs").glob(BACKLOG_GLOB) if path.is_file())
    if not paths:
        errors.append(
            f"Falta docs/{BACKLOG_GLOB}: sin backlog de oleada no hay tickets que verificar"
        )
        return

    seen_files: dict[str, str] = {}
    seen_modules: dict[str, str] = {}
    for path in paths:
        rel = path.relative_to(root).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel} no es JSON válido: {exc}")
            continue
        if not isinstance(data, dict) or not isinstance(data.get("tickets"), list):
            errors.append(f"{rel} no declara la lista 'tickets'")
            continue

        for ticket in data["tickets"]:
            if not isinstance(ticket, dict):
                errors.append(f"{rel}: entrada de 'tickets' que no es un objeto JSON")
                continue
            tid = str(ticket.get("id", "?"))
            coder = ticket.get("test_file")
            oracle = ticket.get("oracle_test_file")
            if isinstance(coder, str) and coder and coder == oracle:
                errors.append(
                    f"Colisión de fichero en {rel} ({tid}): el test del Coder y el del Oracle "
                    f"no pueden ser el mismo ({coder})"
                )
            for declared in declared_target_files(ticket) + declared_test_files(ticket):
                previous = seen_files.get(declared)
                if previous is not None and previous != tid:
                    errors.append(
                        f"Colisión de fichero en {rel} ({tid}): {declared} ya es de {previous}"
                    )
                else:
                    seen_files[declared] = tid
            for declared in declared_test_files(ticket):
                if not (root / declared).is_file():
                    warnings.append(
                        f"{rel} ({tid}): declara el fichero de tests {declared}, que aún no existe "
                        "(el backlog puede ir por delante del código)"
                    )
            module = ticket.get("module_name")
            if isinstance(module, str) and module:
                previous = seen_modules.get(module)
                if previous is not None and previous != tid:
                    errors.append(
                        f"Colisión de módulo en {rel} ({tid}): {module} ya es de {previous}"
                    )
                else:
                    seen_modules[module] = tid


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


def check_symbol_index(errors: list[str]) -> None:
    """`docs/SYMBOLS_INDEX.md` está al día: lo regenera `generate_symbol_index.py --check`."""
    errors.extend(generate_symbol_index.run(ROOT, check=True))


def check_ticket_reports(errors: list[str], warnings: list[str]) -> None:
    """Cierres de `docs/ticket_reports/` válidos y sin deudas que bloqueen la tanda."""
    report_errors, report_warnings, _collection = collect_reports.collect(ROOT, strict=True)
    errors.extend(report_errors)
    warnings.extend(report_warnings)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Comprobaciones deterministas de Quod.")
    parser.add_argument(
        "--skip-legal-text",
        action="store_true",
        help="omite la comparación párrafo a párrafo contra sources/ (es la comprobación lenta)",
    )
    parser.add_argument(
        "--skip-symbol-index",
        action="store_true",
        help="omite la comprobación de docs/SYMBOLS_INDEX.md (en los worktrees de la Oleada 2 el "
        "índice lo regenera el Integrador al fusionar)",
    )
    parser.add_argument(
        "--skip-reports",
        action="store_true",
        help="omite la validación estricta de los cierres de docs/ticket_reports/",
    )
    args = parser.parse_args(argv)

    errors: list[str] = []
    warnings: list[str] = []
    check_required_files(errors)
    check_sources_manifest(errors)
    check_catala_modules_and_duplicates(errors)
    check_backlogs(ROOT, errors, warnings)
    if not args.skip_symbol_index:
        check_symbol_index(errors)
    if not args.skip_reports:
        check_ticket_reports(errors, warnings)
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
        "backlogs, índice de símbolos y cierres de ticket en regla; "
        f"texto legal y fronteras en regla ({len(warnings)} avisos)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
