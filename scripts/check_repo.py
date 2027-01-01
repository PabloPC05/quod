#!/usr/bin/env python3
"""Comprobaciones estructurales deterministas de Quod (CI Layer 0).

Incluye las comprobaciones mecánicas de AGENTS.md §3: texto literal del BOE, ausencia de redacción
con efectos 2027, fronteras de los umbrales de los contratos y aviso de las condiciones `not`. Los
ERROR bloquean; los WARNING solo informan. Engancha además:

- `generate_symbol_index.py --check`: `docs/SYMBOLS_INDEX.md` está al día.
- `build_coverage.py --check`: la cobertura normativa está al día y sin módulos sin asociar.
- `module_contracts.registry_problems`: los cierres de `docs/AUDIT_REGISTRY.json` están bien
  formados y ninguno deja una duda bloqueante ni una comprobación en rojo.

**Contratos** (`contracts/*.json`). Ni un módulo ni un fichero de tests puede ser de dos tickets,
salvo que uno enmiende al otro (`amends`) sobre el mismo `target_file`. Cada `target_file` vive bajo
`src/<área>/2026/` y sus tests bajo `src/<área>/tests/`.

**Marcadores de test** (ADR 007 §17). Todo `src/**/tests/test_*.catala_en.md` lleva algún `#[test]`
dentro de un bloque ```` ```catala ```` y ninguna variante (`##[test]`, `#[Test]`, `# [test]`):
`clerk test` informaría de cero fallos sobre cero casos. Un esqueleto «Pendiente.» no se toca.

**Cierre de los módulos autonómicos y forales.** Todo ticket de la capa territorial cuyo
`target_file` ya lleva código Catala efectivo tiene en el registro el cierre del Coder y el del
Oracle, y al menos un `#[test]` de código en su `oracle_test_file`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_coverage  # noqa: E402
import check_boundaries  # noqa: E402
import check_legal_text  # noqa: E402
import check_of_precedence  # noqa: E402
import check_zero_only_inputs  # noqa: E402
import generate_symbol_index  # noqa: E402
import module_contracts  # noqa: E402

# Raíz de herramientas: el checkout que aporta este código. Los datos se leen siempre de la `root`
# que recibe cada comprobación (por defecto, esta misma), nunca de aquí (`run`).
ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"
# Ejercicio de los módulos de los contratos: `src/<área>/2026/`.
CONTRACT_TAX_YEAR = "2026"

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

WAVE2_ROLES = {"coder": "Coder", "oracle": "Oracle"}
WAVE2_CLOSURE_HINT = (
    "la capa territorial exige cierre del Coder, cierre del Oracle y un `#[test]` real en el oracle_test_file"
)

def check_required_files(root: Path, errors: list[str]) -> None:
    required = [
        "AGENTS.md",
        "CLAUDE.md",
        "clerk.toml",
        "docs/GLOSSARY.md",
        "docs/PLAN.md",
        "docs/COVERAGE.md",
        "docs/NORMATIVE_COVERAGE_MAP.json",
        "docs/NORMATIVE_COVERAGE.json",
        "docs/SYMBOLS_INDEX.md",
        "docs/AUDIT_REGISTRY.json",
        "sources/MANIFEST.json",
        "docs/CATALA_1X_SPEC.md",
    ]
    for rel in required:
        if not (root / rel).exists():
            errors.append(f"Falta archivo obligatorio: {rel}")

    claude_md = root / "CLAUDE.md"
    if claude_md.exists() and not claude_md.is_symlink():
        errors.append("CLAUDE.md debe ser un enlace simbólico a AGENTS.md")

    manifest = root / "sources/MANIFEST.json"
    if manifest.exists():
        try:
            json.loads(manifest.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"sources/MANIFEST.json no es JSON válido: {exc}")


def check_sources_manifest(root: Path, errors: list[str]) -> None:
    """Toda norma de sources/ debe estar fijada a un commit y a una huella, y existir en disco."""
    manifest = root / "sources/MANIFEST.json"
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
            if not original or not (root / original).is_file():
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
        elif not (root / local).is_file():
            errors.append(f"{label}: falta el fichero fijado {local}")


def check_catala_modules_and_duplicates(root: Path, errors: list[str]) -> None:
    clerk_data = tomllib.loads((root / "clerk.toml").read_text(encoding="utf-8"))
    registered_modules: set[str] = set()
    test_dirs: list[Path] = []

    for target in clerk_data.get("target", []):
        registered_modules.update(target.get("modules", []))
        for tdir in target.get("tests", []):
            test_dirs.append((root / tdir).resolve())

    declarations: dict[tuple[str, str], Path] = {}
    catala_files = sorted((root / "src").rglob("*.catala_en.md"))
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
                errors.append(f"Módulo sin cabecera `> Module ...`: {path.relative_to(root)}")
            else:
                mod_name = mod_match.group(1)
                if mod_name not in registered_modules:
                    errors.append(
                        f"Módulo huérfano `{mod_name}` ({path.relative_to(root)}): no está registrado en clerk.toml"
                    )

        for kind, name in DECL_RE.findall(text):
            key = (kind, name)
            if key in declarations:
                prev = declarations[key].relative_to(root)
                curr = path.relative_to(root)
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
    contract: str
    target_file: str
    amends: str


def amendment_allowed(current: Declaration, previous: Declaration) -> bool:
    """La repetición de módulo o fichero es la de un ticket que enmienda a otro (`amends`).

    Los dos tickets son partes de la misma enmienda —el enmendado o uno que lo enmienda— y declaran
    el mismo `target_file`: el módulo enmendado, no uno nuevo.
    """
    if not (current.amends or previous.amends):
        return False
    if (current.amends or current.ticket_id) != (previous.amends or previous.ticket_id):
        return False
    return bool(current.target_file) and current.target_file == previous.target_file


def ticket_shape_problems(ticket: dict, wave: str) -> list[str]:
    """Un ticket son de 1 a 3 artículos y sus clases de entrada son exigibles.

    Los de la Oleada 1 son anteriores a la regla y la adoptan al tocarlos.
    """
    if wave == "1":
        return []
    problems: list[str] = []
    articles = ticket.get("articles")
    if not isinstance(articles, list) or not 1 <= len(articles) <= 3:
        problems.append("'articles' debe listar de 1 a 3 artículos")
    if ticket.get("edge_classes_strict") is not True:
        problems.append("'edge_classes_strict' debe ser true")
    return problems


def check_contract_files(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Forma de los contratos y colisiones de ticket, módulo, test y `target_file`."""
    paths = module_contracts.contract_paths(root)
    if not paths:
        errors.append(
            f"Falta {module_contracts.CONTRACTS_GLOB}: sin contratos no hay módulos que verificar"
        )
        return

    seen_ids: dict[str, str] = {}
    seen: dict[str, Declaration] = {}
    excused: list[str] = []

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
            tid = str(ticket.get("id") or "?")
            if tid in seen_ids:
                errors.append(f"{rel}: el ticket {tid} ya está en {seen_ids[tid]}")
                continue
            seen_ids[tid] = rel
            errors.extend(f"{rel} ({tid}): {problem}" for problem in ticket_file_problems(ticket))
            wave = str(ticket.get("wave") or data.get("wave") or "")
            errors.extend(f"{rel} ({tid}): {problem}" for problem in ticket_shape_problems(ticket, wave))
            targets = declared_target_files(ticket)
            declaration = Declaration(
                ticket_id=tid,
                contract=rel,
                target_file=targets[0] if targets else "",
                amends=str(ticket.get("amends") or ""),
            )
            coder = ticket.get("test_file")
            if isinstance(coder, str) and coder and coder == ticket.get("oracle_test_file"):
                errors.append(
                    f"Colisión de fichero en {rel} ({tid}): el test del Coder y el del Oracle "
                    f"no pueden ser el mismo ({coder})"
                )
            tests = declared_test_files(ticket)
            names = [("fichero", name) for name in dict.fromkeys(targets + tests)]
            if isinstance(ticket.get("module_name"), str) and ticket["module_name"]:
                names.append(("módulo", ticket["module_name"]))
            for kind, name in names:
                previous = seen.setdefault(f"{kind} {name}", declaration)
                if previous is declaration:
                    continue
                if amendment_allowed(declaration, previous):
                    excused.append(f"{kind} {name} ({previous.ticket_id} / {tid})")
                    continue
                errors.append(
                    f"Colisión de {kind} en {rel} ({tid}): {name} ya es de "
                    f"{previous.ticket_id} ({previous.contract})"
                )
            missing = [name for name in tests if not (root / name).is_file()]
            if missing:
                warnings.append(
                    f"{rel} ({tid}): declara los ficheros de tests {', '.join(missing)}, que aún "
                    "no existen"
                )

    if excused:
        warnings.append(
            f"{len(excused)} repeticiones de módulo y ficheros amparadas por una enmienda "
            f"(`amends`): {', '.join(excused)}"
        )


