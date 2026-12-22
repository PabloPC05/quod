"""Post-measurement packaging control. Never rewrites an original turn."""
import json
import re
import sys
import time
from pathlib import Path
from check import check
from experiment import save, transpile, validate, schema

root=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve()
out.mkdir()
rows=[]
start=time.monotonic()
for path in sorted(root.glob("*/*/turn.json")):
    folder=path.parent
    region=folder.parent
    method,n=folder.name.split("-")
    data=json.loads(path.read_text())
    body=(region/"article.md").read_text()
    row=dict(region=region.name,method=method,attempt=int(n),**data["usage"],
             **json.loads((folder/"result.json").read_text()),luna_s=data["seconds"])
    cases=json.loads((region/"oracle.json").read_text())
    row["cases"]=len(cases)
    if method=="ir":
        ir=json.loads(data["answer"])
        validate(ir,schema)
        row["typed"]=True
        try:
            model,code=transpile(body,ir)
            row["omitted"]=model["omitted"]
        except ValueError as exc:
            row["rejection"]=str(exc)
    if (folder/"candidate.catala_en.md").exists():
        target=out/(region.name+"-"+folder.name)
        target.mkdir()
        original=(folder/"candidate.catala_en.md").read_text()
        assert original.startswith(body)
        literal="".join(line for line in body.splitlines(True)
                        if not re.fullmatch(r"> <small>.*</small>",line.rstrip()))
        (target/"candidate.catala_en.md").write_text(literal+original[len(body):])
        checks=check(target,cases,out/"build")
        row["replay"]={k:v["exit"] for k,v in checks.items()}
    rows.append(row)
    save(out/"summary.json",dict(seconds=time.monotonic()-start,rows=rows))
