#!/usr/bin/env python3
"""Plan nocturno en **DAG** sobre el pipeline versionado (no un supervisor aparte).

Qué aporta y qué reutiliza
--------------------------
La cola por tareas (`wave2c_scheduler.py tasks run`) sabe lanzar agentes en worktrees aislados,
sondear sus hilos y clasificar su estado, pero no tiene deadline, ni raíces independientes que se
llenen en paralelo, ni el par auditoría/corrección por entrega. Este módulo **no reescribe** nada de
eso: reutiliza

- `wave2c_scheduler.T3PoolRunner` (`t3 thread start` sin `--wait`, con `--worktree/--branch`) para
  lanzar, y `wave2c_scheduler.classify_thread` para leer el estado de un hilo;
- `run_wave2_queue` para el proveedor/modelo por defecto de `dev-machine`, `ROOT`, `TARGET_DIR`,
  `AgentRun`, `thread_id_of`, `worktree_path_of` y `executor`;
- el semáforo de compilación `scripts/clerk_slot.sh`, que los prompts exigen.

Encima se añade lo que falta para una noche: plan en JSON con deadline absoluto, cuatro raíces
independientes que se rellenan por huecos en cada tick, tope de lanzamientos y de correcciones,
verificación de `runtimeMode` antes de contar un lanzamiento, veredicto estructurado del auditor y
estado persistente fuera de git (`_target/night_dag/`, que ya está en `.gitignore`).

El plan de una noche es **dato**, no código: los prompts de los agentes salen del fichero de plan y
de la salida de los agentes solo se leen campos con esquema fijo (`verdict`, SHA de 40 hex, rutas y
hallazgos saneados). Nada de lo que devuelve un agente se ejecuta.

Modo continuo
-------------
`run` exige un final: el `deadline` del plan (`--until` puede acortarlo, nunca alargarlo) o, si el
plan no lo trae, `--until`/`--max-hours`. No hay ejecución indefinida por omisión: prolongar la noche
es una decisión explícita de quien llama.

Uso
---
    python3 scripts/night_dag.py check   --plan <plan.json>
    python3 scripts/night_dag.py tick    --plan <plan.json> [--dry-run]
    python3 scripts/night_dag.py status  --plan <plan.json>
    python3 scripts/night_dag.py migrate --plan <plan.json> --from <state-antiguo.json>
    python3 scripts/night_dag.py run     --plan <plan.json> [--until <iso>] [--max-hours N]
"""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import re
import shutil
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Mapping, Protocol, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_wave2_queue as rq  # noqa: E402  (proveedor/modelo, ROOT, TARGET_DIR, executor)
import wave2c_scheduler as sched  # noqa: E402  (T3PoolRunner, classify_thread, ThreadStatus)

ROOT = rq.ROOT
PLAN_VERSION = 1
# `_target/` está en `.gitignore`: el estado de una noche no entra en git.
DEFAULT_STATE_DIR = rq.TARGET_DIR / "night_dag"

ACTIVE_STATES = ("running", "starting", "queued", "pending", "preparing", "working", "busy", "waiting")
BUSY_STATES = ("running", "starting", "queued", "pending", "preparing", "working", "busy")
FAILED_STATES = ("failed", "error", "errored", "interrupted", "cancelled", "canceled")
RATE_RE = re.compile(r"\b429\b|rate[ _-]?limit|too many requests|quota|overloaded|capacity", re.IGNORECASE)
SHA_RE = re.compile(r"\b[0-9a-f]{40}\b")
VERDICTS = ("PASS", "BLOCK")
STOP_STATES = ("VERIFIED", "BLOCKED", "BLOCKED_NO_PR", "BLOCKED_UNVERIFIED", "BLOCKED_LAUNCH",
               "BLOCKED_MODE", "DELIVERED_NO_PR", "STALLED", "AUDITED_PASS", "AUDITED_BLOCK",
               "FIX_DELIVERED", "REVIEW_PASS", "REVIEW_BLOCK", "REVIEW_STALE",
               "INTEGRATION_PR_READY", "INTEGRATION_NO_PR")
# Un trabajo verificado (o bloqueado) no vuelve atrás: el hecho queda escrito con su SHA exacto.
MONOTONIC_WORK = ("VERIFIED", "BLOCKED", "BLOCKED_NO_PR", "BLOCKED_UNVERIFIED", "BLOCKED_LAUNCH",
                  "BLOCKED_MODE", "DELIVERED_NO_PR", "STALLED")
EXTERNAL_KINDS = ("review", "integration", "review_fix")
MAX_FINDINGS = 8
MAX_FINDING_CHARS = 160
CLEAN_FINDING_RE = re.compile(r"[^0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ .,;:()/%§#\-+]")


# ---------------------------------------------------------------------------------------------
# Tiempo y saneado
# ---------------------------------------------------------------------------------------------


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def iso(moment: datetime) -> str:
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso(text: str) -> datetime:
    moment = datetime.fromisoformat(text)
    if moment.tzinfo is None:
        raise ValueError(f"fecha sin zona horaria: {text!r}")
    return moment


def local_text(moment: datetime) -> str:
    return moment.astimezone().strftime("%Y-%m-%d %H:%M %Z")


def one_line(text: object, limit: int = 400) -> str:
    return " ".join(str(text or "").split())[:limit]


def sanitize_findings(items: Sequence[object]) -> list[str]:
    """Los hallazgos del auditor se inyectan como **datos**: sin markdown ni saltos de línea."""
    clean: list[str] = []
    for item in list(items)[:MAX_FINDINGS]:
        flat = CLEAN_FINDING_RE.sub("", " ".join(str(item or "").split()))[:MAX_FINDING_CHARS].strip()
        if flat:
            clean.append(flat)
    return clean


# ---------------------------------------------------------------------------------------------
# Plan
# ---------------------------------------------------------------------------------------------


class PlanError(ValueError):
    """El plan no cumple el esquema: se falla antes de lanzar nada."""


def load_plan(path: Path) -> dict:
    plan = json.loads(Path(path).read_text(encoding="utf-8"))
    problems = plan_problems(plan)
    if problems:
        raise PlanError("; ".join(problems))
    return plan


