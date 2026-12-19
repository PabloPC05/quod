#!/usr/bin/env python3
"""Comprobaciones estructurales deterministas de Quod (CI Layer 0).

Incluye las comprobaciones mecánicas de docs/PLAN.md §3.E punto 6: texto literal del BOE,
ausencia de redacción con efectos 2027, fronteras de los umbrales del backlog y aviso de
las condiciones `not`. Los ERROR bloquean; los WARNING solo informan.

Desde `F3-05` también engancha aquí, para que la CI (que solo ejecuta este script) no pueda
olvidarse de ellas:

- `generate_symbol_index.py --check`: `docs/SYMBOLS_INDEX.md` está al día.
- `collect_reports.py --strict`: los cierres de `docs/ticket_reports/` validan y ninguno deja
  una duda que exija ADR, una duda de gravedad alta o una comprobación en rojo.

Los backlogs se leen **todos**: las fusiones (`docs/WAVE*_BACKLOG.json`), los fragmentos del
Planner de todas las oleadas (`docs/wave2_backlog/`, `docs/wave4_backlog/`,
`docs/wave5_backlog/`, `docs/wave6_backlog/`, vía `backlog_fragments`) y el bloque 0
(`docs/bloque0_backlog.json`). Cada ticket declara sus ficheros de tests con `test_file` (una
ruta), `test_files` (lista) o el par de la Oleada 2 `test_file` + `oracle_test_file`, y ninguno de
ellos puede repetirse entre tickets ni confundirse con el del Oracle. La única repetición
amparada es la del bloque 0, que enmienda el módulo de W1-08 en vez de crear uno nuevo (lo dice su
`note`): repite módulo y ficheros solo con el ticket que enmienda y solo sobre su mismo
`target_file`.

Desde el ADR 007 §17 hay además una puerta de marcadores sobre **todos** los
`src/**/tests/test_*.catala_en.md`, declarados en un backlog o no: un fichero de tests que no
lleva ningún `#[test]` dentro de un bloque ```` ```catala ```` no ejecuta ningún caso, y una
variante del marcador (`##[test]`, `#[Test]`, `# [test]`) tampoco: `clerk test` informa de cero
fallos sobre cero casos ejecutados y el fichero no acredita nada. El error lleva fichero y línea.
Los esqueletos «Pendiente.» —sin código Catala ni marcas— no se tocan: el backlog puede ir por
delante del código, igual que en la puerta de cierres de la Oleada 2.

Los fragmentos del Planner (`docs/wave2_backlog/*.json`) tienen además su propio esquema,
`docs/wave2_backlog/schema.json`: fija el contrato de `AGENTS.md` §5 y las relaciones entre
deducciones que ningún ticket puede ver por separado (`incompatibilities` y `global_caps`,
obligatorias aunque estén vacías). Los fragmentos de las oleadas estatales —la 4, la 5 y la 6—
tienen el suyo, `docs/wave_backlog_schema.json`: el mismo contrato por ticket sin las claves de la
territorial (`ccaa`, `incompatibilities`, `global_caps`). La validación reutiliza
`collect_reports.validate`, el validador propio del repo, que no depende de `jsonschema`. Con
cada fragmento se comprueba además, en código, lo que un esquema de este subconjunto no puede:
que su `wave` coincide con la del directorio que lo aloja, que en las oleadas sin cableado propio
el SHA-256 declarado en `planner_freeze.catala_metadata_sha256` (y en el `catala_metadata_sha256`
de cada ticket) es el de su texto congelado —la Oleada 2 lo comprueba al cablear—, y que cada
`target_file` vive bajo `src/<área>/2026/` y cada test bajo `src/<área>/tests/`. Contra la `catala-metadata` congelada de cada ticket se comprueba también el
contrato de nombres: cada `consumes[].name` tiene que ser un `input`/`context` de su `scope` y cada
`produces[].name` un `output`, para que un Planner no congele `general_tax_base` donde la escala
declara `general_taxable_base` y la errata no llegue hasta `check_contracts.py`, ya con el ticket
integrado.

Los fragmentos del Planner de la Oleada 2 pasan además por la red de seguridad del cableado
(`check_fragment_freeze_interface`, compartida con `wire_wave2.py`): esa comprobación sí es de la
territorial, porque su `id` lleva la sigla de la comunidad y sus ficheros viven en
`src/ccaa/2026/<ccaa>/`.

Desde la Oleada 2 hay además una puerta de cierre por ticket: **todo ticket cuyo `target_file`
ya contiene un bloque ```` ```catala ```` con código efectivo** (un esqueleto con la
`catala-metadata` congelada y nada más no cuenta) debe tener
`docs/ticket_reports/<ticket_id>__coder.json`, `docs/ticket_reports/<ticket_id>__oracle.json`
y al menos un `#[test]` de código en el `oracle_test_file` declarado. Un esqueleto de Oracle de
cinco líneas con «Pendiente» ya no cierra un ticket. La comprobación lee tanto la fusión
(`docs/WAVE2_BACKLOG.json`) como los fragmentos del Planner (`docs/wave2_backlog/*.json`) y
deduplica por `id`, para que la fusión parcial no deje tickets sin puerta ni produzca el mismo
error dos veces; el backlog puede seguir por delante del código y las demás oleadas no se tocan.

Desde la ronda 2 de LG19 hay además una puerta de la **línea LG19**, la de Legalize (reforma →
impacto → tickets), con controles rápidos: el contrato **estático** de cada `scripts/lg_<etapa>.py`
(compila y declara `run(root, events)`), la **trazabilidad** de cada módulo (`docs/lg_<etapa>.md` y
`tests/normative/test_lg_<etapa>.py`, y el doc citando a los dos), la de la línea entera
(`tests/normative/test_normative_impact.py` y `.github/workflows/legalize.yml`) y el registro de
etapas (`KINDS` de `lg_integracion.py`). No ejecuta ningún módulo ni recorre `sources/`: el
contrato *de verdad*, con `run` y la CLI corriendo, lo pasa `lg_integracion.py contract` en la CI de
la línea, que tarda minutos. Una etapa ausente —y lo que llega con la integración, la suite
normativa y el workflow— es **aviso** mientras la línea se escribe y **error** con `--strict-lg19`,
el modo de la integración final y de las PR; un módulo presente que incumple el contrato o que no
tiene doc ni test es error en cualquier contexto. `--only-lg19` reduce la ejecución a
esta puerta, que es lo que hace `.github/workflows/legalize.yml` para no arrastrar las comprobaciones
del repositorio entero.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
import tomllib
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (hermano del script, no un paquete)
import check_boundaries  # noqa: E402
import check_legal_text  # noqa: E402
import collect_reports  # noqa: E402
import generate_symbol_index  # noqa: E402
import wire_wave2  # noqa: E402  (comprobación del fragmento al congelar, compartida con el cableado)

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"
# Dónde están los backlogs y los fragmentos lo dice `backlog_fragments`: aquí no se repite el glob.
BACKLOG_GLOB = backlog_fragments.BACKLOG_GLOB
WAVE2 = "2"
WAVE2_FRAGMENT_SCHEMA_REL = Path("docs") / "wave2_backlog" / "schema.json"
# Esquema de los fragmentos estatales (oleadas ≠ 2). Los de la Oleada 2 siguen con el suyo, que
# exige las claves de la territorial (`ccaa`, `incompatibilities`, `global_caps`, …).
WAVE_BACKLOG_SCHEMA_REL = Path("docs") / "wave_backlog_schema.json"
# Ejercicio de los módulos del backlog: `src/<área>/2026/`.
BACKLOG_TAX_YEAR = "2026"

MODULE_RE = re.compile(r"^>\s*Module\s+([A-Za-z0-9_]+)\s*$", re.MULTILINE)
DECL_RE = re.compile(
    r"^\s*declaration\s+(scope|structure|enumeration)\s+([A-Za-z0-9_]+)\s*:",
    re.MULTILINE,
)
COMMIT_RE = re.compile(r"[0-9a-f]{40}")
SHA256_RE = re.compile(r"[0-9a-f]{64}")

# Bloques cercados del Markdown: (lenguaje de la cerca, cuerpo). El cierre va a columna 0.
FENCED_BLOCK_RE = re.compile(
    r"^```(?P<lang>[^\s`]*)[ \t]*\n(?P<body>.*?)^```[ \t]*$", re.MULTILINE | re.DOTALL
)
CATALA_LANG = "catala"
TEST_ATTRIBUTE = "#[test]"
# Ficheros de tests de `src/`: `src/**/tests/test_*.catala_en.md` (ADR 007 §17).
TEST_FILES_PATTERN = "test_*.catala_en.md"
TESTS_DIR_NAME = "tests"
# Una línea que parece la marca de test pero no lo es: `##[test]`, `#[Test]`, `# [test]`. El
# atributo válido es `#[test]`, solo, y dentro de un bloque ```` ```catala ````.
TEST_MARKER_LIKE_RE = re.compile(r"^#*\s*\[\s*(?P<name>[A-Za-z_][A-Za-z0-9_]*)\s*\]$")

# Línea LG19 (Legalize: reforma → impacto → tickets). Sus módulos son `scripts/lg_<etapa>.py`, uno
# por etapa del flujo, más `lg_integracion.py`, que da el contrato y encadena las seis etapas.
LG19_KINDS: tuple[str, ...] = ("monitor", "temporal", "grafo", "auditoria", "backlog", "cola")
LG19_INTEGRATOR = "integracion"
LG19_SCRIPTS_GLOB = "lg_*.py"
#: Prefijo de los scripts de la línea INV19 (inventario por precepto): comparten el prefijo `lg_`
#: pero no son etapas de esta línea ni se les pide registro en su `KINDS`. Su contrato lo comprueba
#: `scripts/lg_inv_integra.py contract` y su alcance, `lg_ci_r2.py scope --line inv19`.
LG19_OTHER_LINE_PREFIX = "lg_inv_"
LG19_TESTS_DIR = Path("tests") / "normative"
#: La suite normativa que la CI de la línea ejecuta además de los tests de cada módulo.
LG19_NORMATIVE_TEST = LG19_TESTS_DIR / "test_normative_impact.py"
#: La CI aislada, de solo lectura y sin Nix de la línea.
LG19_WORKFLOW = Path(".github") / "workflows" / "legalize.yml"

WAVE2_ROLES = {"coder": "Coder", "oracle": "Oracle"}
WAVE2_CLOSURE_HINT = (
    "la Oleada 2 exige cierre del Coder, cierre del Oracle y un `#[test]` real en el oracle_test_file"
)

# Declaraciones de una `catala-metadata`: el `scope`, sus miembros y sus sub-scopes.
METADATA_SCOPE_RE = re.compile(r"^\s*declaration\s+scope\s+([A-Za-z0-9_.]+)\s*:")
METADATA_MEMBER_RE = re.compile(r"^\s*(input|internal|output|context)\s+([A-Za-z0-9_]+)\s+content\s+")
METADATA_SUBSCOPE_RE = re.compile(r"^\s*([a-z][A-Za-z0-9_]*)\s+scope\s+([A-Za-z0-9_.]+)\s*$")

# Qué declara la `catala-metadata` congelada para cada lado del contrato.
CONSUMES_KINDS = ("input", "context")
INLINE_CONSUMES_KINDS = ("input", "context", "internal")
PRODUCES_KINDS = ("output",)

# `consumes`/`produces` que hoy citan un nombre que la `catala-metadata` congelada del ticket no
# declara con esa clase. Se listan por (ticket, lista, scope, nombre) para no amparar entradas
# futuras del mismo ticket, y no se corrigen aquí: el fragmento lo congela el Planner.
WAVE2_CONTRACT_NAME_EXCEPTIONS: dict[tuple[str, str, str, str], str] = {
    # Vacío: W2-AN-12 se corrigió en el fragmento (las dos cuotas llegan por el sub-scope).
}


def check_required_files(errors: list[str]) -> None:
    required = [
        "AGENTS.md",
        "CLAUDE.md",
        "clerk.toml",
        "docs/GLOSSARY.md",
        "docs/PLAN.md",
        "docs/COVERAGE.md",
        "docs/SYMBOLS_INDEX.md",
        "docs/ticket_reports/schema.json",
        "sources/MANIFEST.json",
        "docs/CATALA_1X_SPEC.md",
        "docs/WAVE1_BACKLOG.json",
    ]
    for rel in required:
        if not (ROOT / rel).exists():
            errors.append(f"Falta archivo obligatorio: {rel}")

    claude_md = ROOT / "CLAUDE.md"
    if claude_md.exists() and not claude_md.is_symlink():
        errors.append("CLAUDE.md debe ser un enlace simbólico a AGENTS.md")

    manifest = ROOT / "sources/MANIFEST.json"
    if manifest.exists():
        try:
            json.loads(manifest.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"sources/MANIFEST.json no es JSON válido: {exc}")


def check_sources_manifest(errors: list[str]) -> None:
    """Toda norma de sources/ debe estar fijada a un commit y a una huella, y existir en disco."""
    manifest = ROOT / "sources/MANIFEST.json"
    if not manifest.exists():
        return
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return

    norms = data.get("norms")
    if not isinstance(norms, list) or not norms:
        errors.append("sources/MANIFEST.json no declara ninguna norma en 'norms'")
        return

    for norm in norms:
        label = norm.get("id") or norm.get("local_path") or "<sin id>"
        if norm.get("source_kind") == "foral_official_pdf":
            # ADR 008: norma foral fijada desde el PDF consolidado oficial (sin legalize-es).
            original = norm.get("original_path")
            if not SHA256_RE.fullmatch(str(norm.get("original_sha256") or "")):
                errors.append(f"{label}: 'original_sha256' debe ser el SHA-256 del PDF oficial")
            if not original or not (ROOT / original).is_file():
                errors.append(f"{label}: falta el PDF oficial fijado {original}")
            if not norm.get("retrieved_at") or not norm.get("source_url"):
                errors.append(f"{label}: una fuente foral necesita 'retrieved_at' y 'source_url'")
        elif not COMMIT_RE.fullmatch(str(norm.get("commit") or "")):
            errors.append(f"{label}: 'commit' debe ser el SHA de 40 hex del commit fijado, no una rama")
        if not SHA256_RE.fullmatch(str(norm.get("sha256") or "")):
            errors.append(f"{label}: 'sha256' debe ser un SHA-256 de 64 hex")
        local = norm.get("local_path")
        if not local:
            errors.append(f"{label}: falta 'local_path'")
        elif not (ROOT / local).is_file():
            errors.append(f"{label}: falta el fichero fijado {local}")


def check_catala_modules_and_duplicates(errors: list[str]) -> None:
    clerk_data = tomllib.loads((ROOT / "clerk.toml").read_text(encoding="utf-8"))
    registered_modules: set[str] = set()
    test_dirs: list[Path] = []

    for target in clerk_data.get("target", []):
        registered_modules.update(target.get("modules", []))
        for tdir in target.get("tests", []):
            test_dirs.append((ROOT / tdir).resolve())

    declarations: dict[tuple[str, str], Path] = {}
    catala_files = sorted(SRC_DIR.rglob("*.catala_en.md"))
    if not catala_files:
        errors.append("No se encontró ningún archivo .catala_en.md en src/")
        return

    for path in catala_files:
        text = path.read_text(encoding="utf-8")
        resolved = path.resolve()
        is_test_file = any(tdir in resolved.parents for tdir in test_dirs)

        mod_match = MODULE_RE.search(text)
        if not is_test_file:
            if not mod_match:
                errors.append(f"Módulo sin cabecera `> Module ...`: {path.relative_to(ROOT)}")
            else:
                mod_name = mod_match.group(1)
                if mod_name not in registered_modules:
                    errors.append(
                        f"Módulo huérfano `{mod_name}` ({path.relative_to(ROOT)}): no está registrado en clerk.toml"
                    )

        for kind, name in DECL_RE.findall(text):
            key = (kind, name)
            if key in declarations:
                prev = declarations[key].relative_to(ROOT)
                curr = path.relative_to(ROOT)
                errors.append(f"Declaración duplicada `{kind} {name}` en {curr} (ya definida en {prev})")
            else:
                declarations[key] = path




def declared_test_files(ticket: dict) -> list[str]:
    """Ficheros de tests de un ticket: `test_file`, `oracle_test_file` y `test_files`."""
    declared: list[str] = []
    for key in ("test_file", "oracle_test_file"):
        value = ticket.get(key)
        if isinstance(value, str) and value.strip():
            declared.append(value.strip())
    many = ticket.get("test_files") or []
    if isinstance(many, str):
        many = [many]
    if isinstance(many, list):
        declared.extend(entry.strip() for entry in many if isinstance(entry, str) and entry.strip())
    return list(dict.fromkeys(declared))


def declared_target_files(ticket: dict) -> list[str]:
    """Ficheros que el ticket crea o edita, además de sus tests: `target_file` y `target_files`."""
    declared: list[str] = []
    single = ticket.get("target_file")
    if isinstance(single, str) and single.strip():
        declared.append(single.strip())
    many = ticket.get("target_files") or []
    if isinstance(many, str):
        many = [many]
    if isinstance(many, list):
        declared.extend(entry.strip() for entry in many if isinstance(entry, str) and entry.strip())
    return list(dict.fromkeys(declared))


class Declaration(NamedTuple):
    """Dónde se declara un módulo, un test o un `target_file`, y de qué ticket."""

    ticket_id: str
    backlog: str
    target_file: str
    from_bloque0: bool


# `docs/bloque0_backlog.json` no crea módulos: enmienda el de un ticket de la Oleada 1, así que sus
# dos tickets repiten el módulo, el `target_file` y los tests del ticket que enmiendan (lo dice su
# `note`). Se admite esa repetición solo entre las partes de la enmienda y solo sobre el mismo
# `target_file`; cualquier otro módulo o fichero repetido sigue siendo una colisión.
BLOQUE0_AMENDED_TICKETS = frozenset({"W1-08"})


def bloque0_amendment_allowed(current: Declaration, previous: Declaration) -> bool:
    """La repetición de módulo o fichero es la enmienda documentada del bloque 0.

    Las dos declaraciones tienen que ser partes de la enmienda —un ticket del bloque 0 o el
    ticket enmendado— y declarar el mismo `target_file`: el módulo que el bloque 0 enmienda, no
    uno nuevo.
    """
    parties = (current, previous)
    if not any(one.from_bloque0 for one in parties):
        return False
    if not all(one.from_bloque0 or one.ticket_id in BLOQUE0_AMENDED_TICKETS for one in parties):
        return False
    return bool(current.target_file) and current.target_file == previous.target_file


def check_backlogs(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Forma de todo lo que declara tickets y colisiones de módulo, test y `target_file`.

    Se recorren las fusiones de oleada, los fragmentos del Planner de todas las oleadas y el
    bloque 0: un módulo, un test o un `target_file` no puede ser de dos tickets, viva cada uno
    donde viva. La misma declaración repetida con el mismo `id` (la fusión y su fragmento) no es
    una colisión: es el mismo ticket leído dos veces.
    """
    paths = backlog_fragments.ticket_source_paths(root)
    if not paths:
        errors.append(
            f"Falta docs/{BACKLOG_GLOB}: sin backlog de oleada no hay tickets que verificar"
        )
        return

    bloque0 = backlog_fragments.bloque0_path(root)
    seen_files: dict[str, Declaration] = {}
    seen_modules: dict[str, Declaration] = {}
    excused: list[str] = []
    warned_missing: set[str] = set()

    for path in paths:
        rel = path.relative_to(root).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel} no es JSON válido: {exc}")
            continue
        if not isinstance(data, dict) or not isinstance(data.get("tickets"), list):
            errors.append(f"{rel} no declara la lista 'tickets'")
            continue

        for ticket in data["tickets"]:
            if not isinstance(ticket, dict):
                errors.append(f"{rel}: entrada de 'tickets' que no es un objeto JSON")
                continue
            tid = str(ticket.get("id", "?"))
            targets = declared_target_files(ticket)
            declaration = Declaration(
                ticket_id=tid,
                backlog=rel,
                target_file=targets[0] if targets else "",
                from_bloque0=path == bloque0,
            )
            coder = ticket.get("test_file")
            oracle = ticket.get("oracle_test_file")
            if isinstance(coder, str) and coder and coder == oracle:
                errors.append(
                    f"Colisión de fichero en {rel} ({tid}): el test del Coder y el del Oracle "
                    f"no pueden ser el mismo ({coder})"
                )
            for declared in declared_target_files(ticket) + declared_test_files(ticket):
                previous = seen_files.get(declared)
                if previous is None:
                    seen_files[declared] = declaration
                elif previous.ticket_id != tid:
                    if bloque0_amendment_allowed(declaration, previous):
                        excused.append(f"{declared} ({previous.ticket_id} / {tid})")
                    else:
                        errors.append(
                            f"Colisión de fichero en {rel} ({tid}): {declared} ya es de "
                            f"{previous.ticket_id} ({previous.backlog})"
                        )
            missing = [
                declared
                for declared in declared_test_files(ticket)
                if not (root / declared).is_file()
            ]
            if missing and tid not in warned_missing:
                warned_missing.add(tid)
                warnings.append(
                    f"{rel} ({tid}): declara los ficheros de tests {', '.join(missing)}, que aún "
                    "no existen (el backlog puede ir por delante del código)"
                )
            module = ticket.get("module_name")
            if isinstance(module, str) and module:
                previous = seen_modules.get(module)
                if previous is None:
                    seen_modules[module] = declaration
                elif previous.ticket_id != tid:
                    if bloque0_amendment_allowed(declaration, previous):
                        excused.append(f"módulo {module} ({previous.ticket_id} / {tid})")
                    else:
                        errors.append(
                            f"Colisión de módulo en {rel} ({tid}): {module} ya es de "
                            f"{previous.ticket_id} ({previous.backlog})"
                        )

    if excused:
        bloque0_rel = (
            bloque0.relative_to(root).as_posix()
            if bloque0 is not None
            else backlog_fragments.BLOQUE0_FILE.as_posix()
        )
        warnings.append(
            f"{bloque0_rel}: {len(excused)} repeticiones de módulo y ficheros amparadas por la "
            f"enmienda del bloque 0 (enmienda el módulo de W1-08 y no crea uno nuevo; ver su campo "
            f"'note'): {', '.join(dict.fromkeys(excused))}"
        )


