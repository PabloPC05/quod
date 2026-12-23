from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from scripts import check_wave_gate_irpf_2025 as gate


class WaveGateFixture(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for directory in ("scripts", "scripts/tests", "docs/ticket_reports", "sources/lirpf_35_2006/2025",
                          "src/lirpf/2025", "src/lirpf/tests", "tests/golden_aeat/rwo_2025_cache"):
            (self.root / directory).mkdir(parents=True, exist_ok=True)
        repo = Path(__file__).resolve().parents[2]
        for script in ("collect_reports.py", "check_legal_text.py"):
            (self.root / "scripts" / script).write_bytes((repo / "scripts" / script).read_bytes())
        (self.root / "docs/ticket_reports/schema.json").write_bytes((repo / "docs/ticket_reports/schema.json").read_bytes())
        self.module = "Alpha_2025"
        self.ticket = "IR25-01"
        self.module_rel = "src/lirpf/2025/alpha_2025.catala_en.md"
        self.module_file = self.root / self.module_rel
        self.module_file.write_text("> Module Alpha_2025\n\ndeclaration scope AlphaScope:\n  output result content integer\n", encoding="utf-8")
        self.source_rel = "sources/lirpf_35_2006/2025/BOE.md"
        source = self.root / self.source_rel
        source.write_text("Norma legal 2025\n", encoding="utf-8")
        data = source.read_bytes()
        self._write_json("sources/MANIFEST.json", {"norms": [{"id": "LIRPF_2025", "tax_year": 2025,
                        "local_path": self.source_rel, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}]})
        self.coverage_row_state = "auditado"
        self._write_repo_indexes()
        self.coder = self.root / "src/lirpf/tests/test_alpha_2025.catala_en.md"
        self.oracle = self.root / "src/lirpf/tests/test_alpha_2025_oracle.catala_en.md"
        self.coder.write_text("> Using Alpha_2025\nTest Coder; frontera $0.00; u-0.01; u; u+0.01\n", encoding="utf-8")
        self.oracle.write_text("> Using Alpha_2025\nBlind Oracle; frontera $0.00; u-0.01; u; u+0.01\n", encoding="utf-8")
        self._write_auditor()
        self._write_evidence([("capture_a", "complete"), ("capture_b", "complete")])
        self._write_json("tests/golden_aeat/alpha_official.json", {
            "id": "alpha_official", "tax_year": 2025, "source_exercise": 2025,
            "source": "AEAT example", "case_status": "official_aeat_example",
            "inputs": {"Alpha_2025.AlphaScope.input": 1}, "expected_boxes": {"Alpha_2025.AlphaScope.result": 1},
        })

    def tearDown(self) -> None:
        self.temp.cleanup()

    def _write_json(self, relative: str, value: object) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value), encoding="utf-8")

    def _write_repo_indexes(self) -> None:
        (self.root / "clerk.toml").write_text(f'name = "lirpf_2025"\nmodules = ["{self.module}"]\n', encoding="utf-8")
        state = self.coverage_row_state
        coverage = ("## Ejercicio 2025 — LIRPF estatal y CCAA\n\n"
                    "| Ticket | Módulo Catala | Archivo | Estado |\n"
                    "| --- | --- | --- | --- |\n"
                    f"| {self.ticket} | `{self.module}` | `{self.module_rel}` | `{state}` |\n")
        (self.root / "docs/COVERAGE.md").write_text(coverage, encoding="utf-8")
        self._write_json("docs/NORMATIVE_COVERAGE_MAP.json", {"module_mappings": {self.module_rel: {
            "module_name": self.module, "norms": {"LIRPF": ["art-1"]}}}})

    def _write_auditor(self, *, severity: str | None = None, status: str = "ok") -> None:
        report = {"ticket_id": self.ticket, "role": "auditor", "module": self.module,
                  "thresholds_verified": [], "edge_classes_verified": [], "decisions": [],
                  "open_doubts": ([{"article": "1", "summary": "hallazgo", "severity": severity,
                                    "needs_adr": False}] if severity else []),
                  "checks_run": [{"command": "check", "status": status}]}
        self._write_json(f"docs/ticket_reports/{self.ticket}__auditor.json", report)

    def _write_evidence(self, cases: list[tuple[str, str]]) -> None:
        records = []
        for name, status in cases:
            response_name = f"{name}.response.json"
            input_name = f"{name}.json"
            input_data = json.dumps({"case": name}).encode()
            data = json.dumps({"ok": True, "resumen": {"case_id": name}}).encode()
            (self.root / "tests/golden_aeat/rwo_2025_cache" / input_name).write_bytes(input_data)
            (self.root / "tests/golden_aeat/rwo_2025_cache" / response_name).write_bytes(data)
            records.append({"case_id": name, "capture_status": status, "input": {"case": name},
                            "input_file": input_name, "cache_key": f"key-{name}",
                            "endpoint_url": "https://www2.agenciatributaria.gob.es/rwo", "casillas_cents": {"0520": 123},
                            "response_file": response_name, "response_sha256": hashlib.sha256(data).hexdigest()})
        self._write_json("tests/golden_aeat/rwo_2025_cache/MANIFEST.json", {"cases": records})

    def inspect(self) -> gate.ModuleResult:
        return gate.inspect_module(self.root, self.ticket, self.module, self.module_rel,
                                   legal_check=lambda _path: (True, "stub pass"))

    def test_module_without_blind_oracle_fails_closed(self) -> None:
        self.oracle.unlink()
        result = self.inspect()
        self.assertFalse(next(g for g in result.gates if g.name == "oracle_fronteras").passed)

    def test_missing_or_unapproved_auditor_close_fails_closed(self) -> None:
        (self.root / f"docs/ticket_reports/{self.ticket}__auditor.json").unlink()
        self.assertFalse(next(g for g in self.inspect().gates if g.name == "auditor_strict").passed)
        self._write_auditor(severity="alta")
        self.assertFalse(next(g for g in self.inspect().gates if g.name == "auditor_strict").passed)

    def test_fewer_than_two_complete_official_captures_fails_closed(self) -> None:
        self._write_evidence([("capture_a", "complete"), ("capture_b", "incompleta")])
        result = self.inspect()
        evidence = next(g for g in result.gates if g.name == "evidencia_aeat")
        self.assertFalse(evidence.passed)
        self.assertIn("incompleta", evidence.detail)

    def test_module_passing_all_six_gates_passes_strict(self) -> None:
        self.coverage_row_state = "validado_aeat"
        self._write_repo_indexes()
        result = self.inspect()
        self.assertTrue(result.passed, [g.detail for g in result.gates if not g.passed])
        with patch.object(gate, "inspect", return_value=[result]):
            self.assertEqual(gate.main(["--strict", "--modules", self.module, "--root", str(self.root)]), 0)

    def test_2026_import_does_not_match_2025_module(self) -> None:
        tests = self.root / "src/ccaa/tests"
        tests.mkdir(parents=True, exist_ok=True)
        (tests / "test_galicia_scale.catala_en.md").write_text(
            "> Using Galicia_scale\n$0.00; u-0.01; u; u+0.01\n", encoding="utf-8")
        (tests / "test_galicia_scale_oracle.catala_en.md").write_text(
            "> Using Galicia_scale\n$0.00; u-0.01; u; u+0.01\n", encoding="utf-8")

        coder, oracle = gate._find_tests(self.root, "Galicia_scale_2025")

        self.assertEqual(coder, [])
        self.assertEqual(oracle, [])
        boundary = gate._boundary_gate(self.root, "Galicia_scale_2025")
        self.assertFalse(boundary.passed)
        self.assertIn("falta test Coder", boundary.detail)

    def test_combined_2025_coder_and_oracle_are_matched_by_exact_import(self) -> None:
        tests = self.root / "src/ccaa/tests"
        tests.mkdir(parents=True, exist_ok=True)
        coder_path = tests / "test_madrid_2025_core.catala_en.md"
        oracle_path = tests / "test_madrid_2025_oracle.catala_en.md"
        coder_path.write_text(
            "> Using Madrid_scale_2025\n> Using Madrid_minimum_2025\n"
            "frontera u: $0.00; u-0.01; u; u+0.01\n", encoding="utf-8")
        oracle_path.write_text(
            "> Using Madrid_scale_2025\nBlind Oracle; frontera u; $0.00; u-0.01; u; u+0.01\n", encoding="utf-8")

        coder, oracle = gate._find_tests(self.root, "Madrid_scale_2025")

        self.assertEqual(coder, [coder_path])
        self.assertEqual(oracle, [oracle_path])
        boundary = gate._boundary_gate(self.root, "Madrid_scale_2025")
        self.assertTrue(boundary.passed, boundary.detail)
        self.assertIn("test_madrid_2025_core.catala_en.md", boundary.detail)
        self.assertIn("test_madrid_2025_oracle.catala_en.md", boundary.detail)


class RealRepositoryInspection(unittest.TestCase):
    def test_real_report_runs_and_lists_all_2025_modules(self) -> None:
        entries = gate.discover_modules(gate.ROOT)
        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(gate.main(["--report"]), 0)
        report = output.getvalue()
        self.assertTrue(entries)
        self.assertIn("Wave Gate IRPF 2025", report)
        self.assertEqual(sum(f"{module:43}" in line for line in report.splitlines() for _, module, _ in entries), len(entries))


if __name__ == "__main__":
    unittest.main()
