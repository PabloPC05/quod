"""Compare magnitude recovery without reading formalized modules or any tests."""
from collections import Counter
import json,re,sys,time
from build300 import D,words,units,root,read,sha,Path
from round2 import typed
from extract import regex

def inputs(public):
    for u in read(public)["units"]:
        data=Path(u["source"]).read_bytes()
        assert sha(data)==u["source_sha256"]
        first,last=u["lines"]
        body=" ".join(x for x in data.decode().splitlines()[first:last] if x and not x.startswith((">","#")))
        yield u["id"],body

def recover(body,unit,method):
    if method in ("integer","typed"):
        key={"percent_points":"porcentajes","EUR":"euros","years":"años"}.get(unit)
        values=(regex if method=="integer" else typed)(body).get(key,[])
        return next(iter(values)) if len(set(values))==1 else None
    pattern=r"(?<![\w.,])(\d+(?:\.\d{3})*(?:,\d+)?|"+'|'.join(words)+r")\s*"+units[unit]+r"(?!\w)"
    hit=re.search(pattern,body.lower())
    if not hit:return None
    s=hit[1]
    return D(words[s]) if s in words else D(s.replace(".","").replace(",","."))

def score(items):
    result={}
    for method in ["integer","typed","first","anchor"]:
        if method=="anchor" and not items[0][2]:continue
        start=time.perf_counter()
        predictions=[recover(q if method=="anchor" else body,unit,method) for unit,body,q,_ in items]
        elapsed=time.perf_counter()-start
        counts=Counter("miss" if x is None else "correct" if x==v else "wrong"
                       for x,(*_,v) in zip(predictions,items,strict=True))
        result[method]=dict(counts,seconds=round(elapsed,6))
    return result

prior=Path(sys.argv[1])
old=dict(inputs(prior/"public.json"))
items=[("percent_points",old[p["id"]],None,D(p["rate_percent"])) for p in read(prior/"plan.json") if p["id"] not in {"F50-30","F50-33","F50-34","F50-38","F50-39"}]
assert len(items)==45
output={"historical45":score(items)}
all_items=[]
old_units={u["unit"] for u in read(prior/"public.json")["units"]}
seen=set()
for l in "abcdef":
    public=root/f"public_{l}.json"
    items=[]
    for u,(_,body),p in zip(read(public)["units"],inputs(public),read(root/f"{l}.json"),strict=True):
        assert u["unit"] not in old_units|seen
        seen.add(u["unit"])
        unit="percent_points" if p["kind"]=="percent" else p["unit"]
        assert body.count(p["quote"])==1
        items.append((unit,body,p["quote"],D(p["value"])))
    output[l]=score(items)
    all_items.extend(items)
output["new300"]=score(all_items)
print(json.dumps(output,indent=2))
