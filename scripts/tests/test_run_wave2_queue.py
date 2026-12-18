"""Tests de `scripts/run_wave2_queue.py` (cola continua de la Oleada 2B).

No se lanza ningún agente ni se toca `src/`: el repo de cada test es un directorio temporal con
fragmentos sintéticos del Planner, y el runner, el cruce, la puerta de cierres y los worktrees se
inyectan. Lo que sí se prueba de verdad es lo que puede romper el flujo: el DAG de `depends_on`, el
semáforo, el *backoff* ante 429, el aislamiento Coder/Oracle en los reintentos, el escalado y la
reanudación del estado tras un corte.
"""

from __future__ import annotations

import contextlib
import io
import json
import shutil
import sys
import tempfile
import threading
import unittest
import unittest.mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import run_wave2_queue as rq  # noqa: E402

CCAA = "galicia"
CODER_SENTINEL = "# CODIGO_DEL_CODER_QUE_EL_ORACLE_NO_PUEDE_VER"


def frozen_metadata(module: str) -> str:
    """`catala-metadata` congelada mínima, con la forma que exige `freeze_problems`."""
    return (
        f"declaration scope {module}:\n"
        "  input general_taxable_base content money\n"
        "  output regional_gross_tax content money\n"
    )


def ticket_payload(
    ticket_id: str,
    module: str,
    ccaa: str = CCAA,
    *,
    depends_on: list[str] | None = None,
    needs_adr: bool = False,
) -> dict:
    """Ticket del Planner con los campos que la cola lee y la congelación obligatoria."""
    metadata = frozen_metadata(module)
    stem = module.lower()
    payload = {
        "id": ticket_id,
        "ccaa": ccaa,
        "batch": "W2-A",
        "module_name": module,
        "articles": [f"{ccaa} art. 1"],
        "target_file": f"src/ccaa/2026/{ccaa}/{stem}.catala_en.md",
        "test_file": f"src/ccaa/tests/test_{stem}.catala_en.md",
        "oracle_test_file": f"src/ccaa/tests/test_{stem}_oracle.catala_en.md",
        "scopes": [module],
        "boundary_thresholds": ["$0", "$12,450.00"],
        "edge_classes": [
            "negative_money",
            "zero_divisor",
            "empty_and_singleton_list",
            "boundary_dates",
        ],
        "edge_classes_strict": True,
        "depends_on": depends_on or [],
        "catala_metadata": metadata,
        "catala_metadata_sha256": _digest(metadata),
    }
    if needs_adr:
        payload["needs_adr"] = True
    return payload


def _digest(text: str) -> str:
    import hashlib

    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def fragment_payload(ccaa: str, tickets: list[dict], *, closing: str = "") -> dict:
    """Fragmento del Planner con su `closing_interface` apuntando al cierre de la comunidad."""
    payload = {
        "wave": 2,
        "ccaa": ccaa,
        "source_norm": f"CCAA_{ccaa.upper()}",
        "planner_freeze": {},
        "incompatibilities": [],
        "global_caps": [],
        "tickets": tickets,
    }
    if closing:
        payload["closing_interface"] = {"ticket": closing}
    return payload


def state_ticket_payload(
    ticket_id: str,
    module: str,
    fragment: str,
    *,
    area: str = "lis",
    depends_on: list[str] | None = None,
    wave: str = "4",
) -> dict:
    """Ticket de una oleada estatal: sin `ccaa`, con su `target_file` bajo `src/<área>/`."""
    metadata = frozen_metadata(module)
    stem = module.lower()
    payload = ticket_payload(ticket_id, module, fragment, depends_on=depends_on)
    payload.update(
        {
            "wave": wave,
            "batch": f"W{wave}-A",
            "target_file": f"src/{area}/2026/{stem}.catala_en.md",
            "test_file": f"src/{area}/tests/test_{stem}.catala_en.md",
            "oracle_test_file": f"src/{area}/tests/test_{stem}_oracle.catala_en.md",
            "catala_metadata": metadata,
            "catala_metadata_sha256": _digest(metadata),
            "edge_classes_strict": True,
        }
    )
    payload.pop("ccaa", None)
    return payload


def state_fragment_payload(
    identifier: str, tickets: list[dict], *, wave: str = "4", closing: str = ""
) -> dict:
    """Fragmento de una oleada estatal: su nombre es el `identifier`, no la `ccaa`."""
    payload = fragment_payload(identifier, tickets, closing=closing)
    payload["wave"] = wave
    payload["identifier"] = identifier
    payload.pop("ccaa", None)
    payload["planner_freeze"] = {}
    return payload


