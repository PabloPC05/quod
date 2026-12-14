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
El árbol de `catala exceptions` **no** es una cadena de prioridades: es un **orden parcial**. La
regla ``r`` se aplica si su condición ``c_r`` se cumple, sin mirar la condición de sus ancestros
(comprobado con el runtime, §3 del documento), y una regla solo cede ante sus **descendientes**
(nunca ante sus hermanas ni ante nodos de otra rama). Con eso, para cada variable:

- **conflicto**: dos reglas aplicables que **no** son comparables (hermanas, nodos de ramas
  distintas a cualquier profundidad, o reglas del mismo nodo) hacen que el runtime levante
  ``conflict between multiple valid consequences``: ``c_r ∧ c_s`` satisfacible con
  ``r ≁ s``. Es la condición que el agrupado por profundidad **ocultaba** entre una regla de
  profundidad 2 de una rama y otra de profundidad 1 de otra.
- **hueco**: ninguna regla de ningún nodo se cumple: ``⋀_r ¬c_r``.
- **regla inalcanzable** (nunca puede ser la consecuencia elegida):
  ``c_r ∧ ⋀_{q descendiente de r} ¬c_q`` insatisfacible. Las hermanas *no* tapan: si
  chocan es conflicto, y por eso no se cuentan como tapadera sino como conflicto aparte.
- **nodo muerto**: todas las reglas de un mismo nodo del árbol tienen condición insatisfacible.
- **invariante**: una condición sobre las salidas (``--invariant``) se comprueba recorriendo los
  caminos simbólicos del árbol y ejecutando el runtime con un testigo de cada camino.

El decisor
----------
Se implementa un procedimiento de decisión **exacto para un fragmento declarado** de las
condiciones: combinaciones booleanas (``and``, ``or``, ``not``) de átomos de una sola variable
contra una constante o contra otra variable, sobre dominios `boolean`, entero, `money`
(céntimos), `decimal`, `date` (ordinal) y enumeraciones por nombre de constructor. Dentro del
fragmento entran también, traducidos sin aproximación:

- ``match x with | C1 → cond1 | C2 → cond2`` sobre una **enumeración cerrada** (con o sin rama
  ``_``): el compilador ya comprobó que el match es exhaustivo, así que la disyunción de
  ``x = Ci ∧ condi`` es exactamente la condición. Un ``match`` sobre `optional`
  (``Present content x``), con ligaduras o con cuerpos fuera del fragmento sigue fuera.
- **acceso a campos** de una estructura de una sola variable (``situation.special_category``),
  con el tipo del campo resuelto por `catala json-schema`; la entrada se construye anidando el
  testigo en el JSON.
- **aritmética con constantes y diferencias de dos variables** (``x - 1 >= 65``,
  ``x + $100 > y`` → ``x > y - $100``). Una **suma de dos variables** (``a + b <= $24,744.00``)
  o una relación de tres términos siguen fuera: exigirían un decisor lineal (LP) que este fichero
  no implementa.

Cualquier otra construcción (``exists … among``, ``number of``, ``Decimal.sum of``, tipos
`list`/`optional` con contenido, llamadas a funciones, `optional` en un `match`) se marca
`unknown` con su motivo: **no se inventa un resultado**. `unknown` nunca se cuenta como verde;
con ``--strict`` hace fallar la ejecución.

Garantías y límites (leer antes de confiar)
-------------------------------------------
- Un `conflict`/`gap` **reproducido** está ejecutado contra el runtime: es un hecho.
- Un `conflict`/`gap` **`hypothesis`** es un testigo simbólico que habla de variables internas
  **dependientes** (definidas por otras reglas del `scope`): el valor del testigo no es un JSON de
  entrada y el runtime no lo reprodujo. Se publica como hipótesis, **no** como conflicto real, y
  no bloquea salvo con ``--strict``.
- Un `unreachable`/`dead_level` es una **prueba dentro del fragmento**: si la condición es
  insatisfacible con el decisor exacto, ninguna entrada del fragmento alcanza la regla. Fuera
  del fragmento el resultado es `unknown`, no una prueba.
- Un **invariante** solo se declara violado cuando el runtime lo incumple con un testigo; el
  recorrido de caminos **no demuestra** que se cumpla siempre. El piloto no promete demostrar
  invariantes: informa de «sin violación en los caminos cubiertos».
- Los **errores** de `catala typecheck`, el **árbol ausente** y las **condiciones desconocidas**
  son hallazgos visibles (`compiler_error`, `unsupported`), no silencios.
- No hay SMT en Catala 1.3.2 (ni `z3`, ni `cvc5`, ni plugin de prueba en el cierre del
  `devShell`); el decisor de este fichero es la alternativa que sí se puede ejecutar aquí.
- La cobertura **no es exhaustiva**: el piloto analiza las variables de los `scope` que se le
  piden, no demuestra nada sobre el repositorio entero ni sustituye a `tests/fuzzing/`.

Uso
---
    LD_LIBRARY_PATH= nix develop --command python3 scripts/verify_symbolic.py \\
        --scope MadridGrossTax src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md

    LD_LIBRARY_PATH= nix develop --command python3 -m unittest discover -s tests/symbolic \\
        -p 'test_*.py'

Códigos de salida: 0 sin hallazgos, 1 con hallazgos (o con `unknown`/`hypothesis` si se pasa
`--strict`), 2 error de herramienta o de uso.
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
MAX_RULES_PER_VARIABLE = 64
CATALA_TIMEOUT = 300

EXIT_OK = 0
EXIT_FINDINGS = 1
EXIT_TOOL_ERROR = 2


# Valor simbólico para una variable de enumeración cuyo constructor no fija la condición. No
# puede coincidir con ningún nombre real: el separador nulo no aparece en un identificador Catala.
OTHER_VALUE = "\x00other"


class ToolError(RuntimeError):
    """El toolchain de Catala no está disponible o contestó algo inesperado."""


def _first_lines(text: str, count: int) -> str:
    """Primeras líneas no vacías de una salida del compilador, en una sola línea."""
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    return " / ".join(lines[:count])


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
        self._exceptions_error: dict[tuple[str, str, str], str] = {}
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
            self._exceptions_error[key] = _first_lines(result.stderr or "", 4)
        return self._exceptions[key]

    def exceptions_error(self, path: Path, scope: str, variable: str) -> str:
        """Texto literal del compilador cuando no hubo árbol de prioridades.

        Un árbol ausente es información, no un silencio: para una entrada significa «no tiene
        definición», y para cualquier otra variable es un límite que el informe debe mostrar.
        """
        self.exceptions(path, scope, variable)
        return self._exceptions_error.get((str(path), scope, variable), "")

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


def join_wrapped_bindings(text: str) -> str:
    """Une los `let get`/`let set` cuyo tipo `dcalc` parte en varias líneas.

    `catala dcalc` ajusta el volcado a un ancho fijo y parte la ligadura en dos sitios: con un
    nombre largo deja el tipo en la línea siguiente (`let get nombre_largo :` / `bool =`), y con un
    tipo corto deja el `=` en la siguiente (`let get nombre_largo : bool` / `=`). Al leer línea a
    línea esas entradas se perdían, así que el piloto no sabía ni que existían ni su tipo, y una
    condición que las usara salía como «condición no booleana».
    """
    joined: list[str] = []
    pending: str | None = None
    for line in text.splitlines():
        if pending is not None:
            pending = f"{pending} {line.strip()}"
            if "=" in pending:
                joined.append(pending)
                pending = None
            continue
        if re.match(r"^  let (?:get|set) [A-Za-z_]\w* :", line) and "=" not in line:
            pending = line.rstrip()
            continue
        joined.append(line)
    if pending is not None:
        joined.append(pending)
    return "\n".join(joined)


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
    for line in join_wrapped_bindings(dcalc_text).splitlines():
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
    """Átomo de una condición: `var op rhs`, o `var` a secas, que es `var = true`.

    `shift` solo se usa en las comparaciones entre dos variables: se lee
    ``var op rhs + shift`` (es la forma normal de ``x - y + k op 0``), que es lo que el decisor
    sabe decidir sin aproximar.
    """

    var: str
    op: str
    rhs: Const | VarRef | None
    shift: int | Fraction = 0

    def render(self) -> str:
        if self.op == "bool":
            return self.var
        if self.op == "not_bool":
            return f"not ({self.var})"
        right = self.rhs.render() if isinstance(self.rhs, Const) else self.rhs.name  # type: ignore[union-attr]
        if self.shift:
            sign = "+" if self.shift > 0 else "-"
            right = f"({right} {sign} {abs(self.shift)})"
        return f"{self.var} {self.op} {right}"


