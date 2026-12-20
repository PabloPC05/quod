"""Tests de `scripts/wave2c_scheduler.py` (scheduler de tareas de la Oleada 2C).

Herméticos: no se lanza ningún agente ni se llama al `t3` real. El runner es `MockPoolRunner`, el
reloj es falso (el `sleep` lo avanza) y `git` se simula salvo en los tests del pool y del
`GitMerger`, que crean un repo de verdad en un directorio temporal (con un `t3` falso).
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from dataclasses import replace
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_wave2_queue as rq  # noqa: E402
import wave2c_scheduler as ws  # noqa: E402
import wire_wave2 as ww  # noqa: E402
from test_run_wave2_queue import (  # noqa: E402
    build_repo,
    fragment_payload,
    state_fragment_payload,
    state_ticket_payload,
    ticket_payload,
)

CR = rq.CommandResult


class Clock:
    def __init__(self, start: float = 1_000_000.0):
        self.t = start

    def __call__(self) -> float:
        return self.t

    def sleep(self, seconds: float) -> None:
        self.t += seconds


class FakeGit:
    """`git` simulado: ramas que existen, ramas con entrega y worktrees que se «crean»."""

    def __init__(self):
        self.delivered: set[str] = set()
        self.existing: set[str] = set()
        self.heads: dict[str, str] = {}
        self.blobs: dict[str, str] = {}  # `rama:ruta` → contenido que devuelve `git show`
        self.calls: list[list[str]] = []

    def __call__(self, argv, cwd, stdin=None, env=None):
        argv = list(argv)
        self.calls.append(argv)
        if argv[:3] == ["git", "rev-parse", "--verify"]:
            branch = argv[-1]
            ok = branch in self.delivered or branch in self.existing
            sha = self.heads.get(branch, f"{branch}@{'d' if branch in self.delivered else 'e'}")
            return CR(0, sha + "\n") if ok else CR(1)
        if argv[:2] == ["git", "show"]:
            key = argv[2] if len(argv) > 2 else ""
            if key in self.blobs:
                return CR(0, self.blobs[key])
            return CR(1, f"fatal: path '{key}' does not exist in the given revision\n")
        if argv[:3] == ["git", "rev-list", "--count"]:
            branch = argv[3].split("..", 1)[1]
            return CR(0, "2\n" if branch in self.delivered else "0\n")
        if argv[:2] == ["git", "merge-base"]:
            return CR(0 if argv[-1] in self.delivered else 1)
        if argv[:3] == ["git", "worktree", "add"]:
            path = Path(argv[-2])
            path.mkdir(parents=True, exist_ok=True)
            (path / ".git").write_text("gitdir: x\n", encoding="utf-8")
            return CR(0)
        if argv[:2] == ["git", "diff"]:
            return CR(0, "diff --git a/x b/x\n")
        return CR(0, "")


def running(signature: str = "s") -> ws.ThreadStatus:
    return ws.ThreadStatus(state="running", updated_at=signature, item_count=1)


class SchedulerTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.git = FakeGit()
        self.clock = Clock()
        self.logs: list[str] = []
        self.store = ws.TaskStore(self.root / ws.TASKS_FILE)
        self.pool_dir = self.root / "quod-pool"
        self.pool = ws.WorktreePool(
            self.root, self.pool_dir, size=14, run=self.git, t3=("t3-falso",), mode="project"
        )
        self.pool.init()
        # La puerta de lanzamiento se cierra si el ticket no está en ningún fragmento (ADR 038
        # §17.10), así que los tickets que estos tests arrancan se siembran como en el repo real.
        self.seed_tickets(*(f"W2-NA-{index:02d}" for index in range(1, 13)))
        self.seed_tickets(*(f"W2-BI-{index:02d}" for index in range(1, 11)), ccaa="bizkaia")
        self.seed_tickets("W2-LR-15", ccaa="la_rioja")
        self.runner = ws.MockPoolRunner()
        self.runner.default_status = running()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def seed_tickets(self, *ticket_ids: str, ccaa: str = "navarra") -> None:
        """Escribe el fragmento con esos tickets, para que la puerta tenga contrato que leer."""
        path = self.root / "docs" / "wave2_backlog" / f"{ccaa}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(
                fragment_payload(
                    ccaa,
                    [
                        ticket_payload(ticket_id, f"Ticket_{ticket_id.lower().replace('-', '_')}")
                        for ticket_id in ticket_ids
                    ],
                ),
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

    def make(self, **kwargs) -> ws.Scheduler:
        defaults = dict(
            runner=self.runner, merger=None, max_workers=9, stagger=0.0, tick=1.0, poll=0.0,
            run=self.git, prompt=lambda root, task, worktree: f"prompt de {task.id}",
            clock=self.clock, sleep=self.clock.sleep, log=self.logs.append, pid=4242,
            planner_check=lambda task: [],
            # Disco y memoria holgados y fijos: ningún test depende de los recursos de la máquina.
            disk_usage=lambda path: (100 * 1024**3, 40 * 1024**3, 60 * 1024**3),
            memory_usage=lambda: (64 * 1024**3, 24 * 1024**3, 40 * 1024**3),
        )
        defaults.update(kwargs)
        return ws.Scheduler(self.root, self.store, self.pool, **defaults)

    def add(self, *tasks: ws.Task) -> None:
        with self.store.edit() as current:
            for task in tasks:
                current.add(task)

    def task(self, task_id: str) -> ws.Task:
        found = [task for task in self.store.load() if task.id == task_id]
        self.assertTrue(found, task_id)
        return found[0]

    def coder(self, ticket: str, **kwargs) -> ws.Task:
        values = dict(id=f"{ticket}:coder", role="coder", ticket=ticket, ccaa="navarra",
                      phase="F1", priority=1, state="READY", branch=f"wave-2c/{ticket}/coder",
                      target_branch="wave-2c/navarra")
        values.update(kwargs)
        return ws.Task(**values)

    def cycles(self, scheduler: ws.Scheduler, count: int) -> list[ws.Task]:
        snapshot: list[ws.Task] = []
        for _ in range(count):
            snapshot = scheduler.cycle()
            self.clock.sleep(1.0)
        return snapshot


class SlotsTest(SchedulerTestCase):
    def test_no_launch_keeps_ready_tasks_without_starting_agents(self) -> None:
        self.add(self.coder("W2-NA-01"))
        scheduler = self.make(launch_enabled=False)
        snapshot = self.cycles(scheduler, 3)
        self.assertEqual(self.task("W2-NA-01:coder").state, "READY")
        self.assertEqual(self.runner.started, [])
        self.assertFalse(scheduler.status_payload(snapshot)["launch_enabled"])
        self.assertTrue(scheduler.idle(snapshot))

    def test_nueve_slots_son_nueve_agentes(self) -> None:
        self.add(*(self.coder(f"W2-NA-{index:02d}") for index in range(1, 13)))
        scheduler = self.make(max_workers=9)
        snapshot = self.cycles(scheduler, 15)
        running_tasks = [task for task in snapshot if task.state == "RUNNING"]
        self.assertEqual(len(running_tasks), 9)
        self.assertEqual(len(self.runner.started), 9)
        self.assertEqual(sum(1 for task in snapshot if task.state == "READY"), 3)
        # Cada agente tiene su worktree del pool, distinto y sin `--worktree`.
        slots = {task.pool_slot for task in running_tasks}
        self.assertEqual(len(slots), 9)
        self.assertTrue(all(call["worktree_base"] == "" for call in self.runner.started))
        # En cuanto uno termina (con entrega), entra el siguiente: sin barrera de lote.
        finished = running_tasks[0]
        self.git.delivered.add(finished.branch)
        self.runner.script[finished.thread_id] = [ws.ThreadStatus(state="done")]
        snapshot = self.cycles(scheduler, 2)
        self.assertEqual(self.task(finished.id).state, "VERIFYING")
        self.assertEqual(sum(1 for task in snapshot if task.state == "RUNNING"), 9)
        self.assertEqual(len(self.runner.started), 10)

    def test_prioridad_y_relleno_p1_p2(self) -> None:
        tasks = [ws.Task(id="F0-navarra:planner", role="planner", ccaa="navarra", phase="F0",
                         priority=0, state="READY", target_branch="wave-2c/navarra")]
        tasks += [self.coder(f"W2-BI-{index:02d}", ccaa="bizkaia", priority=2,
                             target_branch="wave-2c/bizkaia") for index in range(1, 11)]
        tasks += [self.coder(f"W2-NA-{index:02d}") for index in range(1, 4)]
        tasks += [self.coder("W2-LR-15", ccaa="la_rioja", phase="P4", priority=4, target_branch="main")]
        self.add(*tasks)
        scheduler = self.make(max_workers=9)
        self.cycles(scheduler, 12)
        order = [call["title"].split(" · ")[0] for call in self.runner.started]
        self.assertEqual(order[0], "F0-navarra:planner")
        self.assertEqual(order[1:4], ["W2-NA-01:coder", "W2-NA-02:coder", "W2-NA-03:coder"])
        self.assertEqual(order[4:], [f"W2-BI-{index:02d}:coder" for index in range(1, 6)])
        self.assertNotIn("W2-LR-15:coder", order)

    def test_stagger_entre_lanzamientos(self) -> None:
        self.add(*(self.coder(f"W2-NA-{index:02d}") for index in range(1, 4)))
        scheduler = self.make(stagger=4.0)
        starts: list[float] = []
        for _ in range(12):
            before = len(self.runner.started)
            scheduler.cycle()
            if len(self.runner.started) > before:
                starts.append(self.clock())
            self.clock.sleep(1.0)
        self.assertEqual(len(starts), 3)
        self.assertGreaterEqual(starts[1] - starts[0], 4.0)
        self.assertGreaterEqual(starts[2] - starts[1], 4.0)


class TimeoutTest(SchedulerTestCase):
    def test_timeout_escala_libera_slot_y_pone_cuarentena(self) -> None:
        self.add(self.coder("W2-NA-01"), self.coder("W2-NA-02"))
        scheduler = self.make(max_workers=1, task_timeout=30.0, idle_timeout=1000.0)
        scheduler.cycle()
        first = self.task("W2-NA-01:coder")
        self.assertEqual(first.state, "RUNNING")
        # El hilo sigue «trabajando» (firma cambiante) pero se pasa del tope de 30 s.
        self.runner.script[first.thread_id] = [running(f"t{index}") for index in range(100)]
        self.clock.sleep(31.0)
        scheduler.cycle()
        escalated = self.task("W2-NA-01:coder")
        self.assertEqual(escalated.state, "ESCALATED")
        self.assertIn("timeout", escalated.last_error)
        self.assertIn(first.pool_slot, self.pool.quarantined())
        # El slot se libera al instante: el siguiente arranca en otro worktree.
        second = self.task("W2-NA-02:coder")
        self.assertEqual(second.state, "RUNNING")
        self.assertNotEqual(second.pool_slot, first.pool_slot)
        err = self.root / ws.ESCALATION_DIR / "W2-NA-01__coder.err"
        self.assertTrue(err.is_file())
        self.assertTrue((self.root / ws.ESCALATION_DIR / "W2-NA-01__coder.diff").is_file())
        self.assertIn("timeout", err.read_text(encoding="utf-8"))
        # Cuando el hilo colgado por fin queda ocioso, el worktree vuelve al pool.
        self.runner.script[first.thread_id] = [ws.ThreadStatus(state="done")]
        scheduler.cycle()
        self.assertNotIn(first.pool_slot, self.pool.quarantined())

    def test_idle_sin_actividad_escala(self) -> None:
        self.add(self.coder("W2-NA-01"))
        scheduler = self.make(task_timeout=10_000.0, idle_timeout=60.0)
        scheduler.cycle()
        self.clock.sleep(30.0)
        scheduler.cycle()
        self.assertEqual(self.task("W2-NA-01:coder").state, "RUNNING")
        self.clock.sleep(61.0)
        scheduler.cycle()
        task = self.task("W2-NA-01:coder")
        self.assertEqual(task.state, "ESCALATED")
        self.assertIn("idle", task.last_error)
        self.assertEqual(len(self.pool.quarantined()), 1)

    def test_idle_no_escala_si_hay_un_proceso_en_el_worktree(self) -> None:
        self.add(self.coder("W2-NA-01"))
        jobs = {"now": ["vibe-acp", "clerk"]}
        scheduler = self.make(task_timeout=10_000.0, idle_timeout=60.0, processes=lambda path: jobs["now"])
        scheduler.cycle()
        for _ in range(4):
            self.clock.sleep(40.0)
            scheduler.cycle()
        self.assertEqual(self.task("W2-NA-01:coder").state, "RUNNING")
        jobs["now"] = ["vibe-acp"]
        self.clock.sleep(61.0)
        scheduler.cycle()
        self.assertEqual(self.task("W2-NA-01:coder").state, "ESCALATED")

    def test_pool_repone_si_la_cuarentena_lo_agota(self) -> None:
        for name in self.pool.names():
            self.pool.quarantine(name, "hilo-colgado", "x")
        self.assertEqual(self.pool.acquire(set()), f"{ws.POOL_PREFIX}15")
        self.assertIn(f"{ws.POOL_PREFIX}15", self.pool.names())


class BackoffTest(SchedulerTestCase):
    def test_429_backoff_por_tarea_sin_pausa_global(self) -> None:
        hits: list[str] = []

        def hook(title: str):
            if title.startswith("W2-NA-01") and not hits:
                hits.append(title)
                return rq.AgentRun(ok=False, exit_code=1, output="HTTP 429 Too Many Requests")
            return None

        self.runner.start_hook = hook
        self.add(self.coder("W2-NA-01"), self.coder("W2-NA-02"))
        scheduler = self.make(backoff_base=30.0)
        scheduler.cycle()
        scheduler.cycle()
        limited, other = self.task("W2-NA-01:coder"), self.task("W2-NA-02:coder")
        self.assertEqual(limited.state, "READY")
        self.assertEqual((limited.rate_limit_hits, limited.attempts), (1, 0))
        self.assertGreater(limited.not_before, self.clock())
        self.assertEqual(other.state, "RUNNING", "un 429 de una tarea no pausa a las demás")
        self.clock.sleep(31.0)
        scheduler.cycle()
        self.assertEqual(self.task("W2-NA-01:coder").state, "RUNNING")

    def test_reintento_que_no_mueve_la_rama_no_es_entrega(self) -> None:
        branch = "wave-2c/W2-NA-01/coder"
        self.git.delivered.add(branch)  # ya tenía commits del intento anterior
        coder = self.coder("W2-NA-01", attempts=1, feedback="corrige x")
        coder.rejected_head = f"{branch}@d"  # lo que el merge_worker rechazó (cruce en rojo)
        self.add(coder)
        scheduler = self.make()
        scheduler.cycle()
        task = self.task("W2-NA-01:coder")
        self.assertEqual(task.launch_head, f"{branch}@d")
        self.assertIn("corrige x", self.runner.started[0]["prompt"] + task.feedback)
        self.runner.script[task.thread_id] = [ws.ThreadStatus(state="done")]
        scheduler.cycle()
        task = self.task("W2-NA-01:coder")
        # Cuenta como fallo (intento 2) y, como hay slot, se relanza en el mismo ciclo.
        self.assertEqual((task.state, task.attempts, len(self.runner.started)), ("RUNNING", 2, 2))
        # Si el agente sí commitea, la rama se mueve y es entrega.
        thread = self.task("W2-NA-01:coder").thread_id
        self.git.heads[branch] = "nuevo-sha"
        self.runner.script[thread] = [ws.ThreadStatus(state="done")]
        scheduler.cycle()
        self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING")

    def test_reintento_tras_timeout_con_entrega_previa_es_entrega(self) -> None:
        # El intento anterior commiteó y luego agotó el tiempo: esa entrega nunca pasó por el
        # merge_worker, así que el reintento que solo la verifica (sin commits nuevos) entrega.
        branch = "wave-2c/W2-NA-01/coder"
        self.git.delivered.add(branch)
        self.add(self.coder("W2-NA-01", attempts=1))
        scheduler = self.make()
        scheduler.cycle()
        task = self.task("W2-NA-01:coder")
        self.assertEqual(task.launch_head, "")
        self.runner.script[task.thread_id] = [ws.ThreadStatus(state="done")]
        scheduler.cycle()
        self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING")

    def test_hilo_fallido_por_rate_limit_hace_backoff(self) -> None:
        self.add(self.coder("W2-NA-01"))
        scheduler = self.make()
        scheduler.cycle()
        thread = self.task("W2-NA-01:coder").thread_id
        self.runner.script[thread] = [ws.ThreadStatus(state="failed", error="rate limit exceeded")]
        scheduler.cycle()
        task = self.task("W2-NA-01:coder")
        self.assertEqual((task.state, task.rate_limit_hits, task.attempts), ("READY", 1, 0))


class FakeMerger:
    """Merger de mentira: devuelve resultados guionizados y mide la concurrencia."""

    def __init__(self, results=None, delay: float = 0.0):
        self.results = list(results or [])
        self.delay = delay
        self.active = 0
        self.max_active = 0
        self.units: list[str] = []
        self._lock = threading.Lock()

    def merge(self, unit, slot):
        with self._lock:
            self.active += 1
            self.max_active = max(self.max_active, self.active)
            self.units.append(unit.key)
        time.sleep(self.delay)
        with self._lock:
            self.active -= 1
        return self.results.pop(0) if self.results else ws.MergeResult("merged", merged_sha="f" * 40)


class MergeTest(SchedulerTestCase):
    def verifying_pair(self, ticket: str) -> None:
        self.git.delivered |= {f"wave-2c/{ticket}/coder", f"wave-2c/{ticket}/oracle"}
        self.add(
            self.coder(ticket, state="VERIFYING"),
            self.coder(ticket, id=f"{ticket}:oracle", role="oracle", state="VERIFYING",
                       branch=f"wave-2c/{ticket}/oracle"),
        )

    def test_unidad_de_ticket_y_followups_f2_f3(self) -> None:
        self.verifying_pair("W2-NA-01")
        merger = FakeMerger()
        scheduler = self.make(merger=merger)
        self.assertTrue(scheduler.merge_step())
        self.assertEqual(merger.units, ["W2-NA-01@wave-2c/navarra"])
        self.assertEqual(self.task("W2-NA-01:coder").state, "MERGED")
        self.assertEqual(self.task("W2-NA-01:oracle").state, "MERGED")
        auditor, fuzz = self.task("W2-NA-01:auditor"), self.task("W2-NA-01:fuzz")
        self.assertEqual((auditor.phase, auditor.priority, auditor.state), ("F2", 1, "READY"))
        self.assertEqual((fuzz.kind, fuzz.phase, fuzz.priority), ("mechanical", "F3", 1))
        self.assertEqual(auditor.files_owned, ["docs/ticket_reports/W2-NA-01__auditor.json"])
        scheduler.cycle()
        self.assertEqual(self.task("W2-NA-01:fuzz").state, "VERIFYING")

    def test_coder_solo_no_forma_unidad_sin_el_oracle(self) -> None:
        self.git.delivered.add("wave-2c/W2-NA-01/coder")
        self.add(self.coder("W2-NA-01", state="VERIFYING"),
                 self.coder("W2-NA-01", id="W2-NA-01:oracle", role="oracle", state="RUNNING", pid=4242))
        self.assertEqual(ws.mergeable_units(self.store.load()), [])

    def test_rebase_fallido_vuelve_p0_rebase_only(self) -> None:
        self.verifying_pair("W2-NA-01")
        merger = FakeMerger([ws.MergeResult("rebase_failed", "conflicto en x", failed=["W2-NA-01:coder"])])
        scheduler = self.make(merger=merger)
        scheduler.merge_step()
        coder, oracle = self.task("W2-NA-01:coder"), self.task("W2-NA-01:oracle")
        self.assertEqual((coder.state, coder.priority, coder.rebase_only), ("READY", 0, True))
        self.assertEqual(oracle.state, "VERIFYING")
        self.add(self.coder("W2-NA-09"))
        scheduler.cycle()
        self.assertTrue(self.runner.started[0]["title"].startswith("W2-NA-01:coder"))
        self.assertIn("(rebase)", self.runner.started[0]["title"])

    def test_cruce_en_rojo_reintenta_y_luego_escala(self) -> None:
        self.verifying_pair("W2-NA-01")
        failure = ws.MergeResult("verify_failed", "rojo", feedback={"W2-NA-01:oracle": "recalcula"})
        merger = FakeMerger([failure])
        scheduler = self.make(merger=merger, max_retries=1)
        scheduler.merge_step()
        oracle = self.task("W2-NA-01:oracle")
        self.assertEqual((oracle.state, oracle.attempts, oracle.feedback), ("READY", 1, "recalcula"))
        self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING")
        with self.store.edit() as tasks:
            tasks.get("W2-NA-01:oracle").state = "VERIFYING"
        merger.results = [failure]
        scheduler.merge_step()
        oracle = self.task("W2-NA-01:oracle")
        self.assertEqual(oracle.state, "ESCALATED")
        self.assertTrue((self.root / ws.ESCALATION_DIR / "W2-NA-01__oracle.err").is_file())

    def test_merge_aplazado_espera_sin_martillear(self) -> None:
        self.verifying_pair("W2-NA-01")
        merger = FakeMerger([ws.MergeResult("retry", "main está sucia")])
        scheduler = self.make(merger=merger)
        self.assertTrue(scheduler.merge_step())
        self.assertFalse(scheduler.merge_step(), "en el minuto de espera no se reintenta")
        self.assertEqual(self.task("W2-NA-01:coder").attempts, 0)
        self.clock.sleep(ws.MERGE_RETRY_SEC + 1)
        self.assertTrue(scheduler.merge_step())
        self.assertEqual(self.task("W2-NA-01:coder").state, "MERGED")

    def test_fallo_de_infra_del_cruce_reintenta_sin_gastar_intento_y_escala_al_tercero(self) -> None:
        self.verifying_pair("W2-NA-01")
        merger = FakeMerger(
            [ws.MergeResult("retry", "cruce ciego sin informe", infra=True)] * ws.MAX_INFRA_RETRIES
        )
        scheduler = self.make(merger=merger)
        for _ in range(ws.MAX_INFRA_RETRIES - 1):
            self.assertTrue(scheduler.merge_step())
            self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING")
            self.assertEqual(self.task("W2-NA-01:coder").attempts, 0)
            self.clock.sleep(ws.MERGE_RETRY_SEC + 1)
        self.assertTrue(scheduler.merge_step())
        for role in ("coder", "oracle"):
            task = self.task(f"W2-NA-01:{role}")
            self.assertEqual(task.state, "ESCALATED")
            self.assertEqual(task.escalation, "merge")
            self.assertEqual(task.attempts, 0)

    def test_merge_secuencial_nunca_dos_a_la_vez(self) -> None:
        for index in range(1, 5):
            self.verifying_pair(f"W2-NA-{index:02d}")
        merger = FakeMerger(delay=0.05)
        scheduler = self.make(merger=merger, max_workers=1)
        rival = threading.Thread(target=lambda: [scheduler.merge_step() for _ in range(4)])
        rival.start()
        snapshot = scheduler.run_loop(watch=False, max_cycles=200)
        rival.join()
        self.assertEqual(merger.max_active, 1)
        self.assertEqual(scheduler.merge_max_concurrency, 1)
        tickets = [unit for unit in merger.units if "@" in unit]
        self.assertEqual(sorted(tickets), [f"W2-NA-{index:02d}@wave-2c/navarra" for index in range(1, 5)])
        self.assertEqual(len(tickets), 4, "cada unidad se fusiona una sola vez")
        # Los fuzz (F3) que crea cada fusión de F1 pasan por el mismo worker, de uno en uno.
        self.assertEqual(sorted(unit for unit in merger.units if "@" not in unit),
                         [f"W2-NA-{index:02d}:fuzz" for index in range(1, 5)])
        merged = [task.id for task in snapshot if task.state == "MERGED" and task.role in ("coder", "oracle")]
        self.assertEqual(len(merged), 8)


class OrphanTest(SchedulerTestCase):
    def test_recupera_huerfanos(self) -> None:
        self.git.delivered |= {"b/entregada", "b/verificando"}
        self.add(
            self.coder("W2-NA-01", state="RUNNING", pid=999_999, thread_id="h1", branch="b/entregada"),
            self.coder("W2-NA-02", state="RUNNING", pid=999_999, thread_id="h2", branch="b/vacia"),
            self.coder("W2-NA-03", state="RUNNING", pid=999_999, thread_id="h3", branch="b/viva"),
            self.coder("W2-NA-04", state="MERGING", pid=999_999, branch="b/verificando"),
            self.coder("W2-NA-05", state="VERIFYING", branch="b/sin-entrega"),
            self.coder("W2-NA-06", state="VERIFYING", branch="b/verificando"),
        )
        self.runner.script["h1"] = [ws.ThreadStatus(state="done")]
        self.runner.script["h2"] = [ws.ThreadStatus(state="done")]
        self.runner.script["h3"] = [running()]
        scheduler = self.make(max_workers=1)
        with self.store.edit() as tasks:
            recovered = scheduler.recover_orphans(tasks)
        states = {task.id.split(":")[0]: task.state for task in self.store.load()}
        self.assertEqual(states["W2-NA-01"], "VERIFYING")
        self.assertEqual(states["W2-NA-02"], "READY")
        self.assertEqual(states["W2-NA-03"], "RUNNING")
        self.assertEqual(self.task("W2-NA-03:coder").pid, 4242, "hilo vivo: adoptado")
        self.assertEqual(states["W2-NA-04"], "VERIFYING")
        self.assertEqual(states["W2-NA-05"], "READY")
        self.assertEqual(states["W2-NA-06"], "VERIFYING")
        self.assertNotIn("W2-NA-03:coder", recovered)


class LateDeliveryTest(SchedulerTestCase):
    """Entregas que aparecen después del `timeout`/`idle`: se recuperan sin relanzar el agente.

    Reproduce el estado real de la máquina: la tarea escalada conserva el sha de su rama con los
    commits que el hilo dejó al seguir trabajando tras el tope.
    """

    BRANCH = "wave-2c/W2-NA-01/coder"

    def escalated(self, **kwargs) -> ws.Task:
        values = dict(
            id="W2-NA-01:coder", role="coder", ticket="W2-NA-01", ccaa="navarra", phase="F1",
            priority=1, state="ESCALATED", branch=self.BRANCH, target_branch="wave-2c/navarra",
            thread_id="h1", attempts=1,
            last_error="timeout: 30s sin terminar (hilo h1; worktree wt-st-07 en cuarentena)",
        )
        values.update(kwargs)
        return ws.Task(**values)

    def late(self, task: ws.Task, sha: str = "late-sha") -> None:
        """La rama recibe la entrega y el hilo ya terminó."""
        self.git.delivered.add(task.branch)
        self.git.heads[task.branch] = sha
        if task.thread_id:
            self.runner.script[task.thread_id] = [ws.ThreadStatus(state="done")]

    def test_no_launch_still_recovers_a_late_delivery(self) -> None:
        self.add(self.escalated(), self.coder("W2-NA-02"))
        self.late(self.task("W2-NA-01:coder"))
        scheduler = self.make(launch_enabled=False)
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING")
        self.assertEqual(self.task("W2-NA-02:coder").state, "READY")
        self.assertEqual(self.runner.started, [])

    def test_timeout_con_entrega_tardia_pasa_a_verifying_sin_relanzar(self) -> None:
        self.add(self.coder("W2-NA-01"))
        scheduler = self.make(max_workers=1, task_timeout=30.0, idle_timeout=10_000.0)
        scheduler.cycle()
        task = self.task("W2-NA-01:coder")
        thread = task.thread_id
        slot = task.pool_slot
        self.runner.script[thread] = [running(f"t{index}") for index in range(100)]
        self.clock.sleep(31.0)
        scheduler.cycle()
        task = self.task(task.id)
        self.assertEqual((task.state, task.escalation), ("ESCALATED", "timeout"))
        self.git.delivered.add(self.BRANCH)
        self.git.heads[self.BRANCH] = "late-sha"
        # El hilo sigue vivo: la rama puede moverse, así que la entrega todavía no se acepta y el
        # worktree en cuarentena no vuelve al pool.
        scheduler.cycle(recover=True)
        self.assertEqual(self.task(task.id).state, "ESCALATED")
        self.assertIn(slot, self.pool.quarantined())
        # Cuando el hilo queda ocioso, la entrega entra al merge_worker sin abrir otro hilo.
        self.runner.script[thread] = [ws.ThreadStatus(state="done")]
        scheduler.cycle(recover=True)
        task = self.task(task.id)
        self.assertEqual(
            (task.state, task.recoveries, task.recovered_head), ("VERIFYING", 1, "late-sha")
        )
        self.assertEqual(task.last_error, "")
        self.assertEqual(len(self.runner.started), 1, "no se relanza el agente")
        self.assertNotIn(slot, self.pool.quarantined())

    def test_al_arrancar_recupera_lo_que_quedo_escalado(self) -> None:
        # El servicio se reinicia con la cola escalada: el primer ciclo ya recupera las entregas.
        self.add(self.escalated())
        self.late(self.task("W2-NA-01:coder"))
        scheduler = self.make()
        snapshot = scheduler.run_loop(max_cycles=2, threaded_merge=False)
        task = [item for item in snapshot if item.id == "W2-NA-01:coder"][0]
        self.assertEqual((task.state, task.recoveries), ("VERIFYING", 1))
        self.assertEqual(len(self.runner.started), 0, "el arranque no relanza agentes")

    def test_estado_viejo_sin_campo_escalation_se_recupera_por_el_prefijo(self) -> None:
        # Las tareas escaladas antes de existir `escalation` solo guardan el motivo en `last_error`.
        self.add(self.escalated(
            escalation="",
            last_error="idle: 300s sin actividad en el hilo ni en el worktree (hilo h1; worktree wt-st-07 en cuarentena)",
        ))
        self.late(self.task("W2-NA-01:coder"))
        scheduler = self.make()
        scheduler.cycle(recover=True)
        task = self.task("W2-NA-01:coder")
        self.assertEqual((task.state, task.escalation, task.recoveries), ("VERIFYING", "idle", 1))
        self.assertEqual(len(self.runner.started), 0)

    def test_sin_t3_no_se_recupera_a_ciegas(self) -> None:
        self.add(self.escalated())
        self.late(self.task("W2-NA-01:coder"))
        self.runner.script["h1"] = [ws.ThreadStatus(state="unknown")]
        scheduler = self.make()
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-NA-01:coder").state, "ESCALATED")

    def test_no_acepta_el_sha_que_el_merge_worker_rechazo(self) -> None:
        self.add(self.escalated(rejected_head="late-sha"))
        self.late(self.task("W2-NA-01:coder"), sha="late-sha")
        scheduler = self.make()
        scheduler.cycle(recover=True)
        task = self.task("W2-NA-01:coder")
        self.assertEqual((task.state, task.recoveries), ("ESCALATED", 0))

    def test_no_acepta_el_mismo_sha_dos_veces(self) -> None:
        self.add(self.escalated(recovered_head="late-sha", recoveries=1))
        self.late(self.task("W2-NA-01:coder"), sha="late-sha")
        scheduler = self.make()
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-NA-01:coder").state, "ESCALATED")

    def test_tope_de_recuperaciones_por_tarea(self) -> None:
        self.add(self.escalated(recoveries=ws.MAX_LATE_RECOVERIES))
        self.late(self.task("W2-NA-01:coder"))
        scheduler = self.make()
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-NA-01:coder").state, "ESCALATED")

    def test_un_fallo_normal_no_se_recupera_aunque_la_rama_tenga_commits(self) -> None:
        self.add(self.escalated(
            escalation="fail",
            last_error="3 fallo(s): el hilo terminó (done) sin commits en la rama",
        ))
        self.late(self.task("W2-NA-01:coder"))
        scheduler = self.make()
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-NA-01:coder").state, "ESCALATED")

    def test_no_acepta_un_cierre_que_pide_adr_y_si_el_sha_nuevo_lo_corrige(self) -> None:
        branch = "wave-2c/W2-NA-01/auditor"
        self.add(self.escalated(
            id="W2-NA-01:auditor", role="auditor", phase="F2", branch=branch, thread_id="h1",
        ))
        task = self.task("W2-NA-01:auditor")
        self.late(task, sha="a-sha1")
        report = ws.orchestrate_wave2.report_path("W2-NA-01", "auditor")
        self.git.blobs[f"a-sha1:{report}"] = json.dumps({
            "open_doubts": [
                {"article": "12", "summary": "lectura dudosa del mínimo", "severity": "alta",
                 "needs_adr": True},
            ],
            "checks_run": [{"command": "clerk test", "status": "ok"}],
        })
        scheduler = self.make()
        scheduler.cycle(recover=True)
        task = self.task(task.id)
        self.assertEqual((task.state, task.recoveries), ("ESCALATED", 0))
        self.assertEqual(task.recovery_blocked, "a-sha1")
        self.assertIn("needs_adr", task.last_error)
        # El auditor corrige el cierre y commitea: ese sha nuevo sí se acepta.
        self.git.blobs[f"a-sha2:{report}"] = json.dumps({
            "open_doubts": [],
            "checks_run": [{"command": "clerk test", "status": "ok"}],
        })
        self.git.heads[branch] = "a-sha2"
        scheduler.cycle(recover=True)
        task = self.task(task.id)
        self.assertEqual((task.state, task.recovered_head), ("VERIFYING", "a-sha2"))
        self.assertEqual(task.recovery_blocked, "")

    def test_no_acepta_un_cierre_con_un_check_en_fail(self) -> None:
        self.add(self.escalated())
        task = self.task("W2-NA-01:coder")
        self.late(task, sha="c-sha1")
        report = ws.orchestrate_wave2.report_path("W2-NA-01", "coder")
        self.git.blobs[f"c-sha1:{report}"] = json.dumps({
            "open_doubts": [],
            "checks_run": [{"command": "clerk test", "status": "fail"}],
        })
        scheduler = self.make()
        scheduler.cycle(recover=True)
        task = self.task(task.id)
        self.assertEqual((task.state, task.recoveries), ("ESCALATED", 0))
        self.assertIn("`fail`", task.last_error)

    def test_planner_con_entrega_tardia_espera_la_aprobacion_de_opus(self) -> None:
        self.add(ws.Task(
            id="F0-navarra:planner", role="planner", ccaa="navarra", phase="F0", priority=0,
            state="ESCALATED", branch="wave-2c/F0-navarra/planner", target_branch="wave-2c/navarra",
            thread_id="h9", last_error="timeout: 30s sin terminar (hilo h9; worktree wt-st-07)",
        ))
        self.late(self.task("F0-navarra:planner"))
        scheduler = self.make()
        scheduler.cycle(recover=True)
        task = self.task("F0-navarra:planner")
        self.assertEqual((task.state, task.recoveries), ("REVIEW_OPUS", 1))
        self.assertEqual(len(self.runner.started), 0)

    def test_planner_con_fragmento_en_rojo_no_se_acepta_solo(self) -> None:
        self.add(ws.Task(
            id="F0-navarra:planner", role="planner", ccaa="navarra", phase="F0", priority=0,
            state="ESCALATED", branch="wave-2c/F0-navarra/planner", target_branch="wave-2c/navarra",
            thread_id="h9", last_error="timeout: 30s sin terminar (hilo h9; worktree wt-st-07)",
        ))
        self.late(self.task("F0-navarra:planner"))
        scheduler = self.make(planner_check=lambda task: ["W2-NA-01: sin catala_metadata_sha256"])
        scheduler.cycle(recover=True)
        task = self.task("F0-navarra:planner")
        self.assertEqual((task.state, task.recoveries), ("ESCALATED", 0))
        self.assertIn("catala_metadata_sha256", task.last_error)

    def test_la_pareja_espera_al_oracle_antes_de_fusionar(self) -> None:
        self.add(
            self.escalated(),
            self.escalated(id="W2-NA-01:oracle", role="oracle",
                           branch="wave-2c/W2-NA-01/oracle", thread_id="h2"),
        )
        self.late(self.task("W2-NA-01:coder"))
        scheduler = self.make()
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING")
        self.assertEqual(self.task("W2-NA-01:oracle").state, "ESCALATED")
        self.assertEqual(ws.mergeable_units(self.store.load(), self.clock()), [],
                         "el Coder solo no forma unidad: no se fusiona media pareja")
        self.late(self.task("W2-NA-01:oracle"), sha="oracle-sha")
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-NA-01:oracle").state, "VERIFYING")
        units = ws.mergeable_units(self.store.load(), self.clock())
        self.assertEqual([unit.key for unit in units], ["W2-NA-01@wave-2c/navarra"])

    def test_validar_no_suelta_el_worktree_de_un_hilo_vivo(self) -> None:
        self.add(self.coder("W2-NA-01"))
        self.runner.default_status = running()
        scheduler = self.make(max_workers=1)
        scheduler.cycle()
        task = self.task("W2-NA-01:coder")
        slot = task.pool_slot
        self.assertTrue(slot)
        with self.store.edit() as tasks:
            tasks.get("W2-NA-01:coder").ccaa = "gipuzkoa"  # territorio de `luffy`
            scheduler.validate(tasks)
        task = self.task("W2-NA-01:coder")
        self.assertEqual((task.state, task.pool_slot), ("ESCALATED", ""))
        self.assertIn(slot, self.pool.quarantined())
        self.assertNotEqual(
            self.pool.acquire(scheduler.busy_slots(self.store.load())), slot,
            "un worktree con hilo vivo no puede asignarse a otra tarea",
        )
        self.runner.script[task.thread_id] = [ws.ThreadStatus(state="done")]
        scheduler.cycle()
        self.assertNotIn(slot, self.pool.quarantined())


class PairLimboTest(SchedulerTestCase):
    """Parejas con un rol `VERIFYING` y el hermano `ESCALATED`: el limbo que nadie cerraba.

    Reproduce el estado real de `dev-machine` del 19-12-2026 (17 parejas): el `merge_worker` solo
    fusiona la pareja con los dos roles en `VERIFYING`, así que la mitad entregada se quedaba
    esperando para siempre, no formaba unidad, no se relanzaba y `idle()` daba la cola por
    terminada con ella dentro.
    """

    CODER = "wave-2c/W2-NA-01/coder"
    ORACLE = "wave-2c/W2-NA-01/oracle"
    REPORT = "docs/ticket_reports/W2-NA-01__oracle.json"

    def pair(self, **kwargs) -> None:
        """Coder entregado (`VERIFYING`) + Oracle escalado, con el hilo del Oracle ya terminado."""
        values = dict(
            id="W2-NA-01:oracle", role="oracle", ticket="W2-NA-01", ccaa="navarra", phase="F1",
            priority=2, state="ESCALATED", branch=self.ORACLE, target_branch="wave-2c/navarra",
            thread_id="h-oracle", attempts=1, escalation="timeout",
            last_error="timeout: 1800s sin terminar (hilo h-oracle; worktree wt-st-03 en cuarentena)",
        )
        values.update(kwargs)
        self.add(
            self.coder("W2-NA-01", state="VERIFYING", thread_id="h-coder"),
            ws.Task(**values),
        )
        self.git.delivered.add(self.CODER)  # la mitad entregada tiene su commit
        self.runner.script["h-oracle"] = [ws.ThreadStatus(state="done")]

    def oracle(self) -> ws.Task:
        return self.task("W2-NA-01:oracle")

    def cierre(self, sha: str, *, needs_adr: bool = False, severity: str = "media", check: str = "ok") -> None:
        """Cierre del Oracle en `sha`, como el que deja el agente en su rama."""
        self.git.existing.add(self.ORACLE)
        self.git.heads[self.ORACLE] = sha
        self.git.blobs[f"{sha}:{self.REPORT}"] = json.dumps({
            "open_doubts": [
                {"article": "4", "summary": "el mínimo no fija el redondeo",
                 "severity": severity, "needs_adr": needs_adr},
            ],
            "checks_run": [{"command": "python3 scripts/check_repo.py", "status": check}],
        })

    def test_un_fallo_gastado_cierra_la_pareja_sin_fusionar_media_pareja(self) -> None:
        self.pair(escalation="fail", attempts=3,
                  last_error="3 fallo(s): backend c: 31 fallidos de 34 (8 %); backend ocaml: 31 fallidos de 34")
        scheduler = self.make()
        scheduler.cycle(recover=True)
        waiting, blocker = self.task("W2-NA-01:coder"), self.oracle()
        self.assertEqual(waiting.state, "ESCALATED")
        self.assertEqual((waiting.pair_blocker, waiting.pair_reason), ("W2-NA-01:oracle", "fail"))
        self.assertIn("W2-NA-01:oracle", waiting.last_error)
        self.assertEqual(blocker.state, "ESCALATED")
        self.assertEqual(blocker.escalation, "fail", "el hermano conserva el motivo de su escalada")
        self.assertEqual(ws.mergeable_units(self.store.load(), self.clock()), [],
                         "la mitad entregada no entra sola al merge_worker")
        self.assertEqual(self.runner.started, [], "ni se lanza ni se fusiona nada")

    def test_el_cierre_con_needs_adr_se_distingue_de_una_comprobacion_en_rojo(self) -> None:
        self.pair(recovery_blocked="o-sha1",
                  last_error="entrega tardía o-sha1 sin aceptar: duda con `needs_adr` en el art. 4")
        self.cierre("o-sha1", needs_adr=True, severity="alta")
        scheduler = self.make()
        snapshot = scheduler.cycle(recover=True)
        waiting = self.task("W2-NA-01:coder")
        self.assertEqual((waiting.state, waiting.escalation), ("ESCALATED", "needs_adr"))
        self.assertEqual(waiting.pair_reason, "needs_adr")
        self.assertIn("art. 4", waiting.last_error)
        payload = scheduler.status_payload(snapshot)
        self.assertEqual(payload["pairs"]["needs_adr"], ["W2-NA-01"])
        self.assertEqual(payload["pairs"]["settled"][0]["reason"], "needs_adr")
        self.assertEqual(payload["verifying"], [])

    def test_una_comprobacion_en_rojo_se_clasifica_como_verify_y_no_como_adr(self) -> None:
        self.pair(recovery_blocked="o-sha1",
                  last_error="entrega tardía o-sha1 sin aceptar: comprobación en `fail`")
        self.cierre("o-sha1", needs_adr=False, check="fail")
        scheduler = self.make()
        scheduler.cycle(recover=True)
        waiting = self.task("W2-NA-01:coder")
        self.assertEqual((waiting.state, waiting.pair_reason), ("ESCALATED", "verify"))
        self.assertEqual(waiting.escalation, "pair", "una comprobación en rojo no es un ADR")
        self.assertIn("check_repo.py", waiting.last_error)

    def test_una_duda_de_severidad_alta_sin_adr_no_se_confunde_con_needs_adr(self) -> None:
        self.pair(recovery_blocked="o-sha1",
                  last_error="entrega tardía o-sha1 sin aceptar: duda de severidad alta")
        self.cierre("o-sha1", needs_adr=False, severity="alta")
        scheduler = self.make()
        scheduler.cycle(recover=True)
        waiting = self.task("W2-NA-01:coder")
        self.assertEqual((waiting.pair_reason, waiting.escalation), ("severity", "pair"))

    def test_no_cierra_la_pareja_mientras_el_hilo_del_hermano_sigue_vivo(self) -> None:
        self.pair(escalation="fail", attempts=3, last_error="3 fallo(s): tests en rojo")
        self.runner.script["h-oracle"] = [running("s2")]  # su rama todavía puede moverse
        scheduler = self.make()
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING")
        self.assertEqual(self.oracle().state, "ESCALATED")
        self.runner.script["h-oracle"] = [ws.ThreadStatus(state="done")]
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-NA-01:coder").state, "ESCALATED")

    def test_una_entrega_tardia_limpia_recupera_al_hermano_y_forma_la_unidad(self) -> None:
        self.pair()
        self.git.delivered.add(self.ORACLE)
        self.git.heads[self.ORACLE] = "o-sha2"
        scheduler = self.make()
        scheduler.cycle(recover=True)
        blocker, waiting = self.oracle(), self.task("W2-NA-01:coder")
        self.assertEqual((blocker.state, blocker.recovered_head), ("VERIFYING", "o-sha2"))
        self.assertEqual(waiting.state, "VERIFYING", "no se cierra una pareja que puede cerrarse")
        self.assertEqual(
            [unit.key for unit in ws.mergeable_units(self.store.load(), self.clock())],
            ["W2-NA-01@wave-2c/navarra"],
        )
        self.assertEqual(self.runner.started, [], "la entrega tardía no relanza al agente")

    def test_relanza_una_sola_vez_al_hermano_transitorio_sin_entrega(self) -> None:
        self.pair(attempts=0)
        self.git.existing.add(self.ORACLE)  # la rama existe, pero no tiene commits nuevos
        scheduler = self.make(max_workers=1)
        scheduler.cycle(recover=True)
        blocker = self.oracle()
        self.assertEqual(blocker.pair_recoveries, 1)
        self.assertIn(blocker.state, ("READY", "RUNNING"), "vuelve a la cola")
        self.assertEqual(blocker.attempts, 0, "un timeout no gasta intento")
        self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING")
        # Se vuelve a escalar por el mismo motivo: ya no hay relanzamiento, se cierra la pareja.
        with self.store.edit() as tasks:
            again = tasks.get("W2-NA-01:oracle")
            again.state = "ESCALATED"
            again.escalation = "timeout"
            again.thread_id = ""
            again.last_error = "timeout: 1800s sin terminar"
        scheduler.cycle(recover=True)
        self.assertEqual(self.oracle().state, "ESCALATED")
        self.assertEqual(self.task("W2-NA-01:coder").pair_reason, "timeout")
        self.assertEqual(len(self.runner.started), 1, "solo el relanzamiento, ningún reintento más")

    def test_con_la_puerta_de_lanzamiento_cerrada_no_relanza_sino_que_cierra(self) -> None:
        # Un ticket que no está en ningún fragmento no puede volver a la cola: se cierra con el motivo.
        self.add(
            ws.Task(
                id="W2-XX-99:coder", role="coder", ticket="W2-XX-99", ccaa="navarra", phase="F1",
                state="VERIFYING", branch="wave-2c/W2-XX-99/coder", target_branch="wave-2c/navarra",
            ),
            ws.Task(
                id="W2-XX-99:oracle", role="oracle", ticket="W2-XX-99", ccaa="navarra", phase="F1",
                state="ESCALATED", branch="wave-2c/W2-XX-99/oracle", target_branch="wave-2c/navarra",
                thread_id="h-x", escalation="timeout", last_error="timeout: 1800s sin terminar",
            ),
        )
        self.git.delivered.add("wave-2c/W2-XX-99/coder")
        self.git.existing.add("wave-2c/W2-XX-99/oracle")
        self.runner.script["h-x"] = [ws.ThreadStatus(state="done")]
        scheduler = self.make(max_workers=1)
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-XX-99:oracle").state, "ESCALATED")
        waiting = self.task("W2-XX-99:coder")
        self.assertEqual((waiting.state, waiting.pair_reason), ("ESCALATED", "blocked"))
        self.assertIn("puerta", waiting.last_error)

    def test_sin_lanzador_no_relanza_pero_si_cierra_lo_que_no_tiene_salida(self) -> None:
        self.pair(attempts=0)
        self.git.existing.add(self.ORACLE)
        scheduler = self.make(launch_enabled=False)
        scheduler.cycle(recover=True)
        blocker = self.oracle()
        self.assertEqual((blocker.state, blocker.pair_recoveries), ("ESCALATED", 0))
        self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING")
        self.assertEqual(self.runner.started, [])

    def test_el_cierre_es_idempotente_por_hermano_y_sha(self) -> None:
        self.pair(escalation="fail", attempts=3, last_error="3 fallo(s): tests en rojo")
        scheduler = self.make()
        scheduler.cycle(recover=True)
        waiting = self.task("W2-NA-01:coder")
        key = waiting.pair_settled
        self.assertTrue(key.startswith("W2-NA-01:oracle@"), key)
        notas = len(waiting.history)
        # El mismo limbo, con un reintento parcial de la mitad entregada, no se cierra dos veces.
        with self.store.edit() as tasks:
            tasks.get("W2-NA-01:coder").state = "VERIFYING"
        scheduler.cycle(recover=True)
        waiting = self.task("W2-NA-01:coder")
        self.assertEqual((waiting.state, waiting.pair_settled), ("VERIFYING", key))
        self.assertEqual(len(waiting.history), notas, "el mismo sha no se cierra dos veces")
        # `tasks retry` limpia la clave: entonces sí se vuelve a cerrar con la misma evidencia.
        with self.store.edit() as tasks:
            tasks.get("W2-NA-01:coder").pair_settled = ""
        scheduler.cycle(recover=True)
        self.assertEqual(self.task("W2-NA-01:coder").state, "ESCALATED")

    def test_el_limbo_exige_un_verifying_y_un_escalado(self) -> None:
        coder = self.coder("W2-NA-01", state="VERIFYING")
        oracle = ws.Task(id="W2-NA-01:oracle", role="oracle", ticket="W2-NA-01", ccaa="navarra",
                         phase="F1", target_branch="wave-2c/navarra", state="ESCALATED",
                         escalation="fail", branch=self.ORACLE)
        self.assertEqual([limbo.ticket for limbo in ws.pair_limbos([coder, oracle])], ["W2-NA-01"])
        self.assertEqual(ws.pair_limbos([coder, replace(oracle, state="MERGED")]), [])
        self.assertEqual(ws.pair_limbos([coder, replace(oracle, state="VERIFYING")]), [])
        self.assertEqual(ws.pair_limbos([replace(coder, state="MERGED"), oracle]), [])
        self.assertEqual(ws.pair_limbos([coder]), [])

    def test_el_plan_no_escribe_nada_sin_apply(self) -> None:
        self.pair(escalation="fail", attempts=3, last_error="3 fallo(s): tests en rojo")
        before = (self.root / ws.TASKS_FILE).read_bytes()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = rq.main(["--root", str(self.root), "tasks", "feeder", "--threads", "idle", "--json"])
        self.assertEqual(code, 0)
        plan = json.loads(out.getvalue())
        self.assertEqual((plan["applied"], plan["threads"]), (False, "idle"))
        self.assertEqual([item["ticket"] for item in plan["limbos"]], ["W2-NA-01"])
        self.assertEqual((plan["limbos"][0]["action"], plan["limbos"][0]["reason"]), ("settle", "fail"))
        self.assertEqual((self.root / ws.TASKS_FILE).read_bytes(), before, "la simulación no escribe")
        self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING")

    def test_el_plan_con_apply_cierra_la_pareja(self) -> None:
        self.pair(escalation="fail", attempts=3, last_error="3 fallo(s): tests en rojo")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = rq.main([
                "--root", str(self.root), "tasks", "feeder", "--threads", "idle", "--json", "--apply",
            ])
        self.assertEqual(code, 0)
        plan = json.loads(out.getvalue())
        self.assertEqual(plan["done"], ["settle:W2-NA-01:coder"])
        self.assertEqual(self.task("W2-NA-01:coder").state, "ESCALATED")
        self.assertEqual(self.oracle().state, "ESCALATED")
        # El plan se puede repetir sin efecto: no hay dos acciones sobre el mismo limbo.
        with contextlib.redirect_stdout(io.StringIO()):
            rq.main(["--root", str(self.root), "tasks", "feeder", "--threads", "idle", "--json", "--apply"])
        self.assertTrue(self.task("W2-NA-01:coder").pair_settled)

    def test_la_vivacidad_del_hilo_se_puede_simular(self) -> None:
        self.pair(escalation="fail", attempts=3, last_error="3 fallo(s): tests en rojo")
        args = rq.build_parser().parse_args(["tasks", "feeder", "--threads", "live", "--json"])
        self.assertEqual(args.threads, "live")
        self.assertFalse(args.apply)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rq.main(["--root", str(self.root), "tasks", "feeder", "--threads", "live", "--apply"])
        self.assertEqual(self.task("W2-NA-01:coder").state, "VERIFYING",
                         "con el hilo vivo no se toca la pareja")

    def test_el_prefijo_de_un_fallo_viejo_no_es_un_motivo_desconocido(self) -> None:
        # Las tareas escaladas antes de existir `escalation` llevan el motivo en `last_error`.
        self.assertEqual(
            ws.escalation_kind(ws.Task(id="x", last_error="3 fallo(s): backend c: 53 fallidos de 53")),
            "fail",
        )
        self.assertEqual(ws.escalation_kind(ws.Task(id="x", last_error="idle: 300s sin actividad")), "idle")
        self.assertEqual(ws.escalation_kind(ws.Task(id="x", last_error="otra cosa")), "")

    def test_el_tope_de_relanzamientos_de_pareja_es_una_opcion_de_tasks_run(self) -> None:
        args = rq.build_parser().parse_args(["tasks", "run", "--confirm"])
        self.assertEqual(args.task_max_pair_recoveries, ws.MAX_PAIR_RECOVERIES)
        args = rq.build_parser().parse_args(
            ["tasks", "run", "--confirm", "--task-max-pair-recoveries", "0"]
        )
        self.assertEqual(args.task_max_pair_recoveries, 0)


class PlannerTest(SchedulerTestCase):
    def write_fragment(self, directory: Path, tickets: list[dict], closing: str = "") -> None:
        path = directory / "docs" / "wave2_backlog" / "navarra.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(fragment_payload("navarra", tickets, closing=closing)), encoding="utf-8")

    def test_review_opus_approve_y_expansion(self) -> None:
        planner = ws.Task(id="F0-navarra:planner", role="planner", ccaa="navarra", phase="F0",
                          priority=0, state="READY", target_branch="wave-2c/navarra",
                          branch="wave-2c/F0-navarra/planner")
        self.add(planner)
        scheduler = self.make(merger=FakeMerger())
        scheduler.cycle()
        thread = self.task(planner.id).thread_id
        self.git.delivered.add(planner.branch)
        self.runner.script[thread] = [ws.ThreadStatus(state="done")]
        scheduler.cycle()
        self.assertEqual(self.task(planner.id).state, "REVIEW_OPUS")
        self.assertFalse(scheduler.merge_step(), "sin aprobar no se fusiona")

        with contextlib.redirect_stdout(io.StringIO()):
            code = rq.main(["--root", str(self.root), "tasks", "approve", planner.id])
        self.assertEqual(code, 0)
        self.assertEqual(self.task(planner.id).state, "VERIFYING")

        tickets = [
            ticket_payload("W2-NA-01", "Navarre_scale", "navarra"),
            ticket_payload("W2-NA-02", "Navarre_minimum", "navarra"),
            ticket_payload("W2-NA-03", "Navarre_tax_liability", "navarra"),
        ]
        for name in self.pool.names():
            self.write_fragment(self.pool.path_of(name), tickets, closing="W2-NA-03")
        self.assertTrue(scheduler.merge_step())
        self.assertEqual(self.task(planner.id).state, "MERGED")
        created = {task.id: task for task in self.store.load() if task.phase == "F1"}
        self.assertEqual(len(created), 6)
        coder = created["W2-NA-01:coder"]
        # Sin dependencias dentro del fragmento, la tarea nace lista; la rama es la base.
        self.assertEqual((coder.priority, coder.target_branch, coder.state), (2, "main", "READY"))
        owned = [path for task in created.values() for path in task.files_owned]
        self.assertEqual(len(owned), len(set(owned)), "files_owned disjuntos")
        self.assertFalse(any(path.startswith(("clerk.toml", "docs/COVERAGE")) for path in owned))
        closing = created["W2-NA-03:oracle"]
        self.assertEqual(
            sorted(closing.depends_on),
            ["W2-NA-01:coder", "W2-NA-01:oracle", "W2-NA-02:coder", "W2-NA-02:oracle"],
        )
        scheduler.cycle()
        self.assertEqual(self.task("W2-NA-01:coder").state, "RUNNING")

    def test_expansion_con_ficheros_solapados_escala_el_planner(self) -> None:
        first = ticket_payload("W2-NA-01", "Navarre_scale", "navarra")
        second = ticket_payload("W2-NA-02", "Navarre_scale", "navarra")  # mismo módulo
        planner = ws.Task(id="F0-navarra:planner", role="planner", ccaa="navarra", phase="F0",
                          priority=0, state="VERIFYING", approved=True, target_branch="wave-2c/navarra",
                          branch="wave-2c/F0-navarra/planner")
        self.git.delivered.add(planner.branch)
        self.add(planner)
        for name in self.pool.names():
            self.write_fragment(self.pool.path_of(name), [first, second])
        scheduler = self.make(merger=FakeMerger())
        scheduler.merge_step()
        task = self.task(planner.id)
        self.assertEqual(task.state, "ESCALATED")
        self.assertIn("no disjuntos", task.last_error)
        self.assertFalse(any(item.phase == "F1" for item in self.store.load()))


class TerritoryTest(SchedulerTestCase):
    def test_rechaza_gipuzkoa_y_alava(self) -> None:
        for args in (["add", "--planner", "alava"], ["add", "--planner", "gipuzkoa"]):
            with contextlib.redirect_stderr(io.StringIO()) as err:
                code = rq.main(["--root", str(self.root), "tasks", *args])
            self.assertEqual(code, 2)
            self.assertIn("luffy", err.getvalue())
        self.assertEqual(self.store.load(), [])
        # Una tarea metida a mano en el fichero tampoco se lanza nunca.
        self.add(
            ws.Task(id="x:planner", role="planner", ccaa="gipuzkoa", phase="F0", priority=0, state="READY"),
            self.coder("W2-VI-01", ccaa="", state="READY"),
            self.coder("W2-NA-01"),
        )
        scheduler = self.make()
        scheduler.cycle()
        self.assertEqual(self.task("x:planner").state, "ESCALATED")
        self.assertEqual(self.task("W2-VI-01:coder").state, "ESCALATED")
        self.assertEqual([call["title"].split(" · ")[0] for call in self.runner.started], ["W2-NA-01:coder"])

    def test_f1_no_toca_indices(self) -> None:
        bad = self.coder("W2-NA-01", files_owned=["clerk.toml"])
        self.assertTrue(any("clerk.toml" in problem for problem in ws.task_problems(bad)))


class CliTest(SchedulerTestCase):
    def test_no_launch_option(self) -> None:
        args = rq.build_parser().parse_args(["tasks", "run", "--confirm", "--no-launch"])
        self.assertFalse(args.launch_enabled)
        args = rq.build_parser().parse_args(["tasks", "run", "--confirm"])
        self.assertTrue(args.launch_enabled)

    def test_high_severity_blocks_late_delivery_without_needs_adr(self) -> None:
        report = {"open_doubts": [{"severity": "alta", "needs_adr": False, "summary": "ambigüedad"}]}
        self.assertTrue(ws.report_blockers(report))

    def test_max_workers_detras_de_tasks_run(self) -> None:
        args = rq.build_parser().parse_args(["tasks", "run", "--confirm", "--watch", "--max-workers", "9"])
        self.assertEqual((args.max_workers, args.watch, args.tasks_cmd), (9, True, "run"))
        args = rq.build_parser().parse_args(["--max-workers", "9", "tasks", "run", "--confirm"])
        self.assertEqual(args.max_workers, 9)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(rq.main(["--root", str(self.root), "tasks", "run", "--max-workers", "25"]), 2)
            self.assertEqual(rq.main(["--root", str(self.root), "tasks", "run"]), 2)

    def test_add_retry_y_modo_por_tickets_intacto(self) -> None:
        task = json.dumps({"id": "x:coder", "role": "coder", "ticket": "W2-NA-01", "ccaa": "navarra",
                           "phase": "P4", "state": "ESCALATED", "attempts": 3,
                           "escalation": "timeout", "recoveries": 2, "recovery_blocked": "sha-x"})
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(rq.main(["--root", str(self.root), "tasks", "add", "--json", task]), 0)
            self.assertEqual(rq.main(["--root", str(self.root), "tasks", "retry", "x:coder"]), 0)
        retried = self.task("x:coder")
        self.assertEqual((retried.state, retried.attempts), ("READY", 0))
        # Un reintento a mano es un arranque nuevo: no arrastra la escalada ni el tope de recuperaciones.
        self.assertEqual((retried.escalation, retried.recoveries, retried.recovery_blocked), ("", 0, ""))
        args = rq.build_parser().parse_args(["run", "--confirm"])
        self.assertEqual(args.func, rq.cmd_run)

    def test_el_tope_de_entregas_tardias_es_una_opcion_de_tasks_run(self) -> None:
        args = rq.build_parser().parse_args(["tasks", "run", "--confirm"])
        self.assertEqual(args.task_max_late_recoveries, ws.MAX_LATE_RECOVERIES)
        args = rq.build_parser().parse_args(
            ["tasks", "run", "--confirm", "--task-max-late-recoveries", "0"]
        )
        self.assertEqual(args.task_max_late_recoveries, 0)


class StatusTest(SchedulerTestCase):
    def test_status_json_compacto(self) -> None:
        self.add(
            self.coder("W2-NA-01"),
            self.coder("W2-NA-02", state="BLOCKED", depends_on=["W2-NA-01:coder"]),
            self.coder("W2-NA-03", state="ESCALATED", last_error="cruce rojo\nlínea 2"),
            self.coder("W2-NA-04", state="MERGED"),
            ws.Task(id="F0-bizkaia:planner", role="planner", ccaa="bizkaia", phase="F0", state="REVIEW_OPUS"),
        )
        scheduler = self.make(max_workers=9)
        scheduler.cycle()
        data = json.loads((self.root / ws.STATUS_FILE).read_text(encoding="utf-8"))
        self.assertEqual(
            set(data),
            {"updated_at", "launch_enabled", "disk", "memory", "slots", "pool", "active", "ready", "blocked",
             "verifying", "review_opus", "merged", "escalated", "post_merge_errors", "pairs"},
        )
        self.assertEqual(data["pairs"], {"limbos": [], "needs_adr": [], "settled": []})
        self.assertEqual((data["memory"]["low"], data["memory"]["measured"]), (False, True))
        self.assertEqual(data["slots"], {"max": 9, "busy": 1})
        self.assertEqual(data["pool"], {"free": 13, "busy": 1, "quarantined": 0})
        self.assertEqual(data["active"][0]["task"], "W2-NA-01:coder")
        self.assertEqual((data["blocked"], data["merged"]), (1, 1))
        self.assertEqual(data["review_opus"], ["F0-bizkaia:planner"])
        self.assertEqual(data["escalated"], [{"task": "W2-NA-03:coder", "error_1_linea": "cruce rojo"}])
        self.assertLess(len(json.dumps(data)), 2000)


class SeedTest(SchedulerTestCase):
    """`tasks seed`: siembra en caliente las tareas F1 de un fragmento ya congelado."""

    def setUp(self) -> None:
        super().setUp()
        tickets = [
            state_ticket_payload("W4-IS-01", "Lis_value_corrections", "sociedades"),
            state_ticket_payload(
                "W4-IS-07", "Lis_taxable_base", "sociedades", depends_on=["W4-IS-01"]
            ),
            state_ticket_payload(
                "W4-IS-08", "Lis_instalment_payment", "sociedades", depends_on=["W4-IS-07"]
            ),
        ]
        build_repo(
            self.root,
            {"sociedades": state_fragment_payload("sociedades", tickets)},
            fragment_dir="docs/wave4_backlog",
        )
        self.coverage(
            "| W4-IS-01 | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` | `pendiente` |\n"
            "| W4-IS-07 | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` | `pendiente` |\n"
            "| W4-IS-08 | `Lis_instalment_payment` | `src/lis/2026/lis_instalment_payment.catala_en.md` | `pendiente` |\n"
        )

    def coverage(self, rows: str) -> None:
        path = self.root / "docs" / "COVERAGE.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "# Matriz de cobertura normativa\n\n| Ticket | Módulo Catala | Archivo | Estado |\n"
            "| :--- | :--- | :--- | :--- |\n" + rows,
            encoding="utf-8",
        )

    def seed(self, *argv: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rq.main(["--root", str(self.root), "tasks", "seed", *argv])
        return code, out.getvalue(), err.getvalue()

    def test_siembra_coder_y_oracle_por_ticket_con_sus_dependencias(self) -> None:
        code, out, err = self.seed("sociedades")
        self.assertEqual(code, 0, err)
        tasks = {task.id: task for task in self.store.load()}
        self.assertEqual(len(tasks), 6)
        self.assertIn("6 tarea(s)", out)
        first = tasks["W4-IS-01:coder"]
        self.assertEqual(
            (first.role, first.phase, first.priority, first.state, first.target_branch),
            ("coder", "F1", 2, "READY", "main"),
        )
        self.assertEqual(first.ticket, "W4-IS-01")
        self.assertEqual(first.ccaa, "sociedades")
        self.assertEqual(
            first.files_owned,
            [
                "src/lis/2026/lis_value_corrections.catala_en.md",
                "src/lis/tests/test_lis_value_corrections.catala_en.md",
                "docs/ticket_reports/W4-IS-01__coder.json",
                "docs/glossary_proposals/W4-IS-01.md",
            ],
        )
        second = tasks["W4-IS-07:oracle"]
        self.assertEqual(second.state, "BLOCKED")
        self.assertEqual(
            sorted(second.depends_on), ["W4-IS-01:coder", "W4-IS-01:oracle"]
        )
        self.assertEqual(tasks["W4-IS-08:coder"].state, "BLOCKED")

    def test_dos_pasadas_no_duplican_nada(self) -> None:
        self.assertEqual(self.seed("sociedades")[0], 0)
        before = (self.root / ws.TASKS_FILE).read_bytes()
        code, out, _err = self.seed("sociedades")
        self.assertEqual(code, 0)
        self.assertIn("nada que sembrar", out)
        self.assertEqual((self.root / ws.TASKS_FILE).read_bytes(), before)

    def test_no_siembra_lo_que_la_cobertura_ya_da_por_auditado(self) -> None:
        self.coverage(
            "| W4-IS-01 | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` | `auditado` |\n"
            "| W4-IS-07 | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` | `validado_aeat` |\n"
            "| W4-IS-08 | `Lis_instalment_payment` | `src/lis/2026/lis_instalment_payment.catala_en.md` | `pendiente` |\n"
        )
        code, out, err = self.seed("sociedades")
        self.assertEqual(code, 0, err)
        ids = {task.id for task in self.store.load()}
        self.assertEqual(ids, {"W4-IS-08:coder", "W4-IS-08:oracle"})
        self.assertIn("W4-IS-01", out)
        # La dependencia auditada no bloquea la tarea que sí queda pendiente.
        pending = [task for task in self.store.load() if task.id == "W4-IS-08:coder"][0]
        self.assertEqual(pending.depends_on, [])
        self.assertEqual(pending.state, "READY")

    def test_prioridad_y_rama_de_integracion_por_flag(self) -> None:
        code, _out, err = self.seed(
            "sociedades",
            "--priority",
            "sociedades=3",
            "--target-for",
            "sociedades=wave-4/sociedades",
        )
        self.assertEqual(code, 0, err)
        task = [item for item in self.store.load() if item.id == "W4-IS-01:coder"][0]
        self.assertEqual((task.priority, task.target_branch), (3, "wave-4/sociedades"))

    def test_una_prioridad_que_no_es_numero_es_un_error_de_argumentos(self) -> None:
        code, _out, err = self.seed("sociedades", "--priority", "sociedades=alta")
        self.assertEqual(code, 2)
        self.assertIn("no es un número", err)
        self.assertEqual(self.store.load(), [])

    def test_un_slug_sin_fragmento_falla_sin_sembrar_nada(self) -> None:
        code, _out, err = self.seed("sociedades", "iva")
        self.assertEqual(code, 1 if code == 1 else 2)
        self.assertIn("iva", err)

    def test_se_siembra_en_caliente_con_el_scheduler_vivo(self) -> None:
        scheduler = self.make(max_workers=2)
        scheduler.cycle()
        self.assertEqual(self.store.load(), [])
        code, _out, err = self.seed("sociedades")
        self.assertEqual(code, 0, err)
        snapshot = self.cycles(scheduler, 2)
        running = sorted(task.id for task in snapshot if task.state == "RUNNING")
        self.assertEqual(running, ["W4-IS-01:coder", "W4-IS-01:oracle"])
        blocked = [task.id for task in snapshot if task.state == "BLOCKED"]
        self.assertEqual(len(blocked), 4)

    def test_el_fragmento_de_otro_territorio_se_rechaza_sin_allow_slugs(self) -> None:
        tickets = [state_ticket_payload("W4-IS-01", "Lis_value_corrections", "gipuzkoa")]
        build_repo(
            self.root,
            {"gipuzkoa": state_fragment_payload("gipuzkoa", tickets)},
            fragment_dir="docs/wave4_backlog",
        )
        code, _out, err = self.seed("gipuzkoa")
        self.assertEqual(code, 2)
        self.assertIn("luffy", err)
        self.assertEqual(self.store.load(), [])
        code, _out, err = self.seed("gipuzkoa", "--allow-slugs", "gipuzkoa")
        self.assertEqual(code, 0, err)
        self.assertEqual(len(self.store.load()), 2)


class MultiOleadaTest(SchedulerTestCase):
    """El motor ya no lleva cableado ningún territorio: target, prioridad y pool son flags."""

    def test_el_target_de_integracion_por_defecto_es_la_base(self) -> None:
        self.assertEqual(ws.target_for("sociedades", "F1", "main"), "main")
        self.assertEqual(ws.target_for("navarra", "F1", "main"), "main")
        self.assertEqual(ws.target_for("navarra", "P4", "main"), "main")
        self.assertEqual(
            ws.target_for("navarra", "F1", "main", {"navarra": "wave-2c/navarra"}),
            "wave-2c/navarra",
        )

    def test_prioridad_f1_por_defecto_y_por_slug(self) -> None:
        self.assertEqual(ws.DEFAULT_F1_PRIORITY, 2)
        self.assertEqual(ws.priorities_of([]), {})
        self.assertEqual(ws.priorities_of(["sociedades=2", "iva=3"]), {"sociedades": 2, "iva": 3})
        with self.assertRaises(ValueError):
            ws.priorities_of(["sociedades"])
        with self.assertRaises(ValueError):
            ws.priorities_of(["sociedades=alta"])

    def test_prefijo_del_pool_por_flag(self) -> None:
        args = rq.build_parser().parse_args(
            ["tasks", "pool", "init", "--pool-prefix", ws.POOL_PREFIX_2C]
        )
        self.assertEqual(args.pool_prefix, ws.POOL_PREFIX_2C)
        pool = ws.WorktreePool(
            self.root, self.root / "otro-pool", size=2, run=self.git, t3=("t3-falso",),
            mode="t3-worktree", prefix=ws.POOL_PREFIX_2C,
        )
        pool.init()
        self.assertEqual(pool.names(), [f"{ws.POOL_PREFIX_2C}01", f"{ws.POOL_PREFIX_2C}02"])
        self.assertEqual(pool.prefix, ws.POOL_PREFIX_2C)

    def test_los_fragmentos_del_planner_estan_prohibidos_para_f1(self) -> None:
        for path in (
            "docs/wave4_backlog/",
            "docs/wave5_backlog/",
            "docs/wave6_backlog/",
            "docs/WAVE4_BACKLOG.json",
        ):
            task = self.coder("W4-IS-01", ccaa="sociedades", files_owned=[path])
            self.assertTrue(
                any(path in problem for problem in ws.task_problems(task)),
                f"{path} debería estar prohibido para F1",
            )

    def test_allow_slugs_levanta_el_rechazo_de_otro_territorio(self) -> None:
        task = ws.Task(id="x:planner", role="planner", ccaa="gipuzkoa", phase="F0", priority=0)
        self.assertTrue(ws.task_problems(task))
        self.assertEqual(ws.task_problems(task, ["gipuzkoa"]), [])

    def test_las_tareas_sembradas_de_un_fragmento_estatal_llegan_al_merge(self) -> None:
        self.git.delivered |= {
            "wave-2c/W4-IS-01/coder",
            "wave-2c/W4-IS-01/oracle",
        }
        self.add(
            self.coder("W4-IS-01", ccaa="sociedades", state="VERIFYING", target_branch="main"),
            self.coder(
                "W4-IS-01", id="W4-IS-01:oracle", role="oracle", ccaa="sociedades",
                state="VERIFYING", target_branch="main", branch="wave-2c/W4-IS-01/oracle",
            ),
        )
        units = ws.mergeable_units(self.store.load())
        self.assertEqual([unit.key for unit in units], ["W4-IS-01@main"])


class LegacyTest(SchedulerTestCase):
    def test_import_legacy_rescata_cross_checking_con_rama_buena(self) -> None:
        build_repo(self.root, {"comunitat_valenciana": fragment_payload(
            "comunitat_valenciana", [ticket_payload("W2-CV-10", "Valencia_home", "comunitat_valenciana")]
        )})
        state = rq.QueueState(path=self.root / "legacy.json")
        stuck = state.ticket("W2-CV-10")
        stuck.status = "CROSS_CHECKING"
        stuck.coder_branch = "wave2/W2-CV-10/coder"
        stuck.oracle_branch = "wave2/W2-CV-10/oracle"
        state.ticket("W2-CV-11").status = "MERGED"
        state.save()
        self.git.delivered |= {"wave2/W2-CV-10/coder", "wave2/W2-CV-10/oracle-r2-r2"}
        with self.store.edit() as tasks:
            imported = ws.import_legacy(
                self.root, state.path, tasks, overrides={("W2-CV-10", "oracle"): "wave2/W2-CV-10/oracle-r2-r2"},
                base="main", run=self.git,
            )
        self.assertEqual(imported, ["W2-CV-10:coder", "W2-CV-10:oracle"])
        oracle = self.task("W2-CV-10:oracle")
        self.assertEqual((oracle.state, oracle.branch, oracle.phase), ("VERIFYING", "wave2/W2-CV-10/oracle-r2-r2", "P4"))
        self.assertEqual(oracle.files_owned[0], "src/ccaa/tests/test_valencia_home_oracle.catala_en.md")
        units = ws.mergeable_units(self.store.load())
        self.assertEqual([unit.key for unit in units], ["W2-CV-10@main"])


class RunnerTest(unittest.TestCase):
    def test_start_sin_wait_y_fallback_con_worktree(self) -> None:
        calls: list[list[str]] = []

        def fake(argv, cwd, stdin=None, env=None):
            calls.append(list(argv))
            return CR(0, json.dumps({"threadId": "t-1"}))

        runner = ws.T3PoolRunner(Path("/tmp"), run=fake)
        run = runner.start(Path("/tmp"), "hola", title="x", thinking="high")
        self.assertEqual(run.thread_id, "t-1")
        self.assertNotIn("--wait", calls[0])
        self.assertNotIn("--worktree", calls[0])
        runner.start(Path("/tmp"), "hola", title="x", thinking="low", worktree_base="main", branch="b")
        self.assertIn("--worktree", calls[1])
        self.assertEqual(calls[1][calls[1].index("--branch") + 1], "b")

    def test_clasifica_thread_show(self) -> None:
        sample = {"thread": {"status": "running", "activeRunId": "r", "updatedAt": "u", "itemCount": 3},
                  "messages": [], "error": None}
        self.assertTrue(ws.classify_thread(sample).busy)
        sample["thread"]["status"] = "completed"
        self.assertEqual(ws.classify_thread(sample).state, "done")
        sample["thread"]["status"] = "failed"
        sample["messages"] = [{"role": "assistant", "text": "429 Too Many Requests"}]
        status = ws.classify_thread(sample)
        self.assertEqual(status.state, "failed")
        self.assertTrue(rq.RATE_LIMIT_RE.search(status.error))


def git(cwd: Path, *argv: str) -> str:
    result = subprocess.run(["git", *argv], cwd=cwd, text=True, capture_output=True, check=True,
                            env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
                                 "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"})
    return result.stdout.strip()


class RealGitTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name)
        self.root = self.base / "quod"
        self.root.mkdir()
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "config", "user.name", "t")
        git(self.root, "config", "user.email", "t@t")
        self.ticket = ticket_payload("W2-NA-01", "Navarre_scale", "navarra")
        build_repo(self.root, {"navarra": fragment_payload("navarra", [self.ticket])})
        (self.root / ".gitignore").write_text("_target/\n", encoding="utf-8")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "base")

    def tearDown(self) -> None:
        subprocess.run(["git", "worktree", "prune"], cwd=self.root, capture_output=True)
        self._tmp.cleanup()


class PoolTest(RealGitTestCase):
    def test_pool_init_idempotente_con_t3_falso(self) -> None:
        log = self.base / "t3.log"
        fake = self.base / "t3"
        fake.write_text(f"#!/bin/sh\necho \"$@\" >> {log}\necho '{{\"id\":\"p\"}}'\n", encoding="utf-8")
        fake.chmod(0o755)
        pool = ws.WorktreePool(self.root, self.base / "quod-pool", size=3, t3=(str(fake),))
        done, problems = pool.init()
        self.assertEqual(
            (done, problems), ([f"{ws.POOL_PREFIX}01", f"{ws.POOL_PREFIX}02", f"{ws.POOL_PREFIX}03"], [])
        )
        lines = log.read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 3)
        self.assertIn("project add", lines[0])
        self.assertIn("--title quod-pool-01", lines[0])
        done, problems = pool.init()
        self.assertEqual((done, problems), ([], []))
        self.assertEqual(len(log.read_text(encoding="utf-8").splitlines()), 3, "no registra dos veces")
        names = [f"{ws.POOL_PREFIX}{index:02d}" for index in (1, 2, 3)]
        self.assertEqual(pool.names(), names)
        # Asignar echa la rama desde el target; devolver deja el worktree desacoplado y limpio.
        ok, error = pool.assign(names[0], "wave-2c/W2-NA-01/coder", "main")
        self.assertTrue(ok, error)
        path = pool.path_of(names[0])
        self.assertEqual(git(path, "branch", "--show-current"), "wave-2c/W2-NA-01/coder")
        (path / "basura.txt").write_text("x", encoding="utf-8")
        pool.release(names[0])
        self.assertEqual(git(path, "branch", "--show-current"), "")
        self.assertFalse((path / "basura.txt").exists())

    def test_default_pool_dir_al_lado_del_repo(self) -> None:
        self.assertEqual(ws.default_pool_dir(self.root), self.base / "quod-pool")


class GitMergerTest(RealGitTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.pool = ws.WorktreePool(self.root, self.base / "quod-pool", size=2, mode="t3-worktree")
        self.pool.init()
        self.scripts: list[list[str]] = []

        def run(argv, cwd, stdin=None, env=None):
            argv = list(argv)
            if argv[:1] == [sys.executable] or tuple(argv) == ws.SMOKE_COMMAND:
                self.scripts.append(argv)
                return CR(0, "ok")
            return rq.run_command(argv, cwd, stdin, env)

        self.merger = ws.GitMerger(
            self.root, self.pool, run=run, log=lambda _m: None,
            verify=lambda *a, **k: (True, ""),
            cross=lambda *a, **k: {"ok": True},
            closure=lambda worktree, ticket: [],
        )

    def branch(self, name: str, path: str, text: str) -> None:
        git(self.root, "switch", "-q", "-c", name, "main")
        (self.root / path).write_text(text, encoding="utf-8")
        git(self.root, "commit", "-q", "-am", f"entrega {name}")
        git(self.root, "switch", "-q", "main")

    def slot(self) -> str:
        """La primera plaza del pool de este checkout (`wt-st-01` por defecto)."""
        return self.pool.names()[0]

    def unit(self) -> ws.MergeUnit:
        tasks = [
            ws.Task(id="W2-NA-01:coder", role="coder", ticket="W2-NA-01", ccaa="navarra",
                    phase="P4", branch="wave-2c/W2-NA-01/coder", target_branch="main", state="MERGING"),
            ws.Task(id="W2-NA-01:oracle", role="oracle", ticket="W2-NA-01", ccaa="navarra",
                    phase="P4", branch="wave-2c/W2-NA-01/oracle", target_branch="main", state="MERGING"),
        ]
        return ws.MergeUnit("W2-NA-01@main", tasks)

    def test_fusiona_ticket_y_avanza_el_target(self) -> None:
        self.branch("wave-2c/W2-NA-01/coder", self.ticket["target_file"], "código\n")
        self.branch("wave-2c/W2-NA-01/oracle", self.ticket["oracle_test_file"], "oracle\n")
        before = git(self.root, "rev-parse", "main")
        result = self.merger.merge(self.unit(), self.slot())
        self.assertEqual(result.status, "merged", result.error)
        self.assertNotEqual(git(self.root, "rev-parse", "main"), before)
        self.assertEqual((self.root / self.ticket["target_file"]).read_text(encoding="utf-8"), "código\n")
        ran = [" ".join(argv[1:2]) for argv in self.scripts if argv[0] == sys.executable]
        self.assertIn("scripts/check_boundaries.py", ran)
        self.assertIn("scripts/integrate_wave2.py", ran)
        # Registra en clerk.toml el módulo que acaba de entrar, antes de integrar y de las puertas.
        self.assertIn("scripts/wire_wave2.py", ran)
        self.assertLess(ran.index("scripts/wire_wave2.py"), ran.index("scripts/integrate_wave2.py"))
        wire = next(argv for argv in self.scripts if argv[1:2] == ["scripts/wire_wave2.py"])
        self.assertEqual(wire[2:], ["navarra", "--register-existing"])
        self.assertIn("scripts/generate_symbol_index.py", ran)
        self.assertIn("scripts/check_contracts.py", ran)
        self.assertLess(ran.index("scripts/integrate_wave2.py"), ran.index("scripts/check_boundaries.py"))
        self.assertLess(ran.index("scripts/integrate_wave2.py"), ran.index("scripts/check_contracts.py"))

    def merge_con_integracion_que_escribe(self, fail_commit: bool):
        """Fusión real en la que `integrate_wave2.py` deja un cambio sin commitear (COVERAGE)."""
        self.branch("wave-2c/W2-NA-01/coder", self.ticket["target_file"], "código\n")
        self.branch("wave-2c/W2-NA-01/oracle", self.ticket["oracle_test_file"], "oracle\n")
        inner = self.merger.run

        def run(argv, cwd, stdin=None, env=None):
            argv = list(argv)
            if argv[1:2] == ["scripts/integrate_wave2.py"]:
                (Path(cwd) / "docs").mkdir(exist_ok=True)
                (Path(cwd) / "docs" / "COVERAGE.md").write_text("| W2-NA-01 | `contrastado` |\n", encoding="utf-8")
                return CR(0, "ok")
            if fail_commit and argv[:2] == ["git", "commit"]:
                return CR(1, "fatal: Unable to create '.git/index.lock': File exists")
            return inner(argv, cwd, stdin, env)

        self.merger.run = run
        before = git(self.root, "rev-parse", "main")
        return before, self.merger.merge(self.unit(), self.slot())

    def test_fallo_de_commit_no_avanza_el_target_y_se_reintenta(self) -> None:
        before, result = self.merge_con_integracion_que_escribe(fail_commit=True)
        self.assertEqual(result.status, "retry")
        self.assertTrue(result.infra, "reintento acotado por MAX_INFRA_RETRIES, sin gastar intento al agente")
        self.assertIn("commit de la integración", result.error)
        self.assertEqual(result.merged_sha, "")
        self.assertEqual(git(self.root, "rev-parse", "main"), before, "el target no se mueve")

    def test_commit_correcto_guarda_la_integracion_y_avanza(self) -> None:
        before, result = self.merge_con_integracion_que_escribe(fail_commit=False)
        self.assertEqual(result.status, "merged", result.error)
        self.assertNotEqual(git(self.root, "rev-parse", "main"), before)
        self.assertIn("contrastado", git(self.root, "show", "main:docs/COVERAGE.md"))

    def test_commit_all_distingue_nada_que_guardar_de_commit_fallido(self) -> None:
        cwd = self.pool.path_of(self.slot())
        self.assertFalse(self.merger.commit_all(cwd, "vacío"), "nada que guardar")
        self.assertEqual(self.merger.dirty(cwd), "", "y el worktree está limpio: no es un fallo")
        (cwd / "nuevo.txt").write_text("x", encoding="utf-8")
        inner = self.merger.run
        self.merger.run = lambda argv, c, stdin=None, env=None: (
            CR(1, "boom") if list(argv)[:2] == ["git", "commit"] else inner(argv, c, stdin, env)
        )
        self.assertFalse(self.merger.commit_all(cwd, "falla"))
        self.assertIn("nuevo.txt", self.merger.dirty(cwd), "commit fallido: el worktree sigue sucio")

    def auditor_unit(self) -> ws.MergeUnit:
        task = ws.Task(id="W2-NA-01:auditor", role="auditor", ticket="W2-NA-01", ccaa="navarra", phase="F2",
                       branch="wave-2c/W2-NA-01/auditor", target_branch="main", state="MERGING")
        return ws.MergeUnit("W2-NA-01:auditor", [task])

    def test_fusionar_un_auditor_aprobado_pide_pasar_a_auditado(self) -> None:
        self.branch("wave-2c/W2-NA-01/auditor", self.ticket["target_file"], "auditado\n")
        result = self.merger.merge(self.auditor_unit(), self.slot())
        self.assertEqual(result.status, "merged", result.error)
        integrate = [argv[1:] for argv in self.scripts if argv[1:2] == ["scripts/integrate_wave2.py"]]
        self.assertEqual(integrate, [["scripts/integrate_wave2.py", "--audited", "W2-NA-01"]])

    def test_un_auditor_rechazado_no_promueve_nada(self) -> None:
        self.branch("wave-2c/W2-NA-01/auditor", self.ticket["target_file"], "auditado\n")
        self.merger.closure = lambda worktree, ticket: ["duda con `needs_adr` (auditor): x"]
        result = self.merger.merge(self.auditor_unit(), self.slot())
        self.assertEqual(result.status, "escalate")
        self.assertFalse([argv for argv in self.scripts if argv[1:2] == ["scripts/integrate_wave2.py"]])

    def test_puerta_roja_tras_integrar_no_mueve_el_target(self) -> None:
        self.branch("wave-2c/W2-NA-01/coder", self.ticket["target_file"], "código\n")
        self.branch("wave-2c/W2-NA-01/oracle", self.ticket["oracle_test_file"], "oracle\n")
        before = git(self.root, "rev-parse", "main")
        inner = self.merger.run

        def run(argv, cwd, stdin=None, env=None):
            if list(argv)[1:2] == ["scripts/check_contracts.py"]:
                return CR(1, "- [W2-NA-01] consume X.y que no produce nadie")
            return inner(argv, cwd, stdin, env)

        self.merger.run = run
        result = self.merger.merge(self.unit(), self.slot())
        self.assertEqual(result.status, "verify_failed")
        self.assertIn("check_contracts", result.error)
        self.assertEqual(git(self.root, "rev-parse", "main"), before)

    def test_rebase_en_conflicto(self) -> None:
        self.branch("wave-2c/W2-NA-01/coder", self.ticket["target_file"], "código del coder\n")
        self.branch("wave-2c/W2-NA-01/oracle", self.ticket["oracle_test_file"], "oracle\n")
        (self.root / self.ticket["target_file"]).write_text("otra cosa en main\n", encoding="utf-8")
        git(self.root, "commit", "-q", "-am", "main se mueve")
        result = self.merger.merge(self.unit(), self.slot())
        self.assertEqual(result.status, "rebase_failed")
        self.assertEqual(result.failed, ["W2-NA-01:coder"])

    def test_feedback_del_oracle_aislado(self) -> None:
        typed = rq.build_ticket(self.ticket, {"path": "docs/wave2_backlog/navarra.json"})
        unit = self.unit()
        verdict = rq.Verdict(coder=["falla tu módulo"], oracle=[])
        self.assertEqual(set(self.merger._feedback(typed, unit, verdict)), {"W2-NA-01:coder"})
        verdict = rq.Verdict(oracle=[f"tu caso 3 diverge de {self.ticket['target_file']}"])
        feedback = self.merger._feedback(typed, unit, verdict)
        self.assertNotIn(self.ticket["target_file"], feedback["W2-NA-01:oracle"])

    def test_cruce_sin_informe_devuelve_retry_de_infraestructura(self) -> None:
        coder = ws.Task(
            id="W2-NA-01:coder", role="coder", ticket="W2-NA-01", ccaa="navarra",
            branch="wave-2c/W2-NA-01/coder", target_branch="main", state="VERIFYING",
        )
        oracle = ws.Task(
            id="W2-NA-01:oracle", role="oracle", ticket="W2-NA-01", ccaa="navarra",
            branch="wave-2c/W2-NA-01/oracle", target_branch="main", state="VERIFYING",
        )
        unit = ws.MergeUnit("W2-NA-01@main", [coder, oracle])
        typed = self.merger._ticket(self.root, unit)
        self.merger.cross = lambda *_a, **_kw: None
        result = self.merger._ticket_unit(unit, self.root, "main", "HEAD", typed, {})
        self.assertEqual(result.status, "retry")
        self.assertTrue(result.infra)
        self.assertEqual(result.feedback, {})


class RegistroDeModulosTest(RealGitTestCase):
    """El registro en `clerk.toml` no se pierde al avanzar el target (`ip_2026` y oleadas estatales).

    Caso real: la rama del Coder nació **antes** de cablear su fragmento, así que el módulo entra con
    la fusión y no con un esqueleto previo. Si el registro falla o no se hace, el target no puede
    moverse (quedaría un módulo huérfano que rompe `clerk` y `check_repo.py`) y el fallo es de
    infraestructura, no del Coder.
    """

    CLERK_TOML = """[project]