def build_repo(
    root: Path,
    fragments: dict[str, dict],
    *,
    integrated: set[str] | None = None,
    skeletons: set[str] | None = None,
    fragment_dir: str = str(rq.BACKLOG_FRAGMENT_DIR),
) -> None:
    """Repo sintético: MANIFEST, fragmentos, fusión y módulos (integrados o esqueletos)."""
    (root / "sources" / "ccaa" / "2026").mkdir(parents=True, exist_ok=True)
    norms = []
    for ccaa in fragments:
        norm_path = f"sources/ccaa/2026/{ccaa}/BOE-A-2026-0001.md"
        (root / norm_path).parent.mkdir(parents=True, exist_ok=True)
        (root / norm_path).write_text("# Ley autonómica\n", encoding="utf-8")
        norms.append(
            {
                "id": f"CCAA_{ccaa.upper()}",
                "ccaa": ccaa,
                "boe_id": "BOE-A-2026-0001",
                "commit": "0" * 40,
                "local_path": norm_path,
            }
        )
    (root / "sources" / "MANIFEST.json").write_text(
        json.dumps({"norms": norms}, ensure_ascii=False), encoding="utf-8"
    )
    (root / fragment_dir).mkdir(parents=True, exist_ok=True)
    aggregated: list[dict] = []
    for ccaa, fragment in fragments.items():
        (root / fragment_dir / f"{ccaa}.json").write_text(
            json.dumps(fragment, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        aggregated.extend(
            ticket
            for ticket in fragment["tickets"]
            if ticket["id"] in (integrated or set())
        )
    (root / rq.AGGREGATED_BACKLOG).write_text(
        json.dumps({"wave": 2, "tickets": aggregated}, ensure_ascii=False), encoding="utf-8"
    )
    for fragment in fragments.values():
        for ticket in fragment["tickets"]:
            _write_module(root, ticket, implemented=ticket["id"] in (integrated or set()))
            _write_test(root, ticket)


def _write_module(root: Path, ticket: dict, *, implemented: bool) -> None:
    """Módulo del ticket: código efectivo si está integrado, esqueleto con la spec si no."""
    path = root / ticket["target_file"]
    path.parent.mkdir(parents=True, exist_ok=True)
    if not implemented:
        body = f"# {ticket['module_name']}\n\n```catala-metadata\n{frozen_metadata(ticket['module_name'])}\n```\n"
    else:
        body = f"# {ticket['module_name']}\n{CODER_SENTINEL}\n\n```catala\ndeclaration scope Item:\n  output x content money\n```\n"
    path.write_text(body, encoding="utf-8")
    (root / ticket["test_file"]).parent.mkdir(parents=True, exist_ok=True)
    (root / ticket["test_file"]).write_text(f"# tests de {ticket['id']}\n", encoding="utf-8")
    (root / ticket["oracle_test_file"]).write_text(f"# oracle de {ticket['id']}\n", encoding="utf-8")


def _write_test(root: Path, ticket: dict) -> None:
    (root / ticket["test_file"]).parent.mkdir(parents=True, exist_ok=True)
    if not (root / ticket["test_file"]).exists():
        (root / ticket["test_file"]).write_text(f"# tests de {ticket['id']}\n", encoding="utf-8")
    if not (root / ticket["oracle_test_file"]).exists():
        (root / ticket["oracle_test_file"]).write_text(f"# oracle de {ticket['id']}\n", encoding="utf-8")


class FakeWorktrees:
    """Fábrica de worktrees de verdad en temporal (`mkdtemp`), sin tocar `git`."""

    def __init__(self):
        self.created: list[str] = []
        self.reused: list[str] = []
        self.removed: list[str] = []
        self.removed_branches: list[str] = []
        self.temps: list[Path] = []

    def create(self, branch: str, base: str | None = None) -> rq.Workspace:
        temporary = Path(tempfile.mkdtemp())
        self.temps.append(temporary)
        path = temporary / "worktree"
        path.mkdir()
        self.created.append(branch)
        return rq.Workspace(temp_dir=temporary, path=path, branch=branch, created=True)

    def reuse(self, branch: str) -> rq.Workspace:
        """Worktree sobre una rama ya entregada: no crea rama, la reutiliza."""
        self.reused.append(branch)
        return self.create(branch)

    def remove(self, workspace: rq.Workspace) -> None:
        if workspace.path is not None:
            self.removed.append(str(workspace.path))
        if workspace.branch:
            self.removed_branches.append(workspace.branch)
        if workspace.temp_dir is not None:
            shutil.rmtree(workspace.temp_dir, ignore_errors=True)
        workspace.removed = True

    def cleanup(self) -> None:
        for temporary in self.temps:
            shutil.rmtree(temporary, ignore_errors=True)


def cross_report(
    ticket: dict,
    *,
    ok: bool = True,
    coder_assertions: list[str] | None = None,
    oracle_assertions: list[str] | None = None,
    typecheck: str = "ok",
    typecheck_tail: list[str] | None = None,
    contract_problems: list[str] | None = None,
    boundaries: dict | None = None,
) -> dict:
    """Informe del cruce con la forma que imprime `cross_check_wave2.py --json`."""

    def rows(own_file: str, assertions: list[str]) -> dict:
        failed = len(assertions)
        return {
            "ocaml": {
                "passed": 71 - failed,
                "failed": failed,
                "total": 71,
                "ratio": "100 %" if not failed else "95 %",
                "status": "ok" if not failed else "fail",
                "failed_assertions": [
                    {"location": f"{own_file}:{100 + index}.3", "message": message}
                    for index, message in enumerate(assertions)
                ],
            }
        }

    return {
        "ticket": ticket["id"],
        "module": ticket["module_name"],
        "files": {
            "oracle": rows(ticket["oracle_test_file"], oracle_assertions or []),
            "coder": rows(ticket["test_file"], coder_assertions or []),
        },
        "typecheck": {"status": typecheck, "tail": typecheck_tail or []},
        "contract_problems": contract_problems or [],
        "boundaries": boundaries or {"problems": [], "per_role": {"coder": [], "oracle": []}},
        "problems": [],
        "oracle_file": ticket["oracle_test_file"],
        "coder_file": ticket["test_file"],
        "worktree": {"created": True, "removed": True},
        "ok": ok,
    }


class FakeGit:
    """Ejecutor de `git` de mentira: dice qué ramas existen y cuántos commits llevan encima.

    `ahead` es el número de commits por delante de la base de cada rama (0 = worktree huérfano);
    `branches` añade ramas que existen sin commits por delante; `worktrees` dice qué worktree tiene
    echada cada rama; `dirty` son los worktrees con cambios sin commitear.
    """

    def __init__(
        self,
        *,
        ahead: dict[str, int] | None = None,
        branches: dict[str, str] | None = None,
        worktrees: dict[str, str] | None = None,
        dirty: set[str] | None = None,
    ):
        self.ahead = dict(ahead or {})
        self.branches = dict(branches or {})
        self.worktrees = dict(worktrees or {})
        self.dirty = set(dirty or ())
        self.commands: list[list[str]] = []

    def __call__(self, argv, cwd, stdin=None, env=None):  # type: ignore[no-untyped-def]
        argv = [str(argument) for argument in argv]
        self.commands.append(argv)

        if argv[:3] == ["git", "rev-list", "--count"]:
            spec = argv[3]
            branch = spec.split("..", 1)[1] if ".." in spec else spec
            if branch in self.ahead:
                return rq.CommandResult(0, f"{self.ahead[branch]}\n", "")
            return rq.CommandResult(128, "", f"fatal: bad revision '{branch}'")

        if argv[:3] == ["git", "rev-parse", "--verify"]:
            branch = argv[-1]
            if branch in self.ahead or branch in self.branches:
                return rq.CommandResult(0, f"{'0' * 40}\n", "")
            return rq.CommandResult(1, "", "")

        if argv[:3] == ["git", "worktree", "list"]:
            blocks = [
                f"worktree {path}\nHEAD {'0' * 40}\nbranch refs/heads/{branch}\n"
                for branch, path in self.worktrees.items()
            ]
            return rq.CommandResult(0, "\n".join(blocks), "")

        if argv[:3] == ["git", "status", "--porcelain"]:
            if str(cwd) in self.dirty:
                return rq.CommandResult(0, " M modulo.catala_en.md\n", "")
            return rq.CommandResult(0, "", "")

        return rq.CommandResult(0, "", "")

    def commands_of(self, *prefix: str) -> list[list[str]]:
        """Comandos que empiezan por `prefix`, en orden."""
        return [command for command in self.commands if command[: len(prefix)] == list(prefix)]


class QueueTestCase(unittest.TestCase):
    """Base con repo temporal, runner de mentira y las tres puertas inyectadas."""

    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        self.worktrees = FakeWorktrees()
        self.addCleanup(self.worktrees.cleanup)
        self.sleeps: list[float] = []
        self.logs: list[str] = []
        self.run_calls: list[list[str]] = []
        self.cross_calls: list[tuple] = []
        self.verify_calls: list[tuple] = []
        self.cross_envs: list[dict | None] = []
        self.verify_envs: list[dict | None] = []
        self.escalate_reasons: list[str] = []
        self.cross_reports: list[dict | None] = []
        self.verify_failures: dict[str, str] = {}
        self.verify_sequence: dict[str, list[str]] = {}
        self.runner: rq.MockRunner | None = None

    # -- utilidades ---------------------------------------------------------------------------

    def repo(self, fragments: dict[str, dict], **kwargs) -> None:
        build_repo(self.root, fragments, **kwargs)

    def make_queue(self, runner: rq.MockRunner | None = None, **kwargs) -> rq.Wave2Queue:
        self.runner = runner or rq.MockRunner()
        defaults = dict(
            root=self.root,
            runner=self.runner,
            state=rq.QueueState.load(self.root / rq.STATE_FILE),
            worktrees=self.worktrees,
            verify=self.fake_verify,
            cross=self.fake_cross,
            escalate=lambda worktree, ticket: list(self.escalate_reasons),
            sleep=self.sleeps.append,
            log=self.logs.append,
            nix=rq.NixEnvironment(self.root, enabled=False),
            backoff_base=1.0,
            max_backoff=8.0,
            backoff_retries=3,
        )
        defaults.update(kwargs)
        return rq.Wave2Queue(**defaults)

    def fake_verify(
        self,
        worktree: Path,
        ticket: rq.Ticket,
        role: str,
        *,
        base: str = "main",
        env: dict | None = None,
    ):
        self.verify_calls.append((ticket.id, role, str(worktree)))
        self.verify_envs.append(env)
        pending = self.verify_sequence.get(role) or []
        failure = pending.pop(0) if pending else self.verify_failures.get(role, "")
        return (not failure, failure)

    def fake_cross(
        self, root: Path, ticket, coder_branch, oracle_branch, *, base="main", env=None
    ):
        self.cross_calls.append((ticket.id, coder_branch, oracle_branch))
        self.cross_envs.append(env)
        if self.cross_reports:
            return self.cross_reports.pop(0)
        return cross_report(ticket.raw)

    def ticket_of(self, ticket_id: str) -> rq.Ticket:
        return rq.discover(self.root).tickets[ticket_id]

    def state(self, queue: rq.Wave2Queue) -> dict:
        """Estado tal y como quedó en disco."""
        path = self.root / rq.STATE_FILE
        return json.loads(path.read_text(encoding="utf-8"))

    def single_ticket_repo(self, module: str = "Galicia_scale", **kwargs) -> None:
        ticket = ticket_payload("W2-GA-01", module, **kwargs)
        self.repo({CCAA: fragment_payload(CCAA, [ticket])})

    def two_ccaa_repo(self) -> None:
        """Dos comunidades, una por máquina: la base del reparto con `--ccaa`/`--exclude-ccaa`."""
        self.repo(
            {
                "galicia": fragment_payload(
                    "galicia", [ticket_payload("W2-GA-01", "Galicia_scale", ccaa="galicia")]
                ),
                "cantabria": fragment_payload(
                    "cantabria", [ticket_payload("W2-CB-01", "Cantabria_scale", ccaa="cantabria")]
                ),
            }
        )


class OleadasEstatalesTest(QueueTestCase):
    """La cola descubre también las oleadas 4/5/6: su nombre es el `identifier`, no la `ccaa`."""

    def state_repo(self, identifier: str = "sociedades", tickets: list[dict] | None = None) -> None:
        tickets = tickets or [
            state_ticket_payload("W4-IS-01", "Lis_value_corrections", identifier),
            state_ticket_payload(
                "W4-IS-07",
                "Lis_taxable_base",
                identifier,
                depends_on=["W4-IS-01"],
            ),
        ]
        self.repo(
            {identifier: state_fragment_payload(identifier, tickets)},
            fragment_dir="docs/wave4_backlog",
        )

    def test_descubre_los_tickets_de_una_oleada_estatal(self) -> None:
        self.state_repo()
        discovery = rq.discover(self.root)
        self.assertEqual(sorted(discovery.tickets), ["W4-IS-01", "W4-IS-07"])
        ticket = discovery.tickets["W4-IS-01"]
        self.assertEqual(ticket.ccaa, "sociedades")
        self.assertEqual(ticket.target_file, "src/lis/2026/lis_value_corrections.catala_en.md")
        self.assertIn("sociedades", discovery.ccaa_order())
        self.assertEqual(rq.discover(self.root).not_frozen, {})

    def test_el_dag_del_fragmento_estatal_se_respeta(self) -> None:
        self.state_repo()
        plan = rq.plan_of(rq.discover(self.root))
        statuses = {row.ticket.id: row.status for row in plan.rows}
        self.assertEqual(statuses["W4-IS-01"], "READY")
        self.assertEqual(statuses["W4-IS-07"], "PENDING")
        order = [ticket.id for ticket in rq.resolve_order(rq.discover(self.root))]
        self.assertEqual(order, ["W4-IS-01", "W4-IS-07"])

    def test_convive_con_los_fragmentos_de_la_oleada_2(self) -> None:
        self.repo({CCAA: fragment_payload(CCAA, [ticket_payload("W2-GA-01", "Galicia_scale")])})
        (self.root / "docs" / "wave5_backlog").mkdir(parents=True, exist_ok=True)
        ticket = state_ticket_payload("W5-ISD-01", "Isd_transfer", "isd_donaciones", area="isd", wave="5")
        (self.root / "docs" / "wave5_backlog" / "isd_donaciones.json").write_text(
            json.dumps(state_fragment_payload("isd_donaciones", [ticket], wave="5"), ensure_ascii=False),
            encoding="utf-8",
        )
        discovery = rq.discover(self.root)
        self.assertEqual(sorted(discovery.tickets), ["W2-GA-01", "W5-ISD-01"])
        self.assertEqual(discovery.tickets["W5-ISD-01"].ccaa, "isd_donaciones")
        self.assertEqual(discovery.tickets["W2-GA-01"].ccaa, CCAA)

    def test_un_ticket_integrado_de_la_fusion_de_su_oleada_no_vuelve_a_la_cola(self) -> None:
        self.state_repo()
        # La fusión de la Oleada 4 es la que mantiene el Integrador para esa oleada.
        aggregated = {
            "wave": 4,
            "tickets": [state_ticket_payload("W4-IS-01", "Lis_value_corrections", "sociedades")],
        }
        (self.root / "docs" / "WAVE4_BACKLOG.json").write_text(
            json.dumps(aggregated, ensure_ascii=False), encoding="utf-8"
        )
        implemented = self.root / "src/lis/2026/lis_value_corrections.catala_en.md"
        implemented.write_text(
            "# Lis_value_corrections\n\n```catala\ndeclaration scope Item:\n  output x content money\n```\n",
            encoding="utf-8",
        )
        discovery = rq.discover(self.root)
        self.assertIn("W4-IS-01", discovery.integrated)
        statuses = {row.ticket.id: row.status for row in rq.plan_of(discovery).rows}
        self.assertEqual(statuses["W4-IS-01"], "INTEGRATED")
        self.assertEqual(statuses["W4-IS-07"], "READY")

    def test_las_fragmentos_de_todas_las_oleadas_salen_del_helper(self) -> None:
        self.state_repo()
        paths = [path.relative_to(self.root).as_posix() for path in rq.fragment_paths(self.root)]
        self.assertEqual(paths, ["docs/wave4_backlog/sociedades.json"])
        self.assertEqual(rq.backlog_slug({"identifier": "isd_donaciones"}), "isd_donaciones")
        self.assertEqual(rq.backlog_slug({"path": "docs/wave6_backlog/iva.json"}), "iva")


class DagTest(QueueTestCase):
    """DAG de `depends_on` y cierre al final de cada comunidad."""

    def test_dependencias_antes_del_cierre(self) -> None:
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
            ticket_payload(
                "W2-GA-03", "Galicia_tax_liability", depends_on=["W2-GA-01", "W2-GA-02"]
            ),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets, closing="W2-GA-03")})
        discovery = rq.discover(self.root)
        order = [ticket.id for ticket in rq.resolve_order(discovery)]
        self.assertEqual(order[-1], "W2-GA-03")
        self.assertEqual(set(order[:2]), {"W2-GA-01", "W2-GA-02"})

        plan = rq.plan_of(discovery)
        statuses = {row.ticket.id: row.status for row in plan.rows}
        self.assertEqual(statuses["W2-GA-01"], "READY")
        self.assertEqual(statuses["W2-GA-03"], "PENDING")
        self.assertIn("W2-GA-01", plan.rows[-1].reasons[0])

    def test_el_cierre_espera_a_toda_su_comunidad_aunque_no_declare_depends_on(self) -> None:
        """Extremadura y Baleares dejan el `depends_on` del cierre vacío: manda el cierre."""
        tickets = [
            ticket_payload("W2-EX-01", "Extremadura_scale", ccaa="extremadura"),
            ticket_payload("W2-EX-02", "ExtremaduraMinimum", ccaa="extremadura"),
        ]
        self.repo(
            {"extremadura": fragment_payload("extremadura", tickets, closing="W2-EX-02")}
        )
        plan = rq.plan_of(rq.discover(self.root))
        statuses = {row.ticket.id: row.status for row in plan.rows}
        self.assertEqual(statuses["W2-EX-01"], "READY")
        self.assertEqual(statuses["W2-EX-02"], "PENDING")

    def test_ciclo_en_depends_on_es_un_error_del_planner(self) -> None:
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale", depends_on=["W2-GA-02"]),
            ticket_payload("W2-GA-02", "Galicia_minimum", depends_on=["W2-GA-01"]),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets)})
        with self.assertRaises(ValueError):
            rq.resolve_order(rq.discover(self.root))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rq.main(["--root", str(self.root), "--dry-run"])
        self.assertEqual(code, 1)
        self.assertIn("ciclo", err.getvalue())

    def test_esqueleto_no_es_entrega_y_el_integrado_no_vuelve_a_la_cola(self) -> None:
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
        ]
        self.repo(
            {CCAA: fragment_payload(CCAA, tickets)},
            integrated={"W2-GA-01"},
            skeletons={"W2-GA-02"},
        )
        plan = rq.plan_of(rq.discover(self.root))
        statuses = {row.ticket.id: row.status for row in plan.rows}
        self.assertEqual(statuses["W2-GA-01"], "INTEGRATED")
        self.assertEqual(statuses["W2-GA-02"], "READY")
        self.assertEqual([ticket.id for ticket in plan.ready], ["W2-GA-02"])


class ConcurrencyTest(QueueTestCase):
    """Semáforo de agentes con `--max-workers`."""

    def test_el_semaforo_llena_los_permisos_pedidos(self) -> None:
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets)})
        barrier = threading.Barrier(4, timeout=20)
        lock = threading.Lock()
        peak = [0]
        current = [0]

        def hook(kind: str, ticket_id: str, role: str) -> None:
            with lock:
                current[0] += 1
                peak[0] = max(peak[0], current[0])
            try:
                barrier.wait()
            finally:
                with lock:
                    current[0] -= 1
            return None

        queue = self.make_queue(rq.MockRunner(hook=hook), slots=4)
        outcomes = queue.run_queue()

        self.assertEqual(sorted(outcome.status for outcome in outcomes), ["READY_TO_MERGE"] * 2)
        self.assertEqual(peak[0], 4)
        self.assertFalse(barrier.broken)
        self.assertEqual(len(self.runner.launched("coder")), 2)
        self.assertEqual(len(self.runner.launched("oracle")), 2)

    def test_un_agente_por_ticket_con_un_solo_permiso(self) -> None:
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets)})
        lock = threading.Lock()
        peak = [0]
        current = [0]

        def hook(kind: str, ticket_id: str, role: str) -> None:
            with lock:
                current[0] += 1
                peak[0] = max(peak[0], current[0])
            import time

            time.sleep(0.02)
            with lock:
                current[0] -= 1
            return None

        queue = self.make_queue(rq.MockRunner(hook=hook), slots=1)
        self.assertEqual(queue.agents_per_ticket, 1)
        queue.run_queue()
        self.assertEqual(peak[0], 1)

    def test_max_workers_fuera_de_rango(self) -> None:
        self.repo({CCAA: fragment_payload(CCAA, [ticket_payload("W2-GA-01", "Galicia_scale")])})
        with self.assertRaises(ValueError):
            self.make_queue(slots=0)
        with self.assertRaises(ValueError):
            self.make_queue(slots=rq.MAX_WORKERS_LIMIT + 1)
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = rq.main(["--root", str(self.root), "--dry-run", "--max-workers", "21"])
        self.assertEqual(code, 2)
        self.assertIn("fuera de rango", err.getvalue())


class BackoffTest(QueueTestCase):
    """*Backoff* exponencial ante 429 / rate-limit / timeout."""

    def test_reintenta_con_backoff_exponencial_ante_429(self) -> None:
        self.single_ticket_repo()
        attempts = {"n": 0}

        def hook(kind: str, ticket_id: str, role: str) -> rq.AgentRun | None:
            if kind == "launch" and role == "coder":
                attempts["n"] += 1
                if attempts["n"] <= 2:
                    return rq.AgentRun(ok=False, exit_code=1, output="HTTP 429 rate limit exceeded")
            return None

        queue = self.make_queue(rq.MockRunner(hook=hook), backoff_base=1.0)
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        self.assertEqual(self.sleeps, [1.0, 2.0])
        self.assertEqual(len(self.runner.launched("coder")), 3)
        history = self.state(queue)["tickets"]["W2-GA-01"]["history"]
        self.assertTrue(any("backoff 1s" in line for line in history))

    def test_un_timeout_tambien_se_reintenta_y_un_fallo_normal_no(self) -> None:
        self.single_ticket_repo()
        calls = {"n": 0}

        def hook(kind: str, ticket_id: str, role: str) -> rq.AgentRun | None:
            if kind == "launch" and role == "oracle":
                calls["n"] += 1
                if calls["n"] == 1:
                    return rq.AgentRun(ok=False, exit_code=1, output="request timed out")
                if calls["n"] == 2:
                    return rq.AgentRun(ok=False, exit_code=1, output="el agente murió")
            return None

        queue = self.make_queue(rq.MockRunner(hook=hook))
        queue.run_queue()

        self.assertEqual(self.sleeps, [1.0])  # solo el timeout reintenta
        self.assertEqual(len(self.runner.launched("oracle")), 2)

    def test_el_backoff_tiene_tope(self) -> None:
        self.single_ticket_repo()
        queue = self.make_queue(backoff_base=10.0, max_backoff=25.0)
        self.assertEqual(
            [queue.backoff_delay(attempt) for attempt in range(1, 5)], [10.0, 20.0, 25.0, 25.0]
        )


