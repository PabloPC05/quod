#!/usr/bin/env python3
"""Mutation testing de los módulos Catala de Quod (piloto operativo).

El *mutation testing* mide la fuerza de los tests, no la del código: se introduce un defecto
pequeño y deliberado en el módulo (un comparador que cambia de lado, un tipo de interés que sube
un punto, un suelo que desaparece), se ejecutan los tests del módulo y se mira qué pasa. Si los
tests fallan, el mutante queda **detectado**; si siguen en verde, el mutante **sobrevive** y el
hueco de cobertura está localizado —el caso que lo mata es el que falta en el fichero de tests, no
una aserción más que suba el porcentaje—. En un motor fiscal esa es la pregunta que importa:
«¿algún test distingue el diez por ciento legal del once por ciento?».

**Qué muta.** Solo el cuerpo de código de los bloques ```` ```catala ```` del módulo indicado,
nunca la prosa ni el texto literal del BOE ni la `catala-metadata` congelada por el Planner (un
mutante ahí no es un defecto de implementación, es un cambio de spec). Los operadores cubren las
cuatro familias del motor:

| Operador | Qué cambia | Ejemplo |
| :--- | :--- | :--- |
| `comparador` | el sentido de una comparación | `>= 20%` → `> 20%` |
| `aritmetica` | un `+` por un `-` (solo binarios) | `(a - b)` → `(a + b)` |
| `tasa` | un tipo porcentual, ±1 punto | `20%` → `21%` |
| `umbral` | un importe en dinero, ±1 céntimo | `$0` → `$0.01` |
| `techo_suelo` | un suelo por un techo | `Money.max` → `Money.min` |
| `booleano` | un literal booleano | `true` → `false` |

**Dónde muta.** Nunca en el árbol de trabajo: cada mutante se aplica en una **copia temporal** de
`clerk.toml` y sus `include_dirs` (`tempfile.mkdtemp`), con su propio `CLERK_BUILD_DIR` dentro de
esa copia. El módulo real, su `_build` y los `_target` del checkout no se tocan —ni los ve nadie
más—, de modo que un piloto puede correr en paralelo con los agentes que compilan en sus worktrees.
Cada ejecución pasa por `scripts/clerk_slot.sh`, la plaza `flock` compartida de la máquina: el
límite de dos compilaciones simultáneas vale también aquí.

**Cómo se clasifica.** Cuatro estados, y la diferencia entre ellos es el piloto entero:

- **`killed`** (detectado): los tests fallan. El mutante es un defecto que el módulo ya blinda.
- **`survived`** (sobreviviente): los tests pasan. Hueco de cobertura real.
- **`invalid`** (inválido): el mutante no compila (error de sintaxis o de tipos). No dice nada de
  los tests y **no cuenta** en la puntuación; se informa con la cola del error del compilador,
  porque una tasa alta de inválidos significa que un operador produce ruido y hay que afinarlo.
- **`error`**: fallo del arnés (tiempo agotado, `clerk` caído, salida ilegible). Falla la puerta.

Un quinto estado, **`no_tests`**, es el veneno de `ADR 007 §17`: un mutante que deja el fichero con
cero casos ejecutados no es un mutante sobrevivido, es un fichero que ya no corre; también falla.

**Umbrales y excepciones.** La puerta se define en `tests/mutation/exceptions.json`, por módulo y
con valores por defecto globales: puntuación mínima, puntuación mínima por operador, tasa máxima de
inválidos y la lista de **excepciones** —mutantes sobrevivientes aceptados a sabiendas, cada uno
con su motivo, su referencia y, si se quiere, su fecha `hasta`, tras la cual la excepción caduca y
el mutante vuelve a contar—. Una excepción sin motivo es un error, y una excepción que ya no casa
con ningún mutante se informa como huérfana (`ADR`): si el código cambió, la excepción se revisa,
no se arrastra.

**Salida máquina-legible.** `--json` (o `--report FICHERO`) emite un documento `quod.mutation.v1`
con el resumen, la puntuación por operador, la puerta y un registro por mutante (operador, línea,
original, reemplazo, estado, tests fallidos y segundos). Los identificadores de mutante son un hash
del operador, el reemplazo y la línea de código: **sobreviven a que el fichero se mueva de línea**,
de modo que una excepción sigue apuntando al mismo mutante tras un `rebase`.

Uso:

    python3 scripts/mutation_test.py list --module Lsc_legal_reserve
    LD_LIBRARY_PATH= nix develop --command python3 scripts/mutation_test.py run \\
        --module Lsc_legal_reserve --json --report /tmp/mutacion.json

Los tests unitarios del arnés viven en `tests/mutation/` y no necesitan `nix` ni `clerk`: la
ejecución de `clerk` se inyecta como función.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[1]

REPORT_SCHEMA = "quod.mutation.v1"
EXCEPTIONS_SCHEMA = "quod.mutation.exceptions.v1"
DEFAULT_EXCEPTIONS_FILE = Path("tests") / "mutation" / "exceptions.json"
CLERK_SLOT = Path("scripts") / "clerk_slot.sh"
CLERK_CONFIG = "clerk.toml"

#: Bloques de código que se mutan. `catala-metadata` queda fuera a propósito.
CODE_LANGUAGE = "catala"

#: Operadores en el orden en que se documentan en la tabla de la cabecera.
OPERATORS = ("comparador", "aritmetica", "tasa", "umbral", "techo_suelo", "booleano")

#: Backend de `clerk test`. `interpret` no aborta en el primer fallo (ADR 026 §6), que es lo que
#: hace falta para saber *cuántos* casos mata un mutante y no solo que mata alguno.
DEFAULT_BACKEND = "interpret"

STATUS_KILLED = "killed"
STATUS_SURVIVED = "survived"
STATUS_INVALID = "invalid"
STATUS_ERROR = "error"
STATUS_NO_TESTS = "no_tests"
STATUS_EXCEPTED = "excepted"

#: Máximo de aserciones fallidas que se copian al informe por mutante.
MAX_FAILED_TESTS = 5

FENCE_RE = re.compile(r"^\s*```[ \t]*([\w.+-]*)[ \t]*$")
MODULE_HEADER_RE = re.compile(r"^>\s*Module\s+(\S+)\s*$", re.MULTILINE)
DECIMAL_TAIL_RE = re.compile(r"([.,])(\d{1,2})$")
MONEY_RE = re.compile(r"\$[ \t]*(\d{1,3}(?:,\d{3})*(?:\.\d{1,2})?|\d+(?:\.\d{1,2})?)")
PERCENT_RE = re.compile(r"(?<![\w.$])(\d+(?:\.\d+)?)[ \t]*%")
MIN_MAX_RE = re.compile(r"\bMoney[ \t]*\.[ \t]*(max|min)\b")
BOOLEAN_RE = re.compile(r"(?<![\w.])(true|false)(?![\w.])")
#: Rastro de un fallo del compilador (ninja o catala) en la salida de `clerk test`.
COMPILER_FAILURE_RE = re.compile(
    r"FAILED:|Syntax error|Type error|Unbound|incompatible types|no such file", re.IGNORECASE
)
COMPARISON_RES = (
    (">=", ">", re.compile(r">=")),
    ("<=", "<", re.compile(r"<=")),
    (">", ">=", re.compile(r"(?<![<>=!-])>(?![=>])")),
    ("<", "<=", re.compile(r"(?<![<>=!])<(?![=>])")),
)
ARITHMETIC_CHARS = ("+", "-")
#: Palabras tras las que un `-` es signo de un literal, no una resta.
UNARY_WORDS = frozenset({"equals", "of", "then", "else", "not", "in", "and", "or", "content"})

# ---------------------------------------------------------------------------------------------
# Modelo
# ---------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Mutante:
    """Un defecto deliberado, anclado a (línea, columna) del fichero original."""

    id: str
    operator: str
    file: str
    line: int
    column: int
    original: str
    replacement: str
    context: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "operator": self.operator,
            "file": self.file,
            "line": self.line,
            "column": self.column,
            "original": self.original,
            "replacement": self.replacement,
            "context": self.context,
        }


@dataclass
class Ejecucion:
    """Resultado de una invocación de `clerk test` dentro de una copia temporal."""

    code: int
    stdout: str = ""
    stderr: str = ""
    seconds: float = 0.0
    timed_out: bool = False

    @property
    def output(self) -> str:
        return f"{self.stdout}\n{self.stderr}"

    def tail(self, lines: int = 6) -> list[str]:
        return [line.strip() for line in self.output.splitlines() if line.strip()][-lines:]


#: Firma del ejecutor inyectable: (copia temporal, ficheros de test relativos) -> ejecución.
Executor = Callable[[Path, Sequence[str]], Ejecucion]


@dataclass
class Umbrales:
    """Puerta de calidad de un módulo: puntuación mínima y excepciones aceptadas."""

    min_score: float = 0.8
    min_score_by_operator: dict[str, float] = field(default_factory=dict)
    max_invalid_ratio: float = 0.25
    exceptions: list[dict] = field(default_factory=list)
    source: str = ""

    def to_dict(self) -> dict:
        return {
            "min_score": self.min_score,
            "min_score_by_operator": dict(sorted(self.min_score_by_operator.items())),
            "max_invalid_ratio": self.max_invalid_ratio,
            "exceptions": len(self.exceptions),
            "source": self.source,
        }


# ---------------------------------------------------------------------------------------------
# Generación de mutantes
# ---------------------------------------------------------------------------------------------


def format_money(cents: int) -> str:
    """Importe en céntimos con el formato del BOE (`$0.01`, `$1,234.56`)."""
    sign = "-" if cents < 0 else ""
    units, rest = divmod(abs(cents), 100)
    return f"{sign}${units:,}.{rest:02d}"


def parse_money(token: str) -> int:
    """Céntimos de un importe del BOE (`$12,450.00`, `$12,450`, `$12450`, `$12.450,00`).

    La misma regla que `scripts/check_boundaries.py`: el separador decimal es el último `.` o `,`
    seguido de uno o dos dígitos; el resto son separadores de miles.
    """
    number = token.strip().lstrip("$").replace(" ", "")
    negative = number.startswith("-")
    number = number.lstrip("-")
    tail = DECIMAL_TAIL_RE.search(number)
    if tail:
        whole, fraction = number.rsplit(tail.group(1), 1)
        whole = re.sub(r"[.,]", "", whole)
        fraction = (fraction + "00")[:2]
    else:
        whole, fraction = re.sub(r"[.,]", "", number), "00"
    if not whole.isdigit() or not fraction.isdigit():
        raise ValueError(f"importe ilegible: {token!r}")
    cents = int(whole) * 100 + int(fraction)
    return -cents if negative else cents


def code_lines(text: str) -> list[tuple[int, str, str]]:
    """Líneas de código de los bloques ```catala: (número, código sin comentario, línea entera).

    Fuera de un bloque ```catala``` no se devuelve nada: ni la prosa, ni el texto literal, ni la
    `catala-metadata` congelada. El comentario de Catala (`#`) se recorta antes de buscar
    operadores, para no mutar un `>=` que solo está explicado en un comentario.
    """
    found: list[tuple[int, str, str]] = []
    inside: str | None = None
    for number, line in enumerate(text.splitlines(), start=1):
        fence = FENCE_RE.match(line)
        if fence:
            if inside is not None:
                inside = None
            else:
                inside = fence.group(1) or "text"
            continue
        if inside != CODE_LANGUAGE:
            continue
        code = line.split("#", 1)[0]
        found.append((number, code, line))
    return found


def _is_binary(code: str, index: int) -> bool:
    """Si el `+`/`-` de `index` es un operador binario (no un signo ni parte de `->`)."""
    if code[index : index + 2] in ("->", "<-"):
        return False
    if index > 0 and code[index - 1] in "=<>+-*/":
        return False
    previous = index - 1
    while previous >= 0 and code[previous] == " ":
        previous -= 1
    if previous < 0:
        return False
    if code[previous] in "(,[{=<>+-*/%":
        return False
    word_end = previous + 1
    word_start = previous
    while word_start >= 0 and (code[word_start].isalnum() or code[word_start] == "_"):
        word_start -= 1
    word = code[word_start + 1 : word_end]
    return word not in UNARY_WORDS


def _spans(code: str, operator: str) -> list[tuple[int, int, str]]:
    """(columna, longitud, reemplazo) de las mutaciones de `operator` en la línea de código."""
    spans: list[tuple[int, int, str]] = []
    if operator == "comparador":
        taken: set[int] = set()
        for original, replacement, pattern in COMPARISON_RES:
            for match in pattern.finditer(code):
                if any(index in taken for index in range(match.start(), match.end())):
                    continue
                taken.update(range(match.start(), match.end()))
                spans.append((match.start(), len(original), replacement))
    elif operator == "aritmetica":
        for index, char in enumerate(code):
            if char not in ARITHMETIC_CHARS or not _is_binary(code, index):
                continue
            spans.append((index, 1, "-" if char == "+" else "+"))
    elif operator == "tasa":
        for match in PERCENT_RE.finditer(code):
            whole_text, _, fraction = match.group(1).partition(".")
            whole = int(whole_text)
            for step in (1, -1):
                target = whole + step
                if target < 0:
                    continue
                replacement = f"{target}.{fraction}%" if fraction else f"{target}%"
                spans.append((match.start(), len(match.group(0)), replacement))
    elif operator == "umbral":
        for match in MONEY_RE.finditer(code):
            cents = parse_money(match.group(0))
            for delta in (1, -1):
                target = cents + delta
                if target < 0:
                    continue
                spans.append((match.start(), len(match.group(0)), format_money(target)))
    elif operator == "techo_suelo":
        for match in MIN_MAX_RE.finditer(code):
            current = match.group(1)
            replacement = "min" if current == "max" else "max"
            start = match.start() + match.group(0).rfind(current)
            spans.append((start, len(current), replacement))
    elif operator == "booleano":
        for match in BOOLEAN_RE.finditer(code):
            replacement = "false" if match.group(1) == "true" else "true"
            spans.append((match.start(), len(match.group(0)), replacement))
    return spans


def mutant_id(operator: str, file: str, original: str, replacement: str, context: str, nth: int) -> str:
    """Identificador estable: no depende del número de línea, solo del código que se toca."""
    normalised = " ".join(context.split())
    digest = hashlib.sha256(
        f"{operator}|{file}|{original}->{replacement}|{normalised}|{nth}".encode("utf-8")
    ).hexdigest()
    return f"{operator}-{digest[:8]}"


def generate_mutants(
    text: str,
    *,
    file: str,
    operators: Sequence[str] = OPERATORS,
) -> list[Mutante]:
    """Todos los mutantes del fichero, en orden determinista (línea, columna, operador)."""
    if not code_lines(text):
        return []
    seen: dict[tuple[str, str, str, str], int] = {}
    mutants: list[Mutante] = []
    for number, code, line in code_lines(text):
        for operator in operators:
            for column, length, replacement in _spans(code, operator):
                original = code[column : column + length]
                if not original or original == replacement:
                    continue
                key = (operator, original, replacement, " ".join(code.split()))
                nth = seen.get(key, 0)
                seen[key] = nth + 1
                mutants.append(
                    Mutante(
                        id=mutant_id(operator, file, original, replacement, code, nth),
                        operator=operator,
                        file=file,
                        line=number,
                        column=column,
                        original=original,
                        replacement=replacement,
                        context=line.strip(),
                    )
                )
    mutants.sort(key=lambda mutant: (mutant.line, mutant.column, OPERATORS.index(mutant.operator)))
    duplicates = [mutant.id for mutant in mutants]
    if len(set(duplicates)) != len(duplicates):
        raise RuntimeError("identificadores de mutante repetidos: revisa `mutant_id`")
    return mutants


def apply_mutant(text: str, mutant: Mutante) -> str:
    """Texto del módulo con el mutante aplicado; falla si el anclaje ya no casa."""
    lines = text.splitlines(keepends=True)
    if not 1 <= mutant.line <= len(lines):
        raise ValueError(f"{mutant.id}: la línea {mutant.line} no existe en el fichero")
    line = lines[mutant.line - 1]
    start = mutant.column
    end = start + len(mutant.original)
    if line[start:end] != mutant.original:
        raise ValueError(
            f"{mutant.id}: se esperaba {mutant.original!r} en {mutant.line}:{mutant.column} "
            f"y hay {line[start:end]!r}"
        )
    lines[mutant.line - 1] = line[:start] + mutant.replacement + line[end:]
    return "".join(lines)


# ---------------------------------------------------------------------------------------------
# Descubrimiento del módulo y sus tests (por `clerk.toml`, no por convención de nombres)
# ---------------------------------------------------------------------------------------------


def load_clerk_config(root: Path) -> dict:
    """`clerk.toml` del checkout, sin depender de `tomllib` en tiempo de importación."""
    import tomllib

    return tomllib.loads((root / CLERK_CONFIG).read_text(encoding="utf-8"))


def module_snake(module: str) -> str:
    """`Lsc_legal_reserve` -> `lsc_legal_reserve` (el nombre de fichero del módulo)."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", module).lower()


