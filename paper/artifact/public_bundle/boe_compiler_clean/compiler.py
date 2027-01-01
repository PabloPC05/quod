"""Compile one BOE article. No source-specific dispatch or external dependencies."""
import argparse
import hashlib
import json
import re
from decimal import Decimal
from pathlib import Path

NUMBER = r"(?:[0-9]{1,3}(?:\.[0-9]{3})+|[0-9]+)(?:,[0-9]{1,2})?"
BASE = r" aplicable a la base liquidable general"
TAX = r" (?:del|en el) impuesto sobre la renta de las personas físicas"
INTRO = (r"(?:la )?(?:escala|tarifa)(?: autonómica| regional)?"
         rf"(?:(?:{BASE}| aplicable)?{TAX}|{TAX}{BASE}|{BASE})?"
         r" (?:es|será) la siguiente(?: \(en euros\))?:")
RATE = rf"el tipo (?:aplicable|de gravamen) (?:es|será) (?:del? )?({NUMBER}) *(?:%|por ciento)\."
AGE = r"(?:no obstante,? |por excepción,? )?para (?:los )?contribuyentes (menores|mayores) de (\d+) años,? "
REFERENCE = r"\b(?:ley(?= \d+/)|artículos?|arts?\.|apartado|disposición)\s+(?:\d+(?:[./-]\d+)*(?:\.[a-z]\))?|únic[oa]|adicional|final)(?!\w)"


def number(value):
    if not re.fullmatch(NUMBER, value):
        raise ValueError("número fuera de gramática")
    return Decimal(value.replace(".", "").replace(",", "."))


def parse_table(parts, euro_context):
    def cells(part):
        return [s.strip() for s in part["normalized"].strip("|").split("|")]

    headers = ("base liquidable(?: general)?", "cuota (?:íntegra|tributaria)",
               "resto (?:de (?:la )?)?base liquidable(?: general)?", "tipo (?:aplicable|de gravamen)")
    names = []
    for name in cells(parts[0]):
        name = re.sub(r"\((euros?|%)\)", r"\1", name)
        name = re.sub(r" +[–—-] +", " ", name)
        name = re.sub(r"\bb\. (?=liquidable)", "base ", name)
        name = re.sub(r"^tipo (porcentaje|%) (.+)$", r"tipo \2 \1", name)
        names.append(name.replace("porcentaje %", "porcentaje"))
    currency = r" (?:euros?|€)"
    if euro_context:
        currency = rf"(?:{currency})?"
    units = [r" (?:hasta|desde)" + currency, currency, r"(?: hasta)?" + currency, r" (?:porcentaje|%)"]
    if len(names) != 4 or any(not re.fullmatch(h + unit, n)
                              for h, n, unit in zip(headers, names, units)):
        raise ValueError("cabecera no reconocida")
    if len(parts) < 3 or len(cells(parts[1])) != 4 or not all(re.fullmatch(r":?-{3,}:?", c) for c in cells(parts[1])):
        raise ValueError("tabla incompleta")
    rows = []
    end = Decimal(0)
    for part in parts[2:]:
        floor, quota, width, rate = cells(part)
        floor, quota, rate = number(floor), number(quota), number(rate.removesuffix("%").strip())
        width = None if width.removesuffix(".") in ("en adelante", "resto", "en lo sucesivo") else number(width)
        if any(len(str(x).replace(".", "")) > 12 for x in (floor, quota, rate)):
            raise ValueError("precisión fuera de dominio")
        if floor != end or (width is not None and width <= 0) or rate > 100 or (not rows and quota):
            raise ValueError("tramo discontinuo o fuera de dominio")
        end = floor + width if width is not None else None
        rows.append(dict(line=part["line"], bracket_floor=str(floor), fixed_tax=str(quota),
                         bracket_width=str(width) if width is not None else None,
                         applicable_rate=str(rate / 100)))
    if end is not None:
        raise ValueError("falta tramo abierto")
    return rows


def emit(model):
    if not model["rules"]:
        return None
    scale = model["kind"] == "scale"
    scope = "ProgressiveScale" if scale else "ApplicableRate"
    output = "scale_gross_tax" if scale else "applicable_rate"
    literal = "".join(p["text"] for p in model["coverage"] if p["status"] != "editorial")
    code = [literal, "```catala-metadata", f"declaration scope {scope}:"]
    for name, kind in model["facts"].items():
        code.append(f"  input {name} content {kind}")
    code += [f"  output {output} content {'money' if scale else 'decimal'}",
             "```", "", "```catala", f"scope {scope}:"]
    if scale:
        code.append("  assertion base_amount >= $0")
    for i, rule in enumerate(model["rules"]):
        rate = format(Decimal(rule["applicable_rate"]), "f")
        value = rate if "." in rate else rate + ".0"
        if scale:
            floor = rule["bracket_floor"]
            value = (f"$1.00 * ((decimal of ${rule['fixed_tax']}) + "
                     f"((decimal of base_amount) - (decimal of ${floor})) * {value})")
            guard = f"base_amount >= ${floor}"
            if i and rule["bracket_width"]:
                upper = Decimal(floor) + Decimal(rule["bracket_width"])
                guard += f" and base_amount < ${upper}"
        elif i:
            guard = f"completed_age {rule['operator']} {rule['age']}"
        if i:
            code.extend(["  exception standard", f"  definition {output}",
                         f"    under condition {guard}", f"    consequence equals {value}"])
        else:
            code.extend(["  label standard", f"  definition {output} equals {value}"])
    return "\n".join(code + ["```", ""])


