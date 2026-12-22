"""Reconstruct the draw entirely from the GitHub branch without the pilot directories."""
import json,re
from engine import HERE,digest
def read(name):return json.loads((HERE/name).read_text())
draw=read("draw.json")
cohort=read("cohort.json")
pool=read("eligible.json")
excluded=set(read("excluded.json"))
seed=draw["seed"]
assert seed==cohort["seed"] and seed.startswith("a1da3adf")
assert not excluded.intersection(r["unit"] for r in pool)
assert len({r["unit"] for r in pool})==len(pool)
pool.sort(key=lambda r:(r["group"],digest((seed+"|"+r["unit"]).encode())))
assert pool[:20]==[{k:v for k,v in x.items() if k!="id"} for x in draw["units"]]
kept={}
skipped=[]
for row in pool:
    path=HERE.parents[2]/row["source"]
    raw=path.read_bytes()
    assert digest(raw)==row["source_sha256"]
    body="".join(raw.decode().splitlines(True)[row["start"]-1:row["end"]])
    assert digest(body.encode())==row["article_sha256"]
    text=" ".join(l for l in body.splitlines()[1:] if not l.startswith(">")).lower()
    key=re.sub(r"\W","",re.sub(r"por\s+(?:ciento|100)","%",text))
    if key in kept:
        skipped.append(dict(unit=row["unit"],same_as=kept[key]))
        continue
    kept[key]=row["unit"]
    chosen,=[x for x in cohort["units"] if x["unit"]==row["unit"]]
    assert row=={k:v for k,v in chosen.items() if k!="id"}
    assert (HERE/"articles"/(chosen["id"]+".md")).read_bytes()==body.encode()
    if len(kept)==20:break
assert len(kept)==20 and skipped==cohort["skipped"]
print("20 unique articles verified against full sources and frozen pool")
