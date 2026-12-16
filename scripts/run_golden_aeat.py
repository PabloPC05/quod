#!/usr/bin/env python3
"""Runner ejecutable de los *golden cases* AEAT de `tests/golden_aeat/`.

Los ficheros de `tests/golden_aeat/*.json` son la transcripción de las cifras que publica la AEAT
(Manual práctico de Renta, tablas de la LIRPF fijadas en `sources/`). Hasta ahora se ejecutaban a
mano, copiando cada cifra al `#[test]` de `src/lirpf/tests/test_golden_*.catala_en.md`. Este script
las ejecuta desde el propio JSON, contra el backend Python de `clerk build`, para que la transcripción
y el modelo no puedan divergir sin que la suite lo diga.

Qué comprueba, y con qué rigor:

1. **Esquema estricto.** Cada caso se valida contra un conjunto cerrado de claves (las de
   `tests/golden_aeat/schema.json`): una clave desconocida, un tipo equivocado, una casilla sin
   procedencia o un importe que no sea exacto en céntimos son errores de esquema, no avisos. Los
   errores de esquema salen con código 2 y no ejecutan nada: un caso mal formado nunca se aprueba
   por omisión.
2. **Dinero exacto.** El JSON se carga con `json.load(parse_float=decimal.Decimal)`, así que en
   ningún punto del camino hay un `float`. Los importes se convierten a `Money` (entero de céntimos,
   `int`) y las comparaciones se hacen en `fractions.Fraction`, que es exacto también para los
   `decimal` de Catala (`Decimal` es una `Fraction` en el runtime). Un importe con más de dos
   decimales significativos se rechaza en lugar de redondearse en silencio.
3. **Casillas intermedias.** `expected_boxes` admite cualquier `output` de cualquier `scope` del
   proyecto, no solo la casilla final: es la razón de ser de estos casos (arts. 18.2, 19.2, 20, 63.1,
   80.2…). Cada casilla se contrasta al céntimo y el informe dice cuál falló y con qué diferencia.
4. **Año de la fuente y año evaluado separados.** `source_exercise` es el ejercicio del ejemplo
   publicado y `tax_year` el ejercicio que se modela; no son lo mismo y el esquema exige los dos. Si
   `source_exercise != tax_year` el caso tiene que documentar en
   `source_parameters_checked_against_2026_text` qué se comprobó contra el texto vigente, y si cita
   una norma de `sources/MANIFEST.json` (`source_norm`) su `tax_year` tiene que ser el evaluado y sus
   bytes tienen que casar con el `sha256` que el manifiesto fija para esa norma, igual que los de un
   `source_pin` (el `local_path` de cualquiera de los dos, relativo y dentro del repositorio). Un
   ejemplo de 2025 no se puede colar como si fuera del ejercicio 2026.
5. **Reporte reproducible.** La salida es un JSON canónico —casos ordenados por `id`, casillas por
   clave, importes como cadenas exactas, `sha256` de cada fichero, sin reloj ni rutas absolutas— de
   modo que dos ejecuciones del mismo árbol dan el mismo byte a byte.
6. **Fallo explícito ante casos no ejecutados.** Un caso solo se ejecuta si el JSON declara *todas*
   las entradas del *scope* que se va a invocar: el runner no rellena huecos con ceros ni con
   supuestos. Las entradas que falten se listan por nombre en el informe. Un caso que no ejecuta
   ninguna aserción hace fallar la ejecución salvo que declare —y el runner verifique— que es
   documental (`"execution": {"status": "documented", "reason": …}`).
7. **Ejecución parcial, nunca `pass` por omisión.** `status` del informe solo vale `pass` cuando
   todos los casos se ejecutaron, no quedó ninguna casilla sin ejecutar y no hay casillas
   documentales; en cualquier otro caso con cero fallos vale `partial` (código de salida 0). Las
   `derived_boxes` y `unasserted_boxes` son documentación —cifras transcritas o prosa—, no
   aserciones ejecutadas, y por eso `partial` las cuenta como omisión. `--require-all` es la puerta
   estricta: falla si queda una casilla sin ejecutar, una casilla documental o un caso sin ejecutar.
   **La Wave Gate 3 no está superada**: hoy la tanda da `partial` (32 aserciones ejecutadas, 44
   casillas sin ejecutar y 27 documentales en los 8 casos), y la integración del piloto no es
   validación fiscal. Los números concretos se miden con el comando de abajo.
8. **Backend obsoleto.** El runner compara la fecha del `.py` generado por `clerk build` con la del
   `.catala_en.md`: si el artefacto es más viejo, los módulos afectados salen en `target.stale`, el
   informe deja de ser `pass` y `--require-all` falla. Un backend compilado de otra versión daría
   cifras que no corresponden al modelo y no hay nada más que lo delate.

Gramática de claves (`inputs` y `expected_boxes`):

    [Módulo.]Scope[_alias][.variante].campo

- `Módulo` es el `> Module` del `.catala_en.md`; si se escribe, tiene que ser el del *scope*.
- `Scope` se resuelve contra las `declaration scope` de `src/` (solo módulos de producción: los
  *scope* declarados bajo `tests/` son de `clerk test` y el runner no los invoca).
- `_alias` distingue dos invocaciones del mismo *scope* en el mismo caso
  (`PensionPlanReductionLimit_hermano`); hereda las entradas declaradas para el *scope* base y
  sobrescribe las que declare.
- `variante` distingue dos invocaciones identificadas por una etiqueta del caso
  (`InternationalDoubleTaxation.general`); las entradas sin variante valen para todas.
- Si la clave es `Módulo.campo`, el campo se busca entre las salidas (o entradas) de los *scope* de
  ese módulo y tiene que ser único.

Uso (el `clerk build` previo es obligatorio para ejecutar; sin él solo se valida):

    LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -c \\
        'clerk build && python3 scripts/run_golden_aeat.py'

    python3 scripts/run_golden_aeat.py --list
    python3 scripts/run_golden_aeat.py --case aeat_2026_c03_caso_practico_rendimientos_trabajo
    python3 scripts/run_golden_aeat.py --report _target/golden_aeat.json --require-all
    python3 scripts/run_golden_aeat.py --validate-only

Formas de valor admitidas en una entrada o una casilla: un escalar (número, `true`/`false`, fecha
`YYYY-MM-DD`, etiqueta de enumeración), una lista, o un objeto `{"value": …}` para poder citar de
dónde sale la cifra (`aeat_line`, `derivation`, `operation`, `note`). Un `optional` se escribe
`{"optional": "Absent"}`, `{"optional": "Some", "value": …}` o, por compatibilidad con los casos
antiguos, `"Absent"` y `{"value": null, "optional": "Absent"}`.

Códigos de salida: `0` todo en verde, `1` alguna aserción falla o hay un caso no ejecutado sin
declarar (o queda algo sin ejecutar con `--require-all`), `2` esquema inválido o entorno incompleto.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from decimal import Decimal as StdDecimal
from fractions import Fraction
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

REPO_ROOT = Path(__file__).resolve().parents[1]
GOLDEN_DIR = REPO_ROOT / "tests" / "golden_aeat"
SCHEMA_PATH = GOLDEN_DIR / "schema.json"
SRC_DIR = REPO_ROOT / "src"
FUZZING_DIR = REPO_ROOT / "tests" / "fuzzing"
MANIFEST_PATH = REPO_ROOT / "sources" / "MANIFEST.json"

REPORT_SCHEMA_VERSION = 1
REPORT_RUNNER = "run_golden_aeat"
CENT = StdDecimal("0.01")
MAX_ERROR_CHARS = 400

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_SCHEMA = 2

# Claves de primer nivel admitidas en un caso: cerradas a propósito (AGENTS.md §1.5, «cero módulos
# huérfanos»: lo que no está en el contrato no se ejecuta ni se ignora).
REQUIRED_KEYS = ("id", "tax_year", "source_exercise", "source", "inputs", "expected_boxes")
OPTIONAL_KEYS = (
    "source_url",
    "source_pdf",
    "source_section",
    "source_sections",
    "secondary_source_url",
    "source_norm",
    "source_pin",
    "source_parameters_checked_against_2026_text",
    "chain",
    "derived_boxes",
    "unasserted_boxes",
    "aeat_intermediate_values_not_bound_to_a_scope_output",
    "aeat_printed_components_of_the_minimum",
    "open_questions",
    "assumptions",
    "case_status",
    "golden_test_file",
    "consistency_checks",
    "purpose",
    "method",
    "cases",
    "reviewed_not_promoted",
    "conclusion",
    "note",
    "execution",
)
ALLOWED_KEYS = frozenset(REQUIRED_KEYS + OPTIONAL_KEYS)

# Metadatos admitidos dentro de una casilla o de una entrada (`{"value": …, "aeat_line": …}`).
BOX_META_KEYS = ("value", "optional", "aeat_line", "derivation", "operation", "note")

EXECUTION_STATUSES = ("documented",)

PRIMITIVE_KINDS = ("money", "integer", "decimal", "boolean", "date")

DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# Huella SHA-256 de un documento fijado (64 hex): la que declara `golden_sources` del MANIFEST.
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

# Módulo ficticio para los ficheros de `clerk test` sin `> Module`: aísla sus *scope* (que nunca se
# invocan) de los módulos de producción.
_TEST_MODULE = "__clerk_test__"


class GoldenError(Exception):
    """Error que impide ejecutar un caso: esquema, resolución o entorno (código 2)."""


class EvaluationError(Exception):
    """El *scope* no llegó a devolver un valor (Conflict, NoValue, división por cero…)."""


# --------------------------------------------------------------------------- #
# Tipos y valores
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Type:
    """Tipo de un campo de `catala-metadata`, ya resuelto."""

    kind: str
    arg: Type | None = None
    module: str | None = None
    name: str | None = None

    def __str__(self) -> str:
        if self.kind == "optional":
            return f"optional of {self.arg}"
        if self.kind == "list":
            return f"list of {self.arg}"
        if self.kind == "named":
            return f"{self.module}.{self.name}" if self.module else str(self.name)
        return self.kind


def parse_type(text: str) -> Type:
    """`money`, `boolean`, `optional of date`, `list of Minimo_personal.Ascendant`…"""
    raw = " ".join(text.split())
    if not raw:
        raise GoldenError("tipo vacío en `catala-metadata`")
    if raw.startswith("optional of "):
        return Type("optional", parse_type(raw[len("optional of ") :]))
    if raw.startswith("list of "):
        return Type("list", parse_type(raw[len("list of ") :]))
    if raw in PRIMITIVE_KINDS:
        return Type(raw)
    if raw == "duration":
        return Type("duration")
    if "." in raw:
        module, _, name = raw.rpartition(".")
        if not module or not name:
            raise GoldenError(f"tipo con módulo mal formado: {raw!r}")
        return Type("named", module=module, name=name)
    if not raw[:1].isupper():
        raise GoldenError(f"tipo desconocido en `catala-metadata`: {raw!r}")
    return Type("named", module=None, name=raw)


def exact(value: Any) -> Any:
    """Valor del runtime -> valor exacto y comparable.

    `Money` (entero de céntimos) y `Decimal` (fracción) se convierten a `Fraction`, así que la
    comparación con el JSON nunca pasa por coma flotante.
    """
    runtime = _runtime_classes()
    money, decimal, integer, date = (
        runtime["Money"],
        runtime["Decimal"],
        runtime["Integer"],
        runtime["Date"],
    )
    if isinstance(value, money):
        return Fraction(int(value), 100)
    if isinstance(value, decimal):
        return Fraction(value.numerator, value.denominator)
    if isinstance(value, integer):
        return int(value)
    if isinstance(value, bool):
        return value
    if isinstance(value, date):
        return value.value.isoformat()
    if value is None:
        return None
    if isinstance(value, runtime["Option"]):
        inner = value.value
        return None if inner is None else exact(inner)
    label = getattr(value, "code", None)
    if label is not None:
        return getattr(label, "label", None)
    raise GoldenError(f"tipo de valor no comparable en una casilla: {type(value).__name__}")


def display(value: Any) -> str:
    """Representación exacta y estable de un valor (para el informe)."""
    if value is None:
        return "absent"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, Fraction):
        return _fraction_str(value)
    if isinstance(value, int):
        return str(value)
    return str(value)


def _fraction_str(value: Fraction) -> str:
    """Decimal exacto si el denominador es 2·5; si no, fracción `n/d` (sin redondear nada)."""
    if value.denominator == 1:
        return str(value.numerator)
    rest = value.denominator
    twos = fives = 0
    while rest % 2 == 0:
        rest //= 2
        twos += 1
    while rest % 5 == 0:
        rest //= 5
        fives += 1
    if rest != 1:
        return f"{value.numerator}/{value.denominator}"
    digits = max(twos, fives)
    scaled = abs(value) * (10**digits)
    total = scaled.numerator // scaled.denominator
    whole, fraction = divmod(total, 10**digits)
    sign = "-" if value < 0 else ""
    return f"{sign}{whole}.{fraction:0{digits}d}" if digits else f"{sign}{whole}"


def display_money(value: Fraction) -> str:
    """Importe con los dos decimales del céntimo (`889.2` -> `889.20`)."""
    cents = value * 100
    if cents.denominator != 1:
        return _fraction_str(value)
    total = int(cents)
    sign = "-" if total < 0 else ""
    whole, fraction = divmod(abs(total), 100)
    return f"{sign}{whole}.{fraction:02d}"


# --------------------------------------------------------------------------- #
# Índice del proyecto (scopes, estructuras y enumeraciones) leído de `src/`
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class ScopeDecl:
    name: str
    module: str
    path: Path
    is_test: bool
    inputs: Mapping[str, Type]
    outputs: Mapping[str, Type]
    internals: Mapping[str, Type]


@dataclass(frozen=True)
class StructDecl:
    name: str
    module: str
    fields: Mapping[str, Type]


@dataclass(frozen=True)
class EnumDecl:
    name: str
    module: str
    tags: Mapping[str, Type | None]


@dataclass
class Index:
    modules: frozenset[str]
    scopes: Mapping[str, ScopeDecl]
    structs: Mapping[tuple[str, str], StructDecl]
    enums: Mapping[tuple[str, str], EnumDecl]

    def scope(self, name: str) -> ScopeDecl | None:
        return self.scopes.get(name)

    def named(self, module: str | None, name: str, current: str) -> Type:
        """Resuelve un tipo con nombre y comprueba que exista donde se declara."""
        environment = module or current
        if (environment, name) in self.enums or (environment, name) in self.structs:
            return Type("named", module=environment, name=name)
        raise GoldenError(
            f"tipo {name!r} desconocido en el módulo {environment}: no es una enumeración ni una "
            "estructura declarada en `src/`"
        )


_METADATA_BLOCK = re.compile(r"```catala-metadata\n(.*?)```", re.S)
# Los ficheros de `clerk test` declaran sus `#[test]` en bloques ```catala, no en `catala-metadata`;
# el runner no los ejecuta, pero tiene que conocerlos para no confundir sus claves con un error.
_CODE_BLOCK = re.compile(r"```catala\n(.*?)```", re.S)
_SCOPE_HEADER = re.compile(r"^declaration scope (\w+):", re.M)
_STRUCT_HEADER = re.compile(r"^declaration structure (\w+):", re.M)
_ENUM_HEADER = re.compile(r"^declaration enumeration (\w+):", re.M)
_FIELD_LINE = re.compile(r"^  (input|output|internal|data) (\w+) content (.+)$", re.M)
_TAG_LINE = re.compile(r"^  -- (\w+)(?: content (.+))?$", re.M)
_MODULE_LINE = re.compile(r"^> Module (\S+)$", re.M)
_DECLARATION_START = re.compile(
    r"^declaration (?:scope|structure|enumeration) \w+:", re.M
)


def load_index(src_dir: Path = SRC_DIR) -> Index:
    """Índice de `src/`: el contrato de cada *scope* es su bloque `catala-metadata`."""
    if not src_dir.is_dir():
        raise GoldenError(f"no existe {src_dir}")
    modules: set[str] = set()
    scopes: dict[str, ScopeDecl] = {}
    structs: dict[tuple[str, str], StructDecl] = {}
    enums: dict[tuple[str, str], EnumDecl] = {}
    for path in sorted(src_dir.rglob("*.catala_en.md")):
        text = path.read_text(encoding="utf-8")
        is_test = "tests" in path.relative_to(src_dir).parts
        module_match = _MODULE_LINE.search(text)
        if module_match is None:
            # Un fichero de `clerk test` puede no declarar `> Module`; sin módulo no hay contrato
            # que ejecutar, pero sus *scope* se indexan para no confundirlos con los de producción.
            if is_test:
                module = _TEST_MODULE
            else:
                raise GoldenError(f"{_rel(path)}: falta la línea `> Module`")
        else:
            module = module_match.group(1)
        modules.add(module)
        for block in _METADATA_BLOCK.finditer(text):
            for chunk in _declarations(block.group(1)):
                _register_declaration(
                    chunk,
                    module=module,
                    path=path,
                    is_test=is_test,
                    scopes=scopes,
                    structs=structs,
                    enums=enums,
                )
        if is_test:
            # En los ficheros de `clerk test` los `#[test]` viven en bloques ```catala```; solo se
            # registra su nombre, porque el runner nunca los invoca ni necesita su contrato.
            for block in _CODE_BLOCK.finditer(text):
                for chunk in _declarations(block.group(1)):
                    header = _SCOPE_HEADER.search(chunk)
                    if header is None or header.group(1) in scopes:
                        continue
                    name = header.group(1)
                    scopes[name] = ScopeDecl(
                        name=name,
                        module=module,
                        path=path,
                        is_test=True,
                        inputs={},
                        outputs={},
                        internals={},
                    )
    if not scopes:
        raise GoldenError("el índice de `src/` no declara ningún *scope*")
    return Index(modules=frozenset(modules), scopes=scopes, structs=structs, enums=enums)


def _declarations(body: str) -> list[str]:
    """Parte un bloque `catala-metadata` en una entrada por `declaration …`."""
    positions = [match.start() for match in _DECLARATION_START.finditer(body)]
    if not positions:
        return []
    positions.append(len(body))
    return [body[positions[index] : positions[index + 1]] for index in range(len(positions) - 1)]


def _register_declaration(
    chunk: str,
    *,
    module: str,
    path: Path,
    is_test: bool,
    scopes: dict[str, ScopeDecl],
    structs: dict[tuple[str, str], StructDecl],
    enums: dict[tuple[str, str], EnumDecl],
) -> None:
    scope_header = _SCOPE_HEADER.search(chunk)
    if scope_header is not None:
        name = scope_header.group(1)
        inputs, outputs, internals = {}, {}, {}
        for kind, field, type_text in _FIELD_LINE.findall(chunk):
            if kind == "data":
                continue
            target = {"input": inputs, "output": outputs, "internal": internals}[kind]
            target[field] = parse_type(type_text)
        if name in scopes:
            raise GoldenError(
                f"el *scope* {name} está declarado dos veces "
                f"({_rel(scopes[name].path)} y {_rel(path)})"
            )
        scopes[name] = ScopeDecl(
            name=name,
            module=module,
            path=path,
            is_test=is_test,
            inputs=inputs,
            outputs=outputs,
            internals=internals,
        )
        return
    struct_header = _STRUCT_HEADER.search(chunk)
    if struct_header is not None:
        name = struct_header.group(1)
        structs[(module, name)] = StructDecl(
            name=name,
            module=module,
            fields={
                field: parse_type(type_text)
                for kind, field, type_text in _FIELD_LINE.findall(chunk)
                if kind == "data"
            },
        )
        return
    enum_header = _ENUM_HEADER.search(chunk)
    if enum_header is not None:
        name = enum_header.group(1)
        enums[(module, name)] = EnumDecl(
            name=name,
            module=module,
            tags={
                tag: (parse_type(payload) if payload.strip() else None)
                for tag, payload in _TAG_LINE.findall(chunk)
            },
        )


def _rel(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


# --------------------------------------------------------------------------- #
# Resolución de claves
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Ref:
    """Clave resuelta: qué *scope* y qué campo, con su alias y su variante."""

    module: str
    scope: str
    alias: str | None
    variant: str | None
    field: str

    @property
    def instance(self) -> str:
        """Nombre canónico de la invocación (`Módulo.Scope[_alias][.variante]`)."""
        name = f"{self.module}.{self.scope}"
        if self.alias:
            name += f"_{self.alias}"
        if self.variant:
            name += f".{self.variant}"
        return name

    @property
    def slot(self) -> tuple[str, str, str]:
        """Identidad de la invocación sin el módulo ni la casilla (`""` si no hay alias ni variante)."""
        return (self.scope, self.alias or "", self.variant or "")


def _alias_base(name: str, index: Index) -> tuple[str, str | None] | None:
    """`PensionPlanReductionLimit_hermano` -> (`PensionPlanReductionLimit`, `hermano`)."""
    if name in index.scopes:
        return (name, None)
    head, sep, suffix = name.rpartition("_")
    if sep and suffix and head in index.scopes:
        return (head, suffix)
    return None


def resolve_key(key: str, index: Index, *, outputs: bool) -> Ref:
    """Resuelve `[Módulo.]Scope[_alias][.variante].campo` contra el índice de `src/`."""
    parts = key.split(".")
    if len(parts) < 2:
        raise GoldenError(
            f"clave {key!r}: hace falta al menos `Scope.campo`; una casilla sin *scope* no se puede "
            "ejecutar"
        )
    if any(not part.strip() for part in parts):
        raise GoldenError(f"clave {key!r}: componente vacío")
    field = parts[-1]
    head = parts[:-1]
    for position in range(len(head) - 1, -1, -1):
        resolved = _alias_base(head[position], index)
        if resolved is None:
            continue
        scope_name, alias = resolved
        decl = index.scopes[scope_name]
        prefix = head[:position]
        variant_parts = head[position + 1 :]
        if len(variant_parts) > 1:
            raise GoldenError(
                f"clave {key!r}: más de una variante ({'.'.join(variant_parts)}) antes del campo"
            )
        if len(prefix) > 1:
            raise GoldenError(f"clave {key!r}: prefijo de módulo mal formado ({'.'.join(prefix)})")
        if prefix:
            if prefix[0] not in index.modules:
                raise GoldenError(f"clave {key!r}: {prefix[0]!r} no es un `> Module` de `src/`")
            if prefix[0] != decl.module:
                raise GoldenError(
                    f"clave {key!r}: el *scope* {scope_name} pertenece al módulo {decl.module}, no a "
                    f"{prefix[0]}"
                )
        _check_field(key, decl, field, outputs=outputs)
        return Ref(
            module=decl.module,
            scope=scope_name,
            alias=alias,
            variant=variant_parts[0] if variant_parts else None,
            field=field,
        )
    # `Módulo.campo`: el campo tiene que ser único entre los *scope* del módulo.
    if len(head) == 1 and head[0] in index.modules:
        module = head[0]
        candidates = [
            decl
            for decl in index.scopes.values()
            if decl.module == module and field in (decl.outputs if outputs else decl.inputs)
        ]
        if len(candidates) == 1:
            decl = candidates[0]
            return Ref(
                module=module, scope=decl.name, alias=None, variant=None, field=field
            )
        if not candidates:
            side = "salida" if outputs else "entrada"
            raise GoldenError(
                f"clave {key!r}: ningún *scope* del módulo {module} tiene {field!r} como {side}"
            )
        names = ", ".join(sorted(decl.name for decl in candidates))
        raise GoldenError(
            f"clave {key!r}: {field!r} es ambiguo en el módulo {module} "
            f"(lo publican {names}); escribe `Módulo.Scope.{field}`"
        )
    raise GoldenError(
        f"clave {key!r}: no contiene ningún *scope* de `src/` ni un `Módulo.campo` resoluble"
    )


def _check_field(key: str, decl: ScopeDecl, field: str, *, outputs: bool) -> None:
    if decl.is_test:
        return
    declared = decl.outputs if outputs else decl.inputs
    if field in declared:
        return
    side = "salida" if outputs else "entrada"
    known = ", ".join(sorted(declared)) or "ninguna"
    raise GoldenError(
        f"clave {key!r}: {field!r} no es una {side} del *scope* {decl.name} "
        f"({_rel(decl.path)}); las que hay: {known}"
    )


# --------------------------------------------------------------------------- #
# Carga y validación estricta de un caso
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Box:
    key: str
    ref: Ref
    raw: Any  # valor crudo del JSON (número/booleano/cadena o dict con "value")
    meta: Mapping[str, Any]


@dataclass(frozen=True)
class InputValue:
    key: str
    ref: Ref
    raw: Any


@dataclass(frozen=True)
class Case:
    path: Path
    sha256: str
    id: str
    tax_year: int
    source_exercise: int
    source: str
    inputs: Sequence[InputValue]
    boxes: Sequence[Box]
    execution: Mapping[str, Any] | None
    documented_keys: Sequence[str]


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """Objeto JSON con claves repetidas: error, no «gana la última».

    `json.loads` acepta `{"k": 1, "k": 2}` y se queda con el segundo valor en silencio, así que una
    casilla duplicada con dos cifras distintas pasaría el esquema y solo se comprobaría una.
    """
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise GoldenError(f"clave JSON repetida: {key!r}")
        result[key] = value
    return result


def load_case(path: Path, index: Index) -> Case:
    """Lee y valida un caso. Cualquier desviación del contrato lanza `GoldenError`."""
    text = path.read_text(encoding="utf-8")
    try:
        raw = json.loads(
            text,
            parse_float=StdDecimal,
            parse_constant=_reject_constant,
            object_pairs_hook=_reject_duplicate_keys,
        )
    except json.JSONDecodeError as error:
        raise GoldenError(f"{_rel(path)}: JSON inválido: {error}") from error
    if not isinstance(raw, dict):
        raise GoldenError(f"{_rel(path)}: el caso tiene que ser un objeto JSON")
    unknown = sorted(set(raw) - ALLOWED_KEYS)
    if unknown:
        raise GoldenError(
            f"{_rel(path)}: claves no admitidas por el esquema: {', '.join(unknown)} "
            f"(admitidas: {', '.join(sorted(ALLOWED_KEYS))})"
        )
    missing = [key for key in REQUIRED_KEYS if key not in raw]
    if missing:
        raise GoldenError(f"{_rel(path)}: faltan claves obligatorias: {', '.join(missing)}")

    case_id = _expect_str(raw, "id", path)
    tax_year = _expect_year(raw, "tax_year", path)
    source_exercise = _expect_year(raw, "source_exercise", path)
    source = _expect_str(raw, "source", path)
    _check_provenance(raw, path, index, tax_year=tax_year, case_id=case_id)
    _check_years(raw, path, tax_year=tax_year, source_exercise=source_exercise)
    execution = _check_execution(raw, path)

    inputs_raw = raw["inputs"]
    if not isinstance(inputs_raw, dict) or not inputs_raw:
        raise GoldenError(f"{_rel(path)}: `inputs` tiene que ser un objeto no vacío")
    inputs = []
    for key in sorted(inputs_raw):
        ref = resolve_key(key, index, outputs=False)
        value = _check_value_shape(inputs_raw[key], key, path)
        scope = index.scopes[ref.scope]
        # Un *scope* de `clerk test` no se ejecuta: su clave documenta cómo el `#[test]` alimenta
        # al modelo y puede nombrar una salida de ese mismo test, así que no se tipa aquí.
        if not scope.is_test:
            _check_value_type(value, scope.inputs[ref.field], key, path)
        inputs.append(InputValue(key=key, ref=ref, raw=value))

    boxes_raw = raw["expected_boxes"]
    if not isinstance(boxes_raw, dict) or not boxes_raw:
        raise GoldenError(f"{_rel(path)}: `expected_boxes` tiene que ser un objeto no vacío")
    boxes = []
    for key in sorted(boxes_raw):
        ref = resolve_key(key, index, outputs=True)
        value, meta = _split_box(boxes_raw[key], key, path)
        _check_value_type(value, index.scopes[ref.scope].outputs[ref.field], key, path)
        boxes.append(Box(key=key, ref=ref, raw=value, meta=meta))

    documented = _documented_boxes(raw, path, index)
    return Case(
        path=path,
        sha256=hashlib.sha256(text.encode("utf-8")).hexdigest(),
        id=case_id,
        tax_year=tax_year,
        source_exercise=source_exercise,
        source=source,
        inputs=tuple(inputs),
        boxes=tuple(boxes),
        execution=execution,
        documented_keys=tuple(documented),
    )


def _reject_constant(name: str) -> Any:
    raise GoldenError(f"valor no finito en el JSON: {name}")


def _documented_boxes(raw: Mapping[str, Any], path: Path, index: Index) -> list[str]:
    """Casillas documentales: las que el caso cifra pero no ata a la salida de un *scope*.

    `derived_boxes` son importes que calcula el llamador —la suma de dos invocaciones del mismo
    *scope*, un prorrateo por meses—. Si la clave resuelve a una salida real, se comprueba además
    que el valor sea del tipo de esa salida; si no resuelve (una suma de varias casillas), la entrada
    tiene que explicar la operación con `operation`, para que no se convierta en un número suelto.
    `unasserted_boxes` es prosa: qué no publica la AEAT y por tanto no se compara con nada.
    """
    documented: list[str] = []
    derived = raw.get("derived_boxes")
    if derived is not None:
        if not isinstance(derived, dict):
            raise GoldenError(f"{_rel(path)}: `derived_boxes` tiene que ser un objeto")
        for box_key in sorted(derived):
            plain, meta = _split_box(derived[box_key], box_key, path)
            try:
                ref = resolve_key(box_key, index, outputs=True)
            except GoldenError:
                ref = None
            if ref is not None:
                _check_value_type(
                    plain, index.scopes[ref.scope].outputs[ref.field], box_key, path
                )
            else:
                operation = meta.get("operation")
                if not isinstance(operation, str) or not operation.strip():
                    raise GoldenError(
                        f"{_rel(path)}: `derived_boxes.{box_key}` no resuelve a una salida del "
                        "modelo, así que tiene que explicar el cálculo en `operation`"
                    )
            documented.append(box_key)
    unasserted = raw.get("unasserted_boxes")
    if unasserted is not None:
        if not isinstance(unasserted, dict):
            raise GoldenError(f"{_rel(path)}: `unasserted_boxes` tiene que ser un objeto")
        for box_key, note in sorted(unasserted.items()):
            if not isinstance(note, str) or not note.strip():
                raise GoldenError(
                    f"{_rel(path)}: `unasserted_boxes.{box_key}` tiene que ser el texto que explica "
                    "por qué no se compara"
                )
            documented.append(box_key)
    return documented


def _expect_str(raw: Mapping[str, Any], key: str, path: Path) -> str:
    value = raw[key]
    if not isinstance(value, str) or not value.strip():
        raise GoldenError(f"{_rel(path)}: `{key}` tiene que ser una cadena no vacía")
    return value.strip()


def _expect_year(raw: Mapping[str, Any], key: str, path: Path) -> int:
    value = raw[key]
    if isinstance(value, bool) or not isinstance(value, int):
        raise GoldenError(f"{_rel(path)}: `{key}` tiene que ser un entero (año)")
    if not 1978 <= value <= 2100:
        raise GoldenError(f"{_rel(path)}: `{key}` fuera de rango: {value}")
    return value


def _check_provenance(
    raw: Mapping[str, Any], path: Path, index: Index, *, tax_year: int, case_id: str
) -> None:
    """Todo caso tiene que anclar su procedencia en algo verificable y con huella fijada.

    Una URL no es una huella: la página cambia y el caso sigue diciendo lo mismo. Por eso el caso
    tiene que citar además `source_pin` (un documento de `golden_sources` del MANIFEST) o
    `source_norm` (una norma fijada de `norms`), y el runner comprueba los bytes contra el SHA-256
    declarado. Un caso sin ninguno de los dos no se ejecuta: es el mismo criterio que aplica
    `scripts/tests/test_golden_sources_pinned.py` a todo el directorio.
    """
    anchors = [
        key
        for key in ("source_url", "source_pdf", "secondary_source_url", "source_norm", "source_pin")
        if raw.get(key)
    ]
    if not anchors:
        raise GoldenError(
            f"{_rel(path)}: el caso no declara procedencia verificable; hace falta `source_url`, "
            "`source_pdf`, `source_norm` o `source_pin` (un `id` de `sources/MANIFEST.json`)"
        )
    if not raw.get("source_pin") and not raw.get("source_norm"):
        raise GoldenError(
            f"{_rel(path)}: el caso no tiene huella fijada; cita `source_pin` (un `id` de "
            "`golden_sources` del MANIFEST) o `source_norm` (un `id` de `norms`)"
        )
    _check_source_pins(raw, path, case_id=case_id)
    for key in ("source_url", "source_pdf", "secondary_source_url"):
        value = raw.get(key)
        if value is None:
            continue
        urls = value if isinstance(value, list) else [value]
        for url in urls:
            if not isinstance(url, str) or not url.startswith(("https://", "http://")):
                raise GoldenError(f"{_rel(path)}: `{key}` tiene que ser una URL: {url!r}")
    norm = raw.get("source_norm")
    if norm is None:
        return
    if not isinstance(norm, str) or not norm.strip():
        # `manifest.get(list)` no devuelve `None`, revienta con `TypeError` y la puerta se reporta como
        # una traza en vez de como un caso rechazado. Un `source_norm` que no es texto no identifica
        # ninguna norma fijada, así que no hay nada que comprobar en el manifiesto.
        raise GoldenError(
            f"{_rel(path)}: `source_norm` tiene que ser el `id` de una norma de "
            f"sources/MANIFEST.json; ha llegado {type(norm).__name__}: {norm!r}"
        )
    manifest = _load_manifest()
    entry = manifest.get(norm)
    if entry is None:
        raise GoldenError(
            f"{_rel(path)}: `source_norm` {norm!r} no está en sources/MANIFEST.json; "
            "los identificadores admitidos son los `id` del MANIFEST"
        )
    norm_year = entry.get("tax_year")
    if norm_year is not None and norm_year != tax_year:
        raise GoldenError(
            f"{_rel(path)}: `source_norm` {norm!r} fija el ejercicio {norm_year} y `tax_year` es "
            f"{tax_year}: el texto citado no es el que se modela"
        )
    # El `id` y el año no son la huella: la norma se cita por su texto fijado, así que sus bytes se
    # comprueban igual que los de un `source_pin`. Sin esto, `source_norm` sería la vía por la que un
    # caso se ancla en un identificador que ya no corresponde al documento que el manifiesto declara.
    _check_pinned_document(entry, f"`source_norm` {norm!r}")


_MANIFEST_CACHE: dict[str, dict[str, Any]] | None = None


def _index_manifest_entries(entries: Any, key: str) -> dict[str, dict[str, Any]]:
    """Indexa una lista del MANIFEST por `id`, con error explícito si la entrada no lo declara.

    `{entry["id"]: entry for entry in entries}` revienta con `KeyError` —una traza, no un error del
    runner— en cuanto una entrada del manifiesto llega sin `id`; y un `id` repetido haría que la
    última entrada tapara a la primera en silencio.
    """
    if not isinstance(entries, list):
        raise GoldenError(f"sources/MANIFEST.json: `{key}` tiene que ser una lista")
    indexed: dict[str, dict[str, Any]] = {}
    for position, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise GoldenError(f"sources/MANIFEST.json: `{key}[{position}]` tiene que ser un objeto")
        entry_id = entry.get("id")
        if not isinstance(entry_id, str) or not entry_id.strip():
            raise GoldenError(
                f"sources/MANIFEST.json: `{key}[{position}]` no declara `id`; sin identificador la "
                "entrada no se puede citar y no puede fijar ninguna huella"
            )
        if entry_id in indexed:
            raise GoldenError(f"sources/MANIFEST.json: `{key}` repite el id {entry_id!r}")
        indexed[entry_id] = entry
    return indexed


def _read_manifest() -> Mapping[str, Any]:
    """El MANIFEST leído y con forma de objeto, o un `GoldenError` con su motivo.

    Un manifiesto corrupto no puede salir como traza —`json.JSONDecodeError`, o `AttributeError` si la
    raíz es una lista— porque entonces la puerta que debía explicar el rechazo no explica nada.
    """
    if not MANIFEST_PATH.is_file():
        raise GoldenError(f"no existe {_rel(MANIFEST_PATH)}")
    try:
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise GoldenError(f"{_rel(MANIFEST_PATH)}: JSON inválido: {error}") from error
    if not isinstance(data, dict):
        raise GoldenError(
            f"{_rel(MANIFEST_PATH)}: la raíz tiene que ser un objeto JSON con 'norms' y "
            f"'golden_sources', no {type(data).__name__}"
        )
    return data


def _load_manifest() -> dict[str, dict[str, Any]]:
    global _MANIFEST_CACHE
    if _MANIFEST_CACHE is None:
        data = _read_manifest()
        _MANIFEST_CACHE = _index_manifest_entries(data.get("norms", []), "norms")
    return _MANIFEST_CACHE


_GOLDEN_SOURCES_CACHE: dict[str, dict[str, Any]] | None = None


def _load_golden_sources() -> dict[str, dict[str, Any]]:
    """Documentos oficiales de `golden_sources`, indexados por `id`."""
    global _GOLDEN_SOURCES_CACHE
    if _GOLDEN_SOURCES_CACHE is None:
        data = _read_manifest()
        entries = data.get("golden_sources")
        if not isinstance(entries, list):
            raise GoldenError(
                "sources/MANIFEST.json no declara 'golden_sources': ningún caso puede citar una "
                "huella que el manifiesto no fija"
            )
        _GOLDEN_SOURCES_CACHE = _index_manifest_entries(entries, "golden_sources")
    return _GOLDEN_SOURCES_CACHE


def _pinned_path(label: str, local: Any) -> Path:
    """Ruta de un documento fijado, confinada al repositorio.

    `REPO_ROOT / local` no confina nada: con un `local_path` absoluto `pathlib` descarta la base y
    devuelve la ruta del sistema tal cual, así que el manifiesto podría apuntar a cualquier fichero
    de la máquina y el runner lo leería y lo hashearía como si fuera el documento del proyecto. Lo
    mismo con `..`. El documento fijado tiene que estar dentro del árbol, comprobado sobre la ruta
    ya resuelta para que un enlace simbólico tampoco sirva para salirse.
    """
    if not isinstance(local, str) or not local.strip():
        raise GoldenError(f"{label}: la entrada del manifiesto no declara 'local_path'")
    raw = Path(local)
    if raw.is_absolute():
        raise GoldenError(
            f"{label}: 'local_path' tiene que ser relativo al repositorio, no absoluto: {local}"
        )
    root = REPO_ROOT.resolve()
    resolved = (root / raw).resolve()
    if resolved != root and root not in resolved.parents:
        raise GoldenError(
            f"{label}: 'local_path' se sale del repositorio: {local} (resuelto en {resolved})"
        )
    return resolved


def _check_pinned_document(entry: Mapping[str, Any], label: str) -> None:
    """El documento que fija una entrada del manifiesto existe, está dentro y casa con su huella.

    Es la comprobación común de `source_pin` y de `source_norm`: las dos citan una huella SHA-256 y
    las dos tienen que acabar leyendo los bytes del repositorio, no los de una ruta arbitraria.
    """
    local = entry.get("local_path")
    file_path = _pinned_path(label, local)
    declared = str(entry.get("sha256") or "")
    if not SHA256_RE.fullmatch(declared):
        raise GoldenError(f"{label}: 'sha256' tiene que ser un SHA-256 de 64 hex")
    if not file_path.is_file():
        raise GoldenError(f"{label}: falta el documento fijado {local}")
    data = file_path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != declared:
        raise GoldenError(
            f"{label}: los bytes de {local} no casan con la huella fijada "
            f"(declarada {declared}, obtenida {digest})"
        )
    declared_bytes = entry.get("bytes")
    if declared_bytes is not None and declared_bytes != len(data):
        raise GoldenError(
            f"{label}: {local} tiene {len(data)} bytes y el manifiesto declara {declared_bytes}"
        )


def _check_source_pins(raw: Mapping[str, Any], path: Path, *, case_id: str) -> None:
    """Cada `source_pin` tiene que existir, ser de este caso y casar byte a byte con su huella."""
    pins = raw.get("source_pin")
    if pins is None:
        return
    pin_ids = pins if isinstance(pins, list) else [pins]
    if not pin_ids:
        raise GoldenError(f"{_rel(path)}: `source_pin` está vacío")
    sources = _load_golden_sources()
    for pin_id in pin_ids:
        if not isinstance(pin_id, str):
            raise GoldenError(f"{_rel(path)}: `source_pin` tiene que ser texto: {pin_id!r}")
        entry = sources.get(pin_id)
        if entry is None:
            raise GoldenError(
                f"{_rel(path)}: `source_pin` {pin_id!r} no está en 'golden_sources' de "
                "sources/MANIFEST.json"
            )
        _check_pinned_document(entry, pin_id)
        cases = entry.get("cases")
        if not isinstance(cases, list):
            raise GoldenError(f"{pin_id}: el pin tiene que declarar en 'cases' qué casos respalda")
        if case_id not in cases:
            raise GoldenError(
                f"{pin_id}: el pin no declara que respalde el caso {case_id!r}; "
                "la huella y el caso se referencian mutuamente"
            )


def _check_years(raw: Mapping[str, Any], path: Path, *, tax_year: int, source_exercise: int) -> None:
    """Año de la fuente y año evaluado son campos distintos y se declaran los dos."""
    if source_exercise > tax_year:
        raise GoldenError(
            f"{_rel(path)}: `source_exercise` ({source_exercise}) es posterior a `tax_year` "
            f"({tax_year}): un ejemplo no puede venir de un ejercicio futuro"
        )
    if source_exercise == tax_year:
        return
    checked = raw.get("source_parameters_checked_against_2026_text")
    if not isinstance(checked, dict) or not checked:
        raise GoldenError(
            f"{_rel(path)}: `source_exercise` ({source_exercise}) != `tax_year` ({tax_year}) y el "
            "caso no documenta `source_parameters_checked_against_2026_text`: no se puede aplicar un "
            "ejemplo de otro ejercicio sin comprobar los parámetros contra el texto vigente"
        )
    for parameter, note in sorted(checked.items()):
        if not isinstance(note, str) or not note.strip():
            raise GoldenError(
                f"{_rel(path)}: `source_parameters_checked_against_2026_text.{parameter}` está vacío"
            )


def _check_execution(raw: Mapping[str, Any], path: Path) -> Mapping[str, Any] | None:
    execution = raw.get("execution")
    if execution is None:
        return None
    if not isinstance(execution, dict):
        raise GoldenError(f"{_rel(path)}: `execution` tiene que ser un objeto")
    unknown = sorted(set(execution) - {"status", "reason"})
    if unknown:
        raise GoldenError(f"{_rel(path)}: `execution` con claves no admitidas: {', '.join(unknown)}")
    status = execution.get("status")
    if status not in EXECUTION_STATUSES:
        raise GoldenError(
            f"{_rel(path)}: `execution.status` tiene que ser uno de {EXECUTION_STATUSES}, no {status!r}"
        )
    reason = execution.get("reason")
    if not isinstance(reason, str) or not reason.strip():
        raise GoldenError(f"{_rel(path)}: `execution.reason` tiene que explicar por qué no se ejecuta")
    return execution


def _check_value_shape(value: Any, key: str, path: Path) -> Any:
    """Acepta un escalar o `{…}` con `value`/`optional` y metadatos de cita."""
    if isinstance(value, bool) or isinstance(value, (int, StdDecimal, str)) or value is None:
        return value
    if isinstance(value, list):
        return value
    if isinstance(value, dict):
        unknown = sorted(set(value) - set(BOX_META_KEYS))
        if unknown:
            raise GoldenError(
                f"{_rel(path)}: {key!r} con claves no admitidas: {', '.join(unknown)} "
                f"(admitidas: {', '.join(BOX_META_KEYS)})"
            )
        if "value" not in value and "optional" not in value:
            raise GoldenError(f"{_rel(path)}: {key!r} es un objeto sin `value` ni `optional`")
        return value
    raise GoldenError(f"{_rel(path)}: {key!r} con un valor de tipo no admitido: {type(value).__name__}")


def _split_box(value: Any, key: str, path: Path) -> tuple[Any, Mapping[str, Any]]:
    plain = _check_value_shape(value, key, path)
    if isinstance(plain, dict):
        return (plain.get("value"), {k: v for k, v in plain.items() if k != "value"})
    return (plain, {})


def _unwrap_documented(value: Any, type_: Type, key: str, path: Path) -> Any:
    """Quita el envoltorio `{"value": …}` de una entrada o casilla documentada.

    Los casos envuelven casi todas las cifras para poder citar de dónde salen (`note`, `aeat_line`).
    El envoltorio no puede alterar el valor: si trae `optional` para un tipo que no es opcional, es
    un error de esquema y no un atajo.
    """
    if not isinstance(value, dict) or not ("value" in value or "optional" in value):
        return value
    if type_.kind == "optional":
        return value
    if "optional" in value:
        raise GoldenError(
            f"{_rel(path)}: {key!r} declara `optional` y el tipo del campo es {type_}"
        )
    if "value" not in value:
        raise GoldenError(f"{_rel(path)}: {key!r} es un objeto sin `value`")
    return value["value"]


def _check_value_type(value: Any, type_: Type, key: str, path: Path) -> None:
    """Valida el valor contra el tipo declarado, sin redondear nada."""
    if type_.kind == "optional":
        raw_value, present = _unwrap_optional(value, key, path)
        if present:
            _check_value_type(raw_value, type_.arg, key, path)
        return
    value = _unwrap_documented(value, type_, key, path)
    if type_.kind == "list":
        if not isinstance(value, list):
            raise GoldenError(
                f"{_rel(path)}: {key!r} es `{type_}` y el JSON no trae una lista"
            )
        for item in value:
            inner = item
            if isinstance(item, dict) and ("value" in item or "optional" in item):
                inner, _ = _split_box(item, key, path)
            _check_value_type(inner, type_.arg, key, path)
        return
    if type_.kind == "money":
        amount = _as_decimal(value, key, path, type_)
        if amount != amount.quantize(CENT):
            raise GoldenError(
                f"{_rel(path)}: {key!r} = {amount} no es un importe exacto en céntimos; el dinero del "
                "modelo es `money` (entero de céntimos) y el runner no redondea"
            )
        return
    if type_.kind == "decimal":
        _as_decimal(value, key, path, type_)
        return
    if type_.kind == "integer":
        if isinstance(value, bool) or not isinstance(value, int):
            raise GoldenError(f"{_rel(path)}: {key!r} es `integer` y el JSON no trae un entero")
        return
    if type_.kind == "boolean":
        if not isinstance(value, bool):
            raise GoldenError(f"{_rel(path)}: {key!r} es `boolean` y el JSON no trae true/false")
        return
    if type_.kind == "date":
        if not isinstance(value, str) or not DATE_PATTERN.match(value):
            raise GoldenError(f"{_rel(path)}: {key!r} es `date` y el JSON no trae `YYYY-MM-DD`")
        return
    if type_.kind == "duration":
        raise GoldenError(
            f"{_rel(path)}: {key!r} es `duration`, que el runner no sabe construir desde JSON"
        )
    if type_.kind == "named":
        return  # se valida al construir el valor (enumeración o estructura)
    raise GoldenError(f"{_rel(path)}: {key!r} con un tipo no soportado: {type_}")


def _unwrap_optional(value: Any, key: str, path: Path) -> tuple[Any, bool]:
    # `"Absent"` suelto es la forma corta de `{"optional": "Absent"}` que usan los casos antiguos;
    # solo se admite para un campo opcional, así que no puede confundirse con una etiqueta.
    if value == "Absent":
        return (None, False)
    if isinstance(value, dict):
        optional = value.get("optional")
        if optional == "Absent":
            if value.get("value") is not None:
                raise GoldenError(
                    f"{_rel(path)}: {key!r} declara `optional: Absent` y a la vez un `value`"
                )
            return (None, False)
        if optional == "Some":
            if "value" not in value:
                raise GoldenError(f"{_rel(path)}: {key!r} declara `optional: Some` sin `value`")
            return (value["value"], True)
        if optional is not None:
            raise GoldenError(
                f"{_rel(path)}: {key!r} con `optional` = {optional!r}; usa `Absent` o `Some`"
            )
        if "value" in value:
            if value["value"] is None:
                return (None, False)
            return (value["value"], True)
    if value is None:
        return (None, False)
    return (value, True)


def _as_decimal(value: Any, key: str, path: Path, type_: Type) -> StdDecimal:
    if isinstance(value, bool) or not isinstance(value, (int, StdDecimal)):
        raise GoldenError(
            f"{_rel(path)}: {key!r} es `{type_}` y el JSON no trae un número (trae "
            f"{type(value).__name__}); los importes van como número y sin comillas"
        )
    return value if isinstance(value, StdDecimal) else StdDecimal(value)


# --------------------------------------------------------------------------- #
# Ejecución contra el backend Python de `clerk build`
# --------------------------------------------------------------------------- #


_RUNTIME: dict[str, Any] | None = None


def _bridge() -> Any:
    if str(FUZZING_DIR) not in sys.path:
        sys.path.insert(0, str(FUZZING_DIR))
    import _bridge  # noqa: PLC0415 (depende del sys.path de arriba)

    return _bridge


def _runtime_classes() -> dict[str, Any]:
    global _RUNTIME
    if _RUNTIME is None:
        bridge = _bridge()
        bridge.bootstrap()
        from catala_runtime import (  # noqa: PLC0415
            Array,
            Bool,
            Date,
            Decimal as CatalaDecimal,
            Integer,
            Money,
            Option,
            Unit,
        )

        _RUNTIME = {
            "Array": Array,
            "Bool": Bool,
            "Date": Date,
            "Decimal": CatalaDecimal,
            "Integer": Integer,
            "Money": Money,
            "Option": Option,
            "Unit": Unit,
        }
    return _RUNTIME


class Catala:
    """Puente mínimo sobre `tests/fuzzing/_bridge.py` (no se duplica su lógica)."""

    def __init__(self, index: Index) -> None:
        self.index = index
        self._bridge = _bridge()
        self._modules: dict[tuple[str, str], Any] = {}

    def available(self) -> bool:
        return bool(self._bridge.target_available())

    def build_command(self) -> str:
        return self._bridge.build_command()

    def package_of(self, module: str) -> str:
        target = self._bridge.TARGET_DIR
        for package in (self._bridge.PACKAGE, self._bridge.CCAA_PACKAGE):
            if (target / package / f"{module}.py").is_file():
                return package
        raise GoldenError(
            f"el módulo {module} no está en {_rel(target)}; ejecuta `{self.build_command()}`"
        )

    def generated_path(self, module: str) -> Path:
        """Ruta del `.py` que `clerk build` generó para el módulo."""
        return self._bridge.TARGET_DIR / self.package_of(module) / f"{module}.py"

    def module(self, module: str) -> Any:
        package = self.package_of(module)
        return self._module(package, module)

    def _module(self, package: str, module: str) -> Any:
        key = (package, module)
        if key not in self._modules:
            if package == self._bridge.PACKAGE:
                generated = self._bridge.module(module)
            else:
                generated = self._bridge.ccaa_module(module)
            self._modules[key] = generated
        return self._modules[key]

    def function(self, scope: ScopeDecl) -> Any:
        module = self.module(scope.module)
        for name in dir(module):
            attribute = getattr(module, name)
            if not callable(attribute) or isinstance(attribute, type):
                continue
            annotations = getattr(attribute, "__annotations__", None)
            if not isinstance(annotations, dict):
                continue
            returned = annotations.get("return")
            if getattr(returned, "__name__", None) == scope.name:
                return attribute
        raise GoldenError(
            f"el backend Python no expone el *scope* {scope.name} en el módulo {scope.module}; "
            f"¿está el módulo en el `[[target]]` de clerk.toml?"
        )

    def call(self, scope: ScopeDecl, kwargs: Mapping[str, Any]) -> Any:
        try:
            inputs = getattr(self.module(scope.module), f"{scope.name}In")(**kwargs)
        except AttributeError as error:  # pragma: no cover - cambiaría el contrato de clerk
            raise GoldenError(
                f"el backend Python no expone {scope.name}In en {scope.module}: {error}"
            ) from error
        try:
            return self.function(scope)(inputs)
        except Exception as error:  # noqa: BLE001 (Conflict, NoValue, DivisionByZero…)
            detail = str(error).strip().splitlines()
            message = detail[0] if detail else type(error).__name__
            raise EvaluationError(f"{type(error).__name__}: {message[:MAX_ERROR_CHARS]}") from error


def build_value(
    type_: Type, value: Any, *, index: Index, catala: Catala, current: str, key: str, path: Path
) -> Any:
    """Valor JSON -> valor del runtime de Catala, sin redondeos ni supuestos."""
    runtime = _runtime_classes()
    if type_.kind == "optional":
        inner, present = _unwrap_optional(value, key, path)
        if not present:
            return runtime["Option"](None)
        return runtime["Option"](
            build_value(
                type_.arg, inner, index=index, catala=catala, current=current, key=key, path=path
            )
        )
    value = _unwrap_documented(value, type_, key, path)
    if type_.kind == "list":
        items = []
        for item in value:
            inner = item
            if isinstance(item, dict) and ("value" in item or "optional" in item):
                inner = item.get("value")
            items.append(
                build_value(
                    type_.arg, inner, index=index, catala=catala, current=current, key=key, path=path
                )
            )
        return runtime["Array"](items)
    if type_.kind == "money":
        amount = _as_decimal(value, key, path, type_)
        return runtime["Money"](int(amount * 100))
    if type_.kind == "decimal":
        amount = _as_decimal(value, key, path, type_)
        return runtime["Decimal"](Fraction(amount))
    if type_.kind == "integer":
        return runtime["Integer"](int(value))
    if type_.kind == "boolean":
        return runtime["Bool"](bool(value))
    if type_.kind == "date":
        year, month, day = (int(part) for part in str(value).split("-"))
        return runtime["Date"]((year, month, day))
    if type_.kind == "named":
        module = type_.module or current
        return _build_named(type_, value, index=index, catala=catala, module=module, key=key, path=path)
    raise GoldenError(f"{_rel(path)}: {key!r} con un tipo no construible: {type_}")


def _build_named(
    type_: Type,
    value: Any,
    *,
    index: Index,
    catala: Catala,
    module: str,
    key: str,
    path: Path,
) -> Any:
    name = str(type_.name)
    enum = index.enums.get((module, name))
    struct = index.structs.get((module, name))
    if enum is not None:
        if not isinstance(value, str):
            raise GoldenError(
                f"{_rel(path)}: {key!r} es la enumeración {module}.{name} y el JSON no trae una "
                f"etiqueta de texto (trae {type(value).__name__})"
            )
        with_payload = sorted(tag for tag, payload in enum.tags.items() if payload is not None)
        if with_payload:
            raise GoldenError(
                f"{_rel(path)}: {key!r}: la enumeración {module}.{name} tiene constructores con "
                f"carga ({', '.join(with_payload)}) y el runner solo construye etiquetas simples"
            )
        if value not in enum.tags:
            raise GoldenError(
                f"{_rel(path)}: {key!r}: {value!r} no es una etiqueta de {module}.{name}; las que "
                f"hay: {', '.join(sorted(enum.tags))}"
            )
        runtime = _runtime_classes()
        cls = getattr(catala.module(module), name)
        # `CatalaEnum.Code` numera sus miembros y guarda la etiqueta en `.label`, así que la
        # correspondencia se hace por etiqueta y no por nombre de atributo (que el compilador manglea:
        # `None` se convierte en `None__1`).
        label = next(member for member in cls.Code if member.label == value)
        return cls(label, runtime["Unit"]())
    if struct is not None:
        if not isinstance(value, dict):
            raise GoldenError(
                f"{_rel(path)}: {key!r} es la estructura {module}.{name} y el JSON no trae un objeto"
            )
        unknown = sorted(set(value) - set(struct.fields))
        if unknown:
            raise GoldenError(
                f"{_rel(path)}: {key!r}: {module}.{name} no tiene los campos {', '.join(unknown)}"
            )
        missing = sorted(set(struct.fields) - set(value))
        if missing:
            raise GoldenError(
                f"{_rel(path)}: {key!r}: faltan campos de {module}.{name}: {', '.join(missing)}"
            )
        cls = getattr(catala.module(module), name)
        return cls(
            **{
                field_name: build_value(
                    field_type,
                    value[field_name],
                    index=index,
                    catala=catala,
                    current=module,
                    key=f"{key}.{field_name}",
                    path=path,
                )
                for field_name, field_type in struct.fields.items()
            }
        )
    raise GoldenError(
        f"{_rel(path)}: {key!r}: {module}.{name} no es una enumeración ni una estructura de `src/`"
    )


# --------------------------------------------------------------------------- #
# Ejecución de un caso
# --------------------------------------------------------------------------- #


@dataclass
class Assertion:
    box: str
    expected: str
    actual: str
    status: str  # "pass" | "fail" | "error"
    detail: str | None = None

    def as_json(self) -> dict[str, Any]:
        payload = {
            "box": self.box,
            "expected": self.expected,
            "actual": self.actual,
            "status": self.status,
        }
        if self.detail:
            payload["detail"] = self.detail
        return payload


@dataclass
class SkippedBox:
    box: str
    instance: str
    reason: str

    def as_json(self) -> dict[str, Any]:
        return {"box": self.box, "instance": self.instance, "reason": self.reason}


@dataclass
class CaseResult:
    case: Case
    status: str
    assertions: list[Assertion]
    skipped: list[SkippedBox]
    unused_inputs: list[str]
    detail: str | None = None

    @property
    def executed(self) -> int:
        return len(self.assertions)

    def as_json(self) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "id": self.case.id,
            "file": _rel(self.case.path),
            "sha256": self.case.sha256,
            "tax_year": self.case.tax_year,
            "source_exercise": self.case.source_exercise,
            "status": self.status,
            "assertions": [item.as_json() for item in self.assertions],
            "not_executed_boxes": [item.as_json() for item in self.skipped],
        }
        if self.case.documented_keys:
            payload["documented_keys"] = sorted(self.case.documented_keys)
        if self.unused_inputs:
            payload["unused_inputs"] = sorted(self.unused_inputs)
        if self.case.execution is not None:
            payload["execution"] = {
                "status": self.case.execution["status"],
                "reason": self.case.execution["reason"],
            }
        if self.detail:
            payload["detail"] = self.detail
        return payload


def instance_inputs(
    case: Case,
) -> tuple[dict[tuple[str, str, str], dict[str, InputValue]], dict[tuple[str, str], dict[str, InputValue]]]:
    """Agrupa las entradas por invocación.

    Devuelve (entradas propias de cada variante, entradas de cada `Scope[_alias]` sin variante), de
    modo que las entradas sin variante valgan para todas las variantes del mismo *scope*.
    """
    base: dict[tuple[str, str], dict[str, InputValue]] = {}
    variants: dict[tuple[str, str, str], dict[str, InputValue]] = {}
    for item in case.inputs:
        slot = item.ref.slot
        if slot[2]:
            variants.setdefault(slot, {})[item.ref.field] = item
        else:
            base.setdefault((slot[0], slot[1]), {})[item.ref.field] = item
    return variants, base


def resolve_instance_inputs(case: Case) -> dict[tuple[str, str, str], dict[str, InputValue]]:
    """Entradas efectivas de cada invocación, con la herencia de alias y variantes."""
    variants, base = instance_inputs(case)
    slots = set(variants) | {(scope, alias, "") for scope, alias in base}
    for scope, alias in list(base):
        if alias:
            continue
        for variant_scope, variant_alias, variant in variants:
            if variant_scope == scope and variant_alias == alias:
                slots.add((scope, alias, variant))
    resolved: dict[tuple[str, str, str], dict[str, InputValue]] = {}
    for slot in slots:
        scope, alias, variant = slot
        merged: dict[str, InputValue] = {}
        merged.update(base.get((scope, ""), {}))
        if alias:
            merged.update(base.get((scope, alias), {}))
        merged.update(variants.get((scope, alias, variant), {}))
        resolved[slot] = merged
    return resolved


def run_case(case: Case, index: Index, catala: Catala | None) -> CaseResult:
    """Ejecuta un caso: cada invocación completa contra su *scope* y cada casilla al céntimo."""
    slot_inputs = resolve_instance_inputs(case)
    slots_by_ref: dict[tuple[str, str, str], list[Box]] = {}
    for box in case.boxes:
        slots_by_ref.setdefault(box.ref.slot, []).append(box)

    assertions: list[Assertion] = []
    skipped: list[SkippedBox] = []
    results: dict[tuple[str, str, str], Any] = {}
    used_inputs: set[str] = set()

    for slot in sorted(slots_by_ref):
        boxes = slots_by_ref[slot]
        scope_name, _alias, _variant = slot
        scope = index.scopes[scope_name]
        if scope.is_test:
            for box in boxes:
                skipped.append(
                    SkippedBox(
                        box=box.key,
                        instance=box.ref.instance,
                        reason=(
                            f"{scope.name} está declarado en {_rel(scope.path)}, que es un fichero de "
                            "`clerk test`: el runner solo invoca *scopes* de producción"
                        ),
                    )
                )
            continue
        provided = slot_inputs.get(slot, {})
        missing = sorted(set(scope.inputs) - set(provided))
        if missing:
            for box in boxes:
                skipped.append(
                    SkippedBox(
                        box=box.key,
                        instance=box.ref.instance,
                        reason=(
                            f"faltan {len(missing)} entradas de {scope.name}: "
                            + _short_list(missing)
                        ),
                    )
                )
            continue
        if catala is None:
            for box in boxes:
                skipped.append(
                    SkippedBox(
                        box=box.key,
                        instance=box.ref.instance,
                        reason="validación solamente (`--validate-only`)",
                    )
                )
            continue
        used_inputs.update(item.key for item in provided.values())
        try:
            kwargs = {
                f"{field}_in": build_value(
                    type_,
                    provided[field].raw,
                    index=index,
                    catala=catala,
                    current=scope.module,
                    key=provided[field].key,
                    path=case.path,
                )
                for field, type_ in scope.inputs.items()
            }
        except GoldenError as error:
            detail = f"no se pudo construir la entrada: {error}"
            for box in boxes:
                assertions.append(
                    Assertion(
                        box=box.key,
                        expected=display(box.raw),
                        actual="-",
                        status="error",
                        detail=detail,
                    )
                )
            continue
        try:
            results[slot] = catala.call(scope, kwargs)
        except EvaluationError as error:
            for box in boxes:
                assertions.append(
                    Assertion(
                        box=box.key,
                        expected=display(box.raw),
                        actual="-",
                        status="error",
                        detail=str(error),
                    )
                )
            continue

    for box in case.boxes:
        slot = box.ref.slot
        if slot not in results:
            continue
        scope = index.scopes[box.ref.scope]
        box_type = scope.outputs[box.ref.field]
        try:
            actual = exact(getattr(results[slot], box.ref.field))
            expected = expected_value(box.raw, box_type, box.key, case.path)
        except GoldenError as error:
            assertions.append(
                Assertion(
                    box=box.key,
                    expected=display(box.raw),
                    actual="-",
                    status="error",
                    detail=str(error),
                )
            )
            continue
        if actual == expected:
            status, detail = "pass", None
        else:
            status = "fail"
            detail = _difference(expected, actual)
        formatter = display_money if box_type.kind == "money" else display
        assertions.append(
            Assertion(
                box=box.key,
                expected=formatter(expected),
                actual=formatter(actual),
                status=status,
                detail=detail,
            )
        )

    if case.execution is not None and assertions:
        raise GoldenError(
            f"{_rel(case.path)}: el caso se declara documental (`execution.status = documented`) y "
            f"sin embargo ejecuta {len(assertions)} aserciones: quita la declaración o corrige el "
            "caso"
        )
    unused = sorted(item.key for item in case.inputs if item.key not in used_inputs)
    assertions.sort(key=lambda item: item.box)
    skipped.sort(key=lambda item: item.box)
    status = "pass"
    if any(item.status != "pass" for item in assertions):
        status = "fail"
    elif not assertions:
        status = "not_executed"
    elif skipped:
        status = "partial"
    return CaseResult(
        case=case,
        status=status,
        assertions=assertions,
        skipped=skipped,
        unused_inputs=unused,
    )


def _short_list(items: Sequence[str], limit: int = 6) -> str:
    if len(items) <= limit:
        return ", ".join(items)
    return ", ".join(items[:limit]) + f"… (+{len(items) - limit})"


def _difference(expected: Any, actual: Any) -> str:
    if isinstance(expected, Fraction) and isinstance(actual, Fraction):
        delta = actual - expected
        return f"diferencia {_fraction_str(delta)} ({delta.numerator}/{delta.denominator} exacto)"
    return "valor distinto"


def expected_value(raw: Any, type_: Type, key: str, path: Path) -> Any:
    """JSON -> valor exacto, con las mismas reglas que la entrada (sin float en ningún punto)."""
    if type_.kind == "optional":
        inner, present = _unwrap_optional(raw, key, path)
        if not present:
            return None
        return expected_value(inner, type_.arg, key, path)
    raw = _unwrap_documented(raw, type_, key, path)
    if type_.kind == "money":
        return Fraction(_as_decimal(raw, key, path, type_))
    if type_.kind == "decimal":
        return Fraction(_as_decimal(raw, key, path, type_))
    if type_.kind == "integer":
        return int(raw)
    if type_.kind == "boolean":
        return bool(raw)
    if type_.kind == "date":
        return str(raw)
    if type_.kind == "named":
        return str(raw)
    raise GoldenError(f"{_rel(path)}: {key!r} con un tipo no comparable: {type_}")


# --------------------------------------------------------------------------- #
# Informe
# --------------------------------------------------------------------------- #


def build_report(
    results: Sequence[CaseResult],
    *,
    target_available: bool,
    require_all: bool,
    stale_target: Sequence[str] = (),
) -> dict[str, Any]:
    """Informe canónico: ordenado, sin reloj y con los importes como cadenas exactas.

    El estado del informe distingue **ejecución parcial** de **ejecución completa**:

    - `pass`: todos los casos ejecutados, ninguna casilla sin ejecutar y ninguna casilla
      documental. Es el único estado que se puede leer como «este runner no dejó nada atrás».
    - `partial`: no hay ningún fallo, pero faltan casillas por comparar (casillas sin ejecutar o
      documentales) o algún caso no se ejecutó. El código de salida sigue siendo 0 porque es un
      resultado informativo, no una puerta.
    - `fail`: hay una aserción fallida, un caso obligatorio sin aserciones o `--require-all` con
      omisiones.

    `documented_keys` (las `derived_boxes` y `unasserted_boxes` del caso) **no** son aserciones
    ejecutadas: son cifras transcritas o prose. Por eso cuentan como omisión en `partial` y
    `--require-all` las exige resueltas, en vez de darlas por verificadas.
    """
    ordered = sorted(results, key=lambda item: item.case.id)
    passed = sum(1 for result in ordered for item in result.assertions if item.status == "pass")
    failed = sum(1 for result in ordered for item in result.assertions if item.status != "pass")
    skipped = sum(len(result.skipped) for result in ordered)
    documented = sum(len(result.case.documented_keys) for result in ordered)
    executed = sum(1 for result in ordered if result.assertions)
    not_executed_cases = [result.case.id for result in ordered if not result.assertions]
    exit_code = EXIT_OK
    if failed:
        exit_code = EXIT_FAIL
    for result in ordered:
        if not result.assertions and result.case.execution is None:
            exit_code = EXIT_FAIL
    if require_all and (skipped or documented or not_executed_cases):
        exit_code = EXIT_FAIL
    if require_all and stale_target:
        exit_code = EXIT_FAIL
    if exit_code == EXIT_OK and (skipped or documented or not_executed_cases or stale_target):
        status = "partial"
    else:
        status = "pass" if exit_code == EXIT_OK else "fail"
    report = {
        "schema_version": REPORT_SCHEMA_VERSION,
        "runner": REPORT_RUNNER,
        "golden_dir": _rel(GOLDEN_DIR),
        "target": {
            "available": target_available,
            "stale": list(stale_target),
        },
        "require_all": require_all,
        "cases": [result.as_json() for result in ordered],
        "totals": {
            "cases": len(ordered),
            "cases_executed": executed,
            "cases_not_executed": len(ordered) - executed,
            "assertions": passed + failed,
            "passed": passed,
            "failed": failed,
            "not_executed_boxes": skipped,
            "documented_boxes": documented,
            "cases_not_executed_ids": not_executed_cases,
        },
        "status": status,
        "exit_code": exit_code,
    }
    return report


def render_summary(report: Mapping[str, Any]) -> str:
    totals = report["totals"]
    lines = [
        f"golden AEAT: {totals['cases']} casos, {totals['assertions']} aserciones, "
        f"{totals['cases_executed']} ejecutados, {totals['not_executed_boxes']} casillas sin ejecutar"
    ]
    for case in report["cases"]:
        assertions = case["assertions"]
        if case["status"] == "not_executed":
            reason = case.get("execution", {}).get("reason", "sin `execution` declarado")
            lines.append(f"  --   {case['id']}: 0 aserciones — {reason}")
        else:
            lines.append(f"  {case['status']:<4} {case['id']}: {len(assertions)} aserciones")
        for assertion in assertions:
            if assertion["status"] == "pass":
                continue
            lines.append(
                f"       {assertion['status']}: {assertion['box']}: esperado "
                f"{assertion['expected']}, obtenido {assertion['actual']}"
                + (f" ({assertion['detail']})" if assertion.get("detail") else "")
            )
        groups: dict[str, list[str]] = {}
        reasons: dict[str, str] = {}
        for skipped in case["not_executed_boxes"]:
            groups.setdefault(skipped["instance"], []).append(skipped["box"])
            reasons[skipped["instance"]] = skipped["reason"]
        for instance in sorted(groups):
            boxes = groups[instance]
            lines.append(
                f"       no ejecutadas {len(boxes)} de {instance}: {reasons[instance]}"
            )
    totals = report["totals"]
    stale = report["target"].get("stale") or []
    if stale:
        lines.append(
            "AVISO - backend Python más viejo que su fuente (vuelve a ejecutar `clerk build`): "
            + ", ".join(stale)
        )
    if report["status"] == "partial":
        lines.append(
            f"resultado: partial (código {report['exit_code']}) — "
            f"{totals['not_executed_boxes']} casilla(s) sin ejecutar, "
            f"{totals['documented_boxes']} documental(es), "
            f"{len(totals['cases_not_executed_ids'])} caso(s) sin ejecutar. "
            "No es una ejecución completa: la Wave Gate 3 sigue pendiente."
        )
        return "\n".join(lines)
    lines.append(f"resultado: {report['status']} (código {report['exit_code']})")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #


def golden_files(golden_dir: Path = GOLDEN_DIR) -> list[Path]:
    if not golden_dir.is_dir():
        raise GoldenError(f"no existe {golden_dir}")
    files = sorted(path for path in golden_dir.glob("*.json") if not path.name.startswith("schema"))
    if not files:
        raise GoldenError(f"{_rel(golden_dir)} no tiene ningún caso `*.json`")
    return files


def stale_modules(cases: Sequence[Case], index: Index, catala: "Catala") -> list[str]:
    """Módulos cuyo Python compilado es más viejo que su `.catala_en.md`.

    `clerk build` no deja constancia de a qué commit corresponde `_target/python`, así que la única
    medida disponible es la de tiempos: si el artefacto se generó antes que la fuente, el runner
    estaría comparando el caso contra una versión anterior del modelo y las cifras no valdrían. Se
    informa por nombre en vez de suponer que el backend está al día.
    """
    stale: list[str] = []
    seen: set[str] = set()
    for case in cases:
        for scope_name in sorted({box.ref.scope for box in case.boxes}):
            scope = index.scopes[scope_name]
            module = scope.module
            if module in seen:
                continue
            seen.add(module)
            try:
                generated = catala.generated_path(module)
            except GoldenError:
                stale.append(f"{module} (sin artefacto)")
                continue
            source = Path(scope.path)
            if not source.is_file():
                continue
            if generated.stat().st_mtime + 1 < source.stat().st_mtime:
                stale.append(module)
    return sorted(stale)


def select_cases(paths: Iterable[Path], wanted: Sequence[str], index: Index) -> list[Case]:
    cases = [load_case(path, index) for path in paths]
    if not wanted:
        return cases
    by_id = {case.id: case for case in cases}
    by_name = {case.path.name: case for case in cases}
    by_stem = {case.path.stem: case for case in cases}
    selected: list[Case] = []
    for want in wanted:
        found = by_id.get(want) or by_name.get(want) or by_stem.get(want)
        if found is None:
            raise GoldenError(
                f"no hay ningún caso {want!r}; disponibles: {', '.join(sorted(by_id))}"
            )
        if found not in selected:
            selected.append(found)
    return selected


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="run_golden_aeat.py",
        description="Ejecuta los golden cases AEAT de tests/golden_aeat/ contra el backend Python.",
    )
    parser.add_argument("--case", action="append", default=[], metavar="ID",
                        help="ejecuta solo este caso (id, nombre de fichero o sin `.json`); repetible")
    parser.add_argument("--golden-dir", type=Path, default=GOLDEN_DIR,
                        help=f"directorio de casos (por defecto {_rel(GOLDEN_DIR)})")
    parser.add_argument("--report", type=Path, default=None,
                        help="escribe el informe JSON en esta ruta")
    parser.add_argument("--json", action="store_true",
                        help="escribe el informe JSON en la salida estándar en lugar del resumen")
    parser.add_argument("--require-all", action="store_true",
                        help="falla si alguna casilla del caso no se ha podido ejecutar")
    parser.add_argument("--validate-only", action="store_true",
                        help="valida esquema y resolución sin ejecutar ningún *scope*")
    parser.add_argument("--list", action="store_true", help="lista los casos y termina")
    args = parser.parse_args(argv)

    try:
        index = load_index()
        paths = golden_files(args.golden_dir.resolve())
        cases = select_cases(paths, args.case, index)
        if args.list:
            for case in sorted(cases, key=lambda item: item.id):
                print(f"{case.id}\t{_rel(case.path)}\t{case.tax_year}/{case.source_exercise}")
            return EXIT_OK

        catala: Catala | None = None
        if not args.validate_only:
            candidate = Catala(index)
            if not candidate.available():
                raise GoldenError(
                    "no hay backend Python de `clerk build` en `_target/python`; ejecuta "
                    f"`{candidate.build_command()}` o usa `--validate-only`"
                )
            catala = candidate

        stale: list[str] = []
        if catala is not None:
            stale = stale_modules(cases, index, catala)
        results = [run_case(case, index, catala) for case in cases]
        report = build_report(
            results,
            target_available=catala is not None,
            require_all=args.require_all,
            stale_target=stale,
        )
    except GoldenError as error:
        print(f"run_golden_aeat: {error}", file=sys.stderr)
        return EXIT_SCHEMA

    if args.report is not None:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(
            json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(render_summary(report))
    return int(report["exit_code"])


if __name__ == "__main__":
    sys.exit(main())
