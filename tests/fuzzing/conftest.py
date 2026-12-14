"""Configuración compartida del fuzzing de Quod.

Registra los perfiles de Hypothesis y deja importable el backend Python que
genera `clerk build`. Los tests se saltan si `_target/python` no existe.

Perfiles (`QUOD_FUZZ_PROFILE`):

- `default` — 10.000 ejemplos por test: es la ejecución completa de la Wave
  Gate 3 de `docs/PLAN.md` y la del `schedule` nocturno de CI.
- `ci` — 1.500 por test: es el perfil de cada push en
  `.github/workflows/ci.yml`, que reparte la suite en un job por shard (ver más
  abajo) para no alargar la PR; el cierre de la Wave Gate y el `schedule`
  nocturno lanzan el perfil `default`.
- `fast` — 200 ejemplos, para iterar en local mientras se escribe un test.

Medido en el portátil de desarrollo (6 núcleos, `pytest -n auto`, 57 tests y sin
más carga en la máquina): `fast` 11 s por shard; `ci` 50 s en `lirpf` y 83 s en
`ccaa`; la suite entera en `ci`, 3 min 16 s. El perfil `default` son 6,7 veces
esos ejemplos.

Reparto por shard (`QUOD_FUZZ_SHARD`): la suite se corta por el **target de
`clerk.toml` que ejercita cada test** —`lirpf` para la Oleada 1 (`lirpf_2026`) y
`ccaa.<ccaa>` para cada comunidad de la Oleada 2 (`ccaa_2026`)—, con la tabla
`_TESTS_BY_SHARD` de este fichero como única fuente. Sin `QUOD_FUZZ_SHARD` se
ejecuta la suite entera (uso local); con un shard, solo los tests que declara ese
shard o sus descendientes (`ccaa` cubre `ccaa.galicia` y `ccaa.madrid`), de modo
que la Oleada 2B solo añade comunidades a la tabla y a la matriz de CI. La
clasificación se valida en cada recogida **de esta suite**: un test de `tests/fuzzing/`
sin shard o un nombre que ya no existe fallan la sesión en lugar de quedar sin
fuzzear en silencio. Los demás directorios de `tests/` (los pilotos de auditoría)
no pertenecen a ningún shard de fuzzing y no se clasifican aquí, de modo que
`pytest tests/` sigue funcionando.

`QUOD_FUZZ_EXAMPLES` redefine el techo de ejemplos de cualquier perfil, sin
tocar los invariantes ni las estrategias, y `HYPOTHESIS_PROFILE` funciona como
alias de `QUOD_FUZZ_PROFILE`.

Paralelismo (`pytest -n auto`, ver `flake.nix`): cada worker es un proceso con su
propia copia de este `conftest.py`, así que los perfiles y el bootstrap del
backend se registran una vez por worker. La base de ejemplos de Hypothesis sí es
compartida y va protegida con un `flock`, porque su implementación de directorio
no bloquea y varios procesos sobre el mismo árbol se pisan.
"""

from __future__ import annotations

import contextlib
import fcntl
import os
import threading
from pathlib import Path

import pytest
from hypothesis import HealthCheck, settings
from hypothesis.database import DirectoryBasedExampleDatabase

import _bridge

DEFAULT_EXAMPLES = 10_000
CI_EXAMPLES = 1_500
EXAMPLES = int(os.environ.get("QUOD_FUZZ_EXAMPLES", DEFAULT_EXAMPLES))

# La base de ejemplos vive en `_target/` (ya ignorado por git), de modo que un
# contraejemplo que encoge se reproduce en la siguiente ejecución sin ensuciar
# el árbol de trabajo.
_DATABASE_DIR = _bridge.TARGET_DIR.parent / "hypothesis-examples"
_DATABASE_LOCK = _bridge.TARGET_DIR.parent / "hypothesis-examples.lock"

_HEALTH_CHECKS = [
    HealthCheck.too_slow,
    HealthCheck.filter_too_much,
    HealthCheck.data_too_large,
]


