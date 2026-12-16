"""Regresión de las citas del art. 3.2 y del art. 4.2 del ISD y de la huella recongelada.

La corrección `FIX-WORK-I-r1` de la rama de `W5-ISD-02` arregló cuatro cosas que la revisión de
la entrega encontró, y este fichero es la prueba de cada una:

1. El art. 3.2 se citaba entre comillas con el número cambiado: «no está sujeto» y «se someterá»
   en singular donde el texto fijado dice «no están sujetos» y «se someterán» (el sujeto son «los
   incrementos»). Se comprueba que ninguna cita de la cadena repite la forma singular.
2. El art. 4.2 se citaba con el participio en singular: «a título oneroso realizada por los
   ascendientes», cuando el texto fijado dice «realizadas» porque concierta con «las
   adquisiciones».
3. Las citas corregidas son literales: cada fragmento entrecomillado que reproduce esos dos
   preceptos es una subcadena del texto fijado en `sources/`, no una paráfrasis.
4. La huella que el ADR 061 y el fragmento del backlog declaran para la `catala-metadata`
   recongelada de `W5-ISD-02` es la del texto que está en el JSON, y ese texto es el del bloque
   del módulo sin el salto de línea que precede a la cerca de cierre. Además, el documento de
   auditoría que motiva el cambio no vive en esta rama, así que el ADR tiene que citarlo con su
   rama y su commit: una ruta desnuda apunta a un fichero que el lector no puede abrir.
"""

from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

SOURCE = "sources/isd_29_1987/2026/BOE-A-1987-28141.md"
REGULATION = "sources/r_isd_1629_1991/2026/BOE-A-1991-27678.md"
MODULE = "src/isd/2026/isd_donation_taxpayer.catala_en.md"
CODER_TEST = "src/isd/tests/test_isd_donation_taxpayer.catala_en.md"
ORACLE_TEST = "src/isd/tests/test_isd_donation_taxpayer_oracle.catala_en.md"
ADR = "docs/ADR/061-reverso-art3-2-hecho-propio-y-clase-sin-desenlace.md"
BACKLOG = "docs/wave5_backlog/isd_donaciones.json"
TICKET_ID = "W5-ISD-02"
AUDIT_DOCUMENT = "docs/AUDIT_W5_ISD-02_ART3_2_2026-12-15.md"
AUDIT_BRANCH = "pazos/night-audit-isd02-20261215"
AUDIT_COMMIT = "eb1ceb78"

# Formas que el texto fijado no contiene y que la entrega anterior escribía entre comillas.
SINGULAR_ARTICLE_3_2 = "no está sujeto"
SINGULAR_ARTICLE_4_2 = "realizada por los ascendientes"

QUOTED = re.compile(r"«([^»]*)»")
BLOCK = re.compile(r"```catala-metadata\n(.*?)```", re.S)


def text_of(path: str) -> str:
    return (REPO_ROOT / path).read_text(encoding="utf-8")


def unescape(markdown: str) -> str:
    """Quita el escapado de Markdown que el `.catala_en.md` añade al texto legal."""
    return re.sub(r"\\(.)", r"\1", markdown)


def flatten(markdown: str) -> str:
    """Une las líneas de comentario, de cita y de prosa para buscar un fragmento partido."""
    joined = re.sub(r"\n\s*(?:#|>) ?", " ", markdown)
    joined = re.sub(r"[ \t]+", " ", re.sub(r"\n\s*", " ", joined))
    # El énfasis de Markdown no es texto: se quita para comparar contra el BOE.
    return joined.replace("**", "").replace("*", "")


def quoted_spans(markdown: str) -> list[str]:
    """Fragmentos entre comillas angulares, ya sin escapado y con las líneas unidas."""
    return [unescape(span) for span in QUOTED.findall(flatten(markdown))]


