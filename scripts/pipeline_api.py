#!/usr/bin/env python3
"""Fachada de `quod` para `quod-pipeline`: contrato 1.0 (`docs/CONTRACTS.md` de ese repositorio).

`quod-pipeline` no importa ni una línea de Python de `quod`: habla con este único ejecutable por CLI,
y cada invocación deja **un sobre JSON** en el fichero que indica `--out` (temporal + `os.replace`,
nunca a medias). `stdout` y `stderr` son libres y no forman parte del contrato: mientras corre un
comando, todo lo que los scripts envueltos imprimen en `stdout` se desvía a `stderr`.

    python3 <tools_root>/scripts/pipeline_api.py <comando> [args] --out <tmp_unico.json>

Dos raíces, que no se mezclan nunca (`P4`):

- **raíz de herramientas** (`TOOLS_ROOT`): el checkout que aporta este fichero, los scripts que
  envuelve y `scripts/clerk_slot.sh`. `version` devuelve su SHA como `quod_api_sha`.
- **raíz de datos** (`Path.cwd()`): el árbol sobre el que se leen y validan **todos** los datos
  (manifiestos, módulos, backlogs, `clerk.toml`, índices y cierres). Su SHA es `quod_sha`. Ningún
  comando escribe en la raíz de herramientas.

Sobre (`contracts/quod-pipeline-1.0.schema.json`): `contract`, `command`, `subject`, `ok`,
`verdict`, `data` (siempre un objeto), `problems[]` (`code`, `message`, `path`, `line`, `blame`),
`quod_sha` y `duration_s`. `verdict` casa uno a uno con el código de salida:

| Código | `verdict` | Cuándo |
| :-- | :--- | :--- |
| 0 | `pass` | correcto / puerta verde |
| 1 | `fail` | veredicto negativo atribuible al sujeto (`blame`) |
| 2 | `usage` | argumentos, ticket o fragmento desconocido, contrato incompatible (y sin `--out`) |
| 3 | `infra` | herramienta ausente, `nix`/`clerk`/`git` caído, error inesperado, `--out` no escribible |
| 4 | `not_ready` | no congelado, `needs_adr`, contrato bloqueado, norma sin fijar |

Comandos (§2.4):
`version`, `backlog list|fragments|merge-union`, `launch-check`, `prompt`, `verify-scope`,
`gate cross-check|boundaries|contracts|typecheck|repo|reports|closure|fuzz`, `judge`, `integrate`,
`wire`, `symbols` y `coverage [--check]`. Este último regenera el informe y la barra de progreso
en la raíz de datos. Con `--check` comprueba ambos sin escribir.

Los comandos que compilan (`gate typecheck`, `gate cross-check`, `gate fuzz`) toman y sueltan su
propia plaza de `clerk_slot.sh` en cada llamada a `clerk` (`P8`: sin envoltura exterior ni
variable de reentrada); `gate fuzz` suelta la plaza antes de `pytest`. Dentro del devShell
(`IN_NIX_SHELL`) no se anida `nix develop`.
"""

from __future__ import annotations

import argparse
import contextlib
import fnmatch
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import traceback
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (hermano del script, no un paquete)
import build_coverage  # noqa: E402
import check_boundaries  # noqa: E402
import check_contracts  # noqa: E402
import check_repo  # noqa: E402
import collect_reports  # noqa: E402
import cross_check_wave2  # noqa: E402
import generate_symbol_index  # noqa: E402
import integrate_wave2  # noqa: E402
import orchestrate_wave2  # noqa: E402
import pipeline_domain  # noqa: E402
import wire_wave2  # noqa: E402

CONTRACT = "1.0"
TOOLS_ROOT = Path(__file__).resolve().parents[1]
CLERK_SLOT = TOOLS_ROOT / "scripts" / "clerk_slot.sh"
ENV_FILES = ("flake.nix", "flake.lock")
NULL_SHA = "0000000"

EXIT_CODES = {"pass": 0, "fail": 1, "usage": 2, "infra": 3, "not_ready": 4}
BLAMES = ("coder", "oracle", "planner", "auditor", "shared", "target", "infra")
ROLES = tuple(orchestrate_wave2.ROLES)
TICKET_ROLES = ("coder", "oracle", "auditor")
SELECT_FIELDS = ("wave", "tax", "territory", "ticket", "fragment", "coverage")

# Puertas: nombre canónico, alcance y si necesitan el devShell (Catala).
GATES = (
    {"name": "boundaries", "scope": "global", "needs_nix": False},
    {"name": "contracts", "scope": "global", "needs_nix": False},
    {"name": "typecheck", "scope": "global", "needs_nix": True},
    {"name": "repo", "scope": "global", "needs_nix": False},
    {"name": "reports", "scope": "global", "needs_nix": False},
    {"name": "closure", "scope": "ticket", "needs_nix": False},
    {"name": "cross-check", "scope": "ticket", "needs_nix": True},
    {"name": "fuzz", "scope": "ticket", "needs_nix": True},
)
CAPABILITIES = (
    "version",
    "backlog.list",
    "backlog.fragments",
    "backlog.merge-union",
    "launch-check",
    "launch-check.fragment",
    "prompt",
    "verify-scope",
    "judge",
    "gate.boundaries",
    "gate.contracts",
    "gate.typecheck",
    "gate.repo",
    "gate.reports",
    "gate.closure",
    "gate.cross-check",
    "gate.fuzz",
    "integrate",
    "integrate.sync-coverage",
    "wire",
    "wire.register-existing",
    "wire.rebuild-coverage",
    "symbols",
    "coverage",
)

COVERAGE_PATH = Path("docs") / "COVERAGE.md"
SYMBOLS_PATH = Path("docs") / "SYMBOLS_INDEX.md"
CLERK_TOML = Path("clerk.toml")
FUZZ_DIR = Path("_target") / "wave_state_fuzz"
BACKLOG_MERGE_GLOB = "docs/WAVE*_BACKLOG.json"
# Prioridad de la evidencia de un cierre (la del `merge_worker`): `needs_adr` antes que severidad
# alta y las dos antes que una comprobación en rojo o un cierre ilegible (`verify`).
EVIDENCE_ORDER = ("needs_adr", "severity", "verify")

PATH_LINE_RE = re.compile(
    r"(?P<path>(?:src|docs|sources|tests|scripts)/[^\s:`'\"(),]+?)(?::(?P<line>\d+)(?:[.,-][\d.,-]*)?)?(?=[\s:`'\"(),]|$)"
)


# --------------------------------------------------------------------------------------------
# Sobre, errores y raíces
# --------------------------------------------------------------------------------------------


class ApiError(Exception):
    """Salida temprana de un comando con su veredicto (`usage`, `infra`, `not_ready`, `fail`)."""

    def __init__(self, verdict: str, code: str, message: str, *, blame: str | None = None,
                 data: dict | None = None, path: str | None = None, line: int | None = None):
        super().__init__(message)
        self.verdict = verdict
        self.problem = make_problem(code, message, path=path, line=line, blame=blame)
        self.data = data or {}


class UsageError(ApiError):
    def __init__(self, code: str, message: str):
        super().__init__("usage", code, message)


@dataclass
class Outcome:
    """Lo que devuelve cada comando antes de envolverlo en el sobre."""

    verdict: str = "pass"
    data: dict = field(default_factory=dict)
    problems: list[dict] = field(default_factory=list)


@dataclass
class Subject:
    ticket: str | None = None
    fragment: str | None = None
    role: str | None = None
    gate: str | None = None

    def as_dict(self) -> dict:
        return {"ticket": self.ticket, "fragment": self.fragment, "role": self.role, "gate": self.gate}


def make_problem(code: str, message: str, *, path: str | None = None, line: int | None = None,
                 blame: str | None = None) -> dict:
    code = re.sub(r"[^a-z0-9_.-]", "_", code.lower()) or "problem"
    if blame is not None and blame not in BLAMES:
        blame = None
    if line is not None and line < 1:
        line = None
    return {"code": code, "message": str(message), "path": path, "line": line, "blame": blame}


def data_root() -> Path:
    """La raíz de datos es siempre el directorio de trabajo (`P4`)."""
    return Path.cwd().resolve()