def metadata_scope_index(text: str) -> tuple[dict[str, dict[str, str]], dict[str, dict[str, str]]]:
    """(miembros, sub-scopes) de cada `declaration scope` de una `catala-metadata`.

    `miembros` va de scope a `{nombre: clase}` (`input`, `internal`, `output`, `context`) y
    `sub-scopes` de scope a `{nombre: Módulo.Scope}`. Es un parseo de líneas, el mismo que hace
    `check_contracts.py` sobre los módulos de `src/`: la metadata es texto Catala, no JSON.
    """
    members: dict[str, dict[str, str]] = {}
    subscopes: dict[str, dict[str, str]] = {}
    scope: str | None = None
    for line in text.splitlines():
        scope_match = METADATA_SCOPE_RE.match(line)
        if scope_match is not None:
            scope = scope_match.group(1)
            members.setdefault(scope, {})
            subscopes.setdefault(scope, {})
            continue
        if scope is None:
            continue
        member_match = METADATA_MEMBER_RE.match(line)
        if member_match is not None:
            members[scope][member_match.group(2)] = member_match.group(1)
            continue
        subscope_match = METADATA_SUBSCOPE_RE.match(line)
        if subscope_match is not None:
            subscopes[scope][subscope_match.group(1)] = subscope_match.group(2)
    return members, subscopes


