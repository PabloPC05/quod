"""Tests de `scripts/qfast19_navarra_prepare.py`, la preparación de los candidatos de Navarra.

Dos capas, como en el simulador de desbloqueo: un **repo sintético** que fija la semántica
(candidatos, dependencias, dudas, vigencia, idempotencia y rollback) y el **Planner congelado de
verdad** para que la lista de 17 y el plan no se separen de lo que dice el fragmento. No se siembra
nada en el repo real: la capa sintética trabajo sobre `tempfile.mkdtemp()` y la real solo lee.
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import qfast19_navarra_prepare as prep  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]

SOURCE_REL = "sources/ccaa/2026/navarra/BON-n-2008-90013.md"

CLERK = """[project]
name = "quod"
include_dirs = ["src"]
default_targets = ["ccaa_2026"]

[[target]]
name = "ccaa_2026"
modules = []
tests = ["src/ccaa/tests/"]
backends = ["ocaml", "python", "c"]
"""

COVERAGE = """# Cobertura

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
"""


def sha256_of_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def ticket(ticket_id: str, module: str, articles: list[str], depends_on: list[str] | None = None) -> dict:
    """Ticket sintético con su `catala-metadata` congelada y sus dos tests."""
    metadata = (
        f"declaration scope {module}:\n"
        "  # Artículo del ticket sintético.\n"
        "  input item_amount content money\n"
        "  output net_amount content money\n"
    )
    stem = module.lower()
    return {
        "id": ticket_id,
        "ccaa": "navarra",
        "wave": 2,
        "title": module,
        "module_name": module,
        "target_file": f"src/ccaa/2026/navarra/{stem}.catala_en.md",
        "test_file": f"src/ccaa/tests/test_{stem}.catala_en.md",
        "oracle_test_file": f"src/ccaa/tests/test_{stem}_oracle.catala_en.md",
        "articles": articles,
        "scopes": [module],
        "using_modules": [],
        "produces": [{"scope": module, "name": "net_amount", "type": "money"}],
        "consumes": [],
        "boundary_thresholds": [],
        "edge_classes": ["negative_money"],
        "edge_classes_strict": True,
        "catala_metadata": metadata,
        "catala_metadata_sha256": sha256_of_text(metadata),
        "source_lines": {"art": f"{SOURCE_REL}:1-3"},
        "batch": "W2-A",
        "depends_on": list(depends_on or []),
        "module_header": f"> Module {module}",
    }


def build_repo(
    tmp: Path,
    tickets: list[dict],
    doubts: list[dict] | None = None,
    decisions: list[dict] | None = None,
    *,
    tax_year: int = 2026,
    effective: str = "2026-04-20",
    sha_override: str | None = None,
) -> Path:
    """Repo mínimo pero fiel: fragmento, decisiones, MANIFEST, fuente fijada, clerk y cobertura."""
    source = tmp / SOURCE_REL
    write(source, "".join(f"linea {number}\n" for number in range(1, 21)))
    data = source.read_bytes()

    fragment = {
        "ccaa": "navarra",
        "wave": 2,
        "source_norm": "CCAA_NAVARRA",
        "batch_order": {"W2-A": "primera"},
        "excluded_2027_notes": [],
        "excluded_2027_notes_checked": "Comprobado sobre el texto fijado: no hay redacción 2027.",
        "open_doubts": doubts or [],
        "tickets": tickets,
    }
    write(tmp / prep.FRAGMENT_PATH, json.dumps(fragment, ensure_ascii=False, indent=1) + "\n")
    fragment_digest = hashlib.sha256((tmp / prep.FRAGMENT_PATH).read_bytes()).hexdigest()

    write(
        tmp / prep.DECISIONS_PATH,
        json.dumps({"fragment_sha256": fragment_digest, "dudas": decisions or []}, ensure_ascii=False) + "\n",
    )
    write(
        tmp / prep.MANIFEST_PATH,
        json.dumps(
            {
                "norms": [
                    {
                        "id": "CCAA_NAVARRA",
                        "ccaa": "navarra",
                        "tax_year": tax_year,
                        "local_path": SOURCE_REL,
                        "sha256": sha_override or hashlib.sha256(data).hexdigest(),
                        "bytes": len(data),
                        "source_effective_date": effective,
                    }
                ]
            },
            ensure_ascii=False,
        )
        + "\n",
    )
    write(tmp / "clerk.toml", CLERK)
    write(tmp / "docs" / "COVERAGE.md", COVERAGE)
    write(tmp / "docs" / "SYMBOLS_INDEX.md", "# Índice de símbolos\n")
    (tmp / "src" / "ccaa" / "tests").mkdir(parents=True, exist_ok=True)
    return tmp


def manifest(root: Path) -> dict[str, str]:
    return prep.tree_manifest(root)


def simple_repo(tmp: Path) -> Path:
    """Tres tickets: A sin nada, B con duda alta y C dependiente de A."""
    tickets = [
        ticket("W2-NA-01", "Synthetic_alpha", ["CCAA_NAVARRA 5"]),
        ticket("W2-NA-02", "Synthetic_beta", ["CCAA_NAVARRA 6"]),
        ticket("W2-NA-03", "Synthetic_gamma", ["CCAA_NAVARRA 7"], depends_on=["W2-NA-01"]),
    ]
    doubts = [
        {
            "id": "D-1",
            "severity": "alta",
            "needs_adr": True,
            "articles": ["CCAA_NAVARRA 6"],
            "question": "¿dos lecturas?",
        }
    ]
    decisions = [
        {"id": "D-1", "alias": "N-D-1", "clase": "decision", "tickets_adr": ["W2-NA-02"], "recongela": False}
    ]
    return build_repo(tmp, tickets, doubts, decisions)


class SyntheticRepoTests(unittest.TestCase):
    """Semántica de la preparación sobre un repo sintético (sin tocar el real)."""

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="qfast19_test_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.root = simple_repo(self.tmp)
        state_dir = Path(tempfile.mkdtemp(prefix="qfast19_state_"))
        self.addCleanup(shutil.rmtree, state_dir, True)
        self.state = state_dir / "estado.json"
        patcher = mock.patch.object(prep, "EXPECTED_CANDIDATES", ("W2-NA-01",))
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_only_the_unblocked_ticket_is_a_candidate(self) -> None:
        simulation, _ = prep.load_simulation(self.root)
        self.assertEqual(prep.candidate_ids(simulation), ("W2-NA-01",))

    def test_blocked_reasons_name_the_doubt(self) -> None:
        simulation, _ = prep.load_simulation(self.root)
        self.assertIn("dudas altas abiertas: N-D-1", " ".join(prep.blocked_reasons(simulation, "W2-NA-02")))

    def test_blocked_reasons_name_the_dependency(self) -> None:
        simulation, _ = prep.load_simulation(self.root)
        self.assertIn("dependencias pendientes", " ".join(prep.blocked_reasons(simulation, "W2-NA-03")))

    def test_plan_creates_three_files_per_ticket(self) -> None:
        plan = prep.build_plan(self.root)
        self.assertEqual(plan.candidates, ("W2-NA-01",))
        self.assertEqual(plan.blocked, ("W2-NA-02", "W2-NA-03"))
        self.assertEqual(len(plan.files), 3)
        self.assertEqual(
            [item.role for item in plan.files], ["module", "test", "oracle"]
        )
        self.assertEqual(plan.coverage_tickets, ("W2-NA-01",))

    def test_plan_is_deterministic(self) -> None:
        self.assertEqual(prep.build_plan(self.root).plan_sha256, prep.build_plan(self.root).plan_sha256)

    def test_prepare_is_idempotent_and_rollback_restores_the_tree(self) -> None:
        before = manifest(self.root)
        plan = prep.build_plan(self.root)
        state = self.state

        actions = prep.prepare(self.root, plan, state)
        self.assertEqual(len(actions), 6, actions)  # 3 ficheros + clerk + cobertura + índice
        seeded = manifest(self.root)
        self.assertEqual(sorted(set(seeded) - set(before)), sorted(item.path for item in plan.files))

        self.assertEqual(prep.prepare(self.root, plan, state), ["sin cambios: los tickets ya estaban preparados"])
        self.assertEqual(manifest(self.root), seeded)

        prep.rollback(self.root, state)
        self.assertEqual(manifest(self.root), before)
        self.assertEqual(json.loads(state.read_text())["created"], [
            {"path": item.path, "sha256": item.sha256} for item in plan.files
        ])

    def test_prepare_rejects_a_blocked_ticket_without_touching_the_tree(self) -> None:
        before = manifest(self.root)
        plan = prep.build_plan(self.root)
        with self.assertRaises(prep.PrepareError) as caught:
            prep.prepare(self.root, plan, self.state, ticket_ids=["W2-NA-02"])
        self.assertIn("no se siembra ningún ticket bloqueado", str(caught.exception))
        self.assertIn("N-D-1", str(caught.exception))
        self.assertEqual(manifest(self.root), before)

    def test_rollback_refuses_to_delete_modified_files(self) -> None:
        plan = prep.build_plan(self.root)
        state = self.state
        prep.prepare(self.root, plan, state)
        module = self.root / plan.files[0].path
        module.write_text(module.read_text(encoding="utf-8") + "\n# trabajo del Coder\n", encoding="utf-8")
        with self.assertRaises(prep.PrepareError) as caught:
            prep.rollback(self.root, state)
        self.assertIn("modificados desde la preparación", str(caught.exception))
        self.assertTrue(module.is_file())

    def test_prepare_refuses_a_state_from_another_plan(self) -> None:
        plan = prep.build_plan(self.root)
        state = self.state
        write(state, json.dumps({"plan_sha256": "0" * 64}) + "\n")
        with self.assertRaises(prep.PrepareError):
            prep.prepare(self.root, plan, state)

    def test_cli_prepare_twice_and_rollback(self) -> None:
        """El comando real: `--prepare` dos veces (idempotente) y `--rollback` deja el árbol igual."""
        before = manifest(self.root)
        argv = ["--root", str(self.root), "--state", str(self.state)]
        with contextlib.redirect_stdout(io.StringIO()) as first:
            self.assertEqual(prep.main([*argv, "--prepare"]), 0)
        self.assertEqual(len(first.getvalue().splitlines()), 6)
        seeded = manifest(self.root)
        with contextlib.redirect_stdout(io.StringIO()) as second:
            self.assertEqual(prep.main([*argv, "--prepare"]), 0)
        self.assertEqual(second.getvalue().strip(), "sin cambios: los tickets ya estaban preparados")
        self.assertEqual(manifest(self.root), seeded)
        with contextlib.redirect_stdout(io.StringIO()) as undone:
            self.assertEqual(prep.main([*argv, "--rollback"]), 0)
        self.assertEqual(len(undone.getvalue().splitlines()), 7)  # 3 borrados + 3 restaurados + directorio
        self.assertEqual(manifest(self.root), before)

    def test_metadata_problems_detect_a_tampered_module(self) -> None:
        plan = prep.build_plan(self.root)
        prep.prepare(self.root, plan, self.state)
        module = self.root / plan.files[0].path
        module.write_text(module.read_text(encoding="utf-8").replace("input item_amount", "input otra_cosa"), encoding="utf-8")
        fragment = json.loads((self.root / prep.FRAGMENT_PATH).read_text(encoding="utf-8"))
        self.assertTrue(prep.metadata_problems(self.root, plan, fragment))

    def test_check_fails_when_something_is_already_seeded(self) -> None:
        plan = prep.build_plan(self.root)
        write(self.root / plan.files[0].path, "sembrado a mano\n")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(prep.cmd_check(self.root), 1)


class VigenciaTests(unittest.TestCase):
    """La vigencia se mide contra el `MANIFEST` y la instantánea fijada, no contra el reloj."""

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="qfast19_vig_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def build(self, **kwargs) -> tuple[Path, dict]:
        tickets = [ticket("W2-NA-01", "Synthetic_alpha", ["CCAA_NAVARRA 5"])]
        root = build_repo(self.tmp, tickets, [], [], **kwargs)
        return root, json.loads((root / prep.FRAGMENT_PATH).read_text(encoding="utf-8"))

    def test_vigencia_ok(self) -> None:
        root, fragment = self.build()
        self.assertEqual(prep.vigencia_problems(root, fragment), [])

    def test_vigencia_rejects_another_tax_year(self) -> None:
        root, fragment = self.build(tax_year=2025)
        self.assertIn("no de 2026", " ".join(prep.vigencia_problems(root, fragment)))

    def test_vigencia_rejects_a_later_consolidation(self) -> None:
        root, fragment = self.build(effective="2027-01-02")
        self.assertIn("posterior al cierre", " ".join(prep.vigencia_problems(root, fragment)))

    def test_vigencia_rejects_a_moved_source(self) -> None:
        root, fragment = self.build(sha_override="0" * 64)
        self.assertIn("no casa con el SHA-256", " ".join(prep.vigencia_problems(root, fragment)))

    def test_vigencia_rejects_source_lines_outside_the_snapshot(self) -> None:
        root, fragment = self.build()
        fragment["tickets"][0]["source_lines"] = {"art": f"{SOURCE_REL}:10-99999"}
        self.assertIn("sale del fichero fijado", " ".join(prep.vigencia_problems(root, fragment)))

    def test_vigencia_rejects_source_lines_of_another_file(self) -> None:
        root, fragment = self.build()
        fragment["tickets"][0]["source_lines"] = {"art": "sources/ccaa/2026/navarra/otro.md:1-2"}
        self.assertIn("no es la instantánea fijada", " ".join(prep.vigencia_problems(root, fragment)))

    def test_vigencia_rejects_a_fragment_without_the_2027_check(self) -> None:
        root, fragment = self.build()
        fragment["excluded_2027_notes_checked"] = ""
        self.assertIn("no documenta la comprobación", " ".join(prep.vigencia_problems(root, fragment)))

    def test_vigencia_rejects_2027_notes_still_present(self) -> None:
        root, fragment = self.build()
        fragment["excluded_2027_notes"] = [{"note": "Téngase en cuenta"}]
        self.assertIn("efectos 2027", " ".join(prep.vigencia_problems(root, fragment)))


class FrozenPlannerTests(unittest.TestCase):
    """El Planner de verdad: 17 candidatos, 51 ficheros y nada sembrado en vivo."""

    def test_candidates_are_the_seventeen_of_the_report(self) -> None:
        simulation, _ = prep.load_simulation(ROOT)
        self.assertEqual(len(prep.EXPECTED_CANDIDATES), 17)
        self.assertEqual(prep.candidate_ids(simulation), prep.EXPECTED_CANDIDATES)
        self.assertEqual(len(simulation.tickets), 45)

    def test_the_blocked_tickets_name_a_reason(self) -> None:
        simulation, _ = prep.load_simulation(ROOT)
        blocked = [ticket.id for ticket in simulation.tickets if ticket.id not in prep.EXPECTED_CANDIDATES]
        self.assertEqual(len(blocked), 28)
        for ticket_id in blocked:
            self.assertTrue(prep.blocked_reasons(simulation, ticket_id), ticket_id)

    def test_plan_of_the_frozen_fragment(self) -> None:
        plan = prep.build_plan(ROOT)
        self.assertEqual(len(plan.files), 51)
        self.assertEqual(len(plan.clerk_modules), 17)
        self.assertEqual(plan.fragment_sha256, hashlib.sha256((ROOT / prep.FRAGMENT_PATH).read_bytes()).hexdigest())
        self.assertEqual(plan.plan_sha256, prep.build_plan(ROOT).plan_sha256)

    def test_nothing_is_seeded_in_the_live_repo(self) -> None:
        plan = prep.build_plan(ROOT)  # falla si algún fichero del plan ya existe
        for item in plan.files:
            self.assertFalse((ROOT / item.path).exists(), item.path)
        self.assertEqual(prep.cmd_check(ROOT), 0)

    def test_a_refrozen_fragment_is_rejected(self) -> None:
        simulation, _ = prep.load_simulation(ROOT)
        with mock.patch.object(prep, "EXPECTED_CANDIDATES", ("W2-NA-01",)):
            with self.assertRaises(prep.PrepareError) as caught:
                prep.candidate_ids(simulation)
        self.assertIn("la lista de candidatos cambió", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
