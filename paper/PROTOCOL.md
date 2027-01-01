# Preregistered Evaluation Protocol for Quod (Protocol v1.0)

- **Protocol ID:** `QUOD-PROTO-2026-P40`
- **Freeze Date:** `2026-12-22`
- **Base Repository Commit:** `6d00fddd950a1509b33ed0df5cabea0c7a1cb91e`
- **Sampling Seed:** `20261222` (`random.Random(20261222)` over lexicographically sorted `unit` IDs)
- **Frozen Sample File:** `paper/artifact/boe_compiler_clean/sample_preregistered.json`
- **Frozen Sample SHA-256:** `195cb857c85c8e36c54a0bf4bf4235bfbe7765c868a55a7fc2fb431e96a1bb98`
- **Frozen Deterministic Compiler (`compiler.py`) SHA-256:** `57223a2b6f32d0951cadbf1c0c8c78f333f7d8542a9065dee2985e1ad49eff89`

---

## 1. Objective and Research Questions

This protocol eliminates the three main methodological confounders present in Quod's December 2026 exploratory trials (`F50`, `F300`, `R20`, `A20`, `boe-compiler`, and `luna-ir`):

1. **No complexity-based routing:** every evaluated method (`deterministic_compiler`, `llm_structured_ir`, `llm_direct_catala`) MUST run on the **exact same 40 unseen articles** (`P40-01`..`P40-40`). Assigning simple articles to templates and complex articles to an LLM is forbidden.
2. **Strict disjointness from prior cohorts and reserved panels:** zero overlap with any article previously inspected, formalized, or included in reserved evaluation sets (`F50`, `F300`, `R20`, `A20`, `W0–W6`, `boe-compiler` dev/blind1/blind2, `luna-ir`). Consumed reserves (`F50`, `F300`, `R20`, `A20`) are NEVER opened, inspected, or reused.
3. **Clean packaging invariant:** BOE editorial blockquotes (`> <small>...</small>`, `> Téngase en cuenta...`) are sanitized by `paper/artifact/boe_compiler_clean/packaging.py` while preserving the original verbatim text SHA-256 and a 1:1 line-number map, removing the packaging defect documented in `luna-ir` (`36fcaa26`) and `A20`.

---

## 2. Sampling Universe, Exclusions, and Stratification

### 2.1 Verified Exclusion Lists
Before sampling, the following mutually checked exclusion sets were removed from all 2026 primary norms in `sources/MANIFEST.json` (excluding `snapshot_of`, `historical_of`, and unindexed `foral_official_pdf` norms, and excluding derogated articles and stubs `< 120` chars):

| Exclusion source | Count | Provenance / SHA-256 |
| :--- | ---: | :--- |
| Prior benchmark cohorts (`F50`, `F300`, `R20`, local pilots) | 453 | `docs/a20/excluded.json` (`059c6cd8`), SHA-256 `45bbd188c556359457bad2e3b94758e267909d9e4312d13ba79a2b499a9e141f` |
| `A20` public cohort | 20 | `docs/ensayos-2026/A20/public.json` (`informes/formalizacion-2026`), SHA-256 `27c36a116c87f2769f22665d09802d489df524773da08191f0c986f90fc6ac21` |
| Precepts linked in Quod `main` (`W0–W6`) | 687 | `docs/NORMATIVE_COVERAGE.json` (`inverse_index` at `6d00fddd`) |
| `boe-compiler` & `luna-ir` dev/blind articles | 13 | Public `selection.json`, `selection2.json`, Madrid/Andalucía dev, Asturias/Canarias/CLM |

### 2.2 Eligible Universe and Stratified Allocation (`N = 40`)
Across the remaining **4,844 unseen eligible 2026 articles**, each article is deterministically assigned to one of four mutually exclusive structural strata (checked in priority order):

| Stratum | Structural criterion | Eligible universe | With `>` editorial notes | Sampled (`seed=20261222`) |
| :--- | :--- | ---: | ---: | ---: |
| `S1_scale_table` | Contains numeric Markdown table (`^\| \d`) + scale/tariff/quota terminology | 29 | 17 (58.6%) | **10** (`P40-01`..`P40-10`) |
| `S2_rate_or_amount` | Contains percentages or euro amounts without explicit exception keywords | 178 | 87 (48.9%) | **10** (`P40-11`..`P40-20`) |
| `S3_conditional_exception` | Contains percentages/amounts AND exception/condition markers (`salvo`, `excepto`, `no obstante`, `siempre que`, `requisito`, `exclusión`) | 219 | 168 (76.7%) | **10** (`P40-21`..`P40-30`) |
| `S4_crossref_or_general` | Remaining statutory articles (cross-references, definitions, procedural rules) | 4,418 | 1,817 (41.1%) | **10** (`P40-31`..`P40-40`) |
| **Total** | | **4,844** | **2,089 (43.1%)** | **40** |

