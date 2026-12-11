#!/usr/bin/env python3
"""Generador automático del fuzzing de la capa autonómica (`docs/PLAN.md` §3.E).

Escribir a mano las estrategias y los invariantes de `Hypothesis` de los ~150 módulos de
la Oleada 2B no escala: cada ticket nuevo añade un `test_*` y una estrategia por *scope* en
`tests/fuzzing/test_invariants.py` y `tests/fuzzing/strategies.py`. Este script genera el
mismo tipo de test a partir de la **única fuente de verdad** que ya existe:

- las declaraciones `scope`, `structure` y `enumeration` de los bloques `catala-metadata`
  de cada módulo implementado de `src/ccaa/2026/<ccaa>/` (se leen con el mismo analizador
  que `scripts/generate_symbol_index.py`, sin depender del compilador de Catala), y
- los umbrales de frontera (`boundary_thresholds`) y las `edge_classes` que el Planner
  congeló en `docs/wave2_backlog/<ccaa>.json`.

Para cada *scope* con entradas emite un test `@given(...)` que construye la estructura
`<Scope>In` del paquete `ccaa_2026` con `_bridge.ccaa_module(...)` y comprueba los
invariantes universales de la capa autonómica. Cobertura por tipo de entrada:

| Tipo de entrada | Qué sortea |
| :--- | :--- |
| `money` | con signo (`signed_money`): umbrales del ticket ±1 céntimo, `0`, céntimos sueltos, negativos y hasta 500.000 € |
| `integer` | `-1`, `0`, `1`, `2`, `3`, las edades que son umbral (3, 18, 25, 35, 40, 65, 75), los contadores de reparto (183, 365, 366) y hasta 400 |
| `decimal` | negativos, `0`, fracciones, `1`, los tipos del ticket y valores **mayores que `1.0`** |
| `boolean` | `Bool(True)` y `Bool(False)` |
| `date` | 29-02, 31-12 (el devengo), 01-01, las fronteras de edad y las fechas de contrato de los arts. autonómicos |
| `enumeration` | todas las variantes del paquete (`FilingMode`, `DisabilityLevel`) y las propias del módulo, construidas como `(code, Unit())` |
| `optional of t` | `Option(None)` y el sorteo de `t` |
| `list of t` | listas vacía, de un elemento y de hasta tres, como `Array` |
| `structure` | sus campos `data`, resolviendo los tipos compartidos (`Minimo_personal.Descendant`, `Period`) |

Invariantes que se comprueban en todas las salidas monetarias:

1. **Cero `ConflictError`, cero `DivisionByZero`, cero `NoValue`**: el *scope* se invoca sin
   capturar excepciones, así que cualquiera de las tres hace fallar el test con el
   contraejemplo que encoge `Hypothesis`.
2. **Ninguna deducción, cuota o mínimo negativo**: toda salida `*_deduction`, `*_gross_tax`,
   `*_net_tax_liability` o `*_allowance` es `>= 0` (ADR 003 §4.1 y ADR 004 §9). Se excluyen
   los ajustes con signo explícito (`*_adjustment`, p. ej. `regional_allowance_adjustment`),
   que existen para minorar o incrementar el mínimo y pueden ser negativos por diseño.

Solo se generan los *scope* **implementados**: un módulo que únicamente tiene la
`catala-metadata` congelada (el esqueleto que crea `scripts/wire_wave2.py`) no se fuzzea,
porque su backend solo lanza `NoValue` —no hay ley que comprobar— y se informa como omitido.
`--include-skeletons` los incluye igualmente.

Uso:

    python3 scripts/generate_ccaa_fuzzing.py --ccaa galicia --out /tmp/test_galicia.py
    python3 scripts/generate_ccaa_fuzzing.py --list            # módulos, scopes y tipos
    python3 scripts/generate_ccaa_fuzzing.py --help

El fichero generado importa `_bridge`, así que se ejecuta con `tests/fuzzing` en
`sys.path` (o copiándolo allí) y los mismos perfiles de siempre:

    QUOD_FUZZ_PROFILE=fast python3 -m pytest <fichero> -q -n auto

El test generado **no** entra en `_TESTS_BY_SHARD` de `tests/fuzzing/conftest.py` (esa
tabla la mantiene el Integrador), por lo que se ejecuta en su propio directorio de pytest;
el propio fichero fija `max_examples` desde `QUOD_FUZZ_PROFILE`/`QUOD_FUZZ_EXAMPLES` y
`database=None` para no escribir en el árbol de trabajo.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_symbol_index  # noqa: E402  (hermano del script, no un paquete)

ROOT = Path(__file__).resolve().parents[1]
CCAA_DIR = "src/ccaa/2026/"
BACKLOG_DIR = Path("docs") / "wave2_backlog"
BACKLOG_SCHEMA = "schema.json"

# Bloques de implementación (nunca `catala-metadata`) y secciones de cada *scope* dentro
# de ellos: un *scope* sin `definition`, `rule`, `exception` ni `label` es un esqueleto que
# solo publica la `catala-metadata` congelada y cuyo backend lanza `NoValue`.
IMPLEMENTATION_BLOCK_RE = re.compile(r"^```catala[ \t]*\n(.*?)^```[ \t]*$", re.MULTILINE | re.DOTALL)
SCOPE_SECTION_RE = re.compile(r"^scope\s+([A-Za-z0-9_.]+)\s*:\s*$", re.MULTILINE)
IMPLEMENTATION_LINE_RE = re.compile(r"^\s*(?:definition|rule|exception|label)\b", re.MULTILINE)

# Salidas monetarias que nunca pueden ser negativas y los ajustes que sí llevan signo.
NON_NEGATIVE_SUFFIXES = ("_deduction", "_gross_tax", "_net_tax_liability", "_allowance")
SIGNED_OUTPUT_MARKERS = ("_adjustment",)

# Fronteras de importe propias de la capa autonómica: topes de las deducciones de los
# decretos y leyes de cada comunidad, más los importes redondos de las bases.
LEGAL_THRESHOLDS_CENTS = (
    0,
    1,
    99,
    100,
    101,
    199_900,
    200_000,
    200_100,
    215_000,
    280_000,
    300_000,
    340_000,
    400_000,
    450_000,
    500_000,
    555_000,
    660_000,
    900_000,
    1_000_000,
    1_200_000,
    1_500_000,
    1_980_000,
    2_000_000,
    2_400_000,
    3_000_000,
    4_000_000,
    6_000_000,
    9_000_000,
    12_000_000,
    24_000_000,
    30_000_000,
)
INTEGER_THRESHOLDS = (
    -1,
    0,
    1,
    2,
    3,
    4,
    5,
    17,
    18,
    24,
    25,
    29,
    30,
    34,
    35,
    39,
    40,
    64,
    65,
    66,
    74,
    75,
    76,
    183,
    365,
    366,
)
AGE_THRESHOLDS = (0, 2, 3, 16, 17, 18, 24, 25, 29, 30, 34, 35, 39, 40, 64, 65, 66, 74, 75, 76, 99)


# Estructuras que vienen del runtime de Catala (`libcatala`, no de `src/`).
STDLIB_STRUCTURES = {"Period": ("Period_en", "Period"), "Period_en.Period": ("Period_en", "Period")}


class Unsupported(Exception):
    """Una entrada del *scope* no se puede sortear (tipo sin resolver o desconocido)."""


@dataclass(frozen=True)
class Boundaries:
    """Fronteras congeladas por el Planner para un módulo (`docs/wave2_backlog`)."""

    money_cents: tuple[int, ...] = ()
    rates: tuple[tuple[int, int], ...] = ()
    edge_classes: tuple[str, ...] = ()


@dataclass
class Registry:
    """Índice de módulos de `src/`: nombres de módulo y símbolos por nombre simple."""

    modules: dict[str, generate_symbol_index.Module] = field(default_factory=dict)

    @classmethod
    def build(cls, root: Path) -> "Registry":
        return cls({module.name: module for module in generate_symbol_index.collect_modules(root)})

    def module(self, name: str) -> generate_symbol_index.Module | None:
        return self.modules.get(name)

    def find(
        self, name: str, kind: str, preferred: str | None = None
    ) -> tuple[generate_symbol_index.Module | None, object | None]:
        """Símbolo por nombre simple o cualificado (`Modulo.Simbolo`).

        `preferred` es el módulo desde el que se resuelve: un nombre sin cualificar se busca
        primero ahí (es el ámbito de Catala) y después en el resto de `src/`.
        """
        module_name, _, bare = name.rpartition(".")
        if module_name:
            module = self.module(module_name)
            return module, _symbols(module, kind).get(bare) if module else None
        if preferred and preferred in self.modules:
            found = _symbols(self.modules[preferred], kind).get(bare)
            if found is not None:
                return self.modules[preferred], found
        for module in self.modules.values():
            found = _symbols(module, kind).get(bare)
            if found is not None:
                return module, found
        return None, None


def _symbols(module: generate_symbol_index.Module, kind: str) -> dict[str, object]:
    if module is None:
        return {}
    if kind == "structure":
        return {structure.name: structure for structure in module.structures}
    return {enumeration.name: enumeration for enumeration in module.enumerations}


# --------------------------------------------------------------------------- #
# Metadatos del Planner (`docs/wave2_backlog/<ccaa>.json`)
# --------------------------------------------------------------------------- #

MONEY_THRESHOLD_RE = re.compile(r"^\$\s*(?P<amount>[\d.,]+)$")
RATE_THRESHOLD_RE = re.compile(r"^(?P<amount>\d+(?:[.,]\d+)?)\s*%$")


def _split_amount(text: str, *, decimal_point: bool) -> tuple[str, str]:
    """Separa parte entera y decimales de un importe escrito en cualquiera de los dos formatos.

    El backlog mezcla los dos: los importes van en formato inglés (`$12,985.35`, con `,` de
    millar y `.` decimal) y los tipos en formato español (`11,65 %`, con `,` decimal). Se
    decide por el último separador que aparece; con un solo `.` y sin `,`, `decimal_point`
    dice si es decimal (`9.5 %`) o separador de millar (`12.985 €`).
    """
    cleaned = text.strip().replace(" ", "")
    if "," in cleaned and "." in cleaned:
        decimal_separator = "," if cleaned.rfind(",") > cleaned.rfind(".") else "."
    elif "," in cleaned:
        decimal_separator = ","
    elif "." in cleaned and decimal_point:
        decimal_separator = "."
    elif "." in cleaned and len(cleaned.rsplit(".", 1)[1]) != 3:
        # `$280.00` son céntimos; `$1.234` es separador de millar (tres dígitos detrás).
        decimal_separator = "."
    else:
        # Sin decimales: cualquier `.` que quede es separador de millar.
        whole, _, fraction = cleaned.partition(",")
        return whole.replace(".", ""), fraction
    whole, _, fraction = cleaned.rpartition(decimal_separator)
    return whole.replace(".", "").replace(",", ""), fraction


def parse_money_threshold(text: str) -> int | None:
    """«$12,985.35» → 1.298.535 céntimos; «$3.000» se lee como 3.000 euros."""
    match = MONEY_THRESHOLD_RE.match(text.strip())
    if match is None:
        return None
    whole, fraction = _split_amount(match.group("amount"), decimal_point=False)
    return int(whole) * 100 + int((fraction + "00")[:2])


def parse_rate_threshold(text: str) -> tuple[int, int] | None:
    """«11,65 %» → (1165, 10000): la fracción exacta que se compara en `decimal`."""
    match = RATE_THRESHOLD_RE.match(text.strip())
    if match is None:
        return None
    whole, fraction = _split_amount(match.group("amount"), decimal_point=True)
    numerator = int(f"{whole}{fraction}") if fraction else int(whole)
    return numerator, 100 * 10 ** len(fraction)


def load_backlog(root: Path) -> dict[str, Boundaries]:
    """Fronteras y `edge_classes` por módulo, leídas de los fragmentos del Planner."""
    money: dict[str, set[int]] = {}
    rates: dict[str, set[tuple[int, int]]] = {}
    edges: dict[str, set[str]] = {}
    directory = root / BACKLOG_DIR
    if not directory.is_dir():
        return {}
    for path in sorted(directory.glob("*.json")):
        if path.name == BACKLOG_SCHEMA:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for ticket in data.get("tickets") or []:
            module_name = ticket.get("module_name")
            if not module_name:
                continue
            for threshold in ticket.get("boundary_thresholds") or []:
                cents = parse_money_threshold(threshold)
                if cents is not None:
                    money.setdefault(module_name, set()).add(cents)
                    continue
                rate = parse_rate_threshold(threshold)
                if rate is not None:
                    rates.setdefault(module_name, set()).add(rate)
                    continue
            edges.setdefault(module_name, set()).update(ticket.get("edge_classes") or [])
    return {
        module_name: Boundaries(
            money_cents=tuple(sorted(money.get(module_name, ()))),
            rates=tuple(sorted(rates.get(module_name, ()))),
            edge_classes=tuple(sorted(edges.get(module_name, ()))),
        )
        for module_name in sorted(set(money) | set(rates) | set(edges))
    }


# --------------------------------------------------------------------------- #
# Generación del código
# --------------------------------------------------------------------------- #


def snake(name: str) -> str:
    """`GaliciaGrossTax` → `galicia_gross_tax` (el nombre con el que lo publica clerk)."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def _normalize_type(type_expr: str) -> str:
    """Tipo sin espacios de más (`list of  money` → `list of money`)."""
    return " ".join(type_expr.split())


