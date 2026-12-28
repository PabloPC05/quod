"""Regresión de la recogida por shard: nada de esto necesita un motor, salvo el último.

Cuatro escenarios que se comprueban **con un `pytest` real en un subproceso**,
porque el fallo que cubren vivía en la recogida, no en una función:

1. `pytest tests/fuzzing` sin `_target/python` y sin `QUOD_FUZZ_REQUIRE_TARGET`:
   las propiedades se saltan y la sesión termina en verde con los tests de
   infraestructura recogidos. Antes, el módulo saltado dejaba sus nombres fuera
   de la recogida y la clasificación de `conftest.py` los contaba como obsoletos:
   `exit 4` por «stale» en vez de omitir.
2. `QUOD_FUZZ_SHARD=lirpf QUOD_FUZZ_REQUIRE_TARGET=1` sobre un `_target/python`
   que solo trae los paquetes históricos: verde. Antes, `test_isd_invariants.py`
   importaba `isd_shard.require_target()` a nivel de módulo y fallaba antes de
   que la deselección pudiera quitar los tests del ISD.
3. `QUOD_FUZZ_SHARD=isd QUOD_FUZZ_REQUIRE_TARGET=1` sobre ese mismo artefacto
   parcial: falla, y el mensaje dice qué paquete falta y qué comando ejecutar.
   Un skip silencioso dejaría verde un shard que no ha fuzzeado nada.
4. `QUOD_FUZZ_SHARD=isd` sobre un `_target/python` que solo trae `isd_2026`:
   verde y con todas las propiedades del shard recogidas, así que el shard del ISD
   no depende de los paquetes de las otras oleadas.

El escenario 1 corre siempre; 2, 3 y 4 se saltan con el comando de build en el
mensaje si el artefacto que necesitan no está construido. Los dos primeros
escenarios usan una copia del árbol de pruebas en `tmp_path` —`tests/fuzzing/`
y `clerk.toml`—, de modo que nunca se toca el `_target/python` del checkout.

La lógica de clasificación se prueba además sin subproceso, sobre
`conftest._classify`: un huérfano y un obsoleto reales tienen que seguir
detectándose aunque los módulos saltados se toleren.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import _bridge
import conftest

FUZZING_DIR = Path(__file__).resolve().parent
REPO_ROOT = FUZZING_DIR.parents[1]

# Entorno que el `pytest` interno no debe heredar: el shard, el techo de
# ejemplos y el requisito de artefacto se fijan en cada escenario.
_INHERITED_ENV = (
    "QUOD_FUZZ_SHARD",
    "QUOD_FUZZ_PROFILE",
    "QUOD_FUZZ_EXAMPLES",
    "QUOD_FUZZ_REQUIRE_TARGET",
    "HYPOTHESIS_PROFILE",
    "HYPOTHESIS_SEED",
    "PYTEST_ADDOPTS",
    "PYTHONPATH",
)


def _copy_suite(root: Path) -> Path:
    """Copia `tests/fuzzing/` y `clerk.toml` a `root` y devuelve la raíz del repo falso."""
    shutil.copytree(
        FUZZING_DIR,
        root / "tests" / "fuzzing",
        ignore=shutil.ignore_patterns("__pycache__"),
    )
    # La recogida de IRPF 2025 importa la ruta vertical incluso sin backend.
    # Copiar los módulos mantiene REPO_ROOT dentro de la réplica sin artefactos.
    (root / "engine").mkdir()
    for module in (REPO_ROOT / "engine").glob("*.py"):
        shutil.copy2(module, root / "engine")
    shutil.copy2(REPO_ROOT / "clerk.toml", root / "clerk.toml")
    return root


def _partial_target(root: Path, packages: tuple[str, ...]) -> None:
    """`_target/python` con enlaces a los paquetes pedidos del build real, y solo a ellos."""
    missing = [
        package for package in packages if not _bridge.package_available(package)
    ]
    if not _bridge.runtime_available():
        missing.append("libcatala")
    if missing:
        pytest.skip(
            "requiere `clerk build` con "
            + ", ".join(missing)
            + f"; el escenario se salta con `{_bridge.build_command()}`."
        )
    target = root / "_target" / "python"
    target.mkdir(parents=True)
    for package in (*packages, "libcatala"):
        (target / package).symlink_to(_bridge.TARGET_DIR / package, target_is_directory=True)


def _run(root: Path, **environment: str) -> subprocess.CompletedProcess[str]:
    """`pytest --collect-only` en `root` con el entorno limpio y el shard pedido."""
    env = {
        name: value
        for name, value in os.environ.items()
        if name not in _INHERITED_ENV
    }
    env.update(
        {
            "QUOD_FUZZ_PROFILE": "fast",
            "PYTHONDONTWRITEBYTECODE": "1",
            **environment,
        }
    )
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "tests/fuzzing",
            "--collect-only",
            "-q",
            "-p",
            "no:cacheprovider",
        ],
        cwd=root,
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
    )


def _collected(result: subprocess.CompletedProcess[str]) -> set[str]:
    """Nombres de test recogidos, leídos de la salida de `--collect-only -q`."""
    names = set()
    for line in result.stdout.splitlines():
        if "::" in line:
            names.add(line.split("::")[-1].strip())
    return names


def test_shard_collection_without_the_backend_skips_instead_of_failing(tmp_path):
    """Sin `_target/python`, la suite se omite y no falla por nombres obsoletos."""
    root = _copy_suite(tmp_path / "sin-build")
    result = _run(root)

    assert result.returncode == 0, result.stdout + result.stderr
    # Los tests de infraestructura se recogen: son los que dicen qué falta.
    collected = _collected(result)
    assert "test_isd_shard_fails_instead_of_skipping_without_the_target" in collected
    # Y las propiedades no se recogen (módulo saltado), sin que la clasificación
    # las cuente como obsoletas ni la sesión termine en `exit 4`.
    assert (
        "test_isd_family_business_reduction_requires_every_condition_of_article_20_6"
        not in collected
    )
    assert "que ya no se recogen" not in result.stdout + result.stderr


def test_shard_collection_historical_shard_is_strict_without_the_isd_package(tmp_path):
    """`lirpf` con `REQUIRE_TARGET=1` y un build sin `isd_2026` no falla al importar ISD."""
    root = _copy_suite(tmp_path / "shard-historico")
    _partial_target(root, (_bridge.PACKAGE, _bridge.CCAA_PACKAGE))
    result = _run(
        root, QUOD_FUZZ_SHARD="lirpf", QUOD_FUZZ_REQUIRE_TARGET="1"
    )

    assert result.returncode == 0, result.stdout + result.stderr
    collected = _collected(result)
    assert "test_minimo_personal_allowances" in collected
    assert "test_galicia_tax_liability" not in collected
    assert "test_isd_state_tariff_is_monotone_in_the_taxable_base" not in collected


def test_shard_collection_isd_shard_fails_without_the_isd_package(tmp_path):
    """`isd` con `REQUIRE_TARGET=1` y el paquete ausente falla, con el comando."""
    root = _copy_suite(tmp_path / "shard-isd-sin-paquete")
    _partial_target(root, (_bridge.PACKAGE, _bridge.CCAA_PACKAGE))
    result = _run(root, QUOD_FUZZ_SHARD="isd", QUOD_FUZZ_REQUIRE_TARGET="1")

    output = result.stdout + result.stderr
    assert result.returncode != 0, output
    assert _bridge.ISD_PACKAGE in output
    assert "clerk build" in output


def test_shard_collection_isd_shard_collects_every_property_with_the_isd_package(
    tmp_path,
):
    """`isd` en un build que solo trae `isd_2026` recoge todas sus propiedades."""
    root = _copy_suite(tmp_path / "shard-isd")
    _partial_target(root, (_bridge.ISD_PACKAGE,))
    result = _run(root, QUOD_FUZZ_SHARD="isd", QUOD_FUZZ_REQUIRE_TARGET="1")

    assert result.returncode == 0, result.stdout + result.stderr
    collected = _collected(result)
    declared = set(conftest._TESTS_BY_SHARD["isd"])
    assert declared <= collected
    # Nada del shard histórico se recoge en esta selección.
    assert "test_minimo_personal_allowances" not in collected


def test_shard_classification_flags_orphans_and_stale_names():
    """La clasificación tolera módulos saltados y sigue cazando huérfanos y obsoletos."""
    live = Path("/repo/tests/fuzzing/test_vivo.py")
    skipped = Path("/repo/tests/fuzzing/test_saltado.py")
    defined = {
        "test_vivo": live,
        "test_desactivado": live,
        "test_saltado": skipped,
        "test_renombrado": live,
    }
    table = {"test_vivo", "test_desactivado", "test_saltado", "test_renombrado"}
    collected = {"test_vivo", "test_nuevo_sin_shard"}

    orphans, stale = conftest._classify(table, collected, defined, {live})

    assert orphans == ["test_nuevo_sin_shard"]
    # `test_renombrado` ya no lo define nadie y `test_desactivado` vive en un
    # módulo que sí se recoge: los dos son obsoletos. `test_saltado` no, porque
    # su módulo no ha producido items.
    assert stale == ["test_desactivado", "test_renombrado"]

    # Y la tabla real no tiene ni huérfanos ni obsoletos frente a los ficheros,
    # aunque ningún módulo se haya recogido todavía.
    table_now = set(conftest._shards_by_test())
    files = conftest._declared_tests_by_file()
    assert conftest._classify(table_now, set(), files, set()) == ([], [])


def test_missing_artifacts_names_the_runtime_and_each_absent_package(monkeypatch):
    """El generador de fuzz pide el artefacto de su paquete, y el mensaje dice cuál falta.

    Regresión de la cabecera del fichero generado: antes se saltaba entero si faltaban
    `lirpf_2026` o `ccaa_2026` —aunque su propio paquete estuviera construido— y un fichero
    saltado no es un test fallido. Ahora la recogida falla y el mensaje nombra lo que falta.
    """
    monkeypatch.setattr(_bridge, "runtime_available", lambda: True)
    monkeypatch.setattr(_bridge, "package_available", lambda package: package == "ccaa_2026")

    assert _bridge.missing_artifacts(["ccaa_2026"]) == []
    assert _bridge.missing_artifacts(["ccaa_2026", "ip_2026"]) == ["ip_2026"]

    monkeypatch.setattr(_bridge, "runtime_available", lambda: False)
    assert _bridge.missing_artifacts(["ccaa_2026"]) == ["libcatala"]
