#!/usr/bin/env python3
"""Verificación simbólica sobre el IR real de Catala 1.3.2: conflictos, reglas inalcanzables,
huecos e invariantes, sin formalización duplicada y sin Lean.

Qué hace y sobre qué interfaces reales
--------------------------------------
El piloto **no** vuelve a escribir la ley en otro lenguaje: lee lo que el compilador instalado
ya calcula y razona sobre ello. Las órdenes que se usan son las del binario `catala` 1.3.2 del
`devShell` de este repositorio, comprobadas una a una (ver
`docs/SYMBOLIC_VERIFICATION.md`, §2):

- ``catala typecheck --message-format=gnu`` — diagnósticos en una línea por mensaje. Es la
  fuente del aviso del compilador «declared but never defined», que es un hueco de definición
  que Catala ya detecta y que aquí se recoge como hallazgo.
- ``catala dcalc -s <scope>`` — *default calculus*, el IR de bloques por defecto de Catala.
  De ahí salen las variables del `scope` y su tipo (`let get`/`let set`), que es lo que fija el
  dominio de cada variable en el decisor.
- ``catala exceptions -s <scope> -v <variable> --output-format=json`` — el **árbol de
  prioridades** que el compilador construye para cada variable, con la etiqueta (`label`) de
  cada nivel, la posición de cada regla y el **texto literal** de su `under condition`
  (``condition_text``). Es la pieza central: la estructura de prioridades no se deduce del
  código fuente, la entrega el compilador.
- ``catala interpret -s <scope> --input=<json> --message-format=gnu`` — el runtime real, que es
  el oráculo con el que se **valida cada contraejemplo**. Un conflicto solo se publica como
  reproducido si el runtime lo levanta con esas entradas; un hueco, solo si el runtime contesta
  «no applicable rule to define this variable». Una discrepancia entre predicción y runtime se
  publica como `mismatch`, nunca se silencia.
- ``catala json-schema -s <scope>`` — la forma exacta del JSON de entrada (tipos, campos
  obligatorios, codificación de `money`, `date`, enumeraciones y `optional`), que es lo que
  permite fabricar entradas válidas sin adivinar el formato.

Qué se comprueba
----------------
Para cada variable de un `scope`, el árbol de prioridades se aplana en **niveles** (una etiqueta
= una prioridad; dos reglas de la misma etiqueta se excluyen por conflicto, no por orden). Con
``F_i`` = «alguna regla del nivel *i* se cumple»:

- **conflicto**: en el nivel *i*, dos reglas se cumplen a la vez y ningún nivel superior aplica:
  ``⋀_{j>i} ¬F_j ∧ ⋁_{r<s} (c_r ∧ c_s)``. Si es satisfacible hay conflicto real y se publica
  con su testigo.
- **hueco**: ninguna regla de ningún nivel se cumple: ``⋀_i ¬F_i``.
- **regla inalcanzable**: la regla nunca puede ser la elegida:
  ``⋀_{j>i} ¬F_j ∧ c_r ∧ ⋀_{o≠r} ¬c_o`` insatisfacible.
- **nivel muerto**: la etiqueta entera no puede aplicarse nunca.
- **invariante**: una condición sobre las salidas (``--invariant``) se comprueba recorriendo los
  caminos simbólicos del árbol y ejecutando el runtime con un testigo de cada camino.

El decisor
----------
Se implementa un procedimiento de decisión **exacto para un fragmento declarado** de las
condiciones: combinaciones booleanas (``and``, ``or``, ``not``) de átomos de una sola variable
contra una constante (``=``, ``!=``, ``<``, ``<=``, ``>``, ``>=``) sobre dominios `boolean`,
entero, `money` (céntimos), `decimal`, `date` (ordinal) y enumeraciones por nombre. Cualquier
otra construcción (``match``, ``exists … among``, campos de una estructura, aritmética de dos
variables, tipos `list`/`optional` con contenido, llamadas a funciones) se marca `unknown`: **no
se inventa un resultado**. `unknown` nunca se cuenta como verde; con ``--strict`` hace fallar la
ejecución.

Garantías y límites (leer antes de confiar)
-------------------------------------------
- Un `conflict`/`gap` **reproducido** está ejecutado contra el runtime: es un hecho.
- Un `unreachable`/`dead_level` es una **prueba dentro del fragmento**: si la condición es
  insatisfacible con el decisor exacto, ninguna entrada del fragmento alcanza la regla. Fuera
  del fragmento el resultado es `unknown`, no una prueba.
- Un **invariante** solo se declara violado cuando el runtime lo incumple con un testigo; el
  recorrido de caminos **no demuestra** que se cumpla siempre. El piloto no promete demostrar
  invariantes: informa de «sin violación en los caminos cubiertos».
- No hay SMT en Catala 1.3.2 (ni `z3`, ni `cvc5`, ni plugin de prueba en el cierre del
  `devShell`); el decisor de este fichero es la alternativa que sí se puede ejecutar aquí.

Uso
---
    LD_LIBRARY_PATH= nix develop --command python3 scripts/verify_symbolic.py \\
        --scope MadridGrossTax src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md

    python3 -m pytest tests/symbolic -q

Códigos de salida: 0 sin hallazgos, 1 con hallazgos, 2 error de herramienta o de uso.
"""

from __future__ import annotations

import argparse
import datetime as _datetime
import itertools
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path
from typing import Iterable, Sequence

REPO_ROOT = Path(__file__).resolve().parents[1]

# Límites del decisor: un piloto que se cuelga no sirve, y las condiciones de Quod (una o dos
# conjunciones) no los rozan.
MAX_DNF_CLAUSES = 512
MAX_CLAUSE_ATOMS = 64
MAX_REPLAYS = 4
MAX_GRID_INPUTS = 64
CATALA_TIMEOUT = 300

EXIT_OK = 0
EXIT_FINDINGS = 1
EXIT_TOOL_ERROR = 2


# Valor simbólico para una variable de enumeración cuyo constructor no fija la condición. No
# puede coincidir con ningún nombre real: el separador nulo no aparece en un identificador Catala.
OTHER_VALUE = "\x00other"


class ToolError(RuntimeError):
    """El toolchain de Catala no está disponible o contestó algo inesperado."""


# --------------------------------------------------------------------------------------------
# 1. Cliente del compilador
# --------------------------------------------------------------------------------------------


@dataclass
class ScopeInterface:
    """Variables del `scope` según `catala dcalc`, con su tipo declarado."""

    name: str
    inputs: dict[str, str] = field(default_factory=dict)
    internals: dict[str, str] = field(default_factory=dict)
    outputs: dict[str, str] = field(default_factory=dict)

    @property
    def variables(self) -> dict[str, str]:
        merged: dict[str, str] = {}
        merged.update(self.inputs)
        merged.update(self.internals)
        merged.update(self.outputs)
        return merged

    def is_input(self, name: str) -> bool:
        return name in self.inputs


class CatalaToolchain:
    """Ejecuta el `catala` 1.3.2 instalado y cachea sus salidas por (fichero, scope)."""

    def __init__(
        self,
        binary: str | None = None,
        include_dirs: Sequence[Path] | None = None,
        workdir: Path | None = None,
    ) -> None:
        found = binary or shutil.which("catala")
        if not found:
            raise ToolError(
                "no hay `catala` en PATH: ejecuta dentro del devShell, p. ej.\n"
                "  LD_LIBRARY_PATH= nix develop --command python3 scripts/verify_symbolic.py …"
            )
        self.binary = found
        self.workdir = Path(workdir) if workdir else REPO_ROOT
        self.include_dirs = (
            list(include_dirs) if include_dirs else default_include_dirs(self.workdir)
        )
        self._dcalc: dict[tuple[str, str], str] = {}
        self._exceptions: dict[tuple[str, str, str], dict | None] = {}
        self._schema: dict[tuple[str, str], list | None] = {}
        self._typecheck: dict[str, str] = {}
        self._interface: dict[tuple[str, str], ScopeInterface] = {}

    # -- invocación ---------------------------------------------------------------------------

    def _run(
        self, args: Sequence[str], timeout: int = CATALA_TIMEOUT
    ) -> subprocess.CompletedProcess:
        cmd = [self.binary, *args]
        try:
            return subprocess.run(
                cmd,
                cwd=str(self.workdir),
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False,
            )
        except OSError as exc:  # pragma: no cover - depende del entorno
            raise ToolError(f"no se pudo ejecutar {cmd[0]}: {exc}") from exc
        except subprocess.TimeoutExpired as exc:  # pragma: no cover - depende del entorno
            raise ToolError(f"`{' '.join(cmd)}` agotó {timeout} s") from exc

    def _include_args(self) -> list[str]:
        args: list[str] = []
        for directory in self.include_dirs:
            args.extend(["-I", str(directory)])
        return args

    # -- órdenes ------------------------------------------------------------------------------

    def typecheck(self, path: Path) -> str:
        key = str(path)
        if key not in self._typecheck:
            result = self._run(
                ["typecheck", "-W", "--message-format=gnu", *self._include_args(), str(path)]
            )
            self._typecheck[key] = (result.stdout or "") + (result.stderr or "")
        return self._typecheck[key]

    def dcalc(self, path: Path, scope: str) -> str:
        key = (str(path), scope)
        if key not in self._dcalc:
            result = self._run(
                [
                    "dcalc",
                    "-W",
                    "--disable-warnings",
                    *self._include_args(),
                    "-s",
                    scope,
                    str(path),
                ]
            )
            if result.returncode != 0 and not result.stdout:
                raise ToolError(
                    f"`catala dcalc -s {scope}` falló sobre {path}:\n{result.stderr.strip()}"
                )
            self._dcalc[key] = result.stdout or ""
        return self._dcalc[key]

    def exceptions(self, path: Path, scope: str, variable: str) -> dict | None:
        key = (str(path), scope, variable)
        if key not in self._exceptions:
            result = self._run(
                [
                    "exceptions",
                    "-W",
                    "--disable-warnings",
                    "--output-format=json",
                    *self._include_args(),
                    "-s",
                    scope,
                    "-v",
                    variable,
                    str(path),
                ]
            )
            payload = (result.stdout or "").strip()
            self._exceptions[key] = json.loads(payload) if payload.startswith("{") else None
        return self._exceptions[key]

    def json_schema(self, path: Path, scope: str) -> list | None:
        key = (str(path), scope)
        if key not in self._schema:
            result = self._run(
                [
                    "json-schema",
                    "-W",
                    "--disable-warnings",
                    *self._include_args(),
                    "-s",
                    scope,
                    str(path),
                ]
            )
            payload = (result.stdout or "").strip()
            self._schema[key] = json.loads(payload) if payload.startswith("[") else None
        return self._schema[key]

    def interpret(self, path: Path, scope: str, inputs: dict) -> subprocess.CompletedProcess:
        return self._run(
            [
                "interpret",
                "-W",
                "--disable-warnings",
                "--message-format=gnu",
                "-F",
                "json",
                *self._include_args(),
                "-s",
                scope,
                "--input=" + json.dumps(inputs, sort_keys=True),
                str(path),
            ]
        )

    # -- interfaz del scope -------------------------------------------------------------------

    def interface(self, path: Path, scope: str) -> ScopeInterface:
        key = (str(path), scope)
        if key not in self._interface:
            self._interface[key] = parse_scope_interface(self.dcalc(path, scope), scope)
        return self._interface[key]


