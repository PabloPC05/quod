#!/usr/bin/env python3
"""Deterministic stratified sampling of unseen 2026 articles from `sources/`.

Strictly disjoint from:
  - F50, F300, R20, prior pilots (453 units in A20 excluded.json, SHA-256 pinned)
  - A20 cohort (20 units in docs/ensayos-2026/A20/public.json)
  - All 687 precepts linked in docs/NORMATIVE_COVERAGE.json (W0-W6)
  - boe-compiler dev/blind1/blind2 articles (10 articles)
  - luna-ir blind/dev articles (Asturias art. 2, Canarias art. 18 bis, CLM art. 13 bis, A20-01)

Never opens or reads any reserved evaluation datasets in `quod-bench`.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from normative_impact import extract_source  # noqa: E402

SEED = 20261222
PER_STRATUM = 10

# Canonical public exclusions from boe-compiler and luna-ir trials (no reserved data).
EXTRA_EXCLUDED_UNITS: set[tuple[str, str]] = {
    ("CCAA_MADRID", "art-1"),
    ("CCAA_ANDALUCIA", "art-23"),
    ("CCAA_GALICIA", "art-4"),
    ("CCAA_GALICIA", "art-13"),
    ("CCAA_CATALUNA", "art-611-1"),
    ("CCAA_MURCIA", "art-2"),
    ("CCAA_CANTABRIA", "art-1"),
    ("CCAA_ARAGON", "art-110-1"),
    ("CCAA_LA_RIOJA", "art-31"),
    ("CCAA_ILLES_BALEARS", "art-1"),
    ("CCAA_ASTURIAS", "art-2"),
    ("CCAA_CANARIAS", "art-18-bis"),
    ("CCAA_CASTILLA_LA_MANCHA", "art-13-bis"),
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_exclusion_sets(a20_excluded_path: Path, a20_public_path: Path) -> tuple[set[str], set[tuple[str, str]], dict[str, Any]]:
    excl_raw = a20_excluded_path.read_bytes()
    pub_raw = a20_public_path.read_bytes()
    excl_units = set(json.loads(excl_raw)["units"])
    pub_data = json.loads(pub_raw)
    a20_units = {u["unit"] for u in pub_data["units"]}

    cov = json.loads((REPO_ROOT / "docs/NORMATIVE_COVERAGE.json").read_text(encoding="utf-8"))
    linked = {(n["norm_id"], k) for n in cov["inverse_index"].values() for k in n["precepts"]}

    meta = {
        "a20_excluded_sha256": sha256_bytes(excl_raw),
        "a20_excluded_count": len(excl_units),
        "a20_public_sha256": sha256_bytes(pub_raw),
        "a20_public_count": len(a20_units),
        "normative_coverage_linked_count": len(linked),
        "extra_prototype_exclusions_count": len(EXTRA_EXCLUDED_UNITS),
    }
    return excl_units | a20_units, linked | EXTRA_EXCLUDED_UNITS, meta


def classify_stratum(body: str) -> str:
    has_table = bool(re.search(r"(?m)^\|\s*\d", body)) and bool(
        re.search(r"escala|tarifa|base liquidable|cuota|tramo|tipo", body, re.I)
    )
    has_rate_amt = bool(re.search(r"\d+(?:,\d+)?\s*(?:%|por ciento|euros|€)", body, re.I))
    has_exc = bool(
        re.search(r"\b(?:salvo|excepto|no obstante|siempre que|requisito|exclusión)\b", body, re.I)
    )
    if has_table:
        return "S1_scale_table"
    if has_rate_amt and has_exc:
        return "S3_conditional_exception"
    if has_rate_amt:
        return "S2_rate_or_amount"
    return "S4_crossref_or_general"


def build_sample(a20_excluded_path: Path, a20_public_path: Path, out_path: Path) -> dict[str, Any]:
    excluded_ids, excluded_pairs, excl_meta = load_exclusion_sets(a20_excluded_path, a20_public_path)
    manifest = json.loads((REPO_ROOT / "sources/MANIFEST.json").read_text(encoding="utf-8"))
    norms = [
        n
        for n in manifest["norms"]
        if n["tax_year"] == 2026
        and not n.get("snapshot_of")
        and not n.get("historical_of")
        and n.get("source_kind") != "foral_official_pdf"
    ]

    strata: dict[str, list[dict[str, Any]]] = {
        "S1_scale_table": [],
        "S2_rate_or_amount": [],
        "S3_conditional_exception": [],
        "S4_crossref_or_general": [],
    }

    for n in sorted(norms, key=lambda x: x["id"]):
        path = REPO_ROOT / n["local_path"]
        if not path.exists():
            continue
        raw_bytes = path.read_bytes()
        file_sha = sha256_bytes(raw_bytes)
        if file_sha != n["sha256"]:
            raise ValueError(f"Source digest mismatch for {n['id']}: {file_sha} != {n['sha256']}")
        src = extract_source(path)
        lines = raw_bytes.decode("utf-8").splitlines()
        nid = n["id"]

        for pr in src.precepts:
            key = pr["key"]
            if not key.startswith("art-") or pr.get("derogated"):
                continue
            uid = f"{nid}:2026:{key}"
            if uid in excluded_ids or (nid, key) in excluded_pairs:
                continue
            body_lines = lines[pr["line"] - 1 : pr["end_line"]]
            body = "\n".join(body_lines) + "\n"
            if len(body.strip()) < 120:
                continue
            heading = body_lines[0].strip() if body_lines else ""
            stratum = classify_stratum(body)
            strata[stratum].append(
                {
                    "unit": uid,
                    "stratum": stratum,
                    "norm_id": nid,
                    "boe_id": n.get("boe_id"),
                    "article": key,
                    "tax_year": 2026,
                    "local_path": n["local_path"],
                    "source_sha256": file_sha,
                    "source_commit": n.get("commit"),
                    "lines": [pr["line"], pr["end_line"]],
                    "heading": heading,
                    "article_sha256": sha256_bytes(body.encode("utf-8")),
                    "char_count": len(body),
                    "has_editorial_blockquote": bool(re.search(r"(?m)^[ \t]*>", body)),
                }
            )

    rng = random.Random(SEED)
    selected: list[dict[str, Any]] = []
    universe_counts: dict[str, dict[str, int]] = {}
    idx = 1
    for stratum_name in ("S1_scale_table", "S2_rate_or_amount", "S3_conditional_exception", "S4_crossref_or_general"):
        pool = sorted(strata[stratum_name], key=lambda x: x["unit"])
        universe_counts[stratum_name] = {
            "eligible": len(pool),
            "with_editorial_blockquote": sum(1 for x in pool if x["has_editorial_blockquote"]),
        }
        if len(pool) < PER_STRATUM:
            raise ValueError(f"Insufficient eligible articles in {stratum_name}: {len(pool)} < {PER_STRATUM}")
        picks = sorted(rng.sample(pool, PER_STRATUM), key=lambda x: x["unit"])
        for item in picks:
            selected.append({"sample_id": f"P40-{idx:02d}", **item})
            idx += 1

    payload = {
        "schema": "quod.paper.preregistered_sample.v1",
        "protocol_version": "1.0",
        "seed": SEED,
        "per_stratum": PER_STRATUM,
        "total_selected": len(selected),
        "exclusions": excl_meta,
        "universe_eligible_counts": universe_counts,
        "universe_eligible_total": sum(v["eligible"] for v in universe_counts.values()),
        "units": selected,
    }
    serialized = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    out_path.write_text(serialized, encoding="utf-8")
    digest = sha256_bytes(serialized.encode("utf-8"))
    print(f"Wrote {out_path} ({len(selected)} units), SHA-256={digest}")
    return payload


if __name__ == "__main__":
    build_sample(
        Path("/tmp/a20_excluded.json"),
        Path("/tmp/a20_public.json"),
        Path(__file__).with_name("sample_preregistered.json"),
    )
