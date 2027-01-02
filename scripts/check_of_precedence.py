#!/usr/bin/env python3
"""Detecta llamadas `of` con varios argumentos seguidas de un operador sin paréntesis.

En Catala 1.3.2, la lista de argumentos de `X of a, b` acaba en el primer operador que no
está entre paréntesis (docs/CATALA_1X_SPEC.md §6): `Money.max of $0, a - b` se lee como
`(Money.max of $0, a) - b`, no como `Money.max of $0, (a - b)`. Esto es una fuente de
errores silenciosos cuando el autor pretendía lo segundo.

Este comprobador recorre los bloques Catala de `src/` y señala cada llamada `of` con dos o
más argumentos separados por comas tras la cual aparece un operador binario (`+`, `-`, `*`,
`/`) al nivel de paréntesis de la propia llamada, es decir, un operador que Catala aplicará
al RESULTADO de la llamada en lugar de al último argumento.

Se consideran seguros, y no se señalan:

- `f of a, (b * c)`: el operador está dentro del paréntesis del último argumento.
- `(f of a, b) * c`: la llamada completa está entre paréntesis.
- `f of a + b`: un solo argumento; no hay ambigüedad de agrupamiento.

No se señalan texto legal (fuera de bloques ```catala), comentarios (`#` hasta fin de línea)
ni cadenas de texto. Soporta expresiones de varias líneas.

Uso:  python3 scripts/check_of_precedence.py [directorio...]
Salida: una línea por caso con archivo, línea y expresión; código de salida 1 si hay casos.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

# Patrón de llamada `of`: `Money.max of`, `Decimal.min of`, `available_tax of`, etc.
CALL_PATTERN = re.compile(
    r"\b(?:[A-Z][A-Za-z0-9_]*\.[a-z_][A-Za-z0-9_]*|[a-z_][A-Za-z0-9_]*)\s+of\b"
)

# Módulos de la biblioteca estándar cuyos `of` admiten varios argumentos posicionales.
STDLIB_MODULES = {
    "Money", "Decimal", "Integer", "Date", "List", "Period", "Duration", "Text", "Optional",
}

# Helpers del proyecto sabidos de varios argumentos posicionales (declaration … depends on
# a, b, c …). Los de un solo argumento no pueden ser ambiguos y no hace falta listarlos.
MULTI_ARG_HELPERS = {
    "available_tax", "asset_share", "apportioned_tax",
}

# Operadores binarios que, apareciendo al nivel de la llamada, deciden el agrupamiento.
BINARY_OPERATORS = {"+", "-", "*", "/"}

# Palabras clave que inician una nueva sentencia Catala al principio de línea.
# `then` y `else` cierran la rama anterior de un `if…then…else`, por lo que una
# llamada `of` dentro de esa rama ya ha terminado al llegar a ellas.
STATEMENT_KEYWORDS = {
    "definition", "assertion", "scope", "declaration", "label", "exception",
    "under", "consequence", "input", "output", "internal", "then", "else",
}

# Placeholder para las comas internas de literales monetarios ($3,000.00 → $3\x00000.00).
MONEY_COMMA_PLACEHOLDER = "\x00"

# Literal monetario: $ seguido de dígitos con separadores de millares (coma seguida de
# exactamente 3 dígitos) y decimales opcionales. `$0, a` → el `,` NO es parte del literal.
# `$3,000.00` → las comas SÍ son parte del literal.
MONEY_LITERAL_PATTERN = re.compile(r"\$[0-9]{1,3}(?:,[0-9]{3})*(?:\.[0-9]+)?|\$[0-9]+(?:\.[0-9]+)?")


@dataclass
class Finding:
    """Un caso de llamada `of` multi-argumento seguida de operador sin paréntesis."""

    path: Path
    line: int
    expression: str


def _preprocess_line(line: str) -> str:
    """Pre-procesa una línea de código Catala para el escaneo.

    - Elimina comentarios `#…` (no dentro de cadenas).
    - Sustituye el contenido de cadenas por espacios (manteniendo posiciones).
    - Sustituye las comas internas de literales monetarios (`$3,000.00`) por un
      placeholder para que no se confundan con separadores de argumentos.
    """
    # Primero: comentarios y cadenas.
    result = []
    in_string = False
    i = 0
    while i < len(line):
        c = line[i]
        if c == '"' and (i == 0 or line[i - 1] != "\\"):
            in_string = not in_string
            result.append(c)
        elif c == "#" and not in_string:
            break
        elif in_string:
            result.append(" ")
        else:
            result.append(c)
        i += 1
    code = "".join(result)

    # Segundo: comas internas de literales monetarios.
    def replace_money_commas(m: re.Match) -> str:
        return m.group(0).replace(",", MONEY_COMMA_PLACEHOLDER)

    code = MONEY_LITERAL_PATTERN.sub(replace_money_commas, code)
    return code


def _iter_catala_blocks(path: Path):
    """Yield (line_number, line_text) para cada línea dentro de un bloque ```catala."""
    in_block = False
    with open(path, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, start=1):
            line = raw.rstrip("\n")
            stripped = line.strip()
            if not in_block:
                if stripped.startswith("```catala"):
                    in_block = True
                continue
            if stripped.startswith("```"):
                in_block = False
                continue
            yield lineno, line