def resolve_module_file(root: Path, module: str, config: dict | None = None) -> Path:
    """Fichero del módulo, localizado por su cabecera `> Module <nombre>`."""
    config = config if config is not None else load_clerk_config(root)
    for directory in config.get("project", {}).get("include_dirs", ["src"]):
        base = root / directory
        if not base.is_dir():
            continue
        for candidate in sorted(base.rglob("*.catala_en.md")):
            if candidate.parent.name == "tests":
                continue
            header = candidate.read_text(encoding="utf-8")[:400]
            match = MODULE_HEADER_RE.search(header)
            if match and match.group(1).strip() == module:
                return candidate
    raise LookupError(f"no encuentro ningún módulo `{module}` en las include_dirs de {CLERK_CONFIG}")


def resolve_test_files(root: Path, module: str, config: dict | None = None) -> list[Path]:
    """Ficheros de test del módulo: el del Coder y, si existe, el del Oracle."""
    config = config if config is not None else load_clerk_config(root)
    snake = module_snake(module)
    found: list[Path] = []
    for target in config.get("target", []):
        if module not in target.get("modules", []):
            continue
        for directory in target.get("tests", []):
            base = root / directory
            for name in (f"test_{snake}.catala_en.md", f"test_{snake}_oracle.catala_en.md"):
                candidate = base / name
                if candidate.is_file() and candidate not in found:
                    found.append(candidate)
    return found


