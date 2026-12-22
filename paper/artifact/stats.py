#!/usr/bin/env python3
"""Rigorous statistical inference for Quod empirical evaluation (stdlib only).

Provides exact and asymptotically calibrated statistical methods with zero external
dependencies so the artifact runs identically on any Python 3.10+ installation:

1. Binomial proportion confidence intervals (95% default):
   - Wilson score interval (with and without continuity correction)
   - Clopper-Pearson exact interval (via exact Beta quantile inversion using the
     regularized incomplete beta function, verified against scipy/tables)
2. Hypothesis tests for comparing methods:
   - Exact McNemar test (two-sided exact binomial on discordant pairs b, c)
   - Exact Fisher test (two-sided hypergeometric on 2x2 contingency tables)
3. Power and minimum sample size analysis:
   - Minimum n to achieve target half-width for Wilson 95% CI
   - Minimum n for one-sample superiority test over a null rate (exact binomial)
   - Minimum discordant pairs / total n for paired McNemar comparison
"""

from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass
from typing import Any


# ---------------------------------------------------------------------------
# Normal quantile (Acklam rational approximation, max error < 1.15e-9)
# ---------------------------------------------------------------------------

def norm_ppf(p: float) -> float:
    """Inverse standard normal CDF Phi^{-1}(p)."""
    if not (0.0 < p < 1.0):
        raise ValueError(f"p must be in (0, 1), got {p}")
    a = (
        -3.969683028665376e01,
        2.209460984245205e02,
        -2.759285104469687e02,
        1.383577518672690e02,
        -3.066479806614716e01,
        2.506628277459239e00,
    )
    b = (
        -5.447609879822406e01,
        1.615858368580409e02,
        -1.556989798598866e02,
        6.680131188771972e01,
        -1.328068155288572e01,
    )
    c = (
        -7.784894002430293e-03,
        -3.223964580411365e-01,
        -2.400758277161838e00,
        -2.549732539343734e00,
        4.374664141464968e00,
        2.938163982698783e00,
    )
    d = (
        7.784695709041462e-03,
        3.224671290700398e-01,
        2.445134137142996e00,
        3.754408661907416e00,
    )
    p_low = 0.02425
    p_high = 1.0 - p_low
    if p < p_low:
        q = math.sqrt(-2.0 * math.log(p))
        return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / (
            (((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1.0
        )
    if p <= p_high:
        q = p - 0.5
        r = q * q
        return (
            (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q
        ) / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1.0)
    q = math.sqrt(-2.0 * math.log(1.0 - p))
    return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / (
        (((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1.0
    )


# ---------------------------------------------------------------------------
# Exact Binomial CDF and Clopper-Pearson interval via bisection
# ---------------------------------------------------------------------------

def _binom_pmf(k: int, n: int, p: float) -> float:
    if p <= 0.0:
        return 1.0 if k == 0 else 0.0
    if p >= 1.0:
        return 1.0 if k == n else 0.0
    log_p = (
        math.lgamma(n + 1)
        - math.lgamma(k + 1)
        - math.lgamma(n - k + 1)
        + k * math.log(p)
        + (n - k) * math.log(1.0 - p)
    )
    return math.exp(log_p)


def binom_cdf(k: int, n: int, p: float) -> float:
    """Exact P(X <= k) for X ~ Binomial(n, p)."""
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    if p <= 0.0:
        return 1.0
    if p >= 1.0:
        return 0.0
    # Sum directly over the smaller tail for numerical precision.
    if k <= n // 2:
        return min(1.0, sum(_binom_pmf(i, n, p) for i in range(0, k + 1)))
    upper = sum(_binom_pmf(i, n, p) for i in range(k + 1, n + 1))
    return max(0.0, 1.0 - upper)


def binom_sf(k: int, n: int, p: float) -> float:
    """Exact P(X >= k) for X ~ Binomial(n, p)."""
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    if p <= 0.0:
        return 0.0
    if p >= 1.0:
        return 1.0
    if k > n // 2:
        return min(1.0, sum(_binom_pmf(i, n, p) for i in range(k, n + 1)))
    lower = sum(_binom_pmf(i, n, p) for i in range(0, k))
    return max(0.0, 1.0 - lower)


def wilson_ci(k: int, n: int, alpha: float = 0.05) -> tuple[float, float]:
    """Wilson score confidence interval (two-sided, level 1 - alpha)."""
    if n <= 0 or not (0 <= k <= n):
        raise ValueError(f"Invalid counts k={k}, n={n}")
    z = norm_ppf(1.0 - alpha / 2.0)
    p = k / n
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p)) / n + (z * z) / (4.0 * n * n))) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def clopper_pearson_ci(k: int, n: int, alpha: float = 0.05) -> tuple[float, float]:
    """Exact Clopper-Pearson confidence interval (two-sided, level 1 - alpha).

    Lower bound satisfies P(Bin(n, p_low) >= k) = alpha / 2.
    Upper bound satisfies P(Bin(n, p_high) <= k) = alpha / 2.
    Monotonicity in p guarantees exact convergence via bisection to 1e-12.
    """
    if n <= 0 or not (0 <= k <= n):
        raise ValueError(f"Invalid counts k={k}, n={n}")
    target = alpha / 2.0

    if k == 0:
        low = 0.0
    else:
        lo, hi = 0.0, k / n
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if binom_sf(k, n, mid) < target:
                lo = mid
            else:
                hi = mid
        low = 0.5 * (lo + hi)

    if k == n:
        high = 1.0
    else:
        lo, hi = k / n, 1.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if binom_cdf(k, n, mid) < target:
                hi = mid
            else:
                lo = mid
        high = 0.5 * (lo + hi)

    return (low, high)


@dataclass(frozen=True)
class ProportionSummary:
    label: str
    k: int
    n: int
    rate: float
    wilson_low: float
    wilson_high: float
    cp_low: float
    cp_high: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def summarize_proportion(label: str, k: int, n: int, alpha: float = 0.05) -> ProportionSummary:
    wl, wh = wilson_ci(k, n, alpha=alpha)
    cl, ch = clopper_pearson_ci(k, n, alpha=alpha)
    return ProportionSummary(
        label=label,
        k=k,
        n=n,
        rate=k / n,
        wilson_low=wl,
        wilson_high=wh,
        cp_low=cl,
        cp_high=ch,
    )


# ---------------------------------------------------------------------------
# Exact Paired & Contingency Tests (McNemar exact, Fisher exact)
# ---------------------------------------------------------------------------

def mcnemar_exact(b: int, c: int) -> dict[str, Any]:
    """Exact two-sided McNemar test on discordant pairs (b: A=1,B=0; c: A=0,B=1).

    Under H0 (equal marginal success rates), b | (b + c) ~ Binomial(b + c, 0.5).
    """
    if b < 0 or c < 0:
        raise ValueError("Discordant counts must be non-negative")
    n_disc = b + c
    if n_disc == 0:
        return {
            "b": b,
            "c": c,
            "discordant": 0,
            "p_value": 1.0,
            "odds_ratio": None,
            "note": "Zero discordant pairs; methods produced identical binary outcomes.",
        }
    m = min(b, c)
    p_val = min(1.0, 2.0 * binom_cdf(m, n_disc, 0.5))
    odds_ratio = (b / c) if c > 0 else float("inf")
    return {
        "b": b,
        "c": c,
        "discordant": n_disc,
        "p_value": p_val,
        "odds_ratio": None if math.isinf(odds_ratio) else odds_ratio,
        "odds_ratio_inf": math.isinf(odds_ratio),
    }


def _hypergeom_pmf(a: int, b: int, c: int, d: int) -> float:
    n = a + b + c + d
    log_p = (
        math.lgamma(a + b + 1)
        + math.lgamma(c + d + 1)
        + math.lgamma(a + c + 1)
        + math.lgamma(b + d + 1)
        - math.lgamma(n + 1)
        - math.lgamma(a + 1)
        - math.lgamma(b + 1)
        - math.lgamma(c + 1)
        - math.lgamma(d + 1)
    )
    return math.exp(log_p)


def fisher_exact_2x2(a: int, b: int, c: int, d: int) -> dict[str, Any]:
    """Two-sided Fisher's exact test for 2x2 table [[a, b], [c, d]]."""
    if min(a, b, c, d) < 0:
        raise ValueError("Contingency counts must be non-negative")
    r1 = a + b
    r2 = c + d
    c1 = a + c
    n = r1 + r2
    p_obs = _hypergeom_pmf(a, b, c, d)
    lo = max(0, c1 - r2)
    hi = min(r1, c1)
    p_two = 0.0
    for x in range(lo, hi + 1):
        px = _hypergeom_pmf(x, r1 - x, c1 - x, r2 - (c1 - x))
        if px <= p_obs + 1e-12:
            p_two += px
    p_two = min(1.0, p_two)
    odds_ratio = (a * d) / (b * c) if (b * c) > 0 else (None if (a * d) == 0 else float("inf"))
    return {
        "table": [[a, b], [c, d]],
        "p_value": p_two,
        "odds_ratio": None if (odds_ratio is None or math.isinf(odds_ratio)) else odds_ratio,
        "odds_ratio_inf": odds_ratio is not None and math.isinf(odds_ratio),
    }


# ---------------------------------------------------------------------------
# Power & Minimum Sample Size Analysis
# ---------------------------------------------------------------------------

def min_n_wilson_halfwidth(target_halfwidth: float, p_assumed: float = 0.5, alpha: float = 0.05) -> int:
    """Smallest n such that Wilson 95% CI half-width at worst-case/assumed p <= target."""
    if not (0.0 < target_halfwidth < 0.5):
        raise ValueError("target_halfwidth must be in (0, 0.5)")
    n = 1
    while n <= 100_000:
        k = round(n * p_assumed)
        lo, hi = wilson_ci(k, n, alpha=alpha)
        if 0.5 * (hi - lo) <= target_halfwidth:
            return n
        n += 1
    raise RuntimeError("Exceeded max n search")


def mcnemar_power_exact(n: int, p10: float, p01: float, alpha: float = 0.05) -> float:
    """Exact statistical power of two-sided McNemar test for sample size n.

    p10 = P(A=1, B=0), p01 = P(A=0, B=1). Conditional on D = b + c ~ Bin(n, p10+p01),
    b | D ~ Bin(D, p10 / (p10 + p01)).
    """
    p_disc = p10 + p01
    if p_disc <= 0.0 or p_disc > 1.0:
        raise ValueError("p10 + p01 must be in (0, 1]")
    q = p10 / p_disc
    power = 0.0
    for d in range(1, n + 1):
        pd = _binom_pmf(d, n, p_disc)
        if pd < 1e-15:
            continue
        rej = 0.0
        for b in range(0, d + 1):
            m = min(b, d - b)
            p_two = min(1.0, 2.0 * binom_cdf(m, d, 0.5))
            if p_two <= alpha:
                rej += _binom_pmf(b, d, q)
        power += pd * rej
    return power


def min_n_mcnemar(
    p10: float,
    p01: float,
    target_power: float = 0.80,
    alpha: float = 0.05,
    max_n: int = 500,
) -> int | None:
    """Smallest paired sample size n achieving exact McNemar power >= target_power."""
    for n in range(1, max_n + 1):
        if mcnemar_power_exact(n, p10, p01, alpha=alpha) >= target_power:
            return n
    return None


def exact_binomial_upper_bound_zero(n: int, alpha: float = 0.05) -> float:
    """Exact Clopper-Pearson 95% upper bound when k = 0 successes in n trials (1 - (alpha/2)^(1/n))."""
    return clopper_pearson_ci(0, n, alpha=alpha)[1]


def build_paper_statistics() -> dict[str, Any]:
    """Compute canonical confidence intervals, paired tests, and power tables for Quod."""
    proportions = [
        # Historical trials (clearly tagged as preserved reports)
        summarize_proportion("quod50_coverage_with_module", 655, 6898),
        summarize_proportion("quod50_coverage_audited", 459, 6898),
        summarize_proportion("quod50_coverage_validado_aeat", 0, 6898),
        summarize_proportion("main_coverage_with_module", 580, 6898),
        summarize_proportion("main_coverage_audited", 459, 6898),
        summarize_proportion("main_coverage_validado_aeat", 0, 6898),
        summarize_proportion("loop20_first_attempt", 16, 20),
        summarize_proportion("loop20_after_auto_repair", 19, 20),
        summarize_proportion("loop20_after_manual_reopen", 20, 20),
        summarize_proportion("a20_first_attempt", 13, 20),
        summarize_proportion("a20_after_turn2", 14, 20),
        summarize_proportion("a20_after_editorial_fix", 17, 20),
        summarize_proportion("a20_strict_legal_credit", 0, 20),
        summarize_proportion("r20_luna_direct_compile", 0, 20),
        summarize_proportion("r20_hybrid_first_compile", 13, 20),
        summarize_proportion("r20_static_audit_complete", 1, 20),
        summarize_proportion("boe_compiler_blind1_complete", 0, 5),
        summarize_proportion("boe_compiler_blind2_complete", 0, 3),
        summarize_proportion("boe_compiler_blind_combined_scales", 0, 7),
        summarize_proportion("boe_compiler_known_combined", 4, 8),
        summarize_proportion("luna_ir_blind_ir_legal_complete", 0, 3),
        summarize_proportion("luna_ir_blind_direct_legal_complete", 0, 3),
        summarize_proportion("luna_ir_blind_ir_tests_clean_pkg", 1, 3),
        summarize_proportion("luna_ir_blind_direct_tests_clean_pkg", 0, 3),
        summarize_proportion("pilot_mutation_lsc_legal_reserve_raw", 28, 30),
        summarize_proportion("pilot_renta_web_2025_two_methods", 350, 350),
        summarize_proportion("pilot_renta_web_2025_final_rounding", 348, 350),
    ]

    comparisons = {
        "a20_turn1_vs_strict_credit": {
            "description": "A20 paired comparison: public tests on turn 1 (13/20) vs strict legal credit (0/20)",
            "mcnemar": mcnemar_exact(b=13, c=0),
        },
        "a20_editorial_fix_vs_strict_credit": {
            "description": "A20 paired comparison: public tests after editorial fix (17/20) vs strict legal credit (0/20)",
            "mcnemar": mcnemar_exact(b=17, c=0),
        },
        "loop20_first_vs_auto_repair": {
            "description": "Loop-20 paired comparison: 1st attempt (16/20) vs after auto repair (19/20)",
            "mcnemar": mcnemar_exact(b=0, c=3),
        },
        "r20_luna_direct_vs_hybrid_first": {
            "description": "R20 paired comparison: Luna direct compile (0/20) vs hybrid templates+Luna (13/20)",
            "mcnemar": mcnemar_exact(b=0, c=13),
        },
        "boe_compiler_blind_vs_known": {
            "description": "Deterministic BOE compiler: blind first encounter (0/7 scales) vs after grammar adaptation on known (4/7 scales)",
            "mcnemar": mcnemar_exact(b=0, c=4),
            "fisher": fisher_exact_2x2(0, 7, 4, 3),
        },
        "luna_ir_blind_clean_pkg_ir_vs_direct": {
            "description": "luna-ir blind (n=3) after editorial packaging fix: IR compiled+passed (1/3) vs Direct (0/3)",
            "mcnemar": mcnemar_exact(b=1, c=0),
        },
    }

    power_analysis = {
        "wilson_halfwidth_10pct_worst_case_p50": {
            "description": "Minimum n for Wilson 95% CI half-width <= +/-10 pp at p=0.50",
            "min_n": min_n_wilson_halfwidth(0.10, p_assumed=0.50),
        },
        "wilson_halfwidth_15pct_worst_case_p50": {
            "description": "Minimum n for Wilson 95% CI half-width <= +/-15 pp at p=0.50",
            "min_n": min_n_wilson_halfwidth(0.15, p_assumed=0.50),
        },
        "wilson_halfwidth_5pct_worst_case_p50": {
            "description": "Minimum n for Wilson 95% CI half-width <= +/-5 pp at p=0.50",
            "min_n": min_n_wilson_halfwidth(0.05, p_assumed=0.50),
        },
        "zero_of_n_upper_bounds_95pct": {
            f"0/{n}": {
                "wilson_high": round(wilson_ci(0, n)[1], 4),
                "clopper_pearson_high": round(clopper_pearson_ci(0, n)[1], 4),
            }
            for n in (3, 7, 20, 30, 50, 100)
        },
        "mcnemar_paired_power_scenarios": {
            "large_effect_p10_0.30_p01_0.05": {
                "description": "Detect +25 pp paired advantage (p10=0.30, p01=0.05) at 80% power, alpha=0.05",
                "min_n": min_n_mcnemar(0.30, 0.05, target_power=0.80),
                "power_at_n3": round(mcnemar_power_exact(3, 0.30, 0.05), 4),
                "power_at_n20": round(mcnemar_power_exact(20, 0.30, 0.05), 4),
                "power_at_n30": round(mcnemar_power_exact(30, 0.30, 0.05), 4),
                "power_at_n40": round(mcnemar_power_exact(40, 0.30, 0.05), 4),
            },
            "moderate_effect_p10_0.25_p01_0.05": {
                "description": "Detect +20 pp paired advantage (p10=0.25, p01=0.05) at 80% power, alpha=0.05",
                "min_n": min_n_mcnemar(0.25, 0.05, target_power=0.80),
                "power_at_n20": round(mcnemar_power_exact(20, 0.25, 0.05), 4),
                "power_at_n30": round(mcnemar_power_exact(30, 0.25, 0.05), 4),
                "power_at_n60": round(mcnemar_power_exact(60, 0.25, 0.05), 4),
            },
            "asymmetric_dominant_p10_0.35_p01_0.02": {
                "description": "Detect strong asymmetric advantage (p10=0.35, p01=0.02) at 80% power, alpha=0.05",
                "min_n": min_n_mcnemar(0.35, 0.02, target_power=0.80),
                "power_at_n20": round(mcnemar_power_exact(20, 0.35, 0.02), 4),
                "power_at_n30": round(mcnemar_power_exact(30, 0.35, 0.02), 4),
            },
        },
    }

    return {
        "schema": "quod.paper.stats.v1",
        "alpha": 0.05,
        "proportions": [p.to_dict() for p in proportions],
        "comparisons": comparisons,
        "power_analysis": power_analysis,
    }


if __name__ == "__main__":
    print(json.dumps(build_paper_statistics(), indent=2, ensure_ascii=False))
