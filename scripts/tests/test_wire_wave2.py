"""Tests de `scripts/wire_wave2.py` (cableado común de un fragmento de la Oleada 2).

El cableado se prueba con **repos sintéticos** en directorios temporales: un `clerk.toml`, un
`docs/COVERAGE.md`, un fragmento `docs/wave2_backlog/<ccaa>.json` y nada de Catala real. Los dos
últimos tests corren `--check` sobre el repo de verdad, que es donde el Integrador lo va a usar.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import wire_wave2 as ww  # noqa: E402

FROZEN_METADATA = """declaration scope GaliciaScale:
  input general_taxable_base content money
  output regional_scale_gross_tax content money
  base_scale scope Fiscal_math.ProgressiveScale
"""

CLERK_TEMPLATE = """[project]
name = "quod"
include_dirs = ["src"]
default_targets = ["ccaa_2026"]

[[target]]
name = "lirpf_2026"
modules = ["Fiscal_types"]
tests = ["src/lirpf/tests/"]
backends = ["ocaml", "python", "c"]

[[target]]
name = "ccaa_2026"
modules = [{modules}]
tests = ["src/ccaa/tests/"]
backends = ["ocaml", "python", "c"]
"""

COVERAGE_TEMPLATE = """# Matriz de cobertura normativa — LIRPF

