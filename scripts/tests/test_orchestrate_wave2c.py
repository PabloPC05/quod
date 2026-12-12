"""Tests de la Oleada 2C en `scripts/orchestrate_wave2.py`: forales, red de seguridad y auditor.

Igual que `test_orchestrate_wave2.py`, todo se prueba con repos sintéticos en directorios
temporales; los helpers se reutilizan de allí (se importa el módulo, no sus clases, para que el
cargador de `unittest` no ejecute dos veces sus tests).
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import orchestrate_wave2 as ow  # noqa: E402
import test_orchestrate_wave2 as base  # noqa: E402

NAVARRA_NORM = "BON-n-2008-90013.md"


def quiet(argv: list[str]) -> tuple[int, str, str]:
    """`main` con la salida capturada: (código, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = ow.main(argv)
    return code, out.getvalue(), err.getvalue()


class TemporaryRepoTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)


class SafetyNetForStateTicketsTest(TemporaryRepoTest):
    """Un ticket estatal recibe la red de seguridad y la ceguera de siempre, sin texto de forales."""

    def setUp(self) -> None:
        super().setUp()
        base.build_state_repo(self.root)

    def ticket(self) -> tuple[dict, dict]:
        found = ow.find_ticket(self.root, "W4-IS-01")
        assert found is not None
        return found

    def test_el_coder_y_el_oracle_reciben_solo_sus_reglas(self) -> None:
        ticket, backlog = self.ticket()
        coder = ow.build_coder_prompt(self.root, ticket, backlog)
        oracle = ow.build_oracle_prompt(self.root, ticket, backlog)
        for prompt in (coder, oracle):
            self.assertIn("Red de seguridad de la Oleada 2B", prompt)
            self.assertIn("solo las reglas que tocan a tu rol", prompt)
        self.assertNotIn(base.STATE_TARGET_FILE, oracle)
        self.assertNotIn(base.STATE_CODER_TEST_FILE, oracle)
        self.assertIn("No leas ni abras el módulo del Coder", oracle)

    def test_el_auditor_de_un_ticket_estatal_lleva_las_diez_reglas(self) -> None:
        target = self.root / base.STATE_TARGET_FILE
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("> Module Lis_value_corrections\n", encoding="utf-8")
        base.git(self.root, "init", "--quiet", "-b", "main")
        base.git(self.root, "add", "-A")
        base.git(self.root, "commit", "--quiet", "-m", "base")
        ticket, backlog = self.ticket()
        prompt = ow.build_auditor_prompt(self.root, ticket, backlog, base="main")
        self.assertIn("Red de seguridad de la Oleada 2B", prompt)
        self.assertIn("las diez reglas", prompt)
        for rule in ow.SAFETY_NET_RULES:
            self.assertIn(rule["title"], prompt)

    def test_el_prompt_estatal_no_hereda_el_texto_de_los_forales(self) -> None:
        ticket, backlog = self.ticket()
        for prompt in (
            ow.build_coder_prompt(self.root, ticket, backlog),
            ow.build_oracle_prompt(self.root, ticket, backlog),
        ):
            for ajeno in ("norma foral", "ley foral", "ForalTerritory", "ADR_2C_"):
                self.assertNotIn(ajeno, prompt)

    def tearDown(self) -> None:
        self._tmp.cleanup()


# --------------------------------------------------------------------------------------------
# Territorios forales
# --------------------------------------------------------------------------------------------


