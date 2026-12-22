"""Medianas de validación y generación en memoria. No reutiliza veredictos."""
import json
import statistics
import time
from generate import REGISTRY, validate, render
from changes import compare


def measure(action, repeats=11):
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        action()
        times.append(time.perf_counter()-start)
    return round(statistics.median(times)*1000, 3)


if __name__ == "__main__":
    items = json.loads(REGISTRY.read_text())
    print(json.dumps({
        "repetitions": 11,
        "validate_ms": measure(lambda: [validate(i) for i in items]),
        "validate_and_render_ms": measure(lambda: [render(i) for i in items]),
        "diff_ms": measure(lambda: list(compare())),
    }, indent=2))