def frozen_contract_metadata(ticket: dict, fragment: dict) -> str:
    """La `catala-metadata` del ticket; si no la trae propia, la congelada del fragmento."""
    own = ticket.get("catala_metadata")
    if isinstance(own, str) and own.strip():
        return own
    freeze = fragment.get("planner_freeze")
    frozen = freeze.get("catala_metadata") if isinstance(freeze, dict) else None
    return frozen if isinstance(frozen, str) else ""


def _declared_names(members: dict[str, str]) -> str:
    return ", ".join(f"`{name}`" for name in sorted(members)) or "ninguno"


def consumes_contract_problem(
    where: str, entry: dict, members: dict[str, dict[str, str]], subscopes: dict[str, dict[str, str]]
) -> str | None:
    """Problema de un `consumes` con la metadata del ticket, o `None` si no lo hay.

    Un `scope` que la metadata no declara no se comprueba: puede ser el scope de otro ticket.
    """
    scope = str(entry.get("scope") or "").strip()
    name = str(entry.get("name") or "").strip()
    if not scope or not name or scope not in members:
        return None
    via = str(entry.get("via") or "input").strip()
    if via == "subscope":
        declared = subscopes.get(scope, {})
        if name in declared:
            return None
        return (
            f"{where}: `consumes` enlaza `{scope}.{name}` con `via: subscope` y la "
            f"`catala-metadata` del ticket no declara ese sub-scope (declara "
            f"{', '.join(f'`{sub}`' for sub in sorted(declared)) or 'ninguno'})"
        )
    allowed = INLINE_CONSUMES_KINDS if via == "inline" else CONSUMES_KINDS
    kind = members[scope].get(name)
    if kind is None:
        return (
            f"{where}: `consumes` cita `{scope}.{name}` y la `catala-metadata` del ticket no "
            f"declara ese nombre en el scope `{scope}` (declara {_declared_names(members[scope])})"
        )
    if kind not in allowed:
        return (
            f"{where}: `consumes` cita `{scope}.{name}`, que la `catala-metadata` declara como "
            f"`{kind}` y no como `{'` o `'.join(allowed)}`: el `consumes` solo enlaza entradas"
        )
    return None


def produces_contract_problem(
    where: str,
    entry: dict,
    members: dict[str, dict[str, str]],
    _subscopes: dict[str, dict[str, str]],
) -> str | None:
    """Problema de un `produces` con la metadata del ticket, o `None` si no lo hay.

    `_subscopes` no se usa: existe para que las dos listas del contrato se recorran con la misma
    llamada.
    """
    scope = str(entry.get("scope") or "").strip()
    name = str(entry.get("name") or "").strip()
    if not scope or not name or scope not in members:
        return None
    kind = members[scope].get(name)
    if kind is None:
        return (
            f"{where}: `produces` publica `{scope}.{name}` y la `catala-metadata` del ticket no "
            f"declara ese nombre en el scope `{scope}` (declara {_declared_names(members[scope])})"
        )
    if kind not in PRODUCES_KINDS:
        return (
            f"{where}: `produces` publica `{scope}.{name}`, que la `catala-metadata` declara como "
            f"`{kind}` y no como `{'` o `'.join(PRODUCES_KINDS)}`"
        )
    return None


def check_fragment_contract_names(
    rel: str, fragment: dict, errors: list[str], warnings: list[str]
) -> None:
    """Los `consumes`/`produces` de cada ticket nombran lo que declara su `catala-metadata`.

    El contrato de nombres tiene que cerrarse al congelar: un `consumes` que cita un nombre que
    el scope congelado no declara (W2-AN-01 consumía `general_tax_base` donde la escala declara
    `general_taxable_base`) solo se detectaba en `check_contracts.py`, con el ticket ya integrado.
    Se admite `input`/`context` en un `consumes` (`internal` si el enlace es `via: inline`, y el
    sub-scope que corresponde a `via: subscope`) y `output` en un `produces`: el esquema del
    fragmento no deja marcar un `produces` como `internal`, así que ningún fragmento legítimo
    necesita la excepción. Los casos ya congelados que la incumplen están en
    `WAVE2_CONTRACT_NAME_EXCEPTIONS`, con su ticket y su motivo, en vez de corregir el fragmento
    del Planner desde aquí; se emiten como WARNING para que la excepción se vea en cada pasada.
    """
    tickets = fragment.get("tickets")
    if not isinstance(tickets, list):
        return
    for ticket in tickets:
        if not isinstance(ticket, dict):
            continue
        ticket_id = str(ticket.get("id") or "").strip()
        where = f"{rel} ({ticket_id or '?'})"
        members, subscopes = metadata_scope_index(frozen_contract_metadata(ticket, fragment))
        for list_name, entry_problem in (
            ("consumes", consumes_contract_problem),
            ("produces", produces_contract_problem),
        ):
            for entry in ticket.get(list_name) or []:
                if not isinstance(entry, dict):
                    continue
                scope = str(entry.get("scope") or "")
                name = str(entry.get("name") or "")
                exception = WAVE2_CONTRACT_NAME_EXCEPTIONS.get((ticket_id, list_name, scope, name))
                if exception is not None:
                    warnings.append(
                        f"{where}: `{list_name}` cita `{scope}.{name}`, que la `catala-metadata` "
                        f"del ticket no declara: se admite por la lista de excepciones de "
                        f"`check_repo.py` — {exception}"
                    )
                    continue
                problem = entry_problem(where, entry, members, subscopes)
                if problem is not None:
                    errors.append(problem)


def fragment_schema_rel(wave: str) -> Path:
    """Esquema del fragmento: el de la Oleada 2 es el de la territorial, el resto el estatal."""
    return WAVE2_FRAGMENT_SCHEMA_REL if wave == WAVE2 else WAVE_BACKLOG_SCHEMA_REL


def load_fragment_schema(
    root: Path, schema_rel: Path, errors: list[str], cache: dict[Path, dict | None]
) -> dict | None:
    """Esquema del fragmento ya cargado; si falta o no es JSON, un solo ERROR por esquema."""
    if schema_rel in cache:
        return cache[schema_rel]
    cache[schema_rel] = None
    rel = schema_rel.as_posix()
    path = root / schema_rel
    if not path.is_file():
        errors.append(
            f"falta {rel}: sin el esquema del fragmento no se puede validar ningún fragmento "
            "del Planner que lo use"
        )
        return None
    try:
        schema = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{rel} no es JSON válido: {exc}")
        return None
    if not isinstance(schema, dict):
        errors.append(f"{rel} no es un objeto JSON: un esquema declara sus claves")
        return None
    cache[schema_rel] = schema
    return schema


def fragment_wave_problems(fragment: dict, path: Path) -> list[str]:
    """La oleada que declara el fragmento es la de su directorio (`wave4_backlog` → 4)."""
    declared = str(fragment.get("wave") if fragment.get("wave") is not None else "")
    directory = backlog_fragments.wave_of_dir(path)
    if declared == directory:
        return []
    return [
        f"'wave' declara '{declared}' y el fragmento vive en '{path.parent.name}', que es la "
        f"oleada '{directory}': el esquema que lo valida y la cola que lo recorre salen del "
        "directorio, así que la oleada declarada tiene que coincidir"
    ]


def frozen_sha_problem(label: str, metadata: object, declared: object) -> str | None:
    """La huella declarada de una spec congelada es el SHA-256 de su texto."""
    if not isinstance(metadata, str) or not metadata.strip() or not isinstance(declared, str):
        return None
    actual = backlog_fragments.digest(metadata)
    if declared == actual:
        return None
    return (
        f"{label}: 'catala_metadata_sha256' declara {declared} y el SHA-256 de su texto congelado "
        f"es {actual}: vuelve a congelarla con el Planner"
    )


def fragment_freeze_sha_problems(fragment: dict) -> list[str]:
    """Huella de la spec del fragmento y la de cada ticket que la congela por su cuenta."""
    problems: list[str] = []
    freeze = fragment.get("planner_freeze")
    if isinstance(freeze, dict):
        problem = frozen_sha_problem(
            "'planner_freeze'", freeze.get("catala_metadata"), freeze.get("catala_metadata_sha256")
        )
        if problem is not None:
            problems.append(problem)
    for ticket in fragment.get("tickets") or []:
        if not isinstance(ticket, dict) or "catala_metadata" not in ticket:
            continue
        problem = frozen_sha_problem(
            f"({ticket.get('id') or '?'})",
            ticket.get("catala_metadata"),
            ticket.get("catala_metadata_sha256"),
        )
        if problem is not None:
            problems.append(problem)
    return problems