@dataclass
class Term:
    """Forma lineal de un término: ``Σ coef·variable + constante``.

    Solo se construye para los términos que el tokenizador entiende; los coeficientes admitidos
    son ±1. Cualquier otra cosa termina en `unknown` antes de llegar al decisor.
    """

    constant: Const | None = None
    terms: dict[str, int] = field(default_factory=dict)

    def plain_variable(self) -> str | None:
        if self.constant is not None or len(self.terms) != 1:
            return None
        (name, coefficient), = self.terms.items()
        return name if coefficient == 1 else None

    def is_constant(self) -> bool:
        return not self.terms and self.constant is not None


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
  | (?P<arrow>→)
  | (?P<pipe>\|)
  | (?P<notop>!)
  | (?P<punct>[()])
  | (?P<plus>\+)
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

_FLIPPED_OPERATOR = {"=": "=", "!=": "!=", "<": ">", "<=": ">=", ">": "<", ">=": "<="}

# Tipos con orden y aritmética exacta en el decisor; `bool` y las enumeraciones solo admiten
# igualdad y desigualdad, así que no se combinan linealmente.
_NUMERIC_KINDS = frozenset({"int", "money", "decimal", "date"})


def flip_operator(op: str) -> str:
    """Operador equivalente al multiplicar por -1 los dos lados de la comparación."""
    return _FLIPPED_OPERATOR.get(op, op)


def _normalize_shift(value: object) -> int | Fraction:
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, Fraction) and value.denominator == 1:
        return int(value)
    return value  # type: ignore[return-value]


def _negated_constant(constant: Const | None) -> Const | None:
    if constant is None:
        return None
    if constant.kind not in _NUMERIC_KINDS:
        return None  # `-true` o `-Constructor` no existen: fuera del fragmento
    return Const(constant.kind, -constant.value)  # type: ignore[operator]


def combine_terms(left: Term, right: Term, sign: int) -> Term | None:
    """Suma (o resta con ``sign = -1``) dos formas lineales; `None` si los tipos no casan."""
    constant = left.constant
    other = right.constant
    if other is not None:
        if other.kind not in _NUMERIC_KINDS:
            return None
        if sign < 0:
            other = Const(other.kind, -other.value)  # type: ignore[operator]
        if constant is None:
            constant = other
        elif constant.kind not in _NUMERIC_KINDS or constant.kind != other.kind:
            return None
        else:
            constant = Const(constant.kind, constant.value + other.value)  # type: ignore[operator]
    terms = dict(left.terms)
    for name, coefficient in right.terms.items():
        updated = terms.get(name, 0) + sign * coefficient
        if updated:
            terms[name] = updated
        else:
            terms.pop(name, None)
    return Term(constant=constant, terms=terms)