def _dates(accrual_year: int) -> tuple[tuple[int, int, int], ...]:
    """Fechas de frontera: 29-02, 31-12 (devengo), 01-01, edades y contratos."""
    values = {
        (accrual_year, 12, 31),
        (accrual_year, 1, 1),
        (accrual_year, 6, 15),
        (2024, 2, 29),
        (1960, 2, 29),
        (2018, 6, 15),
        (2003, 1, 1),
        (2003, 1, 2),
        (2002, 12, 31),
    }
    for age in AGE_THRESHOLDS:
        for month, day in ((1, 1), (6, 15), (12, 31)):
            values.add((accrual_year - age, month, day))
    return tuple(sorted(value for value in values if _valid_date(value)))


def _valid_date(value: tuple[int, int, int]) -> bool:
    year, month, day = value
    if month != 2 or day != 29:
        return True
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


class Generator:
    """Emite un módulo de pytest/Hypothesis para los *scope* de un conjunto de módulos."""

    def __init__(
        self,
        registry: Registry,
        boundaries: dict[str, Boundaries],
        *,
        accrual_year: int = 2026,
        include_skeletons: bool = False,
    ):
        self.registry = registry
        self.boundaries = boundaries
        self.accrual_year = accrual_year
        self.include_skeletons = include_skeletons
        self.helpers: dict[str, str] = {}
        self.imported: set[str] = set()
        self.skipped: list[str] = []
        # Scopes con implementación real por módulo (`catala-metadata` no cuenta).
        self.implemented: dict[str, set[str]] = {}
        self.generated: list[str] = []
        self._building: set[str] = set()

    # -- tipos ------------------------------------------------------------- #

    def strategy(self, type_expr: str, module_name: str) -> str:
        type_expr = _normalize_type(type_expr)
        if type_expr.startswith("list of "):
            inner = self.strategy(type_expr[len("list of ") :], module_name)
            return f"st.lists({inner}, max_size=3).map(Array)"
        if type_expr.startswith("optional of "):
            inner = self.strategy(type_expr[len("optional of ") :], module_name)
            return f"st.one_of(st.none(), {inner}).map(Option)"
        if type_expr == "money":
            return "signed_money(extra)"
        if type_expr == "integer":
            return "bounded_integer()"
        if type_expr == "decimal":
            return "fraction(rates)"
        if type_expr == "boolean":
            return "st.booleans().map(Bool)"
        if type_expr == "date":
            return "boundary_date()"

        if type_expr in STDLIB_STRUCTURES:
            return self._stdlib_structure(type_expr)

        module, structure = self.registry.find(type_expr, "structure", module_name)
        if structure is not None:
            return f"{self._structure_function(module.name, structure.name)}(extra, rates)"

        module, enumeration = self.registry.find(type_expr, "enumeration", module_name)
        if enumeration is not None:
            return self._enum_strategy(module.name, enumeration)

        raise Unsupported(f"tipo sin resolver: {type_expr!r}")

    def _stdlib_structure(self, type_expr: str) -> str:
        """Estructura del runtime de Catala (no está en `src/`, se emite su sorteo)."""
        module_name, structure_name = STDLIB_STRUCTURES[type_expr]
        key = f"_{snake(module_name)}_{snake(structure_name)}"
        if key not in self.helpers:
            self.imported.add(module_name)
            self.helpers[key] = (
                f"def {key}(extra=(), rates=()):\n"
                f'    """`{module_name}.{structure_name}`: ventana que acota la cohabitación."""\n'
                f"    return st.builds(\n"
                f"        {module_name}.{structure_name},\n"
                f"        begin=boundary_date(),\n"
                f"        end=st.just(ACCRUAL_DATE),\n"
                f"    )\n"
            )
        return f"{key}(extra, rates)"

    def _enum_strategy(self, module_name: str, enumeration) -> str:
        self.imported.add(module_name)
        payloads = {variant.name: variant.payload for variant in enumeration.variants if variant.payload}
        if not payloads:
            return f"enum_of({module_name}.{enumeration.name})"
        parts = []
        for name, payload in sorted(payloads.items()):
            parts.append(f"{name!r}: {self.strategy(payload, module_name)}")
        return f"enum_of({module_name}.{enumeration.name}, {{{', '.join(parts)}}})"

    def _structure_function(self, module_name: str, structure_name: str) -> str:
        key = f"_{snake(module_name)}_{snake(structure_name)}"
        if key in self.helpers:
            return key
        if key in self._building:
            raise Unsupported(f"estructura recursiva: {module_name}.{structure_name}")
        module = self.registry.module(module_name)
        structure = _symbols(module, "structure")[structure_name]
        self._building.add(key)
        self.imported.add(module_name)
        fields = [
            f"        {item.name}={self.strategy(item.type, module_name)},"
            for item in sorted(structure.data, key=lambda item: item.name)
        ]
        body = "\n".join(fields) if fields else "        # sin campos `data`"
        source = (
            f"def {key}(extra=(), rates=()):\n"
            f'    """`{module_name}.{structure_name}` con las fronteras del módulo."""\n'
            f"    return st.builds(\n"
            f"        {module_name}.{structure_name},\n"
            f"{body}\n"
            f"    )\n"
        )
        self._building.discard(key)
        self.helpers[key] = source
        return key

    # -- scopes ------------------------------------------------------------ #

    def scope_inputs(self, module, scope) -> str:
        function = f"_{snake(module.name)}_{snake(scope.name)}_in"
        if function in self.helpers:
            return function
        self.imported.add(module.name)
        # `clerk` renombra cada entrada del *scope* con el sufijo `_in` en la estructura
        # `<Scope>In` del backend Python (`taxpayer_birth_date` → `taxpayer_birth_date_in`);
        # los campos de las estructuras (`data`) conservan su nombre.
        fields = [
            f"        {item.name}_in={self.strategy(item.type, module.name)},"
            for item in sorted(scope.inputs, key=lambda item: item.name)
        ]
        body = "\n".join(fields) if fields else "        # el scope no tiene entradas"
        self.helpers[function] = (
            f"def {function}(extra=(), rates=()):\n"
            f'    """Entradas de `{module.name}.{scope.name}`."""\n'
            f"    return st.builds(\n"
            f"        {module.name}.{scope.name}In,\n"
            f"{body}\n"
            f"    )\n"
        )
        return function

    def render_module(self, module, implemented: set[str] | None = None) -> list[str]:
        """Bloque de constantes y tests de un módulo de `ccaa_2026`."""
        self.implemented[module.name] = set() if implemented is None else implemented
        boundaries = self.boundaries.get(module.name, Boundaries())
        upper = snake(module.name).upper()
        lines = [
            f"# --------------------------------------------------------------------------- #",
            f"# {module.name} — `{module.path}`",
        ]
        if boundaries.edge_classes:
            lines.append(f"# edge_classes del ticket: {', '.join(boundaries.edge_classes)}")
        lines.append(f"# --------------------------------------------------------------------------- #")
        lines.append("")
        lines.append(f"{upper}_MONEY = ({_tuple(boundaries.money_cents)})")
        lines.append(f"{upper}_RATES = ({_rates_tuple(boundaries.rates)})")
        lines.append("")

        tests: list[str] = []
        implemented = None if self.include_skeletons else self.implemented.get(module.name, set())
        for scope in module.scopes:
            if implemented is not None and scope.name not in implemented:
                self.skipped.append(
                    f"{module.name}.{scope.name}: esqueleto sin implementar (solo `catala-metadata`)"
                )
                continue
            try:
                function = self.scope_inputs(module, scope)
            except Unsupported as error:
                self.skipped.append(f"{module.name}.{scope.name}: {error}")
                continue
            tests.extend(self._render_test(module, scope, function, upper))
            self.generated.append(f"{module.name}.{scope.name}")
        if not tests:
            self.skipped.append(f"{module.name}: ningún *scope* con entradas sorteables")
        return lines + tests

    def _render_test(self, module, scope, function: str, upper: str) -> list[str]:
        outputs = sorted(scope.outputs, key=lambda item: item.name)
        assertions: list[str] = []
        notes: list[str] = []
        for output in outputs:
            if output.type.split()[-1] != "money":
                continue
            if any(marker in output.name for marker in SIGNED_OUTPUT_MARKERS):
                notes.append(f"    # `{output.name}` es un ajuste con signo: puede ser negativo.")
                continue
            if any(output.name.endswith(suffix) for suffix in NON_NEGATIVE_SUFFIXES):
                assertions.append(f"    assert int(result.{output.name}) >= 0")
        docstring = (
            f'    """`{scope.name}`: ninguna deducción, cuota ni mínimo negativo.\n\n'
            f"    Un `Conflict`, un `DivisionByZero` o un `NoValue` no se capturan: hacen fallar\n"
            f"    el test con el contraejemplo encogido, que es la invariante «cero\n"
            f'    `ConflictError`» del ticket.\n    """\n'
            if assertions
            else f'    """`{scope.name}`: el *scope* se evalúa sin `Conflict`, `DivisionByZero` ni `NoValue`.\n\n'
            f'    No publica ninguna salida monetaria acotada por nombre, así que la única\n'
            f'    invariante es que la evaluación no lance el runtime.\n    """\n'
        )
        call = f"{module.name}.{snake(scope.name)}(inputs)"
        body = [*notes, *assertions]
        lines = [
            f"@given({function}({upper}_MONEY, {upper}_RATES))",
            "@settings(",
            "    max_examples=EXAMPLES,",
            "    deadline=None,",
            "    suppress_health_check=HEALTH_CHECKS,",
            "    database=None,",
            ")",
            f"def test_{snake(module.name)}_{snake(scope.name)}(inputs):",
            *docstring.rstrip("\n").splitlines(),
            f"    result = {call}" if body else f"    {call}",
            *body,
            "",
            "",
        ]
        return lines

    # -- fichero ----------------------------------------------------------- #

    def render(self, modules: list, implemented: dict[str, set[str]] | None = None) -> str:
        implemented = implemented or {}
        blocks = [
            self.render_module(module, implemented.get(module.name, set())) for module in modules
        ]
        imports = "\n".join(
            f"{name} = _bridge.ccaa_module({name!r})" for name in sorted(self.imported)
        )
        header = HEADER.format(
            imports=imports,
            accrual_year=self.accrual_year,
            dates=_tuple_of_dates(_dates(self.accrual_year)),
            integer_thresholds=_tuple(INTEGER_THRESHOLDS),
            legal_thresholds=_tuple(LEGAL_THRESHOLDS_CENTS),
            non_negative=", ".join(repr(suffix) for suffix in NON_NEGATIVE_SUFFIXES),
            signed=", ".join(repr(marker) for marker in SIGNED_OUTPUT_MARKERS),
        )
        helpers = "\n\n".join(source.rstrip("\n") for source in self.helpers.values())
        module_blocks = "\n".join("\n".join(block) for block in blocks).rstrip()
        return f"{header.rstrip()}\n\n\n{helpers}\n\n\n{module_blocks}\n"