class _LockedExampleDatabase(DirectoryBasedExampleDatabase):
    """Base de directorio segura entre los procesos de `pytest -n auto`.

    `DirectoryBasedExampleDatabase` no bloquea: dos workers que escriben o
    listan el mismo árbol a la vez pueden perder ejemplos que el otro acaba de
    guardar. Este envoltorio serializa los accesos con el `flock` de `fcntl`
    sobre un fichero hermano.

    El cerrojo es reentrante porque la propia clase base se llama a sí misma:
    `save` guarda además la clave en su entrada de metaclaves y `move` delega en
    `save`/`delete`. Pedir `flock` dos veces sobre descriptores distintos del
    mismo fichero bloquearía el proceso, así que se cuenta la profundidad y solo
    el primer nivel toma y suelta el cerrojo.
    """

    def __init__(self, path: Path, lock_path: Path) -> None:
        super().__init__(path)
        self._lock_path = lock_path
        # Estado del cerrojo por hilo: `depth` cuenta las llamadas anidadas de la
        # clase base y `handle` es el descriptor que tiene el `flock` tomado.
        self._state = threading.local()

    @contextlib.contextmanager
    def _locked(self):
        depth = getattr(self._state, "depth", 0)
        if depth == 0:
            self._state.handle = open(self._lock_path, "ab")
            fcntl.flock(self._state.handle.fileno(), fcntl.LOCK_EX)
        self._state.depth = depth + 1
        try:
            yield
        finally:
            self._state.depth = depth
            if depth == 0:
                fcntl.flock(self._state.handle.fileno(), fcntl.LOCK_UN)
                self._state.handle.close()
                self._state.handle = None

    def save(self, key: bytes, value: bytes) -> None:
        with self._locked():
            super().save(key, value)

    def delete(self, key: bytes, value: bytes) -> None:
        with self._locked():
            super().delete(key, value)

    def move(self, src: bytes, dest: bytes, value: bytes) -> None:
        with self._locked():
            super().move(src, dest, value)

    def fetch(self, key: bytes) -> list[bytes]:
        # Se materializa la lista para soltar el cerrojo al volver: el generador
        # de la clase base mantendría el fichero abierto entre `yield`s.
        with self._locked():
            return list(super().fetch(key))


def _database():
    try:
        _DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    except OSError:  # pragma: no cover - sistema de ficheros de solo lectura
        return None
    return _LockedExampleDatabase(_DATABASE_DIR, _DATABASE_LOCK)


def _profile(max_examples: int) -> settings:
    return settings(
        max_examples=max_examples,
        deadline=None,
        database=_database(),
        suppress_health_check=_HEALTH_CHECKS,
    )


settings.register_profile("default", _profile(EXAMPLES))
settings.register_profile("ci", _profile(min(EXAMPLES, CI_EXAMPLES)))
settings.register_profile("fast", _profile(min(EXAMPLES, 200)))
# `QUOD_FUZZ_PROFILE` manda; `HYPOTHESIS_PROFILE` se acepta como alias porque es
# el nombre que usa Hypothesis para lo mismo, y sin este alias un
# `HYPOTHESIS_PROFILE=fast` se cargaba y se pisaba acto seguido con `default`.
_PROFILES = ("default", "ci", "fast")
_PROFILE = os.environ.get("QUOD_FUZZ_PROFILE") or os.environ.get(
    "HYPOTHESIS_PROFILE", "default"
)
settings.load_profile(_PROFILE if _PROFILE in _PROFILES else "default")


# --------------------------------------------------------------------------- #
# Reparto por shard (`QUOD_FUZZ_SHARD`)
# --------------------------------------------------------------------------- #
#
# Criterio: el target de `clerk.toml` que ejercita cada test. `lirpf` es la
# Oleada 1 (`lirpf_2026`) y `ccaa.<ccaa>` una comunidad de la Oleada 2
# (`ccaa_2026`; un directorio de `src/ccaa/2026/<ccaa>/`). La tabla es explícita
# —no se deduce del nombre del test— por dos razones: un test puede ejercitar
# varias capas (se declara en todas ellas, así lo delata cualquiera de sus
# shards) y un test nuevo debe fallar en voz alta hasta que alguien decida dónde
# va, en vez de quedarse sin fuzzear en un shard que nadie mira. Los ids son
# jerárquicos: `ccaa` ejecuta todos los `ccaa.*`, de modo que la Oleada 2B solo
# añade comunidades a esta tabla y a la matriz de `.github/workflows/ci.yml`.
SHARD_ENV = "QUOD_FUZZ_SHARD"

