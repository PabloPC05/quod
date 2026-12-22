"""`scripts/pipeline_api.py`: la fachada del contrato 1.0 de `quod-pipeline` (Q2).

Lo que fija esta suite (`docs/MIGRATION_PLAN.md` y `docs/CONTRACTS.md` de `quod-pipeline`):

- el sobre valida contra `contracts/quod-pipeline-1.0.schema.json` (copia idéntica, por SHA-256) y
  el `verdict` casa uno a uno con el código de salida (`0` pass, `1` fail, `2` usage, `3` infra,
  `4` not_ready);
- sin `--out` no se escribe nada ni se ensucia `stdout`; la escritura es atómica;
- raíz de herramientas ≠ raíz de datos: dos árboles divergentes, invirtiendo el defectuoso, dan el
  veredicto del árbol de datos y cero escrituras en el de herramientas (`P4`);
- dos `gate typecheck` concurrentes con una sola plaza de `clerk_slot.sh` se serializan, y en
  `gate fuzz` `pytest` corre fuera de la plaza (`P8`);
- `gate closure` devuelve `evidence_kind` tipada (`B-C`), `backlog merge-union` hace la unión
  3-way leyendo `:1:`/`:2:`/`:3:` y `wire --rebuild-coverage` repone filas sin tocar las
  existentes (`B-E`).

Al final, los tests por comando sobre fixtures de backlog (`backlog`, `launch-check`, `prompt`,
`judge`, `verify-scope`, `integrate`, `symbols`, `gate reports`).
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[1]
REPO = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fixtures as bf  # noqa: E402
import build_coverage  # noqa: E402
import generate_symbol_index  # noqa: E402
import pipeline_api as api  # noqa: E402
import pipeline_domain  # noqa: E402
import schema_lite  # noqa: E402
from test_build_coverage import _build_fixture_repo  # noqa: E402

SCHEMA_PATH = REPO / "contracts" / "quod-pipeline-1.0.schema.json"
# SHA-256 de la copia de `quod-pipeline/contracts/quod-pipeline-1.0.schema.json` (contrato 1.0).
SCHEMA_SHA256 = "db617a0717f056b355a3d83bb867bc0658312fe2d600279386707bfdd8364c34"
SCHEMA = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
EXIT = {"pass": 0, "fail": 1, "usage": 2, "infra": 3, "not_ready": 4}
GIT_ENV = {
    "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
}


def check_envelope(test: unittest.TestCase, code: int, envelope: dict) -> None:
    test.assertEqual(schema_lite.validate(envelope, SCHEMA), [], envelope)
    test.assertEqual(code, EXIT[envelope["verdict"]], envelope)
    test.assertEqual(envelope["ok"], envelope["verdict"] == "pass")
    test.assertIsInstance(envelope["data"], dict)


def call(test: unittest.TestCase, root: Path, *argv: str) -> tuple[int, dict]:
    """`pipeline_api.main` en proceso con `cwd = root` y el sobre en un temporal aparte."""
    with tempfile.TemporaryDirectory() as scratch:
        out = Path(scratch) / "sobre.json"
        with contextlib.chdir(root), contextlib.redirect_stderr(io.StringIO()):
            code = api.main([*argv, "--out", str(out)])
        envelope = json.loads(out.read_text(encoding="utf-8"))
        test.assertEqual([p.name for p in Path(scratch).iterdir()], ["sobre.json"])
    check_envelope(test, code, envelope)
    return code, envelope


def git(root: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True,
                          env={**os.environ, **GIT_ENV}, check=check)


def init_git(root: Path) -> None:
    git(root, "init", "-q", "-b", "main")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "base")


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def minimal_tree(root: Path) -> None:
    """Árbol de datos mínimo que pasa `check_repo.run` completo."""
    write(root, "AGENTS.md", "# AGENTS\n")
    os.symlink("AGENTS.md", root / "CLAUDE.md")
    for rel in ("docs/GLOSSARY.md", "docs/PLAN.md", "docs/CATALA_1X_SPEC.md"):
        write(root, rel, "# x\n")
    write(root, "docs/COVERAGE.md", "# Cobertura\n| LIRPF | 1 | src/core/fiscal_types.catala_en.md | pendiente |\n")
    write(root, "docs/WAVE1_BACKLOG.json", json.dumps({"tickets": []}))
    (root / "docs/ticket_reports").mkdir(parents=True)
    shutil.copy(REPO / "docs/ticket_reports/schema.json", root / "docs/ticket_reports/schema.json")
    law = "# Ley\n\n###### Artículo 1. Prueba.\n"
    write(root, "sources/lirpf/ley.md", law)
    write(root, "sources/MANIFEST.json", json.dumps({"norms": [{
        "id": "LIRPF", "commit": "a" * 40, "sha256": hashlib.sha256(law.encode()).hexdigest(),
        "local_path": "sources/lirpf/ley.md",
    }]}))
    write(root, "clerk.toml", '[project]\ninclude_dirs = ["src/core"]\n\n[[target]]\nname = "core"\n'
          'modules = ["Fiscal_types"]\ntests = ["src/core/tests"]\n')
    write(root, "src/core/fiscal_types.catala_en.md",
          "> Module Fiscal_types\n\n```catala\ndeclaration structure Persona:\n  data edad content integer\n```\n")
    generate_symbol_index.run(root)
    write(root, "docs/NORMATIVE_COVERAGE_MAP.json", json.dumps({"module_mappings": {
        "src/core/fiscal_types.catala_en.md": {"norms": {"LIRPF": ["art-1"]}},
    }}))
    _, errors = build_coverage.run(root)
    if errors:
        raise AssertionError(errors)


def break_tree(root: Path, defect: str) -> None:
    """Un defecto de datos distinto por eje: manifiesto, módulos, índice o cierres."""
    if defect == "manifest":
        (root / "sources/lirpf/ley.md").unlink()
    elif defect == "module":
        write(root, "src/core/huerfano.catala_en.md", "> Module Huerfano\n\n```catala\n```\n")
    elif defect == "index":
        write(root, "docs/SYMBOLS_INDEX.md", "# índice viejo\n")
    elif defect == "closure":
        write(root, "docs/ticket_reports/W1-01__coder.json", "{no es json")
    else:  # pragma: no cover
        raise ValueError(defect)


def tree_digest(root: Path) -> dict[str, str]:
    digest: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            digest[path.relative_to(root).as_posix()] = "->" + os.readlink(path)
        elif path.is_file():
            digest[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        else:
            digest[path.relative_to(root).as_posix() + "/"] = "dir"
    return digest


def tools_tree(root: Path) -> None:
    """Raíz de herramientas: el código de `scripts/` y el flake, sin `tests/` ni cachés."""
    shutil.copytree(SCRIPTS, root / "scripts", ignore=shutil.ignore_patterns("tests", "__pycache__"))
    for name in ("flake.nix", "flake.lock"):
        shutil.copy(REPO / name, root / name)


# --------------------------------------------------------------------------------------------
# Contrato: esquema, sobre, códigos de salida y `--out`
# --------------------------------------------------------------------------------------------


class EsquemaTest(unittest.TestCase):
    def test_la_copia_del_esquema_es_la_del_contrato_1_0(self) -> None:
        self.assertEqual(hashlib.sha256(SCHEMA_PATH.read_bytes()).hexdigest(), SCHEMA_SHA256)

    def test_el_ejemplo_del_contrato_valida_y_sus_variantes_rotas_no(self) -> None:
        example = {
            "contract": "1.0", "command": "gate",
            "subject": {"ticket": "W2-GA-07", "role": None, "gate": "typecheck"},
            "ok": False, "verdict": "fail", "data": {},
            "problems": [{"code": "typecheck.error", "message": "x", "path": "src/a.catala_en.md",
                          "line": 120, "blame": "coder"}],
            "quod_sha": "44810059ba12", "duration_s": 41.2,
        }
        self.assertEqual(schema_lite.validate(example, SCHEMA), [])
        for broken in (
            {**example, "ok": True},
            {**example, "verdict": "pass"},
            {**example, "data": []},
            {**example, "quod_sha": "main"},
            {**example, "extra": 1},
            {**example, "problems": [{"code": "X Y", "message": "m"}]},
            {**example, "problems": [{"code": "a", "message": "m", "blame": "nadie"}]},
        ):
            self.assertNotEqual(schema_lite.validate(broken, SCHEMA), [], broken)

    def test_el_ticket_de_backlog_list_tiene_exactamente_las_claves_del_contrato(self) -> None:
        expected = {
            "id": str, "fragment": str, "wave": str, "tax": str, "territory": str, "articles": list,
            "depends_on": list, "roles": list, "files_owned": dict, "frozen": bool,
            "launchable": bool, "not_ready_reasons": list, "coverage_state": (str, type(None)),
            "effort_hint": str, "closing": bool,
        }
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            ticket = bf.ticket_payload("W2-GA-01", "Galicia_scale")
            bf.build_repo(root, {"galicia": bf.fragment_payload("galicia", [ticket])})
            _code, envelope = call(self, root, "backlog", "list")
        [payload] = envelope["data"]["tickets"]
        self.assertEqual(set(payload), set(expected))
        for key, kind in expected.items():
            self.assertIsInstance(payload[key], kind, key)
        self.assertEqual(set(payload["files_owned"]), {"coder", "oracle", "auditor"})
        self.assertIn(payload["effort_hint"], ("low", "high"))


class SobreTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        minimal_tree(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def run_cli(self, *argv: str, env: dict | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "pipeline_api.py"), *argv], cwd=self.root,
            capture_output=True, text=True, env={**os.environ, **(env or {})}, check=False,
        )

    def test_sin_out_sale_con_usage_sin_escribir_ni_ensuciar_stdout(self) -> None:
        before = tree_digest(self.root)
        for argv in (("version",), ("version", "--out"), ("gate", "repo", "--out=")):
            result = self.run_cli(*argv)
            self.assertEqual(result.returncode, 2, argv)
            self.assertEqual(result.stdout, "")
            self.assertIn("--out", result.stderr)
        self.assertEqual(tree_digest(self.root), before)

    def test_stdout_queda_limpio_y_el_sobre_va_al_fichero(self) -> None:
        out = self.root / "sobre.json"
        result = self.run_cli("gate", "repo", "--skip-legal-text", "--out", str(out))
        self.assertEqual(result.stdout, "")
        envelope = json.loads(out.read_text(encoding="utf-8"))
        check_envelope(self, result.returncode, envelope)
        self.assertEqual(envelope["verdict"], "pass")
        self.assertEqual(sorted(p.name for p in self.root.iterdir() if p.name.startswith(".sobre")), [])

    def test_out_en_un_directorio_inexistente_es_infra(self) -> None:
        result = self.run_cli("version", "--out", str(self.root / "no" / "existe.json"))
        self.assertEqual(result.returncode, 3)

    def test_un_out_relativo_se_resuelve_contra_el_cwd(self) -> None:
        result = self.run_cli("version", "--out", "relativo.json")
        self.assertEqual(result.returncode, 0)
        self.assertTrue((self.root / "relativo.json").is_file())

    def test_argumentos_invalidos_son_usage_con_sobre(self) -> None:
        for argv in (("nada",), ("gate",), ("gate", "fuzz"), ("launch-check", "--role", "nadie")):
            code, envelope = call(self, self.root, *argv)
            self.assertEqual((code, envelope["verdict"]), (2, "usage"), argv)
            self.assertEqual(envelope["problems"][0]["code"], "usage.arguments")

    def test_contrato_incompatible_es_usage(self) -> None:
        for requested, verdict in (("1.0", "pass"), ("1.2", "usage"), ("2.0", "usage"), ("uno", "usage")):
            with mock.patch.dict(os.environ, {"QUOD_PIPELINE_CONTRACT": requested}):
                _code, envelope = call(self, self.root, "version")
            self.assertEqual(envelope["verdict"], verdict, requested)

    def test_una_excepcion_inesperada_es_infra(self) -> None:
        with mock.patch.object(api, "cmd_version", side_effect=RuntimeError("boom")):
            code, envelope = call(self, self.root, "version")
        self.assertEqual(code, 3)
        self.assertEqual(envelope["problems"][0]["code"], "infra.exception")
        self.assertEqual(envelope["problems"][0]["blame"], "infra")

    def test_quod_sha_es_el_del_arbol_de_datos_o_el_centinela(self) -> None:
        _code, envelope = call(self, self.root, "version")
        self.assertEqual(envelope["quod_sha"], api.NULL_SHA)
        init_git(self.root)
        _code, envelope = call(self, self.root, "version")
        self.assertEqual(envelope["quod_sha"], git(self.root, "rev-parse", "HEAD").stdout.strip())

    def test_version_declara_contrato_capacidades_puertas_y_huellas(self) -> None:
        _code, envelope = call(self, self.root, "version")
        data = envelope["data"]
        self.assertEqual(data["contract"], "1.0")
        expected_env = hashlib.sha256((REPO / "flake.nix").read_bytes() + (REPO / "flake.lock").read_bytes())
        self.assertEqual(data["env_hash"], expected_env.hexdigest())
        self.assertEqual(data["quod_api_sha"], git(REPO, "rev-parse", "HEAD").stdout.strip())
        self.assertNotEqual(data["tools_root"], data["data_root"])
        self.assertEqual(set(data["roles"]), {"planner", "coder", "oracle", "auditor"})
        gates = {gate["name"]: gate for gate in data["gates"]}
        self.assertEqual(
            set(gates), {"boundaries", "contracts", "typecheck", "repo", "reports", "closure", "cross-check", "fuzz"}
        )
        self.assertTrue(gates["typecheck"]["needs_nix"])
        self.assertEqual(gates["closure"]["scope"], "ticket")
        self.assertIn("coverage", data["capabilities"])
        self.assertIn("wire.rebuild-coverage", data["capabilities"])

    def test_el_echo_del_devshell_va_a_stderr(self) -> None:
        hook = [line for line in (REPO / "flake.nix").read_text(encoding="utf-8").splitlines()
                if "Quod devShell" in line]
        self.assertEqual(len(hook), 1)
        self.assertTrue(hook[0].rstrip().endswith(">&2"), hook[0])

    def test_gate_repo_con_un_error_tiene_problema_y_ruta(self) -> None:
        break_tree(self.root, "module")
        code, envelope = call(self, self.root, "gate", "repo", "--skip-legal-text")
        self.assertEqual(code, 1)
        self.assertEqual(envelope["subject"]["gate"], "repo")
        self.assertTrue(any(p["path"] == "src/core/huerfano.catala_en.md" for p in envelope["problems"]))


# --------------------------------------------------------------------------------------------
# Raíz de herramientas ≠ raíz de datos (`P4`)
# --------------------------------------------------------------------------------------------


class ArbolesDivergentesTest(unittest.TestCase):
    """Dos árboles con manifiestos, módulos, índices y cierres distintos; se invierte el defectuoso."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        base = Path(self._tmp.name)
        self.tools = base / "herramientas"
        self.data = base / "datos"
        self.tools.mkdir()
        self.data.mkdir()
        tools_tree(self.tools)
        minimal_tree(self.tools)
        minimal_tree(self.data)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def gate(self, *argv: str) -> tuple[int, dict]:
        out = self.tools.parent / "sobre.json"
        result = subprocess.run(
            [sys.executable, "-B", str(self.tools / "scripts" / "pipeline_api.py"), *argv, "--out", str(out)],
            cwd=self.data, capture_output=True, text=True, check=False,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
        )
        self.assertEqual(result.stdout, "")
        envelope = json.loads(out.read_text(encoding="utf-8"))
        check_envelope(self, result.returncode, envelope)
        return result.returncode, envelope

    def test_el_veredicto_es_el_del_arbol_de_datos_y_no_se_escribe_en_herramientas(self) -> None:
        for defect in ("manifest", "module", "index", "closure"):
            with self.subTest(defect=defect):
                # 1) Herramientas defectuosas, datos sanos → verde.
                break_tree(self.tools, defect)
                tools_before = tree_digest(self.tools)
                code, envelope = self.gate("gate", "repo")
                self.assertEqual((code, envelope["verdict"]), (0, "pass"), envelope["problems"])
                self.assertEqual(tree_digest(self.tools), tools_before)
                _code, version = self.gate("version")
                self.assertEqual(Path(version["data"]["tools_root"]), self.tools.resolve())
                self.assertEqual(Path(version["data"]["data_root"]), self.data.resolve())

                # 2) Se invierte: herramientas sanas, datos defectuosos → rojo.
                shutil.rmtree(self.tools)
                shutil.rmtree(self.data)
                self.tools.mkdir()
                self.data.mkdir()
                tools_tree(self.tools)
                minimal_tree(self.tools)
                minimal_tree(self.data)
                break_tree(self.data, defect)
                tools_before = tree_digest(self.tools)
                code, envelope = self.gate("gate", "repo")
                self.assertEqual((code, envelope["verdict"]), (1, "fail"))
                self.assertTrue(envelope["problems"])
                self.assertEqual(tree_digest(self.tools), tools_before)

                # Vuelta al estado inicial para el siguiente defecto.
                shutil.rmtree(self.data)
                self.data.mkdir()
                minimal_tree(self.data)

    def test_coverage_verifica_y_regenera_solo_en_datos(self) -> None:
        report = self.data / "docs/NORMATIVE_COVERAGE.json"
        expected = json.loads(report.read_text(encoding="utf-8"))["summary"]
        write(self.data, "docs/NORMATIVE_COVERAGE.json", "{}")
        write(self.data, "docs/COVERAGE.md", "| LIRPF | 1 | src/core/fiscal_types.catala_en.md | pendiente |\n")
        tools_before = tree_digest(self.tools)
        data_before = tree_digest(self.data)
        code, envelope = self.gate("coverage", "--check")
        self.assertEqual((code, envelope["verdict"]), (1, "fail"))
        self.assertEqual(envelope["problems"][0]["code"], "coverage.error")
        self.assertEqual(envelope["data"]["changed_files"], [])
        self.assertEqual(tree_digest(self.data), data_before)
        self.assertEqual(self.gate("gate", "repo")[0], 1)
        self.assertEqual(self.gate("gate", "repo", "--skip-coverage")[0], 0)

        code, envelope = self.gate("coverage")
        self.assertEqual((code, envelope["command"], envelope["contract"]), (0, "coverage", "1.0"))
        self.assertEqual(envelope["data"]["summary"], expected)
        self.assertEqual(envelope["data"]["changed_files"],
                         ["docs/COVERAGE.md", "docs/NORMATIVE_COVERAGE.json"])
        for argv in (("coverage", "--check"), ("coverage",)):
            code, envelope = self.gate(*argv)
            self.assertEqual(code, 0)
            self.assertEqual(envelope["data"]["changed_files"], [])
        self.assertEqual(tree_digest(self.tools), tools_before)

    def test_las_puertas_que_escriben_lo_hacen_solo_en_el_arbol_de_datos(self) -> None:
        write(self.data, "src/core/nuevo.catala_en.md",
              "> Module Nuevo\n\n```catala\ndeclaration structure Otra:\n  data x content integer\n```\n")
        tools_before = tree_digest(self.tools)
        code, envelope = self.gate("symbols")
        self.assertEqual(code, 0)
        self.assertEqual(envelope["data"]["changed_files"], ["docs/SYMBOLS_INDEX.md"])
        self.assertIn("Otra", (self.data / "docs/SYMBOLS_INDEX.md").read_text(encoding="utf-8"))
        self.assertEqual(tree_digest(self.tools), tools_before)

    def test_gate_reports_y_boundaries_leen_los_cierres_del_arbol_de_datos(self) -> None:
        break_tree(self.tools, "closure")
        self.assertEqual(self.gate("gate", "reports")[0], 0)
        break_tree(self.data, "closure")
        code, envelope = self.gate("gate", "reports")
        self.assertEqual(code, 1)
        self.assertEqual(self.gate("gate", "boundaries")[0], 0)


