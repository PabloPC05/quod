"""Compila tres patrones revisados exclusivamente en un directorio de salida vacío."""
import argparse
import hashlib
import json
from pathlib import Path
from decimal import Decimal
from extract import regex, source

REGISTRY = Path(__file__).with_name("parameters.json")
TEMPLATES = {"W5-IP-05": "exempt_cap", "W2-BI-17": "general_reduction", "W2-NA-29": "independent_caps"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def validate(item):
    key = item["ticket"]
    if item["template"] != TEMPLATES[key] or item["period"] != ["2026-01-01", "2026-12-31"]:
        raise ValueError("plantilla o ejercicio")
    region = {"W5-IP-05": "IP_19_1991", "W2-BI-17": "bizkaia", "W2-NA-29": "navarra"}[key]
    path = ("docs/wave5_backlog/ip_itsgf.json" if key == "W5-IP-05"
            else f"docs/wave2_backlog/{region}.json")
    fragment = json.loads(Path(path).read_text())
    ticket, = [t for t in fragment["tickets"] if t["id"] == key]
    norm, lines = source(region.upper())
    freeze = fragment["planner_freeze"]
    for spec in (ticket, freeze):
        if digest(spec["catala_metadata"].encode()) != spec["catala_metadata_sha256"]:
            raise ValueError("metadata")
    if (item["ticket_digest"] != digest(json.dumps(ticket, sort_keys=True).encode())
            or item["source"] != norm["local_path"] or item["sha256"] != norm["sha256"]
            or item["snapshot"] != fragment["source"].get("consolidated_as_of",
                                                          norm.get("source_effective_date"))
            or item["lines"] != ticket["source_lines"]):
        raise ValueError("cambio de fuente o contrato")
    passages = []
    for path in item["lines"].values():
        file, interval = path.split(":")
        a, b = map(int, interval.split("-"))
        if file != item["source"] or not 1 <= a <= b <= len(lines):
            raise ValueError("referencia")
        passages.append("\n".join(lines[a-1:b]))
    params = item["parameters"]
    keys = {"cap", "rate"} if key == "W2-NA-29" else {"reduction"}
    if key == "W5-IP-05":
        keys = {"exemption"}
    if set(params) != keys:
        raise ValueError("parámetros")
    for name, param in params.items():
        unit = "percent" if name == "rate" else "EUR"
        if param["unit"] != unit or param["type"] != ("decimal" if unit == "percent" else "money"):
            raise ValueError("unidad")
        value = param["values"]
        if set(value) != {item["period"][0]} or type(value[item["period"][0]]) is not int:
            raise ValueError("fecha o tipo")
    values = {k: v["values"][item["period"][0]] for k, v in params.items()}
    figures = [regex(p) for p in passages]
    if key == "W2-NA-29":
        expected = [dict(porcentajes=[values["rate"]], euros=[values["cap"]])] * 2
    elif key == "W2-BI-17":
        expected = [dict(porcentajes=[], euros=[values["reduction"]]), dict(porcentajes=[], euros=[])]
    if key == "W5-IP-05":
        expected = [dict(porcentajes=[], euros=[values["exemption"]])]
    if figures != expected:
        raise ValueError("cifra sin respaldo")
    return ticket, passages, values


def money(n):
    return ("-" if n < 0 else "") + f"${abs(n):,.2f}"


def body(p):
    if "exemption" in p:
        return f"""  definition exempt_value equals
    if qualifies_as_primary_residence
    then Money.min of ({money(p['exemption'])}, Money.max of ($0, primary_residence_value))
    else $0
  definition taxable_value equals primary_residence_value - exempt_value"""
    if "cap" in p:
        return "\n".join(
            f"""  definition {base}_base equals
    if {gate} then Decimal.min of ({p['cap']}.0, decimal of (Money.max of ($0, {amount})))
    else 0.0
  definition {out} equals $1.00 * ({base}_base * {p['rate']}%)"""
            for base, gate, amount, out in [
                ("union", "dues_declared_by_the_organization", "union_dues", "union_dues_deduction"),
                ("party", "contributions_declared_by_the_party", "political_party_contributions",
                 "political_party_deduction")])
    return f"""  definition general_scale_after_reduction equals
    Money.max of ($0, general_scale_gross_tax - {money(p['reduction'])})
  definition gross_tax_after_reduction equals
    gross_tax - general_scale_gross_tax + general_scale_after_reduction
  definition net_tax equals
    Money.max of ($0, gross_tax_after_reduction - total_deductions)"""


def boundaries(t, p):
    threshold = Decimal(p.get("cap", p.get("reduction", p.get("exemption"))))
    cent = Decimal(".01")
    name = t["module_name"]
    yield "> Using " + name
    points = [Decimal(0), threshold-cent, threshold, threshold+cent, -cent, cent, threshold+1]
    for i, x in enumerate(points):
        scope = "Test_" + t["id"].replace("-", "") + "_Lab_" + str(i)
        yield f"""
```catala
#[test]
declaration scope {scope}:
  output result scope {name}.{t['scopes'][0]}
scope {scope}:"""
        if "exemption" in p:
            qualifies = i != 6
            exempt = min(max(x, 0), threshold) if qualifies else 0
            inputs = dict(primary_residence_value=money(x),
                          qualifies_as_primary_residence=str(qualifies).lower())
            outputs = dict(exempt_value=exempt, taxable_value=x-exempt)
        elif "cap" in p:
            amount = (max(0, min(x, threshold)) * Decimal(p["rate"]) / 100).quantize(cent)
            inputs = dict(union_dues=money(x), political_party_contributions=money(x),
                          dues_declared_by_the_organization="true", contributions_declared_by_the_party="false" if i == 6 else "true")
            outputs = dict(union_dues_deduction=amount, political_party_deduction=0 if i == 6 else amount)
        else:
            inputs = dict(gross_tax=money(x+100), general_scale_gross_tax=money(x),
                          total_deductions="$102.00" if i == 6 else "$100.00")
            remaining = max(0, x-threshold)
            outputs = dict(gross_tax_after_reduction=100+remaining, net_tax=0 if i == 6 else remaining)
        for k, v in inputs.items():
            yield f"  definition result.{k} equals {v}"
        for k, v in outputs.items():
            yield f"  assertion result.{k} = {money(v)}"
        yield "```"


def render(item):
    t, passages, p = validate(item)
    module = "\n\n".join([t["module_header"], *passages,
                            "```catala-metadata\n" + t["catala_metadata"] + "\n```",
                            "```catala\nscope " + t["scopes"][0] + ":\n" + body(p) + "\n```"])
    return {t["target_file"]: module+"\n", t["test_file"]: "\n".join(boundaries(t, p))+"\n"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("ticket", choices=TEMPLATES)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    item, = [i for i in json.loads(REGISTRY.read_text()) if i["ticket"] == args.ticket]
    files = render(item)
    args.out.mkdir(exist_ok=False)
    for path, data in files.items():
        dest = args.out / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(data)
