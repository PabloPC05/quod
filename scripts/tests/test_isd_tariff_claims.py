"""Las cuentas y las citas que publica la prosa de la tarifa del ISD.

Dos hallazgos de la auditoría independiente de `W5-ISD-02`
(`docs/AUDIT_W5_ISD-02_ART3_2_2026-12-15.md`) se demuestran aquí:

1. **La amplitud divergente del sexto tramo.** La fila cuya base liquidable arranca en `39.943,26`
   publica `7.987,46` en la letra c) del art. 9 gallego y `7.987,45` en la escala estatal del art.
   21.2, y las cinco primeras filas y las diez últimas coinciden. La identidad que se publicaba
   atribuía la cifra gallega a la fila de `31.955,81` —`31.955,81 + 7.987,46 = 39.943,26`— y es
   falsa en un céntimo: con `7.987,46` la suma da `39.943,27`. La escala gallega encadena al céntimo
   con su propia cifra y la estatal deja un céntimo de hueco en esa fila, que es justo lo que el
   texto fijado dice.
2. **La cita del cero de `IsdStateTariff.gross_tax`.** El `$0.00` que el *scope* publica cuando la
   tarifa estatal no rige lo decide el `ADR 031` §4.3, no el §5.3: el §5.3 arbitra la
   incompatibilidad del art. 8.Uno gallego y no nombra ni la tarifa del art. 21 ni su cero.

Las tablas se comparan contra `sources/`, no entre módulos: la transcripción de cada uno se
contrasta con el texto fijado de su norma (AGENTS.md §1.1), y por eso las dos copias de la escala
estatal —la del módulo estatal y la que reproduce el módulo gallego— se comprueban por separado.
"""

from __future__ import annotations

import re
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

GALICIA_SOURCE = ROOT / "sources/ccaa/2026/galicia/BOE-A-2011-18161.md"
ISD_SOURCE = ROOT / "sources/isd_29_1987/2026/BOE-A-1987-28141.md"
GALICIA_TARIFF = ROOT / "src/ccaa/2026/galicia/galicia_isd_tariff.catala_en.md"
STATE_TARIFF = ROOT / "src/isd/2026/isd_state_tariff_and_tax.catala_en.md"
AUDIT_DOC = ROOT / "docs/AUDIT_W5_ISD-02_ART3_2_2026-12-15.md"
ADR_031 = ROOT / "docs/ADR/031-arbitraje-isd-donaciones.md"

# Los dos importes del sexto tramo y el límite que comparten las dos escalas.
SIXTH_BRACKET_FLOOR = Decimal("39943.26")
SIXTH_BRACKET_CEILING = Decimal("47930.72")
FIFTH_BRACKET_FLOOR = Decimal("31955.81")
GALICIAN_SIXTH_WIDTH = Decimal("7987.46")
# La amplitud que las dos escalas comparten en la fila de 31.955,81 y en las demás filas de 7.987,45.
SHARED_BRACKET_WIDTH = Decimal("7987.45")

CLAIM_RE = re.compile(
    r"(?<![\d.,])"
    r"(?:\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:\.\d+)?(?:,\d+)?)"
    r"(?:\s*[+−×]\s*(?:\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:\.\d+)?(?:,\d+)?)(?:\s*%)?)*"
    r"\s*=\s*"
    r"(?:\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:\.\d+)?(?:,\d+)?)"
    r"(?!\d)"
)
TERM_SEPARATOR_RE = re.compile(r"\s*([+−])\s*")
REFERENCE_RE = re.compile(r"ADR 031\s*§\s*(\d+(?:\.\d+)?)")
SECTION_RE = re.compile(r"^### (\d+(?:\.\d+)?)\. (.+)$", re.MULTILINE)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_number(raw: str) -> Decimal:
    """Importe o tipo en la notación del BOE: `31.955,81`, `50.000`, `1.5882`, `7,65`."""
    text = raw.strip()
    if not text:
        raise ValueError("importe vacío")
    if "," in text:
        return Decimal(text.replace(".", "").replace(",", "."))
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", text):
        return Decimal(text.replace(".", ""))
    return Decimal(text)