# --------------------------------------------------------------------------------------------
# Plazas de compilación (`P8`)
# --------------------------------------------------------------------------------------------


class CorpusTest(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        _build_fixture_repo(self.root)
        env = mock.patch.dict(os.environ, {"QUOD_PIPELINE_CONTRACT": "1.1"})
        env.start()
        self.addCleanup(env.stop)

    def test_version_negociada_preserva_la_version_legacy(self) -> None:
        _, current = call(self, self.root, "version")
        self.assertEqual(current["contract"], "1.1")
        self.assertEqual(current["data"]["schema_version"], "1.1.0")
        self.assertIn("corpus_list", current["data"]["capabilities"])
        self.assertIn("gate_technical", current["data"]["capabilities"])
        with mock.patch.dict(os.environ, {"QUOD_PIPELINE_CONTRACT": "1.0"}):
            _, legacy = call(self, self.root, "version")
            self.assertEqual(legacy["contract"], "1.0")
            self.assertNotIn("corpus_list", legacy["data"]["capabilities"])
            code, _ = call(self, self.root, "corpus", "list", "--tax-year", "2026")
            self.assertEqual(code, 2)

    def test_corpus_paginado_incluye_preceptos_sin_ticket_y_fuente_efectiva(self) -> None:
        before = tree_digest(self.root)
        args = ("corpus", "list", "--tax-year", "2026", "--scope", "estatal")
        code, first = call(self, self.root, *args, "--limit", "3")
        self.assertEqual(code, 0)
        code, second = call(self, self.root, *args, "--cursor", first["data"]["next_cursor"])
        self.assertEqual(code, 0)
        self.assertEqual(first["data"]["snapshot_id"], second["data"]["snapshot_id"])
        self.assertEqual(first["data"]["total"], 9)
        self.assertIsNone(second["data"]["next_cursor"])
        items = {item["precept_id"]: item for item in first["data"]["items"] + second["data"]["items"]}
        self.assertEqual(len(items), 9)
        self.assertEqual(items["art-2"]["inherited_status"], "auditado")
        self.assertNotIn("inherited_status", items["art-10"])
        self.assertGreater(items["art-10"]["source_line"], items["art-3"]["source_line"])
        self.assertNotEqual(items["art-2"]["section_anchor"], items["art-3"]["section_anchor"])
        self.assertIsNone(items["art-10"]["ticket_id"])
        self.assertIsNone(items["art-10"]["module_ref"])
        self.assertIn(".pre2027.md", items["art-2"]["source_path"])
        self.assertEqual(items["art-4"]["vigencia"], "derogada")
        self.assertTrue(all(item["evidence_ref"] is None for item in items.values()))
        self.assertEqual(tree_digest(self.root), before)

    def test_corpus_rechaza_cursor_de_otro_ambito(self) -> None:
        args = ("corpus", "list", "--tax-year", "2026")
        _, first = call(self, self.root, *args, "--scope", "estatal", "--limit", "1")
        code, changed = call(self, self.root, *args, "--scope", "cataluna",
                             "--cursor", first["data"]["next_cursor"])
        self.assertEqual(code, 4)
        self.assertEqual(changed["problems"][0]["code"], "corpus.snapshot")

    def test_comandos_anidados_con_argumentos_invalidos_conservan_su_nombre(self) -> None:
        for args in (("corpus", "list"), ("gate", "technical"), ("evidence", "verify")):
            with self.subTest(args=args):
                code, envelope = call(self, self.root, *args)
                self.assertEqual(code, 2)
                self.assertEqual(envelope["command"], " ".join(args))

    def test_corpus_rechaza_fuentes_sin_indice_o_con_huella_distinta(self) -> None:
        args = ("corpus", "list", "--tax-year", "2026")
        code, unindexed = call(self, self.root, *args, "--scope", "bizkaia")
        self.assertEqual(code, 4)
        self.assertEqual(unindexed["problems"][0]["code"], "corpus.unindexed")
        path = self.root / "sources/state/BOE-A-2026-0001.md"
        path.write_text(path.read_text(encoding="utf-8") + "\nCambio sin fijar.\n", encoding="utf-8")
        code, drifted = call(self, self.root, *args, "--scope", "estatal")
        self.assertEqual(code, 4)
        self.assertEqual(drifted["problems"][0]["code"], "corpus.source")


class TechnicalTest(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        _build_fixture_repo(self.root)
        env = mock.patch.dict(os.environ, {"QUOD_PIPELINE_CONTRACT": "1.1"})
        env.start()
        self.addCleanup(env.stop)
        self.unit = "STATE_LAW:2026:art-10"
        self.module = "src/lirpf/2026/technical.catala_en.md"
        self.tests = "src/lirpf/tests/test_technical.catala_en.md"
        source = "sources/state/BOE-A-2026-0001.md"
        sha = hashlib.sha256((self.root / source).read_bytes()).hexdigest()
        self.obligation = {"obligation_id": self.unit, "source_path": source, "source_sha256": sha,
                           "active": 1, "computability": "computable"}
        binding = {"module": self.module, "test": self.tests, "scope": "Technical",
                   "source_path": source, "source_sha256": sha, "completeness": "partial"}
        plan = {"schema": "quod.technical_units/1", "units": {self.unit: {"obligations": {self.unit: binding}}}}
        write(self.root, api.TECHNICAL_PLAN, json.dumps(plan))
        coverage_path = self.root / "docs/NORMATIVE_COVERAGE_MAP.json"
        coverage = json.loads(coverage_path.read_text(encoding="utf-8"))
        coverage["module_mappings"][self.module] = {"norms": {"STATE_LAW": ["art-10"]}}
        coverage_path.write_text(json.dumps(coverage), encoding="utf-8")
        self.scaffold = "> Module Technical\n\n```catala-metadata\ndeclaration scope Technical:\n  output x content money\n```\n"
        coverage_md = self.root / "docs/COVERAGE.md"
        coverage_md.write_text(coverage_md.read_text(encoding="utf-8") +
                               f"\n| — | `Technical` | `{self.module}` | `pendiente` |\n",
                               encoding="utf-8")
        write(self.root, self.module, self.scaffold)
        write(self.root, self.tests, "# Prueba preaprobada fija\n")
        init_git(self.root)
        self.base = git(self.root, "rev-parse", "HEAD").stdout.strip()
        self.snapshot = hashlib.sha256(f"{self.unit}:{sha}".encode()).hexdigest()
        self.common = ["--unit-id", self.unit, "--base-sha", self.base,
                       "--obligations-json", json.dumps([self.obligation]), "--source-snapshot-hash", self.snapshot]
        code, result = call(self, self.root, "prepare-unit", *self.common,
                            "--source-hashes-json", json.dumps({self.unit: sha}), "--idempotency-key", "fixture")
        self.assertEqual(code, 0, result)
        self.spec = result["data"]["spec_hash"]
        self.assertEqual(result["data"]["allowed_write_paths"], [self.module])

    def test_decision_pendiente_bloquea_incluso_sin_descripcion(self):
        plan = api.technical_plan(self.root, self.base, self.unit)
        for marker, questions, blocked in ((True, [], True), (False, ["Interpretación pendiente"], True),
                                           (False, [], False)):
            with self.subTest(marker=marker, questions=questions), mock.patch.object(
                api, "technical_plan", return_value={**plan, "needs_adr": marker, "ambiguities": questions}
            ):
                code, result = call(self, self.root, "prepare-unit", *self.common,
                                    "--source-hashes-json", json.dumps({self.unit: self.obligation["source_sha256"]}),
                                    "--idempotency-key", "fixture")
                self.assertEqual(code, 0, result)
                self.assertIs(result["data"]["needs_adr"], blocked)
                self.assertEqual(result["data"]["ambiguities"], questions)

    def candidate(self, extra: str | None = None) -> str:
        write(self.root, self.module, self.scaffold + "\n```catala\nscope Technical:\n  definition x equals $0\n```\n")
        if extra:
            write(self.root, extra, "cambio fuera del plan\n")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "candidato")
        return git(self.root, "rev-parse", "HEAD").stdout.strip()

    def gate(self, candidate: str, *changes: str) -> tuple[int, dict]:
        return call(self, self.root, "gate", "technical", *self.common, "--spec-hash", self.spec,
                    "--candidate-sha", candidate, "--changed-files-json", json.dumps(changes))

    def test_prepare_requires_frozen_files(self) -> None:
        for missing in (self.module, self.tests):
            with self.subTest(path=missing):
                git(self.root, "checkout", "--detach", self.base)
                git(self.root, "rm", missing)
                git(self.root, "commit", "-qm", "base incompleta")
                args = self.common.copy()
                args[args.index(self.base)] = git(self.root, "rev-parse", "HEAD").stdout.strip()
                code, result = call(self, self.root, "prepare-unit", *args,
                                    "--source-hashes-json", json.dumps({self.unit: self.obligation["source_sha256"]}),
                                    "--idempotency-key", "fixture")
                self.assertEqual((code, result["problems"][0]["code"]), (4, "technical.file_type"))

    def test_receipt_partial_manifest_and_verification(self) -> None:
        candidate = self.candidate()
        with (
            mock.patch.object(api.check_repo, "run", return_value=([], [])),
            mock.patch.object(api, "cmd_gate_contracts", return_value=api.Outcome()),
            mock.patch.object(api, "cmd_gate_typecheck", return_value=api.Outcome()),
            mock.patch.object(api, "technical_selective_tests", return_value=api.Outcome()),
        ):
            code, gate = self.gate(candidate, self.module)
        self.assertEqual(code, 0, gate)
        self.assertEqual((gate["command"], gate["subject"]["gate"]), ("gate technical", "technical"))
        args = ("integrate-technical", "--unit-id", self.unit, "--candidate-sha", candidate,
                "--evidence-refs-json", json.dumps([gate["data"]["evidence_ref"]]))
        code, inflated = call(self, self.root, *args, "--obligations-completeness-json", json.dumps({self.unit: "complete"}))
        self.assertEqual((code, inflated["problems"][0]["code"]), (4, "technical.evidence_mismatch"))
        args += ("--obligations-completeness-json", json.dumps({self.unit: "partial"}))
        code, result = call(self, self.root, *args)
        self.assertEqual(code, 0, result)
        digest = result["data"]["manifest_hash"]
        self.assertEqual(call(self, self.root, *args)[1]["data"]["manifest_hash"], digest)
        self.assertEqual(api.corpus_evidence(self.root, candidate), {})
        manifest = api.technical_read(self.root, "manifests", digest)
        for missing in ("tools_sha", "tools_fingerprint", "env_hash", "candidate_sha", "obligations", "gate_ref"):
            incomplete = {key: value for key, value in manifest.items() if key != missing}
            ref = api.technical_write(self.root, "manifests", incomplete)
            code, failed = call(self, self.root, "evidence", "verify", "--manifest-hash", ref,
                                "--obligation-id", self.unit, "--expected-hashes-json", "{}")
            field = "obligation_id" if missing == "obligations" else missing
            self.assertEqual((code, failed["data"]["mismatch_fields"]), (1, [field]))
        for key in ("checks", "gate_ref"):
            altered = dict(manifest)
            if key == "checks":
                altered["checks"] = manifest["checks"][:-1]
                altered["gate_ref"] = api.technical_write(self.root, "gates",
                                                         {k: v for k, v in altered.items() if k != "gate_ref"})
            else:
                altered["unit_id"] = "otra"
            ref = api.technical_write(self.root, "manifests", altered)
            code, failed = call(self, self.root, "evidence", "verify", "--manifest-hash", ref,
                                "--obligation-id", self.unit, "--expected-hashes-json", "{}")
            self.assertEqual((code, failed["data"]["mismatch_fields"]), (1, [key]))
        _, listing = call(self, self.root, "evidence", "list", "--manifest-hash", digest)
        self.assertEqual(listing["data"]["items"][0]["obligation_id"], self.unit)
        verify = ("evidence", "verify", "--manifest-hash", digest, "--obligation-id", self.unit)
        code, valid = call(self, self.root, *verify, "--expected-hashes-json", json.dumps({"candidate_sha": candidate}))
        self.assertEqual((code, valid["data"]["valid"], valid["data"]["completeness"]), (0, True, "partial"))
        code, stale = call(self, self.root, *verify, "--expected-hashes-json", json.dumps({"candidate_sha": self.base}))
        self.assertEqual((code, stale["data"]["mismatch_fields"]), (1, ["candidate_sha"]))
        for function, field in (("technical_environment", "env_hash"), ("technical_tools_fingerprint", "tools_fingerprint")):
            with mock.patch.object(api, function, return_value="0" * 64):
                code, stale = call(self, self.root, *verify, "--expected-hashes-json", "{}")
                self.assertEqual((code, stale["data"]["mismatch_fields"]), (1, [field]))
        self.assertEqual(git(self.root, "rev-parse", "HEAD").stdout.strip(), candidate)

    def test_corpus_solo_acepta_evidencia_completa_del_checkout_exacto(self) -> None:
        plan_path = self.root / api.TECHNICAL_PLAN
        plan = json.loads(plan_path.read_text())
        plan["units"][self.unit]["obligations"][self.unit]["completeness"] = "complete"
        plan_path.write_text(json.dumps(plan))
        git(self.root, "commit", "-qam", "Plan completo para la prueba")
        self.base = git(self.root, "rev-parse", "HEAD").stdout.strip()
        self.common[self.common.index("--base-sha") + 1] = self.base
        code, result = call(self, self.root, "prepare-unit", *self.common, "--source-hashes-json",
                            json.dumps({self.unit: self.obligation["source_sha256"]}), "--idempotency-key", "complete")
        self.assertEqual(code, 0, result)
        self.spec = result["data"]["spec_hash"]
        candidate = self.candidate()
        with (
            mock.patch.object(api.check_repo, "run", return_value=([], [])),
            mock.patch.object(api, "cmd_gate_contracts", return_value=api.Outcome()),
            mock.patch.object(api, "cmd_gate_typecheck", return_value=api.Outcome()),
            mock.patch.object(api, "technical_selective_tests", return_value=api.Outcome()),
        ):
            code, gate = self.gate(candidate, self.module)
        self.assertEqual(code, 0, gate)
        code, result = call(self, self.root, "integrate-technical", "--unit-id", self.unit,
                            "--candidate-sha", candidate, "--evidence-refs-json", json.dumps([gate["data"]["evidence_ref"]]),
                            "--obligations-completeness-json", json.dumps({self.unit: "complete"}))
        self.assertEqual(code, 0, result)
        code, corpus = call(self, self.root, "corpus", "list", "--tax-year", "2026", "--scope", "estatal")
        self.assertEqual(code, 0, corpus)
        self.assertEqual([x["evidence_ref"] for x in corpus["data"]["items"] if x["obligation_id"] == self.unit],
                         [result["data"]["manifest_hash"]])
        self.assertEqual(api.corpus_evidence(self.root, self.base), {})
        write(self.root, self.module, self.scaffold)
        self.assertEqual(api.corpus_evidence(self.root, candidate), {})

    def test_rejects_modified_guard_and_no_evidence_on_gate_failure(self) -> None:
        candidate = self.candidate(self.tests)
        code, result = self.gate(candidate, self.module, self.tests)
        self.assertEqual((code, result["problems"][0]["code"]), (4, "technical.changes"))
        self.assertEqual(result["command"], "gate technical")
        self.assertFalse((self.root / ".git/quod-technical").exists())

    def test_test_backend_without_cases_is_infra(self) -> None:
        with mock.patch.object(api, "run_command", return_value=api.cross_check_wave2.CommandResult(0)):
            outcome = api.technical_selective_tests(self.root, {self.unit: {"test": self.tests}})
        self.assertEqual(outcome.verdict, "infra")
        self.assertEqual(len(outcome.problems), len(api.cross_check_wave2.BACKENDS))

    def test_repo_check_clasifica_solo_errores_del_modulo(self) -> None:
        candidate = self.candidate()
        error = f"Declaración duplicada `scope X` en {self.module} (ya definida en {self.module})"
        for errors, expected in (([error], (1, "code")), ([error, "error global"], (3, "infra")),
                                 (["error src/shared.catala_en.md"], (3, "infra"))):
            with self.subTest(errors=errors), mock.patch.object(api.check_repo, "run", return_value=(errors, [])):
                code, result = self.gate(candidate, self.module)
                self.assertEqual((code, result["data"]["failure_class"]), expected)
                self.assertFalse(result["ok"])

    def test_typecheck_clasifica_tambien_los_errores_tras_el_octavo(self) -> None:
        candidate = self.candidate()
        for last, expected in ((self.module, (1, "code")), ("src/shared.catala_en.md", (3, "infra"))):
            output = "".join(
                f"┌─[ERROR]─ {i}/9 ─\n│  Error de tipo\n├─➤ {path}:{i}.1-2:\n└─\n"
                for i, path in enumerate([self.module] * 8 + [last], 1)
            )
            with (
                self.subTest(last=last),
                mock.patch.object(api.check_repo, "run", return_value=([], [])),
                mock.patch.object(api, "cmd_gate_contracts", return_value=api.Outcome()),
                mock.patch.object(api, "clerk_command", return_value=[sys.executable, "-c", f"raise SystemExit({output!r})"]),
            ):
                code, result = self.gate(candidate, self.module)
                self.assertEqual((code, result["data"]["failure_class"]), expected)
                self.assertEqual([p["path"] for p in result["problems"]], [self.module] * 8 + [last])

    def test_only_local_type_errors_and_deterministic_test_failures_are_code(self) -> None:
        candidate = self.candidate()
        cases = [
            ("cmd_gate_typecheck", "fail", self.module, 1, "code"),
            ("cmd_gate_typecheck", "fail", "src/shared.catala_en.md", 3, "infra"),
            ("cmd_gate_typecheck", "infra", self.module, 3, "infra"),
            ("technical_selective_tests", "fail", self.tests, 1, "code"),
            ("technical_selective_tests", "infra", self.tests, 3, "infra"),
        ]
        for gate, verdict, path, expected_code, failure_class in cases:
            with (
                self.subTest(gate=gate, verdict=verdict, path=path),
                mock.patch.object(api.check_repo, "run", return_value=([], [])),
                mock.patch.object(api, "cmd_gate_contracts", return_value=api.Outcome()),
                mock.patch.object(api, "cmd_gate_typecheck", return_value=api.Outcome()),
                mock.patch.object(api, gate, return_value=api.Outcome(
                    verdict, problems=[api.make_problem("test.fixture", "Fallo de prueba", path=path)],
                )),
            ):
                code, result = self.gate(candidate, self.module)
                self.assertEqual((code, result["data"]["failure_class"]), (expected_code, failure_class))
                self.assertFalse((self.root / ".git/quod-technical").exists())


class PlazasTest(unittest.TestCase):
    """Sin envoltura exterior: cada `clerk` toma su plaza; `pytest` corre fuera de ella."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        base = Path(self._tmp.name)
        self.root = base / "datos"
        self.root.mkdir()
        self.bin = base / "bin"
        self.bin.mkdir()
        self.locks = base / "plazas"
        clerk = self.bin / "clerk"
        clerk.write_text('#!/bin/sh\nsleep "${FAKE_CLERK_SLEEP:-1}"\necho "clerk $*"\nexit "${FAKE_CLERK_EXIT:-0}"\n')
        clerk.chmod(0o755)
        self.wrapper = base / "envoltorio.py"
        self.wrapper.write_text(
            "import sys\n"
            f"sys.path.insert(0, {str(SCRIPTS)!r})\n"
            "import pipeline_api as api\n"
            "def generate(root, slug, module, out):\n"
            "    out.write_text('# fuzz\\n')\n"
            "    return api.run_command(['true'], root)\n"
            "api.fuzz_generate = generate\n"
            "import os\n"
            "def pytest(root, out):\n"
            "    # Si `pytest` corriera dentro de la plaza, `flock -n` sobre ella fallaría.\n"
            "    probe = 'flock -n \"$QUOD_CLERK_LOCK_DIR/slot.1\" true && echo libre >> \"$FUZZ_MARK\"; sleep 0.5'\n"
            "    return api.run_command(['sh', '-c', probe], root)\n"
            "api.fuzz_pytest = pytest\n"
            "sys.exit(api.main(sys.argv[1:]))\n",
            encoding="utf-8",
        )
        ticket = bf.ticket_payload("W2-GA-01", "Galicia_scale")
        bf.build_repo(self.root, {"galicia": bf.fragment_payload("galicia", [ticket])})

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def env(self, **extra: str) -> dict:
        env = {**os.environ, "PATH": f"{self.bin}{os.pathsep}{os.environ['PATH']}", "IN_NIX_SHELL": "impure",
               "QUOD_CLERK_SLOTS": "1", "QUOD_CLERK_LOCK_DIR": str(self.locks), "PYTHONDONTWRITEBYTECODE": "1"}
        env.pop("QUOD_CLERK_SLOT_HELD", None)
        env.update(extra)
        return env

    def run_parallel(self, argv: list[str], env: dict, jobs: int = 2) -> tuple[float, list[int], list[dict]]:
        outs = [self.root.parent / f"sobre{i}.json" for i in range(jobs)]
        start = time.monotonic()
        procs = [
            subprocess.Popen([sys.executable, "-B", str(self.wrapper), *argv, "--out", str(out)],
                             cwd=self.root, env=env, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            for out in outs
        ]
        codes = [proc.wait(timeout=120) for proc in procs]
        elapsed = time.monotonic() - start
        for proc in procs:
            self.assertEqual(proc.stdout.read(), b"")
            proc.stdout.close()
        envelopes = [json.loads(out.read_text(encoding="utf-8")) for out in outs]
        for code, envelope in zip(codes, envelopes):
            check_envelope(self, code, envelope)
        return elapsed, codes, envelopes

    def test_dos_typecheck_con_una_plaza_se_serializan(self) -> None:
        elapsed, codes, _ = self.run_parallel(["gate", "typecheck"], self.env())
        self.assertEqual(codes, [0, 0])
        self.assertGreaterEqual(elapsed, 2.0)

    def test_dos_typecheck_con_dos_plazas_van_a_la_vez(self) -> None:
        elapsed, codes, _ = self.run_parallel(["gate", "typecheck"], self.env(QUOD_CLERK_SLOTS="2"))
        self.assertEqual(codes, [0, 0])
        self.assertLess(elapsed, 1.9)

    @unittest.skipUnless(shutil.which("flock"), "sin `flock` en PATH")
    def test_fuzz_suelta_la_plaza_antes_de_pytest(self) -> None:
        # `clerk build` (0,4 s) se serializa en la única plaza; `pytest` la encuentra libre.
        mark = self.root.parent / "pytest.marks"
        elapsed, codes, envelopes = self.run_parallel(
            ["gate", "fuzz", "W2-GA-01"], self.env(FAKE_CLERK_SLEEP="0.4", FUZZ_MARK=str(mark))
        )
        self.assertEqual(codes, [0, 0], [e["problems"] for e in envelopes])
        self.assertGreaterEqual(elapsed, 0.8)
        self.assertEqual(mark.read_text(encoding="utf-8").split(), ["libre", "libre"])
        self.assertEqual(envelopes[0]["data"]["artifact_paths"], ["_target/wave_state_fuzz/test_w2_ga_01.py"])

    def test_typecheck_sin_clerk_es_infra_y_en_rojo_es_fail_con_culpa(self) -> None:
        _e, codes, envelopes = self.run_parallel(
            ["gate", "typecheck"], self.env(FAKE_CLERK_SLEEP="0", FAKE_CLERK_EXIT="127"), jobs=1
        )
        self.assertEqual((codes, envelopes[0]["verdict"]), ([3], "infra"))
        clerk = self.bin / "clerk"
        clerk.write_text(
            "#!/bin/sh\necho '┌─[ERROR]─'\necho '│ Unknown identifier'\n"
            "echo '├─➤ src/ccaa/tests/test_galicia_scale_oracle.catala_en.md:12.3-12.9:'\nexit 1\n"
        )
        _e, codes, envelopes = self.run_parallel(["gate", "typecheck"], self.env(), jobs=1)
        self.assertEqual(codes, [1])
        [problem] = envelopes[0]["problems"]
        self.assertEqual(problem["blame"], "oracle")
        self.assertEqual(problem["path"], "src/ccaa/tests/test_galicia_scale_oracle.catala_en.md")
        self.assertEqual(problem["line"], 12)

    def test_fuera_del_devshell_se_envuelve_en_nix_develop_de_la_raiz_de_herramientas(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("IN_NIX_SHELL", None)
            argv = api.clerk_command("typecheck")
        self.assertEqual(argv[:5], ["nix", "develop", str(api.TOOLS_ROOT), "--no-write-lock-file", "--command"])
        self.assertEqual(argv[5:], [str(api.CLERK_SLOT), "clerk", "typecheck"])
        with mock.patch.dict(os.environ, {"IN_NIX_SHELL": "impure"}):
            self.assertEqual(api.clerk_command("build"), [str(api.CLERK_SLOT), "clerk", "build"])


# --------------------------------------------------------------------------------------------
# Puertas de ticket: fuzz, cruce y cierre
# --------------------------------------------------------------------------------------------


class FuzzTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        ticket = bf.ticket_payload("W2-GA-01", "Galicia_scale")
        bf.build_repo(self.root, {"galicia": bf.fragment_payload("galicia", [ticket])})
        self.calls: list[str] = []

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def step(self, name: str, result: api.cross_check_wave2.CommandResult):
        def run(*_args):
            self.calls.append(name)
            return result
        return run

    def fuzz(self, generate=0, build=0, pytest=(0, "")) -> tuple[int, dict]:
        R = api.cross_check_wave2.CommandResult
        with mock.patch.object(api, "fuzz_generate", self.step("generate", R(generate))), \
                mock.patch.object(api, "fuzz_build", self.step("build", R(build))), \
                mock.patch.object(api, "fuzz_pytest", self.step("pytest", R(pytest[0], pytest[1]))):
            return call(self, self.root, "gate", "fuzz", "W2-GA-01")

    def test_verde_recorre_los_tres_pasos_en_orden(self) -> None:
        code, envelope = self.fuzz()
        self.assertEqual(code, 0)
        self.assertEqual(self.calls, ["generate", "build", "pytest"])
        self.assertEqual(envelope["subject"], {"ticket": "W2-GA-01", "fragment": None, "role": None, "gate": "fuzz"})

    def test_pytest_en_rojo_es_fail_y_sin_pytest_es_infra(self) -> None:
        self.assertEqual(self.fuzz(pytest=(1, "1 failed"))[0], 1)
        self.assertEqual(self.fuzz(pytest=(1, "No module named pytest"))[0], 3)
        self.assertEqual(self.fuzz(build=127)[0], 3)

    def test_un_paso_roto_corta_los_siguientes(self) -> None:
        self.fuzz(generate=1)
        self.assertEqual(self.calls, ["generate"])

    def test_ticket_desconocido_es_usage(self) -> None:
        self.assertEqual(call(self, self.root, "gate", "fuzz", "W2-ZZ-99")[0], 2)


class CrossCheckTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        ticket = bf.ticket_payload("W2-GA-01", "Galicia_scale")
        bf.build_repo(self.root, {"galicia": bf.fragment_payload("galicia", [ticket])})
        init_git(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def report(self, **overrides) -> dict:
        report = {
            "ticket": "W2-GA-01", "module": "Galicia_scale", "base": "main", "ok": True,
            "branches": {"coder": "main", "oracle": "main"}, "files": {"coder": {}, "oracle": {}},
            "typecheck": {"status": "ok", "exit_code": 0, "tail": []}, "contract_problems": [],
            "boundaries": {"problems": [], "per_role": {}}, "problems": [],
            "worktree": {"created": True, "removed": True},
        }
        report.update(overrides)
        return report

    def cross(self, report: dict) -> tuple[int, dict, mock.MagicMock]:
        with mock.patch.object(api.cross_check_wave2, "cross_check", return_value=report) as fake:
            code, envelope = call(self, self.root, "gate", "cross-check", "W2-GA-01",
                                  "--coder-ref", "main", "--oracle-ref", "main", "--base", "main")
        return code, envelope, fake

    def test_bajo_la_fachada_no_se_poda_y_el_verde_devuelve_el_informe(self) -> None:
        code, envelope, fake = self.cross(self.report())
        self.assertEqual(code, 0)
        self.assertIs(fake.call_args.kwargs["prune"], False)
        self.assertEqual(Path(fake.call_args.args[0]), self.root.resolve())
        self.assertEqual(envelope["data"]["ticket"], "W2-GA-01")

    def test_un_worktree_sin_borrar_es_infra_y_una_fusion_rota_es_fail_compartido(self) -> None:
        code, _e, _f = self.cross(self.report(ok=True, worktree={"created": True, "removed": False}))
        self.assertEqual(code, 3)
        code, envelope, _f = self.cross(self.report(ok=False, problems=["la fusión de la rama 'x' falló: CONFLICT"]))
        self.assertEqual(code, 1)
        self.assertEqual(envelope["problems"][0]["blame"], "shared")

    def test_el_contrato_del_oracle_se_culpa_al_oracle(self) -> None:
        code, envelope, _f = self.cross(self.report(ok=False, contract_problems=["falta el > Using"]))
        self.assertEqual(code, 1)
        self.assertEqual(envelope["problems"][0]["blame"], "oracle")

    def test_refs_desconocidas_son_usage_sin_cruzar(self) -> None:
        with mock.patch.object(api.cross_check_wave2, "cross_check") as fake:
            code, _e = call(self, self.root, "gate", "cross-check", "W2-GA-01",
                            "--coder-ref", "no-existe", "--oracle-ref", "main", "--base", "main")
        self.assertEqual(code, 2)
        fake.assert_not_called()

    def test_el_informe_del_cruce_alimenta_a_judge(self) -> None:
        failing = self.report(ok=False, files={"coder": {}, "oracle": {"ocaml": {
            "status": "fail", "passed": 1, "failed": 1, "total": 2, "ratio": "50 %",
            "failed_assertions": [{"location": "src/ccaa/tests/test_galicia_scale_oracle.catala_en.md:9.1-9.2", "message": "Assertion failed"}],
        }}})
        _code, envelope, _f = self.cross(failing)
        report_path = self.root / "cruce.json"
        report_path.write_text(json.dumps(envelope), encoding="utf-8")
        code, judged = call(self, self.root, "judge", "W2-GA-01", "--report", str(report_path), "--forbid", "t3/coder-rama")
        self.assertEqual(code, 1)
        self.assertIn("oracle", judged["data"]["feedback"])
        self.assertNotIn(bf.CODER_SENTINEL, judged["data"]["feedback"]["oracle"])
        self.assertTrue(all(p["blame"] == "oracle" for p in judged["problems"]))


class ClosureTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        ticket = bf.ticket_payload("W2-GA-01", "Galicia_scale")
        bf.build_repo(self.root, {"galicia": bf.fragment_payload("galicia", [ticket])}, integrated={"W2-GA-01"})

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def closure(self, role: str, **fields) -> None:
        report = {"ticket_id": "W2-GA-01", "role": role, "open_doubts": [], "checks_run": [], **fields}
        write(self.root, f"docs/ticket_reports/W2-GA-01__{role}.json", json.dumps(report))

    def test_sin_bloqueos_es_none(self) -> None:
        self.closure("coder")
        code, envelope = call(self, self.root, "gate", "closure", "W2-GA-01")
        self.assertEqual(code, 0)
        self.assertEqual(envelope["data"]["evidence_kind"], "none")
        self.assertEqual(envelope["data"]["closures"], {"coder": "ok", "oracle": "absent", "auditor": "absent"})

    def test_la_prioridad_es_needs_adr_severidad_verify(self) -> None:
        self.closure("coder", checks_run=[{"command": "clerk test", "status": "fail"}])
        code, envelope = call(self, self.root, "gate", "closure", "W2-GA-01")
        self.assertEqual((code, envelope["data"]["evidence_kind"]), (1, "verify"))
        self.closure("oracle", open_doubts=[{"article": "1", "summary": "s", "severity": "alta"}])
        code, envelope = call(self, self.root, "gate", "closure", "W2-GA-01")
        self.assertEqual((code, envelope["data"]["evidence_kind"]), (1, "severity"))
        self.closure("coder", open_doubts=[{"article": "2", "summary": "adr", "needs_adr": True}])
        code, envelope = call(self, self.root, "gate", "closure", "W2-GA-01")
        self.assertEqual((code, envelope["data"]["evidence_kind"]), (4, "needs_adr"))
        self.assertTrue(envelope["data"]["adr"])
        self.assertEqual({p["blame"] for p in envelope["problems"]}, {"coder", "oracle"})

    def test_un_cierre_ilegible_o_ajeno_es_verify(self) -> None:
        write(self.root, "docs/ticket_reports/W2-GA-01__oracle.json", "{roto")
        self.assertEqual(call(self, self.root, "gate", "closure", "W2-GA-01")[1]["data"]["evidence_kind"], "verify")
        self.closure("oracle", ticket_id="W2-GA-02")
        self.assertEqual(call(self, self.root, "gate", "closure", "W2-GA-01")[1]["data"]["evidence_kind"], "verify")

    def test_hallazgos_corregibles_del_auditor_llevan_su_feedback(self) -> None:
        self.closure("auditor", open_doubts=[{"article": "3", "summary": "redondeo doble", "severity": "alta"}])
        code, envelope = call(self, self.root, "gate", "closure", "W2-GA-01")
        self.assertEqual(code, 1)
        data = envelope["data"]
        self.assertEqual(data["evidence_kind"], "severity")
        self.assertFalse(data["adr"])
        self.assertEqual(len(data["fixable"]), 1)
        self.assertTrue(data["fix_feedback"].startswith(pipeline_domain.AUDIT_FIX_HEADER))

    def test_con_ref_lee_el_commit_y_no_el_arbol(self) -> None:
        self.closure("coder", open_doubts=[{"article": "2", "summary": "adr", "needs_adr": True}])
        init_git(self.root)
        self.closure("coder")  # el árbol de trabajo ya no lo bloquea
        self.assertEqual(call(self, self.root, "gate", "closure", "W2-GA-01")[0], 0)
        code, envelope = call(self, self.root, "gate", "closure", "W2-GA-01", "--ref", "HEAD")
        self.assertEqual((code, envelope["data"]["evidence_kind"], envelope["data"]["ref"]), (4, "needs_adr", "HEAD"))
        self.assertEqual(call(self, self.root, "gate", "closure", "W2-GA-01", "--ref", "nada")[0], 2)

    def test_ticket_desconocido_es_usage(self) -> None:
        self.assertEqual(call(self, self.root, "gate", "closure", "W2-ZZ-01")[0], 2)


# --------------------------------------------------------------------------------------------
# Escrituras de dominio: unión 3-way y cobertura
# --------------------------------------------------------------------------------------------


def backlog_doc(*tickets: dict) -> str:
    return json.dumps({"wave": 2, "note": "fusión", "tickets": list(tickets)}, ensure_ascii=False, indent=2) + "\n"


class MergeUnionTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        write(self.root, "docs/WAVE2_BACKLOG.json", backlog_doc({"id": "T1", "v": 1}))
        write(self.root, "docs/otro.md", "base\n")
        init_git(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def branches(self, ours: str, theirs: str) -> None:
        git(self.root, "switch", "-q", "-c", "theirs")
        write(self.root, "docs/WAVE2_BACKLOG.json", theirs)
        git(self.root, "commit", "-qam", "theirs")
        git(self.root, "switch", "-q", "main")
        write(self.root, "docs/WAVE2_BACKLOG.json", ours)
        git(self.root, "commit", "-qam", "ours")
        merged = git(self.root, "merge", "--no-ff", "--no-edit", "theirs", check=False)
        self.assertNotEqual(merged.returncode, 0)

    def unmerged(self) -> str:
        return git(self.root, "ls-files", "-u").stdout

    def test_altas_disjuntas_se_unen_y_quedan_en_el_indice(self) -> None:
        self.branches(backlog_doc({"id": "T1", "v": 1}, {"id": "T2"}), backlog_doc({"id": "T1", "v": 1}, {"id": "T3"}))
        code, envelope = call(self, self.root, "backlog", "merge-union")
        self.assertEqual(code, 0)
        self.assertEqual(envelope["data"], {"files": ["docs/WAVE2_BACKLOG.json"], "tickets": 3,
                                            "duplicates": [], "other_conflicts": []})
        merged = json.loads((self.root / "docs/WAVE2_BACKLOG.json").read_text(encoding="utf-8"))
        self.assertEqual([t["id"] for t in merged["tickets"]], ["T1", "T2", "T3"])
        self.assertEqual(merged["note"], "fusión")
        self.assertEqual(self.unmerged(), "")

    def test_una_edicion_de_un_solo_lado_gana(self) -> None:
        self.branches(backlog_doc({"id": "T1", "v": 2}, {"id": "T2"}), backlog_doc({"id": "T1", "v": 1}, {"id": "T3"}))
        self.assertEqual(call(self, self.root, "backlog", "merge-union")[0], 0)
        merged = json.loads((self.root / "docs/WAVE2_BACKLOG.json").read_text(encoding="utf-8"))
        self.assertEqual(merged["tickets"][0], {"id": "T1", "v": 2})

    def test_ediciones_incompatibles_abortan_sin_escribir(self) -> None:
        self.branches(backlog_doc({"id": "T1", "v": 2}), backlog_doc({"id": "T1", "v": 3}))
        before = (self.root / "docs/WAVE2_BACKLOG.json").read_text(encoding="utf-8")
        code, envelope = call(self, self.root, "backlog", "merge-union")
        self.assertEqual(code, 1)
        self.assertEqual(envelope["problems"][0]["code"], "backlog.merge_conflict")
        self.assertIn("T1", envelope["problems"][0]["message"])
        self.assertEqual((self.root / "docs/WAVE2_BACKLOG.json").read_text(encoding="utf-8"), before)
        self.assertNotEqual(self.unmerged(), "")

    def test_borrado_frente_a_modificacion_es_ambiguo(self) -> None:
        self.branches(backlog_doc({"id": "T2"}), backlog_doc({"id": "T1", "v": 9}, {"id": "T2"}))
        self.assertEqual(call(self, self.root, "backlog", "merge-union")[0], 1)

    def test_sin_conflictos_de_backlog_no_hace_nada_y_lista_los_ajenos(self) -> None:
        self.assertEqual(call(self, self.root, "backlog", "merge-union")[1]["data"]["files"], [])
        git(self.root, "switch", "-q", "-c", "theirs")
        write(self.root, "docs/otro.md", "b\n")
        git(self.root, "commit", "-qam", "b")
        git(self.root, "switch", "-q", "main")
        write(self.root, "docs/otro.md", "a\n")
        git(self.root, "commit", "-qam", "a")
        git(self.root, "merge", "--no-ff", "--no-edit", "theirs", check=False)
        code, envelope = call(self, self.root, "backlog", "merge-union")
        self.assertEqual(code, 0)
        self.assertEqual(envelope["data"]["other_conflicts"], ["docs/otro.md"])

    def test_la_union_pura_respeta_la_politica_del_pipeline(self) -> None:
        base = {"wave": 2, "tickets": [{"id": "A"}]}
        self.assertEqual(api.merge_backlog_3way(None, {"tickets": [{"id": "A"}]}, {"tickets": [{"id": "B"}]}),
                         {"tickets": [{"id": "A"}, {"id": "B"}]})
        self.assertEqual(api.merge_backlog_3way(base, base, None), base)
        with self.assertRaises(api.MergeConflictError):
            api.merge_backlog_3way(base, {"wave": 3, "tickets": []}, {"wave": 4, "tickets": []})
        with self.assertRaises(api.MergeConflictError):
            api.merge_backlog_3way(base, {"tickets": [{"id": "A"}, {"id": "A"}]}, base)
        with self.assertRaises(api.MergeConflictError):
            api.merge_backlog_3way(base, {"tickets": [{"id": "A", "x": 1}]}, None)


class RebuildCoverageTest(unittest.TestCase):
    """`wire <fragment> --rebuild-coverage` (`B-E`) y el encaje de las formas de `B0-01` y `W1-11`."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        done = bf.ticket_payload("W2-GA-01", "Galicia_scale")
        missing = bf.ticket_payload("W2-GA-02", "Galicia_minimum")
        cited = bf.ticket_payload("W2-GA-03", "Galicia_deductions")
        own_row = bf.ticket_payload("W2-GA-04", "Galicia_other")
        # Forma de `B0-01`: sin módulo; su `target_file` es una instantánea de `sources/`.
        snapshot_ticket = {**bf.ticket_payload("W2-GA-05", "Unused"), "module_name": None,
                           "target_file": "sources/lirpf_35_2006/2026/pre2027/"}
        bf.build_repo(
            self.root,
            {"galicia": bf.fragment_payload("galicia", [done, missing, cited, own_row])},
            integrated={"W2-GA-01"},
        )
        fragment_path = self.root / "docs/wave2_backlog/galicia.json"
        fragment = json.loads(fragment_path.read_text(encoding="utf-8"))
        fragment["tickets"].append(snapshot_ticket)
        fragment_path.write_text(json.dumps(fragment, ensure_ascii=False, indent=2), encoding="utf-8")
        for role in ("coder", "oracle"):
            write(self.root, f"docs/ticket_reports/W2-GA-01__{role}.json",
                  json.dumps({"ticket_id": "W2-GA-01", "role": role}))
        write(self.root, "clerk.toml", '[[target]]\nname = "ccaa_2026"\nmodules = ["Galicia_scale"]\ntests = ["src/ccaa/tests"]\n')
        self.coverage = (
            "# Cobertura\n\n| Norma | Artículo | Descripción | Módulo | Estado |\n| :--- | :--- | :--- | :--- | :--- |\n"
            "| Ley | Art. 3 | Deducciones (W2-GA-03) | `src/ccaa/2026/galicia/galicia_deductions.catala_en.md` | `auditado` |\n\n"
            "| Ticket | Módulo Catala | Archivo | Estado |\n| :--- | :--- | :--- | :--- |\n"
            "| W2-GA-04 | `Galicia_other` | `src/ccaa/2026/galicia/galicia_other.catala_en.md` | `validado_aeat` |\n"
        )
        write(self.root, "docs/COVERAGE.md", self.coverage)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_repone_solo_las_filas_que_faltan_con_el_estado_de_sus_cierres(self) -> None:
        code, envelope = call(self, self.root, "wire", "galicia", "--rebuild-coverage")
        self.assertEqual(code, 0, envelope["problems"])
        data = envelope["data"]
        self.assertEqual(data["rebuilt_rows"], ["W2-GA-01:contrastado", "W2-GA-02:pendiente"])
        self.assertEqual(data["skipped_without_module"], ["W2-GA-05"])
        self.assertEqual(data["changed_files"], ["docs/COVERAGE.md"])
        text = (self.root / "docs/COVERAGE.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith(self.coverage))  # nada existente se toca
        self.assertIn("| W2-GA-01 | `Galicia_scale` | `src/ccaa/2026/galicia/galicia_scale.catala_en.md` | `contrastado` |", text)
        self.assertNotIn("| W2-GA-03 |", text)  # citada en la matriz normativa (forma de W1-11)
        self.assertNotIn("W2-GA-05", text)  # sin módulo (forma de B0-01)
        self.assertEqual(text.count("| W2-GA-04 |"), 1)
        # Idempotente: la segunda pasada no cambia nada.
        code, envelope = call(self, self.root, "wire", "galicia", "--rebuild-coverage")
        self.assertEqual((code, envelope["data"]["rebuilt_rows"], envelope["data"]["changed_files"]), (0, [], []))

    def test_el_auditor_aprobado_da_auditado(self) -> None:
        audit = {"ticket_id": "W2-GA-01", "role": "auditor"}
        write(self.root, "docs/ticket_reports/W2-GA-01__auditor.json", json.dumps(audit))
        with mock.patch.object(api.integrate_wave2, "auditor_approval_problem", return_value=None):
            _code, envelope = call(self, self.root, "wire", "galicia", "--rebuild-coverage")
        self.assertIn("W2-GA-01:auditado", envelope["data"]["rebuilt_rows"])

    def test_la_mencion_entre_parentesis_cuenta_como_fila(self) -> None:
        self.assertTrue(api.coverage_mentions(self.coverage, "W2-GA-03"))
        self.assertTrue(api.coverage_mentions(self.coverage, "W2-GA-04"))
        self.assertFalse(api.coverage_mentions(self.coverage, "W2-GA-0"))
        real = (REPO / "docs/COVERAGE.md").read_text(encoding="utf-8")
        self.assertTrue(api.coverage_mentions(real, "W1-11"))  # matriz normativa de la Oleada 1
        self.assertFalse(api.coverage_mentions(real, "B0-01"))  # no es un módulo: nunca tuvo fila

    def test_fragmento_desconocido_es_usage(self) -> None:
        self.assertEqual(call(self, self.root, "wire", "nadie", "--rebuild-coverage")[0], 2)

    def test_register_existing_informa_de_los_no_registrados(self) -> None:
        code, envelope = call(self, self.root, "wire", "galicia", "--register-existing")
        self.assertEqual(code, 0, envelope["problems"])
        self.assertEqual(envelope["data"]["changed_files"], ["clerk.toml"])
        self.assertEqual(envelope["data"]["unregistered"], [])


# --------------------------------------------------------------------------------------------
# Comandos sobre fixtures de backlog (pass / fail / not_ready / usage por comando)
# --------------------------------------------------------------------------------------------

pipeline_api = api
from backlog_fixtures import (  # noqa: E402
    CCAA,
    CODER_SENTINEL,
    build_repo,
    fragment_payload,
    state_fragment_payload,
    state_ticket_payload,
    ticket_payload,
)

EXIT_CODES = {"pass": 0, "fail": 1, "usage": 2, "infra": 3, "not_ready": 4}
TICKET_KEYS = {
    "id",
    "fragment",
    "wave",
    "tax",
    "territory",
    "articles",
    "depends_on",
    "roles",
    "files_owned",
    "frozen",
    "launchable",
    "not_ready_reasons",
    "coverage_state",
    "effort_hint",
    "closing",
}


def cross_report(
    ticket: dict,
    *,
    ok: bool = True,
    coder_assertions: list[str] | None = None,
    oracle_assertions: list[str] | None = None,
    typecheck: str = "ok",
    typecheck_tail: list[str] | None = None,
    typecheck_errors: list[str] | None = None,
    contract_problems: list[str] | None = None,
    boundaries: dict | None = None,
    problems: list[str] | None = None,
) -> dict:
    """Informe escrito a mano con la forma de `cross_check_wave2.cross_check`."""

    def rows(own_file: str, assertions: list[str]) -> dict:
        failed = len(assertions)
        return {
            "ocaml": {
                "status": "ok" if not failed else "fail",
                "passed": 71 - failed,
                "failed": failed,
                "total": 71,
                "ratio": "100 %" if not failed else "95 %",
                "failed_assertions": [
                    {"location": f"{own_file}:{100 + index}.3", "message": message}
                    for index, message in enumerate(assertions)
                ],
            }
        }

    return {
        "ticket": ticket["id"],
        "ok": ok,
        "problems": problems or [],
        "contract_problems": contract_problems or [],
        "boundaries": boundaries
        or {"problems": [], "per_role": {"coder": [], "oracle": []}},
        "typecheck": {
            "status": typecheck,
            "tail": typecheck_tail or [],
            "errors": typecheck_errors or [],
        },
        "files": {
            "coder": rows(ticket["test_file"], coder_assertions or []),
            "oracle": rows(ticket["oracle_test_file"], oracle_assertions or []),
        },
    }


class PipelineApiTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self._root_tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._root_tmp.name)
        self.addCleanup(self._root_tmp.cleanup)
        self._out_tmp = tempfile.TemporaryDirectory()
        self.out_dir = Path(self._out_tmp.name)
        self.addCleanup(self._out_tmp.cleanup)
        self.calls = 0

    def call(self, *argv: str, root: Path | None = None) -> tuple[int, dict]:
        self.calls += 1
        out = self.out_dir / f"envelope_{self.calls}.json"
        with contextlib.chdir(root or self.root), contextlib.redirect_stderr(io.StringIO()):
            code = pipeline_api.main([*argv, "--out", str(out)])
        envelope = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual(
            set(envelope),
            {
                "contract",
                "command",
                "subject",
                "ok",
                "verdict",
                "data",
                "problems",
                "quod_sha",
                "duration_s",
            },
        )
        self.assertEqual(envelope["contract"], "1.0")
        self.assertIsInstance(envelope["data"], dict)
        self.assertIsInstance(envelope["problems"], list)
        for problem in envelope["problems"]:
            self.assertEqual(set(problem), {"code", "message", "path", "line", "blame"})
        self.assertEqual(code, EXIT_CODES[envelope["verdict"]])
        self.assertEqual(envelope["ok"], envelope["verdict"] == "pass")
        check_envelope(self, code, envelope)
        return code, envelope

    def galicia_repo(self, tickets: list[dict] | None = None, *, closing: str = "") -> None:
        tickets = tickets or [
            ticket_payload("W2-GA-01", "Galicia_birth_deduction"),
            ticket_payload("W2-GA-02", "Galicia_scale"),
        ]
        build_repo(
            self.root,
            {CCAA: fragment_payload(CCAA, tickets, closing=closing)},
        )

    def write_report(self, payload: dict, name: str = "cross.json") -> Path:
        path = self.out_dir / name
        path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        return path

    def git(self, *args: str) -> None:
        subprocess.run(
            ["git", *args], cwd=self.root, check=True, capture_output=True, text=True,
            env={**os.environ, **GIT_ENV},
        )

    def git_repo(self) -> None:
        self.git("init", "-q")
        self.git("symbolic-ref", "HEAD", "refs/heads/main")
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "base")
        self.git("checkout", "-q", "-b", "w2-galicia")

    def git_commit_all(self, message: str) -> None:
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", message)