def ticket_file_problems(ticket: dict) -> list[str]:
    """`target_file` bajo `src/<área>/2026/` y los tests del ticket bajo `src/<área>/tests/`.

    El área de los tests es la del módulo: un test de `src/lis/tests/` no prueba un módulo de
    `src/ccaa/`, y `clerk.toml` solo recoge los tests del directorio de su target.
    """
    target = str(ticket.get("target_file") or "").strip()
    if not target:
        return []
    parts = Path(target).parts
    if len(parts) < 4 or parts[0] != "src" or parts[2] != BACKLOG_TAX_YEAR:
        return [
            f"`target_file` '{target}' no vive bajo src/<área>/{BACKLOG_TAX_YEAR}/: el módulo de "
            "un ticket se declara en el directorio de su área y de su ejercicio"
        ]
    tests_dir = backlog_fragments.tests_dir_for(target)
    return [
        f"declara el fichero de tests '{declared}' fuera de {tests_dir}: los tests del ticket "
        f"viven en el directorio de tests del área de su módulo"
        for declared in declared_test_files(ticket)
        if not declared.startswith(tests_dir)
    ]


CONTRACT_STATES = ("determinista_implementable", "bloqueado", "dependencia_pendiente")
SCOPE_STATES = ("determinista", "bloqueado", "dependencia_pendiente")
EXCLUSION_BEHAVIORS = ("unknown", "absent_output", "out_of_scope")
COVERAGE_STATUSES = frozenset(
    {"pendiente", "en_curso", "contrastado", "auditado", "validado_aeat", "no_computacional"}
)
# Estados de COVERAGE que afirman una verificación del módulo. Una duda abierta de severidad `alta` o
# con `needs_adr`, o un scope bloqueado, impide los tres: ni `contrastado` ni `auditado` ni
# `validado_aeat` (ADR 038 §16.4).
COVERAGE_BLOCKING_STATES = frozenset({"contrastado", "auditado", "validado_aeat"})
CLOSED_QUESTION_STATUSES = frozenset({"cerrada", "resuelta", "closed", "resolved"})


def open_questions(fragment: dict) -> dict[str, dict]:
    """Dudas del fragmento por `id`, abiertas o cerradas.

    Las cerradas —las que declaran `status` de cierre o traen su `resolution`— siguen en el registro
    para no perder el historial, pero no bloquean nada. `check_repo` usa este índice para comprobar
    que un scope `bloqueado` cite una duda de verdad abierta y que ninguna duda abierta quede sin
    efecto sobre un ticket o un scope.
    """
    questions: dict[str, dict] = {}
    for entry in fragment.get("open_doubts") or []:
        if isinstance(entry, dict) and isinstance(entry.get("id"), str):
            questions[entry["id"]] = entry
    return questions


def duplicate_question_ids(fragment: dict) -> list[str]:
    """Ids de duda repetidos: dos entradas con el mismo `id` se pisan y silencian una de ellas."""
    seen: set[str] = set()
    repeated: list[str] = []
    for entry in fragment.get("open_doubts") or []:
        if not isinstance(entry, dict) or not isinstance(entry.get("id"), str):
            continue
        identifier = entry["id"]
        if identifier in seen and identifier not in repeated:
            repeated.append(identifier)
        seen.add(identifier)
    return repeated


def question_is_open(question: dict) -> bool:
    """Una duda está abierta mientras no declare su cierre de forma explícita.

    Cierra un `status` de cierre (`cerrada`, `resuelta`, …) o, cuando no hay `status`, una
    `resolution` no vacía. Un `status: abierta` con una `resolution` que solo dice «pendiente» no
    cierra nada: la duda sigue abierta.
    """
    status = question.get("status")
    if isinstance(status, str) and status.strip():
        return status.strip().lower() not in CLOSED_QUESTION_STATUSES
    resolution = question.get("resolution")
    return not (isinstance(resolution, str) and resolution.strip())


def question_block_targets(question: dict) -> list[str]:
    """Destinos declarados en `blocks`, calificados: `W4-IS-10` o `W4-IS-07:LisScope`."""
    targets = question.get("blocks") or []
    return [target.strip() for target in targets if isinstance(target, str) and target.strip()]


def scope_states_by_ticket(ticket: dict) -> dict[str, str]:
    """Estado de contrato de cada scope del ticket; solo las entradas con `scope`."""
    states: dict[str, str] = {}
    for entry in ticket.get("scope_states") or []:
        if isinstance(entry, dict) and isinstance(entry.get("scope"), str):
            states[entry["scope"]] = str(entry.get("state") or "")
    return states


def ticket_scope_names(ticket: dict) -> list[str]:
    """Scopes declarados por el ticket, en orden y sin repetir."""
    names: list[str] = []
    for name in ticket.get("scopes") or []:
        if isinstance(name, str) and name.strip():
            names.append(name.strip())
    return list(dict.fromkeys(names))


def repeated_scope_states(ticket: dict) -> list[str]:
    """Scopes que `scope_states` declara más de una vez (el esquema no lo detecta si difieren)."""
    seen: list[str] = []
    repeated: list[str] = []
    for entry in ticket.get("scope_states") or []:
        if not isinstance(entry, dict) or not isinstance(entry.get("scope"), str):
            continue
        scope = entry["scope"]
        if scope in seen and scope not in repeated:
            repeated.append(scope)
        seen.append(scope)
    return repeated