class TerritoriosForalesTest(unittest.TestCase):
    def test_identificadores_segun_el_adr_001(self) -> None:
        self.assertEqual(ow.FORAL_TERRITORIES["navarra"]["enumeration"], "ForalTerritory")
        self.assertEqual(ow.FORAL_TERRITORIES["navarra"]["constructor"], "Navarre")
        for slug, constructor in (("bizkaia", "Bizkaia"), ("gipuzkoa", "Gipuzkoa"), ("alava", "Alava")):
            territory = ow.FORAL_TERRITORIES[slug]
            self.assertEqual(territory["enumeration"], "BasqueHistoricalTerritory")
            self.assertEqual(territory["constructor"], constructor)
            self.assertEqual(territory["foral_territory"], f"Basque content {constructor}")
        # Los constructores existen en `Fiscal_types` y en el glosario.
        fiscal_types = (ow.ROOT / "src/core/fiscal_types.catala_en.md").read_text(encoding="utf-8")
        glossary = (ow.ROOT / "docs/GLOSSARY.md").read_text(encoding="utf-8")
        for territory in ow.FORAL_TERRITORIES.values():
            self.assertIn(territory["constructor"], fiscal_types)
            self.assertIn(f"`{territory['constructor']}`", glossary)

    def test_siglas_forales_de_la_guia_2c(self) -> None:
        self.assertEqual(
            {slug: ow.ticket_prefix(slug) for slug in ow.FORAL_TERRITORIES},
            {"navarra": "NA", "bizkaia": "BI", "gipuzkoa": "SS", "alava": "VI"},
        )

    def test_las_siglas_son_unicas_y_validas_para_el_esquema(self) -> None:
        prefixes = list(ow.TICKET_PREFIXES.values())
        self.assertEqual(len(prefixes), len(set(prefixes)))
        self.assertEqual(set(ow.TICKET_PREFIXES), set(ow.WAVE2_TERRITORIES))
        schema = json.loads((ow.ROOT / "docs/wave2_backlog/schema.json").read_text(encoding="utf-8"))
        pattern = schema["properties"]["tickets"]["items"]["properties"]["id"]["pattern"]
        for prefix in prefixes:
            self.assertRegex(f"W2-{prefix}-01", pattern)

    def test_las_siglas_comunes_son_las_de_los_fragmentos_reales(self) -> None:
        for path in sorted((ow.ROOT / "docs/wave2_backlog").glob("*.json")):
            if path.name == "schema.json":
                continue
            fragment = json.loads(path.read_text(encoding="utf-8"))
            prefix = ow.ticket_prefix(fragment["ccaa"])
            for ticket in fragment["tickets"]:
                self.assertTrue(ticket["id"].startswith(f"W2-{prefix}-"), ticket["id"])

    def test_cada_foral_tiene_su_adr_de_territorio(self) -> None:
        self.assertEqual(ow.FORAL_TERRITORIES["navarra"]["adr"], "docs/ADR/ADR_2C_navarra_bizkaia.md")
        self.assertEqual(ow.FORAL_TERRITORIES["bizkaia"]["adr"], "docs/ADR/ADR_2C_navarra_bizkaia.md")
        self.assertEqual(ow.FORAL_TERRITORIES["gipuzkoa"]["adr"], "docs/ADR/ADR_2C_gipuzkoa_alava.md")
        self.assertEqual(ow.FORAL_TERRITORIES["alava"]["adr"], "docs/ADR/ADR_2C_gipuzkoa_alava.md")
        self.assertTrue(ow.is_foral("navarra"))
        self.assertFalse(ow.is_foral("galicia"))


class AdrDeTerritorioTest(TemporaryRepoTest):
    def test_los_adr_2c_se_listan_y_se_filtran_por_territorio(self) -> None:
        base.build_repo(self.root, backlog=base.backlog_payload())
        adr = self.root / "docs" / "ADR"
        adr.mkdir(parents=True, exist_ok=True)
        (adr / "003-convenciones.md").write_text("# ADR\n", encoding="utf-8")
        (adr / "ADR_2C_navarra_bizkaia.md").write_text(
            "# ADR 2C\n\n### Navarra\n\n#### 1. Art. 59: la escala foral se lee entera\n\nCuerpo navarro.\n",
            encoding="utf-8",
        )
        self.assertEqual(
            ow.adr_paths(self.root),
            ["docs/ADR/003-convenciones.md", "docs/ADR/ADR_2C_navarra_bizkaia.md"],
        )
        ticket = base.ticket_payload(id="W2-NA-01", ccaa="navarra", articles=["Navarra 59"])
        relevant = ow.relevant_adr_excerpts(self.root, ticket, {"ccaa": "navarra"})
        self.assertEqual([section["adr"] for section in relevant["sections"]], ["docs/ADR/ADR_2C_navarra_bizkaia.md"])


