"""Diseños de registro AEAT de 2026 para declaraciones ordinarias en territorio común."""

from __future__ import annotations

import hashlib
import os
import re
import unicodedata
from pathlib import Path
from tempfile import NamedTemporaryFile

if __package__:
    from . import modelos_otros_export as export
else:
    import modelos_otros_export as export

vc = export.vc
_PERIODS = {"303": r"[1-4]T", "130": r"[1-4]T", "202": r"[1-3]P",
            "111": r"[1-4]T|0[1-9]|1[0-2]", "115": r"[1-4]T|0[1-9]|1[0-2]"}


def _name(value: str, width: int) -> str:
    if not isinstance(value, str) or not value.isprintable():
        raise ValueError("Nombre inválido")
    text = "".join(c for c in unicodedata.normalize("NFD", value.upper())
                   if not unicodedata.combining(c))
    text = " ".join(text.split())
    if not re.fullmatch(r"[A-Z0-9 ]+", text) or len(text) > width:
        raise ValueError(f"Se requieren de 1 a {width} letras, cifras o espacios")
    return text.ljust(width)


def _number(value: int, width: int = 17, *, signed: bool = False) -> str:
    if type(value) is not int or (value < 0 and not signed):
        raise ValueError("Valor no admisible en el campo numérico")
    sign = "N" if value < 0 else ""
    if abs(value) >= 10 ** (width - len(sign)):
        raise ValueError("Desbordamiento del campo numérico")
    return sign + str(abs(value)).zfill(width - len(sign))


class _Page:
    """Posiciones desde 1, como en los diseños publicados. Los intervalos son inclusivos."""

    def __init__(self, code: str, size: int, *numeric_ranges: tuple[int, int]):
        self.data = [" "] * size
        self.put(1, f"<T{code}>")
        self.put(size - 11, f"</T{code}>")
        for start, end in numeric_ranges:
            self.put(start, "0" * (end - start + 1))

    def put(self, start: int, text: str):
        if start < 1 or start + len(text) - 1 > len(self.data):
            raise ValueError("Posición fuera del diseño")
        self.data[start - 1:start - 1 + len(text)] = text

    def money(self, start: int, cents: int, *, signed: bool = False):
        self.put(start, _number(cents, signed=signed))

    def render(self) -> str:
        return "".join(self.data)


def _validate(data, required, optional=()):
    if not isinstance(data, dict) or set(data) - set(required) - set(optional) or set(required) - set(data):
        raise ValueError(f"Datos incompatibles con el perfil. Obligatorios: {', '.join(required)}")


def _retentions(model, data):
    if model == "111":
        _validate(data, (), ("employment", "professionals", "employment_in_kind", "professionals_in_kind"))
        page = _Page("11101000", 1000, (109, 537))
        groups = [(i, data[k]) for i, k in enumerate((
            "employment", "employment_in_kind", "professionals", "professionals_in_kind")) if k in data]
        width, totals = 8, (487, 521)
    else:
        page = _Page("11501000", 500, (109, 191))
        groups = [(0, data)]
        width, totals = 15, (175,)
    total = 0
    for i, group in groups:
        _validate(group, ("recipients", "base_cents", "withheld_cents"))
        start = 109 + 42 * i
        page.put(start, _number(group["recipients"], width))
        page.money(start + width, group["base_cents"])
        page.money(start + width + 17, group["withheld_cents"])
        if not group["recipients"] or not group["base_cents"] or group["withheld_cents"] > group["base_cents"]:
            raise ValueError("Perceptores, base o retención incoherentes")
        total += group["withheld_cents"]
    if not groups:
        raise ValueError("Se requiere al menos un perceptor")
    for start in totals:
        page.money(start, total)
    return [page], total, []


