#!/usr/bin/env python3
"""Cableado común de un fragmento de la Oleada 2 (`docs/wave2_backlog/<ccaa>.json`).

Durante la Oleada 2A el Integrador hizo a mano, comunidad por comunidad, la misma tarea
repetitiva después de congelar el Planner. En la 2B son 13 comunidades, así que este script la
automatiza: lo que hace, en este orden, sobre el fragmento de **una** comunidad,

1. **Valida el fragmento antes de escribir nada.** Cada ticket trae su `catala-metadata`
   congelada (propia o del `planner_freeze` del fragmento) con su `catala_metadata_sha256`; si la
   huella no casa con el texto, el fragmento se rechaza: el Coder y el Oracle escribirían contra
   dos lecturas distintas de la misma norma (`AGENTS.md` §5.1).
2. **Comprueba que el nombre de fichero casa con el módulo.** Catala localiza el módulo por el
   nombre del fichero (`src/ccaa/2026/<ccaa>/<modulo_en_minusculas>.catala_en.md`), así que un
   `> Module` que no case con el tallo produce un módulo que el compilador no encuentra.
3. **Comprueba que los tests no chocan con los de otra comunidad.** `src/ccaa/tests/` es un
   directorio plano: `test_<modulo>.catala_en.md` de una comunidad y de otra serían el mismo
   fichero.
4. **Crea los esqueletos** de cada ticket: el módulo con la `catala-metadata` congelada (las líneas
   de sub-*scope* van comentadas, las declara el Coder) y los dos ficheros de tests, el del Coder
   y el del Oracle, con su `> Using` del módulo. Un fichero que ya existe **no se toca**: así el
   cableado se puede repetir mientras los agentes trabajan sin pisar su trabajo.
5. **Registra los módulos en el target `ccaa_2026` de `clerk.toml`** (sin duplicar ni reordenar los
   que ya estaban) y **añade la fila `pendiente` de cada ticket a `docs/COVERAGE.md`**.
6. **Regenera `docs/SYMBOLS_INDEX.md`** con `generate_symbol_index.py`.

`docs/WAVE2_BACKLOG.json` **no se toca nunca**: es la fusión del Integrador y solo admite tickets
auditados.

Uso:
    python3 scripts/wire_wave2.py <ccaa>            # cablea (idempotente)
    python3 scripts/wire_wave2.py <ccaa> --check    # no escribe y falla si algo no está cableado

Código de salida: 1 si el fragmento no existe, si un ticket no está congelado, si la huella no
casa, si un nombre de fichero no casa con su módulo, si hay un choque de nombres entre
comunidades o si `--check` encuentra algo sin cablear.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_symbol_index  # noqa: E402  (hermano del script, no un paquete)

ROOT = Path(__file__).resolve().parents[1]

FRAGMENT_DIR = "docs/wave2_backlog"
COVERAGE_PATH = "docs/COVERAGE.md"
CLERK_PATH = "clerk.toml"
TARGET_NAME = "ccaa_2026"
CCAA_SRC_DIR = "src/ccaa/2026"
TESTS_DIR = "src/ccaa/tests"
MODULE_SUFFIX = ".catala_en.md"
PENDING_STATE = "pendiente"

# La línea que marca una declaración de sub-*scope* en la `catala-metadata` congelada y el
# comentario con el que el esqueleto la aparca hasta que el Coder escriba su bloque `catala`.
SUBSCOPE_RE = re.compile(
    r"^(?:(?:input|internal|output)\s+)?[A-Za-z0-9_]+\s+scope\s+[A-Za-z0-9_.]+\s*$"
)
SUBSCOPE_COMMENT = "# [sub-scope de la spec congelada; lo declara el Coder]"

MODULE_RE = re.compile(r"^>\s*Module\s+([A-Za-z0-9_]+)\s*$", re.MULTILINE)
USING_RE = re.compile(r"^>\s*Using\s+([A-Za-z0-9_.]+)\s*$", re.MULTILINE)
DECL_RE = re.compile(
    r"^\s*declaration\s+(scope|structure|enumeration)\s+([A-Za-z0-9_.]+)\s*:", re.MULTILINE
)
FIELD_RE = re.compile(r"^\s*(input|internal|output)\s+([A-Za-z0-9_]+)\s+content", re.MULTILINE)
MODULE_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")


# --------------------------------------------------------------------------------------------
# Fragmento y congelación
# --------------------------------------------------------------------------------------------


def fragment_path(root: Path, ccaa: str) -> Path:
    """Ruta del fragmento del Planner para una comunidad."""
    return root / FRAGMENT_DIR / f"{ccaa}.json"


def load_fragment(root: Path, ccaa: str) -> dict:
    """Fragmento del Planner de una comunidad, ya parseado."""
    return json.loads(fragment_path(root, ccaa).read_text(encoding="utf-8"))


def tickets_of(fragment: dict) -> list[dict]:
    """Tickets declarados por el fragmento, ignorando las entradas que no son objetos."""
    return [ticket for ticket in fragment.get("tickets") or [] if isinstance(ticket, dict)]


def digest(text: str) -> str:
    """SHA-256 del texto congelado, con la misma forma que en el backlog."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def frozen_metadata(ticket: dict, fragment: dict) -> str:
    """La `catala-metadata` congelada del ticket; si no tiene propia, la del fragmento."""
    text = ticket.get("catala_metadata") or (fragment.get("planner_freeze") or {}).get(
        "catala_metadata"
    ) or ""
    return text if isinstance(text, str) else ""