class BacklogListTest(PipelineApiTestCase):
    def test_list_devuelve_los_tickets_con_claves_exactas(self) -> None:
        self.galicia_repo(closing="W2-GA-02")
        code, envelope = self.call("backlog", "list")
        self.assertEqual(code, 0)
        self.assertEqual(envelope["command"], "backlog list")
        tickets = envelope["data"]["tickets"]
        self.assertEqual([ticket["id"] for ticket in tickets], ["W2-GA-01", "W2-GA-02"])
        first, second = tickets
        for ticket in tickets:
            self.assertEqual(set(ticket), TICKET_KEYS)
        self.assertEqual(first["id"], "W2-GA-01")
        self.assertEqual(first["fragment"], "galicia")
        self.assertEqual(first["wave"], "2")
        self.assertEqual(first["tax"], "irpf")
        self.assertEqual(first["territory"], "galicia")
        self.assertEqual(first["articles"], ["galicia art. 1"])
        self.assertEqual(first["depends_on"], [])
        self.assertEqual(first["roles"], ["coder", "oracle", "auditor"])
        self.assertEqual(
            first["files_owned"],
            {
                "coder": [
                    "src/ccaa/2026/galicia/galicia_birth_deduction.catala_en.md",
                    "src/ccaa/tests/test_galicia_birth_deduction.catala_en.md",
                    "docs/ticket_reports/W2-GA-01__coder.json",
                    "docs/glossary_proposals/W2-GA-01.md",
                ],
                "oracle": [
                    "src/ccaa/tests/test_galicia_birth_deduction_oracle.catala_en.md",
                    "docs/ticket_reports/W2-GA-01__oracle.json",
                ],
                "auditor": ["docs/ticket_reports/W2-GA-01__auditor.json"],
            },
        )
        self.assertTrue(first["frozen"])
        self.assertTrue(first["launchable"])
        self.assertEqual(first["not_ready_reasons"], [])
        self.assertIsNone(first["coverage_state"])
        self.assertEqual(first["effort_hint"], "low")
        self.assertFalse(first["closing"])
        self.assertEqual(second["id"], "W2-GA-02")
        self.assertEqual(second["effort_hint"], "high")
        self.assertTrue(second["closing"])

    def test_select_por_territorio_y_por_glob_de_ticket(self) -> None:
        self.galicia_repo()
        code, envelope = self.call("backlog", "list", "--select", "territory:galicia")
        self.assertEqual(code, 0)
        self.assertEqual(
            [ticket["id"] for ticket in envelope["data"]["tickets"]],
            ["W2-GA-01", "W2-GA-02"],
        )
        code, envelope = self.call("backlog", "list", "--select", "ticket:W2-GA-0*")
        self.assertEqual(code, 0)
        self.assertEqual(
            [ticket["id"] for ticket in envelope["data"]["tickets"]],
            ["W2-GA-01", "W2-GA-02"],
        )

    def test_selector_invalido_es_usage(self) -> None:
        self.galicia_repo()
        for selector in ("bogus:galicia", "territory"):
            with self.subTest(selector=selector):
                code, envelope = self.call("backlog", "list", "--select", selector)
                self.assertEqual(code, 2)
                self.assertEqual(envelope["verdict"], "usage")
                self.assertEqual(envelope["problems"][0]["code"], "select.invalid")

    def test_ticket_con_needs_adr_no_es_lanzable(self) -> None:
        self.galicia_repo([ticket_payload("W2-GA-01", "Galicia_scale", needs_adr=True)])
        code, envelope = self.call("backlog", "list")
        self.assertEqual(code, 0)
        ticket = envelope["data"]["tickets"][0]
        self.assertTrue(ticket["frozen"])
        self.assertFalse(ticket["launchable"])
        self.assertTrue(any("needs_adr" in reason for reason in ticket["not_ready_reasons"]))

    def test_ticket_con_huella_rota_no_esta_congelado(self) -> None:
        ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        ticket["catala_metadata_sha256"] = "0" * 64
        self.galicia_repo([ticket])
        code, envelope = self.call("backlog", "list")
        self.assertEqual(code, 0)
        listed = envelope["data"]["tickets"][0]
        self.assertFalse(listed["frozen"])
        self.assertFalse(listed["launchable"])
        self.assertTrue(
            any("catala_metadata_sha256" in reason for reason in listed["not_ready_reasons"])
        )

    def test_repo_sin_fragmentos_lista_vacia_en_verde(self) -> None:
        code, envelope = self.call("backlog", "list")
        self.assertEqual(code, 0)
        self.assertEqual(envelope["verdict"], "pass")
        self.assertEqual(envelope["data"], {"tickets": []})

    def test_ticket_estatal_tiene_territorio_estatal(self) -> None:
        ticket = state_ticket_payload("W4-IS-01", "Lis_value_corrections", "sociedades")
        build_repo(
            self.root,
            {"sociedades": state_fragment_payload("sociedades", [ticket])},
            fragment_dir="docs/wave4_backlog",
        )
        code, envelope = self.call("backlog", "list")
        self.assertEqual(code, 0)
        listed = envelope["data"]["tickets"]
        self.assertEqual(len(listed), 1)
        self.assertEqual(listed[0]["id"], "W4-IS-01")
        self.assertEqual(listed[0]["fragment"], "sociedades")
        self.assertEqual(listed[0]["wave"], "4")
        self.assertEqual(listed[0]["tax"], "desconocido")
        self.assertEqual(listed[0]["territory"], "estatal")


