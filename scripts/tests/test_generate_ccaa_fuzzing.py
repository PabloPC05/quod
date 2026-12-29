"""Tests de `scripts/generate_ccaa_fuzzing.py` (generador del fuzzing autonómico)."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import generate_ccaa_fuzzing  # noqa: E402
import wire_wave2  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]

FISCAL_TYPES = """> Module Fiscal_types

# Tipos fiscales compartidos

```catala-metadata
declaration enumeration FilingMode:
  -- Individual
  -- Joint

declaration enumeration DisabilityLevel:
  -- NoDisability
  -- Between33And65
  -- AtLeast65
```
"""

GALICIA_TEST = """> Module Galicia_test
> Using Fiscal_types

# Módulo de prueba

```catala-metadata
declaration enumeration LocalCategory:
  -- General
  -- Special

declaration structure LocalExpense:
  data amount content money
  data days content integer

declaration scope LocalDeduction:
  input birth_date content date
  input amount content money
  input rate content decimal
  input filing_mode content Fiscal_types.FilingMode
  input disability_level content Fiscal_types.DisabilityLevel
  input category content LocalCategory
  input expenses content list of LocalExpense
  input anticipo content optional of decimal
  input requirements_met content boolean
  input taxpayers_sharing_deduction content integer
  output local_deduction content money
  output regional_gross_tax content money
  output regional_allowance_adjustment content money
  output local_average_tax_rate content decimal

declaration scope UnknownDeduction:
  input weird content SomethingUnknown
  output unknown_result content money
```

## Implementación

```catala
scope LocalDeduction:
  definition local_deduction equals
    amount
  definition regional_gross_tax equals
    $0
  definition regional_allowance_adjustment equals
    $0
  definition local_average_tax_rate equals
    0.0

scope UnknownDeduction:
  definition unknown_result equals
    $0
```

Texto de prosa del módulo, sin texto legal copiado.
"""

# Esqueleto de `wire_wave2.py`: solo la `catala-metadata` congelada, sin implementación.
GALICIA_SKELETON = """> Module Galicia_skeleton

```catala-metadata
declaration scope SkeletonDeduction:
  input amount content money
  output skeleton_deduction content money
```
"""

BACKLOG = {
    "ccaa": "galicia",
    "wave": 2,
    "tickets": [
        {
            "id": "W2-GA-99",
            "module_name": "Galicia_test",
            "boundary_thresholds": ["$0", "$280.00", "$1,298.35", "9 %", "11,65 %", "En adelante"],
            "edge_classes": ["negative_money", "zero_divisor", "boundary_dates"],
        }
    ],
}


def build_repo(root: Path) -> None:
    """Repo mínimo: un tipo compartido, un módulo autonómico y el fragmento del Planner."""
    core = root / "src" / "core" / "fiscal_types.catala_en.md"
    core.parent.mkdir(parents=True, exist_ok=True)
    core.write_text(FISCAL_TYPES, encoding="utf-8")
    module = root / "src" / "ccaa" / "2026" / "galicia" / "galicia_test.catala_en.md"
    module.parent.mkdir(parents=True, exist_ok=True)
    module.write_text(GALICIA_TEST, encoding="utf-8")
    skeleton = root / "src" / "ccaa" / "2026" / "galicia" / "galicia_skeleton.catala_en.md"
    skeleton.write_text(GALICIA_SKELETON, encoding="utf-8")
    backlog = root / "docs" / "wave2_backlog"
    backlog.mkdir(parents=True, exist_ok=True)
    (backlog / "galicia.json").write_text(json.dumps(BACKLOG), encoding="utf-8")
    (backlog / "schema.json").write_text(json.dumps({"title": "esquema"}), encoding="utf-8")


# Fragmento estatal (Oleada 4): módulo en `src/lis/2026/`, normas por id y sin `ccaa`.
LIS_TEST = """> Module Lis_value_corrections

# Módulo de prueba

```catala-metadata
declaration scope LisStraightLineDepreciation:
  input asset_value content money
  input asset_class content LisDepreciationAssetClass
  output maximum_linear_depreciation content money
  output annual_depreciation_deduction content money

declaration enumeration LisDepreciationAssetClass:
  -- Furniture
  -- Machinery
```

## Implementación

```catala
scope LisStraightLineDepreciation:
  definition maximum_linear_depreciation equals
    asset_value * 0.10
  definition annual_depreciation_deduction equals
    $0
```
"""

STATE_BACKLOG = {
    "wave": "4",
    "tax": "IS",
    "identifier": "sociedades",
    "source_norm": "LIS_27_2014",
    "norm_ids": ["LIS_27_2014"],
    "tickets": [
        {
            "id": "W4-IS-01",
            "module_name": "Lis_value_corrections",
            "target_file": "src/lis/2026/lis_value_corrections.catala_en.md",
            "test_file": "src/lis/tests/test_lis_value_corrections.catala_en.md",
            "oracle_test_file": "src/lis/tests/test_lis_value_corrections_oracle.catala_en.md",
            "boundary_thresholds": ["$0", "$300.00", "11 %"],
            "edge_classes": ["negative_money", "zero_divisor"],
        }
    ],
}


def build_state_repo(root: Path) -> None:
    """Repo mínimo con un módulo estatal y su fragmento en `docs/wave4_backlog/`."""
    build_repo(root)
    module = root / "src" / "lis" / "2026" / "lis_value_corrections.catala_en.md"
    module.parent.mkdir(parents=True, exist_ok=True)
    module.write_text(LIS_TEST, encoding="utf-8")
    directory = root / "docs" / "wave4_backlog"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "sociedades.json").write_text(json.dumps(STATE_BACKLOG), encoding="utf-8")


# Fragmento estatal mixto (`isd_donaciones`, Oleada 5): el impuesto es estatal, pero los tickets
# `W5-ISD-GA-*` son módulos autonómicos que viven en `src/ccaa/2026/galicia/`. El primer ticket del
# fragmento es el estatal, que es el orden que hacía que todo el fichero se importara de `isd_2026`.
ISD_STATE_TEST = """> Module Isd_state_tariff_and_tax

