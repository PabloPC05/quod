"""Cableado del shard `isd` (Oleada 5, paquete `isd_2026`).

Dos cosas que no son invariantes fiscales y que, sin embargo, deciden si el
shard prueba algo:

1. `require_target()` — el shard exige el backend Python de `clerk build`. Sin
   `_target/python` se salta solo cuando el llamador no ha pedido lo contrario;
   con `QUOD_FUZZ_REQUIRE_TARGET=1` (lo que usa CI y lo que usa cualquier
   cierre) falla, porque un skip silencioso dejaría verde un shard que no ha
   fuzzeado nada.
2. `ISD_MODULES` — el mapa módulo → tests. `tests/fuzzing/conftest.py` dice en
   qué shard corre cada test; este mapa dice qué módulo de `isd_2026` ejerce
   cada test. `tests/fuzzing/test_isd_shard_infra.py` comprueba que los dos
   conjuntos coinciden, que todos los módulos del `[[target]] isd_2026` de
   `clerk.toml` tienen al menos una propiedad y que ninguna propiedad está
   vacía de aserciones.
"""

from __future__ import annotations

import os

import pytest

import _bridge

SHARD = "isd"

# Módulo de `isd_2026` (`> Module` de su `.catala_en.md`) → tests que lo ejercen.
# Solo entran los cinco módulos estatales que la ruta vertical tiene
# implementados. El estado de auditoría no es el criterio de admisión —en
# `docs/COVERAGE.md` solo `W5-ISD-04` figura `auditado` y los otros cuatro siguen
# `pendiente`—, pero tampoco se cuela nada sin cuerpo: los módulos autonómicos
# del impuesto (`W5-ISD-GA-*` y `W5-ISD-MD-*`) están implementados y **no** los
# ejerce ningún shard todavía, así que quedan fuera y se declaran como límite.
ISD_MODULES: dict[str, tuple[str, ...]] = {
    "Isd_transfer_and_taxable_event": (
        "test_isd_transfer_classification_does_not_treat_every_transfer_as_a_donation",
        "test_isd_transfer_classification_income_and_gain_follow_the_subjection",
        "test_isd_donation_taxable_event_never_charges_both_taxes",
        "test_isd_classification_and_taxable_event_agree_on_the_subjection",
    ),
    "Isd_donation_taxpayer": (
        "test_isd_donation_taxpayer_contributor_and_the_two_presumptions",
    ),
    "Isd_donation_taxable_base": (
        "test_isd_donation_asset_value_respects_the_valuation_rules",
        "test_isd_donation_asset_value_is_monotone_in_the_market_value",
        "test_isd_donation_deductible_amounts_require_article_12_and_article_17",
        "test_isd_donation_taxable_base_is_the_net_value_and_keeps_its_sign",
        "test_isd_donation_taxable_base_never_grows_with_the_deductible_amounts",
    ),
    "Isd_donation_reductions": (
        "test_isd_family_business_reduction_requires_every_condition_of_article_20_6",
        "test_isd_historical_heritage_reduction_requires_the_conditions_of_article_20_7",
        "test_isd_donation_reductions_never_make_the_liquidable_base_negative",
        "test_isd_donation_reductions_ignore_regional_lists_that_do_not_apply",
        "test_isd_donation_reductions_add_up_regardless_of_the_article_20_1_order",
        "test_isd_regional_improvement_replaces_the_state_reduction_of_the_community",
    ),
    "Isd_state_tariff_and_tax": (
        "test_isd_state_tariff_only_applies_in_the_cases_of_articles_21_2_and_21_3",
        "test_isd_state_tariff_is_monotone_in_the_taxable_base",
        "test_isd_multiplier_coefficient_grows_with_the_distance_of_the_relationship",
        "test_isd_multiplier_coefficient_never_decreases_with_preexisting_wealth",
        "test_isd_multiplier_liability_bounds_and_the_excess_of_the_state_table",
        "test_isd_multiplier_liability_never_drops_when_the_gross_tax_grows",
        "test_isd_multiplier_excess_reduction_keeps_the_liability_continuous",
    ),
}

# Propiedades de la ruta vertical completa (03 → 04 → 05) y de reproducibilidad:
# no se pueden atribuir a un solo módulo, así que van aparte y también cuentan.
VERTICAL_TESTS: tuple[str, ...] = (
    "test_isd_vertical_route_is_monotone_from_the_net_value_to_the_liability",
    "test_isd_scopes_are_deterministic_and_reproducible",
)

# Pruebas de infraestructura del propio shard (no fuzzean ningún *scope*).
INFRA_TESTS: tuple[str, ...] = (
    "test_isd_shard_is_registered_in_the_single_source_of_truth",
    "test_isd_shard_covers_every_module_of_the_isd_target",
    "test_isd_shard_properties_are_not_empty_stubs",
    "test_isd_shard_fails_instead_of_skipping_without_the_target",
    "test_isd_shard_fails_when_only_the_isd_package_is_missing",
    "test_isd_shard_skip_message_names_the_build_command",
)


def shard_tests() -> tuple[str, ...]:
    """Todos los tests del shard, sin repetir: módulos, ruta vertical e infraestructura."""
    names: list[str] = []
    for declared in (*ISD_MODULES.values(), VERTICAL_TESTS, INFRA_TESTS):
        for name in declared:
            if name not in names:
                names.append(name)
    return tuple(names)


def require_target() -> None:
    """Falla si falta el backend del ISD; se salta solo si el llamador lo permite.

    Exige las dos cosas: el `_target/python` de siempre y **el paquete
    `isd_2026`**, porque un `_target/python` viejo sin él no se salta, revienta al
    importar `isd_strategies`. Un `skip` es legítimo mientras se escribe un test
    en un worktree sin build, pero nunca en un cierre: con
    `QUOD_FUZZ_REQUIRE_TARGET` puesto (CI y los cierres con
    `scripts/clerk_slot.sh`) el artefacto es obligatorio.
    """
    if _bridge.target_available() and _bridge.package_available(
        _bridge.ISD_PACKAGE
    ):
        return
    message = (
        f"Falta `_target/python` con el paquete `{_bridge.ISD_PACKAGE}` "
        f"(o el runtime `libcatala`); ejecuta `{_bridge.build_command()}` antes "
        f"del fuzzing del shard `{SHARD}`."
    )
    if os.environ.get("QUOD_FUZZ_REQUIRE_TARGET"):
        pytest.fail(message, pytrace=False)
    pytest.skip(message, allow_module_level=True)
