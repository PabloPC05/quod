"""Evidencia sintética, con ingesta y liquidación Catala reales."""

from dataclasses import replace
from datetime import date
from hashlib import sha256
import re
import shutil
import unicodedata

import pymupdf as fitz
import pytest

import bridge
import justification_report as report
import vertical_catala as vc
import vertical_coverage as coverage
from ingest import (
    ConfirmationRequired, apply_clarifications, build_confirmation_package, clarification_questions,
    extract_structured, finalize_irpf, ingest_documents, normalize, verify,
)
from ingest.confirmation import Individual2025
from test_ingest_pipeline import at, make_pdf
from vertical_irpf_2025 import evaluate_irpf_2025


DAY = date(2026, 12, 29)
INTERESTS = b"Titular;NIF;Intereses;Retencion\nPRUEBA FICTICIA;00000000T;100,00;14,00\nTOTAL;;100,00;14,00"
needs_build = pytest.mark.skipif(
    not all(vc.available(p) for p in ("lirpf_2026", "lirpf_2025", "ccaa_2025")), reason="falta clerk build",
)


def dossier():
    pdf = make_pdf(at(40, 700, "Certificado anual"), "".join(
        at(40, 700 - 14 * i, line) for i, line in enumerate([
            "Reembolso de fondos de inversión",
            "ISIN  Fecha adquisición  Valor adquisición  Fecha transmisión  Valor transmisión  Retención",
            "ES0000000001  01/05/2024  1.000,00  30/06/2025  1.200,00  38,00",
        ])
    ))
    documents = [
        ("sueldo.csv", b"Salario bruto;Seguridad social;Retencion\n32.000,00;2.000,00;5.600,00"),
        ("00000000T.csv", INTERESTS),
        ("dividendos.csv", b"Dividendos;Retencion;Gastos\n400,00;76,00;10,00"),
        ("fondo.pdf", pdf),
    ]
    draft = ingest_documents(documents, tax_year=2025)
    question, = clarification_questions(draft)
    assert question.code == "withholding_rate_mismatch"
    return apply_clarifications(draft, {question.question_id: "si"})


def package(region="MD"):
    return build_confirmation_package(dossier(), Individual2025(region, date(1980, 3, 5)))


def read_pdf(path):
    with fitz.open(path) as pdf:
        assert pdf.is_pdf and pdf.page_count > 0
        pages = [page.get_text() for page in pdf]
        assert all(page.strip() for page in pages)
        return unicodedata.normalize("NFKC", "\n".join(pages))


