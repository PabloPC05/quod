# External Validation Harness (`--year 2026 --ref <file>`)

This directory implements the same-year external validation boundary for Quod.

## Core Rule: Zero Cross-Year Attribution
`harness.py` strictly checks `row["year"] == args.year` on every reference scenario and exits with code `2` if any scenario comes from a different tax year. Results from the 2025 Renta WEB Open pilot (`pilot_2025_summary.json`) are kept strictly separate as a **harness control study on a different tax year** and are never attributed to Quod 2026.

## Usage

Inspect a same-year 2026 reference file without candidate outputs:
```sh
python3 paper/artifact/external_validation/harness.py \
  --year 2026 \
  --ref paper/artifact/external_validation/ref_aeat_iva_2026.jsonl
```

Compare a candidate JSONL output (one JSON line per case: `{"id": "...", "boxes": {"0545": 25000}, "unsupported": []}`) against a future official Renta WEB 2026 reference file:
```sh
python3 paper/artifact/external_validation/harness.py \
  --year 2026 \
  --ref /path/to/renta_web_2026_official.jsonl \
  --candidate /path/to/quod_2026_outputs.jsonl \
  --out paper/artifact/results/external_2026_report.json
```

Exit codes:
- `0`: all boxes across all scenarios match to the exact EUR cent (zero mismatches, zero unsupported boxes), or reference-only inspection succeeded.
- `1`: at least one mismatch, unsupported box, or missing scenario (`official_pass: false`).
- `2`: invalid input or **cross-year contamination** (`row.year != --year`).

## Current 2026 External Validation Status (as of 2026-12-22)

1. **IRPF 2026 (`Renta WEB 2026`, Modelo 100): EXTERNALLY BLOCKED (`validado_aeat = 0`).** The Spanish Tax Agency (AEAT) publishes Renta WEB Open and the *Manual Práctico de Renta* for tax year 2026 during the spring 2027 filing campaign.
2. **IVA 2026 (`Manual_IVA_2026.pdf`, ed. 30/09/2026): SAME-YEAR REFERENCE AVAILABLE (5 scenarios, 45 boxes), END-TO-END ADAPTER PENDING.** Packaged in `ref_aeat_iva_2026.jsonl`; individual LIVA Catala modules exist in `src/iva/2026/`, but no end-to-end Modelo 303 box-level orchestrator currently binds all 45 boxes, so `validado_aeat` remains `0`.
3. **EUROMOD 2026 (`J2.54+`): PARAMETER CONSISTENCY ONLY (`official_credit = false`).** `quod-bench` checked 2,500 Madrid + 2,500 Galicia regional profiles against EUROMOD 2026 policy parameter sheets with 0 errors, which checks scale parameter alignment rather than official AEAT tax return liquidation.
4. **Renta WEB Open 2025 (control study in different year):** Documented separately in `pilot_2025_summary.json` (`quod-ocaml/python/c` marked `not_applicable` on 2025; standalone 2025 reference implementations scored 350/350 for `tabla-2025`/`tramos-2025` and 348/350 with max 1-cent discrepancy on box `0546` for `redondeo-final-2025`).
