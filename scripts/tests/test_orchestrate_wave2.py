"""Tests de `scripts/orchestrate_wave2.py` (Planner -> Coder + Oracle de la Oleada 2).

El backlog de la Oleada 2 lo produce el Planner leyendo cada ley autonómica, así que aquí se
prueba con **fragmentos sintéticos** en directorios temporales: nunca se crea un
`docs/WAVE2_BACKLOG.json` real (esa es la entrega del Planner, no de este ticket).
"""

from __future__ import annotations

import contextlib
import io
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


def build_repo(
    root: Path,
    *,
    backlog: dict | None = None,
    fragments: dict[str, dict] | None = None,
    extra_norms: dict[str, str] | None = None,
    source_files: dict[str, str] | None = None,
) -> None:
    """Repo sintético: norma fijada en el MANIFEST y fragmentos de la Oleada 2.

    `extra_norms` añade normas de otras comunidades al MANIFEST (slug -> nombre del fichero) para
    poder pedir el prompt del Planner de cada una sin depender de las rutas del repo real.
    `source_files` escribe ficheros de `sources/` con contenido propio (ruta -> texto), que es lo que
    necesitan los tests del extracto del BOE.
    """
    (root / "sources" / "ccaa" / "2026" / "galicia").mkdir(parents=True, exist_ok=True)
    (root / NORM_PATH).write_text("# Ley\n", encoding="utf-8")
    for path, content in (source_files or {}).items():
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    norms = [
        {
            "id": "CCAA_GALICIA",
            "ccaa": "galicia",
            "boe_id": "BOE-A-2011-18161",
            "commit": "0" * 40,
            "local_path": NORM_PATH,
        }
    ]
    for ccaa, file_name in (extra_norms or {}).items():
        directory = root / "sources" / "ccaa" / "2026" / ccaa
        directory.mkdir(parents=True, exist_ok=True)
        (directory / file_name).write_text("# Ley\n", encoding="utf-8")
        norms.append(
            {
                "id": f"CCAA_{ccaa.upper()}",
                "ccaa": ccaa,
                "boe_id": file_name.removesuffix(".md"),
                "commit": "0" * 40,
                "local_path": (directory / file_name).relative_to(root).as_posix(),
            }
        )
    (root / "sources" / "MANIFEST.json").write_text(
        json.dumps({"norms": norms}), encoding="utf-8"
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
        self.assertEqual(ow.allowed_files(self.ticket, self.backlog, "integrador"), [])

    def test_el_auditor_solo_su_cierre(self) -> None:
        self.assertEqual(
            ow.allowed_files(self.ticket, self.backlog, "auditor"),
            ["docs/ticket_reports/W2-GA-01__auditor.json"],
        )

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
    def test_prompt_del_planner_nombra_la_norma_fijada_y_el_contrato(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        prompt = ow.build_planner_prompt(self.root, "galicia")
        self.assertIn(NORM_PATH, prompt)
        self.assertIn("CCAA_GALICIA", prompt)
        self.assertIn("edge_classes_strict", prompt)
        self.assertIn("oracle_test_file", prompt)
        self.assertIn("docs/wave2_backlog/galicia.json", prompt)
        self.assertIn("1 a 3 artículos", prompt)
        self.assertIn("verify-scope galicia --role planner", prompt)
        self.assertIn("ADR 003 §3.d", prompt)
        self.assertIn("docs/wave2_backlog/schema.json", prompt)

    def test_prompt_del_planner_exige_incompatibilities_y_global_caps(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        prompt = ow.build_planner_prompt(self.root, "galicia")
        self.assertIn("`incompatibilities`: **obligatoria, aunque sea `[]`**", prompt)
        self.assertIn("`global_caps`: **obligatoria, aunque sea `[]`**", prompt)
        # El formato de las dos claves se explica con el esquema del fragmento.
        self.assertIn("properties.incompatibilities.items", prompt)
        self.assertIn("chooser: \"contribuyente\"", prompt)
        self.assertIn("chooser: \"modelo\"", prompt)
        self.assertIn("igual que en `tickets[].produces`", prompt)
        self.assertIn("lista **cerrada**", prompt)
        self.assertIn("unidad que agota el tope", prompt)
        self.assertIn("fixed_amounts", prompt)
        # Y el fragmento tiene que validar contra el esquema que lee `check_repo.py`.
        self.assertIn("validar contra `docs/wave2_backlog/schema.json`", prompt)
        self.assertIn("scripts/check_repo.py", prompt)

    def test_prompt_del_planner_recoge_las_lecciones_de_la_oleada_2a(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        prompt = ow.build_planner_prompt(self.root, "galicia")
        self.assertIn("Lecciones de la Oleada 2A", prompt)
        # (a) contraste con el Manual y ADR 004 §6, (b) quién elige la incompatibilidad.
        self.assertIn("Manual Práctico de Renta", prompt)
        self.assertIn("needs_adr: true", prompt)
        self.assertIn("ADR 004 §6", prompt)
        self.assertIn("ADR 004 §2", prompt)
        # (c) acotaciones, (d) topes explícitos, (e) fichero = módulo, (f) mktemp.
        self.assertIn("ADR 003 §4.1", prompt)
        self.assertIn("`[0, 1]`", prompt)
        self.assertIn("a partir del tercero", prompt)
        self.assertIn("`> Module`", prompt)
        self.assertIn("mktemp -d", prompt)
        self.assertIn("nunca un `/tmp` fijo", prompt)

    def test_el_prompt_del_planner_cierra_el_contrato_de_nombres(self) -> None:
        """El cierre avisa de la puerta nueva: el nombre del contrato sale de la metadata."""
        build_repo(self.root, backlog=backlog_payload())
        prompt = " ".join(ow.build_planner_prompt(self.root, "galicia").split())
        self.assertIn(
            "Cada `consumes[].name` debe ser un `input`/`context` declarado en el `scope` de tu "
            "`catala-metadata` y cada `produces[].name` un `output`; lo comprueba `check_repo.py`",
            prompt,
        )
        self.assertIn("`general_tax_base` donde la escala declara `general_taxable_base`", prompt)

    def test_el_prompt_del_planner_no_pide_ejecutar_el_cableado(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        prompt = ow.build_planner_prompt(self.root, "galicia")
        self.assertIn("No ejecutes `python3 scripts/wire_wave2.py galicia --check`", prompt)
        self.assertIn("cableable", prompt)
        self.assertIn("nombres únicos", prompt)
        self.assertIn("igual a su `> Module`", prompt)

    def test_el_cierre_del_planner_no_se_pide_mientras_verify_scope_no_lo_admita(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        self.assertFalse(ow.planner_report_admitted("galicia"))
        self.assertEqual(ow.planner_report_path("galicia"), "docs/ticket_reports/galicia__planner.json")
        prompt = ow.build_planner_prompt(self.root, "galicia")
        self.assertIn("No escribas `docs/ticket_reports/galicia__planner.json`", prompt)
        self.assertIn("`verify-scope --role planner`", prompt)
        self.assertIn("solo admite el fragmento", prompt)

    def test_el_prompt_de_castilla_la_mancha_no_denuncia_una_ley_que_no_falta(self) -> None:
        build_repo(
            self.root,
            backlog=backlog_payload(),
            extra_norms={"castilla_la_mancha": "BOE-A-2014-1368.md"},
        )
        prompt = ow.build_planner_prompt(self.root, "castilla_la_mancha")
        self.assertIn("CCAA_CASTILLA_LA_MANCHA", prompt)
        # La Ley 9/2008 está derogada por la Ley 8/2013: el tramo está completo en el fichero fijado.
        self.assertIn("Ley 8/2013", prompt)
        self.assertIn("**derogada**", prompt)
        self.assertNotIn("no está** en legalize-es", prompt)
        self.assertNotIn("no está en legalize-es", prompt)
        self.assertNotIn("deuda (`open_doubts`)", prompt)

    def test_el_prompt_de_cataluna_trae_su_trampa_y_solo_la_suya(self) -> None:
        build_repo(
            self.root,
            backlog=backlog_payload(),
            extra_norms={"cataluna": "BOE-A-2024-6951.md"},
        )
        prompt = ow.build_planner_prompt(self.root, "cataluna")
        self.assertIn("sources/ccaa/2026/cataluna/BOE-A-2024-6951.md", prompt)
        self.assertIn("art. 684-2", prompt)
        self.assertIn("CCAA_CATALUNA_PRE2027_A", prompt)
        self.assertIn("pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md", prompt)
        self.assertIn("art. 611-1", prompt)
        # Nada de las trampas de las demás comunidades.
        for ajena in ("STC 63/2026", "Decreto-ley 5/2026", "art. 32.8", "DA 5.ª", "29,35 %"):
            self.assertNotIn(ajena, prompt)

    def test_el_prompt_de_la_comunitat_valenciana_usa_la_escala_del_cuerpo(self) -> None:
        build_repo(
            self.root,
            backlog=backlog_payload(),
            extra_norms={"comunitat_valenciana": "BOE-A-1998-8202.md"},
        )
        prompt = ow.build_planner_prompt(self.root, "comunitat_valenciana")
        self.assertIn("cuerpo del art. 2", prompt)
        self.assertIn("29,35 %", prompt)
        self.assertIn("Téngase en cuenta", prompt)
        self.assertIn("no hay instantánea `pre2027` posible", prompt)
        for ajena in ("STC 63/2026", "Decreto-ley 5/2026", "CCAA_CATALUNA_PRE2027_A", "art. 684-2"):
            self.assertNotIn(ajena, prompt)

    def test_el_prompt_de_una_comunidad_sin_trampa_no_hereda_las_ajenas(self) -> None:
        build_repo(
            self.root,
            backlog=backlog_payload(),
            extra_norms={"andalucia": "BOE-A-2021-17915.md"},
        )
        prompt = ow.build_planner_prompt(self.root, "andalucia")
        self.assertIn("Ninguna documentada para `andalucia`", prompt)
        for ajena in (
            "STC 63/2026",
            "Decreto-ley 5/2026",
            "CCAA_CATALUNA_PRE2027_A",
            "art. 32.8",
            "DA 5.ª",
            "7,75 % a 25 %",
            "Ley 8/2013",
            "29,35 %",
        ):
            self.assertNotIn(ajena, prompt)

    def test_cada_trampa_del_diccionario_es_de_una_comunidad_del_glosario(self) -> None:
        for ccaa in ow.PLANNER_TRAPS:
            self.assertIn(ccaa, ow.COMMON_REGIME_CCAA)
        for ccaa in ("cataluna", "comunitat_valenciana", "la_rioja", "murcia", "extremadura", "canarias"):
            self.assertIn(ccaa, ow.PLANNER_TRAPS)

    def test_la_trampa_de_cataluna_cita_la_instantanea_fijada(self) -> None:
        """La instantánea que nombra la trampa existe en el MANIFEST del repo, con su commit."""
        snapshot = ow.load_manifest().get("CCAA_CATALUNA_PRE2027_A")
        assert snapshot is not None
        cataluna = " ".join(ow.PLANNER_TRAPS["cataluna"])
        self.assertIn(snapshot["local_path"], cataluna)
        self.assertIn(snapshot["commit"][:12], cataluna)

    def test_los_tres_prompts_listan_todos_los_adr_menos_la_plantilla(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        adr = self.root / "docs" / "ADR"
        adr.mkdir(parents=True, exist_ok=True)
        for name in ("000-template.md", "003-convenciones.md", "005-dudas-canario.md", "999-futuro.md"):
            (adr / name).write_text("# ADR\n", encoding="utf-8")
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        prompts = (
            ow.build_planner_prompt(self.root, "galicia"),
            ow.build_coder_prompt(self.root, ticket, backlog),
            ow.build_oracle_prompt(self.root, ticket, backlog),
        )
        for prompt in prompts:
            for name in ("003-convenciones.md", "005-dudas-canario.md", "999-futuro.md"):
                self.assertIn(f"docs/ADR/{name}", prompt)
            self.assertNotIn("000-template.md", prompt)

    def test_coder_y_oracle_compilan_solo_dentro_de_clerk_slot(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        for prompt in (
            ow.build_coder_prompt(self.root, ticket, backlog),
            ow.build_oracle_prompt(self.root, ticket, backlog),
        ):
            self.assertIn("scripts/clerk_slot.sh", prompt)
            self.assertNotIn("nix develop --command bash", prompt)
            self.assertNotIn("nix develop --command clerk", prompt)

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
        # La verificación rápida añade `--skip-legal-text` (el texto legal lo comprueba el paso
        # anterior, ya por fichero) delante de los dos `--skip` que ya estaban: el wording completo
        # se comprueba en `VerificacionRapidaTest`.
        self.assertIn("check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures", prompt)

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
        # `bizkaia` ya es un territorio conocido (2C), pero sin norma foral fijada no arranca.
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-planner", "bizkaia"]), 1)
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-planner", "euskadi"]), 1)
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


class ExtractoBoeTest(TemporaryRepoTest):
    """El texto legal del ticket viaja en el prompt, exacto y sin las redacciones de 2027."""

    NORMA = "sources/ccaa/2026/galicia/ley.md"
    LINEAS = [f"linea {numero}" for numero in range(1, 11)]

    def setUp(self) -> None:
        super().setUp()
        self.texto = "\n".join(self.LINEAS) + "\n"

    def build(self, source_lines: dict[str, str], source_files: dict[str, str] | None = None):
        build_repo(
            self.root,
            backlog=backlog_payload(tickets=[ticket_payload(source_lines=source_lines)]),
            source_files={self.NORMA: self.texto, **(source_files or {})},
        )
        return ow.find_ticket(self.root, "W2-GA-01")

    def test_extrae_el_rango_exacto_con_las_lineas_inclusivas(self) -> None:
        ticket, backlog = self.build({"escala_autonomica": f"{self.NORMA}:3-5"})
        excerpts = ow.extract_boe_excerpts(self.root, ticket)
        self.assertEqual([bloque["text"] for bloque in excerpts["blocks"]], ["linea 3\nlinea 4\nlinea 5"])
        self.assertEqual(excerpts["total_lines"], 3)
        self.assertEqual(excerpts["ceiling"], 450)
        prompt = ow.build_coder_prompt(self.root, ticket, backlog)
        self.assertIn("linea 3\nlinea 4\nlinea 5", prompt)
        self.assertIn(f"`{self.NORMA}` líneas 3–5", prompt)
        self.assertIn("Texto literal fijado del BOE (listo para copiar byte a byte)", prompt)
        self.assertIn("linea 3\nlinea 4\nlinea 5", ow.build_oracle_prompt(self.root, ticket, backlog))

    def test_el_texto_incrustado_no_se_normaliza(self) -> None:
        crudo = "  con sangría  \n\tcon tabulador\ncon «comillas» y — guiones\n"
        ticket, _ = self.build({"raro": "sources/raro.md:1-3"}, source_files={"sources/raro.md": crudo})
        excerpts = ow.extract_boe_excerpts(self.root, ticket)
        self.assertEqual(excerpts["blocks"][0]["text"], crudo.rstrip("\n"))

    def test_una_referencia_sin_rango_es_lectura_opcional(self) -> None:
        ref = "sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md (art. 68.1)"
        ticket, backlog = self.build({"inversion_estatal_2012": ref})
        excerpts = ow.extract_boe_excerpts(self.root, ticket)
        self.assertEqual(excerpts["blocks"], [])
        self.assertEqual([item["ref"] for item in excerpts["optional"]], [ref])
        prompt = ow.build_coder_prompt(self.root, ticket, backlog)
        self.assertIn("Lectura opcional", prompt)
        self.assertIn(ref, prompt)

    def test_una_ruta_que_no_existe_no_rompe_el_prompt(self) -> None:
        ticket, backlog = self.build({"fantasma": "sources/no/existe.md:1-4"})
        excerpts = ow.extract_boe_excerpts(self.root, ticket)
        self.assertEqual(excerpts["blocks"], [])
        self.assertEqual([item["label"] for item in excerpts["optional"]], ["fantasma"])
        self.assertIn("Lectura opcional", ow.build_coder_prompt(self.root, ticket, backlog))

    def test_la_nota_de_2027_se_avisa_pero_nunca_se_pega(self) -> None:
        ticket, backlog = self.build(
            {
                "escala_autonomica": f"{self.NORMA}:1-2",
                "nota_2027_excluida": f"{self.NORMA}:6-8",
            }
        )
        excerpts = ow.extract_boe_excerpts(self.root, ticket)
        self.assertEqual([bloque["label"] for bloque in excerpts["blocks"]], ["escala_autonomica"])
        self.assertEqual([item["label"] for item in excerpts["excluded"]], ["nota_2027_excluida"])
        self.assertEqual(excerpts["total_lines"], 2)
        for prompt in (
            ow.build_coder_prompt(self.root, ticket, backlog),
            ow.build_oracle_prompt(self.root, ticket, backlog),
        ):
            self.assertIn(f"EXCLUIDO (redacción 2027, NO copiar): {self.NORMA}:6-8", prompt)
            for linea in self.LINEAS[5:8]:
                self.assertNotIn(linea, prompt)

    def test_el_techo_de_lineas_deja_fuera_lo_que_no_cabe(self) -> None:
        grande = "\n".join(f"L{numero}" for numero in range(1, 601)) + "\n"
        build_repo(
            self.root,
            backlog=backlog_payload(
                tickets=[
                    ticket_payload(
                        source_lines={
                            "primero": "sources/grande.md:1-300",
                            "segundo": "sources/grande.md:301-600",
                        }
                    )
                ]
            ),
            source_files={"sources/grande.md": grande},
        )
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        excerpts = ow.extract_boe_excerpts(self.root, ticket)
        self.assertEqual(ow.BOE_EXCERPT_LINE_CEILING, 450)
        self.assertEqual([bloque["label"] for bloque in excerpts["blocks"]], ["primero"])
        self.assertEqual(excerpts["total_lines"], 300)
        self.assertEqual([item["label"] for item in excerpts["omitted"]], ["segundo"])
        prompt = ow.build_coder_prompt(self.root, ticket, backlog)
        self.assertIn("Fuera del techo de 450 líneas", prompt)
        self.assertIn("`segundo`: `sources/grande.md:301-600` (300 líneas)", prompt)
        self.assertNotIn("L301", prompt)


class BlockquotesDelBoeTest(TemporaryRepoTest):
    """Las notas del BOE con `>` inicial rompen el `typecheck`: los prompts lo avisan y el extracto no se toca."""

    NORMA = "sources/ccaa/2026/galicia/notas.md"
    TEXTO = (
        "linea 1\n"
        "> <small>Nota del BOE con blockquote</small>\n"
        "linea 3\n"
    )
    LLANO = "linea 1\nlinea 2\nlinea 3\n"

    def build(self, texto: str = "") -> tuple[dict, dict]:
        build_repo(
            self.root,
            backlog=backlog_payload(
                tickets=[ticket_payload(source_lines={"nota_boe": f"{self.NORMA}:1-3"})]
            ),
            source_files={self.NORMA: texto or self.TEXTO},
        )
        found = ow.find_ticket(self.root, "W2-GA-01")
        assert found is not None
        return found

    def test_el_extracto_cuenta_las_lineas_con_mayor_que_sin_tocarlas(self) -> None:
        ticket, _backlog = self.build()
        excerpts = ow.extract_boe_excerpts(self.root, ticket)
        self.assertEqual(excerpts["blockquote_lines"], 1)
        self.assertEqual(excerpts["blocks"][0]["blockquotes"], 1)
        # El bloque sigue siendo literal: el aviso va en el encabezado, no dentro del extracto.
        self.assertIn("> <small>Nota del BOE con blockquote</small>", excerpts["blocks"][0]["text"])

    def test_el_prompt_avisa_de_quitar_el_mayor_al_copiarlas(self) -> None:
        ticket, backlog = self.build()
        for prompt in (
            ow.build_coder_prompt(self.root, ticket, backlog),
            ow.build_oracle_prompt(self.root, ticket, backlog),
        ):
            self.assertIn("son notas del BOE", prompt)
            self.assertIn("quita el `>` inicial", prompt)
            self.assertIn("directiva de módulo", prompt)
            self.assertIn("> <small>Nota del BOE con blockquote</small>", prompt)

    def test_sin_lineas_con_mayor_que_no_hay_aviso(self) -> None:
        ticket, backlog = self.build(texto=self.LLANO)
        excerpts = ow.extract_boe_excerpts(self.root, ticket)
        self.assertEqual(excerpts["blockquote_lines"], 0)
        prompt = ow.build_coder_prompt(self.root, ticket, backlog)
        self.assertNotIn("son notas del BOE", prompt)
        self.assertNotIn("quita el `>` inicial", prompt)

    def test_la_chuleta_prohibe_las_lineas_que_empiezan_por_mayor_que(self) -> None:
        for directiva in ("> Module", "> Using", "> Include"):
            self.assertIn(directiva, ow.CHEATSHEET)
        self.assertIn("Nunca una línea que empiece por `>`", ow.CHEATSHEET)
        self.assertIn("sin el `>` inicial", ow.CHEATSHEET)

    def test_los_dos_prompts_llevan_la_regla_visible_del_mayor_que(self) -> None:
        ticket, backlog = self.build()
        for prompt in (
            ow.build_coder_prompt(self.root, ticket, backlog),
            ow.build_oracle_prompt(self.root, ticket, backlog),
        ):
            self.assertIn("Ninguna otra línea de tu fichero puede empezar por `>`", prompt)
            self.assertIn("sin el `>` inicial", prompt)

    def test_los_dos_prompts_llevan_el_bucle_de_reparacion_sin_material_del_coder(self) -> None:
        ticket, backlog = self.build()
        for prompt in (
            ow.build_coder_prompt(self.root, ticket, backlog),
            ow.build_oracle_prompt(self.root, ticket, backlog),
        ):
            self.assertIn("## Bucle de reparación", prompt)
            self.assertIn("Nunca pases una puerta debilitándola", prompt)
            self.assertIn("Copia los nombres, no los adivines", prompt)
        # Genérico: nada de rutas ni ramas de ningún módulo, para no romper la ceguera del Oracle.
        for token in ("target_file", "test_file", "wave-2c/", "diff --git"):
            self.assertNotIn(token, ow.REPAIR_LOOP)

    def test_la_puerta_de_cierre_de_los_dos_roles_incluye_check_boundaries(self) -> None:
        ticket, backlog = self.build()
        coder = ow.build_coder_prompt(self.root, ticket, backlog)
        oracle = ow.build_oracle_prompt(self.root, ticket, backlog)
        self.assertIn("python3 scripts/check_boundaries.py", coder)
        self.assertIn("python3 scripts/check_boundaries.py", oracle)
        # En el Coder, `check_boundaries.py` va antes de `verify-scope` en la misma cadena.
        self.assertIn(
            "python3 scripts/check_boundaries.py && python3 scripts/orchestrate_wave2.py "
            "verify-scope W2-GA-01 --role coder",
            coder,
        )


class AdrFiltradoTest(TemporaryRepoTest):
    """Solo entran los apartados de ADR que hablan del ticket, no los siete ADR enteros."""

    def write_adr(self, name: str, texto: str) -> None:
        directory = self.root / "docs" / "ADR"
        directory.mkdir(parents=True, exist_ok=True)
        (directory / name).write_text(texto, encoding="utf-8")

    def test_el_apartado_que_nombra_el_ticket_entra(self) -> None:
        self.write_adr(
            "005-dudas.md",
            "# ADR-005\n\n## Decisión adoptada\n\n### Comunitat Valenciana\n\n"
            "#### 12. Art. 4.Cuatro: recongela W2-CV-06\n\nLa minoración se aplica al límite.\n\n"
            "#### 13. Otra cosa\n\nTexto ajeno a este ticket.\n\n## Consecuencias\n\nNada.\n",
        )
        ticket = ticket_payload(id="W2-CV-06", ccaa="comunitat_valenciana", articles=["Valencia 4.Uno.e"])
        relevant = ow.relevant_adr_excerpts(self.root, ticket, {"ccaa": "comunitat_valenciana"})
        self.assertEqual(relevant["basis"], "ticket")
        self.assertEqual([section["number"] for section in relevant["sections"]], ["12"])
        self.assertIn("minoración se aplica al límite", relevant["sections"][0]["body"])
        self.assertEqual(relevant["sections"][0]["parent"], "Comunitat Valenciana")

    def test_un_apartado_de_otra_comunidad_con_el_mismo_articulo_no_entra(self) -> None:
        self.write_adr(
            "007-dudas.md",
            "# ADR-007\n\n## Decisión adoptada\n\n### Extremadura\n\n"
            "#### 2. Art. 5.Cuatro de Extremadura\n\nNo es el art. 5.Cuatro de Galicia.\n",
        )
        ticket = ticket_payload(articles=["Galicia 5.Tres", "Galicia 5.Cuatro"])
        relevant = ow.relevant_adr_excerpts(self.root, ticket, {"ccaa": "galicia"})
        self.assertEqual(relevant["sections"], [])
        self.assertEqual(relevant["basis"], "")

    def test_sin_apartado_del_ticket_se_cae_a_los_de_su_comunidad(self) -> None:
        self.write_adr(
            "004-dudas.md",
            "# ADR-004\n\n## Decisión adoptada\n\n### 2. Galicia, art. 5: incompatibilidades\n\n"
            "La elección es del contribuyente.\n",
        )
        ticket = ticket_payload(articles=["Galicia 5.Veinticinco"])
        relevant = ow.relevant_adr_excerpts(self.root, ticket, {"ccaa": "galicia"})
        self.assertEqual(relevant["basis"], "comunidad")
        self.assertEqual(len(relevant["sections"]), 1)
        prompt = ow.build_coder_prompt(
            self.root, ticket, {"path": "docs/wave2_backlog/galicia.json", "ccaa": "galicia"}
        )
        self.assertIn("elegidos porque nombran esta comunidad", prompt)

    def test_si_ningun_adr_menciona_el_ticket_queda_la_lista_completa(self) -> None:
        self.write_adr("003-convenciones.md", "# ADR-003\n\n## Contexto\n\nSin apartados.\n")
        self.write_adr("009-otro.md", "# ADR-009\n\n## Decisión adoptada\n\n### Murcia\n\n#### 1. Otra\n\nAjeno.\n")
        ticket = ticket_payload(articles=["Galicia 5.Tres"])
        relevant = ow.relevant_adr_excerpts(self.root, ticket, {"ccaa": "galicia"})
        self.assertEqual(relevant["basis"], "")
        self.assertEqual(relevant["sections"], [])
        prompt = ow.build_oracle_prompt(
            self.root, ticket, {"path": "docs/wave2_backlog/galicia.json", "ccaa": "galicia"}
        )
        self.assertIn("Ningún apartado de los ADR menciona este ticket", prompt)
        self.assertIn("`docs/ADR/009-otro.md`", prompt)


class FiltradoDelRepoRealTest(unittest.TestCase):
    """Los apartados concretos que pide la Oleada 2B, sobre el backlog y los ADR reales."""

    def relevant(self, ticket_id: str) -> dict:
        found = ow.find_ticket(ow.ROOT, ticket_id)
        assert found is not None, ticket_id
        ticket, backlog = found
        return ow.relevant_adr_excerpts(ow.ROOT, ticket, backlog)

    def test_el_ticket_de_la_comunitat_valenciana_recibe_el_apartado_12_del_adr_005(self) -> None:
        sections = [
            section
            for section in self.relevant("W2-CV-06")["sections"]
            if section["adr"].endswith("005-dudas-planner-oleada-2b-canario.md")
        ]
        self.assertIn("12", [section["number"] for section in sections])
        # El título del apartado es el que dice de qué va; el cuerpo, la decisión.
        self.assertIn("la minoración por renta se aplica al límite", "\n".join(s["title"] for s in sections))

    def test_el_ticket_gallego_recibe_el_apartado_1_del_adr_004(self) -> None:
        sections = self.relevant("W2-GA-04")["sections"]
        propias = [section for section in sections if section["adr"].endswith("004-dudas-planner-oleada-2a.md")]
        self.assertIn("1", [section["number"] for section in propias])
        self.assertIn("250 euros adicionales", "\n".join(section["body"] for section in propias))
        # Y no arrastra apartados de las demás comunidades: el filtro no es un volcado de ADR.
        self.assertEqual(
            [section["adr"] for section in sections if not section["adr"].endswith("004-dudas-planner-oleada-2a.md")],
            [],
        )

    def test_el_prompt_del_coder_solo_trae_los_apartados_del_ticket(self) -> None:
        found = ow.find_ticket(ow.ROOT, "W2-CV-06")
        assert found is not None
        ticket, backlog = found
        prompt = ow.build_coder_prompt(ow.ROOT, ticket, backlog)
        self.assertIn("§12 (Comunitat Valenciana)", prompt)
        self.assertNotIn("§13 (Comunitat Valenciana)", prompt)
        self.assertNotIn("## Consecuencias", prompt)
        # La lista completa de ADR sigue ahí como consulta.
        self.assertIn("Lista completa de ADR", prompt)
        for path in ow.adr_paths(ow.ROOT):
            self.assertIn(path, prompt)


class ExtractoDelRepoRealTest(unittest.TestCase):
    """El extracto incrustado es el de `sources/`, y la nota de 2027 de la CV no entra nunca."""

    TICKETS = ("W2-AN-03", "W2-CT-03", "W2-CV-01")

    def excerpts(self, ticket_id: str) -> dict:
        found = ow.find_ticket(ow.ROOT, ticket_id)
        assert found is not None, ticket_id
        return ow.extract_boe_excerpts(ow.ROOT, found[0])

    def test_el_texto_incrustado_coincide_byte_a_byte_con_sources(self) -> None:
        for ticket_id in self.TICKETS:
            found = ow.find_ticket(ow.ROOT, ticket_id)
            assert found is not None
            ticket, backlog = found
            coder = ow.build_coder_prompt(ow.ROOT, ticket, backlog)
            oracle = ow.build_oracle_prompt(ow.ROOT, ticket, backlog)
            excerpts = self.excerpts(ticket_id)
            self.assertTrue(excerpts["blocks"], ticket_id)
            for block in excerpts["blocks"]:
                source = (ow.ROOT / block["path"]).read_text(encoding="utf-8").splitlines()
                esperado = "\n".join(source[block["start"] - 1 : block["end"]])
                self.assertEqual(block["text"], esperado, f"{ticket_id}/{block['label']}")
                self.assertIn(block["text"], coder, f"{ticket_id}/{block['label']} (coder)")
                self.assertIn(block["text"], oracle, f"{ticket_id}/{block['label']} (oracle)")

    def test_cada_rango_declarado_se_resuelve_o_se_avisa(self) -> None:
        import re as _re

        for ticket_id in ("W2-AN-01", "W2-AN-03", "W2-CT-03", "W2-CV-01"):
            found = ow.find_ticket(ow.ROOT, ticket_id)
            assert found is not None
            ticket, _backlog = found
            excerpts = self.excerpts(ticket_id)
            # Un rango se resuelve, se deja fuera por el techo o se excluye por ser de 2027.
            resueltos = {block["label"] for block in excerpts["blocks"]}
            resueltos |= {item["label"] for item in excerpts["omitted"]}
            resueltos |= {item["label"] for item in excerpts["excluded"]}
            for label, ref in ow.source_line_refs(ticket):
                if _re.search(r":\d+-\d+$", ref.strip()):
                    self.assertIn(label, resueltos, f"{ticket_id}/{label}")
                else:
                    self.assertIn(
                        label,
                        {item["label"] for item in excerpts["optional"]},
                        f"{ticket_id}/{label} sin rango",
                    )

    def test_w2_an_03_deja_la_cita_sin_rango_como_lectura_opcional(self) -> None:
        excerpts = self.excerpts("W2-AN-03")
        self.assertEqual(len(excerpts["blocks"]), 3)
        self.assertEqual(
            [item["ref"] for item in excerpts["optional"]],
            ["sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md (art. 68.1)"],
        )

    def test_w2_an_01_incrusta_sus_cinco_rangos(self) -> None:
        excerpts = self.excerpts("W2-AN-01")
        self.assertEqual(
            [block["label"] for block in excerpts["blocks"]],
            ["escala_autonomica", "escala_ahorro_art_76", "escala_autonomica_art_74", "anualidades_art_75", "minimo_art_56_2"],
        )
        self.assertEqual(excerpts["omitted"], [])
        self.assertEqual(excerpts["excluded"], [])

    def test_w2_cv_01_no_pega_la_nota_de_2027_ni_su_escala(self) -> None:
        found = ow.find_ticket(ow.ROOT, "W2-CV-01")
        assert found is not None
        ticket, backlog = found
        excerpts = ow.extract_boe_excerpts(ow.ROOT, ticket)
        self.assertEqual([item["label"] for item in excerpts["excluded"]], ["nota_2027_excluida"])
        for prompt in (
            ow.build_coder_prompt(ow.ROOT, ticket, backlog),
            ow.build_oracle_prompt(ow.ROOT, ticket, backlog),
        ):
            self.assertIn(
                "EXCLUIDO (redacción 2027, NO copiar): sources/ccaa/2026/comunitat_valenciana/"
                "BOE-A-1998-8202.md:150-168",
                prompt,
            )
            # El 29,25 % es el tipo máximo de la nota de 2027; el vigente en 2026 es 29,35 %.
            self.assertNotIn("29,25", prompt)
            self.assertIn("29,35", prompt)

    def test_los_prompts_caben_en_el_presupuesto_medido(self) -> None:
        limites = {"W2-AN-03": 40000, "W2-CT-03": 40000, "W2-CV-01": 40000}
        for ticket_id, limite in limites.items():
            found = ow.find_ticket(ow.ROOT, ticket_id)
            assert found is not None
            ticket, backlog = found
            self.assertLessEqual(
                len(ow.build_coder_prompt(ow.ROOT, ticket, backlog)), limite, ticket_id
            )
            self.assertLessEqual(
                len(ow.build_oracle_prompt(ow.ROOT, ticket, backlog)), limite, ticket_id
            )


class VerificacionRapidaTest(TemporaryRepoTest):
    """La puerta del Coder: una sola sesión de `nix develop` y el texto legal por fichero."""

    def setUp(self) -> None:
        super().setUp()
        build_repo(self.root, backlog=backlog_payload())
        found = ow.find_ticket(self.root, "W2-GA-01")
        assert found is not None
        self.prompt = ow.build_coder_prompt(self.root, found[0], found[1])

    def test_la_puerta_de_cierre_invoca_nix_develop_una_sola_vez(self) -> None:
        cierre = self.prompt.split("Puerta de cierre")[1]
        self.assertEqual(cierre.count("nix develop --command"), 1)
        self.assertIn("clerk typecheck && clerk test --backend interpret", cierre)
        self.assertNotIn("clerk build", cierre)

    def test_la_iteracion_usa_solo_el_interprete(self) -> None:
        self.assertIn("clerk test --backend interpret", self.prompt)
        for backend in ("ocaml", "python", "c"):
            self.assertNotIn(f"clerk test --backend {backend}", self.prompt)
        # Los tres backends compilados son del cruce (`cross_check_wave2.py`), no del Coder.
        self.assertIn("cross_check_wave2.py", self.prompt)

    def test_el_texto_legal_se_comprueba_por_fichero_con_su_fallback(self) -> None:
        self.assertIn(f"python3 scripts/check_legal_text.py --file {TARGET_FILE}", self.prompt)
        self.assertIn("párrafo a párrafo", self.prompt)
        self.assertIn("corre `python3 scripts/check_legal_text.py` sin", self.prompt)

    def test_las_comprobaciones_del_repo_y_el_contrato_siguen_en_la_puerta(self) -> None:
        self.assertIn(
            "python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures",
            self.prompt,
        )
        self.assertIn("python3 scripts/check_contracts.py", self.prompt)
        self.assertIn("python3 scripts/orchestrate_wave2.py verify-scope W2-GA-01 --role coder", self.prompt)

    def test_el_oracle_sigue_cerrando_solo_con_typecheck(self) -> None:
        found = ow.find_ticket(self.root, "W2-GA-01")
        assert found is not None
        prompt = ow.build_oracle_prompt(self.root, found[0], found[1])
        self.assertEqual(prompt.count("nix develop --command"), 1)
        self.assertIn("Tu puerta es `clerk typecheck` en verde", prompt)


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
            ow.main(["--root", str(self.root), "verify-scope", "W2-GA-01", "--role", "integrador"])


class ContratoDelTicketTest(unittest.TestCase):
    def test_las_quince_ccaa_de_regimen_comun_y_los_cuatro_forales(self) -> None:
        self.assertEqual(len(ow.COMMON_REGIME_CCAA), 15)
        for slug in ("galicia", "madrid", "cataluna", "comunitat_valenciana", "castilla_la_mancha"):
            self.assertIn(slug, ow.COMMON_REGIME_CCAA)
        # Los forales no son de régimen común (ADR 001), pero sí territorios de la Oleada 2 (2C).
        for foral in ("navarra", "bizkaia", "gipuzkoa", "alava"):
            self.assertNotIn(foral, ow.COMMON_REGIME_CCAA)
            self.assertIn(foral, ow.FORAL_TERRITORIES)
            self.assertIn(foral, ow.WAVE2_TERRITORIES)
        self.assertEqual(len(ow.WAVE2_TERRITORIES), 19)
        self.assertEqual(ow.ROLES, ("planner", "coder", "oracle", "auditor"))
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

# --------------------------------------------------------------------------------------------
# Specs estatales (`docs/wave4_backlog/`, `docs/wave5_backlog/`, `docs/wave6_backlog/`)
# --------------------------------------------------------------------------------------------

STATE_NORM_PATH = "sources/lis_27_2014/2026/BOE-A-2014-12328.md"
STATE_SECOND_NORM_PATH = "sources/lirpf_35_2006/2026/BOE-A-2006-20764.md"
STATE_TARGET_FILE = "src/lis/2026/lis_value_corrections.catala_en.md"
STATE_CODER_TEST_FILE = "src/lis/tests/test_lis_value_corrections.catala_en.md"
STATE_ORACLE_TEST_FILE = "src/lis/tests/test_lis_value_corrections_oracle.catala_en.md"


def state_ticket_payload(**overrides: object) -> dict:
    """Ticket de una spec estatal: sin `ccaa`, con sus artículos de la norma estatal."""
    ticket = {
        "id": "W4-IS-01",
        "wave": "4",
        "module_name": "Lis_value_corrections",
        "articles": ["LIS 12", "LIS 13"],
        "target_file": STATE_TARGET_FILE,
        "test_file": STATE_CODER_TEST_FILE,
        "oracle_test_file": STATE_ORACLE_TEST_FILE,
        "scopes": ["LisStraightLineDepreciation"],
        "boundary_thresholds": ["$0", "$300.00"],
        "edge_classes": ["zero_divisor", "boundary_dates"],
        "edge_classes_strict": True,
        "catala_metadata_sha256": ow.digest(FROZEN_METADATA),
    }
    ticket.update(overrides)
    return ticket


def state_backlog_payload(**overrides: object) -> dict:
    """Fragmento estatal: `identifier` en vez de `ccaa` y las normas por id del MANIFEST."""
    backlog = {
        "wave": "4",
        "tax": "IS",
        "identifier": "sociedades",
        "source_norm": "LIS_27_2014",
        "norm_ids": ["LIS_27_2014", "LIRPF_35_2006"],
        "source": {"local_path": STATE_NORM_PATH, "boe_id": "BOE-A-2014-12328", "commit": "c" * 40},
        "planner_freeze": {
            "catala_metadata": FROZEN_METADATA,
            "catala_metadata_sha256": ow.digest(FROZEN_METADATA),
        },
        "tickets": [state_ticket_payload()],
    }
    backlog.update(overrides)
    return backlog


def build_state_repo(root: Path, *, fragments: dict[str, dict] | None = None) -> None:
    """Repo sintético con normas estatales en el MANIFEST y un fragmento de la Oleada 4."""
    for path, text in ((STATE_NORM_PATH, "# LIS\n"), (STATE_SECOND_NORM_PATH, "# LIRPF\n")):
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text, encoding="utf-8")
    norms = [
        {
            "id": "LIS_27_2014",
            "boe_id": "BOE-A-2014-12328",
            "commit": "c" * 40,
            "local_path": STATE_NORM_PATH,
        },
        {
            "id": "LIRPF_35_2006",
            "boe_id": "BOE-A-2006-20764",
            "commit": "d" * 40,
            "local_path": STATE_SECOND_NORM_PATH,
        },
    ]
    (root / "sources").mkdir(parents=True, exist_ok=True)
    (root / "sources" / "MANIFEST.json").write_text(json.dumps({"norms": norms}), encoding="utf-8")
    for name, payload in (fragments or {"sociedades.json": state_backlog_payload()}).items():
        directory = root / "docs" / "wave4_backlog"
        directory.mkdir(parents=True, exist_ok=True)
        (directory / name).write_text(json.dumps(payload), encoding="utf-8")


class FragmentoEstatalTest(TemporaryRepoTest):
    """La cola lee un fragmento estatal con el mismo código que los de la Oleada 2."""

    def setUp(self) -> None:
        super().setUp()
        build_state_repo(self.root)

    def test_el_fragmento_estatal_se_carga_con_su_identifier(self) -> None:
        backlogs = ow.load_wave2(self.root)
        self.assertEqual([backlog["ccaa"] for backlog in backlogs], ["sociedades"])
        self.assertEqual(backlogs[0]["path"], "docs/wave4_backlog/sociedades.json")
        self.assertEqual(str(backlogs[0]["wave"]), "4")
        self.assertEqual(backlogs[0]["tax"], "IS")

    def test_find_ticket_llega_a_los_tickets_estatales(self) -> None:
        found = ow.find_ticket(self.root, "W4-IS-01")
        assert found is not None
        self.assertEqual(found[0]["module_name"], "Lis_value_corrections")
        self.assertEqual(found[1]["ccaa"], "sociedades")
        self.assertIsNone(ow.find_ticket(self.root, "W2-GA-01"))

    def test_la_congelacion_se_exige_igual_que_en_la_oleada_2(self) -> None:
        found = ow.find_ticket(self.root, "W4-IS-01")
        assert found is not None
        self.assertEqual(ow.freeze_problems(*found), [])

    def test_un_fragmento_estatal_sin_congelar_no_lanza_el_coder(self) -> None:
        (self.root / "docs" / "wave4_backlog" / "sociedades.json").write_text(
            json.dumps(state_backlog_payload(planner_freeze={}, tickets=[state_ticket_payload(catala_metadata_sha256=None)])),
            encoding="utf-8",
        )
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-coder", "W4-IS-01"]), 1)
        self.assertEqual(ow.main(["--root", str(self.root), "prompt-oracle", "W4-IS-01"]), 1)

    def test_las_rutas_de_la_norma_salen_del_manifest_y_no_de_una_comunidad(self) -> None:
        found = ow.find_ticket(self.root, "W4-IS-01")
        assert found is not None
        ticket, backlog = found
        line, norm_id = ow.norm_references_for_ticket(self.root, ticket, backlog)
        self.assertEqual(norm_id, "LIS_27_2014")
        self.assertIn(STATE_NORM_PATH, line)
        self.assertIn(STATE_SECOND_NORM_PATH, line)
        self.assertIn("LIRPF_35_2006", line)

    def test_el_prompt_del_coder_habla_de_la_norma_y_no_de_una_comunidad(self) -> None:
        found = ow.find_ticket(self.root, "W4-IS-01")
        assert found is not None
        prompt = ow.build_coder_prompt(self.root, *found)
        self.assertIn("Proyecto Quod: Oleada 4 (impuesto `IS`), rol **Catala Coder**.", prompt)
        self.assertIn("Ticket `W4-IS-01` — norma `LIS_27_2014` — artículos: LIS 12, LIS 13.", prompt)
        self.assertIn(STATE_NORM_PATH, prompt)
        self.assertIn("Norma fijada (el único texto admisible)", prompt)
        self.assertNotIn("comunidad `", prompt)
        for path in (STATE_TARGET_FILE, STATE_CODER_TEST_FILE):
            self.assertIn(path, prompt)

    def test_el_prompt_del_oracle_es_el_mismo_y_sigue_ciego(self) -> None:
        found = ow.find_ticket(self.root, "W4-IS-01")
        assert found is not None
        ticket, backlog = found
        prompt = ow.build_oracle_prompt(self.root, ticket, backlog)
        self.assertIn("rol **Test & Oracle**", prompt)
        self.assertIn(STATE_NORM_PATH, prompt)
        self.assertIn(STATE_ORACLE_TEST_FILE, prompt)
        self.assertIn("Los tramos de la escala del impuesto", prompt)
        self.assertNotIn("escala autonómica", prompt)
        self.assertNotIn(STATE_CODER_TEST_FILE, prompt)
        self.assertNotIn(STATE_TARGET_FILE, prompt)

    def test_allowed_files_salen_del_ticket_y_no_de_src_ccaa(self) -> None:
        found = ow.find_ticket(self.root, "W4-IS-01")
        assert found is not None
        ticket, backlog = found
        self.assertEqual(
            ow.allowed_files(ticket, backlog, "coder"),
            [
                STATE_TARGET_FILE,
                STATE_CODER_TEST_FILE,
                "docs/ticket_reports/W4-IS-01__coder.json",
                "docs/glossary_proposals/W4-IS-01.md",
            ],
        )
        self.assertEqual(
            ow.allowed_files(ticket, backlog, "oracle"),
            [STATE_ORACLE_TEST_FILE, "docs/ticket_reports/W4-IS-01__oracle.json"],
        )
        self.assertEqual(
            ow.allowed_files(ticket, backlog, "auditor"),
            ["docs/ticket_reports/W4-IS-01__auditor.json"],
        )

    def test_verify_scope_del_planner_admite_el_nombre_del_fragmento(self) -> None:
        fragment = self.root / "docs" / "wave4_backlog" / "sociedades.json"
        git(self.root, "init", "--quiet")
        git(self.root, "add", "-A")
        git(self.root, "commit", "--quiet", "-m", "base")
        fragment.write_text(json.dumps(state_backlog_payload(tax="IS")), encoding="utf-8")
        self.assertEqual(
            ow.main(
                ["--root", str(self.root), "verify-scope", "sociedades", "--role", "planner", "--base", "HEAD"]
            ),
            0,
        )
        (self.root / STATE_TARGET_FILE).parent.mkdir(parents=True, exist_ok=True)
        (self.root / STATE_TARGET_FILE).write_text("> Module Lis_value_corrections\n", encoding="utf-8")
        self.assertEqual(
            ow.main(
                ["--root", str(self.root), "verify-scope", "sociedades", "--role", "planner", "--base", "HEAD"]
            ),
            1,
        )

    def test_el_auditor_de_un_ticket_estatal_usa_la_norma_para_el_devengo(self) -> None:
        (self.root / STATE_TARGET_FILE).parent.mkdir(parents=True, exist_ok=True)
        (self.root / STATE_TARGET_FILE).write_text("> Module Lis_value_corrections\n", encoding="utf-8")
        git(self.root, "init", "--quiet", "-b", "main")
        git(self.root, "add", "-A")
        git(self.root, "commit", "--quiet", "-m", "base")
        git(self.root, "checkout", "--quiet", "-b", "wave4/W4-IS-01/coder")
        (self.root / STATE_TARGET_FILE).write_text(
            "> Module Lis_value_corrections\n\nLINEA_NUEVA\n", encoding="utf-8"
        )
        found = ow.find_ticket(self.root, "W4-IS-01")
        assert found is not None
        prompt = ow.build_auditor_prompt(self.root, *found, base="main")
        self.assertIn("Proyecto Quod: Oleada 4, rol **Blind Auditor**", prompt)
        self.assertIn("Ticket `W4-IS-01` — norma `LIS_27_2014`", prompt)
        self.assertIn("+LINEA_NUEVA", prompt)
        self.assertIn("no los arts. 12 y 13 LIRPF", prompt)
        self.assertIn(STATE_NORM_PATH, prompt)
        self.assertNotIn("territorio `", prompt)

    def test_el_prompt_de_la_oleada_2_sigue_hablando_de_su_comunidad(self) -> None:
        """Con los dos tipos de fragmento en el mismo repo, el texto de la Oleada 2 no cambia."""
        build_repo(self.root, backlog=backlog_payload())
        found = ow.find_ticket(self.root, "W2-GA-01")
        assert found is not None
        ticket, backlog = found
        self.assertIn(
            "Ticket `W2-GA-01` — comunidad `galicia`",
            ow.build_coder_prompt(self.root, ticket, backlog),
        )
        self.assertIn("escala autonómica", ow.build_oracle_prompt(self.root, ticket, backlog))
        # Y las etiquetas del Auditor son las de siempre: oleada 2, territorio y norma autonómica.
        scope = ow.prompt_scope(self.root, ticket, backlog)
        self.assertEqual(scope["wave"], "Oleada 2")
        self.assertEqual(scope["auditor_subject"], "territorio `galicia`")
        self.assertEqual(scope["norm_label"], "Norma fijada de la comunidad")


class FragmentosEstatalesDelRepoRealTest(unittest.TestCase):
    """Los fragmentos estatales del repo se leen y sus prompts citan la norma fijada real."""

    CASOS = {
        "W4-IS-01": "sources/lis_27_2014/2026/BOE-A-2014-12328.md",
        "W5-ISD-01": "sources/isd_29_1987/2026/BOE-A-1987-28141.md",
    }

    def test_los_fragmentos_estatales_estan_congelados(self) -> None:
        for ticket_id in self.CASOS:
            found = ow.find_ticket(ow.ROOT, ticket_id)
            assert found is not None, ticket_id
            self.assertEqual(ow.freeze_problems(*found), [], ticket_id)

    def test_backlog_paths_cubre_todas_las_oleadas(self) -> None:
        paths = [path.relative_to(ow.ROOT).as_posix() for path in ow.backlog_paths(ow.ROOT)]
        self.assertIn("docs/wave2_backlog/galicia.json", paths)
        self.assertIn("docs/wave4_backlog/sociedades.json", paths)
        self.assertIn("docs/wave5_backlog/isd_donaciones.json", paths)
        self.assertNotIn("docs/wave2_backlog/schema.json", paths)

    def test_los_prompts_citan_la_norma_fijada_de_cada_fragmento(self) -> None:
        for ticket_id, norm_path in self.CASOS.items():
            found = ow.find_ticket(ow.ROOT, ticket_id)
            assert found is not None, ticket_id
            ticket, backlog = found
            for prompt in (
                ow.build_coder_prompt(ow.ROOT, ticket, backlog),
                ow.build_oracle_prompt(ow.ROOT, ticket, backlog),
            ):
                self.assertIn(norm_path, prompt, ticket_id)
                self.assertIn(f"Ticket `{ticket_id}` — norma `", prompt, ticket_id)
                self.assertNotIn("comunidad `", prompt, ticket_id)

    def test_el_cli_saca_los_prompts_de_los_dos_tickets_estatales(self) -> None:
        for ticket_id in self.CASOS:
            for role in ("coder", "oracle"):
                self.assertEqual(ow.main(["--root", str(ow.ROOT), f"prompt-{role}", ticket_id]), 0)

    def test_el_cli_sigue_sacando_el_prompt_de_un_ticket_de_la_oleada_2(self) -> None:
        self.assertEqual(ow.main(["--root", str(ow.ROOT), "prompt-coder", "W2-GA-01"]), 0)
        self.assertEqual(ow.main(["--root", str(ow.ROOT), "prompt-oracle", "W2-GA-01"]), 0)


class PuertaDeLanzamientoTest(TemporaryRepoTest):
    """`launch: false` y contrato bloqueado no emiten prompt de Coder ni de Oracle.

    Es la guarda de la ruta de prompt (ADR 038 §17.10): sin ella, `prompt-coder` y `prompt-oracle`
    entregaban el encargo de un contrato que la revisión no ha autorizado. No se lanza nada: se
    comprueba qué devuelve el constructor y qué código de salida da el comando.
    """

    def backlog(self, **overrides: object) -> dict:
        return backlog_payload(tickets=[ticket_payload(**overrides)])

    def repo(self, **overrides: object) -> None:
        build_repo(self.root, backlog=self.backlog(**overrides))

    def test_ticket_congelado_y_lanzable_no_tiene_problemas(self) -> None:
        build_repo(self.root, backlog=backlog_payload())
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        self.assertEqual(ow.launch_gate_problems(ticket, backlog), [])
        self.assertIn("rol **Catala Coder**", ow.build_coder_prompt(self.root, ticket, backlog))
        self.assertIn("rol **Test & Oracle**", ow.build_oracle_prompt(self.root, ticket, backlog))

    def test_launch_false_bloquea_los_dos_prompts(self) -> None:
        self.repo(launch=False, launch_gate="No se lanza hasta la revisión personal")
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        problems = ow.launch_gate_problems(ticket, backlog)
        self.assertEqual(len(problems), 1)
        self.assertIn("'launch' es false", problems[0])
        self.assertIn("revisión personal", problems[0])
        with self.assertRaises(ValueError) as coder:
            ow.build_coder_prompt(self.root, ticket, backlog)
        self.assertIn("no se emite prompt de Coder", str(coder.exception))
        with self.assertRaises(ValueError) as oracle:
            ow.build_oracle_prompt(self.root, ticket, backlog)
        self.assertIn("no se emite prompt de Oracle", str(oracle.exception))

    def test_contrato_bloqueado_bloquea_los_prompts(self) -> None:
        self.repo(
            contract_state="bloqueado",
            scope_states=[{"scope": "GaliciaScale", "state": "bloqueado", "blocked_by": ["D-1"]}],
        )
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        problems = " ".join(ow.launch_gate_problems(ticket, backlog))
        self.assertIn("'contract_state' es 'bloqueado'", problems)
        self.assertIn("GaliciaScale", problems)
        with self.assertRaises(ValueError):
            ow.build_coder_prompt(self.root, ticket, backlog)

    def test_un_scope_bloqueado_basta_aunque_el_ticket_publique_otros(self) -> None:
        ticket = ticket_payload(scopes=["GaliciaScale", "OtraEscala"])
        ticket["scope_states"] = [
            {"scope": "GaliciaScale", "state": "determinista"},
            {"scope": "OtraEscala", "state": "bloqueado", "blocked_by": ["D-2"]},
        ]
        backlog = ow.wrap_backlog(
            backlog_payload(tickets=[ticket]), "docs/wave2_backlog/galicia.json"
        )
        problems = ow.launch_gate_problems(ticket, backlog)
        self.assertEqual(len(problems), 1)
        self.assertIn("OtraEscala", problems[0])

    def test_el_auditor_no_se_bloquea_por_la_puerta_de_lanzamiento(self) -> None:
        build_repo(self.root, backlog=self.backlog(launch=False, launch_gate="revisión"))
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        self.assertEqual(ow.require_launchable(ticket, backlog, role="auditor"), [])
        self.assertTrue(ow.require_launchable(ticket, backlog, role="coder"))
        self.assertTrue(ow.require_launchable(ticket, backlog, role="oracle"))

    def test_el_comando_prompt_coder_devuelve_1_sin_imprimir_el_prompt(self) -> None:
        build_repo(self.root, backlog=self.backlog(launch=False, launch_gate="revisión"))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ow.main(["--root", str(self.root), "prompt-coder", "W2-GA-01"])
        self.assertEqual(code, 1)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("no se lanza", err.getvalue())
        self.assertIn("'launch' es false", err.getvalue())

    def test_el_comando_prompt_oracle_devuelve_1(self) -> None:
        build_repo(self.root, backlog=self.backlog(launch=False, launch_gate="revisión"))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ow.main(["--root", str(self.root), "prompt-oracle", "W2-GA-01"])
        self.assertEqual(code, 1)
        self.assertEqual(out.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