def declared_sha(ticket: dict, fragment: dict) -> str:
    """La huella declarada de la `catala-metadata` congelada del ticket."""
    declared = ticket.get("catala_metadata_sha256") or (fragment.get("planner_freeze") or {}).get(
        "catala_metadata_sha256"
    )
    return str(declared or "")


def freeze_problems(ticket: dict, fragment: dict) -> list[str]:
    """Lo que impide cablear el ticket: sin spec congelada y con huella válida, no se arranca."""
    text = frozen_metadata(ticket, fragment)
    if not text.strip():
        return [
            "el Planner no ha congelado la `catala-metadata` (falta `planner_freeze.catala_metadata` "
            "en el fragmento o `catala_metadata` en el ticket)"
        ]
    declared = declared_sha(ticket, fragment)
    if not declared:
        return ["la `catala-metadata` congelada no lleva su `catala_metadata_sha256`"]
    if declared != digest(text):
        return [
            "el `catala_metadata_sha256` declarado no coincide con la huella del texto congelado "
            f"(declarado {declared}, calculado {digest(text)}): vuelve a congelarla con el Planner"
        ]
    return []


# --------------------------------------------------------------------------------------------
# Nombres: el módulo por el fichero y los tests en un directorio plano
# --------------------------------------------------------------------------------------------


def module_stem(module_name: str) -> str:
    """Tallo del fichero de un módulo: Catala lo localiza por su nombre, en minúsculas."""
    return module_name.lower()


def expected_target(ccaa: str, module_name: str) -> str:
    """`target_file` que el backlog tiene que declarar para que Catala encuentre el módulo."""
    return f"{CCAA_SRC_DIR}/{ccaa}/{module_stem(module_name)}{MODULE_SUFFIX}"


def expected_tests(module_name: str) -> tuple[str, str]:
    """(`test_file` del Coder, `oracle_test_file` del Oracle) de un módulo."""
    stem = module_stem(module_name)
    return (
        f"{TESTS_DIR}/test_{stem}{MODULE_SUFFIX}",
        f"{TESTS_DIR}/test_{stem}_oracle{MODULE_SUFFIX}",
    )