class BacklogFragmentsTest(PipelineApiTestCase):
    def test_fragmento_congelado_sin_planner_pendiente(self) -> None:
        self.galicia_repo()
        code, envelope = self.call("backlog", "fragments")
        self.assertEqual(code, 0)
        self.assertEqual(envelope["command"], "backlog fragments")
        fragments = envelope["data"]["fragments"]
        self.assertEqual(len(fragments), 1)
        fragment = fragments[0]
        self.assertEqual(
            set(fragment),
            {
                "fragment",
                "path",
                "wave",
                "tax",
                "territory",
                "frozen",
                "frozen_sha256",
                "needs_planner",
            },
        )
        self.assertEqual(fragment["fragment"], "galicia")
        self.assertEqual(fragment["path"], "docs/wave2_backlog/galicia.json")
        self.assertEqual(fragment["wave"], "2")
        self.assertEqual(fragment["tax"], "irpf")
        self.assertEqual(fragment["territory"], "galicia")
        self.assertTrue(fragment["frozen"])
        self.assertIsNone(fragment["frozen_sha256"])
        self.assertFalse(fragment["needs_planner"])

    def test_fragmento_con_ticket_sin_congelar_pide_planner(self) -> None:
        ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        ticket["catala_metadata_sha256"] = "0" * 64
        self.galicia_repo([ticket])
        code, envelope = self.call("backlog", "fragments")
        self.assertEqual(code, 0)
        fragment = envelope["data"]["fragments"][0]
        self.assertFalse(fragment["frozen"])
        self.assertTrue(fragment["needs_planner"])

    def test_fragmento_con_json_invalido_es_fail_del_planner(self) -> None:
        directory = self.root / "docs" / "wave2_backlog"
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "roto.json").write_text("{no es json", encoding="utf-8")
        code, envelope = self.call("backlog", "fragments")
        self.assertEqual(code, 1)
        self.assertEqual(envelope["verdict"], "fail")
        self.assertEqual(envelope["data"], {"fragments": []})
        problem = envelope["problems"][0]
        self.assertEqual(problem["code"], "backlog.invalid")
        self.assertEqual(problem["path"], "docs/wave2_backlog/roto.json")
        self.assertEqual(problem["blame"], "planner")