def contract_state_problems(fragment: dict) -> tuple[list[str], list[str]]:
    """Coherencia de los estados de contrato y del registro de dudas del fragmento.

    Reglas (ADR 038 §16):

    - todo ticket con `scopes` declara una entrada por scope en `scope_states`, con estado conocido,
      salvo que esté entero `bloqueado` y no publique nada;
    - un scope `bloqueado` cita en `blocked_by` dudas abiertas del fragmento, y esas dudas son de
      severidad `alta` o exigen ADR: no se bloquea con una duda menor;
    - un `produces` no publica un scope ajeno al ticket ni un scope bloqueado, y un ticket
      `bloqueado` no publica nada;
    - `launch: false` declara en `launch_gate` qué falta para lanzarlo;
    - cada `exclusions[].question` y cada `validation_blockers[]` existe y sigue abierta; una
      exclusión de comportamiento `unknown` dice en qué scope se devuelve el estado; los
      `validation_blockers` son de severidad `alta` o exigen ADR;
    - cada `dependency_effects[].ticket` figura en `depends_on`;
    - no hay dos dudas con el mismo `id`, y toda duda abierta de severidad `alta` o con `needs_adr`
      tiene efecto: o declara en `blocks` un ticket o un scope que el fragmento declara bloqueado, o
      figura en los `validation_blockers` de un ticket, que es lo que impide declararlo `auditado`
      o `validado_aeat` (ADR 038 §17.5). Una duda sin ninguno de los dos efectos es una duda
      silenciada.

    Devuelve (errores, avisos). Los avisos listan las dudas abiertas que bloquean algo, para que se
    vean en cada pasada sin rebajar ninguna severidad.
    """
    errors: list[str] = []
    warnings: list[str] = []
    tickets = [ticket for ticket in fragment.get("tickets") or [] if isinstance(ticket, dict)]
    mechanism_keys = (
        "contract_state",
        "scope_states",
        "exclusions",
        "validation_blockers",
        "dependency_effects",
    )
    if not any(any(key in ticket for key in mechanism_keys) for ticket in tickets):
        # Los fragmentos anteriores al estado de contrato conservan su comportamiento: la
        # separación no se aplica a quien no la ha adoptado (ADR 038 §16).
        return errors, warnings
    questions = open_questions(fragment)
    for identifier in duplicate_question_ids(fragment):
        errors.append(
            f"open_doubts ({identifier}): el id está repetido; dos entradas con el mismo id se "
            "pisan y una de ellas queda silenciada"
        )
    ticket_ids = {
        str(ticket.get("id") or "").strip()
        for ticket in tickets
        if str(ticket.get("id") or "").strip()
    }
    blocked_tickets = {
        str(ticket.get("id") or "").strip()
        for ticket in tickets
        if ticket.get("contract_state") == "bloqueado"
    }
    blocked_scopes: set[str] = set()

    for ticket in tickets:
        ticket_id = str(ticket.get("id") or "?").strip()
        where = f"({ticket_id})"
        state = ticket.get("contract_state")
        if isinstance(state, str) and state not in CONTRACT_STATES:
            errors.append(
                f"{where}: 'contract_state' declara '{state}' y los estados admitidos son "
                f"{', '.join(CONTRACT_STATES)}"
            )
        if ticket.get("launch") is False:
            gate = ticket.get("launch_gate")
            if not (isinstance(gate, str) and gate.strip()):
                errors.append(
                    f"{where}: 'launch' es false y no declara 'launch_gate': un ticket congelado "
                    "sin condición de lanzamiento se queda sin dueño"
                )

        scopes = ticket_scope_names(ticket)
        states = scope_states_by_ticket(ticket)
        if scopes and not states and isinstance(state, str) and state != "bloqueado":
            errors.append(
                f"{where}: declara un 'contract_state' y 'scopes' sin 'scope_states': cada scope "
                "necesita su estado de contrato"
            )
        if states:
            if not scopes:
                errors.append(f"{where}: declara 'scope_states' y no declara 'scopes'")
            for scope in sorted(set(scopes) ^ set(states)):
                errors.append(
                    f"{where}: 'scope_states' y 'scopes' no coinciden en '{scope}'"
                )
            for scope, scope_state in states.items():
                if scope_state not in SCOPE_STATES:
                    errors.append(
                        f"{where}: el scope '{scope}' declara estado '{scope_state}' y los "
                        f"admitidos son {', '.join(SCOPE_STATES)}"
                    )
                if scope_state == "bloqueado":
                    blocked_scopes.add(f"{ticket_id}:{scope}")
            for scope in repeated_scope_states(ticket):
                errors.append(
                    f"{where}: 'scope_states' declara dos veces el scope '{scope}'"
                )

        blocked_here = {
            scope for scope, scope_state in states.items() if scope_state == "bloqueado"
        }
        if (
            state in ("bloqueado", "dependencia_pendiente")
            and states
            and not blocked_here
            and all(scope_state != "bloqueado" for scope_state in states.values())
        ):
            # Un ticket bloqueado sin un solo scope bloqueado no dice qué está bloqueado: el estado
            # del contrato y el de sus scopes se contradicen (ADR 038 §17.5).
            errors.append(
                f"{where}: 'contract_state' es '{state}' y todos sus scopes declaran "
                "'determinista': el ticket no dice qué está bloqueado"
            )
        if ticket.get("launch") is True and (state == "bloqueado" or blocked_here):
            # La cola y el scheduler emiten prompt de lo que el fragmento declare lanzable: un
            # contrato bloqueado no puede llegar ahí ni por descuido de un `launch` (ADR 038 §17.5).
            errors.append(
                f"{where}: 'launch' es true y el ticket declara "
                f"{'su contrato' if state == 'bloqueado' else 'un scope'} bloqueado: la cola no "
                "puede lanzar un contrato bloqueado"
            )
        for list_name in ("produces", "consumes"):
            for entry in ticket.get(list_name) or []:
                if not isinstance(entry, dict):
                    continue
                scope = str(entry.get("scope") or "").strip()
                if scopes and scope not in scopes:
                    errors.append(
                        f"{where}: '{list_name}' cita el scope '{scope}', que el ticket no declara "
                        f"en 'scopes' ({', '.join(scopes)})"
                    )
                if list_name == "produces" and scope in blocked_here:
                    errors.append(
                        f"{where}: 'produces' publica '{scope}', que el ticket declara bloqueado: "
                        "un scope bloqueado no puede tener salida publicable"
                    )
        if state == "bloqueado" and (ticket.get("produces") or []):
            errors.append(
                f"{where}: 'contract_state' es 'bloqueado' y el ticket publica salidas en "
                "'produces': un contrato bloqueado no publica nada"
            )

        for entry in ticket.get("scope_states") or []:
            if not isinstance(entry, dict):
                continue
            scope = str(entry.get("scope") or "").strip()
            if entry.get("state") != "bloqueado":
                continue
            blockers = entry.get("blocked_by") or []
            if not isinstance(blockers, list) or not blockers:
                errors.append(
                    f"{where}: el scope bloqueado '{scope}' no cita en 'blocked_by' la duda que "
                    "lo bloquea"
                )
                continue
            for question_id in blockers:
                if not isinstance(question_id, str):
                    errors.append(
                        f"{where}: el scope bloqueado '{scope}' cita una duda que no es un id"
                    )
                    continue
                question = questions.get(question_id)
                if question is None:
                    errors.append(
                        f"{where}: el scope bloqueado '{scope}' cita la duda '{question_id}', que "
                        "el fragmento no registra en 'open_doubts'"
                    )
                    continue
                if not question_is_open(question):
                    errors.append(
                        f"{where}: el scope bloqueado '{scope}' cita la duda cerrada "
                        f"'{question_id}': una duda resuelta no bloquea nada"
                    )
                if question.get("severity") != "alta" and question.get("needs_adr") is not True:
                    errors.append(
                        f"{where}: el scope bloqueado '{scope}' cita la duda '{question_id}', que "
                        "no es de severidad alta ni exige ADR: no puede bloquear un contrato"
                    )

        for entry in ticket.get("exclusions") or []:
            if not isinstance(entry, dict):
                continue
            question_id = str(entry.get("question") or "").strip()
            question = questions.get(question_id)
            if question is None:
                errors.append(
                    f"{where}: 'exclusions' cita la duda '{question_id}', que el fragmento no "
                    "registra"
                )
                continue
            if not question_is_open(question):
                errors.append(
                    f"{where}: 'exclusions' cita la duda cerrada '{question_id}': la exclusión ya "
                    "no tiene sentido"
                )
            behavior = str(entry.get("behavior") or "").strip()
            if behavior not in EXCLUSION_BEHAVIORS:
                errors.append(
                    f"{where}: la exclusión de '{question_id}' declara '{behavior}' y los "
                    f"comportamientos admitidos son {', '.join(EXCLUSION_BEHAVIORS)}"
                )
            scope = entry.get("scope")
            if behavior == "unknown":
                if not isinstance(scope, str) or not scope.strip():
                    errors.append(
                        f"{where}: la exclusión de '{question_id}' declara 'unknown' y no dice en "
                        "qué scope se devuelve el estado"
                    )
                elif scope not in scopes:
                    errors.append(
                        f"{where}: la exclusión de '{question_id}' apunta al scope '{scope}', que "
                        "no es del ticket"
                    )
                elif states.get(scope) == "bloqueado":
                    errors.append(
                        f"{where}: la exclusión de '{question_id}' apunta al scope '{scope}', que "
                        "está bloqueado: un scope bloqueado se excluye, no devuelve estado"
                    )
            if behavior == "out_of_scope" and isinstance(scope, str) and scope in scopes:
                errors.append(
                    f"{where}: la exclusión de '{question_id}' marca fuera de alcance el scope "
                    f"'{scope}', que el ticket declara"
                )

        for question_id in ticket.get("validation_blockers") or []:
            if not isinstance(question_id, str):
                errors.append(
                    f"{where}: 'validation_blockers' contiene una entrada que no es un id de duda"
                )
                continue
            question = questions.get(question_id)
            if question is None:
                errors.append(
                    f"{where}: 'validation_blockers' cita la duda '{question_id}', que el "
                    "fragmento no registra"
                )
                continue
            if not question_is_open(question):
                errors.append(
                    f"{where}: 'validation_blockers' cita la duda cerrada '{question_id}'"
                )
            if question.get("severity") != "alta" and question.get("needs_adr") is not True:
                errors.append(
                    f"{where}: 'validation_blockers' cita la duda '{question_id}', que no es de "
                    "severidad alta ni exige ADR: no puede bloquear la validación"
                )

        depends_on = {
            str(dependency).strip() for dependency in ticket.get("depends_on") or []
        }
        for effect in ticket.get("dependency_effects") or []:
            if not isinstance(effect, dict):
                continue
            dependency = str(effect.get("ticket") or "").strip()
            if dependency not in depends_on:
                errors.append(
                    f"{where}: 'dependency_effects' cita '{dependency}', que no figura en "
                    "'depends_on'"
                )

    # Dudas que solo bloquean la validación: una duda que impide declarar un ticket `auditado` o
    # `validado_aeat` tiene efecto aunque no haya un ticket ni un scope declarados bloqueados, y no se
    # denuncia como silenciada (ADR 038 §17.5).
    validation_effects = {
        str(question_id)
        for ticket in tickets
        for question_id in (ticket.get("validation_blockers") or [])
        if isinstance(question_id, str)
    }
    for question_id, question in questions.items():
        if not question_is_open(question):
            continue
        targets = question_block_targets(question)
        blocking = question.get("severity") == "alta" or question.get("needs_adr") is True
        if blocking and not targets and question_id not in validation_effects:
            errors.append(
                f"open_doubts ({question_id}): duda abierta de severidad "
                f"{question.get('severity')} con needs_adr={question.get('needs_adr')} y sin "
                "'blocks' ni 'validation_blockers': una duda que no bloquea ningún ticket, scope ni "
                "validación queda silenciada"
            )
        for target in targets:
            ticket_id, _, scope = target.partition(":")
            if ticket_id not in ticket_ids:
                errors.append(
                    f"open_doubts ({question_id}): 'blocks' cita '{target}', que no es un ticket "
                    "del fragmento"
                )
                continue
            if scope and f"{ticket_id}:{scope}" not in blocked_scopes:
                errors.append(
                    f"open_doubts ({question_id}): 'blocks' cita el scope '{target}', que el "
                    "fragmento no declara bloqueado"
                )
            elif not scope and ticket_id not in blocked_tickets:
                errors.append(
                    f"open_doubts ({question_id}): 'blocks' cita '{target}', que no está "
                    "declarado bloqueado"
                )
        if blocking:
            if targets:
                where = f"bloquea {', '.join(targets)}"
            else:
                where = "bloquea la validación del ticket que la cita en 'validation_blockers'"
            warnings.append(
                f"open_doubts ({question_id}): duda abierta de severidad "
                f"{question.get('severity')} (needs_adr={question.get('needs_adr')}) que {where}; "
                "bloquea el cierre de esos destinos y el `auditado`/`validado_aeat` del módulo, no el "
                "núcleo determinista"
            )
    return errors, warnings


def coverage_statuses(root: Path) -> dict[str, str]:
    """Estado declarado en `docs/COVERAGE.md` para cada ticket de la tabla.

    Tolera el marcado de la tabla (`` `estado` `` y `` **`estado`** ``) y descarta las celdas con
    espacios, para que una palabra de la columna de notas no se confunda con el estado.
    """
    path = root / "docs" / "COVERAGE.md"
    statuses: dict[str, str] = {}
    if not path.is_file():
        return statuses
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 4 or not re.match(r"^W[0-9]+-", cells[0]):
            continue
        for cell in cells[1:]:
            text = cell.strip().strip("`*_ ").strip()
            if text in COVERAGE_STATUSES and " " not in text:
                statuses[cells[0]] = text
                break
    return statuses


def coverage_row_problems(fragment: dict, statuses: dict[str, str]) -> list[str]:
    """Un ticket que adopta el estado de contrato tiene fila en `docs/COVERAGE.md`.

    La puerta que impide `auditado` con dudas abiertas lee el estado de esa tabla: un ticket sin fila,
    o con la fila en un formato que no se reconoce, se queda sin puerta y podría declararse auditado
    por omisión (ADR 038 §17.5).
    """
    problems: list[str] = []
    mechanism_keys = ("contract_state", "scope_states", "exclusions", "validation_blockers")
    for ticket in fragment.get("tickets") or []:
        if not isinstance(ticket, dict):
            continue
        if not any(key in ticket for key in mechanism_keys):
            continue
        ticket_id = str(ticket.get("id") or "").strip()
        if ticket_id and ticket_id not in statuses:
            problems.append(
                f"{ticket_id}: declara estado de contrato y docs/COVERAGE.md no tiene su fila con "
                "un estado reconocible: sin fila no hay puerta de `auditado` ni de `validado_aeat`"
            )
    return problems


def coverage_blocker_problems(fragment: dict, statuses: dict[str, str]) -> list[str]:
    """Un ticket bloqueado o con dudas bloqueantes no puede estar `contrastado`, `auditado` ni `validado_aeat`.

    Es la mitad que falta de la separación por estado de contrato: el núcleo determinista puede
    cerrar su spec, pero mientras una duda abierta bloquee la verificación, el módulo no se declara
    auditado ni validado. Sin esta comprobación la separación se quedaría en una nota de color.
    """
    problems: list[str] = []
    for ticket in fragment.get("tickets") or []:
        if not isinstance(ticket, dict):
            continue
        ticket_id = str(ticket.get("id") or "").strip()
        blockers = ticket.get("validation_blockers") or []
        blocked = ticket.get("contract_state") == "bloqueado" or any(
            state == "bloqueado" for state in scope_states_by_ticket(ticket).values()
        )
        if not ticket_id or not (blockers or blocked):
            continue
        if statuses.get(ticket_id) in COVERAGE_BLOCKING_STATES:
            problems.append(
                f"{ticket_id}: docs/COVERAGE.md lo declara '{statuses[ticket_id]}' y el ticket "
                "está bloqueado o tiene dudas abiertas que impiden esa verificación"
            )
    return problems


