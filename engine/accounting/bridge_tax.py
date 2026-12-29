"""Borradores parciales 2026. Solo se agregan bases, retenciones y cuotas obtenidas de Catala."""

from __future__ import annotations

import calendar
from hashlib import sha256

from engine import modelos_otros_export as export

from .ledger import Ledger, cents

vc = export.vc
iva = export.iva
autonomos = export.autonomos

# Etiquetas de la vertical y casillas base/tipo/cuota del 303.
_RATES = {
    0: ("ZeroRate", "150", "151", "152"),
    400: ("SuperReducedRate", "01", "02", "03"),
    1000: ("ReducedRate", "04", "05", "06"),
    2100: ("GeneralRate", "07", "08", "09"),
}


def _vat(quarter, invoices):
    boxes = {}
    accrued = deductible = 0
    for row in invoices:
        rate, base = row["rate_bps"], row["base_cents"]
        label, base_box, rate_box, quota_box = _RATES[rate]
        quota = iva._tax_amount(vc, base, label, quarter)
        if quota != row["vat_cents"]:
            raise ValueError(f'La cuota registrada del asiento {row["entry_id"]} difiere de Catala')
        if row["kind"] == "emitida":
            accrued += quota
            boxes[rate_box] = rate // 100
        else:
            if not quota:
                continue
            deductible += quota
            base_box, quota_box = ("30", "31") if row["code"].startswith("21") else ("28", "29")
        boxes[base_box] = boxes.get(base_box, 0) + base
        boxes[quota_box] = boxes.get(quota_box, 0) + quota
    settlement = vc.run(
        "Iva_period_settlement", "IvaPeriodSettlement", iva.PACKAGE,
        accrued_vat_amount=vc.money(accrued), deductible_vat_amount=vc.money(deductible),
        pending_compensation_from_previous_periods=vc.money(0),
        taxpayer_opts_for_refund=vc.boolean(False), refund_option_available=vc.boolean(False),
    )
    result = int(settlement.settlement_result)
    boxes.update({"27": accrued, "45": deductible, "46": result, "71": result})
    values = dict(accrued=accrued, deductible=deductible, result=result,
                  amount_to_pay=int(settlement.amount_to_pay),
                  amount_to_compensate=int(settlement.amount_to_compensate))
    return dict(model="303", boxes=boxes, values=values)


def _income(invoices, depreciation, prior_year_net_income_cents, previous_installments_cents,
            professional_activity, withheld_income_bps, simplified):
    issued = [r for r in invoices if r["kind"] == "emitida"]
    gross = sum(r["base_cents"] for r in issued)
    withheld = sum(r["withheld_cents"] for r in issued)
    expenses = sum(r["base_cents"] for r in invoices if r["code"].startswith("6"))
    expenses += sum(r["amount_cents"] for r in depreciation)
    # La vertical completa calcula también RETA anual y fija a cero los pagos previos.
    # Invocar solo sus dos scopes de IRPF permite pasar el acumulado declarado de la casilla 05.
    income = vc.run(
        "Business_direct_estimation", "DirectBusinessNetIncome", autonomos.LIRPF,
        gross_business_income=vc.money(gross), deductible_business_expenses=vc.money(expenses),
        simplified_modality_applies=vc.boolean(simplified), opts_for_art_26_1_reduction=vc.boolean(False),
    )
    net = autonomos._cents(income.direct_business_net_income)
    share = vc.decimal(f"{withheld_income_bps}/10000")
    installment = vc.run(
        "Withholdings", "QuarterlyInstallmentsMod130", autonomos.LIRPF,
        professional_activity=vc.boolean(professional_activity),
        prior_year_withheld_income_percentage=share, current_period_withheld_income_percentage=share,
        activity_started_during_period=vc.boolean(False),
        economic_activity_net_income_for_period=vc.money(net),
        prior_year_net_income=vc.money(prior_year_net_income_cents),
        previous_installments_without_prior_year_minoracion=vc.money(previous_installments_cents),
        retentions_and_payments_on_account_for_period=vc.money(withheld),
        foreseeable_gross_income_for_tax_period=vc.money(gross),
        income_obtained_in_ceuta_or_melilla_with_deduction=vc.boolean(False),
        voluntary_higher_percentage=vc.option(None), destines_amounts_to_housing_with_financing=vc.boolean(False),
        two_or_more_activities_in_different_ordinals=vc.boolean(False),
        employment_income_with_art_88_1_communication=vc.boolean(False),
        housing_construction_or_extension=vc.boolean(False),
    )
    payment = autonomos._cents(installment.installment_payment)
    obliged = bool(installment.installment_obliged)
    boxes = {"01": gross, "02": gross - net, "03": net, "05": previous_installments_cents,
             "06": withheld, "19": payment if obliged and payment > 0 else None}
    return dict(model="130", boxes=boxes, values=dict(irpf_activity_net_income=net,
                mod130_obliged=obliged, mod130_payment=payment))