class LaunchCheckTest(PipelineApiTestCase):
    def test_ticket_congelado_es_lanzable(self) -> None:
        self.galicia_repo()
        code, envelope = self.call("launch-check", "W2-GA-01", "--role", "coder")
        self.assertEqual(code, 0)
        self.assertEqual(envelope["data"], {"launchable": True, "reasons": []})
        self.assertEqual(envelope["problems"], [])

    def test_ticket_con_launch_false_es_not_ready(self) -> None:
        ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        ticket.update(launch=False, launch_gate="No se lanza hasta la revisión personal")
        self.galicia_repo([ticket])
        code, envelope = self.call("launch-check", "W2-GA-01", "--role", "coder")
        self.assertEqual(code, 4)
        self.assertEqual(envelope["verdict"], "not_ready")
        self.assertFalse(envelope["data"]["launchable"])
        self.assertTrue(any("'launch' es false" in reason for reason in envelope["data"]["reasons"]))
        self.assertEqual(envelope["problems"][0]["code"], "launch.not_ready")
        self.assertEqual(envelope["problems"][0]["blame"], "planner")

    def test_ticket_con_contrato_bloqueado_es_not_ready(self) -> None:
        ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        ticket.update(contract_state="bloqueado")
        self.galicia_repo([ticket])
        code, envelope = self.call("launch-check", "W2-GA-01", "--role", "oracle")
        self.assertEqual(code, 4)
        self.assertFalse(envelope["data"]["launchable"])
        self.assertTrue(
            any("'contract_state' es 'bloqueado'" in reason for reason in envelope["data"]["reasons"])
        )

    def test_ticket_desconocido_es_usage(self) -> None:
        self.galicia_repo()
        code, envelope = self.call("launch-check", "W2-GA-99", "--role", "coder")
        self.assertEqual(code, 2)
        self.assertEqual(envelope["problems"][0]["code"], "ticket.unknown")

    def test_fragmento_galicia_para_planner_pasa(self) -> None:
        self.galicia_repo()
        code, envelope = self.call(
            "launch-check", "--fragment", "galicia", "--role", "planner"
        )
        self.assertEqual(code, 0)
        self.assertEqual(envelope["data"], {"launchable": True, "reasons": []})

    def test_fragmento_con_rol_no_planner_es_usage(self) -> None:
        self.galicia_repo()
        code, envelope = self.call(
            "launch-check", "--fragment", "galicia", "--role", "coder"
        )
        self.assertEqual(code, 2)
        self.assertEqual(envelope["problems"][0]["code"], "launch_check.role")

    def test_fragmento_desconocido_es_usage(self) -> None:
        code, envelope = self.call(
            "launch-check", "--fragment", "inexistente", "--role", "planner"
        )
        self.assertEqual(code, 2)
        self.assertEqual(envelope["problems"][0]["code"], "fragment.unknown")


