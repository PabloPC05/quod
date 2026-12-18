"""Capa de optimización fiscal sobre el motor compilado de Quod."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Iterable, Mapping, TypeVar

import cert_verifier

ScenarioT = TypeVar("ScenarioT")


@dataclass(frozen=True)
class OptimizationResult:
    best_scenario: object
    min_tax_cents: int
    evaluated_count: int


def optimize_discrete(
    scenarios: Iterable[ScenarioT],
    evaluate_tax_cents: Callable[[ScenarioT], int],
) -> OptimizationResult:
    best_scenario = None
    best_tax = None
    count = 0
    for scenario in scenarios:
        tax = evaluate_tax_cents(scenario)
        count += 1
        if best_tax is None or tax < best_tax:
            best_tax = tax
            best_scenario = scenario
    if best_scenario is None or best_tax is None:
        raise ValueError("Se requiere al menos un escenario para optimizar.")
    return OptimizationResult(best_scenario=best_scenario, min_tax_cents=best_tax, evaluated_count=count)


class CertificateRejected(ValueError):
    """El verificador independiente rechazó la recomendación: no se emite ningún óptimo."""

    def __init__(self, verification: cert_verifier.VerificationResult) -> None:
        super().__init__("certificado rechazado: " + "; ".join(verification.codes))
        self.verification = verification


@dataclass(frozen=True)
class VerifiedOptimizationResult:
    result: OptimizationResult
    certificate: cert_verifier.OptimizationCertificate
    verification: cert_verifier.VerificationResult  # siempre ok: si no, se lanza CertificateRejected


def optimize_discrete_verified(
    scenarios: Iterable[ScenarioT],
    evaluate_tax_cents: Callable[[ScenarioT], int],
    baseline: ScenarioT,
    build_certificate: Callable[[ScenarioT, ScenarioT], cert_verifier.OptimizationCertificate],
    evaluate_total_burden_cents: cert_verifier.Evaluator,
    *,
    legal_levers: Mapping[str, cert_verifier.LeverDomain] | None = None,
) -> VerifiedOptimizationResult:
    """`optimize_discrete` y, antes de emitir el óptimo, certificado y verificación independiente.

    `build_certificate(baseline, mejor)` es parte del solver y no es de confianza; la decisión es de
    `cert_verifier.verify_certificate`, que reevalúa con `evaluate_total_burden_cents`. Si el
    certificado falla (incluido un óptimo que no mejora el baseline) lanza `CertificateRejected`.
    """
    result = optimize_discrete(scenarios, evaluate_tax_cents)
    certificate = build_certificate(baseline, result.best_scenario)
    verification = cert_verifier.verify_certificate(certificate, evaluate_total_burden_cents, legal_levers=legal_levers)
    if not verification.ok:
        raise CertificateRejected(verification)
    return VerifiedOptimizationResult(result, certificate, verification)
