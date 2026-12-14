"""Ejecución por scope: estados explícitos, errores, timeout y causa raíz."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import support  # primero: deja `scripts/` en sys.path
import scan_symbolic  # noqa: E402


class RunnerCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        self.scopes = support.simple_repo(self.root)
        self.plan_path = self.root / "plan.json"
        self.log_path = self.root / "calls.jsonl"

    def run_scan(self, plan: dict, *extra: str):
        support.write_plan(self.plan_path, plan)
        return support.run_scan(
            support.scan_args(self.root, *extra, plan=self.plan_path, log=self.log_path)
        )

    def scope_record(self, summary: dict, scope: str) -> dict:
        for record in summary["scopes"]:
            if record["scope"] == scope:
                return record
        self.fail(f"el resumen no contiene el scope {scope}")

    def test_clean_run_is_the_only_green(self) -> None:
        code, summary, _stderr = self.run_scan({})
        self.assertEqual(code, 0)
        self.assertTrue(summary["run"]["complete"])
        self.assertEqual(summary["counts"]["status"]["clean"], 3)
        self.assertEqual(summary["counts"]["findings"]["total"], 0)
        self.assertEqual(len(support.invocations(self.log_path)), 3)
        self.assertTrue(all(call["strict"] for call in support.invocations(self.log_path)))

    def test_reproduced_finding(self) -> None:
        code, summary, _stderr = self.run_scan(
            {
                self.scopes["a"]: {
                    "exit": 1,
                    "findings": [support.finding("conflict", "reproduced")],
                }
            }
        )
        self.assertEqual(code, 1)
        record = self.scope_record(summary, f"Employment_gross:{self.scopes['a']}")
        self.assertEqual(record["status"], "reproduced")
        self.assertEqual(summary["counts"]["findings"]["by_kind"], {"conflict": 1})
        self.assertEqual(summary["counts"]["findings"]["by_status"], {"reproduced": 1})

    def test_unknown_is_not_green(self) -> None:
        code, summary, _stderr = self.run_scan(
            {
                self.scopes["a"]: {
                    "exit": 1,
                    "findings": [support.finding("unsupported", "unknown")],
                }
            }
        )
        self.assertEqual(code, 1)
        record = self.scope_record(summary, f"Employment_gross:{self.scopes['a']}")
        # `unsupported` ya no se funde con `unknown`: el resumen dice que no se pudo decidir, no
        # que el decisor se rindiera.
        self.assertEqual(record["status"], "unsupported")
        self.assertNotEqual(summary["counts"]["status"]["unsupported"], 0)
        self.assertEqual(summary["counts"]["status"]["unknown"], 0)

    def test_mismatch_outranks_reproduced(self) -> None:
        code, summary, _stderr = self.run_scan(
            {
                self.scopes["a"]: {
                    "exit": 1,
                    "findings": [
                        support.finding("conflict", "reproduced"),
                        support.finding("gap", "mismatch"),
                    ],
                }
            }
        )
        self.assertEqual(code, 1)
        record = self.scope_record(summary, f"Employment_gross:{self.scopes['a']}")
        self.assertEqual(record["status"], "mismatch")
        self.assertEqual(summary["counts"]["findings"]["by_status"]["mismatch"], 1)

    def test_compiler_diagnostic_is_not_a_runtime_fact(self) -> None:
        """`undefined_variable` es aviso de `typecheck`: ni conflicto fiscal ni `reproduced`."""
        code, summary, _stderr = self.run_scan(
            {
                self.scopes["a"]: {
                    "exit": 1,
                    "findings": [support.finding("undefined_variable", "diagnosed")],
                }
            }
        )
        self.assertEqual(code, 1)
        record = self.scope_record(summary, f"Employment_gross:{self.scopes['a']}")
        self.assertEqual(record["status"], "diagnosed")
        self.assertEqual(summary["counts"]["status"]["reproduced"], 0)
        self.assertEqual(summary["counts"]["diagnostics"]["total"], 1)
        self.assertEqual(
            summary["counts"]["diagnostics"]["by_kind"], {"undefined_variable": 1}
        )

    def test_symbolic_proof(self) -> None:
        code, summary, _stderr = self.run_scan(
            {
                self.scopes["a"]: {
                    "exit": 1,
                    "findings": [support.finding("unreachable", "unsat")],
                }
            }
        )
        self.assertEqual(code, 1)
        record = self.scope_record(summary, f"Employment_gross:{self.scopes['a']}")
        self.assertEqual(record["status"], "symbolic")
        self.assertEqual(summary["counts"]["status"]["symbolic"], 1)

    def test_tool_error_exit_code(self) -> None:
        code, summary, _stderr = self.run_scan(
            {self.scopes["a"]: {"exit": 2, "stderr": "boom: no such scope"}}
        )
        self.assertEqual(code, 1)
        record = self.scope_record(summary, f"Employment_gross:{self.scopes['a']}")
        self.assertEqual(record["status"], "error")
        self.assertEqual(record["reason"], "exit_2")
        self.assertEqual(summary["counts"]["errors_by_reason"], {"exit_2": 1})
        self.assertEqual(summary["counts"]["status"]["clean"], 2)
        self.assertTrue(record["stderr_tail"])

    def test_every_scope_failing_is_a_toolchain_error(self) -> None:
        plan = {
            scope: {"exit": 2, "stderr": "toolchain roto"}
            for scope in (self.scopes["core"], self.scopes["a"], self.scopes["b"])
        }
        code, summary, _stderr = self.run_scan(plan)
        self.assertEqual(code, 2)
        self.assertEqual(summary["counts"]["status"]["error"], 3)

    def test_timeout_is_an_error_with_reason(self) -> None:
        code, summary, _stderr = self.run_scan(
            {self.scopes["a"]: {"sleep": 5, "exit": 0}}, "--scope-timeout", "1"
        )
        self.assertEqual(code, 1)
        record = self.scope_record(summary, f"Employment_gross:{self.scopes['a']}")
        self.assertEqual(record["status"], "error")
        self.assertEqual(record["reason"], "timeout")
        self.assertGreaterEqual(record["duration_ms"], 900)

    def test_unparsable_output_is_an_error(self) -> None:
        code, summary, _stderr = self.run_scan(
            {self.scopes["a"]: {"exit": 0, "stdout": "esto no es json"}}
        )
        self.assertEqual(code, 1)
        record = self.scope_record(summary, f"Employment_gross:{self.scopes['a']}")
        self.assertEqual(record["status"], "error")
        self.assertEqual(record["reason"], "unparsable_json")

    def test_root_cause_groups_merge_equal_findings(self) -> None:
        finding = support.finding("conflict", "reproduced", detail="a vs b")
        code, summary, _stderr = self.run_scan(
            {
                self.scopes["a"]: {"exit": 1, "findings": [finding]},
                self.scopes["b"]: {"exit": 1, "findings": [dict(finding)]},
            }
        )
        self.assertEqual(code, 1)
        groups = summary["root_cause_groups"]
        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0]["type"], "finding")
        self.assertEqual(groups[0]["findings"], 2)
        self.assertEqual(groups[0]["scopes_count"], 2)
        self.assertEqual(groups[0]["sample_scopes"][0].split(":")[0], "Employment_gross")
        self.assertEqual(groups[0]["witness"], {"amount": 100})

    def test_compiler_warnings_group_per_file(self) -> None:
        first = support.finding(
            "undefined_variable",
            "reproduced",
            condition=None,
            detail="",
            positions=[{"file": "src/a.catala_en.md", "line": 1}],
        )
        second = dict(first, positions=[{"file": "src/b.catala_en.md", "line": 1}])
        code, summary, _stderr = self.run_scan(
            {
                self.scopes["a"]: {"exit": 1, "findings": [first]},
                self.scopes["b"]: {"exit": 1, "findings": [second]},
            }
        )
        self.assertEqual(code, 1)
        groups = summary["root_cause_groups"]
        self.assertEqual(len(groups), 2)
        self.assertEqual(
            sorted(group["files"][0] for group in groups),
            ["src/a.catala_en.md", "src/b.catala_en.md"],
        )

    def test_error_root_cause_groups(self) -> None:
        code, summary, _stderr = self.run_scan(
            {
                self.scopes["a"]: {"exit": 2, "stderr": "fallo de dcalc"},
                self.scopes["b"]: {"exit": 2, "stderr": "fallo de dcalc"},
            }
        )
        self.assertEqual(code, 1)
        groups = [group for group in summary["root_cause_groups"] if group["type"] == "error"]
        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0]["findings"], 2)

    def test_worker_cap_and_missing_verifier(self) -> None:
        code, _summary, stderr = self.run_scan({}, "--max-workers", "3")
        self.assertEqual(code, 2)
        self.assertIn("entre 1 y 2", stderr)
        code, _summary, stderr = support.run_scan(
            support.scan_args(self.root, "--verifier", str(self.root / "no-existe.py"))
        )
        self.assertEqual(code, 2)
        self.assertIn("no existe el verificador", stderr)

    def test_list_does_not_analyze(self) -> None:
        plan = {self.scopes["a"]: {"exit": 1, "findings": [support.finding("gap", "reproduced")]}}
        support.write_plan(self.plan_path, plan)
        code, summary, _stderr = support.run_scan(
            support.scan_args(self.root, "--list", plan=self.plan_path, log=self.log_path)
        )
        self.assertEqual(code, 0)
        self.assertEqual(summary["counts"]["scopes_eligible"], 3)
        self.assertEqual(support.invocations(self.log_path), [])


class CommandCase(unittest.TestCase):
    def test_slot_wrapper_is_used_by_default(self) -> None:
        options = scan_symbolic.RunnerOptions(
            root=Path("/tmp"),
            out=Path("/tmp/out"),
            verifier=Path("/tmp/verifier.py"),
            python="python3",
            catala=None,
            use_slot=True,
            scope_timeout=10,
            workers=1,
            quiet=True,
        )
        ref = scan_symbolic.ScopeRef(
            module="M", scope="S", path="src/m.catala_en.md", target="t", group="g"
        )
        command = scan_symbolic.verifier_command(options, ref)
        self.assertEqual(Path(command[0]), scan_symbolic.CLERK_SLOT)
        self.assertIn("--strict", command)
        self.assertIn("--json", command)


if __name__ == "__main__":
    unittest.main()
