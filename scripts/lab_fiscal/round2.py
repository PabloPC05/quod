"""Segundo lote. Solo consume fragmentos congelados y fuentes con huella."""
import argparse
import json
import re
import sys
from decimal import Decimal
from pathlib import Path
from generate import digest, money

PLAN = Path(__file__).with_name("round2.json")
NUMBER = r"(?:[0-9]{1,3}(?:\.[0-9]{3})+|[0-9]+)(?:,[0-9]+)?"
FIGURE = re.compile(rf"(?<![\w.,])({NUMBER}|cinco)\s*(euros?\b|años?\b|por (?:100|ciento)\b|%)", re.I)
RANGE = re.compile(r"entre (\d+) y (\d+) años")
CLASSES = ["General", "GoodsUnderTheArticle91OneRate", "GoodsUnderTheArticle91TwoRate",
           "ManufacturedTobacco"]


def load(plan):
    fragment = json.loads(Path(plan["fragment"]).read_text())
    ticket, = [t for t in fragment["tickets"] if t["id"] == plan["ticket"]]
    for spec in (ticket, fragment["planner_freeze"]):
        if digest(spec["catala_metadata"].encode()) != spec["catala_metadata_sha256"]:
            raise ValueError("metadata")
    if (digest(json.dumps(ticket, sort_keys=True).encode()) != plan["contract"]
            or not ticket["edge_classes_strict"]):
        raise ValueError("contrato")
    norms = json.loads(Path("sources/MANIFEST.json").read_text())["norms"]
    norm, = [n for n in norms if n["id"] == fragment["source_norm"] and n["tax_year"] == 2026]
    data = Path(norm["local_path"]).read_bytes()
    if digest(data) != norm["sha256"] or norm["sha256"] != plan["source_sha256"]:
        raise ValueError("fuente")
    lines = data.decode().splitlines()
    passages = {}
    for key, ref in ticket["source_lines"].items():
        path, span = ref.split(":")
        a, b = map(int, span.split("-"))
        if path != norm["local_path"] or not 1 <= a <= b <= len(lines):
            raise ValueError(ref)
        passages[key] = "\n".join(lines[a-1:b])
    return ticket, passages


def value(token):
    return Decimal(5) if token.lower() == "cinco" else Decimal(token.replace(".", "").replace(",", "."))


def typed(text):
    result = {"euros": [], "porcentajes": [], "años": []}
    for number, unit in FIGURE.findall(text):
        unit = unit.lower()
        key = "años" if unit.startswith("año") else "euros" if unit.startswith("euro") else "porcentajes"
        result[key].append(value(number))
    result["años"].extend(value(m[0]) for m in RANGE.findall(text))
    return {k: sorted(set(v)) for k, v in result.items()}


def extract(kind, parts):
    # La selección del artículo precede a la extracción. Se excluyen remisiones y notas.
    text = parts[next(iter(parts))]
    if kind == "age_band":
        (lo, hi), = RANGE.findall(text)
        amount, = re.findall(rf"autorizados: ({NUMBER}) euros\.", text)
        return dict(lower=value(lo), upper=value(hi), fixed=value(amount))
    if kind == "rates":
        rates = re.findall(rf"^([1-4])\.º [^\n]*?, el ({NUMBER}) por ciento\.$", text, re.M)
        if [i for i, _ in rates] != list("1234"):
            raise ValueError("orden o número de tipos")
        return {key: value(rate) for key, (_, rate) in zip(CLASSES, rates)}
    if kind == "filing":
        limit, = re.findall(rf"resulte superior a ({NUMBER}) euros\.", parts["obligados_art_37"])
        return dict(strict_limit=value(limit))
    if kind == "carry":
        first, second = re.findall(r"(?:menores de|menos de) (\d+) años", text)
        term, = re.findall(r"en los (cinco|\d+) años inmediatos y sucesivos", text)
        if first != second:
            raise ValueError("edad de origen y aplicación distintas")
        return dict(strict_age=value(first), window=value(term))
    raise ValueError(kind)