def _wrap(items: list[str], width: int = 88) -> str:
    """Contenido de una tupla en formato Python, de una línea o partido por longitud."""
    if not items:
        return ""
    rendered = ", ".join(items)
    if len(rendered) <= width:
        # La coma final solo hace falta en la tupla de un elemento.
        return f"{rendered}, " if len(items) == 1 else f"{rendered}"
    lines: list[str] = []
    current = ""
    for item in items:
        candidate = f"{current}{item}, "
        if current and len(candidate) > width:
            lines.append(f"    {current.rstrip()}")
            current = f"{item}, "
        else:
            current = candidate
    if current:
        lines.append(f"    {current.rstrip()}")
    return "\n" + "\n".join(lines) + "\n"


def _tuple(values) -> str:
    """Tupla de enteros en formato Python, en varias líneas si es larga."""
    return _wrap([f"{value}" for value in values])


def _rates_tuple(rates: tuple[tuple[int, int], ...]) -> str:
    return _wrap([f"Decimal({numerator}, {denominator})" for numerator, denominator in rates])


def _tuple_of_dates(dates: tuple[tuple[int, int, int], ...]) -> str:
    return _wrap([f"Date(({year}, {month}, {day}))" for year, month, day in dates])


HEADER = '''"""Fuzzing automático de la capa autonómica de Quod — **generado, no editar a mano**.

Generado con `python3 scripts/generate_ccaa_fuzzing.py` a partir de las declaraciones
`catala-metadata` de `src/ccaa/2026/` y de los umbrales de `docs/wave2_backlog/*.json`.
Regenerar tras cualquier cambio de interfaz; el fichero no se versiona como test fijo.

Estrategias (una sola fuente para todos los módulos):

- `money` con signo: fronteras legales ±1 céntimo, las del ticket, `0`, negativos y hasta
  500.000 €.
- `integer` en `-1`, `0`, `1`, `2`, `3`, las edades que son umbral de la ley y los
  contadores de reparto (183, 365, 366).
- `decimal` en negativos, fracciones, `1`, los tipos del ticket y valores mayores que `1.0`.
- `boolean`, `date` (29-02, 31-12, 01-01 y las fronteras de edad), `optional`, listas vacías,
  de un elemento y de hasta tres, y todas las variantes de cada enumeración del paquete
  `ccaa_2026` (`FilingMode`, `DisabilityLevel` y las propias del módulo).

Invariantes universales: el *scope* se llama sin capturar excepciones —un `Conflict`, un
`DivisionByZero` o un `NoValue` hacen fallar el test con su contraejemplo— y toda salida
monetaria `*_deduction`, `*_gross_tax`, `*_net_tax_liability` o `*_allowance` es `>= 0`,
salvo los ajustes con signo explícito (`*_adjustment`).

Ejecución (con `clerk build` hecho):

    QUOD_FUZZ_PROFILE=fast python3 -m pytest <este fichero> -q -n auto
"""

from __future__ import annotations

import os

import hypothesis.strategies as st
import pytest
from hypothesis import HealthCheck, given, settings

import _bridge

if not _bridge.target_available():
    pytest.skip(
        f"Falta `_target/python`; ejecuta `{{_bridge.build_command()}}` antes del fuzzing.",
        allow_module_level=True,
    )

# `_bridge.bootstrap()` deja el runtime (`catala_runtime`) y los módulos compartidos en
# `sys.path`; sin él el fichero generado solo funciona dentro de `tests/fuzzing/`, donde
# ya lo hace el `pytest_configure` del conftest.
_bridge.bootstrap()

from catala_runtime import Array, Bool, Date, Decimal, Integer, Money, Option, Unit  # noqa: E402

{imports}

# Perfil de Hypothesis: los mismos tres de `tests/fuzzing/conftest.py`, aplicados aquí para
# que el fichero generado corra también fuera de `tests/fuzzing/` (donde no hay conftest).
PROFILE_EXAMPLES = {{"default": 10_000, "ci": 1_500, "fast": 200}}
PROFILE = (
    os.environ.get("QUOD_FUZZ_PROFILE") or os.environ.get("HYPOTHESIS_PROFILE") or "default"
).strip()
EXAMPLES = int(os.environ.get("QUOD_FUZZ_EXAMPLES", PROFILE_EXAMPLES.get(PROFILE, 200)))
HEALTH_CHECKS = [
    HealthCheck.too_slow,
    HealthCheck.filter_too_much,
    HealthCheck.data_too_large,
]

ACCRUAL_YEAR = {accrual_year}
ACCRUAL_DATE = Date((ACCRUAL_YEAR, 12, 31))

# Fronteras heredadas de `tests/fuzzing/strategies.py`: los umbrales que comparten todos
# los módulos de la capa autonómica más los del ticket de cada módulo (`*_MONEY`).
LEGAL_THRESHOLDS_CENTS = ({legal_thresholds})
INTEGER_THRESHOLDS = ({integer_thresholds})
BOUNDARY_DATES = ({dates})
NON_NEGATIVE_SUFFIXES = ({non_negative})
SIGNED_OUTPUT_MARKERS = ({signed})


def _pick(specials, span, make):
    """Un solo sorteo: los valores especiales primero y después `span` derivados.

    `hypothesis` gasta un sorteo por estrategia encadenada y estos tests hacen decenas de
    sorteos por ejemplo; un `integer` mapeado mantiene las fronteras (las primeras
    posiciones del dominio) y el resto del rango con un único sorteo.
    """
    specials = tuple(specials)

    def raw_to_value(raw):
        return specials[raw] if raw < len(specials) else make(raw - len(specials))

    return st.integers(min_value=0, max_value=len(specials) + span - 1).map(raw_to_value)


def signed_money(extra=(), max_cents=50_000_000):
    """Importe en céntimos con signo: fronteras, `0` y negativos.

    Las fronteras se envuelven también en `Money`: el runtime compara con
    `type(self) is not type(other)` y un céntimo «pelado» reventaría con
    `UncomparableValues`.
    """
    thresholds = tuple(
        sorted({{value for value in (*LEGAL_THRESHOLDS_CENTS, *extra) if -max_cents <= value <= max_cents}})
    )
    return _pick(
        tuple(Money(value) for value in thresholds),
        2 * max_cents + 1,
        lambda offset: Money(-max_cents + offset),
    )


def bounded_integer():
    """Entero con `-1`, `0`, `1`, `2`, `3` y las edades y contadores que son umbral."""
    return _pick(tuple(Integer(value) for value in INTEGER_THRESHOLDS), 400, Integer)


def fraction(rates=()):
    """Decimal entre negativos y más de la unidad, con las fracciones del ticket."""
    specials = (
        Decimal(-1),
        Decimal(-1, 4),
        Decimal(0),
        Decimal(1, 100),
        Decimal(1, 4),
        Decimal(1, 2),
        Decimal(3, 4),
        Decimal(1),
        Decimal(3, 2),
        Decimal(2),
        *rates,
    )
    return _pick(specials, 200, lambda offset: Decimal(offset, 100))


def boundary_date():
    """Fecha de frontera: 29-02, 31-12 (devengo), 01-01 y los umbrales de edad."""
    return st.sampled_from(BOUNDARY_DATES)


def enum_of(cls, payloads=None):
    """Todas las variantes de una enumeración del runtime, como `(code, Unit())`.

    Un constructor con contenido (`-- Variante content Tipo`) recibe el sorteo que indique
    `payloads`, indexado por el nombre de la variante.
    """
    payloads = payloads or {{}}
    values = []
    for code in cls.Code:
        strategy = payloads.get(str(code))
        if strategy is None:
            values.append(cls(code, Unit()))
        else:
            values.append(strategy.map(lambda payload, code=code: cls(code, payload)))
    return st.sampled_from(values)
'''