def name_problems(ticket: dict, ccaa: str) -> list[str]:
    """El ticket tiene que declarar los ficheros que su módulo exige, y solo esos."""
    module = str(ticket.get("module_name") or "").strip()
    if not module:
        return ["el ticket no declara `module_name`"]
    if not MODULE_NAME_RE.match(module):
        return [f"el `module_name` '{module}' no es un identificador de módulo Catala"]

    problems: list[str] = []
    expected_module = expected_target(ccaa, module)
    declared_module = str(ticket.get("target_file") or "").strip()
    if declared_module != expected_module:
        problems.append(
            f"`target_file` declara '{declared_module}' y el módulo `{module}` vive en "
            f"'{expected_module}' (Catala localiza el módulo por el nombre del fichero)"
        )

    expected_coder, expected_oracle = expected_tests(module)
    declared_coder = str(ticket.get("test_file") or "").strip()
    declared_oracle = str(ticket.get("oracle_test_file") or "").strip()
    if declared_coder != expected_coder:
        problems.append(
            f"`test_file` declara '{declared_coder}' y se espera '{expected_coder}'"
        )
    if declared_oracle != expected_oracle:
        problems.append(
            f"`oracle_test_file` declara '{declared_oracle}' y se espera '{expected_oracle}'"
        )

    header = str(ticket.get("module_header") or "")
    header_module = MODULE_RE.search(header)
    if header_module and header_module.group(1) != module:
        problems.append(
            f"`module_header` declara `> Module {header_module.group(1)}` y el ticket "
            f"`module_name` '{module}'"
        )
    return problems


def collisions(entries: list[tuple[str, dict]]) -> list[str]:
    """Choques de nombre entre tickets: mismo módulo o mismo fichero para dos tickets distintos.

    `src/ccaa/tests/` es un directorio plano, así que dos comunidades con un módulo del mismo
    nombre (o dos tickets que declaren el mismo fichero) se pisarían los tests.
    """
    errors: list[str] = []
    owners: dict[tuple[str, str], str] = {}
    for ccaa, ticket in entries:
        ticket_id = str(ticket.get("id") or "?")
        owner = f"{ticket_id} ({ccaa})"
        declared: list[tuple[str, str]] = [("módulo", str(ticket.get("module_name") or ""))]
        for key in ("target_file", "test_file", "oracle_test_file"):
            declared.append(("fichero", str(ticket.get(key) or "")))
        for kind, name in declared:
            if not name:
                continue
            previous = owners.get((kind, name))
            if previous is not None and previous != owner:
                errors.append(
                    f"choque de nombre: el {kind} '{name}' de {owner} ya es de {previous}"
                )
            else:
                owners[(kind, name)] = owner
    return errors


def existing_test_problems(root: Path, entries: list[tuple[str, dict]]) -> list[str]:
    """Un test ya presente que declara otro módulo es un choque con otra comunidad."""
    errors: list[str] = []
    for _ccaa, ticket in entries:
        module = str(ticket.get("module_name") or "").strip()
        for key in ("test_file", "oracle_test_file"):
            rel = str(ticket.get(key) or "").strip()
            path = root / rel if rel else None
            if path is None or not path.is_file():
                continue
            using = USING_RE.search(path.read_text(encoding="utf-8"))
            if using and module and using.group(1) != module:
                errors.append(
                    f"{rel} ya existe y empieza por `> Using {using.group(1)}` en vez de "
                    f"`> Using {module}`: choca con el test de otra comunidad "
                    f"({TESTS_DIR}/ es un directorio plano)"
                )
    return errors


# --------------------------------------------------------------------------------------------
# Esqueletos
# --------------------------------------------------------------------------------------------


def comment_subscopes(metadata: str) -> tuple[str, int]:
    """Aparca como comentario las líneas de sub-*scope* de la spec. Devuelve (texto, cuántas)."""
    lines: list[str] = []
    commented = 0
    for line in metadata.splitlines():
        stripped = line.strip()
        if stripped and not stripped.startswith("#") and SUBSCOPE_RE.match(stripped):
            indent = line[: len(line) - len(line.lstrip())]
            lines.append(f"{indent}{SUBSCOPE_COMMENT} {stripped}")
            commented += 1
        else:
            lines.append(line)
    text = "\n".join(lines)
    if metadata.endswith("\n"):
        text += "\n"
    return text, commented


def module_header(ticket: dict) -> str:
    """Cabecera `> Module`/`> Using` del ticket, o la mínima si el fragmento no la declara."""
    header = str(ticket.get("module_header") or "").strip()
    if header:
        return header
    return f"> Module {ticket.get('module_name')}\n> Using Fiscal_types"


