---
title: "From Technical Post to Reproducible Preprint: Evaluating Quod with Statistical Rigor in Catala 1.3.2"
description: "How we turned scattered December 2026 Quod reports into a unified reproducible artifact at commit 6d00fddd: 798 symbolic scopes, 15-module mutation testing (W1–W6), blind no-LLM compiler evaluation on 40 unseen statutes, and an honest 2026 external validation boundary."
date: 2026-12-22
draft: true
note: "Staged draft inside quod (paper/portfolio_draft/). Does not modify PabloPC05/portfolio or PRs #1, #2, or #3."
---

## Why an Honest Blog Post Is Not Yet an Academic Paper

Our initial technical retrospective on **Quod** (formalizing Spanish tax law for tax year 2026 in Catala 1.3.2) established a clear core thesis: the engine matched thousands of tax calculations to the cent across OCaml, Python, and C, yet no tested automated pipeline achieved verifiable, autonomous legal sufficiency on unseen statutes.

Upgrading that retrospective into a **reproducible academic preprint and artifact** required closing five concrete gaps:

1. **Unified base commit (`6d00fddd`) and provenance manifest (`MANIFEST.json`):** explicitly separating Git-reproducible runs from preserved records.
2. **Expanded local deterministic measurements + statistical rigor:** multi-module stratified mutation testing (15 modules across W1–W6), a complete 798-scope symbolic scan, 3-backend parity verification, and a preregistered blind evaluation (`QUOD-PROTO-2026-P40`, $N=40$ unseen articles, SHA-256 `195cb857`) with 95% Wilson/Clopper-Pearson CIs, exact McNemar/Fisher tests, and statistical power analysis.
3. **Tax-year-locked external validation boundary (`validado_aeat: 0`):** a parameterized harness (`--year 2026 --ref`) that blocks cross-year contamination (never attributing 2025 Renta WEB Open pilot results to Quod 2026).
4. **Normalized cost and human effort accounting (`costs.csv`):** recording real token, turn, wall, and compute logs while leaving unverified tariffs as `null` and retrospective human hours as `N/A`.
5. **Verified related work:** 23 peer-reviewed / primary references verified by DOI/URL across Rules as Code, microsimulation, software verification, and LLM law-to-code.

## Four New Unified Local Measurements (`6d00fddd`)

- **Complete symbolic scan:** `798/798` scopes (`362` modules, `285.9 s`, `0` errors) — **`0` reproduced priority conflicts**, `692` clean (`86.7%`), `78` `undefined_variable`, `27` `unsupported`, `1` conflict `hypothesis`.
- **Stratified multi-module mutation testing (15 modules, W1–W6):** **`215/228` scored mutants killed** (`94.3%`, 95% Wilson CI `[90.5, 96.6]%`, `0` invalid, `2` documented internal exceptions, **`13` real surviving mutants**). Crucially, boundary **`comparador` mutations dropped to `17/23` (`73.9%`)** — below the 80% global gate — exposing concrete test blind spots invisible in the single-module `Lsc_legal_reserve` pilot.
- **Multi-backend parity:** **`1,032` `#[test]` cases** across `27` Coder+Oracle test files exited `0` identically on OCaml (`15.3 s`), Python (`6.7 s`), and C (`22.5 s`).
- **Frozen no-LLM compiler on unseen `P40` (`N=40`):** **`0/40` complete articles** (95% Clopper-Pearson CI `[0.0, 8.8]%`), `1/40` partial emission (`P40-01`) which passed `catala typecheck` via our editorial-note packaging fix (`packaging.py`). Fisher exact comparison against the historical adapted set (`4/8`) confirms severe grammar overfitting (`p = 0.00035`).

## What Remains Open (External Dependencies & Budget Gates)

- **LLM arms on `P40`:** `luna_runner.py` is tested and ready with homogeneous JSONL telemetry and an explicit `--allow-llm-api` budget gate; paid LLM runs await explicit budget approval.
- **Official 2026 IRPF external validation:** blocked until AEAT releases *Renta WEB Open 2026* in spring 2027 (5 same-year AEAT Manual Práctico IVA 2026 scenarios are already wired into the reference harness).
- **Public artifact release:** an anonymized, privacy-audited staging package (`paper/artifact/public_bundle/`, `0` privacy findings) is ready pending author sign-off.