# --------------------------------------------------------------------------------------------
# Planner foral
# --------------------------------------------------------------------------------------------


class PlannerForalTest(TemporaryRepoTest):
    def build(self, slug: str = "navarra", file_name: str = NAVARRA_NORM) -> None:
        base.build_repo(self.root, backlog=base.backlog_payload(), extra_norms={slug: file_name})

    def test_navarra_usa_la_variante_foral_con_ley_propia(self) -> None:
        self.build()
        prompt = ow.build_planner_prompt(self.root, "navarra")
        self.assertEqual(prompt, ow.build_foral_planner_prompt(self.root, "navarra"))
        self.assertIn("Oleada 2C", prompt)
        self.assertIn("ley propia del IRPF", prompt)
        self.assertIn("`ForalTerritory` `Navarre`", prompt)
        self.assertIn("W2-NA-NN", prompt)
        self.assertIn(f"sources/ccaa/2026/navarra/{NAVARRA_NORM}", prompt)
        self.assertIn("CCAA_NAVARRA", prompt)
        self.assertIn("BON-n-2008-90013", prompt)
        self.assertIn("Decreto Foral Legislativo 4/2008", prompt)
        self.assertIn("docs/wave2_backlog/navarra.json", prompt)
        self.assertIn("src/ccaa/2026/navarra/", prompt)
        self.assertIn("src/ccaa/tests/test_<modulo>_oracle.catala_en.md", prompt)
        self.assertIn("verify-scope navarra --role planner", prompt)

    def test_la_ley_completa_en_tickets_de_uno_a_tres_articulos(self) -> None:
        self.build()
        prompt = " ".join(ow.build_planner_prompt(self.root, "navarra").split())
        self.assertIn("La ley completa, no un tramo", prompt)
        self.assertIn("tickets de 1 a 3 artículos homogéneos", prompt)
        self.assertIn("article_coverage", prompt)
        self.assertIn("`incompatibilities` y `global_caps`: **obligatorias, aunque sean `[]`**", prompt)
        self.assertIn("edge_classes_strict: true", prompt)

    def test_no_hereda_de_la_lirpf_ni_de_la_oleada_1(self) -> None:
        self.build()
        prompt = " ".join(ow.build_planner_prompt(self.root, "navarra").split())
        self.assertIn("Sin herencia de la Oleada 1", prompt)
        self.assertIn("`src/lirpf/2026/`", prompt)
        self.assertIn("ningún módulo hace `> Using` de ellos", prompt)
        self.assertIn("**nunca** `CommonRegimeAutonomousCommunity`", prompt)
        # Nada del Planner común: ni el enlace con las bases de la Oleada 1 ni las trampas autonómicas.
        self.assertNotIn("Tax_bases_integration", prompt)
        self.assertNotIn("Lecciones de la Oleada 2A", prompt)
        for trap in ow.PLANNER_TRAPS.values():
            for text in trap:
                self.assertNotIn(text[:60], prompt)

    def test_las_dudas_van_al_adr_de_su_territorio(self) -> None:
        self.build()
        navarra = ow.build_planner_prompt(self.root, "navarra")
        self.assertIn("docs/ADR/ADR_2C_navarra_bizkaia.md", navarra)
        self.assertNotIn("ADR_2C_gipuzkoa_alava", navarra)
        self.assertIn("needs_adr: true", navarra)
        self.build("alava", "NF-33-2013.md")
        alava = ow.build_planner_prompt(self.root, "alava")
        self.assertIn("docs/ADR/ADR_2C_gipuzkoa_alava.md", alava)
        self.assertIn("W2-VI-NN", alava)
        self.assertIn("`BasqueHistoricalTerritory` `Alava`", alava)
        self.assertIn("`Basque content Alava`", alava)
        self.assertNotIn("ADR_2C_navarra_bizkaia", alava)

    def test_los_cuatro_forales_generan_prompt(self) -> None:
        for slug in ow.FORAL_TERRITORIES:
            with self.subTest(slug=slug):
                self.build(slug, f"{slug}.md")
                prompt = ow.build_planner_prompt(self.root, slug)
                self.assertIn(f"W2-{ow.ticket_prefix(slug)}-NN", prompt)
                self.assertIn(ow.FORAL_TERRITORIES[slug]["adr"], prompt)

    def test_prompt_planner_navarra_por_la_cli(self) -> None:
        base.build_repo(self.root, backlog=base.backlog_payload())
        code, _out, err = quiet(["--root", str(self.root), "prompt-planner", "navarra"])
        self.assertEqual(code, 1)
        self.assertIn("ley foral", err)
        self.build()
        code, out, _err = quiet(["--root", str(self.root), "prompt-planner", "navarra"])
        self.assertEqual(code, 0)
        self.assertIn("rol **Legal Planner**", out)

    def test_verify_scope_del_planner_foral(self) -> None:
        payload = base.backlog_payload(
            ccaa="navarra",
            source_norm="CCAA_NAVARRA",
            tickets=[base.ticket_payload(id="W2-NA-01", ccaa="navarra")],
        )
        base.build_repo(self.root, fragments={"navarra.json": payload}, extra_norms={"navarra": NAVARRA_NORM})
        base.git(self.root, "init", "--quiet")
        base.git(self.root, "add", "-A")
        base.git(self.root, "commit", "--quiet", "-m", "base")
        fragment = self.root / "docs/wave2_backlog/navarra.json"
        fragment.write_text(json.dumps(payload, indent=1), encoding="utf-8")
        argv = ["--root", str(self.root), "verify-scope", "navarra", "--role", "planner", "--base", "HEAD"]
        self.assertEqual(quiet(argv)[0], 0)
        (self.root / "docs/ADR").mkdir(parents=True, exist_ok=True)
        (self.root / "docs/ADR/ADR_2C_navarra_bizkaia.md").write_text("# no es del Planner\n", encoding="utf-8")
        self.assertEqual(quiet(argv)[0], 1)