# Módulo de prueba

```catala-metadata
declaration scope IsdStateTariff:
  input taxable_base content money
  output tariff_deduction content money
```

## Implementación

```catala
scope IsdStateTariff:
  definition tariff_deduction equals
    taxable_base * 0.20
```
"""

GALICIA_ISD_TEST = """> Module Galicia_isd_tariff

# Módulo de prueba

```catala-metadata
declaration scope GaliciaIsdTariff:
  input taxable_base content money
  output galicia_isd_tariff_deduction content money
```

## Implementación

```catala
scope GaliciaIsdTariff:
  definition galicia_isd_tariff_deduction equals
    taxable_base * 0.05
```
"""

MIXED_STATE_BACKLOG = {
    "wave": "5",
    "tax": "ISD",
    "identifier": "isd_donaciones",
    "source_norm": "ISD_29_1987",
    "norm_ids": ["ISD_29_1987"],
    "tickets": [
        {
            "id": "W5-ISD-05",
            "module_name": "Isd_state_tariff_and_tax",
            "target_file": "src/isd/2026/isd_state_tariff_and_tax.catala_en.md",
            "boundary_thresholds": ["$0", "$402,678.11"],
            "edge_classes": ["negative_money"],
        },
        {
            "id": "W5-ISD-GA-05",
            "module_name": "Galicia_isd_tariff",
            "target_file": "src/ccaa/2026/galicia/galicia_isd_tariff.catala_en.md",
            "boundary_thresholds": ["$0", "$300,000.00", "7,65 %"],
            "edge_classes": ["negative_money", "empty_and_singleton_list"],
        },
    ],
}


def build_mixed_state_repo(root: Path) -> None:
    """Repo con el fragmento `isd_donaciones`: un ticket estatal y otro autonómico."""
    build_repo(root)
    state = root / "src" / "isd" / "2026" / "isd_state_tariff_and_tax.catala_en.md"
    state.parent.mkdir(parents=True, exist_ok=True)
    state.write_text(ISD_STATE_TEST, encoding="utf-8")
    galicia = root / "src" / "ccaa" / "2026" / "galicia" / "galicia_isd_tariff.catala_en.md"
    galicia.parent.mkdir(parents=True, exist_ok=True)
    galicia.write_text(GALICIA_ISD_TEST, encoding="utf-8")
    directory = root / "docs" / "wave5_backlog"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "isd_donaciones.json").write_text(
        json.dumps(MIXED_STATE_BACKLOG), encoding="utf-8"
    )


class ThresholdParsingTest(unittest.TestCase):
    """Los umbrales del Planner vienen en los dos formatos: importes ingleses y tipos españoles."""

    def test_importes_en_formato_ingles(self) -> None:
        self.assertEqual(generate_ccaa_fuzzing.parse_money_threshold("$0"), 0)
        self.assertEqual(generate_ccaa_fuzzing.parse_money_threshold("$12,985.35"), 1_298_535)
        self.assertEqual(generate_ccaa_fuzzing.parse_money_threshold("$280"), 28_000)

    def test_importes_en_formato_espanol(self) -> None:
        self.assertEqual(generate_ccaa_fuzzing.parse_money_threshold("$12.985,35"), 1_298_535)
        self.assertEqual(generate_ccaa_fuzzing.parse_money_threshold("$1.980,00"), 198_000)
        # Un `$3.000` sin decimales es separador de millar, no 3,00 euros.
        self.assertEqual(generate_ccaa_fuzzing.parse_money_threshold("$3.000"), 300_000)

    def test_tipos_porcentuales(self) -> None:
        self.assertEqual(generate_ccaa_fuzzing.parse_rate_threshold("9 %"), (9, 100))
        self.assertEqual(generate_ccaa_fuzzing.parse_rate_threshold("11,65 %"), (1165, 10_000))
        self.assertEqual(generate_ccaa_fuzzing.parse_rate_threshold("9,5 %"), (95, 1_000))
        self.assertEqual(generate_ccaa_fuzzing.parse_rate_threshold("9.5 %"), (95, 1_000))

    def test_lo_que_no_es_una_frontera_no_se_parsea(self) -> None:
        self.assertIsNone(generate_ccaa_fuzzing.parse_money_threshold("En adelante"))
        self.assertIsNone(generate_ccaa_fuzzing.parse_money_threshold("9 %"))
        self.assertIsNone(generate_ccaa_fuzzing.parse_rate_threshold("$280"))

    def test_snake_convierte_el_nombre_publicado_por_clerk(self) -> None:
        self.assertEqual(generate_ccaa_fuzzing.snake("GaliciaGrossTax"), "galicia_gross_tax")
        self.assertEqual(generate_ccaa_fuzzing.snake("Madrid"), "madrid")


class BacklogTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_repo(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_lee_fronteras_y_edge_classes_por_modulo(self) -> None:
        boundaries = generate_ccaa_fuzzing.load_backlog(self.root)
        self.assertEqual(sorted(boundaries), ["Galicia_test"])
        module = boundaries["Galicia_test"]
        self.assertEqual(module.money_cents, (0, 28_000, 129_835))
        self.assertEqual(module.rates, ((9, 100), (1165, 10_000)))
        self.assertIn("zero_divisor", module.edge_classes)

    def test_el_esquema_del_backlog_se_ignora(self) -> None:
        self.assertNotIn("schema", generate_ccaa_fuzzing.load_backlog(self.root))

    def test_sin_fragmentos_devuelve_vacio(self) -> None:
        vacio = self.root / "docs" / "wave2_backlog"
        for path in vacio.glob("*.json"):
            path.unlink()
        self.assertEqual(generate_ccaa_fuzzing.load_backlog(self.root), {})


class GenerationTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_repo(self.root)
        self.source, self.summary = generate_ccaa_fuzzing.generate(self.root, ccaa=["galicia"])

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_genera_un_test_por_scope_sorteable(self) -> None:
        self.assertEqual(self.summary["tests"], 1)
        self.assertIn("def test_galicia_test_local_deduction(inputs):", self.source)
        self.assertNotIn("def test_galicia_test_unknown_deduction", self.source)

    def test_el_scope_con_un_tipo_sin_resolver_se_omite_con_su_motivo(self) -> None:
        self.assertEqual(len(self.summary["omitidos"]), 1)
        self.assertIn("Galicia_test.UnknownDeduction", self.summary["omitidos"][0])
        self.assertIn("SomethingUnknown", self.summary["omitidos"][0])

    def test_compila(self) -> None:
        compile(self.source, "<generado>", "exec")

    def test_omite_los_modulos_sin_implementacion(self) -> None:
        self.assertEqual(self.summary["esqueletos"], ["Galicia_skeleton"])
        self.assertNotIn("test_galicia_skeleton", self.source)

    def test_include_skeletons_genera_tambien_los_esqueletos(self) -> None:
        source, summary = generate_ccaa_fuzzing.generate(
            self.root, ccaa=["galicia"], include_skeletons=True
        )
        self.assertEqual(summary["esqueletos"], [])
        self.assertIn("def test_galicia_skeleton_skeleton_deduction(inputs):", source)

    def test_detecta_los_scopes_implementados_frente_a_los_declarados(self) -> None:
        registry = generate_ccaa_fuzzing.Registry.build(self.root)
        module = registry.module("Galicia_test")
        self.assertEqual(
            generate_ccaa_fuzzing.implemented_scopes(self.root, module),
            {"LocalDeduction", "UnknownDeduction"},
        )
        skeleton = registry.module("Galicia_skeleton")
        self.assertEqual(generate_ccaa_fuzzing.implemented_scopes(self.root, skeleton), set())

    def test_las_entradas_llevan_el_sufijo_in_que_anade_clerk(self) -> None:
        self.assertIn("birth_date_in=boundary_date()", self.source)
        self.assertIn("expenses_in=st.lists(", self.source)
        self.assertFalse(
            [
                line
                for line in self.source.splitlines()
                if line.strip().startswith("birth_date=")
            ],
            "los campos de `<Scope>In` se llaman `<entrada>_in`",
        )

    def test_los_campos_de_las_estructuras_conservan_su_nombre(self) -> None:
        self.assertIn("amount=signed_money(extra)", self.source)
        self.assertIn("days=bounded_integer()", self.source)

    def test_las_fronteras_del_ticket_van_en_la_constante_del_modulo(self) -> None:
        self.assertIn("GALICIA_TEST_MONEY = (0, 28000, 129835)", self.source)
        self.assertIn("Decimal(9, 100)", self.source)
        self.assertIn("Decimal(1165, 10000)", self.source)

    def test_las_estrategias_universales_estan_presentes(self) -> None:
        self.assertIn("anticipo_in=st.one_of(st.none(), fraction(rates)).map(Option)", self.source)
        self.assertIn("category_in=enum_of(Galicia_test.LocalCategory)", self.source)
        self.assertIn("filing_mode_in=enum_of(Fiscal_types.FilingMode)", self.source)
        self.assertIn("requirements_met_in=st.booleans().map(Bool)", self.source)
        self.assertIn("taxpayers_sharing_deduction_in=bounded_integer()", self.source)

    def test_las_estrategias_cubren_las_cuatro_fronteras_de_cada_tipo(self) -> None:
        # money con signo, integer con `-1`, decimal mayor que 1 y fechas frontera.
        self.assertIn("def signed_money(extra=(), max_cents=50_000_000):", self.source)
        self.assertIn("Money(-max_cents + offset)", self.source)
        # Las fronteras van envueltas en el tipo del runtime: un céntimo «pelado» hace
        # saltar `UncomparableValues` al compararlo con el `Money('0.00')` de un módulo.
        self.assertIn("tuple(Money(value) for value in thresholds)", self.source)
        self.assertIn("tuple(Integer(value) for value in INTEGER_THRESHOLDS)", self.source)
        self.assertIn("INTEGER_THRESHOLDS = (\n    -1, 0, 1, 2, 3,", self.source)
        self.assertIn("Decimal(3, 2)", self.source)
        self.assertIn("Date((2024, 2, 29))", self.source)
        self.assertIn("Date((2026, 12, 31))", self.source)
        self.assertIn("Date((2026, 1, 1))", self.source)

    def test_aserta_la_no_negatividad_de_las_salidas_en_cuota(self) -> None:
        self.assertIn("assert int(result.local_deduction) >= 0", self.source)
        self.assertIn("assert int(result.regional_gross_tax) >= 0", self.source)

    def test_no_aserta_la_no_negatividad_de_un_ajuste_con_signo(self) -> None:
        self.assertNotIn("assert int(result.regional_allowance_adjustment) >= 0", self.source)
        self.assertIn("es un ajuste con signo: puede ser negativo", self.source)

    def test_no_captura_excepciones_del_runtime(self) -> None:
        self.assertNotIn("except Conflict", self.source)
        self.assertNotIn("except DivisionByZero", self.source)
        self.assertIn("result = Galicia_test.local_deduction(inputs)", self.source)

    def test_la_dos_veces_el_mismo_resultado(self) -> None:
        otra, _summary = generate_ccaa_fuzzing.generate(self.root, ccaa=["galicia"])
        self.assertEqual(otra, self.source)

    def test_el_fichero_generado_no_se_salta_si_falta_el_artefacto(self) -> None:
        """Regresión: un fichero saltado deja la puerta de fuzz en verde sin fuzzear.

        La cola mide el `fuzz` con el código de salida de `pytest`, y un módulo saltado no
        cuenta como test fallido: con el artefacto ausente la recogida tiene que fallar.
        """
        self.assertNotIn("allow_module_level", self.source)
        self.assertNotIn("pytest.skip(", self.source)
        self.assertIn('_missing = _bridge.missing_artifacts(("ccaa_2026",))', self.source)
        self.assertIn("if _missing:", self.source)
        self.assertIn("raise RuntimeError(", self.source)

    def test_el_fichero_generado_registra_solo_su_paquete(self) -> None:
        """No se piden los paquetes de las otras oleadas: `ensure` es del paquete del fichero."""
        self.assertIn('_bridge.ensure("ccaa_2026")', self.source)
        self.assertFalse("_bridge.bootstrap()" in self.source)
        self.assertLess(
            self.source.index('_bridge.ensure("ccaa_2026")'),
            self.source.index("from catala_runtime import"),
            "el runtime tiene que estar en `sys.path` antes de importarlo",
        )

    def test_lista_los_scopes_implementados(self) -> None:
        lineas = "\n".join(generate_ccaa_fuzzing.list_modules(self.root, ccaa=["galicia"]))
        self.assertIn("Galicia_test.LocalDeduction", lineas)
        self.assertIn("birth_date: date", lineas)


GALICIA_SCALE_TEST = """> Module Galicia_scale

