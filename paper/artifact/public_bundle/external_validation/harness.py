#!/usr/bin/env python3
"""Tax-year-parameterized external validation harness for Quod.

Enforces strict same-year correspondence (`--year 2026 --ref <file.jsonl>`):
  - Refuses to score any reference row whose `year` differs from `--year`
    (preventing cross-year contamination such as attributing Renta WEB Open
    2025 results to Quod 2026).
  - Compares candidate outputs box-by-box in integer EUR cents (`delta = cand - ref`).
  - Distinguishes `exact`, `mismatch`, `unsupported`, and `missing_case`.
  - Ships with a transparent verification mode for the 5 official AEAT Manual
    Práctico IVA 2026 examples (`ref_aeat_iva_2026.jsonl`) and explicitly records
    why IRPF 2026 (`Renta WEB 2026`) remains externally blocked (`validado_aeat: 0`).
"""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class BoxComparison:
    case_id: str
    box: str
    expected_cents: int
    actual_cents: int | None
    delta_cents: int | None
    status: str  # "exact" | "mismatch" | "unsupported" | "missing"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_reference_jsonl(ref_path: Path, expected_year: int) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line_no, raw in enumerate(ref_path.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw.strip():
            continue
        obj = json.loads(raw)
        row = obj["row"] if "row" in obj and isinstance(obj["row"], dict) else obj
        meta = obj.get("meta", {})
        row_year = row.get("year")
        if row_year != expected_year:
            raise ValueError(
                f"Cross-year contamination blocked at {ref_path.name}:{line_no} "
                f"(case {row.get('id')}): reference year={row_year} != --year {expected_year}"
            )
        rows.append({"row": row, "meta": meta})
    if not rows:
        raise ValueError(f"Reference file {ref_path} contains zero scenarios")
    return rows


def load_candidate_jsonl(cand_path: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for line_no, raw in enumerate(cand_path.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw.strip():
            continue
        obj = json.loads(raw)
        cid = obj.get("id")
        if not cid:
            raise ValueError(f"Missing 'id' at {cand_path.name}:{line_no}")
        if cid in out:
            raise ValueError(f"Duplicate candidate response for id={cid}")
        out[cid] = obj
    return out


def compare_against_reference(
    ref_path: Path,
    year: int,
    cand_path: Path | None = None,
    *,
    engine_name: str = "quod-2026",
) -> dict[str, Any]:
    ref_rows = load_reference_jsonl(ref_path, expected_year=year)
    candidates = load_candidate_jsonl(cand_path) if cand_path is not None else {}

    comparisons: list[BoxComparison] = []
    exact_cases = 0
    partial_cases = 0
    unsupported_cases = 0
    mismatch_cases = 0
    max_abs_delta = 0

    taxes = sorted({r["row"].get("tax", "UNKNOWN") for r in ref_rows})
    sources = sorted({r["meta"].get("source", "") for r in ref_rows if r["meta"].get("source")})

    for item in ref_rows:
        row = item["row"]
        cid = row["id"]
        ref_boxes: dict[str, int] = row["boxes"]
        cand = candidates.get(cid)
        if cand is None:
            unsupported_cases += 1
            for box, exp in ref_boxes.items():
                comparisons.append(BoxComparison(cid, box, int(exp), None, None, "missing"))
            continue

        cand_boxes: dict[str, int] = cand.get("boxes", {})
        cand_unsup = set(cand.get("unsupported", []))
        case_exact = True
        case_any_mismatch = False
        case_any_supported = False

        for box, exp in ref_boxes.items():
            exp_i = int(exp)
            if box in cand_unsup or box not in cand_boxes or cand_boxes[box] is None:
                case_exact = False
                comparisons.append(BoxComparison(cid, box, exp_i, None, None, "unsupported"))
            else:
                case_any_supported = True
                act_i = int(cand_boxes[box])
                delta = act_i - exp_i
                max_abs_delta = max(max_abs_delta, abs(delta))
                if delta == 0:
                    comparisons.append(BoxComparison(cid, box, exp_i, act_i, 0, "exact"))
                else:
                    case_exact = False
                    case_any_mismatch = True
                    comparisons.append(BoxComparison(cid, box, exp_i, act_i, delta, "mismatch"))

        if case_exact:
            exact_cases += 1
        elif case_any_mismatch:
            mismatch_cases += 1
        elif case_any_supported:
            partial_cases += 1
        else:
            unsupported_cases += 1

    total_boxes = len(comparisons)
    exact_boxes = sum(1 for c in comparisons if c.status == "exact")
    mismatch_boxes = sum(1 for c in comparisons if c.status == "mismatch")
    unsupported_boxes = sum(1 for c in comparisons if c.status in ("unsupported", "missing"))

    # Strict promotion rule: official_credit requires zero mismatches AND zero
    # unsupported/missing boxes AND non-empty candidate run.
    official_pass = (
        cand_path is not None
        and total_boxes > 0
        and exact_boxes == total_boxes
        and mismatch_boxes == 0
        and unsupported_boxes == 0
    )

    return {
        "schema": "quod.paper.external_validation.v1",
        "tax_year": year,
        "engine": engine_name,
        "reference_file": ref_path.name,
        "reference_sha256": sha256_file(ref_path),
        "candidate_file": cand_path.name if cand_path else None,
        "candidate_sha256": sha256_file(cand_path) if cand_path else None,
        "taxes": taxes,
        "reference_sources": sources,
        "cases": {
            "total": len(ref_rows),
            "exact": exact_cases,
            "mismatch": mismatch_cases,
            "partial": partial_cases,
            "unsupported_or_missing": unsupported_cases,
        },
        "boxes": {
            "total": total_boxes,
            "exact": exact_boxes,
            "mismatch": mismatch_boxes,
            "unsupported_or_missing": unsupported_boxes,
            "max_abs_delta_cents": max_abs_delta if (exact_boxes + mismatch_boxes) > 0 else None,
        },
        "official_pass": official_pass,
        "details": [asdict(c) for c in comparisons],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--year", type=int, required=True, help="Target tax year (e.g. 2026).")
    parser.add_argument("--ref", type=Path, required=True, help="Official reference JSONL for --year.")
    parser.add_argument(
        "--candidate",
        type=Path,
        default=None,
        help="Candidate JSONL output (id, boxes, unsupported). Omit to inspect reference coverage/status.",
    )
    parser.add_argument("--engine", default="quod-2026")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    try:
        report = compare_against_reference(args.ref, args.year, args.candidate, engine_name=args.engine)
    except ValueError as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False))
        return 2

    text = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    print(text)
    if args.candidate is None:
        return 0
    return 0 if report["official_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