def ccaa_modules(root: Path, registry: Registry) -> list:
    """Módulos de `src/ccaa/2026/<ccaa>/`, en orden determinista."""
    return [
        module
        for module in registry.modules.values()
        if module.path.startswith(CCAA_DIR) and "/tests/" not in module.path
    ]


def implemented_scopes(root: Path, module) -> set[str]:
    """*Scope* que tienen implementación en un bloque ```catala (no solo la declaración).

    `scripts/wire_wave2.py` crea el esqueleto de cada ticket con la `catala-metadata`
    congelada, y `clerk build` genera para esos *scope* una función que solo lanza `NoValue`.
    Fuzzear un esqueleto no mide la ley: mide que no está implementado. Un *scope* cuenta
    como implementado cuando un bloque ```catala (nunca `catala-metadata`) declara
    `scope X:` con al menos un `definition`, `rule`, `exception` o `label` dentro.
    """
    text = (root / module.path).read_text(encoding="utf-8")
    implemented: set[str] = set()
    for block in IMPLEMENTATION_BLOCK_RE.finditer(text):
        parts = SCOPE_SECTION_RE.split(block.group(1))
        for name, section in zip(parts[1::2], parts[2::2]):
            if IMPLEMENTATION_LINE_RE.search(section):
                implemented.add(name.strip())
    return implemented


