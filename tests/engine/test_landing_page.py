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
        self.elements = []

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
        self.elements.append((tag, attributes))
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


def test_local_circuit_and_profile_panels():
    html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    page = LandingPage()
    page.feed(html)
    page.close()
    by_id = {attrs["id"]: attrs for _, attrs in page.elements if "id" in attrs}
    buttons = [attrs for tag, attrs in page.elements if tag == "button" and "aria-controls" in attrs]
    nodes = [button for button in buttons if "aria-pressed" in button]
    tabs = [button for button in buttons if button.get("role") == "tab"]
    assert [node["aria-controls"] for node in nodes] == ["documentos", "controles", "motor", "salidas"]
    assert [tab["aria-controls"] for tab in tabs] == ["autonomos", "gestorias", "particulares"]
    for group, state in ((nodes, "aria-pressed"), (tabs, "aria-selected")):
        for index, button in enumerate(group):
            panel = by_id[button["aria-controls"]]
            assert button[state] == ("true" if index == 0 else "false")
            assert ("hidden" in panel) == (index != 0)
            if group is tabs:
                assert panel["role"] == "tabpanel" and panel["aria-labelledby"] == button["id"]
                assert button.get("tabindex", "0") == ("0" if index == 0 else "-1")

    circuit = html.split('id="circuito">')[1].split("</section>")[0]
    assert "Tu ordenador o servidor · 0 datos fiscales en la nube" in circuit
    assert '<svg class="rail"' in circuit and circuit.count("<svg ") == 5
    assert 'class="pulse"' in circuit and "stroke-dashoffset" in html
    assert "node.addEventListener('click'" in html and "tab.addEventListener('click'" in html
    assert "ArrowLeft" in html and "ArrowRight" in html
    for label in ("Qué metes", "Qué hace Quod", "Qué descargas"):
        assert html.count(f"<dt>{label}</dt>") == 3
    assert "Artículo técnico y transparencia" in html
    for doc in ("VISION", "COVERAGE"):
        assert f'href="https://github.com/PabloPC05/quod/blob/main/docs/{doc}.md"' in html


def test_safety_demo_and_reduced_motion():
    html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    demo = html.split('id="demo">')[1].split("</section>")[0]
    assert re.findall(r'data-example="(\w+)"', demo) == ["real", "inventado"]
    assert "Dividendos 117,27 € · pág. 1" in demo
    assert re.findall(r"<li>\s*<svg.*?</svg>\s*<strong>(.*?)</strong>", demo, re.S) == [
        "1. Cuadre", "2. Coherencia", "3. «No lo sé»", "4. Confirmación",
    ]
    assert 'role="status"' in demo
    assert "checks[0].dataset.state = 'stop'" in html and "99.999,99 € no aparecen en el PDF" in html
    assert "checks[index].dataset.state = 'pass'" in html and "117,27 € de dividendos" in html
    assert "clearTimeout(timer)" in html
    assert re.search(r"@media \(prefers-reduced-motion: reduce\)\s*\{[^}]*animation: none", html)
    assert "matchMedia('(prefers-reduced-motion: reduce)')" in html
    assert "if (reducedMotion.matches) advance(index)" in html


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
    assert f"{total} módulos Catala" in landing
    for count, state in ((validated, "validado_aeat"), (audited, "auditado")):
        assert f"{count} módulos en <code>{state}</code>" in landing
    assert f"{validated}/{total} <code>validado_aeat</code> y {audited} <code>auditado</code>" in simulator