def module_skeleton(ticket: dict, fragment: dict, ccaa: str) -> str:
    """Esqueleto del módulo: cabecera, la spec congelada y las líneas de sub-*scope* aparcadas."""
    module = str(ticket["module_name"])
    ticket_id = str(ticket.get("id"))
    metadata, commented = comment_subscopes(frozen_metadata(ticket, fragment))
    title = str(ticket.get("title") or module)
    articles = ", ".join(str(article) for article in ticket.get("articles") or []) or "(los del ticket)"
    if commented:
        note = (
            f"Las {commented} líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder\n"
            "pega la `catala-metadata` congelada **completa y sin cambios** (huella\n"
            f"`{declared_sha(ticket, fragment)}`) al escribir el bloque `catala` que alimenta esos\n"
            "sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle\n"
            "escriba sus tests en paralelo."
        )
    else:
        note = (
            "La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin\n"
            f"cambios** (huella `{declared_sha(ticket, fragment)}`) al implementar el bloque `catala`."
        )
    return (
        f"{module_header(ticket)}\n"
        "\n"
        f"# {ticket_id} — {title}\n"
        "\n"
        "Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner\n"
        f"(`{FRAGMENT_DIR}/{ccaa}.json`, ticket `{ticket_id}`; artículos: {articles}). La implementación, el\n"
        "texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se\n"
        "modifica sin pasar por el Planner.\n"
        "\n"
        f"{note}\n"
        "\n"
        "```catala-metadata\n"
        f"{metadata.rstrip(chr(10))}\n"
        "```\n"
    )


def test_skeleton(ticket: dict, *, role: str) -> str:
    """Esqueleto del fichero de tests de un rol: el `> Using` del módulo y nada más."""
    module = str(ticket["module_name"])
    title = str(ticket.get("title") or module)
    label = "Coder" if role == "coder" else "Oracle"
    return (
        f"> Using {module}\n"
        "\n"
        f"# Tests ({label}) — {ticket.get('id')} {title}\n"
        "\n"
        "Pendiente.\n"
    )


# --------------------------------------------------------------------------------------------
# clerk.toml
# --------------------------------------------------------------------------------------------


def load_clerk(root: Path) -> dict:
    """`clerk.toml` parseado, o `{}` si no existe."""
    path = root / CLERK_PATH
    if not path.is_file():
        return {}
    return tomllib.loads(path.read_text(encoding="utf-8"))


def registered_modules(root: Path, target: str = TARGET_NAME) -> list[str]:
    """Módulos que `clerk.toml` registra en el target pedido."""
    for entry in load_clerk(root).get("target", []):
        if entry.get("name") == target:
            return [str(module) for module in entry.get("modules", [])]
    return []


def target_block_span(text: str, target: str) -> tuple[int, int] | None:
    """(inicio, fin) del bloque `[[target]]` de un target concreto en el texto de `clerk.toml`."""
    headers = [match for match in re.finditer(r"^\s*\[\[?[A-Za-z_.]+\]\]?\s*$", text, re.MULTILINE)]
    for index, header in enumerate(headers):
        end = headers[index + 1].start() if index + 1 < len(headers) else len(text)
        block = text[header.start() : end]
        name = re.search(r'^\s*name\s*=\s*"([^"]*)"\s*$', block, re.MULTILINE)
        if name and name.group(1) == target:
            return header.start(), end
    return None


def add_modules(clerk_text: str, modules: list[str], target: str = TARGET_NAME) -> str:
    """`clerk.toml` con los módulos añadidos al target, sin duplicar y conservando el orden."""
    span = target_block_span(clerk_text, target)
    if span is None:
        raise ValueError(f"clerk.toml no declara el target '{target}'")
    start, end = span
    block = clerk_text[start:end]
    match = re.search(r"^(?P<indent>[ \t]*)modules\s*=\s*\[(?P<body>.*?)\]\s*$", block, re.MULTILINE | re.DOTALL)
    if match is None:
        raise ValueError(f"el target '{target}' de clerk.toml no declara 'modules'")

    current = json.loads(f"[{match.group('body')}]")
    updated = list(current) + [module for module in modules if module not in current]
    rendered = "modules = [" + ", ".join(json.dumps(module) for module in updated) + "]"
    new_block = block[: match.start()] + match.group("indent") + rendered + block[match.end() :]
    return clerk_text[:start] + new_block + clerk_text[end:]