# ---------------------------------------------------------------------------------------------
# Copia temporal aislada
# ---------------------------------------------------------------------------------------------


def create_sandbox(root: Path, config: dict, destination: Path | None = None) -> Path:
    """Copia `clerk.toml` y sus `include_dirs` en un directorio temporal propio del mutante.

    El sandbox no comparte `_build` ni `_target` con el checkout, de modo que un piloto puede
    correr mientras otros agentes compilan en sus worktrees sin pisarse los artefactos.
    """
    sandbox = Path(destination or tempfile.mkdtemp(prefix="quod-mutation-"))
    sandbox.mkdir(parents=True, exist_ok=True)
    shutil.copy2(root / CLERK_CONFIG, sandbox / CLERK_CONFIG)
    for directory in config.get("project", {}).get("include_dirs", ["src"]):
        source = root / directory
        if source.is_dir():
            shutil.copytree(source, sandbox / directory, symlinks=False, dirs_exist_ok=True)
    return sandbox


def clerk_executor(
    root: Path,
    *,
    backend: str = DEFAULT_BACKEND,
    timeout: float = 300.0,
    use_nix: bool = True,
) -> Executor:
    """Ejecutor real: `nix develop` + `scripts/clerk_slot.sh` + `clerk test --json`."""

    def run(sandbox: Path, test_files: Sequence[str]) -> Ejecucion:
        clerk = ["clerk", "test", "--json", "--color=never", "--backend", backend]
        if use_nix:
            argv = [
                "nix",
                "develop",
                str(root),
                "--command",
                str(root / CLERK_SLOT),
                *clerk,
                *test_files,
            ]
        else:
            argv = [*clerk, *test_files]
        environment = dict(os.environ)
        # El `LD_LIBRARY_PATH` del arnés rompe `nix`; el devShell fija el suyo.
        environment["LD_LIBRARY_PATH"] = ""
        # Aislamiento de la compilación: cada copia temporal tiene su propio `_build`.
        environment["CLERK_BUILD_DIR"] = str(sandbox / "_build")
        environment.pop("CLERK_TARGET_DIR", None)
        started = time.monotonic()
        try:
            completed = subprocess.run(
                argv,
                cwd=str(sandbox),
                env=environment,
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False,
            )
        except subprocess.TimeoutExpired as expired:
            return Ejecucion(
                code=-1,
                stdout=expired.stdout or "",
                stderr=(expired.stderr or "") + f"\ntiempo agotado tras {timeout:.0f} s",
                seconds=time.monotonic() - started,
                timed_out=True,
            )
        except FileNotFoundError as missing:
            return Ejecucion(
                code=-1,
                stderr=f"no se pudo ejecutar {argv[0]}: {missing}",
                seconds=time.monotonic() - started,
            )
        return Ejecucion(
            code=completed.returncode,
            stdout=completed.stdout,
            stderr=completed.stderr,
            seconds=time.monotonic() - started,
        )

    return run