@needs_build
@pytest.mark.parametrize("region,name", [("MD", "Madrid"), ("GA", "Galicia")])
def test_complete_report(tmp_path, region, name):
    preview = package(region)
    facts, boxes = finalize_irpf(preview, confirmed=True)
    assert boxes == evaluate_irpf_2025(facts, backend="python")
    assert boxes["0040"] == 49000 and boxes["0324"] == 20000 and boxes["0670"] < 0
    assert len(preview.items) == 4
    first, second = [report.generate_justification_report(
        preview, tmp_path / directory, generated_on=DAY, confirmed=True,
    ) for directory in ("a", "b")]
    assert first.md_path.read_bytes() == second.md_path.read_bytes()
    assert first.tex_path.read_bytes() == second.tex_path.read_bytes()
    assert first.pdf_path.read_bytes() == second.pdf_path.read_bytes()
    assert first.pdf_engine == second.pdf_engine
    assert first.pdf_engine in ("latex", "pymupdf_fallback")
    if shutil.which("pdflatex"):
        assert first.pdf_engine == "latex"
    assert first.coverage_state == "auditado"
    assert re.fullmatch("[a-f0-9]{64}", first.package_sha256)
    pdf = read_pdf(first.pdf_path)
    md = first.md_path.read_text()
    tex = first.tex_path.read_text()
    for text in (tex.replace("~", " "), md, pdf):
        # El preámbulo LaTeX declara la codificación de fuente T1.
        body, appendix = text.split(r"\begin{document}")[-1].split("Parte II", 1)
        body, appendix = " ".join(body.split()), " ".join(appendix.split())
        assert name in body and DAY.isoformat() in body and first.package_sha256 in appendix
        assert "Parte I" in body and "Resultado a devolver" in body
        assert "Anexo técnico" in appendix and "SHA-256" in appendix
        assert "Simulaciones informativas" in appendix and "Catala" in appendix
        assert not re.search(r"SHA-256|backend|Catala|python|\b[TAR]\d\b|[0-9a-f]{64}|withholding", body, re.I)
        assert "Partidas excluidas" not in body and "Capital inmobiliario" not in body
        assert "D03, pág. 1" in body and "D04, pág. 2" in body
        assert "19.2.a" in body and "19.2.f" in body and "26.1.a" in body
        assert "00000000T" not in text and "PRUEBA FICTICIA" not in text and "1980-03-05" not in text
        assert "32.000,00" in text and "pág. 2" in text
        for item in preview.items:
            assert item.source.file_sha256 in appendix
    assert "booktabs" in tex and r"State\_gross\_tax\_2025" in tex
    assert "confirmó la retención del justificante" in md and "Se computan 14,00 €" in md
    assert "Subtotales verificados de intereses y retenciones." in md
    assert "gastos de custodia de D03, pág. 1" in md and "Reducen en 10,00 €" in md
    assert "no procede la reducción del art. 20" in md
    assert ("art. 2 del Decreto Legislativo 1/2010" if region == "MD" else
            "art. 4 bis del Decreto Legislativo 1/2011") in md
    assert r"\clearpage" + "\n" + r"\chaptertitle{Parte II" in tex
    with fitz.open(first.pdf_path) as doc:
        page = next(i for i, p in enumerate(doc) if "Parte II" in p.get_text())
        assert page > 0 and "Alcance" in doc[page-1].get_text()
        assert "Alcance" not in doc[page].get_text()
    summary = md.split("## Rendimientos del trabajo")[0]
    assert re.findall(r"^\| (\d{4}) \|", summary, re.M) == ["0545", "0546", "0587", "0609", "0610", "0670"]
    assert "| Documento | Página | Concepto e importes acreditados | Decisión | Impacto en cuota |" in md
    assert "Simulaciones informativas" in md and "gastos_de_custodia | 1,90 €" in md
    assert "no constituye presentación ante la AEAT" in md
    for key, cents in boxes.items():
        if not key.isdigit():
            continue
        if key in ("0153", "0585") or (not cents and key not in ("0545", "0546", "0609", "0610", "0670")):
            assert f"| {key} |" not in md
            if key != "0585":
                continue
        number = "0587" if key == "0585" else key
        amount = f"{cents / 100:,.2f}".translate(str.maketrans(",.", ".,")) + " €"
        assert re.search(rf"^\| {number} \| .* \| {re.escape(amount)} \|$", md, re.M)
        assert number in pdf and amount in pdf
    assert "Modelo100StateReturn2025" in pdf and f"{name}GeneralScale2025" in pdf
    for module in (f"{name}_scale_2025", f"{name}_minimum_2025", "State_gross_tax_2025",
                   "Filing_obligation_and_modelo100_2025"):
        digest = sha256(vc.module_path(module).read_bytes()).hexdigest()
        state = coverage.state_of(vc.relative_module_path(module))
        assert module in pdf and digest in pdf and state in pdf
        assert any(module in line and digest in line and state in line and "python" in line for line in md.splitlines())


