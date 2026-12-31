#!/usr/bin/env python3
"""Capture a small, strictly bounded set of Sociedades WEB Open 2025 cases."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
CLI = REPO / "tests/golden_aeat/capture/sociedades-open-cli/cli.ts"
URL = "https://www2.agenciatributaria.gob.es/wlpl/FWSO-FW25/OPEN/index.zul"
MIN_DELAY_MS = 2500
MAX_CASES = 6
MAX_SIMULATOR_RUNS = 8
READ_CASILLAS = ["00255", "00500", "00550", "00552", "00558", "00562", "00582", "00592", "00599", "00621"]
NON_MONEY_CASILLAS = {"00558": "tax_rate_percent"}

# Codes are the CLI's actual 5-digit Modelo 200 fields; the response and
# input_applied checks decide whether a case is evidence or a blocked attempt.
CASES = [
    ("general_100000", "Entidad general, INCN >= 10 M€, resultado contable 100.000 €", ["INCN_3"], 100000),
    ("micro_40000", "Microempresa INCN < 1 M€, resultado contable 40.000 €", ["INCN_1"], 40000),
    ("micro_80000", "Microempresa INCN < 1 M€, resultado contable 80.000 €", ["INCN_1"], 80000),
    ("erd_150000", "Entidad de reducida dimensión, INCN entre 1 M€ y 10 M€, resultado contable 150.000 €", ["INCN_2"], 150000),
    ("nueva_50000", "Entidad de nueva creación, resultado contable 50.000 €", ["INCN_1"], 50000),
    ("bin_100000_25000", "Compensación de BINs: resultado 100.000 €, BIN previa 25.000 €", ["INCN_2"], 100000),
]


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def cents(value: object) -> int:
    return int(Decimal(str(value)) * 100)


def trace_casillas(values: dict) -> tuple[dict, dict]:
    money = {code: cents(value) for code, value in values.items() if code not in NON_MONEY_CASILLAS}
    other = {code: {"value": value, "unit": NON_MONEY_CASILLAS[code]} for code, value in values.items() if code in NON_MONEY_CASILLAS}
    return money, other


def write_manifest(manifest: dict) -> None:
    manifest["case_count"] = len(manifest["cases"])
    manifest["capture_date_utc"] = datetime.now(timezone.utc).date().isoformat()
    (ROOT / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    if MIN_DELAY_MS != 2500 or len(CASES) > MAX_CASES or len(CASES) > MAX_SIMULATOR_RUNS:
        raise SystemExit("Capture guard failed")
    manifest = json.loads((ROOT / "MANIFEST.json").read_text(encoding="utf-8"))
    existing = {item["case_id"] for item in manifest.get("cases", [])}
    runs = 0
    for case_id, scenario, caracteres, profit in CASES:
        if case_id in existing:
            print(f"already captured {case_id}; skipping", flush=True)
            continue
        input_data = {
            "nif": "B12345674",
            "nombre": "SOCIEDAD PRUEBA QUOD SL",
            "fecha_inicio": "01/01/2025",
            "fecha_final": "31/12/2025",
            "caracteres": caracteres,
            "casillas": {"00255": profit},
            "read_casillas": READ_CASILLAS,
        }
        if case_id.startswith("bin_"):
            input_data["casillas"]["00547"] = 25000
        input_path = ROOT / f"{case_id}.json"
        response_path = ROOT / f"{case_id}.response.json"
        input_path.write_text(json.dumps(input_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        runs += 1
        if runs > MAX_SIMULATOR_RUNS:
            raise SystemExit("Stopped: simulator run cap exceeded")
        run = subprocess.run(
            ["node", str(CLI), "simulate", "--input", str(input_path), "--url", URL,
             "--cache-dir", str(ROOT / ".cache"), "--min-delay-ms", str(MIN_DELAY_MS), "--json"],
            capture_output=True, text=True, check=False,
        )
        try:
            result = json.loads(run.stdout)
        except json.JSONDecodeError:
            result = {"ok": False, "error": "CLI_OUTPUT_NOT_JSON", "stdout": run.stdout, "stderr": run.stderr}
        error = str(result.get("error", ""))
        status = result.get("status")
        if error in {"RATE_LIMIT", "HTTP_429"} or status == 429:
            manifest.setdefault("blocked_attempts", []).append({"case_id": case_id, "scenario": scenario, "error": "HTTP_429", "captured_at_utc": now()})
            write_manifest(manifest)
            raise SystemExit("Stopped immediately on HTTP 429; no further simulator request issued")
        if run.returncode != 0 or result.get("ok") is not True:
            manifest.setdefault("blocked_attempts", []).append({"case_id": case_id, "scenario": scenario, "error": error or "SIMULATOR_ERROR", "status": status, "message": result.get("message"), "stderr": run.stderr[-2000:], "captured_at_utc": now()})
            write_manifest(manifest)
            raise SystemExit(f"Stopped immediately on failed simulator response: {case_id}")
        applied = result.get("input_applied", {})
        requested = input_data["casillas"]
        unapplied = {code: value for code, value in requested.items() if str(applied.get(code)) != str(value)}
        missing_chars = [code for code in caracteres if applied.get(code) is not True]
        if not result.get("entered_modelo_200") or unapplied or missing_chars:
            response_bytes = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
            response_path.write_bytes(response_bytes)
            key_files = list((ROOT / ".cache").glob("[0-9a-f]" * 64 + ".json"))
            cache_key = next((path.stem for path in key_files if json.loads(path.read_text(encoding="utf-8")) == result), None)
            manifest.setdefault("blocked_attempts", []).append({
                "case_id": case_id, "scenario": scenario, "error": "INPUT_NOT_APPLIED_OR_FORM_NOT_ENTERED",
                "requested": requested, "requested_caracteres": caracteres, "missing_caracteres": missing_chars,
                "input_applied": applied, "entered_modelo_200": result.get("entered_modelo_200"),
                "input_file": input_path.name, "input_sha256": hashlib.sha256(input_path.read_bytes()).hexdigest(),
                "response_file": response_path.name, "response_sha256": hashlib.sha256(response_bytes).hexdigest(),
                "cache_key": cache_key,
                "casillas_cents": trace_casillas(result.get("casillas", {}))[0],
                "casillas_other": trace_casillas(result.get("casillas", {}))[1],
                "captured_at_utc": now(),
            })
            write_manifest(manifest)
            raise SystemExit(f"Stopped: scenario inputs were not fully accepted: {case_id}")
        response_bytes = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        response_path.write_bytes(response_bytes)
        key_files = list((ROOT / ".cache").glob("[0-9a-f]" * 64 + ".json"))
        key = None
        for path in key_files:
            try:
                cached = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                continue
            if cached == result:
                key = path.stem
                break
        if not key:
            raise SystemExit(f"Stopped: matching SHA-256 cache key not found for {case_id}")
        casillas, other_casillas = trace_casillas(result.get("casillas", {}))
        manifest["cases"].append({
            "case_id": case_id, "scenario": scenario, "input": input_data, "input_file": input_path.name,
            "cache_key": key, "response_file": response_path.name,
            "input_sha256": hashlib.sha256(input_path.read_bytes()).hexdigest(),
            "response_sha256": hashlib.sha256(response_bytes).hexdigest(), "captured_at_utc": now(),
            "endpoint_url": URL, "entered_modelo_200": result["entered_modelo_200"],
            "input_applied": applied, "casillas_cents": casillas,
            "casillas_other": other_casillas,
        })
        write_manifest(manifest)
        print(f"captured {case_id}: {len(casillas)} casillas", flush=True)


if __name__ == "__main__":
    main()