# ---------------------------------------------------------------------------------------------
# Lectura del informe de `clerk` y clasificación
# ---------------------------------------------------------------------------------------------


def parse_clerk_report(output: str) -> dict | None:
    """Informe `clerk test --json`, tolerando el ruido del `shellHook` del devShell."""
    marker = output.find('{"test-results"')
    if marker < 0:
        return None
    decoder = json.JSONDecoder()
    try:
        report, _ = decoder.raw_decode(output[marker:])
    except json.JSONDecodeError:
        return None
    return report if isinstance(report, dict) else None


def clerk_tests(report: dict) -> list[dict]:
    """Casos ejecutados de todos los ficheros del informe (`scopes` e `inline-tests`)."""
    tests: list[dict] = []
    for entry in report.get("test-results", []):
        per_file = entry.get("tests", {}) or {}
        for group in ("scopes", "inline-tests"):
            for case in per_file.get(group, []) or []:
                tests.append(case)
    return tests


def describe_case(case: dict) -> str:
    """Una línea por caso fallido, con su localización y su mensaje."""
    name = case.get("scope_name") or case.get("name") or "?"
    errors = case.get("errors") or []
    message = ""
    location = ""
    if errors and isinstance(errors[0], dict):
        message = str(errors[0].get("message", "")).strip().replace("\n", " ")
        position = errors[0].get("location") or {}
        if isinstance(position, dict) and position.get("line") is not None:
            location = f":{position['line']}"
    return f"{name}{location}: {message}" if message else f"{name}{location}"


def classify(run: Ejecucion) -> tuple[str, str, list[str]]:
    """(estado, detalle, casos fallidos) de una ejecución de `clerk test` sobre un mutante."""
    if run.timed_out:
        return STATUS_ERROR, "tiempo agotado", []
    report = parse_clerk_report(run.output)
    if report is not None:
        cases = clerk_tests(report)
        failed = [case for case in cases if not case.get("success", False)]
        if not cases:
            return STATUS_NO_TESTS, "cero casos ejecutados: el fichero no corre", []
        if failed:
            detail = "; ".join(describe_case(case) for case in failed[:MAX_FAILED_TESTS])
            return STATUS_KILLED, detail, [describe_case(case) for case in failed[:MAX_FAILED_TESTS]]
        return STATUS_SURVIVED, f"{len(cases)} casos en verde", []
    if run.code == 0:
        return STATUS_ERROR, "`clerk test` terminó sin informe y sin error", []
    if run.code < 0:
        reason = run.tail(1)[0] if run.tail(1) else f"código {run.code}"
        return STATUS_ERROR, f"el arnés no pudo ejecutar los tests: {reason}", []
    if not COMPILER_FAILURE_RE.search(run.output):
        return STATUS_ERROR, f"`clerk test` falló sin diagnóstico de compilación (código {run.code})", []
    return STATUS_INVALID, _compiler_message(run), []