def compile_article(text, source, tax_year):
    if not text.strip() or not source or not isinstance(tax_year, int) or not 1000 <= tax_year <= 9999:
        raise ValueError("se requieren artículo, fuente y ejercicio")
    parts, table, rates = [], [], []
    section = "body"
    for line, raw in enumerate(text.splitlines(True), 1):
        norm = " ".join(raw.lower().split())
        if not norm:
            status = "space"
        elif not any(p["status"] != "space" for p in parts) and re.fullmatch(
                r"(?:#{1,6} )?artículo [\w.-]+(?: (?:bis|ter|quáter)\.?)?(?: [^:0-9%]+)?", norm
        ) and not re.search(r"salvo|excepto|cuando|deberá|siempre que|no obstante", norm):
            status = "heading"
        elif re.fullmatch(r"> <small>.*</small>", norm):
            status = "editorial"
        else:
            status = "pending"
        marker = re.match(r"^(\d+\.|[a-z]\)|uno\.|dos\.|tres\.) ", norm)
        if marker:
            section = marker[1]
            norm = norm[marker.end():]
        p = dict(line=line, section=section, text=raw, normalized=norm, status=status,
                 references=re.findall(REFERENCE, raw, re.I))
        parts.append(p)
        if status != "pending":
            continue
        if norm.startswith("|"):
            table.append(p)
        elif p["references"]:
            p["candidate"] = "reference"
        elif re.fullmatch(INTRO, norm):
            p["intro"] = True
        elif (match := re.fullmatch(RATE, norm)):
            rates.append((p, dict(line=line, applicable_rate=str(number(match[1]) / 100))))
        elif (match := re.fullmatch(AGE + RATE, norm)):
            rates.append((p, dict(line=line, operator="<" if match[1] == "menores" else ">",
                                  age=int(match[2]), applicable_rate=str(number(match[3]) / 100))))
        elif re.search(r"salvo|excepto|no obstante|por excepción", norm):
            p["candidate"] = "exception"
        elif re.search(r"siempre que|deberá|requisito|cuando", norm):
            p["candidate"] = "requirement"
    model = dict(source=source, tax_year=tax_year, sha256=hashlib.sha256(text.encode()).hexdigest(),
                 kind=None, rules=[], facts={}, coverage=parts)
    if table:
        try:
            prior = parts[0:table[0]["line"] - 1]
            context = next((p["normalized"] for p in reversed(prior) if p["normalized"]), "")
            rows = parse_table(table, context.endswith("(en euros):"))
            model.update(kind="scale", rules=rows, facts={"base_amount": "money"},
                         calculation="fixed_tax + (base_amount - bracket_floor) * applicable_rate",
                         domain="base_amount >= 0", selection="greatest bracket_floor <= base_amount")
            for p in table:
                p["status"] = "compiled"
            for p in parts:
                if p.get("intro") and p["line"] < table[0]["line"]:
                    p["status"] = "compiled"
        except ValueError as exc:
            model["error"] = str(exc)
    elif 0 < len(rates) <= 2 and "age" not in rates[0][1] and all("age" in r for _, r in rates[1:]):
        if all(Decimal(r["applicable_rate"]) <= 1 for _, r in rates):
            model.update(kind="rate", facts={"completed_age": "integer"} if len(rates) > 1 else {})
            for p, r in rates:
                p["status"] = "compiled"
                if "age" in r:
                    r["exception_to"] = rates[0][1]["line"]
                model["rules"].append(r)
    if len(rates) > 2:
        model["error"] = "prioridad de excepciones pendiente"
    if any(re.match(r"\s*(?:```|>|~~~)", p["text"]) and p["status"] != "editorial" for p in parts):
        model.update(rules=[], error="directiva Catala en la entrada")
        for p in parts:
            if p["status"] == "compiled":
                p["status"] = "pending"
    if not model["rules"] and not any(p["status"] == "pending" for p in parts):
        for p in parts:
            if p["status"] == "heading":
                p["status"] = "pending"
    model["sections"] = {}
    for p in parts:
        if p["status"] in ("compiled", "pending"):
            summary = model["sections"].setdefault(p["section"], {"compiled": [], "pending": []})
            summary[p["status"]].append(p["line"])
    model["pending"] = [p["line"] for p in parts if p["status"] == "pending"]
    model["status"] = "complete" if model["rules"] and not model["pending"] else "partial"
    return model, emit(model)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("article", type=Path)
    parser.add_argument("--source", required=True)
    parser.add_argument("--year", type=int, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    result, program = compile_article(args.article.read_bytes().decode(), args.source, args.year)
    args.out.mkdir(parents=True, exist_ok=False)
    (args.out / "article.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    if program:
        (args.out / "article.catala_en.md").write_text(program, encoding="utf8")
    print(result["status"])
    raise SystemExit(0 if result["status"] == "complete" else 2)
