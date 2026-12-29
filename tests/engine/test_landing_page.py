"""Contrato de la portada estática y del resumen de cobertura del simulador."""

import json
import re
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

import pytest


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
        assert tag not in {"link", "iframe", "embed", "object", "base", "video", "audio", "source"}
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
        if tag not in {"meta", "br", "hr", "input"}:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        assert self.stack.pop() == tag, self.getpos()

    def handle_data(self, data):
        if self.stack and self.stack[-1] not in {"style", "script"}:
            self.words.append(data)


@pytest.fixture(scope="module")
def landing():
    html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    page = LandingPage()
    page.feed(html)
    page.close()
    return html, page


def test_landing_page_is_standalone(landing):
    html, page = landing
    assert html.lower().startswith("<!doctype html>")
    assert not page.stack
    assert page.targets <= page.ids
    for tag in ("html", "head", "title", "body", "main", "h1"):
        assert page.tags.count(tag) == 1
    assert "default-src 'none'" in html
    assert not re.search(r"@import|\burl\s*\(|fetch\s*\(|sendBeacon|XMLHttpRequest|WebSocket", html, re.I)

    assert "prefers-color-scheme: dark" in html
    assert "tabular-nums" in html
    assert set(re.findall(r"byId\('([^']+)'\)", html)) <= page.ids


def test_current_product_and_limits(landing):
    html, page = landing
    text = " ".join(" ".join(page.words).split())
    for term in (
        "Catala", "BOE", "100 % local", "1.415", "OpenAPI", "15 CCAA", "183 scopes",
        "4 territorios forales", "OCaml, Python y C", "IRPF 2025", "Madrid y Galicia",
        "IRPF 2026", "Rectificativas 2022–2025", "50–90 %", "individual y conjunta",
        "Patrimonio (714)", "ITSGF", "ISD", "ITP/AJD", "IVA (303)", "autónomos (130)",
        "socios de S.L.", "dividendo", "Memoria justificativa", "SHA-256", "Renta2025.xsd",
        "no lo sé", "confirmación expresa", "no presenta", "IRNR", "DT 12.ª", "Gipuzkoa",
        "13 CCAA", "Honestidad técnica", "Artículo técnico de Pablo", "nube",
    ):
        assert term in text
    for term in ("PGC", "contabilidad", "SQLite", "Beancount", "Norma 43", "Facturae",
                 "FacturaScripts", "Odoo", "Holded", "Veri*Factu", "nóminas", "lgss_2026",
                 "SILTRA", "Docker", "/ui", "MCP HTTP"):
        assert term.casefold() not in html.casefold()
    for doc in ("VISION", "COVERAGE", "INSTALACION_IA", "API_LOCAL"):
        assert f'href="https://github.com/PabloPC05/quod/blob/main/docs/{doc}.md"' in html


def test_native_sections_and_motion(landing):
    html, page = landing
    assert not {"play", "pause", "restart", "position", "elapsed"} & page.ids
    assert not any(attrs.get("type") == "range" for _, attrs in page.elements)
    assert "IntersectionObserver" in html and "animation-timeline: --drawing" in html
    assert "ArrowLeft" in html and "ArrowRight" in html
    assert "matchMedia('(prefers-reduced-motion: reduce)')" in html
    assert "&& !reducedMotion.matches" in html
    assert re.search(r"@media \(prefers-reduced-motion: reduce\)\s*\{[^}]*animation: none", html)
    assert {"comparacion", "controles", "calculo", "salidas", "instalacion", "skill", "cobertura"} <= page.ids
    for term in (
        "Instalar en tu IA", "Ver cómo funciona", "Con IA local · 0 datos en servidores externos",
        "IA sin motor fiscal", "Tu IA conectada a Quod", "Cuerpo jurídico para Hacienda",
        "Anexo técnico SHA-256", "modelo100_2025.xml", "justificante_irpf.pdf", "Importar XML",
        "Renta2025.xsd", "Renta WEB", "no cruza tus documentos",
    ):
        assert term in html


