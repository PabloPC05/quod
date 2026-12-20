#!/usr/bin/env python3
"""Scheduler de **tareas** para todas las oleadas con spec congelada (`run_wave2_queue.py tasks …`).

Nació en la Oleada 2C (`dev-machine`, Navarra y Bizkaia) y desde el ADR 013 sirve también a las
oleadas estatales (`sociedades`, `isd_donaciones`, IVA, cotizaciones, LSC, LGT, …): el motor es el
mismo y lo único que cambia es de dónde salen las tareas y a qué rama se integran. La cola por
tickets (`run_wave2_queue.py run`) reserva dos agentes por ticket y espera a que los dos terminen:
con 9 agentes DeepSeek eso deja huecos cada vez que un rol acaba antes que el otro. Aquí la unidad
es la **tarea** (un rol de un ticket, un Planner, un auditor, un fuzz), y el scheduler mantiene
exactamente `--max-workers` agentes vivos:

- **Cola priorizada sin barreras.** En cuanto se libera un slot entra la siguiente tarea `READY`
  de menor `priority` (desempate FIFO por `seq`). P0 = `F0` (Planner), `rebase_only` y las
  correcciones del auditor (`<ticket>:fixN`); P1 = `F2`/`F3` (auditor y fuzz diferencial, se crean
  solos al fusionarse su `F1`): se drenan **antes** que cualquier Coder/Oracle nuevo para que una cola
  continua de tickets nuevos no deje los módulos ya implementados sin cerrar; P2 = `F1` (por
  defecto, o el `slug=N` que fije `--priority`); P4 = backfill.
- **Fichero de tareas vivo** (`_target/wave_state_dev.json`): se relee en cada ciclo y toda
  escritura es leer-modificar-escribir bajo `flock` y `os.replace`, así que Opus puede
  `tasks add`/`tasks seed`/`tasks approve` en caliente sin pisar al scheduler. La cola de la 2C
  se sigue arrancando con `--tasks-file _target/wave_2c_dev.json`.
- **Lanzamiento sin bloquear**: `t3 thread start <worktree-del-pool> -` sin `--wait`; el estado se
  sondea con `t3 thread show <id> --json`. Eso permite `TASK_TIMEOUT_SEC` (900 s) e
  `IDLE_TIMEOUT_SEC` (240 s sin actividad en el hilo ni en el worktree). `t3` v0.1.15 no tiene
  interrupt por CLI: en timeout la tarea pasa a `ESCALATED`, el slot se libera al instante y el
  worktree queda en **cuarentena** hasta que su hilo esté ocioso (el pool repone uno nuevo si hace
  falta).
- **Entrega tardía tras un `timeout`/`idle`**: el hilo escalado puede seguir trabajando y dejar
  commits válidos en su rama; cuando su hilo queda ocioso el scheduler los recupera tal cual
  (`VERIFYING`, o `REVIEW_OPUS` si es un Planner) **sin relanzar el agente**, y no acepta un sha
  que el merge_worker ya rechazó (`rejected_head`), ni el mismo sha dos veces, ni un cierre con
  `needs_adr` o con un `check` en `fail`. El worktree en cuarentena no se libera mientras su hilo
  siga vivo.
- **Parejas en el limbo** (`tasks feeder`): el `merge_worker` solo fusiona la pareja cuando los dos
  roles están en `VERIFYING`, así que una pareja con un rol `VERIFYING` y el otro `ESCALATED` se
  quedaba quieta para siempre —no forma unidad, no se relanza y `idle()` la da por terminada—. El
  feeder la clasifica con la misma evidencia que miraría el `merge_worker` (el cierre del ticket
  antes que el cruce) y **no fusiona nunca media pareja**: si el hermano dejó una entrega nueva y
  su cierre no bloquea, la recoge la entrega tardía de arriba; si el `timeout`/`idle` se quedó sin
  entrega, lo relanza **una vez** (`MAX_PAIR_RECOVERIES`, sin gastar intento); y si no hay salida
  automática —cierre con `needs_adr`, duda de severidad `alta`, comprobación en `fail`, fallos
  gastados o entrega ya rechazada— cierra la mitad entregada con la evidencia y el motivo
  (`needs_adr` se distingue de `severity` y de `verify`), que es lo que Opus necesita para
  desbloquearla con `tasks retry`. El cierre no gasta reintentos y es idempotente por
  `hermano@sha`. `tasks feeder` sin `--apply` solo imprime el plan y no escribe nada.
- **Backoff por tarea** ante 429 / rate limit (`RATE_LIMIT_RE`): la tarea vuelve a `READY` con
  `not_before`, nunca hay pausa global.
- **Pool de 14 worktrees persistentes** (`wt-st-01`..`wt-st-14` en `<repo>/../quod-pool/`;
  `--pool-prefix wt-2c-` recupera el pool de la 2C), desacoplado de los slots. Cada worktree se
  registra una vez como proyecto de T3
  (`tasks pool init` → `t3 project add <ruta> --title quod-pool-NN`) y el hilo se lanza con
  `t3 thread start <ruta> -` **sin** `--worktree`. Fallback: `--pool-mode t3-worktree` lanza con
  `--worktree <base> --branch <rama>` (como la cola por tickets) y el pool es lógico (14 plazas).
- **`merge_worker` único y secuencial** (un hilo): unidad = ticket (Coder + Oracle en
  `VERIFYING`) o tarea suelta (auditor, Planner aprobado, fuzz). Rebase sobre `target_branch` →
  `verify-scope --base <target>` → `cross_check_wave2.py` → `wire_wave2.py --register-existing`
  → `integrate_wave2.py` → `generate_symbol_index.py` (y el cableado completo tras un Planner) →
  **comprobación de que todo módulo con fichero está registrado en `clerk.toml`** →
  `check_boundaries.py` → `check_contracts.py` → smoke (`clerk typecheck` global) → un único commit
  → fast-forward del target. Ni el commit ni el registro pueden quedar sin hacer: si fallan, el
  target no avanza y el reintento es de infraestructura (no gasta intento del Coder). Es lo que
  perdía el registro de `ip_2026` y de las oleadas estatales cuando la rama nació antes de cablear
  su fragmento.
- **Estados**: `BLOCKED` → `READY` → `RUNNING` → `VERIFYING` → (`REVIEW_OPUS`, solo Planner) →
  `MERGING` → `MERGED`; `ESCALATED` (con `_target/wave_state_escalations/<tarea>.diff` y `.err`).
- **`_target/wave_state_status.json`**: resumen compacto reescrito en cada ciclo; es lo único que
  lee el orquestador. Publica las dos medidas de arranque (`disk`, `memory`).
- **Límites de arranque por disco y memoria**: con el disco por debajo de `--min-free-disk-pct` /
  `--min-free-disk-gb` o la RAM disponible por debajo de `--min-free-mem-pct` /
  `--min-free-mem-gb` no se lanzan tareas `F1` nuevas (auditor, fuzz, correcciones y rebases sí,
  cierran lo ya empezado). Las tareas frenadas se quedan en `READY` con su estado en el fichero, así
  que la cola se reanuda sola al recuperarse el recurso y un reinicio no pierde ninguna. La medida
  es inyectable (tests) y una que no se puede tomar no frena a nadie.
- **`tasks seed <slug> [<slug> …]`**: siembra en caliente las tareas `F1` (Coder + Oracle) de cada
  ticket del fragmento que no esté `contrastado`/`auditado`/`validado_aeat` en `docs/COVERAGE.md`, con las
  mismas dependencias que la expansión de un Planner aprobado y sin duplicar ninguna.

Multi-oleada sin cambiar el motor: el target de integración de una tarea es la rama base (`main`)
salvo que la tarea diga otra (`--target-for slug=rama` en la expansión y `--target` en `tasks add`),
la prioridad `F1` es 2 salvo que `--priority slug=N` diga otra, y el slug de una tarea puede ser
cualquier fragmento de `docs/backlog_fragments.py`, no solo los territorios de la 2C.

Reglas de la Oleada 2 que este módulo hereda sin tocarlas: el Oracle nunca recibe nada del Coder
(`oracle_feedback` + `assert_oracle_isolation`), la puerta de archivos por rol es `verify-scope`, y
Gipuzkoa y Álava son de `luffy`: cualquier tarea suya se rechaza salvo `--allow-slugs`.
"""

from __future__ import annotations

import argparse
import contextlib
import copy
import fnmatch
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from dataclasses import dataclass, field, fields, replace
from pathlib import Path
from typing import Callable, Collection, Iterable, Mapping, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (fragmentos de todas las oleadas)
import orchestrate_wave2  # noqa: E402
import run_wave2_queue as rq  # noqa: E402

ROOT = rq.ROOT

# --------------------------------------------------------------------------------------------
# Constantes (todas sobreescribibles por flag)
# --------------------------------------------------------------------------------------------

# Nombres por defecto de la cola multi-oleada. La de la 2C sigue disponible con
# `--tasks-file _target/wave_2c_dev.json --status-file _target/wave2c_status.json
# --pool-prefix wt-2c-`; sus escaladas eran `_target/wave2c_escalations/`.
TASKS_FILE = rq.TARGET_DIR / "wave_state_dev.json"
STATUS_FILE = rq.TARGET_DIR / "wave_state_status.json"
POOL_FILE = rq.TARGET_DIR / "wave_state_pool.json"
SCHEDULER_LOCK = rq.TARGET_DIR / "wave_state_scheduler.lock"
ESCALATION_DIR = rq.TARGET_DIR / "wave_state_escalations"
FUZZ_DIR = rq.TARGET_DIR / "wave_state_fuzz"

STAGGER_SEC = 4.0
TASK_TIMEOUT_SEC = 1800.0
IDLE_TIMEOUT_SEC = 300.0
MAX_RETRIES = 2
# Recuperaciones de una entrega que llega después del `timeout`/`idle`, por tarea. Cada una exige
# un sha nuevo, así que el tope acota el caso raro (el hilo se pasa del tope tres veces) sin abrir
# un bucle de reintentos.
MAX_LATE_RECOVERIES = 2
# Escaladas que no son un fallo del agente: su rama puede recibir la entrega después.
RECOVERABLE_ESCALATIONS = ("timeout", "idle")
# Relanzamientos de una **pareja** por su hermano transitorio (timeout/idle sin entrega). Es un tope
# aparte del de `MAX_RETRIES` porque no gasta intento del agente: acota el caso en que el hilo se
# muere siempre antes de escribir y la pareja no puede cerrarse sola ni quedarse en el limbo.
MAX_PAIR_RECOVERIES = 1
# Prioridad de la evidencia al cerrar una pareja: es la misma que aplica `merge_worker` (el cierre
# del ticket se mira antes que el cruce) y la primera que salga es la que se le enseña a Opus.
PAIR_EVIDENCE_ORDER = ("needs_adr", "severity", "verify")
# El `kind` del cierre se traduce al motivo que usa la cola: una comprobación en rojo (o un cierre
# ilegible) es `verify`, que es lo que el `merge_worker` devuelve como `verify_failed`.
PAIR_EVIDENCE_KIND = {"check": "verify", "malformed": "verify"}
TICK_SEC = 1.0
POLL_SEC = 10.0
RATE_LIMIT_BACKOFF_BASE = 30.0
RATE_LIMIT_BACKOFF_MAX = 600.0
MERGE_RETRY_SEC = 60.0
# Tope de reintentos por caída de infraestructura del cruce ciego sin gastar intento al Coder.
MAX_INFRA_RETRIES = 3

# Guarda de disco: con menos de este espacio libre (porcentaje o GB, el que salte antes) no se
# lanzan tareas `F1` nuevas (las de auditor, fuzz, corrección y rebase siguen: cierran lo ya hecho).
# `0` desactiva el criterio. Se mide en el repo y en el directorio del pool de worktrees.
DISK_MIN_FREE_PCT = 10.0
DISK_MIN_FREE_GB = 10.0
DISK_WARN_EVERY_SEC = 600.0
# Guarda de memoria: con menos de este porcentaje de RAM disponible (o por debajo del mínimo
# absoluto) no se lanzan tareas `F1` nuevas; auditor, fuzz, correcciones y rebases siguen saliendo y
# las tareas frenadas se quedan en `READY`, así que la cola se reanuda sola cuando la máquina
# respira. `0` desactiva el criterio.
MEM_MIN_FREE_PCT = 10.0
MEM_MIN_FREE_GB = 4.0
MEMORY_WARN_EVERY_SEC = 600.0
# `vm_stat` es un proceso: en macOS la medida se cachea para no lanzarlo en cada ciclo.
MEMORY_PROBE_CACHE_SEC = 30.0
# Limpieza segura de lo que el scheduler genera: ramas de tareas ya fusionadas y, solo con el disco
# bajo, la caché de compilación de los worktrees del pool que nadie usa.
CLEANUP_EVERY_SEC = 900.0
CLEANUP_BRANCH_PREFIX = "wave-2c/"
PROTECTED_BRANCHES = ("main", "master", "auto/staging")
PROTECTED_BRANCH_PREFIXES = ("auto/",)
RECLAIM_DIRS = ("_build",)

POOL_SIZE = 14
# Rondas de corrección automática que puede pedir un auditor antes de escalar a Opus.
MAX_AUDIT_FIX_ROUNDS = 2
AUDIT_FIX_HEADER = (
    "El Blind Auditor ha rechazado el módulo de este ticket, que ya está en el target. Corrige SOLO "
    "lo que señala (sin tocar el texto legal fijado salvo para completarlo literalmente desde "
    "`sources/`, y con el redondeo único de ADR 003 §3.d); los tests del Oracle que ya están en el "
    "target deben seguir en verde. Hallazgos:\n\n"
)
POOL_EXTRA_LIMIT = 6  # reposiciones por cuarentena por encima de las 14 plazas
POOL_PREFIX = "wt-st-"  # `--pool-prefix wt-2c-` recupera el pool de la Oleada 2C
POOL_PREFIX_2C = "wt-2c-"
POOL_PROJECT_PREFIX = "quod-pool-"
POOL_MODES = ("project", "t3-worktree")
# `git clean -fdx` respeta lo que acelera la compilación (caché de `clerk` y del devShell).
CLEAN_KEEP = ("_build", "_target/nix-bin", ".direnv", "result")

KINDS = ("agent", "cross_check", "mechanical")
ROLES = ("planner", "coder", "oracle", "auditor", "fuzz", "rebase", "general")
PHASES = ("F0", "F1", "F2", "F3", "P4", "REFREEZE")
STATES = (
    "BLOCKED",
    "READY",
    "RUNNING",
    "VERIFYING",
    "REVIEW_OPUS",
    "MERGING",
    "MERGED",
    "ESCALATED",
)
ACTIVE_STATES = ("RUNNING", "VERIFYING", "MERGING")

# Reparto de territorios de la 2C (`docs/WAVE2C_DUAL_OPUS.md` §1): dev-machine lleva Navarra y
# Bizkaia; Gipuzkoa y Álava son de `luffy` y aquí no entran nunca (salvo `--allow-slugs`).
FOREIGN_CCAA = {"gipuzkoa": "luffy", "alava": "luffy"}
FOREIGN_TICKET_PREFIXES = ("W2-SS-", "W2-VI-")
# Prioridades de la cola (menor = antes; desempate FIFO por `seq`). El orden drena lo ya
# implementado antes de abrir frentes nuevos: P0 (Planner, `rebase_only`, correcciones del auditor)
# → P1 (auditor y fuzz diferencial) → P2 (Coder/Oracle nuevos) → P4 (backfill).
PRIORITY_FIX = 0
PRIORITY_AUDIT = 1
# Prioridad de las tareas `F1`: 2 para todos los slugs y `--priority slug=N` (repetible) la cambia.
DEFAULT_F1_PRIORITY = 2
PRIORITY_BACKFILL = 4
PHASE_PRIORITY = {
    "F0": PRIORITY_FIX,
    "F2": PRIORITY_AUDIT,
    "F3": PRIORITY_AUDIT,
    "F1": DEFAULT_F1_PRIORITY,
    "P4": PRIORITY_BACKFILL,
}
# Fase sin entrada en `PHASE_PRIORITY`: detrás del trabajo nuevo, delante del backfill.
FALLBACK_PRIORITY = 3

# Estados de `docs/COVERAGE.md` con la fase F1 (Coder + Oracle cruzados) ya hecha: `tasks seed` no
# los siembra. `contrastado` = F1 integrada, auditor pendiente; `auditado` = además cerrado por el
# Blind Auditor (`integrate_wave2.py --audited`).
COVERAGE_DONE_STATES = ("contrastado", "auditado", "validado_aeat")
# Ficheros compartidos que un agente de F1 no puede tocar nunca: los regenera el merge_worker.
F1_FORBIDDEN_FILES = (
    "clerk.toml",
    "docs/COVERAGE.md",
    "docs/SYMBOLS_INDEX.md",
    "docs/WAVE2_BACKLOG.json",
    "docs/WAVE4_BACKLOG.json",
    "docs/WAVE5_BACKLOG.json",
    "docs/WAVE6_BACKLOG.json",
    "docs/wave2_backlog/",
    "docs/wave4_backlog/",
    "docs/wave5_backlog/",
    "docs/wave6_backlog/",
)

# Plaza de compilación compartida de la máquina (`scripts/clerk_slot.sh`, `QUOD_CLERK_SLOTS`).
SMOKE_COMMAND = ("nix", "develop", "--command", "scripts/clerk_slot.sh", "clerk", "typecheck")
FUZZ_SHELL = (
    "python3 scripts/generate_ccaa_fuzzing.py --ccaa {ccaa} --module {module} --out {out} && "
    # Sin `_target/python` el puente salta todos los tests y pytest sale con 5 (nada ejecutado).
    "LD_LIBRARY_PATH= scripts/clerk_slot.sh clerk build >/dev/null && "
    "QUOD_FUZZ_PROFILE=fast PYTHONPATH=tests/fuzzing python3 -m pytest {out} -q -n auto"
)

BUSY_THREAD_STATES = ("running", "starting", "queued", "pending", "working", "busy")
FAILED_THREAD_STATES = ("failed", "error", "errored", "interrupted", "cancelled", "canceled")


def now_iso(clock: Callable[[], float] = time.time) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(clock()))


def one_line(text: str, limit: int = 200) -> str:
    """Primera línea útil de un error, acotada: el status no lleva logs largos."""
    for line in (text or "").splitlines():
        line = line.strip()
        if line:
            return line[:limit]
    return ""


# --------------------------------------------------------------------------------------------
# Tareas y fichero de tareas
# --------------------------------------------------------------------------------------------


@dataclass
class Task:
    """Una tarea de la cola 2C. Los campos de la spec más lo que hace falta para reanudar."""

    id: str
    kind: str = "agent"
    role: str = "coder"
    ticket: str = ""
    ccaa: str = ""
    phase: str = "P4"
    priority: int = 4
    depends_on: list[str] = field(default_factory=list)
    files_owned: list[str] = field(default_factory=list)
    target_branch: str = rq.BASE_BRANCH
    state: str = "BLOCKED"
    attempts: int = 0
    branch: str = ""
    worktree: str = ""
    thread_id: str = ""
    pid: int = 0
    started_at: str = ""
    last_error: str = ""
    rebase_only: bool = False
    # Extras de funcionamiento (no los escribe Opus).
    seq: int = 0
    approved: bool = False
    oracle_branch: str = ""  # solo `cross_check`: la rama del Oracle a cruzar con `branch`
    brief: str = ""  # solo rol `general`: el encargo, sin ticket del backlog (P4 de mantenimiento)
    feedback: str = ""
    not_before: float = 0.0
    rate_limit_hits: int = 0
    started_ts: float = 0.0
    activity_ts: float = 0.0
    activity_sig: str = ""
    pool_slot: str = ""
    launch_head: str = ""  # sha que un reintento tiene que mover para contar como entrega nueva
    # sha de la rama que el merge_worker rechazó (cruce en rojo): volver a fusionarlo sin cambios
    # solo gastaría otro intento. Una entrega que nunca llegó al merge (timeout, hilo cortado) no
    # deja `rejected_head` y cuenta aunque el reintento no haga commits nuevos.
    rejected_head: str = ""
    # Por qué se escaló (`timeout`, `idle`, `fail`, `merge`, …). Las tareas escaladas antes de
    # existir este campo lo llevan en el prefijo de `last_error` (ver `escalation_kind`).
    escalation: str = ""
    # Última entrega tardía aceptada y cuántas van: el mismo sha no se acepta dos veces y el tope
    # (`MAX_LATE_RECOVERIES`) evita cualquier bucle.
    recovered_head: str = ""
    recoveries: int = 0
    # sha cuya entrega tardía no se aceptó (cierre con `needs_adr`/`fail`): se avisa una sola vez.
    recovery_blocked: str = ""
    # Pareja Coder+Oracle que no puede cerrarse: `pair_blocker` es el hermano escalado, `pair_reason`
    # la evidencia que la para (`needs_adr`, `severity`, `verify`, `timeout`, `fail`, `merge`, …),
    # `pair_settled` la clave ya cerrada (idempotencia: no se cierra dos veces lo mismo) y
    # `pair_recoveries` los relanzamientos del hermano transitorio (tope `MAX_PAIR_RECOVERIES`).
    pair_blocker: str = ""
    pair_reason: str = ""
    pair_settled: str = ""
    pair_recoveries: int = 0
    history: list[str] = field(default_factory=list)

    def note(self, message: str, clock: Callable[[], float] = time.time) -> None:
        self.history.append(f"{now_iso(clock)} {message}")
        del self.history[:-30]

    def to_dict(self) -> dict:
        return {item.name: copy.deepcopy(getattr(self, item.name)) for item in fields(self)}

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        known = {item.name for item in fields(cls)}
        values = {key: copy.deepcopy(value) for key, value in data.items() if key in known}
        task = cls(**values)
        task.id = str(task.id)
        task.priority = int(task.priority or 0)
        task.attempts = int(task.attempts or 0)
        task.recoveries = int(task.recoveries or 0)
        task.depends_on = [str(dep) for dep in task.depends_on or []]
        task.files_owned = [str(path) for path in task.files_owned or []]
        return task

    @property
    def is_agent(self) -> bool:
        return self.kind == "agent"


