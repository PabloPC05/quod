"""Generate eligible public corpus manifest before draw. No candidate or panel access."""
import json,re,sys,subprocess
from pathlib import Path
from engine import save,digest
HERE=Path(__file__).parent.resolve()
def read(path):
    return json.loads(path.read_text())
def inventory():
    root=Path.home()/"quod-loop/tmp/A20-20261222-01"
    base=root/"base"
    sys.path.insert(0,str(base/"scripts"))
    from normative_impact import extract_source
    available=set(read(root/"available.json"))
    old=set(read(root/"old.json"))|{u["unit"] for u in read(root/"public.json")["units"]}
    old.update(read(Path.home()/"q20-handoff/docs/a20/excluded.json")["units"])
    links=read(base/"docs/NORMATIVE_COVERAGE.json")["inverse_index"]
    old.update(n["norm_id"]+":2026:"+k for n in links.values() for k in n["precepts"])
    previous={"MADRID":"1","ANDALUCIA":"23","GALICIA":"4 13","CATALUNA":"611-1",
              "MURCIA":"2","CANTABRIA":"1","ARAGON":"110-1","LA_RIOJA":"31",
              "ILLES_BALEARS":"1","ASTURIAS":"2","CANARIAS":"18-bis","CASTILLA_LA_MANCHA":"13-bis",
              "NAVARRA":"62 64","BIZKAIA":"77 78 93 93-bis 93-ter","COMUNITAT_VALENCIANA":"4"}
    old.update(f"CCAA_{r}:2026:art-{a}" for r,arts in previous.items() for a in arts.split())
    eligible=[]
    seen=set()
    for norm in read(base/"sources/MANIFEST.json")["norms"]:
        if not norm["id"].startswith("CCAA_") or norm["tax_year"]!=2026 or norm.get("snapshot_of") or norm.get("historical_of"):
            continue
        path=base/norm["local_path"]
        data=path.read_bytes()
        assert digest(data)==norm["sha256"]
        lines=data.decode().splitlines(True)
        for art in extract_source(path).precepts:
            key=norm["id"]+":2026:"+art["key"]
            if key not in available-old or art["derogated"]:
                continue
            start=art["line"]-1
            stop=next((i for i in range(start+1,len(lines)) if re.match("^#{1,6} ",lines[i])),len(lines))
            body="".join(lines[start:stop])
            plain="".join(s for s in lines[start+1:stop] if not s.lstrip().startswith(">"))
            if len(body)>6000 or not re.search(r"\d\s*(?:%|por ciento|por 100)",plain,re.I):
                continue
            group=next((i for i,t in enumerate(("deducci","bonificaci","reducci")) if t in lines[start].lower()),None)
            if group is None:
                continue
            semantic=re.sub("[^a-záéíóúñ]","",plain.lower())
            title=(norm["id"],lines[start].strip().lower())
            if key in seen or semantic in seen or title in seen:
                continue
            seen.update((key,semantic,title))
            eligible.append(dict(unit=key,group=group,source=norm["local_path"],source_sha256=norm["sha256"],
                                 start=start+1,end=stop,article_sha256=digest(body.encode())))
    save(HERE/"eligible.json",eligible)
    save(HERE/"excluded.json",sorted(old))
def draw(seed):
    rows=read(HERE/"eligible.json")
    rows.sort(key=lambda r:(r["group"],digest((seed+"|"+r["unit"]).encode())))
    selected=rows[:20]
    assert len(selected)==20
    for i,r in enumerate(selected,1):
        r["id"]=f"D{i:02}"
        print(r["id"],r["unit"])
    save(HERE/"draw.json",dict(seed=seed,units=selected))
if __name__=="__main__":
    if len(sys.argv)==1:inventory()
    else:draw(sys.argv[1])