# --------------------------------------------------------------------------------------------
# Red de seguridad
# --------------------------------------------------------------------------------------------


class RedDeSeguridadTest(TemporaryRepoTest):
    ALL = {rule["title"] for rule in ow.SAFETY_NET_RULES}
    CODER_ORACLE = {"Redondeo único", "Tests que corren", "Fronteras con sus tres literales"}

    def test_son_las_diez_reglas_del_handoff(self) -> None:
        self.assertEqual([rule["id"] for rule in ow.SAFETY_NET_RULES], list(range(1, 11)))
        for rule in ow.SAFETY_NET_RULES:
            self.assertIn("planner", rule["roles"])
            self.assertIn("auditor", rule["roles"])
            self.assertTrue(rule["adr"])
        coder = {rule["title"] for rule in ow.safety_net_rules("coder")}
        oracle = {rule["title"] for rule in ow.safety_net_rules("oracle")}
        self.assertEqual(coder, self.CODER_ORACLE)
        self.assertEqual(oracle, self.CODER_ORACLE)

    def test_las_adr_citadas_existen(self) -> None:
        cited = " ".join(rule["adr"] for rule in ow.SAFETY_NET_RULES)
        for number in re.findall(r"ADR (\d{3})", cited):
            self.assertTrue(list((ow.ROOT / "docs/ADR").glob(f"{number}-*.md")), number)
        for needle in ("ADR 003 §3.d", "ADR 007 §6", "ADR 006 §18", "ADR 005 §21", "ADR 007 §18",
                       "ADR 005 §19", "ADR 007 §17"):
            self.assertIn(needle, cited)

    def test_el_documento_esta_generado_desde_la_constante(self) -> None:
        doc = (ow.ROOT / ow.SAFETY_NET_DOC).read_text(encoding="utf-8")
        self.assertEqual(doc, ow.render_safety_net_doc())
        code, out, _err = quiet(["safety-net"])
        self.assertEqual((code, out), (0, doc))

    def test_planner_comun_y_foral_reciben_las_diez(self) -> None:
        base.build_repo(self.root, backlog=base.backlog_payload(), extra_norms={"navarra": NAVARRA_NORM})
        for prompt in (ow.build_planner_prompt(self.root, "galicia"), ow.build_planner_prompt(self.root, "navarra")):
            self.assertIn("Red de seguridad de la Oleada 2B", prompt)
            for title in self.ALL:
                self.assertIn(title, prompt)
            self.assertIn("ADR 003 §3.d", prompt)
            self.assertIn("ADR 005 §19 y §20", prompt)

    def test_coder_y_oracle_solo_sus_reglas(self) -> None:
        base.build_repo(self.root, backlog=base.backlog_payload())
        ticket, backlog = ow.find_ticket(self.root, "W2-GA-01")
        coder = ow.build_coder_prompt(self.root, ticket, backlog)
        oracle = ow.build_oracle_prompt(self.root, ticket, backlog)
        for prompt in (coder, oracle):
            self.assertIn("solo las reglas que tocan a tu rol", prompt)
            for title in self.CODER_ORACLE:
                self.assertIn(title, prompt)
            for title in self.ALL - self.CODER_ORACLE:
                self.assertNotIn(title, prompt)
        # La red no abre el Coder al Oracle.
        self.assertNotIn(base.CODER_TEST_FILE, oracle)
        self.assertNotIn(base.TARGET_FILE, oracle)