@needs_build
def test_unknown_is_separate_and_fallback_is_reproducible(tmp_path, monkeypatch):
    draft = ingest_documents([("otro.csv", b"Intereses;Retencion\n855,00;2,00")], tax_year=2025)
    question, = clarification_questions(draft)
    blocked = apply_clarifications(draft, {question.question_id: "no_lo_se"})
    with pytest.raises(ConfirmationRequired):
        build_confirmation_package(blocked, Individual2025("MD", date(1980, 3, 5)))
    preview = package()
    monkeypatch.setattr(shutil, "which", lambda name: None)
    a, b = [report.generate_justification_report(
        preview, tmp_path / folder, confirmed=True, generated_on=DAY, excluded=blocked,
    ) for folder in ("a", "b")]
    assert a.pdf_engine == "pymupdf_fallback"
    assert a.pdf_path.read_bytes() == b.pdf_path.read_bytes()
    for text in (a.md_path.read_text(), a.tex_path.read_text(), read_pdf(a.pdf_path)):
        section = text.split("Partidas excluidas o bloqueadas")[1].split("Parte II")[0]
        assert "no podía confirmar" in " ".join(section.split())
        assert "no_lo_se" not in text and "855,00" not in text
        assert blocked.blocked_by_unknown[0].provenance.file_sha256 in text
        assert "-456,78" in text


@needs_build
def test_cannot_bypass_confirmation_or_tamper(tmp_path):
    preview = package()
    for obj, confirmed in [(preview, False), (preview, 1), (replace(preview, preview_cents=0), True)]:
        with pytest.raises(ConfirmationRequired):
            report.generate_justification_report(obj, tmp_path, generated_on=DAY, confirmed=confirmed)
    assert not list(tmp_path.iterdir())


@needs_build
def test_missing_coverage_and_broken_compiler(tmp_path, monkeypatch):
    preview = package()
    entries = coverage.load()
    del entries[vc.relative_module_path("Madrid_scale_2025")]
    monkeypatch.setattr(coverage, "load", lambda: entries)
    monkeypatch.setattr(shutil, "which", lambda name: "/missing/pdflatex" if name == "pdflatex" else None)
    result = report.generate_justification_report(preview, tmp_path, generated_on=DAY, confirmed=True)
    assert result.coverage_state == "sin cobertura"
    assert result.pdf_engine == "pymupdf_fallback"
    assert "Cobertura global sin cobertura" in read_pdf(result.pdf_path)


@needs_build
def test_an_unknown_answer_cannot_also_appear_as_confirmed(tmp_path):
    draft = ingest_documents(
        [("otro_nombre.csv", INTERESTS)],
        tax_year=2025,
    )
    question, = clarification_questions(draft)
    blocked = apply_clarifications(draft, {question.question_id: "no_lo_se"})
    with pytest.raises(ValueError, match="confirmada y excluida"):
        report.generate_justification_report(package(), tmp_path, generated_on=DAY, confirmed=True, excluded=blocked)
    assert not list(tmp_path.iterdir())


@needs_build
@pytest.mark.skipif(not all(bridge.available(p) for p in ("lirpf_2025", "ccaa_2025")), reason="falta backend C")
def test_c_matches_confirmed_python_and_hash_depends_on_package(tmp_path):
    preview = package("GA")

    def generate(obj, backend):
        return report.generate_justification_report(obj, tmp_path / backend, generated_on=DAY,
                                                    confirmed=True, backend=backend)

    c = generate(preview, "c")
    assert "Backend Catala c" in read_pdf(c.pdf_path)
    assert c.package_sha256 == generate(preview, "python").package_sha256
    assert c.package_sha256 != generate(package("MD"), "python").package_sha256


def test_latex_escapes_once():
    assert report.escape_latex(r"% & $ # _ { } ~ ^ \input{f}") == (
        r"\% \& \$ \# \_ \{ \} \textasciitilde{} \textasciicircum{} \textbackslash{}input\{f\}"
    )


@pytest.mark.skipif(not shutil.which("pdflatex"), reason="pdfLaTeX opcional")
def test_template_compiles_special_characters(tmp_path):
    tex = tmp_path / "test.tex"
    tex.write_text(report._latex([report.Section("Prueba 0670", [r"% & $ # _ { } ~ ^ \input{f}"])]))
    assert report._compile(tex, DAY)
    assert "input" in read_pdf(tex.with_suffix(".pdf"))