def _find_of_calls(source_lines: list[tuple[int, str]]):
    """Encuentra posiciones de llamadas `of` en las líneas de código.

    Devuelve una lista de (line_index, char_offset_after_of, call_name).
    """
    calls = []
    for line_idx, (_lineno, line) in enumerate(source_lines):
        code = _preprocess_line(line)
        for m in CALL_PATTERN.finditer(code):
            call_text = m.group(0)
            name = call_text[:-len(" of")].strip()
            if "." in name:
                module = name.split(".")[0]
                if module in STDLIB_MODULES:
                    calls.append((line_idx, m.end(), name))
            elif name in MULTI_ARG_HELPERS:
                calls.append((line_idx, m.end(), name))
    return calls


def _starts_new_statement(code: str) -> bool:
    """True si la línea pre-procesada empieza una sentencia Catala nueva."""
    stripped = code.strip()
    if not stripped:
        return False
    first_word = stripped.split()[0] if stripped.split() else ""
    return first_word in STATEMENT_KEYWORDS or stripped.startswith("#[")


def _last_non_space_before(
    preprocessed_lines: list[str], line_idx: int, char: int
) -> str | None:
    """Devuelve el último carácter no blanco antes de (line_idx, char)."""
    li = line_idx
    ch = char - 1
    while li >= 0:
        code = preprocessed_lines[li]
        while ch >= 0:
            c = code[ch]
            if c not in " \t":
                return c
            ch -= 1
        li -= 1
        if li >= 0:
            ch = len(preprocessed_lines[li]) - 1
    return None


def _is_word_at(lines: list[str], line_idx: int, char: int, word: str) -> bool:
    """True si en (line_idx, char) empieza la palabra `word` con límites de palabra."""
    code = lines[line_idx]
    end = char + len(word)
    if end > len(code):
        return False
    if code[char:end] != word:
        return False
    # Límite izquierdo: carácter anterior no alfanumérico.
    if char > 0 and (code[char - 1].isalnum() or code[char - 1] == "_"):
        return False
    # Límite derecho: carácter siguiente no alfanumérico.
    if end < len(code) and (code[end].isalnum() or code[end] == "_"):
        return False
    return True


