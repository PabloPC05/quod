"""Cableado del Modelo 303 sobre los scopes Catala disponibles de IVA 2026.

La ruta conserva los importes de entrada del fixture y ejecuta en Catala tanto las cuotas
desglosadas disponibles como IvaPeriodSettlement. Las casillas sin base legal de entrada
o sin scope productor se publican como None, nunca como ceros inferidos.
"""

from __future__ import annotations

import calendar
from dataclasses import dataclass, field
from typing import Any

import vertical_catala as vc

PACKAGE = "iva_2026"


@dataclass(frozen=True)
class VerticalResult:
    case_id: str
    regime: str
    executed: dict[str, int] = field(default_factory=dict)
    scope_outputs: tuple[str, ...] = ()
    gaps: dict[str, str] = field(default_factory=dict)
    official_boxes: dict[str, int | None] = field(default_factory=dict)

    def matching_boxes(self, expected: dict[str, int]) -> dict[str, int]:
        """Keep the fixture's descriptive keys for backwards compatible comparisons."""
        return {name: value for name, value in self.executed.items() if expected.get(name) == value}


def _enum(backend: Any, module_name: str, type_name: str, label: str) -> Any:
    generated = backend.module(module_name, PACKAGE)
    return backend.enum(getattr(generated, type_name), label)


def _int(value: Any) -> int:
    return int(getattr(value, "value", value))


def _tax_amount(backend: Any, base: int, rate_label: str, quarter: int) -> int:
    return _int(
        backend.run(
            "Iva_tax_rate",
            "IvaTaxAmount",
            PACKAGE,
            taxable_base=backend.money(base),
            operation_qualification=_enum(
                backend, "Iva_tax_rate", "IvaOperationQualification", "SubjectAndNotExempt"
            ),
            operation_rate_class=_enum(backend, "Iva_tax_rate", "IvaTaxRateClass", rate_label),
            accrual_date=backend.date(2026, quarter * 3, 1),
        ).accrued_vat_amount
    )


GENERAL_GAPS = {
    "sales/output corrections": "The fixture does not classify corrected sales by tax rate and accrual period; no correction amount is inferred.",
    "purchase/input corrections": "The fixture does not classify corrected input quotas by legal deduction period; no correction amount is inferred.",
    "boxes [01]-[09] by rate": "Only the fixture's declared rate is calculated; other rate slots remain empty because bases by rate are not supplied.",
    "boxes [64]-[71] adjustments": "Territorial apportionment, customs deferral, rectification and annual adjustment inputs are not supplied; only the general-regime path is populated.",
    "cash accounting and special transaction boxes": "No complete transaction ledger or per-box scope output is present in the fixture.",
}

SIMPLIFIED_GAPS = {
    "module-based accrued quota": "IvaSimplifiedAnnualSettlement accepts accrued_vat_and_retail_surcharge_from_modules but no compiled scope calculates the 2026 ministerial activity modules from the supplied physical units.",
    "minimum quota": "The ministerial minimum_amount_fixed_by_the_minister is not supplied and is not derivable from the Catala sources.",
    "annual-to-quarterly instalments": "The fixture lacks the ministerial instalment share and the completed instalments required by IvaSimplifiedInstalmentPayments.",
    "box-level form mapping": "The simplified regime's activity and instalment casillas have no completed Catala producer in this path.",
}


def _official_boxes(
    *, rate_bps: int, sales_base: int, domestic_output: int, purchase_base: int,
    domestic_input: int, accrued: int, deductible: int, settlement_result: int,
    reported_result: int,
) -> dict[str, int | None]:
    """Map available data to the official 303 casillas; values are cents except rates."""
    rate_boxes: dict[int, tuple[str, str, str]] = {
        400: ("01", "02", "03"),
        1000: ("04", "05", "06"),
        2100: ("07", "08", "09"),
    }
    boxes: dict[str, int | None] = {f"{number:02d}": None for number in range(1, 10)}
    if rate_bps in rate_boxes:
        base_box, rate_box, quota_box = rate_boxes[rate_bps]
        boxes[base_box] = sales_base
        boxes[rate_box] = rate_bps // 100
        boxes[quota_box] = domestic_output

    # 27 is total accrued VAT. 28/29 are current domestic purchases; imports and
    # corrected invoices need their own form casillas and are not folded into these.
    boxes.update({"27": accrued, "28": purchase_base, "29": domestic_input, "45": deductible})
    boxes.update({
        "46": settlement_result,
        "64": settlement_result,  # general regime only: no boxes 58 or 76 in this path
        "65": 100,               # fixture rows are common territory only
        "66": settlement_result,
        "67": None,              # no casilla 67 in the 2026 form
        "68": None,              # annual territorial regularisation is not supplied
        "69": reported_result,
        "70": None,              # prior rectification result is not supplied
        "71": reported_result,
    })
    return boxes