class PromptTest(PipelineApiTestCase):
    def test_prompt_coder_trae_texto_esfuerzo_informe_y_ficheros(self) -> None:
        self.galicia_repo()
        code, envelope = self.call("prompt", "coder", "W2-GA-01")
        self.assertEqual(code, 0)
        data = envelope["data"]
        self.assertIn("text", data)
        self.assertIsInstance(data["text"], str)
        self.assertIn("W2-GA-01", data["text"])
        self.assertEqual(data["effort_hint"], "low")
        self.assertEqual(data["report_path"], "docs/ticket_reports/W2-GA-01__coder.json")
        self.assertEqual(
            data["files_owned"],
            [
                "src/ccaa/2026/galicia/galicia_birth_deduction.catala_en.md",
                "src/ccaa/tests/test_galicia_birth_deduction.catala_en.md",
                "docs/ticket_reports/W2-GA-01__coder.json",
                "docs/glossary_proposals/W2-GA-01.md",
            ],
        )

    def test_prompt_coder_en_reintento_esfuerzo_alto(self) -> None:
        self.galicia_repo()
        code, envelope = self.call("prompt", "coder", "W2-GA-01", "--attempt", "2")
        self.assertEqual(code, 0)
        self.assertEqual(envelope["data"]["effort_hint"], "high")

    def test_prompt_coder_con_ticket_no_congelado_es_not_ready(self) -> None:
        ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        ticket["catala_metadata_sha256"] = "0" * 64
        self.galicia_repo([ticket])
        code, envelope = self.call("prompt", "coder", "W2-GA-01")
        self.assertEqual(code, 4)
        self.assertEqual(envelope["verdict"], "not_ready")
        self.assertEqual(envelope["problems"][0]["code"], "prompt.not_ready")

    def test_prompt_incluye_el_feedback_aportado(self) -> None:
        self.galicia_repo()
        feedback = self.out_dir / "feedback.txt"
        text = "Corrige el redondeo único del tramo 2."
        feedback.write_text(text, encoding="utf-8")
        code, envelope = self.call(
            "prompt", "coder", "W2-GA-01", "--feedback", str(feedback)
        )
        self.assertEqual(code, 0)
        self.assertIn(text, envelope["data"]["text"])
        self.assertIn("## Corrección pedida (intento 1)", envelope["data"]["text"])

    def test_prompt_oracle_con_feedback_que_cita_el_modulo_es_fail(self) -> None:
        self.galicia_repo([ticket_payload("W2-GA-01", "Galicia_scale")])
        target_file = "src/ccaa/2026/galicia/galicia_scale.catala_en.md"
        feedback = self.out_dir / "feedback_oracle.txt"
        feedback.write_text(f"revisa {target_file} y aplica lo mismo\n", encoding="utf-8")
        code, envelope = self.call(
            "prompt", "oracle", "W2-GA-01", "--feedback", str(feedback)
        )
        self.assertEqual(code, 1)
        self.assertEqual(envelope["verdict"], "fail")
        self.assertEqual(envelope["problems"][0]["code"], "prompt.oracle_isolation")
        self.assertEqual(envelope["problems"][0]["blame"], "shared")

    def test_prompt_con_attempt_invalido_es_usage(self) -> None:
        self.galicia_repo()
        code, envelope = self.call("prompt", "coder", "W2-GA-01", "--attempt", "0")
        self.assertEqual(code, 2)
        self.assertEqual(envelope["problems"][0]["code"], "prompt.attempt")