def plan_problems(plan: Mapping[str, Any]) -> list[str]:
    problems: list[str] = []
    if int(plan.get("version", 0)) != PLAN_VERSION:
        problems.append(f"version distinta de {PLAN_VERSION}")
    mode = str(plan.get("mode", "window"))
    if mode not in ("window", "continuous"):
        problems.append(f"mode desconocido: {mode!r}")
    if mode == "window":
        try:
            parse_iso(str(plan.get("deadline", "")))
        except ValueError:
            problems.append("deadline ausente o sin zona horaria")
    limits_block = plan.get("limits") if isinstance(plan.get("limits"), dict) else {}
    if mode == "continuous" and "window" not in limits_block:
        problems.append("modo continuo sin limits.window explícito (null desactiva el límite)")
    window = limits_block.get("window")
    if window is not None:
        if not isinstance(window, dict):
            problems.append("limits.window debe ser un objeto o null")
        elif int(window.get("launches", 0)) <= 0 or float(window.get("hours", 0)) <= 0:
            problems.append("limits.window necesita launches y hours positivos")
    if not SHA_RE.fullmatch(str(plan.get("base_sha", ""))):
        problems.append("base_sha no es un SHA de 40 hex")
    if not str(plan.get("project_id", "")).strip():
        problems.append("falta project_id")
    limits = plan.get("limits") or {}
    for key in ("supervisors", "agents_total", "children_per_lead", "new_launches",
                "fix_rounds_per_task", "launch_attempts_per_task"):
        if int(limits.get(key, 0)) <= 0:
            problems.append(f"limits.{key} ausente o no positivo")
    if int(limits.get("supervisors_relaxed", 0)) and int(limits["supervisors_relaxed"]) < int(limits["supervisors"]):
        problems.append("limits.supervisors_relaxed menor que limits.supervisors")
    phases = plan.get("phases") or []
    if not phases:
        problems.append("sin phases")
    seen_ids, seen_branches = set(), set()
    prompts = plan.get("prompts") or {}
    for row in phases:
        task_id = str(row.get("id", ""))
        if not task_id or task_id in seen_ids:
            problems.append(f"phase con id vacío o repetido: {task_id!r}")
        seen_ids.add(task_id)
        if not str(row.get("branch", "")).strip() or str(row["branch"]) in seen_branches:
            problems.append(f"phase {task_id} con rama vacía o repetida")
        seen_branches.add(str(row.get("branch", "")))
        if task_id not in (prompts.get("work") or {}):
            problems.append(f"phase {task_id} sin prompt de trabajo")
    for key in ("preamble", "audit", "fix", "wrap_warning", "wrap_stop"):
        if not str(prompts.get(key, "")).strip():
            problems.append(f"prompts.{key} ausente")
    for row in plan.get("adopted") or []:
        if not str(row.get("thread", "")).strip() or not str(row.get("id", "")).strip():
            problems.append("adopted con id o thread vacío")
    for row in plan.get("external_tasks") or []:
        task_id = str(row.get("id", ""))
        if not task_id:
            problems.append("external_task sin id")
        if str(row.get("kind", "")) not in EXTERNAL_KINDS:
            problems.append(f"external_task {task_id} con kind no permitido")
        if not SHA_RE.fullmatch(str(row.get("sha", ""))):
            problems.append(f"external_task {task_id} sin SHA de 40 hex")
        if not str(row.get("branch", "")).strip():
            problems.append(f"external_task {task_id} sin rama")
        key = str(row.get("prompt_key", task_id))
        if key not in (prompts.get("extra") or {}):
            problems.append(f"external_task {task_id} sin prompt en prompts.extra.{key}")
    return problems


# ---------------------------------------------------------------------------------------------
# Decisiones puras (capacidad, cupos, ventana y veredictos)
# ---------------------------------------------------------------------------------------------


def supervisor_cap(plan: Mapping[str, Any], state: Mapping[str, Any]) -> int:
    """4 responsables; 5 solo con holgura sostenida (`resources.relaxed.sustained_ticks`)."""
    limits = plan["limits"]
    relaxed = (plan.get("resources") or {}).get("relaxed") or {}
    streak = int(state.get("relaxed_streak", 0))
    if relaxed and streak >= int(relaxed.get("sustained_ticks", 3)):
        return int(limits.get("supervisors_relaxed", limits["supervisors"]))
    return int(limits["supervisors"])


def adopted_supervisors(plan: Mapping[str, Any], threads: Mapping[str, Mapping[str, Any]]) -> list[str]:
    counted = []
    for row in plan.get("adopted") or []:
        if str((threads.get(row["thread"]) or {}).get("status", "")).lower() in BUSY_STATES:
            counted.append(str(row["id"]))
    return counted


def our_active(state: Mapping[str, Any], threads: Mapping[str, Mapping[str, Any]]) -> list[str]:
    active = []
    for task in state.get("tasks", {}).values():
        thread_id = task.get("thread")
        if not thread_id:
            continue
        if str((threads.get(thread_id) or {}).get("status", "")).lower() in BUSY_STATES:
            active.append(str(task["id"]))
    return active


def children_active(plan: Mapping[str, Any], state: Mapping[str, Any],
                    threads: Mapping[str, Mapping[str, Any]]) -> dict[str, list[str]]:
    parents = {row["thread"] for row in plan.get("adopted") or []}
    parents |= {task["thread"] for task in state.get("tasks", {}).values() if task.get("thread")}
    children: dict[str, list[str]] = {}
    for thread in threads.values():
        parent = thread.get("parentThreadId")
        if parent and parent in parents and str(thread.get("status", "")).lower() in ACTIVE_STATES:
            children.setdefault(str(parent), []).append(str(thread.get("threadId", "")))
    return children


def capacity(plan: Mapping[str, Any], state: Mapping[str, Any],
             threads: Mapping[str, Mapping[str, Any]], *, bootstrap_thread: str = "",
             now: datetime | None = None) -> dict:
    now = now or utcnow()
    supervisors = adopted_supervisors(plan, threads) + our_active(state, threads)
    if bootstrap_thread:
        thread = threads.get(bootstrap_thread) or {}
        if str(thread.get("status", "")).lower() in BUSY_STATES:
            try:
                stamp = parse_iso(str(thread.get("updatedAt", "")).replace("Z", "+00:00"))
            except ValueError:
                stamp = None
            if stamp and (now - stamp) < timedelta(minutes=15):
                supervisors.append("bootstrap")
    children = children_active(plan, state, threads)
    # La API local puede no reportar la relación padre-hijo: si ningún hilo trae
    # `parentThreadId`, el cupo de hijos no es observable y se avisa en el resumen.
    children_observable = any(thread.get("parentThreadId") for thread in threads.values())
    waiting = [tid for tid, thread in threads.items() if str(thread.get("status", "")).lower() == "waiting"]
    agents = len(supervisors) + sum(len(rows) for rows in children.values()) + len(waiting)
    cap = supervisor_cap(plan, state)
    useful = [item for item in supervisors if item != "bootstrap"]
    return {
        "supervisors": supervisors,
        "supervisors_n": len(supervisors),
        # "útil" = trabaja de verdad: ni el hilo que instaló la noche, ni uno en `waiting` sin respuesta.
        "useful": useful,
        "useful_n": len(useful),
        "parents_n": len(useful),
        "children_n": sum(len(rows) for rows in children.values()),
        "supervisor_cap": cap,
        "children": {key: len(value) for key, value in children.items()},
        "children_observable": children_observable,
        "children_over_limit": {key: rows for key, rows in children.items()
                                if len(rows) > int(plan["limits"]["children_per_lead"])},
        "waiting": len(waiting),
        "agents_n": agents,
        "agents_cap": int(plan["limits"]["agents_total"]),
        "can_launch_supervisor": len(supervisors) + 1 <= cap,
        "can_launch_agent": agents + 1 <= int(plan["limits"]["agents_total"]),
    }


def window_used(plan: Mapping[str, Any], state: Mapping[str, Any], now: datetime) -> int:
    window = (plan.get("limits") or {}).get("window")
    if not window:
        return 0  # sin ventana no hay límite por tiempo que contar
    span = timedelta(hours=float(window["hours"]))
    recent = 0
    for stamp in state.get("launch_times") or []:
        try:
            if now - parse_iso(str(stamp)) <= span:
                recent += 1
        except ValueError:
            continue
    return recent


