"""Cableado del Modelo 303 sobre los scopes Catala disponibles de IVA 2026.

La ruta solo agrega resultados publicados por Catala. No calcula tipos, cuotas ni reglas
tributarias en Python. Las casillas sin hechos o scopes suficientes quedan como huecos explícitos.
"""

from __future__ import annotations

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

    def matching_boxes(self, expected: dict[str, int]) -> dict[str, int]:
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
    "sales/output corrections": "The fixture does not classify correction bases by tax rate and accrual period; no correction amount is inferred.",
    "purchase/input corrections": "The fixture does not classify corrected input quotas by legal deduction period; no correction amount is inferred.",
    "box-level form mapping": "The available scopes expose tax amounts and settlement, not the 45 Modelo 303 box schema.",
    "period settlement": "Iva_period_settlement declares IvaPeriodSettlement inputs and outputs but has no Catala scope implementation; settlement_result cannot be executed.",
    "cash accounting and special transaction boxes": "No complete transaction ledger or per-box scope output is present in the fixture.",
}

SIMPLIFIED_GAPS = {
    "module-based accrued quota": "IvaSimplifiedAnnualSettlement accepts accrued_vat_and_retail_surcharge_from_modules but no compiled scope calculates the 2026 ministerial activity modules from the supplied physical units.",
    "minimum quota": "The ministerial minimum_amount_fixed_by_the_minister is not supplied and is not derivable from the Catala sources.",
    "annual-to-quarterly instalments": "The fixture lacks the ministerial instalment share and the completed instalments required by IvaSimplifiedInstalmentPayments.",
    "box-level form mapping": "The available scopes do not expose the 45 Modelo 303 box schema.",
}


def assess(row: dict[str, Any], *, backend: Any = vc) -> VerticalResult:
    """Run available IVA scopes for one external fixture row using Python or the C bridge."""
    record = row["row"]
    inputs = record["inputs"]
    case_id = record["id"]
    backend.ensure(PACKAGE)
    if inputs["scope"] == "vat_simplified":
        # Activity-unit quantification is not a Catala scope yet. Running the annual settlement
        # without that amount or the ministerial minimum would turn missing legal inputs into zeros.
        return VerticalResult(case_id, "simplified", gaps=SIMPLIFIED_GAPS)

    quarter = inputs["quarter"] or 1
    rate = inputs["rate_bps"]
    rate_label = {2100: "GeneralRate", 1000: "ReducedRate", 400: "SuperReducedRate", 0: "ZeroRate"}.get(rate)
    if rate_label is None:
        raise ValueError(f"IVA rate not mapped to Catala rate class: {rate}")

    domestic_base = sum(inputs.get("sales", []))
    intra_base = sum(inputs.get("intra_eu", []))
    purchase_base = sum(inputs.get("domestic_purchases", []))
    import_base = inputs.get("imports", 0)
    domestic_output = _tax_amount(backend, domestic_base, rate_label, quarter)
    intra_output = _tax_amount(backend, intra_base, rate_label, quarter)
    domestic_input = _tax_amount(backend, purchase_base, rate_label, quarter)
    import_input = _tax_amount(backend, import_base, rate_label, quarter)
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
    executed = {
        "domestic_output": domestic_output,
        "intra_eu_output": intra_output,
        "surcharge": surcharge,
        "domestic_input": domestic_input,
        "import_input": import_input,
    }
    return VerticalResult(
        case_id,
        "general",
        executed,
        (
            "Iva_tax_rate.IvaTaxAmount",
            "Iva_retail_surcharge_rate.IvaRetailSurchargeAmount",
        ),
        GENERAL_GAPS,
    )
