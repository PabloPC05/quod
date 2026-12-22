"""Post-hoc intervention using only first-turn numeric tuples. No legal credit."""
from pathlib import Path
import json
import re
import sys
import time
from check import check
from compare_rows import numeric
from experiment import save, transpile, schema, validate

def anchor(body,ir):
    validate(ir,schema)
    lines=body.splitlines()
    index={}
    for n,line in enumerate(lines,1):
        if not re.match(r"^\| (?:\d|–)",line):
            continue
        low,fixed,width,rate=line.strip("|").split("|")[-4:]
        key=tuple(map(numeric,(low,fixed,rate)))
        if key in index:
            raise ValueError("ambiguous")
        index[key]=n
        lines[n-1]="| "+" | ".join([format(value,"f").replace(".",",") for value in key[:2]]
                                    +[width.strip(),format(key[2],"f").replace(".",",")])+" |"
    rows=[]
    for r in ir["rows"]:
        key=tuple(numeric(r[k]) for k in ("lower","fixed","rate_percent"))
        if key not in index:
            raise ValueError("not found")
        rows.append(dict(line=index.pop(key),**dict(zip(("lower","fixed","rate_percent"),
                          [format(x,"f").replace(".",",") for x in key]))))
    if index:
        raise ValueError("missing")
    # Prose is kept in the source and raw response. Do not repair or evaluate its tags.
    return transpile("\n".join(lines),dict(ir,rows=rows,passages=[]))

if __name__=="__main__":
    start=time.monotonic()
    out=Path(sys.argv[1]).resolve()
    out.mkdir()
    for path in sorted((Path(__file__).parent/"evidence/evaluation").glob("*/ir-1/turn.json")):
        region=path.parent.parent
        folder=out/region.name
        folder.mkdir()
        body=(region/"article.md").read_text()
        ir=json.loads(json.loads(path.read_text())["answer"])
        model,code=anchor(body,ir)
        save(folder/"partial.json",model)
        literal="".join(line for line in body.splitlines(True)
                        if not re.fullmatch(r"> <small>.*</small>",line.rstrip()))
        (folder/"candidate.catala_en.md").write_text(literal+"\n\n"+code+"\n")
        checks=check(folder,json.loads((region/"oracle.json").read_text()),out/"build")
        print(region.name,{k:v["exit"] for k,v in checks.items()},flush=True)
    save(out/"elapsed.json",{"total":time.monotonic()-start})
