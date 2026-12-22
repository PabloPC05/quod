"""Generate isolated F300 candidates from anchored, typed clauses."""
from decimal import Decimal as D, ROUND_HALF_UP
import re,sys,time
from functools import lru_cache
from plan300 import root,read,sha,Path,save

words=dict(uno=1,dos=2,tres=3,cinco=5,diez=10,veinte=20,veinticinco=25,cincuenta=50,sesenta=60)
words["cuatro millones de"]=4000000
ops=dict(ge=">=",gt=">",lt="<",le="<=")
units=dict(EUR="euros?",percent_points=r"(?:%|por\s+(?:100|ciento))",years="años?",days="días?",months="mes(?:es)?",count="")
def extract(p,lines):
    body=" ".join(s for s in lines[1:] if s and not s.startswith((">","#")))
    q=p["quote"]
    if body.count(q)!=1: raise ValueError("anchor")
    unit="percent_points" if p["kind"]=="percent" else p["unit"]
    pat=r"(?<![\w.,])(\d[\d.]*(?:,\d+)?|"+'|'.join(words)+r")\s*"+units[unit]+r"(?!\w)"
    hits=[D(words[s]) if s in words else D(s.replace(".","").replace(",",".")) for s in re.findall(pat,q.lower())]
    if not hits or hits[0]!=D(p["value"]): raise ValueError(str(hits))
    return hits[0]

def literal(x,t):
    return {"money":f"${x:.2f}","integer":str(int(x)),"decimal":f"{x:.4f}"}[t]

def generate(u,p,f,lines,v):
    scope=u["scope"]
    module=u["module"]
    k=p["kind"]
    t=u["inputs"][0]["type"]
    out=u["outputs"][0]["name"]
    expr="conditions_met"
    if k in ops:
        expr+=f" and (measure {ops[k]} {literal(v,t)})"
    else:
        if k=="percent": val=f"$1.00 * ((decimal of eligible_amount) * {v/100:.8f})"
        elif k=="fixed": val=literal(v,"money")
        elif k=="cap": val=f"if eligible_amount < {literal(v,t)} then eligible_amount else {literal(v,t)}"
        else: raise ValueError(k)
        expr=f"if conditions_met then ({val}) else $0"
    legal="\n".join(("    " if s.startswith(">") else "")+s for s in lines).rstrip()
    code=f"""> Module {module}

# {u['id']}

`{u['source']}:{u['lines'][0]}-{u['lines'][1]}`

{legal}

```catala-metadata
{f['catala_metadata']}
```

```catala
scope {scope}:
  label clause_result
  definition {out} equals
    {expr}
```
"""
    path=Path(f"src/f300/2026/{module.lower()}.catala_en.md")
    path.write_text(code)
    tests=[f"> Using {module}\n"]
    step=D(1 if t=="integer" else "0.01")
    xs=[D(0),v-step,v,v+step] if k in ops or k=="cap" else ([D(0)] if k=="fixed" else [D(0),step,D("1.25"),D("111.11")])
    for i,x in enumerate(xs+[xs[-1]]):
        on=i<len(xs)
        case=f"Test_{scope}_{i}"
        arg="" if k=="fixed" else f"  definition result.{u['inputs'][0]['name']} equals {literal(x,t)}\n"
        if k in ops:
            y=str(on and dict(ge=x>=v,gt=x>v,lt=x<v,le=x<=v)[k]).lower()
        else:
            amount=(v if k=="fixed" else min(v,x) if k=="cap" else x*v/100) if on else D(0)
            y=literal(amount.quantize(D(".01"),rounding=ROUND_HALF_UP),"money")
        tests.append(f"""
```catala
#[test]
declaration scope {case}:
  output result scope {module}.{scope}
scope {case}:
{arg}  definition result.conditions_met equals {str(on).lower()}
  assertion result.{out} = {y}
```
""")
    Path(f"src/f300/tests/test_{module.lower()}.catala_en.md").write_text("".join(tests))
    return f"{u['id']} {sha(path.read_bytes())} {path}"

@lru_cache(maxsize=32)
def source(path,digest):
    data=Path(path).read_bytes()
    if sha(data)!=digest:raise ValueError(path)
    return data.decode().splitlines()

def build(l):
    source.cache_clear()
    start=time.perf_counter()
    frozen=read(root/f"freeze_{l}.json")
    public=root/f"public_{l}.json"
    plan=root/f"{l}.json"
    assert sha(public.read_bytes())==frozen["public_sha256"] and sha(plan.read_bytes())==frozen["planner_sha256"]
    paths=[]
    for u,p,f in zip(read(public)["units"],read(plan),frozen["tickets"],strict=True):
        assert f["id"]==u["id"] and sha(f["catala_metadata"].encode())==f["catala_metadata_sha256"]
        a,b=u["lines"]
        lines=source(u["source"],u["source_sha256"])[a-1:b]
        try:
            if p["doubt"]:raise ValueError(p["doubt"])
            v=extract(p,lines)
        except ValueError as err:
            print(u["id"],err,p["value"],p["quote"][:120])
            continue
        paths.append(generate(u,p,f,lines,v))
    (root/f"hashes_{l}.txt").write_text("\n".join(paths)+"\n")
    print(l,len(paths),round(time.perf_counter()-start,3),flush=True)
    return len(paths)==50

if __name__=="__main__":
    for d in ("2026","tests"):Path("src/f300",d).mkdir(exist_ok=True,parents=True)
    sys.exit(not all([build(l) for l in sys.argv[1:]]))
