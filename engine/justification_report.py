"""Justificante local para la ruta de ingesta Individual2025 (Madrid y Galicia).

generate_justification_report(package, directorio, confirmed=True, generated_on=fecha)
repite la confirmación y genera tres representaciones de la misma evidencia. La fecha
es explícita para poder reproducir el documento. No admite casillas suministradas por
el llamante. Un expediente anterior solo puede aportar exclusiones al anexo.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from datetime import date
from hashlib import sha256
from html import escape
from io import BytesIO
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from typing import Literal

import pymupdf as fitz

import vertical_catala as vc
import vertical_coverage as coverage
from ingest import ConfirmationPackage, Record, VerifiedFiscalDossier, finalize_irpf
from ingest.amounts import amount_tokens, parse_cents
from ingest.coherence import euros
from ingest.confirmation import Individual2025, reported_amounts
from ingest.firewall import _category, _verify
from tax_optimizer import compare_individual_2025
from vertical_irpf_2025 import _REGIONS, evaluate_irpf_2025


@dataclass(frozen=True)
class JustificationReport:
    tex_path: Path
    md_path: Path
    pdf_path: Path
    pdf_engine: Literal["latex", "pymupdf_fallback"]
    package_sha256: str
    coverage_state: str


@dataclass(frozen=True)
class Table:
    headers: tuple[str, ...]
    widths: tuple[int, ...]  # porcentajes
    rows: list[tuple[str, ...]]
    money: bool = False  # última columna


@dataclass(frozen=True)
class Section:
    title: str
    blocks: list[str | Table]
    new_page: bool = False


def _fingerprint(package: ConfirmationPackage, facts: dict) -> str:
    """JSON canónico de las entradas, evidencias, respuestas y vista previa aceptada."""
    review = package._dossier._review
    data = {
        "year": package._dossier.tax_year, "case": asdict(package._case), "facts": facts,
        "documents": [doc.file_sha256 for doc in review.documents],
        "decisions": [(code, row.KIND, asdict(row), answer) for code, row, answer in review.decisions],
        "items": [dict(kind=item.record.KIND, **asdict(item)) for item in package.items],
        "effect_on": package.effect_on, "initial_cents": package.initial_cents,
        "preview_cents": package.preview_cents,
    }
    raw = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=date.isoformat)
    return sha256(raw.encode()).hexdigest()


# Referencias de la ruta individual sin donativos, menores ni planes. Los identificadores
# permiten citar varias fuentes en una casilla sin truncar los nombres ni las huellas.
def _sources(region: str, backend: str) -> tuple[Table, str]:
    scale, scale_scope, minimum, minimum_scope = _REGIONS[region]
    regional = ("Madrid DL 1/2010", "2", "1") if region == "MD" else ("Galicia DL 1/2011", "4 bis", "4")
    law, minimum_article, scale_article = regional
    community = minimum.split("_")[0]

    def regional_article(suffix):
        return f"{law}, art. {minimum_article}" + (f" {suffix}" if region == "MD" else "")

    scopes = {
        "T1": ("Employment_net_2025", "DeductibleEmploymentExpenses2025", "19 y RIRPF 10-11"),
        "T2": ("Employment_net_2025", "EmploymentIncomeReduction2025", "20"),
        "T3": ("Employment_net_2025", "NetEmploymentIncome2025", "19-20"),
        "A1": ("Movable_capital_income_2025", "SavingsMovableCapital2025", "25"),
        "A2": ("Movable_capital_income_2025", "NetMovableCapitalIncome2025", "26"),
        "F1": ("Capital_gains_rules_2025", "CapitalGainOrLoss2025", "33-37"),
        "F2": ("Capital_gains_exemptions_2025", "NetCapitalGainsAndLosses2025", "38-39 y DT 9.ª"),
        "I1": ("Real_estate_income_2025", "NetRealEstateIncome_2025", "22-24"),
        "I2": ("Imputed_income_2025", "ImputedRealEstateIncome2025", "85"),
        "I3": ("Real_estate_income_2025", "RealEstateDeductibleExpenses_2025", "23.1"),
        "I4": ("Real_estate_income_2025", "ResidentialLeaseReduction_2025", "23.2"),
        "I5": ("Real_estate_income", "RealEstateDeductibleExpenses", "23.1"),
        "B1": ("Tax_bases_integration_2025", "GeneralTaxBase2025", "48"),
        "B2": ("Tax_bases_integration_2025", "SavingsTaxBase2025", "49"),
        "B3": ("Joint_filing_2025", "JointFilingReduction2025", "84"),
        "B4": ("Tax_base_reductions_2025", "TaxableBases2025", "50"),
        "M1": ("Minimo_personal_2025", "TaxpayerPersonalAllowance2025", "57"),
        "M2": (minimum, minimum_scope, f"{law}, art. {minimum_article}"),
        "M3": ("Minimo_personal_2025", "DescendantsAllowance2025", "58 y 61"),
        "M4": ("Minimo_personal_2025", "AscendantsAllowance2025", "59 y 61"),
        "M5": ("Minimo_personal_2025", "DisabilityAllowance2025", "60 y 61"),
        "M6": (minimum, f"{community}DescendantsAllowance2025", regional_article("bis")),
        "M7": (minimum, f"{community}AscendantsAllowance2025", regional_article("ter")),
        "M8": (minimum, f"{community}DisabilityAllowance2025", regional_article("quater")),
        "M9": ("Minimo_personal_2025", "TotalPersonalAndFamilyAllowance2025", "56"),
        "M10": ("Minimo_personal_2025", "AllowanceGeneratingDescendants2025", "58 y 61"),
        "M11": ("Minimo_personal_2025", "AllowanceGeneratingAscendants2025", "59 y 61"),
        "M12": ((minimum, "GaliciaPersonalAndFamilyAllowance2025", regional_article(""))
                if region == "GA" else ("Minimo_personal_2025", "TotalPersonalAndFamilyAllowance2025", "56")),
        "C1": ("State_gross_tax_2025", "StateGrossTax2025", "62-66"),
        "C2": (scale, scale_scope, f"{law}, art. {scale_article}"),
        "C3": ("State_deductions_2025", "StateNetTaxLiability2025", "67"),
        "R1": ("Filing_obligation_and_modelo100_2025", "Modelo100StateReturn2025", "79 y 97"),
    }
    entries = coverage.load()
    rows, states = [], set()
    for key, (module, scope, article) in scopes.items():
        path = vc.module_path(module)
        if not path or f"declaration scope {scope}:" not in path.read_text(encoding="utf-8"):
            raise ValueError(f"No se puede acreditar {module}.{scope}")
        state = coverage.state_of(vc.relative_module_path(module), entries) or "sin cobertura"
        states.add(state)
        if article[0].isdigit():
            article = "LIRPF art. " + article
        rows.append((key, f"{module}\n{scope}\n{vc.module_sha256(module)}", f"{article}\n{state}\n{backend}"))
    levels = ("sin cobertura", "no_computacional", "pendiente", "en_curso", "contrastado", "auditado", "validado_aeat")
    return Table(("Ref.", "Módulo / scope / SHA-256", "Norma / estado / backend"), (8, 63, 29), rows), min(states, key=levels.index)


# Se indica el consumidor de las entradas y se distinguen los agregados del adaptador.
_BOXES = {
    "0019": ("Otros gastos deducibles del trabajo", "T1"),
    "0023": ("Reducción por rendimientos del trabajo", "T2"),
    "0025": ("Trabajo neto reducido", "T1, T2, T3"),
    "0040": ("Capital mobiliario neto", "A1, A2"),
    "0089": ("Renta inmobiliaria imputada", "I2"),
    "0102": ("Ingresos íntegros por alquiler", "I1"),
    "0107": ("Financiación y reparaciones aplicadas", "I3, I5"),
    "0108": ("Financiación y reparaciones pendientes", "I3, I5"),
    "0116": ("Saldos de dudoso cobro deducibles", "I3, I5"),
    "0131": ("Amortización del inmueble", "I5"),
    "0149": ("Rendimiento neto del alquiler", "I1, I3, I5"),
    "0150": ("Reducción por alquiler de vivienda", "I4"),
    "0152": ("Rendimiento mínimo por parentesco", "I2"),
    "0153": ("Capital inmobiliario neto (clave interna, AEAT 0156)", "I1"),
    "0154": ("Rendimiento neto reducido del alquiler", "I1, I4"),
    "0155": ("Suma de rentas inmobiliarias imputadas", "I2"),
    "0156": ("Suma del capital inmobiliario neto reducido", "I1, I4"),
    "0324": ("Fondos, suma de ganancias", "F1"),
    "0325": ("Fondos, suma de pérdidas en valor absoluto", "F1"),
    "0336": ("Saldo de ganancias y pérdidas del ahorro", "F1, F2"),
    "0435": ("Base imponible general", "T3, I1, I2, F2, B1"),
    "0460": ("Base imponible del ahorro", "A2, F2, B2"),
    "0461": ("Reducción por tributación conjunta", "B3"),
    "0465": ("Aportación a plan de pensiones individual", "B4"),
    "0468": ("Reducción por previsión social aplicada", "B4"),
    "0491": ("Reducción conjunta aplicada en base general", "B3"),
    "0505": ("Base liquidable general", "B1, B3, B4"),
    "0506": ("Reducción conjunta aplicada en ahorro", "B3"),
    "0510": ("Base liquidable del ahorro", "B2, B3, B4"),
    "0511": ("Mínimo personal estatal", "M1"),
    "0512": ("Mínimo personal autonómico", "M2"),
    "0513": ("Mínimo estatal por descendientes", "M3"),
    "0514": ("Mínimo autonómico por descendientes", "M6, M10"),
    "0515": ("Mínimo estatal por ascendientes", "M4"),
    "0516": ("Mínimo autonómico por ascendientes", "M7, M11"),
    "0517": ("Mínimo estatal por discapacidad", "M5"),
    "0518": ("Mínimo autonómico por discapacidad", "M8, M10, M11"),
    "0519": ("Mínimo estatal", "M1, M3-M5, M9"),
    "0520": ("Mínimo autonómico", "M2, M6-M8, M12"),
    "0521": ("Mínimo estatal en base general", "M1, C1"),
    "0522": ("Mínimo estatal en ahorro", "M1, C1"),
    "0523": ("Mínimo autonómico en base general", "M2, C1"),
    "0524": ("Mínimo autonómico en ahorro", "M2, C1"),
    "0540": ("Gravamen estatal del ahorro", "M1, C1"),
    "0541": ("Gravamen autonómico del ahorro", "M2, C1"),
    "0545": ("Cuota íntegra estatal", "C1"),
    "0546": ("Cuota íntegra autonómica, general más 0541", "C2, C1"),
    "0552": ("Deducción estatal por donativos", "C3"),
    "0553": ("Deducción autonómica por donativos", "C2, C3"),
    "0570": ("Cuota líquida estatal", "C3"),
    "0571": ("Cuota líquida autonómica, traslado de 0546", "C2, C1"),
    "0585": ("Cuota líquida total (clave interna, AEAT 0587)", "R1"),
    "0595": ("Cuota resultante de la autoliquidación", "R1"),
    "0609": ("Retenciones confirmadas, entrada", "R1"),
    "0610": ("Cuota diferencial", "R1"),
    "0670": ("Resultado de la declaración", "R1"),
    "0724": ("Deducción total por donativos", "C3"),
}


def _quote(row: Record) -> str:
    """Solo fragmentos monetarios literales, como en la ingesta MCP. El texto libre puede contener PII."""
    ref = row.provenance
    cells = ref.raw_quote.split(" ; ") if ref.extractor_layer == "structured_file" else [ref.raw_quote]
    tokens = []
    for cell in cells:
        if ref.extractor_layer == "structured_file" and parse_cents(cell) is not None:
            tokens.append(cell)
        else:
            tokens.extend(match[1] for match in amount_tokens(cell))
    amounts = {abs(n) for n in reported_amounts(row).values()}
    amounts.update([n * row.holders_count for n in amounts])
    snippets = [token for token in tokens if (value := parse_cents(token)) is not None
                and any(abs(abs(value) - n) < row.holders_count for n in amounts)]
    if not snippets:
        raise ValueError("No hay un fragmento monetario verificable en la cita")
    return " […] ".join(snippets)


_ROUTES = {
    "employment_income": "Trabajo · T1-T3, R1",
    "interest_income": "Intereses · A1, R1",
    "dividend_or_fixed_income": "Dividendos · A1-A2, R1",
    "security_disposal": "Fondos · F1, R1",
    "account_balance": "Saldo sin efecto en IRPF",
}
_LAYERS = {"structured_file": "Tabla", "geometric": "Texto", "ocr_vlm": "OCR/VLM"}
_FIELDS = {
    "gross_cents": "Íntegro", "withholding_cents": "Retención", "spanish_withholding_cents": "Retención",
    "social_security_cents": "Seguridad Social", "custody_expenses_cents": "Custodia",
    "acquisition_value_cents": "Compra", "disposal_value_cents": "Venta", "expenses_cents": "Gastos",
    "balance_dec31_cents": "Saldo", "q4_average_balance_cents": "Saldo medio",
}


def _documents(package: ConfirmationPackage, excluded: VerifiedFiscalDossier | None) -> list[Section]:
    dossier = package._dossier
    review = dossier._review
    ids = {}

    def document(digest):
        return ids.setdefault(digest, f"D{len(ids) + 1:02d}")

    rows = []
    for item in package.items:
        row, ref = item.record, item.source
        checks = [c.category for c in dossier.reconciliations
                  if c.file_sha256 == ref.file_sha256 and ref.page in c.pages
                  and c.section_id in (None, ref.section_id) and c.category in (_category(row), "retenciones")]
        status = "Cuadra " + ", ".join(dict.fromkeys(checks)) if checks else "Sin subtotal"
        answers = [f"{code} = {answer}" for code, original, answer in review.decisions
                   if original.provenance == ref and original.KIND == row.KIND]
        amounts = "\n".join(f"{_FIELDS[k]} {euros(v)}" for k, v in item.amounts.items())
        if row.holders_count > 1:
            answers.append(f"{row.holders_count} titulares, parte individual")
        origin = f"{document(ref.file_sha256)} · pág. {ref.page} · {_LAYERS[ref.extractor_layer]}"
        rows.append((f"{origin}\n{_ROUTES[row.KIND]}\n«{_quote(row)}»",
                     amounts, "\n".join([status, "Confirmada", *answers]), item.effect_euros))
    blocked = []
    for issue in dossier.issues:
        if issue.code in ("duplicate_file", "duplicate_record"):
            for doc in review.documents:
                if doc.file_name == issue.file_name:
                    blocked.append((document(doc.file_sha256), str(issue.page or "—"), issue.record_kind, issue.code))
                    break
    if excluded is not None:
        if excluded.tax_year != dossier.tax_year:
            raise ValueError("El anexo de exclusiones pertenece a otro ejercicio")
        if not excluded._review or _verify(excluded._review, excluded.tax_year) != excluded:
            raise ValueError("No se puede verificar el anexo de exclusiones")
        for row in dict.fromkeys(excluded.blocked_by_unknown + excluded.held_records + excluded.rejected_records):
            ref = row.provenance
            if any((item.source.file_sha256, item.source.page, item.source.raw_quote) ==
                   (ref.file_sha256, ref.page, ref.raw_quote) for item in package.items):
                raise ValueError("La misma partida figura como confirmada y excluida")
            reason = "no_lo_se" if row in excluded.blocked_by_unknown else (
                "Rechazada" if row in excluded.rejected_records else "Pendiente")
            blocked.append((document(ref.file_sha256), str(ref.page), row.KIND, reason))
        for doc in excluded._review.documents:
            if doc.file_name in excluded._review.unknown_totals:
                blocked.append((document(doc.file_sha256), "—", "Total sin identificar", "no_lo_se"))
    return [
        Section("Origen documental y confirmaciones", [
            "Las citas conservan solo los fragmentos monetarios literales. El efecto es el cambio en 0670 al "
            f"incorporar cada partida por orden, partiendo de {euros(package.initial_cents)}.",
            Table(("Documento y cita", "Importes atribuidos", "Cuadre y decisión", "Efecto"),
                  (30, 25, 30, 15), rows, True),
        ], True),
        Section("Partidas bloqueadas o excluidas", [
            "El anexo de exclusiones procede de una revisión separada y queda fuera del paquete confirmado."
            if excluded is not None else "",
            Table(("Documento", "Página", "Partida", "Motivo"), (18, 12, 38, 32), blocked)
            if blocked else "No constan exclusiones.",
        ]),
        Section("Documentos fuente", [
            Table(("Ref.", "SHA-256 del archivo original"), (12, 88), [(key, sha) for sha, key in ids.items()]),
        ]),
    ]


def _sections(package, facts, boxes, generated_on, digest, excluded):
    region = facts["region"]
    community = {"MD": "Madrid", "GA": "Galicia"}[region]
    sources, state = _sources(region, boxes["backend"])
    if {key for key in boxes if key.isdigit()} != _BOXES.keys():
        raise ValueError("Ha cambiado el contrato de casillas de IRPF 2025")
    summary = [("0545", "Cuota íntegra estatal"), ("0546", "Cuota íntegra autonómica"),
               ("0587", "Cuota líquida total"), ("0609", "Retenciones"),
               ("0610", "Cuota diferencial"), ("0670", "Resultado de la declaración")]
    simulations = compare_individual_2025(facts, boxes)
    steps = [(key, label, refs, euros(boxes[key])) for key, (label, refs) in _BOXES.items()]
    return [
        Section("Justificante de liquidación", [
            f"Ejercicio 2025 · {community} ({region}) · Individual · Titular anonimizado",
            f"Generación {generated_on.isoformat()} · Backend Catala {boxes['backend']} · Cobertura global {state}",
            Table(("Casilla", "Resumen del Modelo 100", "Importe"), (15, 60, 25), [
                (key, label, euros(boxes['0585' if key == '0587' else key])) for key, label in summary
            ], True),
            "Un resultado negativo corresponde a una devolución. Un resultado positivo corresponde a un ingreso.",
            "SHA-256 del paquete confirmado", digest,
        ]),
        Section("Simulaciones informativas", [
            "Ninguna palanca de esta comparación tiene contraste oficial al céntimo (validado_aeat).",
            Table(("Palanca ya incluida", "Ahorro aislado"), (75, 25),
                  [(s["palanca"], euros(s["ahorro_centimos"])) for s in simulations], True)
            if simulations else "No se han evaluado alternativas.",
            "Catala ha evaluado los escenarios con el backend python. Los efectos aislados no se suman."
            if simulations else "",
        ]),
        Section("Integridad y alcance", [
            "Quod ha repetido la liquidación en Catala y comprobado el resultado aceptado. Ninguna IA "
            "ha realizado cálculos fiscales. La ingesta verifica y agrega datos. El adaptador enlaza las "
            "salidas y agrupa importes en céntimos.",
            "La cobertura es la menor de los módulos citados en docs/COVERAGE.md. La validación de un "
            "módulo no acredita el expediente completo. Este justificante no constituye presentación ante la AEAT.",
        ]),
        *_documents(package, excluded),
        Section("Decisiones del Modelo 100", [
            Table(("Clave", "Concepto", "Referencias", "Importe"), (11, 51, 22, 16), steps, True),
            f"Reducción conjunta (B3) {euros(boxes['joint_reduction_2025'])}. "
            f"Pérdida del ahorro pendiente (B2) {euros(boxes['pending_savings_loss'])}.",
            "C1 distribuye el mínimo estatal y el autonómico en dos ejecuciones. "
            "C2 aporta el gravamen general autonómico. Las claves de entrada citan el scope que las recibe.",
        ], True),
        Section("Fuentes Catala · Rendimientos y ganancias", [
            "Las huellas corresponden a los archivos fuente locales. LIRPF designa la Ley 35/2006 "
            "y RIRPF el Real Decreto 439/2007. La cobertura se consulta por módulo en docs/COVERAGE.md.",
            replace(sources, rows=sources.rows[:9]),
            f"F1 procesa los reembolsos por lote. Número de lotes en 0324 y 0325 · {len(facts['fund_values'])}.",
        ], True),
        Section("Fuentes Catala · Bases y cuotas", [
            replace(sources, rows=sources.rows[9:]),
        ], True),
    ], state


_LATEX = str.maketrans({
    **{ch: "\\" + ch for ch in "%&$#_{}"},
    "~": r"\textasciitilde{}", "^": r"\textasciicircum{}", "\\": r"\textbackslash{}",
    "€": r"\texteuro{}",
})


def escape_latex(text: str) -> str:
    return text.translate(_LATEX)


def _tex(text):
    if re.fullmatch("[a-f0-9]{64}", text):
        return r"\digest{" + text + "}"
    return escape_latex(text)


def _latex(sections):
    lines = []
    for index, section in enumerate(sections):
        if section.new_page:
            lines.append(r"\clearpage")
        title = r"\chaptertitle" if not index or section.new_page else r"\subtitle"
        lines.append(title + "{" + _tex(section.title) + "}")
        for block in section.blocks:
            if isinstance(block, str):
                lines.append(_tex(block) + r"\par")
                continue
            columns = []
            for i, width in enumerate(block.widths):
                align = r"\raggedleft" if block.money and i == len(block.widths) - 1 else r"\raggedright"
                columns.append(r">{" + align + r"\arraybackslash}p{\dimexpr" +
                               f"{width / 100:.2f}" + r"\linewidth-2\tabcolsep\relax}")
            lines.extend([r"{\small\begin{longtable}{" + "".join(columns) + "}", r"\toprule",
                          " & ".join(r"\textbf{" + _tex(s) + "}" for s in block.headers) + r" \\",
                          r"\midrule\endhead"])
            for row in block.rows:
                lines.append(" & ".join(r"\newline ".join(map(_tex, cell.split("\n"))) for cell in row) + r" \\")
            lines.append(r"\bottomrule\end{longtable}}")
    template = Path(__file__).with_name("templates") / "justificante_irpf.tex"
    return template.read_text(encoding="utf-8").replace("% QUOD_BODY", "\n".join(lines))


def _markdown(sections):
    def row(cells):
        return "| " + " | ".join(escape(s).replace("|", r"\|").replace("\n", "<br>") for s in cells) + " |"

    lines = []
    for index, section in enumerate(sections):
        lines.extend([("## " if index else "# ") + section.title, ""])
        for block in section.blocks:
            if isinstance(block, Table):
                lines.extend([row(block.headers), row(["---"] * (len(block.headers) - 1) +
                                                      ["---:" if block.money else "---"])])
                lines.extend(map(row, block.rows))
            elif block:
                lines.append(block)
            lines.append("")
    return "\n".join(lines)


_CSS = """
body {font: 10pt sans-serif; color: #15334b; margin: 0; line-height: 1.28}
h1 {font-size: 21pt; margin: 0 0 12pt}
h2 {font-size: 14pt; color: #006961; margin: 17pt 0 5pt}
p {margin: 6pt 0}
table {border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 9pt}
th, td {padding: 4pt 3pt; text-align: left; vertical-align: top; border-bottom: 0.5pt solid #d5dfe6}
th {background-color: #e6f3f1; color: #005950}
.money {text-align: right}
code {font: 7.5pt monospace}
"""


def _html_table(table, available_width):
    def cell(text, width, tag, right):
        content = "<br>".join(f"<code>{s}</code>" if re.fullmatch("[a-f0-9]{64}", s) else escape(s)
                              for s in text.split("\n"))
        # Story necesita puntos en las celdas. Descontar los márgenes interiores y bordes.
        points = width * available_width / 100 - 7
        alignment = "money" if right else ""
        return f'<{tag} style="width:{points}pt" class="{alignment}">{content}</{tag}>'

    rows = []
    for n, row in enumerate([table.headers, *table.rows]):
        cells = [cell(text, width, "td" if n else "th", table.money and i == len(row) - 1)
                 for i, (text, width) in enumerate(zip(row, table.widths, strict=True))]
        rows.append("<tr>" + "".join(cells) + "</tr>")
    return "<table>" + "".join(rows) + "</table>"


def _fallback(sections):
    a4 = fitz.paper_rect("a4")
    frame = a4 + (47, 57, -47, -47)
    pages = [""]
    for section in sections:
        if section.new_page:
            pages.append("")
        tag = "h1" if not pages[-1] else "h2"
        pages[-1] += f"<{tag}>{escape(section.title)}</{tag}>"
        for block in section.blocks:
            if isinstance(block, Table):
                pages[-1] += _html_table(block, frame.width)
            elif block:
                pages[-1] += f"<p>{escape(block)}</p>"
    output = BytesIO()
    writer = fitz.DocumentWriter(output)
    for html in pages:
        story = fitz.Story(html=html, user_css=_CSS)
        more = True
        while more:
            device = writer.begin_page(a4)
            more, _ = story.place(frame)
            story.draw(device)
            writer.end_page()
    writer.close()
    with fitz.open(stream=output.getvalue(), filetype="pdf") as doc:
        for i, page in enumerate(doc, 1):
            page.insert_text((47, 35), "QUOD    /    IRPF    /    MODELO 100", fontsize=9, color=(0, .4, .38))
            page.insert_text((498, 813), f"{i}   /   {len(doc)}", fontsize=9)
        return doc.tobytes(no_new_id=True, deflate=True)


def _compile(tex: Path, generated_on: date) -> bool:
    epoch = str((generated_on - date(1970, 1, 1)).days * 86400)
    for name in ("tectonic", "pdflatex", "xelatex", "lualatex"):
        binary = shutil.which(name)
        if not binary:
            continue
        flags = (["--only-cached", "--untrusted"] if name == "tectonic" else
                 ["-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error"])
        pdf = tex.with_suffix(".pdf")
        pdf.unlink(missing_ok=True)
        try:
            subprocess.run([binary, *flags, tex.name], cwd=tex.parent, timeout=40, check=True,
                           env={**os.environ, "SOURCE_DATE_EPOCH": epoch, "TZ": "UTC"},
                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            with fitz.open(pdf) as doc:
                if doc.is_pdf and doc.page_count and doc[0].get_text().strip():
                    return True
        except (OSError, subprocess.SubprocessError, fitz.FileDataError, fitz.FileNotFoundError, fitz.EmptyFileError):
            continue
    return False


def generate_justification_report(
    package: ConfirmationPackage, output_dir: Path | str, *, generated_on: date, confirmed: bool = False,
    backend: Literal["python", "c"] = "python", excluded: VerifiedFiscalDossier | None = None,
) -> JustificationReport:
    """Vuelve a liquidar antes de escribir. Con C exige paridad íntegra con la confirmación Python."""
    if not isinstance(package._case, Individual2025):
        raise ValueError("Se requiere una declaración individual de 2025")
    facts, boxes = finalize_irpf(package, confirmed=confirmed)
    if backend != "python":
        actual = evaluate_irpf_2025(facts, backend=backend)
        if actual != {**boxes, "backend": backend}:
            raise ValueError("El backend no reproduce las casillas confirmadas")
        boxes = actual
    digest = _fingerprint(package, facts)
    sections, state = _sections(package, facts, boxes, generated_on, digest, excluded)
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=directory) as work:
        tex = Path(work) / "justificante_irpf.tex"
        md, pdf = tex.with_suffix(".md"), tex.with_suffix(".pdf")
        tex.write_text(_latex(sections), encoding="utf-8")
        md.write_text(_markdown(sections), encoding="utf-8")
        engine = "latex"
        if not _compile(tex, generated_on):
            pdf.write_bytes(_fallback(sections))
            engine = "pymupdf_fallback"
        for file in (tex, md, pdf):
            file.chmod(0o600)
            file.replace(directory / file.name)
    return JustificationReport(directory / tex.name, directory / md.name, directory / pdf.name, engine, digest, state)
