"""Tests de `scripts/qnext19_navarra_unblock.py`, el simulador de desbloqueo de Navarra.

Dos capas: un fragmento **sintético** para fijar la semántica (cierre transitivo, rondas por lote,
escenarios y guardas de artículo) y el **fragmento congelado de verdad** para que el informe no se
separe del Planner: si alguien recongela `navarra.json`, el SHA-256 del fichero de decisiones deja
de casar y estos tests lo dicen.
"""

from __future__ import annotations

import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import qnext19_navarra_unblock as sim  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def sha256_of_text(text: str) -> str:
    """Huella de un texto, la misma que la del fichero que lo contiene."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def ticket(ticket_id: str, batch: str, depends_on=(), articles=()) -> dict:
    return {
        "id": ticket_id,
        "batch": batch,
        "module_name": ticket_id.replace("-", "_"),
        "target_file": f"src/ccaa/2026/navarra/{ticket_id.lower()}.catala_en.md",
        "articles": list(articles),
        "depends_on": list(depends_on),
    }


def doubt(doubt_id: str, severity: str, articles, alias: str | None = None) -> dict:
    return {
        "id": doubt_id,
        "severity": severity,
        "needs_adr": True,
        "articles": list(articles),
    }


def synthetic_fragment() -> dict:
    """Cuatro tickets en dos lotes: A y C sin dependencias, B ← A, D ← B."""
    return {
        "tickets": [
            ticket("W2-NA-01", "W2-A", articles=["CCAA_NAVARRA 5"]),
            ticket("W2-NA-02", "W2-A", depends_on=["W2-NA-01"], articles=["CCAA_NAVARRA 6"]),
            ticket("W2-NA-03", "W2-A", articles=["CCAA_NAVARRA 52"]),
            ticket("W2-NA-04", "W2-B", depends_on=["W2-NA-02"], articles=["CCAA_NAVARRA 62.9"]),
        ],
        "batch_order": {"W2-A": "primera", "W2-B": "posterior a A"},
        "closing_interface": {"ticket": "W2-NA-04"},
        "open_doubts": [
            doubt("D-1", "alta", ["CCAA_NAVARRA 52 ter"]),
            doubt("D-2", "alta", ["CCAA_NAVARRA 62.9.b).b’).2.º"]),
            doubt("D-3", "media", ["CCAA_NAVARRA 6"]),
        ],
    }


def synthetic_decisions(fragment: dict) -> dict:
    return {
        "fragment_sha256": sha256_of_text(json.dumps(fragment, ensure_ascii=False)),
        "dudas": [
            {"id": "D-1", "alias": "N-D-1", "clase": "texto", "tickets_adr": ["W2-NA-03"]},
            {"id": "D-2", "alias": "N-D-2", "clase": "decision", "tickets_adr": ["W2-NA-04"]},
            {"id": "D-3", "alias": "N-D-3", "clase": "texto", "tickets_adr": []},
        ],
    }


def build(fragment: dict, decisions: dict) -> sim.Simulation:
    tickets = sim.tickets_of(fragment)
    return sim.Simulation(
        fragment=fragment,
        decisions=decisions,
        tickets=tickets,
        doubts=sim.doubts_of(fragment, decisions, tickets),
        fragment_sha256=sha256_of_text(json.dumps(fragment, ensure_ascii=False)),
    )


class ArticleCoversTest(unittest.TestCase):
    def test_exact_match(self):
        self.assertTrue(sim.article_covers("CCAA_NAVARRA 64.1", "CCAA_NAVARRA 64.1"))

    def test_nested_letter_and_ordinal(self):
        self.assertTrue(sim.article_covers("CCAA_NAVARRA 62.9.b).b’).2.º", "CCAA_NAVARRA 62.9"))
        self.assertTrue(sim.article_covers("CCAA_NAVARRA 62.9.b), párrafo final", "CCAA_NAVARRA 62.9"))

    def test_comma_separator(self):
        self.assertTrue(sim.article_covers("CCAA_NAVARRA 75, regla 4.ª", "CCAA_NAVARRA 75"))

    def test_sub_variant_is_a_different_article(self):
        self.assertFalse(sim.article_covers("CCAA_NAVARRA 52 ter", "CCAA_NAVARRA 52"))
        self.assertFalse(sim.article_covers("CCAA_NAVARRA 68 quater.4", "CCAA_NAVARRA 68"))
        self.assertFalse(sim.article_covers("CCAA_NAVARRA 68 quinquies.C.7", "CCAA_NAVARRA 68"))

    def test_sub_variant_matches_its_own_article(self):
        self.assertTrue(sim.article_covers("CCAA_NAVARRA 68 quater.4", "CCAA_NAVARRA 68 quater"))

    def test_unrelated_article(self):
        self.assertFalse(sim.article_covers("CCAA_NAVARRA 7.a)", "CCAA_NAVARRA 6"))
        self.assertFalse(sim.article_covers("CCAA_NAVARRA 5 bis", "CCAA_NAVARRA 5"))  # variante
        self.assertFalse(sim.article_covers("CCAA_NAVARRA 5.1", "CCAA_NAVARRA 5.2"))


class GraphTest(unittest.TestCase):
    def setUp(self):
        fragment = synthetic_fragment()
        self.simulation = build(fragment, synthetic_decisions(fragment))

    def test_closure(self):
        self.assertEqual(self.simulation.closure("W2-NA-01"), frozenset())
        self.assertEqual(self.simulation.closure("W2-NA-02"), frozenset({"W2-NA-01"}))
        self.assertEqual(self.simulation.closure("W2-NA-04"), frozenset({"W2-NA-01", "W2-NA-02"}))

    def test_depth(self):
        self.assertEqual(self.simulation.depth("W2-NA-01"), 0)
        self.assertEqual(self.simulation.depth("W2-NA-02"), 1)
        self.assertEqual(self.simulation.depth("W2-NA-04"), 2)

    def test_dependents(self):
        self.assertEqual(self.simulation.dependents("W2-NA-01"), ["W2-NA-02", "W2-NA-04"])
        self.assertEqual(self.simulation.dependents("W2-NA-04"), [])

    def test_rounds_respect_batch_floor(self):
        self.assertEqual(self.simulation.round_of("W2-NA-01"), 0)
        self.assertEqual(self.simulation.round_of("W2-NA-02"), 1)
        # W2-NA-04 no depende de nada del lote A que le obligue, pero su lote va después.
        self.assertGreaterEqual(self.simulation.round_of("W2-NA-04"), 2)

    def test_cycle_is_reported(self):
        fragment = copy.deepcopy(synthetic_fragment())
        fragment["tickets"][0]["depends_on"] = ["W2-NA-02"]
        simulation = build(fragment, synthetic_decisions(fragment))
        self.assertTrue(any("ciclo" in problem for problem in simulation.checks()))

    def test_batch_regression_is_reported(self):
        fragment = copy.deepcopy(synthetic_fragment())
        # Un ticket del primer lote que depende de uno del segundo: lote mal puesto.
        fragment["tickets"][0]["depends_on"] = ["W2-NA-04"]
        simulation = build(fragment, synthetic_decisions(fragment))
        self.assertTrue(any("lote posterior" in problem for problem in simulation.checks()))


class ScenarioTest(unittest.TestCase):
    def setUp(self):
        fragment = synthetic_fragment()
        self.simulation = build(fragment, synthetic_decisions(fragment))

    def test_binding_ignores_sub_variants(self):
        # D-1 habla del 52 ter y el único ticket con el 52 es el 03: el cruce por artículos no lo toca.
        doubt = self.simulation.doubts[0]
        self.assertEqual(doubt.tickets_articles, ())
        # La columna del ADR sí lo declara, y la simulación une las dos fuentes.
        self.assertEqual(self.simulation.doubt_tickets(doubt), ["W2-NA-03"])

    def test_unlockable_by_scenario(self):
        # El 03 espera a la duda que declara el ADR; el 02, a su dependencia.
        self.assertEqual(self.simulation.unlockable("hoy"), ["W2-NA-01"])
        self.assertEqual(self.simulation.unlockable("texto"), ["W2-NA-01", "W2-NA-03"])
        self.assertEqual(self.simulation.unlockable("decision"), ["W2-NA-01", "W2-NA-03"])

    def test_unlockable_after_merging_dependencies(self):
        merged = ["W2-NA-01", "W2-NA-02"]
        self.assertEqual(self.simulation.unlockable("hoy", merged), ["W2-NA-01", "W2-NA-02"])
        self.assertEqual(
            self.simulation.unlockable("decision", merged + ["W2-NA-04"]),
            ["W2-NA-01", "W2-NA-02", "W2-NA-03", "W2-NA-04"],
        )

    def test_closable_uses_union_of_bindings(self):
        # D-2 cae en el 62.9 → el ticket 04 no es cerrable hasta decidirla.
        self.assertFalse(self.simulation.closable("W2-NA-04", "hoy"))
        self.assertFalse(self.simulation.closable("W2-NA-04", "texto"))
        self.assertTrue(self.simulation.closable("W2-NA-04", "decision"))

    def test_unknown_scenario(self):
        with self.assertRaises(ValueError):
            self.simulation.unlockable("mañana")


class DecisionsFileTest(unittest.TestCase):
    def setUp(self):
        self.fragment = sim.load_fragment(ROOT / sim.FRAGMENT_PATH)
        self.decisions = sim.load_decisions(ROOT / sim.DECISIONS_PATH)
        tickets = sim.tickets_of(self.fragment)
        self.simulation = sim.Simulation(
            fragment=self.fragment,
            decisions=self.decisions,
            tickets=tickets,
            doubts=sim.doubts_of(self.fragment, self.decisions, tickets),
            fragment_sha256=sim.sha256_of(ROOT / sim.FRAGMENT_PATH),
        )

    def test_frozen_fragment_shape(self):
        self.assertEqual(len(self.simulation.tickets), 45)
        self.assertEqual(len(self.simulation.doubts), 30)
        self.assertEqual(sum(1 for doubt in self.simulation.doubts if doubt.is_alta), 19)
        self.assertEqual(len(self.simulation.rounds()), 11)

    def test_invariants_hold(self):
        self.assertEqual(self.simulation.checks(), [])

    def test_closing_ticket_is_deepest(self):
        closing = self.fragment["closing_interface"]["ticket"]
        self.assertEqual(closing, "W2-NA-38")
        self.assertEqual(
            self.simulation.depth(closing),
            max(self.simulation.depth(ticket.id) for ticket in self.simulation.tickets),
        )

    def test_scenarios_are_monotone(self):
        counts = [
            len(self.simulation.unlockable(scenario))
            for scenario in ("hoy", "texto", "decision", "ratificado")
        ]
        self.assertEqual(counts, [17, 24, 28, 30])
        self.assertEqual(
            counts[-1], len([ticket for ticket in self.simulation.tickets if self.simulation.launchable(ticket.id)])
        )

    def test_three_tickets_wait_for_a_source(self):
        # Las tres dudas de clase `fuente` (N-D-19, N-D-25, N-D-29) dejan fuera a 35, 37 y 42.
        pending = [
            ticket.id
            for ticket in self.simulation.tickets
            if not self.simulation.closable(ticket.id, "decision")
        ]
        self.assertEqual(pending, ["W2-NA-35", "W2-NA-37", "W2-NA-42"])

    def test_recongelado_list(self):
        self.assertEqual(self.simulation.recongelado(), ["W2-NA-10", "W2-NA-25", "W2-NA-35", "W2-NA-42"])

    def test_binding_discrepancies_are_visible(self):
        aliases = {row["duda"] for row in self.simulation.binding_discrepancies()}
        self.assertIn("N-D-6", aliases)
        self.assertIn("N-D-29", aliases)
        # El ADR no le pone ticket al 62.3/62.4; el articulado los mete en el 37.
        row = next(row for row in self.simulation.binding_discrepancies() if row["duda"] == "N-D-29")
        self.assertEqual(row["adr"], [])
        self.assertEqual(row["articulos"], ["W2-NA-37"])

    def test_cli_check(self):
        self.assertEqual(sim.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
