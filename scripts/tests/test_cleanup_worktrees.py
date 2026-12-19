"""Tests de `scripts/cleanup_worktrees.py` (limpieza segura de worktrees de las colas).

Todos los casos se montan en directorios temporales con un repo git de verdad y un remoto `origin`
en local: no se toca ningún worktree del checkout, no se llama a la red y no se borra nada fuera de
`tempfile.TemporaryDirectory`.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import cleanup_worktrees as cw  # noqa: E402
import run_wave2_queue as rq  # noqa: E402


def git(cwd: Path, *argv: str) -> str:
    result = subprocess.run(
        ["git", *argv],
        cwd=cwd,
        text=True,
        capture_output=True,
        check=True,
        env={
            **os.environ,
            "GIT_AUTHOR_NAME": "t",
            "GIT_AUTHOR_EMAIL": "t@t",
            "GIT_COMMITTER_NAME": "t",
            "GIT_COMMITTER_EMAIL": "t@t",
        },
    )
    return result.stdout.strip()


class WorktreeCase(unittest.TestCase):
    """Repo temporal con su remoto local: base `main`, `origin/main` y varios worktrees."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base_dir = Path(self._tmp.name)
        self.origin = self.base_dir / "origin.git"
        git(self.base_dir, "init", "--bare", "-q", str(self.origin))
        self.repo = self.base_dir / "quod"
        self.repo.mkdir()
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "config", "user.name", "t")
        git(self.repo, "config", "user.email", "t@t")
        (self.repo / "modulo.md").write_text("uno\n", encoding="utf-8")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "inicial")
        git(self.repo, "remote", "add", "origin", str(self.origin))
        git(self.repo, "push", "-q", "origin", "main")
        git(self.repo, "fetch", "-q", "origin")
        self.state = self.base_dir / "wave_state_dev.json"
        self.pool_file = self.base_dir / "wave_state_pool.json"
        self.write_state([])

    def tearDown(self) -> None:
        subprocess.run(["git", "worktree", "prune"], cwd=self.repo, capture_output=True)
        self._tmp.cleanup()

    # -- utilidades ---------------------------------------------------------------------------

    def write_state(self, tasks: list[dict]) -> None:
        self.state.write_text(json.dumps({"tasks": tasks}), encoding="utf-8")

    def write_pool(self, worktrees: dict, quarantined: dict | None = None) -> None:
        self.pool_file.write_text(
            json.dumps({"worktrees": worktrees, "quarantined": quarantined or {}}), encoding="utf-8"
        )

    def worktree(self, name: str, branch: str = "", *, commits: int = 0, push: bool = False) -> Path:
        """Worktree en `<tmp>/<name>` con su rama (o desacoplado) y, si se pide, commits propios."""
        path = self.base_dir / name
        if branch:
            git(self.repo, "worktree", "add", "-q", "-b", branch, str(path), "main")
        else:
            git(self.repo, "worktree", "add", "-q", "--detach", str(path), "main")
        for index in range(commits):
            (path / f"entrega{index}.md").write_text(f"{name}\n", encoding="utf-8")
            git(path, "add", "-A")
            git(path, "commit", "-q", "-m", f"entrega {index} de {name}")
        if push:
            self.push(branch)
        return path

    def push(self, branch: str) -> None:
        git(self.repo, "push", "-q", "origin", branch)
        git(self.repo, "fetch", "-q", "origin")

    def old(self, path: Path, days: float = 5.0) -> None:
        """Envejece el worktree para que pase la ventana de gracia."""
        stamp = time.time() - days * 86400
        os.utime(path, (stamp, stamp))

    def plan(self, **kwargs):
        values = dict(
            state_path=self.state,
            pool_path=self.pool_file,
            roots=[self.base_dir],
            cwds=set(),
        )
        values.update(kwargs)
        return cw.build_plan(self.repo, **values)

    def verdict(self, verdicts, name: str):
        target = (self.base_dir / name).resolve()
        for verdict in verdicts:
            if Path(verdict.path).resolve() == target:
                return verdict
        raise AssertionError(f"{name} no está en el plan")

    # -- casos --------------------------------------------------------------------------------

    def test_un_worktree_publicado_y_viejo_es_candidato_y_el_resto_se_conserva(self) -> None:
        fusionado = self.worktree("fusionado")  # rama en `main`: contenido en la base
        sucio = self.worktree("sucio", "sucio")
        (sucio / "nota.txt").write_text("sin commitear\n", encoding="utf-8")
        publicado = self.worktree("publicado", "publicada", commits=1, push=True)
        sin_publicar = self.worktree("sin-publicar", "local", commits=1)
        for path in (fusionado, sucio, publicado, sin_publicar):
            self.old(path)

        verdicts = self.plan()
        self.assertEqual(self.verdict(verdicts, "fusionado").action, "remove")
        self.assertEqual(self.verdict(verdicts, "publicado").action, "remove")

        self.assertEqual(self.verdict(verdicts, "sucio").action, "keep")
        self.assertIn("sucio", self.verdict(verdicts, "sucio").reason)
        self.assertEqual(self.verdict(verdicts, "sin-publicar").action, "keep")
        self.assertIn("no publicado", self.verdict(verdicts, "sin-publicar").reason)

    def test_un_commit_local_despues_de_publicar_lo_conserva(self) -> None:
        path = self.worktree("divergente", "divergente", commits=1, push=True)
        (path / "tarde.md").write_text("tarde\n", encoding="utf-8")
        git(path, "add", "-A")
        git(path, "commit", "-q", "-m", "commit sin publicar")
        self.old(path)

        verdict = self.verdict(self.plan(), "divergente")
        self.assertEqual(verdict.action, "keep")
        self.assertIn("sin publicar", verdict.reason)
        self.assertIn("1 commit", verdict.reason)

    def test_la_ventana_de_gracia_protege_lo_recien_usado(self) -> None:
        path = self.worktree("reciente")
        verdict = self.verdict(self.plan(), "reciente")
        self.assertEqual(verdict.action, "keep")
        self.assertIn("uso reciente", verdict.reason)

        self.old(path)
        self.assertEqual(self.verdict(self.plan(), "reciente").action, "remove")

    def test_una_rama_viva_de_la_cola_protege_su_worktree(self) -> None:
        path = self.worktree("verificando", "wave-2c/W1-AA-01/coder")
        self.old(path)
        self.write_state([
            {"id": "W1-AA-01:coder", "state": "VERIFYING", "branch": "wave-2c/W1-AA-01/coder"},
        ])
        verdict = self.verdict(self.plan(), "verificando")
        self.assertEqual(verdict.action, "keep")
        self.assertIn("rama viva", verdict.reason)
        self.assertIn("W1-AA-01:coder", verdict.reason)

        self.write_state([
            {"id": "W1-AA-01:coder", "state": "MERGED", "branch": "wave-2c/W1-AA-01/coder"},
        ])
        self.assertEqual(self.verdict(self.plan(), "verificando").action, "remove")

    def test_un_slot_del_pool_ocupado_o_en_cuarentena_protege_su_worktree(self) -> None:
        path = self.worktree("wt-st-01")
        self.old(path)
        self.write_pool({"wt-st-01": {"path": str(path), "registered": True}})
        self.write_state([
            {"id": "W1-AA-01:coder", "state": "RUNNING", "branch": "otra", "pool_slot": "wt-st-01"},
        ])
        verdict = self.verdict(self.plan(), "wt-st-01")
        self.assertEqual(verdict.action, "keep")
        self.assertIn("slot wt-st-01", verdict.reason)

        self.write_state([])
        self.write_pool({"wt-st-01": {"path": str(path), "registered": True}}, {"wt-st-01": {"task": "x"}})
        verdict = self.verdict(self.plan(), "wt-st-01")
        self.assertEqual(verdict.action, "keep")
        self.assertIn("cuarentena", verdict.reason)

        self.write_pool({"wt-st-01": {"path": str(path), "registered": True}})
        self.assertEqual(self.verdict(self.plan(), "wt-st-01").action, "remove")

    def test_lo_bloqueado_y_lo_dudoso_no_se_tocan(self) -> None:
        bloqueado = self.worktree("bloqueado", "bloqueada")
        git(self.repo, "worktree", "lock", str(bloqueado))
        fuera = self.worktree("fuera")
        enlace = self.base_dir / "enlace"
        enlace.symlink_to(bloqueado)
        for path in (bloqueado, fuera):
            self.old(path)

        verdicts = self.plan(roots=[self.base_dir / "otra-raiz"])
        self.assertEqual(self.verdict(verdicts, "bloqueado").action, "keep")
        self.assertIn("lock", self.verdict(verdicts, "bloqueado").reason)
        self.assertIn("raíces permitidas", self.verdict(verdicts, "fuera").reason)

        verdicts = self.plan()
        self.assertIn("lock", self.verdict(verdicts, "bloqueado").reason)

    def test_un_cwd_de_proceso_dentro_del_worktree_lo_protege(self) -> None:
        path = self.worktree("con-proceso")
        self.old(path)
        verdict = self.verdict(self.plan(cwds={path / "sub"}), "con-proceso")
        self.assertEqual(verdict.action, "keep")
        self.assertIn("proceso vivo", verdict.reason)

    def test_el_checkout_principal_nunca_es_candidato(self) -> None:
        verdicts = self.plan()
        principal = [v for v in verdicts if Path(v.path).resolve() == self.repo.resolve()][0]
        self.assertEqual(principal.action, "keep")
        self.assertIn("checkout principal", principal.reason)

    def test_un_registro_prunable_se_deja_a_git_worktree_prune(self) -> None:
        path = self.worktree("desaparecido")
        self.old(path)
        subprocess.run(["rm", "-rf", str(path)], check=True)
        verdict = self.verdict(self.plan(), "desaparecido")
        self.assertEqual(verdict.action, "keep")
        self.assertIn("prune", verdict.reason)

    def test_aplicar_borra_solo_los_candidatos_y_sin_force(self) -> None:
        candidato = self.worktree("candidato", "candidata")
        prote = self.worktree("protegido", "protegida")
        (prote / "nota.txt").write_text("pendiente\n", encoding="utf-8")
        for path in (candidato, prote):
            self.old(path)

        verdicts = self.plan()
        self.assertEqual(self.verdict(verdicts, "candidato").action, "remove")
        removed = cw.apply_plan(
            verdicts,
            self.repo,
            state_path=self.state,
            pool_path=self.pool_file,
            roots=[self.base_dir],
            log=lambda _message: None,
        )
        self.assertEqual([Path(verdict.path).name for verdict in removed], ["candidato"])
        self.assertFalse(candidato.exists())
        self.assertTrue((prote / "nota.txt").exists(), "lo sucio sigue en su sitio")

        listing = git(self.repo, "worktree", "list", "--porcelain")
        self.assertNotIn(str(candidato), listing)
        self.assertIn(str(prote), listing)
        self.assertEqual(git(self.repo, "branch", "--list", "candidata").strip(), "candidata",
                         "la rama no la borra esta herramienta")

    def test_aplicar_repite_la_comprobacion_antes_de_borrar(self) -> None:
        path = self.worktree("activo-a-medias")
        self.old(path)
        verdicts = self.plan()
        self.assertEqual(self.verdict(verdicts, "activo-a-medias").action, "remove")
        # Entre el plan y el borrado la cola arranca una tarea sobre esa rama.
        self.write_state([
            {"id": "W1-AA-01:coder", "state": "RUNNING", "branch": "", "worktree": str(path)},
        ])
        removed = cw.apply_plan(
            verdicts,
            self.repo,
            state_path=self.state,
            pool_path=self.pool_file,
            roots=[self.base_dir],
            log=lambda _message: None,
        )
        self.assertEqual(removed, [])
        self.assertTrue(path.exists(), "no se borra lo que se activó mientras tanto")

    def test_el_limite_acota_la_pasada(self) -> None:
        for name in ("uno", "dos", "tres"):
            self.old(self.worktree(name))
        removed = cw.apply_plan(
            self.plan(),
            self.repo,
            state_path=self.state,
            pool_path=self.pool_file,
            roots=[self.base_dir],
            limit=2,
            log=lambda _message: None,
        )
        self.assertEqual(len(removed), 2)

    def test_una_simulacion_no_borra_nada(self) -> None:
        path = self.worktree("intacto")
        self.old(path)
        verdicts = self.plan()
        self.assertEqual(self.verdict(verdicts, "intacto").action, "remove")
        self.assertTrue(path.exists())

    def test_sin_estado_legible_no_hay_plan(self) -> None:
        self.state.write_text("{ esto no es json", encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.plan()

    def test_sin_estado_no_hay_plan(self) -> None:
        self.state.unlink()
        with self.assertRaises(SystemExit):
            self.plan()

    def test_la_cli_simula_por_defecto_y_aplica_con_apply(self) -> None:
        path = self.worktree("cli", "cli-rama")
        (path / "trabajo.md").write_text("x" * 2048, encoding="utf-8")
        git(path, "add", "-A")
        git(path, "commit", "-q", "-m", "trabajo")
        self.push("cli-rama")
        self.old(path)
        common = [
            "--repo", str(self.repo), "--state", str(self.state),
            "--pool-file", str(self.pool_file), "--root", str(self.base_dir), "--json",
        ]
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            self.assertEqual(cw.main([*common, "--sizes"]), 0)
        payload = json.loads(buffer.getvalue())
        self.assertEqual(payload["mode"], "simulate")
        self.assertEqual([item["path"] for item in payload["candidates"]], [str(path.resolve())])
        self.assertGreater(payload["candidates"][0]["size_bytes"], 0)
        self.assertTrue(path.exists(), "la simulación no borra")

        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            self.assertEqual(cw.main([*common, "--apply"]), 0)
        payload = json.loads(buffer.getvalue())
        self.assertEqual(payload["mode"], "apply")
        self.assertEqual(payload["summary"]["removed"], 1)
        self.assertFalse(path.exists())

    def test_informe_json_y_texto(self) -> None:
        path = self.worktree("candidato")
        self.old(path)
        verdicts = self.plan()
        text = cw.render(verdicts, self.repo, simulate=True)
        self.assertIn("SIMULACIÓN", text)
        self.assertIn(str(path), text)
        payload = json.loads(cw.render(verdicts, self.repo, simulate=True, json_output=True))
        self.assertEqual(payload["mode"], "simulate")
        self.assertEqual(payload["summary"]["remove"], 1)
        self.assertEqual([item["path"] for item in payload["candidates"]], [str(path.resolve())])
        self.assertTrue(payload["summary"]["keep"] >= 1)


class ParseTest(unittest.TestCase):
    def test_parsea_desacoplado_bloqueado_y_prunable(self) -> None:
        porcelain = (
            "worktree /a/quod\nHEAD 111\nbranch refs/heads/main\n\n"
            "worktree /b/pool\nHEAD 222\ndetached\nlocked razon\n\n"
            "worktree /c/viejo\nHEAD 333\ndetached\nprunable gitdir file points to non-existent location\n"
        )
        worktrees = cw.parse_worktrees(porcelain)
        self.assertEqual([wt.path.name for wt in worktrees], ["quod", "pool", "viejo"])
        self.assertEqual(worktrees[0].branch, "main")
        self.assertTrue(worktrees[1].detached)
        self.assertTrue(worktrees[1].locked)
        self.assertTrue(worktrees[2].prunable)
        self.assertEqual(worktrees[2].branch, "")

    def test_raices_por_defecto_son_el_pool_y_el_temporal(self) -> None:
        pool = {"worktrees": {"wt-st-01": {"path": "/x/quod-pool/wt-st-01"}}}
        roots = cw.default_roots(Path("/x/quod"), pool)
        self.assertIn(Path("/x/quod-pool"), roots)
        self.assertIn(Path(tempfile.gettempdir()).resolve(), roots)
        self.assertNotIn(Path("/"), roots)

    def test_una_ruta_fuera_de_las_raices_no_entra(self) -> None:
        self.assertTrue(cw.inside(Path("/x/quod-pool/wt-st-01/"), [Path("/x/quod-pool")]))
        self.assertFalse(cw.inside(Path("/x/otro"), [Path("/x/quod-pool")]))


if __name__ == "__main__":
    unittest.main()