def negate_term(term: Term) -> Term | None:
    """Cambia de signo una forma lineal; `None` si no es numérica (un booleano, p. ej.)."""
    constant = _negated_constant(term.constant)
    if term.constant is not None and constant is None:
        return None
    return Term(
        constant=constant,
        terms={name: -coefficient for name, coefficient in term.terms.items()},
    )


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
            if cond.kind == "unknown":
                # El motivo concreto (un `match` con ligadura, p. ej.) es más útil que «sobran
                # tokens»: se conserva.
                return cond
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
        token = self.peek()
        if token and token.kind == "ident" and token.text == "match":
            return self.parse_match()
        if self.accept_punct("("):
            inner = self.parse_or()
            if not self.accept_punct(")"):
                return _unknown("paréntesis sin cerrar")
            return inner
        return self.parse_comparison()

    def parse_match(self) -> Cond:
        """`match x with | C1 → cond1 | C2 → cond2` sobre una **enumeración cerrada**.

        El compilador ya comprobó que el match es exhaustivo, así que la disyunción
        ``⋁ (x = Ci ∧ condi)`` es exactamente la condición, sin necesidad de conocer la lista de
        constructores. La rama ``_`` se traduce a ``x ≠ Ci ∧ cond_default``, que también es exacta
        por la misma razón. Un `match` con ligadura (`Present content x`) sobre `optional` queda
        fuera del fragmento: se marca `unknown` en vez de adivinar su semántica.
        """
        self.take()  # `match`
        subject = self.parse_term()
        if isinstance(subject, Cond) or subject.plain_variable() is None:
            return _unknown("match sobre algo que no es una variable")
        name = subject.plain_variable()
        assert name is not None
        if not self.accept_word("with"):
            return _unknown("match sin `with`")
        branches: list[tuple[object | None, Cond]] = []
        seen: set[str] = set()
        while self.accept_kind("pipe"):
            pattern = self.peek()
            if pattern is None:
                return _unknown("rama de match incompleta")
            self.take()
            if pattern.kind == "ident" and pattern.text == "_":
                branches.append((None, C_TRUE))
            elif pattern.kind == "ident" and pattern.text in {"Absent", "Present"}:
                # `match` sobre `optional`: sus constructores no son de una enumeración cerrada y
                # la rama `Present x → …` liga una variable. Fuera del fragmento, y se dice.
                return _unknown("match sobre optional (Absent/Present): fuera del fragmento")
            elif pattern.kind == "ident" and pattern.text in CATALA_LITERALS:
                branches.append((Const("bool", CATALA_LITERALS[pattern.text]), C_TRUE))
            elif pattern.kind == "ident" and pattern.text not in self.variables:
                branches.append((Const("named", pattern.text), C_TRUE))
            else:
                return _unknown(f"patrón de match no soportado: {pattern.text}")
            following = self.peek()
            if following is not None and following.kind == "ident":
                # `| Present amount → …`: el patrón liga una variable (o es `content`).
                return _unknown("match con ligadura de variable: fuera del fragmento")
            if not self.accept_kind("arrow"):
                return _unknown("rama de match sin «→»")
            body = self.parse_or()
            branches[-1] = (branches[-1][0], body)
        if not branches:
            return _unknown("match sin ramas")

        result = C_FALSE
        listed: list[object] = []
        wildcard: Cond | None = None
        for pattern_value, body in branches:
            if pattern_value is None:
                wildcard = body
                continue
            key = pattern_value.render()  # type: ignore[union-attr]
            if key in seen:
                return _unknown(f"constructor repetido en el match: {key}")
            seen.add(key)
            listed.append(pattern_value)
            atom = Cond("atom", atom=Atom(name, "=", pattern_value))  # type: ignore[arg-type]
            result = cond_or(result, cond_and(atom, body))
        if wildcard is not None:
            guards = cond_all(
                cond_not(Cond("atom", atom=Atom(name, "=", value)))  # type: ignore[arg-type]
                for value in listed
            )
            result = cond_or(result, cond_and(guards, wildcard))
        return result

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
        if isinstance(left, Term):
            plain = left.plain_variable()
            if plain is not None:
                self.index = start + 1
                return Cond("atom", atom=Atom(plain, "bool", None))
            if left.is_constant():
                constant = left.constant
                assert constant is not None
                if constant.kind == "bool":
                    return C_TRUE if constant.value else C_FALSE
        return _unknown(f"condición no booleana: {self.render_term(left)}")

    def parse_term(self) -> Term | Cond:
        """Término como forma lineal. Lo que no es lineal con coeficientes ±1 sale `unknown`."""
        term = self.parse_atom_term()
        while True:
            token = self.peek()
            if token is None or token.kind not in {"plus", "minus"}:
                return term
            self.take()
            right = self.parse_atom_term()
            if isinstance(term, Cond):
                return term
            if isinstance(right, Cond):
                return right
            combined = combine_terms(term, right, 1 if token.kind == "plus" else -1)
            if combined is None:
                return _unknown("aritmética entre constantes de tipos distintos")
            term = combined

    def parse_atom_term(self) -> Term | Cond:
        token = self.peek()
        if token is None:
            raise CondError("condición vacía")
        if token.kind == "minus":
            self.take()
            inner = self.parse_atom_term()
            if isinstance(inner, Cond):
                return inner
            negated = negate_term(inner)
            if negated is None:
                return _unknown("signo negativo sobre un valor que no es numérico")
            return negated
        if token.kind == "date":
            self.take()
            return Term(
                constant=Const("date", _datetime.date.fromisoformat(token.text.strip("|")).toordinal())
            )
        if token.kind == "money":
            self.take()
            return Term(constant=Const("money", parse_money_literal(token.text)))
        if token.kind == "decimal":
            self.take()
            text = token.text.rstrip("%")
            value = Fraction(text)
            return Term(
                constant=Const("decimal", value / 100 if token.text.endswith("%") else value)
            )
        if token.kind == "percent":
            self.take()
            return Term(constant=Const("decimal", Fraction(int(token.text.rstrip("%")), 100)))
        if token.kind == "integer":
            self.take()
            return Term(constant=Const("int", int(token.text)))
        if token.kind == "ident":
            self.take()
            if token.text in CATALA_LITERALS:
                return Term(constant=Const("bool", CATALA_LITERALS[token.text]))
            if token.text in self.variables:
                return Term(terms={token.text: 1})
            return Term(constant=Const("named", token.text))
        self.take()
        return _unknown(f"término no soportado: {token.text}")

    @staticmethod
    def render_term(term: object) -> str:
        if isinstance(term, Cond):
            return term.render()
        if isinstance(term, Term):
            if term.constant is not None:
                return term.constant.render()
            return " + ".join(name for name in term.terms)
        return "<expr>"

    def make_atom(self, left: object, op: str, right: object) -> Cond:
        """Normaliza `left op right` a un átomo de una o dos variables, o `unknown`."""
        if not isinstance(left, Term) or not isinstance(right, Term):
            return _unknown("comparación con una expresión fuera del fragmento")
        # Sin aritmética: variable contra constante, variable contra variable o constantes.
        left_name = left.plain_variable()
        right_name = right.plain_variable()
        if left_name is not None and right.is_constant() and right.constant is not None:
            return Cond("atom", atom=Atom(left_name, op, right.constant))
        if left_name is not None and right_name is not None:
            return Cond("atom", atom=Atom(left_name, op, VarRef(right_name)))
        if left.is_constant() and right_name is not None and left.constant is not None:
            return Cond("atom", atom=Atom(right_name, flip_operator(op), left.constant))
        if left.is_constant() and right.is_constant():
            try:
                folded = compare_consts(left.constant, op, right.constant)  # type: ignore[arg-type]
            except (CondError, TypeError):
                # Constantes de tipos distintos (un campo de estructura frente a una fecha, p. ej.).
                return _unknown(f"comparación entre constantes de tipos distintos: {op}")
            return C_TRUE if folded else C_FALSE
        # Aritmética: forma lineal `Σ coef·variable + k op 0`.
        difference = combine_terms(left, right, -1)
        if difference is None:
            return _unknown("comparación aritmética entre constantes de tipos distintos")
        constant = difference.constant
        offset = constant.value if constant is not None else 0
        kind = constant.kind if constant is not None else "int"
        if not difference.terms:
            try:
                return C_TRUE if compare_consts(Const(kind, offset), op, Const(kind, 0)) else C_FALSE
            except (CondError, TypeError):
                return _unknown(f"comparación no plegable: {op}")
        if len(difference.terms) == 1:
            (name, coefficient), = difference.terms.items()
            if coefficient not in {1, -1}:
                return _unknown("coeficiente distinto de ±1 en una comparación")
            # `x + k op 0` → `x op -k`;  `-x + k op 0` → `x flip(op) k`.
            if coefficient == 1:
                return Cond("atom", atom=Atom(name, op, Const(kind, -offset)))  # type: ignore[operator]
            return Cond("atom", atom=Atom(name, flip_operator(op), Const(kind, offset)))
        if len(difference.terms) == 2:
            (first, first_coefficient), (second, second_coefficient) = difference.terms.items()
            if {first_coefficient, second_coefficient} != {1, -1}:
                return _unknown("suma de dos variables: fuera del fragmento")
            positive = first if first_coefficient == 1 else second
            negative = second if first_coefficient == 1 else first
            # `p - n + k op 0` → `p op n - k`.
            return Cond(
                "atom",
                atom=Atom(positive, op, VarRef(negative), shift=_normalize_shift(-offset)),  # type: ignore[operator]
            )
        return _unknown("relación de más de dos variables: fuera del fragmento")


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


def unknown_conditions(cond: Cond) -> list[str]:
    """Motivos de las condiciones `unknown` **anidadas** en una fórmula.

    Una condición como `a && (cota fuera del fragmento)` tiene la raíz `and`, así que mirar solo el
    nodo de arriba daba por traducida una regla que no lo estaba y el límite se perdía en silencio.
    """
    reasons: list[str] = []
    if cond.kind == "unknown":
        reasons.append(cond.note)
    for child in (cond.left, cond.right):
        if child is not None:
            reasons.extend(unknown_conditions(child))
    return reasons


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
                # Un intervalo de un solo punto con un extremo **estricto** está vacío: `x > 0.15
                # and x <= 0.15` no tiene solución.
                if self.lo_strict or self.hi_strict:
                    return False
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
        """Punto concreto del conjunto factible, respetando los extremos **estrictos**.

        En un dominio denso (`decimal`) el punto medio del intervalo siempre vale; devolver el
        extremo sin mirar si era estricto fabricaba un testigo que no cumplía sus propios átomos.
        """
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
        if not self.domain.discrete:
            if self.lo is not None and self.hi is not None:
                candidate = self.lo if self.lo == self.hi else (self.lo + self.hi) / 2  # type: ignore[operator]
            elif self.lo is not None:
                candidate = self.lo + 1  # type: ignore[operator]
            elif self.hi is not None:
                candidate = self.hi - 1  # type: ignore[operator]
            else:
                candidate = Fraction(0)
            guard = 0
            while candidate in self.excluded and guard < 1024:
                # Se aleja del punto excluido hacia dentro del intervalo (dominio denso).
                if self.hi is not None and candidate < self.hi:  # type: ignore[operator]
                    candidate = (candidate + self.hi) / 2  # type: ignore[operator]
                elif self.lo is not None and candidate > self.lo:  # type: ignore[operator]
                    candidate = (candidate + self.lo) / 2  # type: ignore[operator]
                else:
                    candidate = candidate + 1
                guard += 1
            return candidate
        candidate = self.lo if self.lo is not None else (self.hi if self.hi is not None else 0)
        if self.lo is not None and self.lo_strict:
            candidate = self.lo + 1  # type: ignore[operator]
        elif self.lo is None and self.hi is not None and self.hi_strict:
            candidate = self.hi - 1  # type: ignore[operator]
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
    return Atom(atom.var, flipped, atom.rhs, atom.shift) if flipped else None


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
            # Una comparación entre variables no fija ninguna de las dos: se les da su dominio
            # (sin restricciones) para que la búsqueda de testigo tenga sobre qué enumerar.
            states.setdefault(atom.var, VarState(domain))
            other_domain = domains.get(atom.rhs.name)
            if other_domain is not None and other_domain.kind != "complex":
                states.setdefault(atom.rhs.name, VarState(other_domain))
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
            if value.denominator != 1:
                # `x > -1.5` sobre un entero no se puede evaluar truncando: -1 lo cumple. Truncar
                # producía `unsat` y con él una prueba falsa de inalcanzabilidad.
                unknown_atoms[atom.var] = f"{atom.render()} (literal fraccionario en dominio discreto)"
                continue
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
    # El conjunto no era vacío por cotas, pero el representante no satisface los átomos: no hay
    # testigo verificado, así que **no** se publica `unsat` (sería una prueba falsa).
    return ClauseResult(
        "unknown", note="el representante no satisface los átomos (límite del decisor)"
    )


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
    shifts = {atom.shift for atom in atoms if isinstance(atom.rhs, VarRef) and atom.shift}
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
        for shift in shifts:
            values.extend([value + shift for value in list(values)[:4]])  # type: ignore[operator]
            values.extend([value - shift for value in list(values)[:4]])  # type: ignore[operator]
        candidates[name] = list(dict.fromkeys(values))[:8]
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
            if atom.shift:
                if not isinstance(right, (int, Fraction)):
                    return False
                right = right + atom.shift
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
    """Una regla del árbol, con su posición en el **orden parcial** que publica el compilador.

    `path` son los identificadores de nodo desde la raíz hasta el nodo de la regla. Dos reglas
    son comparables solo si una es prefijo estricto de la otra (ancestro/descendiente); las
    hermanas y las que están en ramas distintas **no** lo son, y por eso no se ordenan: chocan.
    """

    variable: str
    label: str
    level: int
    condition_text: str | None
    condition: Cond
    filename: str = ""
    start_line: int = 0
    end_line: int = 0
    node: int = 0
    path: tuple[int, ...] = ()

    def position(self) -> tuple[str, int]:
        return (self.filename, self.start_line)


