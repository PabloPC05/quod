"""Pruebas de infraestructura del shard `isd` (no fuzzean ningún *scope*).

Deciden si el shard prueba algo de verdad, y por eso corren **sin** backend:
aunque falte `_target/python` tienen que ejecutarse y decir qué falta.

- El shard está en la única fuente del reparto (`tests/fuzzing/conftest.py`), de
  modo que `QUOD_FUZZ_SHARD=isd` y la matriz de CI lo encuentran.
- Cada módulo del `[[target]] isd_2026` de `clerk.toml` tiene al menos una
  propiedad y ninguna propiedad del shard se queda fuera del mapa, así que un
  módulo nuevo no puede entrar sin test ni un test sin módulo.
- Ninguna propiedad registrada es un stub: el AST de `test_isd_invariants.py`
  tiene que tener al menos un `assert` y un `@given` por test.
- Sin `_target/python`, o con un `_target/python` que no trae el paquete
  `isd_2026`, el shard **falla** con `QUOD_FUZZ_REQUIRE_TARGET=1` y, sin esa
  variable, el mensaje del `skip` dice qué comando ejecutar: no hay skip que no
  deje rastro. Las dos carencias se prueban por separado, porque
  `_bridge.runtime_available()` no mira el paquete del target estatal.
- El requisito se evalúa **por shard**: con `QUOD_FUZZ_SHARD=lirpf` el módulo se
  salta sin mirar el artefacto, así que un build sin `isd_2026` no tumba la
  recogida de otro shard antes de la deselección.
"""

from __future__ import annotations

import ast
import tomllib
from pathlib import Path

import pytest

import conftest
import isd_shard
import shard_selection

FUZZING_DIR = Path(__file__).resolve().parent
REPO_ROOT = FUZZING_DIR.parents[1]
INVARIANTS_FILE = FUZZING_DIR / "test_isd_invariants.py"


def _clerk_target_modules() -> tuple[str, ...]:
    """Módulos del `[[target]] isd_2026` de `clerk.toml`, en el orden del fichero."""
    data = tomllib.loads((REPO_ROOT / "clerk.toml").read_text(encoding="utf-8"))
    for target in data["target"]:
        if target.get("name") == "isd_2026":
            return tuple(target["modules"])
    raise AssertionError("`clerk.toml` no tiene el `[[target]] isd_2026`")


def _invariant_functions() -> dict[str, ast.FunctionDef]:
    tree = ast.parse(INVARIANTS_FILE.read_text(encoding="utf-8"))
    return {
        node.name: node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }


def test_isd_shard_is_registered_in_the_single_source_of_truth():
    """`conftest._TESTS_BY_SHARD` es la única fuente del reparto (`QUOD_FUZZ_SHARD`)."""
    assert isd_shard.SHARD == "isd"
    assert "isd" in conftest._TESTS_BY_SHARD

    # El shard se declara completo: el mapa de módulos, la ruta vertical y la
    # infraestructura son exactamente los tests que conftest asigna a `isd`.
    # Un test nuevo obliga a decir qué módulo ejerce; uno borrado, a quitarlo.
    assert set(conftest._TESTS_BY_SHARD["isd"]) == set(isd_shard.shard_tests())

    # Sin ids repetidos: el reparto de CI no debe ejecutar dos veces el mismo test.
    assert len(isd_shard.shard_tests()) == len(set(isd_shard.shard_tests()))


def test_isd_shard_covers_every_module_of_the_isd_target():
    """Ningún módulo implementado de `isd_2026` se queda sin fuzzear."""
    target_modules = _clerk_target_modules()

    # Los módulos del mapa son los del target: ni huérfanos ni módulos inventados.
    assert set(isd_shard.ISD_MODULES) == set(target_modules)

    for module, tests in isd_shard.ISD_MODULES.items():
        assert tests, f"`{module}` no declara ninguna propiedad"

    # Y todo test del shard está atribuido a un módulo, a la ruta vertical o a la
    # propia infraestructura (los tres grupos del mapa).
    attributed = {
        *(test for tests in isd_shard.ISD_MODULES.values() for test in tests),
        *isd_shard.VERTICAL_TESTS,
        *isd_shard.INFRA_TESTS,
        *isd_shard.NON_VACUITY_TESTS,
        *isd_shard.COLLECTION_TESTS,
    }
    assert set(isd_shard.shard_tests()) == attributed