class IsolationTest(QueueTestCase):
    """El Oracle no ve nunca el código, la rama ni las aserciones del Coder."""

    def test_los_prompts_del_planner_separan_a_los_dos_roles(self) -> None:
        self.repo(
            {CCAA: fragment_payload(CCAA, [ticket_payload("W2-GA-01", "Galicia_scale")])}
        )
        queue = self.make_queue()
        queue.run_queue()

        coder_prompt = self.runner.launched("coder")[0]["prompt"]
        oracle_prompt = self.runner.launched("oracle")[0]["prompt"]
        self.assertIn("Galicia_scale", coder_prompt)
        self.assertIn("Galicia_scale", oracle_prompt)
        # El código del Coder vive en su módulo y en su worktree, no en el prompt del Oracle.
        self.assertNotIn(CODER_SENTINEL, oracle_prompt)
        self.assertNotIn("src/ccaa/2026/galicia/galicia_scale.catala_en.md", oracle_prompt)
        # Los worktrees se sueltan al cruzar: se comprueba la ruta con la que se verificó cada rol.
        rutas = {role: worktree for _ticket, role, worktree in self.verify_calls}
        self.assertEqual(set(rutas), {"coder", "oracle"})
        self.assertNotEqual(rutas["coder"], rutas["oracle"])
        self.assertNotEqual(
            self.runner.launched("coder")[0]["branch"],
            self.runner.launched("oracle")[0]["branch"],
        )

    def test_el_feedback_al_oracle_no_lleva_nada_del_coder(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        coder_failure = f"{ticket.test_file}:1041.3-1041.58: this assertion doesn't hold"
        oracle_failure = f"{ticket.oracle_test_file}:200.3-200.30: this assertion doesn't hold"

        self.cross_reports = [
            cross_report(
                ticket.raw,
                ok=False,
                coder_assertions=["this assertion doesn't hold"],
                oracle_assertions=["this assertion doesn't hold"],
            ),
            cross_report(ticket.raw, ok=True),
        ]
        queue = self.make_queue()
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        sends = self.runner.sent()
        self.assertEqual(len(sends), 2)
        coder_message = next(
            send["message"] for send in sends if send["thread"] == "mock-W2-GA-01-coder"
        )
        oracle_message = next(
            send["message"] for send in sends if send["thread"] == "mock-W2-GA-01-oracle"
        )

        self.assertIn(ticket.test_file, coder_message)
        self.assertNotIn(ticket.oracle_test_file, coder_message)
        self.assertIn(ticket.oracle_test_file, oracle_message)
        self.assertNotIn(ticket.target_file, oracle_message)
        self.assertNotIn(ticket.test_file, oracle_message)
        self.assertNotIn(CODER_SENTINEL, oracle_message)
        self.assertNotIn("galicia_scale.catala_en.md", oracle_message)
        self.assertNotIn("wave2/W2-GA-01/coder", oracle_message)
        self.assertIn("BOE", oracle_message)
        self.assertIn("needs_adr", oracle_message)
        self.assertEqual(rq.oracle_isolation_problems(oracle_message, ticket), [])
        self.assertIn(coder_failure.split(":")[0], coder_message)
        self.assertIn(oracle_failure.split(":")[0], oracle_message)

    def test_el_reintento_del_coder_prohibe_debilitar_la_puerta(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        message = rq.coder_feedback(ticket, rq.Verdict(coder=["backend ocaml: 1 fallidos de 9"]))
        self.assertIn("primer error de cada módulo", message)
        self.assertIn("nunca la puerta", message)
        self.assertIn("open_doubts", message)

    def test_un_mensaje_del_coder_al_oracle_se_aborta(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        dirty = f"mira {ticket.target_file} y aplica lo mismo\n{ticket.test_file}:1: ok\n"
        with self.assertRaises(rq.IsolationError):
            rq.assert_oracle_isolation(dirty, ticket)
        self.assertTrue(rq.oracle_isolation_problems(dirty, ticket))

    def test_el_feedback_del_oracle_se_sanea_si_nombra_ficheros_ajenos(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        verdict = rq.Verdict(
            oracle=[f"`verify-scope --role oracle`: tocó {ticket.target_file} y {ticket.test_file}"]
        )
        message = rq.oracle_feedback(ticket, verdict)
        self.assertNotIn(ticket.target_file, message)
        self.assertNotIn(ticket.test_file, message)
        self.assertIn("<fichero que no es el tuyo>", message)
        self.assertEqual(rq.oracle_isolation_problems(message, ticket), [])

    def test_el_typecheck_global_solo_acusa_al_rol_que_aparece(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        verdict = rq.judge(
            ticket,
            cross_report(
                ticket.raw,
                ok=False,
                typecheck="fail",
                typecheck_tail=[f"{ticket.test_file}:12.1-12.4: unknown scope"],
            ),
        )
        self.assertTrue(any("typecheck" in reason for reason in verdict.coder))
        self.assertFalse(any("typecheck" in reason for reason in verdict.oracle))

    def test_el_typecheck_cita_el_mensaje_y_no_los_bordes_de_la_caja(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        report = cross_report(
            ticket.raw,
            ok=False,
            typecheck="fail",
            typecheck_tail=["│    │            ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾", "└─ Metadatos congelados"],
        )
        report["typecheck"]["errors"] = [f"- {ticket.test_file}:12.1-12.4: Unknown scope Foo"]
        verdict = rq.judge(ticket, report)
        detail = " ".join(verdict.coder)
        self.assertIn("Unknown scope Foo", detail)
        self.assertNotIn("‾‾‾", detail)
        self.assertEqual(verdict.oracle, [])

    def test_cruce_sin_informe_se_marca_como_infraestructura(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        verdict = rq.judge(ticket, None)
        self.assertFalse(verdict.ok)
        self.assertTrue(verdict.infra)
        self.assertEqual(verdict.coder, [])
        self.assertEqual(verdict.oracle, [])

    def test_un_fallo_de_verify_scope_del_coder_no_llega_al_oracle(self) -> None:
        self.single_ticket_repo()
        self.verify_sequence["coder"] = [
            "`verify-scope --role coder`: el agente tocó archivos fuera de su contrato"
        ]
        self.cross_reports = [cross_report(self.ticket_of("W2-GA-01").raw, ok=True)]
        queue = self.make_queue()
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        sends = self.runner.sent()
        self.assertEqual([send["thread"] for send in sends], ["mock-W2-GA-01-coder"])
        self.assertIn("verify-scope", sends[0]["message"])
        self.assertNotIn(self.ticket_of("W2-GA-01").oracle_test_file, sends[0]["message"])


class FronterasDelCruceTest(QueueTestCase):
    """Los huecos de fronteras y clases de borde vuelven al rol dueño del fichero, no a Opus."""

    def informe_con_hueco(self, ticket, *, coder: str = "", oracle: str = "", conjunto: str = "") -> dict:
        """Informe del cruce en rojo por un hueco de fronteras, con su reparto por rol."""
        problemas = [texto for texto in (conjunto, coder, oracle) if texto]
        return cross_report(
            ticket.raw,
            ok=False,
            boundaries={
                "problems": problemas,
                "per_role": {
                    "coder": [coder] if coder else [],
                    "oracle": [oracle] if oracle else [],
                },
            },
        )

    def test_un_hueco_del_oracle_llega_al_oracle_y_no_al_coder(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        hueco = f"{ticket.oracle_test_file}: fronteras incompletas: falta $12,450.01"
        self.cross_reports = [
            self.informe_con_hueco(ticket, oracle=hueco),
            cross_report(ticket.raw, ok=True),
        ]

        queue = self.make_queue(max_retries=2, thinking_policy="high")
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        self.assertEqual(len(self.runner.launched("oracle")), 1)
        self.assertEqual(len(self.runner.launched("coder")), 1)
        mensajes = [call["message"] for call in self.runner.sent()]
        self.assertEqual(len(mensajes), 1)
        self.assertIn("$12,450.01", mensajes[0])
        self.assertIn("verificación ciega", mensajes[0])
        self.assertNotIn(ticket.test_file, mensajes[0])

    def test_un_hueco_del_coder_no_llega_al_oracle(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        hueco = f"{ticket.test_file}: sin evidencia de las clases de entrada negative_money"
        self.cross_reports = [
            self.informe_con_hueco(ticket, coder=hueco),
            cross_report(ticket.raw, ok=True),
        ]

        queue = self.make_queue(max_retries=2, thinking_policy="high")
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        mensajes = [call["message"] for call in self.runner.sent()]
        self.assertEqual(len(mensajes), 1)
        self.assertIn("negative_money", mensajes[0])
        self.assertNotIn("verificación ciega", mensajes[0])

    def test_un_hueco_sin_fichero_va_al_canal_compartido(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        hueco = "W2-GA-01: declara umbrales en dinero y no declara 'test_file' ni 'test_files'"
        self.cross_reports = [
            self.informe_con_hueco(ticket, conjunto=hueco),
            cross_report(ticket.raw, ok=True),
        ]

        queue = self.make_queue(max_retries=2, thinking_policy="high")
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        mensajes = [call["message"] for call in self.runner.sent()]
        self.assertEqual(len(mensajes), 1)
        self.assertIn("no declara 'test_file' ni 'test_files'", mensajes[0])

    def test_sin_huecos_de_fronteras_el_cruce_en_verde_no_gasta_reintento(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        self.cross_reports = [cross_report(ticket.raw, ok=True)]

        queue = self.make_queue()
        self.assertEqual(queue.run_queue()[0].status, "READY_TO_MERGE")
        self.assertEqual(self.runner.sent(), [])


class EscalationTest(QueueTestCase):
    """Escalado a Opus: discrepancia persistente o `needs_adr`."""

    def test_escala_tras_agotar_los_reintentos(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        self.cross_reports = [
            cross_report(ticket.raw, ok=False, oracle_assertions=["this assertion doesn't hold"])
            for _ in range(3)
        ]
        queue = self.make_queue(max_retries=2)
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "ESCALATE_OPUS")
        self.assertEqual(self.state(queue)["tickets"]["W2-GA-01"]["status"], "ESCALATE_OPUS")
        # Un lanzamiento por rol y dos reenvíos de feedback (los dos reintentos).
        self.assertEqual(len(self.runner.launched("coder")), 1)
        self.assertEqual(len(self.runner.launched("oracle")), 1)
        self.assertEqual(
            [send["thread"] for send in self.runner.sent()],
            ["mock-W2-GA-01-oracle", "mock-W2-GA-01-oracle"],
        )
        self.assertTrue(any("discrepancia persistente" in reason for reason in outcome.reasons))
        report = self.root / rq.ESCALATION_DIR / "W2-GA-01.md"
        self.assertTrue(report.is_file())
        text = report.read_text(encoding="utf-8")
        self.assertIn("Escalado a Opus", text)
        self.assertIn("wave2/W2-GA-01/coder", text)
        self.assertNotIn(CODER_SENTINEL, text)

    def test_escala_cuando_el_cierre_pide_adr(self) -> None:
        self.single_ticket_repo()
        self.escalate_reasons = ["duda con `needs_adr` (oracle): el artículo admite dos lecturas"]
        queue = self.make_queue()
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "ESCALATE_OPUS")
        self.assertIn("needs_adr", " ".join(outcome.reasons))
        self.assertEqual(self.runner.sent(), [])

    def test_un_ticket_con_needs_adr_no_consume_cuota(self) -> None:
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA, [ticket_payload("W2-GA-01", "Galicia_scale", needs_adr=True)]
                )
            }
        )
        plan = rq.plan_of(rq.discover(self.root))
        self.assertEqual([row.status for row in plan.rows], ["ESCALATE_OPUS"])
        self.assertEqual(plan.ready, [])

        queue = self.make_queue()
        self.assertEqual(queue.run_queue(), [])
        self.assertEqual(self.runner.calls, [])

    def test_el_cierre_verde_sin_adr_pasa_a_ready_to_merge(self) -> None:
        self.single_ticket_repo()
        queue = self.make_queue()
        outcome = queue.run_queue()[0]
        self.assertEqual(outcome.status, "READY_TO_MERGE")
        self.assertEqual(self.state(queue)["tickets"]["W2-GA-01"]["status"], "READY_TO_MERGE")
        self.assertEqual(self.runner.sent(), [])
        self.assertEqual(len(self.worktrees.removed), 2)

    def test_auto_merge_integra_bajo_flock(self) -> None:
        self.single_ticket_repo()
        commands: list[list[str]] = []

        def fake_run(argv, cwd, stdin=None, env=None):
            commands.append(list(argv))
            return rq.CommandResult(0, "", "")

        queue = self.make_queue(auto_merge=True, run=fake_run)
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "MERGED")
        merges = [command for command in commands if command[:2] == ["git", "merge"]]
        self.assertEqual(
            merges,
            [
                ["git", "merge", "--no-ff", "--no-edit", "wave2/W2-GA-01/coder"],
                ["git", "merge", "--no-ff", "--no-edit", "wave2/W2-GA-01/oracle"],
            ],
        )
        self.assertTrue((self.root / rq.LOCK_FILE).is_file())



class CleanupTest(QueueTestCase):
    """Limpieza de worktrees al cerrar un ticket (`--cleanup-worktrees`)."""

    def test_merged_borra_los_dos_worktrees_y_sus_ramas(self) -> None:
        self.single_ticket_repo()
        commands: list[list[str]] = []

        def fake_run(argv, cwd, stdin=None, env=None):
            commands.append(list(argv))
            return rq.CommandResult(0, "", "")

        queue = self.make_queue(auto_merge=True, run=fake_run)
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "MERGED")
        self.assertEqual(len(self.worktrees.removed), 2)
        self.assertEqual(
            sorted(self.worktrees.removed_branches),
            ["wave2/W2-GA-01/coder", "wave2/W2-GA-01/oracle"],
        )

    def test_escalate_opus_conserva_los_worktrees(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        self.cross_reports = [
            cross_report(ticket.raw, ok=False, oracle_assertions=["no cuadra"]) for _ in range(3)
        ]
        queue = self.make_queue(auto_merge=True, max_retries=1)
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "ESCALATE_OPUS")
        # Un ticket escalado se inspecciona con sus worktrees delante: no se borran.
        self.assertEqual(self.worktrees.removed, [])

    def test_no_cleanup_worktrees_los_conserva_aunque_haya_auto_merge(self) -> None:
        self.single_ticket_repo()

        def fake_run(argv, cwd, stdin=None, env=None):
            return rq.CommandResult(0, "", "")

        queue = self.make_queue(auto_merge=True, cleanup_worktrees=False, run=fake_run)
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "MERGED")
        self.assertEqual(self.worktrees.removed, [])

    def test_una_fusion_fallida_conserva_los_worktrees(self) -> None:
        self.single_ticket_repo()

        def fake_run(argv, cwd, stdin=None, env=None):
            if argv[:2] == ["git", "merge"]:
                return rq.CommandResult(1, "", "conflicto en COVERAGE.md")
            return rq.CommandResult(0, "", "")

        queue = self.make_queue(auto_merge=True, run=fake_run)
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        self.assertEqual(self.worktrees.removed, [])
        self.assertTrue(any("COVERAGE.md" in reason for reason in outcome.reasons))

    def test_el_cli_activa_la_limpieza_con_auto_merge(self) -> None:
        parser = rq.build_parser()
        self.assertTrue(rq.cleanup_requested(parser.parse_args(["run", "--confirm", "--auto-merge"])))
        self.assertFalse(rq.cleanup_requested(parser.parse_args(["run", "--confirm"])))
        self.assertTrue(
            rq.cleanup_requested(
                parser.parse_args(["run", "--confirm", "--cleanup-worktrees"])
            )
        )
        self.assertFalse(
            rq.cleanup_requested(
                parser.parse_args(["run", "--confirm", "--auto-merge", "--no-cleanup-worktrees"])
            )
        )


class ThinkingTest(QueueTestCase):
    """Política de `thinking` adaptativa: low en deducción, high en cálculo fino y en reintentos."""

    def test_la_deduccion_estandar_arranca_en_low(self) -> None:
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA, [ticket_payload("W2-GA-03", "Galicia_birth_deduction")]
                )
            }
        )
        queue = self.make_queue()
        self.assertEqual(queue.run_queue()[0].status, "READY_TO_MERGE")

        lanzamientos = self.runner.launched()
        self.assertEqual({call["thinking"] for call in lanzamientos}, {"low"})
        self.assertEqual({call["role"] for call in lanzamientos}, {"coder", "oracle"})
        self.assertEqual(self.state(queue)["tickets"]["W2-GA-03"]["thinking"], "low")

    def test_escala_minimo_y_cierre_arrancan_en_high(self) -> None:
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA,
                    [
                        ticket_payload("W2-GA-01", "Galicia_scale"),
                        ticket_payload("W2-GA-02", "Galicia_minimum"),
                        ticket_payload(
                            "W2-GA-15",
                            "Galicia_tax_liability",
                            depends_on=["W2-GA-01", "W2-GA-02"],
                        ),
                    ],
                    closing="W2-GA-15",
                )
            }
        )
        queue = self.make_queue()
        outcomes = queue.run_queue()

        self.assertEqual(len(outcomes), 3)
        self.assertEqual({call["thinking"] for call in self.runner.launched()}, {"high"})

    def test_el_reintento_sube_a_high_y_relanza(self) -> None:
        self.single_ticket_repo("Galicia_birth_deduction")
        ticket = self.ticket_of("W2-GA-01")
        self.cross_reports = [
            cross_report(ticket.raw, ok=False, oracle_assertions=["this assertion doesn't hold"]),
            cross_report(ticket.raw, ok=True),
        ]
        queue = self.make_queue(max_retries=2)
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        lanzamientos = self.runner.launched("oracle")
        self.assertEqual([call["thinking"] for call in lanzamientos], ["low", "high"])
        # La rama del reintento se deriva de la anterior y se apoya en ella.
        self.assertEqual(lanzamientos[1]["branch"], "wave2/W2-GA-01/oracle-r2")
        self.assertEqual(lanzamientos[1]["base"], "wave2/W2-GA-01/oracle")
        # `thread send` no acepta `--option`: subir de nivel es un lanzamiento, no un mensaje.
        self.assertEqual(self.runner.sent(), [])
        # El Coder no tenía nada que corregir: no se relanza ni gasta cuota.
        self.assertEqual([call["thinking"] for call in self.runner.launched("coder")], ["low"])
        # El cruce del intento 2 usa la rama nueva.
        self.assertEqual(self.cross_calls[1][2], "wave2/W2-GA-01/oracle-r2")
        # El prompt del relanzamiento es el feedback del Oracle: sigue sin ver al Coder.
        self.assertIn("verificación ciega", lanzamientos[1]["prompt"])
        self.assertNotIn(CODER_SENTINEL, lanzamientos[1]["prompt"])
        estado = self.state(queue)["tickets"]["W2-GA-01"]
        self.assertEqual(estado["thinking"], "high")
        self.assertEqual(estado["oracle_branch"], "wave2/W2-GA-01/oracle-r2")
        self.assertEqual(estado["coder_branch"], "wave2/W2-GA-01/coder")

    def test_con_politica_high_el_reintento_reencauza_sin_relanzar(self) -> None:
        self.single_ticket_repo("Galicia_birth_deduction")
        ticket = self.ticket_of("W2-GA-01")
        self.cross_reports = [
            cross_report(ticket.raw, ok=False, oracle_assertions=["this assertion doesn't hold"]),
            cross_report(ticket.raw, ok=True),
        ]
        queue = self.make_queue(max_retries=2, thinking_policy="high")
        self.assertEqual(queue.run_queue()[0].status, "READY_TO_MERGE")

        self.assertEqual([call["thinking"] for call in self.runner.launched()], ["high", "high"])
        self.assertEqual(len(self.runner.sent()), 1)
        self.assertEqual(self.state(queue)["tickets"]["W2-GA-01"]["thinking"], "high")

    def test_con_politica_low_el_reintento_no_sube(self) -> None:
        self.single_ticket_repo("Galicia_birth_deduction")
        ticket = self.ticket_of("W2-GA-01")
        self.cross_reports = [
            cross_report(ticket.raw, ok=False, oracle_assertions=["this assertion doesn't hold"]),
            cross_report(ticket.raw, ok=True),
        ]
        queue = self.make_queue(max_retries=2, thinking_policy="low")
        queue.run_queue()
        self.assertEqual([call["thinking"] for call in self.runner.launched()], ["low", "low"])
        self.assertEqual(len(self.runner.sent()), 1)

    def test_politica_desconocida(self) -> None:
        self.single_ticket_repo()
        with self.assertRaises(ValueError):
            self.make_queue(thinking_policy="medium")
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as raised:
            rq.main(["--root", str(self.root), "--dry-run", "--thinking-policy", "medium"])
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("invalid choice", err.getvalue())

    def test_el_dry_run_cuenta_low_y_high(self) -> None:
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA,
                    [
                        ticket_payload("W2-GA-01", "Galicia_scale"),
                        ticket_payload("W2-GA-03", "Galicia_birth_deduction"),
                    ],
                )
            }
        )
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(rq.main(["--root", str(self.root), "--dry-run"]), 0)
        printed = out.getvalue()
        self.assertIn("thinking (adaptive): 1 en `low` · 1 en `high`", printed)
        self.assertIn("devShell: se precalienta", printed)

        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rq.main(["--root", str(self.root), "--dry-run", "--thinking-policy", "high"])
        self.assertIn("thinking (high): 0 en `low` · 2 en `high`", out.getvalue())