@dataclass
class Level:
    """Grupo de nodos a la misma **profundidad**.

    Se conserva porque es la forma natural de leer el árbol, pero la profundidad **no** es la
    prioridad: dentro del nivel las reglas son incomparables entre sí, y una regla de un nivel
    profundo no tapa a las de otro nivel si están en ramas distintas.
    """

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
    spans: tuple[tuple[str, int, int], ...] = ()
    witness: dict | None = None
    runtime: dict | None = None
    detail: str = ""

    def sort_key(self) -> tuple:
        return (self.scope, self.variable, self.kind, self.status)


class UnsupportedTree(Exception):
    """Árbol de excepciones cuya forma el piloto no entiende: se informa `unknown`."""


def rule_is_ancestor(first: Rule, second: Rule) -> bool:
    """`first` es un ancestro estricto de `second` (su regla tapa la de `first`)."""
    return len(first.path) < len(second.path) and second.path[: len(first.path)] == first.path


def rules_incomparable(first: Rule, second: Rule) -> bool:
    """Ni ancestros ni descendientes: si las dos se aplican, el runtime levanta conflicto.

    Incluye las reglas del **mismo nodo** (misma etiqueta, misma prioridad: dos consecuencias
    válidas a la vez son un conflicto, no un orden).
    """
    return not rule_is_ancestor(first, second) and not rule_is_ancestor(second, first)


def rule_blockers(rule: Rule, rules: Sequence[Rule]) -> list[Rule]:
    """Reglas que **tapan** a `rule`: solo sus descendientes.

    Una regla incomparable no la tapa: **choca** con ella, y eso se informa como `conflict`. Las
    ancestras tampoco: si `rule` se aplica, la cadena hasta ella devuelve su valor. Mezclar
    «tapar» con «chocar» es justo lo que hacía el agrupado por profundidad: llamaba inalcanzable
    a una regla viva de otra rama y escondía el conflicto entre las dos.
    """
    return [other for other in rules if other is not rule and rule_is_ancestor(rule, other)]


def effective_condition(rule: Rule, rules: Sequence[Rule]) -> Cond:
    """Condición **efectiva** de una regla: la suya y que no aplique ningún descendiente.

    Una regla sombreada por un descendiente no es la consecuencia que el runtime elige, así que
    tampoco puede ser una de las dos que protagonizan un `conflict`. Atribuir el choque a la regla
    tapada nombra una regla que nunca se selecciona y duplica el hallazgo que sí produce el
    descendiente contra la hermana. Los ancestros no entran: si la regla se aplica, la cadena
    hasta ella devuelve su valor.
    """
    blockers = rule_blockers(rule, rules)
    if not blockers:
        return rule.condition
    return cond_and(rule.condition, cond_all(cond_not(other.condition) for other in blockers))


def extend_rule_spans(rules: Sequence[Rule]) -> None:
    """Extiende el tramo de cada regla hasta donde empieza la siguiente regla del fichero.

    `catala exceptions` publica la posición de la cláusula `definition`, pero el error del
    runtime señala la **consecuencia** (`… consequence equals $3,000.00`), que puede caer una o
    dos líneas más abajo. Comparar con el tramo de la cláusula daba `mismatch` en conflictos
    verdaderos; el bloque de texto de la regla los contiene a todos.
    """
    by_file: dict[str, list[Rule]] = {}
    for rule in rules:
        if rule.filename and rule.start_line:
            by_file.setdefault(rule.filename, []).append(rule)
    for filename, group in by_file.items():
        group.sort(key=lambda item: item.start_line)
        try:
            lines = Path(filename).read_text(encoding="utf-8").splitlines()
        except OSError:
            lines = []
        for index, rule in enumerate(group):
            next_start = group[index + 1].start_line if index + 1 < len(group) else None
            if next_start is not None:
                rule.end_line = max(rule.end_line, next_start - 1)
                continue
            # Última regla del árbol: el bloque termina donde empieza la siguiente regla del
            # fichero (`label`), otro `scope` o el cierre del bloque de código.
            end = rule.end_line
            for number in range(rule.start_line + 1, len(lines) + 1):
                stripped = lines[number - 1].strip()
                if stripped.startswith(("label ", "scope ", "```")):
                    break
                if stripped:
                    end = number
            rule.end_line = max(rule.end_line, end)


def flatten_levels(trees: Sequence[dict], variable: str) -> list[Level]:
    """Aplana el árbol de `catala exceptions` conservando la estructura de nodos.

    Hechos del compilador 1.3.2 comprobados ejecutándolo (documento §3):

    1. Una regla se aplica por su **propia** condición: la condición del padre no hace falta
       (`base` con `age >= 100`, excepción con `age < 18` y `age = 10` devuelve la excepción).
    2. Una regla solo cede ante sus **descendientes**. Con el padre y el descendiente ciertos
       gana el descendiente, sin conflicto; con el descendiente y la hermana de su padre (u otra
       regla de otra rama) ciertos, el runtime levanta
       `conflict between multiple valid consequences` (código 123), aunque estén a distinta
       profundidad.
    3. Los **hermanos** comparten prioridad, sea cual sea su `label`: dos hermanas con las dos
       condiciones ciertas conflictúan.

    Por eso el resultado es un orden parcial (`path`), no una cadena: agrupar por profundidad
    escondía el conflicto entre ramas de profundidad distinta y llamaba muerto a un nivel que sí
    se aplica. Varias raíces no son un caso raro: son raíces **incomparables** entre sí (con dos
    raíces ciertas el runtime conflictúa y con una sola devuelve su valor; comprobado).
    """
    levels: dict[int, Level] = {}
    counter = itertools.count()

    def walk(node: object, depth: int, prefix: tuple[int, ...]) -> None:
        if not isinstance(node, dict):
            raise UnsupportedTree("nodo del árbol de excepciones con forma inesperada")
        node_id = next(counter)
        path = (*prefix, node_id)
        label = node.get("label") or ""
        level = levels.setdefault(depth, Level(index=depth))
        level.labels = (*level.labels, label)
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
                    node=node_id,
                    path=path,
                )
            )
        children = node.get("exceptions") or []
        if not isinstance(children, list):
            raise UnsupportedTree("las excepciones de un nodo no son una lista")
        for child in children:
            walk(child, depth + 1, path)

    for root in trees:
        walk(root, 0, ())
    return [levels[depth] for depth in sorted(levels)]


def attach_conditions(
    levels: Sequence[Level],
    variables: Iterable[str],
    details: list[tuple[Rule, str]] | None = None,
) -> int:
    """Traduce cada `condition_text` a `Cond`. Devuelve cuántas quedaron fuera del fragmento.

    Con `details` se recogen la regla y el motivo de cada una, para que el informe diga **qué**
    condición no se pudo traducir y por qué, en vez de solo cuántas.
    """
    outside = 0
    known = set(variables)
    for level in levels:
        for rule in level.rules:
            rule.condition = parse_condition(rule.condition_text, known)
            reasons = unknown_conditions(rule.condition)
            if reasons:
                outside += 1
                if details is not None:
                    details.append((rule, "; ".join(dict.fromkeys(reasons))))
    return outside


