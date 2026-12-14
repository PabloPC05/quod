#!/usr/bin/env python3
"""Barrido completo de verificación simbólica sobre los módulos registrados de `src/`.

Qué hace
--------
Ejecuta `scripts/verify_symbolic.py` —sin modificarlo— sobre **todos** los *scopes* de los
módulos que `clerk.toml` registra (los directorios `tests/` no cuentan), descubre los símbolos
desde la misma fuente que `docs/SYMBOLS_INDEX.md` (`scripts/generate_symbol_index.py`, que lee
los bloques `catala-metadata`) y contrasta ese inventario con el índice versionado, para que un
barrido incompleto nunca parezca completo.

Orden de ejecución (`AGENTS.md` §5 y `docs/PLAN.md`): primero el núcleo LIRPF (`src/core`,
`src/lirpf`), después IVA, LIS, LGT, LGSS, ISD y LSC, y por último la capa territorial
(`src/ccaa/2026/…`) repartida en tres tandas contiguas por comunidad.

Contabilidad honrada
--------------------
Cada *scope* elegible acaba en uno de estos estados, sin excepciones:

- ``error``: el verificador no pudo analizarlo (código 2, timeout, caída, JSON ilegible).
- ``mismatch``: el verificador predijo un hallazgo y el runtime lo desmintió.
- ``reproduced``: hallazgo reproducido contra el runtime real.
- ``unknown``: el decisor no alcanza el fragmento o el árbol no se soporta.
- ``symbolic``: prueba dentro del fragmento decidible (regla inalcanzable, nivel muerto, aviso
  del compilador) sin reproducción en el runtime.
- ``clean``: el verificador terminó en 0 **con** ``--strict`` y sin hallazgos.

Un *scope* no analizado (filtro de grupo, ``--limit`` o corte) se cuenta como ``not_analyzed``
y el runner sale con 3: ni un fallo ni una omisión se publican como verde.

Caché y reanudación
-------------------
Cada *scope* analizado deja una línea JSON en ``state.jsonl`` con sus hallazgos y sus testigos.
La clave de caché cubre el commit, el SHA-256 del verificador, la versión del toolchain y la
huella **transitiva** del fichero del módulo y de todo lo que importa por `> Using`, así que
cambiar una fuente importada invalida el *scope* que la usa. ``--resume`` reutiliza los
registros con la misma clave (los ``error`` se reintentan) y conserva los testigos ya obtenidos.

Uso
---
    LD_LIBRARY_PATH= nix develop --command python3 scripts/scan_symbolic.py --resume
    python3 scripts/scan_symbolic.py --list
    python3 scripts/scan_symbolic.py --group 05_w4a_lgss --limit 4 --scope-timeout 120

Códigos de salida: 0 cobertura completa y todo ``clean``; 1 cobertura completa con hallazgos o
estados no verdes; 2 error del propio runner; 3 cobertura incompleta (nunca verde).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import dataclasses
import datetime as _datetime
import fcntl
import hashlib
import json
import os
import platform
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
import tomllib
from pathlib import Path
from typing import Any, Iterable, Sequence

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:  # el parser canónico de metadata vive aquí al lado
    sys.path.insert(0, str(SCRIPTS_DIR))

import generate_symbol_index as symbol_index  # noqa: E402

STATE_VERSION = 2

EXIT_OK = 0
EXIT_FINDINGS = 1
EXIT_TOOL_ERROR = 2
EXIT_PARTIAL = 3

DEFAULT_WORKERS = 1
MAX_WORKERS_CAP = 2
DEFAULT_SCOPE_TIMEOUT = 600
DEFAULT_OUT = Path("_target") / "symbolic_scan"
STATE_FILE = "state.jsonl"
SUMMARY_FILE = "summary.json"
LOCK_FILE = "scan.lock"

VERIFIER = SCRIPTS_DIR / "verify_symbolic.py"
CLERK_SLOT = SCRIPTS_DIR / "clerk_slot.sh"

# Orden pedido: núcleo LIRPF, después IVA/LIS/LGT/LGSS/ISD/LSC y al final CCAA por tandas.
GROUP_SPECS: tuple[tuple[str, tuple[str, ...], str], ...] = (
    ("01_w1_core_lirpf", ("core", "lirpf"), "Oleada 1 — núcleo LIRPF y tipos compartidos"),
    ("02_w4c_iva", ("iva",), "Oleada 4C — IVA"),
    ("03_w4b_lis", ("lis",), "Oleada 4B — Impuesto sobre Sociedades"),
    ("04_w6a_lgt", ("lgt",), "Oleada 6A — LGT calculable"),
    ("05_w4a_lgss", ("lgss",), "Oleada 4A — cotizaciones sociales"),
    ("06_w5b_isd", ("isd",), "Oleada 5B — ISD"),
    ("07_w4d_lsc", ("lsc",), "Oleada 4D — Ley de Sociedades de Capital"),
)
CCAA_PREFIX = "08_w2_ccaa"
OTHER_GROUP = "99_other"

# Severidad de los estados de un *scope*: el peor manda, y `clean` es el único verde.
STATUS_RANK = {
    "clean": 0,
    "symbolic": 1,
    "unknown": 2,
    "unsupported": 2,
    "diagnosed": 2,
    "reproduced": 3,
    "mismatch": 4,
    "error": 5,
}
SYMBOLIC_STATUSES = {"unsat", "proved_by_compiler", "symbolic"}
# Estados que el verificador publica sin ejecutar el runtime. Se quedan en su propio cajón para
# que `reproduced` signifique solo «el runtime lo hizo con esta entrada».
DIAGNOSTIC_KINDS = {"undefined_variable"}
ERROR_STATUSES = {"error", "compiler_error", "crash", "timeout"}


# ---------------------------------------------------------------------------------------------
# 1. Descubrimiento de scopes: `clerk.toml` + metadata de los módulos, contrastado con el índice
# ---------------------------------------------------------------------------------------------


@dataclasses.dataclass(frozen=True)
class ScopeRef:
    """Un *scope* concreto de un módulo registrado, con su grupo de ejecución."""

    module: str
    scope: str
    path: str
    target: str
    group: str

    @property
    def id(self) -> str:
        return f"{self.module}:{self.scope}"


@dataclasses.dataclass
class Discovery:
    """Inventario completo: elegibles, omitidos y problemas de descubrimiento."""

    scopes: list[ScopeRef] = dataclasses.field(default_factory=list)
    skipped: list[dict] = dataclasses.field(default_factory=list)
    problems: list[dict] = dataclasses.field(default_factory=list)
    drift: list[dict] = dataclasses.field(default_factory=list)
    modules: dict[str, Any] = dataclasses.field(default_factory=dict)
    registry: dict[str, list[str]] = dataclasses.field(default_factory=dict)

    def counts(self) -> dict[str, int]:
        registered_names = set(self.registry)
        parsed_names = set(self.modules)
        return {
            "modules_discovered": len(self.modules),
            "modules_registered": len(registered_names & parsed_names),
            "modules_unregistered": len(parsed_names - registered_names),
            "modules_missing_file": len(registered_names - parsed_names),
            "scopes_discovered": sum(len(module.scopes) for module in self.modules.values()),
            "scopes_eligible": len(self.scopes),
            "scopes_skipped": len(self.skipped),
        }


def load_registry(root: Path) -> tuple[dict[str, list[str]], list[dict]]:
    """Módulo → targets de `clerk.toml`; un módulo registrado dos veces es un problema."""
    path = root / "clerk.toml"
    if not path.is_file():
        raise ToolError(f"falta {path.relative_to(root).as_posix()}: sin registro no hay barrido")
    config = tomllib.loads(path.read_text(encoding="utf-8"))
    registry: dict[str, list[str]] = {}
    problems: list[dict] = []
    for target in config.get("target", []):
        name = target.get("name")
        if not isinstance(name, str) or not name:
            problems.append({"kind": "target_without_name", "detail": "target sin `name`"})
            continue
        for module in target.get("modules", []):
            if not isinstance(module, str) or not module:
                problems.append(
                    {"kind": "module_without_name", "target": name, "detail": "módulo vacío"}
                )
                continue
            registry.setdefault(module, []).append(name)
    for module, targets in sorted(registry.items()):
        if len(targets) > 1:
            problems.append(
                {
                    "kind": "duplicate_registration",
                    "module": module,
                    "target": ", ".join(targets),
                    "detail": "el módulo está en más de un target de clerk.toml",
                }
            )
    return registry, problems


def load_index_scope_counts(root: Path) -> dict[str, int]:
    """Recuento de *scopes* por módulo según `docs/SYMBOLS_INDEX.md` (si existe)."""
    path = root / "docs" / "SYMBOLS_INDEX.md"
    if not path.is_file():
        return {}
    text = path.read_text(encoding="utf-8")
    counts: dict[str, int] = {}
    for match in re.finditer(
        r"^\|\s*`([A-Za-z0-9_.]+)`\s*\|\s*`([^`]+)`\s*\|\s*(\d+)\s*\|", text, re.MULTILINE
    ):
        counts[match.group(1)] = int(match.group(3))
    return counts


def split_thirds(items: Sequence[str]) -> list[list[str]]:
    """Reparte una lista ordenada en tres tandas contiguas lo más iguales posible."""
    total = len(items)
    thirds: list[list[str]] = []
    start = 0
    for index in range(3):
        remaining = total - start
        take = remaining // (3 - index)
        if remaining % (3 - index):
            take += 1
        thirds.append(list(items[start : start + take]))
        start += take
    return thirds


def ccaa_thirds(modules: Iterable[Any]) -> dict[str, str]:
    """Comunidad autónoma → etiqueta de tanda (`08_w2_ccaa_1..3`), determinista."""
    communities = sorted(
        {
            module.path.split("/")[3]
            for module in modules
            if module.path.startswith("src/ccaa/") and len(module.path.split("/")) > 4
        }
    )
    mapping: dict[str, str] = {}
    for index, third in enumerate(split_thirds(communities), start=1):
        for community in third:
            mapping[community] = f"{CCAA_PREFIX}_{index}"
    return mapping


def group_of(path: str, thirds: dict[str, str]) -> str:
    parts = path.split("/")
    area = parts[1] if len(parts) > 2 else ""
    if area == "ccaa":
        community = parts[3] if len(parts) > 4 else ""
        return thirds.get(community, OTHER_GROUP)
    for label, areas, _description in GROUP_SPECS:
        if area in areas:
            return label
    return OTHER_GROUP


def group_description(label: str) -> str:
    if label.startswith(CCAA_PREFIX):
        return "Oleada 2 — capa territorial IRPF (por tandas)"
    if label == OTHER_GROUP:
        return "fuera de las oleadas conocidas"
    for candidate, _areas, description in GROUP_SPECS:
        if candidate == label:
            return description
    return label


def discover(root: Path) -> Discovery:
    """Inventario de módulos y *scopes* de `src/`, sin tocar el compilador de Catala."""
    registry, problems = load_registry(root)
    modules = symbol_index.collect_modules(root)
    thirds = ccaa_thirds(modules)
    index_counts = load_index_scope_counts(root)

    discovery = Discovery(registry=registry, problems=problems)
    by_name = {module.name: module for module in modules}
    discovery.modules = by_name

    for module in modules:
        targets = registry.get(module.name)
        scopes = [scope.name for scope in module.scopes]
        if targets is None:
            for scope in scopes:
                discovery.skipped.append(
                    {
                        "module": module.name,
                        "scope": scope,
                        "path": module.path,
                        "reason": "module_not_registered",
                    }
                )
            continue
        target = targets[0]
        group = group_of(module.path, thirds)
        for scope in scopes:
            discovery.scopes.append(
                ScopeRef(
                    module=module.name,
                    scope=scope,
                    path=module.path,
                    target=target,
                    group=group,
                )
            )
        expected = index_counts.get(module.name)
        if expected is not None and expected != len(scopes):
            discovery.drift.append(
                {
                    "module": module.name,
                    "path": module.path,
                    "metadata_scopes": len(scopes),
                    "index_scopes": expected,
                }
            )

    for name in sorted(set(registry) - set(by_name)):
        discovery.problems.append(
            {
                "kind": "registered_module_missing",
                "module": name,
                "target": ", ".join(registry[name]),
                "detail": "registrado en clerk.toml pero sin `> Module` en src/",
            }
        )

    discovery.scopes.sort(key=lambda ref: (ref.group, ref.path, ref.scope))
    discovery.skipped.sort(key=lambda item: (item["module"], item["scope"]))
    discovery.drift.sort(key=lambda item: item["module"])
    return discovery


# ---------------------------------------------------------------------------------------------
# 2. Huellas: commit, toolchain, verificador y dependencias transitivas
# ---------------------------------------------------------------------------------------------


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git_output(root: Path, *args: str) -> str | None:
    try:
        result = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if result.returncode != 0:
        return None
    return (result.stdout or "").strip()


def git_commit(root: Path) -> str:
    return git_output(root, "rev-parse", "HEAD") or "no-git"


def git_dirty(root: Path) -> bool:
    """¿Hay cambios sin commitear? Incluye **sin seguimiento**: un módulo nuevo también cambia
    el resultado y antes no se veía (`-uno`)."""
    status = git_output(root, "status", "--porcelain")
    return bool(status)


def catala_version(binary: str | None) -> str:
    found = binary or shutil.which("catala")
    if not found:
        return "absent"
    try:
        result = subprocess.run(
            [found, "--version"], capture_output=True, text=True, timeout=60, check=False
        )
    except (OSError, subprocess.TimeoutExpired):
        return "error"
    if result.returncode != 0:
        return f"error:{result.returncode}"
    first = (result.stdout or result.stderr or "").strip().splitlines()
    return first[0].strip() if first else "unknown"


def catala_binary_sha256(binary: str | None) -> str:
    """Huella del binario de Catala. `--version` no distingue dos compilaciones de la 1.3.2."""
    found = binary or shutil.which("catala")
    if not found:
        return "absent"
    path = Path(found)
    try:
        resolved = path.resolve(strict=True)
    except OSError:
        return "unresolved"
    if not resolved.is_file():
        return "not-a-file"
    try:
        return sha256_file(resolved)
    except OSError:
        return "unreadable"


def resolve_module(name: str, modules: dict[str, Any]) -> Any | None:
    module = modules.get(name)
    if module is not None:
        return module
    return modules.get(name.split(".")[0])


def dependency_fingerprint(root: Path, module_name: str, modules: dict[str, Any]) -> str:
    """Huella del módulo y de todas sus dependencias `> Using`, transitivamente.

    Es lo que impide una caché falsa: si un módulo importado cambia, la huella cambia y el
    *scope* se vuelve a analizar aunque su fichero esté intacto.
    """
    seen: set[str] = set()
    pending = [module_name]
    while pending:
        current = pending.pop()
        if current in seen:
            continue
        seen.add(current)
        resolved = resolve_module(current, modules)
        if resolved is None:
            continue
        pending.extend(resolved.uses)
    parts: list[list[str]] = []
    for name in sorted(seen):
        resolved = resolve_module(name, modules)
        if resolved is None:
            parts.append([name, "missing"])
            continue
        try:
            parts.append([resolved.name, sha256_file(root / resolved.path)])
        except OSError:
            parts.append([resolved.name, "unreadable"])
    return sha256_bytes(json.dumps(parts, separators=(",", ":")).encode("utf-8"))


def cache_key(
    ref: ScopeRef,
    *,
    commit: str,
    verifier_sha256: str,
    toolchain: dict[str, str],
    dependencies: str,
    inputs: dict[str, Any] | None = None,
) -> str:
    """Huella de todo lo que puede cambiar el veredicto de un *scope*.

    `inputs` lleva lo que no estaba: los `--include-dir` que se le pasan al verificador (salen del
    contenido de `src/` y cambian su línea de órdenes), el árbol sucio y la identidad del binario
    de Catala. Un árbol sucio entra en la clave para que un registro de un commit limpio no se
    reutilice sobre ficheros que ya no son los de ese commit.
    """
    payload = {
        "state_version": STATE_VERSION,
        "scope": ref.scope,
        "module": ref.module,
        "path": ref.path,
        "commit": commit,
        "verifier_sha256": verifier_sha256,
        "toolchain": toolchain,
        "dependencies": dependencies,
        "options": {"strict": True},
        "inputs": inputs or {},
    }
    return sha256_bytes(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode())


# ---------------------------------------------------------------------------------------------
# 3. Ejecución de un scope: comando, timeout y clasificación del resultado
# ---------------------------------------------------------------------------------------------


class ToolError(RuntimeError):
    """Falta una pieza del entorno (registro, verificador, estado legible…)."""


@dataclasses.dataclass
class RunnerOptions:
    root: Path
    out: Path
    verifier: Path
    python: str
    catala: str | None
    use_slot: bool
    scope_timeout: int
    workers: int
    quiet: bool
    include_dirs: list[str] = dataclasses.field(default_factory=list)


def verifier_command(options: RunnerOptions, ref: ScopeRef) -> list[str]:
    command = [
        options.python,
        str(options.verifier),
        "--scope",
        ref.scope,
        "--json",
        "--strict",
    ]
    if options.catala:
        command.extend(["--catala", options.catala])
    for directory in options.include_dirs:
        command.extend(["--include-dir", directory])
    command.append(ref.path)
    if options.use_slot:
        command = [str(CLERK_SLOT), *command]
    return command


def finding_status(finding: dict) -> str:
    """Estado del runner que implica un hallazgo concreto del verificador.

    Cada cajón dice **qué evidencia** hay, no solo cuánta gravedad: `reproduced` es una ejecución
    del runtime, `diagnosed` es un aviso del compilador, `unsupported` es una condición fuera del
    fragmento y `symbolic` es un testigo simbólico sin replay. Meter los tres últimos en
    `unknown` —o, peor, contar el diagnóstico como `reproduced`— hacía que el resumen dijera
    «82 scopes reproducidos» cuando 81 solo tenían un aviso de tipo.
    """
    status = str(finding.get("status") or "")
    kind = str(finding.get("kind") or "")
    if status == "no_violation_found":
        return "clean"
    if status == "mismatch":
        return "mismatch"
    if status == "reproduced":
        return "reproduced"
    if status == "diagnosed" or kind in DIAGNOSTIC_KINDS:
        return "diagnosed"
    if kind == "unsupported" or status == "unsupported":
        return "unsupported"
    if status in ERROR_STATUSES:
        return "error"
    if status == "unknown":
        return "unknown"
    if status in SYMBOLIC_STATUSES:
        return "symbolic"
    if status == "sat":
        # Testigo simbólico sin reproducción: es señal, no hecho del runtime.
        return "symbolic"
    return "unknown"  # cualquier estado nuevo del verificador: no se presume verde


def classify(findings: Sequence[dict]) -> str:
    """Estado de un *scope* a partir de sus hallazgos; el peor manda."""
    status = "clean"
    for finding in findings:
        candidate = finding_status(finding)
        if STATUS_RANK[candidate] > STATUS_RANK[status]:
            status = candidate
    return status


def sanitize(value: Any, root: Path) -> Any:
    """Quita rutas absolutas del informe: nada de datos del entorno ni de clientes."""
    replacements = [(str(root), "<root>"), (str(Path.home()), "<home>")]
    if isinstance(value, str):
        for needle, token in replacements:
            value = value.replace(needle, token)
        return value
    if isinstance(value, list):
        return [sanitize(item, root) for item in value]
    if isinstance(value, dict):
        return {sanitize(key, root): sanitize(item, root) for key, item in value.items()}
    return value


def tail(text: str, lines: int = 5) -> list[str]:
    return [line for line in text.strip().splitlines() if line.strip()][-lines:]


class ScopeRunner:
    """Lanza un verificador por *scope*, con timeout propio y sin dejar hijos vivos."""

    def __init__(self, options: RunnerOptions, verifier_sha256: str, toolchain: dict[str, str]):
        self.options = options
        self.verifier_sha256 = verifier_sha256
        self.toolchain = toolchain
        self._lock = threading.Lock()
        self._active: set[int] = set()
        self._stopping = False

    def stop(self) -> None:
        with self._lock:
            self._stopping = True
            pids = list(self._active)
        for pid in pids:
            _kill_group(pid)

    def run(self, ref: ScopeRef, key: str, commit: str) -> dict:
        started = time.monotonic()
        command = verifier_command(self.options, ref)
        record = {
            "state_version": STATE_VERSION,
            "scope": ref.id,
            "scope_name": ref.scope,
            "module": ref.module,
            "path": ref.path,
            "group": ref.group,
            "target": ref.target,
            "cache_key": key,
            "commit": commit,
            "verifier_sha256": self.verifier_sha256,
            "toolchain": self.toolchain,
            "status": "error",
            "reason": "",
            "exit_code": None,
            "duration_ms": 0,
            "findings": [],
            "finding_counts": {},
            "stderr_tail": [],
            "finished_at": utc_now(),
        }
        try:
            stdout, stderr, code, timed_out = self._communicate(command, ref)
        except OSError as exc:
            record["reason"] = "spawn_failed"
            record["stderr_tail"] = [sanitize(f"{type(exc).__name__}: {exc}", self.options.root)]
            record["duration_ms"] = int((time.monotonic() - started) * 1000)
            return record

        record["exit_code"] = code
        record["duration_ms"] = int((time.monotonic() - started) * 1000)
        record["stderr_tail"] = sanitize(tail(stderr), self.options.root)
        if timed_out:
            record["reason"] = "timeout"
            record["status"] = "error"
            return record
        if code not in (0, 1):
            record["reason"] = f"exit_{code}"
            record["status"] = "error"
            return record
        try:
            payload = json.loads(stdout)
        except json.JSONDecodeError:
            record["reason"] = "unparsable_json"
            record["status"] = "error"
            return record
        findings = payload.get("findings") if isinstance(payload, dict) else None
        if not isinstance(findings, list):
            record["reason"] = "unexpected_json"
            record["status"] = "error"
            return record
        record["findings"] = sanitize(findings, self.options.root)
        record["finding_counts"] = count_findings(findings)
        record["status"] = classify(findings)
        if record["status"] == "clean" and code != 0:
            record["status"] = "unknown"
            record["reason"] = "findings_without_blocking"
        return record

    def _communicate(self, command: Sequence[str], ref: ScopeRef) -> tuple[str, str, int, bool]:
        process = subprocess.Popen(
            list(command),
            cwd=str(self.options.root),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            start_new_session=True,
        )
        with self._lock:
            self._active.add(process.pid)
            stopping = self._stopping
        if stopping:
            _kill_group(process.pid)
        timed_out = False
        try:
            stdout, stderr = process.communicate(timeout=self.options.scope_timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            _kill_group(process.pid)
            stdout, stderr = process.communicate()
        finally:
            with self._lock:
                self._active.discard(process.pid)
        return stdout or "", stderr or "", int(process.returncode or 0), timed_out


def _kill_group(pid: int) -> None:
    try:
        os.killpg(os.getpgid(pid), signal.SIGKILL)
    except (ProcessLookupError, PermissionError, OSError):
        try:
            os.kill(pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError, OSError):
            pass


def count_findings(findings: Sequence[dict]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for finding in findings:
        key = f"{finding.get('kind') or '?'}:{finding.get('status') or '?'}"
        counts[key] = counts.get(key, 0) + 1
    return dict(sorted(counts.items()))


# ---------------------------------------------------------------------------------------------
# 4. Estado reanudable: JSONL con un registro por scope
# ---------------------------------------------------------------------------------------------


def utc_now() -> str:
    return _datetime.datetime.now(_datetime.timezone.utc).replace(microsecond=0).isoformat()


def record_problem(record: dict) -> str | None:
    """Qué le falta a un registro del estado para poder reutilizarse, o `None` si está entero.

    Un `status` ausente o unos `findings` que no son lista de objetos hacían caer el barrido con
    `KeyError`/`AttributeError` **después** de haber consumido el estado y **antes** de escribir el
    resumen, con salida 1 indistinguible de «barrido terminado con hallazgos».
    """
    if not isinstance(record.get("status"), str) or not record["status"]:
        return "sin_estado"
    if record["status"] not in STATUS_RANK:
        return "estado_desconocido"
    findings = record.get("findings")
    if not isinstance(findings, list):
        return "hallazgos_no_lista"
    for finding in findings:
        if not isinstance(finding, dict):
            return "hallazgo_no_objeto"
        if not isinstance(finding.get("kind"), str) or not isinstance(
            finding.get("status"), str
        ):
            return "hallazgo_incompleto"
    if record["status"] != "clean" and not findings:
        return "estado_sin_hallazgos"
    for key in ("module", "group", "path"):
        if not isinstance(record.get(key), str):
            return f"sin_{key}"
    return None


class State:
    """Estado append-only en JSONL; la última línea de un *scope* es la que manda."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.records: dict[str, dict] = {}
        self.discarded = {}
        self.repaired_tail = False
        self.reused = 0
        self._append_lock = threading.Lock()

    #: Razones por las que un registro del estado se descarta al reanudar. Se informan en el
    #: resumen: un registro descartado es cobertura que hay que volver a pagar, no un cero.
    discarded: dict[str, int]

    def load(self) -> None:
        if not self.path.is_file():
            return
        raw_lines = self.path.read_text(encoding="utf-8").splitlines()
        # Una línea en blanco al final es lo normal tras un `append` con `\n`: no convierte el
        # último registro en «corrupto en medio».
        while raw_lines and not raw_lines[-1].strip():
            raw_lines.pop()
        for number, line in enumerate(raw_lines, start=1):
            if not line.strip():
                self.discarded["linea_vacia"] = self.discarded.get("linea_vacia", 0) + 1
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                if number == len(raw_lines):  # corte a mitad de escritura: se descarta
                    self.repaired_tail = True
                    continue
                raise ToolError(
                    f"estado corrupto en {self.path.name}, línea {number}: no es JSON"
                )
            if not isinstance(record, dict):
                self.discarded["registro_no_objeto"] = (
                    self.discarded.get("registro_no_objeto", 0) + 1
                )
                continue
            if record.get("kind") == "state_header":
                continue
            if record.get("state_version") != STATE_VERSION:
                # La versión está en la clave de caché, así que un registro viejo no se
                # reutilizaría igualmente: abortar el barrido entero solo costaba trabajo.
                self.discarded["version"] = self.discarded.get("version", 0) + 1
                continue
            reason = record_problem(record)
            if reason is not None:
                self.discarded[reason] = self.discarded.get(reason, 0) + 1
                continue
            scope = record.get("scope")
            if isinstance(scope, str) and scope:
                self.records[scope] = record

    def reset(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8") as handle:
            handle.write(
                json.dumps({"kind": "state_header", "state_version": STATE_VERSION}) + "\n"
            )
        self.records = {}

    def append(self, record: dict) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        line = json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n"
        with self._append_lock:
            with self.path.open("a", encoding="utf-8") as handle:
                handle.write(line)
                handle.flush()
                os.fsync(handle.fileno())
            self.records[record["scope"]] = record


def locked_state(path: Path, use_lock: bool) -> Any:
    """`flock` del fichero de estado: dos barridos no comparten estado ni se pisan."""
    if not use_lock:
        return None
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.parent / LOCK_FILE
    handle = lock_path.open("w")
    try:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        handle.close()
        raise ToolError(
            "otro barrido simbólico mantiene el bloqueo de este directorio de estado "
            f"({lock_path.name}); espera a que termine"
        )
    return handle


# ---------------------------------------------------------------------------------------------
# 5. Plan, ejecución y resumen
# ---------------------------------------------------------------------------------------------


def select_groups(scopes: Sequence[ScopeRef], groups: Sequence[str]) -> list[ScopeRef]:
    if not groups:
        return list(scopes)
    prefixes = {group.strip() for group in groups if group.strip()}
    known = sorted({ref.group for ref in scopes})
    unknown = sorted(prefixes - set(known))
    if unknown:
        raise ToolError(
            "grupo(s) desconocido(s): " + ", ".join(unknown) + "; disponibles: " + ", ".join(known)
        )
    return [ref for ref in scopes if ref.group in prefixes]


def not_analyzed(
    discovery: Discovery, selected: set[str], analyzed: set[str], limit_reached: bool, aborted: bool
) -> list[dict]:
    pending: list[dict] = []
    for ref in discovery.scopes:
        if ref.id in analyzed:
            continue
        if ref.id not in selected:
            reason = "group_not_selected"
        elif aborted:
            reason = "aborted"
        elif limit_reached:
            reason = "limit"
        else:
            reason = "pending"
        pending.append({"scope": ref.id, "module": ref.module, "group": ref.group, "reason": reason})
    return pending


def root_cause_groups(records: Iterable[dict]) -> list[dict]:
    """Agrupa hallazgos y errores por su causa raíz textual, no por *scope*."""
    groups: dict[str, dict] = {}
    for record in records:
        payloads: list[dict] = []
        if record.get("status") == "error":
            signature = " | ".join(record.get("stderr_tail") or [])
            payloads.append(
                {
                    "type": "error",
                    "reason": record.get("reason") or "",
                    "signature": _normalize(signature) or "(sin salida)",
                }
            )
        else:
            for finding in record.get("findings") or []:
                condition = _normalize(finding.get("condition") or "")
                detail = _normalize(finding.get("detail") or "")
                payloads.append(
                    {
                        "type": "finding",
                        "kind": finding.get("kind") or "",
                        "status": finding.get("status") or "",
                        "condition": condition,
                        "detail": detail,
                        # Los avisos del compilador no traen condición ni detalle: sin el
                        # fichero, cientos de avisos de módulos distintos caerían en un solo
                        # grupo y la causa raíz dejaría de orientar.
                        "files": _finding_files(finding) if not condition and not detail else [],
                    }
                )
        for payload in payloads:
            key = sha256_bytes(
                json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
            )
            group = groups.get(key)
            if group is None:
                group = {
                    "key": key[:16],
                    "type": payload["type"],
                    **{name: value for name, value in payload.items() if name != "type"},
                    "findings": 0,
                    "scopes": [],
                    "positions": [],
                }
                if payload["type"] == "finding":
                    group["witness"] = _first_witness(record, payload)
                groups[key] = group
            group["findings"] += 1
            if record["scope"] not in group["scopes"]:
                group["scopes"].append(record["scope"])
            for position in _finding_positions(record, payload):
                if position not in group["positions"]:
                    group["positions"].append(position)
    ordered = sorted(
        groups.values(),
        key=lambda item: (
            -item["findings"],
            item["type"],
            item.get("kind") or "",
            item.get("status") or item.get("reason") or "",
            item.get("condition") or "",
            item.get("signature") or "",
            ",".join(item.get("files") or []),
        ),
    )
    for group in ordered:
        group["scopes"].sort()
        group["positions"] = sorted(group["positions"])[:5]
        group["scopes_count"] = len(group["scopes"])
        group["sample_scopes"] = group["scopes"][:10]
    return ordered


def _normalize(text: str) -> str:
    return " ".join(str(text).split())


def _files_match(finding: dict, payload: dict) -> bool:
    """El fichero solo distingue grupos cuando el hallazgo no trae texto propio."""
    if payload.get("condition") or payload.get("detail"):
        return True
    return _finding_files(finding) == payload.get("files")


def _finding_files(finding: dict) -> list[str]:
    return sorted(
        {
            str(position.get("file"))
            for position in finding.get("positions") or []
            if position.get("file")
        }
    )


def _first_witness(record: dict, payload: dict) -> Any:
    for finding in record.get("findings") or []:
        if (
            (finding.get("kind") or "") == payload.get("kind")
            and (finding.get("status") or "") == payload.get("status")
            and _normalize(finding.get("condition") or "") == payload.get("condition")
            and _normalize(finding.get("detail") or "") == payload.get("detail")
            and _files_match(finding, payload)
        ):
            return finding.get("witness")
    return None


def _finding_positions(record: dict, payload: dict) -> list[str]:
    positions: list[str] = []
    for finding in record.get("findings") or []:
        if payload.get("type") != "finding":
            continue
        if (
            (finding.get("kind") or "") != payload.get("kind")
            or (finding.get("status") or "") != payload.get("status")
            or _normalize(finding.get("condition") or "") != payload.get("condition")
            or _normalize(finding.get("detail") or "") != payload.get("detail")
            or not _files_match(finding, payload)
        ):
            continue
        for position in finding.get("positions") or []:
            file_ = position.get("file") or "?"
            line = position.get("line")
            positions.append(f"{file_}:{line}")
    return positions


def build_summary(
    *,
    discovery: Discovery,
    records: dict[str, dict],
    selected: set[str],
    pending: list[dict],
    options: RunnerOptions,
    commit: str,
    dirty: bool,
    verifier_sha256: str,
    toolchain: dict[str, str],
    started_at: str,
    duration_s: float,
    state: State,
    groups: Sequence[str],
) -> dict:
    analyzed = [record for record in records.values() if record["scope"] in selected]
    analyzed.sort(key=lambda record: (record["group"], record["path"], record["scope"]))
    status_counts: dict[str, int] = {name: 0 for name in STATUS_RANK}
    for record in analyzed:
        status_counts[record["status"]] = status_counts.get(record["status"], 0) + 1
    findings_by_kind: dict[str, int] = {}
    findings_by_status: dict[str, int] = {}
    diagnostics_by_kind: dict[str, int] = {}
    errors_by_reason: dict[str, int] = {}
    total_findings = 0
    for record in analyzed:
        if record["status"] == "error":
            reason = record.get("reason") or "unknown"
            errors_by_reason[reason] = errors_by_reason.get(reason, 0) + 1
        seen: set[str] = set()
        for finding in record.get("findings") or []:
            kind = str(finding.get("kind") or "?")
            fstatus = str(finding.get("status") or "?")
            # Dos hallazgos idénticos en el mismo scope son el mismo defecto, no dos: contarlos
            # dos veces inflaba el total sin añadir evidencia.
            fingerprint = json.dumps(finding, ensure_ascii=False, sort_keys=True)
            if fingerprint in seen:
                continue
            seen.add(fingerprint)
            total_findings += 1
            findings_by_kind[kind] = findings_by_kind.get(kind, 0) + 1
            findings_by_status[fstatus] = findings_by_status.get(fstatus, 0) + 1
            if finding_status(finding) == "diagnosed":
                diagnostics_by_kind[kind] = diagnostics_by_kind.get(kind, 0) + 1

    pending_by_reason: dict[str, int] = {}
    for item in pending:
        pending_by_reason[item["reason"]] = pending_by_reason.get(item["reason"], 0) + 1
    skipped_by_reason: dict[str, int] = {}
    for item in discovery.skipped:
        skipped_by_reason[item["reason"]] = skipped_by_reason.get(item["reason"], 0) + 1

    complete = not pending
    summary = {
        "tool": {
            "name": "scan_symbolic",
            "state_version": STATE_VERSION,
            "verifier": {
                "path": _relative_or_name(options.verifier, options.root),
                "sha256": verifier_sha256,
            },
        },
        "run": {
            "commit": commit,
            "commit_short": commit[:12],
            "dirty": dirty,
            "branch": git_output(options.root, "rev-parse", "--abbrev-ref", "HEAD") or "no-git",
            "started_at": started_at,
            "finished_at": utc_now(),
            "duration_s": round(duration_s, 1),
            "scope_time_s": round(
                sum(record.get("duration_ms") or 0 for record in analyzed) / 1000, 1
            ),
            "complete": complete,
            "groups": list(groups),
            "concurrency": options.workers,
            "scope_timeout_s": options.scope_timeout,
            "slot_wrapper": options.use_slot,
            "toolchain": toolchain,
            "include_dirs": sorted(options.include_dirs),
            "verifier_command": [
                "<python>",
                _relative_or_name(options.verifier, options.root),
                "--scope",
                "<scope>",
                "--json",
                "--strict",
                *(
                    ["--include-dir", "<dir>"]
                    if options.include_dirs
                    else []
                ),
                "<module>",
            ],
        },
        "counts": {
            "modules": {
                "discovered": len(discovery.modules),
                "registered": len(set(discovery.registry) & set(discovery.modules)),
                "unregistered": len(set(discovery.modules) - set(discovery.registry)),
                "missing_file": len(set(discovery.registry) - set(discovery.modules)),
            },
            "scopes": {
                "discovered": sum(len(module.scopes) for module in discovery.modules.values()),
                "eligible": len(discovery.scopes),
                "eligible_selected": sum(1 for ref in discovery.scopes if ref.id in selected),
                "analyzed": len(analyzed),
                "not_analyzed": len(pending),
                "skipped": len(discovery.skipped),
                "reused_from_state": state.reused,
            },
            "status": status_counts,
            "findings": {
                "total": total_findings,
                "by_kind": dict(sorted(findings_by_kind.items())),
                "by_status": dict(sorted(findings_by_status.items())),
            },
            # Diagnósticos del compilador, separados de los conflictos que ejecutó el runtime.
            "diagnostics": {
                "total": sum(diagnostics_by_kind.values()),
                "by_kind": dict(sorted(diagnostics_by_kind.items())),
            },
            "state_discarded": dict(sorted(state.discarded.items())),
            "errors_by_reason": dict(sorted(errors_by_reason.items())),
            "not_analyzed_by_reason": dict(sorted(pending_by_reason.items())),
            "skipped_by_reason": dict(sorted(skipped_by_reason.items())),
        },
        "discovery": {
            "problems": discovery.problems,
            "index_drift": discovery.drift,
            "skipped": discovery.skipped,
        },
        "coverage": {
            "eligible": [ref.id for ref in discovery.scopes],
            "analyzed": [record["scope"] for record in analyzed],
            "not_analyzed": pending,
        },
        "root_cause_groups": root_cause_groups(analyzed),
        "scopes": [
            {
                "scope": record["scope"],
                "module": record["module"],
                "group": record["group"],
                "path": record["path"],
                "status": record["status"],
                "reason": record.get("reason") or "",
                "exit_code": record.get("exit_code"),
                "duration_ms": record.get("duration_ms"),
                "cache_key": record.get("cache_key"),
                "finding_counts": record.get("finding_counts") or {},
                "stderr_tail": record.get("stderr_tail") or [],
                "findings": record.get("findings") or [],
            }
            for record in analyzed
        ],
    }
    return summary


def compact_summary(summary: dict) -> dict:
    """Vista para stdout: lo justo para saber si hubo verde, sin el detalle completo."""
    coverage = summary["coverage"]
    compact = {
        "tool": summary["tool"],
        "run": summary["run"],
        "counts": summary["counts"],
        "discovery": summary["discovery"],
        "coverage": {
            "eligible_count": len(coverage["eligible"]),
            "analyzed_count": len(coverage["analyzed"]),
            "not_analyzed": [
                {"scope": item["scope"], "reason": item["reason"]}
                for item in coverage["not_analyzed"]
            ],
        },
        "root_cause_groups": summary["root_cause_groups"],
        "detail": f"hallazgos y testigos completos en {SUMMARY_FILE}",
    }
    return compact


def _relative_or_name(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.name


# ---------------------------------------------------------------------------------------------
# 6. Punto de entrada
# ---------------------------------------------------------------------------------------------


def include_dirs_of(root: Path) -> list[str]:
    """Directorios de módulos bajo `src/`, como los recorre `clerk` (`include_dirs`)."""
    source = root / "src"
    if not source.is_dir():
        return [root.as_posix()]
    return sorted(
        {
            path.parent.relative_to(root).as_posix()
            for path in source.rglob("*.catala_en.md")
            if path.is_file()
        }
    )


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Barrido completo de verificación simbólica sobre los módulos de src/."
    )
    parser.add_argument("--root", type=Path, help="raíz del repositorio (por defecto, esta)")
    parser.add_argument("--out", type=Path, help=f"directorio de estado y resumen ({DEFAULT_OUT})")
    parser.add_argument(
        "--group",
        action="append",
        default=[],
        metavar="GRUPO",
        help="restringe el barrido a un grupo (repetible); deja el resto como no analizado",
    )
    parser.add_argument(
        "--limit", type=int, default=0, help="máximo de scopes lanzados en esta ejecución"
    )
    parser.add_argument(
        "--max-workers",
        type=int,
        default=DEFAULT_WORKERS,
        help=f"scopes en paralelo (1 o 2; por defecto {DEFAULT_WORKERS})",
    )
    parser.add_argument(
        "--scope-timeout",
        type=int,
        default=DEFAULT_SCOPE_TIMEOUT,
        help="segundos máximos por scope (por defecto %(default)s)",
    )
    parser.add_argument("--resume", action="store_true", help="reutiliza el estado compatible")
    parser.add_argument(
        "--no-cache", action="store_true", help="ignora el estado y vuelve a analizar todo"
    )
    parser.add_argument("--verifier", type=Path, help=f"verificador ({VERIFIER.name})")
    parser.add_argument("--python", default=sys.executable, help="intérprete del verificador")
    parser.add_argument("--catala", help="binario `catala` (por defecto, PATH)")
    parser.add_argument(
        "--no-slot", action="store_true", help="no envuelve el verificador en clerk_slot.sh"
    )
    parser.add_argument(
        "--no-lock", action="store_true", help="no toma el bloqueo del directorio de estado"
    )
    parser.add_argument("--quiet", action="store_true", help="sin progreso por stderr")
    parser.add_argument("--list", action="store_true", help="solo inventario y plan, sin analizar")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    root = (args.root or SCRIPTS_DIR.parent).resolve()
    options = RunnerOptions(
        root=root,
        out=(args.out or (root / DEFAULT_OUT)).resolve(),
        verifier=(args.verifier or VERIFIER).resolve(),
        python=args.python,
        catala=args.catala,
        use_slot=not args.no_slot,
        scope_timeout=args.scope_timeout,
        workers=args.max_workers,
        quiet=args.quiet,
        include_dirs=include_dirs_of(root),
    )

    if options.workers < 1 or options.workers > MAX_WORKERS_CAP:
        print(
            f"scan_symbolic: --max-workers debe estar entre 1 y {MAX_WORKERS_CAP} "
            "(concurrencia conservadora: no se satura el host)",
            file=sys.stderr,
        )
        return EXIT_TOOL_ERROR
    if options.scope_timeout < 1:
        print("scan_symbolic: --scope-timeout debe ser positivo", file=sys.stderr)
        return EXIT_TOOL_ERROR
    if args.limit < 0:
        print("scan_symbolic: --limit no puede ser negativo", file=sys.stderr)
        return EXIT_TOOL_ERROR
    if not options.verifier.is_file():
        print(f"scan_symbolic: no existe el verificador {options.verifier}", file=sys.stderr)
        return EXIT_TOOL_ERROR
    if options.use_slot and not CLERK_SLOT.is_file():
        print(
            f"scan_symbolic: falta {CLERK_SLOT.name}; usa --no-slot solo si sobran plazas",
            file=sys.stderr,
        )
        return EXIT_TOOL_ERROR

    try:
        discovery = discover(root)
        selected_refs = select_groups(discovery.scopes, args.group)
    except (ToolError, OSError, tomllib.TOMLDecodeError) as exc:
        print(f"scan_symbolic: {exc}", file=sys.stderr)
        return EXIT_TOOL_ERROR

    selected = {ref.id for ref in selected_refs}
    verifier_sha256 = sha256_file(options.verifier)
    toolchain = {
        "catala": catala_version(options.catala),
        "catala_binary_sha256": catala_binary_sha256(options.catala),
        "python": platform.python_version(),
    }
    commit = git_commit(root)
    dirty = git_dirty(root)

    if args.list:
        print(
            json.dumps(
                {
                    "commit": commit,
                    "dirty": dirty,
                    "counts": discovery.counts(),
                    "groups": {
                        label: {
                            "scopes": sum(
                                1 for ref in discovery.scopes if ref.group == label
                            ),
                            "description": group_description(label),
                        }
                        for label in sorted({ref.group for ref in discovery.scopes})
                    },
                    "problems": discovery.problems,
                    "index_drift": discovery.drift,
                    "skipped": discovery.skipped,
                },
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            )
        )
        return EXIT_OK

    options.out.mkdir(parents=True, exist_ok=True)
    state = State(options.out / STATE_FILE)
    try:
        lock = locked_state(options.out / STATE_FILE, use_lock=not args.no_lock)
    except ToolError as exc:
        print(f"scan_symbolic: {exc}", file=sys.stderr)
        return EXIT_TOOL_ERROR
    try:
        if args.resume and not args.no_cache:
            state.load()
            if state.repaired_tail:
                print(
                    "scan_symbolic: última línea del estado a medias; se descarta",
                    file=sys.stderr,
                )
        else:
            state.reset()

        dependencies: dict[str, str] = {}
        keys: dict[str, str] = {}
        for ref in selected_refs:
            if ref.module not in dependencies:
                dependencies[ref.module] = dependency_fingerprint(
                    root, ref.module, discovery.modules
                )
            keys[ref.id] = cache_key(
                ref,
                commit=commit,
                verifier_sha256=verifier_sha256,
                toolchain=toolchain,
                dependencies=dependencies[ref.module],
                inputs={
                    "include_dirs": sorted(options.include_dirs),
                    "catala": options.catala or "PATH",
                    "dirty": dirty,
                    "strict": True,
                },
            )

        to_run: list[ScopeRef] = []
        for ref in selected_refs:
            record = state.records.get(ref.id)
            reusable = (
                record is not None
                and record.get("cache_key") == keys[ref.id]
                and record.get("status") != "error"
            )
            if reusable:
                state.reused += 1
                continue
            if args.limit and len(to_run) >= args.limit:
                continue
            to_run.append(ref)

        if not options.quiet:
            print(
                f"scan_symbolic: {len(discovery.scopes)} scopes elegibles, "
                f"{len(selected_refs)} seleccionados, {len(to_run)} a analizar "
                f"(commit {commit[:12]}, catálogo {toolchain['catala']}, "
                f"{options.workers} en paralelo)",
                file=sys.stderr,
            )

        runner = ScopeRunner(options, verifier_sha256, toolchain)
        started_at = utc_now()
        started = time.monotonic()
        completed = 0
        aborted = False

        def handle(ref: ScopeRef, record: dict) -> None:
            nonlocal completed
            state.append(record)
            completed += 1
            if not options.quiet:
                suffix = f" ({record['finding_counts']})" if record["finding_counts"] else ""
                print(
                    f"[{completed}/{len(to_run)}] {ref.id} → {record['status']}"
                    f"{suffix} {record['duration_ms']} ms",
                    file=sys.stderr,
                )

        try:
            if options.workers == 1:
                for ref in to_run:
                    handle(ref, runner.run(ref, keys[ref.id], commit))
            else:
                with concurrent.futures.ThreadPoolExecutor(
                    max_workers=options.workers
                ) as executor:
                    futures = {
                        executor.submit(runner.run, ref, keys[ref.id], commit): ref
                        for ref in to_run
                    }
                    for future in concurrent.futures.as_completed(futures):
                        ref = futures[future]
                        handle(ref, future.result())
        except KeyboardInterrupt:
            aborted = True
            runner.stop()
            print("scan_symbolic: interrumpido; el estado queda reanudable", file=sys.stderr)

        duration = time.monotonic() - started
        analyzed_ids = {
            scope
            for scope, record in state.records.items()
            if scope in selected and record.get("cache_key") == keys.get(scope)
        }
        pending = not_analyzed(
            discovery,
            selected,
            analyzed_ids,
            limit_reached=bool(args.limit) and len(to_run) >= args.limit,
            aborted=aborted,
        )
        summary = build_summary(
            discovery=discovery,
            records={scope: state.records[scope] for scope in analyzed_ids},
            selected=selected,
            pending=pending,
            options=options,
            commit=commit,
            dirty=dirty,
            verifier_sha256=verifier_sha256,
            toolchain=toolchain,
            started_at=started_at,
            duration_s=duration,
            state=state,
            groups=args.group,
        )
        summary_path = options.out / SUMMARY_FILE
        summary_path.write_text(
            json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        # stdout lleva el resumen (contabilidad, grupos y scopes sin analizar, sin el detalle
        # *scope* a *scope*); el fichero conserva hallazgos y testigos completos.
        print(json.dumps(compact_summary(summary), ensure_ascii=False, indent=2, sort_keys=True))
    except (ToolError, OSError) as exc:
        print(f"scan_symbolic: {exc}", file=sys.stderr)
        return EXIT_TOOL_ERROR
    finally:
        if lock is not None:
            fcntl.flock(lock.fileno(), fcntl.LOCK_UN)
            lock.close()

    status = summary["counts"]["status"]
    if not summary["run"]["complete"]:
        if not options.quiet:
            print(
                "scan_symbolic: cobertura incompleta; el resumen NO es un verde "
                f"({len(summary['coverage']['not_analyzed'])} scopes sin analizar)",
                file=sys.stderr,
            )
        return EXIT_PARTIAL
    if status["error"]:
        # Si no se salvó ni un scope, el fallo es del entorno, no un hallazgo del modelo.
        analyzed = summary["counts"]["scopes"]["analyzed"]
        if analyzed and status["error"] == analyzed:
            return EXIT_TOOL_ERROR
        return EXIT_FINDINGS
    if status["clean"] != summary["counts"]["scopes"]["analyzed"]:
        return EXIT_FINDINGS
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