Estados: `pendiente` | `en_curso` | `auditado` | `validado_aeat` | `no_computable`
"""


def ticket_payload(
    *,
    ticket_id: str = "W2-GA-01",
    module: str = "Galicia_scale",
    ccaa: str = "galicia",
    **overrides: object,
) -> dict:
    stem = module.lower()
    ticket = {
        "id": ticket_id,
        "ccaa": ccaa,
        "module_name": module,
        "title": "Escala autonómica del IRPF",
        "articles": ["Galicia 4", "LIRPF 74"],
        "module_header": f"> Module {module}\n> Using Fiscal_types\n> Using Fiscal_math",
        "target_file": f"src/ccaa/2026/{ccaa}/{stem}.catala_en.md",
        "test_file": f"src/ccaa/tests/test_{stem}.catala_en.md",
        "oracle_test_file": f"src/ccaa/tests/test_{stem}_oracle.catala_en.md",
        "catala_metadata": FROZEN_METADATA,
        "catala_metadata_sha256": ww.digest(FROZEN_METADATA),
    }
    ticket.update(overrides)
    return ticket


def fragment_payload(*, ccaa: str = "galicia", tickets: list[dict] | None = None, **overrides: object) -> dict:
    fragment = {
        "ccaa": ccaa,
        "wave": 2,
        "source_norm": "CCAA_GALICIA",
        "planner_freeze": {"catala_metadata": FROZEN_METADATA},
        "tickets": tickets if tickets is not None else [ticket_payload()],
    }
    fragment.update(overrides)
    return fragment


def write_synthetic_repo(
    root: Path,
    *,
    fragments: dict[str, dict] | None = None,
    modules: str = "",
    coverage: str = COVERAGE_TEMPLATE,
    aggregated: dict | None = None,
    fragment_dir: str = "wave2_backlog",
) -> None:
    """Repo sintético: `clerk.toml`, cobertura, fragmento del Planner y, si toca, la fusión."""
    (root / "docs" / fragment_dir).mkdir(parents=True, exist_ok=True)
    (root / "clerk.toml").write_text(CLERK_TEMPLATE.format(modules=modules), encoding="utf-8")
    (root / "docs" / "COVERAGE.md").write_text(coverage, encoding="utf-8")
    if aggregated is not None:
        (root / "docs" / "WAVE2_BACKLOG.json").write_text(json.dumps(aggregated), encoding="utf-8")
    for name, payload in (fragments or {}).items():
        (root / "docs" / fragment_dir / f"{name}.json").write_text(
            json.dumps(payload), encoding="utf-8"
        )


class TemporaryRepoTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def quiet(self, argv: list[str]) -> int:
        """Ejecuta `main` con la salida acallada: los tests solo miran el código de salida."""
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return ww.main(["--root", str(self.root)] + argv)


class NombresTest(TemporaryRepoTest):
    """El módulo lo localiza Catala por el nombre del fichero, y los tests viven en un directorio plano."""

    def test_el_tallo_del_fichero_es_el_modulo_en_minusculas(self) -> None:
        self.assertEqual(ww.module_stem("Galicia_scale"), "galicia_scale")
        self.assertEqual(
            ww.expected_target("galicia", "Galicia_scale"),
            "src/ccaa/2026/galicia/galicia_scale.catala_en.md",
        )

    def test_los_dos_tests_salen_del_tallo_del_modulo(self) -> None:
        self.assertEqual(
            ww.expected_tests("Madrid_regional_gross_tax"),
            (
                "src/ccaa/tests/test_madrid_regional_gross_tax.catala_en.md",
                "src/ccaa/tests/test_madrid_regional_gross_tax_oracle.catala_en.md",
            ),
        )

    def test_un_target_file_que_no_casa_con_el_modulo_se_rechaza(self) -> None:
        ticket = ticket_payload(target_file="src/ccaa/2026/galicia/escala.catala_en.md")
        problems = ww.name_problems(ticket, "galicia")
        self.assertEqual(len(problems), 1)
        self.assertIn("Catala localiza el módulo por el nombre del fichero", problems[0])

    def test_un_test_file_con_otro_nombre_se_rechaza(self) -> None:
        ticket = ticket_payload(test_file="src/ccaa/tests/test_escala.catala_en.md")
        self.assertIn("`test_file` declara", " ".join(ww.name_problems(ticket, "galicia")))

    def test_un_module_header_que_no_casa_con_el_modulo_se_rechaza(self) -> None:
        ticket = ticket_payload(module_header="> Module Otra_cosa")
        self.assertIn("`module_header` declara", " ".join(ww.name_problems(ticket, "galicia")))

    def test_un_modulo_sin_nombre_valido_se_rechaza(self) -> None:
        self.assertIn(
            "no declara `module_name`", " ".join(ww.name_problems(ticket_payload(module_name=""), "galicia"))
        )
        self.assertIn(
            "no es un identificador",
            " ".join(ww.name_problems(ticket_payload(module_name="Galicia-escala"), "galicia")),
        )


class ChoquesDeNombreTest(TemporaryRepoTest):
    """Dos comunidades no pueden compartir módulo ni fichero de tests."""

    def test_dos_comunidades_con_el_mismo_modulo_chocan(self) -> None:
        entries = [
            ("galicia", ticket_payload()),
            ("madrid", ticket_payload(ticket_id="W2-M-01", ccaa="madrid")),
        ]
        errors = ww.collisions(entries)
        self.assertTrue(any("choque de nombre" in error for error in errors), errors)
        self.assertTrue(any("Galicia_scale" in error for error in errors), errors)

    def test_dos_tickets_con_el_mismo_test_file_chocan(self) -> None:
        entries = [
            ("galicia", ticket_payload()),
            (
                "galicia",
                ticket_payload(
                    ticket_id="W2-GA-02",
                    module="Otra_escala",
                    test_file="src/ccaa/tests/test_galicia_scale.catala_en.md",
                ),
            ),
        ]
        errors = ww.collisions(entries)
        self.assertTrue(any("test_galicia_scale.catala_en.md" in error for error in errors), errors)

    def test_modulos_distintos_no_chocan(self) -> None:
        entries = [
            ("galicia", ticket_payload()),
            ("madrid", ticket_payload(ticket_id="W2-M-01", ccaa="madrid", module="Madrid_scale")),
        ]
        self.assertEqual(ww.collisions(entries), [])

    def test_el_cableado_rechaza_un_choque_entre_comunidades(self) -> None:
        write_synthetic_repo(
            self.root,
            fragments={
                "galicia": fragment_payload(),
                # Madrid reutiliza el módulo de Galicia: el directorio de tests es plano.
                "madrid": fragment_payload(
                    ccaa="madrid", tickets=[ticket_payload(ticket_id="W2-M-01", ccaa="madrid")]
                ),
            },
        )
        self.assertEqual(self.quiet(["madrid"]), 1)
        self.assertFalse((self.root / "src/ccaa/2026/madrid/galicia_scale.catala_en.md").exists())

    def test_un_test_existente_de_otro_modulo_es_un_choque(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        path = self.root / "src/ccaa/tests/test_galicia_scale.catala_en.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("> Using Madrid_scale\n", encoding="utf-8")
        self.assertEqual(self.quiet(["galicia"]), 1)
        self.assertEqual(path.read_text(encoding="utf-8"), "> Using Madrid_scale\n")


class CongelacionTest(TemporaryRepoTest):
    def test_una_huella_que_no_casa_rechaza_el_fragmento(self) -> None:
        write_synthetic_repo(
            self.root,
            fragments={"galicia": fragment_payload(tickets=[ticket_payload(catala_metadata_sha256="0" * 64)])},
        )
        self.assertEqual(self.quiet(["galicia"]), 1)
        self.assertFalse((self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md").exists())

    def test_sin_spec_congelada_no_se_cablea(self) -> None:
        payload = fragment_payload()
        payload["planner_freeze"] = {}
        payload["tickets"] = [ticket_payload(catala_metadata=None)]
        write_synthetic_repo(self.root, fragments={"galicia": payload})
        self.assertEqual(self.quiet(["galicia"]), 1)

    def test_un_fragmento_de_otra_comunidad_se_rechaza(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload(ccaa="madrid")})
        self.assertEqual(self.quiet(["galicia"]), 1)

    def test_un_fragmento_que_no_existe_falla(self) -> None:
        write_synthetic_repo(self.root, fragments={})
        self.assertEqual(self.quiet(["aragon"]), 1)


class EsqueletosTest(TemporaryRepoTest):
    def wire(self, *, modules: str = "") -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()}, modules=modules)
        self.assertEqual(self.quiet(["galicia"]), 0)

    def test_el_modulo_lleva_cabecera_spec_congelada_y_subscopes_comentados(self) -> None:
        self.wire()
        text = (self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md").read_text(encoding="utf-8")
        lines = text.splitlines()
        self.assertEqual(lines[0], "> Module Galicia_scale")
        self.assertIn("> Using Fiscal_types", text)
        self.assertIn("> Using Fiscal_math", text)
        self.assertIn("```catala-metadata\n", text)
        self.assertIn("declaration scope GaliciaScale:", text)
        self.assertIn(f"{ww.SUBSCOPE_COMMENT} base_scale scope Fiscal_math.ProgressiveScale", text)
        # La huella congelada queda en el esqueleto para que el Coder no la toque.
        self.assertIn(ww.digest(FROZEN_METADATA), text)
        # Un esqueleto no lleva bloque `catala` con código: la implementación es del Coder.
        self.assertNotIn("\n```catala\n", text)

    def test_los_dos_ficheros_de_tests_empiezan_por_el_using_del_modulo(self) -> None:
        self.wire()
        for rel in (
            "src/ccaa/tests/test_galicia_scale.catala_en.md",
            "src/ccaa/tests/test_galicia_scale_oracle.catala_en.md",
        ):
            first = (self.root / rel).read_text(encoding="utf-8").splitlines()[0]
            self.assertEqual(first, "> Using Galicia_scale", rel)

    def test_el_esqueleto_del_oracle_no_lleva_casos_del_coder(self) -> None:
        self.wire()
        oracle = (self.root / "src/ccaa/tests/test_galicia_scale_oracle.catala_en.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("Tests (Oracle)", oracle)
        self.assertIn("Pendiente.", oracle)
        self.assertNotIn("#[test]", oracle)

    def test_el_cableado_es_idempotente(self) -> None:
        self.wire()
        paths = [
            "src/ccaa/2026/galicia/galicia_scale.catala_en.md",
            "src/ccaa/tests/test_galicia_scale.catala_en.md",
            "src/ccaa/tests/test_galicia_scale_oracle.catala_en.md",
            "clerk.toml",
            "docs/COVERAGE.md",
            "docs/SYMBOLS_INDEX.md",
        ]
        before = {path: (self.root / path).read_bytes() for path in paths}
        self.assertEqual(self.quiet(["galicia"]), 0)
        self.assertEqual(before, {path: (self.root / path).read_bytes() for path in paths})

    def test_no_pisa_un_modulo_que_el_coder_ya_ha_escrito(self) -> None:
        self.wire()
        target = self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md"
        target.write_text("> Module Galicia_scale\n\n```catala\n# implementado\n```\n", encoding="utf-8")
        self.assertEqual(self.quiet(["galicia"]), 0)
        self.assertIn("# implementado", target.read_text(encoding="utf-8"))


class ClerkTest(TemporaryRepoTest):
    def test_registra_el_modulo_en_el_target_ccaa_2026(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()}, modules='"Galicia_minimum"')
        self.assertEqual(self.quiet(["galicia"]), 0)
        clerk = (self.root / "clerk.toml").read_text(encoding="utf-8")
        self.assertIn('modules = ["Galicia_minimum", "Galicia_scale"]', clerk)
        self.assertEqual(ww.registered_modules(self.root), ["Galicia_minimum", "Galicia_scale"])

    def test_no_duplica_un_modulo_ya_registrado(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()}, modules='"Galicia_scale"')
        self.assertEqual(self.quiet(["galicia"]), 0)
        clerk = (self.root / "clerk.toml").read_text(encoding="utf-8")
        self.assertEqual(clerk.count('"Galicia_scale"'), 1)

    def test_no_toca_el_target_de_la_oleada_1(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        self.assertEqual(self.quiet(["galicia"]), 0)
        clerk = (self.root / "clerk.toml").read_text(encoding="utf-8")
        self.assertIn('name = "lirpf_2026"\nmodules = ["Fiscal_types"]', clerk)

    def test_un_target_que_falta_se_crea(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        (self.root / "clerk.toml").write_text('[project]\nname = "quod"\n', encoding="utf-8")
        self.assertEqual(self.quiet(["galicia"]), 0)
        self.assertTrue((self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md").is_file())
        clerk = (self.root / "clerk.toml").read_text(encoding="utf-8")
        self.assertIn('name = "ccaa_2026"', clerk)
        self.assertIn('tests = ["src/ccaa/tests/"]', clerk)
        self.assertIn('default_targets = ["ccaa_2026"]', clerk)

    def test_sin_seccion_project_el_cableado_falla_sin_escribir_nada(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        (self.root / "clerk.toml").write_text("", encoding="utf-8")
        self.assertEqual(self.quiet(["galicia"]), 1)
        self.assertFalse((self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md").exists())


class RegisterExistingTest(TemporaryRepoTest):
    """`--register-existing`: registra solo lo que ya tiene fichero, sin esqueletos (ramas en vuelo)."""

    def test_check_registro_es_solo_lectura(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()}, modules='"Galicia_minimum"')
        module = self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md"
        module.parent.mkdir(parents=True, exist_ok=True)
        module.write_text("> Module Galicia_scale\n", encoding="utf-8")
        clerk = self.root / "clerk.toml"
        before = clerk.read_bytes()
        self.assertEqual(self.quiet(["galicia", "--register-existing", "--check"]), 1)
        self.assertEqual(clerk.read_bytes(), before)
        self.assertEqual(self.quiet(["galicia", "--register-existing"]), 0)
        after = clerk.read_bytes()
        self.assertNotEqual(before, after)
        self.assertEqual(self.quiet(["galicia", "--check", "--register-existing"]), 0)
        self.assertEqual(clerk.read_bytes(), after)

    def test_sin_fichero_no_registra_ni_crea_nada(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()}, modules='"Galicia_minimum"')
        before = (self.root / "clerk.toml").read_text(encoding="utf-8")
        self.assertEqual(self.quiet(["galicia", "--register-existing"]), 0)
        self.assertEqual((self.root / "clerk.toml").read_text(encoding="utf-8"), before)
        self.assertFalse((self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md").exists())

    def test_con_fichero_lo_registra_sin_tocar_cobertura_y_es_idempotente(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()}, modules='"Galicia_minimum"')
        module = self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md"
        module.parent.mkdir(parents=True, exist_ok=True)
        module.write_text("> Module Galicia_scale\n\nmódulo del Coder\n", encoding="utf-8")
        self.assertEqual(self.quiet(["galicia", "--register-existing"]), 0)
        self.assertEqual(ww.registered_modules(self.root), ["Galicia_minimum", "Galicia_scale"])
        self.assertEqual(module.read_text(encoding="utf-8"), "> Module Galicia_scale\n\nmódulo del Coder\n")
        coverage = self.root / "docs/COVERAGE.md"
        self.assertTrue(not coverage.exists() or "Galicia_scale" not in coverage.read_text(encoding="utf-8"))
        before = (self.root / "clerk.toml").read_text(encoding="utf-8")
        self.assertEqual(self.quiet(["galicia", "--register-existing"]), 0)
        self.assertEqual((self.root / "clerk.toml").read_text(encoding="utf-8"), before)


class ModulosHuerfanosTest(TemporaryRepoTest):
    """`unregistered_modules`: el registro que el `merge_worker` comprueba antes de mover el target."""

    def prepara(self) -> Path:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()}, modules='"Galicia_minimum"')
        module = self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md"
        module.parent.mkdir(parents=True, exist_ok=True)
        module.write_text("> Module Galicia_scale\n\nmódulo del Coder\n", encoding="utf-8")
        tests = self.root / "src/ccaa/tests/test_galicia_scale.catala_en.md"
        tests.parent.mkdir(parents=True, exist_ok=True)
        tests.write_text("> Using Galicia_scale\n", encoding="utf-8")
        return module

    def test_un_modulo_con_fichero_y_sin_registrar_es_un_problema(self) -> None:
        module = self.prepara()
        problems = ww.unregistered_modules(self.root, [module.relative_to(self.root).as_posix()])
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("`Galicia_scale`", problems[0])
        self.assertIn("clerk.toml", problems[0])

    def test_con_el_modulo_registrado_no_hay_problema(self) -> None:
        module = self.prepara()
        self.assertEqual(self.quiet(["galicia", "--register-existing"]), 0)
        self.assertEqual(ww.unregistered_modules(self.root, [module]), [])

    def test_los_ficheros_de_tests_y_los_ausentes_no_cuentan(self) -> None:
        self.prepara()
        tests = "src/ccaa/tests/test_galicia_scale.catala_en.md"
        self.assertEqual(ww.unregistered_modules(self.root, [tests]), [], "un test no es un módulo")
        self.assertEqual(ww.unregistered_modules(self.root, ["src/ccaa/2026/galicia/no_existe.catala_en.md"]), [])

    def test_un_fichero_sin_cabecera_de_modulo_no_se_juzga_aqui(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()}, modules='"Galicia_minimum"')
        loose = self.root / "src/ccaa/2026/galicia/sin_cabecera.catala_en.md"
        loose.parent.mkdir(parents=True, exist_ok=True)
        loose.write_text("# sin `> Module`\n", encoding="utf-8")
        self.assertEqual(ww.unregistered_modules(self.root, [loose]), [])

    def test_el_repetido_sale_una_sola_vez(self) -> None:
        module = self.prepara()
        problems = ww.unregistered_modules(self.root, [module, module, module.relative_to(self.root).as_posix()])
        self.assertEqual(len(problems), 1, problems)

    def test_la_medida_por_defecto_del_repositorio_sale_limpia(self) -> None:
        """En un repo sano la comprobación no bloquea ninguna fusión (ni un módulo de más)."""
        self.assertEqual(ww.unregistered_modules(Path(ww.__file__).resolve().parents[1], sorted(
            path.as_posix() for path in (Path(ww.__file__).resolve().parents[1] / "src").rglob("*.catala_en.md")
        )), [])


class CoberturaTest(TemporaryRepoTest):
    def test_anade_la_fila_pendiente(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        self.assertEqual(self.quiet(["galicia"]), 0)
        coverage = (self.root / "docs/COVERAGE.md").read_text(encoding="utf-8")
        self.assertIn(
            "| W2-GA-01 | `Galicia_scale` | `src/ccaa/2026/galicia/galicia_scale.catala_en.md` | `pendiente` |",
            coverage,
        )

    def test_respeta_una_fila_que_ya_existe_con_su_estado(self) -> None:
        coverage = COVERAGE_TEMPLATE + (
            "\n## Oleada 2A — Galicia y Madrid\n\n"
            "| Ticket | Módulo Catala | Archivo | Estado |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| W2-GA-01 | `Galicia_scale` | `src/ccaa/2026/galicia/galicia_scale.catala_en.md` | `auditado` |\n"
        )
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()}, coverage=coverage)
        self.assertEqual(self.quiet(["galicia"]), 0)
        updated = (self.root / "docs/COVERAGE.md").read_text(encoding="utf-8")
        self.assertEqual(updated, coverage)

    def test_no_duplica_la_fila_en_la_segunda_pasada(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        self.assertEqual(self.quiet(["galicia"]), 0)
        first = (self.root / "docs/COVERAGE.md").read_text(encoding="utf-8")
        self.assertEqual(self.quiet(["galicia"]), 0)
        self.assertEqual((self.root / "docs/COVERAGE.md").read_text(encoding="utf-8"), first)


class IndiceYBacklogTest(TemporaryRepoTest):
    def test_regenera_el_indice_de_simbolos(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        self.assertEqual(self.quiet(["galicia"]), 0)
        index = (self.root / "docs/SYMBOLS_INDEX.md").read_text(encoding="utf-8")
        self.assertIn("`GaliciaScale`", index)
        self.assertIn("src/ccaa/2026/galicia/galicia_scale.catala_en.md", index)

    def test_no_toca_el_backlog_fusionado_del_integrador(self) -> None:
        aggregated = {"wave": 2, "tickets": [{"id": "W2-XX-00", "module_name": "Otro"}]}
        write_synthetic_repo(
            self.root, fragments={"galicia": fragment_payload()}, aggregated=aggregated
        )
        before = (self.root / "docs/WAVE2_BACKLOG.json").read_bytes()
        self.assertEqual(self.quiet(["galicia"]), 0)
        self.assertEqual((self.root / "docs/WAVE2_BACKLOG.json").read_bytes(), before)


class CheckTest(TemporaryRepoTest):
    def test_check_falla_antes_de_cablear(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        self.assertEqual(self.quiet(["galicia", "--check"]), 1)
        self.assertFalse((self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md").exists())
        # `--check` no escribe nada: ni el índice ni la cobertura se crean.
        self.assertFalse((self.root / "docs/SYMBOLS_INDEX.md").exists())
        self.assertEqual(
            (self.root / "docs/COVERAGE.md").read_text(encoding="utf-8"), COVERAGE_TEMPLATE
        )

    def test_check_pasa_despues_de_cablear(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        self.assertEqual(self.quiet(["galicia"]), 0)
        self.assertEqual(self.quiet(["galicia", "--check"]), 0)

    def test_check_detecta_un_modulo_que_perdio_la_spec_congelada(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        self.assertEqual(self.quiet(["galicia"]), 0)
        target = self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md"
        target.write_text("> Module Galicia_scale\n", encoding="utf-8")
        self.assertEqual(self.quiet(["galicia", "--check"]), 1)

    def test_check_detecta_un_modulo_sin_registrar_en_clerk(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        self.assertEqual(self.quiet(["galicia"]), 0)
        clerk = (self.root / "clerk.toml").read_text(encoding="utf-8")
        (self.root / "clerk.toml").write_text(clerk.replace('"Galicia_scale"', ""), encoding="utf-8")
        self.assertEqual(self.quiet(["galicia", "--check"]), 1)

    def test_check_detecta_un_test_sin_el_using_del_modulo(self) -> None:
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload()})
        self.assertEqual(self.quiet(["galicia"]), 0)
        (self.root / "src/ccaa/tests/test_galicia_scale_oracle.catala_en.md").write_text(
            "> Using Otro_modulo\n", encoding="utf-8"
        )
        self.assertEqual(self.quiet(["galicia", "--check"]), 1)


class InterfazAlCongelarTest(TemporaryRepoTest):
    """Red de seguridad de la 2B (HANDOFF_2C.md §4.5 y §4.8): el fragmento, completo al congelar."""

    METADATA = (
        "declaration structure GaliciaOwner:\n"
        "  data owners_count content integer\n"
        "\n"
        "declaration scope GaliciaScale:\n"
        "  input general_taxable_base content money\n"
        "  input taxpayers_sharing content integer\n"
        "  internal helper_amount content decimal\n"
        "  output regional_scale_gross_tax content money\n"
        "  base_scale scope Fiscal_math.ProgressiveScale\n"
    )

    def ticket(self, **overrides: object) -> dict:
        return ticket_payload(
            catala_metadata=self.METADATA, catala_metadata_sha256=ww.digest(self.METADATA), **overrides
        )

    def findings(self, **overrides: object) -> list[tuple[tuple[str, str, str], str]]:
        ticket = self.ticket(**overrides)
        return ww.freeze_interface_findings(ticket, fragment_payload(tickets=[ticket]))

    def test_un_ticket_completo_no_tiene_hallazgos(self) -> None:
        produces = [{"scope": "GaliciaScale", "name": "regional_scale_gross_tax", "type": "money"}]
        consumes = [{"scope": "GaliciaScale", "name": "base_scale", "type": "scope", "from": "W1-15",
                     "via": "subscope", "from_name": None}]
        self.assertEqual(
            self.findings(produces=produces, consumes=consumes,
                          zero_divisor_fields=["taxpayers_sharing", "owners_count"]),
            [],
        )

    def test_produces_de_un_scope_que_la_metadata_no_declara(self) -> None:
        produces = [{"scope": "GaliciaOtherScope", "name": "x", "type": "money"}]
        findings = self.findings(produces=produces)
        self.assertEqual([key for key, _ in findings], [("W2-GA-01", "produces_scope", "GaliciaOtherScope")])
        self.assertIn("`GaliciaScale`", findings[0][1])

    def test_zero_divisor_fields_sin_campo_en_la_interfaz(self) -> None:
        keys = [key for key, _ in self.findings(zero_divisor_fields=["inexistente", "helper_amount"])]
        # Un `internal` no es interfaz: el llamador no lo puede proteger.
        self.assertEqual(
            keys,
            [("W2-GA-01", "zero_divisor_fields", "inexistente"), ("W2-GA-01", "zero_divisor_fields", "helper_amount")],
        )

    def test_consumes_por_subscope_con_from_name(self) -> None:
        consumes = [{"scope": "GaliciaScale", "name": "base_scale", "type": "scope", "from": "W1-15",
                     "via": "subscope", "from_name": "state_scale"}]
        keys = [key for key, _ in self.findings(consumes=consumes)]
        self.assertEqual(keys, [("W2-GA-01", "subscope_from_name", "base_scale")])

    def test_el_cableado_rechaza_el_fragmento_incompleto(self) -> None:
        ticket = self.ticket(zero_divisor_fields=["inexistente"])
        write_synthetic_repo(self.root, fragments={"galicia": fragment_payload(tickets=[ticket])})
        self.assertEqual(self.quiet(["galicia"]), 1)
        self.assertFalse((self.root / "src/ccaa/2026/galicia/galicia_scale.catala_en.md").exists())
        self.assertEqual(self.quiet(["galicia", "--check"]), 1)

    def test_una_excepcion_listada_no_bloquea(self) -> None:
        ticket = self.ticket(zero_divisor_fields=["inexistente"])
        key = ("W2-GA-01", "zero_divisor_fields", "inexistente")
        with mock.patch.object(ww, "FREEZE_INTERFACE_EXCEPTIONS", frozenset({key})):
            errors, excused = ww.freeze_interface_problems(ticket, fragment_payload(tickets=[ticket]))
            self.assertEqual((len(errors), len(excused)), (0, 1))
            write_synthetic_repo(self.root, fragments={"galicia": fragment_payload(tickets=[ticket])})
            self.assertEqual(self.quiet(["galicia"]), 0)

    def test_el_id_lleva_la_sigla_de_su_territorio(self) -> None:
        self.assertEqual(ww.ticket_id_problems(ticket_payload(), "galicia"), [])
        self.assertTrue(ww.ticket_id_problems(ticket_payload(ticket_id="W2-NA-01"), "galicia"))
        self.assertEqual(ww.ticket_id_problems(ticket_payload(ticket_id="W2-NA-01"), "navarra"), [])
        # Un territorio fuera de la Oleada 2 no tiene sigla que exigir.
        self.assertEqual(ww.ticket_id_problems(ticket_payload(ticket_id="W2-XX-01"), "ceuta"), [])
        write_synthetic_repo(
            self.root, fragments={"galicia": fragment_payload(tickets=[ticket_payload(ticket_id="W2-GX-01")])}
        )
        self.assertEqual(self.quiet(["galicia"]), 1)


class ForalTest(TemporaryRepoTest):
    """Los territorios forales se cablean en el mismo target y con su propia sección de cobertura."""

    def navarra(self) -> dict:
        ticket = ticket_payload(ticket_id="W2-NA-01", module="Navarre_scale", ccaa="navarra")
        return fragment_payload(ccaa="navarra", source_norm="CCAA_NAVARRA", tickets=[ticket])

    def test_navarra_se_cablea_en_ccaa_2026_con_su_seccion_foral(self) -> None:
        write_synthetic_repo(self.root, fragments={"navarra": self.navarra()})
        self.assertEqual(self.quiet(["navarra"]), 0)
        self.assertTrue((self.root / "src/ccaa/2026/navarra/navarre_scale.catala_en.md").is_file())
        self.assertTrue((self.root / "src/ccaa/tests/test_navarre_scale_oracle.catala_en.md").is_file())
        self.assertIn("Navarre_scale", ww.registered_modules(self.root, "ccaa_2026"))
        coverage = (self.root / "docs/COVERAGE.md").read_text(encoding="utf-8")
        self.assertIn("## Oleada 2C — navarra (régimen foral", coverage)
        self.assertIn("| W2-NA-01 | `Navarre_scale` | `src/ccaa/2026/navarra/navarre_scale.catala_en.md` | `pendiente` |", coverage)
        self.assertEqual(self.quiet(["navarra", "--check"]), 0)

    def test_el_encabezado_comun_no_cambia(self) -> None:
        self.assertEqual(
            ww.coverage_heading("galicia"), "## Oleada 2 — galicia (esqueletos con la spec congelada del Planner)"
        )
        for slug in ("navarra", "bizkaia", "gipuzkoa", "alava"):
            self.assertTrue(ww.coverage_heading(slug).startswith(f"## Oleada 2C — {slug} (régimen foral"))

    def test_un_foral_no_choca_con_una_comunidad_comun(self) -> None:
        galicia = fragment_payload()
        navarra = fragment_payload(
            ccaa="navarra",
            tickets=[ticket_payload(ticket_id="W2-NA-01", module="Galicia_scale", ccaa="navarra")],
        )
        write_synthetic_repo(self.root, fragments={"galicia": galicia, "navarra": navarra})
        self.assertEqual(self.quiet(["navarra"]), 1)


STATE_METADATA = """declaration scope LisProvisions:
  input doubtful_debt_amount content money
  output deductible_provision content money