def test_disclosure_panels(landing):
    html, page = landing
    by_id = {attrs["id"]: attrs for _, attrs in page.elements if "id" in attrs}
    panels = [attrs for tag, attrs in page.elements
              if tag == "button" and "aria-controls" in attrs and "data-case" not in attrs]
    assert [button["aria-controls"] for button in panels] == [
        "bruto", "trabajo", "custodia", "alquiler", "cuotas", "retenciones", "resultado", "cuerpo", "anexo",
    ]
    for button in panels:
        target = button["aria-controls"]
        visible = target in {"custodia", "cuerpo"}
        assert button["aria-pressed"] == str(visible).lower()
        assert ("hidden" in by_id[target]) != visible
    assert "mouseenter" in html and "showPanel" in html
    for article in ("17.1.a", "19.2.a", "26.1.a", "23.2.d", "63, 66, 74 y 76", "79.e", "79 y 103"):
        assert article in html


def test_safety_demo(landing):
    html, page = landing
    scenarios = [attrs for tag, attrs in page.elements if tag == "button" and "data-case" in attrs]
    assert [button["data-case"] for button in scenarios] == ["dividend", "invented", "doubt"]
    for index, button in enumerate(scenarios):
        assert button["aria-controls"] == "route" and "route" in page.ids
        assert button["aria-pressed"] == str(index == 0).lower()
    assert [attrs["data-state"] for tag, attrs in page.elements if tag == "li" and "data-state" in attrs] == [
        "pass", "pass", "pass", "warn",
    ]
    for term in (
        "Pág. 1 · Cita literal", "1. Cuadre", "2. Coherencia", "3. Pregunta concreta",
        "¿El banco te retuvo solo 14,00 €?", "No lo sé (bloquear)", "4. Confirmación final",
        "Falta tu confirmación expresa", 'role="status"', "gate(0, 'stop'", "gate(2, 'stop'",
    ):
        assert term in html
    for decision in ("yes", "block", "confirm"):
        assert f"byId('{decision}').addEventListener('click'" in html
    assert "blocked = true" in html and "if (blocked) return" in html
    assert re.findall(r"<dt><code>([0-9]+)</code>", html) == ["0025", "0040", "0150", "0545", "0546", "0670"]


@pytest.mark.synthetic_non_decisional
def test_demo_amounts_match_catala(landing):
    import vertical_catala as vc
    from vertical_irpf_2025 import evaluate_irpf_2025

    if not all(vc.available(package) for package in ("lirpf_2025", "ccaa_2025", "lirpf_2026")):
        pytest.skip("falta clerk build")
    html, _ = landing
    facts = dict(region="MD", gross_employment_cents=3_200_000, social_security_cents=200_000,
                 withholdings_cents=569_000, savings_income_cents=10_000, dividend_cents=40_000)
    before = evaluate_irpf_2025(facts, backend="python")
    verified = dict(facts, custody_expenses_cents=10_000)
    after = evaluate_irpf_2025(verified, backend="python")

    def euros(cents):
        whole, fraction = divmod(abs(cents), 100)
        sign = "−" if cents < 0 else ""
        integer = f"{whole:,}".replace(",", ".")
        return f"{sign}{integer},{fraction:02d} €"

    amounts = re.findall(r'<dt><code>([0-9]+)</code>.*?data-cents="(-?\d+)">([^<]+)</dd>', html)
    assert len(amounts) == 6
    for box, cents, shown in amounts:
        assert int(cents) == after[box]
        assert shown == euros(after[box])
    stages = re.findall(r'<button class="stage reveal"[^>]*>.*?<strong>(.*?)</strong>', html, re.S)
    assert stages == [euros(value) for value in (
        facts["gross_employment_cents"], after["0025"], after["0040"], after["0150"],
        after["0595"], after["0609"], -after["0670"],
    )]
    for cents in (-before["0670"], -after["0670"], before["0670"] - after["0670"]):
        assert f"{cents // 100},{cents % 100:02d} €" in html
    for box in ("0545", "0546"):
        assert euros(before[box] - after[box]) in html
    for tag, box in (("CINTEST", "0545"), ("CINTAUT", "0546"), ("RESULTADO", "0670")):
        xml = unescape(html).replace("<b>", "").replace("</b>", "")
        assert f"<{tag}>{after[box] / 100:.2f}</{tag}>" in xml

    # Solo cambia la retención de intereses, de 19 € a 14 €.
    clarified = evaluate_irpf_2025(dict(verified, withholdings_cents=568_500), backend="python")
    assert euros(-clarified["0670"]) in html
    # Variante independiente, sin incluirla en las seis casillas de Ana.
    lease = dict(verified, residential_rent_cents=600_000)
    reduced = evaluate_irpf_2025(lease, backend="python")
    full = evaluate_irpf_2025(dict(lease, net_income_self_assessed_before_verification=False), backend="python")
    rental = html.split('id="alquiler"', 1)[1].split("</div>", 1)[0]
    assert reduced["0150"] == reduced["0154"] == 300_000 and full["0150"] == 0
    for cents in (reduced["0670"], full["0670"], full["0670"] - reduced["0670"]):
        assert euros(cents) in rental


