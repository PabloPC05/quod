#!/usr/bin/env python3
"""Sequential capture harness for renta-open-cli's currently colliding input cache key."""
from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLI = Path(__file__).resolve().parents[3] / "tools/renta-open-cli/cli.ts"
URL = "https://www2.agenciatributaria.gob.es/wlpl/PARE-RW25/OPEN/index.zul?TACCESO=COLAB&EJER=2025"
CASE_IDS = [
    "galicia_30000",
    "madrid_30000",
    "madrid_65000",
    "madrid_16000",
    "madrid_160001",
    "madrid_30000_no_ss",
    "galicia_16000",
]
KEY_LABELS = {
    "0505": "Base liquidable general sometida a gravamen",
    "0519": "Mínimo personal y familiar. Parte estatal",
    "0545": "Cuota íntegra estatal",
    "0546": "Cuota íntegra autonómica",
    "0570": "Cuota líquida estatal",
    "0571": "Cuota líquida autonómica",
    "0595": "Cuota resultante de la autoliquidación",
}


def cents(value: int | float) -> int:
    # AEAT displays two decimal places; avoid binary float arithmetic.
    return int(Decimal(str(value)) * 100)


def main() -> None:
    entries = []
    for case_id in CASE_IDS:
        input_path = ROOT / f"{case_id}.json"
        exact_input = json.loads(input_path.read_text(encoding="utf-8"))

        # computeCacheKey's replacer array currently strips all nested input keys.
        # Invalidate that one key for each case, then preserve its fresh response by case id.
        for path in ROOT.glob("[0-9a-f]" * 64 + ".json"):
            path.unlink()
        run = subprocess.run(
            [
                "node", str(CLI), "simulate", "--input", str(input_path),
                "--cache-dir", str(ROOT), "--min-delay-ms", "2000", "--json",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        response = json.loads(run.stdout)
        if response.get("ok") is not True or response.get("cached") is not False:
            raise RuntimeError(f"{case_id}: expected a fresh successful AEAT capture")
        expected_applied = exact_input["casillas"]
        if response.get("input_applied", {}).get("casillas") != expected_applied:
            raise RuntimeError(f"{case_id}: requested casillas were not all applied")

        cache_files = list(ROOT.glob("[0-9a-f]" * 64 + ".json"))
        if len(cache_files) != 1:
            raise RuntimeError(f"{case_id}: expected exactly one CLI cache file, got {len(cache_files)}")
        cache_file = cache_files[0]
        response_bytes = cache_file.read_bytes()
        response_path = ROOT / f"{case_id}.response.json"
        response_path.write_bytes(response_bytes)
        cache_file.unlink()  # do not leave a colliding key that could serve the wrong case
        parsed = json.loads(response_bytes)
        resumen = parsed.get("resumen", {})
        key_values = {}
        for code, label in KEY_LABELS.items():
            if label not in resumen:
                raise RuntimeError(f"{case_id}: official summary lacks {label!r}")
            key_values[code] = cents(resumen[label])

        entries.append({
            "case_id": case_id,
            "input": exact_input,
            "input_file": input_path.name,
            "cache_key": cache_file.stem,
            "response_file": response_path.name,
            "response_sha256": hashlib.sha256(response_bytes).hexdigest(),
            "captured_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "endpoint_url": URL,
            "casillas_cents": key_values,
        })
        print(f"captured {case_id}: {key_values}", flush=True)

    manifest = {
        "schema_version": 1,
        "simulator": "AEAT Renta WEB Open 2025 (PARE-RW25)",
        "capture_date_utc": datetime.now(timezone.utc).date().isoformat(),
        "minimum_delay_ms": 2000,
        "cache_directory": "tests/golden_aeat/rwo_2025_cache",
        "case_count": len(entries),
        "cases": entries,
        "casilla_extraction": {
            "method": "Values are read from the official response's named resumen fields and mapped to Modelo 100 2025 casilla codes; response.casillas is empty in the current CLI parser.",
            "official_form": "https://www.hacienda.gob.es/sgt/normativadoctrina/proyectos/26012026-anexo-i-y-ii-renta-2025.pdf",
            "labels": KEY_LABELS,
        },
        "cache_key_limitation": (
            "The current computeCacheKey uses JSON.stringify(payload, Object.keys(payload).sort()), "
            "which omits nested input fields. All cases therefore have the same CLI cache_key. "
            "This harness deletes that one cache entry immediately before each sequential request "
            "saves each fresh response as <case_id>.response.json, then removes the transient colliding cache file. Rerun this harness to reproduce."
        ),
        "lever_coverage": {
            "palancas_fiscales": {
                "covered": [],
                "reason": "Este lote solo activa escenarios de rendimientos del trabajo, gastos de Seguridad Social, territorio y frontera de la reducción del art. 20. No se afirma evidencia de ninguna de las ocho palancas enumeradas en engine/levers.py.",
                "covered_facts": [
                    "Galicia/Madrid",
                    "16.000/16.000,01/30.000/65.000 euros de retribuciones",
                    "gastos de Seguridad Social de 0 y 1.950 euros a 30.000 euros en Madrid",
                ],
                "not_covered": {
                "joint_filing": "individual flag exists, but no spouse/unit-family input workflow in cli.ts",
                "minimum_allocation": "no descendant/ascendant input workflow; individual checkbox alone cannot express allocation",
                "loss_compensation_choice": "no loss carryforward or asset sale inputs",
                "reinvestment_exemption": "no transfer/reinvestment inputs",
                "pension_plan_contribution": "casillas generic route exists, but the client has no dedicated pension popup mapping/validation; no pension case was claimed",
                "flexible_compensation": "no benefit-in-kind / employer compensation input workflow",
                "pre2013_mortgage_amortization": "no mortgage/transitional entitlement workflow",
                "tax_loss_harvesting": "no asset transfer/reacquisition inputs",
            },
            "additional_zk_client_workflows_needed": [
                "joint filing: spouse/second declarant fields and complete unit-family submission flow",
                "descendants/minimum allocation: family-member and custody/dependency popup fields, including allocation indicators",
                "pension: pension contribution and reduction popup fields with explicit casilla IDs",
                "loss/reinvestment/mortgage: asset transaction, reinvestment, mortgage and pre-2013 eligibility popups",
                "flexible compensation: in-kind compensation / exempt benefit widgets and required employer facts",
                ],
            },
        },
    }
    (ROOT / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
