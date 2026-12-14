"""Caché: invalidación por commit, toolchain, verificador y dependencias transitivas."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import support  # primero: deja `scripts/` en sys.path
import scan_symbolic  # noqa: E402


class CacheKeyCase(unittest.TestCase):
    def setUp(self) -> None:
        self.ref = scan_symbolic.ScopeRef(
            module="Top",
            scope="TopScope",
            path="src/lirpf/2026/top.catala_en.md",
            target="lirpf_2026",
            group="01_w1_core_lirpf",
        )
        self.base = {
            "commit": "a" * 40,
            "verifier_sha256": "b" * 64,
            "toolchain": {"catala": "1.3.2", "python": "3.14.10"},
            "dependencies": "c" * 64,
        }

    def key(self, **overrides):
        payload = dict(self.base)
        payload.update(overrides)
        return scan_symbolic.cache_key(self.ref, **payload)

    def test_same_inputs_same_key(self) -> None:
        self.assertEqual(self.key(), self.key())

    def test_commit_invalidates(self) -> None:
        self.assertNotEqual(self.key(), self.key(commit="d" * 40))

    def test_toolchain_invalidates(self) -> None:
        self.assertNotEqual(
            self.key(),
            self.key(toolchain={"catala": "1.3.3", "python": "3.14.10"}),
        )
        self.assertNotEqual(
            self.key(),
            self.key(toolchain={"catala": "1.3.2", "python": "3.13.0"}),
        )

    def test_verifier_invalidates(self) -> None:
        self.assertNotEqual(self.key(), self.key(verifier_sha256="e" * 64))

    def test_dependency_fingerprint_invalidates(self) -> None:
        self.assertNotEqual(self.key(), self.key(dependencies="f" * 64))

    def test_include_dirs_invalidan(self) -> None:
        """Los `--include-dir` cambian la línea de órdenes del verificador: entran en la clave."""
        base = self.key(inputs={"include_dirs": ["src/core", "src/lirpf/2026"]})
        cambiado = self.key(inputs={"include_dirs": ["src/core", "src/extra", "src/lirpf/2026"]})
        self.assertNotEqual(base, cambiado)

    def test_arbol_sucio_invalida(self) -> None:
        """Un registro de un commit limpio no se reutiliza sobre un árbol con cambios."""
        self.assertNotEqual(
            self.key(inputs={"dirty": False}), self.key(inputs={"dirty": True})
        )

    def test_identidad_del_binario_invalida(self) -> None:
        self.assertNotEqual(
            self.key(toolchain={"catala": "1.3.2", "catala_binary_sha256": "a" * 64}),
            self.key(toolchain={"catala": "1.3.2", "catala_binary_sha256": "b" * 64}),
        )


class FingerprintCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        support.write_module(self.root, "src/core/base.catala_en.md", "Base", ["BaseScope"])
        support.write_module(
            self.root, "src/core/mid.catala_en.md", "Mid", ["MidScope"], uses=["Base"]
        )
        support.write_module(
            self.root, "src/lirpf/2026/top.catala_en.md", "Top", ["TopScope"], uses=["Mid"]
        )
        support.write_module(self.root, "src/lirpf/2026/solo.catala_en.md", "Solo", ["SoloScope"])
        support.write_registry(
            self.root,
            {"lirpf_2026": ["Base", "Mid", "Top", "Solo"]},
        )
        self.discovery = scan_symbolic.discover(self.root)

    def fingerprint(self, module: str) -> str:
        return scan_symbolic.dependency_fingerprint(
            self.root, module, self.discovery.modules
        )

    def test_transitive_dependency_invalidates_importer(self) -> None:
        before = self.fingerprint("Top")
        path = self.root / "src/core/base.catala_en.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n<!-- cambio -->\n", encoding="utf-8")
        self.assertNotEqual(before, self.fingerprint("Top"))
        self.assertNotEqual(before, self.fingerprint("Mid"))

    def test_unrelated_module_does_not_invalidate(self) -> None:
        before = self.fingerprint("Top")
        path = self.root / "src/lirpf/2026/solo.catala_en.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n<!-- otro -->\n", encoding="utf-8")
        self.assertEqual(before, self.fingerprint("Top"))


class ReuseCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        support.write_module(self.root, "src/core/base.catala_en.md", "Base", ["BaseScope"])
        support.write_module(
            self.root, "src/core/mid.catala_en.md", "Mid", ["MidScope"], uses=["Base"]
        )
        support.write_module(
            self.root, "src/lirpf/2026/top.catala_en.md", "Top", ["TopScope"], uses=["Mid"]
        )
        support.write_module(self.root, "src/lirpf/2026/solo.catala_en.md", "Solo", ["SoloScope"])
        support.write_registry(
            self.root, {"lirpf_2026": ["Base", "Mid", "Top", "Solo"]}
        )
        self.plan_path = self.root / "plan.json"
        self.log_path = self.root / "calls.jsonl"
        self.plan = {}

    def run_scan(self, *extra: str, plan: dict | None = None):
        support.write_plan(self.plan_path, plan if plan is not None else self.plan)
        return support.run_scan(
            support.scan_args(self.root, *extra, plan=self.plan_path, log=self.log_path)
        )

    def calls_for(self, scope: str) -> int:
        return sum(1 for call in support.invocations(self.log_path) if call["scope"] == scope)

    def test_resume_reuses_without_calling_the_verifier(self) -> None:
        code, summary, _stderr = self.run_scan()
        self.assertEqual(code, 0)
        self.assertEqual(len(support.invocations(self.log_path)), 4)
        code, summary, _stderr = self.run_scan("--resume")
        self.assertEqual(code, 0)
        self.assertEqual(len(support.invocations(self.log_path)), 4)
        self.assertEqual(summary["counts"]["scopes"]["reused_from_state"], 4)

    def test_imported_source_change_invalidates_importers_only(self) -> None:
        self.run_scan()
        before = len(support.invocations(self.log_path))
        path = self.root / "src/core/base.catala_en.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n<!-- cambio -->\n", encoding="utf-8")
        code, _summary, _stderr = self.run_scan("--resume")
        self.assertEqual(code, 0)
        self.assertEqual(
            len(support.invocations(self.log_path)) - before, 3
        )  # Base, Mid y Top; Solo no
        self.assertEqual(self.calls_for("SoloScope"), 1)
        self.assertEqual(self.calls_for("TopScope"), 2)

    def test_own_source_change_invalidates_only_that_scope(self) -> None:
        self.run_scan()
        before = len(support.invocations(self.log_path))
        path = self.root / "src/lirpf/2026/solo.catala_en.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n<!-- cambio -->\n", encoding="utf-8")
        self.run_scan("--resume")
        self.assertEqual(len(support.invocations(self.log_path)) - before, 1)
        self.assertEqual(self.calls_for("TopScope"), 1)

    def test_toolchain_change_invalidates_everything(self) -> None:
        self.run_scan()
        before = len(support.invocations(self.log_path))
        fake = self.root / "fake_catala"
        fake.write_text("#!/bin/sh\necho 1.3.3\n", encoding="utf-8")
        fake.chmod(0o755)
        self.run_scan("--resume")
        self.assertEqual(len(support.invocations(self.log_path)) - before, 4)

    def test_verifier_change_invalidates_everything(self) -> None:
        verifier = self.root / "verifier_copy.py"
        verifier.write_text(
            support.FAKE_VERIFIER.read_text(encoding="utf-8"), encoding="utf-8"
        )
        support.write_plan(self.plan_path, self.plan)
        support.run_scan(
            support.scan_args(
                self.root, "--verifier", str(verifier), plan=self.plan_path, log=self.log_path
            )
        )
        before = len(support.invocations(self.log_path))
        verifier.write_text(
            verifier.read_text(encoding="utf-8") + "\n# cambio\n", encoding="utf-8"
        )
        support.write_plan(self.plan_path, self.plan)
        code, _summary, _stderr = support.run_scan(
            support.scan_args(
                self.root,
                "--resume",
                "--verifier",
                str(verifier),
                plan=self.plan_path,
                log=self.log_path,
            )
        )
        self.assertEqual(code, 0)
        self.assertEqual(len(support.invocations(self.log_path)) - before, 4)

    def test_errors_are_retried_on_resume(self) -> None:
        self.run_scan(plan={"TopScope": {"exit": 2, "stderr": "fallo transitorio"}})
        before = len(support.invocations(self.log_path))
        code, summary, _stderr = self.run_scan("--resume", plan={})
        self.assertEqual(code, 0)
        self.assertEqual(len(support.invocations(self.log_path)) - before, 1)
        self.assertEqual(self.calls_for("TopScope"), 2)
        self.assertEqual(summary["counts"]["status"]["clean"], 4)

    def test_no_cache_ignores_state(self) -> None:
        self.run_scan()
        before = len(support.invocations(self.log_path))
        self.run_scan("--resume", "--no-cache")
        self.assertEqual(len(support.invocations(self.log_path)) - before, 4)


class SerializationCase(unittest.TestCase):
    def test_state_records_are_json_lines_with_witness(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scopes = support.simple_repo(root)
            plan = root / "plan.json"
            log = root / "calls.jsonl"
            support.write_plan(
                plan,
                {
                    scopes["a"]: {
                        "exit": 1,
                        "findings": [support.finding("conflict", "reproduced", witness={"amount": 7})],
                    }
                },
            )
            code, summary, _stderr = support.run_scan(
                support.scan_args(root, plan=plan, log=log)
            )
            self.assertEqual(code, 1)
            lines = support.state_lines(root)
            records = {line["scope"]: line for line in lines if line.get("kind") != "state_header"}
            record = records[f"Employment_gross:{scopes['a']}"]
            self.assertEqual(record["status"], "reproduced")
            self.assertEqual(record["findings"][0]["witness"], {"amount": 7})
            entry = next(
                item
                for item in summary["scopes"]
                if item["scope"] == f"Employment_gross:{scopes['a']}"
            )
            self.assertEqual(record["cache_key"], entry["cache_key"])
            # El resumen es JSON válido y reproducible byte a byte con los mismos datos.
            text = (root / "scan_out" / "summary.json").read_text(encoding="utf-8")
            self.assertEqual(json.loads(text)["counts"], summary["counts"])


if __name__ == "__main__":
    unittest.main()