def _compiler_message(run: Ejecucion) -> str:
    """Mensaje del compilador de un mutante que no compila, en una sola línea."""
    text = run.output
    for pattern in ("Syntax error", "Type error", "Unbound", "incompatible types"):
        index = text.find(pattern)
        if index >= 0:
            excerpt = " ".join(text[index : index + 200].split())
            return excerpt
    tail = run.tail(3)
    return " | ".join(tail) if tail else f"código {run.code}"


# ---------------------------------------------------------------------------------------------
# Umbrales y excepciones
# ---------------------------------------------------------------------------------------------


def load_thresholds(
    root: Path,
    module: str,
    *,
    exceptions_file: Path | None = None,
    min_score: float | None = None,
    max_invalid_ratio: float | None = None,
    today: date | None = None,
) -> tuple[Umbrales, list[str]]:
    """Umbrales del módulo: fichero de excepciones < módulo < CLI, con avisos de configuración."""
    warnings: list[str] = []
    path = exceptions_file if exceptions_file is not None else root / DEFAULT_EXCEPTIONS_FILE
    thresholds = Umbrales()
    raw: dict = {}
    if path.is_file():
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            warnings.append(f"{_relative(root, path)}: JSON inválido ({error}); se usan los umbrales por defecto")
            raw = {}
        else:
            schema = raw.get("schema")
            if schema and schema != EXCEPTIONS_SCHEMA:
                warnings.append(
                    f"{_relative(root, path)}: esquema {schema!r} distinto de {EXCEPTIONS_SCHEMA!r}"
                )
            thresholds.source = _relative(root, path)
    elif exceptions_file is not None:
        warnings.append(f"{_relative(root, path)}: el fichero de excepciones no existe")
    global_entry = raw.get("global") or {}
    module_entry = (raw.get("modules") or {}).get(module) or {}
    for block in (global_entry, module_entry):
        if "min_score" in block:
            thresholds.min_score = float(block["min_score"])
        if "max_invalid_ratio" in block:
            thresholds.max_invalid_ratio = float(block["max_invalid_ratio"])
        for operator, value in (block.get("min_score_by_operator") or {}).items():
            thresholds.min_score_by_operator[operator] = float(value)
    if min_score is not None:
        thresholds.min_score = min_score
    if max_invalid_ratio is not None:
        thresholds.max_invalid_ratio = max_invalid_ratio
    thresholds.exceptions = _resolve_exceptions(
        module_entry.get("exceptions") or [], today=today or datetime.now(timezone.utc).date()
    )
    for exception in thresholds.exceptions:
        if exception["state"] == "invalid":
            warnings.append(f"excepción {exception['mutant']}: falta el motivo, no se aplica")
        elif exception["state"] == "expired":
            warnings.append(
                f"excepción {exception['mutant']}: caducó el {exception['until']}, vuelve a contar"
            )
    return thresholds, warnings


def _resolve_exceptions(entries: Iterable[dict], *, today: date) -> list[dict]:
    """Normaliza las excepciones del fichero y decide cuáles siguen vigentes."""
    resolved: list[dict] = []
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        mutant = str(entry.get("mutant") or "").strip()
        reason = str(entry.get("reason") or "").strip()
        until_raw = entry.get("until")
        until: date | None = None
        if until_raw:
            try:
                until = date.fromisoformat(str(until_raw))
            except ValueError:
                until = None
        if not mutant or not reason:
            state = "invalid"
        elif until is not None and until < today:
            state = "expired"
        else:
            state = "active"
        resolved.append(
            {
                "mutant": mutant,
                "reason": reason,
                "reference": str(entry.get("reference") or "").strip(),
                "until": until.isoformat() if until else None,
                "state": state,
                "used": False,
            }
        )
    return resolved