def generate(
    root: Path = ROOT,
    *,
    ccaa: list[str] | None = None,
    modules: list[str] | None = None,
    include_skeletons: bool = False,
):
    """Devuelve (fuente del fichero de tests, resumen) para las comunidades pedidas.

    Los módulos que solo tienen la `catala-metadata` congelada (esqueleto de
    `wire_wave2.py`) se omiten salvo que `include_skeletons` sea cierto: fuzzearlos solo
    reporta `NoValue` porque no hay implementación que comprobar.
    """
    registry = Registry.build(root)
    boundaries = load_backlog(root)
    selected = []
    skeletons: list[str] = []
    for module in sorted(ccaa_modules(root, registry), key=lambda item: item.path):
        community = module.path[len(CCAA_DIR) :].split("/")[0]
        if ccaa and community not in ccaa:
            continue
        if modules and module.name not in modules:
            continue
        if not include_skeletons and not implemented_scopes(root, module):
            skeletons.append(module.name)
            continue
        selected.append(module)
    generator = Generator(registry, boundaries, include_skeletons=include_skeletons)
    implemented = {module.name: implemented_scopes(root, module) for module in selected}
    source = generator.render(selected, implemented)
    summary = {
        "modulos": [module.name for module in selected],
        "modulos_total": len(selected),
        "scopes": generator.generated,
        "tests": len(generator.generated),
        "omitidos": list(generator.skipped),
        "esqueletos": skeletons,
        "fuentes_normativas": sorted(generator.imported),
    }
    return source, summary