# --------------------------------------------------------------------------------------------
# docs/COVERAGE.md
# --------------------------------------------------------------------------------------------


def coverage_row(ticket: dict) -> str:
    """Fila `pendiente` de un ticket en la matriz de cobertura."""
    return (
        f"| {ticket.get('id')} | `{ticket.get('module_name')}` | `{ticket.get('target_file')}` | "
        f"`{PENDING_STATE}` |"
    )


def coverage_has_row(coverage_text: str, ticket: dict) -> bool:
    """El ticket ya tiene fila en `docs/COVERAGE.md` (con cualquier estado)."""
    ticket_id = re.escape(str(ticket.get("id") or ""))
    return bool(re.search(rf"^\|\s*{ticket_id}\s*\|", coverage_text, re.MULTILINE))


def add_coverage_rows(coverage_text: str, ccaa: str, tickets: list[dict]) -> str:
    """Añade al final las filas que falten, en una sección propia de la comunidad."""
    pending = [ticket for ticket in tickets if not coverage_has_row(coverage_text, ticket)]
    if not pending:
        return coverage_text
    text = coverage_text if coverage_text.endswith("\n") else coverage_text + "\n"
    lines = [
        "",
        f"## Oleada 2 — {ccaa} (esqueletos con la spec congelada del Planner)",
        "",
        "| Ticket | Módulo Catala | Archivo | Estado |",
        "| :--- | :--- | :--- | :--- |",
    ]
    lines.extend(coverage_row(ticket) for ticket in pending)
    return text + "\n".join(lines) + "\n"


# --------------------------------------------------------------------------------------------
# Verificación y cableado
# --------------------------------------------------------------------------------------------


def ticket_problems(root: Path, ccaa: str, ticket: dict, fragment: dict) -> list[str]:
    """Todo lo que falta para que este ticket esté cableado en el repo."""
    problems = [f"{problem}" for problem in freeze_problems(ticket, fragment)]
    problems.extend(name_problems(ticket, ccaa))
    if problems:
        return problems

    module = str(ticket["module_name"])
    target = root / expected_target(ccaa, module)
    if not target.is_file():
        return [f"falta el esqueleto del módulo {expected_target(ccaa, module)}"]
    text = target.read_text(encoding="utf-8")
    declared = MODULE_RE.search(text)
    if declared is None:
        problems.append(f"{expected_target(ccaa, module)} no declara la cabecera `> Module {module}`")
    elif declared.group(1) != module:
        problems.append(
            f"{expected_target(ccaa, module)} declara `> Module {declared.group(1)}` y el ticket "
            f"`{module}` (Catala localiza el módulo por el nombre del fichero)"
        )

    frozen = frozen_metadata(ticket, fragment)
    for kind, name in DECL_RE.findall(frozen):
        if not re.search(rf"declaration\s+{kind}\s+{re.escape(name)}\s*:", text):
            problems.append(
                f"{expected_target(ccaa, module)} ha perdido la declaración `{kind} {name}` de la "
                "spec congelada: la `catala-metadata` no se modifica sin pasar por el Planner"
            )
    for kind, name in FIELD_RE.findall(frozen):
        if not re.search(rf"^\s*{kind}\s+{re.escape(name)}\s+content", text, re.MULTILINE):
            problems.append(
                f"{expected_target(ccaa, module)} ha perdido el campo `{kind} {name}` de la spec "
                "congelada: la `catala-metadata` no se modifica sin pasar por el Planner"
            )

    for key in ("test_file", "oracle_test_file"):
        rel = expected_tests(module)[0 if key == "test_file" else 1]
        path = root / rel
        if not path.is_file():
            problems.append(f"falta el fichero de tests {rel}")
            continue
        using = USING_RE.search(path.read_text(encoding="utf-8"))
        if using is None:
            problems.append(f"{rel} no empieza por `> Using {module}`")
        elif using.group(1) != module:
            problems.append(f"{rel} declara `> Using {using.group(1)}` en vez de `{module}`")

    if module not in registered_modules(root):
        problems.append(f"el módulo `{module}` no está registrado en el target {TARGET_NAME} de clerk.toml")

    coverage = root / COVERAGE_PATH
    coverage_text = coverage.read_text(encoding="utf-8") if coverage.is_file() else ""
    if not coverage_has_row(coverage_text, ticket):
        problems.append(f"{COVERAGE_PATH} no tiene fila para {ticket.get('id')}")
    return problems


