"""Ataques de clasificación sobre documentos sintéticos. Ningún servicio ni dato fiscal externo."""

from dataclasses import replace

import pytest

import vertical_catala as vc
import vertical_facts
import vertical_irpf
from ingest import (
    ConfirmationRequired, DividendOrFixedIncomeRecord, InterestIncomeRecord, Issue, MisclassificationCase,
    NormalizedDocument, Page, SecurityDisposalRecord, VerifiedFiscalDossier, apply_clarifications,
    build_confirmation_package, clarification_questions, finalize_irpf, ingest_documents,
    measure_silent_misclassification_leakage, to_irpf_inputs, to_wealth_case,
)

ISIN = "ES0000000001"
DIVIDEND = DividendOrFixedIncomeRecord.KIND
INTEREST = InterestIncomeRecord.KIND
SALE = SecurityDisposalRecord.KIND
needs_build = pytest.mark.skipif(not vc.available(), reason="falta clerk build")


def read(lines, *rows, **kwargs):
    class Backend:
        is_local = True

        def extract(self, prompt, schema, attachments):
            return {"records": list(rows)}

    pages = tuple(Page(n, line, tuple(line.splitlines())) for n, line in enumerate(lines, 1))
    return ingest_documents([NormalizedDocument("a" * 64, "banco.pdf", pages)], Backend(), **kwargs)


def income(quote, kind=DIVIDEND, **fields):
    tax = "spanish_withholding_cents" if kind == DIVIDEND else "withholding_cents"
    return {"kind": kind, "page": 1, "raw_quote": quote, "gross_cents": 10000, tax: 1900, **fields}


def sale(quote, **fields):
    return {"kind": SALE, "isin": ISIN, "page": 1, "raw_quote": quote, "disposal_date": "2026-03-01",
            "disposal_value_cents": 10000, "acquisition_date": "2024-01-01",
            "acquisition_value_cents": 8000, **fields}


@pytest.mark.parametrize("kind", [INTEREST, DIVIDEND])
@pytest.mark.parametrize("label", ["Reembolso de fondo", "Venta de títulos", "Traspaso",
                                    "PARTICIPACIONES REEMBOLSADAS", "Valor de adquisición"])
def test_disposal_as_income(kind, label):
    quote = f"{label} {ISIN} 100,00 19,00"
    result = read([quote], income(quote, kind))
    assert not result.records and not to_irpf_inputs(result).movable_capital_income_cents
    question, = clarification_questions(result)
    assert question.code == "classification_mismatch" and "no_lo_se" in question.options
    assert "No lo sé" in question.labels and "100,00 €" in question.question
    assert measure_silent_misclassification_leakage([MisclassificationCase(result, result.held_records[0], SALE)]) == 0


@pytest.mark.parametrize("extra", [{"acquisition_date": "2024-01-01"}, {"acquisition_value_cents": 8000}])
def test_income_cannot_have_purchase_fields(extra):
    quote = "Abono 100,00 19,00 80,00"
    result = read([quote], income(quote, **extra))
    assert not result.records and result.issues[0].code == "unexpected_acquisition"


@pytest.mark.parametrize("label, changes, code", [
    ("Dividendo", {}, "classification_mismatch"),
    ("Venta", {"acquisition_value_cents": None}, "missing_acquisition"),
    ("Venta", {"acquisition_date": None}, "missing_acquisition"),
    ("Venta", {"acquisition_date": "2026-04-01"}, "acquisition_after_disposal"),
    ("Venta", {"disposal_date": "2025-03-01"}, "outside_tax_year"),
])
def test_bad_sales_do_not_reach_fifo(label, changes, code):
    quote = f"{label} {ISIN} 100,00 80,00"
    result = read([quote], sale(quote, **changes))
    assert not result.lots and not result.records and not to_irpf_inputs(result).lots
    assert code in {q.code for q in clarification_questions(result)}
    assert measure_silent_misclassification_leakage([MisclassificationCase(result, result.held_records[0], DIVIDEND)]) == 0


def test_wrong_year_and_zero_are_not_ignored():
    quote = "Intereses 100,00 retención 0,00"
    row = income(quote, INTEREST, withholding_cents=0, event_date="2025-12-30")
    result = read([quote], row)
    assert not result.records
    assert {q.code for q in clarification_questions(result)} == {"withholding_rate_mismatch", "outside_tax_year"}
    assert {i.code for i in read([quote], row, tax_year=2025).issues} == {"withholding_rate_mismatch"}


