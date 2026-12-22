"""Measure transcription independently of line anchors. Never rewrites candidates."""
from decimal import Decimal
import json
from pathlib import Path
import re
from experiment import save

def numeric(value):
    return Decimal(value.replace(" ","").replace(".","").replace(",",".").replace("–","0"))

def inspect(path):
    body=(path.parent.parent/"article.md").read_text()
    expected=[]
    for n,line in enumerate(body.splitlines(),1):
        if not re.match(r"^\| (?:\d|–)",line):
            continue
        low,fixed,_,rate=line.strip("|").split("|")[-4:]
        expected.append((n,tuple(map(numeric,(low,fixed,rate)))))
    ir=json.loads(json.loads(path.read_text())["answer"])
    actual=[(r["line"],tuple(numeric(r[k]) for k in ("lower","fixed","rate_percent"))) for r in ir["rows"]]
    return dict(article=path.parent.parent.name,attempt=path.parent.name,expected=len(expected),
                emitted=len(actual),correct_values=sum(a==b for (_,a),(_,b) in zip(actual,expected)),
                correct_with_line=sum(a==b for a,b in zip(actual,expected)),
                offsets=[a[0]-b[0] for a,b in zip(actual,expected)])

if __name__=="__main__":
    root=Path(__file__).parent/"evidence"
    rows=[inspect(p) for p in sorted((root/"evaluation").glob("*/ir-*/turn.json"))]
    save(root/"transcription.json",rows)
    for r in rows:
        print(r)