def _blockers_detail(blockers: Sequence[Rule]) -> str:
    if not blockers:
        return "condición insatisfacible en el fragmento decidible"
    shown = [
        f"{other.label} ({relative(other.filename)}:{other.start_line})" for other in blockers[:6]
    ]
    extra = len(blockers) - len(shown)
    suffix = f" y {extra} más" if extra > 0 else ""
    return "tapada por su descendencia: " + ", ".join(shown) + suffix


def analyze_levels(
    scope: str, variable: str, levels: Sequence[Level], domains: dict[str, Domain]
) -> list[Finding]:
    """Conflictos, huecos, reglas inalcanzables y nodos muertos de una variable.

    Todo se decide sobre el orden parcial de `flatten_levels`: un conflicto es un par de reglas
    **incomparables** que pueden aplicarse a la vez (no hace falta ningún «nivel superior» que no
    aplique, porque los ancestros nunca tapan), y una regla es inalcanzable cuando su condición no
    puede cumplirse sin que lo haga también la de algún descendiente suyo, que es lo único que la
    tapa. Un solape permanente con una hermana **no** se cuenta como inalcanzabilidad: se informa
    como conflicto, que es lo que el runtime levanta.
    """
    findings: list[Finding] = []
    rules = [rule for level in levels for rule in level.rules]
    if len(rules) > MAX_RULES_PER_VARIABLE:
        return [
            Finding(
                kind="unsupported",
                scope=scope,
                variable=variable,
                condition=None,
                status="unknown",
                note=(
                    f"{len(rules)} reglas en el árbol: por encima del tope del piloto "
                    f"({MAX_RULES_PER_VARIABLE}); el par a par no se analiza"
                ),
            )
        ]

    gap_condition = cond_all(cond_not(rule.condition) for rule in rules)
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
                labels=tuple(label for level in levels for label in level.labels),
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

    for first, second in itertools.combinations(rules, 2):
        if not rules_incomparable(first, second):
            continue
        # Condición efectiva de cada regla: la suya y la ausencia de sus descendientes. Con la
        # conjunción cruda, un par cuya primera regla está tapada por un descendiente se informaba
        # como conflicto de una regla que el runtime no elige (y el mismo choque salía otra vez,
        # bien atribuido, contra el descendiente).
        conflict = cond_and(
            effective_condition(first, rules), effective_condition(second, rules)
        )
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
                    positions=(first.position(), second.position()),
                    spans=(
                        (first.filename, first.start_line, first.end_line),
                        (second.filename, second.start_line, second.end_line),
                    ),
                    detail=(
                        f"{first.condition_text or 'true'}  vs  {second.condition_text or 'true'}"
                        " (condición efectiva: se descuenta lo que tapa cada descendiente)"
                    ),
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
                    positions=(first.position(), second.position()),
                    spans=(
                        (first.filename, first.start_line, first.end_line),
                        (second.filename, second.start_line, second.end_line),
                    ),
                )
            )

    for rule in rules:
        blockers = rule_blockers(rule, rules)
        reachable = cond_and(
            rule.condition, cond_all(cond_not(other.condition) for other in blockers)
        )
        resolved_rule = solve(reachable, domains)
        if resolved_rule.status != "unsat":
            continue
        findings.append(
            Finding(
                kind="unreachable",
                scope=scope,
                variable=variable,
                condition=reachable,
                status="unsat",
                labels=(rule.label,),
                positions=(rule.position(),),
                detail=_blockers_detail(blockers)
                if rule.condition.kind != "false"
                else "condición insatisfacible en el fragmento decidible",
            )
        )

    nodes: dict[int, list[Rule]] = {}
    for rule in rules:
        nodes.setdefault(rule.node, []).append(rule)
    for node_id in sorted(nodes):
        node_rules = nodes[node_id]
        fires = cond_any(rule.condition for rule in node_rules)
        if solve(fires, domains).status != "unsat":
            continue
        findings.append(
            Finding(
                kind="dead_level",
                scope=scope,
                variable=variable,
                condition=fires,
                status="unsat",
                labels=(node_rules[0].label,),
                positions=tuple(rule.position() for rule in node_rules),
                detail="ninguna regla del nodo puede aplicarse nunca",
            )
        )
    return findings
# --------------------------------------------------------------------------------------------
# 6. Testigos: de la asignación simbólica al JSON del runtime
# --------------------------------------------------------------------------------------------


_UNSUPPORTED = object()

# Tipos primitivos de Catala tal y como los publica `catala json-schema` en `definitions`.
_PRIMITIVE_TYPE_KINDS = {
    "integer": "integer",
    "money": "money",
    "decimal": "decimal",
    "date": "date",
}


def root_variable(name: str) -> str:
    """`situation.special_category` → `situation`: la entrada de la que cuelga el campo."""
    return name.split(".", 1)[0]


def _nest_assignment(assignment: dict[str, object]) -> dict[str, object]:
    """`{"situation.x": 1}` → `{"situation": {"x": 1}}`, para anidar el testigo en el JSON."""
    nested: dict[str, object] = {}
    for path, value in assignment.items():
        cursor = nested
        parts = path.split(".")
        for part in parts[:-1]:
            child = cursor.get(part)
            if not isinstance(child, dict):
                child = {}
                cursor[part] = child
            cursor = child
        cursor[parts[-1]] = value
    return nested


