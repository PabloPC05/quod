"""Tests de `scripts/backlog_fragments.py`, el helper común de los fragmentos del Planner.

Los controles (`check_repo.py`, `check_boundaries.py`, `check_contracts.py`) y la cola no
repiten su propio `glob` sobre `docs/wave2_backlog`: preguntan aquí dónde están los fragmentos
de todas las oleadas, cómo se llama cada uno y a qué target de `clerk.toml` va su módulo. Estos
tests fijan ese contrato con repos sintéticos, para que el helper no dependa del contenido real
del repo.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import backlog_fragments  # noqa: E402

WAVE2_SCHEMA = "docs/wave2_backlog/schema.json"


def write_json(root: Path, relative: str, payload: object) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")


class TemporaryRepoTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()


class FragmentPathsTest(TemporaryRepoTest):
    """`fragment_paths` recorre todas las oleadas, sin los esquemas y en orden estable."""

    def test_recorre_las_oleadas_en_orden_y_sin_esquemas(self) -> None:
        write_json(self.root, "docs/wave2_backlog/schema.json", {"type": "object"})
        write_json(self.root, "docs/wave2_backlog/madrid.json", {"ccaa": "madrid", "tickets": []})
        write_json(self.root, "docs/wave2_backlog/aragon.json", {"ccaa": "aragon", "tickets": []})
        write_json(
            self.root, "docs/wave4_backlog/sociedades.json", {"wave": "4", "tickets": []}
        )
        write_json(
            self.root, "docs/wave5_backlog/isd_donaciones.json", {"wave": "5", "tickets": []}
        )
        write_json(self.root, "docs/wave6_backlog/pendiente.json", {"wave": "6", "tickets": []})

        paths = [path.relative_to(self.root).as_posix() for path in backlog_fragments.fragment_paths(self.root)]
        self.assertEqual(
            paths,
            [
                "docs/wave2_backlog/aragon.json",
                "docs/wave2_backlog/madrid.json",
                "docs/wave4_backlog/sociedades.json",
                "docs/wave5_backlog/isd_donaciones.json",
                "docs/wave6_backlog/pendiente.json",
            ],
        )

    def test_filtra_por_oleada(self) -> None:
        write_json(self.root, "docs/wave2_backlog/madrid.json", {"ccaa": "madrid", "tickets": []})
        write_json(self.root, "docs/wave4_backlog/sociedades.json", {"wave": "4", "tickets": []})
        paths = backlog_fragments.fragment_paths(self.root, waves={"4"})
        self.assertEqual([path.name for path in paths], ["sociedades.json"])

    def test_sin_directorios_de_fragmentos_no_hay_nada(self) -> None:
        self.assertEqual(backlog_fragments.fragment_paths(self.root), [])
        self.assertEqual(backlog_fragments.fragment_dirs(self.root), [])


class NamingTest(TemporaryRepoTest):
    """`fragment_slug` y `fragment_wave`: el nombre y la oleada de cada fragmento."""

    def test_el_slug_es_la_ccaa_o_el_identifier(self) -> None:
        wave2 = self.root / "docs/wave2_backlog/galicia.json"
        wave4 = self.root / "docs/wave4_backlog/sociedades.json"
        self.assertEqual(
            backlog_fragments.fragment_slug({"ccaa": "galicia"}, wave2), "galicia"
        )
        self.assertEqual(
            backlog_fragments.fragment_slug({"identifier": "sociedades"}, wave4), "sociedades"
        )
        self.assertEqual(backlog_fragments.fragment_slug({}, wave4), "sociedades")

    def test_la_oleada_es_la_declarada_o_la_del_directorio(self) -> None:
        wave5 = self.root / "docs/wave5_backlog/isd_donaciones.json"
        self.assertEqual(backlog_fragments.fragment_wave({"wave": "5"}, wave5), "5")
        self.assertEqual(backlog_fragments.fragment_wave({"wave": 5}, wave5), "5")
        self.assertEqual(backlog_fragments.fragment_wave({}, wave5), "5")
        self.assertEqual(backlog_fragments.wave_of_dir(self.root / "docs/bloque0_backlog.json"), "")

    def test_find_fragment_y_fragment_rel(self) -> None:
        write_json(self.root, "docs/wave4_backlog/sociedades.json", {"identifier": "sociedades", "tickets": []})
        write_json(self.root, "docs/wave2_backlog/galicia.json", {"ccaa": "galicia", "tickets": []})
        found = backlog_fragments.find_fragment(self.root, "sociedades")
        self.assertEqual(found, self.root / "docs/wave4_backlog/sociedades.json")
        self.assertIsNone(backlog_fragments.find_fragment(self.root, "madrid"))
        # Sin fragmento, `fragment_rel` sigue nombrando la ruta histórica de la Oleada 2.
        self.assertEqual(
            backlog_fragments.fragment_rel(self.root, "madrid"), "docs/wave2_backlog/madrid.json"
        )
        self.assertEqual(
            backlog_fragments.fragment_rel(self.root, "sociedades"),
            "docs/wave4_backlog/sociedades.json",
        )

    def test_find_ticket_cruza_las_oleadas(self) -> None:
        write_json(
            self.root,
            "docs/wave2_backlog/galicia.json",
            {"ccaa": "galicia", "tickets": [{"id": "W2-GA-01", "module_name": "Galicia_uno"}]},
        )
        write_json(
            self.root,
            "docs/wave5_backlog/isd_donaciones.json",
            {"identifier": "isd_donaciones", "tickets": [{"id": "W5-ISD-01", "module_name": "Isd_uno"}]},
        )
        found = backlog_fragments.find_ticket(self.root, "W5-ISD-01")
        self.assertIsNotNone(found)
        ticket, fragment, path = found
        self.assertEqual(ticket["module_name"], "Isd_uno")
        self.assertEqual(fragment["identifier"], "isd_donaciones")
        self.assertEqual(path.name, "isd_donaciones.json")
        self.assertIsNone(backlog_fragments.find_ticket(self.root, "W9-XX-99"))


class TicketSourcePathsTest(TemporaryRepoTest):
    """Lo que declara tickets: fusiones primero, fragmentos después y el bloque 0 al final."""

    def test_orden_de_las_fuentes(self) -> None:
        write_json(self.root, "docs/WAVE1_BACKLOG.json", {"tickets": []})
        write_json(self.root, "docs/WAVE2_BACKLOG.json", {"tickets": []})
        write_json(self.root, "docs/bloque0_backlog.json", {"wave": "1", "tickets": []})
        write_json(self.root, "docs/wave2_backlog/galicia.json", {"ccaa": "galicia", "tickets": []})
        write_json(self.root, "docs/wave4_backlog/sociedades.json", {"wave": "4", "tickets": []})
        paths = [path.name for path in backlog_fragments.ticket_source_paths(self.root)]
        self.assertEqual(
            paths,
            [
                "WAVE1_BACKLOG.json",
                "WAVE2_BACKLOG.json",
                "galicia.json",
                "sociedades.json",
                "bloque0_backlog.json",
            ],
        )
        self.assertEqual(
            [path.name for path in backlog_fragments.backlog_paths(self.root)],
            ["WAVE1_BACKLOG.json", "WAVE2_BACKLOG.json"],
        )

    def test_sin_bloque0_no_aparece(self) -> None:
        write_json(self.root, "docs/WAVE1_BACKLOG.json", {"tickets": []})
        self.assertIsNone(backlog_fragments.bloque0_path(self.root))
        self.assertEqual(
            [path.name for path in backlog_fragments.ticket_source_paths(self.root)],
            ["WAVE1_BACKLOG.json"],
        )


class TargetsTest(unittest.TestCase):
    """El target de `clerk.toml` y el directorio de tests de cada área."""

    def test_target_por_area(self) -> None:
        self.assertEqual(
            backlog_fragments.clerk_target_for("src/ccaa/2026/galicia/galicia_isd_tariff.catala_en.md"),
            "ccaa_2026",
        )
        self.assertEqual(
            backlog_fragments.clerk_target_for("src/lis/2026/lis_taxable_base.catala_en.md"),
            "lis_2026",
        )
        self.assertEqual(
            backlog_fragments.clerk_target_for("src/lirpf/2026/capital_gains_rules.catala_en.md"),
            "lirpf_2026",
        )

    def test_un_fichero_fuera_de_src_no_tiene_target(self) -> None:
        with self.assertRaises(ValueError):
            backlog_fragments.clerk_target_for("docs/wave4_backlog/sociedades.json")

    def test_directorio_de_tests_del_area(self) -> None:
        self.assertEqual(
            backlog_fragments.tests_dir_for("src/lis/2026/lis_provisions.catala_en.md"),
            "src/lis/tests/",
        )
        self.assertEqual(
            backlog_fragments.tests_dir_for("src/ccaa/2026/galicia/galicia_isd_tariff.catala_en.md"),
            "src/ccaa/tests/",
        )


class DigestTest(unittest.TestCase):
    """La huella de una spec congelada, en la forma en que la declara el backlog."""

    def test_sha256_en_minusculas_sin_prefijo(self) -> None:
        self.assertEqual(
            backlog_fragments.digest("x"),
            "2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881",
        )
        self.assertEqual(len(backlog_fragments.digest("")), 64)


if __name__ == "__main__":
    unittest.main()