def ticket_file_problems(ticket: dict) -> list[str]:
    """`target_file` bajo `src/<área>/2026/` y los tests del ticket bajo `src/<área>/tests/`.

    El área de los tests es la del módulo: un test de `src/lis/tests/` no prueba un módulo de
    `src/ccaa/`, y `clerk.toml` solo recoge los tests del directorio de su target.
    """
    target = str(ticket.get("target_file") or "").strip()
    if not target or target.startswith("src/core/"):
        return []
    parts = Path(target).parts
    if len(parts) < 4 or parts[0] != "src" or parts[2] != CONTRACT_TAX_YEAR:
        return [
            f"`target_file` '{target}' no vive bajo src/<área>/{CONTRACT_TAX_YEAR}/: el módulo de "
            "un ticket se declara en el directorio de su área y de su ejercicio"
        ]
    tests_dir = module_contracts.tests_dir_for(target)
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
DOUBT_SEVERITIES = ("alta", "media", "baja")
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
    for identifier, question in questions.items():
        if question.get("severity") not in DOUBT_SEVERITIES or not isinstance(
            question.get("needs_adr"), bool
        ):
            errors.append(
                f"open_doubts ({identifier}): 'severity' debe ser {', '.join(DOUBT_SEVERITIES)} y "
                "'needs_adr' un booleano: con otro valor la duda no bloquearía nada"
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


def check_contract_states(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Estados de contrato, dudas abiertas y su efecto sobre `docs/COVERAGE.md` (ADR 038 §16)."""
    statuses = coverage_statuses(root)
    for path in module_contracts.contract_paths(root):
        rel = path.relative_to(root).as_posix()
        try:
            contract = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue  # lo informa `check_contract_files`
        if not isinstance(contract, dict):
            continue
        state_errors, state_warnings = contract_state_problems(contract)
        errors.extend(f"{rel}: {problem}" for problem in state_errors)
        warnings.extend(f"{rel}: {warning}" for warning in state_warnings)
        errors.extend(f"{rel}: {problem}" for problem in coverage_blocker_problems(contract, statuses))
        errors.extend(f"{rel}: {problem}" for problem in coverage_row_problems(contract, statuses))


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


def is_wave2_ticket(contract: dict, ticket: dict) -> bool:
    """El ticket es de la Oleada 2: manda su `wave`; si no lo declara, el del fichero."""
    wave = ticket.get("wave")
    if wave is None:
        wave = contract.get("wave")
    return wave is not None and str(wave).strip() == "2"


def check_wave2_closures(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Todo módulo territorial implementado tiene cierre de Coder y Oracle y un `#[test]`.

    Un ticket está implementado cuando su `target_file` lleva un bloque ```` ```catala ```` con
    código efectivo; la sola `catala-metadata` no cuenta.
    """
    try:
        registry = module_contracts.load_registry(root)
    except (json.JSONDecodeError, ValueError):
        registry = {}  # lo informa `check_audit_registry`
    registry_rel = module_contracts.REGISTRY_REL.as_posix()

    for path in module_contracts.contract_paths(root):
        rel = path.relative_to(root).as_posix()
        try:
            contract = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue  # lo informa `check_contract_files`
        if not isinstance(contract, dict) or not isinstance(contract.get("tickets"), list):
            continue

        for ticket in contract["tickets"]:
            if not isinstance(ticket, dict) or not is_wave2_ticket(contract, ticket):
                continue
            ticket_id = str(ticket.get("id") or "").strip()
            implemented = implemented_target_files(root, ticket) if ticket_id else []
            if not implemented:
                continue

            where = f"{rel} ({ticket_id})"
            target = ", ".join(implemented)
            for role, label in WAVE2_ROLES.items():
                if not registry.get(ticket_id, {}).get(role):
                    errors.append(
                        f"{where}: {target} ya está implementado y falta el cierre del {label} "
                        f"en {registry_rel}; {WAVE2_CLOSURE_HINT}."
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
    """Tickets que `docs/COVERAGE.md` da por `auditado` sin cierre del Blind Auditor registrado."""
    registry = module_contracts.load_registry(root)
    return sorted(
        ticket_id
        for ticket_id, state in coverage_statuses(root).items()
        if state == "auditado" and "auditor" not in registry.get(ticket_id, {})
    )


# Filas `auditado` anteriores al registro de cierres del Blind Auditor. Cualquier otra es un error.
LEGACY_AUDITED = frozenset(
    """
    W1-01 W1-02 W1-03 W1-04 W1-05 W1-06 W1-07 W1-08 W1-09 W1-10 W1-12 W1-13 W1-14 W1-15
    W1-16 W1-17 W1-18 W1-19 W1-20
    """.split()
)


def check_audit_registry(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Registro de cierres en regla y ningún `auditado` nuevo sin su Blind Auditor."""
    problems = module_contracts.registry_problems(root)
    if problems:
        errors.extend(problems)
        return
    missing = audited_without_auditor(root)
    errors.extend(
        f"docs/COVERAGE.md: {ticket_id} figura `auditado` sin cierre del Blind Auditor en "
        f"{module_contracts.REGISTRY_REL.as_posix()}: sin él solo vale `contrastado`"
        for ticket_id in missing
        if ticket_id not in LEGACY_AUDITED
    )
    legacy = [ticket_id for ticket_id in missing if ticket_id in LEGACY_AUDITED]
    if legacy:
        warnings.append(
            f"docs/COVERAGE.md: {len(legacy)} ticket(s) `auditado` anteriores al registro, sin "
            f"cierre del Blind Auditor ({', '.join(legacy)})"
        )


def check_legal_and_boundaries(
    root: Path, errors: list[str], warnings: list[str], *, literal_text: bool = True
) -> None:
    """Comprobaciones mecánicas del plan (§3.E.6): texto legal, redacción 2027 y fronteras."""
    legal_errors, legal_warnings = check_legal_text.run(root, literal_text=literal_text)
    errors.extend(legal_errors)
    warnings.extend(legal_warnings)

    boundary_errors, boundary_warnings = check_boundaries.run(root)
    errors.extend(boundary_errors)
    warnings.extend(boundary_warnings)


def check_call_grouping(root: Path, errors: list[str]) -> None:
    """Toda llamada `of` con varios argumentos seguida de un operador lleva paréntesis explícitos."""
    for path in sorted((root / "src").rglob("*.catala_en.md")):
        for finding in check_of_precedence.check_file(path):
            errors.append(
                f"{path.relative_to(root)}:{finding.line}: agrupación ambigua en una llamada `of`; "
                f"añade paréntesis según la ley: {finding.expression}"
            )


def check_zero_only(root: Path, warnings: list[str]) -> None:
    """Aviso no bloqueante: entradas que ningún test ejercita con un valor distinto de cero."""
    findings = check_zero_only_inputs.run(root)
    if findings:
        warnings.append(
            f"{len(findings)} entrada(s) que los tests solo fijan a cero "
            "(lista: python3 scripts/check_zero_only_inputs.py)"
        )


def check_symbol_index(root: Path, errors: list[str]) -> None:
    """`docs/SYMBOLS_INDEX.md` está al día: lo regenera `generate_symbol_index.py --check`."""
    errors.extend(generate_symbol_index.run(root, check=True))


def check_normative_coverage(root: Path, errors: list[str]) -> None:
    """Cobertura normativa (`legalize-es` → Catala) al día y sin módulos sin asociar (`build_coverage.py --check`)."""
    _report, coverage_errors = build_coverage.run(root, check=True, write=False)
    errors.extend(coverage_errors)


def run(
    root: Path,
    *,
    skip_legal_text: bool = False,
    skip_symbol_index: bool = False,
    skip_coverage: bool = False,
    skip_reports: bool = False,
    skip_wave2_closures: bool = False,
) -> tuple[list[str], list[str]]:
    """(errores, avisos) de todas las comprobaciones sobre el árbol de datos `root`.

    `root` es la raíz de **datos** (manifiestos, módulos, contratos, `clerk.toml`, índices y
    registro), que puede no ser el checkout que aporta este código (`ROOT`). Ninguna comprobación
    lee `ROOT` ni escribe en el árbol.
    """
    errors: list[str] = []
    warnings: list[str] = []
    check_required_files(root, errors)
    check_sources_manifest(root, errors)
    check_catala_modules_and_duplicates(root, errors)
    check_test_markers(root, errors)
    check_contract_files(root, errors, warnings)
    check_contract_states(root, errors, warnings)
    if not skip_wave2_closures:
        check_wave2_closures(root, errors, warnings)
    if not skip_symbol_index:
        check_symbol_index(root, errors)
    if not skip_coverage:
        check_normative_coverage(root, errors)
    if not skip_reports:
        check_audit_registry(root, errors, warnings)
    check_legal_and_boundaries(root, errors, warnings, literal_text=not skip_legal_text)
    check_call_grouping(root, errors)
    check_zero_only(root, warnings)
    return errors, warnings


def main(argv: list[str] | None = None, *, root: Path | None = None) -> int:
    parser = argparse.ArgumentParser(description="Comprobaciones deterministas de Quod.")
    parser.add_argument(
        "--skip-legal-text",
        action="store_true",
        help="omite la comparación párrafo a párrafo contra sources/ (es la comprobación lenta)",
    )
    parser.add_argument(
        "--skip-symbol-index",
        action="store_true",
        help="omite la comprobación de docs/SYMBOLS_INDEX.md",
    )
    parser.add_argument(
        "--skip-coverage",
        action="store_true",
        help="omite la comprobación de cobertura normativa (build_coverage.py --check)",
    )
    parser.add_argument(
        "--skip-reports",
        action="store_true",
        help="omite la validación del registro de cierres docs/AUDIT_REGISTRY.json",
    )
    parser.add_argument(
        "--skip-wave2-closures",
        action="store_true",
        help="omite la puerta de cierres de los módulos territoriales (Coder, Oracle y `#[test]`)",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="raíz del árbol de datos que se comprueba (por defecto, este checkout)",
    )
    args = parser.parse_args(argv)

    errors, warnings = run(
        args.root if args.root is not None else (root if root is not None else ROOT),
        skip_legal_text=args.skip_legal_text,
        skip_symbol_index=args.skip_symbol_index,
        skip_coverage=args.skip_coverage,
        skip_reports=args.skip_reports,
        skip_wave2_closures=args.skip_wave2_closures,
    )

    for warning in warnings:
        print(f"WARNING - {warning}")
    if errors:
        print("ERRORES DE VERIFICACIÓN EN QUOD:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    closures = (
        ""
        if args.skip_wave2_closures
        else "cierres territoriales (Coder, Oracle y `#[test]`), "
    )
    print(
        "check_repo.py OK: estructura, módulos y declaraciones sin duplicados ni huérfanos; "
        "marcadores de test; "
        f"contratos, {closures}índice de símbolos, cobertura normativa y "
        f"registro de cierres en regla; texto legal y fronteras en regla ({len(warnings)} avisos)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
