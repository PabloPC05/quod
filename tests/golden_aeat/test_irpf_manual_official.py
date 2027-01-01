"""Contraste sin red de los ejemplos de Renta 2025 con los dos paquetes LIRPF.

Cada prueba identifica un ejemplo, un módulo y un backend. Una comparación
con el paquete 2026 conserva los hechos de 2025, sin certificar otro ejercicio.
"""

import fcntl
import json
import os
import subprocess
import sys
from collections import defaultdict
from dataclasses import replace
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "engine"))

import bridge
import vertical_catala as python

DATA = json.loads((HERE / "irpf_official/manual_renta_2025_cases.json").read_bytes())
SCOPES = DATA["scopes"]
CASES = {case["id"]: case for case in DATA["cases"]}
AEAT = "https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/"


@pytest.fixture(scope="module")
def build():
    packages = ("lirpf_2025", "lirpf_2026")
    slot = "scripts/clerk_slot.sh"
    with Path(__file__).open() as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not all(python.available(p) and (bridge.C_DIR / p).is_dir() for p in packages):
            subprocess.run([slot, "clerk", "build", *packages], cwd=ROOT, check=True)
        subprocess.run(
            [slot, "make", "-C", "_target/c", "CLERK_TARGETS=libcatala " + " ".join(packages),
             f"LDFLAGS={os.environ.get('LDFLAGS', '')} -Wl,-rpath,{bridge.C_DIR}",
             "libcatala.so", *(f"{p}.so" for p in packages)],
            cwd=ROOT, check=True,
        )


@pytest.fixture(params=["python", "c"])
def backend(request, build):
    if request.param == "python":
        yield python
    else:
        try:
            yield bridge
        finally:
            bridge.free()


# Los tipos de los familiares son locales al módulo anual.
FAMILY_TYPES = {
    "relative_kind": "DisabledRelativeKind",
    "disability_level": "Fiscal_types.DisabilityLevel",
    "spouse_disability_level": "Fiscal_types.DisabilityLevel",
    "months_meeting_requirements": "integer",
    "taxpayers_sharing_deduction": "integer",
}


def _inputs(backend, module, package, scope, check):
    config = SCOPES[check["scope"]]
    values = (config.get("defaults", {}) | check["inputs"]
              | check.get("inputs_by_module", {}).get(module, {}))
    types = config.get("types", {})
    if scope == "RealEstateDeductibleExpenses":
        # En 2025 el ámbito solo contempla inmuebles. En 2026 hay que
        # seleccionar Property. El divisor de UseRight se evalúa incluso
        # para Property, por lo que su valor neutro es 1, nunca 0.
        values.update(asset="Property", simplified_amortization_coefficient="0",
                      use_right_term_years=1, use_right_is_lifelong=False)
        types = types | {"asset": "RealEstateIncomeAsset", "use_right_term_years": "integer",
                         "simplified_amortization_coefficient": "decimal"}

    def convert(kind, value):
        if kind is None:
            if type(value) is bool:
                return backend.boolean(value)
            assert type(value) is int
            return backend.money(value)
        if kind == "integer":
            return backend.integer(value)
        if kind == "decimal":
            return backend.decimal(value)
        if kind.startswith("optional of "):
            inner = kind.removeprefix("optional of ")
            return backend.option(None if value is None else convert(inner, value))
        if kind == "money":
            return backend.money(value)
        if kind.startswith("list of "):
            return backend.array([convert(kind.removeprefix("list of "), item) for item in value])
        owner, _, name = kind.rpartition(".")
        if not owner and module.endswith("_2025"):
            name += "2025"
        if isinstance(value, dict):
            fields = {k: convert(FAMILY_TYPES.get(k), v) for k, v in value.items()}
            if backend is bridge:
                return bridge.structure(module, name, package, **fields)
            return getattr(python.module(module, package), name)(**fields)
        return backend.enum(getattr(backend.module(owner or module, package), name), value)

    return {k: convert(types.get(k), v) for k, v in values.items()}


def _run(backend, module, scope, package, inputs):
    # Dos diferencias de nombres en Catala 1.3.2. Las clases Python pierden
    # el guion de _2025 y los símbolos de DT9 separan ambas mayúsculas.
    if backend is python and (scope.endswith("_2025") or "DT9" in scope):
        generated = python.module(module, package)
        struct = getattr(generated, scope.replace("_2025", "2025") + "In")
        function = getattr(generated, python._snake(scope).replace("_dt9", "_d_t9"))
        return function(struct(**{k + "_in": v for k, v in inputs.items()}))
    if backend is bridge and "DT9" in scope:
        spec = bridge.scope_spec(module, scope, package)
        symbol = spec.function.replace("_dt9", "_d_t9")
        key = (package, module, scope)
        with patch.dict(bridge._specs, {key: replace(spec, function=symbol)}):
            return bridge.run(module, scope, package, **inputs)
    return backend.run(module, scope, package, **inputs)


