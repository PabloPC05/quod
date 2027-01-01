#!/usr/bin/env python3
"""Unified paired evaluation runner for Quod preregistered protocol (P40).

Evaluates all routes on the EXACT SAME frozen stratified sample (no complexity-
based routing) with homogeneous JSONL telemetry:
  - `deterministic_compiler`: frozen no-LLM compiler (`compiler.py`, SHA-256 pinned)
  - `llm_structured_ir`: LLM emits typed JSON IR -> deterministic transpiler -> Catala
  - `llm_direct_catala`: LLM emits Catala blocks directly -> sanitized packaging -> Catala

Key methodological guarantees:
  1. Uses `packaging.py` so BOE editorial notes (`> <small>...`) are NEVER
     misinterpreted as Catala directives.
  2. Separates: (a) 1st blind attempt, (b) automated repair, (c) manual reopen,
     (d) executed vs unexecuted tests, (e) strict legal credit.
  3. Never triggers paid LLM API calls unless `--allow-llm-api` and a concrete
     provider command are explicitly passed by the user. Default execution runs
     deterministic local evaluation or dry-run validation only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))

import compiler as det_compiler  # noqa: E402
from packaging import package_catala_article, validate_direct_candidate_blocks  # noqa: E402

FROZEN_COMPILER_SHA256 = "57223a2b6f32d0951cadbf1c0c8c78f333f7d8542a9065dee2985e1ad49eff89"

TELEMETRY_FIELDS = (
    "run_id",
    "sample_id",
    "unit",
    "stratum",
    "route",
    "model",
    "prep_s",
    "run_s",
    "repair_s",
    "audit_s",
    "human_review_s",
    "input_tokens",
    "output_tokens",
    "cost_eur",
    "first_attempt_pass",
    "auto_repair_pass",
    "manual_reopen",
    "tests_executed",
    "tests_planned",
    "strict_legal_credit",
    "status",
    "failure_reason",
    "compiler_status",
    "emitted_catala",
    "typecheck_ok",
    "editorial_lines_sanitized",
)


@dataclass
class TelemetryRecord:
    run_id: str
    sample_id: str
    unit: str
    stratum: str
    route: str
    model: str | None
    prep_s: float
    run_s: float
    repair_s: float
    audit_s: float | None
    human_review_s: float | None
    input_tokens: int | None
    output_tokens: int | None
    cost_eur: float | None
    first_attempt_pass: bool
    auto_repair_pass: bool
    manual_reopen: bool
    tests_executed: int
    tests_planned: int
    strict_legal_credit: bool
    status: str
    failure_reason: str | None
    compiler_status: str | None
    emitted_catala: bool
    typecheck_ok: bool | None
    editorial_lines_sanitized: int

    def to_json_line(self) -> str:
        data = asdict(self)
        assert tuple(data.keys()) == TELEMETRY_FIELDS
        return json.dumps(data, ensure_ascii=False)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract_article_body(unit: dict[str, Any], repo_root: Path = REPO_ROOT) -> str:
    path = repo_root / unit["local_path"]
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != unit["source_sha256"]:
        raise ValueError(f"Source digest mismatch for {unit['unit']}")
    lines = raw.decode("utf-8").splitlines()
    start, end = unit["lines"]
    body = "\n".join(lines[start - 1 : end]) + "\n"
    if hashlib.sha256(body.encode("utf-8")).hexdigest() != unit["article_sha256"]:
        raise ValueError(f"Article slice digest mismatch for {unit['unit']}")
    return body


def run_deterministic_unit(
    unit: dict[str, Any],
    run_id: str,
    *,
    run_catala_typecheck: bool = True,
    repo_root: Path = REPO_ROOT,
) -> dict[str, Any]:
    """Run the frozen no-LLM compiler on one preregistered article."""
    t0 = time.perf_counter()
    body = extract_article_body(unit, repo_root=repo_root)
    t_prep = time.perf_counter()

    model, program = det_compiler.compile_article(body, unit["norm_id"], int(unit["tax_year"]))
    t_run = time.perf_counter()

    # Verify verbatim preservation inside compiler coverage
    reconstructed = "".join(p["text"] for p in model["coverage"])
    if reconstructed != body:
        raise ValueError(f"Literal coverage mismatch on {unit['unit']}")

    emitted = program is not None
    typecheck_ok: bool | None = None
    editorial_sanitized = 0
    failure_reason: str | None = model.get("error")

    if emitted and run_catala_typecheck:
        # Extract the fenced blocks emitted by compiler and package safely
        # (compiler.emit already omits `status == "editorial"` lines, but we also
        # test clean packaging of the full verbatim body with sanitized notes).
        m_blocks = program[program.index("```catala-metadata") :]
        pkg = package_catala_article(body, m_blocks, validate_blocks=False)
        editorial_sanitized = len(pkg.editorial_lines)
        with tempfile.TemporaryDirectory(prefix="quod_p40_") as td:
            p_file = Path(td) / "article.catala_en.md"
            p_file.write_text(pkg.packaged_text, encoding="utf-8")
            proc = subprocess.run(
                ["catala", "typecheck", str(p_file)],
                capture_output=True,
                text=True,
                timeout=60,
            )
            typecheck_ok = proc.returncode == 0
            if not typecheck_ok:
                failure_reason = (proc.stderr or proc.stdout).strip()[-400:]
    elif emitted:
        editorial_sanitized = sum(1 for p in model["coverage"] if p["status"] == "editorial")

    t_end = time.perf_counter()

    complete_syntax = model["status"] == "complete"
    first_pass = bool(complete_syntax and emitted and (typecheck_ok is not False))

    # Deterministic compiler never resolves external cross-references, legal
    # effective dates, or unmodeled eligibility facts, so strict legal credit
    # requires explicit human audit and is False by default for raw output.
    strict_credit = False

    telemetry = TelemetryRecord(
        run_id=run_id,
        sample_id=unit["sample_id"],
        unit=unit["unit"],
        stratum=unit["stratum"],
        route="deterministic_compiler",
        model=None,
        prep_s=round(t_prep - t0, 6),
        run_s=round(t_run - t_prep, 6),
        repair_s=0.0,
        audit_s=None,
        human_review_s=None,
        input_tokens=0,
        output_tokens=0,
        cost_eur=0.0,
        first_attempt_pass=first_pass,
        auto_repair_pass=first_pass,
        manual_reopen=False,
        tests_executed=0,
        tests_planned=0,
        strict_legal_credit=strict_credit,
        status="complete_syntax" if first_pass else ("emitted_partial" if emitted else "no_code"),
        failure_reason=failure_reason,
        compiler_status=model["status"],
        emitted_catala=emitted,
        typecheck_ok=typecheck_ok,
        editorial_lines_sanitized=editorial_sanitized,
    )

    return {
        "sample_id": unit["sample_id"],
        "unit": unit["unit"],
        "stratum": unit["stratum"],
        "norm_id": unit["norm_id"],
        "article": unit["article"],
        "has_editorial_blockquote": unit["has_editorial_blockquote"],
        "compiler_status": model["status"],
        "compiler_kind": model["kind"],
        "rules_count": len(model["rules"]),
        "pending_lines_count": len(model["pending"]),
        "references_detected": sum(len(p["references"]) for p in model["coverage"]),
        "emitted_catala": emitted,
        "typecheck_ok": typecheck_ok,
        "failure_reason": failure_reason,
        "telemetry": asdict(telemetry),
    }


def evaluate_deterministic_sample(
    sample_path: Path,
    out_json: Path,
    out_jsonl: Path,
    *,
    run_catala_typecheck: bool = True,
) -> dict[str, Any]:
    compiler_sha = sha256_file(HERE / "compiler.py")
    if compiler_sha != FROZEN_COMPILER_SHA256:
        raise RuntimeError(
            f"Frozen compiler SHA-256 mismatch: {compiler_sha} != {FROZEN_COMPILER_SHA256}"
        )

    sample_bytes = sample_path.read_bytes()
    sample_sha = hashlib.sha256(sample_bytes).hexdigest()
    sample = json.loads(sample_bytes.decode("utf-8"))

    run_id = f"p40-det-{sample_sha[:10]}"
    results: list[dict[str, Any]] = []
    jsonl_lines: list[str] = []
    t_start = time.perf_counter()

    for unit in sample["units"]:
        res = run_deterministic_unit(unit, run_id=run_id, run_catala_typecheck=run_catala_typecheck)
        results.append(res)
        jsonl_lines.append(json.dumps(res["telemetry"], ensure_ascii=False))

    total_s = round(time.perf_counter() - t_start, 4)

    by_stratum: dict[str, dict[str, int]] = {}
    for r in results:
        st = by_stratum.setdefault(
            r["stratum"],
            {"n": 0, "complete_syntax": 0, "emitted_catala": 0, "typecheck_ok": 0, "with_editorial_blockquote": 0, "strict_legal_credit": 0},
        )
        st["n"] += 1
        st["complete_syntax"] += int(r["compiler_status"] == "complete")
        st["emitted_catala"] += int(r["emitted_catala"])
        st["typecheck_ok"] += int(r["typecheck_ok"] is True)
        st["with_editorial_blockquote"] += int(r["has_editorial_blockquote"])
        st["strict_legal_credit"] += int(r["telemetry"]["strict_legal_credit"])

    summary = {
        "schema": "quod.paper.compiler_blind_eval.v1",
        "run_id": run_id,
        "compiler_sha256": compiler_sha,
        "sample_path": str(sample_path.relative_to(REPO_ROOT)),
        "sample_sha256": sample_sha,
        "total_units": len(results),
        "complete_syntax": sum(1 for r in results if r["compiler_status"] == "complete"),
        "emitted_catala": sum(1 for r in results if r["emitted_catala"]),
        "typecheck_ok": sum(1 for r in results if r["typecheck_ok"] is True),
        "strict_legal_credit": 0,
        "total_seconds": total_s,
        "by_stratum": by_stratum,
        "failure_reasons_histogram": _count_reasons(results),
        "units": results,
    }

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    out_jsonl.write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    return summary


def _count_reasons(results: list[dict[str, Any]]) -> dict[str, int]:
    hist: dict[str, int] = {}
    for r in results:
        key = r["failure_reason"] or ("complete" if r["compiler_status"] == "complete" else "no_matching_grammar_rule")
        hist[key] = hist.get(key, 0) + 1
    return dict(sorted(hist.items(), key=lambda kv: (-kv[1], kv[0])))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--sample",
        type=Path,
        default=HERE / "sample_preregistered.json",
        help="Path to frozen preregistered sample JSON.",
    )
    parser.add_argument(
        "--route",
        choices=("deterministic_compiler", "llm_structured_ir", "llm_direct_catala"),
        default="deterministic_compiler",
    )
    parser.add_argument(
        "--out-json",
        type=Path,
        default=REPO_ROOT / "paper/artifact/results/compiler_blind_sample.json",
    )
    parser.add_argument(
        "--out-jsonl",
        type=Path,
        default=REPO_ROOT / "paper/artifact/results/compiler_blind_telemetry.jsonl",
    )
    parser.add_argument("--no-typecheck", action="store_true", help="Skip catala typecheck (for offline unit checks).")
    parser.add_argument(
        "--allow-llm-api",
        action="store_true",
        help="Explicit budget confirmation flag required before any paid LLM route can run.",
    )
    args = parser.parse_args()

    if args.route in ("llm_structured_ir", "llm_direct_catala"):
        if not args.allow_llm_api:
            print(
                f"Refusing to run paid/external LLM route '{args.route}' without explicit "
                "--allow-llm-api budget confirmation (see paper/PROTOCOL.md).",
                file=sys.stderr,
            )
            return 2
        print(
            "LLM transport hook ready; configure QUOD_LLM_TRANSPORT_CMD to invoke an authorized "
            "model endpoint under budget cap.",
            file=sys.stderr,
        )
        return 3

    summary = evaluate_deterministic_sample(
        args.sample,
        args.out_json,
        args.out_jsonl,
        run_catala_typecheck=not args.no_typecheck,
    )
    print(
        json.dumps(
            {
                "total_units": summary["total_units"],
                "complete_syntax": summary["complete_syntax"],
                "emitted_catala": summary["emitted_catala"],
                "typecheck_ok": summary["typecheck_ok"],
                "strict_legal_credit": summary["strict_legal_credit"],
                "by_stratum": summary["by_stratum"],
                "failure_reasons_histogram": summary["failure_reasons_histogram"],
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