def test_installer_matches_local_guide(landing):
    html, page = landing
    options = {attrs["value"]: "data-mcp" in attrs for tag, attrs in page.elements if tag == "option"}
    guide = (ROOT / "docs/INSTALACION_IA.md").read_text(encoding="utf-8")
    clients = re.findall(r"^\| ([^|]+?) \| `([a-z][a-z-]+)` \| (.*?) \|$", guide, re.M)
    assert len(clients) == 6
    assert options == {target: description.startswith("MCP") for _, target, description in clients}
    for label, target, _ in clients:
        assert re.search(f'<option value="{target}"[^>]*>{label}</option>', html)
    assert "git clone https://github.com/PabloPC05/quod.git" in html
    for command in guide.split("```sh\n", 1)[1].split("quod install --dry-run", 1)[0].splitlines():
        assert command in html
    assert "'quod install --target ' + option.value" in html
    assert "copyButton('copy-install', install)" in html and "Copiado" in html


def test_offline_skill_is_exactly_the_installed_file(landing):
    html, _ = landing
    skill = (ROOT / "skills/quod/SKILL.md").read_bytes()
    assert 0 < len(skill) < 6000
    source = re.search(r'<pre id="skill-source"[^>]*>(.*?)</pre>', html, re.S).group(1)
    assert unescape(source).encode() == skill
    assert "navigator.clipboard.writeText(source.textContent)" in html
    assert "copyButton('copy-skill', skill)" in html
    assert "new Blob([skill.textContent]" in html and "link.download = 'SKILL.md'" in html
    assert "URL.createObjectURL" in html and "URL.revokeObjectURL" in html


def test_endpoint_count_matches_local_api(landing, tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT))
    from engine.api import create_app

    html, _ = landing
    paths = create_app(work_root=tmp_path, token="prueba").openapi()["paths"]
    assert len(paths) == 22
    assert f"<dt>Endpoints OpenAPI</dt><dd>{len(paths)}</dd>" in html


def test_public_counts_match_coverage_matrix():
    symbols = (ROOT / "docs/SYMBOLS_INDEX.md").read_text(encoding="utf-8")
    scopes = int(re.search(r"^\| Scopes \| (\d+) \|$", symbols, re.M).group(1))
    matrix = json.loads((ROOT / "docs/NORMATIVE_COVERAGE.json").read_text(encoding="utf-8"))
    modules = matrix["summary"]["modules"]
    total = modules["total_in_src"]
    validated = modules["by_state"]["validado_aeat"]
    audited = modules["by_state"]["auditado"]
    landing = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    simulator = (ROOT / "web/index.html").read_text(encoding="utf-8")
    assert not re.search(r"validado_aeat\s*=\s*0\b", landing + simulator)
    assert f"<dd>{scopes:,}</dd>".replace(",", ".") in landing
    assert f"<dd>{total}</dd>" in landing
    assert f"{total} módulos Catala" in landing
    for count, state in ((validated, "validado_aeat"), (audited, "auditado")):
        assert f"{count} módulos en <code>{state}</code>" in landing
    assert f"{validated}/{total} <code>validado_aeat</code> y {audited} <code>auditado</code>" in simulator