def test_unknown_is_blocking_and_can_be_clarified_without_inventing_a_rate():
    quote = "Intereses 100,00 retención 14,00"
    result = read([quote], income(quote, INTEREST, withholding_cents=1400))
    question, = clarification_questions(result)
    assert question.code == "withholding_rate_mismatch" and not result.records
    blocked = apply_clarifications(result, {question.question_id: "no_lo_se"})
    assert blocked.blocked_by_unknown == result.held_records
    assert "blocked_by_unknown" in {i.code for i in blocked.issues}
    assert not to_irpf_inputs(blocked).interest_cents
    with pytest.raises(ConfirmationRequired):
        build_confirmation_package(blocked)
    with pytest.raises(ValueError):
        apply_clarifications(blocked, {question.question_id: "inventar"})
    fixed = apply_clarifications(blocked, {question.question_id: "si"})
    assert not fixed.blocked_by_unknown and not clarification_questions(fixed)
    assert to_irpf_inputs(fixed).savings_withholding_cents == 1400


def test_unknown_removes_previously_counted_foreign_dividend():
    quote = "Dividendo 100,00 origen 15,00"
    dossier = read([quote], income(quote, isin="US0000000002", spanish_withholding_cents=0,
                                  foreign_withholding_cents=1500))
    assert to_irpf_inputs(dossier).dividend_cents == 10000
    question, = clarification_questions(dossier)
    blocked = apply_clarifications(dossier, {question.question_id: "no_lo_se"})
    assert not blocked.records and not to_irpf_inputs(blocked).dividend_cents


def test_document_totals_are_independent_and_include_total_page():
    a, b = "Intereses A 100,00 19,00", "Intereses B 100,00 19,00"
    c = "Dividendos 100,00 19,00"
    result = read([a, b + "\n" + c, "Total intereses 200,01\nTotal dividendos 100,00\nTotal retenciones 57,00"],
                  income(a, INTEREST), income(b, INTEREST, page=2), income(c, page=2))
    assert len(result.held_records) == 2 and to_irpf_inputs(result).dividend_cents == 10000
    assert not to_irpf_inputs(result).interest_cents
    discrepancy, = (c for c in result.reconciliations if c.difference_cents)
    assert discrepancy.pages == (1, 2, 3) and discrepancy.difference_cents == -1
    question, = clarification_questions(result)
    assert "-0,01 €" in question.question and len(question.records) == 2
    assert len(apply_clarifications(result, {question.question_id: "no_lo_se"}).blocked_by_unknown) == 2


def test_section_totals_include_rows_without_subtotal_and_separate_categories():
    a, b, c = "Intereses A 100,00 19,00", "Intereses B 100,00 19,00", "Dividendos 100,00 19,00"
    result = read([a, b + "\n" + c + "\nTOTAL 200,00 38,01"],
                  income(a, INTEREST, section_id="mixto"),
                  income(b, INTEREST, page=2, section_id="mixto", section_subtotal_cents=20000,
                         section_withholding_cents=3801),
                  income(c, page=2, section_id="mixto", section_subtotal_cents=10000))
    assert [(r.category, r.difference_cents) for r in result.reconciliations if r.difference_cents] == [
        ("retenciones", -1)]
    assert not to_irpf_inputs(result).interest_cents and to_irpf_inputs(result).dividend_cents == 10000


def test_local_table_withholding_and_document_balance_and_sale_totals():
    data = "Cuenta  Intereses  Retención\nA  100,00  19,00\nTOTALES  100,00  19,01"
    result = ingest_documents([("banco.txt", data.encode())])
    assert not result.records and result.reconciliations[-1].difference_cents == -1
    quote = "Venta 100,00 80,00"
    balance = {"kind": "account_balance", "balance_dec31_cents": 4000, "page": 1, "raw_quote": "Saldo 40,00"}
    result = read([quote + "\nSaldo 40,00\nTotal saldos 39,00\nTotal ventas 110,00"], sale(quote), balance)
    assert not result.lots and not result.records
    assert not to_wealth_case(result).case.deposits_accrual_balance_cents
    assert {r.difference_cents for r in result.reconciliations} == {100, -1000}


def test_leakage_counter_has_a_nonzero_control_and_ignores_unrelated_warnings():
    quote = "Abono 100,00 19,00"
    result = read([quote], income(quote))
    row, = result.records
    assert not clarification_questions(result)
    unrelated = replace(result, issues=(Issue("duplicate_record", "otro", "info"), Issue("other", "otro", page=2)))
    assert measure_silent_misclassification_leakage([
        MisclassificationCase(unrelated, row, SALE), MisclassificationCase(result, row, DIVIDEND),
        MisclassificationCase(VerifiedFiscalDossier(), row, INTEREST),
    ]) == 1


