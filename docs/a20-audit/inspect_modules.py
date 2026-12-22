"""Read-only static review. Only public sources, contracts and candidate modules."""
from pathlib import Path
import json,re,hashlib,sys
from decimal import Decimal as D, ROUND_HALF_UP
folder=Path(__file__).parent
rows=json.loads((folder/"public.json").read_text())["units"]
def parse(s):
    return D(s.strip().replace(".","").replace(",",".").replace("-","0") or "0")
def scale(article,code):
    rows=[]
    for line in article.splitlines():
        if line.startswith("|") and re.search(r"[0-9]",line):
            try:
                base,quota,_,rate=line.strip("|").split("|")
                rows.append((parse(base),parse(quota),parse(rate)/100))
            except ArithmeticError:pass
    if not rows or rows[0][0]!=0:raise ValueError("table")
    cuts=re.findall(r"taxable_base\s*(<=|<)\s*\$([0-9.,]+)",code)
    rates=[D(v) for v in re.findall(r"\*\s*(0\.\d+)",code)]
    offsets=[(D(x.replace(",","")),D(y.replace(",",""))) for y,x in re.findall(
        r"\$([0-9.,]+)\s*\+\s*\(taxable_base\s*-\s*\$([0-9.,]+)\)",code)]
    edges=[]
    for (x,y,r),(xx,yy,_) in zip(rows,rows[1:]):
        prior=(y+(xx-x)*r).quantize(D("0.01"),rounding=ROUND_HALF_UP)
        if prior!=yy:edges.append(dict(cut=str(xx),difference=str(prior-yy)))
    return dict(rows=len(rows),rates_match=rates==[r[2] for r in rows],offsets_match=offsets==[r[:2] for r in rows[1:]],cuts_match=[D(v.replace(",","")) for _,v in cuts]==[r[0] for r in rows[1:]],
                previous_row_inclusive=sum(op=="<=" for op,_ in cuts),sensitive=edges)
def review(path):
    for u in rows:
        p=path/(u["module"].lower()+".catala_en.md")
        r=dict(id=u["id"],module=u["module"])
        if not p.is_file():
            yield dict(r,status="missing")
            continue
        data=p.read_bytes()
        s=data.decode()
        intro=s.split("```catala")[0]
        meta=s.partition("```catala-metadata")[2].partition("```")[0]
        code="\n".join(re.findall(r"```catala\n(.*?)```",s,re.S))
        source=u["text"].strip()
        fields=[f"{k} {v['name']} content {v['type']}" for k in ("input","output") for v in u[k+"s"]]
        r.update(sha256=hashlib.sha256(data).hexdigest(),literal=source in intro,notes_indent=source in intro.replace("\n    > ","\n> "),
                 interface=all(f in meta for f in fields) and "scope "+u["scope"]+":" in meta and "> Module "+u["module"] in intro,
                 labels=code.count("label "),exceptions=code.count("exception "),negative_guards=len(re.findall(r"\bnot\b",code)),
                 external_modules=re.findall(r"^> Using (\w+)",s,re.M))
        if u["id"][-2:] in ("01","02","03","04","06","07","08"):
            r["scale"]=scale(source,code)
        yield r
if __name__=="__main__":
    print(json.dumps(list(review(Path(sys.argv[1]))),ensure_ascii=False,indent=2))