### 2.3 Sample Size Justification (Statistical Power)
Computed deterministically by `paper/artifact/stats.py`:
- At `N = 40` paired units, exact two-sided McNemar testing achieves **>80% power** (`alpha = 0.05`) to detect a large paired advantage (`p10 = 0.30, p01 = 0.05`, minimum `N = 39`; or `p10 = 0.35, p01 = 0.02`, minimum `N = 22`).
- For a zero-success observation (`0/40`), the exact 95% Clopper-Pearson upper bound tightens to **8.8%** (compared to **70.8%** for `0/3` in `luna-ir` and **41.0%** for `0/7` in `boe-compiler`).
- Detecting smaller paired differences (`p10 = 0.25, p01 = 0.05`) requires `N >= 55`; any null finding below that effect size must be reported as underpowered rather than evidence of equivalence.

---

## 3. Mandatory Separation of Outcomes (Anti-Conflation Rules)

Every evaluation run MUST record and report the following five dimensions **separately** (never collapsed into a single headline percentage):

1. **`first_attempt_pass` (1st blind attempt):** passes syntax, `catala typecheck`, and independent test oracle on turn 1 with zero retries, zero prompt edits, and zero manual fixes.
2. **`auto_repair_pass` (after automated repair):** passes after at most one automated diagnostic feedback turn in the same session, using compiler/oracle diagnostics only (never exposing hidden test expectations).
3. **`manual_reopen` (human intervention):** any manual edit, prompt change, contract re-freeze, or re-queuing after inspecting failures. Manual reopens NEVER count toward autonomous success rates.
4. **`tests_executed` vs `tests_planned`:** unexecuted tests (e.g., due to non-compiling candidates or abstentions) MUST be reported explicitly alongside pass counts; passing `29/29` executed tests when `88/117` did not execute is NOT `100%`.
5. **`strict_legal_credit` (full legal sufficiency):** boolean awarded ONLY when an independent blind audit verifies that (a) no essential statutory condition was collapsed into an unverified `conditions_met` boolean, (b) external cross-references and effective dates for tax year 2026 are explicitly handled or formally scoped, (c) multi-backend parity (OCaml/Python/C) holds, and (d) rounding follows ADR 003 §3.d (single final conversion from `decimal` to `money`).

---

## 4. Homogeneous JSONL Telemetry Schema

All future runs (`paper/artifact/boe_compiler_clean/luna_runner.py` and external harnesses) MUST emit one JSON object per `(run_id, sample_id, route)` with the exact fields below:

```json
{
  "run_id": "string",
  "sample_id": "P40-01",
  "unit": "CCAA_ARAGON:2026:art-131-1",
  "stratum": "S1_scale_table",
  "route": "deterministic_compiler | llm_structured_ir | llm_direct_catala",
  "model": "string | null",
  "prep_s": 0.001,
  "run_s": 0.005,
  "repair_s": 0.0,
  "audit_s": null,
  "human_review_s": null,
  "input_tokens": 0,
  "output_tokens": 0,
  "cost_eur": null,
  "first_attempt_pass": false,
  "auto_repair_pass": false,
  "manual_reopen": false,
  "tests_executed": 0,
  "tests_planned": 0,
  "strict_legal_credit": false,
  "status": "complete_syntax | emitted_partial | no_code | passed | failed | rejected",
  "failure_reason": "string | null",
  "compiler_status": "complete | partial | null",
  "emitted_catala": false,
  "typecheck_ok": null,
  "editorial_lines_sanitized": 2
}
```

### Cost and Human Time Accounting Rules
- `cost_eur` MUST be `null` unless computed from a verified, dated provider price schedule stored alongside the run artifact (or `0.0` for purely local deterministic execution with no API calls; electricity is explicitly noted as unmeasured).
- `human_review_s` MUST be measured prospectively via wall-clock timer during human audit; retrospective estimates are forbidden (`null` / `N/A`).

---

## 5. Execution Status of Preregistered Routes

| Route | Status at 2026-12-22 | Budget / Dependency Gate |
| :--- | :--- | :--- |
| `deterministic_compiler` (frozen `57223a2b`) | **Executed locally on all 40/40 units** (`compiler_blind_sample.json`) | None (0 EUR, purely deterministic) |
| `llm_structured_ir` | **Runner, sanitizer, schema & tests ready; execution PENDING** | Requires explicit `--allow-llm-api` budget approval |
| `llm_direct_catala` | **Runner, sanitizer, validator & tests ready; execution PENDING** | Requires explicit `--allow-llm-api` budget approval |