def check_planner_fragments(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Todo fragmento del Planner valida contra su esquema y su spec congelada es coherente.

    Los fragmentos de la Oleada 2 validan contra `docs/wave2_backlog/schema.json`, que fija el
    contrato de `AGENTS.md` §5 —la spec congelada, los tickets y sus salidas— y las relaciones
    entre deducciones que ningún ticket ve por separado: `incompatibilities` y `global_caps` son
    obligatorias, aunque estén vacías, porque el cierre de la comunidad (art. 77.1.b LIRPF) suma
    todas las deducciones del fragmento. Los de las oleadas estatales (4, 5, 6) validan contra
    `docs/wave_backlog_schema.json`, el mismo contrato por ticket sin las claves de la
    territorial.

    Se reutiliza `collect_reports.validate` en lugar de duplicar un validador: el repo no
    depende de `jsonschema`. Ni `schema.json` ni `wave_backlog_schema.json` se validan contra sí
    mismos. Además del esquema se comprueba, en código, lo que este subconjunto no alcanza: la
    oleada declarada frente a la del directorio, los directorios de cada `target_file` y de sus
    tests y —en las oleadas sin cableado propio— el SHA-256 de la spec congelada del fragmento y
    de cada ticket que la congela por su cuenta. Y el contrato de nombres de cada ticket contra su `catala-metadata` congelada
    (`check_fragment_contract_names`): un `consumes` que cita un nombre que el scope no declara se
    ve aquí, al congelar, y no con el ticket ya integrado. La red de seguridad del cableado
    (`check_fragment_freeze_interface`) se queda en la Oleada 2: su `id` y sus ficheros son los de
    la territorial.
    """
    fragments = backlog_fragments.fragment_paths(root)
    if not fragments:
        return

    schemas: dict[Path, dict | None] = {}
    for path in fragments:
        rel = path.relative_to(root).as_posix()
        try:
            fragment = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel} no es JSON válido: {exc}")
            continue
        if not isinstance(fragment, dict):
            errors.append(f"{rel} no es un objeto JSON: un fragmento del Planner declara sus claves")
            continue

        wave = backlog_fragments.fragment_wave(fragment, path)
        schema = load_fragment_schema(root, fragment_schema_rel(wave), errors, schemas)
        if schema is not None:
            errors.extend(f"{rel}: {issue}" for issue in collect_reports.validate(fragment, schema))
        errors.extend(f"{rel}: {problem}" for problem in fragment_wave_problems(fragment, path))
        for ticket in fragment.get("tickets") or []:
            if not isinstance(ticket, dict):
                continue
            where = f"{rel} ({ticket.get('id') or '?'})"
            errors.extend(f"{where}: {problem}" for problem in ticket_file_problems(ticket))
        check_fragment_contract_names(rel, fragment, errors, warnings)
        state_errors, state_warnings = contract_state_problems(fragment)
        errors.extend(f"{rel}: {problem}" for problem in state_errors)
        warnings.extend(f"{rel}: {warning}" for warning in state_warnings)
        statuses = coverage_statuses(root)
        errors.extend(
            f"{rel}: {problem}" for problem in coverage_blocker_problems(fragment, statuses)
        )
        errors.extend(
            f"{rel}: {problem}" for problem in coverage_row_problems(fragment, statuses)
        )
        if wave == WAVE2:
            # La huella de la Oleada 2 la comprueba el cableado (`wire_wave2.freeze_problems`) y
            # su red de seguridad al congelar; aquí se comprueba la de las oleadas que no tienen
            # cableado propio, que hasta ahora no la miraba nadie.
            check_fragment_freeze_interface(rel, fragment, errors, warnings)
        else:
            errors.extend(f"{rel}: {problem}" for problem in fragment_freeze_sha_problems(fragment))


def check_fragment_freeze_interface(
    rel: str, fragment: dict, errors: list[str], warnings: list[str]
) -> None:
    """Fragmento completo al congelar (red de seguridad de la 2B, `HANDOFF_2C.md` §4.5 y §4.8).

    Reutiliza `wire_wave2.freeze_interface_problems` —la misma comprobación que corre el cableado,
    también con `--check`— para que un fragmento incompleto se vea en la CI al congelar y no al
    cablear: `produces[].scope` sin declarar en la metadata del ticket (W2-IB-11),
    `zero_divisor_fields` sin campo en la interfaz (W2-LR-14) y `consumes` `via: subscope` con
    `from_name`. Además, cada `id` lleva la sigla de su territorio (`W2-NA-NN` en Navarra). Los
    huecos ya congelados que ampara `wire_wave2.FREEZE_INTERFACE_EXCEPTIONS` salen en un solo
    WARNING por fragmento, para que la excepción se vea en cada pasada sin inundar el informe.
    """
    ccaa = str(fragment.get("ccaa") or "")
    excused_tickets: list[str] = []
    for ticket in fragment.get("tickets") or []:
        if not isinstance(ticket, dict):
            continue
        where = f"{rel} ({ticket.get('id') or '?'})"
        errors.extend(f"{where}: {problem}" for problem in wire_wave2.ticket_id_problems(ticket, ccaa))
        found, excused = wire_wave2.freeze_interface_problems(ticket, fragment)
        errors.extend(f"{where}: {problem}" for problem in found)
        if excused:
            excused_tickets.append(f"{ticket.get('id')} ({len(excused)})")
    if excused_tickets:
        warnings.append(
            f"{rel}: contrato congelado incompleto amparado por `FREEZE_INTERFACE_EXCEPTIONS` de "
            f"`wire_wave2.py` en {', '.join(excused_tickets)}: se corrige al recongelar"
        )


def fenced_blocks(text: str) -> list[tuple[str, str]]:
    """(lenguaje, cuerpo) de cada bloque cercado del Markdown, en orden de aparición."""
    return [
        (match.group("lang"), match.group("body")) for match in FENCED_BLOCK_RE.finditer(text)
    ]


def catala_code_blocks(text: str) -> list[str]:
    """Cuerpos de los bloques ```` ```catala ````; ```` ```catala-metadata ```` queda fuera."""
    return [body for lang, body in fenced_blocks(text) if lang == CATALA_LANG]


def has_effective_catala(text: str) -> bool:
    """El fichero tiene un bloque ```` ```catala ```` con código efectivo.

    Vale cualquier línea que no sea un comentario ni espacio en blanco. La `catala-metadata`
    congelada por el Planner no cuenta: un módulo que solo la lleva es un esqueleto y el
    backlog va por delante del código.
    """
    for block in catala_code_blocks(text):
        for line in block.splitlines():
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                return True
    return False


def test_code_lines(text: str) -> list[str]:
    """Líneas donde puede vivir un `#[test]` de código en un fichero de tests.

    Si el fichero tiene bloques ```` ```catala ````, solo cuentan esos: la prosa del Markdown,
    las cercas de otros lenguajes y la `catala-metadata` no son código. Si no tiene ninguna
    cerca, el fichero es código a secas y se lee entero.
    """
    blocks = catala_code_blocks(text)
    if blocks:
        return [line for block in blocks for line in block.splitlines()]
    if "```" in text:
        return []
    return text.splitlines()


def has_oracle_test(text: str) -> bool:
    """El fichero declara al menos un `#[test]` de código.

    Se exige el atributo solo en su línea, así que ni la prosa que lo menciona ni un
    `# #[test]` comentado cuentan como test.
    """
    return any(line.strip() == TEST_ATTRIBUTE for line in test_code_lines(text))


def catala_code_lines(text: str) -> list[tuple[int, str]]:
    """(número de línea, texto sin espacios) de cada línea de los bloques ```` ```catala ````."""
    lines: list[tuple[int, str]] = []
    for match in FENCED_BLOCK_RE.finditer(text):
        if match.group("lang") != CATALA_LANG:
            continue
        first = text.count("\n", 0, match.start("body")) + 1
        for offset, line in enumerate(match.group("body").splitlines()):
            lines.append((first + offset, line.strip()))
    return lines


def test_marker_lines(text: str) -> list[tuple[int, str]]:
    """(número de línea, texto) de cada línea del fichero que parece una marca de test."""
    return [
        (number, stripped)
        for number, line in enumerate(text.splitlines(), start=1)
        if (stripped := line.strip()) and TEST_MARKER_LIKE_RE.match(stripped)
    ]


def test_marker_problems(text: str) -> list[tuple[int | None, str]]:
    """(línea o `None`, problema) de un fichero de tests que no ejecuta casos o los marca mal.

    «Cero fallos» y «cero casos» son estados distintos (ADR 007 §17): se exige el atributo exacto
    `#[test]` dentro de un bloque ```` ```catala ```` y se rechaza cada variante con su línea. Un
    `#[test]` fuera de los bloques `catala` se reporta aparte, porque es el que Catala no ve.

    Un esqueleto sin código Catala y sin marcas —el «Pendiente.» con el que el backlog va por
    delante del código— no da problemas, igual que en la puerta de cierres de la Oleada 2.
    """
    blocks = catala_code_blocks(text)
    markers = test_marker_lines(text)
    if not blocks and not markers:
        return []

    inside = {number for number, _line in catala_code_lines(text)}
    problems: list[tuple[int | None, str]] = []
    executed = 0
    for number, line in markers:
        if line == TEST_ATTRIBUTE and number in inside:
            executed += 1
        elif line == TEST_ATTRIBUTE:
            problems.append(
                (
                    number,
                    "el marcador `#[test]` está fuera de un bloque `catala`, así que Catala no "
                    "ejecuta ese caso",
                )
            )
        else:
            problems.append(
                (
                    number,
                    f"marcador de test con una variante (`{line}`): el único marcador que Catala "
                    f"reconoce es `{TEST_ATTRIBUTE}` dentro de un bloque `catala`",
                )
            )
    if not executed:
        problems.append(
            (
                None,
                "no tiene ningún `#[test]` dentro de un bloque `catala`: un fichero de tests que "
                "no ejecuta ningún caso no acredita nada, y `clerk test` informa de cero fallos "
                "sobre cero casos (ADR 007 §17)",
            )
        )
    return problems


def check_test_markers(root: Path, errors: list[str]) -> None:
    """Todo `src/**/tests/test_*.catala_en.md` ejecuta un `#[test]` y no usa variantes.

    El Oracle de W2-CB-05 marcó sus 35 casos con `##[test]`, que Catala no reconoce, y `clerk
    test` informó de cero fallos: el fichero no ejecutaba nada (ADR 007 §17). Esta puerta recorre
    todos los ficheros de tests del repo —no solo los de los tickets del backlog, porque un test
    suelto del mismo módulo acredita tanto como el del ticket— y falla con fichero y línea.
    """
    for path in sorted((root / "src").rglob(TEST_FILES_PATTERN)):
        if path.parent.name != TESTS_DIR_NAME:
            continue
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"{rel}: no se pudo leer para comprobar sus marcadores de test: {exc}")
            continue
        for line, problem in test_marker_problems(text):
            errors.append(f"{rel}: {problem}" if line is None else f"{rel}:{line}: {problem}")