def launch_blockers(plan: Mapping[str, Any], state: Mapping[str, Any], cap: Mapping[str, Any],
                    now: datetime) -> list[str]:
    """Cupos de máquina + límite de lanzamientos. En continuo, ventana móvil (no cap histórico)."""
    reasons: list[str] = []
    if state.get("halt"):
        reasons.append(f"halt:{state['halt']}")
    mode = str(plan.get("mode", "window"))
    if mode == "window" and plan.get("deadline"):
        stop_new_at = parse_iso(plan["deadline"]) - timedelta(
            minutes=int(plan.get("stop_new_task_minutes_before_deadline", 45)))
        if now >= stop_new_at:
            reasons.append("deadline-window")
    if mode == "continuous":
        # `window: null` = sin límite de lanzamientos por tiempo. Los cupos de máquina, el backoff
        # real del proveedor y el tope de intentos por tarea siguen aplicando.
        window = (plan.get("limits") or {}).get("window")
        if window and window_used(plan, state, now) >= int(window["launches"]):
            reasons.append(f"window-cap:{window['launches']}/{window['hours']}h")
    elif int(state.get("launches_total", 0)) >= int(plan["limits"]["new_launches"]):
        reasons.append("launch-cap")
    backoff = state.get("backoff_until") or ""
    if backoff:
        try:
            if now < parse_iso(backoff):
                reasons.append("backoff")
        except ValueError:
            pass
    if not cap["can_launch_supervisor"]:
        reasons.append(f"supervisors:{cap['supervisors_n']}/{cap['supervisor_cap']}")
    if not cap["can_launch_agent"]:
        reasons.append(f"agents:{cap['agents_n']}/{cap['agents_cap']}")
    if cap["children_over_limit"]:
        reasons.append("children-over-limit")
    return reasons


def parse_verdict(messages: Sequence[Mapping[str, Any]]) -> dict:
    """Último bloque ```json con `verdict` y SHA de 40 hex; lo demás se ignora."""
    for message in reversed(list(messages or [])):
        if str(message.get("role", "")) != "assistant":
            continue
        text = str(message.get("text") or "")
        for block in reversed(re.findall(r"```json\s*(\{.*?\})\s*```", text, re.S)):
            try:
                payload = json.loads(block)
            except json.JSONDecodeError:
                continue
            if not isinstance(payload, dict):
                continue
            verdict = str(payload.get("verdict", "")).upper()
            if verdict not in VERDICTS:
                continue
            sha = str(payload.get("sha", ""))
            if not SHA_RE.fullmatch(sha):
                return {"verdict": verdict, "sha": "", "error": "sha inválido"}
            return {
                "verdict": verdict,
                "sha": sha,
                "findings": sanitize_findings(payload.get("blocking") or []),
                "paths": [one_line(path, 120) for path in (payload.get("paths") or [])][:20],
                "reparable": bool(payload.get("reparable", False)),
            }
    return {"verdict": "", "error": "sin bloque JSON de veredicto"}


# ---------------------------------------------------------------------------------------------
# Lanzador: el camino de la cola versionada
# ---------------------------------------------------------------------------------------------


class Launcher(Protocol):
    def start(self, *, title: str, prompt: str, base: str, branch: str) -> rq.AgentRun: ...
    def status(self, thread_id: str) -> sched.ThreadStatus: ...
    def show(self, thread_id: str, messages: int = 8) -> dict: ...
    def threads(self) -> list[dict]: ...
    def send(self, thread_id: str, text: str) -> bool: ...
    def pr(self, branch: str) -> dict | None: ...
    def resources(self) -> dict: ...


class Wave2cLauncher:
    """`T3PoolRunner` (lanzar) + `classify_thread` (estado) + `t3 thread list`/`gh` (lecturas)."""

    def __init__(self, plan: Mapping[str, Any], *, runner: Any = None):
        self.plan = plan
        self.root = Path(plan.get("repo") or ROOT)
        self.runner = runner or sched.T3PoolRunner(
            self.root,
            provider=plan.get("provider") or rq.T3_PROVIDER,
            model=plan.get("model") or rq.T3_MODEL,
            effort_option=plan.get("effort_option") or rq.T3_EFFORT_OPTION,
        )
        self.executable = tuple(getattr(self.runner, "executable", ("t3",)))
        self.extras = tuple(option for option in (plan.get("model_options") or [])
                            if not option.startswith("thinking="))
        self.run = rq.executor(None)
        self.t3_calls = getattr(self.runner, "calls", [])

    def _exec(self, argv: Sequence[str], cwd: Path | None = None, stdin: str | None = None):
        self.t3_calls.append({"argv": list(argv), "cwd": str(cwd or self.root)})
        return self.run(list(argv), cwd or self.root, stdin, None)

    # -- lanzar y sondear -------------------------------------------------------------------
    def start(self, *, title: str, prompt: str, base: str, branch: str) -> rq.AgentRun:
        return self.runner.start(
            self.root, prompt, title=title,
            thinking=str(self.plan.get("thinking") or "high"),
            worktree_base=base, branch=branch, extra_options=self.extras,
        )

    def status(self, thread_id: str) -> sched.ThreadStatus:
        return self.runner.status(thread_id)

    def show(self, thread_id: str, messages: int = 8) -> dict:
        result = self._exec([*self.executable, "thread", "show", thread_id, "--json",
                             "--messages", str(messages)])
        if result.returncode != 0:
            raise RuntimeError(one_line(result.stderr or result.stdout))
        return json.loads(result.stdout or "{}")

    def send(self, thread_id: str, text: str) -> bool:
        result = self._exec([*self.executable, "thread", "send", thread_id, "-"], stdin=text)
        return result.returncode == 0

    # -- lecturas ---------------------------------------------------------------------------
    def threads(self) -> list[dict]:
        result = self._exec([*self.executable, "thread", "list",
                             "--project", str(self.plan["project_id"]), "--json"])
        if result.returncode != 0:
            raise RuntimeError(one_line(result.stderr or result.stdout))
        data = json.loads(result.stdout or "{}")
        rows = data.get("threads") if isinstance(data, dict) else data
        if not isinstance(rows, list):
            raise RuntimeError("`t3 thread list` no devolvió una lista")
        return rows

    def pr(self, branch: str) -> dict | None:
        result = self._exec(["gh", "pr", "list", "--head", branch, "--state", "open",
                             "--json", "number,headRefOid,isDraft,state,url", "--limit", "5"])
        if result.returncode != 0:
            raise RuntimeError(one_line(result.stderr or result.stdout))
        for row in json.loads(result.stdout or "[]") or []:
            head = str(row.get("headRefOid") or "")
            if SHA_RE.fullmatch(head) and str(row.get("state", "OPEN")).upper() == "OPEN":
                return {"number": int(row["number"]), "sha": head,
                        "draft": bool(row.get("isDraft")), "url": str(row.get("url") or "")}
        return None

    def resources(self) -> dict:
        load1 = 0.0
        try:
            load1 = float(Path("/proc/loadavg").read_text().split()[0])
        except (OSError, ValueError, IndexError):
            load1 = 0.0
        mem_available_mb = 0
        try:
            for line in Path("/proc/meminfo").read_text().splitlines():
                if line.startswith("MemAvailable:"):
                    mem_available_mb = int(int(line.split()[1]) / 1024)
                    break
        except (OSError, ValueError, IndexError):
            mem_available_mb = 0
        try:
            disk_free_gb = round(shutil.disk_usage(self.root).free / 1024 ** 3, 1)
        except OSError:
            disk_free_gb = 0.0
        cpus = os.cpu_count() or 1
        return {"cpus": cpus, "load1": round(load1, 2),
                "load_per_cpu": round(load1 / cpus, 2),
                "mem_available_mb": mem_available_mb, "disk_free_gb": disk_free_gb}


# ---------------------------------------------------------------------------------------------
# El DAG de la noche
# ---------------------------------------------------------------------------------------------