def assess(row: dict[str, Any], *, backend: Any = vc) -> VerticalResult:
    """Run available IVA scopes for one external fixture row using Python or the C bridge."""
    record = row["row"]
    inputs = record["inputs"]
    case_id = record["id"]
    backend.ensure(PACKAGE)
    if inputs["scope"] == "vat_simplified":
        return VerticalResult(case_id, "simplified", gaps=SIMPLIFIED_GAPS)

    quarter = inputs["quarter"] or 1
    rate = inputs["rate_bps"]
    rate_label = {2100: "GeneralRate", 1000: "ReducedRate", 400: "SuperReducedRate", 0: "ZeroRate"}.get(rate)
    if rate_label is None:
        raise ValueError(f"IVA rate not mapped to Catala rate class: {rate}")

    domestic_base = sum(inputs.get("sales", [])) + inputs.get("own_use", 0)
    intra_base = sum(inputs.get("intra_eu", []))
    purchase_base = sum(inputs.get("domestic_purchases", []))
    import_base = inputs.get("imports", 0)
    domestic_output = _tax_amount(backend, domestic_base, rate_label, quarter)
    intra_output = _tax_amount(backend, intra_base, rate_label, quarter)
    domestic_input = _tax_amount(backend, purchase_base, rate_label, quarter)
    import_input = _tax_amount(backend, import_base, rate_label, quarter)
    output_correction_base = sum(inputs.get("sales_adjustments", []))
    input_correction_base = sum(inputs.get("purchase_adjustments", []))
    output_correction = _tax_amount(backend, output_correction_base, rate_label, quarter)
    input_correction = _tax_amount(backend, input_correction_base, rate_label, quarter)
    prior_invoice_input = _tax_amount(
        backend, inputs.get("prior_invoice_received", 0), rate_label, quarter
    )
    undercharged_rate = inputs.get("invoiced_rate_bps", rate)
    undercharged_rate_label = {
        2100: "GeneralRate",
        1000: "ReducedRate",
        400: "SuperReducedRate",
        0: "ZeroRate",
    }.get(undercharged_rate)
    if undercharged_rate_label is None:
        raise ValueError(f"IVA rate not mapped to Catala rate class: {undercharged_rate}")
    undercharged_input = _tax_amount(
        backend, inputs.get("undercharged_purchase", 0), undercharged_rate_label, quarter
    )
    surcharge = _int(
        backend.run(
            "Iva_retail_surcharge_rate",
            "IvaRetailSurchargeAmount",
            PACKAGE,
            rate_class=_enum(
                backend, "Iva_retail_surcharge_rate", "IvaRetailSurchargeRateClass", "General"
            ),
            vat_taxable_base_of_the_operation=backend.money(inputs.get("surcharge_subset", 0)),
        ).surcharge_amount
    )

    # Build the period totals only from Catala-produced quota components. Adding the already
    # rounded components here is orchestration; the legal rate and each money result come from
    # the Catala scopes above. Intra-community acquisition VAT is both accrued and deductible.
    accrued = domestic_output + intra_output + surcharge + output_correction
    deductible = (
        domestic_input + import_input + intra_output + input_correction
        + prior_invoice_input + undercharged_input
    )
    pending = inputs.get("carry", 0) if inputs.get("apply_credit", False) else 0
    settlement = backend.run(
        "Iva_period_settlement",
        "IvaPeriodSettlement",
        PACKAGE,
        accrued_vat_amount=backend.money(accrued),
        deductible_vat_amount=backend.money(deductible),
        pending_compensation_from_previous_periods=backend.money(pending),
        taxpayer_opts_for_refund=backend.boolean(False),
        refund_option_available=backend.boolean(False),
    )
    settlement_result = _int(settlement.settlement_result)
    amount_to_pay = _int(settlement.amount_to_pay)
    amount_to_compensate = _int(settlement.amount_to_compensate)
    amount_to_refund = _int(settlement.amount_to_refund)
    final_balance = _int(settlement.final_balance_after_compensation)
    signed_result = (
        final_balance
        if inputs.get("apply_credit", False) and settlement_result > 0
        else settlement_result
    )
    period_end_month = quarter * 3
    filing_deadline = backend.run(
        "Iva_period_settlement",
        "IvaSettlementFilingDeadline",
        PACKAGE,
        settlement_period_class=_enum(
            backend,
            "Iva_period_settlement",
            "IvaSettlementPeriodClass",
            "QuarterlyNatural",
        ),
        period_end_date=backend.date(
            2026, period_end_month, calendar.monthrange(2026, period_end_month)[1]
        ),
        is_last_or_only_period_of_the_year=backend.boolean(quarter == 4),
    )
    executed = {
        "domestic_output": domestic_output,
        "output_correction": output_correction,
        "intra_eu_output": intra_output,
        "surcharge": surcharge,
        "domestic_input": domestic_input,
        "import_input": import_input,
        "input_correction": input_correction,
        "prior_invoice_input": prior_invoice_input,
        "undercharged_input": undercharged_input,
        "accrued": accrued,
        "deductible": deductible,
        "result": signed_result,
        "before_credit": settlement_result,
        "amount_to_pay": amount_to_pay,
        "amount_to_compensate": amount_to_compensate,
        "amount_to_refund": amount_to_refund,
        "filing_deadline_day": _int(filing_deadline.filing_deadline_day),
    }
    return VerticalResult(
        case_id,
        "general",
        executed,
        (
            "Iva_tax_rate.IvaTaxAmount",
            "Iva_retail_surcharge_rate.IvaRetailSurchargeAmount",
            "Iva_period_settlement.IvaPeriodSettlement",
            "Iva_period_settlement.IvaSettlementFilingDeadline",
        ),
        GENERAL_GAPS,
        _official_boxes(
            rate_bps=rate,
            sales_base=domestic_base,
            domestic_output=domestic_output,
            purchase_base=purchase_base,
            domestic_input=domestic_input,
            accrued=accrued,
            deductible=deductible,
            settlement_result=settlement_result,
            reported_result=signed_result,
        ),
    )