"""


def state_ticket(
    *,
    ticket_id: str = "W4-IS-02",
    module: str = "Lis_provisions",
    area: str = "lis",
    year: str = "2026",
    **overrides: object,
) -> dict:
    """Ticket de una oleada estatal: sin `ccaa` y con sus ficheros declarados tal cual."""
    stem = module.lower()
    ticket = {
        "id": ticket_id,
        "wave": "4",
        "batch": "W4-A",
        "depends_on": [],
        "module_name": module,
        "title": "Provisiones deducibles",
        "articles": ["LIS 14"],
        "module_header": f"> Module {module}\n> Using Fiscal_types",
        "target_file": f"src/{area}/{year}/{stem}.catala_en.md",
        "test_file": f"src/{area}/tests/test_{stem}.catala_en.md",
        "oracle_test_file": f"src/{area}/tests/test_{stem}_oracle.catala_en.md",
        "catala_metadata": STATE_METADATA,
        "catala_metadata_sha256": ww.digest(STATE_METADATA),
    }
    ticket.update(overrides)
    return ticket


def state_fragment(
    identifier: str = "sociedades", tickets: list[dict] | None = None, wave: str = "4"
) -> dict:
    return {
        "wave": wave,
        "tax": "IS",
        "identifier": identifier,
        "source_norm": "LIS_27_2014",
        "planner_freeze": {"catala_metadata": STATE_METADATA},
        "tickets": tickets if tickets is not None else [state_ticket()],
    }


class OleadasEstatalesTest(TemporaryRepoTest):
    """Oleadas 4/5/6: sin `ccaa`, con los ficheros declarados y un target nuevo por área."""

    def test_sociedades_crea_su_target_y_su_directorio_de_tests(self) -> None:
        write_synthetic_repo(
            self.root,
            fragments={"sociedades": state_fragment()},
            coverage="",
            fragment_dir="wave4_backlog",
        )
        self.assertEqual(self.quiet(["sociedades"]), 0)
        self.assertTrue((self.root / "src/lis/2026/lis_provisions.catala_en.md").is_file())
        self.assertTrue((self.root / "src/lis/tests/test_lis_provisions.catala_en.md").is_file())
        self.assertTrue(
            (self.root / "src/lis/tests/test_lis_provisions_oracle.catala_en.md").is_file()
        )
        clerk = (self.root / "clerk.toml").read_text(encoding="utf-8")
        self.assertIn('name = "lis_2026"', clerk)
        self.assertIn('modules = ["Lis_provisions"]', clerk)
        self.assertIn('tests = ["src/lis/tests/"]', clerk)
        self.assertIn('backends = ["ocaml", "python", "c"]', clerk)
        self.assertIn('default_targets = ["ccaa_2026", "lis_2026"]', clerk)
        self.assertEqual(ww.registered_modules(self.root, "lis_2026"), ["Lis_provisions"])
        # El target de la Oleada 2 no se toca si el fragmento no tiene módulos ahí.
        self.assertEqual(ww.registered_modules(self.root, "ccaa_2026"), [])

    def test_un_fragmento_estatal_reparte_sus_modulos_entre_targets(self) -> None:
        tickets = [
            state_ticket(ticket_id="W5-ISD-01", module="Isd_transfer", area="isd", year="2026"),
            state_ticket(
                ticket_id="W5-ISD-GA-01",
                module="Galicia_isd_tariff",
                area="ccaa",
                year="2026/galicia",
            ),
        ]
        write_synthetic_repo(
            self.root,
            fragments={"isd_donaciones": state_fragment("isd_donaciones", tickets, wave="5")},
            coverage="",
            fragment_dir="wave5_backlog",
        )
        self.assertEqual(self.quiet(["isd_donaciones"]), 0)
        self.assertEqual(ww.registered_modules(self.root, "isd_2026"), ["Isd_transfer"])
        self.assertEqual(ww.registered_modules(self.root, "ccaa_2026"), ["Galicia_isd_tariff"])
        self.assertTrue((self.root / "src/ccaa/2026/galicia/galicia_isd_tariff.catala_en.md").is_file())
        self.assertTrue((self.root / "src/ccaa/tests/test_galicia_isd_tariff_oracle.catala_en.md").is_file())
        self.assertEqual(self.quiet(["isd_donaciones", "--check"]), 0)

    def test_el_encabezado_de_cobertura_lleva_la_oleada(self) -> None:
        write_synthetic_repo(
            self.root,
            fragments={"sociedades": state_fragment()},
            coverage=COVERAGE_TEMPLATE,
            fragment_dir="wave4_backlog",
        )
        self.assertEqual(self.quiet(["sociedades"]), 0)
        coverage = (self.root / "docs/COVERAGE.md").read_text(encoding="utf-8")
        self.assertIn("## Oleada 4 — sociedades (esqueletos con la spec congelada del Planner)", coverage)
        self.assertIn(
            "| W4-IS-02 | `Lis_provisions` | `src/lis/2026/lis_provisions.catala_en.md` | `pendiente` |",
            coverage,
        )
        self.assertEqual(
            ww.coverage_heading("sociedades", "4"),
            "## Oleada 4 — sociedades (esqueletos con la spec congelada del Planner)",
        )

    def test_no_duplica_las_filas_que_la_cobertura_ya_tiene(self) -> None:
        coverage = COVERAGE_TEMPLATE + (
            "\n## Oleada 4B — Impuesto sobre Sociedades (spec congelada, sin módulo)\n\n"
            "| Ticket | Módulo Catala | Archivo | Estado |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| W4-IS-02 | `Lis_provisions` | `src/lis/2026/lis_provisions.catala_en.md` | `pendiente` |\n"
        )
        write_synthetic_repo(
            self.root,
            fragments={"sociedades": state_fragment()},
            coverage=coverage,
            fragment_dir="wave4_backlog",
        )
        self.assertEqual(self.quiet(["sociedades"]), 0)
        self.assertEqual((self.root / "docs/COVERAGE.md").read_text(encoding="utf-8"), coverage)

    def test_un_target_file_que_no_casa_con_el_modulo_se_rechaza(self) -> None:
        ticket = state_ticket(target_file="src/lis/2026/otra_cosa.catala_en.md")
        write_synthetic_repo(
            self.root,
            fragments={"sociedades": state_fragment(tickets=[ticket])},
            coverage="",
            fragment_dir="wave4_backlog",
        )
        self.assertEqual(self.quiet(["sociedades"]), 1)
        self.assertFalse((self.root / "src/lis/2026/otra_cosa.catala_en.md").exists())

    def test_un_module_fuera_de_src_se_rechaza(self) -> None:
        ticket = state_ticket(target_file="lib/lis_provisions.catala_en.md")
        write_synthetic_repo(
            self.root,
            fragments={"sociedades": state_fragment(tickets=[ticket])},
            coverage="",
            fragment_dir="wave4_backlog",
        )
        self.assertEqual(self.quiet(["sociedades"]), 1)

    def test_los_dos_tests_tienen_que_compartir_directorio(self) -> None:
        ticket = state_ticket(oracle_test_file="src/otro/tests/test_lis_provisions_oracle.catala_en.md")
        write_synthetic_repo(
            self.root,
            fragments={"sociedades": state_fragment(tickets=[ticket])},
            coverage="",
            fragment_dir="wave4_backlog",
        )
        self.assertEqual(self.quiet(["sociedades"]), 1)

    def test_el_cableado_estatal_es_idempotente(self) -> None:
        write_synthetic_repo(
            self.root,
            fragments={"sociedades": state_fragment()},
            coverage="",
            fragment_dir="wave4_backlog",
        )
        self.assertEqual(self.quiet(["sociedades"]), 0)
        paths = [
            "src/lis/2026/lis_provisions.catala_en.md",
            "src/lis/tests/test_lis_provisions.catala_en.md",
            "clerk.toml",
            "docs/COVERAGE.md",
            "docs/SYMBOLS_INDEX.md",
        ]
        before = {path: (self.root / path).read_bytes() for path in paths}
        self.assertEqual(self.quiet(["sociedades"]), 0)
        self.assertEqual(before, {path: (self.root / path).read_bytes() for path in paths})

    def test_el_esqueleto_cita_su_fragmento_y_no_el_de_la_oleada_2(self) -> None:
        write_synthetic_repo(
            self.root,
            fragments={"sociedades": state_fragment()},
            coverage="",
            fragment_dir="wave4_backlog",
        )
        self.assertEqual(self.quiet(["sociedades"]), 0)
        text = (self.root / "src/lis/2026/lis_provisions.catala_en.md").read_text(encoding="utf-8")
        self.assertIn("docs/wave4_backlog/sociedades.json", text)
        self.assertNotIn("docs/wave2_backlog/", text)
        self.assertIn("```catala-metadata\n", text)

    def test_el_fragmento_real_de_sociedades_esta_completo_al_congelar(self) -> None:
        path = ww.ROOT / "docs" / "wave4_backlog" / "sociedades.json"
        fragment = json.loads(path.read_text(encoding="utf-8"))
        for ticket in ww.tickets_of(fragment):
            self.assertEqual(ww.freeze_problems(ticket, fragment), [], ticket["id"])
            self.assertEqual(ww.name_problems(ticket, "sociedades", fragment), [], ticket["id"])
            self.assertEqual(ww.freeze_interface_problems(ticket, fragment)[0], [], ticket["id"])

    def test_el_fragmento_real_de_isd_donaciones_esta_completo_al_congelar(self) -> None:
        path = ww.ROOT / "docs" / "wave5_backlog" / "isd_donaciones.json"
        fragment = json.loads(path.read_text(encoding="utf-8"))
        for ticket in ww.tickets_of(fragment):
            self.assertEqual(ww.freeze_problems(ticket, fragment), [], ticket["id"])
            self.assertEqual(ww.name_problems(ticket, "isd_donaciones", fragment), [], ticket["id"])
            self.assertEqual(ww.freeze_interface_problems(ticket, fragment)[0], [], ticket["id"])


class CommentSubscopesTest(unittest.TestCase):
    def test_solo_aparca_las_lineas_de_subscope(self) -> None:
        text, commented = ww.comment_subscopes(FROZEN_METADATA)
        self.assertEqual(commented, 1)
        lines = text.splitlines()
        self.assertEqual(lines[0], "declaration scope GaliciaScale:")
        self.assertEqual(lines[1], "  input general_taxable_base content money")
        self.assertEqual(
            lines[3], f"  {ww.SUBSCOPE_COMMENT} base_scale scope Fiscal_math.ProgressiveScale"
        )

    def test_una_spec_sin_subscopes_no_se_toca(self) -> None:
        plain = "declaration scope GaliciaScale:\n  output importe content money\n"
        self.assertEqual(ww.comment_subscopes(plain), (plain, 0))


class RepoRealTest(unittest.TestCase):
    """El cableado de la Oleada 2A tiene que estar entero: es el patrón que hereda la 2B."""

    def check(self, ccaa: str) -> int:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return ww.main([ccaa, "--check"])

    def test_galicia_esta_cableada(self) -> None:
        self.assertEqual(self.check("galicia"), 0)

    def test_madrid_esta_cableada(self) -> None:
        self.assertEqual(self.check("madrid"), 0)

    def test_las_excepciones_de_interfaz_siguen_vivas(self) -> None:
        """Cada excepción ampara un hueco que existe: al recongelar el ticket, sale de la lista."""
        found: set[tuple[str, str, str]] = set()
        for path in ww.backlog_fragments.fragment_paths(ww.ROOT):
            fragment = json.loads(path.read_text(encoding="utf-8"))
            for ticket in ww.tickets_of(fragment):
                found.update(key for key, _ in ww.freeze_interface_findings(ticket, fragment))
                errors, _excused = ww.freeze_interface_problems(ticket, fragment)
                self.assertEqual(errors, [], ticket["id"])
        self.assertEqual(set(ww.FREEZE_INTERFACE_EXCEPTIONS) - found, set())

    def test_los_fragmentos_reales_declaran_los_ficheros_de_su_modulo(self) -> None:
        fragments = sorted((ww.ROOT / "docs/wave2_backlog").glob("*.json"))
        self.assertTrue(fragments)
        for path in fragments:
            fragment = json.loads(path.read_text(encoding="utf-8"))
            for ticket in ww.tickets_of(fragment):
                self.assertEqual(ww.name_problems(ticket, path.stem), [], ticket["id"])


if __name__ == "__main__":
    unittest.main()


class ModuleHeaderUsingTest(unittest.TestCase):
    """El esqueleto declara los `> Using` del ticket (W2-NA-26 usa `Fiscal_math.ScaleBracket`)."""

    def test_respeta_using_modules(self) -> None:
        ticket = {"module_name": "Navarre_scale", "using_modules": ["Fiscal_types", "Fiscal_math"]}
        self.assertEqual(
            ww.module_header(ticket),
            "> Module Navarre_scale\n> Using Fiscal_types\n> Using Fiscal_math",
        )

    def test_deduce_fiscal_math_de_la_metadata(self) -> None:
        ticket = {"module_name": "M", "catala_metadata": "output s content list of Fiscal_math.ScaleBracket"}
        self.assertIn("> Using Fiscal_math", ww.module_header(ticket))

    def test_minima_sin_datos(self) -> None:
        self.assertEqual(ww.module_header({"module_name": "M"}), "> Module M\n> Using Fiscal_types")


class ClerkErrorsTest(unittest.TestCase):
    def test_error_numerado_sin_flecha_no_hereda_la_ruta_del_aviso(self) -> None:
        text = """┌─[ERROR]─ 1/2 ─
