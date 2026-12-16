"""Pruebas de las tres correcciones de la entrega FIX-WORK-J-r2.

1. **Cita literal del art. 99.cinco, párrafo segundo.** El módulo `Iva_deduction_exercise` y sus dos
   tests citaban la excepción de la devolución como «no podrá efectuar su compensación…», que no está
   en el BOE: el párrafo escribe «sin que en tal caso pueda efectuar su compensación en
   declaraciones-liquidaciones posteriores, cualquiera que sea el periodo de tiempo transcurrido hasta
   que dicha devolución se haga efectiva». El caso comprueba que toda cita entre comillas angulares que
   el fichero atribuye al art. 99.cinco es una subcadena literal de la fuente fijada.
2. **Huella del contrato congelado de W4-SS-04.** `Ss_reta_contribution` declaraba `d74d039b…`, la
   huella anterior al recongelado de ADR 028. El caso comprueba que la huella declarada es el SHA-256
   del bloque `catala-metadata` que el módulo pega, que ese bloque es byte a byte el que congela el
   Planner en `docs/wave4_backlog/cotizaciones.json` y que coincide con su `catala_metadata_sha256`.
3. **Informe del Coder de W4-IVA-08 al día.** El informe describía el modelo anterior a `fc2225de`:
   decía que la rectificación del art. 99.tres, párrafo tercero, se mide con el fin del período cuya
   declaración se rectifica. El caso comprueba que el informe y el módulo dicen lo mismo —la
   rectificación se mide con `four_year_period_end`, el término que nace del derecho— y que la huella
   del contrato de IVA que el módulo declara sigue siendo la congelada.
"""

from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

LIVA_2026 = REPO_ROOT / "sources" / "liva_37_1992" / "2026" / "BOE-A-1992-28740.md"
IVA_MODULE = REPO_ROOT / "src" / "iva" / "2026" / "iva_deduction_exercise.catala_en.md"
IVA_CODER_TEST = REPO_ROOT / "src" / "iva" / "tests" / "test_iva_deduction_exercise.catala_en.md"
IVA_ORACLE_TEST = (
    REPO_ROOT / "src" / "iva" / "tests" / "test_iva_deduction_exercise_oracle.catala_en.md"
)
IVA_CODER_REPORT = REPO_ROOT / "docs" / "ticket_reports" / "W4-IVA-08__coder.json"

SS_RETA_MODULE = REPO_ROOT / "src" / "lgss" / "2026" / "ss_reta_contribution.catala_en.md"
SS_BACKLOG = REPO_ROOT / "docs" / "wave4_backlog" / "cotizaciones.json"
SS_TICKET = "W4-SS-04"

FRAGMENT_RE = re.compile(r"«(.*?)»", re.S)
COMMENT_PREFIX_RE = re.compile(r"(?m)^\s*#\s?")
SHA256_RE = re.compile(r"\b[0-9a-f]{64}\b")

# El fragmento defectuoso, ya normalizado: lo que decían los tres ficheros antes de la corrección.
WRONG_QUOTE = "no podrá efectuar su compensación en declaraciones-liquidaciones posteriores"

# Un párrafo de este tamaño ya no es una etiqueta del agente entre comillas: es una cita del precepto.
MIN_QUOTE_LENGTH = 60
# Contexto hacia atrás que atribuye la cita a un precepto.
ATTRIBUTION_WINDOW = 320


def fold(text: str) -> str:
    """Une el Markdown: quita el prefijo de comentario `#` de cada línea y colapsa los espacios."""
    return re.sub(r"\s+", " ", COMMENT_PREFIX_RE.sub("", text)).strip()


def comparable(text: str) -> str:
    """El texto plegado, sin distinguir mayúsculas.

    La cita puede abrir con mayúscula porque la frase del módulo empieza ahí y el precepto no
    (el art. 99.cinco, párrafo primero, arranca «Cuando la cuantía…» a mitad de apartado); el
    resto del fragmento se compara tal cual, con sus tildes y su puntuación.
    """
    return fold(text).casefold()


def article(text: str, heading: str, next_heading: str) -> str:
    """El cuerpo del artículo entre dos encabezados del texto consolidado."""
    start = text.find(heading)
    end = text.find(next_heading)
    if start < 0 or end < 0 or end <= start:
        raise AssertionError(f"la fuente fijada no tiene el tramo {heading!r} … {next_heading!r}")
    return fold(text[start:end])


def quotes_attributed_to(text: str, precept: str) -> list[str]:
    """Las citas angulares largas que el fichero atribuye a `precept` en su contexto anterior."""
    found: list[str] = []
    for match in FRAGMENT_RE.finditer(text):
        context = text[max(0, match.start() - ATTRIBUTION_WINDOW) : match.start()]
        quote = fold(match.group(1))
        if precept in context and len(quote) >= MIN_QUOTE_LENGTH:
            found.append(quote)
    return found


def metadata_block(text: str) -> str:
    """El cuerpo del único bloque ```catala-metadata``` del módulo."""
    blocks = re.findall(r"```catala-metadata\n(.*?)```", text, re.S)
    if len(blocks) != 1:
        raise AssertionError(f"el módulo tiene {len(blocks)} bloques `catala-metadata`, no uno")
    return blocks[0].strip()


def definition_body(text: str, name: str) -> str:
    """El cuerpo de `definition <name>`: sus líneas hasta la siguiente definición o bloque."""
    match = re.search(
        rf"(?m)^  definition {re.escape(name)} equals\n(.*?)(?=\n  (?:#|definition|label|exception|assertion|output|internal|input)\b|\n```)",
        text,
        re.S,
    )
    if match is None:
        raise AssertionError(f"el módulo no define `{name}`")
    return match.group(1)