class NightDag:
    def __init__(self, plan: Mapping[str, Any], launcher: Launcher, *, state_dir: Path,
                 clock=utcnow, bootstrap_thread: str = "", dry_run: bool = False):
        self.plan = plan
        self.launcher = launcher
        self.state_dir = Path(state_dir)
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.state_path = self.state_dir / "state.json"
        self.log_path = self.state_dir / "night.log"
        self.clock = clock
        self.bootstrap_thread = bootstrap_thread
        self.dry_run = dry_run
        self.deadline = parse_iso(plan["deadline"]) if plan.get("deadline") else None
        self.stop_new_at = (self.deadline - timedelta(
            minutes=int(plan.get("stop_new_task_minutes_before_deadline", 45)))
            if self.deadline else None)
        self.state = self._load_state()

    # -- estado -----------------------------------------------------------------------------
    def _fresh_state(self) -> dict:
        return {"version": PLAN_VERSION, "created_at": iso(self.clock()), "ticks": 0, "last_tick": "",
                "launches_total": 0, "backoff_until": "", "halt": "", "wrap_sent": [], "tasks": {},
                "adopted": {}, "relaxed_streak": 0, "last_summary": {}}

    def _load_state(self) -> dict:
        state = self._fresh_state()
        if self.state_path.exists():
            try:
                stored = json.loads(self.state_path.read_text(encoding="utf-8") or "{}")
            except (OSError, json.JSONDecodeError) as error:  # fail closed: nunca se pisa
                raise SystemExit(f"estado ilegible en {self.state_path}: {error}") from error
            if not isinstance(stored, dict):
                raise SystemExit(f"estado no es un objeto JSON: {self.state_path}")
            state.update(stored)
        for task in state.get("tasks", {}).values():
            if task.get("status") == "INTENDED" and not task.get("thread"):
                task["status"] = "REVIEW_PENDING" if task.get("kind") == "review" else "PENDING"
        return state

    def save(self) -> None:
        tmp = self.state_path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(self.state, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
        os.replace(tmp, self.state_path)

    def log(self, event: str, **fields: Any) -> None:
        record = {"ts": iso(self.clock()), "event": event}
        record.update(fields)
        with open(self.log_path, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")

    # -- tareas -----------------------------------------------------------------------------
    def title(self, task_id: str) -> str:
        return f"{self.plan.get('task_prefix', 'NIGHT')} {task_id}"

    def task(self, task_id: str) -> dict | None:
        return self.state["tasks"].get(task_id)

    def make_task(self, task_id: str, kind: str, branch: str, **extra: Any) -> dict:
        task = {"id": task_id, "kind": kind, "branch": branch, "status": "PENDING", "thread": "",
                "title": self.title(task_id), "attempts": 0, "rounds": 0, "audit_round": 0,
                "launched_at": "", "last_status": "", "worktree": "", "pr": None, "sha": "",
                "verdict": "", "findings": [], "notes": "", "verified_sha": ""}
        task.update(extra)
        self.state["tasks"][task_id] = task
        return task

    def phases(self) -> list[dict]:
        return sorted(self.plan["phases"], key=lambda row: int(row.get("phase", 0)))

    def next_tasks(self) -> list[dict]:
        """Candidatas en orden: auditorías, correcciones y **todas** las raíces pendientes."""
        ordered: list[dict] = []
        for kind in ("audit", "fix"):
            for task in self.state["tasks"].values():
                if task["kind"] == kind and task["status"] == "PENDING" and not task.get("thread"):
                    if int(task.get("attempts", 0)) >= int(self.plan["limits"]["launch_attempts_per_task"]):
                        task["status"] = "BLOCKED_LAUNCH"
                        continue
                    ordered.append(task)
        for row in self.plan.get("external_tasks") or []:
            task = self.task(str(row["id"]))
            if task is None:
                task = self.make_task(str(row["id"]), str(row["kind"]), str(row["branch"]),
                                      base=str(row["sha"]), sha=str(row["sha"]),
                                      pr=row.get("pr"), pr_branch=str(row.get("pr_branch") or ""),
                                      prompt_key=str(row.get("prompt_key") or row["id"]),
                                      status="PENDING")
                if row["kind"] == "review":
                    task["status"] = "REVIEW_PENDING"
            needs = [str(item) for item in (row.get("needs") or [])]
            if any((self.task(dep) or {}).get("status") != "REVIEW_PASS" for dep in needs):
                continue  # el integrador solo entra cuando sus revisiones han pasado
            if task["status"] in ("PENDING", "REVIEW_PENDING", "INTENDED") and not task.get("thread"):
                ordered.append(task)
        for row in self.phases():
            task = self.task(row["id"])
            if task is None:
                task = self.make_task(row["id"], "work", row["branch"], phase=int(row.get("phase", 0)),
                                      hint=row.get("title_hint", ""))
            if task["status"] == "PENDING" and not task.get("thread"):
                if int(task.get("attempts", 0)) >= int(self.plan["limits"]["launch_attempts_per_task"]):
                    task["status"] = "BLOCKED_LAUNCH"
                    continue
                ordered.append(task)
        return ordered

    # -- prompts ----------------------------------------------------------------------------
    def prompt_for(self, task: dict) -> str:
        prompts = self.plan["prompts"]
        preamble = prompts["preamble"].format(
            task_id=task["id"], branch=task["branch"], base_sha=self.plan["base_sha"],
            deadline=self.plan.get("deadline") or "abierto (modo continuo)",
            deadline_local=local_text(self.deadline) if self.deadline else "sin corte",
            stop_new_local=local_text(self.stop_new_at) if self.stop_new_at else "sin ventana de corte")
        if task["kind"] in EXTERNAL_KINDS:
            key = str(task.get("prompt_key") or task["id"])
            body = (prompts.get("extra") or {})[key]
            # Sustitución por tokens, no `.format`: los prompts de revisión llevan JSON con llaves.
            for token, value in (("{pr}", task.get("pr")), ("{sha}", task.get("sha")),
                                 ("{branch}", task["branch"]),
                                 ("{base_sha}", self.plan["base_sha"])):
                body = body.replace(token, str(value))
            return preamble + "\n" + body
        if task["kind"] == "work":
            body = prompts["work"][task["id"]]
        elif task["kind"] == "audit":
            work = self.task(str(task.get("work") or "")) or {}
            body = prompts["audit"].format(pr=task.get("pr"), branch=work.get("branch", ""),
                                           sha=task.get("sha"), base_sha=self.plan["base_sha"])
        else:
            findings = "\n".join(f"- {item}" for item in task.get("findings") or []) or "- (sin detalle)"
            body = prompts["fix"].format(branch=task.get("target_branch"), pr=task.get("pr"),
                                         sha=task.get("sha"), findings=findings)
        return preamble + "\n" + body

    # -- transiciones -----------------------------------------------------------------------
    def ensure_audit(self, work: dict, round_no: int) -> dict:
        audit_id = f"AUD-{work['id']}" if round_no == 0 else f"AUD-{work['id']}-r{round_no}"
        existing = self.task(audit_id)
        if existing:
            return existing
        return self.make_task(audit_id, "audit",
                              f"night-audit/{work['id'].lower()}-r{round_no}",
                              work=work["id"], round=round_no, base=work.get("sha") or "",
                              pr=work.get("pr"), sha=work.get("sha") or "")

    def refresh(self, threads: Mapping[str, Mapping[str, Any]], by_title: Mapping[str, Mapping[str, Any]]) -> None:
        self.state["adopted"] = {}
        for row in self.plan.get("adopted") or []:
            thread = threads.get(row["thread"]) or {}
            self.state["adopted"][row["id"]] = {"label": row.get("label", ""),
                                                "status": str(thread.get("status") or "unknown"),
                                                "updated_at": str(thread.get("updatedAt") or "")}
        for task in self.state["tasks"].values():
            if not task.get("thread"):
                found = by_title.get(task["title"])
                if found and str(found.get("status", "")).lower() in ACTIVE_STATES + FAILED_STATES + ("completed",):
                    task["thread"] = str(found.get("threadId") or "")
                    if task["status"] in ("PENDING", "INTENDED", "REVIEW_PENDING"):
                        task["status"] = "REVIEW_LAUNCHED" if task["kind"] == "review" else "LAUNCHED"
                    self.log("adopt-by-title", task=task["id"], thread=task["thread"])
                continue
            thread = threads.get(task["thread"]) or {}
            if not thread:
                try:
                    thread = (self.launcher.show(task["thread"], messages=1) or {}).get("thread") or {}
                except Exception as error:  # noqa: BLE001  (sin lectura no se lanza)
                    task["last_status"] = "unknown"
                    task["notes"] = one_line(error, 200)
                    continue
            task["last_status"] = str(thread.get("status") or "")
            task["worktree"] = str(thread.get("worktreePath") or task.get("worktree") or "")

    def detect_prs(self) -> None:
        for task in self.state["tasks"].values():
            if task["kind"] != "work" or task.get("pr") or not task.get("thread"):
                continue
            try:
                found = self.launcher.pr(task["branch"])
            except Exception as error:  # noqa: BLE001
                self.log("gh-error", task=task["id"], error=one_line(error))
                continue
            if found:
                task.update(pr=found["number"], sha=found["sha"], status="PR_READY")
                self.log("pr-detected", task=task["id"], pr=found["number"], sha=found["sha"])

    def transition(self) -> None:
        for task in list(self.state["tasks"].values()):
            if task["status"] in STOP_STATES:
                continue
            if task["kind"] == "work":
                self._work_transition(task)
            elif task["kind"] == "audit":
                self._audit_transition(task)
            elif task["kind"] == "review":
                self._review_transition(task)
            elif task["kind"] == "integration":
                self._integration_transition(task)
            elif task["kind"] == "review_fix":
                self._review_fix_transition(task)
            else:
                self._fix_transition(task)

    def _work_transition(self, task: dict) -> None:
        """Un trabajo cerrado no vuelve a abrirse: los estados terminales son monotónicos."""
        if task["status"] in MONOTONIC_WORK:
            return
        if not task.get("thread") or str(task.get("last_status", "")).lower() in ACTIVE_STATES:
            return
        if task.get("pr"):
            task["status"] = "PR_READY"
            self.ensure_audit(task, int(task.get("audit_round", 0)))
        else:
            task["status"] = "DELIVERED_NO_PR"
            task["notes"] = "hilo terminado sin PR"
            self.log("delivered-without-pr", task=task["id"])

    def _audit_transition(self, task: dict) -> None:
        if task["status"] in STOP_STATES:
            return
        if not task.get("thread") or str(task.get("last_status", "")).lower() in ACTIVE_STATES:
            return
        work = self.task(str(task.get("work") or ""))
        if work is None:
            task["status"] = "BLOCKED_UNVERIFIED"
            return
        data = self.launcher.show(task["thread"], messages=25) or {}
        verdict = parse_verdict(data.get("messages") or [])
        task["verdict"] = verdict.get("verdict", "")
        task["findings"] = verdict.get("findings", [])
        task["notes"] = one_line(verdict.get("error", ""), 200)
        self.log("verdict", task=task["id"], verdict=task["verdict"], sha=verdict.get("sha", ""),
                 reparable=verdict.get("reparable"))
        # El head de la rama tiene que ser exactamente el SHA auditado: si se movió, el veredicto
        # no vale para el código de ahora y se abre una auditoría del head nuevo.
        head = ""
        try:
            found = self.launcher.pr(work["branch"])
            head = str((found or {}).get("sha") or "")
        except Exception as error:  # noqa: BLE001
            self.log("gh-error", task=task["id"], error=one_line(error))
        if task["verdict"] == "PASS" and verdict.get("sha") == task.get("sha") and (not head or head == task.get("sha")):
            previous = work.get("verified_sha") or ""
            work.update(status="VERIFIED", verified_sha=verdict["sha"], sha=verdict["sha"],
                        notes=f"auditoría PASS sobre {verdict['sha']}")
            task["status"] = "AUDITED_PASS"
            self.log("verified", work=work["id"], sha=verdict["sha"], pr=work.get("pr"),
                     previous=previous)
            return
        if task["verdict"] == "PASS" and head and head != task.get("sha"):
            task["status"] = "AUDITED_STALE"
            task["notes"] = f"PASS de {task.get('sha')} con head {head}: no acredita este código"
            work["audit_round"] = int(work.get("audit_round", 0)) + 1
            self.ensure_audit(work, int(work["audit_round"]))
            self.log("audit-stale-head", task=task["id"], audited=task.get("sha"), head=head,
                     reaudit=work["audit_round"])
            return
        if task["verdict"] == "BLOCK":
            rounds = int(work.get("rounds", 0))
            if verdict.get("reparable") and rounds < int(self.plan["limits"]["fix_rounds_per_task"]):
                work["rounds"] = rounds + 1
                fix_id = f"FIX-{work['id']}-r{work['rounds']}"
                if self.task(fix_id) is None:
                    self.make_task(fix_id, "fix", f"night-fix/{work['id'].lower()}-r{work['rounds']}",
                                   work=work["id"], round=work["rounds"], base=work.get("sha") or "",
                                   target_branch=work["branch"], findings=task["findings"],
                                   pr=work.get("pr"), sha=work.get("sha") or "")
                if work["status"] not in MONOTONIC_WORK:
                    work["status"] = "FIXING"
                self.log("fix-queued", work=work["id"], round=work["rounds"])
            else:
                work["status"] = "BLOCKED" if work["status"] not in MONOTONIC_WORK else work["status"]
                work["notes"] = "BLOCK no reparable o sin rondas"
                self.log("blocked", work=work["id"])
            task["status"] = "AUDITED_BLOCK"
            return
        task["status"] = "BLOCKED_UNVERIFIED"
        task["notes"] = one_line(verdict.get("error", "veredicto ilegible"), 200)

    def _fix_transition(self, task: dict) -> None:
        """La corrección se procesa una sola vez y queda cerrada, entregue o no."""
        if task["status"] != "LAUNCHED":
            return
        if not task.get("thread") or str(task.get("last_status", "")).lower() in ACTIVE_STATES:
            return
        work = self.task(str(task.get("work") or ""))
        task["status"] = "FIX_DELIVERED"
        if work is None:
            return
        try:
            found = self.launcher.pr(work["branch"])
        except Exception as error:  # noqa: BLE001
            self.log("gh-error", task=task["id"], error=one_line(error))
            task["status"] = "FIX_DELIVERED"
            return
        if not found:
            task["notes"] = "corrección sin PR publicada"
            self.log("fix-without-pr", task=task["id"])
            if work["status"] not in MONOTONIC_WORK:
                work["status"] = "BLOCKED_NO_PR"
            return
        work["pr"] = found["number"]
        if work["status"] == "VERIFIED":
            # Verificado es un hecho con SHA: si el head cambió se audita el head nuevo, no se
            # retrocede el estado ni se da por bueno el código de después.
            if found["sha"] != (work.get("verified_sha") or ""):
                work["audit_round"] = int(work.get("audit_round", 0)) + 1
                work["head_drift"] = found["sha"]
                self.ensure_audit(work, int(work["audit_round"]))
                self.log("head-changed-after-verified", work=work["id"],
                         verified=work.get("verified_sha"), head=found["sha"],
                         reaudit=work["audit_round"])
            task["notes"] = f"corrección sobre entrega ya verificada (head {found['sha'][:12]})"
            return
        if work["status"] in MONOTONIC_WORK:
            return
        work.update(sha=found["sha"], status="AUDIT_PENDING")
        work["audit_round"] = int(work.get("audit_round", 0)) + 1
        self.ensure_audit(work, int(work["audit_round"]))

    def _review_transition(self, task: dict) -> None:
        """Revisión de una PR ajena por SHA exacto: PASS/ BLOCK, y nada más."""
        if task["status"] != "REVIEW_LAUNCHED":
            return
        if not task.get("thread") or str(task.get("last_status", "")).lower() in ACTIVE_STATES:
            return
        data = self.launcher.show(task["thread"], messages=25) or {}
        verdict = parse_verdict(data.get("messages") or [])
        task["verdict"] = verdict.get("verdict", "")
        task["findings"] = verdict.get("findings", [])
        head = ""
        try:
            found = self.launcher.pr(str(task.get("pr_branch") or ""))
            head = str((found or {}).get("sha") or "")
        except Exception as error:  # noqa: BLE001
            self.log("gh-error", task=task["id"], error=one_line(error))
        if task["verdict"] and head and head != task.get("sha"):
            task["status"] = "REVIEW_STALE"
        elif task["verdict"] == "PASS":
            task["status"] = "REVIEW_PASS"
        elif task["verdict"] == "BLOCK":
            task["status"] = "REVIEW_BLOCK"
        else:
            task["status"] = "REVIEW_STALE"
            task["notes"] = one_line(verdict.get("error", "sin veredicto"), 200)
        self.log("review", task=task["id"], verdict=task["verdict"], pr=task.get("pr"),
                 sha=task.get("sha"), head=head, state=task["status"])

    def _review_fix_transition(self, task: dict) -> None:
        """Corrección de una PR ajena: se cierra una vez y deja el head nuevo anotado."""
        if task["status"] != "LAUNCHED":
            return
        if not task.get("thread") or str(task.get("last_status", "")).lower() in ACTIVE_STATES:
            return
        task["status"] = "REVIEW_FIX_DELIVERED"
        try:
            found = self.launcher.pr(str(task.get("pr_branch") or ""))
        except Exception as error:  # noqa: BLE001
            self.log("gh-error", task=task["id"], error=one_line(error))
            return
        head = str((found or {}).get("sha") or "")
        task["head_after_fix"] = head
        self.log("review-fix-delivered", task=task["id"], pr=task.get("pr"),
                 reviewed=task.get("sha"), head=head, changed=bool(head and head != task.get("sha")))

    def _integration_transition(self, task: dict) -> None:
        """El integrador solo publica una PR borrador de staging: nunca fusiona."""
        if task["status"] != "LAUNCHED":
            return
        if not task.get("thread") or str(task.get("last_status", "")).lower() in ACTIVE_STATES:
            return
        try:
            found = self.launcher.pr(str(task.get("branch") or ""))
        except Exception as error:  # noqa: BLE001
            self.log("gh-error", task=task["id"], error=one_line(error))
            return
        if found:
            task.update(status="INTEGRATION_PR_READY", pr=found["number"], sha=found["sha"])
            self.log("integration-pr", task=task["id"], pr=found["number"], sha=found["sha"])
        else:
            task["status"] = "INTEGRATION_NO_PR"
            self.log("integration-without-pr", task=task["id"])

    def reconcile(self) -> None:
        """Comprueba que el head de cada trabajo verificado sigue siendo el SHA acreditado."""
        for task in self.state["tasks"].values():
            if task["kind"] != "work" or task["status"] != "VERIFIED" or not task.get("pr"):
                continue
            try:
                found = self.launcher.pr(task["branch"])
            except Exception as error:  # noqa: BLE001
                self.log("gh-error", task=task["id"], error=one_line(error))
                continue
            head = str((found or {}).get("sha") or "")
            if head and head != (task.get("verified_sha") or ""):
                if task.get("head_drift") != head:
                    task["head_drift"] = head
                    task["audit_round"] = int(task.get("audit_round", 0)) + 1
                    self.ensure_audit(task, int(task["audit_round"]))
                    self.log("verified-head-drift", task=task["id"],
                             verified=task.get("verified_sha"), head=head,
                             reaudit=task["audit_round"])
            elif task.get("head_drift") and head == task.get("verified_sha"):
                task.pop("head_drift", None)

    # -- recursos ---------------------------------------------------------------------------
    def relaxed_ok(self) -> bool:
        relaxed = (self.plan.get("resources") or {}).get("relaxed") or {}
        if not relaxed:
            return False
        try:
            resource = self.launcher.resources()
        except Exception:  # noqa: BLE001
            return False
        return (float(resource["load_per_cpu"]) <= float(relaxed["load_per_cpu_max"])
                and int(resource["mem_available_mb"]) >= int(relaxed["mem_available_mb_min"])
                and float(resource["disk_free_gb"]) >= float(relaxed["disk_free_gb_min"]))

    def resource_blockers(self) -> list[str]:
        limits = self.plan["resources"]
        try:
            resource = self.launcher.resources()
        except Exception as error:  # noqa: BLE001
            return [f"resources-unknown:{one_line(error, 80)}"]
        reasons = []
        if float(resource["load_per_cpu"]) > float(limits["load_per_cpu_max"]):
            reasons.append(f"load:{resource['load_per_cpu']}")
        if int(resource["mem_available_mb"]) < int(limits["mem_available_mb_min"]):
            reasons.append(f"mem:{resource['mem_available_mb']}MB")
        if float(resource["disk_free_gb"]) < float(limits["disk_free_gb_min"]):
            reasons.append(f"disk:{resource['disk_free_gb']}GB")
        self.state["resources"] = resource
        return reasons

    # -- lanzar -----------------------------------------------------------------------------
    def retry_base(self, task: Mapping[str, Any]) -> str:
        if task.get("target_branch"):
            return str(task["target_branch"])
        work = self.task(str(task.get("work") or ""))
        return work["branch"] if work else str(self.plan.get("base_branch", "main"))

    def launch(self, task: dict) -> bool:
        attempt = int(task.get("attempts", 0)) + 1
        base = task.get("base") or self.plan["base_sha"]
        if attempt > 1:
            base = self.retry_base(task)
        if not SHA_RE.fullmatch(str(base)) and base != self.plan.get("base_branch"):
            self.log("launch-refused", task=task["id"], reason=f"base no acreditada: {base!r}")
            task["status"] = "BLOCKED"
            return False
        task["status"] = "INTENDED"
        task["attempts"] = attempt
        self.save()  # write-ahead: el título es la clave de recuperación
        prompt = self.prompt_for(task)
        run = self.launcher.start(title=task["title"], prompt=prompt, base=str(base),
                                  branch=task["branch"])
        if not run.ok or not run.thread_id:
            text = one_line(run.output)
            task["status"] = "PENDING"
            if RATE_RE.search(text):
                self.state["backoff_until"] = iso(self.clock() + timedelta(seconds=600))
                self.log("rate-limit", task=task["id"], output=text)
            else:
                failures = int(self.state.get("consecutive_launch_failures", 0)) + 1
                self.state["consecutive_launch_failures"] = failures
                self.log("launch-failed", task=task["id"], output=text, attempts=attempt,
                         consecutive_failures=failures)
                if failures >= 3:
                    self.state["halt"] = "launch-path-unsupported"
            self.save()
            return False
        runtime_mode = ""
        try:
            thread = (self.launcher.show(run.thread_id, messages=1) or {}).get("thread") or {}
            runtime_mode = str(thread.get("runtimeMode") or "")
        except Exception as error:  # noqa: BLE001
            self.log("launch-unverified", task=task["id"], thread=run.thread_id, error=one_line(error))
        expected = str(self.plan.get("expected_runtime_mode", "full-access"))
        if runtime_mode != expected:
            task.update(status="BLOCKED_MODE", thread=run.thread_id)
            self.state["halt"] = f"runtime-mode:{runtime_mode or 'unknown'}"
            self.log("fail-closed-runtime-mode", task=task["id"], thread=run.thread_id,
                     got=runtime_mode, expected=expected)
            self.save()
            return False
        initial = "REVIEW_LAUNCHED" if task["kind"] == "review" else "LAUNCHED"
        task.update(thread=run.thread_id, status=initial, launched_at=iso(self.clock()),
                    worktree=run.worktree)
        self.state["launches_total"] = int(self.state["launches_total"]) + 1
        self.state.setdefault("launch_times", []).append(iso(self.clock()))
        self.state["consecutive_launch_failures"] = 0
        self.log("launched", task=task["id"], thread=run.thread_id, branch=task["branch"],
                 base=base, launches_total=self.state["launches_total"])
        self.save()
        return True

    # -- tick -------------------------------------------------------------------------------
    def tick(self) -> dict:
        now = self.clock()
        self.state["ticks"] = int(self.state["ticks"]) + 1
        self.state["last_tick"] = iso(now)
        try:
            rows = self.launcher.threads()
        except Exception as error:  # noqa: BLE001  (fail closed)
            self.state["failures_in_a_row"] = int(self.state.get("failures_in_a_row", 0)) + 1
            self.log("threads-unreadable", error=one_line(error))
            self.save()
            return {"tick": self.state["ticks"], "error": one_line(error), "launched_now": 0}
        self.state["failures_in_a_row"] = 0
        threads = {str(row.get("threadId")): row for row in rows if row.get("threadId")}
        by_title = {str(row.get("title") or ""): row for row in rows}
        self.refresh(threads, by_title)
        self.detect_prs()
        self.transition()
        self.reconcile()

        self.state["relaxed_streak"] = int(self.state.get("relaxed_streak", 0)) + 1 if self.relaxed_ok() else 0
        cap = capacity(self.plan, self.state, threads, bootstrap_thread=self.bootstrap_thread, now=now)
        reasons = launch_blockers(self.plan, self.state, cap, now)
        if not reasons:
            resource = self.resource_blockers()
            if resource:
                reasons += [f"resource:{item}" for item in resource]
        if self.dry_run:
            reasons = reasons + ["dry-run"]
        staggered = float(self.plan.get("launch_stagger_seconds", 0) or 0)
        launched: list[str] = []
        while not reasons:
            candidates = self.next_tasks()
            if not candidates:
                break
            if not self.launch(candidates[0]):
                break
            launched.append(candidates[0]["id"])
            rows = self.launcher.threads()
            threads = {str(row.get("threadId")): row for row in rows if row.get("threadId")}
            cap = capacity(self.plan, self.state, threads, bootstrap_thread=self.bootstrap_thread, now=now)
            reasons = launch_blockers(self.plan, self.state, cap, now)
            if not reasons:
                resource = self.resource_blockers()
                if resource:
                    reasons += [f"resource:{item}" for item in resource]
            if not reasons and staggered > 0:
                time.sleep(staggered)
        watchdog = self.watchdog(cap, reasons, self.next_tasks())
        summary = {
            "tick": self.state["ticks"], "at": iso(now), "local": local_text(now),
            "watchdog": (watchdog or {}).get("kind", ""),
            "deadline": self.plan.get("deadline") or "abierto (continuo)",
            "stop_new_at": iso(self.stop_new_at) if self.stop_new_at else "",
            "launches_total": self.state["launches_total"], "launched": launched,
            "launched_now": len(launched), "blockers": reasons,
            "capacity": {key: cap[key] for key in ("supervisors_n", "supervisor_cap", "agents_n",
                                                   "agents_cap", "waiting", "children", "useful_n",
                                                   "children_observable")},
            "supervisors": cap["supervisors"],
            "useful": cap["useful"],
            "useful_n": cap["useful_n"],
            "parents_n": cap["useful_n"],
            "children_n": sum(cap["children"].values()),
            "target_useful_agents": int(self.plan.get("target_useful_agents", 0) or 0),
            "relaxed_streak": int(self.state.get("relaxed_streak", 0)), "halt": self.state["halt"],
            "tasks": {task_id: task["status"] for task_id, task in sorted(self.state["tasks"].items())},
        }
        self.state["last_summary"] = summary
        self.save()
        self.log("tick", **summary)
        return summary

    def watchdog(self, cap: Mapping[str, Any], reasons: Sequence[str],
                 candidates: Sequence[Mapping[str, Any]]) -> dict | None:
        """Plazas libres y nada que lanzar: se diagnostica y se avisa. Nunca reinicia nada."""
        if reasons or candidates or self.dry_run:
            return None
        open_states = ("LAUNCHED", "PR_READY", "AUDIT_PENDING", "REAUDIT_PENDING", "FIXING",
                       "REVIEW_LAUNCHED")
        open_tasks = {task["id"]: task["status"] for task in self.state["tasks"].values()
                      if task["status"] in open_states}
        unknown = [task_id for task_id, task in self.state["tasks"].items()
                   if task.get("last_status") == "unknown" and task.get("thread")]
        if unknown:
            kind = "state-error"
        elif not open_tasks:
            kind = "exhausted"
        else:
            kind = "stalled"
        detail = {"kind": kind, "at": iso(self.clock()), "open": open_tasks, "unknown": unknown,
                  "free_slots": int(cap["supervisor_cap"]) - int(cap["supervisors_n"]),
                  "children_n": sum(cap["children"].values())}
        previous = self.state.get("watchdog") or {}
        if previous.get("kind") != kind or previous.get("open") != open_tasks:
            self.log("watchdog", **detail)
            with open(self.state_dir / "alerts.log", "a", encoding="utf-8") as handle:
                handle.write(json.dumps(detail, ensure_ascii=False, sort_keys=True) + "\n")
        self.state["watchdog"] = {"kind": kind, "at": detail["at"], "open": open_tasks}
        return detail

    def wrap_up(self, threads: Mapping[str, Mapping[str, Any]], kind: str) -> int:
        text = self.plan["prompts"]["wrap_stop" if kind == "stop" else "wrap_warning"].format(
            deadline=self.plan["deadline"])
        sent = 0
        for task in self.state["tasks"].values():
            thread_id = task.get("thread")
            if not thread_id or f"{kind}:{task['id']}" in self.state["wrap_sent"]:
                continue
            if str((threads.get(thread_id) or {}).get("status", "")).lower() not in BUSY_STATES:
                continue
            if not self.dry_run and self.launcher.send(thread_id, text):
                self.state["wrap_sent"].append(f"{kind}:{task['id']}")
                sent += 1
        self.save()
        return sent


# ---------------------------------------------------------------------------------------------
# Migración desde el supervisor privado (sin pérdida de estado)
# ---------------------------------------------------------------------------------------------


def migrate_state(legacy: Mapping[str, Any], plan: Mapping[str, Any]) -> dict:
    """Traduce el estado privado al estado del adaptador sin perder hilos, PRs ni contadores."""
    state = NightDag(plan, launcher=None, state_dir=DEFAULT_STATE_DIR)._fresh_state()  # type: ignore[arg-type]
    state["created_at"] = iso(utcnow())
    state["migrated_from"] = {"ticks": legacy.get("ticks", 0), "launches_total": legacy.get("launches_total", 0)}
    state["launches_total"] = int(legacy.get("launches_total", 0))
    state["launch_times"] = list(legacy.get("launch_times") or [])
    state["relaxed_streak"] = int(legacy.get("relaxed_streak", 0))
    state["backoff_until"] = str(legacy.get("backoff_until") or "")
    state["halt"] = str(legacy.get("halt") or "")
    state["wrap_sent"] = list(legacy.get("wrap_sent") or [])
    for task_id, task in (legacy.get("tasks") or {}).items():
        state["tasks"][task_id] = {
            "id": task_id,
            "kind": task.get("kind", "work"),
            "branch": task.get("branch", ""),
            "status": task.get("status", "PENDING"),
            "thread": task.get("thread", ""),
            "title": task.get("title") or f"{plan.get('task_prefix', 'NIGHT')} {task_id}",
            "attempts": int(task.get("attempts", 0)),
            "rounds": int(task.get("rounds", 0)),
            "launched_at": task.get("launched_at", ""),
            "last_status": task.get("last_status", ""),
            "worktree": task.get("worktree", ""),
            "pr": task.get("pr"),
            "sha": task.get("sha", ""),
            "verdict": task.get("verdict", ""),
            "findings": list(task.get("findings") or []),
            "notes": task.get("notes", ""),
            "audit_round": int(task.get("audit_round", 0) or 0),
            "verified_sha": task.get("verified_sha", ""),
            "head_drift": task.get("head_drift", ""),
            "phase": int(task.get("phase", 0) or 0),
            "work": task.get("work", ""),
            "round": int(task.get("round", 0) or 0),
            "target_branch": task.get("target_branch", ""),
            "base": task.get("base", ""),
        }
    return state


# ---------------------------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------------------------


def _cmd_check(args: argparse.Namespace) -> int:
    plan = load_plan(Path(args.plan))
    print(json.dumps({
        "plan": args.plan,
        "deadline": plan.get("deadline") or "abierto (continuo)",
        "base_sha": plan["base_sha"],
        "phases": [row["id"] for row in plan["phases"]],
        "limits": plan["limits"],
        "resources": plan.get("resources", {}),
        "adopted": [row["id"] for row in plan.get("adopted", [])],
    }, ensure_ascii=False, indent=1))
    return 0


def _cmd_tick(args: argparse.Namespace) -> int:
    plan = load_plan(Path(args.plan))
    dag = NightDag(plan, Wave2cLauncher(plan), state_dir=Path(args.state_dir),
                   bootstrap_thread=args.bootstrap_thread, dry_run=args.dry_run)
    summary = dag.tick()
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


def _cmd_status(args: argparse.Namespace) -> int:
    plan = load_plan(Path(args.plan))
    dag = NightDag(plan, Wave2cLauncher(plan), state_dir=Path(args.state_dir),
                   bootstrap_thread=args.bootstrap_thread, dry_run=True)
    print(json.dumps({"ticks": dag.state["ticks"], "last_tick": dag.state["last_tick"],
                      "launches_total": dag.state["launches_total"], "halt": dag.state["halt"],
                      "deadline": plan.get("deadline") or "abierto (continuo)", "tasks": dag.state["tasks"]},
                     ensure_ascii=False, indent=1))
    return 0


def _cmd_migrate(args: argparse.Namespace) -> int:
    plan = load_plan(Path(args.plan))
    legacy = json.loads(Path(args.from_state).read_text(encoding="utf-8"))
    state = migrate_state(legacy, plan)
    target = Path(args.state_dir)
    target.mkdir(parents=True, exist_ok=True)
    state_path = target / "state.json"
    if state_path.exists() and not args.force:
        raise SystemExit(f"{state_path} ya existe: usa --force para reemplazarlo")
    tmp = state_path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    os.replace(tmp, state_path)
    print(json.dumps({"state": str(state_path), "tasks": sorted(state["tasks"]),
                      "launches_total": state["launches_total"],
                      "threads": sum(1 for task in state["tasks"].values() if task.get("thread"))},
                     ensure_ascii=False, indent=1))
    return 0


def _cmd_run(args: argparse.Namespace) -> int:
    plan = load_plan(Path(args.plan))
    deadline = parse_iso(plan["deadline"]) if plan.get("deadline") else None
    until = parse_iso(args.until) if args.until else deadline
    if args.max_hours:
        capped = utcnow() + timedelta(hours=float(args.max_hours))
        until = min(until, capped) if until else capped
    if until and deadline and until > deadline:
        raise SystemExit("--until no puede alargar el deadline del plan (prolongar es otra decisión)")
    if until is None and str(plan.get("mode", "window")) != "continuous":
        raise SystemExit("sin deadline hace falta modo continuo explícito en el plan")
    state_dir = Path(args.state_dir)
    state_dir.mkdir(parents=True, exist_ok=True)
    lock = open(state_dir / "night_dag.lock", "w", encoding="utf-8")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("ya hay una ejecución con el cerrojo: no se arranca otra", file=sys.stderr)
        return 0
    dag = NightDag(plan, Wave2cLauncher(plan), state_dir=state_dir,
                   bootstrap_thread=args.bootstrap_thread, dry_run=args.dry_run)
    dag.log("run-start", pid=os.getpid(), until=iso(until) if until else "continuo",
            plan=args.plan, mode=plan.get("mode", "window"))
    poll = float(plan.get("poll_seconds", 50))
    while (until is None or utcnow() < until) and not dag.state["halt"]:
        try:
            dag.tick()
        except SystemExit:
            raise
        except Exception as error:  # noqa: BLE001  (un tick roto no tumba la noche)
            dag.log("tick-error", error=one_line(error, 800))
        time.sleep(poll)
    dag.log("run-stop", launches=dag.state["launches_total"], halt=dag.state["halt"],
            until=iso(until) if until else "continuo")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Plan nocturno en DAG sobre el pipeline de Quod")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, handler, help_text in (
        ("check", _cmd_check, "valida el plan y lo resume"),
        ("tick", _cmd_tick, "un tick (lanza lo que quepa)"),
        ("status", _cmd_status, "estado persistente del plan"),
        ("migrate", _cmd_migrate, "importa el estado de un supervisor anterior"),
        ("run", _cmd_run, "bucle continuo con final explícito"),
    ):
        command = sub.add_parser(name, help=help_text)
        command.add_argument("--plan", required=True, help="fichero JSON del plan")
        command.add_argument("--state-dir", default=str(DEFAULT_STATE_DIR),
                             help=f"directorio de estado (por defecto {DEFAULT_STATE_DIR}, fuera de git)")
        command.add_argument("--bootstrap-thread", default=os.environ.get("T3CODE_THREAD_ID", ""),
                             help="hilo que ocupa un cupo mientras siga vivo")
        if name in ("tick", "run"):
            command.add_argument("--dry-run", action="store_true", help="lee de verdad, no lanza")
        if name == "run":
            command.add_argument("--until", default="", help="final ISO; nunca posterior al deadline")
            command.add_argument("--max-hours", type=float, default=0.0, help="tope adicional en horas")
        if name == "migrate":
            command.add_argument("--from", dest="from_state", required=True,
                                 help="state.json del supervisor anterior")
            command.add_argument("--force", action="store_true", help="reemplaza el estado de destino")
        command.set_defaults(handler=handler)
    args = parser.parse_args(argv)
    return args.handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
