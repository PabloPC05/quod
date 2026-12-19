"""Capa de optimización fiscal sobre el motor compilado de Quod."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Iterable, Mapping, TypeVar

import aeat_evidence_registry as registry
import cert_verifier
import total_burden as tb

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


def _identity_scenario(scenario: object) -> tb.Scenario:
    if not isinstance(scenario, tb.Scenario):
        raise TypeError(
            "los escenarios no son `total_burden.Scenario`: pasa `certified_scenario` para traducirlos "
            "a la forma que se certifica (sin ella no se puede vincular el certificado al óptimo)"
        )
    return scenario


def _binding_failures(
    certificate: object,
    expected_baseline: tb.Scenario,
    expected_candidate: tb.Scenario,
    verification: cert_verifier.VerificationResult,
    min_tax_cents: int,
) -> dict[str, str]:
    """Código -> mensaje de cada vínculo roto entre el certificado y lo que optimizó el solver."""
    if not isinstance(certificate, cert_verifier.OptimizationCertificate):
        return {}  # `verify_certificate` ya lo rechaza como malformado
    failures: dict[str, str] = {}
    if certificate.baseline != expected_baseline:
        failures[cert_verifier.BASELINE_NOT_BOUND] = (
            f"el certificado cita el baseline `{getattr(certificate.baseline, 'name', '?')}` y no el `{expected_baseline.name}` recibido"
        )
    if certificate.candidate != expected_candidate:
        failures[cert_verifier.CANDIDATE_NOT_WINNER] = (
            f"el certificado cita el escenario `{getattr(certificate.candidate, 'name', '?')}` y no el ganador "
            f"`{expected_candidate.name}` del optimizador"
        )
    if verification.verified is not None and verification.verified.candidate_total_cents != min_tax_cents:
        failures[cert_verifier.TOTAL_NOT_OPTIMUM] = (
            f"el total reevaluado del candidato ({verification.verified.candidate_total_cents}) no coincide con "
            f"el mínimo del optimizador ({min_tax_cents})"
        )
    return failures


def optimize_discrete_verified(
    scenarios: Iterable[ScenarioT],
    evaluate_tax_cents: Callable[[ScenarioT], int],
    baseline: ScenarioT,
    build_certificate: Callable[[ScenarioT, ScenarioT], cert_verifier.OptimizationCertificate],
    evaluate_total_burden_cents: cert_verifier.Evaluator,
    *,
    legal_levers: Mapping[str, cert_verifier.LeverDomain] | None = None,
    coverage: Mapping[str, str] | None = None,
    golden_registry: registry.GoldenRegistry | None = None,
    certified_scenario: Callable[[ScenarioT], tb.Scenario] | None = None,
) -> VerifiedOptimizationResult:
    """`optimize_discrete` y, antes de emitir el óptimo, certificado y verificación independiente.

    `build_certificate(baseline, mejor)` es parte del solver y no es de confianza; la decisión es de
    `cert_verifier.verify_certificate`, que reevalúa con `evaluate_total_burden_cents`. Además se
    **vincula** el certificado a lo optimizado: su baseline y su candidato deben ser exactamente los
    escenarios recibidos (`certified_scenario` los traduce a `tb.Scenario`; sin él deben serlo ya) y la
    carga total reevaluada del candidato debe coincidir al céntimo con `result.min_tax_cents`. Si el
    certificado falla, no corresponde al ganador o no mejora el baseline lanza `CertificateRejected`.
    """
    to_scenario = certified_scenario or _identity_scenario
    result = optimize_discrete(scenarios, evaluate_tax_cents)
    expected_baseline = to_scenario(baseline)
    expected_candidate = to_scenario(result.best_scenario)
    certificate = build_certificate(baseline, result.best_scenario)
    verification = cert_verifier.verify_certificate(
        certificate,
        evaluate_total_burden_cents,
        legal_levers=legal_levers,
        coverage=coverage,
        golden_registry=golden_registry,
    )
    binding = _binding_failures(certificate, expected_baseline, expected_candidate, verification, result.min_tax_cents)
    if binding:
        raise CertificateRejected(cert_verifier.VerificationResult(
            False, tuple(dict.fromkeys((*verification.codes, *binding))),
            (*verification.messages, *binding.values())))
    if not verification.ok:
        raise CertificateRejected(verification)
    return VerifiedOptimizationResult(result, certificate, verification)
