"""Descubrimiento de scopes: registro, metadata, índice y tandas territoriales."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import support  # primero: deja `scripts/` en sys.path
import scan_symbolic  # noqa: E402


def list_repo(root: Path) -> tuple[int, dict, str]:
    return support.run_scan(support.scan_args(root, "--list"))


class DiscoveryCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def test_counts_come_from_metadata_and_registry(self) -> None:
        support.simple_repo(self.root)
        code, summary, _stderr = list_repo(self.root)
        self.assertEqual(code, 0)
        self.assertEqual(summary["counts"]["modules_discovered"], 2)
        self.assertEqual(summary["counts"]["modules_registered"], 2)
        self.assertEqual(summary["counts"]["modules_unregistered"], 0)
        self.assertEqual(summary["counts"]["modules_missing_file"], 0)
        self.assertEqual(summary["counts"]["scopes_discovered"], 3)
        self.assertEqual(summary["counts"]["scopes_eligible"], 3)
        self.assertEqual(summary["counts"]["scopes_skipped"], 0)
        self.assertEqual(summary["problems"], [])

    def test_unregistered_module_is_skipped_and_never_eligible(self) -> None:
        support.simple_repo(self.root)
        support.write_module(
            self.root, "src/lirpf/2026/orphan.catala_en.md", "Orphan", ["OrphanScope"]
        )
        code, summary, _stderr = list_repo(self.root)
        self.assertEqual(code, 0)
        self.assertEqual(summary["counts"]["modules_unregistered"], 1)
        self.assertEqual(summary["counts"]["scopes_eligible"], 3)
        self.assertEqual(summary["counts"]["scopes_skipped"], 1)
        skipped = summary["skipped"]
        self.assertEqual(len(skipped), 1)
        self.assertEqual(skipped[0]["module"], "Orphan")
        self.assertEqual(skipped[0]["scope"], "OrphanScope")
        self.assertEqual(skipped[0]["reason"], "module_not_registered")

    def test_registered_module_without_file_is_a_problem(self) -> None:
        support.simple_repo(self.root)
        support.write_registry(
            self.root, {"lirpf_2026": ["Fiscal_types", "Employment_gross", "Ghost"]}
        )
        code, summary, _stderr = list_repo(self.root)
        self.assertEqual(code, 0)
        self.assertEqual(summary["counts"]["modules_missing_file"], 1)
        kinds = [problem["kind"] for problem in summary["problems"]]
        self.assertIn("registered_module_missing", kinds)

    def test_index_drift_does_not_hide_scopes(self) -> None:
        support.simple_repo(self.root)
        support.write_index(
            self.root,
            {"Employment_gross": ("src/lirpf/2026/employment_gross.catala_en.md", 7)},
        )
        code, summary, _stderr = list_repo(self.root)
        self.assertEqual(code, 0)
        drift = summary["index_drift"]
        self.assertEqual(len(drift), 1)
        self.assertEqual(drift[0]["module"], "Employment_gross")
        self.assertEqual(drift[0]["metadata_scopes"], 2)
        self.assertEqual(drift[0]["index_scopes"], 7)
        # Manda la metadata: un índice desfasado no borra scopes del inventario.
        self.assertEqual(summary["counts"]["scopes_eligible"], 3)

    def test_order_is_core_then_iva_then_ccaa_thirds(self) -> None:
        support.simple_repo(self.root)
        support.write_module(
            self.root, "src/iva/2026/iva_tax_rate.catala_en.md", "Iva_tax_rate", ["IvaRate"]
        )
        for community in ("aragon", "madrid"):
            support.write_module(
                self.root,
                f"src/ccaa/2026/{community}/{community}_scale.catala_en.md",
                f"{community.title()}_scale",
                ["Scale"],
            )
        support.write_registry(
            self.root,
            {
                "lirpf_2026": ["Fiscal_types", "Employment_gross"],
                "iva_2026": ["Iva_tax_rate"],
                "ccaa_2026": ["Aragon_scale", "Madrid_scale"],
            },
        )
        discovery = scan_symbolic.discover(self.root)
        self.assertEqual(
            [ref.id for ref in discovery.scopes],
            [
                "Fiscal_types:CoreScope",
                "Employment_gross:GrossDeductions",
                "Employment_gross:GrossIncome",
                "Iva_tax_rate:IvaRate",
                "Aragon_scale:Scale",
                "Madrid_scale:Scale",
            ],
        )
        self.assertEqual(
            [ref.group for ref in discovery.scopes],
            [
                "01_w1_core_lirpf",
                "01_w1_core_lirpf",
                "01_w1_core_lirpf",
                "02_w4c_iva",
                "08_w2_ccaa_1",
                "08_w2_ccaa_2",
            ],
        )

    def test_thirds_are_contiguous_and_balancing(self) -> None:
        self.assertEqual(
            scan_symbolic.split_thirds([str(index) for index in range(15)]),
            [
                [str(index) for index in range(0, 5)],
                [str(index) for index in range(5, 10)],
                [str(index) for index in range(10, 15)],
            ],
        )
        thirds = scan_symbolic.split_thirds(["a", "b", "c", "d"])
        self.assertEqual([len(third) for third in thirds], [2, 1, 1])


class GroupSelectionCase(unittest.TestCase):
    def test_unknown_group_is_a_tool_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            support.simple_repo(root)
            code, _summary, stderr = support.run_scan(
                support.scan_args(root, "--group", "no-existe")
            )
            self.assertEqual(code, 2)
            self.assertIn("no-existe", stderr)


if __name__ == "__main__":
    unittest.main()
