"""Tests de `scripts/generate_ccaa_modules.py` (generador determinista de la Oleada 2).

Las plantillas se prueban con **repos sintéticos** en directorios temporales (`mktemp -d`): un
fragmento `docs/wave2_backlog/<ccaa>.json`, un `sources/` con la tabla y el artículo del mínimo, y
nada de Catala. Los dos últimos tests recorren los fragmentos de verdad del repo: son la garantía de
que el clasificador sigue entendiendo los 15 fragmentos del Planner.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import generate_ccaa_modules as gen  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]

SCALE_SOURCE = """###### Artículo 4. Escala autonómica.

La escala autonómica aplicable a la base liquidable general será la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 10.000,00 | 9,00 % |
| 10.000,00 | 900,00 | 10.000,00 | 12,00 % |
| 20.000,00 | 2.100,00 | En adelante | 15,00 % |
"""

# Tabla de cinco columnas (Canarias antepone el número de tramo) y primera base con guion
# (Asturias): las dos formas que el parser tiene que aceptar.
FIVE_COLUMN_SOURCE = """###### Artículo 18 bis. Escala autonómica.

| Tramos | Base liquidable – Desde euros | Cuota íntegra – En euros | Resto base liquidable – Hasta euros | Tipo aplicable – % |
| --- | --- | --- | --- | --- |
| 1 | – | 0,00 | 12 450,00 | 9,00 |
| 2 | 12 450,00 | 1 120,50 | 5 257,20 | 12,00 |
| 3 | 17 707,20 | 1 751,36 | En adelante | 14,00 |
"""

SAVINGS_SOURCE = """###### Artículo 76. Tipo de gravamen del ahorro.

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | En adelante | 10,5 |
"""

ART_75_SOURCE = (
    "…aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente "
    "al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía "
    "total resultante se minorará (…) incrementado en 1.980 euros anuales, sin que pueda resultar "
    "negativa como consecuencia de tal minoración."
)

ART_77_SOURCE = (
    "1\\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la "
    "suma de: a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, "
    "4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos "
    "en sus artículos 69 y 70. 2\\. El resultado de las operaciones a que se refiere el apartado "
    "anterior no podrá ser negativo."
)

MINIMUM_SOURCE = """###### Artículo 4 bis. Mínimo personal y familiar.

1\\. El mínimo del contribuyente será:

a) Con carácter general, 5.789 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.199 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.460 euros anuales.

2\\. El mínimo por descendientes será:

a) En los supuestos previstos en el apartado 1 del artículo 58:

1.º 2.503 euros anuales por el primer descendiente.

2.º 2.816 euros anuales por el segundo descendiente.

3.º 4.172 euros anuales por el tercer descendiente.

4.º 4.694 euros anuales por el cuarto descendiente y siguientes.

b) Cuando el descendiente sea menor de tres años, el mínimo a que se refiere el apartado a) anterior se aumentará en 2.920 euros anuales.

3\\. El mínimo por ascendientes será:

a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre, 1.199 euros anuales.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el apartado a) anterior se aumentará en 1.460 euros anuales.

4\\. El mínimo por discapacidad será:

a) En los supuestos previstos en el apartado 1 del artículo 60:

1.º 3.129 euros anuales cuando el contribuyente sea una persona con discapacidad y 9.387 euros anuales cuando el contribuyente acredite un grado de discapacidad igual o superior al 65 %.

2.º En el supuesto previsto en el párrafo segundo del apartado 1 del artículo 60, los mínimos regulados en este apartado se aumentarán en 3.129 euros anuales.

b) En los supuestos previstos en el apartado 2 del artículo 60:

1.º 3.129 euros anuales por cada uno de los ascendientes o descendientes con discapacidad.

2.º 9.387 euros anuales por cada uno de los ascendientes o descendientes cuando acrediten un grado de discapacidad igual o superior al 65 %.