def git_head(root: Path) -> str | None:
    """SHA de `HEAD` en `root`, o `None` si no es un repositorio con commits."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True, check=False
        )
    except OSError:
        return None
    sha = result.stdout.strip()
    return sha if result.returncode == 0 and re.fullmatch(r"[0-9a-f]{7,40}", sha) else None


def env_hash(root: Path = TOOLS_ROOT) -> str:
    """`sha256(flake.nix + flake.lock)` de la raíz de herramientas (`m4`)."""
    digest = hashlib.sha256()
    for name in ENV_FILES:
        path = root / name
        digest.update(path.read_bytes() if path.is_file() else b"")
    return digest.hexdigest()


def contract_problem(requested: str | None) -> str | None:
    """Motivo de incompatibilidad con el contrato que pide el pipeline (`QUOD_PIPELINE_CONTRACT`).

    Se acepta el mismo `MAJOR` con un `MINOR` menor o igual que el nuestro.
    """
    if not requested:
        return None
    match = re.fullmatch(r"(\d+)\.(\d+)", requested.strip())
    if not match:
        return f"QUOD_PIPELINE_CONTRACT='{requested}' no tiene la forma MAJOR.MINOR"
    ours = tuple(int(part) for part in CONTRACT.split("."))
    theirs = (int(match.group(1)), int(match.group(2)))
    if theirs[0] != ours[0] or theirs[1] > ours[1]:
        return f"el pipeline pide el contrato {requested} y esta fachada implementa {CONTRACT}"
    return None


def write_envelope(out: Path, envelope: dict) -> None:
    """Escritura atómica: temporal en el mismo directorio + `os.replace` (`B1`)."""
    out = Path(out)
    handle, temporary = tempfile.mkstemp(prefix=f".{out.name}.", suffix=".tmp", dir=out.parent)
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            json.dump(envelope, stream, ensure_ascii=False, indent=2, sort_keys=True)
            stream.write("\n")
        os.replace(temporary, out)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(temporary)
        raise


def envelope_of(command: str, subject: Subject, outcome: Outcome, root: Path, started: float) -> dict:
    verdict = outcome.verdict if outcome.verdict in EXIT_CODES else "infra"
    return {
        "contract": CONTRACT,
        "command": command,
        "subject": subject.as_dict(),
        "ok": verdict == "pass",
        "verdict": verdict,
        "data": outcome.data if isinstance(outcome.data, dict) else {"value": outcome.data},
        "problems": outcome.problems,
        "quod_sha": git_head(root) or NULL_SHA,
        "duration_s": round(max(time.monotonic() - started, 0.0), 3),
    }


# --------------------------------------------------------------------------------------------
# Atribución por ruta (puertas globales: `blame` directo, nunca pasa por `judge`)
# --------------------------------------------------------------------------------------------


class BlameIndex:
    """Fichero → rol responsable, leído de los backlogs del árbol de datos."""

    def __init__(self, root: Path):
        self.owners: dict[str, str] = {}
        try:
            backlogs = orchestrate_wave2.load_wave2(root)
        except (OSError, json.JSONDecodeError):
            backlogs = []
        for backlog in backlogs:
            if backlog.get("path") and backlog["path"] != orchestrate_wave2.AGGREGATED_BACKLOG.as_posix():
                self.owners.setdefault(str(backlog["path"]), "planner")
            for ticket in backlog.get("tickets") or []:
                ticket_id = str(ticket.get("id") or "")
                for key, role in (("target_file", "coder"), ("test_file", "coder"),
                                  ("oracle_test_file", "oracle")):
                    value = ticket.get(key)
                    if isinstance(value, str) and value:
                        self.owners.setdefault(value, role)
                if ticket_id:
                    for role in ROLES:
                        self.owners.setdefault(orchestrate_wave2.report_path(ticket_id, role), role)

    def problem(self, code: str, text: str, *, default_blame: str | None = None) -> dict:
        """Problema con la primera ruta reconocible del texto, su línea y su responsable."""
        found_path: str | None = None
        found_line: int | None = None
        blame = default_blame
        for match in PATH_LINE_RE.finditer(text):
            path = match.group("path").rstrip(".")
            if found_path is None:
                found_path = path
                found_line = int(match.group("line")) if match.group("line") else None
            owner = self.owners.get(path)
            if owner is not None:
                found_path = path
                found_line = int(match.group("line")) if match.group("line") else None
                blame = owner
                break
        return make_problem(code, text, path=found_path, line=found_line, blame=blame)


# --------------------------------------------------------------------------------------------
# Tickets y fragmentos
# --------------------------------------------------------------------------------------------


def resolve_ticket(root: Path, ticket_id: str) -> tuple[dict, dict]:
    """(ticket, backlog cargado) del ticket, o `usage` si no existe en ningún backlog."""
    found = orchestrate_wave2.find_ticket(root, ticket_id)
    if found is None:
        raise UsageError("ticket.unknown", f"ticket desconocido: {ticket_id}")
    return found


def domain_ticket(root: Path, ticket_id: str) -> pipeline_domain.Ticket:
    raw, backlog = resolve_ticket(root, ticket_id)
    ticket = pipeline_domain.build_ticket(raw, backlog)
    fragment_path = root / str(backlog.get("path") or "")
    with contextlib.suppress(OSError, json.JSONDecodeError):
        if fragment_path.is_file() and backlog.get("path") != orchestrate_wave2.AGGREGATED_BACKLOG.as_posix():
            data = json.loads(fragment_path.read_text(encoding="utf-8"))
            ticket.is_closing = ticket.id == str((data.get("closing_interface") or {}).get("ticket") or "")
    return ticket


def fragment_backlog(root: Path, slug: str) -> dict | None:
    """El fragmento cargado (`orchestrate_wave2.wrap_backlog`) cuyo nombre es `slug`."""
    path = backlog_fragments.find_fragment(root, slug)
    if path is None:
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    return orchestrate_wave2.wrap_backlog(data, path.relative_to(root).as_posix())


def ticket_territory(raw: dict, backlog: dict) -> str:
    """Territorio del ticket: la `ccaa` del fragmento, la de su módulo o `estatal`."""
    if str(backlog.get("wave") or "") == "2" and backlog.get("ccaa"):
        return str(backlog["ccaa"])
    parts = Path(str(raw.get("target_file") or "")).parts
    if len(parts) >= 4 and parts[:3] == ("src", "ccaa", "2026"):
        return parts[3]
    return "estatal"


def fragment_tax(backlog: dict) -> str:
    tax = backlog.get("tax")
    if isinstance(tax, str) and tax.strip():
        return tax.strip().lower()
    return "irpf" if str(backlog.get("wave") or "") == "2" else "desconocido"


def coverage_states(root: Path) -> dict[str, str]:
    path = root / COVERAGE_PATH
    if not path.is_file():
        return {}
    return dict(integrate_wave2.coverage_rows(path.read_text(encoding="utf-8")))


def not_ready_reasons(raw: dict, backlog: dict, role: str = "coder") -> list[str]:
    """Lo que impide lanzar `role` sobre el ticket (vacío si es lanzable)."""
    if role == "planner":
        return []
    reasons = orchestrate_wave2.require_frozen(raw, backlog, role=role)
    reasons += orchestrate_wave2.require_launchable(raw, backlog, role=role)
    if role in ("coder", "oracle") and pipeline_domain.ticket_needs_adr(raw):
        reasons.append(f"[{role}] el ticket declara `needs_adr`: espera a que el ADR se ratifique")
    return reasons


def ticket_payload(root: Path, ticket: pipeline_domain.Ticket, coverage: dict[str, str]) -> dict:
    """`Ticket` de §2.5, con exactamente sus claves."""
    raw, backlog = ticket.raw, ticket.backlog
    reasons = not_ready_reasons(raw, backlog)
    frozen = not orchestrate_wave2.freeze_problems(raw, backlog)
    return {
        "id": ticket.id,
        "fragment": pipeline_domain.backlog_slug(backlog),
        "wave": str(backlog.get("wave") or ""),
        "tax": fragment_tax(backlog),
        "territory": ticket_territory(raw, backlog),
        "articles": list(ticket.articles),
        "depends_on": list(ticket.depends_on),
        "roles": list(TICKET_ROLES),
        "files_owned": {
            role: orchestrate_wave2.allowed_files(raw, backlog, role) for role in TICKET_ROLES
        },
        "frozen": frozen,
        "launchable": not reasons,
        "not_ready_reasons": reasons,
        "coverage_state": coverage.get(ticket.id),
        "effort_hint": pipeline_domain.thinking_for(ticket, 1, "adaptive"),
        "closing": ticket.is_closing,
    }


def parse_selectors(expressions: Sequence[str]) -> dict[str, list[str]]:
    """`campo:valor` → {campo: [valores]}: OR dentro de un campo, AND entre campos; admite glob."""
    selectors: dict[str, list[str]] = {}
    for expression in expressions:
        for item in [part for part in expression.split(",") if part.strip()] or [expression]:
            name, sep, value = item.partition(":")
            name, value = name.strip(), value.strip()
            if not sep or not value or name not in SELECT_FIELDS:
                raise UsageError(
                    "select.invalid",
                    f"selector '{item}' no válido: usa campo:valor con campo en {', '.join(SELECT_FIELDS)}",
                )
            selectors.setdefault(name, []).append(value)
    return selectors


def selected(ticket: dict, selectors: dict[str, list[str]]) -> bool:
    fields = {
        "wave": ticket["wave"],
        "tax": ticket["tax"],
        "territory": ticket["territory"],
        "ticket": ticket["id"],
        "fragment": ticket["fragment"],
        "coverage": ticket["coverage_state"] or "none",
    }
    return all(
        any(fnmatch.fnmatchcase(str(fields[name]).lower(), value.lower()) for value in values)
        for name, values in selectors.items()
    )


def fragment_frozen(backlog: dict) -> tuple[bool, list[str]]:
    """Congelado = tiene tickets y todos pasan `freeze_problems` (que comprueba la huella)."""
    tickets = backlog.get("tickets") or []
    if not tickets:
        return False, ["el fragmento no declara tickets"]
    problems: list[str] = []
    for raw in tickets:
        problems.extend(f"{raw.get('id', '?')}: {p}" for p in orchestrate_wave2.freeze_problems(raw, backlog))
    declared = (backlog.get("freeze") or {}).get("catala_metadata_sha256")
    text = (backlog.get("freeze") or {}).get("catala_metadata")
    if isinstance(text, str) and text.strip() and declared and str(declared) != orchestrate_wave2.digest(text):
        problems.append("planner_freeze.catala_metadata_sha256 no casa con su texto congelado")
    return not problems, problems


# --------------------------------------------------------------------------------------------
# Comandos: versión y backlog
# --------------------------------------------------------------------------------------------


def cmd_version(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    return Outcome(data={
        "contract": CONTRACT,
        "quod_api_sha": git_head(TOOLS_ROOT) or NULL_SHA,
        "env_hash": env_hash(TOOLS_ROOT),
        "capabilities": list(CAPABILITIES),
        "gates": [dict(gate) for gate in GATES],
        "roles": list(ROLES),
        "tools_root": str(TOOLS_ROOT),
        "data_root": str(root),
    })


def cmd_backlog_list(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    selectors = parse_selectors(args.select or [])
    if not backlog_fragments.fragment_paths(root):
        # Sin fragmentos no hay tickets que lanzar: es una lista vacía, no un fallo.
        return Outcome("pass", {"tickets": []})
    discovery = pipeline_domain.discover(root)
    coverage = coverage_states(root)
    warnings: list[str] = []
    try:
        ordered = pipeline_domain.resolve_order(discovery)
    except ValueError as error:
        # El orden es una ayuda: el DAG lo resuelve el pipeline con `depends_on`. Un ciclo se avisa
        # sin tumbar el listado (los tickets afectados no se pueden lanzar hasta que se corrija).
        ordered = sorted(discovery.tickets.values(), key=lambda ticket: ticket.id)
        warnings.append(str(error))
    tickets = [ticket_payload(root, ticket, coverage) for ticket in ordered]
    tickets = [ticket for ticket in tickets if selected(ticket, selectors)]
    problems = [make_problem("backlog.invalid", problem, blame="planner") for problem in discovery.problems]
    data: dict[str, Any] = {"tickets": tickets}
    if warnings:
        data["warnings"] = warnings
    return Outcome("fail" if problems else "pass", data, problems)


def cmd_backlog_fragments(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    fragments: list[dict] = []
    problems: list[dict] = []
    seen: set[str] = set()
    for path in backlog_fragments.fragment_paths(root):
        rel = path.relative_to(root).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            problems.append(make_problem("backlog.invalid", f"{rel}: JSON no válido ({error})", path=rel, blame="planner"))
            continue
        if not isinstance(data, dict):
            problems.append(make_problem("backlog.invalid", f"{rel}: no es un objeto JSON", path=rel, blame="planner"))
            continue
        backlog = orchestrate_wave2.wrap_backlog(data, rel)
        slug = pipeline_domain.backlog_slug(backlog)
        seen.add(slug)
        frozen, _reasons = fragment_frozen(backlog)
        territories = {ticket_territory(raw, backlog) for raw in backlog["tickets"]}
        fragments.append({
            "fragment": slug,
            "path": rel,
            "wave": str(backlog.get("wave") or ""),
            "tax": fragment_tax(backlog),
            "territory": territories.pop() if len(territories) == 1 else "estatal",
            "frozen": frozen,
            "frozen_sha256": (backlog.get("freeze") or {}).get("catala_metadata_sha256"),
            "needs_planner": not frozen,
        })
    # Territorios de la Oleada 2 con norma fijada y sin fragmento todavía: les falta su Planner.
    manifest = orchestrate_wave2.load_manifest(root)
    pinned = {norm.get("ccaa") for norm in manifest.values() if norm.get("ccaa")}
    for slug in orchestrate_wave2.WAVE2_TERRITORIES:
        if slug in seen or slug not in pinned:
            continue
        fragments.append({
            "fragment": slug,
            "path": None,
            "wave": "2",
            "tax": "irpf",
            "territory": slug,
            "frozen": False,
            "frozen_sha256": None,
            "needs_planner": True,
        })
    return Outcome("fail" if problems else "pass", {"fragments": fragments}, problems)


class MergeConflictError(RuntimeError):
    """Unión 3-way imposible: ediciones incompatibles sobre el mismo `id` o borrado ambiguo."""


def _index_tickets(doc: Any, label: str) -> dict[str, dict]:
    if not isinstance(doc, dict):
        raise MergeConflictError(f"{label}: el backlog no es un objeto JSON")
    tickets = doc.get("tickets")
    if not isinstance(tickets, list):
        raise MergeConflictError(f"{label}: el backlog no tiene una lista `tickets`")
    index: dict[str, dict] = {}
    for item in tickets:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"].strip():
            raise MergeConflictError(f"{label}: hay un ticket sin `id` válido")
        ticket_id = item["id"].strip()
        if ticket_id in index:
            raise MergeConflictError(f"{label}: ticket duplicado {ticket_id}")
        index[ticket_id] = item
    return index


def merge_backlog_3way(base: dict | None, ours: dict | None, theirs: dict | None) -> dict:
    """Unión 3-way de un `docs/WAVE*_BACKLOG.json` por `id` (`B-E`).

    Misma política que `quod_pipeline.workspace.merge_backlog_3way`: metadatos y tickets se unen
    si solo una rama cambió algo respecto a la base (o las dos hicieron el mismo cambio); un cambio
    divergente sobre el mismo `id`, un borrado frente a una modificación o un `id` duplicado
    abortan. El orden de los tickets es el de `ours`, seguido de las altas de `theirs`.
    """
    if ours is None and theirs is None:
        raise MergeConflictError("faltan las dos ramas del backlog")
    if ours is None or theirs is None:
        present, label = (theirs, "theirs") if ours is None else (ours, "ours")
        _index_tickets(present, label)
        if base is not None and present != base:
            raise MergeConflictError(f"borrado en una rama frente a modificación en {label}")
        return dict(present)
    base_map = _index_tickets(base, "base") if base is not None else {}
    ours_map = _index_tickets(ours, "ours")
    theirs_map = _index_tickets(theirs, "theirs")
    base_obj = base if base is not None else {}
    merged: dict = {}
    for key in list(dict.fromkeys([*ours, *theirs, *base_obj])):
        if key == "tickets":
            continue
        b_val, o_val, t_val = base_obj.get(key), ours.get(key), theirs.get(key)
        if o_val == t_val:
            if key in ours or key in theirs:
                merged[key] = o_val
        elif key in base_obj and o_val == b_val:
            if key in theirs:
                merged[key] = t_val
        elif key in base_obj and t_val == b_val:
            if key in ours:
                merged[key] = o_val
        else:
            raise MergeConflictError(f"metadato incompatible en '{key}'")
    tickets: list[dict] = []
    order = list(dict.fromkeys([*ours_map, *theirs_map, *base_map]))
    for ticket_id in order:
        b_t, o_t, t_t = base_map.get(ticket_id), ours_map.get(ticket_id), theirs_map.get(ticket_id)
        if o_t == t_t:
            chosen = o_t
        elif o_t == b_t:
            chosen = t_t
        elif t_t == b_t:
            chosen = o_t
        else:
            raise MergeConflictError(f"conflicto incompatible o borrado ambiguo en el ticket '{ticket_id}'")
        if chosen is not None:
            tickets.append(chosen)
    merged["tickets"] = tickets
    return merged


def git(root: Path, *args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=False)
    except OSError as error:
        raise ApiError("infra", "git.unavailable", f"no se puede ejecutar git: {error}") from error


def _stage_json(root: Path, stage: int, rel: str) -> dict | None:
    shown = git(root, "show", f":{stage}:{rel}")
    if shown.returncode != 0:
        return None
    try:
        return json.loads(shown.stdout)
    except json.JSONDecodeError as error:
        raise MergeConflictError(f"{rel} (etapa {stage}) no es JSON válido: {error}") from error


def _indent_of(text: str) -> int:
    match = re.search(r"^\{\s*\n( +)\"", text)
    return len(match.group(1)) if match else 2


def cmd_backlog_merge_union(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    listed = git(root, "ls-files", "-u", "-z")
    if listed.returncode != 0:
        raise ApiError("infra", "git.ls_files", f"git ls-files -u falló: {listed.stderr.strip()}")
    unmerged: set[str] = set()
    for entry in listed.stdout.split("\0"):
        if "\t" in entry:
            unmerged.add(entry.split("\t", 1)[1])
    backlogs = sorted(rel for rel in unmerged if fnmatch.fnmatchcase(rel, BACKLOG_MERGE_GLOB))
    others = sorted(unmerged - set(backlogs))
    planned: list[tuple[str, dict, int]] = []
    try:
        for rel in backlogs:
            ours_text = git(root, "show", f":2:{rel}")
            merged = merge_backlog_3way(_stage_json(root, 1, rel), _stage_json(root, 2, rel), _stage_json(root, 3, rel))
            planned.append((rel, merged, _indent_of(ours_text.stdout if ours_text.returncode == 0 else "")))
    except MergeConflictError as error:
        return Outcome("fail", {"files": [], "tickets": 0, "duplicates": [], "other_conflicts": others},
                       [make_problem("backlog.merge_conflict", str(error), blame="shared")])
    total = 0
    for rel, merged, indent in planned:
        (root / rel).write_text(json.dumps(merged, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")
        added = git(root, "add", "--", rel)
        if added.returncode != 0:
            raise ApiError("infra", "git.add", f"git add {rel} falló: {added.stderr.strip()}")
        total += len(merged.get("tickets") or [])
    return Outcome("pass", {"files": backlogs, "tickets": total, "duplicates": [], "other_conflicts": others})


# --------------------------------------------------------------------------------------------
# Comandos: lanzamiento, prompts y alcance
# --------------------------------------------------------------------------------------------


def planner_target(root: Path, slug: str) -> tuple[dict | None, list[str]]:
    """(fragmento si existe, motivos `not_ready`) para lanzar un Planner sobre `slug`."""
    backlog = fragment_backlog(root, slug)
    if backlog is None and slug not in orchestrate_wave2.WAVE2_TERRITORIES:
        raise UsageError(
            "fragment.unknown",
            f"fragmento desconocido: '{slug}' no es un territorio de la Oleada 2 ni un fragmento existente",
        )
    reasons: list[str] = []
    if slug in orchestrate_wave2.WAVE2_TERRITORIES and orchestrate_wave2.norm_for_ccaa(root, slug) is None:
        reasons.append(f"[planner] no hay norma fijada para '{slug}' en sources/MANIFEST.json")
    return backlog, reasons


def cmd_launch_check(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    role = args.role
    if args.fragment:
        if role != "planner":
            raise UsageError("launch_check.role", "--fragment solo admite --role planner")
        if args.ticket:
            raise UsageError("launch_check.args", "indica un ticket o --fragment, no los dos")
        _backlog, reasons = planner_target(root, args.fragment)
    else:
        if not args.ticket:
            raise UsageError("launch_check.args", "falta el ticket (o --fragment F --role planner)")
        raw, backlog = resolve_ticket(root, args.ticket)
        reasons = not_ready_reasons(raw, backlog, role)
    problems = [make_problem("launch.not_ready", reason, blame="planner") for reason in reasons]
    return Outcome("not_ready" if reasons else "pass", {"launchable": not reasons, "reasons": reasons}, problems)


def _read_feedback(path: str | None) -> str:
    if not path:
        return ""
    try:
        return Path(path).read_text(encoding="utf-8")
    except OSError as error:
        raise UsageError("prompt.feedback", f"no se puede leer --feedback {path}: {error}") from error


def _with_feedback(text: str, feedback: str, attempt: int) -> str:
    if not feedback.strip():
        return text
    return (
        f"{text.rstrip()}\n\n## Corrección pedida (intento {attempt})\n\n"
        "El intento anterior no pasó las puertas. Corrige exactamente esto, con las mismas reglas:\n\n"
        f"{feedback.strip()}\n"
    )


def cmd_prompt(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    role, target, attempt = args.role, args.target, args.attempt
    if attempt < 1:
        raise UsageError("prompt.attempt", "--attempt empieza en 1")
    feedback = _read_feedback(args.feedback)
    if role == "planner":
        subject.fragment, subject.ticket = target, None
        backlog, reasons = planner_target(root, target)
        if target not in orchestrate_wave2.WAVE2_TERRITORIES:
            raise UsageError(
                "prompt.no_planner_template",
                f"no hay plantilla de Planner para el fragmento estatal '{target}' (solo territorios de la Oleada 2)",
            )
        if reasons:
            return Outcome("not_ready", {}, [make_problem("prompt.not_ready", r, blame="planner") for r in reasons])
        text = orchestrate_wave2.build_planner_prompt(root, target)
        report = orchestrate_wave2.planner_report_path(target)
        owned = [backlog["path"] if backlog else backlog_fragments.fragment_rel(root, target)]
        return Outcome(data={
            "text": _with_feedback(text, feedback, attempt),
            "effort_hint": "high",
            "report_path": report,
            "files_owned": owned,
        })
    raw, backlog = resolve_ticket(root, target)
    reasons = not_ready_reasons(raw, backlog, role)
    if reasons:
        return Outcome("not_ready", {}, [make_problem("prompt.not_ready", r, blame="planner") for r in reasons])
    ticket = domain_ticket(root, target)
    if role == "coder":
        text = orchestrate_wave2.build_coder_prompt(root, raw, backlog)
    elif role == "oracle":
        if feedback:
            problems = pipeline_domain.oracle_isolation_problems(feedback, ticket)
            if problems:
                return Outcome("fail", {}, [make_problem("prompt.oracle_isolation", p, blame="shared") for p in problems])
        text = orchestrate_wave2.build_oracle_prompt(root, raw, backlog)
    else:
        try:
            diff = orchestrate_wave2.ticket_diff(root, raw, args.base)
        except ValueError as error:
            raise UsageError("prompt.base", str(error)) from error
        if diff["mode"] == "empty":
            return Outcome("not_ready", {}, [make_problem(
                "prompt.nothing_to_audit",
                f"nada que auditar: ningún fichero del ticket cambia contra '{args.base}'",
                blame="target",
            )])
        text = orchestrate_wave2.build_auditor_prompt(root, raw, backlog, base=args.base)
    effort = "high" if role == "auditor" else pipeline_domain.thinking_for(ticket, attempt, "adaptive")
    return Outcome(data={
        "text": _with_feedback(text, feedback, attempt),
        "effort_hint": effort,
        "report_path": orchestrate_wave2.report_path(target, role),
        "files_owned": orchestrate_wave2.allowed_files(raw, backlog, role),
    })


def _verify_base(root: Path, base: str) -> None:
    if git(root, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}").returncode != 0:
        raise UsageError("git.unknown_ref", f"la base '{base}' no es un commit de este repositorio")


def cmd_verify_scope(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    role, target = args.role, args.target
    _verify_base(root, args.base)
    if role == "planner" and (
        target in orchestrate_wave2.WAVE2_TERRITORIES or backlog_fragments.find_fragment(root, target) is not None
    ):
        subject.fragment, subject.ticket = target, None
        allowed = [backlog_fragments.fragment_rel(root, target)]
    else:
        raw, backlog = resolve_ticket(root, target)
        allowed = orchestrate_wave2.allowed_files(raw, backlog, role)
        if not allowed:
            raise UsageError("verify_scope.no_files", f"el backlog no declara los ficheros del rol '{role}'")
    try:
        changed = orchestrate_wave2.changed_files(root, args.base)
    except subprocess.CalledProcessError as error:
        raise ApiError("infra", "git.diff", f"git falló al listar los cambios: {error}") from error
    outside = orchestrate_wave2.forbidden_changes(changed, allowed)
    problems = [
        make_problem("scope.outside", f"el rol '{role}' tocó un fichero fuera de su contrato: {path}",
                     path=path, blame=role)
        for path in outside
    ]
    return Outcome("fail" if outside else "pass", {"changed": changed, "outside": outside, "allowed": allowed}, problems)


# --------------------------------------------------------------------------------------------
# Comandos: cruce ciego y veredicto
# --------------------------------------------------------------------------------------------


def cmd_cross_check(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    resolve_ticket(root, args.ticket)
    for ref in (args.base, args.coder_ref, args.oracle_ref):
        _verify_base(root, ref)
    backends = [b.strip() for b in (args.backends or ",".join(cross_check_wave2.BACKENDS)).split(",") if b.strip()]
    unknown = [b for b in backends if b not in cross_check_wave2.BACKENDS]
    if unknown:
        raise UsageError("cross_check.backend", f"backend desconocido: {', '.join(unknown)}")
    try:
        report = cross_check_wave2.cross_check(
            root, args.ticket, args.coder_ref, args.oracle_ref, base=args.base, backends=backends, prune=False
        )
    except LookupError as error:
        raise UsageError("ticket.unknown", str(error)) from error
    report["ok"] = bool(report["ok"] and report["worktree"]["removed"])
    if report["ok"]:
        return Outcome("pass", report)
    problems: list[dict] = []
    infra = not report["worktree"]["created"] or not report["worktree"]["removed"]
    for problem in report.get("problems") or []:
        text = str(problem)
        if "la fusión de la rama" in text:
            problems.append(make_problem("cross_check.merge_conflict", text, blame="shared"))
        elif any(marker in text for marker in ("mktemp", "git worktree", "worktree remove")):
            problems.append(make_problem("cross_check.worktree", text, blame="infra"))
        else:
            problems.append(make_problem("cross_check.problem", text))
    typecheck = report.get("typecheck") or {}
    if typecheck.get("exit_code") == 127:
        infra = True
        problems.append(make_problem("cross_check.clerk_missing", "clerk o nix no están disponibles", blame="infra"))
    elif typecheck.get("status") == "fail":
        problems.append(make_problem("cross_check.typecheck", "; ".join(typecheck.get("errors") or typecheck.get("tail") or [])))
    for problem in report.get("contract_problems") or []:
        problems.append(make_problem("cross_check.oracle_contract", str(problem), blame="oracle"))
    for problem in (report.get("boundaries") or {}).get("problems") or []:
        problems.append(make_problem("cross_check.boundaries", str(problem)))
    for role, per_backend in (report.get("files") or {}).items():
        for backend, data in per_backend.items():
            if data.get("status") != "ok":
                problems.append(make_problem(
                    "cross_check.tests",
                    f"{role} · {backend}: {data.get('failed', 0)} fallidos de {data.get('total', 0)}",
                ))
    if not problems:
        problems.append(make_problem("cross_check.red", "cruce en rojo"))
    return Outcome("infra" if infra else "fail", report, problems)


def _load_cross_report(path: str) -> dict:
    try:
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise UsageError("judge.report", f"no se puede leer el informe {path}: {error}") from error
    if isinstance(payload, dict) and "contract" in payload and isinstance(payload.get("data"), dict):
        if payload.get("command") not in ("gate", "gate cross-check"):
            raise UsageError("judge.report", "judge solo admite el sobre de `gate cross-check`")
        payload = payload["data"]
    if not isinstance(payload, dict) or "files" not in payload:
        raise UsageError("judge.report", "el informe no tiene la forma de `gate cross-check`")
    return payload


def cmd_judge(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    ticket = domain_ticket(root, args.ticket)
    report = _load_cross_report(args.report)
    if str(report.get("ticket") or args.ticket) != args.ticket:
        raise UsageError("judge.ticket", f"el informe es de {report.get('ticket')} y no de {args.ticket}")
    verdict = pipeline_domain.judge(ticket, report)
    feedback: dict[str, str] = {}
    problems: list[dict] = []
    if verdict.coder or verdict.shared:
        feedback["coder"] = pipeline_domain.coder_feedback(ticket, verdict)
    if verdict.oracle:
        forbid = list(args.forbid or [])
        message = pipeline_domain.oracle_feedback(ticket, verdict, extra_forbidden=forbid)
        try:
            pipeline_domain.assert_oracle_isolation(message, ticket, extra_forbidden=forbid)
            feedback["oracle"] = message
        except pipeline_domain.IsolationError as error:
            problems.append(make_problem("judge.oracle_isolation", str(error), blame="shared"))
    data = {
        "ok": verdict.ok,
        "coder": verdict.coder,
        "oracle": verdict.oracle,
        "shared": verdict.shared,
        "infra": verdict.infra,
        "summary": verdict.summary,
        "feedback": feedback,
    }
    if verdict.infra:
        return Outcome("infra", data, [make_problem("judge.infra", "; ".join(verdict.shared), blame="infra")])
    for role in ("coder", "oracle", "shared"):
        problems.extend(make_problem(f"judge.{role}", line, blame=role) for line in getattr(verdict, role))
    return Outcome("pass" if verdict.ok and not problems else "fail", data, problems)


# --------------------------------------------------------------------------------------------
# Comandos: puertas globales
# --------------------------------------------------------------------------------------------


def _global_gate(root: Path, code: str, errors: Sequence[str], warnings: Sequence[str], **extra: Any) -> Outcome:
    index = BlameIndex(root)
    problems = [index.problem(code, error) for error in errors]
    data = {"errors": len(errors), "warnings": list(warnings), **extra}
    return Outcome("fail" if problems else "pass", data, problems)


def cmd_gate_boundaries(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    errors, warnings = check_boundaries.run(root)
    return _global_gate(root, "boundaries.error", errors, warnings)


def cmd_gate_contracts(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    report = check_contracts.run(root)
    index = BlameIndex(root)
    problems = []
    for error in report.errors:
        text = f"{error.get('ticket')}: {error.get('message')}"
        location = str(error.get("location") or "")
        problem = index.problem("contracts.error", f"{location} {text}".strip())
        problem["message"] = f"{text} ({location})" if location else text
        problems.append(problem)
    data = {
        "errors": len(report.errors),
        "warnings": [f"{w.get('ticket')}: {w.get('message')}" for w in report.warnings],
        "mismatches": len(report.mismatches),
        "pending": len(report.pending),
        "stats": dict(report.stats),
    }
    return Outcome("fail" if problems else "pass", data, problems)


def run_command(argv: Sequence[str], cwd: Path, env: dict | None = None) -> cross_check_wave2.CommandResult:
    """Ejecuta sin `LD_LIBRARY_PATH` (el devShell lo exige); un binario ausente es código 127."""
    environment = dict(os.environ if env is None else env)
    environment["LD_LIBRARY_PATH"] = ""
    try:
        completed = subprocess.run(list(argv), cwd=cwd, text=True, capture_output=True, env=environment, check=False)
    except FileNotFoundError as error:
        return cross_check_wave2.CommandResult(127, "", str(error))
    return cross_check_wave2.CommandResult(completed.returncode, completed.stdout, completed.stderr)


def clerk_command(*args: str) -> list[str]:
    """`clerk …` en su plaza de `clerk_slot.sh` (de la raíz de herramientas), sin anidar `nix`."""
    prefix = [] if cross_check_wave2.in_nix_shell() else [
        "nix", "develop", str(TOOLS_ROOT), "--no-write-lock-file", "--command"
    ]
    return [*prefix, str(CLERK_SLOT), "clerk", *args]


def cmd_gate_typecheck(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    result = run_command(clerk_command("typecheck"), root)
    status = cross_check_wave2.typecheck_status(result)
    if result.returncode == 0:
        return Outcome("pass", status)
    if result.returncode in (126, 127):
        return Outcome("infra", status, [make_problem("typecheck.unavailable", result.output.strip() or "clerk no disponible", blame="infra")])
    index = BlameIndex(root)
    lines = status.get("errors") or status.get("tail") or ["clerk typecheck en rojo"]
    return Outcome("fail", status, [index.problem("typecheck.error", line.lstrip("- ")) for line in lines])


def cmd_gate_repo(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    errors, warnings = check_repo.run(
        root,
        skip_legal_text=args.skip_legal_text,
        skip_symbol_index=args.skip_symbol_index,
        skip_coverage=args.skip_coverage,
        skip_reports=args.skip_reports,
        skip_wave2_closures=args.skip_wave2_closures,
    )
    return _global_gate(root, "repo.error", errors, warnings)


def cmd_gate_reports(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    errors, warnings, collection = collect_reports.collect(root, strict=True)
    return _global_gate(root, "reports.error", errors, warnings, reports=len(collection.reports))


# --------------------------------------------------------------------------------------------
# Comandos: cierre y fuzzing de un ticket
# --------------------------------------------------------------------------------------------


def _closure_text(root: Path, rel: str, ref: str | None) -> str | None:
    if ref is None:
        path = root / rel
        return path.read_text(encoding="utf-8") if path.is_file() else None
    shown = git(root, "show", f"{ref}:{rel}")
    return shown.stdout if shown.returncode == 0 else None


def closure_blockers(report: object) -> list[tuple[str, str]]:
    """(tipo, motivo) de lo que impide aceptar un cierre, en el orden en que lo escribió."""
    if not isinstance(report, dict):
        return [("verify", "el cierre no es un objeto JSON")]
    blockers: list[tuple[str, str]] = []
    for doubt in report.get("open_doubts") or []:
        if isinstance(doubt, dict) and (doubt.get("needs_adr") or doubt.get("severity") == "alta"):
            kind = "needs_adr" if doubt.get("needs_adr") else "severity"
            label = "`needs_adr`" if kind == "needs_adr" else "severidad alta"
            blockers.append((kind, f"duda con {label} en el art. {doubt.get('article') or '—'}: {doubt.get('summary') or ''}".strip()))
    for check in report.get("checks_run") or []:
        if isinstance(check, dict) and str(check.get("status") or "") == "fail":
            blockers.append(("verify", f"comprobación en `fail`: {check.get('command') or ''}".strip()))
    return blockers


def cmd_gate_closure(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    resolve_ticket(root, args.ticket)
    ref = args.ref
    if ref is not None:
        _verify_base(root, ref)
    found: dict[str, list[tuple[str, str]]] = {}
    closures: dict[str, str] = {}
    problems: list[dict] = []
    reasons: list[str] = []
    for role in TICKET_ROLES:
        rel = orchestrate_wave2.report_path(args.ticket, role)
        text = _closure_text(root, rel, ref)
        if text is None:
            closures[role] = "absent"
            continue
        try:
            report = json.loads(text)
        except json.JSONDecodeError as error:
            report = None
            blockers = [("verify", f"`{rel}` no es JSON válido: {error.msg}")]
        else:
            blockers = closure_blockers(report)
            if isinstance(report, dict):
                for key, expected in (("ticket_id", args.ticket), ("role", role)):
                    declared = str(report.get(key) or "").strip()
                    if declared and declared != expected:
                        blockers.append(("verify", f"`{rel}` declara {key} '{declared}' en vez de '{expected}'"))
        closures[role] = "blocked" if blockers else "ok"
        for kind, message in blockers:
            found.setdefault(kind, []).append(message)
            reasons.append(message)
            problems.append(make_problem(f"closure.{kind}", message, path=rel, blame=role))
    evidence = next((kind for kind in EVIDENCE_ORDER if kind in found), "none")
    adr: list[str] = []
    fixable: list[str] = []
    if closures.get("auditor") not in (None, "absent"):
        if ref is None:
            adr, fixable = pipeline_domain.audit_findings(root, args.ticket)
        else:
            with tempfile.TemporaryDirectory() as scratch:
                rel = orchestrate_wave2.report_path(args.ticket, "auditor")
                target = Path(scratch) / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(_closure_text(root, rel, ref) or "", encoding="utf-8")
                adr, fixable = pipeline_domain.audit_findings(Path(scratch), args.ticket)
    data = {
        "reasons": reasons,
        "evidence_kind": evidence,
        "adr": bool(found.get("needs_adr")) or bool(adr),
        "fixable": fixable,
        "fix_feedback": (pipeline_domain.AUDIT_FIX_HEADER + "\n".join(fixable) + "\n") if fixable and not adr else "",
        "closures": closures,
        "ref": ref,
    }
    if evidence == "none":
        return Outcome("pass", data, [])
    return Outcome("not_ready" if evidence == "needs_adr" else "fail", data, problems)


def fuzz_generate(root: Path, slug: str, module: str, out: Path) -> cross_check_wave2.CommandResult:
    return run_command(
        [sys.executable, str(TOOLS_ROOT / "scripts" / "generate_ccaa_fuzzing.py"), "--root", str(root),
         "--ccaa", slug, "--module", module, "--out", str(out)],
        root,
    )


def fuzz_build(root: Path) -> cross_check_wave2.CommandResult:
    """`clerk build` dentro de su plaza: la plaza se suelta al terminar, antes de `pytest` (`P8`)."""
    return run_command(clerk_command("build"), root)


def fuzz_pytest(root: Path, out: Path) -> cross_check_wave2.CommandResult:
    """`pytest -n auto` fuera de la plaza de compilación (`QUOD_FUZZ_PROFILE=fast`)."""
    env = dict(os.environ)
    env["QUOD_FUZZ_PROFILE"] = "fast"
    env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(root / "tests" / "fuzzing"), env.get("PYTHONPATH", "")]))
    return run_command([sys.executable, "-m", "pytest", str(out), "-q", "-n", "auto"], root, env)


def _tail(result: cross_check_wave2.CommandResult, lines: int = 3) -> str:
    useful = [line for line in result.output.splitlines() if line.strip()] or ["sin salida"]
    return " | ".join(useful[-lines:])[-400:]


def cmd_gate_fuzz(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    raw, backlog = resolve_ticket(root, args.ticket)
    slug = pipeline_domain.backlog_slug(backlog) if backlog.get("path") != orchestrate_wave2.AGGREGATED_BACKLOG.as_posix() else str(backlog.get("ccaa") or "")
    slug = str(raw.get("ccaa") or slug or ticket_territory(raw, backlog))
    module = str(raw.get("module_name") or "")
    if not module:
        raise UsageError("fuzz.no_module", f"{args.ticket} no declara `module_name`")
    rel = FUZZ_DIR / f"test_{args.ticket.replace('-', '_').lower()}.py"
    out = root / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    data = {"artifact_paths": [rel.as_posix()], "observed_sha": git_head(root) or NULL_SHA}
    steps: tuple[tuple[str, Callable[[], cross_check_wave2.CommandResult]], ...] = (
        ("generate", lambda: fuzz_generate(root, slug, module, out)),
        ("build", lambda: fuzz_build(root)),
        ("pytest", lambda: fuzz_pytest(root, out)),
    )
    for name, step in steps:
        result = step()
        if result.returncode == 0:
            continue
        missing = result.returncode in (126, 127) or "No module named pytest" in result.output or (
            name == "pytest" and "No module named xdist" in result.output
        )
        if missing:
            return Outcome("infra", data, [make_problem(f"fuzz.{name}_unavailable", _tail(result), blame="infra")])
        return Outcome("fail", data, [make_problem(f"fuzz.{name}", f"fuzz diferencial en rojo en `{name}` (código {result.returncode}): {_tail(result)}")])
    return Outcome("pass", data)


# --------------------------------------------------------------------------------------------
# Comandos: escrituras de dominio (integración, cableado, índice)
# --------------------------------------------------------------------------------------------


def snapshot(root: Path, rels: Sequence[str | Path]) -> dict[str, str | None]:
    state: dict[str, str | None] = {}
    for rel in rels:
        path = root / rel
        key = Path(rel).as_posix()
        state[key] = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    return state


def changed_between(before: dict[str, str | None], after: dict[str, str | None]) -> list[str]:
    return sorted(rel for rel in after if before.get(rel) != after[rel])


def cmd_integrate(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    watched = [orchestrate_wave2.AGGREGATED_BACKLOG, COVERAGE_PATH]
    before = snapshot(root, watched)
    if args.sync_coverage:
        if args.tickets or args.audited:
            raise UsageError("integrate.args", "--sync-coverage no va con tickets ni con --audited")
        _code, report = integrate_wave2.sync_coverage(root, write=True)
        problems = [make_problem("integrate.unsupported", f"{ticket}: fila `auditado` sin auditor ni Coder + Oracle válidos (revisión humana)", blame="target")
                    for ticket in report.unsupported]
        data = {"changed_files": changed_between(before, snapshot(root, watched)),
                "recalculated": list(report.unaudited), "unsupported": list(report.unsupported)}
        return Outcome("fail" if problems else "pass", data, problems)
    if not args.tickets:
        raise UsageError("integrate.args", "indica los tickets o --sync-coverage")
    for ticket_id in args.tickets:
        resolve_ticket(root, ticket_id)
    if args.audited:
        code, report = integrate_wave2.integrate_audited(root, list(args.tickets))
        extra = {"audited": list(report.audited), "already": list(report.already), "no_op": list(report.no_op)}
    else:
        code, report = integrate_wave2.integrate(root, list(args.tickets))
        extra = {"registered": list(report.registered), "replaced": list(report.replaced),
                 "coverage": list(report.coverage), "already": list(report.already), "no_op": list(report.no_op)}
    index = BlameIndex(root)
    problems = [index.problem("integrate.problem", problem) for problem in report.problems]
    data = {"changed_files": changed_between(before, snapshot(root, watched)), **extra}
    return Outcome("pass" if code == 0 and not problems else "fail", data, problems)


def coverage_mentions(coverage_text: str, ticket_id: str) -> bool:
    """El ticket ya tiene fila en `docs/COVERAGE.md`: la suya (`| W2-GA-01 | …`) o citado en una
    fila de la matriz normativa (`| … (W1-11) | …`), que es la forma de la Oleada 1."""
    escaped = re.escape(ticket_id)
    if re.search(rf"^\|\s*{escaped}\s*\|", coverage_text, re.MULTILINE):
        return True
    return bool(re.search(rf"^\|.*\(\s*{escaped}\s*\)", coverage_text, re.MULTILINE))


def rebuilt_state(root: Path, raw: dict, backlog_wave: str, aggregated: set[str]) -> str:
    """Estado de una fila reconstruida, deducido de los cierres (nunca `validado_aeat`).

    `contrastado`: módulo con código efectivo y cierres de Coder y Oracle válidos (en la Oleada 2,
    además, registrado en la fusión del Integrador). `auditado`: además, el cierre del auditor
    aprobado. Si no, `pendiente`.
    """
    ticket_id = str(raw.get("id"))
    if integrate_wave2.readiness_problems(root, raw):
        return wire_wave2.PENDING_STATE
    if backlog_wave == "2" and ticket_id not in aggregated:
        return wire_wave2.PENDING_STATE
    if integrate_wave2.auditor_approval_problem(root, ticket_id) is None:
        return integrate_wave2.AUDITED_STATE
    return integrate_wave2.REGISTERED_STATE


def rebuild_coverage(root: Path, slug: str) -> tuple[list[str], list[str]]:
    """(filas añadidas `id:estado`, tickets sin módulo que no llevan fila) de un fragmento (`B-E`).

    Solo añade las filas que faltan, en una sección propia del fragmento y con el estado que
    sostienen sus cierres; nunca toca una fila existente. Un ticket sin `module_name` o cuyo
    `target_file` no vive bajo `src/` (la forma de `B0-01`, una instantánea de `sources/`) no es un
    módulo y no lleva fila; un ticket citado entre paréntesis en la matriz normativa (la forma de
    `W1-11`) ya la tiene.
    """
    fragment = wire_wave2.load_fragment(root, slug)
    wave = wire_wave2.fragment_wave_of(fragment, wire_wave2.fragment_path(root, slug))
    path = root / COVERAGE_PATH
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    aggregated = pipeline_domain.aggregated_ticket_ids(root)
    rows: list[str] = []
    added: list[str] = []
    skipped: list[str] = []
    for raw in wire_wave2.tickets_of(fragment):
        ticket_id = str(raw.get("id") or "")
        target = str(raw.get("target_file") or "")
        if not ticket_id:
            continue
        if not raw.get("module_name") or not target.startswith("src/"):
            skipped.append(ticket_id)
            continue
        if coverage_mentions(text, ticket_id):
            continue
        state = rebuilt_state(root, raw, wave, aggregated)
        rows.append(f"| {ticket_id} | `{raw.get('module_name')}` | `{target}` | `{state}` |")
        added.append(f"{ticket_id}:{state}")
    if rows:
        body = text if text.endswith("\n") or not text else text + "\n"
        section = [
            "",
            wire_wave2.coverage_heading(slug, wave) + " (filas reconstruidas)",
            "",
            "| Ticket | Módulo Catala | Archivo | Estado |",
            "| :--- | :--- | :--- | :--- |",
            *rows,
        ]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body + "\n".join(section) + "\n", encoding="utf-8", newline="\n")
    return added, skipped


def cmd_wire(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    slug = args.fragment
    if backlog_fragments.find_fragment(root, slug) is None:
        raise UsageError("fragment.unknown", f"no hay fragmento para '{slug}'")
    fragment = wire_wave2.load_fragment(root, slug)
    tickets = wire_wave2.tickets_of(fragment)
    watched: list[str] = [CLERK_TOML.as_posix(), COVERAGE_PATH.as_posix(), SYMBOLS_PATH.as_posix()]
    for raw in tickets:
        with contextlib.suppress(Exception):
            watched.append(wire_wave2.ticket_target(raw, slug, fragment))
        with contextlib.suppress(Exception):
            watched.extend(wire_wave2.ticket_tests(raw, fragment))
    before = snapshot(root, watched)
    actions: list[str] = []
    problems: list[str] = []
    data: dict[str, Any] = {}
    if args.rebuild_coverage:
        added, skipped = rebuild_coverage(root, slug)
        data["rebuilt_rows"] = added
        data["skipped_without_module"] = skipped
    if args.register_existing:
        more, errors = wire_wave2.register_existing(root, slug)
        actions += more
        problems += errors
    elif not args.rebuild_coverage:
        more, errors = wire_wave2.wire(root, slug)
        actions += more
        problems += errors
    targets = [str(raw.get("target_file")) for raw in tickets if raw.get("target_file")]
    unregistered = wire_wave2.unregistered_modules(root, targets)
    data.update({
        "changed_files": changed_between(before, snapshot(root, watched)),
        "unregistered": unregistered,
        "actions": actions,
    })
    index = BlameIndex(root)
    reported = [index.problem("wire.problem", problem, default_blame="planner") for problem in problems]
    return Outcome("fail" if reported else "pass", data, reported)


def cmd_coverage(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    watched = [build_coverage.REPORT_REL, build_coverage.COVERAGE_MD_REL]
    before = snapshot(root, watched)
    report, errors = build_coverage.run(root, check=args.check, write=not args.check)
    data = {
        "summary": report.get("summary", {}),
        "changed_files": changed_between(before, snapshot(root, watched)),
    }
    index = BlameIndex(root)
    return Outcome("fail" if errors else "pass", data, [index.problem("coverage.error", e) for e in errors])


def cmd_symbols(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    before = snapshot(root, [SYMBOLS_PATH])
    errors = generate_symbol_index.run(root)
    data = {"changed_files": changed_between(before, snapshot(root, [SYMBOLS_PATH]))}
    index = BlameIndex(root)
    return Outcome("fail" if errors else "pass", data, [index.problem("symbols.error", e) for e in errors])


# --------------------------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------------------------


class Parser(argparse.ArgumentParser):
    """`argparse` que no sale del proceso: un error de argumentos es `usage` con su sobre."""

    def error(self, message: str) -> None:  # type: ignore[override]
        raise UsageError("usage.arguments", message)

    def exit(self, status: int = 0, message: str | None = None) -> None:  # type: ignore[override]
        if message:
            sys.stderr.write(message)
        raise SystemExit(status)


def build_parser() -> Parser:
    parser = Parser(prog="pipeline_api.py", description="Fachada de quod para quod-pipeline (contrato 1.0).")
    sub = parser.add_subparsers(dest="command", required=True, parser_class=Parser)

    sub.add_parser("version", help="contrato, SHA de herramientas, env_hash, capacidades y puertas").set_defaults(
        func=cmd_version, name="version")

    backlog = sub.add_parser("backlog", help="tickets, fragmentos y unión 3-way de las fusiones")
    backlog_sub = backlog.add_subparsers(dest="backlog_command", required=True, parser_class=Parser)
    p = backlog_sub.add_parser("list")
    p.add_argument("--select", action="append", default=[], metavar="CAMPO:VALOR")
    p.set_defaults(func=cmd_backlog_list, name="backlog list")
    backlog_sub.add_parser("fragments").set_defaults(func=cmd_backlog_fragments, name="backlog fragments")
    backlog_sub.add_parser("merge-union").set_defaults(func=cmd_backlog_merge_union, name="backlog merge-union")

    p = sub.add_parser("launch-check")
    p.add_argument("ticket", nargs="?")
    p.add_argument("--fragment")
    p.add_argument("--role", required=True, choices=ROLES)
    p.set_defaults(func=cmd_launch_check, name="launch-check")

    p = sub.add_parser("prompt")
    p.add_argument("role", choices=ROLES)
    p.add_argument("target")
    p.add_argument("--base", default="main")
    p.add_argument("--feedback")
    p.add_argument("--attempt", type=int, default=1)
    p.set_defaults(func=cmd_prompt, name="prompt")

    p = sub.add_parser("verify-scope")
    p.add_argument("target")
    p.add_argument("--role", required=True, choices=ROLES)
    p.add_argument("--base", required=True)
    p.set_defaults(func=cmd_verify_scope, name="verify-scope")

    p = sub.add_parser("judge")
    p.add_argument("ticket")
    p.add_argument("--report", required=True)
    p.add_argument("--forbid", action="append", default=[])
    p.set_defaults(func=cmd_judge, name="judge")

    gate = sub.add_parser("gate")
    gate_sub = gate.add_subparsers(dest="gate", required=True, parser_class=Parser)
    p = gate_sub.add_parser("cross-check")
    p.add_argument("ticket")
    p.add_argument("--coder-ref", required=True)
    p.add_argument("--oracle-ref", required=True)
    p.add_argument("--base", required=True)
    p.add_argument("--backends")
    p.set_defaults(func=cmd_cross_check)
    gate_sub.add_parser("boundaries").set_defaults(func=cmd_gate_boundaries)
    gate_sub.add_parser("contracts").set_defaults(func=cmd_gate_contracts)
    gate_sub.add_parser("typecheck").set_defaults(func=cmd_gate_typecheck)
    p = gate_sub.add_parser("repo")
    for flag in ("--skip-legal-text", "--skip-symbol-index", "--skip-coverage", "--skip-reports", "--skip-wave2-closures"):
        p.add_argument(flag, action="store_true")
    p.set_defaults(func=cmd_gate_repo)
    gate_sub.add_parser("reports").set_defaults(func=cmd_gate_reports)
    p = gate_sub.add_parser("closure")
    p.add_argument("ticket")
    p.add_argument("--ref")
    p.set_defaults(func=cmd_gate_closure)
    p = gate_sub.add_parser("fuzz")
    p.add_argument("ticket")
    p.set_defaults(func=cmd_gate_fuzz)
    for choice in gate_sub.choices.values():
        choice.set_defaults(name="gate")

    p = sub.add_parser("integrate")
    p.add_argument("tickets", nargs="*")
    p.add_argument("--audited", action="store_true")
    p.add_argument("--sync-coverage", action="store_true")
    p.set_defaults(func=cmd_integrate, name="integrate")

    p = sub.add_parser("wire")
    p.add_argument("fragment")
    p.add_argument("--register-existing", action="store_true")
    p.add_argument("--rebuild-coverage", action="store_true")
    p.set_defaults(func=cmd_wire, name="wire")

    p = sub.add_parser("coverage")
    p.add_argument("--check", action="store_true")
    p.set_defaults(func=cmd_coverage, name="coverage")

    sub.add_parser("symbols").set_defaults(func=cmd_symbols, name="symbols")
    return parser


def split_out(argv: Sequence[str]) -> tuple[str | None, list[str], str | None]:
    """(`--out`, argumentos restantes, error) sin pasar por `argparse` (`--out` va al final)."""
    rest: list[str] = []
    out: str | None = None
    error: str | None = None
    items = list(argv)
    index = 0
    while index < len(items):
        item = items[index]
        if item == "--out":
            if index + 1 >= len(items) or not items[index + 1]:
                error = "--out necesita una ruta"
                index += 1
                continue
            if out is not None:
                error = "--out solo puede aparecer una vez"
            out = items[index + 1]
            index += 2
            continue
        if item.startswith("--out="):
            if out is not None:
                error = "--out solo puede aparecer una vez"
            out = item[len("--out="):] or None
            if out is None:
                error = "--out necesita una ruta"
            index += 1
            continue
        rest.append(item)
        index += 1
    return out, rest, error


def subject_of(args: argparse.Namespace) -> Subject:
    subject = Subject()
    subject.ticket = getattr(args, "ticket", None) or None
    subject.fragment = getattr(args, "fragment", None) or None
    subject.role = getattr(args, "role", None)
    subject.gate = getattr(args, "gate", None)
    if getattr(args, "func", None) is cmd_prompt or getattr(args, "func", None) is cmd_verify_scope:
        subject.ticket = args.target
    return subject


def guess_command(rest: Sequence[str]) -> str:
    words = [word for word in rest if not word.startswith("-")]
    if not words:
        return "unknown"
    if words[0] in ("backlog",) and len(words) > 1:
        return f"backlog {words[1]}"
    return words[0]


def main(argv: Sequence[str] | None = None) -> int:
    started = time.monotonic()
    argv = list(sys.argv[1:] if argv is None else argv)
    out, rest, out_error = split_out(argv)
    if out is None or out_error:
        print(f"pipeline_api.py: {out_error or 'falta --out <tmp_unico.json>'} (contrato 1.0: el sobre "
              "va siempre a un fichero, nunca a stdout)", file=sys.stderr)
        return EXIT_CODES["usage"]
    out_path = Path(out)
    if not out_path.is_absolute():
        out_path = Path.cwd() / out_path
    root = data_root()
    command = guess_command(rest)
    subject = Subject()
    try:
        with contextlib.redirect_stdout(sys.stderr):
            incompatible = contract_problem(os.environ.get("QUOD_PIPELINE_CONTRACT"))
            if incompatible:
                raise UsageError("contract.incompatible", incompatible)
            args = build_parser().parse_args(rest)
            command = args.name
            subject = subject_of(args)
            outcome = args.func(args, root, subject)
    except ApiError as error:
        outcome = Outcome(error.verdict, error.data, [error.problem])
    except SystemExit as error:  # `--help`: no es un comando del contrato
        code = error.code if isinstance(error.code, int) else EXIT_CODES["usage"]
        outcome = Outcome("usage" if code else "pass", {}, [] if not code else [make_problem("usage.exit", str(error))])
    except Exception as error:  # noqa: BLE001  (cualquier fallo inesperado es infraestructura)
        traceback.print_exc(file=sys.stderr)
        outcome = Outcome("infra", {}, [make_problem("infra.exception", f"{type(error).__name__}: {error}", blame="infra")])
    envelope = envelope_of(command, subject, outcome, root, started)
    try:
        write_envelope(out_path, envelope)
    except OSError as error:
        print(f"pipeline_api.py: no se puede escribir --out {out_path}: {error}", file=sys.stderr)
        return EXIT_CODES["infra"]
    print(f"pipeline_api.py {command}: {envelope['verdict']}", file=sys.stderr)
    return EXIT_CODES[envelope["verdict"]]


if __name__ == "__main__":
    raise SystemExit(main())
