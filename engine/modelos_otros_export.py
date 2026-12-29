"""Borradores parciales locales para 2026. Las cifras proceden de Catala y sus verticales."""

from __future__ import annotations

import json
import os
import re
import sys
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Any, get_type_hints

if __package__:
    # Las verticales importan los módulos de engine/ por su nombre corto.
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import vertical_autonomos as autonomos
import vertical_catala as vc
import vertical_coverage as coverage
import vertical_iva_303 as iva
import vertical_patrimonio_isd as patrimonio

Boxes = dict[str, int | str | None]


@dataclass
class _Call:
    module: str
    inputs: Any
    result: Any
    count: int = 1


@contextmanager
def _record_scopes():
    """Observa también llamadas entre módulos generados que no pasan por vc.run.

    En Catala 1.3.2 cada scope Python recibe SIn y devuelve S en el mismo módulo.
    Solo se observa el hilo de la petición. No se modifican las verticales ni el runtime.
    """
    calls: dict[str, _Call] = {}
    previous = sys.getprofile()

    def record(frame, event, result):
        if event != "return" or frame.f_code.co_argcount != 1:
            return
        cls = type(result)
        if "_2026." not in cls.__module__ or cls.__module__ != frame.f_globals.get("__name__"):
            return
        scope = cls.__name__
        inputs = frame.f_locals[frame.f_code.co_varnames[0]]
        if type(inputs).__name__ != scope + "In":
            return
        module = cls.__module__.split(".")[-1]
        if scope in calls:
            if calls[scope].module != module:
                raise RuntimeError(f"Scope ambiguo: {scope}")
            calls[scope].count += 1
        else:
            calls[scope] = _Call(module, inputs, result)

    sys.setprofile(record)
    try:
        yield calls
    finally:
        sys.setprofile(previous)


def _trace(calls: dict[str, _Call]) -> list[dict]:
    entries = coverage.load()
    trace = []
    for scope, call in sorted(calls.items()):
        path = vc.relative_module_path(call.module)
        state = coverage.state_of(path, entries)
        digest = vc.module_sha256(call.module)
        if not state or not digest:
            raise ValueError(f"Falta fuente o cobertura de {call.module}")
        trace.append(dict(module=call.module, scope=scope, path=path, sha256=digest,
                          coverage_state=state, calls=call.count))
    if not trace:
        raise ValueError("Sin evidencia Catala")
    return trace


def _validate(data: dict, schema: dict, required=()):
    for key in required:
        if key not in data:
            raise ValueError(f"Falta {key}")
    for key, value in data.items():
        kind = schema.get(key)
        if kind is None:
            raise ValueError(f"Campo no admitido: {key}")
        if kind in (list[int], tuple[int, ...], tuple[int, int, int]):
            valid = isinstance(value, list) and all(type(x) is int for x in value)
            if valid and kind == tuple[int, int, int]:
                valid = len(value) == 3 and bool(date(*value))
        elif kind == (int | None):
            valid = value is None or type(value) is int
        else:
            valid = type(value) is kind
        if not valid:
            raise ValueError(f"Tipo inválido en {key}")
        if key in {"withheld_percentage", "attributed_share", "shareholding_stake", "shareholding_family_stake"}:
            if not re.fullmatch(r"(?:0(?:\.[0-9]+)?|1(?:\.0+)?)", value):
                raise ValueError(f"{key} debe ser una fracción entre 0 y 1")


def _boxes(*numbers: int) -> Boxes:
    return {f"{i:02}": None for i in numbers}


