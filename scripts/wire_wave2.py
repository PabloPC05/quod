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

Antes de escribir nada comprueba también que el fragmento esté **completo al congelar** (red de
seguridad de la 2B, `HANDOFF_2C.md` §4.5 y §4.8; `freeze_interface_problems`): cada
`produces[].scope` declarado en la `catala-metadata` del ticket, cada `zero_divisor_fields` un
campo de su interfaz y ningún `consumes` `via: subscope` con `from_name`; y que cada `id` lleve la
sigla de su territorio (`W2-<sigla>-NN`, `orchestrate_wave2.TICKET_PREFIXES`). Los fragmentos ya
congelados que lo incumplen están en `FREEZE_INTERFACE_EXCEPTIONS`, con su ticket, para que no
amparen entradas nuevas.

**Territorios forales (Oleada 2C).** Navarra, Bizkaia, Gipuzkoa y Álava se cablean con este mismo
script y en el **mismo target `ccaa_2026`**: sus módulos viven en `src/ccaa/2026/<territorio>/` y
sus tests en el directorio plano `src/ccaa/tests/`, que es el `tests` de ese target. Un target
propio (`foral_2026`) obligaría a partir ese directorio —un target de `clerk` compila los tests de
su carpeta contra sus módulos, y los de un territorio no se pueden separar de los de régimen
común sin moverlos—, y el target ya está en `default_targets`, en el cruce
(`cross_check_wave2.py`) y en la cola. Lo que sí cambia es la sección de `docs/COVERAGE.md`:
«Oleada 2C — <territorio> (régimen foral…)», para que la matriz distinga la ley foral completa de
un tramo autonómico.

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
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_symbol_index  # noqa: E402  (hermano del script, no un paquete)
import orchestrate_wave2  # noqa: E402  (territorios, siglas y forales de la Oleada 2)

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

# Interfaz de una `catala-metadata`: los miembros de cada scope (con todas sus clases, `input
# output …` incluido), los campos `data` de sus estructuras y los sub-scopes.
META_SCOPE_RE = re.compile(r"^\s*declaration\s+scope\s+([A-Za-z0-9_.]+)\s*:")
META_MEMBER_RE = re.compile(
    r"^\s*((?:(?:input|internal|output|context)\s+)+)([a-z][A-Za-z0-9_]*)\s+content\b"
)
META_DATA_RE = re.compile(r"^\s*data\s+([a-z][A-Za-z0-9_]*)\s+content\b")
META_SUBSCOPE_RE = re.compile(r"^\s*([a-z][A-Za-z0-9_]*)\s+scope\s+([A-Za-z0-9_.]+)\s*$")

