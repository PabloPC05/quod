"""Enrutamiento de la liquidación autonómica del IRPF por residencia.

Este módulo solo conecta scopes Catala. Las especificaciones de cada comunidad conservan el
cálculo de escala, mínimos y cuota; aquí se elige el cierre territorial y se adaptan los nombres
de sus interfaces.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any

import vertical_catala as vc

CCAA = "ccaa_2026"


@dataclass(frozen=True)
class Route:
    code: str
    name: str
    module: str
    scope: str
    kind: str = "combined"


ROUTES: dict[str, Route] = {
    "AN": Route("AN", "Andalucía", "Andalucia_tax_liability", "AndaluciaTaxLiability"),
    "AR": Route("AR", "Aragón", "Aragon_tax_liability", "AragonTaxLiability", "external_gross"),
    "AS": Route("AS", "Asturias", "Asturias_tax_liability", "AsturiasTaxLiability"),
    "CN": Route("CN", "Canarias", "Canarias_tax_liability", "CanariasTaxLiability"),
    "CB": Route("CB", "Cantabria", "Cantabria_tax_liability", "CantabriaTaxLiability"),
    "CM": Route("CM", "Castilla-La Mancha", "CastileLaMancha_tax_liability", "CastileLaManchaTaxLiability"),
    "CL": Route("CL", "Castilla y León", "CastileAndLeon_tax_liability", "CastileAndLeonTaxLiability"),
    "CT": Route("CT", "Cataluña", "Catalonia_tax_liability", "CataloniaTaxLiability"),
    "EX": Route("EX", "Extremadura", "Extremadura_tax_liability", "ExtremaduraTaxLiability", "external_gross"),
    "GA": Route("GA", "Galicia", "Galicia_tax_liability", "GaliciaTaxLiability"),
    "MD": Route("MD", "Madrid", "Madrid_regional_settlement", "MadridRegionalSettlement", "madrid"),
    "MC": Route("MC", "Murcia", "Murcia_tax_liability", "MurciaTaxLiability"),
    "CV": Route(
        "CV", "Comunitat Valenciana", "Valencia_tax_liability", "ValenciaTaxLiability", "valencia"
    ),
    "IB": Route("IB", "Illes Balears", "BalearicIslands_tax_liability", "BalearicIslandsTaxLiability"),
    "LR": Route("LR", "La Rioja", "LaRioja_tax_liability", "LaRiojaTaxLiability", "la_rioja"),
}


def supported_residences() -> tuple[str, ...]:
    return tuple(ROUTES)


def has_output(route: Route, output: str, backend: Any = vc) -> bool:
    if hasattr(backend, "scope_spec"):
        return output in {name for name, _ in backend.scope_spec(route.module, route.scope, CCAA).outputs}
    generated = backend.module(route.module, CCAA)
    struct = getattr(generated, route.scope)
    return output in struct.fields


def _cents(value: Any) -> int:
    raw = getattr(value, "value", value)
    return int(raw)


def personal_minimum(
    code: str,
    birth_date: Any,
    accrual_date: Any,
    state_minimum: Any,
    *,
    descendants: Any | None = None,
    ascendants: Any | None = None,
    state_descendants_disability: Any | None = None,
    contributor_disability_level: Any | None = None,
    contributor_requires_assistance_or_reduced_mobility: Any | None = None,
    backend: Any = vc,
) -> Any:
    """Run the territorial taxpayer minimum where a closed module changes it.

    Family lists arrive after the state eligibility scopes so regional scales reuse the same
    legally filtered people. Regions without a territorial minimum return the state amount.
    """
    key = code.strip().upper()
    empty_list = backend.array([])
    descendants = empty_list if descendants is None else descendants
    ascendants = empty_list if ascendants is None else ascendants
    state_descendants_disability = (
        backend.money(0) if state_descendants_disability is None else state_descendants_disability
    )
    contributor_requires_assistance_or_reduced_mobility = (
        backend.boolean(False)
        if contributor_requires_assistance_or_reduced_mobility is None
        else contributor_requires_assistance_or_reduced_mobility
    )
    def regional_list(value: Any) -> Any:
        if not hasattr(backend, "scope_spec") or not isinstance(value, list):
            return value
        return backend.array([backend.Value(item.pointer) for item in value])

    if key == "IB":
        module = "BalearicIslands_minimum"
        disability_level = contributor_disability_level
        if disability_level is None or isinstance(disability_level, str):
            disability_level = backend.enum(
                backend.module("Fiscal_types", CCAA).DisabilityLevel,
                disability_level or "None",
            )
        taxpayer = backend.run(
            module, "BalearicIslandsTaxpayerAllowance", CCAA,
            taxpayer_birth_date=backend.date(birth_date.year, birth_date.month, birth_date.day),
            accrual_date=backend.date(accrual_date.year, accrual_date.month, accrual_date.day),
        )
        regional_descendants = backend.run(
            module, "BalearicIslandsDescendantsAllowance", CCAA,
            accrual_date=backend.date(accrual_date.year, accrual_date.month, accrual_date.day),
            allowance_generating_descendants=regional_list(descendants),
        )
        regional_ascendants = backend.run(
            module, "BalearicIslandsAscendantsAllowance", CCAA,
            accrual_date=backend.date(accrual_date.year, accrual_date.month, accrual_date.day),
            allowance_generating_ascendants=regional_list(ascendants),
        )
        regional_disability = backend.run(
            module, "BalearicIslandsDisabilityAllowance", CCAA,
            contributor_disability_level=disability_level,
            contributor_requires_assistance_or_reduced_mobility=contributor_requires_assistance_or_reduced_mobility,
            allowance_generating_descendants=regional_list(descendants),
            allowance_generating_ascendants=regional_list(ascendants),
        )
        return backend.run(
            module, "BalearicIslandsPersonalAndFamilyAllowance", CCAA,
            regional_taxpayer_personal_allowance=taxpayer.regional_taxpayer_personal_allowance,
            regional_descendants_allowance=regional_descendants.regional_descendants_allowance,
            regional_ascendants_allowance=regional_ascendants.regional_ascendants_allowance,
            regional_disability_allowance=regional_disability.regional_disability_allowance,
        ).regional_personal_and_family_allowance
    if key == "LR":
        module = "LaRioja_minimum"
        regional_descendants = backend.run(
            module, "LaRiojaDescendantsDisabilityAllowance", CCAA,
            accrual_date=backend.date(accrual_date.year, accrual_date.month, accrual_date.day),
            allowance_generating_descendants=regional_list(descendants),
        )
        return backend.run(
            module, "LaRiojaPersonalAndFamilyAllowance", CCAA,
            state_personal_and_family_allowance=state_minimum,
            state_descendants_disability_allowance=state_descendants_disability,
            regional_descendants_disability_allowance=regional_descendants.regional_descendants_disability_allowance,
        ).regional_personal_and_family_allowance
    config = {
        "AN": ("Andalucia_minimum", "AndaluciaTaxpayerAllowance", "AndaluciaPersonalAndFamilyAllowance", "regional_taxpayer_personal_allowance"),
        "CN": ("Canarias_minimum", "CanariasTaxpayerAllowance", "CanariasPersonalAndFamilyAllowance", "regional_taxpayer_personal_allowance"),
        "CL": ("CastileAndLeon_minimum", "CastileAndLeonTaxpayerAllowance", "CastileAndLeonPersonalAndFamilyAllowance", "regional_taxpayer_personal_allowance"),
        "CT": ("Catalonia_minimum", "CataloniaTaxpayerAllowance", "CataloniaPersonalAndFamilyAllowance", "regional_taxpayer_personal_allowance"),
        "GA": ("Galicia_minimum", "GaliciaTaxpayerAllowance", "GaliciaPersonalAndFamilyAllowance", "regional_taxpayer_personal_allowance"),
        "AS": ("Asturias_taxpayer_and_ascendants_minimum", "AsturiasTaxpayerMinimum", None, "regional_taxpayer_minimum"),
        "MD": ("Madrid_taxpayer_and_ascendants_minimum", "MadridTaxpayerPersonalAllowance", None, "regional_taxpayer_personal_allowance"),
        "CV": (
            "Valencia_minimum",
            "ValenciaTaxpayerAllowance",
            "ValenciaPersonalAndFamilyAllowance",
            "regional_taxpayer_personal_allowance",
        ),
    }
    if key not in config:
        return state_minimum
    module, taxpayer_scope, combined_scope, taxpayer_output = config[key]
    taxpayer = backend.run(module, taxpayer_scope, CCAA,
        taxpayer_birth_date=backend.date(birth_date.year, birth_date.month, birth_date.day),
        accrual_date=backend.date(accrual_date.year, accrual_date.month, accrual_date.day),
    )
    if combined_scope is None:
        return getattr(taxpayer, taxpayer_output)
    components = {
        "regional_descendants_allowance": backend.money(0),
        "regional_ascendants_allowance": backend.money(0),
        "regional_disability_allowance": backend.money(0),
        "state_descendants_allowance": backend.money(0),
        "state_ascendants_allowance": backend.money(0),
        "state_disability_allowance": backend.money(0),
    }
    result = backend.run(module, combined_scope, CCAA, **_scope_inputs(backend, module, combined_scope, {
        **components,
        taxpayer_output: getattr(taxpayer, taxpayer_output),
    }))
    return result.regional_personal_and_family_allowance


def _scope_inputs(backend: Any, module: str, scope: str, candidates: dict[str, Any]) -> dict[str, Any]:
    """Select inputs from the generated Catala declaration and reject unknown requirements."""
    if hasattr(backend, "scope_spec"):
        names = set(backend.scope_spec(module, scope, CCAA).input_names)
    else:
        generated = backend.module(module, CCAA)
        struct = getattr(generated, f"{scope}In")
        names = {name[:-3] if name.endswith("_in") else name for name in struct.fields}
    missing = names - candidates.keys()
    if missing:
        raise backend.ScopeError(f"{module}.{scope}: el enrutador no tiene hechos para: {', '.join(sorted(missing))}")
    return {name: candidates[name] for name in names}


def evaluate(
    code: str,
    *,
    general_taxable_base: Any,
    savings_taxable_base: Any,
    state_personal_and_family_allowance: Any,
    regional_personal_and_family_allowance: Any | None = None,
    food_annuities_to_children: Any | None = None,
    children_entitled_to_descendants_allowance: Any | None = None,
    article_68_2_to_68_5_deductions: Any | None = None,
    backend: Any = vc,
) -> tuple[Route, Any]:
    """Evalúa el cierre autonómico real; rentas y deducciones sin hechos se envían como cero."""
    key = code.strip().upper()
    try:
        route = ROUTES[key]
    except KeyError as exc:
        raise ValueError(f"territorio fuera_de_alcance: {code!r}") from exc

    zero = backend.money(0)
    regional_min = regional_personal_and_family_allowance or state_personal_and_family_allowance
    common = {
        "general_taxable_base": general_taxable_base,
        "savings_taxable_base": savings_taxable_base,
        "state_personal_and_family_allowance": state_personal_and_family_allowance,
        "regional_personal_and_family_allowance": regional_min,
        "food_annuities_to_children": food_annuities_to_children or zero,
        "children_entitled_to_descendants_allowance": children_entitled_to_descendants_allowance or backend.boolean(False),
        "article_68_2_to_68_5_deductions": article_68_2_to_68_5_deductions or zero,
        "regional_deductions": backend.array([]),
        "other_regional_deductions": backend.array([]),
        "housing_deductions": backend.array([]),
        "total_regional_deductions": zero,
    }

    if route.kind == "madrid":
        gross = backend.run(
            "Madrid_regional_gross_tax", "MadridGrossTax", CCAA,
            **_scope_inputs(backend, "Madrid_regional_gross_tax", "MadridGrossTax", {
                **common,
                "regional_taxpayer_personal_allowance": regional_min,
                "regional_descendants_allowance": zero,
                "regional_ascendants_allowance": zero,
                "regional_disability_allowance": zero,
            }),
        )
        candidates = {
            **common,
            "general_base_regional_gross_tax": gross.regional_general_gross_tax,
            "savings_base_regional_gross_tax": gross.regional_savings_gross_tax,
        }
        result = backend.run(route.module, route.scope, CCAA, **_scope_inputs(backend, route.module, route.scope, candidates))
        return route, result

    if route.kind == "valencia":
        allocation = backend.run(
            "Valencia_scale", "ValenciaMinimumAllocation", CCAA,
            general_taxable_base=general_taxable_base,
            savings_taxable_base=savings_taxable_base,
            regional_personal_and_family_allowance=regional_min,
        )
        general = backend.run(
            "Valencia_scale", "ValenciaGeneralScale", CCAA,
            general_taxable_base=general_taxable_base,
            regional_personal_and_family_allowance=regional_min,
            regional_minimum_in_general_base=allocation.regional_minimum_in_general_base,
            food_annuities_to_children=common["food_annuities_to_children"],
            children_entitled_to_descendants_allowance=common["children_entitled_to_descendants_allowance"],
        )
        savings = backend.run(
            "Valencia_scale", "ValenciaSavingsScale", CCAA,
            savings_taxable_base=savings_taxable_base,
            regional_minimum_in_savings_base=allocation.regional_minimum_in_savings_base,
        )
        candidates = {
            **common,
            "general_base_regional_gross_tax": general.regional_general_gross_tax,
            "savings_base_regional_gross_tax": savings.regional_savings_gross_tax,
            "family_unit_tax_bases_sum": backend.money(
                _cents(general_taxable_base) + _cents(savings_taxable_base)
            ),
            "two_or_more_allowance_generating_descendants": backend.boolean(False),
            "additional_provision_48_deduction_imputed_to_regional_quota": zero,
        }
        result = backend.run(
            route.module,
            route.scope,
            CCAA,
            **_scope_inputs(backend, route.module, route.scope, candidates),
        )
        return route, result

    if route.kind == "la_rioja":
        allocation = backend.run(
            "LaRioja_scale", "LaRiojaMinimumAllocation", CCAA,
            general_taxable_base=general_taxable_base,
            savings_taxable_base=savings_taxable_base,
            regional_personal_and_family_allowance=regional_min,
        )
        general = backend.run(
            "LaRioja_scale", "LaRiojaGeneralScale", CCAA,
            general_taxable_base=general_taxable_base,
            regional_personal_and_family_allowance=regional_min,
            regional_minimum_in_general_base=allocation.regional_minimum_in_general_base,
            food_annuities_to_children=common["food_annuities_to_children"],
            children_entitled_to_descendants_allowance=common["children_entitled_to_descendants_allowance"],
        )
        savings = backend.run(
            "LaRioja_scale", "LaRiojaSavingsScale", CCAA,
            savings_taxable_base=savings_taxable_base,
            regional_minimum_in_savings_base=allocation.regional_minimum_in_savings_base,
        )
        gross = backend.run(
            "LaRioja_scale", "LaRiojaGrossTax", CCAA,
            general_base_regional_gross_tax=general.regional_general_gross_tax,
            savings_base_regional_gross_tax=savings.regional_savings_gross_tax,
        )
        candidates = {
            **common,
            "general_base_regional_gross_tax": gross.regional_general_gross_tax,
            "savings_base_regional_gross_tax": gross.regional_savings_gross_tax,
            "patronage_and_heritage_deductions_total": zero,
        }
        result = backend.run(
            route.module, route.scope, CCAA,
            **_scope_inputs(backend, route.module, route.scope, candidates),
        )
        return route, result

    if route.kind == "external_gross":
        scale_module = "Aragon_scale" if key == "AR" else "Extremadura_scale"
        scale_scope = "AragonGrossTax" if key == "AR" else "ExtremaduraGrossTax"
        scale_inputs = {
            **common,
            "personal_and_family_allowance": state_personal_and_family_allowance,
            "regional_general_gross_tax": zero,
            "regional_savings_gross_tax": zero,
        }
        gross = backend.run(scale_module, scale_scope, CCAA, **_scope_inputs(backend, scale_module, scale_scope, scale_inputs))
        candidates = {
            **common,
            "general_base_regional_gross_tax": gross.regional_general_gross_tax,
            "savings_base_regional_gross_tax": gross.regional_savings_gross_tax,
            "regional_general_gross_tax": gross.regional_general_gross_tax,
            "regional_savings_gross_tax": gross.regional_savings_gross_tax,
        }
        result = backend.run(route.module, route.scope, CCAA, **_scope_inputs(backend, route.module, route.scope, candidates))
        if key == "EX":
            return route, SimpleNamespace(
                regional_general_gross_tax=_cents(gross.regional_general_gross_tax),
                regional_savings_gross_tax=_cents(gross.regional_savings_gross_tax),
                regional_net_tax_liability=_cents(result.regional_net_tax_liability),
                gross_module=scale_module,
                gross_scope=scale_scope,
            )
        return route, result

    result = backend.run(route.module, route.scope, CCAA, **_scope_inputs(backend, route.module, route.scope, common))
    return route, result


def result_run(route: Route, result: Any, output: str) -> vc.ScopeRun:
    return vc.reading(route.module, route.scope, result, output)
