"""Justificante local para la ruta de ingesta Individual2025 (Madrid y Galicia).

generate_justification_report(package, directorio, confirmed=True, generated_on=fecha)
repite la confirmación y genera tres representaciones de la misma evidencia. La fecha
es explícita para poder reproducir el documento. No admite casillas suministradas por
el llamante. Un expediente anterior solo puede aportar exclusiones documentadas.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from datetime import date
from decimal import Decimal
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
from ingest.confirmation import Individual2025, reported_amounts
from ingest.firewall import _category, _share, _verify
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
    summary: bool = False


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


def _money(cents: int) -> str:
    units, fraction = divmod(abs(cents), 100)
    grouped = f"{units:,}".replace(",", ".")
    return f"{'-' if cents < 0 else ''}{grouped},{fraction:02d} €"


# Artículos de la escala general y del mínimo del contribuyente, respectivamente.
_REGIONAL_LAW = {
    "MD": ("Decreto Legislativo 1/2010 de Madrid", "1", "2"),
    "GA": ("Decreto Legislativo 1/2011 de Galicia", "4", "4 bis"),
}


def _sources(facts: dict, backend: str) -> tuple[Table, str]:
    """Llamadas directas de la liquidación final, agrupadas por archivo fuente."""
    region = facts["region"]
    scale, scale_scope, minimum, minimum_scope = _REGIONS[region]
    law, scale_article, minimum_article = _REGIONAL_LAW[region]
    scopes = {
        "Employment_net_2025": (["DeductibleEmploymentExpenses2025", "EmploymentIncomeReduction2025",
                                 "NetEmploymentIncome2025"], "LIRPF 19–20 y RIRPF 10–11"),
        "Movable_capital_income_2025": (["SavingsMovableCapital2025", "NetMovableCapitalIncome2025"],
                                        "LIRPF 25–26"),
        "Capital_gains_rules_2025": (["CapitalGainOrLoss2025"], "LIRPF 33–37"),
        "Capital_gains_exemptions_2025": (["NetCapitalGainsAndLosses2025"], "LIRPF 38–39 y DT 9.ª"),
        "Tax_bases_integration_2025": (["GeneralTaxBase2025", "SavingsTaxBase2025"], "LIRPF 48–49"),
        "Joint_filing_2025": (["JointFilingReduction2025"], "LIRPF 84"),
        "Tax_base_reductions_2025": (["TaxableBases2025"], "LIRPF 50–52"),
        "Minimo_personal_2025": (["TaxpayerPersonalAllowance2025"], "LIRPF 56–61"),
        minimum: ([minimum_scope], f"{law}, art. {minimum_article}"),
        "State_gross_tax_2025": (["StateGrossTax2025"], "LIRPF 62–66"),
        scale: ([scale_scope], f"{law}, art. {scale_article}"),
        "State_deductions_2025": (["StateNetTaxLiability2025"], "LIRPF 67–69"),
        "Filing_obligation_and_modelo100_2025": (["Modelo100StateReturn2025"], "LIRPF 79 y 97"),
    }
    if facts.get("pension_contribution_cents"):
        scopes["Tax_base_reductions_2025"][0].append("PensionPlanReductionLimit2025")
    if facts.get("sole_minor_birth_date"):
        scopes["Minimo_personal_2025"][0].extend([
            "AllowanceGeneratingDescendants2025", "DescendantsAllowance2025", "AscendantsAllowance2025",
            "DisabilityAllowance2025", "TotalPersonalAndFamilyAllowance2025",
        ])
        scopes[minimum] = ([minimum_scope, "MadridDescendantsAllowance2025", "MadridAscendantsAllowance2025",
                            "MadridDisabilityAllowance2025"], f"{law}, arts. 2 a 2 quater")
    if "commercial_rent_cents" in facts or "residential_rent_cents" in facts:
        rental = ["NetRealEstateIncome_2025", "ResidentialLeaseReduction_2025"]
        if facts.get("claimed_amortization_cents"):
            scopes["Real_estate_income"] = (["RealEstateDeductibleExpenses"], "LIRPF 23.1")
        else:
            rental.append("RealEstateDeductibleExpenses_2025")
        scopes["Real_estate_income_2025"] = (rental, "LIRPF 22–24")
    if facts.get("imputed_days") or facts.get("tenant_is_relative_up_to_third_degree"):
        scopes["Imputed_income_2025"] = (["ImputedRealEstateIncome2025"], "LIRPF 85")
    if facts.get("donations_to_foundations_cents"):
        scopes["State_deductions_2025"][0].append("DonationsDeduction2025")
        module, scope = (("Madrid_regional_settlement_2025", "MadridRegionalSettlement2025") if region == "MD"
                         else ("Galicia_tax_liability_2025", "GaliciaTaxLiability2025"))
        scopes[module] = ([scope], "LIRPF 73–77")
    entries = coverage.load()
    rows, states = [], set()
    for module, (names, article) in scopes.items():
        path = vc.module_path(module)
        source = path.read_text(encoding="utf-8") if path else ""
        for scope in names:
            if f"declaration scope {scope}:" not in source:
                raise ValueError(f"No se puede acreditar {module}.{scope}")
        state = coverage.state_of(vc.relative_module_path(module), entries) or "sin cobertura"
        states.add(state)
        rows.append(("\n".join([module, *names, vc.module_sha256(module)]), f"{article}\n{state} · {backend}"))
    levels = ("sin cobertura", "no_computacional", "pendiente", "en_curso", "contrastado", "auditado", "validado_aeat")
    return Table(("Módulo / scope / SHA-256", "Norma / estado / backend"), (68, 32), rows), min(states, key=levels.index)


# Contrato de la liquidación. Las claves históricas 0153 y 0585 no se imprimen.
_BOXES = {
    "0019": "Otros gastos deducibles del trabajo",
    "0023": "Reducción por rendimientos del trabajo",
    "0025": "Trabajo neto reducido",
    "0040": "Capital mobiliario neto",
    "0089": "Renta inmobiliaria imputada",
    "0102": "Ingresos íntegros por alquiler",
    "0107": "Financiación y reparaciones aplicadas",
    "0108": "Financiación y reparaciones pendientes",
    "0116": "Saldos de dudoso cobro deducibles",
    "0131": "Amortización del inmueble",
    "0149": "Rendimiento neto del alquiler",
    "0150": "Reducción por alquiler de vivienda",
    "0152": "Rendimiento mínimo por parentesco",
    "0153": "Capital inmobiliario neto reducido",
    "0154": "Rendimiento neto reducido del alquiler",
    "0155": "Suma de rentas inmobiliarias imputadas",
    "0156": "Suma del capital inmobiliario neto reducido",
    "0324": "Fondos, suma de ganancias",
    "0325": "Fondos, suma de pérdidas en valor absoluto",
    "0336": "Ganancias por transmisión de acciones cotizadas",
    "0435": "Base imponible general",
    "0460": "Base imponible del ahorro",
    "0461": "Reducción por tributación conjunta",
    "0465": "Aportación a plan de pensiones individual",
    "0468": "Reducción por previsión social aplicada",
    "0491": "Reducción conjunta aplicada en base general",
    "0505": "Base liquidable general",
    "0506": "Reducción conjunta aplicada en ahorro",
    "0510": "Base liquidable del ahorro",
    "0511": "Mínimo personal estatal",
    "0512": "Mínimo personal autonómico",
    "0513": "Mínimo estatal por descendientes",
    "0514": "Mínimo autonómico por descendientes",
    "0515": "Mínimo estatal por ascendientes",
    "0516": "Mínimo autonómico por ascendientes",
    "0517": "Mínimo estatal por discapacidad",
    "0518": "Mínimo autonómico por discapacidad",
    "0519": "Mínimo estatal",
    "0520": "Mínimo autonómico",
    "0521": "Mínimo estatal en base general",
    "0522": "Mínimo estatal en ahorro",
    "0523": "Mínimo autonómico en base general",
    "0524": "Mínimo autonómico en ahorro",
    "0540": "Gravamen estatal del ahorro",
    "0541": "Gravamen autonómico del ahorro",
    "0545": "Cuota íntegra estatal",
    "0546": "Cuota íntegra autonómica",
    "0552": "Deducción estatal por donativos",
    "0553": "Deducción autonómica por donativos",
    "0570": "Cuota líquida estatal",
    "0571": "Cuota líquida autonómica",
    "0585": "Cuota líquida total",
    "0595": "Cuota resultante de la autoliquidación",
    "0609": "Retenciones y demás pagos a cuenta",
    "0610": "Cuota diferencial",
    "0670": "Resultado de la declaración",
    "0724": "Deducción total por donativos",
}


def _quote(row: Record) -> str:
    """Solo fragmentos monetarios literales, como en la ingesta MCP. El texto libre puede contener PII."""
    ref = row.provenance
    amounts = {abs(n) for n in reported_amounts(row).values()}
    if not amounts:  # En el justificante de un menor solo figura una fecha, nunca se publica.
        return ""
    tokens = []
    cells = ref.raw_quote.split(" ; ") if ref.extractor_layer == "structured_file" else [ref.raw_quote]
    for cell in cells:
        if ref.extractor_layer == "structured_file" and (value := ref.cell_cents(cell)) is not None:
            tokens.append((cell, value))
        elif not ref.amounts_in_cents:
            tokens.extend((m[1], parse_cents(m[1])) for m in amount_tokens(cell))
    snippets = [token for token, value in tokens if value is not None and
                (abs(value) in amounts or _share(abs(value), row.holders_count) in amounts)]
    if not snippets:
        raise ValueError("No hay un fragmento monetario verificable en la cita")
    return " […] ".join(snippets) + (" (céntimos)" if ref.amounts_in_cents else "")


_CONCEPTS = {
    "employment_income": "Trabajo", "interest_income": "Intereses",
    "dividend_or_fixed_income": "Dividendos", "security_disposal": "Reembolso de fondos",
    "account_balance": "Saldo sin efecto en IRPF", "listed_share": "Acciones cotizadas",
    "commercial_rent": "Alquiler comercial", "sole_minor": "Descendiente menor de edad",
    "pension_plan_event": "Plan de pensiones", "donations_to_foundations": "Donativos a fundaciones",
}
_FIELDS = {
    "gross_cents": "Íntegro", "withholding_cents": "Retención", "spanish_withholding_cents": "Retención",
    "social_security_cents": "Seguridad Social", "custody_expenses_cents": "Custodia",
    "acquisition_value_cents": "Compra", "disposal_value_cents": "Venta", "expenses_cents": "Gastos",
    "balance_dec31_cents": "Saldo", "q4_average_balance_cents": "Saldo medio",
    "listed_share_cost_cents": "Adquisición", "listed_share_sale_cents": "Transmisión",
    "amount_cents": "Aportación", "commercial_rent_cents": "Ingresos",
    "donations_to_foundations_cents": "Importe",
}


def _documents(package: ConfirmationPackage, excluded: VerifiedFiscalDossier | None):
    dossier = package._dossier
    review = dossier._review
    ids, references = {}, {}

    def document(digest):
        return ids.setdefault(digest, f"D{len(ids) + 1:02d}")

    rows, decisions = [], []
    for item in package.items:
        row, ref = item.record, item.source
        key = document(ref.file_sha256)
        origin = f"{key}, pág. {ref.page}"
        references.setdefault(row.KIND, []).append(origin)
        if custody := item.amounts.get("custody_expenses_cents"):
            decisions.append(f"Se aceptaron los gastos de custodia de {origin}. Reducen en {_money(custody)} "
                             "el rendimiento neto del capital mobiliario.")
        checks = [c.category for c in dossier.reconciliations
                  if c.file_sha256 == ref.file_sha256 and ref.page in c.pages
                  and c.section_id in (None, ref.section_id) and c.category in (_category(row), "retenciones")]
        answers = ["Confirmada."]
        if checks:
            labels = [_CONCEPTS.get(c, c) for c in dict.fromkeys(checks)]
            answers.append("Subtotales verificados de " + " y ".join(labels) + ".")
        for code, original, answer in review.decisions:
            if original.provenance != ref or original.KIND != row.KIND:
                continue
            if code == "withholding_rate_mismatch" and answer == "si":
                retained = item.amounts.get("withholding_cents", item.amounts.get("spanish_withholding_cents", 0))
                decisions.append(f"En {origin}, el contribuyente confirmó la retención del justificante pese a "
                                 f"la diferencia con el tipo de referencia. Se computan {_money(retained)}.")
                answers.append("Retención ratificada.")
            if code == "ownership_basis_unknown":
                answers.append("Reparto del total." if answer == "total_contract" else "Importe ya repartido.")
        if row.holders_count > 1:
            answers.append(f"Parte individual de {row.holders_count} titulares.")
        concept = [_CONCEPTS[row.KIND], *(f"{_FIELDS[k]} {_money(v)}" for k, v in item.amounts.items())]
        if quote := _quote(row):
            concept.append(f"«{quote}»")
        rows.append((key, str(ref.page), "\n".join(concept), " ".join(answers), _money(item.effect_cents)))
    sections = [Section("Decisiones adoptadas y soporte documental", [
        *decisions,
        "El contribuyente confirmó las partidas siguientes. El impacto refleja la variación del resultado "
        f"(0670) al incorporar cada partida en el orden indicado, desde {_money(package.initial_cents)}. "
        "Un signo negativo reduce el ingreso o aumenta la devolución. Las citas reproducen solo importes verificados.",
        Table(("Documento", "Página", "Concepto e importes acreditados", "Decisión", "Impacto en cuota"),
              (14, 10, 36, 23, 17), rows, True),
    ], True)]
    blocked = []
    for issue in dossier.issues:
        if issue.code in ("duplicate_file", "duplicate_record"):
            for doc in review.documents:
                if doc.file_name == issue.file_name:
                    reason = "Documento duplicado." if issue.code == "duplicate_file" else "Partida ya contabilizada."
                    blocked.append((document(doc.file_sha256), str(issue.page or "—"),
                                    _CONCEPTS.get(issue.record_kind, "Documento"), reason))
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
            if row in excluded.blocked_by_unknown:
                reason = "El contribuyente indicó que no podía confirmar el dato."
            elif row in excluded.rejected_records:
                reason = "El documento no acredita la partida."
            else:
                reason = "Pendiente de aclaración o de documentación suficiente."
            blocked.append((document(ref.file_sha256), str(ref.page), _CONCEPTS.get(row.KIND, "Partida"), reason))
        for doc in excluded._review.documents:
            if doc.file_name in excluded._review.unknown_totals:
                blocked.append((document(doc.file_sha256), "—", "Total sin identificar", "Total sin confirmar."))
    if blocked:
        sections.append(Section("Partidas excluidas o bloqueadas", [
            "Estas partidas quedan fuera de la liquidación y no modifican el resultado.",
            Table(("Documento", "Página", "Partida", "Motivo"), (16, 11, 26, 47), blocked),
        ]))
    hashes = Table(("Documento", "SHA-256 del archivo original"), (16, 84), [(key, sha) for sha, key in ids.items()])
    return sections, hashes, {k: ", ".join(dict.fromkeys(v)) for k, v in references.items()}


_SUMMARY = ("0545", "0546", "0585", "0609", "0610", "0670")


def _box_table(boxes, *, summary=False):
    keys = _SUMMARY if summary else [k for k in _BOXES if boxes[k] and k not in (*_SUMMARY, "0153")]
    return Table(("Casilla", "Resumen del Modelo 100" if summary else "Concepto", "Importe"),
                 (15, 60, 25), [("0587" if k == "0585" else k, _BOXES[k], _money(boxes[k])) for k in keys],
                 money=True, summary=summary)


def _income(facts, boxes, refs):
    gross = facts["gross_employment_cents"]
    social = facts["social_security_cents"]
    if boxes["0023"]:
        reduction = (f"Se aplica la reducción del art. 20 LIRPF por {_money(boxes['0023'])} (0023), "
                     "sin que el saldo pueda resultar negativo por esta reducción.")
    elif gross - social >= 1_974_750:
        reduction = (f"El rendimiento computable antes de los otros gastos es {_money(gross - social)}. "
                     "Al alcanzar el límite de 19.747,50 €, no procede la reducción del art. 20 LIRPF.")
    else:
        reduction = ("No procede la reducción del art. 20 LIRPF porque las demás rentas no exentas "
                     "superan 6.500,00 €.")
    names = ["rendimientos del trabajo"]
    sections = [Section("Rendimientos del trabajo", [
        f"El importe íntegro acreditado en {refs['employment_income']} asciende a {_money(gross)} "
        f"(arts. 17–20 LIRPF). Se deducen {_money(social)} de cotizaciones a la Seguridad Social "
        f"(art. 19.2.a) y {_money(boxes['0019'])} de otros gastos (art. 19.2.f).",
        f"{reduction} El rendimiento neto reducido es {_money(boxes['0025'])} (0025).",
    ])]
    capital = []
    for kind, field, label in (("interest_income", "savings_income_cents", "intereses"),
                               ("dividend_or_fixed_income", "dividend_cents", "dividendos")):
        if kind in refs:
            names.append(label)
            capital.append(f"{_money(facts[field])} de {label} ({refs[kind]})")
    if capital:
        text = "Se integran " + " y ".join(capital) + " (art. 25 LIRPF)."
        if expenses := facts["custody_expenses_cents"]:
            text += f" Se deducen {_money(expenses)} por administración y depósito de valores (art. 26.1.a LIRPF)."
        sections.append(Section("Rendimientos del capital mobiliario", [
            f"{text} El rendimiento neto del ahorro es {_money(boxes['0040'])} (0040).",
        ]))
    if "commercial_rent" in refs or boxes["0102"] or boxes["0089"]:
        paragraphs = []
        origin = refs.get("commercial_rent") or refs.get("real_estate")
        citation = f" ({origin})" if origin else ""
        if "commercial_rent" in refs or boxes["0102"]:
            names.append("alquileres")
            reduction = "No se aplica reducción del art. 23.2 LIRPF."
            if boxes["0150"] and boxes["0149"] > 0:
                ratio = Decimal(100 * boxes["0150"]) / boxes["0149"]
                rate = f"{ratio:.2f}".replace(".", ",")
                reduction = (f"La reducción del art. 23.2 LIRPF asciende a {_money(boxes['0150'])} "
                             f"({rate} % del rendimiento neto).")
            elif "commercial_rent" in refs:
                reduction = "No procede la reducción del art. 23.2 LIRPF al tratarse de un alquiler comercial."
            paragraphs.append(
                f"Los ingresos por arrendamiento{citation} ascienden a "
                f"{_money(boxes['0102'])} (arts. 22–24 LIRPF). Los gastos deducibles suman "
                f"{_money(boxes['0102'] - boxes['0149'])}, incluida la amortización de {_money(boxes['0131'])}. "
                f"{reduction} El rendimiento neto reducido es {_money(boxes['0156'])} (0156).")
        if boxes["0089"]:
            names.append("rentas inmobiliarias imputadas")
            paragraphs.append(f"Por los días a disposición del titular{citation} se imputan {_money(boxes['0089'])} "
                              "(art. 85 LIRPF, casilla 0089).")
        sections.append(Section("Capital inmobiliario e imputación de rentas", paragraphs))
    gains = []
    if facts["fund_values"]:
        names.append("reembolsos de fondos")
        amounts = [f"{_money(boxes[k])} de {label} ({k})"
                   for k, label in (("0324", "ganancias"), ("0325", "pérdidas")) if boxes[k]]
        origin = refs["security_disposal"]
        gains.append(f"Los reembolsos de fondos ({origin}) generan " + " y ".join(amounts) + "." if amounts
                     else f"Los reembolsos de fondos ({origin}) no generan ganancias ni pérdidas.")
    if "listed_share" in refs:
        names.append("ventas de acciones")
        gains.append(f"Las acciones cotizadas ({refs['listed_share']}) se transmitieron por "
                     f"{_money(facts['listed_share_sale_cents'])} con un coste de "
                     f"{_money(facts['listed_share_cost_cents'])}. La ganancia es {_money(boxes['0336'])} (0336).")
    if gains:
        gains.append("El saldo de las transmisiones se integra con los rendimientos del ahorro "
                     f"(arts. 33–39 y 49 LIRPF). La base imponible del ahorro es {_money(boxes['0460'])} (0460).")
        if loss := boxes["pending_savings_loss"]:
            gains.append(f"Quedan {_money(loss)} de pérdidas pendientes de compensar.")
        sections.append(Section("Ganancias y pérdidas patrimoniales", [" ".join(gains)]))
    description = ", ".join(names[:-1]) + " y " + names[-1] if len(names) > 1 else names[0]
    return description, sections


def _settlement(facts, boxes, refs):
    law, scale, minimum = _REGIONAL_LAW[facts["region"]]
    bases = (f"La base imponible general es {_money(boxes['0435'])} (art. 48 LIRPF). "
             f"Tras las reducciones, la base liquidable general asciende a {_money(boxes['0505'])} "
             "(arts. 50–55 LIRPF).")
    if boxes["0460"]:
        bases += (f" La base imponible del ahorro es {_money(boxes['0460'])} y la liquidable, "
                  f"{_money(boxes['0510'])} (arts. 49 y 50 LIRPF).")
    if boxes["0465"]:
        bases += (f" De la aportación de {_money(boxes['0465'])} al plan individual "
                  f"({refs['pension_plan_event']}) se reducen {_money(boxes['0468'])} (arts. 51 y 52 LIRPF).")
    allowances = (f"El mínimo personal y familiar asciende a {_money(boxes['0519'])} en el tramo estatal "
                  f"y {_money(boxes['0520'])} en el autonómico (arts. 56–61 LIRPF y art. {minimum} del {law}).")
    if "sole_minor" in refs:
        allowances += (f" Incluye el mínimo por un descendiente menor de edad ({refs['sole_minor']}, "
                       "art. 58 LIRPF y art. 2 bis del mismo decreto).")
    tax = ("De la cuota calculada con cada escala se descuenta la correspondiente al mínimo "
           f"(arts. 62–67 y 73–77 LIRPF y art. {scale} del {law}).")
    if donated := facts.get("donations_to_foundations_cents"):
        tax += (f" Por donativos a fundaciones de {_money(donated)} ({refs['donations_to_foundations']}), "
                f"la deducción calculada es {_money(boxes['0724'])} (arts. 68.3 y 69 LIRPF).")
    tax += (f" De la cuota resultante de {_money(boxes['0595'])} se restan {_money(boxes['0609'])} "
            f"de retenciones. La cuota diferencial es {_money(boxes['0610'])} (arts. 79 y 97 LIRPF).")
    return Section("Bases, mínimos y liquidación del impuesto", [
        bases, allowances, tax, _box_table(boxes),
    ], True)


def _sections(package, facts, boxes, generated_on, digest, excluded):
    if {key for key in boxes if key.isdigit()} != _BOXES.keys():
        raise ValueError("Ha cambiado el contrato de casillas de IRPF 2025")
    community = {"MD": "Madrid", "GA": "Galicia"}[facts["region"]]
    sources, state = _sources(facts, boxes["backend"])
    documents, hashes, refs = _documents(package, excluded)
    description, income = _income(facts, boxes, refs)
    result = boxes["0670"]
    outcome = "sin ingreso ni devolución"
    if result:
        direction = "a devolver" if result < 0 else "a ingresar"
        outcome = f"{direction} por {_money(abs(result))}"
    simulations = compare_individual_2025(facts, boxes)
    sections = [
        Section("Memoria justificativa de la autoliquidación de IRPF 2025", [
            f"Ejercicio 2025 · {community} · Tributación individual · Titular anonimizado",
            f"Fecha de emisión {generated_on.isoformat()}",
        ]),
        Section("Parte I · Resumen ejecutivo", [
            f"Resultado {outcome}. La declaración incluye {description}.",
            _box_table(boxes, summary=True),
        ]),
        *income, _settlement(facts, boxes, refs), *documents,
        Section("Alcance de la memoria", [
            "Se ha repetido el cálculo determinista con los datos confirmados y la normativa del ejercicio "
            "2025, incluida la Ley 35/2006 (LIRPF). El resultado coincide con el aceptado por el titular. "
            "Esta memoria no constituye presentación ante la AEAT ni inicia ningún trámite automático.",
        ]),
        Section("Parte II · Anexo técnico de trazabilidad y verificación pericial", [
            "SHA-256 del paquete confirmado", digest, hashes,
            f"Backend Catala {boxes['backend']}. Cobertura global {state}. Se indica el menor estado de los "
            "módulos citados en docs/COVERAGE.md. La validación de un módulo no acredita el expediente completo.",
        ], True),
    ]
    if simulations:
        sections.append(Section("Simulaciones informativas", [
            "Se compara la cuota líquida total con y sin cada partida ya incluida. Los ahorros aislados "
            "no se suman. Estas comparaciones se realizan con Python y carecen de contraste oficial "
            "al céntimo (validado_aeat).",
            Table(("Partida incluida", "Ahorro aislado"), (75, 25),
                  [(s["palanca"], _money(s["ahorro_centimos"])) for s in simulations], True),
        ]))
    sections.extend([
        Section("Módulos Catala ejecutados", [
            "Se agrupan por archivo las llamadas directas de la liquidación. RIRPF designa el Real Decreto 439/2007.",
            replace(sources, rows=sources.rows[:4]),
        ]),
        Section("Módulos Catala · Continuación", [replace(sources, rows=sources.rows[4:])], True),
    ])
    return sections, state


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
    text = escape_latex(text).replace(r" \texteuro{}", r"~\texteuro{}")
    return re.sub(r"D\d+, pág\. \d+", r"\\mbox{\g<0>}", text)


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
            size = r"\small" if block.summary else r"\footnotesize"
            lines.extend(["{" + size + r"\sffamily\begin{longtable}{" + "".join(columns) + "}",
                          r"\toprule\rowcolor{shade}",
                          " & ".join(r"\textbf{" + _tex(s) + "}" for s in block.headers) + r" \\",
                          r"\midrule\endhead"])
            for row in block.rows:
                if block.summary:
                    lines.append(r"\rowcolor{shade}" if row[0] == "0670" else r"\rowcolor{pale}")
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
body {font: 11pt serif; color: #20354a; margin: 0; line-height: 1.32}
h1, h2 {font-family: sans-serif; page-break-after: avoid; text-align: left}
h1 {font-size: 21pt; margin: 0 0 12pt; line-height: 1.16}
h2 {font-size: 13pt; color: #185d61; margin: 16pt 0 5pt}
p {margin: 6pt 0; text-align: left}
table {border-collapse: collapse; width: 100%; margin: 10pt 0; font: 9pt sans-serif}
th, td {padding: 3pt 3pt; text-align: left; vertical-align: top; border-bottom: 0.5pt solid #d5dfe6}
th, .summary .result td {background-color: #ebf3f3; color: #185d61; font-weight: bold}
.summary td {background-color: #f4f7f9; padding: 5pt 3pt; font-size: 10pt}
.money {text-align: right}
.detail td {padding: 1pt 3pt}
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
        tag = '<tr class="result">' if table.summary and row[0] == "0670" else "<tr>"
        rows.append(tag + "".join(cells) + "</tr>")
    tag = "<table>"
    if table.summary:
        tag = '<table class="summary">'
    elif table.headers[0] == "Casilla" and len(table.rows) > 22:
        tag = '<table class="detail">'
    return tag + "".join(rows) + "</table>"


def _fallback(sections):
    a4 = fitz.paper_rect("a4")
    frame = a4 + (52, 63, -52, -62)
    pages = [""]
    for section in sections:
        if section.new_page:
            pages.append("")
        tag = "h1" if not pages[-1] else "h2"
        pages[-1] += f"<{tag}>{escape(section.title)}</{tag}>"
        for block in section.blocks:
            if isinstance(block, Table):
                pages[-1] += _html_table(block, frame.width)
            elif re.fullmatch("[a-f0-9]{64}", block):
                pages[-1] += f"<p><code>{block}</code></p>"
            elif block:
                pages[-1] += f"<p>{escape(block)}</p>"
    output = BytesIO()
    writer = fitz.DocumentWriter(output)
    for html in pages:
        html = html.replace(" €", "&nbsp;€").replace(", pág. ", ",&nbsp;pág.&nbsp;")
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
            ink = (.12, .21, .29)
            for y in (45, 796):
                page.draw_line((frame.x0, y), (frame.x1, y), color=ink, width=.4)
            page.insert_text((52, 35), "IRPF 2025    /    MODELO 100", fontname="hebo", fontsize=9, color=(.09, .36, .38))
            page.insert_text((450, 35), "Memoria justificativa", fontsize=9, color=ink)
            page.insert_text((52, 813), "Quod    /    Tributación individual", fontsize=8, color=ink)
            page.insert_text((478, 813), f"Página {i} de {len(doc)}", fontsize=8, color=ink)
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
