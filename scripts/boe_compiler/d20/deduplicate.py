"""Preserve original draw. Canonicalize equivalent percentage spellings before turns."""
from engine import *
pool=json.loads((HERE/"eligible.json").read_text())
draw=json.loads((HERE/"draw.json").read_text())
seed=draw["seed"]
pool.sort(key=lambda r:(r["group"],digest((seed+"|"+r["unit"]).encode())))
unique={}
skipped=[]
kept=[]
for row in pool:
    p=Path.home()/"quod-loop/tmp/A20-20261222-01/base"/row["source"]
    body="".join(p.read_text().splitlines(True)[row['start']-1:row['end']])
    assert digest(body.encode())==row["article_sha256"]
    plain=" ".join(l for l in body.splitlines()[1:] if not l.startswith(">")).lower()
    key=re.sub(r"\W","",re.sub(r"por\s+(?:ciento|100)","%",plain))
    if key in unique:
        skipped.append(dict(unit=row["unit"],same_as=unique[key]))
        continue
    unique[key]=row["unit"]
    kept.append(row)
    if len(kept)==20:break
original={r["unit"]:r["id"] for r in draw["units"]}
available=iter(sorted({f"D{i:02}" for i in range(1,21)}-{original[r["unit"]] for r in kept if r["unit"] in original}))
for row in kept:
    row["id"]=original[row["unit"]] if row["unit"] in original else next(available)
    path=Path.home()/"quod-loop/tmp/A20-20261222-01/base"/row["source"]
    body="".join(path.read_text().splitlines(True)[row["start"]-1:row["end"]])
    (HERE/"articles"/(row["id"]+".md")).write_text(body)
save(HERE/"cohort.json",dict(seed=seed,skipped=skipped,units=sorted(kept,key=lambda x:x["id"])))
print(skipped,kept[-1])
