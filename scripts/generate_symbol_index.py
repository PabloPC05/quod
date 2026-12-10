#!/usr/bin/env python3
"""Generador determinista del índice de símbolos Catala de Quod (`docs/PLAN.md` §3.E, punto 10).

Recorre los módulos de `src/` (`*.catala_en.md`, excluyendo los directorios `tests/`) y
extrae de los bloques `catala-metadata` (y, por robustez, de los bloques `catala`):

- `declaration scope`: sus `input`, `internal`, `output` y los sub-*scopes* (`nombre scope M.S`).
- `declaration structure`: sus `data`.
- `declaration enumeration`: sus variantes `-- Variante` y `-- Variante content Tipo`.

El resultado se escribe en `docs/SYMBOLS_INDEX.md` siempre con el mismo orden y formato:
los módulos se ordenan por ruta, los símbolos por clase y nombre, los campos por nombre y
las variantes de una enumeración **conservan el orden de declaración** (es el que fija el
valor de cada constructor en Catala). No se emite ninguna marca de tiempo, ruta absoluta ni
dato del entorno, de modo que dos ejecuciones producen el mismo fichero byte a byte.

`--check` regenera el índice en memoria y lo compara con el fichero versionado: es el modo
que usa CI para detectar un índice desactualizado tras añadir o renombrar un símbolo.

Uso:
    python3 scripts/generate_symbol_index.py            # escribe docs/SYMBOLS_INDEX.md
    python3 scripts/generate_symbol_index.py --check    # falla si está desactualizado
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"
INDEX_PATH = ROOT / "docs" / "SYMBOLS_INDEX.md"

MODULE_SUFFIX = ".catala_en.md"
EXCLUDED_DIRS = frozenset({"tests"})

BLOCK_RE = re.compile(r"^```(catala-metadata|catala)[ \t]*\n(.*?)^```[ \t]*$", re.MULTILINE | re.DOTALL)
MODULE_RE = re.compile(r"^>\s*Module\s+([A-Za-z0-9_.]+)\s*$", re.MULTILINE)
USING_RE = re.compile(r"^>\s*Using\s+([A-Za-z0-9_.]+)\s*$", re.MULTILINE)
DECL_RE = re.compile(r"^declaration\s+(scope|structure|enumeration)\s+([A-Za-z0-9_.]+)\s*:\s*$")
FIELD_RE = re.compile(r"^(input|internal|output|data)\s+([A-Za-z0-9_]+)\s+content\s+(.+?)\s*$")
SUBSCOPE_RE = re.compile(r"^(?:(?:input|internal|output)\s+)?([A-Za-z0-9_]+)\s+scope\s+([A-Za-z0-9_.]+)\s*$")
VARIANT_RE = re.compile(r"^(?:--|\|)\s*([A-Za-z0-9_]+)\s*(?:content\s+(.+?))?\s*$")


@dataclass(frozen=True)
class Field_:
    """Un campo de un *scope* o de una estructura."""

    name: str
    type: str


@dataclass(frozen=True)
class Variant:
    name: str
    payload: str | None = None


@dataclass
class Scope:
    name: str
    inputs: list[Field_] = field(default_factory=list)
    internals: list[Field_] = field(default_factory=list)
    subscopes: list[Field_] = field(default_factory=list)
    outputs: list[Field_] = field(default_factory=list)


@dataclass
class Structure:
    name: str
    data: list[Field_] = field(default_factory=list)


@dataclass
class Enumeration:
    name: str
    variants: list[Variant] = field(default_factory=list)


@dataclass
class Module:
    name: str
    path: str
    uses: list[str] = field(default_factory=list)
    scopes: list[Scope] = field(default_factory=list)
    structures: list[Structure] = field(default_factory=list)
    enumerations: list[Enumeration] = field(default_factory=list)


def normalize_type(text: str) -> str:
    """Colapsa los espacios del tipo para que el índice no dependa del formato del fuente."""
    return " ".join(text.split())


def source_files(root: Path) -> list[Path]:
    """Módulos de `src/` que hay que indexar, ordenados por ruta relativa POSIX.

    Se excluye cualquier fichero bajo un directorio llamado `tests`: los tests no publican
    símbolos reutilizables y sus declaraciones son cientos de *scopes* `Test_…`.
    """
    src = root / "src"
    if not src.is_dir():
        return []
    selected = [
        path
        for path in src.rglob(f"*{MODULE_SUFFIX}")
        if path.is_file() and not EXCLUDED_DIRS.intersection(path.relative_to(root).parts)
    ]
    return sorted(selected, key=lambda path: path.relative_to(root).as_posix())


def declaration_blocks(text: str) -> list[str]:
    """Devuelve el cuerpo de cada bloque ```catala-metadata o ```catala del fichero."""
    return [match.group(2) for match in BLOCK_RE.finditer(text)]


def module_name(text: str, path: Path) -> str:
    """Nombre del módulo: la cabecera `> Module X`; si falta, el tallo del fichero."""
    match = MODULE_RE.search(text)
    if match:
        return match.group(1)
    return path.name[: -len(MODULE_SUFFIX)] if path.name.endswith(MODULE_SUFFIX) else path.stem


def parse_module(path: Path, root: Path) -> Module:
    """Extrae los símbolos de un `.catala_en.md` sin depender del compilador de Catala."""
    text = path.read_text(encoding="utf-8")
    module = Module(
        name=module_name(text, path),
        path=path.relative_to(root).as_posix(),
        uses=sorted({match.group(1) for match in USING_RE.finditer(text)}),
    )

    current: Scope | Structure | Enumeration | None = None
    current_kind = ""
    for body in declaration_blocks(text):
        for raw_line in body.splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue

            declaration = DECL_RE.match(line)
            if declaration:
                current_kind = declaration.group(1)
                name = declaration.group(2)
                if current_kind == "scope":
                    current = Scope(name)
                    module.scopes.append(current)
                elif current_kind == "structure":
                    current = Structure(name)
                    module.structures.append(current)
                else:
                    current = Enumeration(name)
                    module.enumerations.append(current)
                continue

            if current_kind == "enumeration":
                variant = VARIANT_RE.match(line)
                if variant and isinstance(current, Enumeration):
                    payload = normalize_type(variant.group(2)) if variant.group(2) else None
                    current.variants.append(Variant(variant.group(1), payload))
                continue

            if isinstance(current, Scope):
                subscope = SUBSCOPE_RE.match(line)
                if subscope:
                    current.subscopes.append(Field_(subscope.group(1), subscope.group(2)))
                    continue
                member = FIELD_RE.match(line)
                if member:
                    kind, name, type_ = member.group(1), member.group(2), normalize_type(member.group(3))
                    if kind == "input":
                        current.inputs.append(Field_(name, type_))
                    elif kind == "internal":
                        current.internals.append(Field_(name, type_))
                    elif kind == "output":
                        current.outputs.append(Field_(name, type_))
                continue

            if isinstance(current, Structure):
                member = FIELD_RE.match(line)
                if member and member.group(1) == "data":
                    current.data.append(Field_(member.group(2), normalize_type(member.group(3))))

    for scope in module.scopes:
        scope.inputs.sort(key=lambda item: item.name)
        scope.internals.sort(key=lambda item: item.name)
        scope.subscopes.sort(key=lambda item: item.name)
        scope.outputs.sort(key=lambda item: item.name)
    for structure in module.structures:
        structure.data.sort(key=lambda item: item.name)
    module.scopes.sort(key=lambda item: item.name)
    module.structures.sort(key=lambda item: item.name)
    module.enumerations.sort(key=lambda item: item.name)
    return module


def collect_modules(root: Path = ROOT) -> list[Module]:
    """Todos los módulos de `src/`, en orden determinista."""
    return [parse_module(path, root) for path in source_files(root)]


def format_field(item: Field_) -> str:
    return f"`{item.name}` ({item.type})"


def format_subscope(item: Field_) -> str:
    return f"`{item.name}` (scope `{item.type}`)"


def format_list(items: list[str]) -> str:
    return ", ".join(items) if items else "—"


def render_index(modules: list[Module]) -> str:
    """Markdown del índice. Función pura: mismo argumento, mismo texto."""
    total_scopes = sum(len(module.scopes) for module in modules)
    total_structures = sum(len(module.structures) for module in modules)
    total_enumerations = sum(len(module.enumerations) for module in modules)
    total_variants = sum(len(enum.variants) for module in modules for enum in module.enumerations)
    total_fields = sum(
        len(scope.inputs) + len(scope.internals) + len(scope.subscopes) + len(scope.outputs)
        for module in modules
        for scope in module.scopes
    ) + sum(len(structure.data) for module in modules for structure in module.structures)

    lines: list[str] = [
        "# Índice de símbolos Catala — Quod",
        "",
        "Generado por `scripts/generate_symbol_index.py` a partir de los módulos de `src/`.",
        "**No editar a mano:** regenerar con `python3 scripts/generate_symbol_index.py` y",
        "verificar en CI con `python3 scripts/generate_symbol_index.py --check`.",
        "",
        "Orden determinista: módulos por ruta, símbolos por clase y nombre, campos por nombre;",
        "las variantes de cada enumeración conservan el orden de declaración (es el que fija el",
        "valor de cada constructor en Catala). Los directorios `tests/` quedan excluidos.",
        "",
        "| Magnitud | Total |",
        "| :--- | ---: |",
        f"| Módulos | {len(modules)} |",
        f"| Scopes | {total_scopes} |",
        f"| Estructuras | {total_structures} |",
        f"| Enumeraciones | {total_enumerations} |",
        f"| Variantes de enumeración | {total_variants} |",
        f"| Campos (`input`/`internal`/`output`/sub-`scope`/`data`) | {total_fields} |",
        "",
        "## 1. Resumen por módulo",
        "",
        "| Módulo | Archivo | Scopes | Estructuras | Enumeraciones | Dependencias (`> Using`) |",
        "| :--- | :--- | ---: | ---: | ---: | :--- |",
    ]

    for module in modules:
        lines.append(
            f"| `{module.name}` | `{module.path}` | {len(module.scopes)} | "
            f"{len(module.structures)} | {len(module.enumerations)} | "
            f"{format_list([f'`{use}`' for use in module.uses])} |"
        )

    lines.extend(["", "## 2. Símbolos por módulo", ""])
    for module in modules:
        lines.append(f"### `{module.name}` — `{module.path}`")
        lines.append("")
        lines.append(f"Dependencias: {format_list([f'`{use}`' for use in module.uses])}")
        lines.append("")
        if not (module.scopes or module.structures or module.enumerations):
            lines.extend(["Sin declaraciones `scope`, `structure` ni `enumeration`.", ""])
            continue

        if module.scopes:
            lines.extend(["#### Scopes", ""])
            for scope in module.scopes:
                lines.append(f"**`{scope.name}`**")
                lines.append("")
                lines.append(f"- entradas: {format_list([format_field(i) for i in scope.inputs])}")
                lines.append(f"- internos: {format_list([format_field(i) for i in scope.internals])}")
                lines.append(f"- sub-scopes: {format_list([format_subscope(i) for i in scope.subscopes])}")
                lines.append(f"- salidas: {format_list([format_field(i) for i in scope.outputs])}")
                lines.append("")

        if module.structures:
            lines.extend(["#### Estructuras", ""])
            for structure in module.structures:
                lines.append(f"**`{structure.name}`**")
                lines.append("")
                lines.append(f"- datos: {format_list([format_field(i) for i in structure.data])}")
                lines.append("")

        if module.enumerations:
            lines.extend(["#### Enumeraciones", ""])
            for enumeration in module.enumerations:
                lines.append(f"**`{enumeration.name}`**")
                lines.append("")
                rendered = []
                for variant in enumeration.variants:
                    if variant.payload:
                        rendered.append(f"`{variant.name}` ({variant.payload})")
                    else:
                        rendered.append(f"`{variant.name}`")
                lines.append(f"- variantes: {format_list(rendered)}")
                lines.append("")

    lines.extend(["## 3. Índice alfabético", ""])
    lines.append("| Símbolo | Clase | Módulo | Archivo |")
    lines.append("| :--- | :--- | :--- | :--- |")
    entries: list[tuple[str, str, str, str]] = []
    for module in modules:
        entries.extend((scope.name, "scope", module.name, module.path) for scope in module.scopes)
        entries.extend((structure.name, "structure", module.name, module.path) for structure in module.structures)
        entries.extend(
            (enumeration.name, "enumeration", module.name, module.path)
            for enumeration in module.enumerations
        )
    for name, kind, module_name_, path in sorted(entries, key=lambda item: (item[0], item[1], item[3])):
        lines.append(f"| `{name}` | {kind} | `{module_name_}` | `{path}` |")

    lines.append("")
    return "\n".join(lines)


def build_index_text(root: Path = ROOT) -> str:
    """Índice completo de un checkout, listo para escribir en `docs/SYMBOLS_INDEX.md`."""
    return render_index(collect_modules(root))


def run(root: Path = ROOT, *, check: bool = False, stats: dict | None = None) -> list[str]:
    """Genera o verifica el índice. Devuelve la lista de errores (vacía si todo va bien)."""
    started = time.perf_counter()
    errors: list[str] = []
    index_path = root / "docs" / "SYMBOLS_INDEX.md"
    modules = collect_modules(root)
    rendered = render_index(modules)

    if stats is not None:
        stats["modulos"] = len(modules)
        stats["scopes"] = sum(len(module.scopes) for module in modules)
        stats["estructuras"] = sum(len(module.structures) for module in modules)
        stats["enumeraciones"] = sum(len(module.enumerations) for module in modules)
        stats["simbolos"] = stats["scopes"] + stats["estructuras"] + stats["enumeraciones"]
        stats["segundos_indice"] = time.perf_counter() - started

    if not check:
        index_path.parent.mkdir(parents=True, exist_ok=True)
        index_path.write_text(rendered, encoding="utf-8", newline="\n")
        return errors

    if not modules:
        errors.append("no se ha encontrado ningún módulo *.catala_en.md en src/")
        return errors
    if not index_path.is_file():
        errors.append(
            f"falta {index_path.relative_to(root).as_posix()}; "
            "ejecuta `python3 scripts/generate_symbol_index.py`"
        )
        return errors

    current = index_path.read_text(encoding="utf-8")
    if current == rendered:
        return errors

    expected_lines = rendered.splitlines()
    actual_lines = current.splitlines()
    first_difference = next(
        (
            number
            for number, (expected, actual) in enumerate(zip(expected_lines, actual_lines), start=1)
            if expected != actual
        ),
        min(len(expected_lines), len(actual_lines)) + 1,
    )
    errors.append(
        f"{index_path.relative_to(root).as_posix()} está desactualizado "
        f"(primera diferencia en la línea {first_difference}; "
        f"{len(expected_lines)} líneas esperadas frente a {len(actual_lines)}); "
        "ejecuta `python3 scripts/generate_symbol_index.py`"
    )
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
    parser.add_argument(
        "--check",
        action="store_true",
        help="no escribe: falla si docs/SYMBOLS_INDEX.md no coincide con el índice regenerado",
    )
    args = parser.parse_args(argv)

    stats: dict = {}
    errors = run(args.root, check=args.check, stats=stats)
    for error in errors:
        print(f"ERROR - {error}", file=sys.stderr)
    estado = "ERRORES" if errors else "OK"
    accion = "verificado" if args.check else "escrito"
    print(
        f"generate_symbol_index.py {estado}: índice {accion} con "
        f"{stats.get('modulos', 0)} módulos, {stats.get('scopes', 0)} scopes, "
        f"{stats.get('estructuras', 0)} estructuras y {stats.get('enumeraciones', 0)} enumeraciones "
        f"({stats.get('simbolos', 0)} símbolos, {stats.get('segundos_indice', 0.0):.2f}s)."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