@needs_build
def test_work_only_with_reduction_and_zero_result(tmp_path):
    draft = ingest_documents([
        ("nomina.csv", b"Salario bruto;Seguridad social;Retencion\n12.000,00;500,00;0,00"),
    ], tax_year=2025)
    preview = build_confirmation_package(draft, Individual2025("MD", date(1980, 3, 5)))
    result = report.generate_justification_report(preview, tmp_path, generated_on=DAY, confirmed=True)
    body, appendix = result.md_path.read_text().split("Parte II")
    assert "Se aplica la reducción del art. 20 LIRPF por 7.302,00 €" in body
    assert "El rendimiento neto reducido es 2.198,00 €" in body
    assert "sin ingreso ni devolución" in body and "| 0670 | Resultado de la declaración | 0,00 € |" in body
    assert "Ganancias y pérdidas" not in body and "capital mobiliario" not in body
    assert "| 0460 |" not in body and "| 0156 |" not in body and "| 0336 |" not in body
    assert "Simulaciones informativas" not in appendix and "Real_estate_income_2025" not in appendix


@needs_build
def test_extended_individual_profiles_and_personal_data(tmp_path):
    documents = [
        ("sueldo.csv", b"Salario bruto;Seguridad social;Retencion\n32.000,00;2.000,00;700,00"),
        ("plan.csv", b"pension_contribution_cents\n15000"),
        ("acciones.csv", b"listed_share_sale_cents;listed_share_cost_cents;listed_share_issuer\n80000;40000;PRIVADA"),
        ("donativos.csv", b"donations_to_foundations_cents\n10000"),
        ("local.csv", b"commercial_rent_cents\n600000"),
        ("menor.csv", b"sole_minor_birth_date\n2017-09-11"),
    ]
    docs = [normalize(source) for source in documents]
    draft = verify(docs, [extract_structured(doc, strict=True) for doc in docs], tax_year=2025)
    preview = build_confirmation_package(draft, Individual2025("MD", date(1980, 3, 5)))
    result = report.generate_justification_report(preview, tmp_path, generated_on=DAY, confirmed=True)
    md = result.md_path.read_text()
    for text in (md, result.tex_path.read_text().replace("~", " "), read_pdf(result.pdf_path)):
        assert "PRIVADA" not in text and "2017-09-11" not in text and "1980-03-05" not in text
        assert "Resultado a ingresar" in text and "5.685,48" in text
        assert "D05, pág. 1" in text and "D06, pág. 1" in text
        assert "PensionPlanReductionLimit2025" in text and "DonationsDeduction2025" in text
        assert "MadridRegionalSettlement2025" in text and "RealEstateDeductibleExpenses_2025" in text.replace(r"\_", "_")
    assert "No procede la reducción del art. 23.2" in md and "6.000,00 € (0156)" in md
    assert "La ganancia es 400,00 € (0336)" in md and "art. 2 bis" in md
    assert "«80000 […] 40000 (céntimos)»" in md and "| 0153 |" not in md
    assert "art. 85" not in md and "Imputed_income_2025" not in md


@needs_build
def test_residential_lease_and_imputed_income_paragraphs():
    # La liquidación admite estos hechos aunque la ingesta aún solo confirme alquiler comercial.
    facts = dict(region="MD", birth_date=date(1980, 3, 5), gross_employment_cents=3200000,
                 social_security_cents=200000, fund_values=(), residential_rent_cents=500000,
                 financing_expenses_cents=50000, rented_days=300, imputed_days=65,
                 cadastral_value_cents=10000000)
    boxes = evaluate_irpf_2025(facts, backend="python")
    _, sections = report._income(facts, boxes, {"employment_income": "D01, pág. 1", "real_estate": "D02, pág. 3"})
    md = report._markdown(sections)
    assert "arrendamiento (D02, pág. 3)" in md and "5.000,00 €" in md
    assert "gastos deducibles suman 500,00 €" in md
    assert "art. 23.2 LIRPF asciende a 2.250,00 € (50,00 %" in md
    assert "se imputan 356,16 € (art. 85 LIRPF" in md
    assert r"50,00 \%" in report._latex(sections)