def closure_problem(path: Path, ticket_id: str, role: str) -> str | None:
    """Motivo por el que un cierre no vale, o `None` si vale.

    No repite la validación de `collect_reports`: solo exige que exista, que sea un objeto JSON
    no vacío y que, si declara `ticket_id` o `role`, coincidan con el ticket.
    """
    if not path.is_file():
        return "no existe"
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return f"no es JSON válido: {exc.msg}"
    if not isinstance(report, dict):
        return f"no es un objeto JSON (es {type(report).__name__})"
    if not report:
        return "está vacío"
    declared_ticket = report.get("ticket_id")
    if isinstance(declared_ticket, str):
        declared_ticket = declared_ticket.strip()
        if declared_ticket and declared_ticket != ticket_id:
            return f"declara ticket_id '{declared_ticket}' en vez de '{ticket_id}'"
    declared_role = report.get("role")
    if isinstance(declared_role, str):
        declared_role = declared_role.strip()
        if declared_role and declared_role != role:
            return f"declara role '{declared_role}' en vez de '{role}'"
    return None


def implemented_target_files(root: Path, ticket: dict) -> list[str]:
    """`target_file`/`target_files` del ticket que ya contienen código Catala efectivo."""
    implemented: list[str] = []
    for name in declared_target_files(ticket):
        path = root / name
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        if has_effective_catala(text):
            implemented.append(name)
    return implemented


def wave_backlog_paths(root: Path) -> list[Path]:
    """Todo lo que declara tickets: las fusiones, los fragmentos de cada oleada y el bloque 0."""
    return backlog_fragments.ticket_source_paths(root)


def is_wave2_ticket(backlog: dict, ticket: dict) -> bool:
    """El ticket es de la Oleada 2: manda su `wave`; si no lo declara, el del backlog."""
    wave = ticket.get("wave")
    if wave is None:
        wave = backlog.get("wave")
    return wave is not None and str(wave).strip() == "2"


def check_wave2_closures(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Puerta de cierre de la Oleada 2: módulo implementado con Coder, Oracle y un `#[test]`.

    Un ticket está implementado cuando su `target_file` existe y lleva al menos un bloque
    ```` ```catala ```` con código efectivo; la sola `catala-metadata` no lo está. Para esos
    tickets se exige el cierre del Coder, el del Oracle y al menos un `#[test]` de código en el
    `oracle_test_file` declarado. Los fragmentos del Planner y la fusión declaran los mismos
    tickets: se diagnostica una vez por `id`. Los tickets sin módulo implementado no se tocan,
    de modo que el backlog puede ir por delante del código.
    """
    reports_dir = root / collect_reports.REPORTS_DIR_NAME
    checked: set[str] = set()

    for path in wave_backlog_paths(root):
        rel = path.relative_to(root).as_posix()
        try:
            backlog = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            warnings.append(f"{rel}: no se pudo leer para la puerta de cierres de la Oleada 2: {exc}")
            continue
        if not isinstance(backlog, dict) or not isinstance(backlog.get("tickets"), list):
            continue

        for ticket in backlog["tickets"]:
            if not isinstance(ticket, dict) or not is_wave2_ticket(backlog, ticket):
                continue
            ticket_id = str(ticket.get("id") or "").strip()
            implemented = implemented_target_files(root, ticket) if ticket_id else []
            if not implemented:
                continue
            if ticket_id in checked:
                continue
            checked.add(ticket_id)

            where = f"{rel} ({ticket_id})"
            target = ", ".join(implemented)
            for role, label in WAVE2_ROLES.items():
                report = reports_dir / f"{ticket_id}__{role}.json"
                report_rel = (collect_reports.REPORTS_DIR_NAME / report.name).as_posix()
                problem = closure_problem(report, ticket_id, role)
                if problem is not None:
                    errors.append(
                        f"{where}: {target} ya está implementado y falta el cierre del {label} "
                        f"{report_rel} ({problem}); {WAVE2_CLOSURE_HINT}."
                    )

            oracle = ticket.get("oracle_test_file")
            oracle_rel = oracle.strip() if isinstance(oracle, str) else ""
            if not oracle_rel:
                errors.append(
                    f"{where}: {target} ya está implementado y el ticket no declara "
                    f"'oracle_test_file', así que no hay dónde exigir el `#[test]` del Oracle; "
                    f"{WAVE2_CLOSURE_HINT}."
                )
                continue
            oracle_path = root / oracle_rel
            if not oracle_path.is_file():
                errors.append(
                    f"{where}: {target} ya está implementado y falta el fichero de tests del "
                    f"Oracle {oracle_rel} (lo declara 'oracle_test_file'); {WAVE2_CLOSURE_HINT}."
                )
                continue
            if not has_oracle_test(oracle_path.read_text(encoding="utf-8")):
                errors.append(
                    f"{where}: {target} ya está implementado y {oracle_rel} no tiene ningún "
                    f"`#[test]` de código: un esqueleto «Pendiente» o un `#[test]` dentro de un "
                    f"comentario o de la prosa no cierra el ticket; {WAVE2_CLOSURE_HINT}."
                )


def audited_without_auditor(root: Path) -> list[str]:
    """Tickets que `docs/COVERAGE.md` da por `auditado` sin su `<ticket>__auditor.json` en el repo.

    `auditado` afirma que el Blind Auditor ha cerrado el ticket; sin su cierre JSON la fila solo
    puede ser `contrastado` (Coder + Oracle cruzados). Es el desfase heredado de cuando
    `integrate_wave2.py` escribía `auditado` al fusionar el cruce.
    """
    reports_dir = root / collect_reports.REPORTS_DIR_NAME
    return sorted(
        ticket_id
        for ticket_id, state in coverage_statuses(root).items()
        if state == "auditado" and not (reports_dir / f"{ticket_id}__auditor.json").is_file()
    )


def check_audited_have_auditor(root: Path, warnings: list[str]) -> None:
    """Aviso (no error) por cada ticket `auditado` sin cierre del Blind Auditor.

    Es aviso y no error porque hay un histórico de filas `auditado` anteriores a la separación
    `contrastado`/`auditado`: `python3 scripts/integrate_wave2.py --sync-coverage` las lista y,
    con `--write`, las recalcula. Cuando ese histórico se sanee, este aviso pasa a error.
    """
    missing = audited_without_auditor(root)
    if missing:
        shown = ", ".join(missing[:8]) + (" …" if len(missing) > 8 else "")
        warnings.append(
            f"docs/COVERAGE.md: {len(missing)} ticket(s) `auditado` sin docs/ticket_reports/"
            f"<ticket>__auditor.json ({shown}); sin el cierre del Blind Auditor solo valen "
            "`contrastado` (`integrate_wave2.py --sync-coverage`)"
        )


def lg19_kinds() -> tuple[str, ...]:
    """Los `kind` de la línea LG19, leídos de `KINDS` de su integrador cuando está.

    `lg_integracion.py` es la fuente de verdad del orden y de los nombres de las etapas; aquí solo
    hay una copia de emergencia para cuando el integrador todavía no existe (la línea sin empezar).
    """
    try:
        import lg_integracion
    except ImportError:  # pragma: no cover - solo si falta el fichero del integrador
        return LG19_KINDS
    return tuple(getattr(lg_integracion, "KINDS", LG19_KINDS))


def lg19_run_problem(source: str) -> str | None:
    """Contrato **estático** de una etapa LG19: `run(root, events)` en el nivel de arriba.

    No se importa ni se ejecuta el módulo. El contrato de verdad —`run` y la CLI ejecutados,
    eventos validados campo a campo— lo pasa `python3 scripts/lg_integracion.py contract` en
    `.github/workflows/legalize.yml`, y ese paso tarda minutos porque el grafo recorre el corpus.
    `check_repo.py` corre en cada rama y en cada worktree, así que aquí solo cabe lo que un `ast`
    decide en milisegundos: que el módulo compile y que declare la firma del contrato. Un
    `scripts/lg_*.py` que no compila dejaría la línea entera sin contrato, y eso sí se ve aquí.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        return f"no compila: {exc.msg} (línea {exc.lineno})"
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef) or node.name != "run":
            continue
        positional = [arg.arg for arg in node.args.posonlyargs + node.args.args]
        if len(positional) < 2:
            return f"`run` no recibe `(root, events)`: tiene ({', '.join(positional)})"
        if positional[:2] != ["root", "events"]:
            return f"`run` recibe ({', '.join(positional[:2])}), el contrato pide `(root, events)`"
        return None
    return "no define `run(root, events)`: el contrato de etapa no se cumple"


def lg19_network_imports(source: str) -> list[str]:
    """Imports de red en el fuente de un módulo, con el patrón del integrador si está."""
    try:
        import lg_integracion
    except ImportError:  # pragma: no cover - solo si falta el fichero del integrador
        return []
    return lg_integracion.network_imports(source)


def lg19_traceability_problems(root: Path, name: str) -> list[str]:
    """Un módulo de la línea se acredita con su documentación y su test, y el doc cita a los dos.

    `name` es el `kind` de la etapa o `integracion`. Sin el doc o sin el test, el módulo es un
    fichero suelto: nadie puede saber qué promete ni con qué se comprueba, que es justo lo que la
    línea no admite (`AGENTS.md` §1.5 y §3). Y un doc que no nombra ni al módulo ni a su test deja
    la traza a medias, que es el caso que se escapa cuando los tres ficheros existen.
    """
    module = f"scripts/lg_{name}.py"
    test = f"tests/normative/test_lg_{name}.py"
    doc = f"docs/lg_{name}.md"
    problems: list[str] = []
    doc_path = root / doc
    if not doc_path.is_file():
        problems.append(f"línea LG19: `{module}` sin documentación (`{doc}`)")
    if not (root / test).is_file():
        problems.append(f"línea LG19: `{module}` sin test (`{test}`)")
    if doc_path.is_file():
        try:
            text = doc_path.read_text(encoding="utf-8")
        except OSError as exc:  # pragma: no cover - defensivo
            problems.append(f"línea LG19: `{doc}` no se puede leer ({exc})")
            return problems
        for needle in (module, test):
            if needle not in text:
                problems.append(f"línea LG19: `{doc}` no cita `{needle}` (traza del módulo rota)")
    return problems