# Módulo de prueba de la cuota íntegra autonómica

```catala-metadata
declaration scope GaliciaMinimumAllocation:
  input general_taxable_base content money
  input savings_taxable_base content money
  input regional_personal_and_family_allowance content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope GaliciaGeneralScale:
  input general_taxable_base content money
  input regional_personal_and_family_allowance content money
  input regional_minimum_in_general_base content money
  input food_annuities_to_children content money
  output regional_general_gross_tax content money
```

## Implementación

```catala
scope GaliciaMinimumAllocation:
  definition regional_minimum_in_general_base equals
    Money.min of regional_personal_and_family_allowance,
      (Money.max of $0, general_taxable_base)
  definition regional_minimum_in_savings_base equals
    Money.max of $0,
      (Money.min of
        (regional_personal_and_family_allowance - regional_minimum_in_general_base),
        savings_taxable_base)

scope GaliciaGeneralScale:
  definition regional_general_gross_tax equals
    $0
```
"""

GALICIA_MINIMUM_TEST = """> Module Galicia_minimum

# Módulo de prueba del mínimo personal y familiar autonómico

```catala-metadata
declaration scope GaliciaPersonalAndFamilyAllowance:
  input regional_ascendants_allowance content money
  input regional_descendants_allowance content money
  output regional_personal_and_family_allowance content money
```