_TESTS_BY_SHARD: dict[str, tuple[str, ...]] = {
    "lirpf": (
        "test_taxable_bases_reductions_are_bounded",
        "test_art_50_3_negative_general_base_is_not_raised_to_zero",
        "test_reductions_never_move_a_negative_general_base_towards_zero",
        "test_joint_filing_reduction_is_bounded",
        "test_joint_filing_negative_base_is_not_raised_to_zero",
        "test_minimo_personal_allowances",
        "test_personal_minimum_prorating_never_exceeds_the_integral_minimum",
        "test_descendant_minimum_is_divided_by_the_contributors_with_right",
        "test_ascendant_minimum_is_divided_by_the_contributors_with_right",
        "test_deceased_descendant_age_is_measured_at_the_death_date",
        "test_deceased_ascendant_age_is_measured_at_the_death_date",
        "test_deceased_ascendant_over_65_keeps_the_art_59_1_minimum",
        "test_capital_gains_exemptions_bounds",
        "test_startup_reinvestment_exemption_bounds",
        "test_imputed_income_bounds",
        "test_image_rights_imputed_income_is_not_negative",
        "test_donations_deduction_respects_the_art_69_1_limit",
        "test_donations_deduction_is_not_negative_with_a_negative_taxable_base",
        "test_state_gross_tax_minimums_and_non_negative",
        "test_state_gross_tax_is_monotone_in_the_general_base",
        "test_modelo100_core_identities",
        "test_modelo100_total_liability_is_state_plus_regional",
        "test_modelo100_negative_additional_state_deductions_do_not_raise_the_liability",
        # ADR 004 §9: contrasta la mitad del art. 68 en las tres capas
        # (`State_deductions` de `lirpf_2026` y el cierre de Galicia y Madrid).
        "test_adr_004_9_article_68_halves_agree_across_layers",
    ),
    "ccaa.galicia": (
        "test_galicia_minimum_allocation_never_exceeds_each_taxable_base",
        "test_galicia_gross_tax_is_non_negative_and_sums_the_two_bases",
        "test_galicia_taxpayer_minimum_by_age",
        "test_galicia_family_minimums_prorate_and_add_up",
        "test_galicia_birth_or_adoption_deduction",
        "test_galicia_family_and_foster_care_deductions",
        "test_galicia_childcare_and_rent_deductions",
        "test_galicia_assistance_and_internet_deductions",
        "test_galicia_company_and_market_deductions",
        "test_galicia_donations_and_agrarian_deductions",
        "test_galicia_energy_deductions",
        "test_galicia_heritage_and_village_deductions",
        "test_galicia_empty_dwelling_deductions",
        "test_galicia_subsidy_deductions",
        "test_galicia_school_materials_deduction",
        "test_galicia_tax_liability",
        # Los tres siguientes recorren las dos comunidades: viven en ambos
        # shards porque cualquiera de las dos capas puede romperlos.
        "test_regional_gross_tax_is_monotone_without_food_annuities",
        "test_regional_deductions_are_not_negative_with_out_of_domain_inputs",
        "test_adr_004_9_article_68_halves_agree_across_layers",
    ),
    "ccaa.madrid": (
        "test_madrid_gross_tax_minimums_and_non_negative",
        "test_madrid_minimums_are_non_negative_and_add_up",
        "test_madrid_birth_and_adoption_deductions",
        "test_madrid_foster_care_deductions",
        "test_madrid_lease_and_expenses_deductions",
        "test_madrid_ascendants_care_and_young_selfemployment_deductions",
        "test_madrid_vacant_and_depopulation_deductions",
        "test_madrid_deferred_housing_deductions",
        "test_madrid_education_deductions",
        "test_madrid_mortgage_interest_deductions",
        "test_madrid_studies_deductions",
        "test_madrid_large_family_deductions",
        "test_madrid_investment_deductions",
        "test_madrid_donations_deduction",
        "test_madrid_deductions_income_limits",
        "test_madrid_regional_settlement",
        # Ver la nota del shard `ccaa.galicia`.
        "test_regional_gross_tax_is_monotone_without_food_annuities",
        "test_regional_deductions_are_not_negative_with_out_of_domain_inputs",
        "test_adr_004_9_article_68_halves_agree_across_layers",
    ),
}


