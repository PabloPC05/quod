# Quod 2026 — Public Evaluation Artifact Bundle (Staging)

This anonymized, self-contained bundle is staged for artifact evaluation pending author publication approval. It contains:

- `MANIFEST.json`: exact commit hashes, SHA-256 digests, toolchain versions (Catala 1.3.2, Clerk 1.3.2, Nix, Python), and reproducibility classification (`reproducible_from_git` vs `preserved_record_only`).
- `PROTOCOL.md`: frozen preregistered evaluation protocol (`QUOD-PROTO-2026-P40`, seed `20261222`, sample SHA-256 `195cb857...`).
- `stats.py`: zero-dependency statistical inference (Wilson & Clopper-Pearson 95% CIs, exact McNemar & Fisher tests, power analysis).
- `costs.csv`: normalized telemetry from December 2026 trials (`cost_eur=null` where unverified; retrospective human time=`N/A`).
- `boe_compiler_clean/`: frozen no-LLM compiler (`57223a2b`), editorial-note packaging fix (`packaging.py`), unified paired runner (`luna_runner.py`), frozen 40-article stratified unseen sample (`sample_preregistered.json`), and unit tests.
- `external_validation/`: same-year parameterized external validation harness (`--year 2026 --ref <file>`), 5 official AEAT Manual Práctico IVA 2026 scenarios, and separate 2025 harness control summary.
- `results/`: verified JSON/JSONL/LaTeX outputs from the unified base commit (`6d00fddd`): 15-module mutation testing, 798-scope symbolic scan, P40 blind compiler evaluation, 3-backend parity (OCaml/Python/C), and statistical summary.

## Strict Exclusions
- No private credentials, local machine paths, personal data, or raw internal conversation logs.
- No consumed reserved benchmark datasets (`F50`, `F300`, `R20`, `A20`).

## Quick Verification
```sh
python3 stats.py > /dev/null
python3 -m unittest discover -s boe_compiler_clean/tests -v
python3 -m unittest discover -s external_validation/tests -v
```