def _iva303(data, calls):
    schema = dict.fromkeys(("sales", "intra_eu", "domestic_purchases", "sales_adjustments",
                            "purchase_adjustments"), list[int])
    schema.update(dict.fromkeys(("quarter", "rate_bps", "own_use", "imports", "surcharge_subset",
                                 "carry", "prior_invoice_received", "undercharged_purchase",
                                 "invoiced_rate_bps", "exports", "surcharge_bps"), int))
    schema.update(scope=str, apply_credit=bool)
    _validate(data, schema, ("quarter", "rate_bps"))
    if data.get("scope", "vat_quarter") != "vat_quarter" or data["quarter"] not in range(1, 5):
        raise ValueError("Se requiere régimen general trimestral (quarter 1..4)")
    if data.get("surcharge_subset") and data["rate_bps"] != 2100:
        raise ValueError("Solo se admite el recargo general de la vertical")
    if data.get("carry", 0) < 0:
        raise ValueError("Saldo pendiente negativo")
    inputs = {"scope": "vat_quarter", **data}
    result = iva.assess({"row": {"id": "local", "inputs": inputs}})
    boxes = _boxes(*range(1, 61), *range(62, 67), *range(68, 82), 83, 84, *range(86, 100),
                   *range(107, 113), 120, *range(122, 129), *range(150, 159), *range(165, 171),
                   *range(500, 525), *range(700, 736))
    boxes.update({k: v for k, v in result.official_boxes.items() if k != "67"})
    # La vertical no desglosa las bases de los ajustes ni las compras por clase de bien.
    if data["rate_bps"] == 0:
        boxes["150"] = int(calls["IvaTaxAmount"].inputs.taxable_base_in)
        boxes["151"], boxes["152"] = 0, result.executed["domestic_output"]
        boxes["28"] = boxes["29"] = None
    if data.get("intra_eu"):
        boxes["11"] = result.executed["intra_eu_output"]
    if "surcharge_bps" in data or data.get("surcharge_subset"):
        rate = vc.run("Iva_retail_surcharge_rate", "IvaRetailSurchargeRate", iva.PACKAGE,
                      rate_class=calls["IvaRetailSurchargeAmount"].inputs.rate_class_in).surcharge_rate
        if "surcharge_bps" in data and rate != vc.decimal(f'{data["surcharge_bps"]}/10000'):
            raise ValueError("El recargo no coincide con el tipo calculado por Catala")
        if data.get("surcharge_subset"):
            boxes["22"] = data["surcharge_subset"]
            boxes["23"] = format(rate, ".2%").removesuffix("%")
            boxes["24"] = result.executed["surcharge"]
    boxes["60"], boxes["110"] = data.get("exports"), data.get("carry")
    if result.executed["result"] < 0 and not (data.get("apply_credit") and data.get("carry")):
        boxes["72"] = result.executed["amount_to_compensate"]
    return dict(model="303", quarter=data["quarter"], boxes=boxes, values=result.executed,
                gaps=sorted(result.gaps))


def _patrimonio714(data, calls):
    schema = get_type_hints(patrimonio.WealthCase)
    del schema["regional_ip_scale"], schema["regional_ip_scale_approved"]
    _validate(data, schema, ("assets_cents",))
    case = patrimonio.WealthCase(**data)
    result = patrimonio.evaluate_wealth_and_itsgf(case)
    limit = calls["IpIrpfJointLimit"].result
    boxes = _boxes(*range(1, 47), 48, 49, 50, 55, 56, 57, 61)
    boxes.update({
        "23": int(calls["IpNetTaxableBase"].inputs.assets_and_rights_value_in),
        "24": int(calls["IpNetTaxableBase"].result.charges_and_debts_value),
        "25": result.ip_taxable_base_cents, "26": int(calls["IpExemptMinimum"].result.exempt_minimum),
        "27": result.ip_liquidable_base_cents, "29": result.ip_gross_tax_cents,
        "32": case.long_term_gains_cents, "33": int(limit.limit_amount),
        "34": case.irpf_gross_tax_cents, "35": case.irpf_tax_on_long_term_gains_cents,
        "37": int(limit.quotas_considered), "38": int(limit.excess_amount),
        "40": int(limit.net_gross_tax), "41": int(calls["IpForeignTaxDeduction"].result.deduction_amount),
        "42": case.ceuta_assets_cents, "44": int(calls["IpCeutaMelillaBonus"].result.bonus_amount),
        "55": result.ip_tax_due_cents, "61": result.primary_residence_exempt_cents,
    })
    return dict(model="714", form_year=2025, boxes=boxes, values=asdict(result))