class JudgeTest(PipelineApiTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        self.galicia_repo([self.ticket])

    def test_todo_verde_pasa(self) -> None:
        report = self.write_report(cross_report(self.ticket))
        code, envelope = self.call("judge", "W2-GA-01", "--report", str(report))
        self.assertEqual(code, 0)
        self.assertEqual(envelope["verdict"], "pass")
        data = envelope["data"]
        self.assertTrue(data["ok"])
        self.assertEqual(data["coder"], [])
        self.assertEqual(data["oracle"], [])
        self.assertEqual(data["shared"], [])
        self.assertFalse(data["infra"])
        self.assertEqual(data["feedback"], {})

    def test_fallo_solo_del_oracle_va_al_oracle_sin_material_del_coder(self) -> None:
        report = self.write_report(
            cross_report(
                self.ticket,
                ok=False,
                oracle_assertions=["this assertion doesn't hold"],
            )
        )
        code, envelope = self.call("judge", "W2-GA-01", "--report", str(report))
        self.assertEqual(code, 1)
        self.assertEqual(envelope["verdict"], "fail")
        data = envelope["data"]
        self.assertFalse(data["ok"])
        self.assertEqual(data["coder"], [])
        self.assertTrue(data["oracle"])
        self.assertEqual(data["shared"], [])
        self.assertEqual(set(data["feedback"]), {"oracle"})
        message = data["feedback"]["oracle"]
        self.assertNotIn(CODER_SENTINEL, message)
        self.assertNotIn(self.ticket["target_file"], message)
        self.assertNotIn(CODER_SENTINEL, json.dumps(data, ensure_ascii=False))
        self.assertNotIn(self.ticket["target_file"], json.dumps(data, ensure_ascii=False))
        self.assertTrue(
            any(problem["code"] == "judge.oracle" for problem in envelope["problems"])
        )

    def test_informe_ilegible_es_usage(self) -> None:
        missing = self.out_dir / "no_existe.json"
        code, envelope = self.call("judge", "W2-GA-01", "--report", str(missing))
        self.assertEqual(code, 2)
        self.assertEqual(envelope["problems"][0]["code"], "judge.report")

    def test_acepta_el_sobre_completo_de_gate_cross_check(self) -> None:
        report = self.write_report(
            {
                "contract": "1.0",
                "command": "gate",
                "data": cross_report(self.ticket),
            },
            "gate_cross_check.json",
        )
        code, envelope = self.call("judge", "W2-GA-01", "--report", str(report))
        self.assertEqual(code, 0)
        self.assertEqual(envelope["verdict"], "pass")
        self.assertTrue(envelope["data"]["ok"])


class VerifyScopeTest(PipelineApiTestCase):
    def test_cambiar_solo_el_target_file_pasa_para_coder(self) -> None:
        ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        self.galicia_repo([ticket])
        self.git_repo()
        target = self.root / ticket["target_file"]
        target.write_text(target.read_text(encoding="utf-8") + "\n# cambio\n", encoding="utf-8")
        self.git_commit_all("cambio del modulo")
        code, envelope = self.call(
            "verify-scope", "W2-GA-01", "--role", "coder", "--base", "main"
        )
        self.assertEqual(code, 0)
        self.assertEqual(envelope["verdict"], "pass")
        self.assertEqual(envelope["data"]["outside"], [])
        self.assertIn(ticket["target_file"], envelope["data"]["changed"])

    def test_un_fichero_ajeno_es_fail_blame_coder(self) -> None:
        ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        self.galicia_repo([ticket])
        self.git_repo()
        ajeno = "docs/ajeno.md"
        (self.root / ajeno).write_text("# cambio ajeno\n", encoding="utf-8")
        self.git_commit_all("cambio ajeno")
        code, envelope = self.call(
            "verify-scope", "W2-GA-01", "--role", "coder", "--base", "main"
        )
        self.assertEqual(code, 1)
        self.assertEqual(envelope["verdict"], "fail")
        self.assertEqual(envelope["data"]["outside"], [ajeno])
        problem = envelope["problems"][0]
        self.assertEqual(problem["code"], "scope.outside")
        self.assertEqual(problem["path"], ajeno)
        self.assertEqual(problem["blame"], "coder")

    def test_base_inexistente_es_usage(self) -> None:
        ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        self.galicia_repo([ticket])
        self.git_repo()
        code, envelope = self.call(
            "verify-scope", "W2-GA-01", "--role", "coder", "--base", "noexiste"
        )
        self.assertEqual(code, 2)
        self.assertEqual(envelope["problems"][0]["code"], "git.unknown_ref")


class IntegrateTest(PipelineApiTestCase):
    def test_sin_tickets_ni_sync_coverage_es_usage(self) -> None:
        code, envelope = self.call("integrate")
        self.assertEqual(code, 2)
        self.assertEqual(envelope["verdict"], "usage")
        self.assertEqual(envelope["problems"][0]["code"], "integrate.args")

    def test_ticket_desconocido_es_usage(self) -> None:
        self.galicia_repo()
        code, envelope = self.call("integrate", "W2-GA-99")
        self.assertEqual(code, 2)
        self.assertEqual(envelope["verdict"], "usage")
        self.assertEqual(envelope["problems"][0]["code"], "ticket.unknown")


class SymbolsYReportsTest(PipelineApiTestCase):
    def test_symbols_en_repo_minimo_deja_sobre_valido(self) -> None:
        code, envelope = self.call("symbols")
        self.assertEqual(envelope["verdict"], "pass")
        self.assertEqual(code, 0)
        self.assertEqual(envelope["command"], "symbols")
        self.assertEqual(envelope["data"]["changed_files"], ["docs/SYMBOLS_INDEX.md"])
        self.assertEqual(envelope["problems"], [])
        self.assertTrue((self.root / "docs" / "SYMBOLS_INDEX.md").is_file())

    def test_gate_reports_en_repo_minimo_sin_esquema_falla_con_sobre_valido(self) -> None:
        code, envelope = self.call("gate", "reports")
        self.assertEqual(envelope["verdict"], "fail")
        self.assertEqual(code, 1)
        self.assertEqual(envelope["command"], "gate")
        self.assertEqual(envelope["data"]["reports"], 0)
        self.assertTrue(envelope["problems"])
        self.assertEqual(envelope["problems"][0]["code"], "reports.error")


if __name__ == "__main__":
    unittest.main()
