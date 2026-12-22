"""Generador de cuantías por artículo, sin acceso a los controles independientes."""
import argparse
import json
import re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from fifty_luna import contracts
from generate import digest, money
from round2 import typed, points

LUNA = Path("docs/fifty/luna.jsonl")
ALTERNATIVES = {"F50-16", "F50-31", "F50-32"}
LAST_PAIR = {"F50-39", "F50-41", "F50-42"}


def predicate(u):
    key = u["id"]
    names = [f["name"] for f in u["inputs"][1:]]
    if key in ALTERNATIVES:
        return " or ".join(names), None
    if key in LAST_PAIR:
        return " and ".join(names[:-2]+["("+" or ".join(names[-2:])+")"]), None
    if key in {"F50-02", "F50-23", "F50-49", "F50-50"}:
        if digest(LUNA.read_bytes()) != "bbbadeac2b4210d906cbfdf3adf56a7e1fcd0aa01b748909c1adfeb142d86a10":
            raise ValueError("Revisar las propuestas de Luna antes de emitir")
        draft, = [r["answer"] for r in map(json.loads, LUNA.read_text().splitlines()) if r["id"] == key]
        if draft["exclusion"]:
            # El importe ya se controla con la precondición común en money.
            return draft["condition"].split(" and ")[0], (draft["exclusion"], False)
        if draft["waiver"]:
            return draft["condition"].split(" or ")[0], (draft["condition"].split(" or ")[1], True)
        return draft["condition"], None
    if key == "F50-06":
        return "(epigraph = 4) or (epigraph = 9)", None
    if key == "F50-07":
        return "qualifying_concession", None
    if key == "F50-08":
        names[1] = "(maximum_mass_kg <= 3500)"
    if key == "F50-11":
        names[-1] = "(holding_years >= 5)"
    if key == "F50-13":
        names = names[:2]+["((Money.max of (real_value, declared_value)) >= $1,000,000.00)"]
    if any(f["type"] != "boolean" for f in u["inputs"][1:]) and key not in {"F50-08","F50-11","F50-13"}:
        raise ValueError(key)
    return " and ".join(names), None


def code(u, p, source):
    amounts = typed("\n".join(s for s in source.splitlines() if not s.startswith(">")))["porcentajes"]
    if amounts != [Decimal(p["rate_percent"])]:
        raise ValueError("tipo sin respaldo "+u["id"])
    base = u["inputs"][0]["name"]
    out = u["outputs"][0]["name"]
    condition, exception = predicate(u)
    amount = f"$1.00 * ((decimal of {base}) * {amounts[0]/100:.5f})"
    literal = re.sub(r"^> ", "    > ", source, flags=re.M)
    intro = f"> Module {u['module']}\n\n# {u['id']}\n\n`{u['source']}:{u['lines'][0]}-{u['lines'][1]}`\n\n"
    body = f"""scope {u['scope']}:
  label article_amount
  definition {out} equals
    if ({base} > $0) and ({condition})
    then {amount} else $0"""
    if exception:
        flag, grant = exception
        guard = f"({base} > $0) and ({flag})" if grant else flag
        body += f"""

  exception article_amount
  definition {out} under condition {guard}
  consequence equals {amount if grant else '$0'}"""
    return intro + literal + "\n\n```catala-metadata\n" + p["catala_metadata"] + "\n```\n\n```catala\n" + body + "\n```\n"


def samples(u):
    key = u["id"]
    args = {f["name"]: True for f in u["inputs"][1:]}
    if key == "F50-02":
        args.update(fiscal_horsepower=Decimal("16"), length_metres=Decimal("9"))
    if key == "F50-06":
        args.update(epigraph=4)
    if key == "F50-08":
        args.update(maximum_mass_kg=3000)
    if key == "F50-11":
        args.update(holding_years=5)
    if key == "F50-13":
        args.update(real_value=1000000, declared_value=0)
    if key == "F50-23":
        args.update(unrelated_building=False)
    if key == "F50-50":
        args.update(article_48_applied=False)
    for x in ("0", "0.01", "100.50", "1234.56"):
        yield Decimal(x), args, True
    off = {k: False if type(v) is bool else v for k,v in args.items()}
    if key == "F50-06":
        off["epigraph"] = 1
    yield Decimal(100), off, False
    if key in {"F50-23","F50-50"}:
        yield Decimal(100), dict.fromkeys(args, True), False
    if key == "F50-49":
        yield Decimal(100), dict(args, retention_met=False), True
    for field, threshold, step, op in {
        "F50-02": [("fiscal_horsepower",15,".01","gt"),("length_metres",8,".01","gt")],
        "F50-06": [("epigraph",4,"1","eq"),("epigraph",9,"1","eq")],
        "F50-08": [("maximum_mass_kg",3500,"1","le")],
        "F50-11": [("holding_years",5,"1","ge")],
        "F50-13": [("real_value",1000000,".01","ge"),("declared_value",1000000,".01","ge")],
    }.get(key, []):
        for x in points(Decimal(threshold), Decimal(step)):
            data = args.copy()
            if key == "F50-02":
                data.update(passenger_vehicle=field=="fiscal_horsepower",
                            recreational_boat=field=="length_metres",art_or_antique=False)
            if key == "F50-13":
                data.update(real_value=0, declared_value=0)
            data[field] = x
            applies = {"gt":x>threshold,"eq":x==threshold,"le":x<=threshold,"ge":x>=threshold}[op]
            yield Decimal(100), data, applies


def tests(u, p):
    yield "> Using "+u["module"]
    for i, (x, args, applies) in enumerate(samples(u)):
        name = f"Test_{u['scope']}_{i}"
        yield f"""
```catala
#[test]
declaration scope {name}:
  output result scope {u['module']}.{u['scope']}
scope {name}:"""
        args = {**args, u["inputs"][0]["name"]:x}
        for f in u["inputs"]:
            v = args[f["name"]]
            literal = {"money":money, "integer":str, "decimal":lambda d:f"{d:.2f}",
                       "boolean":lambda b:str(b).lower()}[f["type"]](v)
            yield f"  definition result.{f['name']} equals {literal}"
        expected = (x*Decimal(p["rate_percent"])/100).quantize(Decimal(".01"), rounding=ROUND_HALF_UP)
        yield f"  assertion result.{u['outputs'][0]['name']} = {money(expected if applies else 0)}"
        yield "```"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("--start",type=int,default=1)
    parser.add_argument("--end",type=int,default=50)
    parser.add_argument("--blocked", action="store_true")
    args = parser.parse_args()
    args.out.mkdir(exist_ok=False)
    for i,(u,p,text) in enumerate(contracts(),1):
        if not args.start <= i <= args.end or (p["blocked"] or u["id"] == "F50-30") != args.blocked:
            continue
        name = u["module"].lower()
        for rel, content in [(f"2026/{name}",code(u,p,text)),(f"tests/test_{name}","\n".join(tests(u,p))+"\n")]:
            dest = args.out / "src/fifty" / (rel+".catala_en.md")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content)
            print(u["id"],digest(content.encode()),dest.relative_to(args.out))