def list_modules(root: Path = ROOT, *, ccaa: list[str] | None = None) -> list[str]:
    """Una línea por *scope* implementado, con sus entradas y salidas."""
    registry = Registry.build(root)
    lines: list[str] = []
    for module in sorted(ccaa_modules(root, registry), key=lambda item: item.path):
        community = module.path[len(CCAA_DIR) :].split("/")[0]
        if ccaa and community not in ccaa:
            continue
        for scope in module.scopes:
            inputs = ", ".join(f"{item.name}: {item.type}" for item in scope.inputs) or "—"
            outputs = ", ".join(f"{item.name}: {item.type}" for item in scope.outputs) or "—"
            lines.append(f"{module.name}.{scope.name}\n    entradas: {inputs}\n    salidas: {outputs}")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
    parser.add_argument(
        "--ccaa",
        action="append",
        default=None,
        metavar="SLUG",
        help="comunidad a generar (repetible; por defecto, todas las implementadas)",
    )
    parser.add_argument(
        "--module",
        action="append",
        default=None,
        metavar="MODULO",
        help="módulo a generar (repetible; por defecto, todos los de la comunidad)",
    )
    parser.add_argument(
        "--include-skeletons",
        action="store_true",
        help=(
            "incluye los módulos que solo tienen la `catala-metadata` congelada (su backend "
            "solo lanza NoValue: no hay implementación que fuzzear)"
        ),
    )
    parser.add_argument("--out", type=Path, default=None, help="fichero de salida (por defecto, stdout)")
    parser.add_argument("--list", action="store_true", help="lista los *scope* implementados y no genera")
    args = parser.parse_args(argv)

    if args.list:
        for line in list_modules(args.root, ccaa=args.ccaa):
            print(line)
        return 0

    source, summary = generate(
        args.root,
        ccaa=args.ccaa,
        modules=args.module,
        include_skeletons=args.include_skeletons,
    )
    if not summary["modulos_total"]:
        print("ERROR - no hay módulos que generar con el filtro pedido", file=sys.stderr)
        return 1
    try:
        compile(source, "<generate_ccaa_fuzzing>", "exec")
    except SyntaxError as error:  # pragma: no cover - sería un fallo del generador
        print(f"ERROR - el módulo generado no compila: {error}", file=sys.stderr)
        return 2

    if args.out is None:
        sys.stdout.write(source)
    else:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(source, encoding="utf-8", newline="\n")
    for skip in summary["omitidos"]:
        print(f"WARNING - *scope* omitido: {skip}", file=sys.stderr)
    if summary["esqueletos"]:
        print(
            f"INFO - {len(summary['esqueletos'])} módulos sin implementar omitidos "
            f"(solo `catala-metadata`): {', '.join(summary['esqueletos'])}",
            file=sys.stderr,
        )
    print(
        f"generate_ccaa_fuzzing.py OK: {summary['tests']} tests de {summary['tests']} scopes "
        f"en {summary['modulos_total']} módulos "
        f"({len(summary['omitidos'])} omitidos); importa {', '.join(summary['fuentes_normativas'])}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