def default_include_dirs(root: Path) -> list[Path]:
    """Directorios con módulos Catala, como los recorre `clerk` con `include_dirs = ["src"]`."""
    src = root / "src"
    if not src.is_dir():
        return [root]
    dirs = sorted({path.parent for path in src.rglob("*.catala_en.md")})
    return dirs or [src]


# --------------------------------------------------------------------------------------------
# 2. Lectura del IR: interfaz del scope (`catala dcalc`)
# --------------------------------------------------------------------------------------------

# El IR parte la definición en dos líneas cuando el término es largo:
#     let get general_taxable_base : money =
#       MadridGrossTax_in.general_taxable_base_in
# así que el tipo se corta en « =» y no en « = ».
_LET_GET = re.compile(r"^  let get ([A-Za-z_]\w*) : (.+?) =\s*(.*)$")
_LET_SET = re.compile(r"^  let set ([A-Za-z_]\w*) : (.+?) =\s*(.*)$")


def parse_scope_interface(dcalc_text: str, scope: str) -> ScopeInterface:
    """Extrae las variables del scope del volcado de `dcalc`.

    `let get` son las entradas; `let set` son el resto (internas y salidas). El IR de `dcalc` no
    distingue `internal` de `output`, así que se cruzan con el struct de salida
    ``type <Scope> = { … }`` cuando está presente. Lo que no aparezca ahí se clasifica como
    interna, que es la clasificación conservadora: nunca se inventa una entrada.
    """
    interface = ScopeInterface(name=scope)
    outputs: set[str] = set()
    block = re.search(rf"^type {re.escape(scope)} = \{{(.*?)\}}", dcalc_text, re.S | re.M)
    if block:
        for match in re.finditer(r"^\s*([A-Za-z_]\w*): (.+?);", block.group(1), re.M):
            outputs.add(match.group(1))
    for line in dcalc_text.splitlines():
        get = _LET_GET.match(line)
        if get:
            interface.inputs[get.group(1)] = get.group(2).strip()
            continue
        set_match = _LET_SET.match(line)
        if set_match:
            name, typ = set_match.group(1), set_match.group(2).strip()
            if name in outputs:
                interface.outputs[name] = typ
            else:
                interface.internals[name] = typ
    return interface


# --------------------------------------------------------------------------------------------
# 3. Condiciones: tokenizador y analizador del texto de `condition_text`
# --------------------------------------------------------------------------------------------


class CondError(ValueError):
    """La condición sale del fragmento soportado."""


@dataclass(frozen=True)
class Const:
    """Constante tipada de una condición."""

    kind: str  # "bool" | "int" | "money" | "decimal" | "date" | "named"
    value: object

    def render(self) -> str:
        if self.kind == "bool":
            return "true" if self.value else "false"
        if self.kind == "money":
            return format_money(int(self.value))  # type: ignore[call-overload]
        if self.kind == "date":
            return f"|{_datetime.date.fromordinal(int(self.value)).isoformat()}|"  # type: ignore[call-overload]
        return str(self.value)


@dataclass(frozen=True)
class VarRef:
    name: str


@dataclass(frozen=True)
class Atom:
    """Átomo de una condición: `var op rhs`, o `var` a secas, que es `var = true`."""

    var: str
    op: str
    rhs: Const | VarRef | None

    def render(self) -> str:
        if self.op == "bool":
            return self.var
        if self.op == "not_bool":
            return f"not ({self.var})"
        right = self.rhs.render() if isinstance(self.rhs, Const) else self.rhs.name  # type: ignore[union-attr]
        return f"{self.var} {self.op} {right}"


@dataclass(frozen=True)
class Cond:
    """Condición booleana. `kind` ∈ {true, false, atom, not, and, or, unknown}."""

    kind: str
    atom: Atom | None = None
    left: "Cond | None" = None
    right: "Cond | None" = None
    note: str = ""

    def render(self) -> str:
        if self.kind == "true":
            return "true"
        if self.kind == "false":
            return "false"
        if self.kind == "atom" and self.atom is not None:
            return self.atom.render()
        if self.kind == "not" and self.left is not None:
            return f"not ({self.left.render()})"
        if self.kind == "and" and self.left is not None and self.right is not None:
            return f"({self.left.render()}) and ({self.right.render()})"
        if self.kind == "or" and self.left is not None and self.right is not None:
            return f"({self.left.render()}) or ({self.right.render()})"
        return f"<unknown: {self.note}>"


C_TRUE = Cond("true")
C_FALSE = Cond("false")


def _unknown(note: str) -> Cond:
    return Cond("unknown", note=note)


def cond_and(a: Cond, b: Cond) -> Cond:
    if a.kind == "false" or b.kind == "false":
        return C_FALSE
    if a.kind == "true":
        return b
    if b.kind == "true":
        return a
    return Cond("and", left=a, right=b)


def cond_or(a: Cond, b: Cond) -> Cond:
    if a.kind == "true" or b.kind == "true":
        return C_TRUE
    if a.kind == "false":
        return b
    if b.kind == "false":
        return a
    return Cond("or", left=a, right=b)


def cond_not(a: Cond) -> Cond:
    if a.kind == "true":
        return C_FALSE
    if a.kind == "false":
        return C_TRUE
    return Cond("not", left=a)


def cond_all(conds: Iterable[Cond]) -> Cond:
    result = C_TRUE
    for cond in conds:
        result = cond_and(result, cond)
    return result


def cond_any(conds: Iterable[Cond]) -> Cond:
    result = C_FALSE
    for cond in conds:
        result = cond_or(result, cond)
    return result


_TOKEN_RE = re.compile(
    r"""
    (?P<comment>\#[^\n]*)
  | (?P<date>\|\d{4}-\d{2}-\d{2}\|)
  | (?P<money>\$[0-9][0-9,]*(?:\.[0-9]+)?)
  | (?P<decimal>[0-9]+\.[0-9]+%?)
  | (?P<percent>[0-9]+%)
  | (?P<integer>[0-9]+)
  | (?P<ident>[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)
  | (?P<rel><=|>=|!=|==|≤|≥|≠|=|<|>)
  | (?P<andop>&&)
  | (?P<orop>\|\|)
  | (?P<notop>!)
  | (?P<punct>[()])
  | (?P<minus>-)
  | (?P<space>\s+)
    """,
    re.VERBOSE,
)


@dataclass(frozen=True)
class Token:
    kind: str
    text: str


CATALA_LITERALS = {"true": True, "false": False}


def tokenize_condition(text: str) -> list[Token]:
    tokens: list[Token] = []
    position = 0
    while position < len(text):
        match = _TOKEN_RE.match(text, position)
        if not match:
            raise CondError(f"carácter inesperado en la condición: {text[position]!r}")
        position = match.end()
        kind = match.lastgroup or ""
        if kind in {"space", "comment"}:
            continue
        tokens.append(Token(kind, match.group(0)))
    return tokens