def evaluate(
    results: Sequence[dict],
    thresholds: Umbrales,
    *,
    operators: Sequence[str] | None = None,
    known_ids: Iterable[str] | None = None,
    baseline: Mapping[str, Any] | None = None,
) -> dict:
    """Resumen, puntuaciones y veredicto de la puerta a partir de los mutantes ejecutados.

    Una excepción se informa como **huérfana** solo si su operador formaba parte de la tanda y su
    mutante ya no existe: lanzar el piloto con un subconjunto de operadores no convierte en
    huérfanas las excepciones de los demás.
    """
    by_status: dict[str, int] = {status: 0 for status in (STATUS_KILLED, STATUS_SURVIVED, STATUS_INVALID, STATUS_ERROR, STATUS_NO_TESTS, STATUS_EXCEPTED)}
    by_operator: dict[str, dict[str, int]] = {}
    for result in results:
        by_status[result["status"]] = by_status.get(result["status"], 0) + 1
        counters = by_operator.setdefault(
            result["operator"],
            {STATUS_KILLED: 0, STATUS_SURVIVED: 0, STATUS_INVALID: 0, STATUS_ERROR: 0, STATUS_NO_TESTS: 0, STATUS_EXCEPTED: 0},
        )
        counters[result["status"]] = counters.get(result["status"], 0) + 1
    total = len(results)
    scored = by_status[STATUS_KILLED] + by_status[STATUS_SURVIVED]
    score = (by_status[STATUS_KILLED] / scored) if scored else None
    invalid_ratio = (by_status[STATUS_INVALID] / total) if total else 0.0
    operator_scores: dict[str, float | None] = {}
    for operator, counters in sorted(by_operator.items()):
        denominator = counters[STATUS_KILLED] + counters[STATUS_SURVIVED]
        operator_scores[operator] = (counters[STATUS_KILLED] / denominator) if denominator else None
    reasons: list[str] = []
    baseline_failed = baseline is not None and baseline.get("status") != STATUS_SURVIVED
    if baseline_failed:
        reasons.append(
            f"la línea base no pasa ({baseline['status']}): {baseline.get('detail') or 'sin detalle'}; "
            "la puntuación no se mide y ningún mutante se cuenta como detectado"
        )
    elif not total:
        reasons.append("no se generó ningún mutante: revisa el módulo y los operadores")
    if baseline_failed:
        pass  # la razón de la línea base ya explica por qué no hay puntuación
    elif score is None:
        reasons.append("ningún mutante válido llegó a ejecutar los tests: la puntuación no es medible")
    elif score < thresholds.min_score:
        reasons.append(
            f"puntuación {score:.0%} por debajo del umbral {thresholds.min_score:.0%} "
            f"({by_status[STATUS_KILLED]}/{scored} mutantes válidos detectados)"
        )
    for operator, minimum in sorted(thresholds.min_score_by_operator.items()):
        value = operator_scores.get(operator)
        if value is None:
            continue
        if value < minimum:
            reasons.append(
                f"operador {operator}: {value:.0%} por debajo de su umbral {minimum:.0%}"
            )
    if invalid_ratio > thresholds.max_invalid_ratio:
        reasons.append(
            f"tasa de inválidos {invalid_ratio:.0%} por encima del máximo "
            f"{thresholds.max_invalid_ratio:.0%} ({by_status[STATUS_INVALID]}/{total}): "
            "los operadores producen ruido"
        )
    if by_status[STATUS_ERROR]:
        reasons.append(f"{by_status[STATUS_ERROR]} mutante(s) con error del arnés")
    if by_status[STATUS_NO_TESTS]:
        reasons.append(
            f"{by_status[STATUS_NO_TESTS]} mutante(s) dejaron el fichero de tests en cero casos "
            "(ADR 007 §17)"
        )
    launched = set(operators) if operators is not None else {result["operator"] for result in results}
    known = set(known_ids) if known_ids is not None else {result["id"] for result in results}
    relevant = [
        exception
        for exception in thresholds.exceptions
        if exception["mutant"].split("-", 1)[0] in launched
    ]
    orphans = [exception["mutant"] for exception in relevant if exception["mutant"] not in known]
    unused = [
        exception["mutant"] for exception in relevant if exception["mutant"] in known and not exception["used"]
    ]
    return {
        "summary": {
            "mutants": total,
            "killed": by_status[STATUS_KILLED],
            "survived": by_status[STATUS_SURVIVED],
            "invalid": by_status[STATUS_INVALID],
            "excepted": by_status[STATUS_EXCEPTED],
            "errors": by_status[STATUS_ERROR],
            "no_tests": by_status[STATUS_NO_TESTS],
            "scored": scored,
            "score": score,
            "invalid_ratio": round(invalid_ratio, 4),
            "score_by_operator": {
                operator: (None if value is None else round(value, 4))
                for operator, value in operator_scores.items()
            },
            "by_operator": by_operator,
        },
        "gate": {
            "ok": not reasons,
            "reasons": reasons,
            "thresholds": thresholds.to_dict(),
            "orphan_exceptions": orphans,
            "unused_exceptions": unused,
        },
    }


# ---------------------------------------------------------------------------------------------
# Ejecución del piloto
# ---------------------------------------------------------------------------------------------


