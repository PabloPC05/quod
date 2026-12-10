"""Capa de optimización fiscal sobre el motor compilado de Quod."""

from dataclasses import dataclass
from typing import Callable, Iterable, TypeVar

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
