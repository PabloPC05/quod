"""Contrato de la portada estática y del resumen de cobertura del simulador."""

import json
import re
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


class LandingPage(HTMLParser):
    """Comprueba el subconjunto de HTML con cierres explícitos usado en la portada."""

    def __init__(self):
        super().__init__()
        self.stack = []
        self.tags = []
        self.ids = set()
        self.targets = set()
        self.words = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        assert not {"src", "srcset", "ping", "poster", "action"} & attributes.keys()
        assert tag not in {"link", "iframe", "embed", "object", "base"}
        if "href" in attributes:
            href = attributes["href"]
            assert tag == "a" and href.startswith(("#", "https://github.com/PabloPC05/quod"))
            if href.startswith("#"):
                self.targets.add(href[1:])
        if "id" in attributes:
            assert attributes["id"] not in self.ids
            self.ids.add(attributes["id"])
        self.tags.append(tag)
        if tag not in {"meta", "br", "hr"}:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        assert self.stack.pop() == tag, self.getpos()

    def handle_data(self, data):
        if self.stack and self.stack[-1] not in {"style", "script"}:
            self.words.append(data)


def test_landing_page_is_standalone():
    html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    assert html.lower().startswith("<!doctype html>")
    page = LandingPage()
    page.feed(html)
    page.close()
    assert not page.stack
    assert page.targets <= page.ids
    for tag in ("html", "head", "title", "body", "main", "h1"):
        assert page.tags.count(tag) == 1
    assert "default-src 'none'" in html
    assert not re.search(r"@import|url\s*\(|fetch\s*\(|sendBeacon|XMLHttpRequest|WebSocket", html, re.I)

    text = " ".join(" ".join(page.words).split())
    for term in (
        "Catala", "BOE", "100 % local", "1.415", "OpenAPI", "34", "MCP HTTP", "/ui",
        "15 CCAA", "183 scopes", "4 territorios forales", "OCaml, Python y C",
        "SQLite", "Beancount", "Norma 43", "Facturae", "FacturaScripts", "Odoo", "Holded", "A3",
        "Veri*Factu", "303, 130, 111, 115 y 202", "Renta2025.xsd", "lgss_2026", "SILTRA",
        "IRPF", "ITSGF", "ISD", "ITP/AJD", "dividendo", "Memoria justificativa", "SHA-256",
        "no lo sé", "confirmación expresa", "quod install", "docker compose up -d",
        "no presenta", "IRNR", "DT 12.ª", "Gipuzkoa", "13 CCAA",
    ):
        assert term in text


def test_public_counts_match_coverage_matrix():
    matrix = json.loads((ROOT / "docs/NORMATIVE_COVERAGE.json").read_text(encoding="utf-8"))
    modules = matrix["summary"]["modules"]
    total = modules["total_in_src"]
    validated = modules["by_state"]["validado_aeat"]
    audited = modules["by_state"]["auditado"]
    landing = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    simulator = (ROOT / "web/index.html").read_text(encoding="utf-8")
    assert not re.search(r"validado_aeat\s*=\s*0\b", landing + simulator)
    assert f"<dd>{total}</dd>" in landing
    for count, state in ((validated, "validado_aeat"), (audited, "auditado")):
        assert f"{count} módulos en <code>{state}</code>" in landing
    assert f"{validated}/{total} <code>validado_aeat</code> y {audited} <code>auditado</code>" in simulator