def _autonomos(data, calls):
    schema = get_type_hints(autonomos.AutonomousCase)
    for key in ("general_table", "reduced_table", "contribution_rates", "applicable_bracket_index"):
        del schema[key]
    _validate(data, schema, ("gross_business_income_cents", "quarter_net_income_cents",
                             "prior_year_net_income_cents"))
    # Evitar los importes de ejemplo del caso sintético en las cadenas auxiliares.
    facts = dict(case_id="local", social_security_contributions_cents=0,
                 iva_sales_taxable_base_cents=0, net_income_before_provisions_cents=0)
    case = autonomos.AutonomousCase(**(facts | data))
    if not 1 <= case.annual_period_months <= 12 or not 0 <= case.days_registered <= 365:
        raise ValueError("Periodo de alta inválido para 2026")
    values = autonomos.evaluate_autonomo(case).values
    if "net_income_before_provisions_cents" not in data or case.estimation_method == "normal":
        del values["irpf_simplified_expenses"]
    boxes = _boxes(*range(1, 20))
    boxes["03"], boxes["06"] = case.quarter_net_income_cents, case.withheld_cents
    # El scope publica el ingreso, truncado a cero. No reconstruye un resultado negativo.
    if values["mod130_obliged"] and values["mod130_payment"] > 0:
        boxes["17"] = boxes["19"] = values["mod130_payment"]
    return dict(model="130", boxes=boxes, values=values)


def _madrid(case, data, group):
    package = patrimonio.CCAA
    deed = vc.boolean(case.formalized_in_public_deed)
    amount = vc.money(case.amount_cents)
    reduction = vc.run(
        "Isd_madrid_cash_donation_reduction", "IsdMadridCashDonationReduction", package,
        donation_amount=amount, relationship_group=group,
        donee_is_second_degree_collateral_by_consanguinity=vc.boolean(data.get("second_degree_collateral", False)),
        previous_reductions_to_same_donee_amount=vc.money(0),
        donation_destined_to_eligible_purpose_within_one_year=vc.boolean(data.get("eligible_purpose", False)),
        destination_manifested_in_donation_deed=vc.boolean(data.get("destination_in_deed", False)),
        donation_formalized_in_public_deed=deed, public_deed_formalized_after_voluntary_period=vc.boolean(False),
    ).cash_donation_reduction
    module = vc.module("Isd_donation_reductions", package)
    item = module.IsdDonationReduction(
        reduction_amount=reduction,
        reduction_origin=vc.enum(module.IsdReductionOrigin, "RegionalOwn"),
        replaced_state_reduction_amount=vc.option(None))
    base = vc.run("Isd_donation_reductions", "IsdDonationTaxableBaseReductions", package,
                  regional_reductions_regulated=vc.boolean(True), regional_regulation_applicable=vc.boolean(True),
                  taxable_base_before_reductions=amount, state_reductions=vc.array([]),
                  regional_reductions=vc.array([item])).taxable_base
    tariff = "Isd_madrid_tariff_and_coefficient"
    gross = vc.run(tariff, "IsdMadridTariff", package, taxable_base=base).gross_tax
    mult = vc.run(tariff, "IsdMadridMultiplierCoefficient", package, gross_tax=gross,
                  relationship_group=group, preexisting_wealth=vc.money(case.preexisting_wealth_cents))
    bonus = vc.run(
        "Isd_madrid_donation_bonification_and_liability", "IsdMadridDonationTaxLiability", package,
        tax_liability_before_bonification=mult.tax_liability, taxable_base=amount, relationship_group=group,
        transaction_in_cash_or_article_12_assets=vc.boolean(True),
        source_of_funds_justified_and_manifested_in_deed=vc.boolean(data["source_of_funds_documented"]),
        formalization_in_public_deed_required=vc.boolean(True), donation_formalized_in_public_deed=deed,
        public_deed_formalized_after_voluntary_period=vc.boolean(False),
        proportion_of_assets_declared_in_self_assessment=vc.decimal("1"))
    result = patrimonio.DonationAssessment(case.region, int(gross), int(bonus.tax_liability),
                                           int(bonus.bonification_amount))
    boxes = _boxes(*range(1, 27))
    boxes.update({"01": int(amount), "03": int(amount), "05": int(reduction), "06": int(base),
                  "07": int(base), "10": int(gross), "11": json.loads(mult.multiplier_coefficient.to_json()),
                  "12": int(mult.tax_with_multiplier), "17": int(mult.tax_with_multiplier),
                  "18": int(mult.excess_reduction), "19": int(mult.tax_liability),
                  "20": result.bonification_cents, "26": result.tax_due_cents})
    return result, boxes


