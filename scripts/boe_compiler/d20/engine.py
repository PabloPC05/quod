"""Frozen D20 interface, evidence alignment and deterministic Catala emission."""
from decimal import Decimal
import json
from pathlib import Path
import re
import sys
import time
import subprocess

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"luna"))
from experiment import record,array,choice,string,validate,number,save,digest

status=choice("complete","partial","abstain")
tag=choice("requirement","exception","dependency","temporal","basis","pending")
schema=record(status=status,rate=string,base_cap=string,benefit_cap=string,
              guards=array(record(fact=choice("base_amount","completed_age","net_wealth"),
                                  operator=choice("<","<=",">",">=","="),value=string,quote=string)),
              evidence=array(record(kind=tag,quote=string,detail=string)),
              rate_quote=string,base_cap_quote=string,benefit_cap_quote=string)

COMMON="""Estudia el artículo BOE completo para el ejercicio 2026. No inventes reglas.
Contrato del ensayo: scope Benefit, input base_amount content money, input completed_age
content integer, input net_wealth content money, output benefit_amount content money.
base_amount es la magnitud monetaria a la que el texto aplica el beneficio antes de límites
propios. Edad cumplida y patrimonio previo no negativos. Devuelve el importe del beneficio,
no el saldo. Modela la regla porcentual general. Si hay varias categorías sin regla general,
proyecta la primera en orden de lectura, para un beneficiario de esa categoría. Aplica límites
y condiciones que se puedan expresar con las entradas. Identifica todas las ramas omitidas,
los hechos adicionales, vigencia y remisiones, con citas breves exactas. No confundas un
porcentaje de requisito con una cuantía. Si no puedes calcular esa proyección, abstente.
Marca partial si falta algo para resolver el artículo, incluso si puedes calcular la cuantía.
No uses indicadores globales de cumplimiento, datos externos ni umbrales inventados."""
INSTRUCTIONS={
"ir":"""Objeto del esquema. rate es porcentaje en puntos, base_cap tope monetario de base y
benefit_cap tope monetario del beneficio. Cifras textuales españolas sin unidad ni símbolo,
vacío y cita vacía cuando no consta. Para cada cifra incluye una cita literal que la contenga
y sea única en el artículo, sin puntos suspensivos. guards son requisitos simultáneos
comparables directamente. En evidence recoge fundamento, dependencias, requisitos y
excepciones aunque sean inejecutables. No proporciones números de línea.""",
"direct":"""Catala 1.3.2 inglés. Primera línea complete, partial o abstain. Salvo abstención,
emite únicamente dos bloques Markdown catala-metadata y catala. En el primero escribe
declaration scope Benefit: y las entradas y salida indicadas, con sangría. En el segundo
scope Benefit: y definition benefit_amount equals expresión. Operaciones compuestas en
decimal, decimal of base_amount y conversión final $1.00 * expresión decimal entre paréntesis.
Sintaxis Decimal.min of (x, y). Para excepciones label y exception. Escribe la trazabilidad
y omisiones en comentarios # dentro del código. No incluyas Module, Using ni tests."""}

def normalized(text):
    return " ".join(text.split())

def locate(body,quote):
    if not normalized(quote):
        raise ValueError("cita vacía")
    matches=list(re.finditer(r"\s+".join(map(re.escape,quote.split())),body))
    if len(matches)!=1:
        raise ValueError("cita ausente o ambigua: "+quote[:80])
    m=matches[0]
    return {"start":m.start(),"stop":m.end(),"line":body.count("\n",0,m.start())+1}

def amount(body,quote,raw,anchors,percentage=False):
    anchors.append(locate(body,quote))
    x=number(raw)
    suffix=r"\s*(?:%|por ciento|por 100|p[o.]?\s*100)" if percentage else r"(?!\d|[.,]\d)"
    if not re.search(r"(?<![\d.,])"+re.escape(raw)+suffix, normalized(quote),re.I):
        raise ValueError("la cita no acredita la cifra o unidad declarada")
    if x>100 and percentage:
        raise ValueError("porcentaje fuera del dominio")
    return format(x,"f")

def transpile(body,ir):
    validate(ir,schema)
    anchors=[]
    for e in ir["evidence"]:
        anchors.append(dict(locate(body,e["quote"]),kind=e["kind"]))
    rate=amount(body,ir["rate_quote"],ir["rate"],anchors,True)
    caps={}
    for key in ("base_cap","benefit_cap"):
        if ir[key] or ir[key+"_quote"]:
            caps[key]=amount(body,ir[key+"_quote"],ir[key],anchors)
    guards=[]
    for g in ir["guards"]:
        v=amount(body,g["quote"],g["value"],anchors)
        if g["fact"]=="completed_age":
            if "." in v:
                raise ValueError("edad no entera")
        else:
            v="$"+v
        guards.append(f'({g["fact"]} {g["operator"]} {v})')
    def limit(expr,key):
        if key in caps:
            return f"Decimal.min of ({expr}, (decimal of ${caps[key]}))"
        return expr
    base=limit("(decimal of base_amount)","base_cap")
    factor=format(Decimal(rate)/100,"f")
    if "." not in factor:
        factor+=".0"
    benefit=limit(f"(({base}) * {factor})","benefit_cap")
    result=f"$1.00 * ({benefit})"
    if guards:
        result="if "+" and ".join(guards)+" then "+result+" else $0"
    return anchors, f"""```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:
  definition benefit_amount equals {result}
```"""

def render(body,method,answer,folder):
    if method=="ir":
        ir=json.loads(answer)
        validate(ir,schema)
        status=ir["status"]
        if status=="abstain":
            return status
        anchors,code=transpile(body,ir)
        save(folder/"anchors.json",anchors)
    else:
        status,_,code=answer.strip().partition("\n")
        status=status.strip().lower()
        if status=="abstain":
            return status
        if status not in ("partial","complete"):
            raise ValueError("falta estado inicial")
        if not re.fullmatch(r"\s*```catala-metadata\s*\n[^`]*```\s*```catala\s*\n[^`]*```\s*",code):
            raise ValueError("se requieren los dos bloques Catala")
        if re.search(r"(?m)^\s*(?:>|#\[|declaration scope (?!Benefit\b))",code):
            raise ValueError("directiva ajena")
    literal="".join(line for line in body.splitlines(True) if not line.lstrip().startswith(">"))
    (folder/"candidate.catala_en.md").write_text(literal+"\n\n"+code.rstrip()+"\n")
    return status

def ask(body,method,feedback,folder):
    prompt="\n".join([COMMON,INSTRUCTIONS[method],feedback,"Artículo:",body])
    data=dict(prompt=prompt,schema=schema if method=="ir" else None)
    start=time.monotonic()
    proc=subprocess.run(["node",HERE.parent/"luna/transport.mjs"],input=json.dumps(data),
                        text=True,capture_output=True,timeout=155)
    raw=json.loads(proc.stdout) if not proc.returncode else {"failure":proc.stderr[-600:]}
    save(folder/"turn.json",dict(raw,seconds=time.monotonic()-start,prompt_sha256=digest(prompt.encode())))
    return raw