class InputBuilder:
    """Fabrica el JSON de entrada de un scope a partir de `catala json-schema`.

    También resuelve, con el mismo esquema, el **tipo de cada campo** de una estructura: es la
    única fuente que publica los campos de los tipos importados (`LargeFamilySituation`), que
    `catala dcalc` no imprime.
    """

    def __init__(self, schema: list | None) -> None:
        self.input_schema = schema[0] if schema else None
        self.output_schema = schema[1] if schema and len(schema) > 1 else None

    def available(self) -> bool:
        return bool(self.input_schema)

    def definitions(self) -> dict:
        definitions: dict = {}
        if self.input_schema:
            definitions.update(self.input_schema.get("definitions") or {})
        if self.output_schema:
            definitions.update(self.output_schema.get("definitions") or {})
        return definitions

    def enum_members(self) -> dict[str, frozenset[str]]:
        """Constructores de cada enumeración que publica `catala json-schema`.

        Las claves son los nombres de tipo tal y como los publica el esquema; pueden venir
        cualificados (`Fiscal_types.FilingMode`). Eso es lo que permite cerrar el dominio de una
        variable de enumeración en lugar de tratarla como abierta.
        """
        members: dict[str, frozenset[str]] = {}
        for name, schema in self.definitions().items():
            values = schema.get("enum") if isinstance(schema, dict) else None
            if isinstance(values, list) and all(isinstance(item, str) for item in values):
                members[name] = frozenset(values)
        return members

    def enum_members_for(self, typ: str) -> frozenset[str] | None:
        """Constructores de una enumeración por su tipo de `dcalc`, cualificado o no.

        `dcalc` imprime `Fiscal_types.FilingMode` y el esquema lo publica con la misma clave; en
        otros módulos la clave va sin el prefijo. Se prueban las dos formas, nunca se adivina.
        """
        text = typ.strip().translate(_TYPE_DECORATION).strip()
        members = self.enum_members()
        return members.get(text) or members.get(self.type_name(text))

    # -- tipos de los campos de una estructura ------------------------------------------------

    def type_name(self, typ: str) -> str:
        """`Fiscal_types.Level` → `Level`: el nombre con el que el esquema publica el tipo."""
        text = typ.strip().translate(_TYPE_DECORATION).strip()
        for prefix in ("list of ", "optional of "):
            if text.startswith(prefix):
                text = text[len(prefix) :]
        return text.split(".")[-1]

    def struct_fields(self, typ: str) -> dict[str, dict] | None:
        """Campos declarados de una estructura, o `None` si el esquema no la publica como tal."""
        definition = self.definitions().get(self.type_name(typ)) or {}
        properties = definition.get("properties")
        if definition.get("type") == "object" and isinstance(properties, dict):
            return properties
        return None

    def domain_of_schema(self, schema: object) -> Domain | None:
        """Dominio de un esquema JSON, o `None` si el piloto no sabe decidir ese tipo."""
        if not isinstance(schema, dict):
            return None
        reference = schema.get("$ref")
        if isinstance(reference, str) and reference.startswith("#/definitions/"):
            return self.domain_of_type(reference[len("#/definitions/") :])
        values = schema.get("enum")
        if isinstance(values, list) and values and all(isinstance(item, str) for item in values):
            return Domain("named", detail="enum", members=frozenset(values))
        kind = schema.get("type")
        if kind == "boolean":
            return Domain("bool", detail="bool")
        if kind in {"object", "array"}:
            return Domain("complex", detail=kind)
        options = schema.get("oneOf")
        if isinstance(options, list) and options:
            return self._domain_of_options(options)
        return None

    def domain_of_type(self, typ: str) -> Domain | None:
        """Dominio de un tipo por su nombre (`money`, `integer`, `Level`, `Situation`)."""
        raw = typ.strip().translate(_TYPE_DECORATION).strip()
        name = self.type_name(raw)
        if name in _PRIMITIVE_TYPE_KINDS:
            kind = _PRIMITIVE_TYPE_KINDS[name]
            return Domain("numeric", kind != "decimal", kind)
        definitions = self.definitions()
        definition = definitions.get(raw) or definitions.get(name)
        if not isinstance(definition, dict):
            return None
        values = definition.get("enum")
        if isinstance(values, list) and values and all(isinstance(item, str) for item in values):
            return Domain("named", detail=name, members=frozenset(values))
        if definition.get("type") in {"object", "array"}:
            return Domain("complex", detail=name)
        return self.domain_of_schema(definition)

    @staticmethod
    def _domain_of_options(options: Sequence[object]) -> Domain | None:
        kinds = {option.get("type") for option in options if isinstance(option, dict)}
        if "integer" in kinds:
            return Domain("numeric", True, "integer")
        if "number" in kinds:
            return Domain("numeric", False, "decimal")
        if kinds == {"boolean"}:
            return Domain("bool", detail="bool")
        return None

    def field_domains(self, variable: str, typ: str, max_depth: int = 2) -> list[tuple[str, Domain]]:
        """Pares ``(variable.campo, dominio)`` de los campos decidibles de una estructura.

        El límite de profundidad es deliberado: dos niveles cubren las condiciones de Quod y
        mantienen el tamaño del dominio bajo control. Un campo de tipo `list`/`optional` sale
        como `complex`, que el decisor ya marca `unknown` si se usa en un átomo.
        """
        found: list[tuple[str, Domain]] = []

        def walk(prefix: str, type_text: str, depth: int) -> None:
            if depth > max_depth:
                return
            fields = self.struct_fields(type_text)
            if not fields:
                return
            for name, prop in fields.items():
                path = f"{prefix}.{name}"
                domain = self.domain_of_schema(prop)
                if domain is not None:
                    found.append((path, domain))
                reference = prop.get("$ref") if isinstance(prop, dict) else None
                if isinstance(reference, str) and reference.startswith("#/definitions/"):
                    walk(path, reference[len("#/definitions/") :], depth + 1)

        walk(variable, typ, 1)
        return found

    # -- JSON de entrada ----------------------------------------------------------------------

    def build(self, assignment: dict[str, object]) -> dict | None:
        """JSON de entrada a partir de una asignación (admite rutas con puntos)."""
        if not self.input_schema:
            return None
        definitions = self.input_schema.get("definitions") or {}
        root = self.input_schema.get("$ref") or ""
        if not root.startswith("#/definitions/"):
            return None
        struct = definitions.get(root[len("#/definitions/") :])
        if not struct:
            return None
        return self.struct_payload(struct, definitions, _nest_assignment(assignment))

    def struct_payload(self, struct: dict, definitions: dict, values: dict):
        payload: dict[str, object] = {}
        for name in struct.get("required") or []:
            prop = (struct.get("properties") or {}).get(name) or {}
            value = self.value_for(prop, definitions, values.get(name))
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
            if symbolic is None or symbolic == OTHER_VALUE:
                return values[0]
            # Un valor simbólico que no es un constructor no se sustituye por el primero: eso
            # fabricaría una entrada que contradice el testigo (y un `mismatch` falso).
            return symbolic if symbolic in values else _UNSUPPORTED
        if schema.get("type") == "boolean":
            return symbolic if isinstance(symbolic, bool) else False
        if "oneOf" in schema:
            return self.value_for_oneof(schema, definitions, symbolic)
        if schema.get("type") == "object" and "properties" in schema:
            nested = symbolic if isinstance(symbolic, dict) else {}
            return self.struct_payload(schema, definitions, nested)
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
                return self.struct_payload(option, definitions, {})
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
        root = root_variable(name)
        if not interface.is_input(root):
            return None
        if value is None or value == OTHER_VALUE:
            # El decisor no fijó un valor concreto (enumeración sin constructores conocidos):
            # inventarlo produciría una entrada que no es la del testigo.
            return None
        domain = domains.get(name) or domain_of(interface.variables.get(root, ""))
        concrete[name] = concretize(value, domain)
    return builder.build(concrete)


def dependent_variables(finding: Finding, interface: ScopeInterface) -> list[str]:
    """Variables de la condición que **no** son entradas libres.

    Son las internas: el `scope` las define con otras reglas, así que un valor asignado a mano no
    es necesariamente alcanzable. Un testigo simbólico que habla de ellas es una **hipótesis**
    hasta que el runtime lo reproduce; nunca un conflicto probado.
    """
    names = collect_variables(finding.condition) if finding.condition else set()
    return sorted(name for name in names if not interface.is_input(root_variable(name)))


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