def _iva(period, data):
    _validate(data, ("quarter", "rate_bps"), ("sales", "domestic_purchases", "intra_eu", "imports",
                                              "exports", "own_use", "surcharge_subset", "surcharge_bps"))
    if period != f"{data['quarter']}T":
        raise ValueError("El trimestre no coincide con el periodo")
    report = export.draft("iva303", data)
    b, values = report["boxes"], report["values"]
    if any(v < 0 for key in ("sales", "domestic_purchases", "intra_eu") for v in data.get(key, [])):
        raise ValueError("Las rectificaciones requieren otro perfil")
    if data.get("own_use", 0) < 0:
        raise ValueError("Autoconsumo negativo")
    if data.get("surcharge_subset", 0) > sum(data.get("sales", [])):
        raise ValueError("El recargo supera las ventas")
    page = _Page("30301000", 1581, (131, 1035))
    page.put(109, "223222222")
    page.put(127, "2200" if period == "4T" else "2000")
    # Los tipos marcados como constantes figuran incluso si la base es cero.
    for pos, rate in ((226, 400), (304, 1000), (343, 2100), (484, 175),
                      (523, 50), (601, 140), (640, 520)):
        page.put(pos, _number(rate, 5))
    base, quota, start = {0: ("150", "152", 131), 400: ("01", "03", 209),
                          1000: ("04", "06", 287), 2100: ("07", "09", 326)}[data["rate_bps"]]
    page.money(start, b[base])
    page.money(start + 22, b[quota])
    intra = sum(data.get("intra_eu", []))
    for pos in (365, 849):
        page.money(pos, intra)
        page.money(pos + 17, values["intra_eu_output"])
    page.money(623, data.get("surcharge_subset", 0))
    page.money(645, values["surcharge"])
    page.money(696, b["27"], signed=True)
    page.money(713, sum(data.get("domestic_purchases", [])))
    page.money(730, values["domestic_input"])
    page.money(781, data.get("imports", 0))
    page.money(798, values["import_input"])
    page.money(1002, b["45"], signed=True)
    page.money(1019, b["46"], signed=True)
    result = _Page("30303000", 1017, (12, 424), (441, 457))
    result.money(29, data.get("exports", 0))
    result.put(216, _number(b["65"] * 100, 5))
    for pos, box in ((199, "64"), (221, "66"), (340, "69"), (408, "71")):
        result.money(pos, b[box], signed=True)
    if not any((b[base], intra, data.get("imports"), data.get("exports"), sum(data.get("domestic_purchases", [])))):
        result.put(425, "X")
    return [page, result], b["71"], report["trace"]


def _irpf(data):
    _validate(data, ("gross_business_income_cents", "deductible_business_expenses_cents",
                     "quarter_net_income_cents", "prior_year_net_income_cents"),
              ("withheld_cents", "professional_activity", "withheld_percentage", "estimation_method"))
    report = export.draft("autonomos", data)
    income, expenses = data["gross_business_income_cents"], data["deductible_business_expenses_cents"]
    b = report["boxes"]
    if income - expenses != b["03"] or not report["values"]["mod130_obliged"]:
        raise ValueError("Revise la obligación y el rendimiento neto acumulado del 130")
    # La salida pública está truncada a cero. Aislamos 04 con una ejecución auxiliar
    # sin retenciones ni minoración y sólo desglosamos 13 si es identificable.
    gross = export.draft("autonomos", dict(data, withheld_cents=0, prior_year_net_income_cents=1_200_001))
    amount = gross["values"]["mod130_payment"]
    previous = amount - b["06"]
    payment = report["values"]["mod130_payment"]
    if payment == 0 and data["prior_year_net_income_cents"] <= 1_200_000:
        raise ValueError("El ingreso truncado no permite determinar la minoración de la casilla 13")
    subtotal = max(0, previous)
    reduction = subtotal - payment
    if reduction < 0 or (data["prior_year_net_income_cents"] > 1_200_000 and reduction):
        raise ValueError("No se puede conciliar el desglose con el ingreso de Catala")
    page = _Page("13001000", 600, (109, 431))
    for index, value in {1: income, 2: expenses, 3: b["03"], 4: amount, 6: b["06"], 7: previous,
                         12: subtotal, 13: reduction, 14: payment, 17: payment, 19: payment}.items():
        page.money(109 + (index - 1) * 17, value, signed=index in (3, 7, 14, 17, 19))
    trace = report["trace"]
    counts = {(t["module"], t["scope"]): t["calls"] for t in gross["trace"]}
    for entry in trace:
        entry["calls"] += counts[entry["module"], entry["scope"]]
    return [page], payment, trace


