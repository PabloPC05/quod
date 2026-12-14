"""Reanudación, cobertura parcial inequívoca y estado corrupto."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import support  # primero: deja `scripts/` en sys.path
import scan_symbolic  # noqa: E402


class ResumeCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        self.scopes = support.simple_repo(self.root)
        self.plan_path = self.root / "plan.json"
        self.log_path = self.root / "calls.jsonl"
        support.write_plan(self.plan_path, {})

    def run_scan(self, *extra: str, plan: dict | None = None):
        if plan is not None:
            support.write_plan(self.plan_path, plan)
        return support.run_scan(
            support.scan_args(self.root, *extra, plan=self.plan_path, log=self.log_path)
        )

    def state_path(self) -> Path:
        return self.root / "scan_out" / "state.jsonl"

    def test_limit_leaves_explicit_not_analyzed(self) -> None:
        code, summary, _stderr = self.run_scan("--limit", "1")
        self.assertEqual(code, 3)
        self.assertFalse(summary["run"]["complete"])
        self.assertEqual(summary["counts"]["scopes"]["analyzed"], 1)
        self.assertEqual(summary["counts"]["scopes"]["not_analyzed"], 2)
        self.assertEqual(summary["counts"]["not_analyzed_by_reason"], {"limit": 2})
        pending = summary["coverage"]["not_analyzed"]
        self.assertEqual(len(pending), 2)
        self.assertTrue(all(item["reason"] == "limit" for item in pending))
        self.assertEqual(len(support.invocations(self.log_path)), 1)

    def test_resume_finishes_pending_in_batches(self) -> None:
        code, _summary, _stderr = self.run_scan("--limit", "1")
        self.assertEqual(code, 3)
        code, summary, _stderr = self.run_scan("--resume", "--limit", "1")
        self.assertEqual(code, 3)
        self.assertEqual(summary["counts"]["scopes"]["reused_from_state"], 1)
        self.assertEqual(summary["counts"]["scopes"]["analyzed"], 2)
        code, summary, _stderr = self.run_scan("--resume")
        self.assertEqual(code, 0)
        self.assertTrue(summary["run"]["complete"])
        self.assertEqual(summary["counts"]["scopes"]["analyzed"], 3)
        self.assertEqual(summary["counts"]["scopes"]["reused_from_state"], 2)
        self.assertEqual(len(support.invocations(self.log_path)), 3)

    def test_group_filter_is_not_a_green(self) -> None:
        support.write_module(self.root, "src/iva/2026/iva_tax_rate.catala_en.md", "Iva_tax_rate", ["IvaRate"])
        support.write_registry(
            self.root,
            {
                "lirpf_2026": ["Fiscal_types", "Employment_gross"],
                "iva_2026": ["Iva_tax_rate"],
            },
        )
        code, summary, _stderr = self.run_scan("--group", "02_w4c_iva")
        self.assertEqual(code, 3)
        self.assertFalse(summary["run"]["complete"])
        self.assertEqual(summary["counts"]["scopes"]["analyzed"], 1)
        reasons = summary["counts"]["not_analyzed_by_reason"]
        self.assertEqual(reasons, {"group_not_selected": 3})
        self.assertEqual(
            [call["scope"] for call in support.invocations(self.log_path)], ["IvaRate"]
        )

    def test_witness_survives_resume(self) -> None:
        code, summary, _stderr = self.run_scan(
            plan={
                self.scopes["a"]: {
                    "exit": 1,
                    "findings": [support.finding("conflict", "reproduced", witness={"amount": 7})],
                }
            }
        )
        self.assertEqual(code, 1)
        record = next(
            item
            for item in summary["scopes"]
            if item["scope"] == f"Employment_gross:{self.scopes['a']}"
        )
        self.assertEqual(record["findings"][0]["witness"], {"amount": 7})
        code, summary, _stderr = self.run_scan("--resume")
        self.assertEqual(code, 1)
        record = next(
            item
            for item in summary["scopes"]
            if item["scope"] == f"Employment_gross:{self.scopes['a']}"
        )
        self.assertEqual(record["findings"][0]["witness"], {"amount": 7})
        self.assertEqual(len(support.invocations(self.log_path)), 3)

    def test_truncated_state_tail_is_discarded(self) -> None:
        self.run_scan()
        with self.state_path().open("a", encoding="utf-8") as handle:
            handle.write('{"scope": "roto"')
        code, summary, _stderr = self.run_scan("--resume")
        self.assertEqual(code, 0)
        self.assertEqual(summary["counts"]["scopes"]["reused_from_state"], 3)

    def test_corrupt_state_is_a_tool_error(self) -> None:
        self.run_scan()
        lines = self.state_path().read_text(encoding="utf-8").splitlines()
        lines.insert(1, "{esto no es json}")
        self.state_path().write_text("\n".join(lines) + "\n", encoding="utf-8")
        code, _summary, stderr = self.run_scan("--resume")
        self.assertEqual(code, 2)
        self.assertIn("estado corrupto", stderr)

    def test_state_version_mismatch_discards_the_record(self) -> None:
        """Un registro de otra versión no se reutiliza, pero tampoco aborta el barrido.

        La versión está en la clave de caché: el registro viejo no se habría reutilizado de todas
        formas, así que fallar el barrido entero solo costaba el trabajo de las otras 775 scopes.
        """
        self.run_scan()
        records = [
            json.loads(line)
            for line in self.state_path().read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        records[-1]["state_version"] = 99
        self.state_path().write_text(
            "\n".join(json.dumps(record) for record in records) + "\n", encoding="utf-8"
        )
        code, summary, _stderr = self.run_scan("--resume")
        self.assertEqual(code, 0)
        self.assertEqual(summary["counts"]["state_discarded"]["version"], 1)
        # Solo el registro tocado se pierde; los demás se reutilizan como siempre.
        self.assertGreaterEqual(summary["counts"]["scopes"]["reused_from_state"], 1)


class MalformedRecordCase(unittest.TestCase):
    """Un registro malformado se descarta; antes tumbaba el barrido con un `KeyError`."""

    def test_registro_sin_estado_se_descarta_sin_tumbar_el_barrido(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            support.simple_repo(root)
            plan = root / "plan.json"
            log = root / "calls.jsonl"
            support.write_plan(plan, {})
            args = support.scan_args(root, plan=plan, log=log)
            code, _summary, _stderr = support.run_scan(args)
            self.assertEqual(code, 0)
            state = root / "scan_out" / "state.jsonl"
            lines = [line for line in state.read_text(encoding="utf-8").splitlines() if line.strip()]
            roto = json.loads(lines[-1])
            roto.pop("status", None)
            lines[-1] = json.dumps(roto)
            state.write_text("\n".join(lines) + "\n", encoding="utf-8")
            code, summary, _stderr = support.run_scan([*args, "--resume"])
            self.assertEqual(code, 0)
            self.assertEqual(summary["counts"]["state_discarded"]["sin_estado"], 1)

    def test_hallazgo_repetido_no_cuenta_dos_veces(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            support.simple_repo(root)
            plan = root / "plan.json"
            log = root / "calls.jsonl"
            finding = {
                "kind": "conflict",
                "status": "reproduced",
                "scope": "GrossIncome",
                "variable": "x",
                "labels": ["a", "b"],
                "positions": [{"file": "m.catala_en.md", "line": 10}],
            }
            support.write_plan(
                plan, {"GrossIncome": {"exit": 1, "findings": [finding, dict(finding)]}}
            )
            code, summary, _stderr = support.run_scan(
                support.scan_args(root, plan=plan, log=log)
            )
            self.assertEqual(code, 1)
            self.assertEqual(summary["counts"]["findings"]["total"], 1)


class CoverageCase(unittest.TestCase):
    def test_not_analyzed_scopes_are_listed_with_reason(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            support.simple_repo(root)
            plan = root / "plan.json"
            log = root / "calls.jsonl"
            support.write_plan(plan, {})
            code, summary, _stderr = support.run_scan(
                support.scan_args(root, "--limit", "2", plan=plan, log=log)
            )
            self.assertEqual(code, 3)
            analyzed = set(summary["coverage"]["analyzed"])
            eligible = set(summary["coverage"]["eligible"])
            pending = summary["coverage"]["not_analyzed"]
            self.assertEqual(len(analyzed), 2)
            self.assertEqual(analyzed | {item["scope"] for item in pending}, eligible)
            self.assertEqual(
                summary["counts"]["scopes"]["analyzed"]
                + summary["counts"]["scopes"]["not_analyzed"],
                summary["counts"]["scopes"]["eligible"],
            )

    def test_summary_is_stable_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            support.simple_repo(root)
            plan = root / "plan.json"
            log = root / "calls.jsonl"
            support.write_plan(plan, {})
            code, summary, _stderr = support.run_scan(
                support.scan_args(root, plan=plan, log=log)
            )
            self.assertEqual(code, 0)
            on_disk = json.loads(
                (root / "scan_out" / "summary.json").read_text(encoding="utf-8")
            )
            self.assertEqual(on_disk["counts"], summary["counts"])
            self.assertEqual(
                [record["scope"] for record in summary["scopes"]],
                summary["coverage"]["analyzed"],
            )
            self.assertNotIn(str(root), json.dumps(summary))


if __name__ == "__main__":
    unittest.main()