def test_isd_shard_properties_are_not_empty_stubs():
    """Una propiedad registrada tiene que sortear datos y afirmar algo."""
    functions = _invariant_functions()

    for test_name in (*isd_shard.VERTICAL_TESTS, *_module_tests()):
        assert test_name in functions, (
            f"{test_name} está en el mapa del shard y no en "
            f"{INVARIANTS_FILE.name}"
        )
        function = functions[test_name]
        assert any(
            isinstance(node, ast.Assert) for node in ast.walk(function)
        ), f"{test_name} no tiene ninguna aserción: sería un verde vacío"
        decorators = " ".join(ast.unparse(node) for node in function.decorator_list)
        assert "given(" in decorators, f"{test_name} no está fuzzeado con @given"


def test_isd_shard_fails_instead_of_skipping_without_the_target(monkeypatch):
    """Con `QUOD_FUZZ_REQUIRE_TARGET` el backend ausente es un fallo, no un skip."""
    monkeypatch.delenv(shard_selection.SHARD_ENV, raising=False)
    monkeypatch.setattr(isd_shard._bridge, "runtime_available", lambda: False)
    monkeypatch.setattr(isd_shard._bridge, "package_available", lambda name: False)
    monkeypatch.setenv("QUOD_FUZZ_REQUIRE_TARGET", "1")

    with pytest.raises(pytest.fail.Exception) as failure:
        isd_shard.require_target()

    assert "_target/python" in str(failure.value)


def test_isd_shard_fails_when_only_the_isd_package_is_missing(monkeypatch):
    """Un `_target/python` viejo sin `isd_2026` no se salta: falla con el comando."""
    monkeypatch.delenv(shard_selection.SHARD_ENV, raising=False)
    monkeypatch.setattr(isd_shard._bridge, "runtime_available", lambda: True)
    monkeypatch.setattr(isd_shard._bridge, "package_available", lambda name: False)
    monkeypatch.setenv("QUOD_FUZZ_REQUIRE_TARGET", "1")

    with pytest.raises(pytest.fail.Exception) as failure:
        isd_shard.require_target()

    assert isd_shard._bridge.ISD_PACKAGE in str(failure.value)
    assert "clerk build" in str(failure.value)


def test_isd_shard_skip_message_names_the_build_command(monkeypatch):
    """Sin la variable, el skip dice qué ejecutar: no hay verde silencioso."""
    monkeypatch.delenv(shard_selection.SHARD_ENV, raising=False)
    monkeypatch.setattr(isd_shard._bridge, "runtime_available", lambda: False)
    monkeypatch.setattr(isd_shard._bridge, "package_available", lambda name: False)
    monkeypatch.delenv("QUOD_FUZZ_REQUIRE_TARGET", raising=False)

    with pytest.raises(pytest.skip.Exception) as skipped:
        isd_shard.require_target()

    message = str(skipped.value)
    assert "clerk build" in message
    assert isd_shard._bridge.ISD_PACKAGE in message


def test_isd_shard_skips_when_the_selection_is_another_shard(monkeypatch):
    """Con `QUOD_FUZZ_SHARD=lirpf` el requisito del ISD no se evalúa siquiera."""
    monkeypatch.setenv(shard_selection.SHARD_ENV, "lirpf")
    monkeypatch.setenv("QUOD_FUZZ_REQUIRE_TARGET", "1")
    monkeypatch.setattr(isd_shard._bridge, "runtime_available", lambda: False)
    monkeypatch.setattr(isd_shard._bridge, "package_available", lambda name: False)

    with pytest.raises(pytest.skip.Exception) as skipped:
        isd_shard.require_target()

    message = str(skipped.value)
    assert "lirpf" in message
    # El mensaje no habla del artefacto del ISD: no ha llegado a mirarlo.
    assert isd_shard._bridge.ISD_PACKAGE not in message


def _module_tests() -> tuple[str, ...]:
    return tuple(test for tests in isd_shard.ISD_MODULES.values() for test in tests)