class NixCacheTest(QueueTestCase):
    """DevShell pre-calentado: un solo `print-dev-env`, shim de `nix` y fallback limpio."""

    NIX_JSON = {
        "bashFunctions": {"_activatePkgs": "…"},
        "variables": {
            "PATH": {"type": "exported", "value": ["/nix/store/aaa-catala/bin", "/usr/bin"]},
            "OCAMLPATH": {"type": "exported", "value": "/nix/store/bbb/lib"},
            "NIX_CC": {"type": "exported", "value": "/nix/store/ccc-gcc/bin/cc"},
            "HOME": {"type": "exported", "value": "/home/queda-fuera"},
        },
    }

    # `PATH` que devuelve `nix develop --command printenv PATH`: el del `shellHook`, que es el único
    # que lleva el `ocamlc` envuelto de `catala-ocamlc` (el que expone `zarith`).

    def fake_run(
        self,
        log: list[list[str]],
        *,
        payload: dict | None = None,
        code: int = 0,
        hook_path: str | None = None,
        hook_code: int = 0,
    ):
        """Emula los dos comandos de Nix: `print-dev-env --json` y el `printenv PATH` del hook."""

        def fake(argv, cwd, stdin=None, env=None):
            log.append(list(argv))
            if list(argv[-2:]) == ["printenv", "PATH"]:
                # El `shellHook` antepone el `ocamlc` envuelto (catala-ocamlc) al PATH del devShell.
                return rq.CommandResult(code, self.HOOKED_PATH + "\n", "")
            salida = json.dumps(payload if payload is not None else self.NIX_JSON)
            return rq.CommandResult(code, salida, "")

        return fake

    HOOKED_PATH = "/nix/store/zzz-catala-ocamlc/bin:/nix/store/aaa-catala/bin:/usr/bin"

    def test_el_path_sale_del_shellhook_y_no_de_print_dev_env(self) -> None:
        # Sin el `shellHook`, clerk no encuentra zarith y todo cruce da «0 de 0».
        log: list[list[str]] = []
        entorno = rq.NixEnvironment(self.root)
        self.assertTrue(entorno.prepare(self.fake_run(log), which=lambda name: "/usr/bin/nix"))
        self.assertIn(["/usr/bin/nix", "develop", "--command", "printenv", "PATH"], log)
        self.assertIn("/nix/store/zzz-catala-ocamlc/bin", (entorno.environ() or {})["PATH"].split(":"))

    def test_sin_path_del_shellhook_no_cachea(self) -> None:
        def fake(argv, cwd, stdin=None, env=None):
            if list(argv[-2:]) == ["printenv", "PATH"]:
                return rq.CommandResult(1, "", "error")
            return rq.CommandResult(0, json.dumps(self.NIX_JSON), "")

        entorno = rq.NixEnvironment(self.root)
        self.assertFalse(entorno.prepare(fake, which=lambda name: "/usr/bin/nix"))
        self.assertIsNone(entorno.environ())

    def test_prepara_el_devshell_y_deja_el_nix_de_guardia(self) -> None:
        log: list[list[str]] = []
        entorno = rq.NixEnvironment(self.root)
        self.assertTrue(entorno.prepare(self.fake_run(log), which=lambda name: "/usr/bin/nix"))

        self.assertEqual(log[0][1:], ["print-dev-env", "--json"])
        env = entorno.environ() or {}
        self.assertTrue(env["PATH"].startswith(str(self.root / rq.NIX_BIN_DIR)))
        self.assertIn("/nix/store/aaa-catala/bin", env["PATH"])
        self.assertEqual(env["OCAMLPATH"], "/nix/store/bbb/lib")
        self.assertIn("NIX_CC", env)  # cualquier NIX_* entra
        self.assertNotIn("HOME", env)  # el resto del devShell no se propaga

        shim = self.root / rq.NIX_BIN_DIR / "nix"
        self.assertTrue(shim.is_file())
        self.assertTrue(shim.stat().st_mode & 0o111)
        texto = shim.read_text(encoding="utf-8")
        self.assertIn("develop", texto)
        self.assertIn("/usr/bin/nix", texto)
        self.assertIn("devShell cacheado", entorno.describe())

    def test_el_path_del_anfitrion_va_detras_del_devshell(self) -> None:
        # Como `nix develop`: sin el PATH del llamador falta `flock` y `clerk_slot.sh` no avanza.
        entorno = rq.NixEnvironment(self.root)
        self.assertTrue(entorno.prepare(self.fake_run([]), which=lambda name: "/usr/bin/nix"))
        with unittest.mock.patch.dict(rq.os.environ, {"PATH": "/run/current-system/sw/bin"}):
            partes = (entorno.environ() or {})["PATH"].split(":")
        self.assertEqual(partes[0], str(self.root / rq.NIX_BIN_DIR))
        self.assertLess(partes.index("/nix/store/aaa-catala/bin"), partes.index("/run/current-system/sw/bin"))

    def test_admite_el_json_plano_de_otras_versiones(self) -> None:
        log: list[list[str]] = []
        entorno = rq.NixEnvironment(self.root)
        plano = {"PATH": "/nix/store/zzz/bin:/usr/bin", "NIX_CC": "/nix/store/ccc"}
        self.assertTrue(
            entorno.prepare(self.fake_run(log, payload=plano), which=lambda name: "/usr/bin/nix")
        )
        self.assertEqual(entorno.variables["NIX_CC"], "/nix/store/ccc")
        # El PATH no sale del JSON, sino del `nix develop` con su `shellHook`.
        self.assertEqual(entorno.variables["PATH"], self.HOOKED_PATH)

    def test_si_print_dev_env_falla_cae_al_nix_develop(self) -> None:
        log: list[list[str]] = []
        entorno = rq.NixEnvironment(self.root)
        self.assertFalse(
            entorno.prepare(
                self.fake_run(log, payload={}, code=1), which=lambda name: "/usr/bin/nix"
            )
        )
        self.assertIsNone(entorno.environ())
        self.assertIn("print-dev-env", entorno.describe())
        self.assertFalse((self.root / rq.NIX_BIN_DIR / "nix").exists())

    def test_sin_json_valido_no_cachea(self) -> None:
        entorno = rq.NixEnvironment(self.root)

        def fake(argv, cwd, stdin=None, env=None):
            return rq.CommandResult(0, "no es json", "")

        self.assertFalse(entorno.prepare(fake, which=lambda name: "/usr/bin/nix"))
        self.assertIsNone(entorno.environ())

    def test_sin_nix_en_el_path_no_hay_cache(self) -> None:
        log: list[list[str]] = []
        entorno = rq.NixEnvironment(self.root)
        self.assertFalse(entorno.prepare(self.fake_run(log), which=lambda name: None))
        self.assertEqual(log, [])
        self.assertIn("nix", entorno.describe())

    def test_desactivado_no_ejecuta_nada(self) -> None:
        log: list[list[str]] = []
        entorno = rq.NixEnvironment(self.root, enabled=False)
        self.assertFalse(entorno.prepare(self.fake_run(log), which=lambda name: "/usr/bin/nix"))
        self.assertEqual(log, [])
        self.assertIn("desactivado", entorno.describe())

    def test_la_cola_pasa_el_entorno_a_las_verificaciones(self) -> None:
        self.single_ticket_repo()
        log: list[list[str]] = []
        queue = self.make_queue(
            run=self.fake_run(log),
            nix=rq.NixEnvironment(self.root),
        )
        # `shutil.which` se parchea para que el test no dependa de si la máquina tiene `nix`: en el
        # runner de GitHub Actions no está y `NixEnvironment.prepare` se quedaba sin caché, con lo
        # que `log` iba vacío y el `log[0]` de abajo reventaba con IndexError.
        with unittest.mock.patch.object(rq.shutil, "which", lambda name: "/usr/bin/nix"):
            queue.run_queue()

        self.assertEqual(log[0][1:], ["print-dev-env", "--json"])
        self.assertTrue(self.cross_envs and self.cross_envs[0] is not None)
        self.assertIn(str(self.root / rq.NIX_BIN_DIR), self.cross_envs[0]["PATH"])
        self.assertEqual(self.verify_envs, [self.cross_envs[0], self.cross_envs[0]])

    def test_la_cola_sin_cache_deja_el_entorno_vacio(self) -> None:
        self.single_ticket_repo()
        queue = self.make_queue()  # el fixture desactiva el caché
        queue.run_queue()
        self.assertEqual(set(self.cross_envs), {None})
        self.assertEqual(set(self.verify_envs), {None})


