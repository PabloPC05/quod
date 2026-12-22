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

La selección explícita `QUOD_PIPELINE_CONTRACT=1.1` habilita el inventario de solo lectura
`corpus list`. Sin selección explícita se emite el contrato 1.0.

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
from functools import lru_cache
import json
import os
import re
import shutil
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
CORPUS_CONTRACT = "1.1"
CORPUS_SCHEMA_VERSION = "1.1.0"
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


@lru_cache(maxsize=4)
def _binary_digest(path: Path, identity: tuple[int, ...]) -> str:
    # La identidad incluye ctime para detectar también reemplazos de igual tamaño.
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def technical_environment() -> str:
    """Identidad de la receta y de los ejecutables visibles en el devShell técnico."""
    files = {path.relative_to(TOOLS_ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
             for path in sorted((TOOLS_ROOT / "nix").rglob("*")) if path.is_file()}
    for name in ("clerk", "catala"):
        binary = shutil.which(name)
        if binary:
            path = Path(binary).resolve()
            stat = path.stat()
            identity = (stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns)
            files[name] = [str(path), _binary_digest(path, identity)]
        else:
            files[name] = None
    return technical_digest({"flake": env_hash(), "files": files})


def contract_problem(requested: str | None) -> str | None:
    """Motivo de incompatibilidad con el contrato que pide el pipeline (`QUOD_PIPELINE_CONTRACT`).

    Se acepta el mismo `MAJOR` con un `MINOR` menor o igual que el nuestro.
    """
    if not requested:
        return None
    match = re.fullmatch(r"(\d+)\.(\d+)", requested.strip())
    if not match:
        return f"QUOD_PIPELINE_CONTRACT='{requested}' no tiene la forma MAJOR.MINOR"
    ours = tuple(int(part) for part in CORPUS_CONTRACT.split("."))
    theirs = (int(match.group(1)), int(match.group(2)))
    if theirs[0] != ours[0] or theirs[1] > ours[1]:
        return f"el pipeline pide el contrato {requested} y esta fachada implementa {CORPUS_CONTRACT}"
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


def envelope_of(command: str, subject: Subject, outcome: Outcome, root: Path, started: float,
                contract: str = CONTRACT) -> dict:
    verdict = outcome.verdict if outcome.verdict in EXIT_CODES else "infra"
    return {
        "contract": contract,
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
    contract = getattr(args, "api_contract", CONTRACT)
    data = {
        "contract": contract,
        "quod_api_sha": git_head(TOOLS_ROOT) or NULL_SHA,
        "env_hash": env_hash(TOOLS_ROOT),
        "capabilities": list(CAPABILITIES),
        "gates": [dict(gate) for gate in GATES],
        "roles": list(ROLES),
        "tools_root": str(TOOLS_ROOT),
        "data_root": str(root),
    }
    if contract == CORPUS_CONTRACT:
        data["capabilities"].extend(("corpus_list", "prepare_unit_estatal", "gate_technical",
                                     "integrate_technical", "evidence_verify"))
        data["schema_version"] = CORPUS_SCHEMA_VERSION
        data["env_hash"] = technical_environment()
    return Outcome(data=data)


def technical_checks_passed(gate: dict) -> bool:
    checks = gate.get("checks")
    names = ["changes", "scope_contract", "repo_check", "contracts", "typecheck", "selective_tests"]
    return (isinstance(checks, list) and len(checks) == len(names)
            and all(isinstance(check, dict) and check.get("name") == name
                    and check.get("applicable") is True and check.get("status") == "pass"
                    for check, name in zip(checks, names)))


def corpus_evidence(root: Path, head: str | None) -> dict[tuple[str, str, str], str]:
    """Solo evidencia completa del checkout exacto. Los cierres heredados van por separado."""
    if not head:
        return {}
    directory = technical_state(root) / "manifests"
    if not directory.is_dir() or technical_git(root, "status", "--porcelain", "--untracked-files=all"):
        return {}
    result = {}
    tools = technical_tools_fingerprint()
    environment, revision = technical_environment(), git_head(TOOLS_ROOT)
    for path in sorted(directory.glob("*.json")):
        manifest = technical_read(root, "manifests", path.stem)
        if (manifest.get("candidate_sha") != head or manifest.get("tools_fingerprint") != tools
                or manifest.get("env_hash") != environment or manifest.get("tools_sha") != revision):
            continue
        gate = technical_read(root, "gates", manifest["gate_ref"])
        if gate != {key: value for key, value in manifest.items() if key != "gate_ref"}:
            raise ApiError("infra", "technical.evidence_corrupt", "La puerta no coincide con su manifiesto")
        if not technical_checks_passed(gate):
            continue
        if gate["obligations"] != technical_plan(root, head, gate["unit_id"])["obligations"]:
            continue
        for key, binding in gate["obligations"].items():
            if binding["completeness"] == "complete":
                result[key, binding["source_path"], binding["source_sha256"]] = path.stem
    return result


def cmd_corpus_list(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    if args.api_contract != CORPUS_CONTRACT:
        raise UsageError("corpus.contract", "corpus list requiere QUOD_PIPELINE_CONTRACT=1.1")
    if args.tax_year < 1 or not 1 <= args.limit <= 1000:
        raise UsageError("corpus.arguments", "El ejercicio debe ser positivo y el límite estar entre 1 y 1000")

    data_sha = git_head(root)
    if args.data_sha and not re.fullmatch(r"[a-f0-9]{40}", args.data_sha):
        raise UsageError("corpus.data_sha", "--data-sha requiere un SHA Git completo")
    if args.data_sha and data_sha != args.data_sha:
        raise ApiError("not_ready", "corpus.data_sha", "HEAD no coincide con --data-sha")

    inventory: dict[str, Any] = {}
    _, errors = build_coverage.compute_coverage(root, inventory=inventory)
    if errors:
        raise ApiError("not_ready", "corpus.coverage", "La cobertura normativa contiene errores",
                       data={"errors": errors})

    known_scopes = {norm["jurisdiction"] for norm in inventory.values()}
    scopes = set(args.scope) if args.scope else known_scopes
    if scopes - known_scopes:
        raise UsageError("corpus.scope", f"Ámbitos desconocidos: {', '.join(sorted(scopes - known_scopes))}")

    evidence = corpus_evidence(root, data_sha)
    items = []
    selected = False
    for norm_id, norm in inventory.items():
        if norm["tax_year"] != args.tax_year or norm["jurisdiction"] not in scopes:
            continue
        selected = True
        if not norm["indexed"]:
            raise ApiError("not_ready", "corpus.unindexed", f"Fuente sin índice de preceptos: {norm_id}")
        for precept in norm["precepts"]:
            key = precept["precept_id"]
            if not precept["source_verified"]:
                raise ApiError("not_ready", "corpus.source", f"Fuente sin precepto o huella válida: {norm_id}/{key}")
            obligation = f"{norm_id}:{args.tax_year}:{key}"
            items.append({
                "obligation_id": obligation,
                "section_anchor": precept["section_anchor"],
                "source_line": precept["source_line"],
                **({"inherited_status": precept["inherited_status"]} if precept["inherited_status"] else {}),
                "norm_id": norm_id,
                "precept_id": key,
                "tax_year": args.tax_year,
                "jurisdiction": norm["jurisdiction"],
                "source_path": precept["source_path"],
                "source_sha256": precept["source_sha256"],
                "vigencia": "derogada" if precept["derogated"] else "vigente",
                "computability": precept["computability"],
                "legal_refs": [],
                "hard_exec_deps": [],
                "module_ref": precept["module_ref"],
                "ticket_id": precept["ticket_id"],
                "evidence_ref": evidence.get((obligation, precept["source_path"], precept["source_sha256"])),
            })
    if not selected:
        raise ApiError("not_ready", "corpus.tax_year", f"Sin normas fijadas para el ejercicio {args.tax_year}")
    if git_head(root) != data_sha:
        raise ApiError("not_ready", "corpus.data_sha", "HEAD cambió al construir el inventario")

    items.sort(key=lambda item: item["obligation_id"])
    snapshot = {"data_sha": data_sha, "scopes": sorted(scopes), "tax_year": args.tax_year, "items": items}
    encoded = json.dumps(snapshot, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    snapshot_id = hashlib.sha256(encoded.encode("utf-8")).hexdigest()
    offset = 0
    if args.cursor is not None:
        match = re.fullmatch(r"([a-f0-9]{64}):([1-9][0-9]{0,9})", args.cursor)
        if not match:
            raise UsageError("corpus.cursor", "Cursor de corpus inválido")
        if match[1] != snapshot_id:
            raise ApiError("not_ready", "corpus.snapshot", "El cursor pertenece a otro snapshot")
        offset = int(match[2])
        if offset >= len(items):
            raise UsageError("corpus.cursor", "Cursor fuera del inventario")

    end = offset + args.limit
    return Outcome(data={
        "snapshot_id": snapshot_id,
        "total": len(items),
        "next_cursor": f"{snapshot_id}:{end}" if end < len(items) else None,
        "items": items[offset:end],
    })


TECHNICAL_PLAN = "docs/TECHNICAL_UNITS.json"
TECHNICAL_GENERATED = {"docs/SYMBOLS_INDEX.md", "docs/NORMATIVE_COVERAGE.json", "docs/COVERAGE.md"}
TECHNICAL_GATES = ("changes", "scope_contract", "repo_check", "contracts", "typecheck", "selective_tests")


def technical_contract(args: argparse.Namespace) -> None:
    if args.api_contract != CORPUS_CONTRACT:
        raise UsageError("technical.contract", "El carril técnico requiere QUOD_PIPELINE_CONTRACT=1.1")


def technical_digest(value: Any) -> str:
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def technical_json(raw: str, expected: type, label: str) -> Any:
    try:
        value = json.loads(raw)
    except ValueError as exc:
        raise UsageError("technical.json", f"{label}: JSON inválido") from exc
    if not isinstance(value, expected):
        raise UsageError("technical.json", f"{label}: tipo inválido")
    return value


def technical_git(root: Path, *args: str) -> str:
    result = run_command(["git", *args], root)
    if result.returncode:
        raise ApiError("not_ready", "technical.git", result.output.strip() or "Operación Git fallida")
    return result.stdout


def technical_commit(root: Path, value: str) -> str:
    if not re.fullmatch(r"[a-f0-9]{40}", value or ""):
        raise UsageError("technical.sha", "Se requiere un SHA Git completo")
    if technical_git(root, "cat-file", "-t", value).strip() != "commit":
        raise UsageError("technical.sha", "El SHA no identifica un commit")
    return value


def technical_path(value: Any, *, test: bool) -> str:
    if (not isinstance(value, str) or not re.fullmatch(r"src/(?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+\.catala_en\.md", value)
            or any(part in (".", "..") for part in value.split("/"))
            or ("tests" in value.split("/")) != test):
        raise UsageError("technical.path", "Ruta Catala inválida en el plan congelado")
    return value


def technical_plan(root: Path, base_sha: str, unit_id: str) -> dict:
    try:
        registry = json.loads(technical_git(root, "show", f"{base_sha}:{TECHNICAL_PLAN}"))
        plan = registry["units"][unit_id]
        bindings = plan["obligations"]
        if registry["schema"] != "quod.technical_units/1" or not isinstance(bindings, dict) or not bindings:
            raise ValueError("esquema o unidad sin obligaciones")
    except (ApiError, KeyError, TypeError, ValueError) as exc:
        raise ApiError("not_ready", "technical.plan", f"Falta un plan técnico congelado válido para {unit_id}") from exc
    return plan


def technical_spec(args: argparse.Namespace, root: Path) -> tuple[dict, dict, str]:
    technical_contract(args)
    base_sha = technical_commit(root, args.base_sha or git_head(root))
    plan = technical_plan(root, base_sha, args.unit_id)
    bindings = plan["obligations"]
    dependencies = plan.get("hard_exec_deps", [])
    invariants = plan.get("invariants", [])
    needs_adr = plan.get("needs_adr", False)
    if not isinstance(needs_adr, bool):
        raise UsageError("technical.plan", "needs_adr debe ser un booleano")
    ambiguities = plan.get("ambiguities", [])
    for values in (dependencies, invariants, ambiguities):
        if not isinstance(values, list) or not all(isinstance(item, str) and item.strip() for item in values):
            raise UsageError("technical.plan", "Las dependencias, invariantes y dudas deben ser listas de textos")
    obligations = technical_json(args.obligations_json, list, "--obligations-json")
    if not 1 <= len(obligations) <= 3:
        raise UsageError("technical.obligations", "Se requieren entre una y tres obligaciones")
    supplied = {}
    for item in obligations:
        if not isinstance(item, dict) or not isinstance(item.get("obligation_id"), str):
            raise UsageError("technical.obligations", "Obligación sin identificador")
        supplied[item["obligation_id"]] = item
    if len(supplied) != len(obligations) or supplied.keys() != bindings.keys():
        raise ApiError("not_ready", "technical.obligations", "Las obligaciones no coinciden con el plan congelado")

    for obligation_id, binding in bindings.items():
        if not isinstance(binding, dict):
            raise UsageError("technical.plan", "Vínculo de obligación inválido")
        scope = binding.get("scope")
        if not isinstance(scope, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", scope):
            raise UsageError("technical.scope", "Nombre de scope inválido en el plan")
        for key in ("module", "test"):
            path = technical_path(binding.get(key), test=key == "test")
            entry = technical_git(root, "ls-tree", base_sha, "--", path)
            if not entry.startswith("100644 blob "):
                raise ApiError("not_ready", "technical.file_type", f"Falta un archivo regular en la base: {path}")

    inventory: dict[str, Any] = {}
    _, errors = build_coverage.compute_coverage(root, inventory=inventory)
    if errors:
        raise ApiError("not_ready", "technical.coverage", "Inventario normativo no verificable", data={"errors": errors})
    hashes = {}
    for obligation_id, binding in bindings.items():
        if binding.get("completeness") not in ("complete", "partial"):
            raise UsageError("technical.completeness", "Falta la completitud aprobada de una obligación")
        item = supplied[obligation_id]
        identifier = obligation_id.split(":")
        if len(identifier) != 3:
            raise UsageError("technical.obligation_id", f"Identificador inválido: {obligation_id}")
        norm_id, year, precept_id = identifier
        norm = inventory.get(norm_id, {})
        precept = next((entry for entry in norm.get("precepts", []) if entry["precept_id"] == precept_id), None)
        if (precept is None or year != str(norm.get("tax_year"))
                or not precept["source_verified"] or precept["derogated"] or precept["computability"] != "computable"):
            raise ApiError("not_ready", "technical.source", f"La obligación no figura activa en el inventario: {obligation_id}")
        if precept["legacy_linked"]:
            raise ApiError("not_ready", "technical.legacy_ticket", f"{obligation_id} requiere las puertas de su ticket legacy")
        source_path = precept["source_path"]
        source_hash = precept["source_sha256"]
        if (binding.get("source_path") != source_path or binding.get("source_sha256") != source_hash
                or item.get("source_path") != source_path or item.get("source_sha256") != source_hash
                or item.get("computability") != "computable" or item.get("active") != 1):
            raise ApiError("not_ready", "technical.source", f"La fuente fijada no coincide para {obligation_id}")
        hashes[obligation_id] = source_hash

    source_snapshot = hashlib.sha256("|".join(f"{key}:{hashes[key]}" for key in sorted(hashes)).encode()).hexdigest()
    if args.source_snapshot_hash != source_snapshot:
        raise ApiError("not_ready", "technical.snapshot", "El snapshot de fuentes no coincide")
    tools_sha = git_head(TOOLS_ROOT)
    fingerprint = technical_tools_fingerprint()
    spec = {
        "unit_id": args.unit_id,
        "spec_hash": technical_digest({"base": base_sha, "unit": args.unit_id, "plan": plan,
                                       "snapshot": source_snapshot, "tools": tools_sha,
                                       "environment": technical_environment(), "tools_fingerprint": fingerprint,
                                       "schema": CORPUS_SCHEMA_VERSION}),
        "allowed_write_paths": sorted({item["module"] for item in bindings.values()}),
        "scope_refs": sorted({f'{item["module"]}#{item["scope"]}' for item in bindings.values()}),
        "hard_exec_deps": dependencies,
        "invariants": invariants,
        "required_gates": list(TECHNICAL_GATES),
        "tools_fingerprint": fingerprint,
        "needs_adr": needs_adr or bool(ambiguities),
        "ambiguities": ambiguities,
    }
    return spec, bindings, base_sha


def cmd_prepare_unit(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    if not args.idempotency_key.strip():
        raise UsageError("technical.idempotency", "Se requiere una clave de idempotencia")
    spec, bindings, _ = technical_spec(args, root)
    declared = technical_json(args.source_hashes_json, dict, "--source-hashes-json")
    if declared != {key: value["source_sha256"] for key, value in bindings.items()}:
        raise ApiError("not_ready", "technical.sources", "El plan y las huellas suministradas no coinciden")
    return Outcome(data=spec)


def technical_tools_fingerprint() -> str:
    paths = technical_git(TOOLS_ROOT, "ls-files", "-z", "--", "scripts").split("\0")[:-1]
    hashes = {}
    for rel in paths:
        path = TOOLS_ROOT / rel
        if not path.is_file():
            raise ApiError("not_ready", "technical.tools", f"Falta una herramienta fijada: {rel}")
        hashes[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return technical_digest(hashes)


def technical_state(root: Path) -> Path:
    return Path(technical_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()) / "quod-technical"


def technical_read(root: Path, kind: str, digest: str) -> dict:
    if not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{64}", digest):
        raise UsageError("technical.evidence_id", "Se requiere una referencia SHA-256")
    path = technical_state(root) / kind / f"{digest}.json"
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ApiError("not_ready", "technical.evidence_missing", "No existe la evidencia solicitada") from exc
    if not isinstance(value, dict) or technical_digest(value) != digest:
        raise ApiError("infra", "technical.evidence_corrupt", "La evidencia no coincide con su huella", blame="infra")
    return value


def technical_write(root: Path, kind: str, value: dict) -> str:
    digest = technical_digest(value)
    directory = technical_state(root) / kind
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = directory / f"{digest}.json"
    write_envelope(path, value)
    with path.open("rb") as stream:
        os.fsync(stream.fileno())
    for parent in (directory, directory.parent, directory.parent.parent):
        fd = os.open(parent, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    return digest


def technical_selective_tests(root: Path, bindings: dict) -> Outcome:
    results = {}
    problems = []
    infra = False
    for test_path in sorted({item["test"] for item in bindings.values()}):
        for backend in cross_check_wave2.BACKENDS:
            result = run_command(clerk_command("test", "--backend", backend, "--color=never", test_path), root)
            stats = cross_check_wave2.backend_result(result.output, backend)
            results[f"{test_path}:{backend}"] = {
                **stats, "exit_code": result.returncode,
                "output_sha256": hashlib.sha256(result.output.encode()).hexdigest(),
            }
            if result.returncode != 0 or stats["status"] != "ok":
                if result.returncode in (126, 127) or stats["status"] == "error":
                    infra = True
                problems.append(make_problem("technical.test", f"{test_path} ({backend}): {stats['status']}",
                                             path=test_path))
    return Outcome("infra" if infra else "fail" if problems else "pass", results, problems)


def cmd_gate_technical(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    spec, bindings, base_sha = technical_spec(args, root)
    if spec["needs_adr"] or args.spec_hash != spec["spec_hash"]:
        raise ApiError("not_ready", "technical.spec", "Spec obsoleta o pendiente de ADR")
    candidate = technical_commit(root, args.candidate_sha or git_head(root))
    if (git_head(root) != candidate or technical_git(root, "status", "--porcelain", "--untracked-files=all")
            or technical_git(root, "rev-list", "--parents", "-n1", candidate).split() != [candidate, base_sha]):
        raise ApiError("not_ready", "technical.candidate", "Se requiere un checkout limpio de un candidato hijo directo de la base")
    changes = technical_git(root, "diff", "--no-renames", "--name-only", "-z", base_sha, candidate).split("\0")[:-1]
    declared = technical_json(args.changed_files_json, list, "--changed-files-json")
    allowed = set(spec["allowed_write_paths"]) | TECHNICAL_GENERATED
    if (not all(isinstance(path, str) for path in declared)
            or sorted(declared) != sorted(changes) or not set(changes) <= allowed
            or not set(changes).intersection(spec["allowed_write_paths"])):
        raise ApiError("not_ready", "technical.changes", "El diff no coincide con la lista de cambios o desborda el plan")
    for path in set(changes) | {item["test"] for item in bindings.values()}:
        entry = technical_git(root, "ls-tree", candidate, "--", path)
        if not entry.startswith(("100644 blob ", "100755 blob ")):
            raise ApiError("not_ready", "technical.file_type", f"Se requiere un archivo regular: {path}")

    if "docs/COVERAGE.md" in changes:
        before = technical_git(root, "show", f"{base_sha}:docs/COVERAGE.md")
        after = (root / "docs/COVERAGE.md").read_text(encoding="utf-8")
        if build_coverage.strip_progress_section(before) != build_coverage.strip_progress_section(after):
            raise ApiError("not_ready", "technical.coverage_matrix", "El candidato modificó la matriz de estados legacy")

    objects = technical_git(root, "diff", "--raw", "--no-renames", "--abbrev=40", "-z", base_sha, candidate, "--")
    code_sha = hashlib.sha256(objects.encode()).hexdigest()
    checks = []
    problems = []

    def record(name: str, outcome: Outcome) -> bool:
        checks.append({"name": name, "applicable": True, "status": "pass" if outcome.verdict == "pass" else "fail",
                       "log_sha256": technical_digest({"data": outcome.data, "problems": outcome.problems})})
        problems.extend(outcome.problems)
        return outcome.verdict == "pass"

    record("changes", Outcome(data={"paths": sorted(changes), "code_sha256": code_sha}))
    scope_problems = []
    for obligation_id, binding in bindings.items():
        path = root / binding["module"]
        content = path.read_text(encoding="utf-8") if path.is_file() else ""
        module = generate_symbol_index.parse_module(path, root) if path.is_file() else None
        scope_pattern = rf"^scope[ \t]+{re.escape(binding['scope'])}[ \t]*:"
        if (not module or not any(scope.name == binding["scope"] for scope in module.scopes)
                or not any(re.search(scope_pattern, block, re.MULTILINE)
                           for block in check_repo.catala_code_blocks(content))):
            scope_problems.append(make_problem("technical.scope", f"Falta el scope efectivo aprobado para {obligation_id}",
                                               path=binding["module"]))
    scope_ok = record("scope_contract", Outcome("fail" if scope_problems else "pass", problems=scope_problems))
    data = {"checks": checks, "code_sha256": code_sha, "obligations_completeness": {}}
    if not scope_ok:
        return Outcome("fail", {**data, "failure_class": "code"}, problems)

    errors, warnings = check_repo.run(root)
    repo = _global_gate(root, "technical.repo_check", errors, warnings)
    if not record("repo_check", repo):
        # Solo los diagnósticos atribuibles al módulo editable son fallos de código.
        if repo.problems and all(p.get("path") in changes and p.get("path") in spec["allowed_write_paths"]
                                 for p in repo.problems):
            return Outcome("fail", {**data, "failure_class": "code"}, problems)
        return Outcome("infra", {**data, "failure_class": "infra"}, problems)
    for name, result in (
        ("contracts", lambda: cmd_gate_contracts(args, root, subject)),
        ("typecheck", lambda: cmd_gate_typecheck(args, root, subject, tuple(spec["allowed_write_paths"]))),
        ("selective_tests", lambda: technical_selective_tests(root, bindings)),
    ):
        outcome = result()
        if not record(name, outcome):
            candidate_type_error = (
                name == "typecheck" and bool(outcome.problems)
                and all(problem.get("path") in changes and problem.get("path") in spec["allowed_write_paths"]
                        for problem in outcome.problems)
            )
            if outcome.verdict == "fail" and (candidate_type_error or name == "selective_tests"):
                return Outcome("fail", {**data, "failure_class": "code"}, problems)
            return Outcome("infra", {**data, "failure_class": "infra"}, problems)

    if (git_head(root) != candidate or technical_git(root, "status", "--porcelain", "--untracked-files=all")
            or technical_tools_fingerprint() != spec["tools_fingerprint"]):
        raise ApiError("not_ready", "technical.candidate_changed", "El checkout o las herramientas cambiaron durante las comprobaciones")
    evidence = {
        "schema_version": CORPUS_SCHEMA_VERSION,
        "unit_id": args.unit_id,
        "base_sha": base_sha,
        "candidate_sha": candidate,
        "tools_sha": git_head(TOOLS_ROOT),
        "tools_fingerprint": spec["tools_fingerprint"],
        "env_hash": technical_environment(),
        "source_snapshot_hash": args.source_snapshot_hash,
        "spec_hash": spec["spec_hash"],
        "code_sha256": code_sha,
        "checks": checks,
        "obligations": bindings,
    }
    return Outcome(data={
        **data, "failure_class": None,
        "obligations_completeness": {key: value["completeness"] for key, value in bindings.items()},
        "evidence_ref": technical_write(root, "gates", evidence),
    })


def cmd_integrate_technical(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    technical_contract(args)
    candidate = technical_commit(root, args.candidate_sha)
    refs = technical_json(args.evidence_refs_json, list, "--evidence-refs-json")
    if len(refs) != 1:
        raise UsageError("technical.evidence", "Se requiere una evidencia de puerta por candidato")
    evidence = technical_read(root, "gates", refs[0])
    completeness = technical_json(args.obligations_completeness_json, dict, "--obligations-completeness-json")
    if (evidence["unit_id"] != args.unit_id or evidence["candidate_sha"] != candidate
            or evidence["tools_sha"] != git_head(TOOLS_ROOT) or evidence["env_hash"] != technical_environment()
            or evidence["tools_fingerprint"] != technical_tools_fingerprint()
            or completeness != {key: value["completeness"] for key, value in evidence["obligations"].items()}):
        raise ApiError("not_ready", "technical.evidence_mismatch", "La evidencia no cubre este candidato y sus obligaciones")
    manifest = {"schema_version": CORPUS_SCHEMA_VERSION, "gate_ref": refs[0], **evidence}
    manifest_hash = technical_write(root, "manifests", manifest)
    return Outcome(data={"manifest_hash": manifest_hash, "changed_registry_paths": [],
                         "obligations_completeness": completeness})


def cmd_evidence_list(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    technical_contract(args)
    manifest = technical_read(root, "manifests", args.manifest_hash)
    obligations = manifest["obligations"]
    ids = [args.obligation_id] if args.obligation_id else sorted(obligations)
    return Outcome(data={"manifest_hash": args.manifest_hash, "candidate_sha": manifest["candidate_sha"],
                         "items": [{"obligation_id": key, **obligations[key]} for key in ids if key in obligations]})


def cmd_evidence_verify(args: argparse.Namespace, root: Path, subject: Subject) -> Outcome:
    technical_contract(args)
    manifest = technical_read(root, "manifests", args.manifest_hash)
    bindings = manifest.get("obligations")
    obligation = bindings.get(args.obligation_id) if isinstance(bindings, dict) else None
    expected = technical_json(args.expected_hashes_json, dict, "--expected-hashes-json")
    actual = {field: manifest.get(field) for field in ("tools_sha", "tools_fingerprint", "env_hash", "base_sha",
                                                      "candidate_sha", "spec_hash", "source_snapshot_hash", "code_sha256")}
    if not isinstance(obligation, dict) or not all(isinstance(obligation.get(k), str) and obligation[k]
                                                  for k in ("module", "scope", "source_sha256", "completeness")):
        obligation = None
    if obligation:
        actual["source_sha256"] = obligation["source_sha256"]
    mismatches = {key for key, value in actual.items() if not isinstance(value, str) or not value}
    mismatches.update(key for key, value in expected.items() if not isinstance(value, str) or actual.get(key) != value)
    for key, value in (("tools_sha", git_head(TOOLS_ROOT)), ("tools_fingerprint", technical_tools_fingerprint()),
                       ("env_hash", technical_environment())):
        if actual.get(key) != value:
            mismatches.add(key)
    if obligation is None:
        mismatches.add("obligation_id")
    if not mismatches:
        gate_ref = manifest.get("gate_ref")
        if not isinstance(gate_ref, str) or not re.fullmatch(r"[a-f0-9]{64}", gate_ref):
            mismatches.add("gate_ref")
        else:
            gate = technical_read(root, "gates", gate_ref)
            if gate != {k: v for k, v in manifest.items() if k != "gate_ref"}:
                mismatches.add("gate_ref")
            if not technical_checks_passed(gate):
                mismatches.add("checks")
    return Outcome("fail" if mismatches else "pass", {
        "valid": not mismatches,
        "matched_evidence_id": args.manifest_hash if obligation else None,
        "scope_ref": f'{obligation["module"]}#{obligation["scope"]}' if obligation else None,
        "completeness": obligation["completeness"] if obligation else None,
        "mismatch_fields": sorted(mismatches),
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


def cmd_gate_typecheck(args: argparse.Namespace, root: Path, subject: Subject, modules: tuple[str, ...] = ()) -> Outcome:
    result = run_command(clerk_command("typecheck"), root)
    # Los pilotos quedan fuera de default_targets. Conservar también la comprobación global.
    if result.returncode == 0 and modules:
        result = run_command(clerk_command("typecheck", *modules), root)
    # Clasificar todas las rutas reales, sin el pie de truncado del informe humano.
    status = cross_check_wave2.typecheck_status(result, error_limit=None)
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

    corpus = sub.add_parser("corpus", help="inventario normativo (contrato 1.1)")
    corpus_sub = corpus.add_subparsers(dest="corpus_command", required=True, parser_class=Parser)
    p = corpus_sub.add_parser("list")
    p.add_argument("--scope", action="append", default=[])
    p.add_argument("--tax-year", type=int, required=True)
    p.add_argument("--data-sha")
    p.add_argument("--cursor")
    p.add_argument("--limit", type=int, default=500)
    p.set_defaults(func=cmd_corpus_list, name="corpus list")

    p = sub.add_parser("prepare-unit")
    p.add_argument("--unit-id", required=True)
    p.add_argument("--base-sha")
    p.add_argument("--obligations-json", required=True)
    p.add_argument("--source-hashes-json", required=True)
    p.add_argument("--source-snapshot-hash", required=True)
    p.add_argument("--idempotency-key", required=True)
    p.set_defaults(func=cmd_prepare_unit, name="prepare-unit")

    p = sub.add_parser("integrate-technical")
    p.add_argument("--unit-id", required=True)
    p.add_argument("--candidate-sha", required=True)
    p.add_argument("--evidence-refs-json", required=True)
    p.add_argument("--obligations-completeness-json", required=True)
    p.set_defaults(func=cmd_integrate_technical, name="integrate-technical")

    evidence = sub.add_parser("evidence")
    evidence_sub = evidence.add_subparsers(dest="evidence_command", required=True, parser_class=Parser)
    p = evidence_sub.add_parser("list")
    p.add_argument("--manifest-hash", required=True)
    p.add_argument("--obligation-id")
    p.set_defaults(func=cmd_evidence_list, name="evidence list")
    p = evidence_sub.add_parser("verify")
    p.add_argument("--manifest-hash", required=True)
    p.add_argument("--obligation-id", required=True)
    p.add_argument("--expected-hashes-json", default="{}")
    p.set_defaults(func=cmd_evidence_verify, name="evidence verify")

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
    p = gate_sub.add_parser("technical")
    p.add_argument("--unit-id", required=True)
    p.add_argument("--base-sha", required=True)
    p.add_argument("--candidate-sha")
    p.add_argument("--obligations-json", required=True)
    p.add_argument("--source-snapshot-hash", required=True)
    p.add_argument("--spec-hash", required=True)
    p.add_argument("--changed-files-json", required=True)
    p.set_defaults(func=cmd_gate_technical, name="gate technical")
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
    for subcommand, choice in gate_sub.choices.items():
        if subcommand != "technical":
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
    if len(words) > 1 and (words[0] in ("backlog", "corpus", "evidence") or words[:2] == ["gate", "technical"]):
        return " ".join(words[:2])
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
    requested = os.environ.get("QUOD_PIPELINE_CONTRACT", "").strip()
    contract = CORPUS_CONTRACT if re.fullmatch(r"0*1\.0*1", requested) else CONTRACT
    try:
        with contextlib.redirect_stdout(sys.stderr):
            incompatible = contract_problem(requested)
            if incompatible:
                raise UsageError("contract.incompatible", incompatible)
            args = build_parser().parse_args(rest)
            command = args.name
            args.api_contract = contract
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
    envelope = envelope_of(command, subject, outcome, root, started, contract)
    try:
        write_envelope(out_path, envelope)
    except OSError as error:
        print(f"pipeline_api.py: no se puede escribir --out {out_path}: {error}", file=sys.stderr)
        return EXIT_CODES["infra"]
    print(f"pipeline_api.py {command}: {envelope['verdict']}", file=sys.stderr)
    return EXIT_CODES[envelope["verdict"]]


if __name__ == "__main__":
    raise SystemExit(main())
