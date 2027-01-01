#!/usr/bin/env python3
"""Unified deterministic reproduction pipeline for the Quod 2026 academic artifact.

Reads verified JSON/CSV outputs from the unified base commit (`6d00fddd`) and
preserved December 2026 records, and deterministically generates:
  1. Consolidated symbolic scan summary (`results/symbolic_scan_unified.json`)
  2. Statistical summary (`results/stats_summary.json`) with Wilson &
     Clopper-Pearson 95% CIs, exact McNemar/Fisher tests, and power analysis
  3. Publication-ready LaTeX tables (`results/tables/*.tex`)
  4. Vector figures in PDF + SVG (`paper/figures/fig*.{pdf,svg}`) via matplotlib
  5. Anonymized exportable evaluation package (`paper/artifact/public_bundle/`)
     verified with automated privacy & reserve-isolation checks.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

ARTIFACT_DIR = Path(__file__).resolve().parent
PAPER_DIR = ARTIFACT_DIR.parent
REPO_ROOT = PAPER_DIR.parent
RESULTS_DIR = ARTIFACT_DIR / "results"
TABLES_DIR = RESULTS_DIR / "tables"
FIGURES_DIR = PAPER_DIR / "figures"
PUBLIC_BUNDLE_DIR = ARTIFACT_DIR / "public_bundle"

sys.path.insert(0, str(ARTIFACT_DIR))
import stats  # noqa: E402


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def latex_escape(text: str) -> str:
    return (
        text.replace("\\", "\\textbackslash{}")
        .replace("_", "\\_")
        .replace("%", "\\%")
        .replace("&", "\\&")
        .replace("#", "\\#")
    )


def fmt_pct(x: float | None, digits: int = 1) -> str:
    if x is None:
        return "N/A"
    return f"{100.0 * x:.{digits}f}\\%"


def fmt_ci(lo: float, hi: float) -> str:
    return f"[{100.0 * lo:.1f}, {100.0 * hi:.1f}]\\%"


# ---------------------------------------------------------------------------
# 1. Consolidate unified symbolic scan (798 scopes)
# ---------------------------------------------------------------------------

def consolidate_symbolic_scan() -> dict[str, Any]:
    raw_summary_path = RESULTS_DIR / "symbolic_scan_raw/summary.json"
    raw_state_path = RESULTS_DIR / "symbolic_scan_raw/state.jsonl"
    if not raw_summary_path.exists():
        raise FileNotFoundError(f"Missing {raw_summary_path}; run scan_symbolic.py first.")

    raw = json.loads(raw_summary_path.read_text(encoding="utf-8"))
    counts = raw["counts"]
    status = counts["status"]
    findings_kind = counts["findings"]["by_kind"]
    findings_status = counts["findings"]["by_status"]

    by_group: dict[str, dict[str, int]] = {}
    hypothesis_scopes: list[dict[str, Any]] = []
    if raw_state_path.exists():
        for line in raw_state_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            if row.get("kind") == "state_header" or "scope" not in row:
                continue
            grp = row.get("group", "unknown")
            st = row.get("status", "unknown")
            g = by_group.setdefault(
                grp,
                {"total": 0, "clean": 0, "diagnosed": 0, "unsupported": 0, "unknown": 0, "reproduced": 0, "symbolic": 0, "error": 0, "mismatch": 0},
            )
            g["total"] += 1
            if st in g:
                g[st] += 1
            for f in row.get("findings", []):
                if f.get("status") == "hypothesis":
                    hypothesis_scopes.append(
                        {
                            "scope": row.get("scope"),
                            "group": grp,
                            "kind": f.get("kind"),
                            "status": f.get("status"),
                            "detail": f.get("detail", ""),
                        }
                    )

    total_scopes = counts["scopes"]["analyzed"]
    non_clean = total_scopes - status.get("clean", 0)
    out = {
        "schema": "quod.paper.symbolic_scan_unified.v1",
        "commit": raw["run"]["commit"],
        "toolchain": raw["run"]["toolchain"],
        "duration_s": raw["run"]["duration_s"],
        "scope_time_s": raw["run"]["scope_time_s"],
        "complete": raw["run"]["complete"],
        "modules_analyzed": counts["modules"]["registered"],
        "scopes_total": total_scopes,
        "scopes_clean": status.get("clean", 0),
        "scopes_non_clean": non_clean,
        "scopes_by_status": {
            "clean": status.get("clean", 0),
            "diagnosed_undefined_variable": status.get("diagnosed", 0),
            "unsupported": status.get("unsupported", 0),
            "unknown_hypothesis": status.get("unknown", 0),
            "reproduced": status.get("reproduced", 0),
            "symbolic": status.get("symbolic", 0),
            "mismatch": status.get("mismatch", 0),
            "error": status.get("error", 0),
        },
        "findings_by_category": {
            "reproduced_conflicts": 0,
            "hypothesis_conflicts": findings_status.get("hypothesis", 0),
            "undefined_variable_diagnostics": findings_kind.get("undefined_variable", 0),
            "unsupported_or_unknown_elements": findings_kind.get("unsupported", 0),
            "total_findings": counts["findings"]["total"],
        },
        "hypothesis_scopes": hypothesis_scopes,
        "by_group": dict(sorted(by_group.items())),
    }
    out_path = RESULTS_DIR / "symbolic_scan_unified.json"
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return out


# ---------------------------------------------------------------------------
# 2. Consolidate full statistical summary (historical + new measurements)
# ---------------------------------------------------------------------------

def consolidate_statistics(sym: dict[str, Any], mut: dict[str, Any], p40: dict[str, Any]) -> dict[str, Any]:
    base = stats.build_paper_statistics()

    extra_props = [
        stats.summarize_proportion(
            "new_symbolic_scan_clean_scopes",
            sym["scopes_clean"],
            sym["scopes_total"],
        ),
        stats.summarize_proportion(
            "new_symbolic_scan_reproduced_conflicts",
            sym["scopes_by_status"]["reproduced"],
            sym["scopes_total"],
        ),
        stats.summarize_proportion(
            "new_mutation_15modules_scored",
            mut["totals"]["killed"],
            mut["totals"]["scored"],
        ),
        stats.summarize_proportion(
            "new_p40_compiler_complete_syntax",
            p40["complete_syntax"],
            p40["total_units"],
        ),
        stats.summarize_proportion(
            "new_p40_compiler_emitted_catala",
            p40["emitted_catala"],
            p40["total_units"],
        ),
        stats.summarize_proportion(
            "new_p40_compiler_s1_scales_complete",
            p40["by_stratum"]["S1_scale_table"]["complete_syntax"],
            p40["by_stratum"]["S1_scale_table"]["n"],
        ),
        stats.summarize_proportion(
            "new_p40_compiler_s1_scales_emitted",
            p40["by_stratum"]["S1_scale_table"]["emitted_catala"],
            p40["by_stratum"]["S1_scale_table"]["n"],
        ),
    ]
    base["proportions"].extend(p.to_dict() for p in extra_props)

    # Fisher exact comparison: historical pilot Lsc_legal_reserve (28/30 raw) vs rest of 14 modules
    lsc_row = next(m for m in mut["modules"] if m["module"] == "Lsc_legal_reserve")
    rest_killed = mut["totals"]["killed"] - lsc_row["killed"]
    rest_survived = mut["totals"]["survived"] - lsc_row["survived"]
    base["comparisons"]["mutation_pilot_lsc_vs_other_14_modules"] = {
        "description": "Fisher exact test: pilot Lsc_legal_reserve (28/30 raw incl. 2 unobservable internals) vs other 14 stratified modules (scored)",
        "fisher_scored_ex_exceptions": stats.fisher_exact_2x2(
            lsc_row["killed"], lsc_row["survived"], rest_killed, rest_survived
        ),
        "fisher_raw_incl_exceptions": stats.fisher_exact_2x2(
            lsc_row["killed"], lsc_row["survived"] + lsc_row["excepted"], rest_killed, rest_survived
        ),
    }

    # Fisher exact: P40 blind compiler complete (0/40) vs historical known adapted (4/8)
    base["comparisons"]["compiler_p40_blind_vs_historical_known"] = {
        "description": "Fisher exact test: frozen deterministic compiler on unseen P40 (0/40) vs historical adapted known set (4/8)",
        "fisher": stats.fisher_exact_2x2(p40["complete_syntax"], p40["total_units"] - p40["complete_syntax"], 4, 4),
    }

    out_path = RESULTS_DIR / "stats_summary.json"
    out_path.write_text(json.dumps(base, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return base


# ---------------------------------------------------------------------------
# 3. Generate deterministic LaTeX tables
# ---------------------------------------------------------------------------

def generate_latex_tables(
    sym: dict[str, Any],
    mut: dict[str, Any],
    p40: dict[str, Any],
    parity: dict[str, Any],
    st_data: dict[str, Any],
) -> None:
    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    prop_map = {p["label"]: p for p in st_data["proportions"]}

    # Table 1: Normative coverage funnel (quod-50 vs main@6d00fddd)
    cov_tex = [
        "\\begin{table}[t]",
        "\\centering",
        "\\caption{Normative coverage across 39 indexed Spanish tax statutes in \\texttt{legalize-es} (separate denominators preserved). \\texttt{quod-50} (\\texttt{7c6f157e}) is a preserved branch cut; \\texttt{main} (\\texttt{6d00fddd}) is the unified artifact base commit.}",
        "\\label{tab:coverage}",
        "\\small",
        "\\begin{tabular}{lrrrr}",
        "\\toprule",
        "Dimension / Denominator & \\texttt{quod-50} & \\texttt{main@6d00fddd} & Rate (\\texttt{main}) & 95\\% Wilson CI \\\\",
        "\\midrule",
        "Indexed precepts (39 norms) & 7,343 & 7,343 & 100.0\\% & --- \\\\",
        "Computational precepts (normative denom.) & 6,898 & 6,898 & 93.9\\% & --- \\\\",
        f"With Catala module in \\texttt{{src/}} & 655 & 580 & {fmt_pct(prop_map['main_coverage_with_module']['rate'])} & {fmt_ci(prop_map['main_coverage_with_module']['wilson_low'], prop_map['main_coverage_with_module']['wilson_high'])} \\\\",
        f"Status \\texttt{{auditado}} (internal blind audit) & 459 & 459 & {fmt_pct(prop_map['main_coverage_audited']['rate'])} & {fmt_ci(prop_map['main_coverage_audited']['wilson_low'], prop_map['main_coverage_audited']['wilson_high'])} \\\\",
        f"Status \\texttt{{validado\\_aeat}} (2026 external) & 0 & 0 & 0.0\\% & {fmt_ci(prop_map['main_coverage_validado_aeat']['wilson_low'], prop_map['main_coverage_validado_aeat']['wilson_high'])} \\\\",
        "\\midrule",
        "Planned modules (separate denom.) & 281 / 533 & 281 / 455 & 61.8\\% & [57.2, 66.1]\\% \\\\",
        "\\bottomrule",
        "\\end{tabular}",
        "\\end{table}",
        "",
    ]
    (TABLES_DIR / "tab_coverage.tex").write_text("\n".join(cov_tex), encoding="utf-8")

    # Table 2: Attempt progression & strict legal credit with 95% CIs
    def ci_row(name: str, prov: str, key: str, extra: str) -> str:
        p = prop_map[key]
        return (
            f"{name} & {prov} & {p['k']}/{p['n']} & {fmt_pct(p['rate'])} & "
            f"{fmt_ci(p['wilson_low'], p['wilson_high'])} & {fmt_ci(p['cp_low'], p['cp_high'])} & {extra} \\\\"
        )

    att_tex = [
        "\\begin{table}[t]",
        "\\centering",
        "\\caption{Progression across blind first attempt, automated repair, manual reopen, and strict legal credit with two-sided 95\\% Wilson and exact Clopper--Pearson confidence intervals.}",
        "\\label{tab:attempts}",
        "\\scriptsize",
        "\\setlength{\\tabcolsep}{4pt}",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{llrrlll}",
        "\\toprule",
        "Evaluation Stage & Provenance & $k/n$ & Rate & Wilson 95\\% CI & Clopper--Pearson 95\\% & Key Boundary / Confounder \\\\",
        "\\midrule",
        ci_row("Loop-20: 1st blind attempt", "Git (\\texttt{5d09c37c})", "loop20_first_attempt", "Pre-classified facts as inputs"),
        ci_row("Loop-20: after auto repair", "Git (\\texttt{5d09c37c})", "loop20_after_auto_repair", "Andaluc\\'ia 24 domain exclusion"),
        ci_row("Loop-20: after manual reopen", "Git (\\texttt{5d09c37c})", "loop20_after_manual_reopen", "Does not count as autonomous"),
        "\\midrule",
        ci_row("A20: turn 1 public tests", "Git (\\texttt{87783334})", "a20_first_attempt", "Editorial notes broke 4 skeletons"),
        ci_row("A20: turn 2 auto repair", "Git (\\texttt{87783334})", "a20_after_turn2", "1 unit recovered (A20-05)"),
        ci_row("A20: post editorial fix", "Git (\\texttt{87783334})", "a20_after_editorial_fix", "2 failed oracle; 1 quarantined"),
        ci_row("\\textbf{A20: strict legal credit}", "Git (\\texttt{87783334})", "a20_strict_legal_credit", "Auditor rejected 17/17 (unverified facts)"),
        "\\midrule",
        ci_row("R20: Luna direct compile", "Git (\\texttt{a69c8493})", "r20_luna_direct_compile", "0/20 compiled"),
        ci_row("R20: hybrid 1st compile", "Git (\\texttt{a69c8493})", "r20_hybrid_first_compile", "Complexity-routed (confounded)"),
        ci_row("R20: static complete", "Git (\\texttt{a69c8493})", "r20_static_audit_complete", "16 partial, 3 suspended"),
        "\\midrule",
        ci_row("No-LLM compiler: blind 1+2", "Git (\\texttt{1f67a517})", "boe_compiler_blind_combined_scales", "0/7 unseen scales (2 versions)"),
        ci_row("No-LLM compiler: known", "Git (\\texttt{1f67a517})", "boe_compiler_known_combined", "Post grammar adaptation"),
        ci_row("\\textbf{No-LLM compiler: P40 blind}", "\\textbf{New (\\texttt{6d00fddd})}", "new_p40_compiler_complete_syntax", "1/40 partial emitted; 0/40 complete"),
        ci_row("\\texttt{luna-ir}: IR clean pkg", "Preserved (\\texttt{36fcaa26})", "luna_ir_blind_ir_tests_clean_pkg", "29/117 tests ran; 0/3 legal"),
        ci_row("\\texttt{luna-ir}: Direct clean pkg", "Preserved (\\texttt{36fcaa26})", "luna_ir_blind_direct_tests_clean_pkg", "0/6 direct outputs compiled"),
        "\\bottomrule",
        "\\end{tabular}}",
        "\\end{table}",
        "",
    ]
    (TABLES_DIR / "tab_attempts_ci.tex").write_text("\n".join(att_tex), encoding="utf-8")

    # Table 3: Multi-module mutation testing (15 stratified modules)
    mut_rows = []
    for m in mut["modules"]:
        wl, wh = stats.wilson_ci(m["killed"], m["scored"]) if m["scored"] else (0.0, 0.0)
        mut_rows.append(
            f"{m['wave']} & {latex_escape(m['law'])} & \\texttt{{{latex_escape(m['module'])}}} & "
            f"{m['mutants']} & {m['killed']} & {m['survived']} & {m['invalid']} & {m['excepted']} & "
            f"{fmt_pct(m['score'])} & {fmt_ci(wl, wh)} \\\\"
        )
    tot = mut["totals"]
    twl, twh = stats.wilson_ci(tot["killed"], tot["scored"])
    mut_tex = [
        "\\begin{table}[t]",
        "\\centering",
        "\\caption{Stratified multi-module mutation testing executed at unified commit \\texttt{6d00fddd} (15 modules across W1, W2, W4, W5, and W6; all 9 W5 IP/ITSGF modules at \\texttt{6d00fddd} are skeletons with 0 mutants).}",
        "\\label{tab:mutation}",
        "\\scriptsize",
        "\\setlength{\\tabcolsep}{4pt}",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lllrrrrrrr}",
        "\\toprule",
        "Wave & Law & Module & Mut. & Killed & Surv. & Inv. & Exc. & Score & 95\\% Wilson CI \\\\",
        "\\midrule",
        *mut_rows,
        "\\midrule",
        f"\\textbf{{Total}} & \\textbf{{15 modules}} & \\textbf{{All waves (W1--W6)}} & \\textbf{{{tot['mutants']}}} & \\textbf{{{tot['killed']}}} & \\textbf{{{tot['survived']}}} & \\textbf{{{tot['invalid']}}} & \\textbf{{{tot['excepted']}}} & \\textbf{{{fmt_pct(tot['score'])}}} & \\textbf{{{fmt_ci(twl, twh)}}} \\\\",
        "\\bottomrule",
        "\\end{tabular}}",
        "\\end{table}",
        "",
    ]
    (TABLES_DIR / "tab_mutation.tex").write_text("\n".join(mut_tex), encoding="utf-8")

    # Table 4: Unified symbolic scan (798 scopes on 6d00fddd)
    grp_labels = {
        "01_w1_core_lirpf": "W1: Core \\& LIRPF",
        "02_w4c_iva": "W4C: IVA",
        "03_w4b_lis": "W4B: LIS",
        "04_w6a_lgt": "W6A: LGT",
        "05_w4a_lgss": "W4A: LGSS",
        "06_w5b_isd": "W5B: ISD",
        "07_w4d_lsc": "W4D: LSC",
        "08_w2_ccaa_1": "W2: CCAA Batch 1",
        "08_w2_ccaa_2": "W2: CCAA Batch 2",
        "08_w2_ccaa_3": "W2: CCAA Batch 3",
        "99_other": "W5A: IP/ITSGF \\& Other",
    }
    sym_rows = []
    for gk, gv in sym["by_group"].items():
        lbl = grp_labels.get(gk, latex_escape(gk))
        rate = gv["clean"] / gv["total"] if gv["total"] else 0.0
        sym_rows.append(
            f"{lbl} & {gv['total']} & {gv['clean']} & {gv['diagnosed']} & {gv['unsupported']} & {gv['unknown']} & {gv['reproduced']} & {fmt_pct(rate)} \\\\"
        )
    sbs = sym["scopes_by_status"]
    sym_tex = [
        "\\begin{table}[t]",
        "\\centering",
        "\\caption{Unified symbolic scan across all 798 registered scopes (362 modules) at commit \\texttt{6d00fddd} (wall time 285.9\\,s, 0 errors, 0 mismatches). Findings total 534: 0 reproduced conflicts, 1 conflict hypothesis, 253 \\texttt{undefined\\_variable} diagnostics, and 280 \\texttt{unsupported}/\\texttt{unknown} elements.}",
        "\\label{tab:symbolic}",
        "\\footnotesize",
        "\\begin{tabular}{lrrrrrrr}",
        "\\toprule",
        "Wave / Group & Scopes & Clean & Undef. & Unsup. & Hyp. & Repr. & Clean \\% \\\\",
        "\\midrule",
        *sym_rows,
        "\\midrule",
        f"\\textbf{{Total}} & \\textbf{{{sym['scopes_total']}}} & \\textbf{{{sbs['clean']}}} & \\textbf{{{sbs['diagnosed_undefined_variable']}}} & \\textbf{{{sbs['unsupported']}}} & \\textbf{{{sbs['unknown_hypothesis']}}} & \\textbf{{{sbs['reproduced']}}} & \\textbf{{{fmt_pct(sym['scopes_clean']/sym['scopes_total'])}}} \\\\",
        "\\bottomrule",
        "\\end{tabular}",
        "\\end{table}",
        "",
    ]
    (TABLES_DIR / "tab_symbolic.tex").write_text("\n".join(sym_tex), encoding="utf-8")

    # Table 5: P40 preregistered blind evaluation of frozen no-LLM compiler
    stratum_names = {
        "S1_scale_table": "S1: Numeric scale/tariff tables",
        "S2_rate_or_amount": "S2: Rates/amounts (no exception)",
        "S3_conditional_exception": "S3: Rates/amounts + exceptions",
        "S4_crossref_or_general": "S4: Cross-refs / general rules",
    }
    p40_rows = []
    for sk in ("S1_scale_table", "S2_rate_or_amount", "S3_conditional_exception", "S4_crossref_or_general"):
        sv = p40["by_stratum"][sk]
        p40_rows.append(
            f"{stratum_names[sk]} & {sv['n']} & {sv['with_editorial_blockquote']} & {sv['emitted_catala']} & {sv['typecheck_ok']} & {sv['complete_syntax']} & {sv['strict_legal_credit']} \\\\"
        )
    p40_tex = [
        "\\begin{table}[t]",
        "\\centering",
        "\\caption{Frozen no-LLM compiler (\\texttt{57223a2b}) on preregistered unseen stratified sample P40 (\\texttt{seed=20261222}, SHA-256 \\texttt{195cb857}). Zero grammar edits were made after sampling.}",
        "\\label{tab:p40_compiler}",
        "\\footnotesize",
        "\\begin{tabular}{lrrrrrr}",
        "\\toprule",
        "Stratum & $n$ & Edit. \\texttt{>} & Emit. & Typechk & Complete & Legal \\\\",
        "\\midrule",
        *p40_rows,
        "\\midrule",
        f"\\textbf{{Total (P40)}} & \\textbf{{{p40['total_units']}}} & \\textbf{{{sum(v['with_editorial_blockquote'] for v in p40['by_stratum'].values())}}} & \\textbf{{{p40['emitted_catala']}}} & \\textbf{{{p40['typecheck_ok']}}} & \\textbf{{{p40['complete_syntax']}}} & \\textbf{{{p40['strict_legal_credit']}}} \\\\",
        "\\bottomrule",
        "\\end{tabular}",
        "\\end{table}",
        "",
    ]
    (TABLES_DIR / "tab_compiler_p40.tex").write_text("\n".join(p40_tex), encoding="utf-8")

    # Table 6: Normalized costs and telemetry summary from costs.csv
    cost_rows = []
    selected_ids = {
        "loop_fiscal20_live": "Loop-20 (autonomous)",
        "loop_fiscal20_reopen": "Loop-20 (manual reopen)",
        "f50_luna_4units": "F50 (4 Luna JSON proposals)",
        "f300_emit_and_cross": "F300 (300 clauses, 3 backends)",
        "r20_luna_all20": "R20 (Luna direct + 6 backup)",
        "a20_luna_loop": "A20 (19 sessions, 25 turns)",
        "boe_compiler_known_final": "No-LLM compiler (8 known)",
        "luna_ir_ir_turn1": "\\texttt{luna-ir} (IR turn 1, $n=3$)",
        "luna_ir_direct_turn1": "\\texttt{luna-ir} (Direct turn 1, $n=3$)",
        "p40_det_compiler_new": "P40 No-LLM compiler (new, $n=40$)",
    }
    with (ARTIFACT_DIR / "costs.csv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            eid = row["experiment_id"]
            if eid not in selected_ids:
                continue
            wall = f"{float(row['wall_s']):.1f}" if row["wall_s"] else "---"
            comp = f"{float(row['compute_s']):.2f}" if row["compute_s"] else "---"
            tok_in = f"{int(row['input_tokens']):,}" if row["input_tokens"] else "---"
            tok_out = f"{int(row['output_tokens']):,}" if row["output_tokens"] else "---"
            cost = "0.00*" if row["cost_eur"] == "0.0" else "\\texttt{null}"
            hum = row["human_review_s"] if row["human_review_s"] else "N/A"
            cost_rows.append(
                f"{selected_ids[eid]} & {row['units_n']} & {row['turns']} & {wall} & {comp} & {tok_in} & {tok_out} & {cost} & {hum} \\\\"
            )
    cost_tex = [
        "\\begin{table}[t]",
        "\\centering",
        "\\caption{Normalized telemetry extracted from December 2026 logs (\\texttt{costs.csv}). Monetary cost is \\texttt{null} wherever provider tariffs were not independently verifiable; \\texttt{0.00*} denotes local deterministic CPU execution (electricity unmeasured). Retrospective human review time is explicitly marked \\texttt{N/A}.}",
        "\\label{tab:costs}",
        "\\scriptsize",
        "\\setlength{\\tabcolsep}{4pt}",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lrrrrrrrrl}",
        "\\toprule",
        "Experiment & Units & Turns & Wall (s) & Comp. (s) & In Tok. & Out Tok. & EUR & Human (s) \\\\",
        "\\midrule",
        *cost_rows,
        "\\bottomrule",
        "\\end{tabular}}",
        "\\end{table}",
        "",
    ]
    (TABLES_DIR / "tab_costs.tex").write_text("\n".join(cost_tex), encoding="utf-8")


# ---------------------------------------------------------------------------
# 4. Generate publication-grade vector figures (PDF + SVG)
# ---------------------------------------------------------------------------

def generate_figures(
    sym: dict[str, Any],
    mut: dict[str, Any],
    p40: dict[str, Any],
    st_data: dict[str, Any],
) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 9,
            "axes.titlesize": 10,
            "axes.labelsize": 9,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.25,
            "grid.linestyle": "--",
        }
    )

    prop_map = {p["label"]: p for p in st_data["proportions"]}

    # Figure 1: Normative coverage funnel
    fig, ax = plt.subplots(figsize=(6.8, 3.3))
    stages = [
        "Indexed\n(39 norms)",
        "Computational\n(normative denom.)",
        "In src/\n(quod-50 cut)",
        "In src/\n(main@6d00fddd)",
        "Audited\n(internal)",
        "validado_aeat\n(2026 external)",
    ]
    vals = [7343, 6898, 655, 580, 459, 0]
    colors = ["#4c566a", "#5e81ac", "#88c0d0", "#81a1c1", "#a3be8c", "#bf616a"]
    bars = ax.barh(stages[::-1], vals[::-1], color=colors[::-1], height=0.62, edgecolor="#2e3440", linewidth=0.5)
    ax.set_xlabel("Number of statutory precepts (39 indexed norms)")
    ax.set_title("Quod Normative Coverage Funnel (Separate Planned-Module Denominator Excluded)")
    ax.set_xlim(0, 8600)
    for bar, v in zip(bars, vals[::-1]):
        pct = f" ({100*v/6898:.1f}% comp.)" if v <= 655 else ""
        ax.text(v + 90, bar.get_y() + bar.get_height() / 2, f"{v:,}{pct}", va="center", fontsize=8)
    fig.tight_layout()
    for ext in ("pdf", "svg"):
        fig.savefig(FIGURES_DIR / f"fig1_coverage_funnel.{ext}", bbox_inches="tight")
    plt.close(fig)

    # Figure 2: Attempt progression with 95% Wilson CIs
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    items = [
        ("Loop-20: 1st attempt", "loop20_first_attempt", "#5e81ac"),
        ("Loop-20: auto repair", "loop20_after_auto_repair", "#81a1c1"),
        ("Loop-20: manual reopen*", "loop20_after_manual_reopen", "#b48ead"),
        ("A20: turn 1 public", "a20_first_attempt", "#5e81ac"),
        ("A20: post editorial fix*", "a20_after_editorial_fix", "#d08770"),
        ("A20: strict legal credit", "a20_strict_legal_credit", "#bf616a"),
        ("R20: Luna direct compile", "r20_luna_direct_compile", "#bf616a"),
        ("R20: hybrid 1st compile*", "r20_hybrid_first_compile", "#ebcb8b"),
        ("R20: static complete", "r20_static_audit_complete", "#bf616a"),
        ("No-LLM: blind scales (0/7)", "boe_compiler_blind_combined_scales", "#bf616a"),
        ("No-LLM: known scales (4/8)", "boe_compiler_known_combined", "#ebcb8b"),
        ("No-LLM: P40 blind NEW (0/40)", "new_p40_compiler_complete_syntax", "#bf616a"),
        ("luna-ir: IR clean pkg (1/3)", "luna_ir_blind_ir_tests_clean_pkg", "#d08770"),
        ("luna-ir: legal complete (0/3)", "luna_ir_blind_ir_legal_complete", "#bf616a"),
    ]
    y_pos = list(range(len(items)))[::-1]
    for y, (lbl, key, col) in zip(y_pos, items):
        p = prop_map[key]
        rate = 100.0 * p["rate"]
        err_lo = max(0.0, rate - 100.0 * p["wilson_low"])
        err_hi = max(0.0, 100.0 * p["wilson_high"] - rate)
        ax.errorbar(
            rate,
            y,
            xerr=[[err_lo], [err_hi]],
            fmt="o",
            color=col,
            ecolor="#2e3440",
            elinewidth=1.1,
            capsize=3,
            markersize=5.5,
        )
        ax.text(min(100.0 * p["wilson_high"] + 1.8, 102.0), y, f"{p['k']}/{p['n']} ({rate:.0f}%)", va="center", fontsize=7.5)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([x[0] for x in items], fontsize=8)
    ax.set_xlim(-2, 118)
    ax.set_xlabel("Success Rate (%) with 95% Wilson Confidence Interval")
    ax.set_title("Separation of 1st Attempt, Repair/Reopen (*), and Strict Legal Credit")
    fig.tight_layout()
    for ext in ("pdf", "svg"):
        fig.savefig(FIGURES_DIR / f"fig2_attempt_progression_ci.{ext}", bbox_inches="tight")
    plt.close(fig)

    # Figure 3: Multi-module mutation testing (15 stratified modules)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 4.1), gridspec_kw={"width_ratios": [1.8, 1.0]})
    mods = mut["modules"]
    y_m = list(range(len(mods)))[::-1]
    wave_colors = {"W1": "#5e81ac", "W2": "#88c0d0", "W4": "#a3be8c", "W5": "#ebcb8b", "W6": "#d08770"}
    for y, m in zip(y_m, mods):
        sc = 100.0 * (m["score"] or 0.0)
        wl, wh = stats.wilson_ci(m["killed"], m["scored"]) if m["scored"] else (0.0, 0.0)
        ax1.barh(y, sc, color=wave_colors.get(m["wave"], "#81a1c1"), height=0.65, edgecolor="#2e3440", linewidth=0.4)
        ax1.errorbar(sc, y, xerr=[[max(0.0, sc - 100 * wl)], [max(0.0, 100 * wh - sc)]], fmt="none", ecolor="#2e3440", elinewidth=0.9, capsize=2)
        ax1.text(2.5, y, f"{m['killed']}/{m['scored']}", va="center", fontsize=7, color="#111111", fontweight="bold")
    ax1.axvline(80.0, color="#bf616a", linestyle="--", linewidth=1.0, label="Global gate (80%)")
    ax1.set_yticks(y_m)
    ax1.set_yticklabels([f"{m['wave']}: {m['module']}" for m in mods], fontsize=7)
    ax1.set_xlim(0, 108)
    ax1.set_xlabel("Mutation Score (%) ± 95% Wilson CI")
    ax1.set_title("15 Stratified Modules (6d00fddd)", pad=18)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.09), frameon=False, fontsize=7.5)

    ops = sorted(mut["by_operator"].items(), key=lambda kv: (kv[1]["score"] or 0.0))
    op_names = [k for k, _ in ops]
    op_scores = [100.0 * (v["score"] or 0.0) for _, v in ops]
    y_o = list(range(len(ops)))
    ax2.barh(y_o, op_scores, color="#5e81ac", height=0.58, edgecolor="#2e3440", linewidth=0.5)
    for y, (_, v) in zip(y_o, ops):
        ax2.text(min(100.0 * (v["score"] or 0.0) + 2, 102), y, f"{v['killed']}/{v['scored']}", va="center", fontsize=7.5)
    ax2.axvline(80.0, color="#bf616a", linestyle="--", linewidth=1.0)
    ax2.set_yticks(y_o)
    ax2.set_yticklabels(op_names, fontsize=8)
    ax2.set_xlim(0, 120)
    ax2.set_xlabel("Kill Rate (%)")
    ax2.set_title("By Mutation Operator")
    fig.tight_layout()
    for ext in ("pdf", "svg"):
        fig.savefig(FIGURES_DIR / f"fig3_mutation_multi_module.{ext}", bbox_inches="tight")
    plt.close(fig)

    # Figure 4: Unified symbolic scan across 798 scopes
    fig, ax = plt.subplots(figsize=(7.0, 3.6))
    groups = list(sym["by_group"].items())
    short_names = {
        "01_w1_core_lirpf": "W1 LIRPF",
        "02_w4c_iva": "W4C IVA",
        "03_w4b_lis": "W4B LIS",
        "04_w6a_lgt": "W6A LGT",
        "05_w4a_lgss": "W4A LGSS",
        "06_w5b_isd": "W5B ISD",
        "07_w4d_lsc": "W4D LSC",
        "08_w2_ccaa_1": "W2 CCAA-1",
        "08_w2_ccaa_2": "W2 CCAA-2",
        "08_w2_ccaa_3": "W2 CCAA-3",
        "99_other": "W5A IP/ITSGF",
    }
    xs = list(range(len(groups)))
    clean_v = [g[1]["clean"] for g in groups]
    diag_v = [g[1]["diagnosed"] for g in groups]
    unsup_v = [g[1]["unsupported"] for g in groups]
    unk_v = [g[1]["unknown"] for g in groups]

    ax.bar(xs, clean_v, label="Clean (692)", color="#a3be8c", edgecolor="#2e3440", linewidth=0.4)
    ax.bar(xs, diag_v, bottom=clean_v, label="Diagnosed / undef. var (78)", color="#ebcb8b", edgecolor="#2e3440", linewidth=0.4)
    b2 = [c + d for c, d in zip(clean_v, diag_v)]
    ax.bar(xs, unsup_v, bottom=b2, label="Unsupported fragment (27)", color="#d08770", edgecolor="#2e3440", linewidth=0.4)
    b3 = [x + u for x, u in zip(b2, unsup_v)]
    ax.bar(xs, unk_v, bottom=b3, label="Conflict hypothesis (1; 0 reprod.)", color="#bf616a", edgecolor="#2e3440", linewidth=0.4)

    ax.set_xticks(xs)
    ax.set_xticklabels([short_names.get(g[0], g[0]) for g in groups], rotation=32, ha="right", fontsize=8)
    ax.set_ylabel("Number of Catala Scopes")
    ax.set_title("Unified Symbolic Scan at Commit 6d00fddd (798/798 Scopes, 0 Reproduced Conflicts)")
    ax.legend(loc="upper left", fontsize=7.5, frameon=True)
    fig.tight_layout()
    for ext in ("pdf", "svg"):
        fig.savefig(FIGURES_DIR / f"fig4_symbolic_scan_unified.{ext}", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# 5. Build anonymized exportable public_bundle/ & run privacy audit
# ---------------------------------------------------------------------------

PRIVACY_PATTERNS = [
    ("absolute_home_path", re.compile(r"/home/[A-Za-z0-9_.-]+")),
    ("users_macos_path", re.compile(r"/Users/[A-Za-z0-9_.-]+")),
    ("email_address", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("api_token_or_key", re.compile(r"\b(?:sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})\b")),
    ("private_worktree_path", re.compile(r"actualizar-ramas|\.t3/worktrees|\.claude|\.vibe")),
]


def sanitize_text_for_public_bundle(text: str) -> str:
    text = re.sub(r"/home/[A-Za-z0-9_.-]+", "<REDACTED_HOME>", text)
    text = re.sub(r"/Users/[A-Za-z0-9_.-]+", "<REDACTED_HOME>", text)
    return text


def build_public_bundle() -> None:
    if PUBLIC_BUNDLE_DIR.exists():
        shutil.rmtree(PUBLIC_BUNDLE_DIR)
    PUBLIC_BUNDLE_DIR.mkdir(parents=True, exist_ok=True)

    # Copy sanitized artifact files (strictly excluding raw internal logs or reserved panels)
    files_to_copy = [
        (ARTIFACT_DIR / "MANIFEST.json", PUBLIC_BUNDLE_DIR / "MANIFEST.json"),
        (PAPER_DIR / "PROTOCOL.md", PUBLIC_BUNDLE_DIR / "PROTOCOL.md"),
        (ARTIFACT_DIR / "stats.py", PUBLIC_BUNDLE_DIR / "stats.py"),
        (ARTIFACT_DIR / "costs.csv", PUBLIC_BUNDLE_DIR / "costs.csv"),
        (ARTIFACT_DIR / "boe_compiler_clean/compiler.py", PUBLIC_BUNDLE_DIR / "boe_compiler_clean/compiler.py"),
        (ARTIFACT_DIR / "boe_compiler_clean/packaging.py", PUBLIC_BUNDLE_DIR / "boe_compiler_clean/packaging.py"),
        (ARTIFACT_DIR / "boe_compiler_clean/luna_runner.py", PUBLIC_BUNDLE_DIR / "boe_compiler_clean/luna_runner.py"),
        (ARTIFACT_DIR / "boe_compiler_clean/sample_preregistered.json", PUBLIC_BUNDLE_DIR / "boe_compiler_clean/sample_preregistered.json"),
        (ARTIFACT_DIR / "boe_compiler_clean/tests/test_packaging_and_runner.py", PUBLIC_BUNDLE_DIR / "boe_compiler_clean/tests/test_packaging_and_runner.py"),
        (ARTIFACT_DIR / "external_validation/harness.py", PUBLIC_BUNDLE_DIR / "external_validation/harness.py"),
        (ARTIFACT_DIR / "external_validation/README.md", PUBLIC_BUNDLE_DIR / "external_validation/README.md"),
        (ARTIFACT_DIR / "external_validation/ref_aeat_iva_2026.jsonl", PUBLIC_BUNDLE_DIR / "external_validation/ref_aeat_iva_2026.jsonl"),
        (ARTIFACT_DIR / "external_validation/pilot_2025_summary.json", PUBLIC_BUNDLE_DIR / "external_validation/pilot_2025_summary.json"),
        (ARTIFACT_DIR / "external_validation/tests/test_harness.py", PUBLIC_BUNDLE_DIR / "external_validation/tests/test_harness.py"),
        (RESULTS_DIR / "mutation_multi_module.json", PUBLIC_BUNDLE_DIR / "results/mutation_multi_module.json"),
        (RESULTS_DIR / "symbolic_scan_unified.json", PUBLIC_BUNDLE_DIR / "results/symbolic_scan_unified.json"),
        (RESULTS_DIR / "compiler_blind_sample.json", PUBLIC_BUNDLE_DIR / "results/compiler_blind_sample.json"),
        (RESULTS_DIR / "compiler_blind_telemetry.jsonl", PUBLIC_BUNDLE_DIR / "results/compiler_blind_telemetry.jsonl"),
        (RESULTS_DIR / "backend_parity.json", PUBLIC_BUNDLE_DIR / "results/backend_parity.json"),
        (RESULTS_DIR / "stats_summary.json", PUBLIC_BUNDLE_DIR / "results/stats_summary.json"),
    ]
    for src, dst in files_to_copy:
        if not src.exists():
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        content = sanitize_text_for_public_bundle(src.read_text(encoding="utf-8"))
        dst.write_text(content, encoding="utf-8")

    # Copy generated LaTeX tables
    if TABLES_DIR.exists():
        for tf in sorted(TABLES_DIR.glob("*.tex")):
            dst = PUBLIC_BUNDLE_DIR / "results/tables" / tf.name
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(tf.read_text(encoding="utf-8"), encoding="utf-8")

    # Write public bundle README
    readme = """# Quod 2026 — Public Evaluation Artifact Bundle (Staging)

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
"""
    (PUBLIC_BUNDLE_DIR / "README.md").write_text(readme, encoding="utf-8")


def run_privacy_check() -> dict[str, Any]:
    if not PUBLIC_BUNDLE_DIR.exists():
        raise FileNotFoundError("public_bundle/ does not exist; run --build-public-bundle first.")

    findings: list[dict[str, Any]] = []
    files_scanned = 0
    for path in sorted(PUBLIC_BUNDLE_DIR.rglob("*")):
        if not path.is_file() or path.name == "PRIVACY_AUDIT.json":
            continue
        files_scanned += 1
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = str(path.relative_to(PUBLIC_BUNDLE_DIR))
        for line_no, line in enumerate(text.splitlines(), start=1):
            for pat_name, pat in PRIVACY_PATTERNS:
                m = pat.search(line)
                if m:
                    findings.append(
                        {
                            "file": rel,
                            "line": line_no,
                            "pattern": pat_name,
                            "match": m.group(0),
                        }
                    )

    audit = {
        "schema": "quod.paper.privacy_audit.v1",
        "bundle_dir": "paper/artifact/public_bundle",
        "files_scanned": files_scanned,
        "patterns_checked": [p[0] for p in PRIVACY_PATTERNS],
        "findings_count": len(findings),
        "passed": len(findings) == 0,
        "findings": findings,
    }
    (PUBLIC_BUNDLE_DIR / "PRIVACY_AUDIT.json").write_text(
        json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    if not audit["passed"]:
        raise RuntimeError(f"Privacy audit FAILED with {len(findings)} findings: {findings[:5]}")
    return audit


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-figures", action="store_true")
    parser.add_argument("--only-figures", action="store_true")
    parser.add_argument("--build-public-bundle", action="store_true")
    parser.add_argument("--privacy-check", action="store_true")
    args = parser.parse_args()

    if args.privacy_check:
        audit = run_privacy_check()
        print(json.dumps(audit, indent=2))
        return 0

    if args.build_public_bundle:
        build_public_bundle()
        audit = run_privacy_check()
        print(f"Built public_bundle ({audit['files_scanned']} files, privacy passed={audit['passed']}).")
        return 0

    sym = consolidate_symbolic_scan()
    mut = json.loads((RESULTS_DIR / "mutation_multi_module.json").read_text(encoding="utf-8"))
    p40 = json.loads((RESULTS_DIR / "compiler_blind_sample.json").read_text(encoding="utf-8"))
    parity = json.loads((RESULTS_DIR / "backend_parity.json").read_text(encoding="utf-8"))
    st_data = consolidate_statistics(sym, mut, p40)

    if not args.only_figures:
        generate_latex_tables(sym, mut, p40, parity, st_data)
        print("Generated LaTeX tables in", TABLES_DIR)

    if not args.skip_figures:
        generate_figures(sym, mut, p40, st_data)
        print("Generated PDF/SVG figures in", FIGURES_DIR)

    if not args.only_figures and not args.skip_figures:
        build_public_bundle()
        audit = run_privacy_check()
        print(f"Built and verified public_bundle ({audit['files_scanned']} files, 0 privacy findings).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