def fragment_problems(root: Path, ccaa: str, fragment: dict) -> list[str]:
    """Problemas del fragmento entero: tickets, choques de nombre y del directorio de tests."""
    tickets = tickets_of(fragment)
    if not tickets:
        return [f"{FRAGMENT_DIR}/{ccaa}.json no declara ningún ticket"]
    if str(fragment.get("ccaa") or "") != ccaa:
        return [
            f"{FRAGMENT_DIR}/{ccaa}.json declara `ccaa` '{fragment.get('ccaa')}': no es el fragmento "
            f"de '{ccaa}'"
        ]

    entries = [(ccaa, ticket) for ticket in tickets]
    errors: list[str] = []
    seen: set[str] = set()
    for ticket in tickets:
        ticket_id = str(ticket.get("id") or "")
        if not ticket_id:
            errors.append("hay un ticket sin `id`")
            continue
        if ticket_id in seen:
            errors.append(f"el ticket {ticket_id} está repetido en {FRAGMENT_DIR}/{ccaa}.json")
        seen.add(ticket_id)

    errors.extend(collisions(entries + other_entries(root, ccaa)))
    errors.extend(existing_test_problems(root, entries))
    for ticket in tickets:
        problems = [f"[{ccaa}] {problem}" for problem in freeze_problems(ticket, fragment)]
        problems.extend(name_problems(ticket, ccaa))
        if problems:
            errors.append(f"{ticket.get('id', '?')}: " + "; ".join(problems))
    return errors


def other_entries(root: Path, ccaa: str) -> list[tuple[str, dict]]:
    """Tickets de las demás comunidades, para detectar choques de nombre entre ellas y esta."""
    entries: list[tuple[str, dict]] = []
    directory = root / FRAGMENT_DIR
    if not directory.is_dir():
        return entries
    for path in sorted(directory.glob("*.json")):
        if path.stem == ccaa:
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        entries.extend((path.stem, ticket) for ticket in tickets_of(data))
    return entries


def wire(root: Path, ccaa: str) -> tuple[list[str], list[str]]:
    """(acciones de escritura, errores) del cableado completo de una comunidad."""
    fragment = load_fragment(root, ccaa)
    problems = fragment_problems(root, ccaa, fragment)
    if problems:
        return [], problems
    tickets = tickets_of(fragment)

    # `clerk.toml` se valida antes de escribir nada: un target ausente no puede dejar el repo a
    # medias, con esqueletos creados y sin registrar.
    clerk_path = root / CLERK_PATH
    clerk_text = clerk_path.read_text(encoding="utf-8")
    modules = [str(ticket["module_name"]) for ticket in tickets]
    try:
        updated_clerk = add_modules(clerk_text, modules)
    except ValueError as error:
        return [], [str(error)]

    actions: list[str] = []
    for ticket in tickets:
        module = str(ticket["module_name"])
        target = expected_target(ccaa, module)
        for rel, text in (
            (target, module_skeleton(ticket, fragment, ccaa)),
            (expected_tests(module)[0], test_skeleton(ticket, role="coder")),
            (expected_tests(module)[1], test_skeleton(ticket, role="oracle")),
        ):
            path = root / rel
            if path.is_file():
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
            actions.append(f"creado {rel}")

    if updated_clerk != clerk_text:
        clerk_path.write_text(updated_clerk, encoding="utf-8", newline="\n")
        added = [module for module in modules if module not in registered_modules_from(clerk_text)]
        actions.append(f"registrado en el target {TARGET_NAME} de {CLERK_PATH}: {', '.join(added)}")

    coverage_path = root / COVERAGE_PATH
    coverage_text = coverage_path.read_text(encoding="utf-8") if coverage_path.is_file() else ""
    updated_coverage = add_coverage_rows(coverage_text, ccaa, tickets)
    if updated_coverage != coverage_text:
        coverage_path.parent.mkdir(parents=True, exist_ok=True)
        coverage_path.write_text(updated_coverage, encoding="utf-8", newline="\n")
        added = [str(ticket["id"]) for ticket in tickets if not coverage_has_row(coverage_text, ticket)]
        actions.append(f"fila `{PENDING_STATE}` en {COVERAGE_PATH}: {', '.join(added)}")

    before = (root / "docs" / "SYMBOLS_INDEX.md").read_text(encoding="utf-8") if (
        root / "docs" / "SYMBOLS_INDEX.md"
    ).is_file() else ""
    generate_symbol_index.run(root)
    after = (root / "docs" / "SYMBOLS_INDEX.md").read_text(encoding="utf-8")
    if after != before:
        actions.append("regenerado docs/SYMBOLS_INDEX.md")
    return actions, []