## Implementación

```catala
scope GaliciaPersonalAndFamilyAllowance:
  definition regional_personal_and_family_allowance equals
    regional_ascendants_allowance + regional_descendants_allowance
```
"""


def build_quota_repo(root: Path) -> None:
    """Repo mínimo con un módulo de escala y otro de mínimo, como los de la Oleada 2."""
    build_repo(root)
    directory = root / "src" / "ccaa" / "2026" / "galicia"
    (directory / "galicia_scale.catala_en.md").write_text(GALICIA_SCALE_TEST, encoding="utf-8")
    (directory / "galicia_minimum.catala_en.md").write_text(
        GALICIA_MINIMUM_TEST, encoding="utf-8"
    )


class InputContractTest(unittest.TestCase):
    """El sorteo respeta las precondiciones del llamador de la cuota íntegra autonómica.

    ADR 003 §4.4: la parte del mínimo del art. 56.2 y las cuantías del mínimo de los arts. 57 a
    60 las publica otro *scope* del modelo. Sortearlas como datos libres produce combinaciones
    que ningún llamador puede construir y la invariante de no negatividad las acusa como fallo
    del módulo. Lo que se acota es la entrada: las aserciones siguen todas.
    """

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_quota_repo(self.root)
        self.source, self.summary = generate_ccaa_fuzzing.generate(self.root, ccaa=["galicia"])

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_las_cuotas_y_los_minimos_se_sortean_en_su_dominio(self) -> None:
        self.assertIn("regional_personal_and_family_allowance = draw(money(extra))", self.source)
        self.assertIn("regional_descendants_allowance_in=money(extra)", self.source)
        self.assertNotIn("regional_descendants_allowance_in=signed_money(extra)", self.source)

    def test_la_parte_del_minimo_va_en_el_rango_que_publica_el_reparto(self) -> None:
        self.assertIn(
            "regional_minimum_in_general_base = draw(money_up_to(general_taxable_base, extra))",
            self.source,
        )
        self.assertLess(
            self.source.index("general_taxable_base = draw("),
            self.source.index("regional_minimum_in_general_base = draw("),
            "la base se sortea antes que el importe que acota",
        )

    def test_las_asercciones_de_no_negatividad_siguen_en_su_sitio(self) -> None:
        # La aserción no se retira ni se relaja: el contrato acota la entrada, no el resultado.
        self.assertIn("assert int(result.regional_general_gross_tax) >= 0", self.source)
        self.assertIn("assert int(result.regional_personal_and_family_allowance) >= 0", self.source)

    def test_el_reparto_del_minimo_conserva_el_sorteo_con_signo(self) -> None:
        # `*MinimumAllocation` acota el mínimo a la parte positiva de cada base (ADR 003 §4.1):
        # la entrada negativa sigue siendo legítima y ese recorte se sigue fuzzeando.
        allocation = self.source[self.source.index("def _galicia_scale_galicia_minimum_allocation_in") :]
        self.assertIn("regional_personal_and_family_allowance_in=signed_money(extra)", allocation)
        self.assertIn("general_taxable_base_in=signed_money(extra)", allocation)

    def test_el_contrato_se_documenta_en_el_test_y_en_el_resumen(self) -> None:
        self.assertIn("Precondiciones del llamador que respeta el sorteo (ADR 003 §4.4)", self.source)
        self.assertIn("entrada, nunca el resultado.", self.source)
        self.assertIn(
            "Galicia_scale.GaliciaGeneralScale: regional_minimum_in_general_base "
            "([0, max(0, general_taxable_base)])",
            self.summary["contratos"],
        )

    def test_un_importe_sin_regla_sale_en_la_auditoria(self) -> None:
        module = self.root / "src" / "ccaa" / "2026" / "galicia" / "galicia_scale.catala_en.md"
        module.write_text(
            GALICIA_SCALE_TEST.replace(
                "  input food_annuities_to_children content money",
                "  input food_annuities_to_children content money\n"
                "  input unexplained_amount content money",
            ),
            encoding="utf-8",
        )
        self.assertEqual(
            generate_ccaa_fuzzing.unclassified_money_inputs(self.root),
            ["Galicia_scale.GaliciaGeneralScale: unexplained_amount"],
        )


class CliTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_repo(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_escribe_el_fichero_pedido(self) -> None:
        out = self.root / "generated" / "test_galicia.py"
        with contextlib.redirect_stderr(io.StringIO()):
            code = generate_ccaa_fuzzing.main(
                ["--root", str(self.root), "--ccaa", "galicia", "--out", str(out)]
            )
        self.assertEqual(code, 0)
        texto = out.read_text(encoding="utf-8")
        self.assertIn("def test_galicia_test_local_deduction(inputs):", texto)
        compile(texto, str(out), "exec")

    def test_sin_modulos_que_generar_falla(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            code = generate_ccaa_fuzzing.main(
                ["--root", str(self.root), "--ccaa", "madrid"]
            )
        self.assertEqual(code, 1)

    def test_list_no_genera(self) -> None:
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = generate_ccaa_fuzzing.main(["--root", str(self.root), "--list"])
        self.assertEqual(code, 0)
        self.assertIn("Galicia_test.LocalDeduction", buffer.getvalue())


class RepositorioActualTest(unittest.TestCase):
    """El generador tiene que cubrir toda la capa autonómica implementada del repo."""

    def test_genera_la_capa_autonomica_implementada_sin_omitir_scopes(self) -> None:
        source, summary = generate_ccaa_fuzzing.generate(REPO_ROOT)
        self.assertEqual(summary["omitidos"], [], "ningún tipo de la capa autonómica sin resolver")
        self.assertGreaterEqual(summary["tests"], 40, "un test por scope implementado")
        self.assertEqual(summary["tests"], len(summary["scopes"]))
        compile(source, "<generado>", "exec")

    def test_ningun_importe_de_cuota_queda_sin_clasificar(self) -> None:
        # Puerta contra el agujero silencioso: un importe monetario nuevo en un *scope* de cuota
        # que no sea cuota, mínimo, parte del mínimo ni esté declarado con signo deja de sortearse
        # con signo sin que nadie lo decida. Falla aquí y no en el fuzzing de una comunidad.
        self.assertEqual(generate_ccaa_fuzzing.unclassified_money_inputs(REPO_ROOT), [])

    def test_dominios_de_las_entradas_forales_de_cuota(self) -> None:
        source, _summary = generate_ccaa_fuzzing.generate(
            REPO_ROOT,
            modules=[
                "Alava_scale", "Bizkaia_scale", "Bizkaia_tax_liability",
                "Navarre_scale", "Navarre_tax_liability",
            ],
        )
        self.assertIn("listed_securities_special_levy_in=money(extra)", source)
        self.assertIn("BizkaiaListedSecuritiesSpecialLevy", source)
        for field in (
            "business_gains_in_positive_net_income", "business_loss_offset",
            "business_losses_already_deducted", "alimentary_annuities_to_children",
            "total_deductions", "double_taxation_deduction", "installment_payments",
            "nonresident_tax_paid_on_residence_change", "transparency_and_image_rights_deductions",
            "withholdings_and_payments_on_account",
        ):
            self.assertIn(f"{field}_in=signed_money(extra)", source)

    def test_el_dominio_del_contrato_llega_a_las_comunidades_del_triaje(self) -> None:
        source, summary = generate_ccaa_fuzzing.generate(
            REPO_ROOT, ccaa=["illes_balears", "la_rioja"]
        )
        self.assertIn("money_up_to(general_taxable_base, extra)", source)
        self.assertIn("money_up_to(savings_taxable_base, extra)", source)
        contratos = {line.split(": ")[0] for line in summary["contratos"]}
        self.assertIn(
            "BalearicIslands_scale.BalearicIslandsGeneralScale",
            contratos,
            "el mínimo del art. 56.2 se sortea acotado por la base a la que se aplica",
        )
        self.assertIn("LaRioja_scale.LaRiojaSavingsScale", contratos)

    def test_los_esqueletos_de_la_oleada_2b_no_se_fuzzean(self) -> None:
        # W5-ISD-MD-04 ya está implementado. Reconstruimos su esqueleto desde la spec
        # congelada para probar la exclusión incluso cuando no quedan tickets pendientes.
        fragment = wire_wave2.load_fragment(REPO_ROOT, "isd_donaciones_madrid")
        ticket = next(t for t in fragment["tickets"] if t["id"] == "W5-ISD-MD-04")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ticket["target_file"]
            path.parent.mkdir(parents=True)
            path.write_text(wire_wave2.module_skeleton(ticket, fragment, "madrid"), encoding="utf-8")
            source, summary = generate_ccaa_fuzzing.generate(Path(tmp))
        self.assertIn("Isd_madrid_tariff_and_coefficient", summary["esqueletos"])
        self.assertNotIn("Isd_madrid_tariff_and_coefficient", summary["modulos"])
        self.assertNotIn("def test_isd_madrid_tariff_and_coefficient_", source)

    def test_los_modulos_implementados_de_madrid_y_valencia_se_fuzzean(self) -> None:
        _source, summary = generate_ccaa_fuzzing.generate(REPO_ROOT)
        self.assertNotIn("Isd_madrid_tariff_and_coefficient", summary["esqueletos"])
        self.assertIn("Isd_madrid_tariff_and_coefficient", summary["modulos"])
        self.assertIn("Isd_madrid_tariff_and_coefficient.IsdMadridTariff", summary["scopes"])
        self.assertIn(
            "Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient", summary["scopes"]
        )
        self.assertIn("Valencia_tax_liability", summary["modulos"])
        self.assertIn("Valencia_scale", summary["modulos"])

    def test_cubre_galicia_y_madrid(self) -> None:
        modulos = set(generate_ccaa_fuzzing.generate(REPO_ROOT)[1]["modulos"])
        self.assertIn("Galicia_scale", modulos)
        self.assertIn("Madrid_regional_gross_tax", modulos)


class FragmentoEstatalTest(unittest.TestCase):
    """Un fragmento estatal (`sociedades`) se fuzzea con el mismo generador y otro paquete."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_state_repo(self.root)
        self.source, self.summary = generate_ccaa_fuzzing.generate(self.root, ccaa=["sociedades"])

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_el_fragmento_estatal_se_detecta_por_su_nombre(self) -> None:
        fragment = generate_ccaa_fuzzing.state_fragment(self.root, "sociedades")
        assert fragment is not None
        self.assertEqual(fragment["slug"], "sociedades")
        modules = generate_ccaa_fuzzing.state_modules(
            generate_ccaa_fuzzing.Registry.build(self.root), fragment
        )
        self.assertEqual(generate_ccaa_fuzzing.file_package(modules, "sociedades"), "lis_2026")
        # Una comunidad de la Oleada 2 no es un fragmento estatal, y un nombre suelto tampoco.
        self.assertIsNone(generate_ccaa_fuzzing.state_fragment(self.root, "galicia"))
        self.assertIsNone(generate_ccaa_fuzzing.state_fragment(self.root, "narnia"))

    def test_localiza_el_modulo_por_el_target_file_del_ticket(self) -> None:
        self.assertEqual(self.summary["modulos"], ["Lis_value_corrections"])
        self.assertIn("def test_lis_value_corrections_lis_straight_line_depreciation(inputs):", self.source)

    def test_el_fichero_importa_el_paquete_del_area(self) -> None:
        self.assertIn(
            "Lis_value_corrections = _state_module('lis_2026', 'Lis_value_corrections')",
            self.source,
        )
        self.assertIn("def _state_module(package, name):", self.source)
        self.assertNotIn("_bridge.ccaa_module", self.source)
        compile(self.source, "<generado>", "exec")

    def test_el_fichero_estatal_exige_el_artefacto_de_su_paquete(self) -> None:
        """Un fichero estatal no puede exigir (ni saltarse por) los paquetes de la Oleada 2."""
        self.assertIn('_missing = _bridge.missing_artifacts(("lis_2026",))', self.source)
        self.assertIn('_bridge.ensure("lis_2026")', self.source)
        self.assertNotIn('missing_artifacts(("ccaa_2026"', self.source)
        self.assertNotIn('_bridge.ensure("ccaa_2026")', self.source)
        self.assertNotIn("allow_module_level", self.source)

    def test_state_module_registra_el_runtime_antes_de_importar(self) -> None:
        """Regresión: sin `_bridge.ensure(package)`, `from . import Stdlib_en` falla.

        Los módulos generados de un paquete estatal (`ip_2026`, `lis_2026`, …) importan el
        runtime con imports relativos; `_bridge.ensure` es quien lo registra en el paquete.
        """
        import types

        calls: list[tuple[str, str]] = []
        package = "quod_fake_state_pkg_2026"

        def ensure(name: str) -> None:
            calls.append(("ensure", name))
            pkg = types.ModuleType(name)
            pkg.__path__ = []  # type: ignore[attr-defined]
            mod = types.ModuleType(f"{name}.Ip_fake")
            sys.modules[name] = pkg
            sys.modules[f"{name}.Ip_fake"] = mod

        fake_bridge = types.SimpleNamespace(ensure=ensure)
        namespace: dict = {"_bridge": fake_bridge}
        exec(generate_ccaa_fuzzing.STATE_MODULE_HELPER, namespace)
        try:
            module = namespace["_state_module"](package, "Ip_fake")
        finally:
            sys.modules.pop(package, None)
            sys.modules.pop(f"{package}.Ip_fake", None)
        self.assertEqual(calls, [("ensure", package)])
        self.assertEqual(module.__name__, f"{package}.Ip_fake")
        self.assertIn("_bridge.ensure(package)", self.source)

    def test_las_fronteras_del_ticket_se_saltan_con_mensaje(self) -> None:
        self.assertIn("LIS_VALUE_CORRECTIONS_MONEY = ()", self.source)
        self.assertIn("LIS_VALUE_CORRECTIONS_RATES = ()", self.source)
        self.assertTrue(
            any("fronteras del ticket omitidas" in skip for skip in self.summary["omitidos"]),
            self.summary["omitidos"],
        )

    def test_genera_los_invariantes_genericos_y_no_la_invariante_de_conflicto(self) -> None:
        self.assertIn("invariantes genéricos del ticket estatal", self.source)
        self.assertIn("assert int(result.annual_depreciation_deduction) >= 0", self.source)
        self.assertNotIn("`ConflictError`» del ticket", self.source)

    def test_un_scope_autonomico_se_omite_con_su_motivo(self) -> None:
        module = self.root / "src" / "lis" / "2026" / "lis_value_corrections.catala_en.md"
        module.write_text(
            LIS_TEST.replace(
                "declaration scope LisStraightLineDepreciation:",
                "declaration scope RegionalScale:",
            ).replace(
                "scope LisStraightLineDepreciation:",
                "scope RegionalScale:",
            ),
            encoding="utf-8",
        )
        _source, summary = generate_ccaa_fuzzing.generate(self.root, ccaa=["sociedades"])
        self.assertTrue(
            any("RegionalScale" in skip and "autonómica" in skip for skip in summary["omitidos"]),
            summary["omitidos"],
        )

    def test_el_backlog_estatal_se_lee_con_el_mismo_parser(self) -> None:
        boundaries = generate_ccaa_fuzzing.load_backlog(self.root)
        self.assertEqual(boundaries["Lis_value_corrections"].money_cents, (0, 30_000))
        self.assertEqual(boundaries["Lis_value_corrections"].rates, ((11, 100),))
        self.assertIn("zero_divisor", boundaries["Lis_value_corrections"].edge_classes)

    def test_no_se_mezclan_comunidades_y_fragmentos_estatales(self) -> None:
        with self.assertRaises(ValueError) as error:
            generate_ccaa_fuzzing.generate(self.root, ccaa=["galicia", "sociedades"])
        self.assertIn("mezclar", str(error.exception))

    def test_el_cli_genera_el_fichero_de_una_comunidad_intacto(self) -> None:
        out = self.root / "generated" / "test_galicia.py"
        with contextlib.redirect_stderr(io.StringIO()):
            code = generate_ccaa_fuzzing.main(
                ["--root", str(self.root), "--ccaa", "galicia", "--out", str(out)]
            )
        self.assertEqual(code, 0)
        texto = out.read_text(encoding="utf-8")
        self.assertIn("Galicia_test = _bridge.ccaa_module('Galicia_test')", texto)
        self.assertNotIn("_state_module", texto)

    def test_el_cli_genera_el_fichero_del_fragmento_estatal(self) -> None:
        out = self.root / "generated" / "test_lis.py"
        with contextlib.redirect_stderr(io.StringIO()) as err:
            code = generate_ccaa_fuzzing.main(
                ["--root", str(self.root), "--ccaa", "sociedades", "--out", str(out)]
            )
        self.assertEqual(code, 0, err.getvalue())
        self.assertIn("_state_module('lis_2026'", out.read_text(encoding="utf-8"))

    def test_el_cli_lista_los_scopes_del_fragmento_estatal(self) -> None:
        lineas = "\n".join(generate_ccaa_fuzzing.list_modules(self.root, ccaa=["sociedades"]))
        self.assertIn("Lis_value_corrections.LisStraightLineDepreciation", lineas)
        self.assertIn("asset_class: LisDepreciationAssetClass", lineas)

    def test_sin_modulos_el_fragmento_estatal_falla_como_una_comunidad(self) -> None:
        (self.root / "src" / "lis" / "2026" / "lis_value_corrections.catala_en.md").unlink()
        with contextlib.redirect_stderr(io.StringIO()):
            code = generate_ccaa_fuzzing.main(
                ["--root", str(self.root), "--ccaa", "sociedades", "--out", str(self.root / "x.py")]
            )
        self.assertEqual(code, 1)