def _digest(data: dict) -> str:
    return sha256(export.canonical_json(data).encode()).hexdigest()


def _snapshot(ledger: Ledger, year: int):
    if type(year) is not int or year != 2026:
        raise ValueError("Solo se admite el ejercicio 2026")
    with ledger.transaction(write=False):
        invoices = [dict(r) for r in ledger.db.execute("""
            SELECT i.*,e.day FROM invoices i JOIN entries e ON e.id=i.entry_id
            WHERE e.day BETWEEN ? AND ? ORDER BY e.day,i.entry_id""", (f"{year}-01-01", f"{year}-12-31"))]
        depreciation = [dict(r) for r in ledger.db.execute("""
            SELECT d.*,e.day FROM depreciation d JOIN entries e ON e.id=d.entry_id
            WHERE e.day BETWEEN ? AND ? ORDER BY e.day,d.entry_id""", (f"{year}-01-01", f"{year}-12-31"))]
    return invoices, depreciation


def quarter_drafts(ledger: Ledger, *, year: int, quarter: int, prior_year_net_income_cents: int,
                   previous_installments_cents: int | None = None, professional_activity: bool = False,
                   withheld_income_bps: int | None = None, simplified: bool = False) -> dict:
    return _quarter(_snapshot(ledger, year), year=year, quarter=quarter,
                    prior_year_net_income_cents=prior_year_net_income_cents,
                    previous_installments_cents=previous_installments_cents,
                    professional_activity=professional_activity, withheld_income_bps=withheld_income_bps,
                    simplified=simplified)


def _quarter(snapshot, *, year, quarter, prior_year_net_income_cents, previous_installments_cents,
             professional_activity=False, withheld_income_bps=None, simplified=False) -> dict:
    if type(quarter) is not int or quarter not in range(1, 5):
        raise ValueError("Solo se admiten trimestres de 2026")
    if type(prior_year_net_income_cents) is not int or type(simplified) is not bool or type(professional_activity) is not bool:
        raise ValueError("Datos de actividad inválidos")
    if withheld_income_bps is None:
        if professional_activity:
            raise ValueError("Indique la proporción de ingresos profesionales sujetos a retención")
        withheld_income_bps = 0
    if cents(withheld_income_bps) > 10000:
        raise ValueError("Proporción de ingresos sujetos a retención fuera de rango")
    if previous_installments_cents is None:
        if quarter > 1:
            raise ValueError("Indique los pagos previos computables de la casilla 05, incluso si son cero")
        previous_installments_cents = 0
    if cents(previous_installments_cents) and quarter == 1:
        raise ValueError("El primer trimestre no admite pagos previos")
    start = f"{year}-{quarter*3-2:02}-01"
    end = f"{year}-{quarter*3:02}-{calendar.monthrange(year, quarter*3)[1]}"
    invoices = [row for row in snapshot[0] if row["day"] <= end]
    depreciation = [row for row in snapshot[1] if row["day"] <= end]
    facts = dict(prior_year_net_income_cents=prior_year_net_income_cents,
                 previous_installments_cents=previous_installments_cents, professional_activity=professional_activity,
                 withheld_income_bps=withheld_income_bps, simplified=simplified)
    vc.ensure(autonomos.LIRPF)
    vc.ensure(iva.PACKAGE)
    from catala_runtime import CatalaError

    try:
        with export._record_scopes() as vat_calls:
            vat = _vat(quarter, [r for r in invoices if r["day"] >= start])
        with export._record_scopes() as income_calls:
            income = _income(invoices, depreciation, **facts)
    except CatalaError as exc:
        raise ValueError(f"Catala {type(exc).__name__}") from exc
    report = dict(year=year, quarter=quarter, status="borrador_parcial", unit="EUR_cent",
                  facts=facts, entry_ids=[r["entry_id"] for r in invoices + depreciation],
                  books_sha256=_digest(dict(invoices=invoices, depreciation=depreciation)),
                  iva303=dict(**vat, trace=export._trace(vat_calls)),
                  autonomos130=dict(**income, trace=export._trace(income_calls)))
    return {**report, "sha256": _digest(report)}


def year_drafts(ledger: Ledger, *, year: int, previous_installments_cents: tuple[int, int, int, int],
                **facts) -> list[dict]:
    """Cuatro liquidaciones trimestrales con las cifras declaradas de cada casilla 05."""
    if len(previous_installments_cents) != 4:
        raise ValueError("Se requieren los pagos previos de los cuatro trimestres")
    snapshot = _snapshot(ledger, year)
    return [_quarter(snapshot, year=year, quarter=q, previous_installments_cents=previous, **facts)
            for q, previous in enumerate(previous_installments_cents, 1)]