def queue_key(task: Task) -> tuple[int, int]:
    """Orden de lanzamiento: `rebase_only` primero, luego `priority`, y FIFO por `seq`."""
    return (PRIORITY_FIX if task.rebase_only else task.priority, task.seq)


def foreign_reason(task: Task, allowed: Collection[str] = ()) -> str:
    """Motivo por el que la tarea es de otro territorio (vacío si es de esta máquina).

    `allowed` es `--allow-slugs`: una lista de slugs que esta máquina sí lanza aunque sean de otro
    territorio (los tests y las máquinas de repuesto lo usan).
    """
    if task.ccaa in FOREIGN_CCAA and task.ccaa not in set(allowed):
        return f"`{task.ccaa}` es territorio de `{FOREIGN_CCAA[task.ccaa]}`: dev-machine no la lanza"
    if any(task.ticket.startswith(prefix) for prefix in FOREIGN_TICKET_PREFIXES) and not allowed:
        return f"`{task.ticket}` es de Gipuzkoa/Álava (territorio de `luffy`)"
    return ""


def task_problems(task: Task, allowed: Collection[str] = ()) -> list[str]:
    """Lo que hace inválida una tarea (se marca `ESCALATED` y no se lanza nunca)."""
    problems: list[str] = []
    reason = foreign_reason(task, allowed)
    if reason:
        problems.append(reason)
    if task.kind not in KINDS:
        problems.append(f"kind desconocido '{task.kind}' (válidos: {', '.join(KINDS)})")
    if task.role not in ROLES:
        problems.append(f"rol desconocido '{task.role}' (válidos: {', '.join(ROLES)})")
    if task.phase not in PHASES:
        problems.append(f"fase desconocida '{task.phase}' (válidas: {', '.join(PHASES)})")
    if task.state not in STATES:
        problems.append(f"estado desconocido '{task.state}'")
    if task.phase == "F1":
        touched = [
            path
            for path in task.files_owned
            if any(path == bad or (bad.endswith("/") and path.startswith(bad)) for bad in F1_FORBIDDEN_FILES)
        ]
        if touched:
            problems.append(
                "F1 no puede tocar clerk.toml ni índices (los regenera el merge_worker): "
                + ", ".join(touched)
            )
    return problems


def escalation_kind(task: Task) -> str:
    """Motivo por el que la tarea está `ESCALATED` (`timeout`, `idle`, `fail`, `merge`, …).

    El estado escrito antes de existir el campo `escalation` solo guarda el motivo en el prefijo de
    `last_error` (`timeout: …`, `idle: …`, `3 fallo(s): …`), así que se lee de ahí sin perder esas
    tareas ni clasificarlas como un motivo desconocido.
    """
    if task.escalation:
        return task.escalation
    match = re.match(r"(timeout|idle)\b", task.last_error or "")
    if match:
        return match.group(1)
    return "fail" if re.match(r"\d+ fallo\(s\)", task.last_error or "") else ""


@dataclass(frozen=True)
class PairLimbo:
    """Una pareja Coder+Oracle que no puede cerrarse: un rol `VERIFYING` espera a un hermano `ESCALATED`.

    El `merge_worker` solo fusiona la pareja cuando los dos roles están en `VERIFYING`, así que sin
    esto la mitad entregada se queda esperando para siempre: no forma unidad, no se relanza y
    `idle()` da la cola por terminada con la pareja dentro. `action` dice qué se hace con ella y
    `reason` con qué evidencia (la que el `merge_worker` miraría primero).
    """

    ticket: str
    target: str
    waiting_id: str
    blocker_id: str
    action: str  # late | relaunch | settle
    reason: str
    detail: str = ""
    head: str = ""  # sha del hermano que sostiene la decisión
    thread_id: str = ""

    def to_dict(self) -> dict:
        return {
            "ticket": self.ticket,
            "target": self.target,
            "waiting": self.waiting_id,
            "blocker": self.blocker_id,
            "action": self.action,
            "reason": self.reason,
            "detail": self.detail,
            "head": self.head,
        }


def pair_limbos(tasks: Sequence[Task]) -> list[PairLimbo]:
    """Parejas con un rol `VERIFYING` y el otro `ESCALATED`, por ticket y target.

    Solo mira el estado de la cola (barato y determinista): la evidencia del cierre la añade
    `Scheduler.pair_triage`. Una pareja con los dos roles escalados, los dos verificando o con uno
    fusionado no es un limbo: se cerró o le queda camino por su cuenta. `action` de partida es
    `late` cuando el hermano se escaló por `timeout`/`idle` (la entrega tardía puede llegar y la
    recoge el camino que ya existe) y `settle` en el resto.
    """
    pairs: dict[tuple[str, str], list[Task]] = {}
    for task in tasks:
        if task.kind != "agent" or task.role not in ("coder", "oracle") or not task.ticket:
            continue
        pairs.setdefault((task.ticket, task.target_branch), []).append(task)
    limbos: list[PairLimbo] = []
    for (ticket, target), members in pairs.items():
        waiting = [task for task in members if task.state == "VERIFYING"]
        blocked = [task for task in members if task.state == "ESCALATED"]
        if len(waiting) != 1 or len(blocked) != 1:
            continue
        blocker, waiting_task = blocked[0], waiting[0]
        kind = escalation_kind(blocker)
        limbos.append(
            PairLimbo(
                ticket=ticket,
                target=target,
                waiting_id=waiting_task.id,
                blocker_id=blocker.id,
                action="late" if kind in RECOVERABLE_ESCALATIONS else "settle",
                reason=kind,
                detail=one_line(blocker.last_error, 200),
                thread_id=blocker.thread_id,
            )
        )
    return sorted(limbos, key=lambda limbo: (limbo.target, limbo.ticket))


@dataclass(frozen=True)
class ReportBlocker:
    """Un motivo tipado por el que un cierre no se acepta solo (`kind` es la evidencia)."""

    kind: str  # needs_adr | severity | check | malformed
    message: str


def report_blocker_details(report: object) -> list[ReportBlocker]:
    """Bloqueos del cierre con su tipo, en el orden en que los lee el `merge_worker`.

    El tipo es lo que permite distinguir `needs_adr` (hace falta un ADR) de `severity` (duda alta
    sin ADR) y de `check` (una comprobación en rojo): las tres paran la fusión, pero solo la primera
    la puede desbloquear un ADR.
    """
    if not isinstance(report, dict):
        return [ReportBlocker("malformed", "el cierre no es un objeto JSON")]
    blockers: list[ReportBlocker] = []
    doubts = report.get("open_doubts")
    for doubt in doubts if isinstance(doubts, list) else []:
        if isinstance(doubt, dict) and (doubt.get("needs_adr") or doubt.get("severity") == "alta"):
            summary = one_line(str(doubt.get("summary") or ""), 120)
            kind = "`needs_adr`" if doubt.get("needs_adr") else "severidad alta"
            blockers.append(
                ReportBlocker(
                    "needs_adr" if doubt.get("needs_adr") else "severity",
                    f"duda con {kind} en el art. {doubt.get('article') or '—'}: {summary}",
                )
            )
    checks = report.get("checks_run")
    for check in checks if isinstance(checks, list) else []:
        if isinstance(check, dict) and str(check.get("status") or "") == "fail":
            blockers.append(
                ReportBlocker(
                    "check",
                    f"comprobación en `fail`: {one_line(str(check.get('command') or ''), 120)}",
                )
            )
    return blockers


def report_blockers(report: object) -> list[str]:
    """Motivos por los que un cierre no se acepta solo: duda con `needs_adr` o `check` en `fail`.

    Son los dos casos que `collect_reports.py --strict` y `escalation_reasons` paran en el cierre
    (AGENTS.md §5.6): exigen una decisión de Opus, no una fusión automática.
    """
    return [blocker.message for blocker in report_blocker_details(report)]