3.º En el supuesto previsto en el párrafo segundo del apartado 2 del artículo 60, los mínimos regulados en este apartado se aumentarán en 3.129 euros anuales.
"""

SCALE_METADATA = """declaration scope PruebaMinimumAllocation:
  input general_taxable_base content money
  input savings_taxable_base content money
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope PruebaGeneralScale:
  input general_taxable_base content money
  input regional_personal_and_family_allowance content money
  input regional_minimum_in_general_base content money
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_75_applies content boolean
  internal food_annuities_allowance_increase content money
  internal art_75_minimum_subtraction_base content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  food_annuities_scale scope Fiscal_math.ProgressiveScale
  remaining_general_base_scale scope Fiscal_math.ProgressiveScale
  art_75_minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  output regional_general_average_tax_rate content optional of decimal

declaration scope PruebaSavingsScale:
  input savings_taxable_base content money
  input regional_minimum_in_savings_base content money
  internal regional_savings_scale_tax content money
  internal regional_savings_minimum_tax content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope PruebaGrossTax:
  input general_taxable_base content money
  input savings_taxable_base content money
  input regional_personal_and_family_allowance content money
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  minimum_allocation_scope scope PruebaMinimumAllocation
  general_scale_scope scope PruebaGeneralScale
  savings_scale_scope scope PruebaSavingsScale
  internal regional_minimum_in_general_base content money
  internal regional_minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
"""

SETTLEMENT_METADATA = """declaration scope PruebaTaxLiability:
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  input general_taxable_base content money
  input savings_taxable_base content money
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  input article_68_2_to_68_5_deductions content money
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope Prueba_scale.PruebaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
"""

MINIMUM_METADATA = """declaration scope PruebaTaxpayerAllowance:
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money

declaration scope PruebaDescendantsAllowance:
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal regional_descendant_amounts content list of money
  internal regional_descendants_prorated_amounts content list of decimal
  output regional_descendants_allowance content money

declaration scope PruebaAscendantsAllowance:
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal regional_ascendant_amounts content list of money
  internal regional_ascendants_prorated_amounts content list of decimal
  output regional_ascendants_allowance content money

declaration scope PruebaDisabilityAllowance:
  input contributor_disability_level content Fiscal_types.DisabilityLevel
  input contributor_requires_assistance_or_reduced_mobility content boolean
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal contributor_disability_minimum content money
  internal contributor_assistance_expenses content money
  internal disability_descendants content list of Minimo_personal.Descendant
  internal disability_ascendants content list of Minimo_personal.Ascendant
  internal descendants_prorated_disability_amounts content list of decimal
  internal ascendants_prorated_disability_amounts content list of decimal
  output regional_contributor_disability_allowance content money
  output regional_descendants_disability_allowance content money
  output regional_ascendants_disability_allowance content money
  output regional_disability_allowance content money

declaration scope PruebaPersonalAndFamilyAllowance:
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  output regional_personal_and_family_allowance content money
"""

PERCENT_METADATA = """declaration scope PruebaDonationsDeduction:
  input donations_amount content money
  output donations_deduction content money