def body(kind, p, scopes):
    if kind == "age_band":
        return f"""scope {scopes[0]}:
  label no_right_to_fertility_treatment_deduction_art_4_uno_ab
  definition fertility_treatment_deduction equals $0

  exception no_right_to_fertility_treatment_deduction_art_4_uno_ab
  definition fertility_treatment_deduction
  under condition
    general_income_limit_met and (treatment_amount > $0)
    and (taxpayer_age >= {p['lower']}) and (taxpayer_age <= {p['upper']})
  consequence equals
    {money(p['fixed'])} * (Decimal.max of (0.0, deduction_amount_coefficient))"""
    if kind == "rates":
        expr = "match rate_class with pattern\n" + "\n".join(
            f"    -- {key}: {p[key]/100:.4f}" for key in CLASSES)
        return f"""scope {scopes[0]}:
  definition surcharge_rate equals
    {expr}

scope {scopes[1]}:
  definition applicable_surcharge_rate equals
    {expr}
  definition surcharge_amount equals
    vat_taxable_base_of_the_operation * applicable_surcharge_rate"""
    if kind == "filing":
        return f"""scope {scopes[0]}:
  definition tax_due equals
    Money.max of ($0, net_gross_tax - deductions_and_bonuses_amount)
  definition filing_obligation equals
    (tax_due > $0) or (assets_and_rights_value > {money(p['strict_limit'])})"""
    if kind == "carry":
        return f"""scope {scopes[0]}:
  definition applicable_pending_deductions equals
    Money.min of ((Money.max of ($0, available_gross_tax)),
      (Money.max of ($0, pending_rent_deduction))
      + (if taxpayer_age < {p['strict_age']}
         then (Money.max of ($0, pending_descendants_deduction))
            + (Money.max of ($0, pending_housing_deduction))
         else $0))"""
    raise ValueError(kind)


def points(u, step):
    return sorted({Decimal(0), u-step, u, u+step})


def cases(kind, p, module):
    cent = Decimal(".01")
    if kind == "filing":
        for x in points(p["strict_limit"], cent):
            yield 0, [money(0), money(0), money(x)], [x > p["strict_limit"], money(0)]
        for due in points(Decimal(0), cent):
            yield 0, [money(1+due), money(1), money(0)], [due > 0, money(max(0, due))]
    if kind == "carry":
        for age in points(p["strict_age"], 1):
            yield 0, ["$12", "$20", "$30", age, "$100"], [money(62 if age < p["strict_age"] else 12)]
        for available in points(Decimal(62), cent):
            yield 0, ["$12", "$20", "$30", 35, money(available)], [money(min(62, available))]
    if kind == "age_band":
        for x in sorted(set(points(p["lower"], 1)+points(p["upper"], 1))):
            yield 0, ["$1", x, True, "0.5"], [money(p["fixed"]/2 if p["lower"] <= x <= p["upper"] else 0)]
        for x in points(Decimal(0), cent):
            yield 0, [money(x), p["lower"], True, "1.0"], [money(p["fixed"] if x > 0 else 0)]
        yield 0, ["$1", p["upper"], False, "1.0"], ["$0"]
    if kind == "rates":
        for key in CLASSES:
            variant = f"{module}.IvaRetailSurchargeRateClass.{key}"
            yield 0, [variant], [f"{p[key]/100:.4f}"]
            for x in [-100, 0, 100]:
                yield 1, [variant, money(x)], [money(p[key]*x/100)]


def tests(t, kind, p):
    name = t["module_name"]
    yield "> Using " + name
    for i, (index, inputs, outputs) in enumerate(cases(kind, p, name)):
        scope = t["scopes"][index]
        fields = t["catala_metadata"].split(f"declaration scope {scope}:")[1].split("declaration scope")[0]
        case = "Test_" + t["id"].replace("-", "") + "_Generated_" + str(i)
        yield f"""
```catala
#[test]
declaration scope {case}:
  output result scope {name}.{scope}
scope {case}:"""
        for role, values in [("input", inputs), ("output", outputs)]:
            keys = re.findall(rf"^  {role} (\w+) content", fields, re.M)
            for key, x in zip(keys, values, strict=True):
                literal = str(x).lower() if isinstance(x, bool) else str(x)
                prefix = "definition" if role == "input" else "assertion"
                op = "equals" if role == "input" else "="
                yield f"  {prefix} result.{key} {op} {literal}"
        yield "```"


def render(plan):
    t, parts = load(plan)
    kind = plan["kind"]
    p = extract(kind, parts)
    if p != {k: Decimal(v) for k, v in plan["expected"].items()}:
        raise ValueError("extracción distinta de la referencia")
    # Sangrar las citas para que Catala conserve el texto sin leer directivas.
    source = re.sub(r"^> ", "    > ", "\n\n".join(parts.values()), flags=re.M)
    module = (t["module_header"]+"\n\n"+source+"\n\n```catala-metadata\n"+t["catala_metadata"]
              +"\n```\n\n```catala\n"+body(kind, p, t["scopes"])+"\n```\n")
    return {t["target_file"]: module, t["test_file"]: "\n".join(tests(t, kind, p))+"\n"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("--cohort", choices=("historical", "pending", "all"), default="all")
    args = parser.parse_args()
    args.out.mkdir(exist_ok=False)
    for plan in json.loads(PLAN.read_text()):
        cohort = "historical" if plan["kind"] in {"age_band", "rates"} else "pending"
        if args.cohort not in ("all", cohort):
            continue
        if plan["kind"] == "carry":
            print("W2-BI-28 bloqueado para uso fiscal. Solo saldos ya elegibles.", file=sys.stderr)
        for rel, text in render(plan).items():
            dest = args.out / plan["ticket"] / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text)
            print(digest(text.encode()), rel)