def _scan_arguments(
    preprocessed_lines: list[str],
    start_line_idx: int,
    start_char: int,
) -> tuple[int, int, int, str | None]:
    """Escanea los argumentos de una llamada `of`.

    Devuelve (end_line_idx, end_char, comma_count, trailing_operator).

    - comma_count: número de comas separadoras al nivel de paréntesis de la llamada.
    - trailing_operator: operador binario al nivel de la llamada tras al menos un
      argumento, o None si la expresión termina sin operador colgante.
    """
    n_lines = len(preprocessed_lines)
    line_idx = start_line_idx
    char = start_char
    depth = 0
    comma_count = 0
    seen_arg_char = False
    trailing_op: str | None = None
    was_above_zero = False

    while line_idx < n_lines:
        code = preprocessed_lines[line_idx]
        while char < len(code):
            c = code[char]
            if c in "([{":
                depth += 1
                was_above_zero = True
                seen_arg_char = True
            elif c in ")]}":
                if depth == 0:
                    return line_idx, char, comma_count, None
                depth -= 1
                seen_arg_char = True
                if depth == 0 and was_above_zero and comma_count >= 1:
                    rest = code[char + 1:].strip()
                    if not rest:
                        next_idx = line_idx + 1
                        if next_idx >= n_lines:
                            return line_idx, char, comma_count, None
                        if _starts_new_statement(preprocessed_lines[next_idx]):
                            return line_idx, char, comma_count, None
            elif c == "," and depth == 0:
                comma_count += 1
                seen_arg_char = True
            elif c in BINARY_OPERATORS and depth == 0:
                # `--` es un marcador de caso de patrón (match … with pattern -- Absent:).
                # Marca el fin del caso actual: la expresión `of` termina aquí.
                if c == "-" and char + 1 < len(code) and code[char + 1] == "-":
                    return line_idx, char, comma_count, None
                if not seen_arg_char:
                    seen_arg_char = True
                    char += 1
                    continue
                prev = _last_non_space_before(preprocessed_lines, line_idx, char)
                if prev is None or prev in BINARY_OPERATORS or prev in "(,":
                    seen_arg_char = True
                    char += 1
                    continue
                trailing_op = c
                return line_idx, char, comma_count, trailing_op
            elif c in " \t":
                pass
            elif c == "=" and depth == 0:
                return line_idx, char, comma_count, None
            elif depth == 0 and _is_word_at(preprocessed_lines, line_idx, char, "in"):
                # La palabra `in` (let … in, match … in) termina la expresión `of`.
                return line_idx, char, comma_count, None
            else:
                seen_arg_char = True
            char += 1
        line_idx += 1
        char = 0
        if depth == 0 and line_idx < n_lines and comma_count >= 1:
            if _starts_new_statement(preprocessed_lines[line_idx]):
                return line_idx, char, comma_count, None

    return line_idx, char, comma_count, trailing_op


def check_file(path: Path) -> list[Finding]:
    """Comprueba un fichero .catala_en.md y devuelve los casos encontrados."""
    findings: list[Finding] = []
    raw_lines = list(_iter_catala_blocks(path))
    if not raw_lines:
        return findings

    preprocessed = [_preprocess_line(line) for _lineno, line in raw_lines]
    calls = _find_of_calls(raw_lines)

    for line_idx, char_offset, _name in calls:
        end_line, end_char, comma_count, trailing_op = _scan_arguments(
            preprocessed, line_idx, char_offset
        )
        if comma_count >= 1 and trailing_op is not None:
            lineno = raw_lines[line_idx][0]
            expr_parts = []
            for li in range(line_idx, min(end_line + 1, len(raw_lines))):
                _ln, txt = raw_lines[li]
                stripped = _preprocess_line(txt).strip()
                if stripped:
                    expr_parts.append(stripped)
            expr = " ".join(expr_parts)
            # Restaurar comas de literales monetarios en la expresión mostrada.
            expr = expr.replace(MONEY_COMMA_PLACEHOLDER, ",")
            if len(expr) > 200:
                expr = expr[:200] + "…"
            findings.append(Finding(path=path, line=lineno, expression=expr))
    return findings


def main(argv: list[str]) -> int:
    roots = [Path(a) for a in argv[1:]] or [Path("src")]
    all_findings: list[Finding] = []
    for root in roots:
        if root.is_file():
            files = [root]
        else:
            files = sorted(root.rglob("*.catala_en.md"))
        for path in files:
            all_findings.extend(check_file(path))

    for f in all_findings:
        print(f"{f.path}:{f.line}: {f.expression}")
    if all_findings:
        print(f"\n{len(all_findings)} caso(s) de precedencia `of` ambigua.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
