"""Small experiment on progressive tables. Run from the repository root."""
import hashlib
import json
import re
import subprocess
import sys
import time
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from compiler import emit, number

def record(**fields):
    return dict(type="object", required=list(fields), properties=fields, additionalProperties=False)

def array(item):
    return dict(type="array",items=item)

def choice(*values):
    return dict(type="string",enum=values)

string = {"type":"string"}
integer = {"type":"integer"}
schema = record(
    operation=choice("progressive_scale","unsupported"),
    rows=array(record(line=integer, lower=string, fixed=string, rate_percent=string)),
    passages=array(record(line=integer, kind=choice("requirement","exception","dependency",
        "scope","pending","editorial","header"), description=string)))
common = """Lee el artículo íntegro. Calcula únicamente la cuota de la escala publicada.
Contrato común Catala 1.3.2 inglés: scope ProgressiveScale, input base_amount content money,
output scale_gross_tax content money. Usa el importe y las reglas del texto, sin inventar
requisitos. Conserva los decimales hasta la conversión final. Las notas no son reglas.
Numera líneas desde 1 incluyendo huecos y título. Identifica requisitos, excepciones,
remisiones y dependencias sin darlos por cumplidos. Indica pasajes pendientes."""
instructions = {
    "ir": """Devuelve el objeto del esquema. rows contiene los tramos según BOE, con números
en formato español literal, sin símbolos de unidad. passages clasifica por línea todo el
resto no vacío y detalla el fundamento o limitación. Puedes repetir línea si hay varios hechos.""",
    "direct": """Devuelve exclusivamente dos bloques Markdown, catala-metadata para la declaración y
catala para las definiciones. No añadas módulos ni pruebas. En comentarios Catala # documenta
la correspondencia de líneas y pendientes. Usa sintaxis Catala, label y exception para excepciones."""
}

def validate(value, spec):
    kind=spec["type"]
    if type(value) is not {"integer":int,"string":str,"array":list,"object":dict}[kind]:
        raise ValueError("type "+kind)
    if "enum" in spec and value not in spec["enum"]:
        raise ValueError("enum")
    if kind=="object":
        if value.keys()!=spec["properties"].keys():
            raise ValueError("keys")
        for key, sub in spec["properties"].items():
            validate(value[key],sub)
    if kind=="array":
        for element in value:
            validate(element,spec["items"])

def transpile(body, ir):
    validate(ir,schema)
    lines=body.splitlines()
    rules=[]
    coverage={}
    for item in ir["passages"]:
        i=item["line"]
        if not 1<=i<=len(lines) or not item["description"].strip():
            raise ValueError("source passage")
        coverage.setdefault(i,[]).append(item["kind"])
    if ir["operation"]!="progressive_scale" or not ir["rows"]:
        raise ValueError("unsupported")
    for item in ir["rows"]:
        i=item["line"]
        if not 1<=i<=len(lines) or i in coverage:
            raise ValueError("row provenance")
        cells=[c.strip().rstrip("%").strip() for c in lines[i-1].strip().strip("|").split("|")]
        values=[item[k] for k in ("lower","fixed","rate_percent")]
        if len(cells)!=4 or values!=[cells[0],cells[1],cells[3]]:
            raise ValueError(f"source mismatch line {i}")
        floor,fixed,percent=map(number,values)
        if percent>100 or (not rules and (floor or fixed)):
            raise ValueError("domain")
        if rules:
            width=floor-Decimal(rules[-1]["bracket_floor"])
            if width<=0:
                raise ValueError("order")
            rules[-1]["bracket_width"]=str(width)
        rules.append(dict(line=i,bracket_floor=str(floor),bracket_width=None,
                          fixed_tax=str(fixed),applicable_rate=str(percent/100)))
        coverage[i]=["row"]
    numeric={n for n,s in enumerate(lines,1) if re.match(r"^\s*\|\s*\d",s)}
    if numeric!={r["line"] for r in rules}:
        raise ValueError("row omitted")
    omitted=[n for n,s in enumerate(lines,1) if s.strip() and n not in coverage]
    # No claim that prose or the third column has been given executable semantics.
    model=dict(kind="scale",facts={"base_amount":"money"},rules=rules,coverage=[],
               omitted=omitted,classification=coverage,status="partial",
               pending=["third column and eligibility require independent review",
                        "non-table passages are classified only"])
    return model,emit(model)

def ask(body,method,feedback=""):
    prompt="\n".join([common,instructions[method],feedback,"Artículo:",body])
    data=dict(prompt=prompt,schema=schema if method=="ir" else None)
    start=time.monotonic()
    run=subprocess.run(["node",HERE/"transport.mjs"],input=json.dumps(data),
                        text=True,capture_output=True,timeout=150)
    result=json.loads(run.stdout) if not run.returncode else {"failure":run.stderr[-1200:]}
    return dict(result,seconds=time.monotonic()-start,prompt=prompt)

def generate(directory,method,body,feedback=""):
    directory.mkdir()
    raw=ask(body,method,feedback)
    save(directory/"turn.json",raw)
    if "failure" in raw:
        raise ValueError(raw["failure"])
    answer=raw["answer"]
    if method=="ir":
        model,code=transpile(body,json.loads(answer))
        save(directory/"model.json",model)
    else:
        if not re.fullmatch(r"\s*```catala-metadata\n[^`]*```\s*```catala\n[^`]*```\s*",answer):
            raise ValueError("expected two Catala blocks")
        if re.search(r"(?m)^\s*(?:>|#\[|declaration scope (?!ProgressiveScale))",answer):
            raise ValueError("unexpected directive")
        code=answer
    (directory/"candidate.catala_en.md").write_text(body+"\n\n"+code+"\n")

def save(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")

def digest(data):
    return hashlib.sha256(data).hexdigest()

if __name__=="__main__":
    public=json.loads(Path(sys.argv[1]).read_text())
    unit=next(x for x in public["units"] if x["id"]=="A20-01")
    source=Path(unit["source"]).read_bytes()
    assert digest(source)==unit["source_sha256"]
    body=unit["text"]
    assert body in source.decode()
    target=Path(sys.argv[2])
    target.mkdir()
    (target/"article.md").write_text(body)
    for method in instructions:
        try:
            generate(target/method,method,body)
        except ValueError as exc:
            print(method,exc)