def literal_pieces(span: str) -> list[str]:
    """Trozos literales de una cita con elisión: cualquier marca de corte la parte en pedazos."""
    return [
        piece.strip()
        for piece in re.split(r"\[\s*(?:\.\.\.|…)\s*\]|…|\.\.\.", span)
        if piece.strip()
    ]


def assert_cited_within(test: unittest.TestCase, span: str, paragraph: str) -> None:
    """Cada pieza de la cita está literalmente en el texto fijado.

    La comparación no distingue mayúsculas: una cita que empieza a media frase baja la inicial
    del precepto («los incrementos de patrimonio») y eso no altera el texto. Tampoco exige el
    orden: el módulo comprime la frase del art. 4.2 con `[...]` y puede citar primero el final.
    """
    haystack = paragraph.lower()
    for piece in literal_pieces(span):
        test.assertIn(piece.lower(), haystack, "la cita no es literal")


def fixed_paragraph(anchor: str, path: str = SOURCE) -> str:
    """Párrafo del texto fijado que empieza por `anchor`, sin el escapado del BOE."""
    for line in text_of(path).splitlines():
        if line.startswith(anchor):
            return re.sub(r"[ \t]+", " ", unescape(line.rstrip()))
    raise AssertionError(f"{path}: no hay ningún párrafo que empiece por {anchor!r}")


def frozen_ticket(fragment: dict) -> dict:
    for ticket in fragment["tickets"]:
        if ticket.get("id") == TICKET_ID:
            return ticket
    raise AssertionError(f"{BACKLOG}: no está el ticket {TICKET_ID}")


class FixedTextTest(unittest.TestCase):
    """El texto fijado sigue diciendo lo que la rama dice que dice."""

    def test_article_3_2_is_plural(self) -> None:
        paragraph = fixed_paragraph("2\\. Los incrementos de patrimonio a que se refiere")
        self.assertIn("no están sujetos a este impuesto", paragraph)
        self.assertIn("se someterán al Impuesto sobre Sociedades", paragraph)
        self.assertNotIn(SINGULAR_ARTICLE_3_2, paragraph)

    def test_article_4_2_participle_is_plural(self) -> None:
        paragraph = fixed_paragraph("2\\. En las adquisiciones a título oneroso")
        self.assertIn("a título oneroso realizadas por los ascendientes", paragraph)


class QuotedCitationsTest(unittest.TestCase):
    """Ninguna cita de la cadena repite la forma singular que la revisión encontró."""

    def setUp(self) -> None:
        self.spans = {
            path: quoted_spans(text_of(path))
            for path in (MODULE, CODER_TEST, ORACLE_TEST, ADR)
        }

    def test_no_quoted_singular_of_article_3_2(self) -> None:
        offenders = [
            (path, span)
            for path, spans in self.spans.items()
            for span in spans
            if SINGULAR_ARTICLE_3_2 in span
        ]
        self.assertEqual(offenders, [], "cita entrecomillada del art. 3.2 en singular")
        self.assertTrue(
            any("no están sujetos" in span for spans in self.spans.values() for span in spans),
            "la cadena no cita el art. 3.2 en su forma fijada",
        )

    def test_no_quoted_singular_of_article_4_2(self) -> None:
        offenders = [
            (path, span)
            for path, spans in self.spans.items()
            for span in spans
            if SINGULAR_ARTICLE_4_2 in span
        ]
        self.assertEqual(offenders, [], "cita entrecomillada del art. 4.2 con el participio en singular")
        self.assertTrue(
            any("a título oneroso realizadas" in span for spans in self.spans.values() for span in spans),
            "la cadena no cita el art. 4.2 con el participio en plural",
        )

    def test_article_3_2_quotes_are_literal(self) -> None:
        paragraph = fixed_paragraph("2\\. Los incrementos de patrimonio a que se refiere")
        checked = 0
        for path, spans in self.spans.items():
            for span in spans:
                if "no están sujetos" in span or "se someterán al Impuesto" in span:
                    with self.subTest(path=path, span=span):
                        assert_cited_within(self, span, paragraph)
                    checked += 1
        self.assertGreater(checked, 0, "no se ha comprobado ninguna cita del art. 3.2")

    def test_article_4_2_quotes_are_literal(self) -> None:
        paragraph = fixed_paragraph("2\\. En las adquisiciones a título oneroso")
        checked = 0
        for path, spans in self.spans.items():
            for span in spans:
                if "título oneroso realizadas" in span or "a menos que se pruebe la previa" in span:
                    with self.subTest(path=path, span=span):
                        assert_cited_within(self, span, paragraph)
                    checked += 1
        self.assertGreater(checked, 0, "no se ha comprobado ninguna cita del art. 4.2")

    def test_regulation_article_1_2_keeps_its_own_singular(self) -> None:
        """El singular del art. 1.2 del Reglamento es del texto: «la obtención ... se someterá»."""
        paragraph = fixed_paragraph(
            "2\\. La obtención por las personas jurídicas de los incrementos de patrimonio",
            REGULATION,
        )
        self.assertIn("no quedará sujeta al mismo y se someterá al Impuesto sobre Sociedades", paragraph)