name = "quod"
include_dirs = ["src"]
default_targets = ["ccaa_2026"]

[[target]]
name = "ccaa_2026"
modules = []
tests = ["src/ccaa/tests/"]
backends = ["ocaml", "python", "c"]
"""

    def setUp(self) -> None:
        super().setUp()
        self.estate = state_ticket_payload("W5-IP-02", "Ip_taxable_base", "ip_itsgf", area="ip", wave="5")
        build_repo(
            self.root,
            {"ip_itsgf": state_fragment_payload("ip_itsgf", [self.estate], wave="5")},
            fragment_dir="docs/wave5_backlog",
        )
        (self.root / "clerk.toml").write_text(self.CLERK_TOML, encoding="utf-8")
        # El módulo entra con la rama del Coder: no hay esqueleto previo ni target `ip_2026`.
        (self.root / self.estate["target_file"]).unlink()
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "fragmento estatal y clerk sin ip_2026")
        self.pool = ws.WorktreePool(self.root, self.base / "quod-pool", size=2, mode="t3-worktree")
        self.pool.init()
        self.scripts: list[list[str]] = []

    def slot(self) -> str:
        return self.pool.names()[0]

    def branch(self) -> str:
        """La entrega del Coder: añade el módulo desde cero (no había esqueleto)."""
        name = "wave-2c/W5-IP-02/coder"
        git(self.root, "switch", "-q", "-c", name, "main")
        module = self.root / self.estate["target_file"]
        module.parent.mkdir(parents=True, exist_ok=True)
        module.write_text("> Module Ip_taxable_base\n\nmódulo del Coder\n", encoding="utf-8")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "entrega del Coder")
        git(self.root, "switch", "-q", "main")
        return name

    def unit(self) -> ws.MergeUnit:
        task = ws.Task(
            id="W5-IP-02:coder", role="coder", ticket="W5-IP-02", phase="P4",
            branch="wave-2c/W5-IP-02/coder", target_branch="main", state="MERGING",
        )
        return ws.MergeUnit("W5-IP-02@main", [task])

    def merger(self, *, register: bool = True, wire_code: int = 0) -> ws.GitMerger:
        """`GitMerger` con el registro de verdad (en proceso) y el resto de scripts simulados."""

        def run(argv, cwd, stdin=None, env=None):
            argv = list(argv)
            if argv[:1] == [sys.executable] or tuple(argv) == ws.SMOKE_COMMAND:
                self.scripts.append(argv)
                if argv[1:2] == ["scripts/wire_wave2.py"]:
                    if wire_code:
                        return CR(wire_code, "fatal: no se puede leer el fragmento")
                    if register:
                        _actions, problems = ww.register_existing(Path(cwd), argv[2])
                        return CR(1 if problems else 0, "\n".join(problems))
                    return CR(0, "sin nada que registrar.")
                return CR(0, "ok")
            return rq.run_command(argv, cwd, stdin, env)

        return ws.GitMerger(
            self.root, self.pool, run=run, log=lambda _m: None,
            verify=lambda *a, **k: (True, ""),
            cross=lambda *a, **k: {"ok": True},
            closure=lambda worktree, ticket: [],
        )

    def test_el_registro_estatal_entra_aunque_la_tarea_no_traiga_ccaa(self) -> None:
        """`ip_2026`: el slug del fragmento sale del backlog del ticket, no de la tarea."""
        self.branch()
        result = self.merger().merge(self.unit(), self.slot())
        self.assertEqual(result.status, "merged", result.error)
        wire = next(argv for argv in self.scripts if argv[1:2] == ["scripts/wire_wave2.py"])
        self.assertEqual(wire[2:], ["ip_itsgf", "--register-existing"])
        clerk = git(self.root, "show", "main:clerk.toml")
        self.assertIn('name = "ip_2026"', clerk, "el target del área se crea al registrar")
        self.assertIn('"Ip_taxable_base"', clerk)
        self.assertTrue(clerk.count('"Ip_taxable_base"') == 1, "una sola vez")
        self.assertIn("> Module Ip_taxable_base", git(self.root, "show", "main:" + self.estate["target_file"]))

    def test_sin_registro_no_avanza_el_target_y_es_infra(self) -> None:
        self.branch()
        before = git(self.root, "rev-parse", "main")
        result = self.merger(register=False).merge(self.unit(), self.slot())
        self.assertEqual(result.status, "retry", result.error)
        self.assertTrue(result.infra, "no gasta intento del Coder ni escala su rama")
        self.assertEqual(result.feedback, {})
        self.assertIn("sin registrar", result.error)
        self.assertIn("Ip_taxable_base", result.error)
        self.assertEqual(git(self.root, "rev-parse", "main"), before, "el target no se mueve")
        self.assertNotIn('"Ip_taxable_base"', git(self.root, "show", "main:clerk.toml"))

    def test_el_fallo_del_registro_aborta_sin_culpar_al_coder(self) -> None:
        self.branch()
        before = git(self.root, "rev-parse", "main")
        result = self.merger(wire_code=1).merge(self.unit(), self.slot())
        self.assertEqual(result.status, "retry", result.error)
        self.assertTrue(result.infra)
        self.assertEqual(result.feedback, {})
        self.assertIn("registro de módulos", result.error)
        self.assertEqual(git(self.root, "rev-parse", "main"), before)
        # Las puertas caras ni se intentan: no se compila un árbol que no va a avanzar.
        ran = [argv[1:2] for argv in self.scripts]
        self.assertNotIn(["scripts/check_boundaries.py"], ran)
        self.assertNotIn(["scripts/integrate_wave2.py"], ran)

    def test_el_slug_sale_del_backlog_cuando_la_tarea_no_lo_trae(self) -> None:
        task = self.unit().tasks[0]
        self.assertEqual(ws.fragment_slug(self.root, task), "ip_itsgf")
        self.assertEqual(
            ws.register_existing_step(task, "ip_itsgf"),
            [("scripts/wire_wave2.py", "ip_itsgf", "--register-existing")],
        )
        self.assertEqual(ws.register_existing_step(ws.Task(id="suelta", role="general")), [], "sin ticket ni slug")


class PuertaDeLanzamientoTest(SchedulerTestCase):
    """`launch: false` y contrato bloqueado no generan tareas ni arrancan agentes (ADR 038 §17.10).

    La expansión y la ejecución leen la misma puerta que la cola y los prompts. Nada de esto lanza un
    agente: el runner es `MockPoolRunner` y el reloj es falso.
    """

    def repo(self, **overrides) -> None:
        tickets = [
            state_ticket_payload("W4-IS-01", "Lis_value_corrections", "sociedades"),
            state_ticket_payload("W4-IS-07", "Lis_taxable_base", "sociedades"),
        ]
        for ticket in tickets:
            ticket.update(overrides.get(ticket["id"], {}))
        build_repo(
            self.root,
            {"sociedades": state_fragment_payload("sociedades", tickets)},
            fragment_dir="docs/wave4_backlog",
        )

    def test_la_expansion_no_crea_tareas_del_ticket_no_lanzable(self) -> None:
        self.repo(
            **{
                "W4-IS-07": {
                    "launch": False,
                    "launch_gate": "No se lanza hasta la revisión personal",
                }
            }
        )
        gated: list[str] = []
        planner = ws.Task(id="F0-sociedades:planner", role="planner", ccaa="sociedades", phase="F0")
        created = ws.expand_planner(self.root, planner, [], "main", skipped_out=gated)
        ids = sorted(task.id for task in created)
        self.assertEqual(ids, ["W4-IS-01:coder", "W4-IS-01:oracle"])
        self.assertEqual(gated, ["W4-IS-07"])

    def test_la_expansion_no_crea_tareas_del_contrato_bloqueado(self) -> None:
        self.repo(
            **{
                "W4-IS-07": {
                    "contract_state": "bloqueado",
                    "scope_states": [
                        {"scope": "Lis_taxable_base", "state": "bloqueado", "blocked_by": ["D-1"]}
                    ],
                }
            }
        )
        gated: list[str] = []
        planner = ws.Task(id="F0-sociedades:planner", role="planner", ccaa="sociedades", phase="F0")
        created = ws.expand_planner(self.root, planner, [], "main", skipped_out=gated)
        self.assertNotIn("W4-IS-07:coder", [task.id for task in created])
        self.assertEqual(gated, ["W4-IS-07"])

    def test_la_expansion_sin_puerta_cerrada_crea_las_dos_tareas(self) -> None:
        self.repo()
        gated: list[str] = []
        planner = ws.Task(id="F0-sociedades:planner", role="planner", ccaa="sociedades", phase="F0")
        created = ws.expand_planner(self.root, planner, [], "main", skipped_out=gated)
        self.assertEqual(
            sorted(task.id for task in created),
            ["W4-IS-01:coder", "W4-IS-01:oracle", "W4-IS-07:coder", "W4-IS-07:oracle"],
        )
        self.assertEqual(gated, [])

    def test_tasks_seed_dice_que_el_ticket_no_es_lanzable(self) -> None:
        self.repo(
            **{
                "W4-IS-07": {
                    "launch": False,
                    "launch_gate": "No se lanza hasta la revisión personal",
                }
            }
        )
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rq.main(["--root", str(self.root), "tasks", "seed", "sociedades"])
        self.assertEqual(code, 0, err.getvalue())
        self.assertIn("no lanzables (`launch: false` o contrato bloqueado): W4-IS-07", out.getvalue())
        self.assertNotIn("W4-IS-07:coder", {task.id for task in self.store.load()})

    def test_la_cola_no_pone_en_ready_una_tarea_de_ticket_no_lanzable(self) -> None:
        self.repo(
            **{
                "W4-IS-07": {
                    "launch": False,
                    "launch_gate": "No se lanza hasta la revisión personal",
                }
            }
        )
        self.add(self.coder("W4-IS-07", ccaa="sociedades", target_branch="main"))
        scheduler = self.make(max_workers=2)
        snapshot = self.cycles(scheduler, 3)
        self.assertEqual(self.runner.started, [])
        self.assertEqual([task.state for task in snapshot], ["READY"])

    def test_launch_se_niega_y_escala_si_se_llega_con_la_puerta_cerrada(self) -> None:
        self.repo(
            **{
                "W4-IS-07": {
                    "contract_state": "bloqueado",
                    "scope_states": [
                        {"scope": "Lis_taxable_base", "state": "bloqueado", "blocked_by": ["D-1"]}
                    ],
                }
            }
        )
        scheduler = self.make(max_workers=2)
        task = self.coder("W4-IS-07", ccaa="sociedades", target_branch="main")
        self.assertFalse(scheduler.launch(task, [task]))
        self.assertEqual(self.runner.started, [])
        self.assertEqual(scheduler.pool.busy() if hasattr(scheduler.pool, "busy") else 0, 0)

    def test_un_ticket_sin_puerta_cerrada_se_lanza_como_siempre(self) -> None:
        self.repo()
        scheduler = self.make(max_workers=2)
        task = self.coder("W4-IS-01", ccaa="sociedades", target_branch="main")
        self.assertTrue(scheduler.launch(task, [task]))
        self.assertEqual(len(self.runner.started), 1)

    def test_un_ticket_que_no_esta_en_ningun_fragmento_no_se_lanza(self) -> None:
        """La puerta no se puede leer → se cierra: la ausencia del ticket no es un permiso."""
        self.repo()
        scheduler = self.make(max_workers=2)
        task = self.coder("W4-IS-99", ccaa="sociedades", target_branch="main")
        self.assertIn("no está en docs/wave*_backlog", scheduler.launch_gate(task))
        self.assertFalse(scheduler.launch(task, [task]))
        self.assertEqual(self.runner.started, [])
        self.assertEqual(task.state, "ESCALATED")

    def test_la_puerta_cerrada_por_falta_de_fragmento_tambien_sale_de_la_lista(self) -> None:
        """Ni `launchable()` ni el ciclo arrancan el proceso de un ticket que no se localiza."""
        self.repo()
        self.add(self.coder("W4-IS-99", ccaa="sociedades", target_branch="main"))
        scheduler = self.make(max_workers=2)
        snapshot = self.cycles(scheduler, 3)
        self.assertEqual(self.runner.started, [])
        self.assertEqual([task.state for task in snapshot], ["READY"])

    def test_una_tarea_sin_ticket_no_pasa_por_la_puerta(self) -> None:
        """Mantenimiento y rol `general` no tienen fragmento que consultar: la puerta no los toca."""
        self.repo()
        scheduler = self.make(max_workers=2)
        task = ws.Task(id="p4-sin-ticket", role="general", brief="Haz X.", state="READY", phase="P4")
        self.assertEqual(scheduler.launch_gate(task), "")



class GeneralRoleTest(unittest.TestCase):
    """Rol `general`: tarea de mantenimiento P4 sin ticket, con `brief` y contrato por `files_owned`."""

    def test_prompt_lleva_el_brief_y_sus_ficheros(self):
        task = ws.Task(id="p4-x", role="general", brief="Haz X.", files_owned=["docs/GLOSSARY.md"], state="READY")
        self.assertEqual(ws.task_problems(task), [])
        prompt = ws.build_prompt(Path("."), task, Path("/tmp/wt"))
        self.assertIn("Haz X.", prompt)
        self.assertIn("docs/GLOSSARY.md", prompt)

    def test_sin_brief_falla(self):
        with self.assertRaises(RuntimeError):
            ws.build_prompt(Path("."), ws.Task(id="p4-y", role="general"), None)

    def test_scope_por_files_owned_con_glob(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*argv):
                subprocess.run(["git", *argv], cwd=repo, check=True, capture_output=True)
            git("init", "-q", "-b", "main")
            git("config", "user.email", "t@example.invalid"); git("config", "user.name", "t")
            (repo / "a.txt").write_text("a\n"); git("add", "."); git("commit", "-qm", "base")
            git("switch", "-qc", "p4")
            (repo / "tests" / "fuzzing").mkdir(parents=True)
            (repo / "tests" / "fuzzing" / "t.py").write_text("x\n")
            git("add", "."); git("commit", "-qm", "ok")
            merger = ws.GitMerger(repo, pool=None, log=lambda _m: None)
            task = ws.Task(id="p4-z", role="general", branch="p4", files_owned=["tests/fuzzing/**"])
            self.assertEqual(merger.general_scope(repo, task, "main"), "")
            (repo / "a.txt").write_text("b\n"); git("commit", "-qam", "fuera")
            self.assertIn("a.txt", merger.general_scope(repo, task, "main"))


class PlannerBranchNamespaceTest(unittest.TestCase):
    """La rama del Planner no puede colgar de la rama de territorio (`wave-2c/<ccaa>` ya existe)."""

    def test_rama_del_planner_fuera_del_espacio_del_territorio(self):
        import argparse
        args = argparse.Namespace(json=None, planner="navarra", ticket=None, target=None, base="main",
                                  priority=None, roles=None, phase=None, depends_on=None)
        (task,) = ws.make_task_from_args(args, ws._TaskList([], 0))
        territory = ws.target_for("navarra", "F0", "main")
        self.assertFalse(task.branch.startswith(territory + "/"), task.branch)


class AuditFixLoopTest(SchedulerTestCase):
    """Rechazo corregible del auditor → tarea de corrección del Coder → reauditoría (§5.7)."""

    def setUp(self) -> None:
        super().setUp()
        path = self.root / "docs" / "wave2_backlog" / "navarra.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(fragment_payload("navarra", [ticket_payload("W2-NA-01", "Navarre_scale", "navarra")])), encoding="utf-8")

    def auditor(self, **kwargs) -> ws.Task:
        values = dict(id="W2-NA-01:auditor", role="auditor", ticket="W2-NA-01", ccaa="navarra",
                      phase="F2", priority=3, state="VERIFYING", target_branch="wave-2c/navarra",
                      branch="wave-2c/W2-NA-01/auditor",
                      files_owned=["docs/ticket_reports/W2-NA-01__auditor.json"])
        values.update(kwargs)
        return ws.Task(**values)

    def test_rechazo_corregible_crea_fix_y_reauditoria(self) -> None:
        self.add(self.auditor())
        result = ws.MergeResult("audit_fix", "el auditor rechaza: duda alta",
                                feedback={"W2-NA-01:auditor": "- [alta] art. 1: redondeo doble"})
        scheduler = self.make(merger=FakeMerger([result]))
        self.assertTrue(scheduler.merge_step())
        fix, auditor = self.task("W2-NA-01:fix1"), self.task("W2-NA-01:auditor")
        self.assertEqual((fix.role, fix.state, fix.target_branch), ("coder", "READY", "wave-2c/navarra"))
        self.assertIn("redondeo doble", fix.feedback)
        self.assertNotIn("docs/ticket_reports/W2-NA-01__oracle.json", fix.files_owned)
        self.assertEqual((auditor.state, auditor.depends_on), ("BLOCKED", ["W2-NA-01:fix1"]))
        self.assertEqual(auditor.branch, "wave-2c/W2-NA-01/auditor-r2")

    def test_tope_de_rondas_escala(self) -> None:
        self.add(self.auditor(), self.coder("W2-NA-01", id="W2-NA-01:fix1", state="MERGED"),
                 self.coder("W2-NA-01", id="W2-NA-01:fix2", state="MERGED"))
        result = ws.MergeResult("audit_fix", "el auditor rechaza", feedback={"W2-NA-01:auditor": "- x"})
        scheduler = self.make(merger=FakeMerger([result]))
        scheduler.merge_step()
        self.assertEqual(self.task("W2-NA-01:auditor").state, "ESCALATED")

    def test_audit_findings_separa_adr_de_corregibles(self) -> None:
        report = self.root / "docs" / "ticket_reports" / "W2-NA-01__auditor.json"
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps({"open_doubts": [
            {"article": "1", "severity": "alta", "needs_adr": False, "summary": "texto incompleto"},
            {"article": "2", "severity": "media", "needs_adr": True, "summary": "lectura dudosa"},
            {"article": "3", "severity": "baja", "needs_adr": False, "summary": "estilo"},
        ], "checks_run": [{"command": "clerk test", "status": "fail"}]}), encoding="utf-8")
        adr, fixable = ws.audit_findings(self.root, "W2-NA-01")
        self.assertEqual(len(adr), 1)
        self.assertEqual(len(fixable), 2)
        self.assertIn("texto incompleto", fixable[0])


class PlannerGateTest(SchedulerTestCase):
    def test_fragmento_en_rojo_vuelve_al_planner(self) -> None:
        planner = ws.Task(id="F0-navarra:planner", role="planner", ccaa="navarra", phase="F0",
                          priority=0, state="READY", target_branch="wave-2c/navarra",
                          branch="wave-2c/F0-navarra/planner")
        self.add(planner)
        scheduler = self.make(planner_check=lambda task: ["W2-NA-01: sin catala_metadata_sha256"])
        scheduler.cycle()
        thread = self.task(planner.id).thread_id
        self.git.delivered.add(planner.branch)
        self.runner.script[thread] = [ws.ThreadStatus(state="done")]
        scheduler.cycle()
        task = self.task(planner.id)
        self.assertNotEqual(task.state, "REVIEW_OPUS")
        self.assertIn("catala_metadata_sha256", task.feedback)
        self.assertEqual(task.attempts, 1)


class FuzzShellTest(unittest.TestCase):
    def test_compila_python_antes_de_pytest(self):
        shell = ws.FUZZ_SHELL
        self.assertIn("clerk build", shell)
        self.assertLess(shell.index("clerk build"), shell.index("pytest"))
        self.assertIn("QUOD_FUZZ_PROFILE=fast", shell)
        self.assertIn("-n auto", shell)


class ClerkErrorsTest(unittest.TestCase):
    def test_compacta_las_cajas_de_clerk(self) -> None:
        text = (
            "┌─[ERROR]─\n│\n│  Variable name \"x\" already used\n│\n│ First use:\n"
            "├─➤ src/a.catala_en.md:35.12-39:\n│    │\n"
            "┌─[ERROR]─\n│\n│  Variable name \"x\" already used\n│\n│ First use:\n"
            "├─➤ src/a.catala_en.md:35.12-39:\n"
            "┌─[ERROR]─\n│\n│  Unknown type \"T\": no declaration\n│\n├─➤ src/b.catala_en.md:40.34-56:\n"
        )
        self.assertEqual(
            ws.clerk_errors(text),
            '- src/a.catala_en.md:35.12-39: Variable name "x" already used\n'
            '- src/b.catala_en.md:40.34-56: Unknown type "T": no declaration',
        )


class PlannerPromptTest(unittest.TestCase):
    """El prompt del Planner lleva el encargo (`brief`) y el feedback de los reintentos."""

    def test_brief_y_feedback(self) -> None:
        task = ws.Task(id="R-la_rioja:planner", role="planner", ccaa="la_rioja", phase=ws.REFREEZE_PHASE,
                       brief="Recongela W2-LR-13 (ADR 009 §6).", feedback="- f.md:1.1: Unknown type")
        with mock.patch.object(ws.orchestrate_wave2, "build_planner_prompt", return_value="BASE"), \
             mock.patch.object(ws, "known_ccaa", return_value={"la_rioja"}):
            prompt = ws.build_prompt(Path("."), task, None)
        self.assertIn("ADR 009 §6", prompt)
        self.assertIn("Unknown type", prompt)

    def test_fase_refreeze_es_valida(self) -> None:
        task = ws.Task(id="R-la_rioja:planner", role="planner", ccaa="la_rioja", phase=ws.REFREEZE_PHASE,
                       branch="wave-2c/R-la_rioja/planner", state="READY")
        self.assertFalse([p for p in ws.task_problems(task) if "fase" in p])

    def test_recongelado_no_expande(self) -> None:
        task = ws.Task(id="R-la_rioja:planner", role="planner", ccaa="la_rioja", phase=ws.REFREEZE_PHASE)
        self.assertEqual(ws.expand_planner(Path("/nonexistent"), task, [], "main"), [])


class PrioridadesTest(SchedulerTestCase):
    """P0 fix/rebase/planner → P1 auditor y fuzz → P2 Coder/Oracle nuevos (sin inanición de auditorías)."""

    def auditor(self, ticket: str, **kwargs) -> ws.Task:
        values = dict(id=f"{ticket}:auditor", role="auditor", ticket=ticket, ccaa="navarra", phase="F2",
                      priority=ws.PRIORITY_AUDIT, state="READY", branch=f"wave-2c/{ticket}/auditor",
                      target_branch="wave-2c/navarra")
        values.update(kwargs)
        return ws.Task(**values)

    def test_constantes_del_orden(self) -> None:
        self.assertLess(ws.PRIORITY_FIX, ws.PRIORITY_AUDIT)
        self.assertLess(ws.PRIORITY_AUDIT, ws.DEFAULT_F1_PRIORITY)
        self.assertLess(ws.DEFAULT_F1_PRIORITY, ws.PRIORITY_BACKFILL)
        self.assertEqual((ws.PRIORITY_FIX, ws.PRIORITY_AUDIT, ws.DEFAULT_F1_PRIORITY), (0, 1, 2))

    def test_el_auditor_se_despacha_antes_que_un_coder_nuevo_aunque_este_sea_mas_antiguo(self) -> None:
        # Los Coder entran primero (seq menor): la cola continua de F1 no puede retrasar la auditoría.
        self.add(*(self.coder(f"W2-NA-{n:02d}", priority=ws.DEFAULT_F1_PRIORITY) for n in range(1, 6)))
        self.add(self.auditor("W2-NA-07"))
        scheduler = self.make(max_workers=1)
        order = [task.id for task in scheduler.launchable(self.store.load())]
        self.assertEqual(order[0], "W2-NA-07:auditor")
        self.assertEqual(order[1:], [f"W2-NA-{n:02d}:coder" for n in range(1, 6)])
        scheduler.cycle()
        self.assertEqual(self.task("W2-NA-07:auditor").state, "RUNNING")
        self.assertEqual(sum(1 for t in self.store.load() if t.state == "RUNNING"), 1)

    def test_fix_y_rebase_van_antes_que_auditor_y_coder(self) -> None:
        self.add(
            self.coder("W2-NA-01", priority=ws.DEFAULT_F1_PRIORITY),
            self.auditor("W2-NA-02"),
            self.coder("W2-NA-03", priority=ws.PRIORITY_FIX, id="W2-NA-03:fix1"),
            self.coder("W2-NA-04", rebase_only=True, priority=ws.DEFAULT_F1_PRIORITY),
            ws.Task(id="F0-navarra:planner", role="planner", ccaa="navarra", phase="F0",
                    priority=ws.PRIORITY_FIX, state="READY", target_branch="wave-2c/navarra",
                    branch="wave-2c/F0-navarra/planner"),
        )
        order = [task.id for task in self.make().launchable(self.store.load())]
        # P0 por FIFO (`seq`): fix, rebase y planner; después el auditor (P1) y por fin el Coder (P2).
        self.assertEqual(
            order,
            ["W2-NA-03:fix1", "W2-NA-04:coder", "F0-navarra:planner", "W2-NA-02:auditor", "W2-NA-01:coder"],
        )

    def test_priority_explicita_por_slug_se_respeta_en_f1(self) -> None:
        self.add(self.coder("W2-NA-01", priority=0), self.auditor("W2-NA-02"))
        order = [task.id for task in self.make().launchable(self.store.load())]
        self.assertEqual(order, ["W2-NA-01:coder", "W2-NA-02:auditor"])

    def test_followups_f2_f3_son_p1_y_el_f1_por_defecto_p2(self) -> None:
        unit = ws.MergeUnit("W2-NA-01@main", [self.coder("W2-NA-01", target_branch="main")])
        auditor, fuzz = ws.followups_for(unit, [])
        self.assertEqual((auditor.priority, fuzz.priority), (ws.PRIORITY_AUDIT, ws.PRIORITY_AUDIT))
        self.assertEqual(ws.PHASE_PRIORITY["F1"], ws.DEFAULT_F1_PRIORITY)

    def test_correccion_del_auditor_nace_p0(self) -> None:
        self.add(self.auditor("W2-NA-01", state="VERIFYING"))
        merger = FakeMerger([ws.MergeResult("audit_fix", "rechazo", feedback={"W2-NA-01:auditor": "arregla X"})])
        scheduler = self.make(merger=merger)
        self.assertTrue(scheduler.merge_step())
        fix = self.task("W2-NA-01:fix1")
        self.assertEqual((fix.role, fix.priority), ("coder", ws.PRIORITY_FIX))


class GuardaDeDiscoTest(SchedulerTestCase):
    def usage(self, free_gb: float, total_gb: float = 100.0):
        gib = 1024**3
        self.reading = (int(total_gb * gib), 0, int(free_gb * gib))
        return lambda path: self.reading

    def auditor(self, ticket: str) -> ws.Task:
        return ws.Task(id=f"{ticket}:auditor", role="auditor", ticket=ticket, ccaa="navarra", phase="F2",
                       priority=ws.PRIORITY_AUDIT, state="READY", branch=f"wave-2c/{ticket}/auditor",
                       target_branch="wave-2c/navarra")

    def test_con_poco_disco_no_se_lanzan_f1_pero_si_auditor_y_fix(self) -> None:
        self.add(self.coder("W2-NA-01"), self.coder("W2-NA-02", id="W2-NA-02:fix1", priority=0, phase="F2"),
                 self.auditor("W2-NA-03"))
        scheduler = self.make(disk_usage=self.usage(free_gb=5.0, total_gb=100.0))
        self.cycles(scheduler, 6)
        self.assertEqual(self.task("W2-NA-01:coder").state, "READY", "F1 nuevo: frenado por el disco")
        self.assertEqual(self.task("W2-NA-03:auditor").state, "RUNNING")
        self.assertEqual(self.task("W2-NA-02:fix1").state, "RUNNING")
        self.assertTrue(scheduler.disk_low)
        avisos = [line for line in self.logs if "AVISO disco" in line]
        self.assertEqual(len(avisos), 1, "un aviso claro al cruzar el umbral, no uno por ciclo")
        self.assertIn("5.0 GB", avisos[0])
        self.assertTrue(scheduler.status_payload(self.store.load())["disk"]["low"])

    def test_al_recuperar_espacio_se_reanuda_f1(self) -> None:
        self.add(self.coder("W2-NA-01"))
        scheduler = self.make(disk_usage=self.usage(free_gb=3.0))
        self.cycles(scheduler, 3)
        self.assertEqual(self.task("W2-NA-01:coder").state, "READY")
        self.usage(free_gb=60.0)  # el lambda anterior lee `self.reading`
        self.cycles(scheduler, 3)
        self.assertEqual(self.task("W2-NA-01:coder").state, "RUNNING")
        self.assertFalse(scheduler.disk_low)
        self.assertTrue(any("disco recuperado" in line for line in self.logs))

    def test_umbral_por_porcentaje_o_por_gb_y_cero_lo_desactiva(self) -> None:
        # 20 GB libres de 100 → 20 %: pasa el 10 % y pasa los 10 GB.
        self.assertFalse(self.make(disk_usage=self.usage(20.0)).refresh_disk())
        # 8 GB de 100 (8 %): salta por porcentaje y por GB.
        self.assertTrue(self.make(disk_usage=self.usage(8.0)).refresh_disk())
        # 200 GB libres de 4000 (5 %): salta solo por porcentaje.
        self.assertTrue(self.make(disk_usage=self.usage(200.0, 4000.0)).refresh_disk())
        self.assertFalse(self.make(disk_usage=self.usage(200.0, 4000.0), min_free_pct=0).refresh_disk())
        # 9 GB libres de 20 (45 %): salta solo por GB.
        self.assertTrue(self.make(disk_usage=self.usage(9.0, 20.0)).refresh_disk())
        self.assertFalse(self.make(disk_usage=self.usage(9.0, 20.0), min_free_gb=0).refresh_disk())

    def test_un_disco_que_no_se_puede_medir_no_frena_a_nadie(self) -> None:
        def broken(path):
            raise OSError("sin acceso")

        self.add(self.coder("W2-NA-01"))
        scheduler = self.make(disk_usage=broken)
        self.cycles(scheduler, 3)
        self.assertEqual(self.task("W2-NA-01:coder").state, "RUNNING")
        self.assertFalse(scheduler.disk_low)


class GuardaDeMemoriaTest(SchedulerTestCase):
    """Límite de arranque por memoria: frena `F1` sin perder trabajo y se reanuda solo."""

    def probe(self, available_gb: float, total_gb: float = 64.0):
        """Sonda inyectable: el test fija la RAM disponible, no la de la máquina."""
        self.reading = (int(total_gb * 1024**3), 0, int(available_gb * 1024**3))
        return lambda: self.reading

    def auditor(self, ticket: str) -> ws.Task:
        return ws.Task(id=f"{ticket}:auditor", role="auditor", ticket=ticket, ccaa="navarra", phase="F2",
                       priority=ws.PRIORITY_AUDIT, state="READY", branch=f"wave-2c/{ticket}/auditor",
                       target_branch="wave-2c/navarra")

    def test_con_poca_ram_no_se_lanzan_f1_pero_si_auditor_y_fix(self) -> None:
        self.add(self.coder("W2-NA-01"), self.coder("W2-NA-02", id="W2-NA-02:fix1", priority=0, phase="F2"),
                 self.auditor("W2-NA-03"))
        scheduler = self.make(memory_usage=self.probe(available_gb=1.0))
        self.cycles(scheduler, 6)
        self.assertEqual(self.task("W2-NA-01:coder").state, "READY", "F1 nuevo: frenado por la memoria")
        self.assertEqual(self.task("W2-NA-03:auditor").state, "RUNNING")
        self.assertEqual(self.task("W2-NA-02:fix1").state, "RUNNING")
        self.assertTrue(scheduler.memory_low)
        avisos = [line for line in self.logs if "AVISO memoria" in line]
        self.assertEqual(len(avisos), 1, "un aviso claro al cruzar el umbral, no uno por ciclo")
        self.assertIn("1.0 GB", avisos[0])
        self.assertTrue(scheduler.status_payload(self.store.load())["memory"]["low"])

    def test_el_trabajo_frenado_se_conserva_y_se_reanuda(self) -> None:
        self.add(self.coder("W2-NA-01"))
        scheduler = self.make(memory_usage=self.probe(available_gb=1.0))
        self.cycles(scheduler, 3)
        task = self.task("W2-NA-01:coder")
        self.assertEqual((task.state, task.attempts, task.feedback), ("READY", 0, ""))
        self.assertEqual(self.runner.started, [], "no se arranca un agente con la máquina sin memoria")
        # El estado vive en el fichero de tareas: otro scheduler (o este tras reiniciar) la conserva.
        restarted = self.make(memory_usage=self.probe(available_gb=1.0))
        self.cycles(restarted, 2)
        self.assertEqual(self.task("W2-NA-01:coder").state, "READY", "la tarea no se pierde al reanudar")
        self.probe(available_gb=40.0)  # la máquina respira
        self.cycles(restarted, 2)
        self.assertEqual(self.task("W2-NA-01:coder").state, "RUNNING")
        self.assertFalse(restarted.memory_low)
        self.assertTrue(any("memoria recuperada" in line for line in self.logs))

    def test_umbral_por_porcentaje_o_por_gb_y_cero_lo_desactiva(self) -> None:
        # 40 GB de 64 (62 %) disponibles: pasa el 10 % y pasa los 4 GB.
        self.assertFalse(self.make(memory_usage=self.probe(40.0)).refresh_memory())
        # 5 GB de 64 (7,8 %): salta por porcentaje y por GB.
        self.assertTrue(self.make(memory_usage=self.probe(5.0)).refresh_memory())
        # 200 GB de 4000 (5 %): salta solo por porcentaje.
        self.assertTrue(self.make(memory_usage=self.probe(200.0, 4000.0)).refresh_memory())
        self.assertFalse(self.make(memory_usage=self.probe(200.0, 4000.0), min_free_mem_pct=0).refresh_memory())
        # 3 GB de 8 (37 %): salta solo por GB.
        self.assertTrue(self.make(memory_usage=self.probe(3.0, 8.0)).refresh_memory())
        self.assertFalse(self.make(memory_usage=self.probe(3.0, 8.0), min_free_mem_gb=0).refresh_memory())

    def test_una_medida_que_falla_no_frena_a_nadie(self) -> None:
        def broken():
            raise OSError("sin acceso")

        self.add(self.coder("W2-NA-01"))
        scheduler = self.make(memory_usage=broken)
        self.cycles(scheduler, 3)
        self.assertEqual(self.task("W2-NA-01:coder").state, "RUNNING", "sin medida no se bloquea la cola")
        self.assertFalse(scheduler.memory_low)
        self.assertFalse(scheduler.memory["measured"])
        self.assertTrue(any("no expone una medida fiable" in line for line in self.logs))
        self.assertFalse(self.make(memory_usage=lambda: None).refresh_memory())

    def test_el_estado_publica_la_medida(self) -> None:
        self.add(self.coder("W2-NA-01"))
        scheduler = self.make(memory_usage=self.probe(40.0, 64.0))
        self.cycles(scheduler, 2)
        memory = scheduler.status_payload(self.store.load())["memory"]
        self.assertEqual((memory["total_gb"], memory["free_gb"], memory["free_pct"]), (64.0, 40.0, 62.5))
        self.assertFalse(memory["low"])
        self.assertTrue(memory["measured"])


class LimpiezaTest(RealGitTestCase):
    """Limpieza segura de ramas de tareas fusionadas, con git de verdad."""

    def setUp(self) -> None:
        super().setUp()
        self.pool = ws.WorktreePool(self.root, self.base / "quod-pool", size=2, mode="project")
        self.pool.init()
        self.store = ws.TaskStore(self.root / ws.TASKS_FILE)
        self.logs: list[str] = []
        self.scheduler = ws.Scheduler(
            self.root, self.store, self.pool, runner=ws.MockPoolRunner(), log=self.logs.append,
            disk_usage=lambda path: (100 * 1024**3, 0, 60 * 1024**3),
        )

    def branch(self, name: str) -> None:
        git(self.root, "branch", name, "main")
        git(self.root, "switch", "-q", name)
        (self.root / f"{name.replace('/', '_')}.txt").write_text(name, encoding="utf-8")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", name)
        git(self.root, "switch", "-q", "main")

    def merge_into_main(self, name: str) -> None:
        git(self.root, "merge", "--no-ff", "--no-edit", "-q", name)

    def exists(self, name: str) -> bool:
        return rq.branch_exists(self.root, name)

    def task(self, ticket: str, role: str, state: str, **kwargs) -> ws.Task:
        values = dict(id=f"{ticket}:{role}", role=role, ticket=ticket, ccaa="navarra", phase="F1",
                      state=state, branch=f"wave-2c/{ticket}/{role}", target_branch="main")
        values.update(kwargs)
        return ws.Task(**values)

    def test_borra_solo_ramas_merged_ya_dentro_del_target(self) -> None:
        for name in ("wave-2c/W2-NA-01/coder", "wave-2c/W2-NA-02/coder", "wave-2c/W2-NA-03/coder",
                     "wave-2c/W2-NA-04/coder", "auto/staging"):
            self.branch(name)
        for name in ("wave-2c/W2-NA-01/coder", "wave-2c/W2-NA-04/coder", "auto/staging"):
            self.merge_into_main(name)
        with self.store.edit() as tasks:
            tasks.add(self.task("W2-NA-01", "coder", "MERGED"))  # fusionada → se borra
            tasks.add(self.task("W2-NA-02", "coder", "MERGED"))  # MERGED pero sus commits NO están en main
            tasks.add(self.task("W2-NA-03", "coder", "RUNNING"))  # viva
            tasks.add(self.task("W2-NA-04", "coder", "RUNNING"))  # viva aunque ya esté dentro de main
            tasks.add(self.task("W2-NA-05", "coder", "MERGED", branch="auto/staging"))  # protegida
        done = self.scheduler.cleanup(force=True)
        self.assertEqual(done, ["rama wave-2c/W2-NA-01/coder"])
        self.assertFalse(self.exists("wave-2c/W2-NA-01/coder"))
        for kept in ("wave-2c/W2-NA-02/coder", "wave-2c/W2-NA-03/coder", "wave-2c/W2-NA-04/coder",
                     "auto/staging", "main"):
            self.assertTrue(self.exists(kept), kept)

    def test_no_borra_target_ni_rama_echada_en_un_worktree_ni_oracle_de_tarea_viva(self) -> None:
        for name in ("wave-2c/navarra", "wave-2c/W2-NA-01/coder", "wave-2c/W2-NA-02/coder"):
            self.branch(name)
            self.merge_into_main(name)
        slot = self.pool.names()[0]
        git(self.pool.path_of(slot), "switch", "-q", "wave-2c/W2-NA-02/coder")  # echada en el pool
        with self.store.edit() as tasks:
            tasks.add(self.task("W2-NA-01", "coder", "MERGED", branch="wave-2c/navarra"))
            tasks.add(self.task("W2-NA-02", "coder", "MERGED"))
            tasks.add(self.task("W2-NA-09", "coder", "VERIFYING", target_branch="wave-2c/navarra",
                                oracle_branch="wave-2c/W2-NA-01/coder"))
        self.assertEqual(self.scheduler.cleanup(force=True), [])
        for kept in ("wave-2c/navarra", "wave-2c/W2-NA-01/coder", "wave-2c/W2-NA-02/coder"):
            self.assertTrue(self.exists(kept), kept)

    def test_con_disco_bajo_borra_la_cache_de_compilacion_solo_de_los_worktrees_ociosos(self) -> None:
        libre = [60]
        self.scheduler.disk_usage = lambda path: (100 * 1024**3, 0, libre[0] * 1024**3)
        names = self.pool.names()
        for name in names:
            (self.pool.path_of(name) / "_build").mkdir()
            (self.pool.path_of(name) / "_build" / "obj").write_text("x", encoding="utf-8")
        with self.store.edit() as tasks:
            tasks.add(self.task("W2-NA-01", "coder", "RUNNING", pool_slot=names[0]))
        self.scheduler.refresh_disk()
        self.scheduler.cleanup(force=True)  # disco holgado: no se toca ninguna caché
        self.assertTrue(all((self.pool.path_of(n) / "_build").is_dir() for n in names))
        libre[0] = 4
        self.scheduler.refresh_disk()
        done = self.scheduler.cleanup(force=True)
        self.assertEqual(done, [f"caché {names[1]}/_build"])
        self.assertTrue((self.pool.path_of(names[0]) / "_build").is_dir(), "el worktree con tarea no se toca")
        self.assertFalse((self.pool.path_of(names[1]) / "_build").exists())

    def test_la_limpieza_periodica_respeta_el_intervalo(self) -> None:
        self.branch("wave-2c/W2-NA-01/coder")
        self.merge_into_main("wave-2c/W2-NA-01/coder")
        with self.store.edit() as tasks:
            tasks.add(self.task("W2-NA-01", "coder", "MERGED"))
        self.scheduler.cleanup_every = 3600.0
        self.scheduler.last_cleanup = time.time()
        self.assertEqual(self.scheduler.cleanup(), [], "aún no toca")
        self.assertTrue(self.exists("wave-2c/W2-NA-01/coder"))
        self.scheduler.last_cleanup = 0.0
        self.assertEqual(self.scheduler.cleanup(), ["rama wave-2c/W2-NA-01/coder"])


if __name__ == "__main__":
    unittest.main()
