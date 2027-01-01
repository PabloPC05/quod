#!/usr/bin/env python3
"""Señala entradas de importe o porcentaje que ningún test ejercita con un valor distinto de cero.

Un límite conjunto mal agrupado pasa todos los tests si el segundo sumando vale siempre cero. Este
aviso no bloquea: orienta dónde faltan casos. Solo mira las entradas `money` y `decimal` que algún
test define directamente con un literal; no ve los valores que llegan por otra vía.

Uso:  python3 scripts/check_zero_only_inputs.py   (lista los casos; siempre sale con código 0)
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

BLOCK = re.compile(r"^```catala\s*$(.*?)^```", re.M | re.S)
COMMENT = re.compile(r"#(?!\[).*")
TEST_SCOPE = re.compile(r"^(?:declaration )?scope (\w+):", re.M)
SUBSCOPE = re.compile(r"^\s*(?:input |output |internal |context )*(\w+) scope (\w+)\.(\w+)", re.M)
DEFINITION = re.compile(r"\bdefinition (\w+)\.(\w+) equals\s+(\S[^\n]*)")
ZERO = re.compile(r"-?\$?0+(?:\.0+)?%?$")
NUMBER = re.compile(r"-?\$?\d[\d,]*(?:\.\d+)?%?$")


def run(root: Path) -> list[str]:
    """Devuelve `Modulo.Ambito.entrada` de cada entrada que los tests solo fijan a cero."""
    zero: set[tuple[str, str, str]] = set()
    nonzero: set[tuple[str, str, str]] = set()
    for path in sorted((root / "src").glob("*/tests/*.catala_en.md")):
        code = COMMENT.sub("", "\n".join(BLOCK.findall(path.read_text(encoding="utf-8"))))
        pieces = TEST_SCOPE.split(code)
        targets: dict[str, dict[str, tuple[str, str]]] = defaultdict(dict)
        bodies = list(zip(pieces[1::2], pieces[2::2]))
        for scope, body in bodies:
            for name, module, target in SUBSCOPE.findall(body):
                targets[scope][name] = (module, target)
        for scope, body in bodies:
            for name, field, value in DEFINITION.findall(body):
                if name not in targets[scope]:
                    continue
                key = (*targets[scope][name], field)
                value = value.strip()
                if not ZERO.fullmatch(value):
                    nonzero.add(key)
                elif NUMBER.fullmatch(value) and ("$" in value or "." in value or "%" in value):
                    zero.add(key)
    return sorted(".".join(key) for key in zero - nonzero)


def main() -> int:
    findings = run(Path(__file__).resolve().parents[1])
    print("\n".join(findings))
    print(f"\n{len(findings)} entrada(s) que los tests solo fijan a cero.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
