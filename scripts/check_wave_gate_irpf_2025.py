#!/usr/bin/env python3
"""Deterministic IRPF 2025 promotion gate (AGENTS.md §3).

This checker is deliberately read-only. It reports the six prerequisites for promoting
each 2025 Catala module and only returns success in strict mode when every requested
module has passed every prerequisite.
"""

from __future__ import annotations

import argparse
from functools import lru_cache
import hashlib
import json
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))
import trust_budget  # noqa: E402
import aeat_evidence_registry as golden_registry  # noqa: E402


@dataclass
class Gate:
    name: str
    passed: bool
    detail: str


@dataclass
class ModuleResult:
    module: str
    ticket: str
    path: str
    gates: list[Gate]

    @property
    def passed(self) -> bool:
        return all(gate.passed for gate in self.gates)

    def as_json(self) -> dict:
        return {"module": self.module, "ticket": self.ticket, "path": self.path,
                "passed": self.passed, "gates": [asdict(g) for g in self.gates]}


def _read_json(path: Path) -> object | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _table_rows(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            rows.append([cell.strip().strip("`") for cell in line.strip().strip("|").split("|")])
    return rows


def _module_file(root: Path, module: str) -> Path | None:
    for path in sorted((root / "src").rglob("*.catala_en.md")):
        match = re.search(r"^> Module ([A-Z][A-Za-z0-9_]*)\s*$", path.read_text(encoding="utf-8"), re.M)
        if match and match.group(1) == module:
            return path
    return None


def discover_modules(root: Path = ROOT) -> list[tuple[str, str, str]]:
    """Return (ticket, module, source path) for module rows in the IRPF 2025 section."""
    text = (root / "docs/COVERAGE.md").read_text(encoding="utf-8")
    in_section = False
    result: list[tuple[str, str, str]] = []
    for line in text.splitlines():
        if line.startswith("## Ejercicio 2025"):
            in_section = True
            continue
        if in_section and line.startswith("## "):
            break
        if not in_section or not line.strip().startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[0] != "Ticket" and cells[1] and cells[2].startswith("src/"):
            result.append((cells[0], cells[1], cells[2]))
    return result


def _source_gate(root: Path, module: str, path: str) -> Gate:
    manifest = _read_json(root / "sources/MANIFEST.json")
    entries = manifest.get("norms", []) if isinstance(manifest, dict) else []
    normative = _read_json(root / "docs/NORMATIVE_COVERAGE_MAP.json")
    mappings = normative.get("module_mappings", {}) if isinstance(normative, dict) else {}
    normative_entry = mappings.get(path) if isinstance(mappings, dict) else None
    norm_ids = set(normative_entry.get("norms", {})) if isinstance(normative_entry, dict) else set()
    selected = [e for e in entries if isinstance(e, dict) and e.get("tax_year") == 2025
                and any(e.get("id") == n or str(e.get("id", "")).startswith(n + "_") for n in norm_ids)]
    verified: list[str] = []
    bad: list[str] = []
    for entry in selected:
        source = root / str(entry.get("local_path", ""))
        try:
            data = source.read_bytes()
        except OSError:
            bad.append(f"{entry.get('id')}: falta {entry.get('local_path')}")
            continue
        if hashlib.sha256(data).hexdigest() != entry.get("sha256") or len(data) != entry.get("bytes"):
            bad.append(f"{entry.get('id')}: SHA-256/bytes no coinciden")
        else:
            verified.append(str(entry.get("id")))
    ok = bool(norm_ids) and bool(selected) and not bad and len(verified) == len(selected)
    detail = (f"normas 2025 fijadas y verificadas: {', '.join(verified)}" if ok else
              f"normas MANIFEST 2025 sin verificar para {module}: " +
              ("; ".join(bad) if bad else "NORMATIVE_COVERAGE_MAP no enlaza una norma 2025"))
    return Gate("fuente_literal", ok, detail)


def _registration_gates(root: Path, module: str, path: str) -> tuple[Gate, Gate]:
    clerk = (root / "clerk.toml").read_text(encoding="utf-8") if (root / "clerk.toml").exists() else ""
    coverage = (root / "docs/COVERAGE.md").read_text(encoding="utf-8")
    normative = _read_json(root / "docs/NORMATIVE_COVERAGE_MAP.json")
    registered_clerk = bool(re.search(r"\b" + re.escape(module) + r"\b", clerk))
    rows = _table_rows(coverage)
    registered_coverage = any(path in row and module in row for row in rows)
    mapping = normative.get("module_mappings", {}) if isinstance(normative, dict) else {}
    normative_entry = mapping.get(path) if isinstance(mapping, dict) else None
    registered_normative = isinstance(normative_entry, dict) and normative_entry.get("module_name") == module
    return (
        Gate("registro", registered_clerk and registered_coverage and registered_normative,
             f"clerk.toml={'sí' if registered_clerk else 'no'}, COVERAGE={'sí' if registered_coverage else 'no'}, NORMATIVE_COVERAGE_MAP={'sí' if registered_normative else 'no'}"),
        Gate("compatibilidad_solver", _solver_coverage_compatible(root, module, path),
             _solver_coverage_detail(root, module, path)),
    )


def _solver_coverage_compatible(root: Path, module: str, path: str) -> bool:
    coverage_text = (root / "docs/COVERAGE.md").read_text(encoding="utf-8")
    parsed = trust_budget.parse_coverage_states(coverage_text)
    # verification_context_from_repo supplies this parsed mapping and GoldenRegistry to the solver.
    # The state is indexed by exact `> Module` name and by source path; a verified recommendation
    # also needs an official executable golden whose assertions cover the module.
    registry = _load_golden_registry(str(root.resolve()))
    executable_official = any(case.official and case.executable and module in case.covers for case in registry.cases)
    return (parsed.get(module) == "validado_aeat" and parsed.get(path) == "validado_aeat"
            and executable_official)


def _solver_coverage_detail(root: Path, module: str, path: str) -> str:
    parsed = trust_budget.parse_coverage_states((root / "docs/COVERAGE.md").read_text(encoding="utf-8"))
    state = parsed.get(module, "ausente")
    path_state = parsed.get(path, "ausente")
    registry = _load_golden_registry(str(root.resolve()))
    cases = [case.ref for case in registry.cases if case.official and case.executable and module in case.covers]
    return (f"parse_coverage_states: {module}={state}, {path}={path_state}; "
            "solve_in_production requiere ambas claves en validado_aeat; "
            f"GoldenRegistry oficiales ejecutables que cubren el módulo: {', '.join(cases) if cases else 'ninguno'}. "
            "La columna Golden AEAT es informativa para el parser de estados; verification_context_from_repo pasa GoldenRegistry al solver.")


@lru_cache(maxsize=32)
def _load_golden_registry(root_name: str):
    root = Path(root_name)
    return golden_registry.load_registry(root / "tests/golden_aeat", root / "src")


def _find_tests(root: Path, module: str) -> tuple[list[Path], list[Path]]:
    """Return Coder and Oracle files that explicitly import this exact module."""
    tests = [p for base in (root / "src/lirpf/tests", root / "src/ccaa/tests") if base.exists()
             for p in base.glob("*.catala_en.md")]
    using_module = re.compile(r"^> Using " + re.escape(module) + r"\b", re.M)
    matched = [p for p in tests if using_module.search(p.read_text(encoding="utf-8"))]
    coder = sorted((p for p in matched if "oracle" not in p.name.lower()),
                   key=lambda p: (p.name.lower() != f"test_{module.lower()}.catala_en.md", p.name.lower()))
    oracle = sorted((p for p in matched if "oracle" in p.name.lower()), key=lambda p: p.name.lower())
    return coder, oracle


def _boundary_gate(root: Path, module: str) -> Gate:
    coder, oracle = _find_tests(root, module)
    if not coder:
        return Gate("oracle_fronteras", False, f"falta test Coder que importe exactamente {module}")
    if not oracle:
        return Gate("oracle_fronteras", False, f"falta Blind Oracle que importe exactamente {module} (*_oracle.catala_en.md)")
    contents = "\n".join(p.read_text(encoding="utf-8") for p in (*coder, *oracle))
    patterns = {
        "0": r"(?:\$\s*0(?:[.,]00)?\b|\b0\s*(?:euros?|€))",
        "u-0.01": r"u\s*[-−]\s*\$?\s*0[.,]01|(?:u|umbral).{0,80}(?:-\s*\$?\s*0[.,]01|0[.,]01\s*(?:por debajo|inferior))",
        "u": r"(?:frontera|umbral|l[ií]mite).{0,60}\bu\b|\bu\s*(?:=|:)",
        "u+0.01": r"u\s*\+\s*\$?\s*0[.,]01|(?:u|umbral).{0,80}(?:\+\s*\$?\s*0[.,]01|0[.,]01\s*(?:por encima|superior))",
    }
    missing = [label for label, pattern in patterns.items() if not re.search(pattern, contents, re.I | re.S)]
    coder_files = ", ".join(str(p.relative_to(root)) for p in coder)
    oracle_files = ", ".join(str(p.relative_to(root)) for p in oracle)
    return Gate("oracle_fronteras", not missing,
                f"Coder=[{coder_files}]; Oracle=[{oracle_files}]; fronteras faltantes: {', '.join(missing) if missing else 'ninguna'}")


@lru_cache(maxsize=32)
def _strict_collector_status(root_name: str) -> tuple[int, str]:
    root = Path(root_name)
    proc = subprocess.run([sys.executable, str(root / "scripts/collect_reports.py"), "--strict"], cwd=root,
                          capture_output=True, text=True, check=False)
    return proc.returncode, proc.stderr.strip()


def _audit_gate(root: Path, ticket: str, module: str) -> Gate:
    report_path = root / "docs/ticket_reports" / f"{ticket}__auditor.json"
    raw = _read_json(report_path)
    if not isinstance(raw, dict) or raw.get("role") != "auditor" or raw.get("module") != module:
        return Gate("auditor_strict", False, f"falta cierre auditor válido para {ticket}/{module}")
    doubts = raw.get("open_doubts", [])
    checks = raw.get("checks_run", [])
    high = sum(isinstance(d, dict) and d.get("severity") == "alta" for d in doubts)
    adr = sum(isinstance(d, dict) and d.get("needs_adr") is True for d in doubts)
    failed = sum(isinstance(c, dict) and c.get("status") == "fail" for c in checks)
    # Use the repository collector's actual strict rules against a temporary isolated report set.
    # Global collector failures unrelated to this module must not be hidden: strict mode is global.
    rc, stderr = _strict_collector_status(str(root.resolve()))
    ok = bool(checks) and high == 0 and adr == 0 and failed == 0 and rc == 0
    detail = f"hallazgos alta={high}, needs_adr={adr}, checks fail={failed}, checks registrados={len(checks)}; collect_reports.py --strict rc={rc}"
    if rc and stderr:
        detail += f" ({stderr.splitlines()[-1]})"
    return Gate("auditor_strict", ok, detail)


def _evidence_gate(root: Path) -> Gate:
    manifest_path = root / "tests/golden_aeat/rwo_2025_cache/MANIFEST.json"
    manifest = _read_json(manifest_path)
    cases = manifest.get("cases", []) if isinstance(manifest, dict) else []
    valid: list[str] = []
    rejected: list[str] = []
    for case in cases:
        if not isinstance(case, dict):
            continue
        case_id = str(case.get("case_id", "?"))
        status = str(case.get("capture_status", "complete")).lower()
        if status != "complete":
            rejected.append(f"{case_id} ({status})")
            continue
        response_name = case.get("response_file")
        input_name = case.get("input_file")
        response_path = manifest_path.parent / str(response_name or "")
        input_path = manifest_path.parent / str(input_name or "")
        if (not isinstance(case.get("input"), dict) or not case.get("cache_key") or
                not str(case.get("endpoint_url", "")).startswith("https://www2.agenciatributaria.gob.es/") or
                not isinstance(case.get("casillas_cents"), dict)):
            rejected.append(f"{case_id} (metadatos de captura incompletos)")
            continue
        try:
            data = response_path.read_bytes()
            input_data = input_path.read_bytes()
        except OSError:
            rejected.append(f"{case_id} (falta input/response)")
            continue
        if hashlib.sha256(data).hexdigest() != case.get("response_sha256"):
            rejected.append(f"{case_id} (SHA-256 inválido)")
            continue
        input_json = _read_json(input_path)
        response_json = _read_json(response_path)
        if input_json != case.get("input"):
            rejected.append(f"{case_id} (input no coincide con MANIFEST)")
            continue
        if not isinstance(response_json, dict) or response_json.get("ok") is not True or not isinstance(response_json.get("resumen"), dict):
            rejected.append(f"{case_id} (respuesta JSON inválida)")
            continue
        valid.append(case_id)
    ok = len(valid) >= 2
    return Gate("evidencia_aeat", ok,
                f"capturas completas con JSON/SHA-256 válido: {len(valid)}/2 requeridas; excluidas: {', '.join(rejected) if rejected else 'ninguna'}")


def inspect_module(root: Path, ticket: str, module: str, path: str,
                   legal_check: Callable[[Path], tuple[bool, str]] | None = None) -> ModuleResult:
    legal_check = legal_check or _run_legal_check
    source_gate = _source_gate(root, module, path)
    module_file = _module_file(root, module)
    if module_file is None:
        source_gate = Gate("fuente_literal", False, f"no existe el módulo Catala {module}")
    else:
        legal_ok, legal_detail = legal_check(module_file)
        source_gate.passed = source_gate.passed and legal_ok
        source_gate.detail += f"; check_legal_text.py --file: {legal_detail}"
    registration, compatibility = _registration_gates(root, module, path)
    return ModuleResult(module, ticket, path, [source_gate, registration, _boundary_gate(root, module),
                                                _audit_gate(root, ticket, module), _evidence_gate(root), compatibility])


def _run_legal_check(module_file: Path) -> tuple[bool, str]:
    root = module_file.parents[3]
    script = root / "scripts/check_legal_text.py"
    proc = subprocess.run([sys.executable, str(script), "--file", str(module_file)], cwd=root,
                          capture_output=True, text=True, check=False)
    return proc.returncode == 0, f"rc={proc.returncode}"


def _run_legal_checks(root: Path, module_files: list[Path]) -> tuple[bool, str]:
    if not module_files:
        return False, "no hay ficheros de módulo para comprobar"
    command = [sys.executable, str(root / "scripts/check_legal_text.py")]
    for path in module_files:
        command.extend(("--file", str(path)))
    proc = subprocess.run(command, cwd=root, capture_output=True, text=True, check=False)
    return proc.returncode == 0, f"lote --file ({len(module_files)} módulos), rc={proc.returncode}"


def inspect(root: Path = ROOT, modules: list[str] | None = None) -> list[ModuleResult]:
    entries = discover_modules(root)
    if modules is not None:
        wanted = set(modules)
        entries = [item for item in entries if item[1] in wanted or item[0] in wanted]
        missing = wanted - {m for _, m, _ in entries} - {t for t, _, _ in entries}
        if missing:
            entries.extend((name, name, "") for name in sorted(missing))
    located = [(ticket, module, path, _module_file(root, module)) for ticket, module, path in entries]
    legal_ok, legal_detail = _run_legal_checks(root, [file for _, _, _, file in located if file is not None])
    results: list[ModuleResult] = []
    for ticket, module, path, module_file in located:
        if not path or module_file is None:
            results.append(ModuleResult(module, ticket, path, [Gate(name, False, "módulo/ticket no existe en la sección IRPF 2025") for name in
                                                               ("fuente_literal", "registro", "oracle_fronteras", "auditor_strict", "evidencia_aeat", "compatibilidad_solver")]))
            continue
        results.append(inspect_module(root, ticket, module, path,
                                      legal_check=lambda _file, ok=legal_ok, detail=legal_detail: (ok, detail)))
    return results


def print_report(results: list[ModuleResult]) -> None:
    print("Wave Gate IRPF 2025 — informe real (✓ cumple / ✗ falta)")
    print(f"{'Módulo':43} {'Ticket':12} {'SRC':3} {'REG':3} {'ORACLE':6} {'AUDIT':5} {'AEAT':4} {'SOLVER':6} Estado")
    for result in results:
        marks = ["✓" if gate.passed else "✗" for gate in result.gates]
        print(f"{result.module:43} {result.ticket:12} {marks[0]:3} {marks[1]:3} {marks[2]:6} {marks[3]:5} {marks[4]:4} {marks[5]:6} {'LISTO' if result.passed else 'PENDIENTE'}")
        for gate in result.gates:
            if not gate.passed:
                print(f"  - {gate.name}: {gate.detail}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--report", action="store_true", help="informe legible de todos los módulos IRPF 2025")
    modes.add_argument("--json", action="store_true", help="informe JSON estructurado")
    parser.add_argument("--strict", action="store_true", help="código 0 solo si todos los módulos seleccionados pasan")
    parser.add_argument("--modules", nargs="+", help="nombres de módulo o tickets; también admite lista separada por comas")
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    requested = [part for item in (args.modules or []) for part in item.split(",") if part]
    results = inspect(args.root, requested or None)
    if args.json:
        print(json.dumps({"exercise": 2025, "all_passed": bool(results) and all(r.passed for r in results),
                          "modules": [r.as_json() for r in results]}, ensure_ascii=False, indent=2))
    else:
        print_report(results)
    if args.strict:
        return 0 if results and all(r.passed for r in results) else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