def _relative(root: Path, path: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return str(path)


def run_mutation(
    root: Path,
    module: str,
    *,
    test_files: Sequence[Path] | None = None,
    backend: str = DEFAULT_BACKEND,
    operators: Sequence[str] = OPERATORS,
    max_mutants: int | None = None,
    min_score: float | None = None,
    max_invalid_ratio: float | None = None,
    exceptions_file: Path | None = None,
    jobs: int = 1,
    timeout: float = 300.0,
    executor: Executor | None = None,
    use_nix: bool = True,
    keep_sandbox: bool = False,
    today: date | None = None,
) -> dict:
    """Corre el piloto de mutación de un módulo y devuelve el informe `quod.mutation.v1`."""
    config = load_clerk_config(root)
    module_file = resolve_module_file(root, module, config)
    if test_files:
        tests = list(test_files)
    else:
        tests = resolve_test_files(root, module, config)
    if not tests:
        raise LookupError(
            f"no encuentro ficheros de test de `{module}` en los targets de {CLERK_CONFIG}: "
            "pasa --test-file"
        )
    for test_file in tests:
        if not Path(test_file).is_file():
            raise LookupError(f"el fichero de test {test_file} no existe")
    thresholds, warnings = load_thresholds(
        root,
        module,
        exceptions_file=exceptions_file,
        min_score=min_score,
        max_invalid_ratio=max_invalid_ratio,
        today=today,
    )
    original = module_file.read_text(encoding="utf-8")
    every_mutant = generate_mutants(original, file=_relative(root, module_file), operators=operators)
    mutants = every_mutant
    if max_mutants is not None:
        mutants = mutants[: max(0, max_mutants)]
    executor = executor or clerk_executor(root, backend=backend, timeout=timeout, use_nix=use_nix)
    test_relatives = [_relative(root, Path(test_file)) for test_file in tests]
    module_relative = _relative(root, module_file)

    started = time.monotonic()
    results: list[dict] = []
    sandboxes: list[Path] = []
    baseline: dict = {
        "status": STATUS_ERROR,
        "detail": "no se llegó a ejecutar: falló la preparación del sandbox",
        "failed_tests": [],
    }
    try:
        workers = max(1, jobs)
        for _ in range(workers):
            sandboxes.append(create_sandbox(root, config))
        free: queue.Queue[Path] = queue.Queue()
        for sandbox in sandboxes:
            free.put(sandbox)

        def work(mutant: Mutante) -> dict:
            sandbox = free.get()
            try:
                return _run_one(
                    mutant, sandbox, module_relative, original, test_relatives, executor, thresholds
                )
            finally:
                free.put(sandbox)

        baseline = run_baseline(sandboxes[0], test_relatives, executor)
        if baseline["status"] == STATUS_SURVIVED:
            if workers == 1:
                results = [work(mutant) for mutant in mutants]
            else:
                with ThreadPoolExecutor(max_workers=workers) as pool:
                    results = list(pool.map(work, mutants))
    finally:
        if not keep_sandbox:
            for sandbox in sandboxes:
                shutil.rmtree(sandbox, ignore_errors=True)

    results.sort(key=lambda result: (result["line"], result["column"], result["operator"]))
    verdict = evaluate(
        results,
        thresholds,
        operators=operators,
        known_ids=[mutant.id for mutant in every_mutant],
        baseline=baseline,
    )
    summary = verdict["summary"]
    summary["seconds"] = round(time.monotonic() - started, 2)
    return {
        "schema": REPORT_SCHEMA,
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "module": module,
        "module_file": _relative(root, module_file),
        "test_files": test_relatives,
        "backend": backend,
        "operators": list(operators),
        "jobs": max(1, jobs),
        "commit": _git_head(root),
        "dirty": _git_dirty(root),
        "summary": summary,
        "baseline": baseline,
        "gate": verdict["gate"],
        "warnings": warnings,
        "mutants": results,
    }


def run_baseline(sandbox: Path, test_relatives: Sequence[str], executor: Executor) -> dict:
    """Ejecuta la suite **sin mutar** y exige que esté en verde.

    Sin esta medida la puntuación no significa nada: si el fichero de tests ya fallaba, cualquier
    mutante —incluido uno que no cambia el comportamiento— sale «detectado» y el piloto informaría
    de una cobertura que no existe. Un fallo de la línea base no se cuenta como mutante detectado:
    la tanda se declara no puntuable y la puerta se cierra.
    """
    try:
        run = executor(sandbox, test_relatives)
    except Exception as failure:  # noqa: BLE001 - el arnés informa, no tumba la tanda
        run = Ejecucion(code=-1, stderr=f"el ejecutor falló: {failure!r}")
    status, detail, failed = classify(run)
    return {
        "status": status,
        "detail": detail,
        "failed_tests": failed,
        "seconds": round(run.seconds, 3),
        "exit_code": run.code,
    }


def _run_one(
    mutant: Mutante,
    sandbox: Path,
    module_relative: str,
    original: str,
    test_relatives: Sequence[str],
    executor: Executor,
    thresholds: Umbrales,
) -> dict:
    """Aplica un mutante en la copia temporal, lo ejecuta y restaura el fichero original."""
    target = sandbox / module_relative
    target.write_text(apply_mutant(original, mutant), encoding="utf-8")
    try:
        run = executor(sandbox, test_relatives)
    except Exception as failure:  # noqa: BLE001 - el arnés informa, no tumba la tanda
        run = Ejecucion(code=-1, stderr=f"el ejecutor falló: {failure!r}")
    finally:
        target.write_text(original, encoding="utf-8")
    status, detail, failed = classify(run)
    exception = _matching_exception(mutant.id, thresholds.exceptions) if status == STATUS_SURVIVED else None
    if exception is not None:
        exception["used"] = True
        status = STATUS_EXCEPTED
        detail = f"excepción aceptada: {exception['reason']}"
    result = mutant.to_dict()
    result.update(
        {
            "status": status,
            "detail": detail,
            "failed_tests": failed,
            "seconds": round(run.seconds, 3),
            "exit_code": run.code,
        }
    )
    if exception is not None:
        result["exception"] = {
            "reason": exception["reason"],
            "reference": exception["reference"],
            "until": exception["until"],
        }
    return result


def _matching_exception(mutant: str, exceptions: Sequence[dict]) -> dict | None:
    for exception in exceptions:
        if exception["state"] == "active" and not exception["used"] and exception["mutant"] == mutant:
            return exception
    return None


def _git_head(root: Path) -> str | None:
    return _git(root, "rev-parse", "HEAD")


def _git_dirty(root: Path) -> bool | None:
    status = _git(root, "status", "--porcelain")
    return None if status is None else bool(status.strip())


def _git(root: Path, *arguments: str) -> str | None:
    try:
        completed = subprocess.run(
            ["git", *arguments], cwd=str(root), capture_output=True, text=True, timeout=30, check=False
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return completed.stdout.strip() if completed.returncode == 0 else None


# ---------------------------------------------------------------------------------------------
# Salida
# ---------------------------------------------------------------------------------------------


def render_report(report: dict) -> str:
    """Informe legible del piloto, con una fila por operador y el veredicto de la puerta."""
    summary = report["summary"]
    gate = report["gate"]
    score = summary["score"]
    score_text = "no medible" if score is None else f"{score:.0%}"
    baseline = report.get("baseline") or {}
    lines = [
        f"Mutation testing · {report['module']} ({report['module_file']})",
        f"Tests: {', '.join(report['test_files'])} · backend {report['backend']} · "
        f"{summary['mutants']} mutantes en {summary['seconds']}s",
        f"Línea base (sin mutar): {baseline.get('status', 'sin medir')}"
        + (f" — {baseline['detail']}" if baseline.get("detail") else ""),
        "",
        f"{'OPERADOR':<14}{'DETECTADOS':>12}{'SOBREVIVEN':>12}{'INVÁLIDOS':>11}{'EXCEPCIONES':>13}{'PUNTUACIÓN':>12}",
    ]
    for operator, counters in sorted(summary["by_operator"].items()):
        value = summary["score_by_operator"].get(operator)
        lines.append(
            f"{operator:<14}{counters[STATUS_KILLED]:>12}{counters[STATUS_SURVIVED]:>12}"
            f"{counters[STATUS_INVALID]:>11}{counters[STATUS_EXCEPTED]:>13}"
            f"{('—' if value is None else f'{value:.0%}'):>12}"
        )
    lines.append("")
    lines.append(
        f"Detectados {summary['killed']} · sobrevivientes {summary['survived']} · "
        f"inválidos {summary['invalid']} · excepciones {summary['excepted']} · "
        f"errores {summary['errors']} · sin tests {summary['no_tests']} · "
        f"puntuación {score_text} sobre {summary['scored']} mutantes válidos"
    )
    survivors = [mutant for mutant in report["mutants"] if mutant["status"] == STATUS_SURVIVED]
    if survivors:
        lines.append("")
        lines.append("Sobrevivientes:")
        for mutant in survivors:
            lines.append(
                f"  {mutant['id']} · {report['module_file']}:{mutant['line']} · "
                f"{mutant['original']} → {mutant['replacement']} · {mutant['context']}"
            )
    invalid = [mutant for mutant in report["mutants"] if mutant["status"] == STATUS_INVALID]
    if invalid:
        lines.append("")
        lines.append("Inválidos (no compilan; no cuentan en la puntuación):")
        for mutant in invalid[:10]:
            lines.append(
                f"  {mutant['id']} · línea {mutant['line']} · "
                f"{mutant['original']} → {mutant['replacement']} · {mutant['detail'][:120]}"
            )
    for warning in report.get("warnings", []):
        lines.append(f"WARNING - {warning}")
    if gate["orphan_exceptions"]:
        lines.append(
            "WARNING - excepciones que ya no casan con ningún mutante: "
            + ", ".join(gate["orphan_exceptions"])
        )
    if gate.get("unused_exceptions"):
        lines.append(
            "WARNING - excepciones que no se aplicaron porque su mutante ya no sobrevive: "
            + ", ".join(gate["unused_exceptions"])
        )
    lines.append("")
    if gate["ok"]:
        lines.append(
            f"Resultado: PUERTA EN VERDE (puntuación mínima {gate['thresholds']['min_score']:.0%})"
        )
    else:
        lines.append("Resultado: PUERTA EN ROJO")
        for reason in gate["reasons"]:
            lines.append(f"  - {reason}")
    return "\n".join(lines)


def render_mutants(mutants: Sequence[Mutante]) -> str:
    lines = [f"{'ID':<22}{'OPERADOR':<14}{'LÍNEA':>6}  CAMBIO"]
    for mutant in mutants:
        lines.append(
            f"{mutant.id:<22}{mutant.operator:<14}{mutant.line:>6}  "
            f"{mutant.original} → {mutant.replacement}"
        )
    return "\n".join(lines)


# ---------------------------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------------------------


def _split(value: str) -> list[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Mutation testing de los módulos Catala de Quod",
        epilog="Ejemplo: python3 scripts/mutation_test.py run --module Lsc_legal_reserve --json",
    )
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
    subparsers = parser.add_subparsers(dest="command", required=True)

    listing = subparsers.add_parser("list", help="enumera los mutantes del módulo sin ejecutarlos")
    listing.add_argument("--module", required=True, help="nombre del módulo (p. ej. Lsc_legal_reserve)")
    listing.add_argument("--operators", default=",".join(OPERATORS), help="operadores separados por comas")
    listing.add_argument("--max-mutants", type=int, default=None, help="tope de mutantes")
    listing.add_argument("--json", action="store_true", help="imprime la lista como JSON")

    runner = subparsers.add_parser("run", help="ejecuta el piloto y evalúa la puerta")
    runner.add_argument("--module", required=True, help="nombre del módulo (p. ej. Lsc_legal_reserve)")
    runner.add_argument(
        "--test-file",
        action="append",
        default=None,
        help="fichero de test (repetible; por defecto, los del módulo en clerk.toml)",
    )
    runner.add_argument("--backend", default=DEFAULT_BACKEND, help=f"backend de clerk test (por defecto {DEFAULT_BACKEND})")
    runner.add_argument("--operators", default=",".join(OPERATORS), help="operadores separados por comas")
    runner.add_argument("--max-mutants", type=int, default=None, help="tope de mutantes")
    runner.add_argument("--min-score", type=float, default=None, help="puntuación mínima (0-1)")
    runner.add_argument("--max-invalid-ratio", type=float, default=None, help="tasa máxima de inválidos (0-1)")
    runner.add_argument("--exceptions", type=Path, default=None, help="fichero de excepciones")
    runner.add_argument("--jobs", type=int, default=1, help="copias temporales en paralelo (1 por defecto)")
    runner.add_argument("--timeout", type=float, default=300.0, help="segundos por mutante (300 por defecto)")
    runner.add_argument("--no-nix", action="store_true", help="usa el `clerk` del PATH en vez de `nix develop`")
    runner.add_argument("--keep-sandbox", action="store_true", help="no borra las copias temporales")
    runner.add_argument("--report", type=Path, default=None, help="escribe el informe JSON en este fichero")
    runner.add_argument("--json", action="store_true", help="imprime el informe como JSON")

    args = parser.parse_args(argv)
    operators = _split(getattr(args, "operators", ",".join(OPERATORS)))
    unknown = [operator for operator in operators if operator not in OPERATORS]
    if unknown:
        print(f"Operador desconocido: {', '.join(unknown)}. Válidos: {', '.join(OPERATORS)}", file=sys.stderr)
        return 2

    try:
        config = load_clerk_config(args.root)
        module_file = resolve_module_file(args.root, args.module, config)
    except LookupError as error:
        print(str(error), file=sys.stderr)
        return 2
    if args.command == "list":
        relative = _relative(args.root, module_file)
        mutants = generate_mutants(module_file.read_text(encoding="utf-8"), file=relative, operators=operators)
        if args.max_mutants is not None:
            mutants = mutants[: max(0, args.max_mutants)]
        if args.json:
            print(json.dumps([mutant.to_dict() for mutant in mutants], ensure_ascii=False, indent=2))
        else:
            print(render_mutants(mutants))
            print(f"\n{len(mutants)} mutantes en {relative}")
        return 0

    try:
        report = run_mutation(
            args.root,
            args.module,
            test_files=[Path(item) for item in args.test_file] if args.test_file else None,
            backend=args.backend,
            operators=operators,
            max_mutants=args.max_mutants,
            min_score=args.min_score,
            max_invalid_ratio=args.max_invalid_ratio,
            exceptions_file=args.exceptions,
            jobs=args.jobs,
            timeout=args.timeout,
            use_nix=not args.no_nix,
            keep_sandbox=args.keep_sandbox,
        )
    except LookupError as error:
        print(str(error), file=sys.stderr)
        return 2
    if args.report is not None:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(
            json.dumps(report, ensure_ascii=False, indent=2, sort_keys=False) + "\n", encoding="utf-8"
        )
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_report(report))
    return 0 if report["gate"]["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
