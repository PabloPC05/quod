#!/usr/bin/env python3
"""Run unified local deterministic experiments on base commit 6d00fddd.

Executes sequentially (respecting scripts/clerk_slot.sh):
  1. Multi-module stratified mutation testing across 15 modules (W1, W2, W4, W5, W6)
     using scripts/mutation_test.py --jobs 2.
  2. Frozen no-LLM compiler on preregistered P40 sample WITH real `catala typecheck`.
  3. Multi-backend parity (OCaml, Python, C) via `clerk test --backend ...` across
     all test files of the same 15 stratified modules on the unified base commit.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = REPO_ROOT / "paper/artifact/results"

STRATIFIED_MODULES: list[dict[str, str]] = [
    {"wave": "W1", "law": "Core/LIRPF", "module": "Fiscal_math"},
    {"wave": "W1", "law": "LIRPF", "module": "Business_direct_estimation"},
    {"wave": "W1", "law": "LIRPF", "module": "Movable_capital_income"},
    {"wave": "W2", "law": "CCAA-Galicia", "module": "Galicia_family_deductions"},
    {"wave": "W2", "law": "CCAA-Madrid", "module": "Madrid_descendants_minimum"},
    {"wave": "W2", "law": "CCAA-Valencia", "module": "Valencia_birth_and_foster_deductions"},
    {"wave": "W4", "law": "IVA", "module": "Iva_tax_rate"},
    {"wave": "W4", "law": "LIS", "module": "Lis_provisions"},
    {"wave": "W4", "law": "LGSS", "module": "Ss_reta_computable_income"},
    {"wave": "W4", "law": "LSC", "module": "Lsc_legal_reserve"},
    {"wave": "W5", "law": "ISD", "module": "Isd_transfer_and_taxable_event"},
    {"wave": "W5", "law": "ISD", "module": "Isd_donation_taxable_base"},
    {"wave": "W6", "law": "LGT", "module": "Lgt_late_payment_interest"},
    {"wave": "W6", "law": "LGT", "module": "Lgt_enforcement_surcharges"},
    {"wave": "W6", "law": "LGT", "module": "Lgt_late_filing_surcharge"},
]


def git_head() -> str:
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()


def run_mutation_suite() -> dict[str, Any]:
    out_dir = RESULTS_DIR / "mutation_modules"
    out_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []
    t_all = time.perf_counter()

    for idx, spec in enumerate(STRATIFIED_MODULES, start=1):
        mod = spec["module"]
        report_path = out_dir / f"{mod}.json"
        t0 = time.perf_counter()
        print(f"[mutation {idx}/{len(STRATIFIED_MODULES)}] {spec['wave']} {mod} ...", flush=True)
        proc = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "scripts/mutation_test.py"),
                "run",
                "--module",
                mod,
                "--jobs",
                "2",
                "--json",
                "--report",
                str(report_path),
            ],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=300,
        )
        elapsed = round(time.perf_counter() - t0, 3)
        if report_path.exists():
            data = json.loads(report_path.read_text(encoding="utf-8"))
            s = data.get("summary", {})
            rec = {
                **spec,
                "module_file": data.get("module_file"),
                "test_files": data.get("test_files", []),
                "baseline_ok": data.get("baseline", {}).get("ok"),
                "baseline_passed_tests": data.get("baseline", {}).get("passed"),
                "mutants": s.get("mutants", 0),
                "killed": s.get("killed", 0),
                "survived": s.get("survived", 0),
                "invalid": s.get("invalid", 0),
                "excepted": s.get("excepted", 0),
                "errors": s.get("errors", 0),
                "no_tests": s.get("no_tests", 0),
                "scored": s.get("scored", 0),
                "score": s.get("score"),
                "invalid_ratio": s.get("invalid_ratio"),
                "by_operator": s.get("by_operator", {}),
                "wall_s": elapsed,
                "exit_code": proc.returncode,
            }
        else:
            rec = {
                **spec,
                "error_detail": (proc.stderr or proc.stdout)[-400:],
                "wall_s": elapsed,
                "exit_code": proc.returncode,
            }
        records.append(rec)
        print(
            f"  -> killed={rec.get('killed')}/{rec.get('scored')} "
            f"survived={rec.get('survived')} invalid={rec.get('invalid')} "
            f"excepted={rec.get('excepted')} ({elapsed}s)",
            flush=True,
        )

    tot_mut = sum(r.get("mutants", 0) for r in records)
    tot_killed = sum(r.get("killed", 0) for r in records)
    tot_survived = sum(r.get("survived", 0) for r in records)
    tot_invalid = sum(r.get("invalid", 0) for r in records)
    tot_excepted = sum(r.get("excepted", 0) for r in records)
    tot_errors = sum(r.get("errors", 0) for r in records)
    tot_scored = sum(r.get("scored", 0) for r in records)

    by_wave: dict[str, dict[str, Any]] = {}
    by_operator: dict[str, dict[str, int]] = {}
    for r in records:
        w = by_wave.setdefault(
            r["wave"],
            {"modules": 0, "mutants": 0, "killed": 0, "survived": 0, "invalid": 0, "excepted": 0, "scored": 0},
        )
        w["modules"] += 1
        for k in ("mutants", "killed", "survived", "invalid", "excepted", "scored"):
            w[k] += r.get(k, 0)
        for op, vals in (r.get("by_operator") or {}).items():
            o = by_operator.setdefault(op, {"killed": 0, "survived": 0, "invalid": 0, "error": 0, "excepted": 0})
            for kk in ("killed", "survived", "invalid", "error", "excepted"):
                o[kk] += vals.get(kk, 0)

    for w in by_wave.values():
        w["score"] = round(w["killed"] / w["scored"], 6) if w["scored"] else None

    for o in by_operator.values():
        sc = o["killed"] + o["survived"]
        o["scored"] = sc
        o["score"] = round(o["killed"] / sc, 6) if sc else None

    summary = {
        "schema": "quod.paper.mutation_multi_module.v1",
        "commit": git_head(),
        "total_wall_s": round(time.perf_counter() - t_all, 3),
        "selection_note": (
            "Stratified sample of 15 modules across W1 (3), W2 (3 across 3 CCAA), "
            "W4 (4: IVA, LIS, LGSS, LSC incl. pilot anchor Lsc_legal_reserve), "
            "W5 (2 ISD; all 9 IP/ITSGF modules at 6d00fddd are skeletons with 0 mutants), "
            "and W6 (3 LGT)."
        ),
        "totals": {
            "modules": len(records),
            "mutants": tot_mut,
            "killed": tot_killed,
            "survived": tot_survived,
            "invalid": tot_invalid,
            "excepted": tot_excepted,
            "errors": tot_errors,
            "scored": tot_scored,
            "score": round(tot_killed / tot_scored, 6) if tot_scored else None,
            "raw_killed_plus_excepted_over_non_invalid": (
                round(tot_killed / (tot_killed + tot_survived + tot_excepted), 6)
                if (tot_killed + tot_survived + tot_excepted)
                else None
            ),
        },
        "by_wave": by_wave,
        "by_operator": by_operator,
        "modules": records,
    }
    out_file = RESULTS_DIR / "mutation_multi_module.json"
    out_file.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def run_compiler_with_typecheck() -> None:
    print("[compiler P40] Running frozen deterministic compiler with catala typecheck ...", flush=True)
    subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "paper/artifact/boe_compiler_clean/luna_runner.py"),
            "--route",
            "deterministic_compiler",
        ],
        cwd=REPO_ROOT,
        check=True,
    )


def parse_clerk_test_counts(output: str) -> tuple[int, int]:
    # Catala clerk prints summary like: "Test results: 12/12 passed" or "[PASS]" lines
    m = re.search(r"(\d+)\s*/\s*(\d+)\s+passed", output, re.I)
    if m:
        return int(m.group(1)), int(m.group(2))
    # Fallback: count OK / PASS markers
    passed = len(re.findall(r"(?m)^\s*✓|\bPASS\b|\[OK\]", output))
    failed = len(re.findall(r"(?m)^\s*✗|\bFAIL\b|\[ERROR\]", output))
    return passed, passed + failed


def run_backend_parity(mutation_summary: dict[str, Any]) -> dict[str, Any]:
    test_files: list[str] = []
    for rec in mutation_summary["modules"]:
        for tf in rec.get("test_files", []):
            if tf not in test_files:
                test_files.append(tf)

    print(f"[parity] Running 3-backend parity (ocaml, python, c) on {len(test_files)} test files ...", flush=True)
    backends: dict[str, Any] = {}
    for backend in ("ocaml", "python", "c"):
        t0 = time.perf_counter()
        proc = subprocess.run(
            [
                str(REPO_ROOT / "scripts/clerk_slot.sh"),
                "clerk",
                "test",
                "--backend",
                backend,
                *test_files,
            ],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=600,
        )
        elapsed = round(time.perf_counter() - t0, 3)
        combined = proc.stdout + "\n" + proc.stderr
        passed, total = parse_clerk_test_counts(combined)
        backends[backend] = {
            "exit_code": proc.returncode,
            "wall_s": elapsed,
            "passed_parsed": passed,
            "total_parsed": total,
            "tail": combined.strip()[-600:],
        }
        print(f"  backend={backend}: rc={proc.returncode} ({elapsed}s) parsed={passed}/{total}", flush=True)

    all_green = all(b["exit_code"] == 0 for b in backends.values())
    report = {
        "schema": "quod.paper.backend_parity.v1",
        "commit": git_head(),
        "modules_count": len(STRATIFIED_MODULES),
        "test_files_count": len(test_files),
        "test_files": test_files,
        "all_backends_exit_zero": all_green,
        "backends": backends,
    }
    out_file = RESULTS_DIR / "backend_parity.json"
    out_file.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report


def main() -> int:
    mut = run_mutation_suite()
    run_compiler_with_typecheck()
    run_backend_parity(mut)
    print("ALL LOCAL EXPERIMENTS COMPLETE.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