def _andalucia(case, data, group):
    day = date.fromisoformat(data["delivery_date"])
    if day.year != 2026:
        raise ValueError("delivery_date debe pertenecer a 2026")
    delivery = vc.date(day.year, day.month, day.day)
    package = patrimonio.CCAA
    amount = vc.money(case.amount_cents)
    scale = vc.run("Isd_andalucia_tariff", "IsdAndaluciaDonationScale", package,
                   reduced_taxable_base=amount, accumulated_previous_taxable_bases=vc.money(0))
    tariff = vc.run("Isd_andalucia_tariff", "IsdAndaluciaDonationTariff", package,
                    reduced_taxable_base=amount, theoretical_taxable_base=scale.theoretical_taxable_base,
                    gross_tax=scale.gross_tax, relationship_group=group)
    documented = vc.boolean(data["source_of_funds_documented"])
    bonus = vc.run(
        "Isd_andalucia_donation_bonus", "IsdAndaluciaDonationBonus", package,
        current_tax_exact=tariff.current_tax_exact, state_deductions=vc.money(0),
        relationship_group=group, taxable_base=amount, spontaneous_share=vc.decimal("1"),
        constitutive_public_document=vc.boolean(case.formalized_in_public_deed),
        previous_non_formal_gifts=vc.money(0),
        public_document_date=vc.option(delivery if case.formalized_in_public_deed else None),
        delivery_date=delivery, simultaneous_delivery=vc.boolean(True), cash_or_article_12_assets=vc.boolean(True),
        source_of_funds_proven=documented, source_of_funds_declared=documented,
        cash_installments=vc.boolean(False), single_deed_all_installments=vc.boolean(False))
    result = patrimonio.DonationAssessment(case.region, int(scale.gross_tax), int(bonus.net_tax),
                                           int(bonus.regional_bonus_amount))
    boxes = _boxes(*range(100, 149), 150, 151, 152, 160, 161, 162, 196, 199, 270, 271, 272,
                   274, 275, 299, *range(415, 435))
    boxes.update({"100": int(amount), "103": int(amount), "108": int(amount), "109": result.gross_tax_cents,
                  "110": json.loads(tariff.multiplier_coefficient.to_json()), "111": int(tariff.tax_liability),
                  "136": int(tariff.tax_liability), "271": result.bonification_cents,
                  "272": result.tax_due_cents, "274": result.tax_due_cents,
                  "275": result.tax_due_cents, "152": result.tax_due_cents})
    return result, boxes