class RepartoTest(QueueTestCase):
    """Reparto del backlog entre dos máquinas con `--ccaa` y `--exclude-ccaa`."""

    def dry_run(self, *argv: str) -> tuple[int, str, str]:
        """`--dry-run` (o el subcomando pedido) con la salida y el error capturados."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rq.main(["--root", str(self.root), *argv])
        return code, out.getvalue(), err.getvalue()

    def test_ccaa_deja_en_la_cola_solo_su_mitad(self) -> None:
        self.two_ccaa_repo()
        code, out, _err = self.dry_run("--dry-run", "--ccaa", "galicia")

        self.assertEqual(code, 0)
        self.assertIn("reparto: solo galicia", out)
        self.assertIn("W2-GA-01", out)
        self.assertNotIn("W2-CB-01", out)
        self.assertIn("listos (Ready): 1", out)

    def test_exclude_ccaa_deja_la_otra_mitad(self) -> None:
        self.two_ccaa_repo()
        code, out, _err = self.dry_run("--dry-run", "--exclude-ccaa", "cantabria")

        self.assertEqual(code, 0)
        self.assertIn("reparto: todas menos cantabria", out)
        self.assertIn("W2-GA-01", out)
        self.assertNotIn("W2-CB-01", out)

    def test_un_slug_desconocido_es_un_error_de_argumentos(self) -> None:
        self.two_ccaa_repo()
        code, _out, err = self.dry_run("--dry-run", "--ccaa", "galicia", "cantabira")

        self.assertEqual(code, 2)
        self.assertIn("cantabira", err)
        self.assertIn("Disponibles:", err)
        # La errata no puede degenerar en una cola vacía silenciosa.
        self.assertNotIn("No se ha lanzado ningún agente", _out)

    def test_el_solape_entre_ccaa_y_exclude_es_un_error(self) -> None:
        self.two_ccaa_repo()
        code, _out, err = self.dry_run(
            "--dry-run", "--ccaa", "galicia", "cantabria", "--exclude-ccaa", "cantabria"
        )

        self.assertEqual(code, 2)
        self.assertIn("se solapan en: cantabria", err)

    def test_el_reparto_vale_tambien_en_status(self) -> None:
        self.two_ccaa_repo()
        # Con subcomando, las opciones van detrás: `--ccaa` es de longitud variable y se comería el
        # nombre del subcomando si fuera delante.
        code, out, _err = self.dry_run("status", "--ccaa", "cantabria")
        self.assertEqual(code, 0)
        self.assertIn("Estado:", out)

        code, _out, err = self.dry_run("status", "--ccaa", "no_existe")
        self.assertEqual(code, 2)
        self.assertIn("no_existe", err)

    def test_la_cola_filtra_los_tickets_que_lanza(self) -> None:
        self.two_ccaa_repo()
        queue = self.make_queue(ccaa=["galicia"])
        outcomes = queue.run_queue()

        self.assertEqual([outcome.ticket.id for outcome in outcomes], ["W2-GA-01"])
        self.assertEqual({call["ticket"] for call in self.runner.launched()}, {"W2-GA-01"})

        queue = self.make_queue(exclude_ccaa=["galicia"])
        outcomes = queue.run_queue()
        self.assertEqual([outcome.ticket.id for outcome in outcomes], ["W2-CB-01"])

    def test_run_con_un_slug_desconocido_no_lanza_nada(self) -> None:
        self.two_ccaa_repo()
        code, _out, err = self.dry_run("run", "--confirm", "--runner", "mock", "--ccaa", "nada")

        self.assertEqual(code, 2)
        self.assertIn("nada", err)
        self.assertFalse((self.root / rq.STATE_FILE).exists())


class StateTest(QueueTestCase):
    """Persistencia y reanudación tras un corte."""

    def test_el_estado_se_guarda_y_se_reanuda(self) -> None:
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA,
                    [
                        ticket_payload("W2-GA-01", "Galicia_scale"),
                        ticket_payload("W2-GA-02", "Galicia_minimum"),
                    ],
                )
            }
        )
        path = self.root / rq.STATE_FILE
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(
                {
                    "version": 1,
                    "tickets": {
                        "W2-GA-01": {
                            "status": "READY_TO_MERGE",
                            "attempts": 1,
                            "coder_branch": "wave2/W2-GA-01/coder",
                            "oracle_branch": "wave2/W2-GA-01/oracle",
                        },
                        "W2-GA-02": {
                            "status": "RUNNING",
                            "attempts": 1,
                            "coder_branch": "wave2/W2-GA-02/coder",
                            "oracle_branch": "wave2/W2-GA-02/oracle",
                            "coder_thread": "hebra-02",
                        },
                    },
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

        queue = self.make_queue()
        self.assertEqual(queue.resume(), ["W2-GA-02"])
        outcomes = queue.run_queue()

        # El que ya había cruzado no se relanza; el interrumpido sí.
        self.assertEqual([outcome.ticket.id for outcome in outcomes], ["W2-GA-02"])
        self.assertEqual([call["ticket"] for call in self.runner.launched()], ["W2-GA-02"] * 2)
        state = self.state(queue)
        self.assertEqual(state["tickets"]["W2-GA-01"]["status"], "READY_TO_MERGE")
        self.assertEqual(state["tickets"]["W2-GA-02"]["status"], "READY_TO_MERGE")

    def test_un_estado_corrupto_no_tumba_la_cola(self) -> None:
        self.single_ticket_repo()
        path = self.root / rq.STATE_FILE
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{no es json", encoding="utf-8")
        state = rq.QueueState.load(path)
        self.assertEqual(state.tickets, {})
        self.assertEqual(rq.plan_of(rq.discover(self.root), state).count("READY"), 1)

    def test_status_y_dry_run_no_lanzan_nada(self) -> None:
        self.single_ticket_repo()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(rq.main(["--root", str(self.root), "--dry-run"]), 0)
        printed = out.getvalue()
        self.assertIn("listos (Ready): 1", printed)
        self.assertIn("No se ha lanzado ningún agente", printed)

        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(rq.main(["--root", str(self.root), "status"]), 0)
        self.assertIn("vacío", out.getvalue())

    def test_run_sin_confirm_no_lanza(self) -> None:
        self.single_ticket_repo()
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = rq.main(["--root", str(self.root), "run"])
        self.assertEqual(code, 2)
        self.assertIn("--confirm", err.getvalue())
        self.assertFalse((self.root / rq.STATE_FILE).exists())


class RamasEntregadasTest(QueueTestCase):
    """Qué cuenta como entrega: una rama con commits por delante de la base, y nada más."""

    def test_una_rama_con_commits_es_una_entrega(self) -> None:
        git = FakeGit(ahead={"wave2/W2-GA-01/oracle": 3})
        delivery = rq.delivered_role_branch(self.root, "W2-GA-01", "oracle", "", "main", git)
        self.assertTrue(delivery.delivered)
        self.assertEqual((delivery.branch, delivery.commits), ("wave2/W2-GA-01/oracle", 3))
        self.assertIn(["git", "rev-list", "--count", "main..wave2/W2-GA-01/oracle"], git.commands)

    def test_una_rama_con_cero_commits_no_es_una_entrega(self) -> None:
        git = FakeGit(
            ahead={"wave2/W2-GA-01/oracle": 0},
            branches={"wave2/W2-GA-01/oracle": "0" * 40},
        )
        self.assertFalse(
            rq.delivered_role_branch(self.root, "W2-GA-01", "oracle", "", "main", git).delivered
        )

    def test_la_rama_registrada_en_el_estado_gana_a_la_canonica(self) -> None:
        git = FakeGit(ahead={"wave2/W2-GA-01/oracle-r2": 5})
        delivery = rq.delivered_role_branch(
            self.root, "W2-GA-01", "oracle", "wave2/W2-GA-01/oracle-r2", "main", git
        )
        self.assertEqual(delivery.branch, "wave2/W2-GA-01/oracle-r2")

    def test_sin_rama_no_se_declara_entrega(self) -> None:
        self.assertEqual(rq.branch_commits_ahead(self.root, "wave2/X/coder", "main", FakeGit()), -1)
        self.assertEqual(
            rq.delivered_role_branch(self.root, "W2-X-09", "coder", "", "main", FakeGit()),
            rq.RoleDelivery(),
        )

    def test_el_sufijo_libre_esquiva_la_rama_preexistente(self) -> None:
        git = FakeGit(
            ahead={"wave2/W2-GA-01/coder": 0},
            branches={"wave2/W2-GA-01/coder-r1": "0" * 40},
        )
        self.assertEqual(
            rq.free_role_branch(self.root, "W2-GA-01", "coder", "", git),
            "wave2/W2-GA-01/coder-r2",
        )

    def test_sin_colisiones_la_rama_lanzada_es_la_canonica(self) -> None:
        self.assertEqual(
            rq.free_role_branch(self.root, "W2-GA-01", "coder", "", FakeGit()),
            "wave2/W2-GA-01/coder",
        )

    def test_el_relanzamiento_no_acumula_sufijos(self) -> None:
        self.assertEqual(rq.attempt_branch("wave2/W2-GA-01/oracle-r2", 3), "wave2/W2-GA-01/oracle-r3")
        self.assertEqual(rq.attempt_branch("wave2/W2-GA-01/oracle", 2), "wave2/W2-GA-01/oracle-r2")


class ReanudacionInteligenteTest(QueueTestCase):
    """Tras un corte no se relanza lo que ya está entregado: el cruce va directo y no hay falso escalado."""

    def write_state(self, status: str = "RUNNING", **ticket_state) -> None:
        path = self.root / rq.STATE_FILE
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"version": 1, "attempts": 1, "status": status, **ticket_state}
        path.write_text(
            json.dumps({"version": 1, "tickets": {"W2-GA-01": payload}}, ensure_ascii=False),
            encoding="utf-8",
        )

    def test_los_dos_roles_entregados_van_al_cruce_sin_lanzar_agentes(self) -> None:
        self.single_ticket_repo()
        git = FakeGit(ahead={"wave2/W2-GA-01/coder": 2, "wave2/W2-GA-01/oracle": 3})
        self.write_state()

        queue = self.make_queue(run=git)
        self.assertEqual(queue.resume(), ["W2-GA-01"])
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        # Ni un agente lanzado: las dos ramas ya tenían la entrega dentro.
        self.assertEqual(self.runner.launched(), [])
        self.assertEqual(
            self.cross_calls,
            [("W2-GA-01", "wave2/W2-GA-01/coder", "wave2/W2-GA-01/oracle")],
        )
        self.assertEqual(
            sorted(role for _ticket, role, _path in self.verify_calls), ["coder", "oracle"]
        )

    def test_resume_apunta_en_el_estado_las_ramas_ya_entregadas(self) -> None:
        self.single_ticket_repo()
        git = FakeGit(ahead={"wave2/W2-GA-01/coder": 2, "wave2/W2-GA-01/oracle": 3})
        self.write_state()
        queue = self.make_queue(run=git)
        queue.resume()

        historial = " ".join(self.state(queue)["tickets"]["W2-GA-01"]["history"])
        self.assertIn("wave2/W2-GA-01/coder` ya lleva 2 commit(s)", historial)
        self.assertIn("wave2/W2-GA-01/oracle` ya lleva 3 commit(s)", historial)

    def test_con_un_solo_rol_entregado_solo_se_lanza_el_que_falta(self) -> None:
        self.single_ticket_repo()
        git = FakeGit(ahead={"wave2/W2-GA-01/coder": 4})
        self.write_state()

        queue = self.make_queue(run=git)
        queue.resume()
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        lanzados = self.runner.launched()
        self.assertEqual([call["role"] for call in lanzados], ["oracle"])
        self.assertEqual(lanzados[0]["branch"], "wave2/W2-GA-01/oracle")
        self.assertEqual(
            self.cross_calls[0][1:], ("wave2/W2-GA-01/coder", "wave2/W2-GA-01/oracle")
        )

    def test_una_rama_vacia_preexistente_no_escala_por_colision(self) -> None:
        self.single_ticket_repo()
        git = FakeGit(
            ahead={"wave2/W2-GA-01/coder": 0},
            branches={"wave2/W2-GA-01/coder": "0" * 40},
        )
        self.write_state()

        queue = self.make_queue(run=git)
        queue.resume()
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        lanzados = self.runner.launched("coder")
        self.assertEqual(len(lanzados), 1)
        # La rama canónica ya existía: el lanzamiento usa el siguiente sufijo libre.
        self.assertEqual(lanzados[0]["branch"], "wave2/W2-GA-01/coder-r1")

    def test_el_worktree_huerfano_de_una_rama_vacia_se_retira_si_esta_limpio(self) -> None:
        self.single_ticket_repo()
        huerfano = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, huerfano, ignore_errors=True)
        git = FakeGit(
            ahead={"wave2/W2-GA-01/coder": 0},
            branches={"wave2/W2-GA-01/coder": "0" * 40},
            worktrees={"wave2/W2-GA-01/coder": str(huerfano)},
        )

        queue = self.make_queue(run=git)
        queue.run_queue()

        self.assertEqual(
            [command[-1] for command in git.commands_of("git", "worktree", "remove")],
            [str(huerfano)],
        )

    def test_el_worktree_huerfano_sucio_no_se_toca(self) -> None:
        self.single_ticket_repo()
        huerfano = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, huerfano, ignore_errors=True)
        git = FakeGit(
            ahead={"wave2/W2-GA-01/oracle": 0},
            branches={"wave2/W2-GA-01/oracle": "0" * 40},
            worktrees={"wave2/W2-GA-01/oracle": str(huerfano)},
            dirty={str(huerfano)},
        )

        queue = self.make_queue(run=git)
        queue.run_queue()

        self.assertEqual(git.commands_of("git", "worktree", "remove"), [])
        self.assertEqual(self.runner.launched("oracle")[0]["branch"], "wave2/W2-GA-01/oracle-r1")

    def test_el_worktree_del_rol_reutilizado_se_echa_sobre_su_rama(self) -> None:
        """Sin agente al que pedirle el worktree, la cola lo echa sobre la rama entregada."""
        self.single_ticket_repo()
        git = FakeGit(ahead={"wave2/W2-GA-01/coder": 2})
        self.write_state()

        queue = self.make_queue(run=git)
        queue.resume()
        queue.run_queue()

        self.assertEqual(self.worktrees.reused, ["wave2/W2-GA-01/coder"])
        self.assertIn("wave2/W2-GA-01/oracle", self.worktrees.created)

    def test_un_rol_reutilizado_se_relanza_en_el_reintento(self) -> None:
        """Un rol sin hilo vivo no puede recibir `thread send`: el feedback lo relanza."""
        self.single_ticket_repo()
        git = FakeGit(ahead={"wave2/W2-GA-01/coder": 2})
        ticket = self.ticket_of("W2-GA-01")
        self.cross_reports = [
            cross_report(ticket.raw, ok=False, coder_assertions=["no cuadra"]),
            cross_report(ticket.raw, ok=True),
        ]

        queue = self.make_queue(run=git, max_retries=2, thinking_policy="high")
        outcome = queue.run_queue()[0]

        self.assertEqual(outcome.status, "READY_TO_MERGE")
        self.assertEqual(self.runner.sent(), [])
        relanzado = self.runner.launched("coder")[0]
        self.assertEqual(relanzado["branch"], "wave2/W2-GA-01/coder-r2")
        self.assertIn("el cruce ciego sigue en rojo", relanzado["prompt"])
        self.assertEqual(self.cross_calls[1][1], "wave2/W2-GA-01/coder-r2")


class RunnerTest(QueueTestCase):
    """Runner de T3 y runner de mentira."""

    def test_t3_runner_admite_otro_proveedor_y_su_opcion_de_razonamiento(self) -> None:
        commands: list[list[str]] = []

        def fake_run(argv, cwd, stdin_text=None, env=None):
            commands.append(list(argv))
            if argv[:3] == ["t3", "thread", "start"]:
                return rq.CommandResult(0, json.dumps({"threadId": "hilo-oc"}), "")
            return rq.CommandResult(0, "{}", "")

        runner = rq.T3Runner(
            self.root,
            provider="opencode",
            model="opencode-go/deepseek-v4.1-flash",
            effort_option="variant",
            run=fake_run,
        )
        runner.launch(
            self.ticket_only(), "oracle", "PROMPT", base="main",
            branch="wave2/W2-GA-01/oracle", thinking="high",
        )
        argv = commands[0]
        self.assertEqual(argv[argv.index("--provider") + 1], "opencode")
        self.assertEqual(argv[argv.index("--model") + 1], "opencode-go/deepseek-v4.1-flash")
        self.assertEqual(argv[argv.index("--option") + 1], "variant=high")

    def test_run_pasa_el_proveedor_de_la_linea_de_ordenes(self) -> None:
        args = rq.build_parser().parse_args(
            ["run", "--provider", "opencode", "--model", "opencode-go/deepseek-v4.1-flash",
             "--effort-option", "variant"]
        )
        self.assertEqual(
            (args.provider, args.model, args.effort_option),
            ("opencode", "opencode-go/deepseek-v4.1-flash", "variant"),
        )
        defaults = rq.build_parser().parse_args(["run"])
        self.assertEqual(
            (defaults.provider, defaults.model, defaults.effort_option),
            (rq.T3_PROVIDER, rq.T3_MODEL, rq.T3_EFFORT_OPTION),
        )

    def test_t3_runner_construye_el_comando_del_hilo(self) -> None:
        commands: list[list[str]] = []
        stdin: list[str | None] = []

        def fake_run(argv, cwd, stdin_text=None, env=None):
            commands.append(list(argv))
            stdin.append(stdin_text)
            if argv[:3] == ["t3", "thread", "start"]:
                return rq.CommandResult(
                    0,
                    json.dumps(
                        {
                            "threadId": "hilo-1",
                            "thread": {"worktreePath": "/tmp/wt/w2-ga-01-coder"},
                        }
                    ),
                    "",
                )
            return rq.CommandResult(0, "{}", "")

        runner = rq.T3Runner(self.root, run=fake_run)
        run = runner.launch(
            self.ticket_only(),
            "coder",
            "PROMPT",
            base="main",
            branch="wave2/W2-GA-01/coder",
            thinking="low",
        )

        self.assertTrue(run.ok)
        self.assertEqual(run.thread_id, "hilo-1")
        self.assertEqual(run.worktree, "/tmp/wt/w2-ga-01-coder")
        self.assertEqual(run.thinking, "low")
        argv = commands[0]
        self.assertEqual(argv[:3], ["t3", "thread", "start"])
        # El proyecto es la raíz de la cola y el worktree lo crea el servidor con --worktree/--branch.
        self.assertEqual(argv[3], str(self.root))
        self.assertEqual(argv[argv.index("--worktree") + 1], "main")
        self.assertEqual(argv[argv.index("--branch") + 1], "wave2/W2-GA-01/coder")
        self.assertEqual(argv[argv.index("--option") + 1], "thinking=low")
        self.assertEqual(argv[argv.index("--provider") + 1], rq.T3_PROVIDER)
        self.assertEqual(argv[argv.index("--model") + 1], rq.T3_MODEL)
        self.assertIn("--wait", argv)
        self.assertIn("--json", argv)
        self.assertEqual(stdin[0], "PROMPT")
        self.assertIn("W2-GA-01", argv[argv.index("--title") + 1])

    def test_t3_runner_resuelve_el_worktree_con_show(self) -> None:
        """Si `start` no trae la ruta, se pregunta al hilo: `thread show --json` la declara."""
        commands: list[list[str]] = []

        def fake_run(argv, cwd, stdin_text=None, env=None):
            commands.append(list(argv))
            if argv[:3] == ["t3", "thread", "start"]:
                return rq.CommandResult(0, json.dumps({"threadId": "hilo-2"}), "")
            return rq.CommandResult(
                0, json.dumps({"thread": {"worktreePath": "/tmp/wt/x", "branch": "b"}}), ""
            )

        runner = rq.T3Runner(self.root, run=fake_run)
        run = runner.launch(
            self.ticket_only(), "oracle", "P", base="main", branch="rama", thinking="high"
        )
        self.assertEqual(run.worktree, "/tmp/wt/x")
        self.assertEqual(commands[1][:3], ["t3", "thread", "show"])
        self.assertIn("--json", commands[1])

    def test_t3_runner_send_no_lleva_option(self) -> None:
        """`thread send` no acepta `--option`: por eso un reintento que sube de nivel relanza."""
        commands: list[list[str]] = []

        def fake_run(argv, cwd, stdin_text=None, env=None):
            commands.append(list(argv))
            return rq.CommandResult(0, "{}", "")

        runner = rq.T3Runner(self.root, run=fake_run)
        runner.send("hilo-3", "feedback")
        argv = commands[0]
        self.assertEqual(argv[:3], ["t3", "thread", "send"])
        self.assertNotIn("--option", argv)

    def test_politica_de_thinking_del_ticket(self) -> None:
        ticket = self.ticket_only(module="Andalucia_housing_deductions")
        escama = self.ticket_only(ticket_id="W2-GA-01", module="Galicia_scale")
        minimo = self.ticket_only(ticket_id="W2-GA-02", module="Galicia_minimum")
        cierre = self.ticket_only(
            ticket_id="W2-GA-15", module="Galicia_tax_liability", closing=True
        )
        for fino in (escama, minimo, cierre):
            self.assertTrue(rq.requires_careful_thinking(fino))
            self.assertEqual(rq.thinking_for(fino, 1), "high")
        self.assertFalse(rq.requires_careful_thinking(ticket))
        self.assertEqual(rq.thinking_for(ticket, 1), "low")
        self.assertEqual(rq.thinking_for(ticket, 2), "high")  # cualquier reintento sube
        self.assertEqual(rq.thinking_for(ticket, 1, "low"), "low")
        self.assertEqual(rq.thinking_for(ticket, 3, "low"), "low")
        self.assertEqual(rq.thinking_for(escama, 1, "high"), "high")

    def ticket_only(self, ticket_id: str = "W2-GA-01", module: str = "Galicia_scale",
                    closing: bool = False) -> rq.Ticket:
        """Ticket suelto para probar piezas que no necesitan el repo."""
        return rq.Ticket(
            id=ticket_id,
            ccaa=CCAA,
            batch="W2-A",
            module_name=module,
            target_file=f"src/ccaa/2026/galicia/{module.lower()}.catala_en.md",
            test_file=f"src/ccaa/tests/test_{module.lower()}.catala_en.md",
            oracle_test_file=f"src/ccaa/tests/test_{module.lower()}_oracle.catala_en.md",
            depends_on=(),
            articles=(),
            needs_adr=False,
            is_closing=closing,
            fragment="docs/wave2_backlog/galicia.json",
        )

    def test_worktree_factory_usa_mktemp_y_su_propia_rama(self) -> None:
        commands: list[list[str]] = []
        temporary = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, temporary, ignore_errors=True)

        def fake_run(argv, cwd, stdin=None, env=None):
            commands.append(list(argv))
            if argv[:2] == ["mktemp", "-d"]:
                return rq.CommandResult(0, f"{temporary}\n", "")
            return rq.CommandResult(0, "", "")

        factory = rq.WorktreeFactory(self.root, run=fake_run, base="main")
        workspace = factory.create("wave2/W2-GA-01/coder")

        self.assertTrue(workspace.created)
        self.assertEqual(
            commands[1],
            [
                "git",
                "worktree",
                "add",
                "-b",
                "wave2/W2-GA-01/coder",
                str(temporary / "worktree"),
                "main",
            ],
        )
        factory.remove(workspace)
        self.assertEqual(
            commands[-2], ["git", "worktree", "remove", "--force", str(temporary / "worktree")]
        )
        # La rama temporal del rol se borra con `-d`, no con `-D`: si no está fusionada, se queda.
        self.assertEqual(commands[-1], ["git", "branch", "-d", "wave2/W2-GA-01/coder"])
        self.assertTrue(workspace.removed)

    def test_worktree_factory_reutiliza_una_rama_que_ya_existe(self) -> None:
        """La rama sobrante se detecta con `rev-parse`, no leyendo el error de git."""
        commands: list[list[str]] = []
        temporary = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, temporary, ignore_errors=True)

        def fake_run(argv, cwd, stdin=None, env=None):
            commands.append(list(argv))
            if argv[:2] == ["mktemp", "-d"]:
                return rq.CommandResult(0, f"{temporary}\n", "")
            if argv[:3] == ["git", "rev-parse", "--verify"]:
                return rq.CommandResult(0, f"{'0' * 40}\n", "")
            if argv[:3] == ["git", "worktree", "add"] and "-b" in argv:
                return rq.CommandResult(
                    128, "", "fatal: a branch named 'wave2/W2-GA-01/coder' already exists"
                )
            return rq.CommandResult(0, "", "")

        workspace = rq.WorktreeFactory(self.root, run=fake_run).create("wave2/W2-GA-01/coder")
        self.assertTrue(workspace.created)
        self.assertEqual(commands[-1][:3], ["git", "worktree", "add"])
        self.assertNotIn("-b", commands[-1])

    def test_worktree_factory_reutiliza_aunque_git_conteste_traducido(self) -> None:
        """El mensaje de git va traducido en una máquina en español: no puede romper el reintento."""
        commands: list[list[str]] = []
        temporary = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, temporary, ignore_errors=True)

        def fake_run(argv, cwd, stdin=None, env=None):
            commands.append(list(argv))
            if argv[:2] == ["mktemp", "-d"]:
                return rq.CommandResult(0, f"{temporary}\n", "")
            if argv[:3] == ["git", "rev-parse", "--verify"]:
                return rq.CommandResult(0, f"{'0' * 40}\n", "")
            if argv[:3] == ["git", "worktree", "add"] and "-b" in argv:
                return rq.CommandResult(
                    255, "", "fatal: una rama llamada 'wave2/W2-GA-01/coder' ya existe"
                )
            return rq.CommandResult(0, "", "")

        workspace = rq.WorktreeFactory(self.root, run=fake_run).create("wave2/W2-GA-01/coder")
        self.assertTrue(workspace.created, workspace.problems)

    def test_worktree_factory_reuse_se_echa_sobre_la_rama_sin_crear_otra(self) -> None:
        commands: list[list[str]] = []
        temporary = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, temporary, ignore_errors=True)

        def fake_run(argv, cwd, stdin=None, env=None):
            commands.append(list(argv))
            if argv[:2] == ["mktemp", "-d"]:
                return rq.CommandResult(0, f"{temporary}\n", "")
            return rq.CommandResult(0, "", "")

        workspace = rq.WorktreeFactory(self.root, run=fake_run).reuse("wave2/W2-GA-01/coder")
        self.assertTrue(workspace.created)
        self.assertEqual(
            commands[-1],
            ["git", "worktree", "add", str(temporary / "worktree"), "wave2/W2-GA-01/coder"],
        )

    def test_worktree_factory_reuse_usa_el_worktree_donde_ya_esta_echada_la_rama(self) -> None:
        commands: list[list[str]] = []
        listing = (
            "worktree /repo\nHEAD abc\nbranch refs/heads/main\n\n"
            "worktree /t3/worktrees/quod/agente\nHEAD def\n"
            "branch refs/heads/wave2/W2-GA-01/coder\n"
        )

        def fake_run(argv, cwd, stdin=None, env=None):
            commands.append(list(argv))
            if argv[:3] == ["git", "worktree", "list"]:
                return rq.CommandResult(0, listing, "")
            return rq.CommandResult(1, "", "no debería llamarse")

        workspace = rq.WorktreeFactory(self.root, run=fake_run).reuse("wave2/W2-GA-01/coder")
        self.assertTrue(workspace.created)
        self.assertEqual(workspace.path, Path("/t3/worktrees/quod/agente"))
        self.assertIsNone(workspace.temp_dir)
        self.assertFalse(any(argv[:3] == ["git", "worktree", "add"] for argv in commands))

    def test_clasificacion_de_fallos(self) -> None:
        self.assertEqual(rq.failure_kind("", 0), "ok")
        self.assertEqual(rq.failure_kind("Error 429: Too Many Requests", 1), "rate_limit")
        self.assertEqual(rq.failure_kind("rate-limit reached", 1), "rate_limit")
        self.assertEqual(rq.failure_kind("the request timed out", 1), "timeout")
        self.assertEqual(rq.failure_kind("compilation failed", 1), "failure")
        self.assertTrue(rq.AgentRun(ok=False, exit_code=1, output="429").rate_limited)


class WatchTest(QueueTestCase):
    """Modo demonio (`--watch`): el bucle no muere cuando un ticket espera, y sale cuando acaba."""

    def integrate_now(self, ticket: dict) -> None:
        """Integra un ticket ajeno a la cola, como haría el Integrador entre dos ciclos.

        Es el desbloqueo que el demonio tiene que detectar sin intervención humana: la fusión
        (`docs/WAVE2_BACKLOG.json`) y el módulo con código efectivo aparecen en disco mientras el
        proceso duerme.
        """
        path = self.root / rq.AGGREGATED_BACKLOG
        data = json.loads(path.read_text(encoding="utf-8"))
        data["tickets"] = [*(data.get("tickets") or []), ticket]
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        _write_module(self.root, ticket, implemented=True)

    def test_un_ticket_desbloqueado_en_el_segundo_ciclo_se_lanza_solo(self) -> None:
        """El demonio duerme, recarga el estado y descubre el ticket que quedó libre."""
        dependency = ticket_payload("W2-GA-01", "Galicia_scale")
        tickets = [
            dependency,
            ticket_payload("W2-GA-02", "Galicia_minimum", depends_on=["W2-GA-01"]),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets)})

        def sleep_then_integrate(seconds: float) -> None:
            self.sleeps.append(seconds)
            self.integrate_now(dependency)

        queue = self.make_queue(
            watch=True, watch_interval=45.0, sleep=sleep_then_integrate, run=FakeGit()
        )
        outcomes = queue.run_queue(selected=["W2-GA-02"], max_watch_cycles=3)

        self.assertEqual([outcome.ticket.id for outcome in outcomes], ["W2-GA-02"])
        self.assertEqual(outcomes[0].status, "READY_TO_MERGE")
        # Un solo ciclo de espera: el segundo descubrimiento ya encuentra la dependencia integrada.
        self.assertEqual(self.sleeps, [45.0])
        self.assertTrue(any("Bloqueados por depends_on: W2-GA-02" in line for line in self.logs))
        self.assertTrue(
            any("1 ticket(s) abiertos (PENDING: 1)" in line for line in self.logs), self.logs
        )
        self.assertEqual(self.state(queue)["tickets"]["W2-GA-02"]["status"], "READY_TO_MERGE")

    def test_el_estado_se_recarga_y_un_escalado_reencolado_vuelve_a_la_cola(self) -> None:
        """Opus saca un ticket de `ESCALATE_OPUS` editando el estado: el demonio lo relanza solo."""
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        self.cross_reports = [cross_report(ticket.raw, ok=False, oracle_assertions=["no cuadra"])]

        def sleep_then_requeue(seconds: float) -> None:
            self.sleeps.append(seconds)
            # Lo que hace Opus a mano entre dos ciclos, sin tocar el demonio.
            path = self.root / rq.STATE_FILE
            data = json.loads(path.read_text(encoding="utf-8"))
            data["tickets"]["W2-GA-01"]["status"] = "PENDING"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

        queue = self.make_queue(
            watch=True, watch_interval=10.0, max_retries=0, sleep=sleep_then_requeue,
            run=FakeGit(),
        )
        outcomes = queue.run_queue(max_watch_cycles=2)

        self.assertEqual(
            [outcome.status for outcome in outcomes], ["ESCALATE_OPUS", "READY_TO_MERGE"]
        )
        self.assertEqual(self.sleeps, [10.0])
        self.assertEqual(self.state(queue)["tickets"]["W2-GA-01"]["status"], "READY_TO_MERGE")
        self.assertEqual(len(self.runner.launched("coder")), 2)

    def test_sale_limpio_cuando_no_quedan_tickets_pendientes(self) -> None:
        """Sin nada abierto no hay ni un ciclo de espera: el demonio cierra en la primera pasada."""
        self.single_ticket_repo()

        queue = self.make_queue(watch=True, watch_interval=45.0, run=FakeGit())
        outcomes = queue.run_queue(max_watch_cycles=1)

        self.assertEqual([outcome.status for outcome in outcomes], ["READY_TO_MERGE"])
        self.assertEqual(self.sleeps, [])
        self.assertTrue(
            any("no queda ningún ticket abierto" in line for line in self.logs), self.logs
        )

    def test_espera_a_opus_y_sale_al_agotar_los_ciclos(self) -> None:
        """Un alcance que solo tiene escalados no gasta cuota: duerme y sale con `max_watch_cycles`."""
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA, [ticket_payload("W2-GA-01", "Galicia_scale", needs_adr=True)]
                )
            }
        )

        queue = self.make_queue(watch=True, watch_interval=10.0, run=FakeGit())
        self.assertEqual(queue.run_queue(max_watch_cycles=2), [])
        self.assertEqual(self.sleeps, [10.0, 10.0])
        self.assertEqual(self.runner.calls, [])
        self.assertTrue(
            any("2 ciclo(s) de espera agotados" in line for line in self.logs), self.logs
        )

    def test_watch_fetch_actualiza_el_repo_en_cada_ciclo_de_espera(self) -> None:
        """`--watch-fetch` hace un `git fetch origin` por ciclo, sin tocar el árbol de trabajo."""
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA, [ticket_payload("W2-GA-01", "Galicia_scale", needs_adr=True)]
                )
            }
        )
        git = FakeGit()

        queue = self.make_queue(watch=True, watch_interval=5.0, watch_fetch=True, run=git)
        queue.run_queue(max_watch_cycles=2)

        self.assertEqual(git.commands_of("git", "fetch"), [["git", "fetch", "origin"]] * 2)
        self.assertEqual(self.sleeps, [5.0, 5.0])
        self.assertEqual(git.commands_of("git", "worktree"), [])

    def test_un_fetch_fallido_solo_deja_aviso(self) -> None:
        """Sin red el demonio sigue esperando: el fetch es de solo lectura y no escala nada."""
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA, [ticket_payload("W2-GA-01", "Galicia_scale", needs_adr=True)]
                )
            }
        )

        def fake_run(argv, cwd, stdin=None, env=None):
            if list(argv)[:2] == ["git", "fetch"]:
                return rq.CommandResult(128, "", "fatal: unable to access 'https://…'")
            return rq.CommandResult(0, "", "")

        queue = self.make_queue(watch=True, watch_interval=1.0, watch_fetch=True, run=fake_run)
        queue.run_queue(max_watch_cycles=1)

        self.assertTrue(any("`git fetch origin` falló" in line for line in self.logs), self.logs)

    def test_ctrl_c_sale_con_el_estado_guardado_en_disco(self) -> None:
        """Un SIGINT en el ciclo de espera no deja el estado a medias ni relanza lo entregado."""
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum", depends_on=["W2-GA-99"]),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets)})

        def interrupt(_seconds: float) -> None:
            raise KeyboardInterrupt

        queue = self.make_queue(watch=True, watch_interval=1.0, sleep=interrupt, run=FakeGit())
        outcomes = queue.run_queue(max_watch_cycles=3)

        # Lo que ya cruzó antes de la señal no se pierde ni se relanza.
        self.assertEqual([outcome.ticket.id for outcome in outcomes], ["W2-GA-01"])
        self.assertEqual(self.state(queue)["tickets"]["W2-GA-01"]["status"], "READY_TO_MERGE")
        self.assertTrue(any("interrumpido por señal" in line for line in self.logs), self.logs)

    def test_el_alcance_por_ccaa_deja_fuera_las_comunidades_de_la_otra_maquina(self) -> None:
        """`--ccaa` reparte territorios: el demonio no toca los tickets de la otra máquina."""
        self.repo(
            {
                CCAA: fragment_payload(CCAA, [ticket_payload("W2-GA-01", "Galicia_scale")]),
                "navarra": fragment_payload(
                    "navarra",
                    [ticket_payload("W2-NA-01", "Navarra_scale", ccaa="navarra")],
                ),
            }
        )

        queue = self.make_queue(
            watch=True, watch_interval=1.0, ccaa=["navarra"], run=FakeGit()
        )
        outcomes = queue.run_queue(max_watch_cycles=2)

        self.assertEqual([outcome.ticket.id for outcome in outcomes], ["W2-NA-01"])
        self.assertEqual(
            {call["ticket"] for call in self.runner.launched()}, {"W2-NA-01"}
        )
        self.assertNotIn("W2-GA-01", self.state(queue)["tickets"])

    def test_exclude_ccaa_no_duerme_por_los_territorios_ajenos(self) -> None:
        self.repo(
            {
                CCAA: fragment_payload(CCAA, [ticket_payload("W2-GA-01", "Galicia_scale")]),
                "navarra": fragment_payload(
                    "navarra",
                    [ticket_payload("W2-NA-01", "Navarra_scale", ccaa="navarra")],
                ),
            }
        )

        queue = self.make_queue(
            watch=True, watch_interval=1.0, exclude_ccaa=["navarra"], run=FakeGit()
        )
        outcomes = queue.run_queue(max_watch_cycles=2)

        self.assertEqual([outcome.ticket.id for outcome in outcomes], ["W2-GA-01"])
        self.assertEqual(self.sleeps, [])

    def test_los_tickets_filtrados_por_tickets_no_cuentan_como_abiertos(self) -> None:
        """`--tickets` acota también lo que mantiene vivo al demonio."""
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets)})

        queue = self.make_queue(watch=True, watch_interval=1.0, run=FakeGit())
        outcomes = queue.run_queue(selected=["W2-GA-01"], max_watch_cycles=2)

        self.assertEqual([outcome.ticket.id for outcome in outcomes], ["W2-GA-01"])
        self.assertEqual(self.sleeps, [])


class AutoPushTest(QueueTestCase):
    """Respaldo por lotes de la base (`--auto-push-every`) bajo el `flock` de integración."""

    def five_tickets(self) -> None:
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
            ticket_payload("W2-GA-03", "Galicia_birth_deduction"),
            ticket_payload("W2-GA-04", "Galicia_housing_deduction"),
            ticket_payload("W2-GA-05", "Galicia_gross_tax"),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets)})

    def git_of(self, *, push_code: int = 0) -> tuple[list[list[str]], object]:
        commands: list[list[str]] = []

        def fake_run(argv, cwd, stdin=None, env=None):
            commands.append([str(argument) for argument in argv])
            if list(argv)[:2] == ["git", "push"]:
                return rq.CommandResult(push_code, "", "fatal: could not read Username")
            return rq.CommandResult(0, "", "")

        return commands, fake_run

    def test_empuja_cada_dos_fusiones_y_en_el_drenaje_final(self) -> None:
        self.five_tickets()
        commands, fake_run = self.git_of()

        queue = self.make_queue(auto_merge=True, auto_push_every=2, run=fake_run)
        outcomes = queue.run_queue()

        self.assertEqual([outcome.status for outcome in outcomes], ["MERGED"] * 5)
        pushes = [command for command in commands if command[:4] == ["git", "push", "origin", "main"]]
        # Dos por umbral (fusiones 2 y 4) y uno más en el drenaje, que cierra el ticket 5.
        self.assertEqual(len(pushes), 3)
        self.assertEqual(pushes[0], ["git", "push", "origin", "main"])
        self.assertEqual(queue.merges_since_push, 0)
        self.assertTrue(
            any("`git push origin main`: 2 fusión(es) empujadas" in line for line in self.logs),
            self.logs,
        )
        self.assertEqual(len([c for c in commands if c[:2] == ["git", "merge"]]), 10)

    def test_con_dos_fusiones_justas_solo_empuja_una_vez(self) -> None:
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets)})
        commands, fake_run = self.git_of()

        queue = self.make_queue(auto_merge=True, auto_push_every=2, run=fake_run)
        queue.run_queue()

        self.assertEqual(len([c for c in commands if c[:2] == ["git", "push"]]), 1)
        # El lote ya salió: el drenaje no empuja una segunda vez lo mismo.
        self.assertEqual((queue.merges_since_push, queue.unpushed_merges), (0, 0))

    def test_un_push_fallido_no_rompe_la_cola_ni_escala(self) -> None:
        self.five_tickets()
        commands, fake_run = self.git_of(push_code=1)

        queue = self.make_queue(auto_merge=True, auto_push_every=2, run=fake_run)
        outcomes = queue.run_queue()

        # Los cinco siguen integrados: el push es respaldo, no la puerta de la fusión.
        self.assertEqual([outcome.status for outcome in outcomes], ["MERGED"] * 5)
        self.assertEqual(self.state(queue)["tickets"]["W2-GA-05"]["status"], "MERGED")
        self.assertEqual(self.state(queue)["tickets"]["W2-GA-05"]["last_error"], "")
        self.assertEqual([c for c in commands if c[:2] == ["git", "push"]].__len__(), 3)
        # Ni un `git push` por fusión: el lote se reintenta cada N y en el drenaje, no en bucle.
        self.assertEqual(queue.merges_since_push, 0)
        # El lote no se descarta: quedan las cinco fusiones sin empujar para el ciclo siguiente.
        self.assertEqual(queue.unpushed_merges, 5)
        self.assertTrue(
            any(
                "`git push origin main` falló" in line and "sin empujar" in line
                for line in self.logs
            ),
            self.logs,
        )

    def test_sin_auto_merge_no_empuja_nada(self) -> None:
        self.single_ticket_repo()
        commands, fake_run = self.git_of()

        queue = self.make_queue(auto_push_every=2, run=fake_run)
        self.assertEqual(queue.run_queue()[0].status, "READY_TO_MERGE")

        self.assertEqual([c for c in commands if c[:2] == ["git", "push"]], [])
        self.assertEqual((queue.merges_since_push, queue.unpushed_merges), (0, 0))

    def test_el_push_va_dentro_del_flock_de_integracion(self) -> None:
        """El push no puede adelantar a una fusión a medias: mismo cerrojo que `merge()`."""
        import fcntl

        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets)})
        lock_path = self.root / rq.LOCK_FILE
        taken: list[bool] = []

        def fake_run(argv, cwd, stdin=None, env=None):
            if list(argv)[:2] == ["git", "push"]:
                # Un `flock` exclusivo desde otro descriptor del mismo proceso falla si el
                # cerrojo de integración está tomado: es exactamente lo que se quiere comprobar.
                with open(lock_path, "r", encoding="utf-8") as handle:
                    try:
                        fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                    except BlockingIOError:
                        taken.append(True)
                        return rq.CommandResult(0, "", "")
                    taken.append(False)
                    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
            return rq.CommandResult(0, "", "")

        queue = self.make_queue(auto_merge=True, auto_push_every=2, run=fake_run)
        queue.run_queue()

        self.assertEqual(taken, [True])


class ArgumentosTest(QueueTestCase):
    """Validación de `--watch*` y `--auto-push-every` en el CLI y en el constructor."""

    def test_defaults_del_demonio(self) -> None:
        args = rq.build_parser().parse_args(["run"])
        self.assertEqual(
            (args.watch, args.watch_interval, args.watch_fetch, args.auto_push_every),
            (False, rq.DEFAULT_WATCH_INTERVAL, False, 0),
        )
        # El reparto por comunidad es el de `main` (`add_ccaa_arguments`): en el subcomando no pisa
        # el valor del parser principal, que es una tupla vacía.
        self.assertEqual((args.ccaa, args.exclude_ccaa), ((), ()))
        self.assertEqual(rq.DEFAULT_WATCH_INTERVAL, 45.0)

        args = rq.build_parser().parse_args(
            ["run", "--watch", "--watch-interval", "90", "--watch-fetch",
             "--auto-merge", "--auto-push-every", "6"]
        )
        self.assertEqual(
            (args.watch, args.watch_interval, args.watch_fetch, args.auto_push_every),
            (True, 90.0, True, 6),
        )

    def test_watch_interval_tiene_que_ser_positivo(self) -> None:
        self.single_ticket_repo()
        with self.assertRaises(ValueError):
            self.make_queue(watch_interval=0)
        with self.assertRaises(ValueError):
            self.make_queue(watch_interval=-5.0)
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = rq.main(
                ["--root", str(self.root), "run", "--confirm", "--watch", "--watch-interval", "0"]
            )
        self.assertEqual(code, 2)
        self.assertIn("--watch-interval", err.getvalue())

    def test_auto_push_every_no_puede_ser_negativo(self) -> None:
        self.single_ticket_repo()
        with self.assertRaises(ValueError):
            self.make_queue(auto_push_every=-1)
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = rq.main(
                ["--root", str(self.root), "run", "--confirm", "--auto-push-every", "-1"]
            )
        self.assertEqual(code, 2)
        self.assertIn("--auto-push-every", err.getvalue())

    def test_run_pasa_el_demonio_y_avisa_si_falta_auto_merge(self) -> None:
        """`cmd_run` arma la cola con el demonio pedido y avisa de un `--auto-push-every` inútil."""
        self.two_ccaa_repo()
        captured: dict = {}

        class FakeQueue:
            def __init__(self, root, **kwargs):
                captured.update(kwargs)

            def resume(self) -> list[str]:
                return []

            def run_queue(self, selected=None, **_kwargs) -> list:
                captured["selected"] = selected
                return []

        out, err = io.StringIO(), io.StringIO()
        with unittest.mock.patch.object(rq, "Wave2Queue", FakeQueue):
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = rq.main(
                    [
                        "--root", str(self.root), "run", "--confirm",
                        "--watch", "--watch-interval", "7", "--watch-fetch",
                        "--auto-push-every", "3", "--ccaa", "galicia",
                        "--exclude-ccaa", "cantabria", "--tickets", "W2-GA-01",
                    ]
                )
        self.assertEqual(code, 0)
        self.assertIn("sin --auto-merge", err.getvalue())
        self.assertEqual(
            (
                captured["watch"],
                captured["watch_interval"],
                captured["watch_fetch"],
                captured["auto_push_every"],
                captured["ccaa"],
                captured["exclude_ccaa"],
                captured["selected"],
            ),
            (True, 7.0, True, 3, ("galicia",), ("cantabria",), ["W2-GA-01"]),
        )


    def test_la_orden_que_imprime_el_dry_run_se_puede_pegar_tal_cual(self) -> None:
        """La línea de arranque que sugiere el plan tiene que pasar el propio `argparse`."""
        import shlex

        self.single_ticket_repo()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(
                rq.main(["--root", str(self.root), "--dry-run", "--max-workers", "8"]), 0
            )
        hint = next(
            line.strip()
            for line in out.getvalue().splitlines()
            if "run --confirm" in line and "run_wave2_queue.py" in line
        )
        argv = shlex.split(hint.removeprefix("python3 scripts/run_wave2_queue.py"))
        parsed = rq.build_parser().parse_args(argv)
        self.assertEqual((parsed.cmd, parsed.max_workers, parsed.confirm), ("run", 8, True))


class PuertaDeLanzamientoTest(QueueTestCase):
    """`launch: false` y contrato bloqueado no llegan a `READY` ni arrancan un proceso.

    Guarda de las rutas de planificación y ejecución (ADR 038 §17.10). El runner es de mentira y el
    estado vive en memoria: ningún test arranca un agente ni escribe estado persistente.
    """

    def gated_repo(self, **overrides) -> None:
        ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        ticket.update(overrides)
        self.repo({CCAA: fragment_payload(CCAA, [ticket])})

    def test_launch_false_no_entra_en_la_cola_lista(self) -> None:
        self.gated_repo(launch=False, launch_gate="No se lanza hasta la revisión personal")
        plan = rq.plan_of(rq.discover(self.root))
        self.assertEqual([row.status for row in plan.rows], ["NOT_LAUNCHABLE"])
        self.assertEqual(plan.ready, [])
        self.assertIn("'launch' es false", " ".join(plan.rows[0].reasons))
        self.assertIn("revisión personal", " ".join(plan.rows[0].reasons))

    def test_contrato_bloqueado_no_entra_en_la_cola_lista(self) -> None:
        self.gated_repo(
            contract_state="bloqueado",
            scope_states=[{"scope": "Galicia_scale", "state": "bloqueado", "blocked_by": ["D-1"]}],
        )
        plan = rq.plan_of(rq.discover(self.root))
        self.assertEqual([row.status for row in plan.rows], ["NOT_LAUNCHABLE"])
        self.assertEqual(plan.ready, [])
        reasons = " ".join(plan.rows[0].reasons)
        self.assertIn("'contract_state' es 'bloqueado'", reasons)
        self.assertIn("Galicia_scale", reasons)

    def test_el_ticket_lanzable_sigue_listo(self) -> None:
        self.gated_repo()
        plan = rq.plan_of(rq.discover(self.root))
        self.assertEqual([row.status for row in plan.rows], ["READY"])
        self.assertEqual([ticket.id for ticket in plan.ready], ["W2-GA-01"])

    def test_el_plan_de_texto_dice_que_no_es_lanzable(self) -> None:
        self.gated_repo(launch=False, launch_gate="revisión personal")
        plan = rq.plan_of(rq.discover(self.root))
        lines = "\n".join(rq.format_plan(plan, limit=5))
        self.assertIn("No lanzables hasta que la revisión lo levante", lines)
        self.assertIn("W2-GA-01", lines)
        self.assertIn("no lanzables (`launch: false` o contrato bloqueado): 1", lines)

    def test_launch_se_niega_a_arrancar_el_runner(self) -> None:
        self.gated_repo(launch=False, launch_gate="revisión personal")
        queue = self.make_queue()
        ticket = self.ticket_of("W2-GA-01")
        with self.assertRaises(RuntimeError) as error:
            queue._launch(ticket, "coder", "prompt", branch="wave2/W2-GA-01/coder")
        self.assertIn("no se lanza", str(error.exception))
        self.assertEqual(self.runner.kinds, [])
        self.assertEqual(self.runner.calls, [])

    def test_el_bucle_no_lanza_el_ticket_bloqueado(self) -> None:
        self.gated_repo(launch=False, launch_gate="revisión personal")
        queue = self.make_queue()
        queue.run_queue()
        self.assertEqual(self.runner.kinds, [])
        self.assertEqual(self.worktrees.created, [])


if __name__ == "__main__":
    unittest.main()