# Fragmentos ya congelados en `main` que incumplen la comprobación de interfaz al congelar
# (`freeze_interface_problems`). Se listan por (ticket, regla, nombre) para no amparar entradas
# nuevas del mismo ticket, y no se corrigen aquí: el fragmento lo recongela el Planner. Un
# `zero_divisor_fields` que nombra una estructura, un elemento de lista o un `internal` en vez de
# la entrada que el llamador protege es exactamente el hueco de W2-LR-14 (`HANDOFF_2C.md` §4.5).
FREEZE_INTERFACE_EXCEPTIONS: frozenset[tuple[str, str, str]] = frozenset(
    {
        ("W2-CA-05", "zero_divisor_fields", "recipient"),
        ("W2-CA-07", "zero_divisor_fields", "taxpayer"),
        ("W2-CA-10", "zero_divisor_fields", "ownership"),
        ("W2-CA-12", "zero_divisor_fields", "descendant"),
        ("W2-CA-13", "zero_divisor_fields", "fostered"),
        ("W2-CA-14", "zero_divisor_fields", "student"),
        ("W2-CA-14", "zero_divisor_fields", "descendant"),
        ("W2-CA-16", "zero_divisor_fields", "contributor"),
        ("W2-CA-17", "zero_divisor_fields", "dependant"),
        ("W2-CB-11", "zero_divisor_fields", "total_donation_base"),
        ("W2-CV-02", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-CV-04", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-CV-05", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-CV-06", "zero_divisor_fields", "month"),
        ("W2-CV-06", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-CV-07", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-CV-08", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-CV-10", "zero_divisor_fields", "imputation_year"),
        ("W2-CV-11", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-CV-16", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-CV-17", "zero_divisor_fields", "ownership"),
        ("W2-CV-18", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-CV-21", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-CV-22", "zero_divisor_fields", "taxpayers_sharing"),
        ("W2-IB-02", "zero_divisor_fields", "taxpayers_sharing_minimum"),
        ("W2-IB-11", "zero_divisor_fields", "days_under_six_content"),
        ("W2-LR-02", "zero_divisor_fields", "taxpayers_sharing_minimum"),
        ("W2-LR-14", "zero_divisor_fields", "taxpayers_sharing_deduction"),
        ("W2-IB-15", "subscope_from_name", "gross_tax_scope"),
        ("W2-M-01", "subscope_from_name", "savings_scale_source"),
    }
)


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
# Fragmento completo al congelar (red de seguridad de la 2B)
# --------------------------------------------------------------------------------------------


def metadata_interface(metadata: str) -> dict[str, dict]:
    """Interfaz de una `catala-metadata`: `{scopes: {scope: {miembro: {clases}}}, data: {campos},
    subscopes: {scope: {nombre: Módulo.Scope}}}`."""
    scopes: dict[str, dict[str, set[str]]] = {}
    subscopes: dict[str, dict[str, str]] = {}
    data: set[str] = set()
    scope: str | None = None
    for line in metadata.splitlines():
        if line.lstrip().startswith("declaration"):
            match = META_SCOPE_RE.match(line)
            scope = match.group(1) if match else None
            if scope is not None:
                scopes.setdefault(scope, {})
                subscopes.setdefault(scope, {})
            continue
        field = META_DATA_RE.match(line)
        if field is not None:
            data.add(field.group(1))
            continue
        if scope is None:
            continue
        member = META_MEMBER_RE.match(line)
        if member is not None:
            scopes[scope].setdefault(member.group(2), set()).update(member.group(1).split())
            continue
        sub = META_SUBSCOPE_RE.match(line)
        if sub is not None:
            subscopes[scope][sub.group(1)] = sub.group(2)
    return {"scopes": scopes, "data": data, "subscopes": subscopes}


def freeze_interface_findings(ticket: dict, fragment: dict) -> list[tuple[tuple[str, str, str], str]]:
    """Huecos del contrato del ticket frente a su `catala-metadata`, con su clave de excepción.

    Tres reglas de la red de seguridad de la 2B (`HANDOFF_2C.md` §4.5 y §4.8):

    - `produces_scope`: cada `produces[].scope` está declarado en la metadata del propio ticket
      (W2-IB-11 publicaba la salida de un scope que su metadata no declaraba);
    - `zero_divisor_fields`: cada campo es de la interfaz del ticket, un `input`/`context` de un
      scope o un `data` de una estructura de su metadata (W2-LR-14 nombraba uno que no existía);
    - `subscope_from_name`: un `consumes` con `via: subscope` enlaza el sub-scope entero y va sin
      `from_name` (o con `null`), como W2-AN-12 y W2-CA-18 (W2-CL-15 lo llevaba).
    """
    ticket_id = str(ticket.get("id") or "?")
    interface = metadata_interface(frozen_metadata(ticket, fragment))
    scopes = interface["scopes"]
    findings: list[tuple[tuple[str, str, str], str]] = []

    for entry in ticket.get("produces") or []:
        if not isinstance(entry, dict):
            continue
        scope = str(entry.get("scope") or "").strip()
        if scope and scope not in scopes:
            declared = ", ".join(f"`{name}`" for name in sorted(scopes)) or "ninguno"
            findings.append(
                (
                    (ticket_id, "produces_scope", scope),
                    f"`produces` publica `{scope}.{entry.get('name')}` y la `catala-metadata` del "
                    f"ticket no declara el scope `{scope}` (declara {declared})",
                )
            )

    fields = {
        name
        for members in scopes.values()
        for name, kinds in members.items()
        if kinds & {"input", "context"}
    } | interface["data"]
    for name in ticket.get("zero_divisor_fields") or []:
        name = str(name)
        if name not in fields:
            findings.append(
                (
                    (ticket_id, "zero_divisor_fields", name),
                    f"`zero_divisor_fields` cita `{name}` y la `catala-metadata` del ticket no lo "
                    "declara como `input`/`context` de un scope ni como `data` de una estructura: "
                    "el llamador no tiene campo que proteger",
                )
            )

    for entry in ticket.get("consumes") or []:
        if not isinstance(entry, dict) or str(entry.get("via") or "") != "subscope":
            continue
        if entry.get("from_name"):
            name = str(entry.get("name") or "")
            findings.append(
                (
                    (ticket_id, "subscope_from_name", name),
                    f"`consumes` `{entry.get('scope')}.{name}` llega `via: subscope` y lleva "
                    f"`from_name: {entry.get('from_name')}`: un sub-scope se enlaza entero, sin "
                    "`from_name`",
                )
            )
    return findings


def freeze_interface_problems(ticket: dict, fragment: dict) -> tuple[list[str], list[str]]:
    """(errores, excepciones amparadas) de `freeze_interface_findings`."""
    errors: list[str] = []
    excused: list[str] = []
    for key, message in freeze_interface_findings(ticket, fragment):
        (excused if key in FREEZE_INTERFACE_EXCEPTIONS else errors).append(message)
    return errors, excused


def ticket_id_problems(ticket: dict, ccaa: str) -> list[str]:
    """El `id` del ticket lleva la sigla de su territorio (`W2-NA-01` en Navarra)."""
    prefix = orchestrate_wave2.ticket_prefix(ccaa)
    ticket_id = str(ticket.get("id") or "")
    if not prefix or not ticket_id:
        return []
    if re.fullmatch(rf"W2-{re.escape(prefix)}-[0-9]{{2}}", ticket_id):
        return []
    return [f"el `id` '{ticket_id}' no lleva la sigla de '{ccaa}': se espera `W2-{prefix}-NN`"]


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
    using = [str(name).strip() for name in ticket.get("using_modules") or [] if str(name).strip()]
    metadata = str(ticket.get("catala_metadata") or "")
    for name in ("Fiscal_types", "Fiscal_math"):
        if name not in using and (name == "Fiscal_types" or f"{name}." in metadata):
            using.append(name)
    return "\n".join([f"> Module {ticket.get('module_name')}", *(f"> Using {name}" for name in using)])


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


def coverage_heading(ccaa: str) -> str:
    """Encabezado de la sección de `docs/COVERAGE.md` de un territorio.

    Los forales (Oleada 2C) llevan su propia etiqueta: su fragmento es la ley foral completa, no un
    tramo autonómico de la LIRPF, y la matriz tiene que distinguirlo de un vistazo.
    """
    if orchestrate_wave2.is_foral(ccaa):
        return f"## Oleada 2C — {ccaa} (régimen foral: esqueletos con la spec congelada del Planner)"
    return f"## Oleada 2 — {ccaa} (esqueletos con la spec congelada del Planner)"


def add_coverage_rows(coverage_text: str, ccaa: str, tickets: list[dict]) -> str:
    """Añade al final las filas que falten, en una sección propia de la comunidad."""
    pending = [ticket for ticket in tickets if not coverage_has_row(coverage_text, ticket)]
    if not pending:
        return coverage_text
    text = coverage_text if coverage_text.endswith("\n") else coverage_text + "\n"
    lines = [
        "",
        coverage_heading(ccaa),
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
        problems.extend(ticket_id_problems(ticket, ccaa))
        problems.extend(freeze_interface_problems(ticket, fragment)[0])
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


TYPECHECK_COMMAND = ("nix", "develop", "--command", "scripts/clerk_slot.sh", "clerk", "typecheck")


def clerk_errors(text: str, limit: int = 15) -> str:
    """Errores de Catala en una línea cada uno (`fichero:pos: mensaje`), sin duplicados.

    `clerk` pinta cada error en una caja (`┌─[ERROR]─`) de varias líneas; para un agente basta
    el fichero, la posición y el mensaje. Si no hay cajas, devuelve las últimas líneas.
    """
    found: list[str] = []
    for block in re.split(r"┌─\[ERROR\]─", text)[1:]:
        lines = [line.strip("│ ").strip() for line in block.splitlines()]
        message = next((line for line in lines if line and not line.startswith(("├", "└", "┌"))), "")
        where = next((re.sub(r"^[├└]─➤\s*", "", line).rstrip(":") for line in lines if "➤" in line), "")
        entry = f"- {where}: {message}" if where else f"- {message}"
        if message and entry not in found:
            found.append(entry)
    if not found:
        tail = [line for line in (text or "").splitlines() if line.strip()][-5:]
        return "\n".join(tail)
    extra = f"\n- … y {len(found) - limit} más" if len(found) > limit else ""
    return "\n".join(found[:limit]) + extra


def cmd_typecheck(args: argparse.Namespace) -> int:
    """Cablea el fragmento **de este checkout** en un worktree temporal y pasa `clerk typecheck`.

    Es la prueba de que la `catala-metadata` congelada compila con los esqueletos tal como los
    creará el Integrador, sin tocar el árbol del Planner (su `verify-scope` solo admite el
    fragmento). El worktree se borra siempre. Catala para en el primer error de cada módulo:
    repite hasta verde.
    """
    root = args.root.resolve()
    source = fragment_path(root, args.ccaa)
    if not source.is_file():
        print(f"No hay fragmento {FRAGMENT_DIR}/{args.ccaa}.json", file=sys.stderr)
        return 1
    scratch = Path(tempfile.mkdtemp(prefix=f"wire-typecheck-{args.ccaa}-"))
    worktree = scratch / "wt"
    try:
        added = subprocess.run(
            ["git", "worktree", "add", "--detach", "--quiet", str(worktree), "HEAD"],
            cwd=root, capture_output=True, text=True,
        )
        if added.returncode != 0:
            print(f"git worktree add falló: {added.stderr.strip()}", file=sys.stderr)
            return 1
        shutil.copy2(source, fragment_path(worktree, args.ccaa))
        wired = subprocess.run(
            [sys.executable, "scripts/wire_wave2.py", args.ccaa],
            cwd=worktree, capture_output=True, text=True,
        )
        if wired.returncode != 0:
            print("El fragmento no se puede cablear:\n" + (wired.stdout + wired.stderr).strip())
            return 1
        env = {key: value for key, value in __import__("os").environ.items() if key != "LD_LIBRARY_PATH"}
        checked = subprocess.run(list(TYPECHECK_COMMAND), cwd=worktree, capture_output=True, text=True, env=env)
        if checked.returncode != 0:
            print(
                f"`clerk typecheck` en rojo con el fragmento de '{args.ccaa}' cableado "
                "(Catala da el primer error de cada módulo: corrige y repite):\n"
                + clerk_errors(checked.stdout + checked.stderr, limit=60)
            )
            return 1
        print(f"wire_wave2.py --typecheck OK: '{args.ccaa}' cableado compila con `clerk typecheck`.")
        return 0
    finally:
        subprocess.run(["git", "worktree", "remove", "--force", str(worktree)], cwd=root, capture_output=True)
        shutil.rmtree(scratch, ignore_errors=True)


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
    parser.add_argument(
        "--typecheck",
        action="store_true",
        help="cablea en un worktree temporal y pasa `clerk typecheck` (no toca este checkout)",
    )
    args = parser.parse_args(argv)
    if args.typecheck:
        return cmd_typecheck(args)
    return cmd_wire(args)


if __name__ == "__main__":
    raise SystemExit(main())