def registered_modules_from(clerk_text: str, target: str = TARGET_NAME) -> list[str]:
    """Módulos registrados en el target de un texto de `clerk.toml` dado."""
    for entry in tomllib.loads(clerk_text).get("target", []):
        if entry.get("name") == target:
            return [str(module) for module in entry.get("modules", [])]
    return []


def check(root: Path, ccaa: str) -> list[str]:
    """Lo que no está cableado en el repo, sin escribir nada."""
    fragment = load_fragment(root, ccaa)
    problems = fragment_problems(root, ccaa, fragment)
    if problems:
        return problems
    for ticket in tickets_of(fragment):
        problems.extend(
            f"[{ticket.get('id', '?')}] {problem}"
            for problem in ticket_problems(root, ccaa, ticket, fragment)
        )
    problems.extend(generate_symbol_index.run(root, check=True))
    return problems


# --------------------------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------------------------


def cmd_wire(args: argparse.Namespace) -> int:
    ccaa = args.ccaa
    path = fragment_path(args.root, ccaa)
    if not path.is_file():
        print(
            f"No hay fragmento para la comunidad '{ccaa}': el Planner debe escribir "
            f"{FRAGMENT_DIR}/{ccaa}.json",
            file=sys.stderr,
        )
        return 1

    if args.check:
        problems = check(args.root, ccaa)
        if problems:
            print(f"ERROR [{ccaa}]: el cableado de la Oleada 2 está incompleto:", file=sys.stderr)
            for problem in problems:
                print(f"  - {problem}", file=sys.stderr)
            return 1
        fragment = load_fragment(args.root, ccaa)
        print(
            f"wire_wave2.py OK: {len(tickets_of(fragment))} tickets de '{ccaa}' cableados "
            f"(módulos, tests, target {TARGET_NAME}, {COVERAGE_PATH} e índice de símbolos)."
        )
        return 0

    actions, problems = wire(args.root, ccaa)
    if problems:
        print(f"ERROR [{ccaa}]: no se puede cablear el fragmento:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    fragment = load_fragment(args.root, ccaa)
    for action in actions:
        print(action)
    if not actions:
        print(f"wire_wave2.py OK: '{ccaa}' ya estaba cableado; no se ha escrito nada.")
    else:
        print(
            f"wire_wave2.py OK: {len(tickets_of(fragment))} tickets de '{ccaa}' cableados "
            f"({len(actions)} cambios)."
        )
    print(f"Nota: {FRAGMENT_DIR}/ y docs/WAVE2_BACKLOG.json quedan como estaban (solo entran tickets auditados).")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cableado común de la Oleada 2 de Quod")
    parser.add_argument(
        "--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)"
    )
    parser.add_argument("ccaa", help="Slug de la comunidad (p. ej. galicia)")
    parser.add_argument(
        "--check",
        action="store_true",
        help="no escribe nada y falla si algún ticket del fragmento no está cableado",
    )
    args = parser.parse_args(argv)
    return cmd_wire(args)


if __name__ == "__main__":
    raise SystemExit(main())