def _lis(data):
    common = ("cnae", "applicable_tax_rate", "net_turnover_previous_twelve_months_cents",
              "entity_under_article_29_4_or_5", "period_instalment_option_exercised")
    prior = ("prior_period_gross_tax", "prior_period_deductions_and_bonuses",
             "prior_period_withholdings_and_payments_on_account")
    current = ("partial_period_taxable_base", "period_bonuses", "withholdings_and_payments_on_account",
               "prior_instalments_of_the_period")
    _validate(data, common, [k + "_cents" for k in prior + current])
    turnover = data["net_turnover_previous_twelve_months_cents"]
    excluded = data["entity_under_article_29_4_or_5"]
    opted = data["period_instalment_option_exercised"]
    _number(turnover)
    if (type(excluded) is not bool or type(opted) is not bool
            or not isinstance(data["cnae"], str) or not re.fullmatch("[0-9]{4}", data["cnae"])
            or data["applicable_tax_rate"] not in ("0.25", "0.23", "0.15")
            or turnover >= 1_000_000_000):
        raise ValueError("Se requiere CNAE 2025 y modalidad ordinaria de tipo único sin DA 14ª")
    first = _Page("20201000", 700, (149, 437))
    second = _Page("20202000", 900, (13, 501), (525, 711))
    first.put(110, "01012026" + data["cnae"])
    first.put(132, data["applicable_tax_rate"][2:])
    if data["applicable_tax_rate"] == "0.23":
        first.put(126, "X")
    if turnover < 100_000_000:
        first.put(130, "X")
    module = "Lis_instalment_payment"
    vc.ensure("lis_2026")
    with export._record_scopes() as calls:
        obligation = vc.run(module, "LisInstalmentPaymentObligation", "lis_2026",
                            entity_under_article_29_4_or_5=vc.boolean(excluded),
                            net_turnover_previous_twelve_months=vc.money(turnover),
                            period_instalment_option_exercised=vc.boolean(opted))
        if not obligation.instalment_payment_required.value:
            raise ValueError("Entidad excluida del pago fraccionado")
        if obligation.period_instalment_modality_compulsory.value:
            first.put(127, "X")
        use_current = obligation.period_instalment_modality_applies.value
        first.put(147, "0B" if use_current else "0A")
        keys = current if use_current else prior
        _validate(data, (*common, *(k + "_cents" for k in keys)))
        amounts = {k: data[k + "_cents"] for k in keys}
        for value in amounts.values():
            _number(value)
        args = {k: vc.money(v) for k, v in amounts.items()}
        if use_current:
            rate = vc.decimal(data["applicable_tax_rate"])

            def payment(**inputs):
                result = vc.run(module, "LisPeriodInstalmentPayment", "lis_2026",
                                applicable_tax_rate=rate, **inputs)
                return int(result.instalment_payment_amount)

            due = payment(**args)
            # Sin ajustes al resultado contable. Para obtener el porcentaje con dos
            # decimales se ejecuta el mismo scope sobre 100 EUR sin minoraciones.
            zeros = {k: vc.money(0) for k in current[1:]}
            first.money(200, amounts["partial_period_taxable_base"])
            first.money(353, amounts["partial_period_taxable_base"])
            second.money(13, amounts["partial_period_taxable_base"])
            second.put(30, _number(payment(partial_period_taxable_base=vc.money(10000), **zeros), 5))
            second.money(103, payment(partial_period_taxable_base=args["partial_period_taxable_base"], **zeros))
            second.money(378, amounts["period_bonuses"])
            second.money(395, amounts["withholdings_and_payments_on_account"])
            second.put(412, "10000")
            second.money(417, amounts["prior_instalments_of_the_period"])
            second.money(451, due)
            second.money(485, due)
        else:
            result = vc.run(module, "LisPriorPeriodInstalmentPayment", "lis_2026", **args)
            due = int(result.instalment_payment_amount)
            first.money(149, amounts[prior[0]] - amounts[prior[1]] - amounts[prior[2]])
            first.money(183, due)
    return [first, second], due, export._trace(calls)


def export_boe(model: str, *, period: str, nif: str, name: str, developer_nif: str,
               data: dict, first_name: str = "", year: int = 2026, path: Path | None = None,
               confirmed: bool = False) -> dict:
    """Devuelve el contenido ASCII exacto. Publicación local opcional y sin reemplazo."""
    if path is not None and confirmed is not True:
        raise PermissionError("La escritura requiere confirmed=True")
    if (not isinstance(model, str) or model not in _PERIODS or type(year) is not int or year != 2026
            or not isinstance(period, str) or not re.fullmatch(_PERIODS[model], period)
            or not isinstance(data, dict)):
        raise ValueError("Modelo, ejercicio, periodo o datos incompatibles")
    for identifier in (nif, developer_nif):
        if not isinstance(identifier, str) or not re.fullmatch("[A-Z0-9]{9}", identifier):
            raise ValueError("NIF inválido")
    if not isinstance(name, str) or not name.strip() or not isinstance(first_name, str):
        raise ValueError("Nombre o razón social inválidos")
    if model == "130" and not first_name:
        raise ValueError("Indique nombre y apellidos por separado")
    if model == "303":
        identity = _name(" ".join(filter(None, (name, first_name))), 80)
        pages, due, trace = _iva(period, data)
    else:
        identity = _name(name, 60) + (_name(first_name, 20) if first_name else " " * 20)
        if model == "130":
            pages, due, trace = _irpf(data)
        elif model == "202":
            pages, due, trace = _lis(data)
        else:
            pages, due, trace = _retentions(model, data)
    kind = "I" if due > 0 else "C" if due < 0 else "N"
    pages[0].put(13, kind + nif + identity)
    pages[0].put(104 if model == "202" else 103, str(year) + period)
    code = f"T{model}0{year}{period}0000"
    header = f"<{code}><AUX>{' ' * 70}0001    {developer_nif}{' ' * 213}</AUX>"
    content = header + "".join(page.render() for page in pages) + f"</{code}>"
    raw = content.encode("ascii")
    if path is not None:
        path = Path(path)
        with NamedTemporaryFile(dir=path.parent) as stream:
            os.fchmod(stream.fileno(), 0o600)
            stream.write(raw)
            stream.flush()
            os.link(stream.name, path)
    return dict(model=model, year=year, period=period, content=content, byte_length=len(raw),
                sha256=hashlib.sha256(raw).hexdigest(), catala_trace=trace, submitted=False,
                written=path is not None)
