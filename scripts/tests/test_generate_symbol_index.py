"""Tests de `scripts/generate_symbol_index.py` (índice de símbolos Catala, `docs/PLAN.md` §3.E punto 10)."""

from __future__ import annotations

import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import generate_symbol_index  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]

FIXTURE = """\
> Module Fixture_module
> Using Fiscal_types

# Módulo de prueba

```catala-metadata
declaration structure Bracket:
  data width content optional of money
  data floor_amount content   money

declaration enumeration Kind:
  -- First
  -- Second content Bracket
  -- Third

declaration scope Alpha:
  input base_amount content money
  internal doubled content money
  output result content money
  # Un comentario de documentación que no es un campo.
  sub_age scope Fiscal_types.CompletedAge
```

```catala
scope Alpha:
  definition doubled equals base_amount * 2.0
```

```catala-metadata
declaration scope Outer.Inner:
  input flag content boolean
  output echoed content boolean
  output echoed_age scope Fiscal_types.CompletedAge
```
"""


def build_repo(root: Path, *, modules: dict[str, str]) -> None:
    for relative, content in modules.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


class ParseModuleTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        build_repo(
            self.root,
            modules={
                "src/fixture/fixture_module.catala_en.md": FIXTURE,
                "src/fixture/tests/test_fixture.catala_en.md": "> Module Test_fixture\n",
            },
        )
        self.module = generate_symbol_index.parse_module(
            self.root / "src/fixture/fixture_module.catala_en.md", self.root
        )

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def test_nombre_ruta_y_dependencias(self) -> None:
        self.assertEqual(self.module.name, "Fixture_module")
        self.assertEqual(self.module.path, "src/fixture/fixture_module.catala_en.md")
        self.assertEqual(self.module.uses, ["Fiscal_types"])

    def test_estructura_con_data_y_tipo_optional(self) -> None:
        self.assertEqual([structure.name for structure in self.module.structures], ["Bracket"])
        self.assertEqual(
            self.module.structures[0].data,
            [
                generate_symbol_index.Field_("floor_amount", "money"),
                generate_symbol_index.Field_("width", "optional of money"),
            ],
        )

    def test_enumeracion_con_variantes_con_y_sin_contenido(self) -> None:
        enumeration = self.module.enumerations[0]
        self.assertEqual(enumeration.name, "Kind")
        self.assertEqual(
            enumeration.variants,
            [
                generate_symbol_index.Variant("First", None),
                generate_symbol_index.Variant("Second", "Bracket"),
                generate_symbol_index.Variant("Third", None),
            ],
        )

    def test_scope_con_entradas_internos_salidas_y_subscopes(self) -> None:
        alpha = next(scope for scope in self.module.scopes if scope.name == "Alpha")
        self.assertEqual([item.name for item in alpha.inputs], ["base_amount"])
        self.assertEqual([item.name for item in alpha.internals], ["doubled"])
        self.assertEqual([item.name for item in alpha.outputs], ["result"])
        self.assertEqual(
            alpha.subscopes,
            [generate_symbol_index.Field_("sub_age", "Fiscal_types.CompletedAge")],
        )

    def test_scope_con_nombre_cualificado(self) -> None:
        self.assertIn("Outer.Inner", [scope.name for scope in self.module.scopes])

    def test_los_directorios_de_tests_quedan_excluidos(self) -> None:
        paths = [path.relative_to(self.root).as_posix() for path in generate_symbol_index.source_files(self.root)]
        self.assertEqual(paths, ["src/fixture/fixture_module.catala_en.md"])

    def test_subscope_con_palabra_de_visibilidad(self) -> None:
        inner = next(scope for scope in self.module.scopes if scope.name == "Outer.Inner")
        self.assertEqual(
            inner.subscopes,
            [generate_symbol_index.Field_("echoed_age", "Fiscal_types.CompletedAge")],
        )
        self.assertEqual([item.name for item in inner.outputs], ["echoed"])

    def test_los_comentarios_del_bloque_no_son_campos(self) -> None:
        names = {
            item.name
            for scope in self.module.scopes
            for item in scope.inputs + scope.internals + scope.outputs + scope.subscopes
        }
        self.assertFalse(any(name.startswith(("Un", "Un_comentario")) for name in names))


class ModuleNameTest(unittest.TestCase):
    def test_sin_cabecera_usa_el_tallo_del_fichero(self) -> None:
        path = Path("src/core/tax_period.catala_en.md")
        self.assertEqual(generate_symbol_index.module_name("# Sin cabecera\n", path), "tax_period")


class RenderIndexTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        build_repo(self.root, modules={"src/fixture/fixture_module.catala_en.md": FIXTURE})

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def test_incluye_contadores_y_simbolos(self) -> None:
        rendered = generate_symbol_index.build_index_text(self.root)
        self.assertIn("| Módulos | 1 |", rendered)
        self.assertIn("| Scopes | 2 |", rendered)
        self.assertIn("| Estructuras | 1 |", rendered)
        self.assertIn("| Enumeraciones | 1 |", rendered)
        self.assertIn("`Second` (Bracket)", rendered)
        self.assertIn("(scope `Fiscal_types.CompletedAge`)", rendered)
        self.assertIn("| `Bracket` | structure | `Fixture_module` |", rendered)

    def test_es_determinista(self) -> None:
        first = generate_symbol_index.build_index_text(self.root)
        second = generate_symbol_index.build_index_text(self.root)
        self.assertEqual(first, second)

    def test_ordena_modulos_por_ruta_y_simbolos_por_nombre(self) -> None:
        build_repo(
            self.root,
            modules={
                "src/aaa/aaa_module.catala_en.md": "> Module Zulu\n\n```catala-metadata\n"
                "declaration scope Zeta:\n  output value content money\n```\n",
            },
        )
        rendered = generate_symbol_index.build_index_text(self.root)
        self.assertLess(rendered.index("### `Zulu`"), rendered.index("### `Fixture_module`"))
        self.assertIn("| `Alpha` | scope |", rendered)
        self.assertLess(rendered.index("| `Alpha` | scope |"), rendered.index("| `Bracket` | structure |"))


class RunTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        build_repo(self.root, modules={"src/fixture/fixture_module.catala_en.md": FIXTURE})
        self.index_path = self.root / "docs" / "SYMBOLS_INDEX.md"

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def test_escribe_el_indice_y_check_pasa(self) -> None:
        self.assertEqual(generate_symbol_index.run(self.root), [])
        self.assertTrue(self.index_path.is_file())
        self.assertEqual(generate_symbol_index.run(self.root, check=True), [])

    def test_check_falla_si_falta_el_fichero(self) -> None:
        errors = generate_symbol_index.run(self.root, check=True)
        self.assertEqual(len(errors), 1)
        self.assertIn("falta docs/SYMBOLS_INDEX.md", errors[0])

    def test_check_detecta_indice_desactualizado(self) -> None:
        generate_symbol_index.run(self.root)
        self.index_path.write_text(
            self.index_path.read_text(encoding="utf-8").replace("`Alpha`", "`Alpha_viejo`"),
            encoding="utf-8",
        )
        errors = generate_symbol_index.run(self.root, check=True)
        self.assertEqual(len(errors), 1)
        self.assertIn("desactualizado", errors[0])
        self.assertIn("primera diferencia en la línea", errors[0])

    def test_check_no_escribe(self) -> None:
        self.assertEqual(len(generate_symbol_index.run(self.root, check=True)), 1)
        self.assertFalse(self.index_path.exists())

    def test_main_devuelve_codigos_de_salida(self) -> None:
        self.assertEqual(generate_symbol_index.main(["--root", str(self.root)]), 0)
        self.assertEqual(generate_symbol_index.main(["--root", str(self.root), "--check"]), 0)
        self.index_path.unlink()
        self.assertEqual(generate_symbol_index.main(["--root", str(self.root), "--check"]), 1)


SKELETON_MARK = "Esqueleto creado por el Integrador"


def _is_skeleton(path) -> bool:
    """Esqueleto de la Oleada 2 cuya spec congelada aún va en un bloque `text` (sin símbolos)."""
    text = path.read_text(encoding="utf-8")
    return SKELETON_MARK in text and "```text" in text


class RealRepositoryTest(unittest.TestCase):
    """Invariantes sobre el checkout real: el índice versionado cubre todos los módulos.

    Los esqueletos de la Oleada 2 que guardan la `catala-metadata` congelada en un bloque `text`
    (porque declaran sub-scopes que solo la implementación puede alimentar) no declaran símbolos
    todavía: se excluyen hasta que el Coder pega la spec en su bloque `catala-metadata`.
    """

    def test_el_indice_versionado_esta_actualizado(self) -> None:
        self.assertEqual(generate_symbol_index.run(REPO_ROOT, check=True), [])

    def test_todas_las_declaraciones_de_src_se_indexan(self) -> None:
        modules = generate_symbol_index.collect_modules(REPO_ROOT)
        paths = generate_symbol_index.source_files(REPO_ROOT)
        self.assertGreaterEqual(len(modules), 22)
        self.assertEqual(len(modules), len(paths))
        for path, module in zip(paths, modules):
            if _is_skeleton(path):
                continue
            text = path.read_text(encoding="utf-8")
            declared = sum(
                1
                for line in text.splitlines()
                if line.startswith(("declaration scope ", "declaration structure ", "declaration enumeration "))
            )
            indexed = len(module.scopes) + len(module.structures) + len(module.enumerations)
            self.assertEqual(indexed, declared, f"{module.path}: declaraciones sin indexar")

    def test_ningun_modulo_queda_sin_simbolos(self) -> None:
        for path, module in zip(
            generate_symbol_index.source_files(REPO_ROOT),
            generate_symbol_index.collect_modules(REPO_ROOT),
        ):
            if _is_skeleton(path):
                continue
            self.assertTrue(
                module.scopes or module.structures or module.enumerations,
                f"{module.path} no declara ningún símbolo",
            )

    def test_todos_los_campos_de_src_se_indexan(self) -> None:
        """Ningún `input`/`internal`/`output`/`data` ni sub-`scope` se queda por el camino."""
        field_line = re.compile(r"^  (?:input|internal|output|data) ")
        subscope_line = re.compile(r"^  (?:(?:input|internal|output) )?[A-Za-z0-9_]+ scope ")
        for path, module in zip(
            generate_symbol_index.source_files(REPO_ROOT),
            generate_symbol_index.collect_modules(REPO_ROOT),
        ):
            if _is_skeleton(path):
                continue
            declared = sum(
                1
                for line in path.read_text(encoding="utf-8").splitlines()
                if field_line.match(line) or subscope_line.match(line)
            )
            indexed = sum(
                len(scope.inputs) + len(scope.internals) + len(scope.outputs) + len(scope.subscopes)
                for scope in module.scopes
            ) + sum(len(structure.data) for structure in module.structures)
            self.assertEqual(indexed, declared, f"{module.path}: campos sin indexar")


if __name__ == "__main__":
    unittest.main()
