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
    finalize_irpf, ingest_documents,
)
from ingest.coherence import euros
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
    assert first.pdf_engine in ("latex", "pymupdf_fallback")
    assert first.coverage_state == "auditado"
    assert re.fullmatch("[a-f0-9]{64}", first.package_sha256)
    pdf = read_pdf(first.pdf_path)
    md = first.md_path.read_text()
    tex = first.tex_path.read_text()
    for text in (tex, md, pdf):
        assert name in text and DAY.isoformat() in text and first.package_sha256 in text
        assert "00000000T" not in text and "PRUEBA FICTICIA" not in text and "1980-03-05" not in text
        assert "32.000,00" in text and "pág. 2" in text
        for item in preview.items:
            assert item.source.file_sha256 in text
    assert "booktabs" in tex and r"State\_gross\_tax\_2025" in tex
    assert "withholding_rate_mismatch = si" in md and "Cuadra intereses, retenciones" in md
    assert "Simulaciones informativas" in md and "gastos_de_custodia | 1,90 €" in md
    assert "no constituye presentación ante la AEAT" in md
    for key, cents in boxes.items():
        if key.isdigit():
            assert re.search(rf"^\| {key} \| .* \| {euros(cents)} \|$", md, re.M)
            assert key in pdf and euros(cents) in pdf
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
    for text in (a.md_path.read_text(), read_pdf(a.pdf_path)):
        assert "no_lo_se" in text.split("Partidas bloqueadas o excluidas")[1]
        assert blocked.blocked_by_unknown[0].provenance.file_sha256 in text
        assert "855,00" not in text and euros(preview.preview_cents) in text
    assert r"no\_lo\_se" in a.tex_path.read_text()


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