class EnumOfTest(unittest.TestCase):
    """Regresión: `enum_of` con una variante cuyo contenido es otra enumeración.

    `st.sampled_from` sobre una lista que mezclaba valores y estrategias devolvía la estrategia
    sin sortear (`'SampledFromStrategy' object has no attribute 'code'` en `W5-IP-02:fuzz`).
    Se ejecuta el `enum_of` que emite el generador con una `st` mínima, sin `hypothesis`.
    """

    @staticmethod
    def _enum_of():
        import enum
        import types

        header = generate_ccaa_fuzzing.HEADER
        start = header.index("def enum_of(")
        end = header.find("\n\n\n", start)
        source = header[start : end if end != -1 else len(header)].replace("{{}}", "{}")

        class Strategy:
            def __init__(self, sample):
                self.sample = sample

            def map(self, fn):
                return Strategy(lambda: fn(self.sample()))

        class OneOf(Strategy):
            def __init__(self, variants):
                self.variants = list(variants)
                super().__init__(lambda: self.variants[-1].sample())

        class SampledFrom(Strategy):
            # Como `hypothesis`: devuelve los elementos tal cual, sin sortearlos.
            def __init__(self, values):
                self.variants = list(values)
                super().__init__(lambda: self.variants[-1])

        fake_st = types.SimpleNamespace(
            just=lambda value: Strategy(lambda: value),
            one_of=OneOf,
            sampled_from=SampledFrom,
        )

        class Unit:
            pass

        def make_enum(name, labels):
            code = enum.Enum("Code", labels)

            class Generated:
                Code = code

                def __init__(self, c, payload):
                    self.code, self.payload = c, payload

            Generated.__name__ = name
            return Generated

        namespace = {"st": fake_st, "Unit": Unit}
        exec(source, namespace)
        return namespace["enum_of"], make_enum, Strategy

    def test_variantes_con_contenido_enumerado_se_sortean(self) -> None:
        enum_of, make_enum, Strategy = self._enum_of()
        inner = make_enum("Inner", ["A", "B"])
        outer = make_enum("Outer", ["Plain", "Nested"])
        variants = enum_of(outer, {"Code.Nested": enum_of(inner)}).variants
        self.assertEqual(len(variants), 2)
        for variant in variants:
            self.assertIsInstance(variant, Strategy)
        nested = variants[1].sample()
        self.assertIsInstance(nested, outer)
        # El contenido es el valor sorteado de la enumeración interior, no una estrategia.
        self.assertIsInstance(nested.payload, inner)