def check_lg19_line(
    root: Path, errors: list[str], warnings: list[str], *, strict: bool = False
) -> None:
    """Puerta rápida de la línea LG19: contrato estático, trazabilidad y ficheros de la ronda.

    Qué comprueba, y por qué así:

    1. **Contrato estático** de cada `scripts/lg_<etapa>.py`: compila y declara `run(root, events)`.
       Un módulo presente que incumple es un error en cualquier rama: no hay contexto en el que un
       contrato roto sea aceptable.
    2. **Trazabilidad**: cada módulo tiene su `docs/lg_<etapa>.md`, su
       `tests/normative/test_lg_<etapa>.py` y su doc cita a los dos. Un test o un doc que
       desaparece deja el módulo sin trazabilidad aunque siga ahí. La línea entera se acredita
       además con `tests/normative/test_normative_impact.py` (la suite normativa que ejecuta su CI)
       y con `.github/workflows/legalize.yml`; como los módulos, esos dos faltan legítimamente
       mientras la línea se escribe y son error con `--strict-lg19`.
    3. **Ficheros de la línea**: un `scripts/lg_*.py` que define el contrato de etapa y no está en
       `KINDS` del integrador es un error: es una séptima etapa que el flujo no ejecuta, y el
       informe diría «completo» sin haberla llamado nunca.
    4. **Faltantes**: una etapa ausente es **aviso** mientras la línea se escribe (rama de módulo,
       línea sin empezar) y **error** con `--strict-lg19`, que es el modo de la integración final y
       de las PR de `.github/workflows/legalize.yml`. El 3 de `lg_integracion.py contract` y el 3
       del flujo ya funcionan así; esta puerta repite la misma regla con el mismo sentido.

    Nada de esto levanta el corpus, ejecuta un módulo ni toca la red: por eso puede correr en cada
    `check_repo.py` sin coste apreciable.
    """
    scripts = root / "scripts"
    modules = (
        [
            path
            for path in sorted(scripts.glob(LG19_SCRIPTS_GLOB))
            if not path.name.startswith(LG19_OTHER_LINE_PREFIX)
        ]
        if scripts.is_dir()
        else []
    )
    kinds = lg19_kinds()
    # La línea «empieza» con una etapa o con su integrador, no con una herramienta suelta.
    started = (scripts / f"lg_{LG19_INTEGRATOR}.py").is_file() or any(
        (scripts / f"lg_{kind}.py").is_file() for kind in kinds
    )
    if not started:
        message = (
            "línea LG19 sin empezar: no hay etapas (`scripts/lg_<etapa>.py`) ni integrador, así que "
            "no hay contrato ni trazabilidad que comprobar (las demás puertas no cambian)"
        )
        (errors if strict else warnings).append(message)
        return

    for kind in kinds:
        path = scripts / f"lg_{kind}.py"
        if not path.is_file():
            message = f"línea LG19: falta `scripts/lg_{kind}.py` (etapa `{kind}`)"
            (errors if strict else warnings).append(message)
            continue
        try:
            source = path.read_text(encoding="utf-8")
        except OSError as exc:  # pragma: no cover - defensivo
            errors.append(f"línea LG19: `scripts/lg_{kind}.py` no se puede leer ({exc})")
            continue
        problem = lg19_run_problem(source)
        if problem is not None:
            errors.append(f"línea LG19: `scripts/lg_{kind}.py`: {problem}")
        imports = lg19_network_imports(source)
        if imports:
            warnings.append(
                f"línea LG19: `scripts/lg_{kind}.py` importa {', '.join(imports)}; "
                "el contrato de la línea es offline"
            )
        errors.extend(lg19_traceability_problems(root, kind))

    integrator = scripts / f"lg_{LG19_INTEGRATOR}.py"
    if not integrator.is_file():
        # El integrador llega con la integración, igual que las etapas que no son de esta rama: en la
        # rama de un módulo todavía no está y eso es «pendiente», no «roto».
        message = (
            f"línea LG19: falta `scripts/lg_{LG19_INTEGRATOR}.py`, el integrador que da contrato "
            "y flujo a la línea"
        )
        (errors if strict else warnings).append(message)
    else:
        try:
            source = integrator.read_text(encoding="utf-8")
        except OSError as exc:  # pragma: no cover - defensivo
            source = ""
            errors.append(f"línea LG19: `scripts/lg_{LG19_INTEGRATOR}.py` no se puede leer ({exc})")
        problem = lg19_run_problem(source) if source else None
        if problem is not None:
            errors.append(f"línea LG19: `scripts/lg_{LG19_INTEGRATOR}.py`: {problem}")
        errors.extend(lg19_traceability_problems(root, LG19_INTEGRATOR))

    known = {f"lg_{kind}.py" for kind in kinds} | {f"lg_{LG19_INTEGRATOR}.py"}
    for path in modules:
        if path.name in known:
            continue
        try:
            source = path.read_text(encoding="utf-8")
        except OSError as exc:  # pragma: no cover - defensivo
            errors.append(f"línea LG19: `scripts/{path.name}` no se puede leer ({exc})")
            continue
        problem = lg19_run_problem(source)
        if problem is None:
            errors.append(
                f"línea LG19: `scripts/{path.name}` declara el contrato de etapa pero no está en "
                "`KINDS` de `scripts/lg_integracion.py`: el flujo no la ejecutaría nunca"
            )
        elif "no compila" in problem:
            errors.append(f"línea LG19: `scripts/{path.name}`: {problem}")

    # Lo de la línea entera sigue la misma severidad que una etapa ausente: en una rama de módulo
    # la suite normativa y el workflow de la línea llegan con la integración, no con el módulo.
    for rel, what in (
        (LG19_NORMATIVE_TEST, "la suite normativa que ejecuta su CI (`test_normative_impact`)"),
        (LG19_WORKFLOW, "la CI aislada y de solo lectura de la línea"),
    ):
        if (root / rel).is_file():
            continue
        message = f"línea LG19: falta `{rel.as_posix()}`, {what}"
        (errors if strict else warnings).append(message)


def check_legal_and_boundaries(
    errors: list[str], warnings: list[str], *, literal_text: bool = True
) -> None:
    """Comprobaciones mecánicas del plan (§3.E.6): texto legal, redacción 2027 y fronteras."""
    legal_errors, legal_warnings = check_legal_text.run(ROOT, literal_text=literal_text)
    errors.extend(legal_errors)
    warnings.extend(legal_warnings)

    boundary_errors, boundary_warnings = check_boundaries.run(ROOT)
    errors.extend(boundary_errors)
    warnings.extend(boundary_warnings)


def check_symbol_index(errors: list[str]) -> None:
    """`docs/SYMBOLS_INDEX.md` está al día: lo regenera `generate_symbol_index.py --check`."""
    errors.extend(generate_symbol_index.run(ROOT, check=True))


def check_ticket_reports(errors: list[str], warnings: list[str]) -> None:
    """Cierres de `docs/ticket_reports/` válidos y sin deudas que bloqueen la tanda."""
    report_errors, report_warnings, _collection = collect_reports.collect(ROOT, strict=True)
    errors.extend(report_errors)
    warnings.extend(report_warnings)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Comprobaciones deterministas de Quod.")
    parser.add_argument(
        "--skip-legal-text",
        action="store_true",
        help="omite la comparación párrafo a párrafo contra sources/ (es la comprobación lenta)",
    )
    parser.add_argument(
        "--skip-symbol-index",
        action="store_true",
        help="omite la comprobación de docs/SYMBOLS_INDEX.md (en los worktrees de la Oleada 2 el "
        "índice lo regenera el Integrador al fusionar)",
    )
    parser.add_argument(
        "--skip-reports",
        action="store_true",
        help="omite la validación estricta de los cierres de docs/ticket_reports/",
    )
    parser.add_argument(
        "--skip-wave2-closures",
        action="store_true",
        help="omite la puerta de cierres de la Oleada 2 (Coder, Oracle y `#[test]`): es la que "
        "corre en un worktree de Coder antes de que exista el Oracle paralelo",
    )
    parser.add_argument(
        "--strict-lg19",
        action="store_true",
        help="exige las seis etapas de la línea LG19: una etapa ausente pasa de aviso a error (es "
        "el modo de la integración final y de las PR en .github/workflows/legalize.yml)",
    )
    parser.add_argument(
        "--only-lg19",
        action="store_true",
        help="ejecuta solo la puerta de la línea LG19 (ni fuentes, ni backlogs, ni cierres, ni "
        "índice de símbolos): es lo que corre la CI aislada de la línea",
    )
    args = parser.parse_args(argv)

    errors: list[str] = []
    warnings: list[str] = []
    if args.only_lg19:
        check_lg19_line(ROOT, errors, warnings, strict=args.strict_lg19)
        return _report(errors, warnings, "línea LG19 (contrato estático y trazabilidad)")

    check_required_files(errors)
    check_sources_manifest(errors)
    check_catala_modules_and_duplicates(errors)
    check_test_markers(ROOT, errors)
    check_backlogs(ROOT, errors, warnings)
    check_planner_fragments(ROOT, errors, warnings)
    if not args.skip_wave2_closures:
        check_wave2_closures(ROOT, errors, warnings)
        check_audited_have_auditor(ROOT, warnings)
    check_lg19_line(ROOT, errors, warnings, strict=args.strict_lg19)
    if not args.skip_symbol_index:
        check_symbol_index(errors)
    if not args.skip_reports:
        check_ticket_reports(errors, warnings)
    check_legal_and_boundaries(errors, warnings, literal_text=not args.skip_legal_text)

    closures = (
        ""
        if args.skip_wave2_closures
        else "cierres de la Oleada 2 (Coder, Oracle y `#[test]`), "
    )
    return _report(
        errors,
        warnings,
        "estructura, módulos y declaraciones sin duplicados ni huérfanos; marcadores de test; "
        f"backlogs, fragmentos del Planner, {closures}línea LG19 (contrato estático y "
        "trazabilidad), índice de símbolos y cierres de ticket en regla; texto legal y fronteras",
    )


def _report(errors: list[str], warnings: list[str], summary: str) -> int:
    """Imprime avisos y errores y devuelve el código de salida: 1 si hay algún error."""
    for warning in warnings:
        print(f"WARNING - {warning}")
    if errors:
        print("ERRORES DE VERIFICACIÓN EN QUOD:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(f"check_repo.py OK: {summary} en regla ({len(warnings)} avisos).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