def _isd(data, calls):
    schema = get_type_hints(patrimonio.DonationCase)
    region = data.get("region")
    required = ["region", "amount_cents", "relationship_group", "formalized_in_public_deed"]
    if region in ("madrid", "andalucia"):
        schema.update(source_of_funds_documented=bool)
        required.append("source_of_funds_documented")
    if region == "madrid":
        schema.update(second_degree_collateral=bool, eligible_purpose=bool, destination_in_deed=bool)
    if region == "andalucia":
        schema.update(delivery_date=str)
        required.append("delivery_date")
    _validate(data, schema, required)
    case = patrimonio.DonationCase(**{k: data[k] for k in get_type_hints(patrimonio.DonationCase) if k in data})
    if case.amount_cents < 0 or case.preexisting_wealth_cents < 0:
        raise ValueError("La donación y el patrimonio previo deben ser no negativos")
    if region in ("madrid", "andalucia"):
        module = vc.module("Isd_state_tariff_and_tax", patrimonio.CCAA)
        group = vc.enum(module.IsdRelationshipGroup, case.relationship_group)
        evaluate = _madrid if region == "madrid" else _andalucia
        result, boxes = evaluate(case, data, group)
    elif region == "galicia":
        result = patrimonio.evaluate_donation_isd(case)
        out = calls["GaliciaIsdOrdinaryLiquidation"].result
        if out.tax_liability.value is None:
            raise ValueError("Liquidación gallega indeterminada")
        boxes = dict.fromkeys(("01 03 07 08 11 13a 22 13 14 15 23 24.a 24.b 24.c 24.d 24.e 24.f "
                               "24.g 24 27 30 31 32 33 34 35 36 37a 37b 37 38").split())
        boxes.update({"01": case.amount_cents, "11": int(out.taxable_base.value),
                      "23": int(out.taxable_base.value), "27": int(out.taxable_base_after_reductions.value),
                      "30": result.gross_tax_cents, "31": json.loads(out.multiplier_coefficient.value.to_json()),
                      "32": result.tax_due_cents})
    elif region == "state":
        result = patrimonio.evaluate_donation_isd(case)
        mult = calls["IsdMultiplierCoefficient"].result
        boxes = _boxes(*range(1, 45))
        boxes.update({"01": case.amount_cents, "03": case.amount_cents, "17": case.amount_cents,
                      "18": result.gross_tax_cents, "19": json.loads(mult.multiplier_coefficient.to_json()),
                      "20": int(mult.tax_with_multiplier), "27": int(mult.tax_with_multiplier),
                      "28": int(mult.excess_reduction), "29": result.tax_due_cents, "44": result.tax_due_cents})
    else:
        raise ValueError("region debe ser andalucia, galicia, madrid o state")
    return dict(model="651", region=region, boxes=boxes, values=asdict(result))


MODELS = {"iva303": _iva303, "patrimonio714": _patrimonio714, "autonomos": _autonomos, "isd": _isd}


def draft(command: str, data: dict) -> dict:
    if command not in MODELS or not isinstance(data, dict):
        raise ValueError("Se requiere un modelo conocido y un objeto JSON")
    vc.ensure("lirpf_2026")
    from catala_runtime import CatalaError

    try:
        with _record_scopes() as calls:
            report = MODELS[command](data, calls)
    except CatalaError as error:
        raise ValueError(f"Catala {type(error).__name__}: {error.message}") from error
    return dict(year=2026, status="borrador_parcial", unit="EUR_cent", trace=_trace(calls), **report)


def canonical_json(report: dict) -> str:
    return json.dumps(report, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(",", ":"))


def write_draft(path: Path, report: dict, *, confirmed: bool = False) -> None:
    if confirmed is not True:
        raise PermissionError("Se requiere --confirmar")
    content = (canonical_json(report) + "\n").encode()
    # Publicación atómica sin reemplazo. Un error de escritura no deja un JSON truncado.
    with NamedTemporaryFile(dir=path.parent) as stream:
        os.fchmod(stream.fileno(), 0o600)
        stream.write(content)
        stream.flush()
        os.link(stream.name, path)