class FragmentoEstatalMixtoTest(unittest.TestCase):
    """Un fragmento estatal con tickets autonómicos: cada módulo va a su paquete.

    `docs/wave5_backlog/isd_donaciones.json` mezcla los tickets estatales del ISD (`src/isd/2026/`)
    con los autonómicos de Galicia (`src/ccaa/2026/galicia/`). Deducir el paquete del primer ticket
    del fragmento generaba `import isd_2026.Galicia_isd_tariff`, que no existe: el módulo está en el
    target `ccaa_2026` y el pytest del ticket moría con `ModuleNotFoundError` (W5-ISD-GA-01..06).
    """

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_mixed_state_repo(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_el_modulo_autonomico_se_importa_de_su_paquete(self) -> None:
        source, summary = generate_ccaa_fuzzing.generate(
            self.root, ccaa=["isd_donaciones"], modules=["Galicia_isd_tariff"]
        )
        self.assertEqual(summary["modulos"], ["Galicia_isd_tariff"])
        self.assertIn(
            "Galicia_isd_tariff = _bridge.ccaa_module('Galicia_isd_tariff')", source
        )
        self.assertNotIn("isd_2026", source)
        compile(source, "<generado>", "exec")

    def test_el_modulo_autonomico_conserva_las_fronteras_del_ticket(self) -> None:
        source, summary = generate_ccaa_fuzzing.generate(
            self.root, ccaa=["isd_donaciones"], modules=["Galicia_isd_tariff"]
        )
        # `$300,000.00` y `7,65 %` son las fronteras del ticket y son suyas: no se omiten.
        self.assertIn("GALICIA_ISD_TARIFF_MONEY = (0, 30000000)", source)
        self.assertIn("GALICIA_ISD_TARIFF_RATES = (Decimal(765, 10000), )", source)
        self.assertNotIn("fronteras del ticket omitidas", "\n".join(summary["omitidos"]))
        # Perfil autonómico: conserva la invariante de conflicto del ticket.
        self.assertIn("`ConflictError`» del ticket", source)
        self.assertNotIn("invariantes genéricos del ticket estatal", source)

    def test_el_modulo_estatal_del_mismo_fragmento_sigue_con_su_perfil(self) -> None:
        source, summary = generate_ccaa_fuzzing.generate(
            self.root, ccaa=["isd_donaciones"], modules=["Isd_state_tariff_and_tax"]
        )
        self.assertIn(
            "Isd_state_tariff_and_tax = _state_module('isd_2026', 'Isd_state_tariff_and_tax')",
            source,
        )
        self.assertIn("ISD_STATE_TARIFF_AND_TAX_MONEY = ()", source)
        self.assertTrue(
            any("fronteras del ticket omitidas" in skip for skip in summary["omitidos"]),
            summary["omitidos"],
        )
        self.assertIn("invariantes genéricos del ticket estatal", source)

    def test_un_fragmento_que_mezcla_paquetes_se_genera_por_modulo(self) -> None:
        # Un fichero importa con un solo paquete de `clerk` (cada target compila sus propias copias
        # de los módulos compartidos): mezclar áreas pide el `--module` en vez de inventar uno.
        with self.assertRaises(ValueError) as error:
            generate_ccaa_fuzzing.generate(self.root, ccaa=["isd_donaciones"])
        self.assertIn("ccaa_2026, isd_2026", str(error.exception))
        self.assertIn("--module", str(error.exception))


if __name__ == "__main__":
    unittest.main()