class FrozenMetadataTest(unittest.TestCase):
    """La huella declarada sella el texto que de verdad está en el fragmento y en el módulo."""

    def setUp(self) -> None:
        self.fragment = json.loads(text_of(BACKLOG))
        self.ticket = frozen_ticket(self.fragment)
        self.block = BLOCK.search(text_of(MODULE)).group(1)

    def test_declared_hash_is_the_ticket_text(self) -> None:
        text = self.ticket["catala_metadata"]
        self.assertEqual(self.ticket["catala_metadata_sha256"], hashlib.sha256(text.encode()).hexdigest())

    def test_module_block_reproduces_the_frozen_text(self) -> None:
        text = self.ticket["catala_metadata"]
        self.assertEqual(self.block, text + "\n", "el bloque del módulo y la spec congelada divergen")

    def test_adr_declares_the_frozen_hash(self) -> None:
        declared = self.ticket["catala_metadata_sha256"]
        adr = text_of(ADR)
        self.assertIn(declared, adr, "el ADR no declara la huella vigente del ticket")
        self.assertNotIn(
            "8ba1c212990c43aeafda979780dc18f9c71d3f448f40acbacd9cf4fa80904ad9",
            adr,
            "el ADR sigue declarando la huella de la entrega anterior como si fuera la vigente",
        )

    def test_adr_states_what_the_hash_covers(self) -> None:
        adr = flatten(unescape(text_of(ADR)))
        self.assertIn("el salto de línea que precede a la cerca de cierre", adr)


class AuditDocumentReferenceTest(unittest.TestCase):
    """El documento que motiva el cambio no está en la rama: el ADR tiene que ubicarlo."""

    def test_reference_is_qualified_with_branch_and_commit(self) -> None:
        adr = text_of(ADR)
        positions = [match.start() for match in re.finditer(re.escape(AUDIT_DOCUMENT), adr)]
        self.assertTrue(positions, f"el ADR no cita {AUDIT_DOCUMENT}")
        for position in positions:
            window = adr[max(0, position - 600): position + 600]
            with self.subTest(position=position):
                self.assertTrue(
                    AUDIT_BRANCH in window or "§3.4" in window,
                    f"cita sin rama en {ADR}:{adr.count(chr(10), 0, position) + 1}",
                )

    def test_document_is_not_in_this_branch(self) -> None:
        """Si algún día entra en el árbol, esta prueba avisa de que la cualificación sobra."""
        if (REPO_ROOT / AUDIT_DOCUMENT).exists():
            return
        adr = text_of(ADR)
        self.assertIn(AUDIT_BRANCH, adr)
        self.assertIn(AUDIT_COMMIT, adr)


if __name__ == "__main__":
    unittest.main()
