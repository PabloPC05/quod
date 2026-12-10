"""Tests de `scripts/fetch_norm.sh` (descarga, alta en el MANIFEST y verificación).

Los tests no tocan la red: `curl` se sustituye por un doble que copia ficheros de un directorio
de fixtures, así que se ejercita el script completo —emparejamiento con el MANIFEST, descarga
atómica, anotación de SHA-256 y `--verify`— sin depender de GitHub.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "fetch_norm.sh"

COMMIT_A = "a" * 40
COMMIT_B = "b" * 40

FRONTMATTER = """---
title: "Ley 1/2026, de 2 de enero, de prueba"
identifier: "BOE-A-2026-1"
last_updated: "2026-01-01"
source_updated_at: "2026-01-03T10:00:00Z"
---

# Cuerpo de la norma de prueba

Texto literal.
"""

# Doble de `curl`: copia `<FAKE_CURL_DIR>/<basename de la URL>` en el destino de `-o`. Con
# FAKE_CURL_MODE=fail simula un 404 y con FAKE_CURL_MODE=empty una respuesta vacía.
FAKE_CURL = '''#!/usr/bin/env python3
import os
import shutil
import sys

args = sys.argv[1:]
destino = None
url = None
i = 0
while i < len(args):
    arg = args[i]
    if arg == "-o":
        destino = args[i + 1]
        i += 2
        continue
    if arg.startswith("-"):
        i += 1
        continue
    url = arg
    i += 1

modo = os.environ.get("FAKE_CURL_MODE", "ok")
if modo == "fail" or url is None or destino is None:
    sys.exit(22)
if modo == "empty":
    open(destino, "w", encoding="utf-8").close()
    sys.exit(0)

origen = os.path.join(os.environ.get("FAKE_CURL_DIR", ""), os.path.basename(url))
if not os.path.isfile(origen):
    sys.exit(22)
shutil.copyfile(origen, destino)
'''


class FetchNormTest(unittest.TestCase):
    """Cada test monta un repo mínimo: `scripts/fetch_norm.sh` + `sources/MANIFEST.json`."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        (self.root / "scripts").mkdir()
        (self.root / "sources").mkdir()
        shutil.copyfile(SCRIPT, self.root / "scripts" / "fetch_norm.sh")
        (self.root / "scripts" / "fetch_norm.sh").chmod(0o755)

        self.fixtures = self.root / "fixtures"
        self.fixtures.mkdir()
        self.bin = self.root / "bin"
        self.bin.mkdir()
        fake_curl = self.bin / "curl"
        fake_curl.write_text(FAKE_CURL, encoding="utf-8")
        fake_curl.chmod(0o755)

        self.manifest = self.root / "sources" / "MANIFEST.json"
        self._escribir_manifest({"source_repo": "https://example.invalid", "pinned_commit": None, "norms": []})

    # --- utilidades ---------------------------------------------------------
    def _escribir_manifest(self, datos: dict) -> None:
        self.manifest.write_text(json.dumps(datos, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def _leer_manifest(self) -> dict:
        return json.loads(self.manifest.read_text(encoding="utf-8"))

    def _fixture(self, nombre: str, contenido: str = FRONTMATTER) -> None:
        (self.fixtures / nombre).write_text(contenido, encoding="utf-8")

    def _run(self, *args: str, modo: str = "ok") -> subprocess.CompletedProcess:
        env = dict(os.environ)
        env["PATH"] = f"{self.bin}{os.pathsep}{env.get('PATH', '')}"
        env["FAKE_CURL_DIR"] = str(self.fixtures)
        env["FAKE_CURL_MODE"] = modo
        return subprocess.run(
            ["bash", str(self.root / "scripts" / "fetch_norm.sh"), *args],
            capture_output=True,
            text=True,
            env=env,
            cwd=self.root,
        )

    def _alta(
        self, *extra: str, commit: str = COMMIT_A, id_: str = "PRUEBA_2026", modo: str = "ok"
    ) -> subprocess.CompletedProcess:
        return self._run(
            "--add",
            "--id",
            id_,
            "--boe-id",
            "BOE-A-2026-1",
            "--tax-year",
            "2026",
            "--title",
            "Ley 1/2026, de prueba",
            "es/ab/BOE-A-2026-1.md",
            f"sources/aux/2026/{id_}.md",
            commit,
            *extra,
            modo=modo,
        )

    # --- CLI ----------------------------------------------------------------
    def test_help(self) -> None:
        resultado = self._run("--help")
        self.assertEqual(resultado.returncode, 0)
        self.assertIn("Uso:", resultado.stdout)
        self.assertIn("--add", resultado.stdout)
        self.assertIn("--verify", resultado.stdout)

    def test_sin_argumentos_falla_con_uso(self) -> None:
        resultado = self._run()
        self.assertEqual(resultado.returncode, 2)
        self.assertIn("Uso:", resultado.stderr)

    def test_demasiados_posicionales(self) -> None:
        resultado = self._run("es/ab/BOE-A-2026-1.md", "sources/a.md", COMMIT_A, "sobra")
        self.assertEqual(resultado.returncode, 2)

    def test_opcion_desconocida(self) -> None:
        resultado = self._run("--no-existe", "es/ab/BOE-A-2026-1.md", "sources/a.md")
        self.assertEqual(resultado.returncode, 2)

    def test_add_sin_id_falla(self) -> None:
        resultado = self._run("--add", "es/ab/BOE-A-2026-1.md", "sources/aux/2026/a.md", COMMIT_A)
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("--add necesita --id", resultado.stderr)

    def test_metadatos_de_alta_sin_add_fallan(self) -> None:
        resultado = self._run("--boe-id", "BOE-A-2026-1", "es/ab/BOE-A-2026-1.md", "sources/a.md", COMMIT_A)
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("solo valen junto a --add", resultado.stderr)

    def test_commit_invalido(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        resultado = self._run("es/ab/BOE-A-2026-1.md", "sources/aux/2026/a.md", "main")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("commit inválido", resultado.stderr)

    def test_local_path_fuera_de_sources(self) -> None:
        resultado = self._run("es/ab/BOE-A-2026-1.md", "docs/a.md", COMMIT_A)
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("debe empezar por sources/", resultado.stderr)

    def test_local_path_con_puntos_suspensivos(self) -> None:
        resultado = self._run("es/ab/BOE-A-2026-1.md", "sources/../a.md", COMMIT_A)
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("no puede contener '..'", resultado.stderr)

    def test_sin_manifest_falla(self) -> None:
        self.manifest.unlink()
        resultado = self._run("es/ab/BOE-A-2026-1.md", "sources/aux/2026/a.md", COMMIT_A)
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("no existe", resultado.stderr)

    # --- alta y descarga ----------------------------------------------------
    def test_add_registra_descarga_y_anota_huella(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        resultado = self._alta()
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn("Alta en el MANIFEST", resultado.stdout)

        destino = self.root / "sources/aux/2026/PRUEBA_2026.md"
        self.assertTrue(destino.is_file())
        self.assertEqual(destino.read_text(encoding="utf-8"), FRONTMATTER)

        entrada = self._leer_manifest()["norms"][0]
        self.assertEqual(entrada["id"], "PRUEBA_2026")
        self.assertEqual(entrada["boe_id"], "BOE-A-2026-1")
        self.assertEqual(entrada["title"], "Ley 1/2026, de prueba")
        self.assertEqual(entrada["tax_year"], 2026)
        self.assertEqual(entrada["legalize_path"], "es/ab/BOE-A-2026-1.md")
        self.assertEqual(entrada["local_path"], "sources/aux/2026/PRUEBA_2026.md")
        self.assertEqual(entrada["commit"], COMMIT_A)
        self.assertEqual(len(entrada["sha256"]), 64)
        self.assertEqual(entrada["bytes"], len(FRONTMATTER.encode("utf-8")))
        self.assertEqual(entrada["source_updated_at"], "2026-01-03T10:00:00Z")
        self.assertEqual(entrada["source_effective_date"], "2026-01-01")

    def test_add_reutiliza_entrada_existente_por_id(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        self.assertEqual(self._alta().returncode, 0)
        segundo = self._alta(commit=COMMIT_B)
        self.assertEqual(segundo.returncode, 0, segundo.stderr)
        normas = self._leer_manifest()["norms"]
        self.assertEqual(len(normas), 1)
        self.assertEqual(normas[0]["commit"], COMMIT_B)

    def test_add_dos_normas_pinned_commit_nulo(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        self._fixture("BOE-A-2026-2.md")
        self.assertEqual(self._alta().returncode, 0)
        segundo = self._run(
            "--add",
            "--id",
            "OTRA_2026",
            "es/cd/BOE-A-2026-2.md",
            "sources/aux/2026/OTRA_2026.md",
            COMMIT_B,
        )
        self.assertEqual(segundo.returncode, 0, segundo.stderr)
        datos = self._leer_manifest()
        self.assertIsNone(datos["pinned_commit"])
        self.assertIn("commit de origen de cada norma", datos["pinned_commit_note"])

    def test_pinned_commit_con_commit_comun(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        self._fixture("BOE-A-2026-2.md")
        self.assertEqual(self._alta().returncode, 0)
        self.assertEqual(
            self._run("--add", "--id", "OTRA_2026", "es/cd/BOE-A-2026-2.md", "sources/aux/2026/OTRA_2026.md", COMMIT_A).returncode,
            0,
        )
        datos = self._leer_manifest()
        self.assertEqual(datos["pinned_commit"], COMMIT_A)

    def test_idempotente_no_reescribe_si_ya_esta_fijado(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        self.assertEqual(self._alta().returncode, 0)
        antes = self.manifest.read_text(encoding="utf-8")
        segundo = self._alta()
        self.assertEqual(segundo.returncode, 0, segundo.stderr)
        self.assertIn("Sin cambios", segundo.stdout)
        self.assertEqual(self.manifest.read_text(encoding="utf-8"), antes)

    def test_descarga_vacia_no_deja_destino(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        resultado = self._alta(modo="empty")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("llegó vacía", resultado.stderr)
        self.assertFalse((self.root / "sources/aux/2026/PRUEBA_2026.md").exists())

    def test_descarga_fallida_no_deja_destino(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        resultado = self._alta(modo="fail")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("no pude descargar", resultado.stderr)
        self.assertFalse((self.root / "sources/aux/2026/PRUEBA_2026.md").exists())

    def test_instantanea_snapshot_of_exige_commit(self) -> None:
        self._escribir_manifest(
            {
                "norms": [
                    {
                        "id": "PRUEBA_PRE2027",
                        "legalize_path": "es/ab/BOE-A-2026-1.md",
                        "local_path": "sources/aux/2026/pre2027/PRUEBA_PRE2027.md",
                        "snapshot_of": "PRUEBA_2026",
                    }
                ]
            }
        )
        resultado = self._run("es/ab/BOE-A-2026-1.md", "sources/aux/2026/pre2027/PRUEBA_PRE2027.md")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("instantánea histórica", resultado.stderr)

    def test_instantanea_historical_of_exige_commit(self) -> None:
        self._escribir_manifest(
            {
                "norms": [
                    {
                        "id": "PRUEBA_PRE2013",
                        "legalize_path": "es/ab/BOE-A-2026-1.md",
                        "local_path": "sources/aux/2012/PRUEBA_PRE2013.md",
                        "historical_of": "PRUEBA_2026",
                    }
                ]
            }
        )
        resultado = self._run("es/ab/BOE-A-2026-1.md", "sources/aux/2012/PRUEBA_PRE2013.md")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("instantánea histórica", resultado.stderr)

    def test_instantanea_con_commit_explicito(self) -> None:
        self._escribir_manifest(
            {
                "norms": [
                    {
                        "id": "PRUEBA_PRE2013",
                        "legalize_path": "es/ab/BOE-A-2026-1.md",
                        "local_path": "sources/aux/2012/PRUEBA_PRE2013.md",
                        "historical_of": "PRUEBA_2026",
                        "sha256": None,
                        "commit": None,
                    }
                ]
            }
        )
        self._fixture("BOE-A-2026-1.md")
        resultado = self._run("es/ab/BOE-A-2026-1.md", "sources/aux/2012/PRUEBA_PRE2013.md", COMMIT_B)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        entrada = self._leer_manifest()["norms"][0]
        self.assertEqual(entrada["commit"], COMMIT_B)
        self.assertEqual(len(entrada["sha256"]), 64)

    # --- verificación -------------------------------------------------------
    def test_verify_ok(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        self.assertEqual(self._alta().returncode, 0)
        resultado = self._run("--verify")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn("verify OK: 1 normas", resultado.stdout)
        self.assertIn("commit=" + COMMIT_A[:12], resultado.stdout)

    def test_verify_detecta_fichero_manipulado(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        self.assertEqual(self._alta().returncode, 0)
        destino = self.root / "sources/aux/2026/PRUEBA_2026.md"
        destino.write_text(FRONTMATTER + "\nlínea añadida a mano\n", encoding="utf-8")
        resultado = self._run("--verify")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("SHA-256 no coincide", resultado.stderr)

    def test_verify_detecta_fichero_ausente(self) -> None:
        self._fixture("BOE-A-2026-1.md")
        self.assertEqual(self._alta().returncode, 0)
        (self.root / "sources/aux/2026/PRUEBA_2026.md").unlink()
        resultado = self._run("--verify")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("falta el fichero", resultado.stderr)

    def test_verify_detecta_entrada_sin_huella(self) -> None:
        self._escribir_manifest(
            {"norms": [{"id": "SIN_HUELLA", "local_path": "sources/aux/2026/a.md", "commit": COMMIT_A}]}
        )
        (self.root / "sources/aux/2026").mkdir(parents=True)
        (self.root / "sources/aux/2026/a.md").write_text("x", encoding="utf-8")
        resultado = self._run("--verify")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("sin sha256", resultado.stderr)

    def test_verify_detecta_commit_invalido(self) -> None:
        self._escribir_manifest(
            {
                "norms": [
                    {
                        "id": "COMMIT_RAMA",
                        "local_path": "sources/aux/2026/a.md",
                        "commit": "main",
                        "sha256": "0" * 64,
                    }
                ]
            }
        )
        (self.root / "sources/aux/2026").mkdir(parents=True)
        (self.root / "sources/aux/2026/a.md").write_text("x", encoding="utf-8")
        resultado = self._run("--verify")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("commit de origen inválido", resultado.stderr)

    def test_verify_detecta_local_path_duplicado(self) -> None:
        self._escribir_manifest(
            {
                "norms": [
                    {
                        "id": "UNA",
                        "local_path": "sources/aux/2026/a.md",
                        "commit": COMMIT_A,
                        "sha256": "0" * 64,
                    },
                    {
                        "id": "OTRA",
                        "local_path": "sources/aux/2026/a.md",
                        "commit": COMMIT_A,
                        "sha256": "0" * 64,
                    },
                ]
            }
        )
        (self.root / "sources/aux/2026").mkdir(parents=True)
        (self.root / "sources/aux/2026/a.md").write_text("x", encoding="utf-8")
        resultado = self._run("--verify")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("local_path duplicado", resultado.stderr)

    def test_verify_detecta_id_duplicado(self) -> None:
        self._escribir_manifest(
            {
                "norms": [
                    {
                        "id": "MISMO",
                        "local_path": "sources/aux/2026/a.md",
                        "commit": COMMIT_A,
                        "sha256": "0" * 64,
                    },
                    {
                        "id": "MISMO",
                        "local_path": "sources/aux/2026/b.md",
                        "commit": COMMIT_A,
                        "sha256": "0" * 64,
                    },
                ]
            }
        )
        (self.root / "sources/aux/2026").mkdir(parents=True)
        for nombre in ("a.md", "b.md"):
            (self.root / f"sources/aux/2026/{nombre}").write_text("x", encoding="utf-8")
        resultado = self._run("--verify")
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("id duplicado", resultado.stderr)


if __name__ == "__main__":
    unittest.main()