│  Syntax error at equals
├─➤ src/a.catala_en.md:23.28-34:
└─
┌─[ERROR]─ 2/2 ─
│  "src/a.catala_en.md" does not define a module
└─
┌─[WARNING]─
│  Unused variable
├─➤ src/b.catala_en.md:19.10-26:
└─"""
        self.assertEqual(ww.clerk_errors(text).splitlines(), [
            "- src/a.catala_en.md:23.28-34: Syntax error at equals",
            '- "src/a.catala_en.md" does not define a module',
        ])


    def test_ignora_decoracion_y_texto_en_la_cabecera(self) -> None:
        for header in ("─────", "─ detalle ─"):
            text = f"┌─[ERROR]{header}\r\n│  Error real\r\n├─➤ src/a.md:2.1-3:\r\n"
            self.assertEqual(ww.clerk_errors(text), "- src/a.md:2.1-3: Error real")

    def test_sin_cajas_devuelve_la_cola(self) -> None:
        self.assertEqual(ww.clerk_errors("a\nb\n\nc"), "a\nb\nc")

    def test_limite(self) -> None:
        text = "".join(f"┌─[ERROR]─\n│  error {i}\n├─➤ f{i}.md:1.1-2:\n" for i in range(5))
        self.assertTrue(ww.clerk_errors(text, limit=2).endswith("- … y 3 más"))