def round_cents(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def evaluate(expression: str) -> Decimal:
    """La aritmética que la prosa publica: suma y resta de términos, y cada producto redondea al céntimo."""
    total = Decimal("0")
    sign = Decimal("1")
    for piece in TERM_SEPARATOR_RE.split(expression):
        piece = piece.strip()
        if piece in ("+", "−"):
            sign = Decimal("1") if piece == "+" else Decimal("-1")
            continue
        term = Decimal("0")
        if "×" in piece:
            left, right = (part.strip() for part in piece.split("×"))
            term = parse_number(left) * parse_number(right.replace("%", ""))
            if "%" in right:
                term = term / Decimal(100)
            term = round_cents(term)
        else:
            term = parse_number(piece)
        total += sign * term
        sign = Decimal("1")
    return total


def scale_tables(lines: list[str]) -> list[tuple[int, list[tuple[str, ...]]]]:
    """Tablas de escala de un fichero: índice de la línea de cabecera y sus filas crudas."""
    tables: list[tuple[int, list[tuple[str, ...]]]] = []
    current: list[tuple[str, ...]] | None = None
    for index, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith("|"):
            current = None
            continue
        cells = tuple(cell.strip() for cell in stripped.strip("|").split("|"))
        if cells[0].lower().startswith("base liquidable"):
            current = []
            tables.append((index, current))
            continue
        if current is None:
            continue
        if all(re.fullmatch(r"[-:\s]*", cell) for cell in cells):
            continue
        current.append(cells)
    return [(index, rows) for index, rows in tables if rows]


def tables_after(lines: list[str], marker: str, count: int) -> list[list[tuple[str, ...]]]:
    """Las `count` tablas que siguen a la primera línea que contiene `marker`."""
    start = next(
        (index for index, line in enumerate(lines) if marker in line),
        None,
    )
    if start is None:
        raise AssertionError(f"no se encontró el marcador {marker!r}")
    found = [rows for index, rows in scale_tables(lines) if index > start]
    if len(found) < count:
        raise AssertionError(
            f"tras {marker!r} se esperaban {count} tablas y hay {len(found)}"
        )
    return found[:count]


def normalize(cell: str) -> str:
    return re.sub(r"\s+", " ", cell).strip().casefold()


def normalized(rows: list[tuple[str, ...]]) -> list[tuple[str, ...]]:
    return [tuple(normalize(cell) for cell in row) for row in rows]


def galician_letter_c(lines: list[str]) -> list[tuple[str, ...]]:
    return tables_after(lines, "###### Artículo 9. Tarifa.", 3)[2]


def state_scale_source(lines: list[str]) -> list[tuple[str, ...]]:
    return tables_after(
        lines, r"2\. Si la Comunidad Autónoma no hubiese aprobado la escala", 1
    )[0]


def ladder_residuals(rows: list[tuple[str, ...]]) -> list[tuple[int, Decimal, Decimal, Decimal]]:
    """Residuo de `límite + amplitud − límite siguiente` por fila con amplitud numérica."""
    residuals = []
    for index, row in enumerate(rows):
        if index + 1 >= len(rows):
            continue
        width = row[2]
        if not re.match(r"^[0-9]", width):
            continue
        floor = parse_number(row[0])
        next_floor = parse_number(rows[index + 1][0])
        residuals.append((index + 1, floor, parse_number(width), floor + parse_number(width) - next_floor))
    return residuals


def quota_residuals(rows: list[tuple[str, ...]]) -> list[tuple[int, Decimal, Decimal]]:
    """`cuota publicada − (cuota anterior + amplitud anterior × tipo anterior)` por fila."""
    residuals = []
    for index in range(1, len(rows)):
        previous = rows[index - 1]
        if not re.match(r"^[0-9]", previous[2]) or not previous[1]:
            continue
        recalculated = parse_number(previous[1]) + round_cents(
            parse_number(previous[2]) * parse_number(previous[3]) / Decimal(100)
        )
        published = parse_number(rows[index][1])
        residuals.append((index + 1, published, recalculated - published))
    return residuals


def claim_rows(path: Path) -> list[tuple[str, str, bool]]:
    """Las identidades aritméticas que el documento publica, con su veredicto."""
    text = read_text(path)
    claims = []
    for match in CLAIM_RE.finditer(text):
        span = re.sub(r"\s+", " ", match.group(0))
        left, right = (part.strip() for part in span.split("="))
        if not any(operator in left for operator in "+−×"):
            continue
        expected = round_cents(parse_number(right))
        claims.append((span, f"{expected}", evaluate(left) == expected))
    return claims


def adr_sections() -> dict[str, str]:
    return {number: title.strip() for number, title in SECTION_RE.findall(read_text(ADR_031))}


def comment_block_before(lines: list[str], needle: str) -> str:
    """El comentario `#` contiguo que precede a la primera línea que contiene `needle`."""
    for index, line in enumerate(lines):
        if needle not in line:
            continue
        block: list[str] = []
        cursor = index - 1
        while cursor >= 0 and lines[cursor].strip().startswith("#"):
            block.append(lines[cursor].strip().lstrip("#").strip())
            cursor -= 1
        if not block:
            raise AssertionError(f"{needle!r} no lleva comentario encima")
        return "\n".join(reversed(block))
    raise AssertionError(f"no se encontró {needle!r}")


class GalicianScaleTest(unittest.TestCase):
    """Hallazgo 1: la amplitud del sexto tramo y el encadenamiento de las dos escalas."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.source_rows = galician_letter_c(read_text(GALICIA_SOURCE).splitlines())
        cls.state_rows = state_scale_source(read_text(ISD_SOURCE).splitlines())

    def test_la_escala_gallega_encadena_al_centimo_en_las_quince_transiciones(self):
        residuals = ladder_residuals(self.source_rows)
        self.assertEqual(len(residuals), 15)
        wrong = [entry for entry in residuals if entry[3] != Decimal("0")]
        self.assertEqual(wrong, [])

    def test_la_amplitud_gallega_del_sexto_tramo_es_la_de_la_fila_de_39_943_26(self):
        sixth = next(
            row for row in self.source_rows if parse_number(row[0]) == SIXTH_BRACKET_FLOOR
        )
        fifth = next(
            row for row in self.source_rows if parse_number(row[0]) == FIFTH_BRACKET_FLOOR
        )
        self.assertEqual(parse_number(sixth[2]), GALICIAN_SIXTH_WIDTH)
        self.assertEqual(parse_number(fifth[2]), SHARED_BRACKET_WIDTH)

    def test_la_identidad_del_sexto_tramo_se_publica_desde_su_propia_fila(self):
        # La fila anterior encadena con 7.987,45 en los dos textos; el sexto tramo, con 7.987,46
        # solo en el gallego.
        self.assertEqual(
            FIFTH_BRACKET_FLOOR + SHARED_BRACKET_WIDTH, SIXTH_BRACKET_FLOOR
        )
        self.assertEqual(
            SIXTH_BRACKET_FLOOR + GALICIAN_SIXTH_WIDTH, SIXTH_BRACKET_CEILING
        )
        self.assertEqual(
            SIXTH_BRACKET_FLOOR + SHARED_BRACKET_WIDTH, SIXTH_BRACKET_CEILING - Decimal("0.01")
        )
        # Y la identidad que la prosa publicaba no es cierta.
        self.assertNotEqual(
            FIFTH_BRACKET_FLOOR + GALICIAN_SIXTH_WIDTH, SIXTH_BRACKET_FLOOR
        )

    def test_la_escala_estatal_deja_el_centimo_en_la_fila_de_39_943_26(self):
        residuals = ladder_residuals(self.state_rows)
        self.assertEqual(len(residuals), 15)
        wrong = [entry for entry in residuals if entry[3] != Decimal("0")]
        self.assertEqual(len(wrong), 1, wrong)
        row, floor, width, residual = wrong[0]
        self.assertEqual(row, 6)
        self.assertEqual(floor, SIXTH_BRACKET_FLOOR)
        self.assertEqual(width, SHARED_BRACKET_WIDTH)
        self.assertEqual(residual, Decimal("-0.01"))

    def test_la_columna_cuota_integra_se_recalcula_al_centimo_en_las_tres_tablas(self):
        letter_a, letter_b, letter_c = tables_after(
            read_text(GALICIA_SOURCE).splitlines(), "###### Artículo 9. Tarifa.", 3
        )
        for name, rows in (
            ("art. 9 a)", letter_a),
            ("art. 9 b)", letter_b),
            ("art. 9 c)", letter_c),
            ("art. 21.2", self.state_rows),
        ):
            with self.subTest(tabla=name):
                residuals = quota_residuals(rows)
                self.assertTrue(residuals)
                self.assertEqual(
                    [entry for entry in residuals if entry[2] != Decimal("0")], []
                )


class TranscriptionTest(unittest.TestCase):
    """Las cuatro copias de las escalas reproducen el texto fijado fila a fila."""

    def test_el_modulo_gallego_transcribe_sus_tres_tablas_y_la_estatal(self):
        lines = read_text(GALICIA_TARIFF).splitlines()
        letter_a, letter_b, letter_c, state = tables_after(
            lines, "### Artículo 9. Tarifa.", 4
        )
        source = read_text(GALICIA_SOURCE).splitlines()
        source_a, source_b, source_c = tables_after(source, "###### Artículo 9. Tarifa.", 3)
        for name, module_rows, source_rows in (
            ("art. 9 a)", letter_a, source_a),
            ("art. 9 b)", letter_b, source_b),
            ("art. 9 c)", letter_c, source_c),
            ("art. 21.2", state, state_scale_source(read_text(ISD_SOURCE).splitlines())),
        ):
            with self.subTest(tabla=name):
                self.assertEqual(normalized(module_rows), normalized(source_rows))

    def test_el_modulo_estatal_transcribe_la_tabla_del_art_21_2(self):
        module_rows = tables_after(read_text(STATE_TARIFF).splitlines(), "### Artículo 21. Tarifa.", 1)[0]
        source_rows = state_scale_source(read_text(ISD_SOURCE).splitlines())
        self.assertEqual(normalized(module_rows), normalized(source_rows))


class ProseArithmeticTest(unittest.TestCase):
    """Las identidades que la prosa publica —sumas, restas y productos con porcentaje— son ciertas."""

    def test_las_identidades_de_la_prosa_son_ciertas(self):
        for path in (GALICIA_TARIFF, STATE_TARIFF, AUDIT_DOC):
            claims = claim_rows(path)
            with self.subTest(fichero=path.name):
                self.assertTrue(claims, f"{path.name} no publica ninguna identidad")
                false_claims = [claim for claim in claims if not claim[2]]
                self.assertEqual(false_claims, [], f"{path.name}: {false_claims}")


class ADRCitationTest(unittest.TestCase):
    """Hallazgo 2: el cero de `gross_tax` y las tres condiciones del art. 21.2 se citan bien."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.sections = adr_sections()
        cls.module_lines = read_text(STATE_TARIFF).splitlines()

    def cited(self, block: str) -> set[str]:
        return set(REFERENCE_RE.findall(block))

    def test_el_cero_de_gross_tax_se_cita_con_la_seccion_que_lo_decide(self):
        block = comment_block_before(self.module_lines, "output gross_tax content money")
        cited = self.cited(block)
        self.assertEqual(cited, {"4.3"}, f"gross_tax cita {sorted(cited)}")
        self.assertIn("gross_tax", self.sections["4.3"])

    def test_las_tres_condiciones_del_art_21_2_se_citan_con_su_seccion(self):
        block = comment_block_before(
            self.module_lines, "input regional_scale_approved content boolean"
        )
        cited = self.cited(block)
        self.assertEqual(cited, {"4.2"}, f"el art. 21.2 cita {sorted(cited)}")
        self.assertIn("21.2", self.sections["4.2"])

    def test_el_cero_de_los_coeficientes_se_cita_con_la_seccion_que_lo_decide(self):
        block = comment_block_before(
            self.module_lines, "output multiplier_coefficient content decimal"
        )
        cited = self.cited(block)
        self.assertEqual(cited, {"4.3"}, f"los coeficientes citan {sorted(cited)}")
        self.assertIn("gross_tax", self.sections["4.3"])

    def test_la_seccion_citada_antes_no_arbitra_ni_la_tarifa_ni_su_cero(self):
        as_before = self.sections["5.3"]
        self.assertNotIn("21.2", as_before)
        self.assertNotIn("gross_tax", as_before)
        self.assertIn("8.Uno", as_before)

    def test_las_citas_del_modulo_de_la_tarifa_estatal_existen_y_son_de_su_parte(self):
        cited = set(REFERENCE_RE.findall("\n".join(self.module_lines)))
        self.assertTrue(cited)
        for number in cited:
            self.assertIn(number, self.sections, f"§{number} no existe en el ADR 031")
            # La Parte 4 arbitra `W5-ISD-05` y el §1 es la regla transversal de la tanda.
            self.assertTrue(
                number == "1" or number.startswith("4."),
                f"§{number} no arbitra la tarifa estatal: {self.sections[number]}",
            )


if __name__ == "__main__":
    unittest.main()