def _modules(case):
    return sorted({m for check in case["checks"] for m in SCOPES[check["scope"]]["targets"]})


def test_fuentes():
    assert DATA["exercise"] == 2025 and len(CASES) == len(DATA["cases"]) == 36
    assert {m for case in CASES.values() for m in _modules(case)} == DATA["tickets"].keys()
    assert len(DATA["tickets"]) == 28
    assert sum(len(_modules(c)) for c in CASES.values()) == 90
    assert len({(c["url"], c["section"]) for c in CASES.values()}) == len(CASES)
    for case in CASES.values():
        assert case["url"].startswith(AEAT + f"c{case['chapter']:02}-")
        assert case["section"] and case["literal"] and all(case["literal"])
        assert case["checks"] and all(check["expected"] for check in case["checks"])
        for check in case["checks"]:
            erratum = check.get("manual_erratum", {"differences": {}})
            assert "manual_erratum" not in check or erratum["reason"]
            for module, findings in erratum["differences"].items():
                assert module in SCOPES[check["scope"]]["targets"]
                for field, finding in findings.items():
                    expected = check["expected"][field.removesuffix(".chain")]
                    assert finding["catala_cents"] - expected == finding["delta_cents"] != 0
        if "total" in case:
            parts = [c["expected"][case["total"]["field"]] for c in case["checks"]
                     if case["total"]["field"] in c["expected"]]
            assert len(parts) >= 2 and sum(parts) == case["total"]["expected_cents"]


def test_cierres_registrados():
    """Conservar la evidencia disponible. Los cierres nuevos pueden completar un ticket."""
    registry = json.loads((ROOT / "docs/AUDIT_REGISTRY.json").read_bytes())["tickets"]
    snapshot = DATA["registry_roles"]
    assert snapshot.keys() == set(DATA["tickets"].values())
    for module, ticket in DATA["tickets"].items():
        closures = registry.get(ticket, {})
        for closure in closures.values():
            assert closure["module"] == module
            assert closure["checks"] and not closure["failed_checks"] and not closure["blocking_doubts"]
        assert closures.keys() >= set(snapshot[ticket]), ticket


@pytest.mark.parametrize("case_id,module", [(c["id"], m) for c in CASES.values() for m in _modules(c)])
def test_manual(backend, case_id, module):
    case = CASES[case_id]
    package = "lirpf_2025" if module.endswith("_2025") else "lirpf_2026"
    differences = {}
    errata = {}
    prior = defaultdict(list)
    total = case.get("total", {})
    parts = []
    for index, check in enumerate(case["checks"]):
        scope = SCOPES[check["scope"]]["targets"].get(module)
        if not scope:
            continue
        for field, finding in check.get("manual_erratum", {"differences": {}})["differences"].get(module, {}).items():
            official = check["expected"][field.removesuffix(".chain")]
            errata[f"{index}.{scope}.{field}"] = (official, finding["catala_cents"], finding["delta_cents"])
        inputs = _inputs(backend, module, package, scope, check)
        result = _run(backend, module, scope, package, inputs)
        # Conservar el contraste aislado aunque un error previo se compense
        # en la salida final. Comprobar también el resultado encadenado.
        chained = {}
        for name, output in check.get("chain", {}).items():
            assert prior[output] and name in inputs
            chained[name] = backend.money(sum(prior[output]))
        if chained:
            end = _run(backend, module, scope, package, inputs | chained)
        for field, expected in check["expected"].items():
            if field == "withholding_rate":
                rate = backend.reading_decimal(module, scope, result, field).rate_text
                assert Fraction(rate) == Fraction(expected)
                continue
            assert type(expected) is int
            actual = int(getattr(result, field))
            prior[field].append(actual)
            if chained:
                final = int(getattr(end, field))
                if final != expected:
                    differences[f"{index}.{scope}.{field}.chain"] = (expected, final, final - expected)
            if field == total.get("field"):
                parts.append(actual)
            if actual != expected:
                differences[f"{index}.{scope}.{field}"] = (expected, actual, actual - expected)
    if parts:
        assert len(parts) >= 2
        expected = total["expected_cents"]
        if sum(parts) != expected:
            differences["total"] = (expected, sum(parts), sum(parts) - expected)
    assert differences == errata, (
        f"{case['url']} (AEAT, Catala, Δ) en céntimos {differences}. Erratas del Manual: {errata}")
