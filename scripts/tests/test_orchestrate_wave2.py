"""Tests de `scripts/orchestrate_wave2.py` (Planner -> Coder + Oracle de la Oleada 2).

El backlog de la Oleada 2 lo produce el Planner leyendo cada ley autonómica, así que aquí se
prueba con **fragmentos sintéticos** en directorios temporales: nunca se crea un
`docs/WAVE2_BACKLOG.json` real (esa es la entrega del Planner, no de este ticket).
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import orchestrate_wave2 as ow  # noqa: E402

FROZEN_METADATA = """declaration scope GaliciaScale:
  input general_taxable_base content money
  output regional_scale_gross_tax content money
"""

NORM_PATH = "sources/ccaa/2026/galicia/BOE-A-2011-18161.md"
TARGET_FILE = "src/ccaa/2026/galicia/galicia_scale.catala_en.md"
CODER_TEST_FILE = "src/ccaa/tests/test_galicia_scale.catala_en.md"
ORACLE_TEST_FILE = "src/ccaa/tests/test_galicia_scale_oracle.catala_en.md"


def ticket_payload(**overrides: object) -> dict:
    ticket = {
        "id": "W2-GA-01",
        "ccaa": "galicia",
        "module_name": "GaliciaScale",
        "articles": ["Ley 13/1997 art. 2", "Ley 13/1997 art. 3", "Ley 13/1997 art. 4"],
        "target_file": TARGET_FILE,
        "test_file": CODER_TEST_FILE,
        "oracle_test_file": ORACLE_TEST_FILE,
        "scopes": ["GaliciaScale"],
        "boundary_thresholds": ["$0", "$12,450.00"],
        "edge_classes": ["negative_money", "zero_divisor", "empty_and_singleton_list", "boundary_dates"],
        "edge_classes_strict": True,
        "catala_metadata_sha256": ow.digest(FROZEN_METADATA),
    }
    ticket.update(overrides)
    return ticket


def backlog_payload(**overrides: object) -> dict:
    backlog = {
        "wave": 2,
        "ccaa": "galicia",
        "source_norm": "CCAA_GALICIA",
        "planner_freeze": {
            "catala_metadata": FROZEN_METADATA,
            "catala_metadata_sha256": ow.digest(FROZEN_METADATA),
        },
        "tickets": [ticket_payload()],
    }
    backlog.update(overrides)
    return backlog


def build_repo(root: Path, *, backlog: dict | None = None, fragments: dict[str, dict] | None = None) -> None:
    """Repo sintético: norma fijada en el MANIFEST y fragmentos de la Oleada 2."""
    (root / "sources" / "ccaa" / "2026" / "galicia").mkdir(parents=True, exist_ok=True)
    (root / NORM_PATH).write_text("# Ley\n", encoding="utf-8")
    (root / "sources" / "MANIFEST.json").write_text(
        json.dumps(
            {
                "norms": [
                    {
                        "id": "CCAA_GALICIA",
                        "ccaa": "galicia",
                        "boe_id": "BOE-A-2011-18161",
                        "commit": "0" * 40,
                        "local_path": NORM_PATH,
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    (root / "docs").mkdir(parents=True, exist_ok=True)
    if backlog is not None:
        (root / "docs" / "WAVE2_BACKLOG.json").write_text(json.dumps(backlog), encoding="utf-8")
    for name, payload in (fragments or {}).items():
        directory = root / "docs" / "wave2_backlog"
        directory.mkdir(parents=True, exist_ok=True)
        (directory / name).write_text(json.dumps(payload), encoding="utf-8")


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", "-c", "user.name=Quod", "-c", "user.email=quod@example.invalid", *args],
        text=True,
        cwd=root,
    )


class TemporaryRepoTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()


class LoadTest(TemporaryRepoTest):
    def test_lee_el_backlog_agregado_y_los_fragmentos(self) -> None:
        build_repo(
            self.root,
            backlog=backlog_payload(),
            fragments={"madrid.json": backlog_payload(ccaa="madrid", tickets=[ticket_payload(id="W2-MD-01")])},
        )
        backlogs = ow.load_wave2(self.root)
        self.assertEqual([backlog["ccaa"] for backlog in backlogs], ["galicia", "madrid"])
        self.assertEqual(ow.find_ticket(self.root, "W2-MD-01")[0]["id"], "W2-MD-01")
        self.assertIsNone(ow.find_ticket(self.root, "W2-XX-99"))

    def test_sin_backlog_no_hay_tickets(self) -> None:
        (self.root / "docs").mkdir(parents=True, exist_ok=True)
        self.assertEqual(ow.load_wave2(self.root), [])
        self.assertIsNone(ow.find_ticket(self.root, "W2-GA-01"))

    def test_la_norma_de_la_ccaa_sale_del_manifest(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        norm = ow.norm_for_ccaa(self.root, "galicia")
        assert norm is not None
        self.assertEqual(norm["local_path"], NORM_PATH)
        self.assertIsNone(ow.norm_for_ccaa(self.root, "madrid"))


class FreezeTest(TemporaryRepoTest):
    def problems(self, **overrides: object) -> list[str]:
        backlog = ow.wrap_backlog(
            backlog_payload(tickets=[ticket_payload(**overrides)]), "docs/wave2_backlog/galicia.json"
        )
        return ow.freeze_problems(backlog["tickets"][0], backlog)

    def test_ticket_congelado_no_tiene_problemas(self) -> None:
        self.assertEqual(self.problems(), [])

    def test_sin_catala_metadata_no_se_puede_lanzar(self) -> None:
        backlog = ow.wrap_backlog(backlog_payload(planner_freeze={}), "docs/wave2_backlog/galicia.json")
        problems = ow.freeze_problems(backlog["tickets"][0], backlog)
        self.assertEqual(len(problems), 1)
        self.assertIn("no ha congelado", problems[0])

    def test_huella_que_no_coincide_es_error(self) -> None:
        problems = self.problems(catala_metadata_sha256="0" * 64)
        self.assertEqual(len(problems), 1)
        self.assertIn("no coincide", problems[0])

    def test_congelacion_sin_huella_es_error(self) -> None:
        payload = backlog_payload(
            planner_freeze={"catala_metadata": FROZEN_METADATA},
            tickets=[ticket_payload(catala_metadata_sha256=None)],
        )
        backlog = ow.wrap_backlog(payload, "docs/wave2_backlog/galicia.json")
        problems = ow.freeze_problems(backlog["tickets"][0], backlog)
        self.assertEqual(len(problems), 1)
        self.assertIn("catala_metadata_sha256", problems[0])

    def test_mas_de_tres_articulos_no_es_un_ticket_atomico(self) -> None:
        problems = self.problems(articles=["1", "2", "3", "4"])
        self.assertEqual(len(problems), 1)
        self.assertIn("máximo es 3", problems[0])

    def test_ticket_sin_articulos_es_error(self) -> None:
        self.assertIn("no declara `articles`", " ".join(self.problems(articles=[])))

    def test_edge_classes_strict_es_obligatorio(self) -> None:
        problems = self.problems(edge_classes_strict=False)
        self.assertEqual(len(problems), 1)
        self.assertIn("edge_classes_strict", problems[0])

    def test_sin_oracle_test_file_el_oracle_no_tiene_donde_escribir(self) -> None:
        problems = self.problems(oracle_test_file="")
        self.assertEqual(len(problems), 1)
        self.assertIn("oracle_test_file", problems[0])

    def test_metadata_propia_del_ticket_prevalece_sobre_la_del_backlog(self) -> None:
        own = "declaration scope Otro:\n  output importe content money\n"
        backlog = ow.wrap_backlog(
            backlog_payload(
                tickets=[ticket_payload(catala_metadata=own, catala_metadata_sha256=ow.digest(own))]
            ),
            "docs/wave2_backlog/galicia.json",
        )
        self.assertEqual(ow.catala_metadata_of(backlog["tickets"][0], backlog), own)
        self.assertEqual(ow.freeze_problems(backlog["tickets"][0], backlog), [])


class AllowedFilesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.backlog = {"path": "docs/wave2_backlog/galicia.json"}
        self.ticket = ticket_payload()

    def test_coder_solo_su_modulo_su_test_y_su_cierre(self) -> None:
        self.assertEqual(
            ow.allowed_files(self.ticket, self.backlog, "coder"),
            [
                TARGET_FILE,
                CODER_TEST_FILE,
                "docs/ticket_reports/W2-GA-01__coder.json",
                "docs/glossary_proposals/W2-GA-01.md",
            ],
        )

    def test_oracle_solo_su_fichero_y_su_cierre(self) -> None:
        allowed = ow.allowed_files(self.ticket, self.backlog, "oracle")
        self.assertEqual(
            allowed, [ORACLE_TEST_FILE, "docs/ticket_reports/W2-GA-01__oracle.json"]
        )
        self.assertNotIn(TARGET_FILE, allowed)
        self.assertNotIn(CODER_TEST_FILE, allowed)

    def test_planner_solo_su_fragmento(self) -> None:
        self.assertEqual(ow.allowed_files(self.ticket, self.backlog, "planner"), ["docs/wave2_backlog/galicia.json"])

    def test_rol_desconocido_no_tiene_contrato(self) -> None:
        self.assertEqual(ow.allowed_files(self.ticket, self.backlog, "auditor"), [])

    def test_el_oracle_no_puede_tocar_el_modulo_del_coder(self) -> None:
        allowed = ow.allowed_files(self.ticket, self.backlog, "oracle")
        forbidden = ow.forbidden_changes(
            [ORACLE_TEST_FILE, TARGET_FILE, CODER_TEST_FILE, "docs/ticket_reports/W2-GA-01__oracle.json"],
            allowed,
        )
        self.assertEqual(forbidden, [TARGET_FILE, CODER_TEST_FILE])

    def test_cambios_fuera_del_repo_real_se_listan_ordenados(self) -> None:
        allowed = ow.allowed_files(self.ticket, self.backlog, "coder")
        changed = ["scripts/check_repo.py", TARGET_FILE, "AGENTS.md"]
        self.assertEqual(ow.forbidden_changes(changed, allowed), ["AGENTS.md", "scripts/check_repo.py"])

    def test_un_prefijo_con_barra_final_ampara_su_arbol(self) -> None:
        self.assertEqual(ow.forbidden_changes(["src/x/a.md"], ["src/x/"]), [])


class PromptsTest(TemporaryRepoTest):
    def test_prompt_del_planner_nombra_la_norma_fijada_y_las_trampas(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        prompt = ow.build_planner_prompt(self.root, "galicia")
        self.assertIn(NORM_PATH, prompt)
        self.assertIn("CCAA_GALICIA", prompt)
        self.assertIn("Téngase en cuenta", prompt)
        self.assertIn("Castilla-La Mancha", prompt)
        self.assertIn("Ley 9/2008", prompt)
        self.assertIn("edge_classes_strict", prompt)
        self.assertIn("oracle_test_file", prompt)
        self.assertIn("docs/wave2_backlog/galicia.json", prompt)
        self.assertIn("1 a 3 artículos", prompt)
        self.assertIn("verify-scope galicia --role planner", prompt)
        self.assertIn("ADR 003 §3.d", prompt)

    def test_prompt_del_coder_lleva_la_spec_congelada_y_no_ve_al_oracle(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        prompt = ow.build_coder_prompt(self.root, ticket, backlog)
        self.assertIn(FROZEN_METADATA.strip().splitlines()[0], prompt)
        self.assertIn(ow.digest(FROZEN_METADATA), prompt)
        self.assertIn(TARGET_FILE, prompt)
        self.assertIn(CODER_TEST_FILE, prompt)
        self.assertIn("docs/ticket_reports/W2-GA-01__coder.json", prompt)
        self.assertIn("clerk typecheck", prompt)
        self.assertIn("ADR 003 §3.d", prompt)
        self.assertNotIn("```catala\n", prompt)
        self.assertIn("No escribas ni leas el fichero del Oracle", prompt)

    def test_prompt_del_oracle_es_ciego(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        prompt = ow.build_oracle_prompt(self.root, ticket, backlog)
        self.assertIn(FROZEN_METADATA.strip().splitlines()[0], prompt)
        self.assertIn(ORACLE_TEST_FILE, prompt)
        self.assertIn("docs/ticket_reports/W2-GA-01__oracle.json", prompt)
        self.assertIn(NORM_PATH, prompt)
        self.assertNotIn(CODER_TEST_FILE, prompt)
        self.assertNotIn("No escribas", prompt)
        self.assertIn("No leas ni abras el módulo del Coder", prompt)
        # Trabaja en paralelo sobre un esqueleto: su puerta es el typecheck, no `clerk test`.
        self.assertIn("Tu puerta es `clerk typecheck` en verde", prompt)
        self.assertIn("NO ejecutes `clerk test` como criterio de entrega", prompt)

    def test_prompt_del_coder_permite_su_propuesta_de_glosario(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        prompt = ow.build_coder_prompt(self.root, ticket, backlog)
        self.assertIn("docs/glossary_proposals/W2-GA-01.md", prompt)
        self.assertIn("docs/glossary_proposals/W2-GA-01.md", ow.allowed_files(ticket, backlog, "coder"))
        self.assertIn("check_repo.py --skip-symbol-index", prompt)

    def test_prompt_coder_y_oracle_exigen_la_congelacion(self) -> None:
        backlog = backlog_payload()
        backlog["planner_freeze"] = {}
        build_repo(self.root, backlog=backlog)
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-coder", "W2-GA-01"]), 1)
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-oracle", "W2-GA-01"]), 1)
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-coder", "W2-XX-00"]), 1)

    def test_prompt_coder_y_oracle_en_verde_con_la_spec_congelada(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-coder", "W2-GA-01"]), 0)
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-oracle", "W2-GA-01"]), 0)

    def test_planner_de_una_ccaa_desconocida_o_sin_norma_falla(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-planner", "bizkaia"]), 1)
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-planner", "madrid"]), 1)
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-planner", "galicia"]), 0)

    def test_list_ordena_por_congelacion(self) -> None:
        build_repo(
            self.root,
            fragments={"galicia.json": backlog_payload(), "madrid.json": backlog_payload(
                ccaa="madrid", planner_freeze={}, tickets=[ticket_payload(id="W2-MD-01", ccaa="madrid")]
            )},
        )
        self.assertEqual(ow.main(["--root", str(self.root), "list"]), 0)
        self.assertEqual(ow.main(["--root", str(self.root), "list", "--ccaa", "galicia"]), 0)
        self.assertEqual(ow.main(["--root", str(self.root), "list", "--ccaa", "aragon"]), 1)


class VerifyScopeTest(TemporaryRepoTest):
    """Puerta de la auditoría streaming: cada rol solo toca lo suyo y el Oracle no ve el módulo."""

    def git_repo(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        (self.root / "src" / "ccaa" / "2026" / "galicia").mkdir(parents=True, exist_ok=True)
        (self.root / "src" / "ccaa" / "tests").mkdir(parents=True, exist_ok=True)
        (self.root / TARGET_FILE).write_text("> Module GaliciaScale\n", encoding="utf-8")
        git(self.root, "init", "--quiet")
        git(self.root, "add", "-A")
        git(self.root, "commit", "--quiet", "-m", "base")

    def test_el_oracle_solo_puede_escribir_su_fichero_y_su_cierre(self) -> None:
        self.git_repo()
        (self.root / ORACLE_TEST_FILE).write_text("> Using GaliciaScale\n", encoding="utf-8")
        self.assertEqual(
            ow.main(["--root", str(self.root), "verify-scope", "W2-GA-01", "--role", "oracle", "--base", "HEAD"]),
            0,
        )

    def test_el_oracle_no_puede_tocar_el_modulo_del_coder(self) -> None:
        self.git_repo()
        (self.root / TARGET_FILE).write_text("> Module GaliciaScale\n# cambio\n", encoding="utf-8")
        self.assertEqual(
            ow.main(["--root", str(self.root), "verify-scope", "W2-GA-01", "--role", "oracle", "--base", "HEAD"]),
            1,
        )

    def test_el_coder_puede_escribir_su_modulo_y_su_test(self) -> None:
        self.git_repo()
        (self.root / TARGET_FILE).write_text("> Module GaliciaScale\n# implementado\n", encoding="utf-8")
        reports = self.root / "docs" / "ticket_reports"
        reports.mkdir(parents=True, exist_ok=True)
        (reports / "W2-GA-01__coder.json").write_text("{}", encoding="utf-8")
        self.assertEqual(
            ow.main(["--root", str(self.root), "verify-scope", "W2-GA-01", "--role", "coder", "--base", "HEAD"]),
            0,
        )

    def test_el_planner_se_verifica_por_ccaa(self) -> None:
        self.git_repo()
        fragments = self.root / "docs" / "wave2_backlog"
        fragments.mkdir(parents=True, exist_ok=True)
        (fragments / "galicia.json").write_text(json.dumps(backlog_payload()), encoding="utf-8")
        self.assertEqual(
            ow.main(["--root", str(self.root), "verify-scope", "galicia", "--role", "planner", "--base", "HEAD"]),
            0,
        )
        (self.root / TARGET_FILE).write_text("> Module GaliciaScale\n# el planner no escribe Catala\n", encoding="utf-8")
        self.assertEqual(
            ow.main(["--root", str(self.root), "verify-scope", "galicia", "--role", "planner", "--base", "HEAD"]),
            1,
        )

    def test_ticket_o_rol_desconocido_falla(self) -> None:
        self.git_repo()
        self.assertEqual(
            ow.main(["--root", str(self.root), "verify-scope", "W2-XX-00", "--role", "coder", "--base", "HEAD"]), 1
        )
        with self.assertRaises(SystemExit):
            ow.main(["--root", str(self.root), "verify-scope", "W2-GA-01", "--role", "auditor"])


class ContratoDelTicketTest(unittest.TestCase):
    def test_las_quince_ccaa_de_regimen_comun_del_glosario(self) -> None:
        self.assertEqual(len(ow.COMMON_REGIME_CCAA), 15)
        for slug in ("galicia", "madrid", "cataluna", "comunitat_valenciana", "castilla_la_mancha"):
            self.assertIn(slug, ow.COMMON_REGIME_CCAA)
        for foral in ("navarra", "bizkaia", "gipuzkoa", "alava"):
            self.assertNotIn(foral, ow.COMMON_REGIME_CCAA)
        self.assertEqual(ow.ROLES, ("planner", "coder", "oracle"))
        self.assertEqual(ow.MAX_ARTICLES_PER_TICKET, 3)

    def test_los_fragmentos_reales_de_la_oleada_2_estan_congelados(self) -> None:
        """Los fragmentos del Planner existen y cada ticket tiene su spec congelada y válida."""
        directory = ow.ROOT / "docs" / "wave2_backlog"
        # `schema.json` es el esquema de los fragmentos, no un fragmento: no tiene tickets.
        fragments = sorted(path for path in directory.glob("*.json") if path.name != "schema.json")
        self.assertTrue(fragments)
        for fragment in fragments:
            backlog = json.loads(fragment.read_text(encoding="utf-8"))
            backlog["path"] = str(fragment.relative_to(ow.ROOT))
            for ticket in backlog["tickets"]:
                self.assertEqual(ow.freeze_problems(ticket, backlog), [], ticket["id"])


if __name__ == "__main__":
    unittest.main()