class _CondParser:
    """Analizador descendente de las condiciones de `under condition` (lenguaje de superficie).

    Solo construye átomos del fragmento decidible. Cualquier otra cosa produce `unknown` con una
    nota que viaja al informe; nunca se aproxima en silencio.
    """

    def __init__(self, tokens: Sequence[Token], variables: set[str]) -> None:
        self.tokens = list(tokens)
        self.index = 0
        self.variables = variables

    def peek(self) -> Token | None:
        return self.tokens[self.index] if self.index < len(self.tokens) else None

    def take(self) -> Token:
        token = self.tokens[self.index]
        self.index += 1
        return token

    def accept_word(self, word: str) -> bool:
        token = self.peek()
        if token and token.kind == "ident" and token.text == word:
            self.index += 1
            return True
        return False

    def accept_punct(self, text: str) -> bool:
        token = self.peek()
        if token and token.kind == "punct" and token.text == text:
            self.index += 1
            return True
        return False

    def parse(self) -> Cond:
        cond = self.parse_or()
        if self.index != len(self.tokens):
            return _unknown(f"tokens sobrantes: {self.remaining_text()}")
        return cond

    def remaining_text(self) -> str:
        return " ".join(token.text for token in self.tokens[self.index :])

    def accept_kind(self, kind: str) -> bool:
        token = self.peek()
        if token and token.kind == kind:
            self.index += 1
            return True
        return False

    def parse_or(self) -> Cond:
        cond = self.parse_and()
        while self.accept_word("or") or self.accept_kind("orop"):
            cond = cond_or(cond, self.parse_and())
        return cond

    def parse_and(self) -> Cond:
        cond = self.parse_unary()
        while self.accept_word("and") or self.accept_kind("andop"):
            cond = cond_and(cond, self.parse_unary())
        return cond

    def parse_unary(self) -> Cond:
        if self.accept_word("not") or self.accept_kind("notop"):
            return cond_not(self.parse_unary())
        return self.parse_primary()

    def parse_primary(self) -> Cond:
        if self.accept_punct("("):
            inner = self.parse_or()
            if not self.accept_punct(")"):
                return _unknown("paréntesis sin cerrar")
            return inner
        return self.parse_comparison()

    def parse_comparison(self) -> Cond:
        start = self.index
        left = self.parse_term()
        token = self.peek()
        if token and token.kind == "rel":
            raw_op = self.take().text
            raw_op = {"\u2264": "<=", "\u2265": ">=", "\u2260": "!="}.get(raw_op, raw_op)
            op = "!=" if raw_op == "!=" else ("=" if raw_op in {"=", "=="} else raw_op)
            right = self.parse_term()
            return self.make_atom(left, op, right)
        if isinstance(left, VarRef):
            self.index = start + 1
            return Cond("atom", atom=Atom(left.name, "bool", None))
        return _unknown(f"condición no booleana: {self.render_term(left)}")

    def parse_term(self) -> object:
        token = self.peek()
        if token is None:
            raise CondError("condición vacía")
        if token.kind == "minus":
            self.take()
            inner = self.parse_term()
            if isinstance(inner, Const) and isinstance(inner.value, (int, Fraction)):
                return Const(inner.kind, -inner.value)
            return _unknown("signo negativo sobre algo que no es una constante")
        if token.kind == "date":
            self.take()
            return Const("date", _datetime.date.fromisoformat(token.text.strip("|")).toordinal())
        if token.kind == "money":
            self.take()
            return Const("money", parse_money_literal(token.text))
        if token.kind == "decimal":
            self.take()
            text = token.text.rstrip("%")
            value = Fraction(text)
            return Const("decimal", value / 100 if token.text.endswith("%") else value)
        if token.kind == "percent":
            self.take()
            return Const("decimal", Fraction(int(token.text.rstrip("%")), 100))
        if token.kind == "integer":
            self.take()
            return Const("int", int(token.text))
        if token.kind == "ident":
            self.take()
            if token.text in CATALA_LITERALS:
                return Const("bool", CATALA_LITERALS[token.text])
            if token.text in self.variables:
                return VarRef(token.text)
            return Const("named", token.text)
        self.take()
        return _unknown(f"término no soportado: {token.text}")

    @staticmethod
    def render_term(term: object) -> str:
        if isinstance(term, Const):
            return term.render()
        if isinstance(term, VarRef):
            return term.name
        return "<expr>"

    def make_atom(self, left: object, op: str, right: object) -> Cond:
        if isinstance(left, VarRef):
            if isinstance(right, VarRef):
                return Cond("atom", atom=Atom(left.name, op, right))
            if isinstance(right, Const):
                return Cond("atom", atom=Atom(left.name, op, right))
            return _unknown("comparación con una expresión")
        if isinstance(left, Const) and isinstance(right, Const):
            try:
                return C_TRUE if compare_consts(left, op, right) else C_FALSE
            except (CondError, TypeError):
                # Constantes de tipos distintos (un campo de estructura frente a una fecha, p. ej.):
                # no se pliegan, salen del fragmento.
                return _unknown(f"comparación entre constantes de tipos distintos: {op}")
        return _unknown("comparación sin una variable a la izquierda")


def parse_condition(text: str | None, variables: Iterable[str]) -> Cond:
    """Traduce el `condition_text` de Catala a `Cond`. `None` significa «sin condición»."""
    if text is None or not text.strip():
        return C_TRUE
    try:
        tokens = tokenize_condition(text)
    except CondError as exc:
        return _unknown(str(exc))
    if not tokens:
        return C_TRUE
    try:
        return _CondParser(tokens, set(variables)).parse()
    except CondError as exc:
        return _unknown(str(exc))
    except (TypeError, ValueError) as exc:
        return _unknown(f"condición no analizable: {exc}")
    except RecursionError:  # pragma: no cover - condiciones patológicas
        return _unknown("condición demasiado anidada")


MONEY_RE = re.compile(r"^\$([0-9][0-9,]*)(?:\.([0-9]+))?$")


def parse_money_literal(text: str) -> int:
    """`$12,450.00` → 1245000 céntimos. Es el mismo formato que usa el IR de Catala."""
    match = MONEY_RE.match(text.strip())
    if not match:
        raise CondError(f"importe no reconocido: {text}")
    whole = match.group(1).replace(",", "")
    cents = (match.group(2) or "").ljust(2, "0")[:2]
    return int(whole) * 100 + int(cents or 0)