# --------------------------------------------------------------------------------------------
# Blind Auditor
# --------------------------------------------------------------------------------------------


class AuditorRepo(TemporaryRepoTest):
    """Repo git sintético con el esqueleto del ticket ya en `main` (sin tests propios)."""

    SOURCE = "sources/ccaa/2026/galicia/ley.md"

    def git_repo(self, **ticket_overrides: object) -> None:
        ticket = base.ticket_payload(source_lines={"escala": f"{self.SOURCE}:2-3"}, **ticket_overrides)
        base.build_repo(
            self.root,
            backlog=base.backlog_payload(tickets=[ticket]),
            source_files={self.SOURCE: "cabecera\nArtículo 4. Escala autonómica.\nTexto literal del tramo.\n"},
        )
        target = self.root / base.TARGET_FILE
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("> Module GaliciaScale\n\nEsqueleto.\n", encoding="utf-8")
        base.git(self.root, "init", "--quiet", "-b", "main")
        base.git(self.root, "add", "-A")
        base.git(self.root, "commit", "--quiet", "-m", "base")

    def ticket(self) -> tuple[dict, dict]:
        found = ow.find_ticket(self.root, "W2-GA-01")
        assert found is not None
        return found


class AuditorTest(AuditorRepo):
    def test_firma_y_contenido_del_prompt(self) -> None:
        self.git_repo()
        base.git(self.root, "checkout", "--quiet", "-b", "wave2/W2-GA-01/coder")
        (self.root / base.TARGET_FILE).write_text(
            "> Module GaliciaScale\n\nLINEA_NUEVA_DEL_CODER\n", encoding="utf-8"
        )
        ticket, backlog = self.ticket()
        prompt = ow.build_auditor_prompt(self.root, ticket, backlog, base="main")
        self.assertIn("rol **Blind Auditor**", prompt)
        self.assertIn("+LINEA_NUEVA_DEL_CODER", prompt)
        self.assertIn("-Esqueleto.", prompt)
        self.assertIn("Texto literal del tramo.", prompt)
        self.assertIn(base.FROZEN_METADATA.strip().splitlines()[0], prompt)
        self.assertIn(ow.digest(base.FROZEN_METADATA), prompt)
        self.assertIn("docs/ticket_reports/W2-GA-01__auditor.json", prompt)
        self.assertIn("docs/ticket_reports/schema.json", prompt)
        for focus in ("Literalidad", "Hacks anti-conflicto", "Redondeos", "Devengo"):
            self.assertIn(focus, prompt)
        self.assertIn("Sin historial del Coder", prompt)
        self.assertIn("collect_reports.py --strict", prompt)
        self.assertIn("verify-scope W2-GA-01 --role auditor --base", prompt)
        for rule in ow.SAFETY_NET_RULES:
            self.assertIn(rule["title"], prompt)

    def test_entra_un_fichero_nuevo_sin_rastrear(self) -> None:
        self.git_repo()
        oracle = self.root / base.ORACLE_TEST_FILE
        oracle.parent.mkdir(parents=True, exist_ok=True)
        oracle.write_text("> Using GaliciaScale\nCASO_DEL_ORACLE\n", encoding="utf-8")
        diff = ow.ticket_diff(self.root, self.ticket()[0], "main")
        self.assertEqual(diff["mode"], "diff")
        self.assertIn("+CASO_DEL_ORACLE", diff["text"])

    def test_sin_historial_del_coder(self) -> None:
        self.git_repo()
        reports = self.root / "docs" / "ticket_reports"
        reports.mkdir(parents=True, exist_ok=True)
        (reports / "W2-GA-01__coder.json").write_text('{"decisions": "RAZONAMIENTO_DEL_CODER"}', encoding="utf-8")
        base.git(self.root, "add", "-A")
        base.git(self.root, "commit", "--quiet", "-m", "MENSAJE_DE_COMMIT_DEL_CODER")
        (self.root / base.TARGET_FILE).write_text("> Module GaliciaScale\nCAMBIO\n", encoding="utf-8")
        prompt = ow.build_auditor_prompt(self.root, *self.ticket(), base="main")
        self.assertNotIn("RAZONAMIENTO_DEL_CODER", prompt)
        self.assertNotIn("MENSAJE_DE_COMMIT_DEL_CODER", prompt)

    def test_auditoria_a_posteriori_de_un_ticket_ya_en_la_base(self) -> None:
        self.git_repo()
        diff = ow.ticket_diff(self.root, self.ticket()[0], "main")
        self.assertEqual(diff["mode"], "full")
        self.assertIn("Esqueleto.", diff["text"])
        prompt = ow.build_auditor_prompt(self.root, *self.ticket())
        self.assertIn("auditoría a posteriori", prompt)

    def test_el_diff_largo_se_corta_y_lo_avisa(self) -> None:
        self.git_repo()
        lines = "\n".join(f"linea {n}" for n in range(ow.AUDITOR_DIFF_LINE_CEILING + 50))
        (self.root / base.TARGET_FILE).write_text(lines + "\n", encoding="utf-8")
        diff = ow.ticket_diff(self.root, self.ticket()[0], "main")
        self.assertTrue(diff["truncated"])
        self.assertEqual(diff["lines"], ow.AUDITOR_DIFF_LINE_CEILING)
        self.assertIn("Cortado en", ow.render_ticket_diff(diff))

    def test_base_que_no_existe(self) -> None:
        self.git_repo()
        with self.assertRaises(ValueError):
            ow.ticket_diff(self.root, self.ticket()[0], "no-existe")
        code, _out, err = quiet(["--root", str(self.root), "prompt-auditor", "W2-GA-01", "--base", "no-existe"])
        self.assertEqual(code, 1)
        self.assertIn("no es un commit", err)

    def test_cli_prompt_auditor(self) -> None:
        self.git_repo()
        code, out, _err = quiet(["--root", str(self.root), "prompt-auditor", "W2-GA-01"])
        self.assertEqual(code, 0)
        self.assertIn("rol **Blind Auditor**", out)
        self.assertEqual(quiet(["--root", str(self.root), "prompt-auditor", "W2-XX-00"])[0], 1)

    def test_cli_sin_nada_que_auditar(self) -> None:
        self.git_repo()
        (self.root / base.TARGET_FILE).unlink()
        base.git(self.root, "commit", "--quiet", "-am", "sin modulo")
        code, _out, err = quiet(["--root", str(self.root), "prompt-auditor", "W2-GA-01"])
        self.assertEqual(code, 1)
        self.assertIn("nada que auditar", err)

    def test_exige_la_spec_congelada(self) -> None:
        self.git_repo(catala_metadata_sha256="0" * 64)
        self.assertEqual(quiet(["--root", str(self.root), "prompt-auditor", "W2-GA-01"])[0], 1)

    def test_el_foral_manda_las_dudas_a_su_adr(self) -> None:
        self.git_repo(ccaa="navarra")
        prompt = ow.build_auditor_prompt(self.root, *self.ticket())
        self.assertIn("docs/ADR/ADR_2C_navarra_bizkaia.md", prompt)
        self.assertIn("norma foral", prompt)