"""


class SyntheticRepo:
    """Repo mínimo en un directorio temporal: un fragmento y las fuentes que cita."""

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / gen.FRAGMENT_DIR).mkdir(parents=True, exist_ok=True)
        (root / "sources").mkdir(parents=True, exist_ok=True)
        self._write("sources/scale.md", SCALE_SOURCE)
        self._write("sources/five.md", FIVE_COLUMN_SOURCE)
        self._write("sources/savings.md", SAVINGS_SOURCE)
        self._write("sources/art75.md", ART_75_SOURCE)
        self._write("sources/art77.md", ART_77_SOURCE)
        self._write("sources/minimum.md", MINIMUM_SOURCE)
        self.ticket_count = 0

    def _write(self, relative: str, text: str) -> str:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return relative

    def line_count(self, relative: str) -> int:
        return len((self.root / relative).read_text(encoding="utf-8").splitlines())

    def whole_file(self, relative: str) -> str:
        return f"{relative}:1-{self.line_count(relative)}"

    def add_ticket(self, ccaa: str, ticket: dict) -> None:
        path = self.root / gen.FRAGMENT_DIR / f"{ccaa}.json"
        if path.exists():
            fragment = json.loads(path.read_text(encoding="utf-8"))
        else:
            fragment = {"ccaa": ccaa, "wave": 2, "tickets": []}
        fragment["tickets"].append(ticket)
        path.write_text(json.dumps(fragment, ensure_ascii=False), encoding="utf-8")
        self.ticket_count += 1

    def scale_ticket(self, *, module: str = "Prueba_scale", metadata: str = SCALE_METADATA,
                     ccaa: str = "prueba", ticket_id: str = "W2-P-01") -> dict:
        ticket = {
            "id": ticket_id,
            "module_name": module,
            "title": "Escala autonómica",
            "module_header": f"> Module {module}\n> Using Fiscal_types\n> Using Fiscal_math",
            "target_file": f"src/ccaa/2026/{ccaa}/{module.lower()}.catala_en.md",
            "catala_metadata": metadata,
            "source_lines": {
                "escala_autonomica": self.whole_file("sources/scale.md"),
                "escala_ahorro_art_76": self.whole_file("sources/savings.md"),
                "anualidades_art_75": self.whole_file("sources/art75.md"),
            },
        }
        self.add_ticket(ccaa, ticket)
        return ticket

    def settlement_ticket(self, *, metadata: str = SETTLEMENT_METADATA, ccaa: str = "prueba",
                          ticket_id: str = "W2-P-02") -> dict:
        ticket = {
            "id": ticket_id,
            "module_name": "Prueba_tax_liability",
            "title": "Cierre de la comunidad",
            "module_header": "> Module Prueba_tax_liability\n> Using Fiscal_types",
            "target_file": f"src/ccaa/2026/{ccaa}/prueba_tax_liability.catala_en.md",
            "catala_metadata": metadata,
            "source_lines": {"art_77": self.whole_file("sources/art77.md")},
        }
        self.add_ticket(ccaa, ticket)
        return ticket

    def minimum_ticket(self, *, metadata: str = MINIMUM_METADATA, fixed_amounts=None,
                       ccaa: str = "prueba", ticket_id: str = "W2-P-03") -> dict:
        ticket = {
            "id": ticket_id,
            "module_name": "Prueba_minimum",
            "title": "Mínimo personal y familiar",
            "module_header": "> Module Prueba_minimum\n> Using Fiscal_types\n> Using Minimo_personal",
            "target_file": f"src/ccaa/2026/{ccaa}/prueba_minimum.catala_en.md",
            "catala_metadata": metadata,
            "source_lines": {"minimo_autonomico": self.whole_file("sources/minimum.md")},
        }
        if fixed_amounts is not None:
            ticket["fixed_amounts"] = fixed_amounts
        self.add_ticket(ccaa, ticket)
        return ticket

    def deduction_ticket(self, *, pattern, metadata: str = PERCENT_METADATA,
                         thresholds: list[str] | None = None, ccaa: str = "prueba",
                         ticket_id: str = "W2-P-04") -> dict:
        ticket = {
            "id": ticket_id,
            "module_name": "Prueba_donations_deduction",
            "title": "Deducción por donativos",
            "module_header": "> Module Prueba_donations_deduction\n> Using Fiscal_types",
            "target_file": f"src/ccaa/2026/{ccaa}/prueba_donations_deduction.catala_en.md",
            "catala_metadata": metadata,
            "source_lines": {},
            "boundary_thresholds": thresholds or ["10 %", "$300.00"],
        }
        if pattern is not None:
            ticket["deduction_pattern"] = pattern
        self.add_ticket(ccaa, ticket)
        return ticket

    def tickets(self) -> list[gen.Ticket]:
        return gen.iter_tickets(self.root)

    def classify(self, ticket_id: str) -> gen.Verdict:
        tickets = self.tickets()
        ticket = next(item for item in tickets if item.id == ticket_id)
        return gen.classify(ticket, tickets, self.root)


class SyntheticRepoCase(unittest.TestCase):
    """Base con el repo sintético creado y borrado por test."""

    def setUp(self) -> None:
        self._directory = tempfile.TemporaryDirectory()
        self.repo = SyntheticRepo(Path(self._directory.name))

    def tearDown(self) -> None:
        self._directory.cleanup()


# ------------------------------------------------------------------------------------------------
# Importes, tipos y tablas del BOE
# ------------------------------------------------------------------------------------------------


class TestImportes(unittest.TestCase):
    def test_coma_decimal_y_punto_de_millares(self) -> None:
        self.assertEqual(gen.parse_spanish_number("12.985,35"), Decimal("12985.35"))
        self.assertEqual(gen.parse_spanish_number("0,00"), Decimal("0.00"))
        self.assertEqual(gen.parse_spanish_number("24.213,1"), Decimal("24213.1"))

    def test_millares_con_espacio_duro(self) -> None:
        self.assertEqual(gen.parse_spanish_number("12 450,00"), Decimal("12450.00"))
        self.assertEqual(gen.parse_spanish_number("12\u00a0450,00"), Decimal("12450.00"))

    def test_entero_y_punto_de_millares_sin_decimales(self) -> None:
        self.assertEqual(gen.parse_spanish_number("570"), Decimal("570"))
        self.assertEqual(gen.parse_spanish_number("12.985"), Decimal("12985"))

    def test_porcentaje(self) -> None:
        self.assertEqual(gen.parse_spanish_number("9,00 %"), Decimal("9.00"))
        self.assertEqual(gen.parse_spanish_number("11,65 %"), Decimal("11.65"))

    def test_literal_vacio_es_error(self) -> None:
        with self.assertRaises(gen.GenerationError):
            gen.parse_spanish_number("   ")

    def test_format_money(self) -> None:
        self.assertEqual(gen.format_money(Decimal("0")), "$0")
        self.assertEqual(gen.format_money(Decimal("1980")), "$1,980")
        self.assertEqual(gen.format_money(Decimal("12985.35")), "$12,985.35")
        self.assertEqual(gen.format_money(Decimal("2400.00")), "$2,400")

    def test_format_rate(self) -> None:
        self.assertEqual(gen.format_rate(Decimal("9")), "9%")
        self.assertEqual(gen.format_rate(Decimal("14.90")), "14.9%")
        self.assertEqual(gen.format_rate(Decimal("11.65")), "11.65%")


class TestTablasDelBOE(unittest.TestCase):
    def test_tabla_de_cuatro_columnas(self) -> None:
        table = gen.parse_scale_table(SCALE_SOURCE.splitlines(), "synthetic")
        self.assertEqual(len(table.brackets), 3)
        self.assertEqual(table.brackets[0].floor, Decimal("0"))
        self.assertEqual(table.brackets[0].width, Decimal("10000"))
        self.assertEqual(table.brackets[0].rate, Decimal("9.00"))
        self.assertIsNone(table.brackets[-1].width)
        self.assertIn("applicable_rate: 12%", "\n".join(table.literals()))

    def test_tabla_de_cinco_columnas_y_guion_inicial(self) -> None:
        table = gen.parse_scale_table(FIVE_COLUMN_SOURCE.splitlines(), "canarias")
        self.assertEqual(len(table.brackets), 3)
        self.assertEqual(table.brackets[0].floor, Decimal("0"))
        self.assertEqual(table.brackets[1].width, Decimal("5257.20"))

    def test_tabla_que_no_cierra_es_error(self) -> None:
        roto = SCALE_SOURCE.replace("| 10.000,00 | 900,00 |", "| 10.000,00 | 950,00 |")
        with self.assertRaises(gen.GenerationError) as context:
            gen.parse_scale_table(roto.splitlines(), "rota")
        self.assertIn("no cierra", str(context.exception))

    def test_tabla_discontinua_es_error(self) -> None:
        roto = SCALE_SOURCE.replace("| 20.000,00 |", "| 21.000,00 |")
        with self.assertRaises(gen.GenerationError):
            gen.parse_scale_table(roto.splitlines(), "rota")

    def test_tramo_abierto_que_no_es_el_ultimo_es_error(self) -> None:
        roto = SCALE_SOURCE.replace("| 10.000,00 | 12,00 % |", "| En adelante | 12,00 % |")
        with self.assertRaises(gen.GenerationError):
            gen.parse_scale_table(roto.splitlines(), "rota")

    def test_sin_tabla_es_error(self) -> None:
        with self.assertRaises(gen.GenerationError):
            gen.parse_scale_table(["###### Artículo 4.", "", "Sin tabla."], "vacia")

    def test_cabecera_sin_columna_de_tipo_es_error(self) -> None:
        sin_tipo = SCALE_SOURCE.replace("| Tipo aplicable – Porcentaje |", "| Otra cosa |")
        with self.assertRaises(gen.GenerationError) as context:
            gen.parse_scale_table(sin_tipo.splitlines(), "rota")
        self.assertIn("tipo aplicable", str(context.exception))


# ------------------------------------------------------------------------------------------------
# Metadata congelada
# ------------------------------------------------------------------------------------------------


class TestMetadata(unittest.TestCase):
    def test_parsea_scopes_campos_y_subscopes(self) -> None:
        scopes = gen.parse_metadata(SCALE_METADATA)
        self.assertEqual([scope.name for scope in scopes][0], "PruebaMinimumAllocation")
        general = next(scope for scope in scopes if scope.name == "PruebaGeneralScale")
        self.assertEqual(len(general.inputs), 5)
        self.assertEqual(general.names("scope"), list(gen.GENERAL_SUBSCOPES))

    def test_los_comentarios_no_declaran_nada(self) -> None:
        scopes = gen.parse_metadata(
            "declaration scope X:\n  # input comentario content money\n  input real content money\n"
        )
        self.assertEqual(scopes[0].names("input"), ["real"])

    def test_subscope_interno(self) -> None:
        scopes = gen.parse_metadata(
            "declaration scope X:\n  gross_tax_scope scope Mod.Gross\n"
        )
        self.assertEqual(scopes[0].subscopes[0].target, "Mod.Gross")


# ------------------------------------------------------------------------------------------------
# Clasificación
# ------------------------------------------------------------------------------------------------


class TestClasificacion(SyntheticRepoCase):
    def test_escala_canonica_es_generable(self) -> None:
        self.repo.scale_ticket()
        verdict = self.repo.classify("W2-P-01")
        self.assertTrue(verdict.generable, verdict.reasons)
        self.assertEqual(verdict.template, gen.TEMPLATE_SCALE)

    def test_escala_con_salida_de_mas_es_custom(self) -> None:
        metadata = SCALE_METADATA.replace(
            "  output regional_gross_tax content money",
            "  output regional_gross_tax content money\n  output extra content money",
        )
        self.repo.scale_ticket(metadata=metadata)
        verdict = self.repo.classify("W2-P-01")
        self.assertFalse(verdict.generable)
        self.assertTrue(any("extra" in reason for reason in verdict.reasons))

    def test_escala_sin_tabla_que_cierre_es_custom(self) -> None:
        self.repo._write(
            "sources/scale.md", SCALE_SOURCE.replace("| 10.000,00 | 900,00 |", "| 10.000,00 | 950,00 |")
        )
        self.repo.scale_ticket()
        verdict = self.repo.classify("W2-P-01")
        self.assertFalse(verdict.generable)
        self.assertTrue(any("no cierra" in reason for reason in verdict.reasons))

    def test_cierre_canonico_es_generable(self) -> None:
        self.repo.scale_ticket()
        self.repo.settlement_ticket()
        verdict = self.repo.classify("W2-P-02")
        self.assertTrue(verdict.generable, verdict.reasons)
        self.assertEqual(verdict.template, gen.TEMPLATE_SETTLEMENT)

    def test_cierre_sin_subscope_es_custom(self) -> None:
        metadata = SETTLEMENT_METADATA.replace(
            "  gross_tax_scope scope Prueba_scale.PruebaGrossTax\n", ""
        )
        self.repo.settlement_ticket(metadata=metadata)
        verdict = self.repo.classify("W2-P-02")
        self.assertFalse(verdict.generable)
        self.assertTrue(any("gross_tax_scope" in reason for reason in verdict.reasons))

    def test_cierre_sin_el_texto_del_art_77_es_custom(self) -> None:
        self.repo.scale_ticket()
        self.repo._write("sources/art77.md", "Texto que no es el art. 77.")
        self.repo.settlement_ticket()
        verdict = self.repo.classify("W2-P-02")
        self.assertFalse(verdict.generable)
        self.assertTrue(any("art. 77" in reason for reason in verdict.reasons))

    def test_minimo_canonico_es_generable(self) -> None:
        self.repo.minimum_ticket()
        verdict = self.repo.classify("W2-P-03")
        self.assertTrue(verdict.generable, verdict.reasons)
        self.assertEqual(verdict.template, gen.TEMPLATE_MINIMUM)

    def test_minimo_con_cuantias_que_no_casan_es_custom(self) -> None:
        self.repo.minimum_ticket(fixed_amounts=["$1.00", "$2.00"])
        verdict = self.repo.classify("W2-P-03")
        self.assertFalse(verdict.generable)

    def test_minimo_con_las_cuantias_del_texto_es_generable(self) -> None:
        self.repo.minimum_ticket(
            fixed_amounts=[
                "$5,789.00", "$1,199.00", "$1,460.00", "$2,503.00", "$2,816.00",
                "$4,172.00", "$4,694.00", "$2,920.00", "$1,199.00", "$1,460.00",
                "$3,129.00", "$9,387.00", "$3,129.00", "$3,129.00", "$9,387.00",
                "$3,129.00",
            ]
        )
        verdict = self.repo.classify("W2-P-03")
        self.assertTrue(verdict.generable, verdict.reasons)

    def test_minimo_sin_ancla_literal_es_custom(self) -> None:
        self.repo._write("sources/minimum.md", MINIMUM_SOURCE.replace("Con carácter general,", "En todo caso,"))
        self.repo.minimum_ticket()
        verdict = self.repo.classify("W2-P-03")
        self.assertFalse(verdict.generable)
        self.assertTrue(any("ancla" in reason for reason in verdict.reasons))

    def test_deduccion_sin_patron_declarado_es_custom(self) -> None:
        self.repo.deduction_ticket(pattern=None)
        verdict = self.repo.classify("W2-P-04")
        self.assertFalse(verdict.generable)
        self.assertTrue(any("deduction_pattern" in reason for reason in verdict.reasons))

    def test_deduccion_porcentaje_con_tope(self) -> None:
        self.repo.deduction_ticket(
            pattern={
                "kind": "percent_with_cap",
                "rate": "10 %",
                "cap": "$300.00",
                "base_input": "donations_amount",
                "output": "donations_deduction",
            }
        )
        verdict = self.repo.classify("W2-P-04")
        self.assertTrue(verdict.generable, verdict.reasons)
        self.assertEqual(verdict.template, gen.TEMPLATE_PERCENT_WITH_CAP)

    def test_deduccion_con_entradas_de_mas_es_custom(self) -> None:
        metadata = PERCENT_METADATA.replace(
            "  input donations_amount content money",
            "  input donations_amount content money\n  input filing_mode content Fiscal_types.FilingMode",
        )
        self.repo.deduction_ticket(
            pattern={
                "kind": "percent_with_cap",
                "rate": "10 %",
                "cap": "$300.00",
                "base_input": "donations_amount",
                "output": "donations_deduction",
            },
            metadata=metadata,
        )
        verdict = self.repo.classify("W2-P-04")
        self.assertFalse(verdict.generable)
        self.assertTrue(any("entradas" in reason for reason in verdict.reasons))

    def test_deduccion_porcentaje_fuera_de_los_umbrales_es_custom(self) -> None:
        self.repo.deduction_ticket(
            pattern={
                "kind": "percent_with_cap",
                "rate": "20 %",
                "cap": "$300.00",
                "base_input": "donations_amount",
                "output": "donations_deduction",
            }
        )
        verdict = self.repo.classify("W2-P-04")
        self.assertFalse(verdict.generable)
        self.assertTrue(any("20 %" in reason for reason in verdict.reasons))


# ------------------------------------------------------------------------------------------------
# Generación
# ------------------------------------------------------------------------------------------------


class TestGeneracion(SyntheticRepoCase):
    def test_escala_generada(self) -> None:
        self.repo.scale_ticket()
        tickets = self.repo.tickets()
        text = gen.generate_module(tickets[0], tickets, self.repo.root)
        self.assertTrue(text.startswith("> Module Prueba_scale\n> Using Fiscal_types"))
        self.assertIn("PruebaMinimumAllocation", text)
        self.assertIn("Fiscal_math.ScaleBracket { -- bracket_floor: $10,000 -- bracket_width: "
                      "Present content $10,000 -- applicable_rate: 12% };", text)
        self.assertIn("definition food_annuities_allowance_increase equals $1,980", text)
        self.assertIn("Money.max of $0, general_taxable_base", text)
        self.assertIn("Decimal.round_to_decimal", text)
        self.assertNotIn("€", text)
        # La `catala-metadata` congelada se reproduce completa.
        self.assertIn(SCALE_METADATA.strip(), text)

    def test_cierre_generado(self) -> None:
        self.repo.scale_ticket()
        self.repo.settlement_ticket()
        tickets = self.repo.tickets()
        text = gen.generate_module(tickets[1], tickets, self.repo.root)
        self.assertIn("definition gross_tax_scope.general_taxable_base equals", text)
        self.assertIn("Money.max of $0, (article_68_2_to_68_5_deductions * 50%)", text)
        self.assertIn("under condition regional_net_tax_liability_before_floor < $0", text)

    def test_minimo_generado(self) -> None:
        self.repo.minimum_ticket()
        tickets = self.repo.tickets()
        text = gen.generate_module(tickets[0], tickets, self.repo.root)
        self.assertIn("definition regional_taxpayer_personal_allowance equals $5,789", text)
        self.assertIn("under condition taxpayer_age >= 65", text)
        self.assertIn("consequence equals $6,988", text)  # 5.789 + 1.199
        self.assertIn("consequence equals $8,448", text)  # 5.789 + 1.199 + 1.460
        self.assertIn("then $2,503", text)
        self.assertIn("else if position = 3 then $4,172", text)
        self.assertIn("else $4,694", text)
        self.assertIn("(if d.disability_level = AtLeast65 then $9,387 else $3,129)", text)

    def test_las_notas_de_consolidacion_no_rompen_el_modulo(self) -> None:
        self.repo._write(
            "sources/scale.md",
            SCALE_SOURCE + "\n> <small>Se modifica por la Ley 1/2026. [Ref. BOE-A-2026-1](url)</small>\n",
        )
        self.repo.scale_ticket()
        tickets = self.repo.tickets()
        text = gen.generate_module(tickets[0], tickets, self.repo.root)
        self.assertIn("- <small>Se modifica por la Ley 1/2026.", text)
        self.assertNotIn("\n> <small>", text)

    def test_deduccion_porcentaje_con_tope_generada(self) -> None:
        self.repo.deduction_ticket(
            pattern={
                "kind": "percent_with_cap",
                "rate": "10 %",
                "cap": "$300.00",
                "base_input": "donations_amount",
                "output": "donations_deduction",
            }
        )
        tickets = self.repo.tickets()
        text = gen.generate_module(tickets[0], tickets, self.repo.root)
        self.assertIn(
            "Money.max of $0, (Money.min of (donations_amount * 10%), $300.00)", text
        )

    def test_deduccion_por_unidad_generada(self) -> None:
        metadata = (
            "declaration scope PruebaPerChildDeduction:\n"
            "  input qualifying_children content integer\n"
            "  output per_child_deduction content money\n"
        )
        self.repo.deduction_ticket(
            pattern={
                "kind": "fixed_per_unit",
                "amount": "$100.00",
                "base_input": "qualifying_children",
                "output": "per_child_deduction",
            },
            metadata=metadata,
            thresholds=["$100.00"],
        )
        tickets = self.repo.tickets()
        text = gen.generate_module(tickets[0], tickets, self.repo.root)
        self.assertIn("Money.max of $0, ($100.00 * (decimal of qualifying_children))", text)

    def test_un_ticket_no_generable_no_se_genera(self) -> None:
        self.repo.deduction_ticket(pattern=None)
        tickets = self.repo.tickets()
        with self.assertRaises(gen.GenerationError):
            gen.generate_module(tickets[0], tickets, self.repo.root)

    def test_generate_escribe_en_target_file(self) -> None:
        self.repo.scale_ticket()
        code = gen.run_generate(self.repo.root, "W2-P-01", self.repo.root, to_stdout=False)
        self.assertEqual(code, 0)
        destino = self.repo.root / "src/ccaa/2026/prueba/prueba_scale.catala_en.md"
        self.assertTrue(destino.is_file())
        self.assertIn("> Module Prueba_scale", destino.read_text(encoding="utf-8"))

    def test_generate_de_un_ticket_inexistente_devuelve_2(self) -> None:
        self.assertEqual(gen.run_generate(self.repo.root, "W2-XX-99", self.repo.root, False), 2)


class TestAuditoria(SyntheticRepoCase):
    def test_recuento(self) -> None:
        self.repo.scale_ticket()
        self.repo.settlement_ticket()
        self.repo.deduction_ticket(pattern=None)
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            code = gen.run_audit(self.repo.root, None, False)
        self.assertEqual(code, 0)
        texto = salida.getvalue()
        self.assertIn("3 tickets en 1 fragmentos", texto)
        self.assertIn("2 generables", texto)

    def test_json(self) -> None:
        self.repo.scale_ticket()
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            gen.run_audit(self.repo.root, None, True)
        payload = json.loads(salida.getvalue())
        self.assertEqual(payload["total"], 1)
        self.assertEqual(payload["generable"], 1)
        self.assertEqual(payload["por_plantilla"], {"scale": 1})


# ------------------------------------------------------------------------------------------------
# Los fragmentos de verdad del repo
# ------------------------------------------------------------------------------------------------


class TestFragmentosDelRepo(unittest.TestCase):
    """El clasificador tiene que seguir entendiendo los fragmentos del Planner del repo."""

    def test_auditoria_del_repo(self) -> None:
        tickets = gen.iter_tickets(ROOT)
        self.assertGreaterEqual(len(tickets), 200)
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            self.assertEqual(gen.run_audit(ROOT, None, False), 0)
        # El recuento se lee de los fragmentos: la Oleada 2C añade territorios y un número fijo
        # convertiría cada congelación del Planner en un fallo de la puerta.
        fragmentos = len({ccaa for ccaa, _ in gen.load_fragments(ROOT)})
        self.assertIn(f"tickets en {fragmentos} fragmentos", salida.getvalue())

    def test_todo_ticket_generable_se_genera(self) -> None:
        tickets = gen.iter_tickets(ROOT)
        generables = [
            ticket for ticket in tickets if gen.classify(ticket, tickets, ROOT).generable
        ]
        self.assertGreater(len(generables), 0)
        for ticket in generables:
            with self.subTest(ticket=ticket.id):
                text = gen.generate_module(ticket, tickets, ROOT)
                self.assertIn(f"> Module {ticket.module}", text)
                self.assertIn(ticket.metadata.strip(), text)
                self.assertNotIn("€", text)

    def test_galicia_y_andalucia_se_reproducen(self) -> None:
        tickets = gen.iter_tickets(ROOT)
        for ticket_id in ("W2-GA-01", "W2-GA-02", "W2-GA-15", "W2-AN-01", "W2-AN-12"):
            with self.subTest(ticket=ticket_id):
                ticket = next(item for item in tickets if item.id == ticket_id)
                verdict = gen.classify(ticket, tickets, ROOT)
                self.assertTrue(verdict.generable, verdict.reasons)

    def test_el_importe_del_fallecido_sigue_en_la_lirpf(self) -> None:
        """El art. 61.4.ª del mínimo autonómico es la única cifra que no sale del fragmento."""
        texto = (
            ROOT / "sources/lirpf_35_2006/2026/BOE-A-2006-20764.md"
        ).read_text(encoding="utf-8")
        self.assertIn("2.400 euros anuales o 1.150 euros anuales", texto)
        self.assertIn(gen.DEATH_AMOUNT_DESCENDANT, [Decimal("2400")])
        self.assertIn(gen.DEATH_AMOUNT_ASCENDANT, [Decimal("1150")])


if __name__ == "__main__":
    unittest.main()
