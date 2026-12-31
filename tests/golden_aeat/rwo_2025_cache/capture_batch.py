#!/usr/bin/env python3
"""Capture additional Renta WEB Open cases sequentially, with a hard request cap."""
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
CLI = REPO / "tests/golden_aeat/capture/renta-open-cli/cli.ts"
URL = "https://www2.agenciatributaria.gob.es/wlpl/PARE-RW25/OPEN/index.zul?TACCESO=COLAB&EJER=2025"
MIN_DELAY_MS = 2500
MAX_CASES = 12
KEY_LABELS = {
    "0505": "Base liquidable general sometida a gravamen",
    "0519": "Mínimo personal y familiar. Parte estatal",
    "0520": "Mínimo personal y familiar. Parte autonómica",
    "0545": "Cuota íntegra estatal",
    "0546": "Cuota íntegra autonómica",
    "0570": "Cuota líquida estatal incrementada",
    "0571": "Cuota líquida autonómica incrementada",
    "0595": "Cuota resultante de la autoliquidación",
}


def taxpayer(ccaa: str, income: int, ss: int) -> dict:
    return {
        "declarante": {
            "nif": "12345678Z", "nombre": "PRUEBA QUOD", "ecivil": "SOLTERO/A",
            "fnac": "01/01/1990", "sexo": "H", "ccaa": ccaa,
        },
        "individual": True,
        "casillas": {"0003": income, "0013": ss},
    }


def spouse_case(income: int, ss: int, individual: bool) -> dict:
    value = taxpayer("MADRID", income, ss)
    value["individual"] = individual
    value["declarante"]["ecivil"] = "CASADO/A"
    value["conyuge"] = {
        "nif": "87654321X", "nombre": "CONYUGE PRUEBA", "fnac": "01/01/1990",
        "sexo": "M", "ccaa": "MADRID",
    }
    return value


CASES = [
    ("andalucia_16000", taxpayer("ANDALUCÍA", 16000, 1040)),
    ("andalucia_30000", taxpayer("ANDALUCÍA", 30000, 1950)),
    ("andalucia_65000", taxpayer("ANDALUCÍA", 65000, 4225)),
    ("cataluna_16000", taxpayer("CATALUÑA", 16000, 1040)),
    ("cataluna_30000", taxpayer("CATALUÑA", 30000, 1950)),
    ("cataluna_65000", taxpayer("CATALUÑA", 65000, 4225)),
    ("valencia_16000", taxpayer("COMUNITAT VALENCIANA", 16000, 1040)),
    ("valencia_30000", taxpayer("COMUNITAT VALENCIANA", 30000, 1950)),
    ("valencia_65000", taxpayer("COMUNITAT VALENCIANA", 65000, 4225)),
    ("galicia_30000_pension_1500", {
        **taxpayer("GALICIA", 30000, 1950), "aportacion_plan_pensiones": 1500,
    }),
    ("madrid_65000_pension_1500", {
        **taxpayer("MADRID", 65000, 4225), "aportacion_plan_pensiones": 1500,
    }),
    ("madrid_30000_pension_150001", {
        **taxpayer("MADRID", 30000, 1950), "aportacion_plan_pensiones": 1500.01,
    }),
    ("madrid_80000_spouse_individual", spouse_case(80000, 4225, True)),
    ("madrid_80000_spouse_joint", spouse_case(80000, 4225, False)),
    ("madrid_50000_each_individual", spouse_case(50000, 4225, True)),
    ("madrid_50000_each_joint", spouse_case(100000, 8450, False)),
    ("madrid_30000_child_under25", {
        **taxpayer("MADRID", 30000, 1950),
        "hijo_menor": {"nombre": "HIJO PRUEBA", "nif": "11223344A", "fnac": "01/01/2010"},
    }),
    ("galicia_30000_child_under25", {
        **taxpayer("GALICIA", 30000, 1950),
        "hijo_menor": {"nombre": "HIJO PRUEBA", "nif": "11223344A", "fnac": "01/01/2010"},
    }),
    ("galicia_30000_child_under25_valid_nif", {
        **taxpayer("GALICIA", 30000, 1950),
        "hijo_menor": {"nombre": "HIJO PRUEBA", "nif": "11223344B", "fnac": "01/01/2010"},
    }),
]