class VerifyScopeAuditorTest(AuditorRepo):
    def test_el_auditor_solo_admite_su_cierre(self) -> None:
        ticket, backlog = base.ticket_payload(), base.backlog_payload()
        self.assertEqual(
            ow.allowed_files(ticket, backlog, "auditor"), ["docs/ticket_reports/W2-GA-01__auditor.json"]
        )

    def test_verify_scope_auditor(self) -> None:
        self.git_repo()
        argv = ["--root", str(self.root), "verify-scope", "W2-GA-01", "--role", "auditor", "--base", "HEAD"]
        reports = self.root / "docs" / "ticket_reports"
        reports.mkdir(parents=True, exist_ok=True)
        (reports / "W2-GA-01__auditor.json").write_text("{}", encoding="utf-8")
        self.assertEqual(quiet(argv)[0], 0)
        (self.root / base.TARGET_FILE).write_text("> Module GaliciaScale\n# arreglo\n", encoding="utf-8")
        self.assertEqual(quiet(argv)[0], 1)

    def test_el_auditor_no_escribe_el_cierre_del_coder(self) -> None:
        self.git_repo()
        reports = self.root / "docs" / "ticket_reports"
        reports.mkdir(parents=True, exist_ok=True)
        (reports / "W2-GA-01__coder.json").write_text("{}", encoding="utf-8")
        argv = ["--root", str(self.root), "verify-scope", "W2-GA-01", "--role", "auditor", "--base", "HEAD"]
        self.assertEqual(quiet(argv)[0], 1)


if __name__ == "__main__":
    unittest.main()


class ForalPdfWarningsRealRepoTest(unittest.TestCase):
    """ADR 008: el Planner de un territorio fijado desde PDF lleva los dos avisos; Navarra no."""

    def test_bizkaia_lleva_avisos_y_navarra_no(self):
        import orchestrate_wave2 as ow
        root = Path(__file__).resolve().parents[2]
        if ow.norm_for_ccaa(root, "bizkaia") is None:
            self.skipTest("Bizkaia no está fijada en este checkout")
        biz = ow.foral_pdf_warnings(root, "bizkaia")
        self.assertIn("Vigencia posterior a 2026-01-01", biz)
        self.assertIn("Cada tabla contra el PDF", biz)
        self.assertEqual(ow.foral_pdf_warnings(root, "navarra"), "")
        self.assertIn("Avisos obligatorios de la fuente", ow.build_planner_prompt(root, "bizkaia"))