def format_money(cents: int) -> str:
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}${cents // 100:,}.{cents % 100:02d}"


def compare_consts(left: Const, op: str, right: Const) -> bool:
    a, b = left.value, right.value
    if op == "=":
        return a == b
    if op == "!=":
        return a != b
    if op == "<":
        return a < b  # type: ignore[operator]
    if op == "<=":
        return a <= b  # type: ignore[operator]
    if op == ">":
        return a > b  # type: ignore[operator]
    if op == ">=":
        return a >= b  # type: ignore[operator]
    raise CondError(f"operador no soportado: {op}")


# --------------------------------------------------------------------------------------------
# 4. Dominios y decisor
# --------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Domain:
    """Dominio de una variable, deducido del tipo que imprime `dcalc`.

    `members` solo se rellena cuando `catala json-schema` publica los constructores de la
    enumeración: con la lista cerrada el decisor puede afirmar que `x != c` es insatisfacible en
    una enumeración de un solo constructor. Sin la lista, la enumeración se trata como abierta y
    `x != c` es satisfacible (es lo conservador).
    """

    kind: str  # "bool" | "numeric" | "named" | "complex"
    discrete: bool = True
    detail: str = ""
    members: frozenset[str] | None = None


# `dcalc` imprime algunos tipos envueltos en `⟪…⟫` (los de una definición con bloques por
# defecto). Es cosmético: para el dominio, el tipo es el de dentro.
_TYPE_DECORATION = str.maketrans("", "", "⟪⟫")


def domain_of(typ: str, members: frozenset[str] | None = None) -> Domain:
    text = typ.strip().translate(_TYPE_DECORATION).strip()
    if text in {"bool", "boolean"}:
        return Domain("bool", detail=text)
    if text in {"integer", "money", "date"}:
        return Domain("numeric", True, text)
    if text == "decimal":
        return Domain("numeric", False, text)
    if text.startswith("optional of ") or text.startswith("list of "):
        return Domain("complex", detail=text)
    if re.fullmatch(r"[A-Za-z_][\w.]*", text):
        # Enumeración (propia o importada): los constructores se comparan por nombre. El decisor
        # solo necesita saber que dos nombres distintos son valores distintos.
        return Domain("named", detail=text, members=members)
    return Domain("complex", detail=text)


@dataclass
class VarState:
    """Conjunto factible de una variable dentro de una conjunción de átomos."""

    domain: Domain
    lo: object | None = None
    hi: object | None = None
    lo_strict: bool = False
    hi_strict: bool = False
    pinned: object | None = None
    has_pinned: bool = False
    excluded: set = field(default_factory=set)
    empty: bool = False

    def apply(self, op: str, value: object, other: Domain) -> None:
        if self.empty:
            return
        if other.kind == "named" or self.domain.kind == "named":
            if op == "=":
                if self.domain.members is not None and value not in self.domain.members:
                    self.empty = True
                    return
                self._pin(value)
            elif op == "!=":
                if self.has_pinned and self.pinned == value:
                    self.empty = True
                else:
                    self.excluded.add(value)
            else:
                self.empty = True
            return
        if self.domain.kind == "bool":
            if op == "=":
                self._pin(value)
            elif op == "!=":
                if self.has_pinned and self.pinned == value:
                    self.empty = True
                else:
                    self.excluded.add(value)
            else:
                self.empty = True
            return
        step = 1 if self.domain.discrete else None
        if op == "=":
            self._pin(value)
        elif op == "!=":
            if self.has_pinned and self.pinned == value:
                self.empty = True
            else:
                self.excluded.add(value)
        elif op == "<":
            self._upper(value, True, step)
        elif op == "<=":
            self._upper(value, False, step)
        elif op == ">":
            self._lower(value, True, step)
        elif op == ">=":
            self._lower(value, False, step)
        else:
            self.empty = True

    def _pin(self, value: object) -> None:
        if self.has_pinned and self.pinned != value:
            self.empty = True
            return
        self.has_pinned = True
        self.pinned = value

    def _upper(self, value: object, strict: bool, step: object | None) -> None:
        bound = value - step if (strict and step is not None) else value  # type: ignore[operator]
        if self.lo is not None and bound < self.lo:  # type: ignore[operator]
            self.empty = True
            return
        if self.hi is None or bound < self.hi:  # type: ignore[operator]
            self.hi = bound
            self.hi_strict = strict if step is None else False

    def _lower(self, value: object, strict: bool, step: object | None) -> None:
        bound = value + step if (strict and step is not None) else value  # type: ignore[operator]
        if self.hi is not None and bound > self.hi:  # type: ignore[operator]
            self.empty = True
            return
        if self.lo is None or bound > self.lo:  # type: ignore[operator]
            self.lo = bound
            self.lo_strict = strict if step is None else False

    def feasible(self) -> bool:
        if self.empty:
            return False
        if self.has_pinned:
            return not self._violates_bounds(self.pinned) and self.pinned not in self.excluded
        if self.domain.kind == "named":
            if self.domain.members is None:
                return True
            return bool(set(self.domain.members) - self.excluded)
        if self.domain.kind == "bool":
            return any(value not in self.excluded for value in (True, False))
        if self.lo is not None and self.hi is not None:
            if self.lo > self.hi:  # type: ignore[operator]
                return False
            if self.lo == self.hi:  # type: ignore[operator]
                return self.lo not in self.excluded
        return True

    def _violates_bounds(self, value: object) -> bool:
        if self.lo is not None:
            if value < self.lo or (self.lo_strict and value == self.lo):  # type: ignore[operator]
                return True
        if self.hi is not None:
            if value > self.hi or (self.hi_strict and value == self.hi):  # type: ignore[operator]
                return True
        return False

    def representative(self) -> object:
        if self.has_pinned:
            return self.pinned
        if self.domain.kind == "named":
            if self.domain.members is not None:
                for member in sorted(self.domain.members):
                    if member not in self.excluded:
                        return member
            return None
        if self.domain.kind == "bool":
            for value in (True, False):
                if value not in self.excluded:
                    return value
            return True
        candidate = self.lo if self.lo is not None else (self.hi if self.hi is not None else 0)
        if not self.domain.discrete:
            return candidate
        guard = 0
        while candidate in self.excluded and guard < 1024:
            candidate = candidate + 1  # type: ignore[operator]
            guard += 1
        return candidate


@dataclass
class ClauseResult:
    """Resultado de decidir una conjunción de átomos."""

    status: str  # "sat" | "unsat" | "unknown"
    assignment: dict[str, object] = field(default_factory=dict)
    note: str = ""


@dataclass
class SolveResult:
    status: str  # "sat" | "unsat" | "unknown"
    assignment: dict[str, object] = field(default_factory=dict)
    note: str = ""
    clauses: int = 0


def to_dnf(cond: Cond, limit: int = MAX_DNF_CLAUSES) -> list[list[Atom]] | None:
    """Forma normal disyuntiva; `None` si hay `unknown` o se pasa del límite."""
    if cond.kind == "unknown":
        return None
    if cond.kind == "false":
        return []
    if cond.kind == "true":
        return [[]]
    if cond.kind == "atom":
        return [[cond.atom]] if cond.atom else None
    if cond.kind == "not":
        return _negate_to_dnf(cond.left, limit) if cond.left else None
    if cond.kind == "and":
        left = to_dnf(cond.left, limit) if cond.left else None
        right = to_dnf(cond.right, limit) if cond.right else None
        if left is None or right is None:
            return None
        return _product(left, right, limit)
    if cond.kind == "or":
        left = to_dnf(cond.left, limit) if cond.left else None
        right = to_dnf(cond.right, limit) if cond.right else None
        if left is None or right is None:
            return None
        merged = left + right
        return merged if len(merged) <= limit else None
    return None


def _negate_to_dnf(cond: Cond, limit: int) -> list[list[Atom]] | None:
    """DNF de `¬cond`, con cada átomo reescrito a su operador complementario."""
    if cond.kind == "unknown":
        return None
    if cond.kind == "true":
        return []
    if cond.kind == "false":
        return [[]]
    if cond.kind == "atom" and cond.atom is not None:
        flipped = negate_atom(cond.atom)
        return [[flipped]] if flipped else None
    if cond.kind == "not":
        return to_dnf(cond.left, limit) if cond.left else None
    if cond.kind == "and":
        left = _negate_to_dnf(cond.left, limit) if cond.left else None
        right = _negate_to_dnf(cond.right, limit) if cond.right else None
        if left is None or right is None:
            return None
        merged = left + right
        return merged if len(merged) <= limit else None
    if cond.kind == "or":
        left = _negate_to_dnf(cond.left, limit) if cond.left else None
        right = _negate_to_dnf(cond.right, limit) if cond.right else None
        if left is None or right is None:
            return None
        return _product(left, right, limit)
    return None


def _product(left: list[list[Atom]], right: list[list[Atom]], limit: int) -> list[list[Atom]] | None:
    product: list[list[Atom]] = []
    for first, second in itertools.product(left, right):
        if len(product) >= limit:
            return None
        if len(first) + len(second) > MAX_CLAUSE_ATOMS:
            return None
        product.append([*first, *second])
    return product


NEGATED_OP = {"=": "!=", "!=": "=", "<": ">=", "<=": ">", ">": "<=", ">=": "<", "bool": "not_bool"}


def negate_atom(atom: Atom) -> Atom | None:
    if atom.op == "bool":
        return Atom(atom.var, "not_bool", None)
    if atom.op == "not_bool":
        return Atom(atom.var, "bool", None)
    flipped = NEGATED_OP.get(atom.op)
    return Atom(atom.var, flipped, atom.rhs) if flipped else None


def solve(cond: Cond, domains: dict[str, Domain]) -> SolveResult:
    """Decide la satisfacibilidad de una condición sobre el fragmento declarado."""
    clauses = to_dnf(cond)
    if clauses is None:
        return SolveResult("unknown", note="condición fuera del fragmento decidible")
    if not clauses:
        return SolveResult("unsat", clauses=0)
    first_unknown: SolveResult | None = None
    for clause in clauses:
        result = solve_clause(clause, domains)
        if result.status == "sat":
            return SolveResult("sat", result.assignment, clauses=len(clauses))
        if result.status == "unknown" and first_unknown is None:
            first_unknown = SolveResult("unknown", note=result.note, clauses=len(clauses))
    if first_unknown is not None:
        return first_unknown
    return SolveResult("unsat", clauses=len(clauses))


def solve_clause(atoms: Sequence[Atom], domains: dict[str, Domain]) -> ClauseResult:
    """Conjunto de átomos: exacto si cada átomo es de una sola variable; si no, conservador."""
    states: dict[str, VarState] = {}
    cross: list[Atom] = []
    unknown_atoms: dict[str, str] = {}
    for atom in atoms:
        domain = domains.get(atom.var)
        if domain is None:
            unknown_atoms[atom.var] = f"{atom.var} (variable sin tipo conocido)"
            continue
        if atom.op in {"bool", "not_bool"}:
            if domain.kind != "bool":
                unknown_atoms[atom.var] = atom.render()
                continue
            states.setdefault(atom.var, VarState(domain)).apply(
                "=", atom.op == "bool", Domain("bool")
            )
            continue
        if isinstance(atom.rhs, VarRef):
            cross.append(atom)
            continue
        if not isinstance(atom.rhs, Const):
            unknown_atoms[atom.var] = atom.render()
            continue
        if domain.kind == "complex":
            unknown_atoms[atom.var] = f"{atom.render()} (tipo {domain.detail})"
            continue
        if domain.kind == "named":
            states.setdefault(atom.var, VarState(domain)).apply(atom.op, atom.rhs.value, domain)
            continue
        if domain.kind == "bool":
            if atom.rhs.kind != "bool":
                unknown_atoms[atom.var] = atom.render()
                continue
            states.setdefault(atom.var, VarState(domain)).apply(atom.op, atom.rhs.value, domain)
            continue
        value = atom.rhs.value
        if not isinstance(value, (int, Fraction)):
            unknown_atoms[atom.var] = f"{atom.render()} (constante no numérica)"
            continue
        if domain.discrete and isinstance(value, Fraction):
            value = int(value)
        states.setdefault(atom.var, VarState(domain)).apply(atom.op, value, domain)

    for state in states.values():
        if not state.feasible():
            return ClauseResult("unsat")

    if unknown_atoms:
        return ClauseResult(
            "unknown",
            note="átomos fuera del fragmento: " + "; ".join(sorted(set(unknown_atoms.values()))[:4]),
        )

    assignment: dict[str, object] = {name: state.representative() for name, state in states.items()}
    if cross:
        witness = find_cross_witness(atoms, states, assignment)
        if witness is not None:
            return ClauseResult("sat", witness)
        return ClauseResult(
            "unknown", note="comparaciones entre variables fuera del fragmento exacto"
        )
    # Una enumeración sin constructor fijado no tiene representante concreto: se evalúa con un
    # valor que no es ninguno de los nombres de la condición, que es exactamente el valor que el
    # decisor está usando de forma simbólica. El testigo real lo elige `InputBuilder` con la lista
    # de constructores de `catala json-schema`.
    probe = {name: (OTHER_VALUE if value is None else value) for name, value in assignment.items()}
    if evaluate_atoms(atoms, probe):
        return ClauseResult("sat", assignment)
    return ClauseResult("unsat")


def find_cross_witness(
    atoms: Sequence[Atom], states: dict[str, VarState], base: dict[str, object]
) -> dict[str, object] | None:
    """Testigo concreto para conjunciones con comparaciones entre variables.

    El testigo solo se acepta si satisface **todos** los átomos al evaluarlos, así que un `sat`
    por esta vía sigue siendo una prueba, no una aproximación.
    """
    numeric = [name for name, state in states.items() if state.domain.kind == "numeric"]
    if not numeric:
        return None
    candidates: dict[str, list[object]] = {}
    for name in numeric:
        state = states[name]
        values: list[object] = []
        if state.has_pinned:
            values.append(state.pinned)
        if state.lo is not None:
            values.extend([state.lo, state.lo + 1])  # type: ignore[operator]
        if state.hi is not None:
            values.extend([state.hi, state.hi - 1])  # type: ignore[operator]
        values.extend([0, 1, -1])
        candidates[name] = list(dict.fromkeys(values))[:6]
    for combination in itertools.islice(
        itertools.product(*(candidates[name] for name in numeric)), 4096
    ):
        assignment = dict(base)
        assignment.update(dict(zip(numeric, combination)))
        if evaluate_atoms(atoms, assignment):
            return assignment
    return None


def evaluate_atoms(atoms: Sequence[Atom], assignment: dict[str, object]) -> bool:
    for atom in atoms:
        left = assignment.get(atom.var)
        if atom.op == "bool":
            if left is not True:
                return False
            continue
        if atom.op == "not_bool":
            if left is not False:
                return False
            continue
        if isinstance(atom.rhs, VarRef):
            right = assignment.get(atom.rhs.name)
        elif isinstance(atom.rhs, Const):
            right = atom.rhs.value
        else:
            return False
        if left is None or right is None:
            return False
        if not _compare(left, atom.op, right):
            return False
    return True


def _compare(left: object, op: str, right: object) -> bool:
    if isinstance(left, Fraction) and isinstance(right, int):
        right = Fraction(right)
    elif isinstance(left, int) and isinstance(right, Fraction):
        left = Fraction(left)
    if op == "=":
        return left == right
    if op == "!=":
        return left != right
    if op == "<":
        return left < right  # type: ignore[operator]
    if op == "<=":
        return left <= right  # type: ignore[operator]
    if op == ">":
        return left > right  # type: ignore[operator]
    if op == ">=":
        return left >= right  # type: ignore[operator]
    return False


# --------------------------------------------------------------------------------------------
# 5. Análisis del árbol de prioridades
# --------------------------------------------------------------------------------------------


@dataclass
class Rule:
    variable: str
    label: str
    level: int
    condition_text: str | None
    condition: Cond
    filename: str = ""
    start_line: int = 0
    end_line: int = 0


@dataclass
class Level:
    index: int
    labels: tuple[str, ...] = ()
    rules: list[Rule] = field(default_factory=list)

    @property
    def label(self) -> str:
        """Etiquetas del nivel, unidas: un nivel puede tener varios nodos hermanos."""
        return " | ".join(self.labels)

    @property
    def fires(self) -> Cond:
        return cond_any(rule.condition for rule in self.rules)


@dataclass
class Finding:
    kind: str
    scope: str
    variable: str
    condition: Cond | None
    status: str = ""
    note: str = ""
    labels: tuple[str, ...] = ()
    positions: tuple[tuple[str, int], ...] = ()
    witness: dict | None = None
    runtime: dict | None = None
    detail: str = ""

    def sort_key(self) -> tuple:
        return (self.scope, self.variable, self.kind, self.status)


class UnsupportedTree(Exception):
    """Árbol de excepciones cuya semántica de prioridades el piloto no puede afirmar."""


def flatten_levels(trees: Sequence[dict], variable: str) -> list[Level]:
    """Agrupa el árbol de `catala exceptions` por profundidad, que es su prioridad real.

    Tres hechos del compilador 1.3.2, comprobados ejecutándolo (`branch_with_descendant`,
    `labeled_siblings_*` y el propio árbol de `src/`):

    1. La prioridad de una regla es la **profundidad** de su nodo, no su posición en un recorrido.
    2. Las excepciones de un nodo se evalúan por su cuenta: la condición del padre no hace falta
       para que la hija se aplique (`base` con `age >= 100` y `exception` con `age < 18` devuelve
       la excepción con `age = 10`). Por eso la profundidad sola basta.
    3. **Todos los hermanos comparten prioridad**, sea cual sea su `label`: dos hermanas de
       etiquetas distintas con las dos condiciones ciertas hacen que `catala interpret` levante
       `conflict between multiple valid consequences`.

    Un recorrido en post-orden devuelve una cadena total y, por el punto 3, mentía: metía una
    hermana por encima de otra, se comía el conflicto real entre ellas y podía llamar
    `unreachable` a una regla viva. Aquí los nodos se agrupan por profundidad, así que cada nivel
    es el conjunto de alternativas que compiten de verdad.

    Lo único que el piloto no representa es un árbol con **varias raíces** independientes: ahí no
    hay una prioridad común que ordenar, así que se informa `unknown` en vez de inventarla.
    """
    if len(trees) != 1:
        raise UnsupportedTree(f"{len(trees)} raíces independientes en el árbol de excepciones")

    nodes_by_depth: dict[int, list[dict]] = {}

    def walk(node: dict, depth: int) -> None:
        nodes_by_depth.setdefault(depth, []).append(node)
        for child in node.get("exceptions") or []:
            walk(child, depth + 1)

    walk(trees[0], 0)

    levels: list[Level] = []
    for depth in sorted(nodes_by_depth):
        nodes = nodes_by_depth[depth]
        level = Level(
            index=depth,
            labels=tuple(node.get("label") or "" for node in nodes),
        )
        for node in nodes:
            label = node.get("label") or ""
            for raw in node.get("rules") or []:
                position = raw.get("pos") or {}
                level.rules.append(
                    Rule(
                        variable=variable,
                        label=label,
                        level=depth,
                        condition_text=raw.get("condition_text"),
                        condition=C_TRUE,
                        filename=position.get("filename") or "",
                        start_line=int(position.get("start_line") or 0),
                        end_line=int(position.get("end_line") or 0),
                    )
                )
        levels.append(level)
    return levels


def attach_conditions(levels: Sequence[Level], variables: Iterable[str]) -> int:
    """Traduce cada `condition_text` a `Cond`. Devuelve cuántas quedaron fuera del fragmento."""
    outside = 0
    known = set(variables)
    for level in levels:
        for rule in level.rules:
            rule.condition = parse_condition(rule.condition_text, known)
            if rule.condition.kind == "unknown":
                outside += 1
    return outside


def analyze_levels(
    scope: str, variable: str, levels: Sequence[Level], domains: dict[str, Domain]
) -> list[Finding]:
    """Conflictos, huecos, reglas inalcanzables y niveles muertos de una variable."""
    findings: list[Finding] = []
    not_fires = [cond_not(level.fires) for level in levels]

    def higher_than(index: int) -> Cond:
        return cond_all(not_fires[index + 1 :])

    gap_condition = cond_all(not_fires)
    gap = solve(gap_condition, domains)
    if gap.status == "sat":
        findings.append(
            Finding(
                kind="gap",
                scope=scope,
                variable=variable,
                condition=gap_condition,
                status="sat",
                witness=gap.assignment or {},
                note=gap.note,
                labels=tuple(name for level in levels for name in level.labels),
            )
        )
    elif gap.status == "unknown":
        findings.append(
            Finding(
                kind="gap",
                scope=scope,
                variable=variable,
                condition=gap_condition,
                status="unknown",
                note=gap.note,
            )
        )

    for level in levels:
        prefix = higher_than(level.index)
        for first, second in itertools.combinations(level.rules, 2):
            conflict = cond_and(prefix, cond_and(first.condition, second.condition))
            resolved = solve(conflict, domains)
            if resolved.status == "sat":
                findings.append(
                    Finding(
                        kind="conflict",
                        scope=scope,
                        variable=variable,
                        condition=conflict,
                        status="sat",
                        witness=resolved.assignment or {},
                        labels=(first.label, second.label),
                        positions=tuple(
                            (rule.filename, rule.start_line) for rule in (first, second)
                        ),
                        detail=f"{first.condition_text or 'true'}  vs  {second.condition_text or 'true'}",
                    )
                )
            elif resolved.status == "unknown":
                findings.append(
                    Finding(
                        kind="conflict",
                        scope=scope,
                        variable=variable,
                        condition=conflict,
                        status="unknown",
                        note=resolved.note,
                        labels=(first.label, second.label),
                    )
                )
        if level.rules:
            alive = cond_and(prefix, level.fires)
            resolved_alive = solve(alive, domains)
            if resolved_alive.status == "unsat":
                findings.append(
                    Finding(
                        kind="dead_level",
                        scope=scope,
                        variable=variable,
                        condition=alive,
                        status="unsat",
                        labels=level.labels,
                        positions=tuple((rule.filename, rule.start_line) for rule in level.rules),
                    )
                )
        for rule in level.rules:
            others = cond_all(
                cond_not(other.condition) for other in level.rules if other is not rule
            )
            # Una regla es inalcanzable cuando no puede llegar a aplicarse: o su condición es
            # imposible, o un nivel superior la tapa siempre. Que no pueda ser la *única* que se
            # cumpla es otra cosa —un conflicto con su hermana—, y ya se informa arriba.
            possible = cond_and(prefix, rule.condition)
            resolved_possible = solve(possible, domains)
            if resolved_possible.status != "unsat":
                continue
            reachable = cond_and(possible, others)
            resolved_rule = solve(reachable, domains)
            if resolved_rule.status == "unsat":
                findings.append(
                    Finding(
                        kind="unreachable",
                        scope=scope,
                        variable=variable,
                        condition=reachable,
                        status="unsat",
                        labels=(rule.label,),
                        positions=((rule.filename, rule.start_line),),
                        detail=rule.condition_text or "true",
                    )
                )
    return findings


# --------------------------------------------------------------------------------------------
# 6. Testigos: de la asignación simbólica al JSON del runtime
# --------------------------------------------------------------------------------------------


_UNSUPPORTED = object()


class InputBuilder:
    """Fabrica el JSON de entrada de un scope a partir de `catala json-schema`."""

    def __init__(self, schema: list | None) -> None:
        self.input_schema = schema[0] if schema else None
        self.output_schema = schema[1] if schema and len(schema) > 1 else None

    def available(self) -> bool:
        return bool(self.input_schema)

    def enum_members(self) -> dict[str, frozenset[str]]:
        """Constructores de cada enumeración que publica `catala json-schema`.

        Las claves son los nombres de tipo tal y como los imprime `dcalc` (`Level`,
        `Fiscal_types.DisabilityLevel`…), que es lo que permite cerrar el dominio de una variable
        de enumeración en lugar de tratarla como abierta.
        """
        definitions: dict = {}
        if self.input_schema:
            definitions.update(self.input_schema.get("definitions") or {})
        if self.output_schema:
            definitions.update(self.output_schema.get("definitions") or {})
        members: dict[str, frozenset[str]] = {}
        for name, schema in definitions.items():
            values = schema.get("enum") if isinstance(schema, dict) else None
            if isinstance(values, list) and all(isinstance(item, str) for item in values):
                members[name] = frozenset(values)
        return members

    def build(self, assignment: dict[str, object]) -> dict | None:
        if not self.input_schema:
            return None
        definitions = self.input_schema.get("definitions") or {}
        root = self.input_schema.get("$ref") or ""
        if not root.startswith("#/definitions/"):
            return None
        struct = definitions.get(root[len("#/definitions/") :])
        if not struct:
            return None
        payload: dict[str, object] = {}
        for name in struct.get("required") or []:
            prop = (struct.get("properties") or {}).get(name) or {}
            value = self.value_for(prop, definitions, assignment.get(name))
            if value is _UNSUPPORTED:
                return None
            payload[name] = value
        return payload

    def value_for(self, prop: dict, definitions: dict, symbolic: object):
        reference = prop.get("$ref")
        if reference and reference.startswith("#/definitions/"):
            target = definitions.get(reference[len("#/definitions/") :]) or {}
            return self.value_for_schema(target, definitions, symbolic)
        return self.value_for_schema(prop, definitions, symbolic)

    def value_for_schema(self, schema: dict, definitions: dict, symbolic: object):
        if isinstance(schema.get("enum"), list):
            values = schema["enum"]
            return symbolic if symbolic in values else values[0]
        if schema.get("type") == "boolean":
            return symbolic if isinstance(symbolic, bool) else False
        if "oneOf" in schema:
            return self.value_for_oneof(schema, definitions, symbolic)
        if schema.get("type") == "object" and "properties" in schema:
            return self.value_for_struct(schema, definitions)
        if schema.get("type") == "array":
            return []
        if schema.get("type") == "string":
            if isinstance(symbolic, bool):
                return "true" if symbolic else "false"
            if isinstance(symbolic, (int, Fraction)):
                return str(symbolic)
            if isinstance(symbolic, str):
                return symbolic
            return ""
        if schema.get("type") in {"integer", "number"}:
            if isinstance(symbolic, bool):
                return int(symbolic)
            if isinstance(symbolic, Fraction):
                return float(symbolic)
            if isinstance(symbolic, int):
                return symbolic
            return 0
        return _UNSUPPORTED

    def value_for_oneof(self, schema: dict, definitions: dict, symbolic: object):
        """Elige la primera forma escalar que el esquema admita.

        Catala publica `money`, `integer`, `decimal` y `date` como `oneOf` de sus codificaciones
        aceptadas, así que el orden importa: primero los escalares, luego la forma `optional`
        (`"Absent"` / `{"Present": …}`) y al final lo que quede.
        """
        options = schema.get("oneOf") or []
        for option in options:
            if option.get("type") in {"integer", "number"}:
                if isinstance(symbolic, bool):
                    return int(symbolic)
                if isinstance(symbolic, Fraction):
                    return float(symbolic)
                if isinstance(symbolic, int):
                    return symbolic
                return 0
        for option in options:
            if option.get("type") == "boolean":
                return symbolic if isinstance(symbolic, bool) else False
        present = None
        has_absent = False
        for option in options:
            properties = option.get("properties") or {}
            if option.get("type") == "object" and "Present" in properties:
                present = properties["Present"]
            if option.get("type") == "string" and option.get("enum") == ["Absent"]:
                has_absent = True
            if "oneOf" in option:
                nested = option["oneOf"] or []
                for inner in nested:
                    inner_properties = inner.get("properties") or {}
                    if inner.get("type") == "object" and "Present" in inner_properties:
                        present = inner_properties["Present"]
                    if inner.get("type") == "string" and inner.get("enum") == ["Absent"]:
                        has_absent = True
        if has_absent and present is not None:
            if symbolic is None or symbolic == "Absent":
                return "Absent"
            return {"Present": self.value_for(present, definitions, symbolic)}
        for option in options:
            if isinstance(option.get("enum"), list) and option["enum"]:
                return symbolic if symbolic in option["enum"] else option["enum"][0]
        for option in options:
            if option.get("type") == "object" and "properties" in option:
                return self.value_for_struct(option, definitions)
        for option in options:
            if option.get("type") == "array":
                return []
        for option in options:
            if option.get("type") == "null":
                return None
        for option in options:
            if option.get("type") == "string":
                return "" if symbolic is None else str(symbolic)
        return "Absent"

    def value_for_struct(self, schema: dict, definitions: dict):
        payload: dict[str, object] = {}
        for name in schema.get("required") or []:
            prop = (schema.get("properties") or {}).get(name) or {}
            value = self.value_for(prop, definitions, None)
            if value is _UNSUPPORTED:
                return _UNSUPPORTED
            payload[name] = value
        return payload


def concretize(value: object, domain: Domain) -> object:
    if value is None:
        return None
    if domain.kind == "numeric" and domain.detail == "date" and isinstance(value, int):
        return _datetime.date.fromordinal(value).isoformat()
    if isinstance(value, Fraction):
        return float(value)
    return value


def assignment_to_inputs(
    assignment: dict[str, object],
    domains: dict[str, Domain],
    interface: ScopeInterface,
    builder: InputBuilder,
) -> dict | None:
    """Convierte una asignación simbólica en el JSON de entrada del scope.

    Solo se admiten asignaciones sobre **entradas**: si la condición involucra una variable
    interna no se inventa su valor, se devuelve `None` y el llamante intentará reproducir el
    hallazgo por muestreo del runtime.
    """
    if not builder.available():
        return None
    concrete: dict[str, object] = {}
    for name, value in assignment.items():
        if not interface.is_input(name):
            return None
        domain = domains.get(name) or domain_of(interface.variables.get(name, ""))
        concrete[name] = concretize(value, domain)
    return builder.build(concrete)


def classify_runtime(result: subprocess.CompletedProcess) -> dict:
    """Traduce la salida de `catala interpret` a un veredicto comparable."""
    output = (result.stdout or "") + (result.stderr or "")
    if "conflict between multiple valid consequences" in output:
        return {
            "outcome": "conflict",
            "positions": runtime_positions(result.stderr or ""),
            "raw": [line for line in output.strip().splitlines() if line.strip()][:4],
        }
    if "no applicable rule to define this variable" in output:
        return {
            "outcome": "gap",
            "positions": runtime_positions(result.stderr or ""),
            "raw": [line for line in output.strip().splitlines() if line.strip()][:4],
        }
    if result.returncode == 0:
        try:
            return {"outcome": "value", "output": json.loads(result.stdout.strip())}
        except json.JSONDecodeError:
            return {"outcome": "value", "output": None, "raw": [result.stdout.strip()[:200]]}
    return {
        "outcome": "error",
        "raw": [line for line in output.strip().splitlines() if line.strip()][:4],
    }


def runtime_positions(stderr: str) -> list[tuple[str, int]]:
    return [
        (match.group(1), int(match.group(2)))
        for match in re.finditer(r"([^\s:]+\.catala_en\.md):(\d+)\.(\d+)", stderr)
    ]


def reproduce(
    toolchain: CatalaToolchain,
    path: Path,
    scope: str,
    finding: Finding,
    interface: ScopeInterface,
    domains: dict[str, Domain],
    builder: InputBuilder,
    max_replays: int = MAX_REPLAYS,
) -> None:
    """Intenta reproducir un hallazgo con el runtime y lo anota en el propio hallazgo.

    Primero con el testigo exacto que salió del decisor. Si la condición habla de variables
    internas no hay testigo realizable, así que se prueban candidatos del muestreo dirigido hasta
    `max_replays` ejecuciones: se queda el primero que reproduce el hallazgo y, si ninguno lo hace,
    se publica el primero observado con su resultado literal.
    """
    candidates: list[dict] = []
    if finding.witness:
        payload = assignment_to_inputs(finding.witness, domains, interface, builder)
        if payload is not None:
            candidates.append(payload)
    if not candidates:
        candidates = sample_payloads(interface, domains, builder, finding.condition)
    if not candidates:
        finding.runtime = {"outcome": "not_reproduced", "raw": ["sin entradas realizables"]}
        if finding.status == "sat":
            finding.status = "symbolic"
        return
    expected = {"conflict": "conflict", "gap": "gap"}.get(finding.kind)
    first: tuple[dict, dict] | None = None
    for payload in candidates[: max(1, max_replays)]:
        observed = classify_runtime(toolchain.interpret(path, scope, payload))
        if first is None:
            first = (payload, observed)
        if expected is not None and observed["outcome"] == expected:
            finding.witness = payload
            finding.runtime = observed
            finding.status = "reproduced"
            return
    payload, observed = first  # type: ignore[misc]
    finding.witness = payload
    finding.runtime = observed
    if expected is None:
        return
    if observed["outcome"] == "error":
        finding.status = "unknown"
        finding.note = _join_notes(
            finding.note, "runtime con otra causa: " + " ".join(observed.get("raw") or [])
        )
    else:
        finding.status = "mismatch"
        finding.note = _join_notes(
            finding.note, f"predicción {expected} no reproducida (runtime: {observed['outcome']})"
        )


def _join_notes(current: str, extra: str) -> str:
    return f"{current}; {extra}" if current else extra


def sample_payloads(
    interface: ScopeInterface,
    domains: dict[str, Domain],
    builder: InputBuilder,
    condition: Cond | None,
    limit: int = MAX_GRID_INPUTS,
) -> list[dict]:
    """Muestreo dirigido del espacio de entradas para hallazgos con variables internas.

    Los candidatos salen de las constantes que aparecen en la condición y de una rejilla mínima
    (0, ±1, verdadero/falso). No es una búsqueda sistemática: es la red que permite reproducir un
    hallazgo simbólico cuando el árbol de prioridades habla de variables internas.
    """
    if not builder.available() or not interface.inputs:
        return []
    constants = collect_constants(condition) if condition else {}
    values_by_input: dict[str, list[object]] = {}
    for name, typ in interface.inputs.items():
        domain = domains.get(name) or domain_of(typ)
        values = candidate_values(domain, constants.get(name, set()))
        if not values:
            return []
        values_by_input[name] = values
    keys = list(values_by_input)
    if len(keys) > 6:
        return []
    total = 1
    for key in keys:
        total *= len(values_by_input[key])
    if total > MAX_GRID_INPUTS:
        return []
    payloads: list[dict] = []
    for combination in itertools.product(*(values_by_input[key] for key in keys)):
        assignment = {
            name: concretize(value, domains.get(name) or domain_of(interface.inputs[name]))
            for name, value in zip(keys, combination)
        }
        payload = builder.build(assignment)
        if payload is not None:
            payloads.append(payload)
        if len(payloads) >= limit:
            break
    return payloads


def candidate_values(domain: Domain, constants: set) -> list[object]:
    if domain.kind == "complex" or domain.kind == "named":
        return []
    if domain.kind == "bool":
        return [True, False]
    values: list[object] = []
    for constant in sorted(constants, key=lambda item: (isinstance(item, str), str(item))):
        if isinstance(constant, (int, Fraction)):
            values.append(constant)
            if domain.discrete:
                values.extend([constant + 1, constant - 1])
    values.extend([0, 1, -1])
    return list(dict.fromkeys(values))[:8]


def collect_constants(cond: Cond | None) -> dict[str, set]:
    constants: dict[str, set] = {}
    if cond is None:
        return constants
    if cond.kind == "atom" and cond.atom and isinstance(cond.atom.rhs, Const):
        constants.setdefault(cond.atom.var, set()).add(cond.atom.rhs.value)
    for child in (cond.left, cond.right):
        if child is not None:
            for name, values in collect_constants(child).items():
                constants.setdefault(name, set()).update(values)
    return constants


# --------------------------------------------------------------------------------------------
# 7. Invariantes
# --------------------------------------------------------------------------------------------

_INVARIANT_RE = re.compile(r"^\s*([A-Za-z_][\w.]*)\s*:\s*(.+)$")


@dataclass
class Invariant:
    scope: str
    expression: str
    condition: Cond = C_TRUE


def parse_invariant_spec(spec: str, variables: Iterable[str]) -> Invariant:
    """`--invariant "Scope: condición"`. La condición se lee en el mismo fragmento."""
    match = _INVARIANT_RE.match(spec)
    if not match:
        raise ToolError(f"--invariant espera «Scope: condición» y recibió {spec!r}")
    scope, expression = match.group(1), match.group(2)
    return Invariant(
        scope=scope, expression=expression, condition=parse_condition(expression, variables)
    )


def check_invariants(
    toolchain: CatalaToolchain,
    path: Path,
    scope: str,
    invariants: Sequence[Invariant],
    levels_by_variable: dict[str, list[Level]],
    interface: ScopeInterface,
    domains: dict[str, Domain],
    builder: InputBuilder,
    max_replays: int,
) -> list[Finding]:
    """Recorre los caminos de cada variable y comprueba el invariante con el runtime.

    No es una demostración: se ejecutan los testigos representativos de cada camino y se informa
    de lo observado. Un invariante solo se marca violado cuando el runtime lo incumple, con la
    entrada exacta y la salida completa.
    """
    findings: list[Finding] = []
    for invariant in invariants:
        if invariant.scope != scope:
            continue
        if invariant.condition.kind == "unknown":
            findings.append(
                Finding(
                    kind="invariant_ok",
                    scope=scope,
                    variable=invariant.expression,
                    condition=invariant.condition,
                    status="unknown",
                    note=invariant.condition.note,
                )
            )
            continue
        payloads = path_witnesses(levels_by_variable, interface, domains, builder)
        if not payloads:
            findings.append(
                Finding(
                    kind="invariant_ok",
                    scope=scope,
                    variable=invariant.expression,
                    condition=invariant.condition,
                    status="unknown",
                    note="no se pudo construir ninguna entrada realizable",
                )
            )
            continue
        checked = 0
        violated: Finding | None = None
        for payload in payloads[:max_replays]:
            observed = classify_runtime(toolchain.interpret(path, scope, payload))
            checked += 1
            if observed["outcome"] != "value":
                continue
            verdict = evaluate_on_output(invariant.condition, observed.get("output") or {})
            if verdict is False:
                violated = Finding(
                    kind="invariant_violation",
                    scope=scope,
                    variable=invariant.expression,
                    condition=invariant.condition,
                    status="reproduced",
                    witness=payload,
                    runtime=observed,
                    detail=invariant.expression,
                )
                break
        findings.append(
            violated
            if violated is not None
            else Finding(
                kind="invariant_ok",
                scope=scope,
                variable=invariant.expression,
                condition=invariant.condition,
                status="no_violation_found",
                note=f"{checked} camino(s) ejecutado(s); no es una demostración",
                detail=invariant.expression,
            )
        )
    return findings


def path_witnesses(
    levels_by_variable: dict[str, list[Level]],
    interface: ScopeInterface,
    domains: dict[str, Domain],
    builder: InputBuilder,
) -> list[dict]:
    """Entradas realizables para cubrir los caminos de las variables analizadas."""
    payloads: list[dict] = []
    seen: set[str] = set()
    for levels in levels_by_variable.values():
        for level in levels:
            for rule in level.rules:
                clauses = to_dnf(rule.condition)
                if clauses is None:
                    continue
                for atoms in clauses:
                    result = solve_clause(atoms, domains)
                    if result.status != "sat" or not result.assignment:
                        continue
                    payload = assignment_to_inputs(result.assignment, domains, interface, builder)
                    if payload is None:
                        continue
                    key = json.dumps(payload, sort_keys=True)
                    if key in seen:
                        continue
                    seen.add(key)
                    payloads.append(payload)
    return payloads


def evaluate_on_output(condition: Cond, output: dict):
    """Evalúa el invariante sobre la salida JSON del runtime. `None` = no evaluable."""
    clauses = to_dnf(condition)
    if clauses is None:
        return None
    assignment: dict[str, object] = {}
    for name in collect_variables(condition):
        if name not in output:
            return None
        value = _coerce_output(output[name])
        if value is None:
            return None
        assignment[name] = value
    return any(evaluate_atoms(atoms, assignment) for atoms in clauses)


def _coerce_output(raw: object):
    if isinstance(raw, bool):
        return raw
    if isinstance(raw, (int, float)):
        return Fraction(str(raw))
    if isinstance(raw, str):
        text = raw.strip()
        try:
            return Fraction(text)
        except (ValueError, ZeroDivisionError):
            return text
    return None


def collect_variables(cond: Cond) -> set[str]:
    names: set[str] = set()
    if cond.kind == "atom" and cond.atom:
        names.add(cond.atom.var)
        if isinstance(cond.atom.rhs, VarRef):
            names.add(cond.atom.rhs.name)
    for child in (cond.left, cond.right):
        if child is not None:
            names |= collect_variables(child)
    return names


# --------------------------------------------------------------------------------------------
# 8. Orquestación e informe
# --------------------------------------------------------------------------------------------

_UNDEFINED_RE = re.compile(
    r"(?P<file>[^\s:]+\.catala_en\.md):(?P<line>\d+)\.\d+(?:-\d+)?: \[WARNING\][^\n]*?"
    r"the variable\s+\"(?P<var>[\w.]+)\"\s+is declared but never defined",
    re.S,
)


def undefined_variables(toolchain: CatalaToolchain, path: Path) -> list[tuple[str, int]]:
    """Variables declaradas y nunca definidas según el propio `catala typecheck`."""
    text = toolchain.typecheck(path)
    return [
        (match.group("var"), int(match.group("line"))) for match in _UNDEFINED_RE.finditer(text)
    ]


_CONFLICTING_DEFINITIONS_RE = re.compile(
    r"(?P<file>[^\s:]+\.catala_en\.md):(?P<line>\d+)\.\d+(?:-\d+)?: \[WARNING\]"
    r"[^\n]*Multiple conflicting definitions"
)


def compiler_conflicts(toolchain: CatalaToolchain, path: Path) -> list[int]:
    """Definiciones que el propio `catala typecheck` sabe que siempre conflictúan.

    Catala 1.3.2 avisa (WARNING, no ERROR) cuando dos definiciones de la misma prioridad llevan
    condiciones idénticas: «will always trigger a conflict at runtime». Es una comprobación
    estática del compilador, y el piloto la recoge en vez de reimplementarla.
    """
    text = toolchain.typecheck(path)
    return [int(match.group("line")) for match in _CONFLICTING_DEFINITIONS_RE.finditer(text)]


def analyze_scope(
    toolchain: CatalaToolchain,
    path: Path,
    scope: str,
    variables: Sequence[str] | None,
    invariants: Sequence[str],
    max_replays: int,
) -> list[Finding]:
    interface = toolchain.interface(path, scope)
    if not interface.variables:
        raise ToolError(f"`catala dcalc -s {scope}` no devolvió ninguna variable en {path}")
    builder = InputBuilder(toolchain.json_schema(path, scope))
    enums = builder.enum_members()
    domains: dict[str, Domain] = {
        name: domain_of(typ, enums.get(typ.strip())) for name, typ in interface.variables.items()
    }

    findings: list[Finding] = []
    for line in compiler_conflicts(toolchain, path):
        findings.append(
            Finding(
                kind="compiler_conflict",
                scope=scope,
                variable="",
                condition=None,
                status="proved_by_compiler",
                positions=((str(path), line),),
                note=(
                    "`catala typecheck` avisa: definiciones con las mismas condiciones, "
                    "conflicto seguro en el runtime"
                ),
            )
        )
    for variable, line in undefined_variables(toolchain, path):
        findings.append(
            Finding(
                kind="undefined_variable",
                scope=scope,
                variable=variable,
                condition=None,
                status="reproduced",
                positions=((str(path), line),),
                note="`catala typecheck` avisa de que está declarada y nunca definida",
            )
        )

    targets = list(variables) if variables else sorted(interface.variables)
    levels_by_variable: dict[str, list[Level]] = {}
    for variable in targets:
        tree = toolchain.exceptions(path, scope, variable)
        if tree is None:
            continue
        trees = tree.get("trees") or []
        try:
            levels = flatten_levels(trees, variable)
        except UnsupportedTree as unsupported:
            findings.append(
                Finding(
                    kind="unsupported",
                    scope=scope,
                    variable=variable,
                    condition=None,
                    status="unknown",
                    note=f"árbol de excepciones no soportado: {unsupported}",
                )
            )
            continue
        levels_by_variable[variable] = levels
        outside = attach_conditions(levels, interface.variables)
        if outside:
            findings.append(
                Finding(
                    kind="unsupported",
                    scope=scope,
                    variable=variable,
                    condition=None,
                    status="unknown",
                    note=(
                        f"{outside} regla(s) con condición fuera del fragmento decidible; "
                        "sus hallazgos no se pueden afirmar"
                    ),
                )
            )
        findings.extend(analyze_levels(scope, variable, levels, domains))

    for finding in findings:
        if finding.status == "sat" and finding.kind in {"conflict", "gap"}:
            reproduce(
                toolchain, path, scope, finding, interface, domains, builder, max_replays
            )

    if invariants:
        parsed = [parse_invariant_spec(spec, interface.variables) for spec in invariants]
        findings.extend(
            check_invariants(
                toolchain,
                path,
                scope,
                parsed,
                levels_by_variable,
                interface,
                domains,
                builder,
                max_replays,
            )
        )
    return findings


def relative(path_text: str) -> str:
    try:
        return str(Path(path_text).resolve().relative_to(REPO_ROOT))
    except ValueError:
        return path_text


FINDING_ORDER = {
    "compiler_conflict": -1,
    "conflict": 0,
    "gap": 1,
    "undefined_variable": 2,
    "unreachable": 3,
    "dead_level": 4,
    "invariant_violation": 5,
    "invariant_ok": 6,
    "unsupported": 7,
}


def render_human(findings: Sequence[Finding], stream=None) -> None:
    stream = stream or sys.stdout
    if not findings:
        print("verify_symbolic: sin hallazgos en los scopes analizados", file=stream)
        return
    for finding in sorted(
        findings, key=lambda item: (FINDING_ORDER.get(item.kind, 9), item.sort_key())
    ):
        status = f"[{finding.status}]" if finding.status else ""
        print(f"{finding.kind.upper()} {status} {finding.scope}.{finding.variable}", file=stream)
        if finding.condition is not None:
            print(f"  condición: {finding.condition.render()}", file=stream)
        if finding.labels:
            print(f"  niveles: {', '.join(finding.labels)}", file=stream)
        for filename, line in finding.positions:
            print(f"  regla: {relative(filename)}:{line}", file=stream)
        if finding.detail:
            print(f"  detalle: {finding.detail}", file=stream)
        if finding.witness:
            print(
                f"  entrada: {json.dumps(finding.witness, ensure_ascii=False, sort_keys=True)}",
                file=stream,
            )
        if finding.runtime:
            runtime = finding.runtime
            if runtime.get("outcome") == "value":
                print(
                    "  runtime: valor "
                    + json.dumps(runtime.get("output"), ensure_ascii=False, sort_keys=True),
                    file=stream,
                )
            else:
                print(f"  runtime: {runtime.get('outcome')}", file=stream)
            for line in runtime.get("raw") or []:
                print(f"    {line}", file=stream)
        if finding.note:
            print(f"  nota: {finding.note}", file=stream)
        print("", file=stream)


def findings_to_json(findings: Sequence[Finding]) -> dict:
    return {
        "findings": [
            {
                "kind": finding.kind,
                "scope": finding.scope,
                "variable": finding.variable,
                "status": finding.status,
                "condition": finding.condition.render() if finding.condition else None,
                "labels": list(finding.labels),
                "positions": [
                    {"file": relative(name), "line": line} for name, line in finding.positions
                ],
                "witness": finding.witness,
                "runtime": finding.runtime,
                "detail": finding.detail,
                "note": finding.note,
            }
            for finding in findings
        ]
    }


BLOCKING_KINDS = {
    "compiler_conflict",
    "conflict",
    "gap",
    "undefined_variable",
    "unreachable",
    "dead_level",
    "invariant_violation",
}


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Verificación simbólica sobre el IR real de Catala 1.3.2: conflictos, huecos, "
            "reglas inalcanzables e invariantes."
        )
    )
    parser.add_argument("file", nargs="?", help="fichero .catala_en.md a analizar")
    parser.add_argument("--scope", help="scope a analizar (obligatorio)")
    parser.add_argument(
        "--variables", help="lista de variables separadas por comas; por defecto todas"
    )
    parser.add_argument(
        "--invariant",
        action="append",
        default=[],
        metavar="SCOPE:CONDICIÓN",
        help="invariante sobre las salidas, p. ej. --invariant 'S: total >= $0'",
    )
    parser.add_argument(
        "--max-replays", type=int, default=MAX_REPLAYS, help="ejecuciones del runtime por scope"
    )
    parser.add_argument("--json", action="store_true", help="informe JSON por stdout")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="trata los resultados desconocidos y las no reproducciones como fallo",
    )
    parser.add_argument("--catala", help="ruta al binario `catala` (por defecto, PATH)")
    parser.add_argument(
        "--include-dir",
        action="append",
        default=[],
        help="directorio de módulos Catala (repetible); por defecto, todos los de src/",
    )
    args = parser.parse_args(argv)

    if not args.file or not args.scope:
        parser.error("hacen falta FILE y --scope")
    path = Path(args.file)
    if not path.is_file():
        parser.error(f"no existe el fichero {args.file}")

    include_dirs = [Path(item) for item in args.include_dir] or default_include_dirs(REPO_ROOT)
    try:
        toolchain = CatalaToolchain(binary=args.catala, include_dirs=include_dirs)
        variables = (
            [item.strip() for item in args.variables.split(",")] if args.variables else None
        )
        findings = analyze_scope(
            toolchain, path, args.scope, variables, args.invariant, args.max_replays
        )
    except ToolError as exc:
        print(f"verify_symbolic: {exc}", file=sys.stderr)
        return EXIT_TOOL_ERROR

    if args.json:
        print(json.dumps(findings_to_json(findings), ensure_ascii=False, indent=2, sort_keys=True))
    else:
        render_human(findings)

    blocking = [finding for finding in findings if finding.kind in BLOCKING_KINDS]
    unresolved = [
        finding
        for finding in findings
        if finding.status in {"unknown", "mismatch", "symbolic"} or finding.kind == "unsupported"
    ]
    if blocking:
        return EXIT_FINDINGS
    if args.strict and unresolved:
        return EXIT_FINDINGS
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