@needs_build
def test_final_assessment_requires_explicit_confirmation_and_uses_catala():
    quote = "Dividendo 10.000,00 retención 1.900,00 custodia 50,00"
    result = read(["Extracto", quote], income(quote, page=2, gross_cents=1000000,
                                             spanish_withholding_cents=190000, custody_expenses_cents=5000))
    case = replace(vertical_facts.synthetic_case(), transmission=None, collections=None)
    preview = build_confirmation_package(result)
    assert preview.items[0].effect_cents == 995000 and preview.items[0].effect_euros == "9950,00 €"
    with pytest.raises(ConfirmationRequired):
        finalize_irpf(preview, confirmed=True)
    package = build_confirmation_package(result, case)
    item, = package.items
    assert item.source.page == 2 and item.source.raw_quote == quote
    assert item.amounts["spanish_withholding_cents"] == 190000
    for answer in (False, 1, "sí"):
        with pytest.raises(ConfirmationRequired):
            finalize_irpf(package, confirmed=answer)
    with pytest.raises(ConfirmationRequired):
        finalize_irpf(replace(package, preview_cents=1), confirmed=True)
    final = finalize_irpf(package, confirmed=True)
    before = vertical_irpf.assess(case)
    assert final.value("savings_tax_base") == 995000
    assert final.value("modelo100_payments_on_account") - before.value("modelo100_payments_on_account") == 190000
    assert final.value(package.effect_on) - before.value(package.effect_on) == item.effect_cents != 0
    assert final.value(package.effect_on) == package.preview_cents


def test_an_amount_elsewhere_on_the_page_cannot_be_confirmed():
    quote = "Intereses 100,00"
    result = read([quote + "\nOtra cuenta 19,00"], income(quote, INTEREST))
    with pytest.raises(ConfirmationRequired):
        build_confirmation_package(result)


def test_truncated_quote_does_not_hide_reimbursement_or_other_rows_on_same_page():
    suspicious = "Reembolso 100,00 19,00"
    innocent = "Abono 100,00 19,00"
    result = read([suspicious + "\n" + innocent], income("Reembolso 100,00"), income(innocent))
    assert len(result.held_records) == 1
    assert measure_silent_misclassification_leakage([
        MisclassificationCase(result, result.held_records[0], SALE),
        MisclassificationCase(result, result.records[0], SALE),
    ]) == 1
    clipped = read([suspicious], income("100,00 19,00"))
    assert not clipped.records and clipped.issues[0].code == "classification_mismatch"


def test_reconciliation_precedes_proration_and_is_local_to_each_file():
    data = b"Cuenta;Intereses;Retencion\nA;100,00;19,00\nTOTAL;100,01;19,00"
    other = b"Cuenta;Intereses;Retencion\nB;200,00;38,00\nTOTAL;199,99;38,00"
    result = ingest_documents([("a.csv", data), ("b.csv", other)])
    assert not result.records and len(result.held_records) == 2
    assert [r.difference_cents for r in result.reconciliations if r.difference_cents] == [-1, 1]
    quote = "Intereses 100,00 19,00"
    result = read([quote + "\nTotal intereses 100,00"], income(quote, INTEREST, holders_count=2))
    question, = clarification_questions(result)
    fixed = apply_clarifications(result, {question.question_id: "total_contract"})
    assert not clarification_questions(fixed)
    assert to_irpf_inputs(fixed).interest_cents == 5000 and not fixed.reconciliations[0].difference_cents


@needs_build
def test_fifo_effect_belongs_to_sale_with_its_own_page():
    data = ("Fecha;ISIN;Operación;Títulos;Importe;Comisión\n"
            f"01/01/2025;{ISIN};Compra;1;80,00;0,00\n"
            f"01/01/2026;{ISIN};Venta;1;100,00;0,00")
    dossier = ingest_documents([("movimientos.csv", data.encode())])
    package = build_confirmation_package(dossier)
    assert [i.effect_cents for i in package.items] == [0, 2000]
    assert "Venta" in package.items[1].source.raw_quote
    assert sum(i.effect_cents for i in package.items) == package.preview_cents


def test_semantic_backend_cannot_suppress_an_unambiguous_table_total():
    quote = "A 100,00 19,00"
    result = read([f"Cuenta  Intereses  Retención\n{quote}\nTOTALES  130,00  24,70"], income(quote, INTEREST))
    assert not result.records
    assert {r.category: r.difference_cents for r in result.reconciliations} == {
        "intereses": -3000, "retenciones": -570,
    }


def test_an_entirely_missing_category_still_requires_clarification():
    quote = "Intereses 100,00 19,00"
    result = read([quote + "\nTotal dividendos 50,00"], income(quote, INTEREST))
    question, = clarification_questions(result)
    assert question.code == "subtotal_mismatch"
    blocked = apply_clarifications(result, {question.question_id: "no_lo_se"})
    assert any(i.code == "blocked_by_unknown" for i in blocked.issues)
    with pytest.raises(ConfirmationRequired):
        build_confirmation_package(blocked)
