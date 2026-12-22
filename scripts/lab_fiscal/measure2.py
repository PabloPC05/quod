"""Contraste sobre los mismos artículos y la misma referencia por parámetro."""
import json
from decimal import Decimal
from statistics import median
from timeit import repeat
from extract import regex
from round2 import PLAN, load, render, typed, extract, CLASSES

UNITS = {"lower": "años", "upper": "años", "fixed": "euros", "strict_age": "años",
         "window": "años", "strict_limit": "euros", **dict.fromkeys(CLASSES, "porcentajes")}


def normalise(params):
    return {(UNITS[k], v) for k, v in params.items()}


def flatten(quantities):
    return {(unit, Decimal(x)) for unit, nums in quantities.items() for x in nums}


def microseconds(fn, n):
    return round(median(repeat(fn, number=n, repeat=7))*1e6/n, 2)


def score(plan):
    _, parts = load(plan)
    kind = plan["kind"]
    text = "\n".join(parts.values())
    expected = {k: Decimal(v) for k, v in plan["expected"].items()}
    reference = normalise(expected)
    row = dict(ticket=plan["ticket"], expected=len(reference), methods={})
    methods = {
        "previous": lambda: flatten(regex(text)),
        "typed": lambda: flatten(typed(text)),
        "context": lambda: normalise(extract(kind, parts)),
    }
    for method, fn in methods.items():
        found = fn()
        row["methods"][method] = dict(correct=len(found & reference), extra=len(found-reference),
                                      missing=len(reference-found), exact=found == reference,
                                      us=microseconds(fn, 200))
    row["roles_exact"] = extract(kind, parts) == expected
    row["render_us"] = microseconds(lambda: render(plan), 2)
    return row


if __name__ == "__main__":
    print(json.dumps([score(p) for p in json.loads(PLAN.read_text())], indent=2))