class TaskStore:
    """`_target/wave_2c_dev.json`: leer-modificar-escribir atómico bajo `flock`.

    El cerrojo va en un fichero hermano (`.lock`) porque `os.replace` cambia el inodo del fichero
    de datos. Lo comparten el scheduler, su `merge_worker` y los subcomandos `tasks add/approve/
    retry` que lanza Opus, así que nadie escribe sobre una lectura vieja.
    """

    def __init__(self, path: Path):
        self.path = path
        self._lock = threading.RLock()

    @contextlib.contextmanager
    def _locked(self):
        import fcntl

        self.path.parent.mkdir(parents=True, exist_ok=True)
        lock_path = self.path.with_name(self.path.name + ".lock")
        with self._lock, open(lock_path, "a+", encoding="utf-8") as handle:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)

    def _read(self) -> dict:
        if not self.path.is_file():
            return {"version": 1, "seq": 0, "tasks": []}
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise RuntimeError(f"{self.path}: JSON ilegible ({error}); no se sobrescribe") from error
        if isinstance(data, list):
            data = {"version": 1, "tasks": data}
        data.setdefault("tasks", [])
        data.setdefault("seq", 0)
        return data

    def load(self) -> list[Task]:
        with self._locked():
            return [Task.from_dict(raw) for raw in self._read()["tasks"] if isinstance(raw, dict)]

    @contextlib.contextmanager
    def edit(self):
        """Bloque de edición: `with store.edit() as tasks:` (lista de `Task` mutable)."""
        with self._locked():
            data = self._read()
            tasks = [Task.from_dict(raw) for raw in data["tasks"] if isinstance(raw, dict)]
            before = [task.to_dict() for task in tasks]
            seq = int(data.get("seq") or 0)
            for task in tasks:
                if not task.seq:
                    seq += 1
                    task.seq = seq
            holder = _TaskList(tasks, seq)
            yield holder
            after = [task.to_dict() for task in holder.tasks]
            if after == before and holder.seq == int(data.get("seq") or 0):
                return
            data["tasks"] = after
            data["seq"] = holder.seq
            data["updated_at"] = now_iso()
            temporary = self.path.with_name(self.path.name + ".tmp")
            temporary.write_text(
                json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            os.replace(temporary, self.path)


class _TaskList(list):
    """Lista de tareas con su contador FIFO (`seq`) y búsqueda por id."""

    def __init__(self, tasks: list[Task], seq: int):
        super().__init__(tasks)
        self.seq = seq

    @property
    def tasks(self) -> list[Task]:
        return list(self)

    def get(self, task_id: str) -> Task | None:
        for task in self:
            if task.id == task_id:
                return task
        return None

    def add(self, task: Task) -> Task:
        if self.get(task.id) is not None:
            raise ValueError(f"ya existe una tarea con id '{task.id}'")
        self.seq += 1
        task.seq = self.seq
        self.append(task)
        return task


# --------------------------------------------------------------------------------------------
# Runners: T3 sin bloquear (pool) y de mentira
# --------------------------------------------------------------------------------------------


@dataclass
class ThreadStatus:
    """Estado de un hilo resumido para el scheduler."""

    state: str = "done"  # running | done | failed | waiting | unknown
    updated_at: str = ""
    item_count: int = 0
    worktree: str = ""
    branch: str = ""
    error: str = ""

    @property
    def busy(self) -> bool:
        return self.state == "running"

    @property
    def signature(self) -> str:
        return f"{self.updated_at}|{self.item_count}"


def classify_thread(data: object) -> ThreadStatus:
    """`t3 thread show <id> --json` → `ThreadStatus` (formato de t3 v0.1.15).

    Visto en `dev-machine`: `{"thread": {"status": "running|completed|waiting", "activeRunId",
    "updatedAt", "itemCount", "worktreePath", "branch", …}, "messages": […], "error": …}`.
    """
    if not isinstance(data, dict):
        return ThreadStatus(state="unknown")
    thread = data.get("thread") if isinstance(data.get("thread"), dict) else data
    status = str(thread.get("status") or "").lower()
    error = data.get("error")
    error_text = json.dumps(error, ensure_ascii=False) if error else ""
    if status in BUSY_THREAD_STATES:
        state = "running"
    elif status in FAILED_THREAD_STATES:
        state = "failed"
    elif status == "waiting":
        state = "waiting"
    elif status:
        state = "done"
    else:
        state = "running" if thread.get("activeRunId") else "done"
    if state in ("failed", "waiting") and not error_text:
        messages = data.get("messages") if isinstance(data.get("messages"), list) else []
        if messages:
            error_text = json.dumps(messages[-1], ensure_ascii=False)[:2000]
    return ThreadStatus(
        state=state,
        updated_at=str(thread.get("updatedAt") or ""),
        item_count=int(thread.get("itemCount") or 0),
        worktree=str(thread.get("worktreePath") or ""),
        branch=str(thread.get("branch") or ""),
        error=error_text,
    )


class T3PoolRunner(rq.T3Runner):
    """`T3Runner` sin `--wait`: arranca el hilo en un worktree del pool y luego se sondea."""

    def start(
        self,
        cwd: Path,
        prompt: str,
        *,
        title: str,
        thinking: str,
        worktree_base: str = "",
        branch: str = "",
    ) -> rq.AgentRun:
        argv = [
            *self.executable,
            "thread",
            "start",
            str(cwd),
            "-",
            "--title",
            title,
            "--provider",
            self.provider,
            "--model",
            self.model,
            "--option",
            f"{self.effort_option}={thinking}",
        ]
        if worktree_base:  # fallback `--pool-mode t3-worktree`
            argv += ["--worktree", worktree_base, "--branch", branch]
        argv.append("--json")
        result = self._exec(argv, cwd if cwd.is_dir() else self.root, prompt)
        return rq.AgentRun(
            thread_id=rq.thread_id_of(result.stdout),
            ok=result.returncode == 0,
            exit_code=result.returncode,
            output=result.output,
            branch=branch,
            worktree=rq.worktree_path_of(result.stdout),
            thinking=thinking,
        )

    def status(self, thread_id: str) -> ThreadStatus:
        result = self._exec(
            [*self.executable, "thread", "show", thread_id, "--json", "--messages", "1"],
            self.root,
            None,
        )
        if result.returncode != 0:
            return ThreadStatus(state="unknown", error=one_line(result.output))
        try:
            return classify_thread(json.loads(result.stdout or "{}"))
        except json.JSONDecodeError:
            return ThreadStatus(state="unknown", error="`t3 thread show` no devolvió JSON")


class FixedStatuses:
    """Runner de solo lectura que contesta lo mismo por todos los hilos (`tasks feeder --threads`).

    Sirve para simular la vivacidad de los hilos de otra máquina: `idle` los da por terminados y
    `live` los da por vivos. No arranca nada y no escribe: el plan se calcula con el mismo código
    que el scheduler.
    """

    def __init__(self, state: str = "done"):
        self.state = state

    def status(self, thread_id: str) -> ThreadStatus:
        return ThreadStatus(state=self.state)

    def start(self, *_args, **_kwargs):
        raise RuntimeError("el feeder no lanza agentes")


class MockPoolRunner(rq.MockRunner):
    """Runner de mentira para los tests y `--runner mock`: sin cuota y sin hilos reales.

    `script[thread] = [ThreadStatus, …]` fija lo que devuelve cada sondeo (el último se repite);
    `start_hook(task_title)` puede devolver un `AgentRun` (p. ej. un 429 al arrancar).
    """

    def __init__(self, *, start_hook: Callable[[str], rq.AgentRun | None] | None = None):
        super().__init__()
        self.start_hook = start_hook
        self.script: dict[str, list[ThreadStatus]] = {}
        self.default_status = ThreadStatus(state="done")
        self.started: list[dict] = []
        self._counter = 0
        self._lock = threading.Lock()

    def start(self, cwd, prompt, *, title, thinking, worktree_base="", branch=""):
        with self._lock:
            self._counter += 1
            thread_id = f"mock-thread-{self._counter}"
            self.started.append(
                {"thread": thread_id, "cwd": str(cwd), "title": title, "prompt": prompt,
                 "thinking": thinking, "worktree_base": worktree_base, "branch": branch}
            )
        forced = self.start_hook(title) if self.start_hook else None
        if forced is not None:
            return forced
        return rq.AgentRun(thread_id=thread_id, ok=True, branch=branch, thinking=thinking)

    def status(self, thread_id: str) -> ThreadStatus:
        with self._lock:
            queue = self.script.get(thread_id)
            if not queue:
                return self.default_status
            return queue.pop(0) if len(queue) > 1 else queue[0]


# --------------------------------------------------------------------------------------------
# Pool de worktrees persistentes
# --------------------------------------------------------------------------------------------


def default_pool_dir(root: Path, run: rq.Run | None = None) -> Path:
    """`<checkout principal>/../quod-pool`: al lado del repo, nunca en `/tmp`.

    Se resuelve desde `git rev-parse --git-common-dir` para que dé lo mismo lanzar desde el
    checkout principal o desde un worktree (en `dev-machine`:
    `/home/pablo/actualizar-ramas/quod-pool`).
    """
    result = rq.executor(run)(["git", "rev-parse", "--git-common-dir"], root, None)
    common = (result.stdout or "").strip().splitlines()[:1]
    if result.returncode == 0 and common:
        git_dir = Path(common[0])
        if not git_dir.is_absolute():
            git_dir = (root / git_dir).resolve()
        return git_dir.parent.parent / "quod-pool"
    return root.parent / "quod-pool"


class WorktreePool:
    """14 worktrees persistentes registrados como proyectos de T3, desacoplados de los slots.

    Quién está ocupado se deduce de las tareas (`RUNNING`/`MERGING` con `pool_slot`), así que el
    único estado propio es el inventario (registrado o no) y la cuarentena, en
    `_target/wave2c_pool.json`.
    """

    def __init__(
        self,
        root: Path,
        pool_dir: Path,
        *,
        size: int = POOL_SIZE,
        run: rq.Run | None = None,
        t3: Sequence[str] = ("t3",),
        state_path: Path | None = None,
        base: str = rq.BASE_BRANCH,
        mode: str = "project",
        prefix: str = POOL_PREFIX,
    ):
        self.root = root
        self.pool_dir = pool_dir
        self.size = size
        self.prefix = prefix
        self.run = rq.executor(run)
        self.t3 = tuple(t3)
        self.state_path = state_path or root / POOL_FILE
        if self.prefix != POOL_PREFIX and state_path is None:
            # Un prefijo propio es otro pool: no puede compartir el inventario del de por defecto.
            self.state_path = root / POOL_FILE.with_name(
                POOL_FILE.stem + f"_{self.prefix.strip('-')}.json"
            )
        self.base = base
        self.mode = mode
        self._lock = threading.RLock()

    # -- inventario ---------------------------------------------------------------------------

    def _load(self) -> dict:
        if not self.state_path.is_file():
            return {"worktrees": {}, "quarantined": {}}
        try:
            data = json.loads(self.state_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            data = {}
        data.setdefault("worktrees", {})
        data.setdefault("quarantined", {})
        return data

    def _save(self, data: dict) -> None:
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.state_path.with_name(self.state_path.name + ".tmp")
        temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(temporary, self.state_path)

    def name_of(self, index: int) -> str:
        return f"{self.prefix}{index:02d}"

    def path_of(self, name: str) -> Path:
        return self.pool_dir / name

    def _is_worktree(self, path: Path) -> bool:
        return (path / ".git").exists()

    def _create(self, name: str, data: dict) -> list[str]:
        """Worktree desacoplado en la base y registro como proyecto de T3 (idempotente)."""
        problems: list[str] = []
        path = self.path_of(name)
        entry = data["worktrees"].setdefault(name, {"path": str(path), "registered": False})
        if not self._is_worktree(path):
            self.pool_dir.mkdir(parents=True, exist_ok=True)
            added = self.run(["git", "worktree", "add", "--detach", str(path), self.base], self.root, None)
            if added.returncode != 0:
                problems.append(f"{name}: `git worktree add` falló: {one_line(added.output)}")
                return problems
        if self.mode == "project" and not entry.get("registered"):
            number = name[len(self.prefix):]
            result = self.run(
                [*self.t3, "project", "add", str(path), "--title", f"{POOL_PROJECT_PREFIX}{number}"],
                self.root,
                None,
            )
            if result.returncode == 0 or re.search(r"already|exist|ya ", result.output, re.I):
                entry["registered"] = True
            else:
                problems.append(f"{name}: `t3 project add` falló: {one_line(result.output)}")
        return problems

    def init(self) -> tuple[list[str], list[str]]:
        """`tasks pool init`: crea y registra lo que falte. Devuelve (hechos, problemas)."""
        with self._lock:
            data = self._load()
            done: list[str] = []
            problems: list[str] = []
            for index in range(1, self.size + 1):
                name = self.name_of(index)
                before = json.dumps(data["worktrees"].get(name), sort_keys=True)
                exists = self._is_worktree(self.path_of(name))
                issues = self._create(name, data)
                problems.extend(issues)
                after = json.dumps(data["worktrees"].get(name), sort_keys=True)
                if not issues and (before != after or not exists):
                    done.append(name)
            self._save(data)
            return done, problems

    def names(self) -> list[str]:
        data = self._load()
        ready = [
            name
            for name, entry in sorted(data["worktrees"].items())
            if self._is_worktree(Path(entry.get("path") or self.path_of(name)))
            and (self.mode != "project" or entry.get("registered"))
        ]
        return ready

    def quarantined(self) -> dict[str, dict]:
        return dict(self._load()["quarantined"])

    # -- asignación ---------------------------------------------------------------------------

    def acquire(self, busy: Iterable[str]) -> str:
        """Primer worktree libre (ni ocupado por una tarea ni en cuarentena), o '' si no hay.

        Si todo está ocupado porque hay worktrees en cuarentena, se repone uno nuevo
        (`wt-2c-15`, …) hasta `POOL_EXTRA_LIMIT`: un hilo colgado no puede comerse el pool.
        """
        with self._lock:
            taken = set(busy) | set(self.quarantined())
            for name in self.names():
                if name not in taken:
                    return name
            data = self._load()
            if not data["quarantined"]:
                return ""
            total = len(data["worktrees"])
            if total >= self.size + POOL_EXTRA_LIMIT:
                return ""
            name = self.name_of(total + 1)
            problems = self._create(name, data)
            self._save(data)
            return "" if problems else name

    def git(self, name: str, *argv: str) -> rq.CommandResult:
        return self.run(["git", *argv], self.path_of(name), None)

    def scrub(self, name: str) -> None:
        """Deja el árbol limpio sin tirar la caché de compilación (`_build`, nix)."""
        self.git(name, "rebase", "--abort")
        self.git(name, "merge", "--abort")
        self.git(name, "reset", "--hard", "--quiet")
        excludes: list[str] = []
        for keep in CLEAN_KEEP:
            excludes += ["-e", keep]
        self.git(name, "clean", "-fdx", "--quiet", *excludes)

    def assign(self, name: str, branch: str, target: str) -> tuple[bool, str]:
        """Echa la rama de la tarea: la existente tal cual o una nueva desde el target."""
        self.scrub(name)
        if rq.branch_exists(self.root, branch, self.run):
            other = rq.branch_worktree(self.root, branch, self.run)
            if other and Path(other) != self.path_of(name):
                # La rama sigue echada en otro worktree (p. ej. el de un hilo anterior): se suelta.
                self.run(["git", "switch", "--detach", "--quiet"], Path(other), None)
            result = self.git(name, "switch", "--quiet", branch)
        else:
            result = self.git(name, "switch", "--quiet", "-C", branch, target)
        if result.returncode != 0:
            return False, f"`git switch {branch}` en {name} falló: {one_line(result.output)}"
        return True, ""

    def release(self, name: str) -> None:
        """Devuelve el worktree al pool: limpio y desacoplado en la base."""
        if not name:
            return
        self.scrub(name)
        self.git(name, "switch", "--detach", "--quiet", self.base)

    def quarantine(self, name: str, thread_id: str, task_id: str, clock=time.time) -> None:
        if not name:
            return
        with self._lock:
            data = self._load()
            data["quarantined"][name] = {"thread_id": thread_id, "task": task_id, "since": now_iso(clock)}
            self._save(data)

    def sweep_quarantine(self, is_busy: Callable[[str], bool]) -> list[str]:
        """Libera los worktrees en cuarentena cuyo hilo ya está ocioso."""
        freed: list[str] = []
        with self._lock:
            data = self._load()
            for name, entry in list(data["quarantined"].items()):
                thread_id = str(entry.get("thread_id") or "")
                if thread_id and is_busy(thread_id):
                    continue
                data["quarantined"].pop(name, None)
                freed.append(name)
            if freed:
                self._save(data)
        for name in freed:
            if self.mode == "project" or self._is_worktree(self.path_of(name)):
                self.release(name)
        return freed


# --------------------------------------------------------------------------------------------
# Prompts
# --------------------------------------------------------------------------------------------


def audit_findings(cwd: Path, ticket_id: str) -> tuple[list[str], list[str]]:
    """(dudas que piden ADR, hallazgos corregibles) del cierre del auditor en `cwd`.

    Corregible = duda de severidad `alta` sin `needs_adr`, o una comprobación en `fail`: vuelve al
    Coder en el acto (AGENTS.md §5.7). Lo que pide ADR lo decide Opus.
    """
    path = cwd / orchestrate_wave2.report_path(ticket_id, "auditor")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return [], []
    adr: list[str] = []
    fixable: list[str] = []
    for doubt in data.get("open_doubts") or []:
        if not isinstance(doubt, dict):
            continue
        line = f"- [{doubt.get('severity', '?')}] {doubt.get('article', '')}: {doubt.get('summary', '')}"
        if doubt.get("needs_adr"):
            adr.append(line)
        elif doubt.get("severity") == "alta":
            fixable.append(line)
    for check in data.get("checks_run") or []:
        if isinstance(check, dict) and check.get("status") == "fail":
            fixable.append(f"- [check en fail] {check.get('command', '')}: {check.get('detail', check.get('output', ''))}")
    return adr, fixable


def find_ticket(root: Path, ticket_id: str) -> tuple[dict, dict]:
    """(ticket, backlog) de un id, en cualquier fragmento con spec congelada.

    Se pregunta primero a `orchestrate_wave2` (prompts y `verify-scope` leen de ahí) y, si no lo
    conoce, se busca en todos los fragmentos del helper: un ticket estatal (`W4-IS-01`,
    `W5-ISD-GA-05`) tiene que funcionar igual que uno de la Oleada 2.
    """
    found = orchestrate_wave2.find_ticket(root, ticket_id)
    if found is None:
        located = backlog_fragments.find_ticket(root, ticket_id)
        if located is not None:
            ticket, data, path = located
            found = (
                ticket,
                orchestrate_wave2.wrap_backlog(data, path.relative_to(root).as_posix()),
            )
    if found is None:
        raise RuntimeError(f"{ticket_id}: no está en docs/wave*_backlog/*.json de {root}")
    return found


def known_ccaa() -> set[str]:
    """Slugs que admite el Planner: los 15 de régimen común y los forales que añada otro agente."""
    slugs = set(orchestrate_wave2.COMMON_REGIME_CCAA)
    for name in ("FORAL_CCAA", "FORAL_REGIME_CCAA", "FORAL_TERRITORIES"):
        extra = getattr(orchestrate_wave2, name, None)
        if extra:
            slugs |= set(extra)
    return slugs


def auditor_prompt_builder() -> Callable[..., str]:
    builder = getattr(orchestrate_wave2, "build_auditor_prompt", None)
    if builder is None:
        raise RuntimeError(
            "orchestrate_wave2.build_auditor_prompt(root, ticket_raw, backlog, base) no existe "
            "todavía (lo añade otro agente en paralelo): la tarea del auditor no se puede lanzar"
        )
    return builder


def task_footer(task: Task, worktree: Path | None) -> str:
    owned = "\n".join(f"- `{path}`" for path in task.files_owned) or "- (los de tu contrato)"
    where = f"`{worktree}`" if worktree is not None else "el worktree que T3 crea para este hilo"
    return (
        "\n\n---\n"
        f"Tarea `{task.id}` · rol `{task.role}` · fase `{task.phase}`.\n"
        f"Trabajas en {where}, rama `{task.branch}` (sale de `{task.target_branch}`). "
        "Commitea tu entrega en esta rama; no hagas push, no cambies de rama ni toques otras ramas.\n"
        "Ficheros que puedes crear o editar (cualquier otro cambio lo rechaza `verify-scope`):\n"
        f"{owned}\n"
    )


def rebase_prompt(task: Task, worktree: Path) -> str:
    owned = "\n".join(f"- `{path}`" for path in task.files_owned) or "- (los de tu contrato)"
    return (
        f"[{task.id}] Solo hay que rebasar tu entrega: no cambies su contenido.\n\n"
        f"1. En `{worktree}`, rama `{task.branch}`: `git rebase {task.target_branch}`.\n"
        "2. Resuelve los conflictos **solo** dentro de estos ficheros, conservando tu trabajo y lo\n"
        f"   que ya está en `{task.target_branch}`:\n{owned}\n"
        "3. `git rebase --continue` hasta terminar. Si un conflicto cae fuera de esos ficheros,\n"
        "   `git rebase --abort` y explica por qué en tu respuesta final.\n"
        "No hagas push ni toques otras ramas.\n"
    )


def build_prompt(root: Path, task: Task, worktree: Path | None) -> str:
    """Prompt de la tarea con los builders de `orchestrate_wave2` (sin reescribirlos).

    `root` es un checkout del `target_branch` (de ahí se leen el fragmento y el BOE fijado);
    `worktree` es donde trabajará el agente (None en el fallback `t3-worktree`).
    """
    if task.rebase_only or task.role == "rebase":
        return rebase_prompt(task, worktree or root)
    if task.role == "general":
        if not task.brief.strip():
            raise RuntimeError("una tarea `general` necesita `brief`")
        prompt = (
            f"# {task.id} — tarea de mantenimiento de quod\n\n"
            "Lee antes `AGENTS.md` (=CLAUDE.md). Respeta sus principios innegociables.\n\n"
            f"## Encargo\n\n{task.brief}\n" + task_footer(task, worktree)
        )
        if task.feedback:
            prompt += "\n## Reintento: lo que falló en la verificación\n\n" + task.feedback
        return prompt
    if task.role == "planner":
        if task.ccaa not in known_ccaa():
            raise RuntimeError(
                f"`orchestrate_wave2` no conoce la comunidad '{task.ccaa}' (faltan los slugs "
                "forales): el Planner no se puede lanzar"
            )
        body = orchestrate_wave2.build_planner_prompt(root, task.ccaa)
        prompt = body + task_footer(task, worktree)
        if task.brief.strip():
            prompt += (
                "\n## Encargo de Opus: recongelado acotado\n\n"
                "El fragmento ya existe y está congelado. **Solo** enmiendas los tickets que cita este "
                "encargo (su `catala-metadata`, su `catala_metadata_sha256` y lo que dependa de ellos: "
                "`consumes`, `produces`, umbrales, `edge_classes`); el resto del fragmento queda byte a "
                "byte como está.\n\n" + task.brief + "\n"
            )
        if task.feedback:
            prompt += "\n## Reintento: lo que falló en la verificación\n\n" + task.feedback
        return prompt
    ticket, backlog = find_ticket(root, task.ticket)
    if task.role == "coder":
        body = orchestrate_wave2.build_coder_prompt(root, ticket, backlog)
    elif task.role == "oracle":
        body = orchestrate_wave2.build_oracle_prompt(root, ticket, backlog)
    elif task.role == "auditor":
        body = auditor_prompt_builder()(root, ticket, backlog, task.target_branch)
    else:
        raise RuntimeError(f"el rol '{task.role}' no lanza agentes")
    prompt = body + task_footer(task, worktree)
    if task.feedback:
        prompt += "\n## Reintento: lo que falló en la verificación\n\n" + task.feedback
    if task.role == "oracle":
        typed = rq.build_ticket(ticket, backlog)
        # Red de seguridad del aislamiento: el prompt del Oracle no puede citar nada del Coder.
        rq.assert_oracle_isolation(task.feedback or "", typed)
    return prompt


def thinking_of(root: Path, task: Task, policy: str) -> str:
    if policy in ("high", "low"):
        return policy
    if task.role in ("planner", "auditor") or task.rebase_only or task.attempts >= 1:
        return rq.THINKING_CAREFUL
    try:
        ticket, backlog = find_ticket(root, task.ticket)
    except RuntimeError:
        return rq.THINKING_CAREFUL
    typed = rq.build_ticket(ticket, backlog)
    closing = str((backlog.get("closing_interface") or {}).get("ticket") or "")
    typed.is_closing = typed.id == closing
    return rq.thinking_for(typed, 1, policy)


# --------------------------------------------------------------------------------------------
# Unidades de merge y su resultado
# --------------------------------------------------------------------------------------------


@dataclass
class MergeUnit:
    """Lo que el merge_worker fusiona de una vez."""

    key: str
    tasks: list[Task]
    priority: int = 4
    seq: int = 0

    @property
    def target(self) -> str:
        return self.tasks[0].target_branch

    def role(self, role: str) -> Task | None:
        for task in self.tasks:
            if task.role == role:
                return task
        return None


@dataclass
class MergeResult:
    status: str  # merged | rebase_failed | verify_failed | audit_fix | escalate | retry
    error: str = ""
    feedback: dict[str, str] = field(default_factory=dict)  # task id → mensaje de reintento
    failed: list[str] = field(default_factory=list)  # tareas que no rebasaron
    merged_sha: str = ""
    expansion: list[Task] = field(default_factory=list)
    infra: bool = False


def mergeable_units(tasks: Sequence[Task], now: float | None = None) -> list[MergeUnit]:
    """Unidades listas para fusionar, por prioridad y FIFO.

    Un ticket con Coder y Oracle es una unidad solo cuando los dos están en `VERIFYING`; un
    Planner, solo aprobado; el resto (auditor, fuzz, cross_check, rebase suelto) va solo. Una tarea
    con `not_before` en el futuro (merge aplazado) espera.
    """
    units: list[MergeUnit] = []
    pairs: dict[str, list[Task]] = {}
    for task in tasks:
        if task.state != "VERIFYING":
            continue
        if now is not None and task.not_before > now:
            continue
        if task.role in ("coder", "oracle") and task.kind == "agent":
            pairs.setdefault(f"{task.ticket}@{task.target_branch}", []).append(task)
            continue
        if task.role == "planner" and not task.approved:
            continue
        units.append(MergeUnit(task.id, [task], task.priority, task.seq))
    for key, members in pairs.items():
        roles = {task.role for task in members}
        siblings = [
            task
            for task in tasks
            if task.ticket == members[0].ticket
            and task.role in ("coder", "oracle")
            and task.kind == "agent"
            and task.state not in ("MERGED",)
        ]
        sibling_roles = {task.role for task in siblings}
        if roles == {"coder", "oracle"} or (sibling_roles <= roles):
            units.append(
                MergeUnit(
                    key,
                    sorted(members, key=lambda task: task.role),
                    min(task.priority for task in members),
                    min(task.seq for task in members),
                )
            )
    return sorted(units, key=lambda unit: (unit.priority, unit.seq))


# --------------------------------------------------------------------------------------------
# Fusión real (git + scripts del repo)
# --------------------------------------------------------------------------------------------


def fragment_slug(root: Path, task) -> str:
    """Slug del fragmento del ticket de una tarea: su `ccaa` o el del backlog en el que vive.

    El registro de los módulos al fusionar no puede depender de que la tarea traiga `ccaa`: una
    tarea de una oleada estatal sembrada a mano (`tasks add --json`) no lo lleva, su slug es el
    `identifier` del fragmento (`ip_itsgf`, `sociedades`) y sin resolverlo el módulo entraba en el
    target sin registrar en `clerk.toml`.
    """
    if task.ccaa:
        return task.ccaa
    if not task.ticket:
        return ""
    try:
        _ticket, backlog = find_ticket(root, task.ticket)
    except RuntimeError:
        return ""
    return rq.backlog_slug(backlog)


def register_existing_step(task, slug: str = "") -> list[tuple[str, ...]]:
    """Paso `post` del merge: registra en `clerk.toml` los módulos del fragmento cuyo fichero ya existe.

    Un ticket cuya rama nació **antes** de cablear su fragmento (p. ej. `ip_itsgf`) añade su módulo y
    sus tests desde cero: un esqueleto previo en el target chocaría (`add/add`) con la fusión y
    `clerk` falla si un módulo registrado no tiene fichero. Por eso esos módulos se registran al
    entrar su fichero (`wire_wave2.py --register-existing`, idempotente: en un fragmento ya cableado
    no cambia nada). `slug` lo resuelve quien conoce el repo (`fragment_slug`); sin él se usa el
    `ccaa` de la tarea.
    """
    ccaa = slug or task.ccaa
    return [("scripts/wire_wave2.py", ccaa, "--register-existing")] if ccaa else []


class GitMerger:
    """Los pasos de fusión de una unidad en un worktree del pool. Todo inyectable en tests."""

    def __init__(
        self,
        root: Path,
        pool: WorktreePool,
        *,
        base: str = rq.BASE_BRANCH,
        run: rq.Run | None = None,
        env: Callable[[], dict[str, str] | None] = lambda: None,
        verify: Callable[..., tuple[bool, str]] | None = None,
        cross: Callable[..., dict | None] | None = None,
        closure: Callable[[Path, rq.Ticket], list[str]] | None = None,
        log: Callable[[str], None] = print,
        auto_push: bool = False,
    ):
        self.root = root
        self.pool = pool
        self.auto_push = auto_push
        self.base = base
        self.run = rq.executor(run)
        self.env = env
        self.verify = verify or rq.verify_scope
        self.cross = cross or rq.cross_check
        self.closure = closure or rq.escalation_reasons
        self.log = log

    # -- utilidades git -----------------------------------------------------------------------

    def git(self, cwd: Path, *argv: str) -> rq.CommandResult:
        return self.run(["git", *argv], cwd, None)

    def head(self, cwd: Path, ref: str = "HEAD") -> str:
        result = self.git(cwd, "rev-parse", ref)
        return (result.stdout or "").strip() if result.returncode == 0 else ""

    def ensure_target(self, target: str) -> None:
        """Las ramas de territorio (`wave-2c/<ccaa>`) nacen de la base la primera vez."""
        if not rq.branch_exists(self.root, target, self.run):
            self.git(self.root, "branch", target, self.base)
            self.log(f"merge_worker: creada `{target}` desde `{self.base}`")

    def advance_target(self, target: str, new: str, old: str) -> tuple[bool, str]:
        """Fast-forward del target: en su checkout si está echado (limpio), si no `update-ref`."""
        checked_out = rq.branch_worktree(self.root, target, self.run)
        if checked_out:
            status = self.git(Path(checked_out), "status", "--porcelain", "--untracked-files=no")
            if (status.stdout or "").strip():
                return False, f"`{target}` está echada en {checked_out} con cambios sin commitear"
            merged = self.git(Path(checked_out), "merge", "--ff-only", "--quiet", new)
            if merged.returncode != 0:
                return False, f"fast-forward de `{target}` falló: {one_line(merged.output)}"
            return True, ""
        updated = self.git(self.root, "update-ref", f"refs/heads/{target}", new, old)
        if updated.returncode != 0:
            return False, f"`update-ref {target}` falló (¿se movió?): {one_line(updated.output)}"
        return True, ""

    def script(self, cwd: Path, *argv: str, env: dict[str, str] | None = None) -> rq.CommandResult:
        return self.run(rq.python_script(list(argv)), cwd, None, env if env is not None else self.env())

    def register_step(self, task) -> list[tuple[str, ...]]:
        """Paso `post` que registra en `clerk.toml` los módulos del fragmento del ticket.

        El slug se resuelve aquí (no en la tarea): una tarea de una oleada estatal puede no traer
        `ccaa` y sin él su módulo entraría en el target sin registrar.
        """
        return register_existing_step(task, fragment_slug(self.root, task))

    def unregistered_after_integration(self, cwd: Path, old: str, unit) -> str:
        """Módulos con fichero en el worktree integrado que `clerk.toml` no registra.

        Se mira lo que trae la fusión (`--diff-filter=A` contra el target anterior) y el módulo del
        ticket de cada tarea de la unidad aunque su fichero ya estuviera en el target: es el registro
        que se perdía en `ip_2026` y en las oleadas estatales cuando la rama del Coder nació antes de
        cablear su fragmento. `""` si todo lo que hay está registrado.
        """
        import wire_wave2

        added = self.git(cwd, "diff", "--name-only", "--diff-filter=A", old, "--", "src")
        if added.returncode != 0:
            return f"no se pudo calcular el diff de módulos contra `{old}`: {one_line(added.output)}"
        files = [line for line in (added.stdout or "").splitlines() if line.strip()]
        for task in unit.tasks:
            if not task.ticket:
                continue
            try:
                ticket, _backlog = find_ticket(cwd, task.ticket)
            except RuntimeError:
                continue
            target_file = str(ticket.get("target_file") or "").strip()
            if target_file:
                files.append(target_file)
        return one_line("; ".join(wire_wave2.unregistered_modules(cwd, files)), 300)

    def commit_all(self, cwd: Path, message: str) -> bool:
        """Commitea todo lo pendiente. `True` solo si hizo un commit; `False` si no había nada
        que guardar **o** si el commit falló (quien lo llama distingue los dos con `dirty`)."""
        self.git(cwd, "add", "-A")
        if not (self.git(cwd, "status", "--porcelain").stdout or "").strip():
            return False
        result = self.git(cwd, "commit", "--quiet", "--no-verify", "-m", message)
        return result.returncode == 0

    def dirty(self, cwd: Path) -> str:
        """Lo que sigue sin commitear en el worktree (`""` si está limpio).

        Si `git status` no se puede ejecutar tampoco se da por limpio: no hay forma de saber que el
        commit anterior guardó todo.
        """
        status = self.git(cwd, "status", "--porcelain")
        if status.returncode != 0:
            return f"`git status` falló: {one_line(status.output)}"
        return one_line(status.stdout or "", 200)

    def rebase(self, cwd: Path, branch: str, target: str) -> tuple[bool, str]:
        other = rq.branch_worktree(self.root, branch, self.run)
        if other and Path(other) != cwd:
            self.run(["git", "switch", "--detach", "--quiet"], Path(other), None)
        switched = self.git(cwd, "switch", "--quiet", branch)
        if switched.returncode != 0:
            return False, f"`git switch {branch}` falló: {one_line(switched.output)}"
        rebased = self.git(cwd, "rebase", "--quiet", target)
        if rebased.returncode != 0:
            self.git(cwd, "rebase", "--abort")
            return False, f"`git rebase {target}` de `{branch}` falló: {one_line(rebased.output)}"
        return True, ""

    # -- la unidad ----------------------------------------------------------------------------

    def merge(self, unit: MergeUnit, slot: str) -> MergeResult:
        cwd = self.pool.path_of(slot)
        target = unit.target
        self.ensure_target(target)
        self.pool.scrub(slot)
        old = self.head(self.root, target)
        first = unit.tasks[0]
        if first.kind == "mechanical":
            return self._mechanical(unit, cwd, target)
        if first.kind == "cross_check":
            return self._cross_only(unit, cwd, target, old)

        # 1. Rebase de cada rama sobre el target.
        failed: list[str] = []
        errors: list[str] = []
        for task in unit.tasks:
            ok, error = self.rebase(cwd, task.branch, target)
            if not ok:
                failed.append(task.id)
                errors.append(error)
        if failed:
            return MergeResult("rebase_failed", "; ".join(errors), failed=failed)

        # 2. verify-scope de cada rol, siempre con `--base` (HANDOFF §4.9).
        if first.role == "general":
            problem = self.general_scope(cwd, first, target)
            if problem:
                return MergeResult("verify_failed", problem, feedback={first.id: problem})
            return self._single(unit, cwd, target, old, None)
        try:
            ticket = self._ticket(cwd, unit) if first.role != "planner" else None
        except RuntimeError as error:
            return MergeResult("escalate", str(error))
        scope_errors: dict[str, str] = {}
        for task in unit.tasks:
            self.git(cwd, "switch", "--quiet", task.branch)
            # El Planner se verifica por comunidad (`verify-scope <ccaa> --role planner`).
            scope_ticket = ticket or rq.Ticket(
                id=task.ccaa, ccaa=task.ccaa, batch="", module_name="", target_file="",
                test_file="", oracle_test_file="", depends_on=(), articles=(), needs_adr=False,
                is_closing=False, fragment="",
            )
            ok, message = self.verify(cwd, scope_ticket, task.role, base=target, env=self.env())
            if not ok:
                scope_errors[task.role] = message

        if first.role in ("coder", "oracle"):
            return self._ticket_unit(unit, cwd, target, old, ticket, scope_errors)
        if scope_errors:
            task = first
            return MergeResult("verify_failed", scope_errors[task.role], feedback={task.id: scope_errors[task.role]})
        return self._single(unit, cwd, target, old, ticket)

    def general_scope(self, cwd: Path, task: Task, target: str) -> str:
        """Contrato de una tarea `general`: solo sus `files_owned` (admiten `dir/**`)."""
        changed = self.git(cwd, "diff", "--name-only", f"{target}...{task.branch}")
        if changed.returncode != 0:
            return f"no se pudo calcular el diff de `{task.branch}`: {one_line(changed.output)}"
        outside = [
            path for path in changed.stdout.split()
            if not any(fnmatch.fnmatch(path, pattern) for pattern in task.files_owned)
        ]
        if outside:
            return "fuera de files_owned: " + ", ".join(outside[:8])
        return ""

    def _ticket(self, cwd: Path, unit: MergeUnit) -> rq.Ticket:
        raw, backlog = find_ticket(cwd, unit.tasks[0].ticket)
        typed = rq.build_ticket(raw, backlog)
        closing = str((backlog.get("closing_interface") or {}).get("ticket") or "")
        typed.is_closing = typed.id == closing
        return typed

    def _ticket_unit(self, unit, cwd, target, old, ticket, scope_errors) -> MergeResult:
        coder, oracle = unit.role("coder"), unit.role("oracle")
        report: dict | None = {"ok": False}
        if not scope_errors and coder and oracle:
            report = self.cross(
                cwd, ticket, coder.branch, oracle.branch, base=target, env=self.env()
            )
        elif not scope_errors and coder and ticket.oracle_test_file and (cwd / ticket.oracle_test_file).exists():
            # Corrección del Coder (auditoría) con el Oracle ya en el target: se cruza contra él.
            report = self.cross(cwd, ticket, coder.branch, target, base=target, env=self.env())
        elif not scope_errors:
            # Ticket de un solo rol (backfill): no hay cruce, solo las puertas de abajo.
            report = {"ok": True}
        verdict = rq.judge(
            ticket, report,
            coder_scope=scope_errors.get("coder", ""), oracle_scope=scope_errors.get("oracle", ""),
        )
        if verdict.infra:
            return MergeResult("retry", "cruce ciego sin informe", infra=True)
        if not verdict.ok:
            return MergeResult(
                "verify_failed", "; ".join((verdict.coder + verdict.oracle + verdict.shared)[:3]),
                feedback=self._feedback(ticket, unit, verdict),
            )
        # 3. Merge de las dos ramas sobre el target, en el mismo worktree.
        self.git(cwd, "switch", "--detach", "--quiet", target)
        for task in unit.tasks:
            merged = self.git(cwd, "merge", "--no-ff", "--no-edit", "--quiet", task.branch)
            if merged.returncode != 0:
                self.git(cwd, "merge", "--abort")
                return MergeResult("escalate", f"la fusión de `{task.branch}` falló: {one_line(merged.output)}")
        closure = self.closure(cwd, ticket)
        if closure:
            return MergeResult("escalate", "el cierre pide ADR o deja una comprobación en rojo: " + closure[0])
        return self._finish(
            unit, cwd, target, old, post=[*self.register_step(unit.tasks[0]), ("scripts/integrate_wave2.py", unit.tasks[0].ticket)],
            on_gate=lambda gate: MergeResult(
                "verify_failed", gate, feedback=self._feedback(ticket, unit, rq.Verdict(shared=[gate]))
            ),
        )

    def _feedback(self, ticket: rq.Ticket, unit: MergeUnit, verdict: rq.Verdict) -> dict[str, str]:
        feedback: dict[str, str] = {}
        coder, oracle = unit.role("coder"), unit.role("oracle")
        if coder and (verdict.coder or verdict.shared):
            feedback[coder.id] = rq.coder_feedback(ticket, verdict)
        if oracle and verdict.oracle:
            extra = [coder.branch, coder.worktree] if coder else []
            message = rq.oracle_feedback(ticket, verdict, extra_forbidden=extra)
            rq.assert_oracle_isolation(message, ticket, extra_forbidden=extra)
            feedback[oracle.id] = message
        if not feedback and coder:
            feedback[coder.id] = rq.coder_feedback(ticket, verdict)
        return feedback

    def _gates(self, cwd: Path) -> str:
        """Puertas del target ya integrado (fronteras, contratos y typecheck global).

        Se corren **después** de `integrate_wave2.py`: antes el ticket aún no está en
        `WAVE2_BACKLOG.json` y ni `check_boundaries` ni `check_contracts` lo miran (así entró en
        `main` W2-LR-15 sin la clase `empty_and_singleton_list`).
        """
        boundaries = self.script(cwd, "scripts/check_boundaries.py")
        if boundaries.returncode != 0:
            return "`check_boundaries.py` en rojo: " + one_line(boundaries.output)
        contracts = self.script(cwd, "scripts/check_contracts.py")
        if contracts.returncode != 0:
            errors = [line.strip() for line in (contracts.output or "").splitlines() if line.strip().startswith("- [")]
            return "`check_contracts.py` en rojo: " + one_line("; ".join(errors[:3]) or contracts.output)
        smoke = self.run(list(SMOKE_COMMAND), cwd, None, self.env())
        if smoke.returncode != 0:
            return "smoke `clerk typecheck` global en rojo:\n" + clerk_errors(smoke.output or smoke.stderr or "")
        return ""

    def _single(self, unit, cwd, target, old, ticket) -> MergeResult:
        task = unit.tasks[0]
        self.git(cwd, "switch", "--detach", "--quiet", target)
        merged = self.git(cwd, "merge", "--no-ff", "--no-edit", "--quiet", task.branch)
        if merged.returncode != 0:
            self.git(cwd, "merge", "--abort")
            return MergeResult("escalate", f"la fusión de `{task.branch}` falló: {one_line(merged.output)}")
        if task.role == "auditor" and ticket is not None:
            reasons = self.closure(cwd, ticket)
            if reasons:
                adr, fixable = audit_findings(cwd, ticket.id)
                if fixable and not adr:
                    return MergeResult(
                        "audit_fix", "el auditor rechaza: " + reasons[0],
                        feedback={task.id: "\n".join(fixable)},
                    )
                return MergeResult("escalate", "el auditor rechaza: " + reasons[0])
        post: list[tuple[str, ...]] = []
        if task.role in ("coder", "oracle"):
            post = self.register_step(task)
        if task.role == "planner":
            post = [("scripts/wire_wave2.py", task.ccaa)]
        elif task.role == "auditor" and ticket is not None:
            # Cierre del Blind Auditor aprobado (`closure` ya lo comprobó): `contrastado` → `auditado`.
            post = [("scripts/integrate_wave2.py", "--audited", task.ticket)]
        return self._finish(
            unit, cwd, target, old, post=post,
            on_gate=lambda gate: MergeResult("verify_failed", gate, feedback={task.id: gate}),
        )

    def _cross_only(self, unit, cwd, target, old) -> MergeResult:
        task = unit.tasks[0]
        ticket = self._ticket(cwd, unit)
        report = self.cross(cwd, ticket, task.branch, task.oracle_branch, base=target, env=self.env())
        verdict = rq.judge(ticket, report)
        if not verdict.ok:
            return MergeResult("escalate", "cruce en rojo: " + "; ".join((verdict.coder + verdict.oracle + verdict.shared)[:2]))
        self.git(cwd, "switch", "--detach", "--quiet", target)
        for branch in (task.branch, task.oracle_branch):
            merged = self.git(cwd, "merge", "--no-ff", "--no-edit", "--quiet", branch)
            if merged.returncode != 0:
                self.git(cwd, "merge", "--abort")
                return MergeResult("escalate", f"la fusión de `{branch}` falló: {one_line(merged.output)}")
        return self._finish(
            unit, cwd, target, old, post=[*self.register_step(task), ("scripts/integrate_wave2.py", task.ticket)],
            on_gate=lambda gate: MergeResult("escalate", gate),
        )

    def _mechanical(self, unit, cwd, target) -> MergeResult:
        task = unit.tasks[0]
        self.git(cwd, "switch", "--detach", "--quiet", target)
        if task.role != "fuzz":
            return MergeResult("escalate", f"tarea mecánica sin implementación: rol '{task.role}'")
        try:
            raw, _backlog = find_ticket(cwd, task.ticket)
        except RuntimeError as error:
            return MergeResult("escalate", str(error))
        out = FUZZ_DIR / f"test_{task.ticket.replace('-', '_').lower()}.py"
        command = FUZZ_SHELL.format(ccaa=task.ccaa, module=raw.get("module_name", ""), out=out)
        (cwd / FUZZ_DIR).mkdir(parents=True, exist_ok=True)
        result = self.run(["nix", "develop", "--command", "bash", "-c", command], cwd, None, self.env())
        if result.returncode != 0:
            lines = [line for line in result.output.splitlines() if line.strip()] or ["sin salida"]
            tail = " | ".join(lines[-3:])
            return MergeResult("escalate", f"fuzz diferencial en rojo (código {result.returncode}): {tail[-400:]}")
        return MergeResult("merged", merged_sha=self.head(cwd))

    def _finish(
        self, unit, cwd, target, old, *, post: list[tuple[str, ...]],
        on_gate: Callable[[str], "MergeResult"] | None = None,
    ) -> MergeResult:
        """Integra en el worktree, pasa las puertas sobre el resultado y solo entonces avanza el target.

        Orden: registro de módulos y `post` (integración / cableado) + índice de símbolos →
        comprobación de que los módulos que han entrado están en `clerk.toml` → puertas (`_gates`) →
        un único commit → fast-forward del target → push. Si algo falla, el target no se mueve: nunca
        queda en rojo por una integración posterior a las puertas, ni avanza con un módulo huérfano
        (`ip_2026` y las oleadas estatales).
        """
        label = ", ".join(task.ticket or task.ccaa or task.id for task in unit.tasks[:1])
        for step in [*post, ("scripts/generate_symbol_index.py",)]:
            result = self.script(cwd, *step)
            if result.returncode != 0:
                message = f"integración `{' '.join(step)}` falló: {one_line(result.output)}"
                if "--register-existing" in step:
                    # El registro depende del repo (fragmento, target de `clerk.toml`), no del agente:
                    # se reintenta como infraestructura sin gastar intento ni culpar al Coder.
                    return MergeResult("retry", f"el registro de módulos de {label} {message}", infra=True)
                return MergeResult("escalate", message)
        # Un módulo con fichero y sin registrar rompe `clerk` y `check_repo.py`: el target no avanza.
        pending = self.unregistered_after_integration(cwd, old, unit)
        if pending:
            return MergeResult(
                "retry",
                f"módulos sin registrar tras integrar {label} (el target no se mueve): {pending}",
                infra=True,
            )
        gate = self._gates(cwd)
        if gate:
            return on_gate(gate) if on_gate else MergeResult("escalate", gate)
        committed = self.commit_all(cwd, f"integra {label} (merge_worker de la Oleada 2C)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
        if not committed:
            # `False` es legítimo solo si no había nada que guardar (integración sin cambios): si el
            # worktree sigue sucio el commit falló y avanzar el target dejaría fuera la integración.
            pending = self.dirty(cwd)
            if pending:
                return MergeResult(
                    "retry", f"el commit de la integración de {label} falló y quedan cambios sin guardar: {pending}",
                    infra=True,
                )
        new = self.head(cwd)
        if not new:
            return MergeResult("retry", f"no se pudo leer el HEAD tras integrar {label}", infra=True)
        ok, error = self.advance_target(target, new, old)
        if not ok:
            return MergeResult("retry", error)
        self.push(target)
        return MergeResult("merged", merged_sha=new)

    def push(self, target: str) -> None:
        """`--auto-push`: respalda el target en `origin` tras cada fusión (un fallo no deshace nada)."""
        if not self.auto_push:
            return
        pushed = self.git(self.root, "push", "--quiet", "origin", target)
        if pushed.returncode != 0:
            self.log(f"merge_worker: push de `{target}` falló (se reintenta en la próxima fusión): {one_line(pushed.output)}")


# --------------------------------------------------------------------------------------------
# Expansión del Planner y tareas derivadas
# --------------------------------------------------------------------------------------------


def target_for(
    ccaa: str, phase: str, base: str, targets: Mapping[str, str] | None = None
) -> str:
    """Rama de integración de una tarea: la base (`main`) salvo que el slug tenga otra fijada.

    En la Oleada 2C cada territorio tenía la suya (`wave-2c/navarra`, `wave-2c/bizkaia`) y el
    backfill (`P4`) iba siempre a la base; ahora la tabla la pone quien arranca la cola con
    `--target-for slug=rama`, y las oleadas estatales integran directamente en `main`.
    """
    if phase == "P4":
        return base
    return (targets or {}).get(ccaa, base)


def parse_assignments(values: Sequence[str], *, flag: str) -> dict[str, str]:
    """`--priority slug=N` / `--target-for slug=rama` (repetible) → `{slug: valor}`."""
    assignments: dict[str, str] = {}
    for item in values or []:
        match = re.fullmatch(r"([^=:]+)[=:](.+)", str(item).strip())
        if not match:
            raise ValueError(f"{flag} '{item}' no es SLUG=VALOR")
        assignments[match.group(1).strip()] = match.group(2).strip()
    return assignments


def priorities_of(values: Sequence[str]) -> dict[str, int]:
    """`--priority slug=N` → `{slug: N}` (un N que no sea entero es un error de argumentos)."""
    priorities: dict[str, int] = {}
    for slug, value in parse_assignments(values, flag="--priority").items():
        try:
            priorities[slug] = int(value)
        except ValueError:
            raise ValueError(f"--priority {slug}={value}: '{value}' no es un número") from None
    return priorities


def expand_planner(
    root: Path,
    planner: Task,
    existing: Sequence[Task],
    base: str,
    *,
    priorities: Mapping[str, int] | None = None,
    targets: Mapping[str, str] | None = None,
    skip_tickets: Collection[str] = (),
    allowed: Collection[str] = (),
    skipped_out: list[str] | None = None,
) -> list[Task]:
    """Tareas F1 (Coder + Oracle por ticket) del fragmento recién fusionado del Planner.

    Es la única fuente de tareas `F1`: la llama el `merge_worker` al fusionar un Planner aprobado y
    `tasks seed` para sembrar en caliente la cola de un fragmento ya congelado (ahí `skip_tickets`
    deja fuera los tickets que `docs/COVERAGE.md` ya da por `contrastado`/`auditado`/`validado_aeat`).

    Un ticket con `launch: false` o el contrato bloqueado **no genera tareas**: la expansión es una
    de las cuatro rutas que pueden arrancar un agente y las cuatro leen la misma puerta
    (`orchestrate_wave2.launch_gate_problems`, ADR 038 §17.10). Su id se apunta en `skipped_out` para
    que `tasks seed` lo diga en vez de omitirlo en silencio.

    `files_owned` sale de `orchestrate_wave2.allowed_files` (el contrato de `verify-scope`) y tiene
    que ser disjunto entre todas las tareas; ninguna puede tocar `clerk.toml` ni los índices.
    `priorities`/`targets` son `--priority slug=N` y `--target-for slug=rama`.
    """
    ccaa = planner.ccaa
    if planner.phase == REFREEZE_PHASE:
        return []  # recongelado acotado: sus tareas de Coder/Oracle/auditor las crea Opus a mano
    reason = foreign_reason(planner, allowed)
    if reason:
        raise ValueError(reason)
    rel = backlog_fragments.fragment_rel(root, ccaa)
    path = root / rel
    if not path.is_file():
        raise ValueError(f"no hay fragmento {rel} en {root}")
    data = json.loads(path.read_text(encoding="utf-8"))
    backlog = orchestrate_wave2.wrap_backlog(data, rel)
    tickets = [ticket for ticket in backlog["tickets"] if isinstance(ticket, dict) and ticket.get("id")]
    closing = str((data.get("closing_interface") or {}).get("ticket") or "")
    ids = [str(ticket["id"]) for ticket in tickets]
    taken = {task.id for task in existing}
    skipped = set(skip_tickets)
    priority = (priorities or {}).get(ccaa, DEFAULT_F1_PRIORITY)
    phase = "F1"
    target = target_for(ccaa, phase, base, targets)
    owners: dict[str, str] = {}
    created: list[Task] = []
    for ticket in tickets:
        ticket_id = str(ticket["id"])
        if ticket_id in skipped:
            continue
        if any(ticket_id.startswith(prefix) for prefix in FOREIGN_TICKET_PREFIXES):
            raise ValueError(f"{ticket_id}: ticket de Gipuzkoa/Álava en el fragmento de {ccaa}")
        if orchestrate_wave2.launch_gate_problems(ticket, backlog):
            # `launch: false` o contrato bloqueado: no se expande (ADR 038 §17.10).
            if skipped_out is not None:
                skipped_out.append(ticket_id)
            continue
        # Solo dependencias de este fragmento: las de fuera ya están en el target (o no son tareas).
        # Una dependencia que ya está auditada no bloquea (no va a tener tareas en esta cola).
        deps = [
            str(dep)
            for dep in ticket.get("depends_on") or []
            if dep and str(dep) in ids and str(dep) not in skipped
        ]
        if ticket_id == closing:
            deps += [other for other in ids if other != ticket_id and other not in skipped]
        depends = [f"{dep}:{role}" for dep in dict.fromkeys(deps) for role in ("coder", "oracle")]
        for role in ("coder", "oracle"):
            task_id = f"{ticket_id}:{role}"
            if task_id in taken:
                continue
            owned = orchestrate_wave2.allowed_files(ticket, backlog, role)
            for owned_path in owned:
                if owned_path in owners:
                    raise ValueError(
                        f"files_owned no disjuntos: `{owned_path}` es de {owners[owned_path]} y de {task_id}"
                    )
                owners[owned_path] = task_id
            task = Task(
                id=task_id, kind="agent", role=role, ticket=ticket_id, ccaa=ccaa, phase=phase,
                priority=priority, depends_on=depends, files_owned=owned, target_branch=target,
                # Con dependencias dentro del fragmento, `BLOCKED` hasta que se fusionen.
                state="BLOCKED" if depends else "READY",
                branch=f"wave-2c/{ticket_id}/{role}",
            )
            problems = task_problems(task, allowed)
            if problems:
                raise ValueError(f"{task_id}: " + "; ".join(problems))
            created.append(task)
    return created


def covered_tickets(root: Path) -> set[str]:
    """Tickets con la F1 cerrada en `docs/COVERAGE.md` (`contrastado`, `auditado` o `validado_aeat`).

    `tasks seed` no siembra tareas F1 para lo que ya está cruzado o auditado: la cola trabaja lo que falta, no lo
    que el Integrador ya cerró.
    """
    path = root / "docs" / "COVERAGE.md"
    if not path.is_file():
        return set()
    covered: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        ticket_id, state = cells[0], cells[-1].strip("`").strip()
        if ticket_id and ticket_id.upper() != "TICKET" and state in COVERAGE_DONE_STATES:
            covered.add(ticket_id)
    return covered


def followups_for(unit: MergeUnit, existing: Sequence[Task]) -> list[Task]:
    """Tras fusionar un ticket de F1: auditor (F2) y fuzz diferencial (F3), los dos P3."""
    first = unit.tasks[0]
    if first.phase != "F1" or first.role not in ("coder", "oracle"):
        return []
    taken = {task.id for task in existing}
    ticket = first.ticket
    created: list[Task] = []
    auditor = Task(
        id=f"{ticket}:auditor", kind="agent", role="auditor", ticket=ticket, ccaa=first.ccaa,
        phase="F2", priority=PRIORITY_AUDIT, files_owned=[orchestrate_wave2.report_path(ticket, "auditor")],
        target_branch=first.target_branch, state="READY", branch=f"wave-2c/{ticket}/auditor",
    )
    fuzz = Task(
        id=f"{ticket}:fuzz", kind="mechanical", role="fuzz", ticket=ticket, ccaa=first.ccaa,
        phase="F3", priority=PRIORITY_AUDIT, target_branch=first.target_branch, state="READY",
    )
    for task in (auditor, fuzz):
        if task.id not in taken:
            created.append(task)
    return created


# --------------------------------------------------------------------------------------------
# El scheduler
# --------------------------------------------------------------------------------------------




CLERK_ERROR_LIMIT = 15


def clerk_errors(text: str, limit: int = CLERK_ERROR_LIMIT) -> str:
    """Errores de `clerk` en una línea cada uno (ver `wire_wave2.clerk_errors`)."""
    import wire_wave2

    return wire_wave2.clerk_errors(text, limit)


REFREEZE_PHASE = "REFREEZE"  # Planner que solo enmienda tickets ya congelados: no expande a F1

AGENT_COMMANDS = frozenset({"vibe-acp", "vibe", "claude", "codex"})


def processes_in(path: Path) -> list[str]:
    """`comm` de los procesos cuyo cwd está dentro de `path` (Linux, vía `/proc`)."""
    try:
        root = str(path.resolve())
    except OSError:
        return []
    found: list[str] = []
    for proc in Path("/proc").glob("[0-9]*"):
        try:
            cwd = os.readlink(proc / "cwd")
            if cwd == root or cwd.startswith(root + os.sep):
                found.append((proc / "comm").read_text(encoding="utf-8").strip())
        except OSError:
            continue
    return found


def proc_memory() -> tuple[int, int, int] | None:
    """(total, ocupada, disponible) en bytes de `/proc/meminfo` (Linux), o `None`.

    `MemAvailable` es la RAM que el kernel presta de verdad, con la caché recuperable dentro: es la
    que se compara con el mínimo.
    """
    try:
        text = Path("/proc/meminfo").read_text(encoding="utf-8")
    except OSError:
        return None
    fields: dict[str, int] = {}
    for line in text.splitlines():
        key, _, value = line.partition(":")
        parts = value.split()
        if parts and parts[0].isdigit():
            fields[key.strip()] = int(parts[0]) * 1024
    total = fields.get("MemTotal", 0)
    if total <= 0:
        return None
    available = fields.get("MemAvailable") or fields.get("MemFree", 0)
    return (total, max(total - available, 0), available)


MEMORY_PROBE_CACHE: dict = {"at": 0.0, "reading": None}


def vm_stat_memory() -> tuple[int, int, int] | None:
    """(total, ocupada, disponible) en bytes en macOS, o `None` si `vm_stat` no responde.

    «Disponible» es libre + inactiva + especulativa + purgable: lo que el sistema puede reutilizar
    sin comprimir ni paginar (contar solo las páginas libres frenaría la cola para siempre). Se
    cachea `MEMORY_PROBE_CACHE_SEC` porque cada medida lanza dos procesos y el scheduler mide en
    cada ciclo.
    """
    now = time.time()
    cached = MEMORY_PROBE_CACHE.get("reading")
    if cached is not None and now - float(MEMORY_PROBE_CACHE.get("at") or 0.0) < MEMORY_PROBE_CACHE_SEC:
        return cached
    try:
        total = int(subprocess.run(
            ["sysctl", "-n", "hw.memsize"], capture_output=True, text=True, timeout=10,
        ).stdout.strip())
        stats = subprocess.run(["vm_stat"], capture_output=True, text=True, timeout=10).stdout
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    pages = dict(
        (match.group(1), int(match.group(2)))
        for match in re.finditer(r"^(Pages [a-z]+):\s+(\d+)\.", stats, re.MULTILINE)
    )
    page_size = re.search(r"page size of (\d+) bytes", stats)
    if total <= 0 or page_size is None:
        return None
    unit = int(page_size.group(1))
    free = sum(pages.get(key, 0) for key in ("Pages free", "Pages inactive", "Pages speculative", "Pages purgeable"))
    available = min(free * unit, total)
    MEMORY_PROBE_CACHE.update({"at": now, "reading": (total, max(total - available, 0), available)})
    return (total, max(total - available, 0), available)


def system_memory() -> tuple[int, int, int] | None:
    """(total, ocupada, disponible) en bytes de la máquina, o `None` si no se puede medir.

    Linux lee `/proc/meminfo`; macOS, `hw.memsize` + `vm_stat`; en cualquier otro sistema se usa
    `psutil` si está instalado. Sin medida la guarda de memoria no frena nada: la ausencia del dato
    no puede leerse como permiso pero tampoco paralizar la cola.
    """
    reading = proc_memory() or vm_stat_memory()
    if reading is not None:
        return reading
    try:
        import psutil  # noqa: PLC0415  (opcional: solo donde no hay `/proc/meminfo` ni `vm_stat`)
    except ImportError:
        return None
    memory = psutil.virtual_memory()
    return (int(memory.total), int(memory.used), int(memory.available))


class Scheduler:
    """Bucle de slots por agente + `merge_worker` secuencial sobre el fichero de tareas."""

    def __init__(
        self,
        root: Path,
        store: TaskStore,
        pool: WorktreePool,
        *,
        runner: object,
        merger: object | None = None,
        max_workers: int = 9,
        launch_enabled: bool = True,
        base: str = rq.BASE_BRANCH,
        stagger: float = STAGGER_SEC,
        task_timeout: float = TASK_TIMEOUT_SEC,
        idle_timeout: float = IDLE_TIMEOUT_SEC,
        processes: Callable[[Path], list[str]] | None = None,
        max_retries: int = MAX_RETRIES,
        max_late_recoveries: int = MAX_LATE_RECOVERIES,
        max_pair_recoveries: int = MAX_PAIR_RECOVERIES,
        tick: float = TICK_SEC,
        poll: float = POLL_SEC,
        backoff_base: float = RATE_LIMIT_BACKOFF_BASE,
        backoff_max: float = RATE_LIMIT_BACKOFF_MAX,
        thinking_policy: str = rq.DEFAULT_THINKING_POLICY,
        pool_mode: str = "project",
        run: rq.Run | None = None,
        prompt: Callable[[Path, Task, Path], str] = build_prompt,
        clock: Callable[[], float] = time.time,
        sleep: Callable[[float], None] = time.sleep,
        status_path: Path | None = None,
        escalation_dir: Path | None = None,
        log: Callable[[str], None] = print,
        pid: int | None = None,
        planner_check: Callable[[Task], list[str]] | None = None,
        priorities: Mapping[str, int] | None = None,
        targets: Mapping[str, str] | None = None,
        allow_slugs: Collection[str] = (),
        min_free_pct: float = DISK_MIN_FREE_PCT,
        min_free_gb: float = DISK_MIN_FREE_GB,
        disk_usage: Callable[[Path], tuple[int, int, int]] | None = None,
        min_free_mem_pct: float = MEM_MIN_FREE_PCT,
        min_free_mem_gb: float = MEM_MIN_FREE_GB,
        memory_usage: Callable[[], tuple[int, int, int] | None] | None = None,
        cleanup_every: float = CLEANUP_EVERY_SEC,
    ):
        if max_workers < 1 or max_workers > rq.MAX_WORKERS_LIMIT:
            raise ValueError(f"--max-workers fuera de rango: {max_workers} (1 a {rq.MAX_WORKERS_LIMIT})")
        if pool_mode not in POOL_MODES:
            raise ValueError(f"--pool-mode desconocido: {pool_mode}")
        self.root = root
        self.store = store
        self.pool = pool
        self.planner_check = planner_check or self.planner_problems
        self.runner = runner
        self.merger = merger
        self.max_workers = max_workers
        self.launch_enabled = launch_enabled
        self.base = base
        self.stagger = stagger
        self.task_timeout = task_timeout
        self.idle_timeout = idle_timeout
        self.processes = processes or processes_in
        self.max_retries = max_retries
        self.max_late_recoveries = max_late_recoveries
        self.max_pair_recoveries = max_pair_recoveries
        self.tick = tick
        self.poll_every = poll
        self.backoff_base = backoff_base
        self.backoff_max = backoff_max
        self.thinking_policy = thinking_policy
        self.pool_mode = pool_mode
        self.run = rq.executor(run)
        self.prompt = prompt
        self.clock = clock
        self.sleep = sleep
        self.status_path = status_path or root / STATUS_FILE
        self.escalation_dir = escalation_dir or root / ESCALATION_DIR
        self.priorities = dict(priorities or {})
        self.targets = dict(targets or {})
        self.allow_slugs = tuple(allow_slugs or ())
        self.log = log
        self.pid = pid if pid is not None else os.getpid()
        self.last_launch = -1e18
        self.last_poll = -1e18
        self.min_free_pct = float(min_free_pct)
        self.min_free_gb = float(min_free_gb)
        self.disk_usage = disk_usage or shutil.disk_usage
        self.min_free_mem_pct = float(min_free_mem_pct)
        self.min_free_mem_gb = float(min_free_mem_gb)
        self.memory_usage = memory_usage or system_memory
        self.cleanup_every = cleanup_every
        self.last_cleanup = -1e18
        self.last_disk_warn = -1e18
        self.disk_low = False
        self.disk: dict = {}
        self.last_memory_warn = -1e18
        self.memory_low = False
        self.memory: dict = {}
        # Motivo de la puerta de lanzamiento por ticket, refrescado en cada ciclo: levantar
        # `launch: false` en el fragmento surte efecto sin reiniciar el scheduler (ADR 038 §17.10).
        self._launch_gates: dict[str, str] = {}
        self._infra_retries: dict[str, int] = {}
        self.merging: set[str] = set()
        self.merge_active = 0
        self.merge_max_concurrency = 0
        self._merge_lock = threading.Lock()
        self._stop = threading.Event()
        self._merge_thread: threading.Thread | None = None

    # -- disco y limpieza ---------------------------------------------------------------------

    def measure_disk(self) -> dict:
        """Espacio libre del peor de los volúmenes del scheduler (repo y pool de worktrees).

        Un volumen que no se puede medir no cuenta: sin datos no se frena a nadie. Devuelve `{}` si
        no se midió ninguno.
        """
        worst: dict = {}
        for path in dict.fromkeys((self.root, self.pool.pool_dir)):
            probe = path
            while not probe.exists() and probe != probe.parent:
                probe = probe.parent
            try:
                total, _used, free = self.disk_usage(probe)
            except (OSError, ValueError):
                continue
            if total <= 0:
                continue
            reading = {
                "path": str(path), "free_gb": round(free / 1024**3, 1),
                "free_pct": round(100.0 * free / total, 1),
            }
            if not worst or reading["free_pct"] < worst["free_pct"]:
                worst = reading
        return worst

    def refresh_disk(self) -> bool:
        """Actualiza la guarda de disco; `True` si no se deben lanzar tareas `F1` nuevas."""
        reading = self.measure_disk()
        low = bool(reading) and (
            (self.min_free_pct > 0 and reading["free_pct"] < self.min_free_pct)
            or (self.min_free_gb > 0 and reading["free_gb"] < self.min_free_gb)
        )
        now = self.clock()
        if low and (not self.disk_low or now - self.last_disk_warn >= DISK_WARN_EVERY_SEC):
            self.last_disk_warn = now
            self.log(
                f"AVISO disco: {reading['free_gb']} GB libres ({reading['free_pct']} %) en "
                f"{reading['path']}, por debajo del mínimo ({self.min_free_pct:g} % / "
                f"{self.min_free_gb:g} GB): no se lanzan tareas F1 nuevas hasta que se libere espacio"
            )
        elif not low and self.disk_low:
            self.log(
                f"disco recuperado ({reading.get('free_gb')} GB, {reading.get('free_pct')} % libres): "
                "se reanuda el lanzamiento de tareas F1"
            )
        self.disk_low = low
        self.disk = {**reading, "low": low}
        return low

    def measure_memory(self) -> dict:
        """RAM que el scheduler puede dar por disponible, o `{}` si no se puede medir.

        Igual que el disco: una medida que falla no frena a nadie (sin datos no se bloquea la cola).
        """
        try:
            total, _used, available = self.memory_usage()
        except (OSError, ValueError, TypeError):
            return {}
        if not total or total <= 0:
            return {}
        available = max(0, min(int(available), int(total)))
        return {
            "total_gb": round(total / 1024**3, 1),
            "free_gb": round(available / 1024**3, 1),
            "free_pct": round(100.0 * available / total, 1),
        }

    def refresh_memory(self) -> bool:
        """Actualiza la guarda de memoria; `True` si no se deben lanzar tareas `F1` nuevas."""
        reading = self.measure_memory()
        low = bool(reading) and (
            (self.min_free_mem_pct > 0 and reading["free_pct"] < self.min_free_mem_pct)
            or (self.min_free_mem_gb > 0 and reading["free_gb"] < self.min_free_mem_gb)
        )
        now = self.clock()
        if not reading:
            if (self.min_free_mem_pct > 0 or self.min_free_mem_gb > 0) and (
                now - self.last_memory_warn >= MEMORY_WARN_EVERY_SEC
            ):
                self.last_memory_warn = now
                self.log(
                    "memoria: este sistema no expone una medida fiable (sin `/proc/meminfo` ni "
                    "`psutil`); la guarda de memoria queda inactiva"
                )
        elif low and (not self.memory_low or now - self.last_memory_warn >= MEMORY_WARN_EVERY_SEC):
            self.last_memory_warn = now
            self.log(
                f"AVISO memoria: {reading['free_gb']} GB disponibles ({reading['free_pct']} %) de "
                f"{reading['total_gb']} GB, por debajo del mínimo ({self.min_free_mem_pct:g} % / "
                f"{self.min_free_mem_gb:g} GB): no se lanzan tareas F1 nuevas hasta que se libere memoria"
            )
        elif not low and self.memory_low:
            self.log(
                f"memoria recuperada ({reading.get('free_gb')} GB, {reading.get('free_pct')} % "
                "disponibles): se reanuda el lanzamiento de tareas F1"
            )
        self.memory_low = low
        self.memory = {**reading, "low": low, "measured": bool(reading)}
        return low

    @staticmethod
    def protected_branch(name: str, tasks: Sequence[Task], base: str) -> bool:
        """Ramas que la limpieza no toca jamás: la base, `main`, `auto/*` y cualquier target."""
        if name in PROTECTED_BRANCHES or name == base or name.startswith(PROTECTED_BRANCH_PREFIXES):
            return True
        return any(task.target_branch == name for task in tasks)

    def prune_merged_branches(self, tasks: Sequence[Task]) -> list[str]:
        """Borra las ramas locales de tareas `MERGED` cuyos commits ya están en su target.

        Solo `wave-2c/…` y solo si: todas las tareas que la usan están `MERGED`, no está echada en
        ningún worktree, no es el target de nadie ni una rama protegida, ninguna tarea viva la
        referencia como `oracle_branch` y `git merge-base --is-ancestor` confirma que está dentro
        de su target (así `branch -D` no pierde commits).
        """
        by_branch: dict[str, list[Task]] = {}
        for task in tasks:
            if task.branch:
                by_branch.setdefault(task.branch, []).append(task)
        live_refs = {
            task.oracle_branch for task in tasks if task.oracle_branch and task.state != "MERGED"
        }
        deleted: list[str] = []
        for branch, owners in by_branch.items():
            if not branch.startswith(CLEANUP_BRANCH_PREFIX):
                continue
            if self.protected_branch(branch, tasks, self.base) or branch in live_refs:
                continue
            if any(owner.state != "MERGED" for owner in owners):
                continue
            if not rq.branch_exists(self.root, branch, self.run):
                continue
            if rq.branch_worktree(self.root, branch, self.run):
                continue
            target = owners[0].target_branch
            if not rq.branch_exists(self.root, target, self.run):
                continue
            merged = self.run(["git", "merge-base", "--is-ancestor", branch, target], self.root, None)
            if merged.returncode != 0:
                continue
            if self.run(["git", "branch", "-D", branch], self.root, None).returncode == 0:
                deleted.append(branch)
        return deleted

    def reclaim_idle_pool(self, tasks: Sequence[Task]) -> list[str]:
        """Con el disco bajo, borra la caché de compilación de los worktrees que nadie usa."""
        if self.pool_mode != "project":
            return []
        busy = self.busy_slots(tasks) | set(self.pool.quarantined())
        pool_dir = self.pool.pool_dir.resolve()
        freed: list[str] = []
        for name in self.pool.names():
            if name in busy:
                continue
            for directory in RECLAIM_DIRS:
                target = self.pool.path_of(name) / directory
                try:
                    inside = target.resolve().is_relative_to(pool_dir)
                except OSError:
                    continue
                if target.is_symlink() or not target.is_dir() or not inside:
                    continue
                shutil.rmtree(target, ignore_errors=True)
                freed.append(f"{name}/{directory}")
        return freed

    def cleanup(self, *, force: bool = False) -> list[str]:
        """Limpieza periódica (`cleanup_every`) o forzada. Devuelve lo que borró, para el log."""
        now = self.clock()
        if not force and now - self.last_cleanup < self.cleanup_every:
            return []
        self.last_cleanup = now
        tasks = self.store.load()
        done = [f"rama {name}" for name in self.prune_merged_branches(tasks)]
        if self.disk_low:
            done += [f"caché {name}" for name in self.reclaim_idle_pool(tasks)]
        self.run(["git", "worktree", "prune"], self.root, None)
        if done:
            self.log(f"limpieza: {len(done)} elemento(s): {', '.join(done[:10])}" + (" …" if len(done) > 10 else ""))
        return done

    # -- utilidades ---------------------------------------------------------------------------

    def note(self, task: Task, message: str) -> None:
        task.note(message, self.clock)
        self.log(f"[{task.id}] {message}")

    def busy_slots(self, tasks: Sequence[Task]) -> set[str]:
        return {
            task.pool_slot
            for task in tasks
            if task.pool_slot and task.state in ("RUNNING", "MERGING")
        } | set(self.merge_slots)

    @property
    def merge_slots(self) -> set[str]:
        return set(getattr(self, "_merge_slots", set()))

    def running_agents(self, tasks: Sequence[Task]) -> list[Task]:
        return [task for task in tasks if task.is_agent and task.state == "RUNNING"]

    def branch_head(self, branch: str) -> str:
        result = self.run(["git", "rev-parse", "--verify", "--quiet", branch], self.root, None)
        return (result.stdout or "").strip() if result.returncode == 0 else ""

    def delivered(self, task: Task) -> bool:
        if not task.branch or not rq.branch_exists(self.root, task.branch, self.run):
            return False
        if task.launch_head and self.branch_head(task.branch) == task.launch_head:
            # Un reintento sobre una rama que ya tenía commits: si el agente no la movió, no hay
            # entrega nueva (volver a fusionar lo mismo solo gastaría otro intento).
            return False
        if task.rebase_only:
            result = self.run(
                ["git", "merge-base", "--is-ancestor", task.target_branch, task.branch], self.root, None
            )
            return result.returncode == 0
        return rq.branch_commits_ahead(self.root, task.branch, task.target_branch, self.run) > 0

    def thread_busy(self, thread_id: str) -> bool:
        try:
            return self.runner.status(thread_id).busy
        except Exception:  # noqa: BLE001  (sin t3 no se libera nada por error)
            return True

    def escalate(self, task: Task, error: str, *, reason: str = "fail") -> None:
        """Marca la tarea `ESCALATED` y deja el diff de su rama para Opus.

        `reason` distingue una escalada por `timeout`/`idle` (el hilo puede entregar después y la
        entrega se recupera sola) de un fallo, que no se reintenta sin que Opus lo pida.
        """
        task.state = "ESCALATED"
        task.escalation = reason or escalation_kind(task) or "fail"
        task.last_error = one_line(error, 300)
        task.pid = 0
        self.note(task, f"ESCALATED: {task.last_error}")
        self.escalation_dir.mkdir(parents=True, exist_ok=True)
        safe = task.id.replace("/", "_").replace(":", "__")
        (self.escalation_dir / f"{safe}.err").write_text(task.last_error + "\n", encoding="utf-8")
        diff = ""
        if task.branch and rq.branch_exists(self.root, task.branch, self.run):
            result = self.run(["git", "diff", f"{task.target_branch}...{task.branch}"], self.root, None)
            diff = result.stdout or ""
        (self.escalation_dir / f"{safe}.diff").write_text(diff, encoding="utf-8")

    def fail(self, task: Task, error: str) -> None:
        """Un fallo cuenta como intento; más de `max_retries` → `ESCALATED`."""
        task.attempts += 1
        task.pid = 0
        task.thread_id = ""
        if task.attempts > self.max_retries:
            self.escalate(task, f"{task.attempts} fallo(s): {error}")
            return
        task.state = "READY"
        task.last_error = one_line(error, 300)
        self.note(task, f"fallo {task.attempts}/{self.max_retries}: {task.last_error}; vuelve a READY")

    def backoff(self, task: Task, error: str) -> None:
        """429 / rate limit: backoff exponencial **de esta tarea**, sin gastar intento."""
        task.rate_limit_hits += 1
        delay = min(self.backoff_base * (2 ** (task.rate_limit_hits - 1)), self.backoff_max)
        task.not_before = self.clock() + delay
        task.state = "READY"
        task.pid = 0
        task.thread_id = ""
        task.last_error = one_line(error, 200)
        self.note(task, f"rate limit ({task.rate_limit_hits}); backoff {delay:g}s solo para esta tarea")

    # -- reconciliación -----------------------------------------------------------------------

    def validate(self, tasks: Sequence[Task]) -> None:
        for task in tasks:
            if task.state in ("ESCALATED", "MERGED"):
                continue
            problems = task_problems(task, self.allow_slugs)
            if problems:
                if task.state == "RUNNING" and task.pool_slot:
                    # El hilo sigue vivo: su worktree no queda libre (otra tarea no puede echarlo
                    # mientras el agente escribe en él) hasta que la cuarentena lo vea ocioso.
                    self.pool.quarantine(task.pool_slot, task.thread_id, task.id, self.clock)
                    task.pool_slot = ""
                self.escalate(task, "; ".join(problems), reason="invalid")

    def unblock(self, tasks: Sequence[Task]) -> None:
        states = {task.id: task.state for task in tasks}
        for task in tasks:
            if task.state not in ("BLOCKED", "READY"):
                continue
            missing = [dep for dep in task.depends_on if states.get(dep) != "MERGED"]
            unknown = [dep for dep in task.depends_on if dep not in states]
            if missing and task.state == "READY":
                task.state = "BLOCKED"
            elif not missing and task.state == "BLOCKED":
                task.state = "READY"
                task.last_error = ""
                self.note(task, "dependencias fusionadas: READY")
            if unknown:
                task.last_error = "depends_on desconocidas: " + ", ".join(unknown)
        for task in tasks:
            if task.state == "READY" and task.kind in ("cross_check", "mechanical"):
                task.state = "VERIFYING"
                self.note(task, f"{task.kind}: directa al merge_worker")

    def recover_orphans(self, tasks: Sequence[Task]) -> list[str]:
        """`RUNNING`/`VERIFYING`/`MERGING` sin PID vivo ni hilo activo vuelven a la cola."""
        recovered: list[str] = []
        for task in tasks:
            if task.state not in ACTIVE_STATES:
                continue
            if task.state == "MERGING":
                if task.id in self.merging:
                    continue
                task.state = "VERIFYING"
                task.pid = 0
                self.note(task, "huérfana en MERGING: vuelve a VERIFYING")
                recovered.append(task.id)
                continue
            if task.state == "RUNNING":
                # `scheduler_lock` garantiza un solo `tasks run` por checkout: un PID que no es el
                # nuestro es de un proceso muerto (aunque el número lo haya reutilizado otro).
                if task.pid == self.pid:
                    continue
                if task.thread_id and self.thread_busy(task.thread_id):
                    task.pid = self.pid  # se adopta: el hilo sigue vivo
                    task.activity_ts = task.activity_ts or self.clock()
                    task.started_ts = task.started_ts or self.clock()
                    self.note(task, "hilo vivo de un arranque anterior: adoptado")
                    continue
                if self.delivered(task):
                    task.state = "REVIEW_OPUS" if task.role == "planner" else "VERIFYING"
                    self.note(task, f"huérfana con entrega en `{task.branch}`: {task.state}")
                else:
                    task.state = "READY"
                    self.note(task, "huérfana sin entrega: vuelve a READY")
                task.pid = 0
                task.thread_id = ""
                if task.pool_slot:
                    self.pool.release(task.pool_slot)
                    task.pool_slot = ""
                recovered.append(task.id)
                continue
            if task.state == "VERIFYING" and task.kind == "agent" and not self.delivered(task):
                task.state = "READY"
                self.note(task, "en VERIFYING sin entrega en su rama: vuelve a READY")
                recovered.append(task.id)
        return recovered

    def closing_report(self, task: Task) -> str:
        """Ruta del cierre JSON del rol dentro de su rama ('' si el rol no firma cierre)."""
        if task.role == "planner":
            return orchestrate_wave2.planner_report_path(task.ccaa)
        if task.role in ("coder", "oracle", "auditor") and task.ticket:
            return orchestrate_wave2.report_path(task.ticket, task.role)
        return ""

    def report_blockers_at(self, task: Task, head: str) -> list[ReportBlocker]:
        """Bloqueos tipados del cierre de `task` en `head` (vacío si ese sha no tiene cierre).

        Se lee de la rama, donde quedó escrito el cierre, no del árbol de trabajo: la entrega es un
        sha y el mismo sha tiene que dar siempre el mismo veredicto.
        """
        path = self.closing_report(task)
        if not path or not head:
            return []
        shown = self.run(["git", "show", f"{head}:{path}"], self.root, None)
        if shown.returncode != 0:
            return []
        try:
            report = json.loads(shown.stdout or "")
        except json.JSONDecodeError:
            return [ReportBlocker("malformed", f"`{path}` no es JSON válido en `{head[:10]}`")]
        return report_blocker_details(report)

    def delivery_blockers(self, task: Task, head: str) -> list[str]:
        """Lo que impide aceptar la entrega de `head`: un cierre con `needs_adr` o un `check` en rojo.

        Se lee de la rama (donde quedó escrito el cierre), no del árbol de trabajo: la entrega es
        un sha. Sin cierre en la rama no hay bloqueo aquí: `verify-scope` y el `closure` del
        merge_worker siguen siendo la puerta.
        """
        return [blocker.message for blocker in self.report_blockers_at(task, head)]

    def block_recovery(self, task: Task, head: str, reason: str) -> None:
        """Deja constancia (una vez por sha) de por qué la entrega tardía no se acepta sola."""
        if task.recovery_blocked == head:
            return
        task.recovery_blocked = head
        task.last_error = one_line(f"entrega tardía {head[:10]} sin aceptar: {reason}", 300)
        self.note(task, task.last_error)

    def thread_live(self, thread_id: str, status: ThreadStatus | None) -> bool:
        """Si el hilo sigue vivo; sin `t3` que conteste se da por vivo (no se recupera a ciegas)."""
        if not thread_id:
            return False
        if status is None:
            return self.thread_busy(thread_id)
        return status.state in ("running", "unknown")

    def late_delivery_heads(self, tasks: Sequence[Task]) -> dict[str, str]:
        """`ESCALATED` por `timeout`/`idle` con una entrega nueva que aún no se ha aceptado.

        Devuelve tarea → sha mirando solo el estado y la rama (`git`, barato): el hilo se consulta
        después, fuera del cerrojo del fichero de tareas. Un sha ya rechazado (`rejected_head`), ya
        recuperado o ya bloqueado por su cierre no vuelve a la lista.
        """
        heads: dict[str, str] = {}
        for task in tasks:
            if task.state != "ESCALATED" or not task.is_agent:
                continue
            if escalation_kind(task) not in RECOVERABLE_ESCALATIONS:
                continue
            if task.recoveries >= self.max_late_recoveries or not task.branch:
                continue
            if not self.delivered(task):
                continue
            head = self.branch_head(task.branch)
            if not head or head in (task.rejected_head, task.recovered_head, task.recovery_blocked):
                continue
            heads[task.id] = head
        return heads

    def recover_late_deliveries(
        self,
        tasks: Sequence[Task],
        heads: Mapping[str, str],
        statuses: Mapping[str, ThreadStatus] | None = None,
    ) -> list[str]:
        """Recupera las entregas de `heads` (`VERIFYING`, o `REVIEW_OPUS` si es un Planner).

        El hilo agotó su tiempo pero siguió trabajando y dejó commits válidos en su rama; esa
        entrega nunca pasó por el merge_worker, así que se recupera tal cual **sin relanzar el
        agente** y sin gastar intento. No se acepta mientras su hilo siga vivo (la rama todavía
        puede moverse), ni un sha que el merge_worker ya rechazó (`rejected_head`), ni el mismo sha
        dos veces, ni una entrega cuyo cierre pida ADR o deje una comprobación en `fail`.
        """
        statuses = statuses or {}
        recovered: list[str] = []
        for task in tasks:
            head = heads.get(task.id)
            if not head or task.state != "ESCALATED":
                continue
            if self.thread_live(task.thread_id, statuses.get(task.id)):
                continue
            kind = escalation_kind(task)
            if kind not in RECOVERABLE_ESCALATIONS:
                continue
            # Se guarda el motivo antes de tocar `last_error`: el estado viejo solo lo lleva en su
            # prefijo y `block_recovery` lo reescribe con el bloqueo.
            task.escalation = kind
            blockers = self.delivery_blockers(task, head)
            if blockers:
                self.block_recovery(task, head, "; ".join(blockers))
                continue
            if task.role == "planner" and not task.approved:
                problems = self.planner_check(task)
                if problems:
                    self.block_recovery(task, head, "fragmento en rojo: " + problems[0])
                    continue
                state = "REVIEW_OPUS"
            else:
                state = "VERIFYING"
            task.state = state
            task.escalation = kind
            task.pid = 0
            task.feedback = ""
            task.rebase_only = False
            task.last_error = ""
            task.recovery_blocked = ""
            task.recovered_head = head
            task.recoveries += 1
            self.note(
                task,
                f"entrega tardía en `{task.branch}` ({head[:10]}): {state} sin relanzar el agente",
            )
            recovered.append(task.id)
        return recovered

    # -- parejas en el limbo (Coder + Oracle con un hermano escalado) ---------------------------

    def pair_evidence(self, task: Task, *others: Task) -> tuple[str, str, str]:
        """Evidencia del cierre que para la pareja: `(motivo, detalle, sha)` del primero que salga.

        Mira el sha que el camino de entregas tardías ya rechazó (`recovery_blocked`), luego el que
        rechazó el `merge_worker` (`rejected_head`) y, si no hay ninguno, la punta de la rama. El
        orden de motivos es el del `merge_worker` (`PAIR_EVIDENCE_ORDER`): `needs_adr` antes que
        severidad alta y ambas antes que una comprobación en rojo; dentro de un cierre se respeta el
        orden en que el cierre las escribió.
        """
        heads = [
            task.recovery_blocked,
            task.rejected_head,
            self.branch_head(task.branch) if task.branch else "",
        ]
        found: dict[str, tuple[str, str, str]] = {}
        for head in heads:
            if not head:
                continue
            for report_task in (task, *others):
                for blocker in self.report_blockers_at(report_task, head):
                    reason = PAIR_EVIDENCE_KIND.get(blocker.kind, blocker.kind)
                    found.setdefault(reason, (reason, blocker.message, head))
            if found:
                break
        for reason in PAIR_EVIDENCE_ORDER:
            if reason in found:
                return found[reason]
        return ("", "", "")

    def pair_triage(self, tasks: Sequence[Task]) -> list[PairLimbo]:
        """Qué se hace con cada pareja en el limbo, ya con la evidencia de las ramas.

        - `late`: el hermano se escaló por `timeout`/`idle` **y** su rama tiene una entrega nueva que
          ningún cierre bloquea; la recoge `recover_late_deliveries` con su propio tope.
        - `relaunch`: transitorio sin entrega aceptable y con tope de relanzamientos disponible.
        - `settle`: todo lo demás (cierre con `needs_adr`/severidad/`check` en rojo, fallo gastado,
          entrega ya rechazada o tope de relanzamientos agotado): la pareja no puede cerrarse sola.
        """
        by_id = {task.id: task for task in tasks}
        triaged: list[PairLimbo] = []
        for limbo in pair_limbos(tasks):
            waiting = by_id.get(limbo.waiting_id)
            blocker = by_id.get(limbo.blocker_id)
            if waiting is None or blocker is None:
                continue
            reason, detail, head = self.pair_evidence(blocker, waiting)
            kind = escalation_kind(blocker)
            if reason:
                action = "settle"
            elif kind in RECOVERABLE_ESCALATIONS:
                fresh = bool(head) and head not in (
                    blocker.rejected_head, blocker.recovered_head, blocker.recovery_blocked
                )
                if fresh and self.delivered(blocker):
                    action = "late"
                    detail = "entrega nueva en su rama: la recoge la entrega tardía"
                elif blocker.pair_recoveries < self.max_pair_recoveries:
                    action = "relaunch"
                    detail = detail or f"{kind} sin entrega: un relanzamiento de la pareja"
                else:
                    action = "settle"
                    detail = detail or f"{kind} sin entrega y sin relanzamientos de pareja"
                reason = kind
            else:
                action = "settle"
                reason = kind or "unknown"
            triaged.append(
                replace(
                    limbo,
                    action=action,
                    reason=reason,
                    detail=detail or limbo.detail,
                    head=head
                    or (self.branch_head(blocker.branch) if blocker.branch else ""),
                )
            )
        return triaged

    def apply_pair_limbos(
        self,
        tasks: Sequence[Task],
        limbos: Sequence[PairLimbo],
        statuses: Mapping[str, ThreadStatus] | None = None,
        *,
        limit: int | None = None,
    ) -> list[str]:
        """Cierra o relanza las parejas del limbo. Devuelve lo aplicado (`acción:tarea`).

        Nunca fusiona: la mitad entregada **no** entra sola al `merge_worker` (la validación doble
        sigue siendo la del ticket) y nada de esto gasta intento del agente. Un hermano con el hilo
        vivo no se toca: su rama todavía puede moverse y `recover_late_deliveries` tiene la última
        palabra. La clave `hermano@sha` hace la operación idempotente: el mismo limbo no se cierra
        dos veces.
        """
        statuses = statuses or {}
        by_id = {task.id: task for task in tasks}
        applied: list[str] = []
        for limbo in limbos:
            if limit is not None and len(applied) >= limit:
                break
            waiting = by_id.get(limbo.waiting_id)
            blocker = by_id.get(limbo.blocker_id)
            if waiting is None or blocker is None:
                continue
            if waiting.state != "VERIFYING" or blocker.state != "ESCALATED":
                continue
            if limbo.action == "late":
                continue  # camino propio, con su tope y su idempotencia
            if self.thread_live(blocker.thread_id, statuses.get(blocker.id)):
                continue
            head = limbo.head or blocker.recovery_blocked or blocker.rejected_head
            key = f"{blocker.id}@{head or 'sin-sha'}"
            if waiting.pair_settled == key:
                continue
            action, reason, detail = limbo.action, limbo.reason, limbo.detail
            if action == "relaunch":
                if not self.launch_enabled:
                    continue  # la política de esta máquina es no lanzar: se queda como está
                missing = [
                    dep
                    for dep in blocker.depends_on
                    if dep not in by_id or by_id[dep].state != "MERGED"
                ]
                closed = self.launch_gate(blocker)
                if missing or closed:
                    # Relanzarlo no serviría: la puerta lo deja en READY para siempre. Se cierra.
                    action, reason = "settle", "blocked"
                    detail = (
                        "dependencias sin fusionar: " + ", ".join(missing) if missing else closed
                    )
                else:
                    blocker.pair_recoveries += 1
                    blocker.state = "READY"
                    blocker.pid = 0
                    blocker.thread_id = ""
                    blocker.not_before = 0.0
                    blocker.last_error = ""
                    blocker.pair_blocker = waiting.id
                    blocker.pair_reason = reason
                    blocker.pair_settled = key
                    self.note(
                        blocker,
                        f"relanzado por la pareja {limbo.ticket} ({reason}, "
                        f"{blocker.pair_recoveries}/{self.max_pair_recoveries})",
                    )
                    self.note(
                        waiting,
                        f"su hermano `{blocker.id}` vuelve a READY: sigue en VERIFYING, no se "
                        "fusiona media pareja",
                    )
                    applied.append(f"relaunch:{blocker.id}")
                    continue
            # Cerrar la pareja: el hermano conserva su escalada (es el hecho) y la mitad entregada
            # deja de fingir que está en vuelo, con la evidencia que para la fusión.
            settled_reason = "needs_adr" if reason == "needs_adr" else "pair"
            message = (
                f"pareja {limbo.ticket} bloqueada por `{blocker.id}` ({reason or 'sin motivo'})"
                + (f": {detail}" if detail else "")
            )
            blocker.pair_blocker = waiting.id
            blocker.pair_reason = reason
            blocker.pair_settled = key
            waiting.pair_blocker = blocker.id
            waiting.pair_reason = reason
            waiting.pair_settled = key
            self.escalate(waiting, message, reason=settled_reason)
            self.note(
                blocker,
                f"pareja {limbo.ticket} cerrada con `{waiting.id}` ({reason or 'sin motivo'}); "
                "su diff sigue aquí",
            )
            applied.append(f"settle:{waiting.id}")
        return applied

    # -- agentes ------------------------------------------------------------------------------

    def worktree_jobs(self, task: Task) -> list[str]:
        """Procesos vivos con el cwd dentro del worktree, salvo el propio agente.

        `clerk test`, `pytest` o un `nix develop` largo solo escriben en `_build/` (ignorado por
        git) o en ningún sitio: sin esto el hilo parece parado y el `idle` lo escala en falso.
        """
        if not task.worktree:
            return []
        return [job for job in self.processes(Path(task.worktree)) if job not in AGENT_COMMANDS]

    def worktree_signature(self, task: Task) -> str:
        if not task.worktree or not Path(task.worktree).is_dir():
            return ""
        head = self.run(["git", "rev-parse", "HEAD"], Path(task.worktree), None)
        status = self.run(["git", "status", "--porcelain"], Path(task.worktree), None)
        return f"{(head.stdout or '').strip()}|{hash(status.stdout or '')}"

    def to_poll(self, tasks: Sequence[Task]) -> dict[str, str]:
        """Hilos que sondear (tarea → hilo): se consultan **fuera** del cerrojo del fichero."""
        return {
            task.id: task.thread_id
            for task in self.running_agents(tasks)
            if task.pid == self.pid and task.thread_id
        }

    def fetch_statuses(self, threads: dict[str, str]) -> dict[str, ThreadStatus]:
        statuses: dict[str, ThreadStatus] = {}
        for task_id, thread_id in threads.items():
            try:
                statuses[task_id] = self.runner.status(thread_id)
            except Exception as error:  # noqa: BLE001  (t3 caído: cuenta como desconocido)
                statuses[task_id] = ThreadStatus(state="unknown", error=str(error))
        return statuses

    def poll(self, tasks: Sequence[Task], statuses: dict[str, ThreadStatus] | None = None) -> None:
        now = self.clock()
        if statuses is None:
            statuses = self.fetch_statuses(self.to_poll(tasks))
        for task in self.running_agents(tasks):
            if task.pid != self.pid:
                continue
            status = statuses.get(task.id)
            if status is None:
                continue
            if status.worktree and not task.worktree:
                task.worktree = status.worktree
            signature = status.signature + "#" + self.worktree_signature(task)
            if signature != task.activity_sig:
                task.activity_sig = signature
                task.activity_ts = now
            elif status.busy and self.worktree_jobs(task):
                task.activity_ts = now
            if status.busy or status.state == "unknown":
                if now - task.started_ts > self.task_timeout:
                    self.timeout(task, f"timeout: {self.task_timeout:g}s sin terminar")
                elif now - task.activity_ts > self.idle_timeout:
                    self.timeout(task, f"idle: {self.idle_timeout:g}s sin actividad en el hilo ni en el worktree")
                continue
            self.finished(task, status)

    def timeout(self, task: Task, error: str) -> None:
        """No hay interrupt por CLI: escala, libera el slot y pone el worktree en cuarentena."""
        slot = task.pool_slot
        self.pool.quarantine(slot, task.thread_id, task.id, self.clock)
        task.pool_slot = ""
        reason = "idle" if error.startswith("idle") else "timeout"
        self.escalate(
            task,
            f"{error} (hilo {task.thread_id}; worktree {slot or task.worktree} en cuarentena)",
            reason=reason,
        )

    def finished(self, task: Task, status: ThreadStatus) -> None:
        if status.state == "failed" and rq.RATE_LIMIT_RE.search(status.error or ""):
            self._release_agent(task, commit=False)
            self.backoff(task, status.error)
            return
        self._release_agent(task, commit=True)
        if self.delivered(task):
            task.pid = 0
            task.feedback = ""
            task.rebase_only = False
            if task.role == "planner" and not task.approved:
                problems = self.planner_check(task)
                if problems:
                    task.feedback = (
                        "La validación automática del fragmento (`wire_wave2.fragment_problems`) está en "
                        "rojo; corrígelo antes de la revisión de Opus:\n- " + "\n- ".join(problems[:25])
                    )
                    self.fail(task, f"fragmento con {len(problems)} problema(s): {problems[0]}")
                    return
                task.state = "REVIEW_OPUS"
                self.note(task, "Planner entregado y fragmento validado: espera `tasks approve`")
            else:
                task.state = "VERIFYING"
                self.note(task, f"entregado en `{task.branch}`: VERIFYING")
            return
        detail = status.error or f"el hilo terminó ({status.state}) sin commits en `{task.branch}`"
        self.fail(task, detail)

    def planner_problems(self, task: Task) -> list[str]:
        """Comprobación mecánica del fragmento del Planner antes de que llegue a Opus."""
        path = backlog_fragments.fragment_rel(self.root, task.ccaa)
        shown = self.run(["git", "show", f"{task.branch}:{path}"], self.root, None)
        if shown.returncode != 0:
            return [f"el Planner no dejó `{path}` en `{task.branch}`"]
        try:
            fragment = json.loads(shown.stdout or "")
        except json.JSONDecodeError as error:
            return [f"`{path}` no es JSON válido: {error}"]
        import wire_wave2

        try:
            return list(wire_wave2.fragment_problems(self.root, task.ccaa, fragment))
        except Exception as error:  # noqa: BLE001  (un fragmento roto no tumba el ciclo)
            return [f"`wire_wave2.fragment_problems` falló: {error}"]

    def _release_agent(self, task: Task, *, commit: bool) -> None:
        """Rescata lo que el agente dejó sin commitear y devuelve su worktree al pool."""
        path = Path(task.worktree) if task.worktree else None
        if path and path.is_dir():
            if commit:
                self.run(["git", "add", "-A"], path, None)
                status = self.run(["git", "status", "--porcelain"], path, None)
                if (status.stdout or "").strip():
                    self.run(
                        ["git", "commit", "--quiet", "--no-verify", "-m",
                         f"wip({task.id}): cambios del agente sin commitear"],
                        path, None,
                    )
            if self.pool_mode == "t3-worktree":
                self.run(["git", "switch", "--detach", "--quiet"], path, None)
        if task.pool_slot:
            self.pool.release(task.pool_slot)
            task.pool_slot = ""

    def launch_gate(self, task: Task) -> str:
        """Motivo por el que la tarea no se arranca, o `""` si puede lanzarse (ADR 038 §17.10).

        La tarea pudo sembrarse antes de que el fragmento declarara el bloqueo, o entrar a mano con
        `tasks add`: la ejecución vuelve a preguntar en vez de fiarse de la expansión. El caché se
        vacía en cada ciclo, así que levantar `launch: false` no exige reiniciar el *scheduler*.

        Si el ticket no se localiza en ningún fragmento, la puerta **se cierra**: no hay contrato que
        leer y la ausencia del dato no puede leerse como permiso (ADR 038 §17.10). Una tarea sin
        ticket —mantenimiento, `general`— no pasa por aquí.
        """
        if not task.ticket:
            return ""
        if task.ticket in self._launch_gates:
            return self._launch_gates[task.ticket]
        try:
            ticket, backlog = find_ticket(self.root, task.ticket)
        except RuntimeError as error:
            reason = f"la puerta de lanzamiento no se puede leer: {error}"
        else:
            reason = "; ".join(orchestrate_wave2.launch_gate_problems(ticket, backlog))
        self._launch_gates[task.ticket] = reason
        return reason

    def launchable(self, tasks: Sequence[Task]) -> list[Task]:
        if not self.launch_enabled:
            return []
        now = self.clock()
        ready = [
            task
            for task in tasks
            if task.is_agent
            and task.state == "READY"
            and task.not_before <= now
            and not self.launch_gate(task)
        ]
        if self.disk_low or self.memory_low:
            # Guarda de disco o de memoria: lo nuevo (`F1`) espera (la tarea sigue en `READY`, así que
            # la cola se reanuda sola); auditor, fuzz, correcciones y rebases cierran lo ya empezado.
            ready = [task for task in ready if task.phase != "F1" or task.rebase_only]
        return sorted(ready, key=queue_key)

    def launch_next(self, tasks: Sequence[Task]) -> Task | None:
        """Lanza **una** tarea si hay slot, worktree y ha pasado el `stagger`."""
        if len(self.running_agents(tasks)) >= self.max_workers:
            return None
        now = self.clock()
        if now - self.last_launch < self.stagger:
            return None
        for task in self.launchable(tasks):
            launched = self.launch(task, tasks)
            if launched is None:
                return None  # sin worktree libre: no tiene sentido probar las siguientes
            if launched:
                self.last_launch = now
                return task
        return None

    def launch(self, task: Task, tasks: Sequence[Task]) -> bool | None:
        """True si arrancó; False si la tarea falló al arrancar; None si no hay worktree."""
        reason = self.launch_gate(task)
        if reason:
            # Última línea: `launchable()` ya filtra, pero nadie más puede arrancar el proceso de un
            # contrato bloqueado ni de un ticket con `launch: false` (ADR 038 §17.10).
            self.escalate(task, f"no se lanza: {reason}", reason="launch")
            return False
        if not task.branch:
            scope = task.ticket or task.ccaa or task.id
            task.branch = f"wave-2c/{scope}/{task.role}"
        slot = ""
        cwd = self.root
        worktree_base = ""
        if self.merger is not None and hasattr(self.merger, "ensure_target"):
            self.merger.ensure_target(task.target_branch)
        if self.pool_mode == "project":
            slot = self.pool.acquire(self.busy_slots(tasks))
            if not slot:
                return None
            ok, error = self.pool.assign(slot, task.branch, task.target_branch)
            if not ok:
                self.pool.release(slot)
                self.fail(task, error)
                return False
            cwd = self.pool.path_of(slot)
            task.launch_head = task.rejected_head
        else:
            # Fallback: el worktree lo crea T3 (`--worktree <base> --branch <rama>`); el pool es
            # lógico (14 plazas) y un worktree físico del pool solo sirve para leer el target.
            busy = len(self.running_agents(tasks)) + len(self.pool.quarantined())
            if busy >= self.pool.size:
                return None
            if rq.branch_exists(self.root, task.branch, self.run):
                previous = task.branch
                worktree_base = previous
                task.branch = rq.free_branch_name(
                    self.root, rq.attempt_branch(previous, task.attempts + 1), self.run
                )
            else:
                worktree_base = task.target_branch
            task.launch_head = ""
        reader = ""
        source = cwd
        if not slot:
            reader = self.pool.acquire(self.busy_slots(tasks))
            if reader:
                self.pool.scrub(reader)
                self.pool.git(reader, "switch", "--detach", "--quiet", task.target_branch)
                source = self.pool.path_of(reader)
        try:
            prompt = self.prompt(source, task, cwd if slot else None)
            thinking = thinking_of(source, task, self.thinking_policy)
        except Exception as error:  # noqa: BLE001  (prompt imposible: se escala, no tumba la cola)
            for name in (slot, reader):
                if name:
                    self.pool.release(name)
            self.escalate(task, f"no se pudo construir el prompt: {error}", reason="launch")
            return False
        if reader:
            self.pool.release(reader)
        title = f"{task.id} · {task.role}" + (" (rebase)" if task.rebase_only else "")
        result = self.runner.start(
            cwd, prompt, title=title, thinking=thinking,
            worktree_base=worktree_base, branch=task.branch if worktree_base else "",
        )
        if not result.ok or not result.thread_id:
            if slot:
                self.pool.release(slot)
            if rq.RATE_LIMIT_RE.search(result.output or ""):
                self.backoff(task, result.output)
            else:
                self.fail(task, "`t3 thread start` falló: " + one_line(result.output))
            return False
        now = self.clock()
        task.state = "RUNNING"
        task.thread_id = result.thread_id
        task.pool_slot = slot
        task.worktree = str(cwd) if slot else (result.worktree or "")
        task.pid = self.pid
        task.started_at = now_iso(self.clock)
        task.started_ts = now
        task.activity_ts = now
        task.activity_sig = ""
        task.not_before = 0.0
        self.note(task, f"RUNNING en {slot or 'worktree de T3'} (hilo {task.thread_id}, thinking={thinking})")
        return True

    # -- merge_worker -------------------------------------------------------------------------

    def merge_step(self) -> bool:
        """Una unidad, de principio a fin. True si había algo que fusionar."""
        with self._merge_lock:
            self.merge_active += 1
            self.merge_max_concurrency = max(self.merge_max_concurrency, self.merge_active)
            try:
                return self._merge_step()
            finally:
                self.merge_active -= 1

    def _merge_step(self) -> bool:
        if self.merger is None:
            return False
        with self.store.edit() as tasks:
            units = mergeable_units(tasks, self.clock())
            if not units:
                return False
            unit = units[0]
            slot = self.pool.acquire(self.busy_slots(tasks))
            if not slot:
                return False
            for task in unit.tasks:
                task.state = "MERGING"
                task.pid = self.pid
                self.merging.add(task.id)
            self._merge_slots = {slot}
            ids = [task.id for task in unit.tasks]
            unit = MergeUnit(unit.key, [copy.deepcopy(task) for task in unit.tasks], unit.priority, unit.seq)
        self.log(f"merge_worker: {unit.key} → `{unit.target}` en {slot}")
        try:
            result = self.merger.merge(unit, slot)
        except Exception as error:  # noqa: BLE001  (una unidad rota no tumba el worker)
            result = MergeResult("escalate", f"excepción en el merge_worker: {error}")
        expansion: list[Task] = []
        expansion_error = ""
        gated: list[str] = []
        if result.status == "merged" and unit.tasks[0].role == "planner":
            try:
                expansion = expand_planner(
                    self.pool.path_of(slot), unit.tasks[0], self.store.load(), self.base,
                    priorities=self.priorities, targets=self.targets,
                    allowed=self.allow_slugs, skipped_out=gated,
                )
            except (ValueError, OSError, json.JSONDecodeError) as error:
                expansion_error = str(error)
        if gated:
            # Un ticket con `launch: false` o el contrato bloqueado no genera tareas: se dice en el
            # log para que su ausencia no parezca un descuido del Planner (ADR 038 §17.10).
            self.log(
                f"merge_worker: {unit.key} sin expandir por la puerta de lanzamiento: "
                + ", ".join(sorted(gated))
            )
        self.pool.release(slot)
        self._merge_slots = set()
        with self.store.edit() as tasks:
            members = [tasks.get(task_id) for task_id in ids]
            members = [task for task in members if task is not None]
            for task in members:
                self.merging.discard(task.id)
                task.pid = 0
            self.apply_merge(tasks, members, unit, result)
            if expansion_error and members:
                self.escalate(
                    members[0],
                    f"Planner fusionado, pero la expansión a F1 falló: {expansion_error}",
                    reason="merge",
                )
            for task in expansion:
                if tasks.get(task.id) is None:
                    tasks.add(task)
            if expansion:
                self.log(f"merge_worker: {len(expansion)} tarea(s) F1 creadas desde {unit.key}")
        return True

    def apply_merge(self, tasks, members: list[Task], unit: MergeUnit, result: MergeResult) -> None:
        if result.status == "merged":
            for task in members:
                task.state = "MERGED"
                task.last_error = result.error
                task.feedback = ""
                self.note(task, f"MERGED en `{task.target_branch}` ({result.merged_sha[:10]})")
            for followup in followups_for(unit, tasks):
                tasks.add(followup)
            return
        if result.status == "retry":
            # El target no se pudo avanzar (checkout sucio, rama movida) o el cruce cayó por
            # infraestructura: se reintenta en un minuto sin gastar intento del agente. Los fallos
            # de infraestructura llevan tope para no reintentar para siempre.
            if result.infra:
                count = self._infra_retries.get(unit.key, 0) + 1
                self._infra_retries[unit.key] = count
                if count >= MAX_INFRA_RETRIES:
                    self._infra_retries.pop(unit.key, None)
                    for task in members:
                        self.escalate(
                            task,
                            f"fallo de infraestructura del merge_worker tras {count} intentos: {result.error}",
                            reason="merge",
                        )
                    return
            for task in members:
                task.state = "VERIFYING"
                task.not_before = self.clock() + MERGE_RETRY_SEC
                task.last_error = one_line(result.error, 300)
                self.note(task, f"merge aplazado {MERGE_RETRY_SEC:g}s: {task.last_error}")
            return
        self._infra_retries.pop(unit.key, None)
        if result.status == "rebase_failed":
            for task in members:
                if task.id in result.failed:
                    task.attempts += 1
                    if task.attempts > self.max_retries:
                        self.escalate(task, f"rebase imposible: {result.error}", reason="rebase")
                        continue
                    task.state = "READY"
                    task.priority = 0
                    task.rebase_only = True
                    task.last_error = one_line(result.error, 300)
                    self.note(task, "rebase fallido: READY con priority 0 y rebase_only")
                else:
                    task.state = "VERIFYING"
            return
        if result.status == "audit_fix":
            for task in members:
                rounds = sum(1 for other in tasks if other.id.startswith(f"{task.ticket}:fix"))
                if rounds >= MAX_AUDIT_FIX_ROUNDS:
                    self.escalate(
                        task,
                        f"el auditor sigue rechazando tras {rounds} corrección(es): {result.error}",
                        reason="audit",
                    )
                    continue
                try:
                    raw, backlog = find_ticket(self.root, task.ticket)
                except RuntimeError as error:
                    self.escalate(task, str(error), reason="merge")
                    continue
                n = rounds + 1
                fix = Task(
                    id=f"{task.ticket}:fix{n}", kind="agent", role="coder", ticket=task.ticket,
                    ccaa=task.ccaa, phase=task.phase, priority=PRIORITY_FIX,
                    files_owned=orchestrate_wave2.allowed_files(raw, backlog, "coder"),
                    target_branch=task.target_branch, state="READY",
                    branch=f"wave-2c/{task.ticket}/fix{n}",
                    feedback=AUDIT_FIX_HEADER + result.feedback.get(task.id, result.error),
                )
                tasks.add(fix)
                task.state = "BLOCKED"
                task.depends_on = [fix.id]
                task.branch = f"wave-2c/{task.ticket}/auditor-r{n + 1}"
                task.attempts = 0
                task.feedback = ""
                task.last_error = one_line(result.error, 300)
                self.note(task, f"rechazo corregible: {fix.id} al Coder; reauditoría en `{task.branch}` al fusionarse")
            return
        if result.status == "verify_failed":
            for task in members:
                message = result.feedback.get(task.id)
                if not message:
                    task.state = "VERIFYING"
                    continue
                task.feedback = message
                task.rejected_head = self.branch_head(task.branch) if task.branch else ""
                self.fail(task, result.error or "cruce en rojo")
            return
        for task in members:
            self.escalate(task, result.error or "merge escalado", reason="merge")

    def _merge_loop(self) -> None:
        while not self._stop.is_set():
            try:
                worked = self.merge_step()
            except Exception as error:  # noqa: BLE001
                self.log(f"merge_worker: error inesperado: {error}")
                worked = False
            if not worked:
                self._stop.wait(self.tick)

    # -- ciclo --------------------------------------------------------------------------------

    def cycle(self, *, recover: bool = False) -> list[Task]:
        """Un ciclo: releer, validar, recuperar, desbloquear, sondear, lanzar y escribir status.

        `t3 thread show` de los hilos vivos va fuera del cerrojo del fichero de tareas: nueve
        consultas no pueden bloquear al merge_worker ni a un `tasks approve` de Opus.
        """
        now = self.clock()
        self._launch_gates.clear()
        self.refresh_disk()
        self.refresh_memory()
        due = now - self.last_poll >= self.poll_every
        late: dict[str, str] = {}
        limbos: list[PairLimbo] = []
        with self.store.edit() as tasks:
            self.validate(tasks)
            if recover and due:
                # Huérfanos al ritmo del sondeo (no en cada tick): cuesta llamadas a git y a t3.
                self.recover_orphans(tasks)
            self.unblock(tasks)
            threads = self.to_poll(tasks) if due else {}
            if recover and due:
                late = self.late_delivery_heads(tasks)
                for task_id, _head in late.items():
                    task = tasks.get(task_id)
                    if task is not None and task.thread_id:
                        threads[task_id] = task.thread_id
                # Parejas con un hermano escalado: se decide con la evidencia de las ramas y se
                # consulta el hilo del hermano fuera del cerrojo (su rama puede moverse todavía).
                limbos = self.pair_triage(tasks)
                for limbo in limbos:
                    if limbo.thread_id:
                        threads[limbo.blocker_id] = limbo.thread_id
        statuses: dict[str, ThreadStatus] = {}
        if due:
            self.last_poll = now
            statuses = self.fetch_statuses(threads)
            self.pool.sweep_quarantine(self.thread_busy)
        with self.store.edit() as tasks:
            if due:
                self.poll(tasks, statuses)
                if recover:
                    self.recover_late_deliveries(tasks, late, statuses)
                    # Después de la entrega tardía: lo que ella acepta ya no es un limbo.
                    self.apply_pair_limbos(tasks, limbos, statuses)
            self.launch_next(tasks)
            snapshot = [copy.deepcopy(task) for task in tasks]
        try:
            # Con el disco bajo se limpia en cuanto se puede (el intervalo ya acota la frecuencia).
            self.cleanup()
        except Exception as error:  # noqa: BLE001  (la limpieza nunca para el ciclo)
            self.log(f"limpieza: error inesperado: {error}")
        self.write_status(snapshot)
        return snapshot

    def idle(self, tasks: Sequence[Task]) -> bool:
        if any(task.state in ("RUNNING", "MERGING") for task in tasks):
            return False
        if self.launch_enabled and (self.launchable(tasks) or any(
            task.is_agent and task.state == "READY" for task in tasks
        )):
            return False
        return not mergeable_units(tasks, self.clock()) and self.merge_active == 0

    def run_loop(self, *, watch: bool = False, max_cycles: int | None = None, threaded_merge: bool = True) -> list[Task]:
        snapshot = self.cycle(recover=True)
        if threaded_merge and self.merger is not None:
            self._merge_thread = threading.Thread(target=self._merge_loop, name="merge_worker", daemon=True)
            self._merge_thread.start()
        cycles = 0
        try:
            while True:
                if not threaded_merge:
                    self.merge_step()
                snapshot = self.cycle(recover=watch)
                if not watch and self.idle(snapshot):
                    break
                cycles += 1
                if max_cycles is not None and cycles >= max_cycles:
                    break
                self.sleep(self.tick)
        except KeyboardInterrupt:
            self.log("tasks: interrumpido; el estado queda en disco y se reanuda al arrancar")
        finally:
            self._stop.set()
            if self._merge_thread is not None:
                self._merge_thread.join(timeout=600)
            snapshot = [copy.deepcopy(task) for task in self.store.load()]
            self.write_status(snapshot)
        return snapshot

    # -- status -------------------------------------------------------------------------------

    def status_payload(self, tasks: Sequence[Task]) -> dict:
        now = self.clock()
        running = self.running_agents(tasks)
        quarantined = self.pool.quarantined()
        names = self.pool.names() if self.pool_mode == "project" else []
        busy = self.busy_slots(tasks)
        if self.pool_mode == "project":
            free = len([name for name in names if name not in busy and name not in quarantined])
        else:
            free = max(0, self.pool.size - len(running) - len(quarantined))
        return {
            "updated_at": now_iso(self.clock),
            "launch_enabled": self.launch_enabled,
            "disk": dict(self.disk),
            "memory": dict(self.memory),
            "slots": {"max": self.max_workers, "busy": len(running)},
            "pool": {"free": free, "busy": len(busy) if self.pool_mode == "project" else len(running), "quarantined": len(quarantined)},
            "active": [
                {"task": task.id, "role": task.role, "elapsed_s": int(now - (task.started_ts or now))}
                for task in sorted(running, key=lambda item: item.seq)
            ],
            "ready": [task.id for task in sorted(
                (task for task in tasks if task.state == "READY"),
                key=queue_key,
            )],
            "blocked": sum(1 for task in tasks if task.state == "BLOCKED"),
            "verifying": [task.id for task in tasks if task.state in ("VERIFYING", "MERGING")],
            "review_opus": [task.id for task in tasks if task.state == "REVIEW_OPUS"],
            "merged": sum(1 for task in tasks if task.state == "MERGED"),
            "post_merge_errors": [
                task.id for task in tasks if task.state == "MERGED" and task.last_error
            ],
            "escalated": [
                {"task": task.id, "error_1_linea": one_line(task.last_error, 160)}
                for task in tasks
                if task.state == "ESCALATED"
            ],
            # Parejas que no pueden cerrarse: la mitad entregada espera a un hermano escalado. Es
            # lo que el coordinador tiene que mirar de una vez, con el motivo ya separado
            # (`needs_adr` pide ADR; `severity`, `verify`, `fail`, `merge` no).
            "pairs": {
                "limbos": [limbo.to_dict() for limbo in pair_limbos(tasks)],
                "needs_adr": sorted(
                    {
                        task.ticket
                        for task in tasks
                        if task.pair_reason == "needs_adr" and task.ticket
                    }
                ),
                "settled": [
                    {
                        "ticket": task.ticket,
                        "task": task.id,
                        "reason": task.pair_reason,
                        "blocker": task.pair_blocker,
                        "head": task.pair_settled,
                    }
                    for task in sorted(tasks, key=lambda item: item.id)
                    if task.pair_settled and task.state == "ESCALATED"
                ],
            },
        }

    def write_status(self, tasks: Sequence[Task]) -> dict:
        payload = self.status_payload(tasks)
        self.status_path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.status_path.with_name(self.status_path.name + ".tmp")
        temporary.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        os.replace(temporary, self.status_path)
        return payload


@contextlib.contextmanager
def scheduler_lock(root: Path):
    """Una sola instancia de `tasks run` por checkout (si no, dos schedulers se pisarían)."""
    import fcntl

    path = root / SCHEDULER_LOCK
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a+", encoding="utf-8") as handle:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError(f"ya hay un `tasks run` vivo (cerrojo {path})") from None
        try:
            yield
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


# --------------------------------------------------------------------------------------------
# Rescate de los ficheros de estado de la cola por tickets
# --------------------------------------------------------------------------------------------


def import_legacy(
    root: Path,
    state_path: Path,
    tasks: _TaskList,
    *,
    overrides: dict[tuple[str, str], str],
    base: str,
    run: rq.Run | None = None,
) -> list[str]:
    """Tickets atascados en `RUNNING`/`CROSS_CHECKING` de una cola antigua → tareas P4.

    Cada rol con entrega en git entra en `VERIFYING` con su rama (el merge_worker los cruza en
    cuanto estén los dos); el que no tiene entrega entra en `READY`. `overrides` fija la rama buena
    cuando la registrada no lo es (W2-CV-10: el Oracle bueno es `wave2/W2-CV-10/oracle-r2-r2`).
    """
    state = rq.QueueState.load(state_path)
    imported: list[str] = []
    for ticket_id, ticket_state in sorted(state.tickets.items()):
        if ticket_state.status not in rq.INTERRUPTED_STATUSES:
            continue
        found = orchestrate_wave2.find_ticket(root, ticket_id)
        ccaa = str((found[1] if found else {}).get("ccaa") or "")
        for role in ("coder", "oracle"):
            task_id = f"{ticket_id}:{role}"
            if tasks.get(task_id) is not None:
                continue
            registered = ticket_state.coder_branch if role == "coder" else ticket_state.oracle_branch
            branch = overrides.get((ticket_id, role), registered)
            owned = orchestrate_wave2.allowed_files(found[0], found[1], role) if found else []
            delivered = rq.branch_commits_ahead(root, branch, base, run) > 0 if branch else False
            task = Task(
                id=task_id, kind="agent", role=role, ticket=ticket_id, ccaa=ccaa, phase="P4",
                priority=4, files_owned=owned, target_branch=base, branch=branch,
                state="VERIFYING" if delivered else "READY",
                thread_id=ticket_state.coder_thread if role == "coder" else ticket_state.oracle_thread,
                attempts=0,
            )
            task.note(f"importada de {state_path.name} ({ticket_state.status}; rama `{branch}`)")
            problems = task_problems(task)
            if problems:
                raise ValueError(f"{task_id}: " + "; ".join(problems))
            tasks.add(task)
            imported.append(task_id)
    return imported


# --------------------------------------------------------------------------------------------
# CLI (`run_wave2_queue.py tasks …`)
# --------------------------------------------------------------------------------------------


def tasks_path(args: argparse.Namespace) -> Path:
    path = Path(getattr(args, "tasks_file", None) or TASKS_FILE)
    return path if path.is_absolute() else args.root / path


def status_path_of(args: argparse.Namespace) -> Path:
    """`_target/wave_state_status.json`, o el que pida `--status-file`."""
    path = Path(getattr(args, "status_file", None) or STATUS_FILE)
    return path if path.is_absolute() else args.root / path


def make_pool(args: argparse.Namespace, run: rq.Run | None = None) -> WorktreePool:
    pool_dir = Path(args.pool_dir) if getattr(args, "pool_dir", None) else default_pool_dir(args.root, run)
    return WorktreePool(
        args.root, pool_dir, size=getattr(args, "pool_size", POOL_SIZE), run=run,
        t3=tuple(getattr(args, "t3", None) or ("t3",)), base=args.base,
        mode=getattr(args, "pool_mode", "project"),
        prefix=getattr(args, "pool_prefix", None) or POOL_PREFIX,
    )


def make_task_options(args: argparse.Namespace) -> dict:
    """`--priority` y `--target-for` (repetibles) ya validados como tabla por slug."""
    return {
        "priorities": priorities_of(getattr(args, "priority", None) or []),
        "targets": parse_assignments(getattr(args, "target_for", None) or [], flag="--target-for"),
        "allowed": tuple(getattr(args, "allow_slugs", None) or ()),
    }


def make_task_from_args(args: argparse.Namespace, tasks: _TaskList) -> list[Task]:
    created: list[Task] = []
    if args.json:
        raw = json.loads(args.json)
        for item in raw if isinstance(raw, list) else [raw]:
            created.append(Task.from_dict(item))
    elif args.planner:
        ccaa = args.planner
        options = make_task_options(args)
        created.append(
            Task(
                id=f"F0-{ccaa}:planner", kind="agent", role="planner", ccaa=ccaa, phase="F0",
                priority=0,
                files_owned=[backlog_fragments.fragment_rel(getattr(args, "root", ROOT), ccaa)],
                target_branch=args.target or target_for(ccaa, "F0", args.base, options["targets"]),
                state="READY",
                # Fuera de `wave-2c/<ccaa>/…`: `wave-2c/<ccaa>` es la rama de territorio y git no
                # admite una rama que cuelgue de otra.
                branch=f"wave-2c/F0-{ccaa}/planner",
            )
        )
    elif args.ticket:
        found = find_ticket(args.root, args.ticket)
        ticket, backlog = found
        ccaa = str(backlog.get("ccaa") or rq.backlog_slug(backlog))
        phase = args.phase or "P4"
        options = make_task_options(args)
        for role in args.roles:
            owned = orchestrate_wave2.allowed_files(ticket, backlog, role)
            created.append(
                Task(
                    id=f"{args.ticket}:{role}", kind="agent", role=role, ticket=args.ticket,
                    ccaa=ccaa, phase=phase,
                    priority=PHASE_PRIORITY.get(phase, FALLBACK_PRIORITY),
                    files_owned=owned,
                    target_branch=args.target or target_for(ccaa, phase, args.base, options["targets"]),
                    state="READY", branch=f"wave-2c/{args.ticket}/{role}",
                    depends_on=list(args.depends_on or []),
                )
            )
    else:
        raise ValueError("indica `--planner <ccaa>`, `--ticket <id>` o `--json '<tarea>'`")
    for task in created:
        if args.priority is not None:
            task.priority = args.priority
        if task.state == "BLOCKED" and not task.depends_on:
            task.state = "READY"
        problems = task_problems(task, getattr(args, "allow_slugs", None) or ())
        if problems:
            raise ValueError(f"{task.id}: " + "; ".join(problems))
    return created


def seed_slug(
    root: Path, slug: str, tasks: Sequence[Task], base: str, options: dict
) -> tuple[list[Task], list[str], list[str]]:
    """(tareas nuevas, tickets ya cerrados fuera, tickets no lanzables fuera).

    Es la expansión de un Planner aprobado (`expand_planner`) sin Planner de por medio: los tickets
    que `docs/COVERAGE.md` ya da por `contrastado`/`auditado`/`validado_aeat` no se siembran, los que declaran
    `launch: false` o el contrato bloqueado tampoco (ADR 038 §17.10), las dependencias del fragmento
    se respetan (`depends_on` → `BLOCKED` hasta que se fusione la dependencia) y lo que ya está en
    el fichero de tareas no se duplica.
    """
    rel = backlog_fragments.fragment_rel(root, slug)
    path = root / rel
    if not path.is_file():
        raise ValueError(f"no hay fragmento {rel} en {root}")
    data = json.loads(path.read_text(encoding="utf-8"))
    ids = {
        str(ticket.get("id"))
        for ticket in data.get("tickets") or []
        if isinstance(ticket, dict) and ticket.get("id")
    }
    skipped = sorted(ids & covered_tickets(root))
    gated: list[str] = []
    planner = Task(id=f"seed-{slug}", role="planner", ccaa=slug, phase="F0")
    created = expand_planner(
        root, planner, tasks, base,
        priorities=options["priorities"], targets=options["targets"],
        skip_tickets=skipped, allowed=options["allowed"], skipped_out=gated,
    )
    return created, skipped, sorted(gated)


def cmd_tasks(args: argparse.Namespace) -> int:
    action = getattr(args, "tasks_cmd", None)
    store = TaskStore(tasks_path(args))
    if action == "add":
        try:
            with store.edit() as tasks:
                created = make_task_from_args(args, tasks)
                for task in created:
                    tasks.add(task)
        except (ValueError, json.JSONDecodeError) as error:
            print(f"ERROR: {error}", file=sys.stderr)
            return 2
        print("añadidas: " + ", ".join(task.id for task in created))
        return 0
    if action == "seed":
        try:
            options = make_task_options(args)
        except ValueError as error:
            print(f"ERROR: {error}", file=sys.stderr)
            return 2
        seeded: dict[str, tuple[int, list[str], list[str]]] = {}
        errors: list[str] = []
        # Una sola edición del fichero vivo: o entran todos los slugs o no entra ninguno, y el
        # scheduler que está corriendo no ve un estado a medias.
        with store.edit() as tasks:
            for slug in args.slugs:
                try:
                    created, skipped, gated = seed_slug(
                        args.root, slug, tasks, args.base, options
                    )
                except (ValueError, OSError, json.JSONDecodeError) as error:
                    errors.append(f"{slug}: {error}")
                    continue
                for task in created:
                    tasks.add(task)
                seeded[slug] = (len(created), skipped, gated)
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        if errors:
            return 2
        for slug, (count, skipped, gated) in seeded.items():
            print(
                f"{slug}: {count} tarea(s) nuevas"
                + (f"; ya cerradas en docs/COVERAGE.md: {', '.join(skipped)}" if skipped else "")
                + (
                    f"; no lanzables (`launch: false` o contrato bloqueado): {', '.join(gated)}"
                    if gated
                    else ""
                )
            )
        total = sum(count for count, _skipped, _gated in seeded.values())
        print(
            f"tasks seed: {total} tarea(s) en {tasks_path(args)}"
            if total
            else f"tasks seed: nada que sembrar, {tasks_path(args)} ya estaba al día"
        )
        return 0
    if action in ("approve", "retry"):
        with store.edit() as tasks:
            task = tasks.get(args.task_id)
            if task is None:
                print(f"ERROR: no hay tarea '{args.task_id}'", file=sys.stderr)
                return 2
            if action == "approve":
                if task.role != "planner" or task.state != "REVIEW_OPUS":
                    print(f"ERROR: {task.id} no es un Planner en REVIEW_OPUS ({task.state})", file=sys.stderr)
                    return 2
                task.approved = True
                task.state = "VERIFYING"
                task.note("aprobada por Opus: al merge_worker")
            else:
                problems = task_problems(task)
                if problems:
                    print(f"ERROR: {task.id}: " + "; ".join(problems), file=sys.stderr)
                    return 2
                task.state = "READY" if task.kind == "agent" else "VERIFYING"
                task.attempts = 0
                task.rate_limit_hits = 0
                task.not_before = 0.0
                task.last_error = ""
                task.pid = 0
                task.thread_id = ""
                # Un reintento a mano es un arranque nuevo: no arrastra el motivo de la escalada ni
                # el tope de recuperaciones (el sha ya recuperado sigue sin aceptarse dos veces).
                task.escalation = ""
                task.recovery_blocked = ""
                task.recoveries = 0
                task.pair_blocker = ""
                task.pair_reason = ""
                task.pair_settled = ""
                task.pair_recoveries = 0
                task.note("reintento pedido a mano")
        print(f"{args.task_id}: {'aprobada' if action == 'approve' else 'en READY'}")
        return 0
    if action == "feeder":
        tasks = store.load()
        applied: list[str] = []
        # La vivacidad sale de `t3` salvo que se esté simulando (`--threads idle|live`): el plan se
        # calcula con el mismo código que el scheduler, no con una copia de su lógica.
        runner: object = (
            T3PoolRunner(
                args.root, provider=args.provider, model=args.model, effort_option=args.effort_option
            )
            if args.threads == "check"
            else FixedStatuses(state="done" if args.threads == "idle" else "running")
        )
        scheduler = Scheduler(
            args.root, store, make_pool(args), runner=runner, max_workers=args.max_workers,
            status_path=status_path_of(args), log=lambda _m: None,
            max_pair_recoveries=args.task_max_pair_recoveries,
        )
        limbos = scheduler.pair_triage(tasks)
        statuses = (
            scheduler.fetch_statuses(
                {limbo.blocker_id: limbo.thread_id for limbo in limbos if limbo.thread_id}
            )
            if args.threads == "check"
            else {}
        )
        if args.apply:
            # Bajo el mismo cerrojo que el scheduler: nadie escribe sobre una lectura vieja.
            with store.edit() as current:
                applied = scheduler.apply_pair_limbos(
                    current, limbos, statuses, limit=args.limit
                )
            tasks = store.load()
        summary: dict[str, int] = {}
        for limbo in limbos:
            summary[limbo.reason or "sin_motivo"] = summary.get(limbo.reason or "sin_motivo", 0) + 1
        if args.json:
            print(json.dumps({
                "root": str(args.root),
                "tasks_file": str(tasks_path(args)),
                "applied": args.apply,
                "threads": args.threads,
                "limbos": [limbo.to_dict() for limbo in limbos],
                "summary": summary,
                "done": applied,
            }, ensure_ascii=False, indent=1))
            return 0
        verb = "aplicado" if args.apply else "simulación (sin tocar nada)"
        print(f"feeder: {len(limbos)} pareja(s) en el limbo, {verb}")
        for limbo in limbos:
            print(
                f"  {limbo.ticket:14} {limbo.action:8} {limbo.reason or '—':10} "
                f"{limbo.waiting_id} ← {limbo.blocker_id}"
                + (f" [{limbo.target}]" if limbo.target else "")
            )
            if limbo.detail:
                print(f"      {one_line(limbo.detail, 200)}")
        if summary:
            print("resumen: " + ", ".join(f"{key}={value}" for key, value in sorted(summary.items())))
        if args.apply:
            print("aplicado: " + (", ".join(applied) if applied else "nada"))
        else:
            print("para aplicarlo: `tasks feeder --apply` (o `tasks run --watch`, que lo hace solo)")
        return 0
    if action == "import-legacy":
        overrides: dict[tuple[str, str], str] = {}
        for item in args.branch or []:
            match = re.fullmatch(r"([^:=]+):(coder|oracle)=(.+)", item)
            if not match:
                print(f"ERROR: --branch '{item}' no es TICKET:ROL=RAMA", file=sys.stderr)
                return 2
            overrides[(match.group(1), match.group(2))] = match.group(3)
        try:
            with store.edit() as tasks:
                imported = import_legacy(args.root, Path(args.state_file), tasks, overrides=overrides, base=args.base)
        except ValueError as error:
            print(f"ERROR: {error}", file=sys.stderr)
            return 2
        print("importadas: " + (", ".join(imported) or "ninguna (nada atascado)"))
        return 0
    if action == "pool":
        if getattr(args, "pool_cmd", None) != "init":
            print("ERROR: uso: tasks pool init", file=sys.stderr)
            return 2
        pool = make_pool(args)
        done, problems = pool.init()
        for problem in problems:
            print(f"ERROR: {problem}", file=sys.stderr)
        print(f"pool en {pool.pool_dir}: {len(pool.names())}/{pool.size} listos" + (f"; nuevos/registrados: {', '.join(done)}" if done else ""))
        return 1 if problems else 0
    if action == "status":
        path = status_path_of(args)
        tasks = store.load()
        scheduler = Scheduler(
            args.root, store, make_pool(args), runner=None, max_workers=args.max_workers,
            status_path=path, log=lambda _m: None,
        )
        payload = scheduler.status_payload(tasks)
        if path.is_file():
            payload["status_file_updated_at"] = json.loads(path.read_text(encoding="utf-8")).get("updated_at")
        print(json.dumps(payload, ensure_ascii=False, indent=1))
        return 0
    if action == "run":
        if not args.confirm:
            print("ERROR: `tasks run` requiere `--confirm`: lanza agentes reales.", file=sys.stderr)
            return 2
        runner: object
        if args.runner == "t3":
            runner = T3PoolRunner(args.root, provider=args.provider, model=args.model, effort_option=args.effort_option)
        else:
            runner = MockPoolRunner()
        pool = make_pool(args)
        nix = rq.NixEnvironment(args.root, enabled=args.cache_nix_env)
        holder: dict[str, dict | None] = {"env": None}
        merger = GitMerger(
            args.root, pool, base=args.base, env=lambda: holder["env"],
            auto_push=getattr(args, "auto_push", False),
        )
        options = make_task_options(args)
        scheduler = Scheduler(
            args.root, store, pool, runner=runner, merger=merger, max_workers=args.max_workers,
            base=args.base, stagger=args.stagger, task_timeout=args.task_timeout,
            idle_timeout=args.idle_timeout, max_retries=args.task_max_retries,
            max_late_recoveries=args.task_max_late_recoveries,
            max_pair_recoveries=args.task_max_pair_recoveries,
            launch_enabled=args.launch_enabled,
            thinking_policy=args.thinking_policy, pool_mode=args.pool_mode,
            status_path=status_path_of(args), escalation_dir=args.root / ESCALATION_DIR,
            priorities=options["priorities"], targets=options["targets"],
            allow_slugs=options["allowed"],
            min_free_pct=args.min_free_disk_pct, min_free_gb=args.min_free_disk_gb,
            min_free_mem_pct=args.min_free_mem_pct, min_free_mem_gb=args.min_free_mem_gb,
        )
        try:
            with scheduler_lock(args.root):
                if nix.prepare():
                    holder["env"] = nix.environ()
                print(nix.describe())
                if args.pool_mode == "project" and not pool.names():
                    print("ERROR: el pool está vacío: ejecuta antes `tasks pool init`", file=sys.stderr)
                    return 2
                snapshot = scheduler.run_loop(watch=args.watch)
        except RuntimeError as error:
            print(f"ERROR: {error}", file=sys.stderr)
            return 2
        escalated = [task.id for task in snapshot if task.state == "ESCALATED"]
        print(json.dumps(scheduler.status_payload(snapshot), ensure_ascii=False))
        return 1 if escalated else 0
    print(
        "ERROR: falta la acción: tasks run|status|feeder|add|seed|approve|retry|import-legacy|pool init",
        file=sys.stderr,
    )
    return 2


def add_tasks_parser(sub: argparse._SubParsersAction) -> None:
    """Subcomando `tasks` de `run_wave2_queue.py` (no altera el modo por tickets)."""
    p_tasks = sub.add_parser("tasks", help="scheduler de tareas de la Oleada 2C (slots por agente)")
    p_tasks.add_argument(
        "--tasks-file", default=str(TASKS_FILE), help=f"fichero de tareas (por defecto {TASKS_FILE})"
    )
    p_tasks.set_defaults(func=cmd_tasks)
    actions = p_tasks.add_subparsers(dest="tasks_cmd")

    def common(parser: argparse.ArgumentParser) -> None:
        parser.add_argument("--tasks-file", default=argparse.SUPPRESS, help=argparse.SUPPRESS)
        parser.add_argument("--status-file", default=argparse.SUPPRESS, help=argparse.SUPPRESS)
        parser.add_argument("--max-workers", type=int, default=argparse.SUPPRESS,
                            help="agentes concurrentes exactos (9 → 9 agentes)")
        parser.add_argument("--pool-dir", default=None, help="directorio del pool (por defecto <repo>/../quod-pool)")
        parser.add_argument("--pool-size", type=int, default=POOL_SIZE, help=f"worktrees del pool (por defecto {POOL_SIZE})")
        parser.add_argument("--pool-prefix", default=POOL_PREFIX,
                            help=f"prefijo de los worktrees del pool ({POOL_PREFIX}; `{POOL_PREFIX_2C}` es el de la 2C)")
        parser.add_argument("--pool-mode", choices=POOL_MODES, default="project",
                            help="`project` (worktrees del pool como proyectos de T3) o el fallback `t3-worktree`")
        parser.add_argument("--t3", nargs="+", default=["t3"], help=argparse.SUPPRESS)
        parser.add_argument("--priority", action="append", default=[], metavar="SLUG=N",
                            help="prioridad de las tareas F1 de un fragmento (repetible; por defecto "
                                 f"{DEFAULT_F1_PRIORITY})")
        parser.add_argument("--target-for", action="append", default=[], metavar="SLUG=RAMA",
                            help="rama de integración de un fragmento (repetible; por defecto la base)")
        parser.add_argument("--allow-slugs", nargs="*", default=[],
                            help="slugs de otro territorio que esta máquina sí lanza (por defecto ninguno)")

    p_tasks.add_argument("--status-file", default=str(STATUS_FILE),
                         help=f"fichero de estado (por defecto {STATUS_FILE})")

    p_run = actions.add_parser("run", help="arranca el scheduler (requiere --confirm)")
    common(p_run)
    p_run.add_argument("--confirm", action="store_true")
    p_run.add_argument("--watch", action="store_true", help="no termina al vaciarse la cola")
    p_run.add_argument(
        "--no-launch", dest="launch_enabled", action="store_false", default=True,
        help="recupera y fusiona entregas sin lanzar agentes (delegación externa)",
    )
    p_run.add_argument(
        "--min-free-disk-pct", type=float, default=DISK_MIN_FREE_PCT,
        help=f"%% de disco libre por debajo del cual no se lanzan F1 nuevos ({DISK_MIN_FREE_PCT:g}; 0 lo desactiva)",
    )
    p_run.add_argument(
        "--min-free-disk-gb", type=float, default=DISK_MIN_FREE_GB,
        help=f"GB libres por debajo de los cuales no se lanzan F1 nuevos ({DISK_MIN_FREE_GB:g}; 0 lo desactiva)",
    )
    p_run.add_argument(
        "--min-free-mem-pct", type=float, default=MEM_MIN_FREE_PCT,
        help=f"%% de RAM disponible por debajo del cual no se lanzan F1 nuevos ({MEM_MIN_FREE_PCT:g}; 0 lo desactiva)",
    )
    p_run.add_argument(
        "--min-free-mem-gb", type=float, default=MEM_MIN_FREE_GB,
        help=f"GB de RAM disponibles por debajo de los cuales no se lanzan F1 nuevos ({MEM_MIN_FREE_GB:g}; 0 lo desactiva)",
    )
    p_run.add_argument("--auto-push", action="store_true", help="`git push origin <target>` tras cada fusión")
    p_run.add_argument("--runner", choices=("t3", "mock"), default="t3")
    p_run.add_argument("--provider", default=rq.T3_PROVIDER)
    p_run.add_argument("--model", default=rq.T3_MODEL)
    p_run.add_argument("--effort-option", default=rq.T3_EFFORT_OPTION)
    p_run.add_argument("--stagger", type=float, default=STAGGER_SEC, help=f"segundos entre lanzamientos ({STAGGER_SEC:g})")
    p_run.add_argument("--task-timeout", type=float, default=TASK_TIMEOUT_SEC, help=f"segundos por tarea ({TASK_TIMEOUT_SEC:g})")
    p_run.add_argument("--idle-timeout", type=float, default=IDLE_TIMEOUT_SEC, help=f"segundos sin actividad ({IDLE_TIMEOUT_SEC:g})")
    p_run.add_argument("--task-max-retries", type=int, default=MAX_RETRIES, help=f"fallos antes de ESCALATED ({MAX_RETRIES})")
    p_run.add_argument(
        "--task-max-late-recoveries", type=int, default=MAX_LATE_RECOVERIES,
        help=f"entregas tardías tras timeout/idle recuperadas por tarea ({MAX_LATE_RECOVERIES})",
    )
    p_run.add_argument(
        "--task-max-pair-recoveries", type=int, default=MAX_PAIR_RECOVERIES,
        help=f"relanzamientos del hermano transitorio de una pareja ({MAX_PAIR_RECOVERIES})",
    )

    p_status = actions.add_parser("status", help="resumen compacto (el mismo de wave2c_status.json)")
    common(p_status)

    p_add = actions.add_parser("add", help="añade tareas en caliente")
    p_add.add_argument("--tasks-file", default=argparse.SUPPRESS, help=argparse.SUPPRESS)
    p_add.add_argument("--planner", default="", help="tarea F0 del Planner de una comunidad")
    p_add.add_argument("--ticket", default="", help="tareas de un ticket del backlog (P4 por defecto)")
    p_add.add_argument("--roles", nargs="+", default=["coder", "oracle"], choices=("coder", "oracle", "auditor"))
    p_add.add_argument("--phase", choices=PHASES, default=None)
    p_add.add_argument("--priority", type=int, default=None)
    p_add.add_argument("--target", default="", help="target_branch (por defecto según fase y comunidad)")
    p_add.add_argument("--depends-on", nargs="*", default=[])
    p_add.add_argument("--json", default="", help="tarea(s) completas en JSON")

    p_seed = actions.add_parser("seed", help="siembra en caliente las tareas F1 de un fragmento")
    common(p_seed)
    p_seed.add_argument("slugs", nargs="+", help="slugs de los fragmentos (sociedades, isd_donaciones, …)")

    for name, text in (("approve", "aprueba un Planner en REVIEW_OPUS"), ("retry", "devuelve una tarea a READY")):
        parser = actions.add_parser(name, help=text)
        parser.add_argument("--tasks-file", default=argparse.SUPPRESS, help=argparse.SUPPRESS)
        parser.add_argument("task_id")

    p_feeder = actions.add_parser(
        "feeder", help="parejas con un rol VERIFYING y el hermano escalado: plan y cierre"
    )
    common(p_feeder)
    p_feeder.add_argument(
        "--apply", action="store_true",
        help="aplica el plan (por defecto solo simula: no escribe nada)",
    )
    p_feeder.add_argument(
        "--threads", choices=("check", "idle", "live"), default="check",
        help="cómo se lee la vivacidad del hilo del hermano: `check` (t3 real), `idle` o `live`",
    )
    p_feeder.add_argument("--json", action="store_true", help="plan en JSON")
    p_feeder.add_argument("--limit", type=int, default=None, help="tope de acciones por ejecución")
    p_feeder.add_argument(
        "--task-max-pair-recoveries", type=int, default=MAX_PAIR_RECOVERIES,
        help=f"relanzamientos del hermano transitorio ({MAX_PAIR_RECOVERIES})",
    )
    p_feeder.add_argument("--provider", default=rq.T3_PROVIDER, help=argparse.SUPPRESS)
    p_feeder.add_argument("--model", default=rq.T3_MODEL, help=argparse.SUPPRESS)
    p_feeder.add_argument("--effort-option", default=rq.T3_EFFORT_OPTION, help=argparse.SUPPRESS)

    p_import = actions.add_parser("import-legacy", help="rescata tickets atascados de una cola antigua")
    p_import.add_argument("--tasks-file", default=argparse.SUPPRESS, help=argparse.SUPPRESS)
    p_import.add_argument("state_file")
    p_import.add_argument("--branch", action="append", default=[], metavar="TICKET:ROL=RAMA",
                          help="rama buena de un rol (p. ej. W2-CV-10:oracle=wave2/W2-CV-10/oracle-r2-r2)")

    p_pool = actions.add_parser("pool", help="pool de worktrees")
    pool_actions = p_pool.add_subparsers(dest="pool_cmd")
    p_init = pool_actions.add_parser("init", help="crea y registra los worktrees del pool (idempotente)")
    common(p_init)