class Art99CincoCitationTest(unittest.TestCase):
    """La cita del art. 99.cinco, párrafo segundo, es literal en el módulo y en los dos tests."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.article = article(
            LIVA_2026.read_text(encoding="utf-8"),
            "###### Artículo 99.",
            "###### Artículo 100.",
        )

    def test_quotes_are_literal_in_every_file(self) -> None:
        for path in (IVA_MODULE, IVA_CODER_TEST, IVA_ORACLE_TEST):
            with self.subTest(file=path.name):
                quotes = quotes_attributed_to(path.read_text(encoding="utf-8"), "99.cinco")
                self.assertGreaterEqual(
                    len(quotes), 1, f"{path.name} no cita ningún precepto del art. 99.cinco"
                )
                for quote in quotes:
                    self.assertIn(
                        comparable(quote),
                        comparable(self.article),
                        f"{path.name} cita entre comillas un texto que el art. 99 no contiene: «{quote}»",
                    )

    def test_the_paraphrased_quote_is_gone(self) -> None:
        for path in (IVA_MODULE, IVA_CODER_TEST, IVA_ORACLE_TEST):
            with self.subTest(file=path.name):
                self.assertNotIn(WRONG_QUOTE, comparable(path.read_text(encoding="utf-8")))

    def test_literal_fragment_is_the_refund_exception(self) -> None:
        literal = (
            "sin que en tal caso pueda efectuar su compensación en declaraciones-liquidaciones "
            "posteriores, cualquiera que sea el periodo de tiempo transcurrido hasta que dicha "
            "devolución se haga efectiva"
        )
        self.assertIn(comparable(literal), comparable(self.article))


class RetaContributionFingerprintTest(unittest.TestCase):
    """La huella declarada del contrato congelado de W4-SS-04 es la del bloque que se pega."""

    @classmethod
    def setUpClass(cls) -> None:
        fragment = json.loads(SS_BACKLOG.read_text(encoding="utf-8"))
        tickets = {ticket.get("id"): ticket for ticket in fragment.get("tickets") or []}
        if SS_TICKET not in tickets:
            raise AssertionError(f"`{SS_BACKLOG}` no congela el ticket {SS_TICKET}")
        cls.ticket = tickets[SS_TICKET]
        cls.module_text = SS_RETA_MODULE.read_text(encoding="utf-8")
        cls.declared = SHA256_RE.findall(cls.module_text)

    def test_module_declares_exactly_one_fingerprint(self) -> None:
        self.assertEqual(len(self.declared), 1, f"el módulo declara {len(self.declared)} huellas")

    def test_declared_fingerprint_is_the_pasted_block(self) -> None:
        pasted = metadata_block(self.module_text)
        self.assertEqual(self.declared[0], hashlib.sha256(pasted.encode("utf-8")).hexdigest())

    def test_pasted_block_is_the_frozen_one(self) -> None:
        frozen = self.ticket["catala_metadata"]
        self.assertEqual(metadata_block(self.module_text), frozen.strip())

    def test_declared_fingerprint_is_the_frozen_one(self) -> None:
        self.assertEqual(self.declared[0], self.ticket["catala_metadata_sha256"])


class IvaCoderReportMatchesCodeTest(unittest.TestCase):
    """El informe del Coder de W4-IVA-08 describe el modelo que el módulo implementa."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.report = json.loads(IVA_CODER_REPORT.read_text(encoding="utf-8"))
        cls.module_text = IVA_MODULE.read_text(encoding="utf-8")

    def decision(self) -> dict:
        for entry in self.report["decisions"]:
            article = str(entry.get("article") or "")
            if "99.tres" in article and "segundo" in article:
                return entry
        raise AssertionError("el informe no tiene la decisión del art. 99.tres, párrafos segundo y tercero")

    def test_rectification_is_measured_with_the_accrual_deadline(self) -> None:
        body = definition_body(self.module_text, "deduction_period_rectification_available")
        self.assertIn("four_year_period_end", body)
        self.assertNotIn("insolvency_four_year_period_end", body)

    def test_report_says_the_same_as_the_code(self) -> None:
        summary = str(self.decision()["summary"])
        self.assertIn("four_year_period_end", summary)
        self.assertNotIn(
            "contado desde el fin del período cuya declaración se rectifica, decide", summary
        )

    def test_open_doubt_is_the_frozen_internal_not_the_horizon(self) -> None:
        for doubt in self.report["open_doubts"]:
            self.assertNotIn(
                "usa el del período solo para la disponibilidad de la rectificación",
                str(doubt["summary"]),
            )

    def test_contract_fingerprint_of_the_module_is_the_frozen_one(self) -> None:
        fragment = json.loads(
            (REPO_ROOT / "docs" / "wave4_backlog" / "iva_nucleo.json").read_text(encoding="utf-8")
        )
        tickets = {ticket.get("id"): ticket for ticket in fragment.get("tickets") or []}
        frozen = tickets["W4-IVA-08"]["catala_metadata"]
        declared = SHA256_RE.findall(self.module_text)
        self.assertEqual(len(declared), 1, f"el módulo declara {len(declared)} huellas")
        self.assertEqual(declared[0], tickets["W4-IVA-08"]["catala_metadata_sha256"])
        self.assertEqual(
            declared[0], hashlib.sha256(metadata_block(self.module_text).encode("utf-8")).hexdigest()
        )
        self.assertEqual(metadata_block(self.module_text), frozen.strip())


if __name__ == "__main__":
    unittest.main()