def cents(value: int | float) -> int:
    return int(Decimal(str(value)) * 100)


def write_manifest(manifest: dict) -> None:
    manifest["case_count"] = len(manifest["cases"])
    manifest["capture_date_utc"] = datetime.now(timezone.utc).date().isoformat()
    (ROOT / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    manifest = json.loads((ROOT / "MANIFEST.json").read_text(encoding="utf-8"))
    existing = {item["case_id"]: item for item in manifest["cases"]}
    pending = [case_id for case_id, _ in CASES if case_id not in existing]
    if MIN_DELAY_MS < 2500 or len(pending) > MAX_CASES:
        raise RuntimeError("Capture guard failed: delay must be >= 2500 ms and pending batch <= 12 cases")

    manifest["minimum_delay_ms"] = MIN_DELAY_MS
    manifest["capture_batch_limit"] = MAX_CASES
    manifest["case_count"] = len(existing)
    manifest["lever_coverage"] = {
        "palancas_fiscales": {
            "covered": ["joint_filing"],
            "covered_facts": [
                "Modalidad individual/conjunta con cónyuge residente en Madrid; importes de trabajo y SS indicados en input",
            ],
            "blocked_or_incomplete": {
                "pension_plan_contribution": "For all three pension attempts, input_applied recorded the requested amount separately but casillas lacked 0465; 0505 matched the no-pension baseline. These responses are preserved but not treated as pension evidence.",
                "minimum_allocation": "RWO's normalized result for the three descendant attempts has base 0505 and quotas at 0 despite input_applied listing income, SS and family fields; one live widget summary exposed the label 'Contenido improcedente'. These responses are preserved but not treated as valid tax results.",
            },
            "limitations": [
                "La captura 50.000 € cada uno representa 100.000 € y 8.450 € de SS en casillas agregadas de la declaración conjunta; la UI no atribuye esos importes por separado a cada cónyuge.",
                "Los casos individuales de cónyuges capturan al declarante; no se suma una segunda autoliquidación individual.",
            ],
        }
    }

    # Rebuild the recorded summary casillas from their exact source labels.
    for item in manifest["cases"]:
        raw_path = ROOT / item["response_file"]
        raw = json.loads(raw_path.read_text(encoding="utf-8"))
        summary = raw.get("resumen", {})
        for code, label in KEY_LABELS.items():
            if label in summary:
                item.setdefault("casillas_cents", {})[code] = cents(summary[label])

    manifest["casilla_extraction"] = {
        "method": "Values are read from named official resumen fields in the normalized RWO response and mapped to Modelo 100 2025 casilla codes; response.casillas is empty in this CLI's RWO parser.",
        "official_form": "https://www.hacienda.gob.es/sgt/normativadoctrina/proyectos/26012026-anexo-i-y-ii-renta-2025.pdf",
        "labels": KEY_LABELS,
    }
    manifest["cache_key_limitation"] = "Recursive cache key includes the full input at every nesting level. Each case has a distinct key; the named response file preserves the complete normalized CLI response."

    for case_id, input_data in CASES:
        if case_id in existing:
            print(f"already captured {case_id}; skipping", flush=True)
            continue
        input_path = ROOT / f"{case_id}.json"
        response_path = ROOT / f"{case_id}.response.json"
        input_path.write_text(json.dumps(input_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        cached_capture = json.loads(response_path.read_text(encoding="utf-8")) if response_path.exists() else None
        if cached_capture is not None:
            result = cached_capture
            run = subprocess.CompletedProcess(args=[], returncode=0, stdout="", stderr="")
        else:
            cache_before = {p.stem for p in ROOT.glob("[0-9a-f]" * 64 + ".json")}
            run = subprocess.run(
                ["node", str(CLI), "simulate", "--input", str(input_path), "--cache-dir", str(ROOT), "--min-delay-ms", str(MIN_DELAY_MS), "--json"],
                capture_output=True, text=True, check=False,
            )
            try:
                result = json.loads(run.stdout)
            except json.JSONDecodeError:
                result = {"ok": False, "error": "CLI_OUTPUT_NOT_JSON", "stdout": run.stdout, "stderr": run.stderr}

        error = str(result.get("error", ""))
        if error in {"RATE_LIMIT", "AEAT_9003"}:
            manifest.setdefault("blocked_attempts", []).append({
                "case_id": case_id, "error": error, "status": result.get("status"),
                "message": result.get("message"), "captured_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            })
            write_manifest(manifest)
            raise SystemExit(f"Stopped immediately on {error}; no further AEAT request issued")
        if run.returncode != 0 or result.get("ok") is not True:
            manifest.setdefault("blocked_attempts", []).append({
                "case_id": case_id, "error": error or "CAPTURE_FAILED", "message": result.get("message"),
                "stderr": run.stderr[-2000:], "captured_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            })
            write_manifest(manifest)
            raise SystemExit(f"Stopped on failed {case_id}; no further AEAT request issued")

        applied = result.get("input_applied", {})
        requested = input_data.get("casillas", {})
        actual = applied.get("casillas", {})
        if any(str(actual.get(code)) != str(value) for code, value in requested.items()):
            manifest.setdefault("blocked_attempts", []).append({
                "case_id": case_id, "error": "INPUT_NOT_APPLIED", "requested": requested, "input_applied": applied,
                "captured_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            })
            write_manifest(manifest)
            raise SystemExit(f"Stopped: requested casillas were not all applied in {case_id}")
        expected_family = {
            key: input_data[key]
            for key in ("conyuge", "hijo_menor", "descendiente_mayor")
            if key in input_data
        }
        if expected_family and applied.get("familia") != expected_family:
            manifest.setdefault("blocked_attempts", []).append({
                "case_id": case_id, "error": "FAMILY_INPUT_NOT_APPLIED",
                "requested": expected_family, "input_applied": applied.get("familia"),
                "captured_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            })
            write_manifest(manifest)
            raise SystemExit(f"Stopped: family input was not fully applied in {case_id}")
        if "aportacion_plan_pensiones" in input_data and str(applied.get("aportacion_plan_pensiones")) != str(input_data["aportacion_plan_pensiones"]):
            raise SystemExit(f"Stopped: pension contribution was not applied in {case_id}")

        response_bytes = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        response_path.write_bytes(response_bytes)
        if cached_capture is None:
            new_cache_keys = {p.stem for p in ROOT.glob("[0-9a-f]" * 64 + ".json")} - cache_before
        else:
            new_cache_keys = {
                p.stem for p in ROOT.glob("[0-9a-f]" * 64 + ".json")
                if json.loads(p.read_text(encoding="utf-8")) == result
            }
        if len(new_cache_keys) != 1:
            raise SystemExit(f"Stopped: expected one matching unique cache key for {case_id}, found {len(new_cache_keys)}")
        summary = result.get("resumen", {})
        values = {}
        for code, label in KEY_LABELS.items():
            if label not in summary:
                raise SystemExit(f"Stopped: official summary lacks {label!r} in {case_id}")
            values[code] = cents(summary[label])
        entry = {
            "case_id": case_id, "input": input_data, "input_file": input_path.name,
            "input_sha256": hashlib.sha256(input_path.read_bytes()).hexdigest(),
            "cache_key": next(iter(new_cache_keys)),
            "response_file": response_path.name,
            "response_sha256": hashlib.sha256(response_bytes).hexdigest(),
            "captured_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "endpoint_url": URL, "casillas_cents": values,
        }
        if input_data.get("hijo_menor") and values["0505"] == 0:
            entry["capture_status"] = "blocked_or_incomplete_rwo_result"
            entry["status_note"] = "Input was recorded by the CLI, but RWO returned 0505=0 and zero quotas, unlike the 30,000 € no-descendant baseline; do not use this as a tax comparison."
        if input_data.get("aportacion_plan_pensiones") is not None and "0465" not in actual:
            entry["capture_status"] = "pension_0465_not_applied"
            entry["status_note"] = "The CLI recorded the requested contribution field, but input_applied.casillas omitted 0465 and 0505 matched the no-pension baseline; do not use this as pension evidence."
        manifest["cases"].append(entry)
        write_manifest(manifest)
        (ROOT / f"{entry['cache_key']}.json").unlink(missing_ok=True)
        print(f"captured {case_id}: {values}", flush=True)


if __name__ == "__main__":
    main()