def runtime_attribution_matches(finding: Finding, observed: dict) -> bool | None:
    """¿El error del runtime señala las **mismas** reglas que el hallazgo simbólico?

    Un `conflict between multiple valid consequences` demuestra el par solo si el runtime nombra
    alguna de las dos reglas del par. Cualquier otro par del mismo `scope` produce el mismo texto,
    así que aceptar la salida sin mirar las posiciones convierte «hay algún conflicto en este
    scope» en «este par conflicta». Devuelve `None` cuando no hay posiciones comparables (el
    runtime no las publica): entonces la causa está confirmada pero la atribución no se demuestra.
    """
    reported = {(Path(name).name, line) for name, line in observed.get("positions") or []}
    if not reported:
        return None
    # Catala 1.3.2 señala la **condición** de la regla culpable, no su `label`: la línea cae dentro
    # del tramo de la regla (`start_line`-`end_line`). Comparar solo la línea del `label` daba
    # `mismatch` con conflictos verdaderos.
    if finding.spans:
        spans = {(Path(name).name, start, end) for name, start, end in finding.spans}
        return any(
            name == span_name and start <= line <= end
            for name, line in reported
            for span_name, start, end in spans
        )
    if not finding.positions:
        return None
    expected = {(Path(name).name, line) for name, line in finding.positions}
    return bool(expected & reported)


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
    internas **dependientes** no hay testigo realizable, así que se prueban candidatos del muestreo
    dirigido hasta `max_replays` ejecuciones. Tres desenlaces posibles:

    - el runtime hace lo que la condición predecía → `reproduced` (hecho, con la entrada exacta);
    - hay variables internas y el runtime no lo reproduce → `hypothesis`: el testigo es inviable
      por construcción (nadie fija esas internas) y **no** se eleva a conflicto real;
    - no hay variables internas y el runtime lo contradice → `mismatch`: es un fallo del piloto,
      y se publica con la respuesta literal en vez de silenciarse.
    """
    dependent = dependent_variables(finding, interface)
    candidates: list[dict] = []
    exact_witness = False
    if finding.witness:
        payload = assignment_to_inputs(finding.witness, domains, interface, builder)
        if payload is not None:
            candidates.append(payload)
            exact_witness = True
    if not candidates:
        candidates = sample_payloads(interface, domains, builder, finding.condition)
    if not candidates:
        finding.runtime = {"outcome": "not_reproduced", "raw": ["sin entradas realizables"]}
        if finding.status == "sat":
            finding.status = "hypothesis" if dependent else "unknown"
            finding.note = _join_notes(
                finding.note,
                "el testigo simbólico no es una entrada"
                + (f" (variables internas: {', '.join(dependent)})" if dependent else "")
                + "; el runtime no se ejecutó",
            )
        return
    expected = {"conflict": "conflict", "gap": "gap"}.get(finding.kind)
    first: tuple[dict, dict] | None = None
    unattributed: tuple[dict, dict] | None = None
    for payload in candidates[: max(1, max_replays)]:
        observed = classify_runtime(toolchain.interpret(path, scope, payload))
        if first is None:
            first = (payload, observed)
        if expected is None or observed["outcome"] != expected:
            continue
        attribution = runtime_attribution_matches(finding, observed)
        if attribution is False:
            # El runtime levanta conflicto, pero en otras reglas: eso no demuestra este par.
            if unattributed is None:
                unattributed = (payload, observed)
            continue
        if attribution is None and finding.kind == "conflict":
            # Causa confirmada, atribución no demostrable: no se publica como hecho probado.
            if unattributed is None:
                unattributed = (payload, observed)
            continue
        finding.witness = payload
        finding.runtime = observed
        finding.status = "reproduced"
        if dependent and not exact_witness:
            finding.note = _join_notes(
                finding.note,
                "reproducido por muestreo de entradas, no por el testigo simbólico "
                f"(variables internas: {', '.join(dependent)})",
            )
        return
    if unattributed is not None:
        payload, observed = unattributed
        finding.witness = payload
        finding.runtime = observed
        if dependent:
            finding.status = "hypothesis"
            finding.note = _join_notes(
                finding.note,
                "testigo simbólico sobre variables internas dependientes "
                f"({', '.join(dependent)}): no es un conflicto probado (runtime: {observed['outcome']})",
            )
        elif runtime_attribution_matches(finding, observed) is False:
            finding.status = "mismatch"
            finding.note = _join_notes(
                finding.note,
                "el runtime atribuye el conflicto a otras reglas ("
                + ", ".join(f"{name}:{line}" for name, line in observed.get("positions") or [])
                + "): la causa existe pero no demuestra este par",
            )
        else:
            finding.status = "unknown"
            finding.note = _join_notes(
                finding.note,
                "el runtime no publica posiciones: la causa está confirmada y la atribución al par "
                "no se puede demostrar",
            )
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
        return
    if dependent:
        finding.status = "hypothesis"
        finding.note = _join_notes(
            finding.note,
            "testigo simbólico sobre variables internas dependientes "
            f"({', '.join(dependent)}): no es un conflicto probado (runtime: {observed['outcome']})",
        )
        return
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
    if domain.kind == "complex":
        return []
    if domain.kind == "named":
        if domain.members is None:
            return []
        return sorted(domain.members)[:8]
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

# El compilador ajusta el aviso al ancho de la terminal, así que el texto se corta en varias
# líneas: el cuerpo del aviso se toma hasta la siguiente marca `[WARNING]`/`[ERROR]`/`[RESULT]`
# en vez de hasta el fin de línea. El `scope` dueño de la variable va **antes** de ella.
_UNDEFINED_RE = re.compile(
    r"(?P<file>[^\s:]+\.catala_en\.md):(?P<line>\d+)\.\d+(?:-\d+)?: \[WARNING\]"
    r"(?P<body>(?:(?!\[(?:WARNING|ERROR|RESULT)\])[\s\S])*?)"
    r'the variable\s+"(?P<var>[\w.]+)"\s+is declared but never defined'
)

_SCOPE_IN_MESSAGE_RE = re.compile(r'In scope "(?P<scope_warning>[\w.]+)"')


def undefined_variables(
    toolchain: CatalaToolchain, path: Path, scope: str | None = None
) -> list[tuple[str, int]]:
    """Variables declaradas y nunca definidas según el propio `catala typecheck`.

    El aviso nombra el `scope` al que pertenece la variable; con `scope` se filtra, para no
    publicar en cada `scope` del módulo los avisos de los demás (el barrido los contaba una vez
    por scope).
    """
    found: list[tuple[str, int]] = []
    for match in _UNDEFINED_RE.finditer(toolchain.typecheck(path)):
        owner = _SCOPE_IN_MESSAGE_RE.search(match.group("body"))
        if scope is not None and owner is not None and owner.group("scope_warning") != scope:
            continue
        found.append((match.group("var"), int(match.group("line"))))
    return found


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


_ERROR_RE = re.compile(r"(?P<file>[^\s:]+\.catala_en\.md):(?P<line>\d+)\.\d+(?:-\d+)?: \[ERROR\]")

# `catala exceptions` contesta esto para una entrada o una llamada a otro `scope`: no hay
# definición que ordenar. Es información, no un límite del piloto.
_HAS_NO_DEFINITION = re.compile(r"not found in map")


def compiler_errors(toolchain: CatalaToolchain, path: Path) -> list[tuple[str, int]]:
    """Errores de `catala typecheck`, con fichero y línea.

    Un ERROR no es un aviso: el módulo no compila y el IR que se analizaría sería el de otro
    programa. El piloto los publica como hallazgo bloqueante; antes se ignoraban porque solo se
    leían los dos WARNING de interés.
    """
    text = toolchain.typecheck(path)
    seen: list[tuple[str, int]] = []
    for match in _ERROR_RE.finditer(text):
        position = (match.group("file"), int(match.group("line")))
        if position not in seen:
            seen.append(position)
    return seen


def analyze_scope(
    toolchain: CatalaToolchain,
    path: Path,
    scope: str,
    variables: Sequence[str] | None,
    invariants: Sequence[str],
    max_replays: int,
    notes: list[str] | None = None,
) -> list[Finding]:
    """Analiza un `scope` entero. Devuelve hallazgos, incluidos los límites y los errores.

    `notes` recoge observaciones que **no** son hallazgos (por ejemplo, cuántas entradas no
    tienen árbol de prioridades por diseño), para que queden visibles sin ensuciar la lista de
    hallazgos que otros consumidores comparan con la lista vacía.
    """
    findings: list[Finding] = []
    for filename, line in compiler_errors(toolchain, path):
        findings.append(
            Finding(
                kind="compiler_error",
                scope=scope,
                variable="",
                condition=None,
                status="error",
                positions=((filename, line),),
                note=(
                    "`catala typecheck` da ERROR: el módulo no compila, así que cualquier "
                    "conclusión sobre su IR sería sobre otro programa"
                ),
            )
        )
    try:
        interface = toolchain.interface(path, scope)
    except ToolError:
        if findings:
            # Con errores de compilación delante, el fallo del IR ya está explicado.
            return findings
        raise
    if not interface.variables:
        raise ToolError(f"`catala dcalc -s {scope}` no devolvió ninguna variable en {path}")

    builder = InputBuilder(toolchain.json_schema(path, scope))
    domains: dict[str, Domain] = {
        name: domain_of(typ, builder.enum_members_for(typ))
        for name, typ in interface.variables.items()
    }
    # Campos de estructuras: el tipo de cada campo lo publica el esquema, no `dcalc`.
    for name, typ in interface.variables.items():
        for field_name, domain in builder.field_domains(name, typ):
            domains.setdefault(field_name, domain)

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
    for variable, line in undefined_variables(toolchain, path, scope):
        findings.append(
            Finding(
                kind="undefined_variable",
                scope=scope,
                variable=variable,
                condition=None,
                # Diagnóstico del compilador, no un error del runtime reproducido: `status` lo
                # declara como tal para que ningún consumidor lo cuente como conflicto fiscal.
                status="diagnosed",
                positions=((str(path), line),),
                note=(
                    "`catala typecheck` avisa de que está declarada y nunca definida "
                    "(diagnóstico del compilador, sin ejecución del runtime)"
                ),
            )
        )

    targets = list(variables) if variables else sorted(interface.variables)
    levels_by_variable: dict[str, list[Level]] = {}
    inputs: list[str] = []
    undefined: list[str] = []
    for variable in targets:
        if interface.is_input(variable):
            # Una entrada no tiene árbol de prioridades: no hay nada que ordenar y no es un límite.
            inputs.append(variable)
            continue
        tree = toolchain.exceptions(path, scope, variable)
        if tree is None:
            reason = toolchain.exceptions_error(path, scope, variable)
            if _HAS_NO_DEFINITION.search(reason):
                # Entradas y llamadas a otro `scope` (`x scope Foo`) no son definiciones: el
                # compilador no tiene prioridades que dar y el piloto lo dice, sin inventarse un
                # hallazgo. Antes esto se descartaba en silencio.
                undefined.append(variable)
                continue
            findings.append(
                Finding(
                    kind="unsupported",
                    scope=scope,
                    variable=variable,
                    condition=None,
                    status="unknown",
                    note=(
                        "sin árbol de prioridades del compilador"
                        + (f": {reason}" if reason else " (no devolvió JSON)")
                    ),
                )
            )
            continue
        trees = tree.get("trees") or []
        if not trees:
            findings.append(
                Finding(
                    kind="unsupported",
                    scope=scope,
                    variable=variable,
                    condition=None,
                    status="unknown",
                    note="el compilador devolvió un árbol de excepciones vacío",
                )
            )
            continue
        try:
            levels = flatten_levels(trees, variable)
            extend_rule_spans([rule for level in levels for rule in level.rules])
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
        unknown_rules: list[tuple[Rule, str]] = []
        outside = attach_conditions(levels, domains.keys(), unknown_rules)
        if outside:
            reasons = "; ".join(sorted({note for _, note in unknown_rules}))
            findings.append(
                Finding(
                    kind="unsupported",
                    scope=scope,
                    variable=variable,
                    condition=None,
                    status="unknown",
                    positions=tuple(rule.position() for rule, _ in unknown_rules),
                    detail=f"{outside} condición(es) fuera del fragmento: {reasons}",
                    note=(
                        f"{outside} regla(s) con condición fuera del fragmento decidible; "
                        "sus hallazgos no se pueden afirmar"
                    ),
                )
            )
        findings.extend(analyze_levels(scope, variable, levels, domains))

    if (inputs or undefined) and notes is not None:
        reasons = []
        if inputs:
            reasons.append(
                f"{len(inputs)} entrada(s): {', '.join(inputs)}"
            )
        if undefined:
            reasons.append(
                f"{len(undefined)} variable(s) sin definición propia (llamadas a otro scope): "
                f"{', '.join(undefined)}"
            )
        notes.append(
            "sin árbol de prioridades por diseño — " + "; ".join(reasons)
            + " (datos libres o llamadas, no definiciones que ordenar)"
        )

    for finding in findings:
        if finding.status == "sat" and finding.kind in {"conflict", "gap"}:
            reproduce(
                toolchain, path, scope, finding, interface, domains, builder, max_replays
            )

    if invariants:
        parsed = [parse_invariant_spec(spec, domains.keys()) for spec in invariants]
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
    "compiler_error": -2,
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


def guarantee_of(finding: Finding) -> str:
    """Qué respalda cada hallazgo: hecho, prueba, hipótesis o límite.

    La distinción es el contrato del piloto: `runtime_fact` se ejecutó, `fragment_proof` es una
    prueba dentro del fragmento decidible, `hypothesis` es un testigo que **no** se pudo realizar
    como entrada y `limit` es «no lo sé».
    """
    if finding.kind == "compiler_error":
        return "compiler_error"
    if finding.kind == "compiler_conflict":
        return "compiler_proof"
    if finding.kind == "undefined_variable":
        return "compiler_warning"
    if finding.kind == "invariant_violation":
        return "runtime_fact"
    if finding.kind == "invariant_ok":
        return "not_a_proof" if finding.status == "no_violation_found" else "limit"
    if finding.kind in {"unreachable", "dead_level"}:
        return "fragment_proof" if finding.status == "unsat" else "limit"
    if finding.status == "reproduced":
        return "runtime_fact"
    if finding.status == "hypothesis":
        return "hypothesis"
    if finding.status == "sat":
        return "fragment_witness"
    return "limit"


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
        print(f"  garantía: {guarantee_of(finding)}", file=stream)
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


def findings_summary(findings: Sequence[Finding]) -> dict:
    """Recuento por tipo, estado y respaldo. No promete exhaustividad: es lo que se analizó."""
    by_kind: dict[str, int] = {}
    by_status: dict[str, int] = {}
    by_guarantee: dict[str, int] = {}
    for finding in findings:
        by_kind[finding.kind] = by_kind.get(finding.kind, 0) + 1
        by_status[finding.status] = by_status.get(finding.status, 0) + 1
        guarantee = guarantee_of(finding)
        by_guarantee[guarantee] = by_guarantee.get(guarantee, 0) + 1
    return {
        "findings": len(findings),
        "by_kind": dict(sorted(by_kind.items())),
        "by_status": dict(sorted(by_status.items())),
        "by_guarantee": dict(sorted(by_guarantee.items())),
    }


def findings_to_json(findings: Sequence[Finding]) -> dict:
    return {
        "summary": findings_summary(findings),
        "findings": [
            {
                "kind": finding.kind,
                "scope": finding.scope,
                "variable": finding.variable,
                "status": finding.status,
                "guarantee": guarantee_of(finding),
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
        ],
    }


BLOCKING_KINDS = {
    "compiler_error",
    "compiler_conflict",
    "conflict",
    "gap",
    "undefined_variable",
    "unreachable",
    "dead_level",
    "invariant_violation",
}

# Estados que no son ni un hecho ni una prueba: con `--strict` hacen fallar la ejecución.
UNRESOLVED_STATUSES = {"unknown", "mismatch", "symbolic", "hypothesis", "error", "diagnosed"}


# Garantías que bastan para bloquear: hechos ejecutados, pruebas del fragmento o del compilador
# y diagnósticos del compilador. Ni `limit` ni `hypothesis` bloquean (tabla de garantías del
# documento §7); los recoge `unresolved_findings`, que es lo que `--strict` convierte en fallo.
BLOCKING_GUARANTEES = {
    "runtime_fact",
    "fragment_proof",
    "compiler_proof",
    "compiler_error",
    "compiler_warning",
}


def blocking_findings(findings: Sequence[Finding]) -> list[Finding]:
    """Hallazgos que bloquean: los probados o reproducidos, nunca una hipótesis ni un límite."""
    return [
        finding
        for finding in findings
        if finding.kind in BLOCKING_KINDS and guarantee_of(finding) in BLOCKING_GUARANTEES
    ]


def unresolved_findings(findings: Sequence[Finding]) -> list[Finding]:
    return [
        finding
        for finding in findings
        if finding.status in UNRESOLVED_STATUSES or finding.kind == "unsupported"
    ]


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
        help=(
            "trata como fallo los resultados desconocidos, los no reproducidos y las hipótesis "
            "(un testigo simbólico sobre variables internas no es un hecho)"
        ),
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
    notes: list[str] = []
    try:
        toolchain = CatalaToolchain(binary=args.catala, include_dirs=include_dirs)
        variables = (
            [item.strip() for item in args.variables.split(",")] if args.variables else None
        )
        findings = analyze_scope(
            toolchain, path, args.scope, variables, args.invariant, args.max_replays, notes
        )
    except ToolError as exc:
        print(f"verify_symbolic: {exc}", file=sys.stderr)
        return EXIT_TOOL_ERROR

    if args.json:
        payload = findings_to_json(findings)
        payload["notes"] = notes
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        render_human(findings)
        for note in notes:
            print(f"nota: {note}")

    if blocking_findings(findings):
        return EXIT_FINDINGS
    if args.strict and unresolved_findings(findings):
        return EXIT_FINDINGS
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