def _shards_by_test() -> dict[str, frozenset[str]]:
    """Test -> shards que lo declaran (la tabla los solapa a propósito)."""
    shards: dict[str, set[str]] = {}
    for shard, names in _TESTS_BY_SHARD.items():
        for name in names:
            shards.setdefault(name, set()).add(shard)
    return {name: frozenset(declared) for name, declared in shards.items()}


def _test_name(item) -> str:
    """Nombre de la función sin la parametrización de pytest, si la hubiera."""
    return getattr(item, "originalname", item.name).split("[")[0]


def _requested_shard(declared: dict[str, frozenset[str]]) -> str | None:
    """Shard pedido por `QUOD_FUZZ_SHARD`, validado contra la tabla."""
    shard = os.environ.get(SHARD_ENV, "").strip()
    if not shard:
        return None
    known = sorted({name for shards in declared.values() for name in shards})
    if not any(k == shard or k.startswith(f"{shard}.") for k in known):
        raise pytest.UsageError(
            f"{SHARD_ENV}={shard!r} no es un shard conocido. Usa uno de "
            f"{known} o un prefijo suyo (p. ej. 'ccaa')."
        )
    return shard


def _classification_error(orphans: list[str], stale: list[str]) -> str:
    lines = []
    if orphans:
        lines.append(
            "Tests sin shard en _TESTS_BY_SHARD (tests/fuzzing/conftest.py): "
            + ", ".join(orphans)
            + ". Añádelos a `lirpf` si ejercitan `lirpf_2026`, o a "
            "`ccaa.<ccaa>` si ejercitan un módulo de `src/ccaa/2026/<ccaa>/`."
        )
    if stale:
        lines.append(
            "Tests de _TESTS_BY_SHARD (tests/fuzzing/conftest.py) que ya no se "
            "recogen: " + ", ".join(stale) + ". Renómbralos o quítalos."
        )
    return "\n".join(lines)


FUZZING_DIR = Path(__file__).resolve().parent


def _is_fuzzing_item(item) -> bool:
    """Si el test recogido pertenece a esta suite y por tanto a un shard de fuzzing.

    La tabla `_TESTS_BY_SHARD` solo clasifica lo de `tests/fuzzing/`; con `pytest tests/` se
    recogen también los pilotos de auditoría (`tests/trace`, `tests/mutation`, …), que no
    ejercitan `lirpf_2026` ni `ccaa_2026` y no deben pasar por esta clasificación.
    """
    return Path(str(getattr(item, "path", item.fspath))).resolve().is_relative_to(FUZZING_DIR)


def pytest_collection_modifyitems(config, items):
    # Con `pytest -n auto` esto corre en cada worker, sobre su propia copia de
    # `items` y de la tabla: no hay estado compartido que proteger.
    by_test = _shards_by_test()
    own = [item for item in items if _is_fuzzing_item(item)]
    if own:
        collected = {_test_name(item) for item in own}
        orphans = sorted(collected - set(by_test))
        stale = sorted(set(by_test) - collected)
        if orphans or stale:
            raise pytest.UsageError(_classification_error(orphans, stale))
    shard = _requested_shard(by_test)
    if shard is None:
        return
    selected, deselected = [], []
    for item in items:
        if not _is_fuzzing_item(item):
            selected.append(item)
            continue
        shards = by_test[_test_name(item)]
        if any(name == shard or name.startswith(f"{shard}.") for name in shards):
            selected.append(item)
        else:
            deselected.append(item)
    items[:] = selected
    config.hook.pytest_deselected(items=deselected)


def pytest_configure(config):
    # Solo toca estado del proceso (sys.path, sys.modules y las `__repr__`): cada
    # worker de `pytest -n auto` lo hace sobre el suyo y no hay ficheros en juego.
    try:
        _bridge.bootstrap()
    except _bridge.TargetUnavailable:
        pass
