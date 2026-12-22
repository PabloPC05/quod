"""Read-only validation of a public cohort already selected by Quod Loop."""
import argparse
import hashlib
import json
from pathlib import Path
from normative_impact import extract_source

BASE=Path(__file__).resolve().parents[1]
EXCLUDED="45bbd188c556359457bad2e3b94758e267909d9e4312d13ba79a2b499a9e141f"

def check(cohort,root=BASE):
    data=(BASE/"docs/a20/excluded.json").read_bytes()
    if hashlib.sha256(data).hexdigest()!=EXCLUDED:
        raise ValueError("excluded.json changed")
    old=set(json.loads(data)["units"])
    links=json.loads((BASE/"docs/NORMATIVE_COVERAGE.json").read_text())["inverse_index"]
    linked={(n["norm_id"],k) for n in links.values() for k in n["precepts"]}
    norms={n["id"]:n for n in json.loads((root/"sources/MANIFEST.json").read_text())["norms"] if n["tax_year"]==2026}
    rows=cohort if isinstance(cohort,list) else cohort["units"]
    if isinstance(rows,dict):
        rows=[dict(v,unit=k) for k,v in rows.items()]
    if len(rows)!=20:raise ValueError("expected 20")
    errors=[]
    seen=set()
    cache={}
    checks=[]
    for row in rows:
        u={"unit":row} if isinstance(row,str) else row
        key=u["unit"]
        try:
            norm,year,art=key.split(":")
            if year!="2026" or not art.startswith("art-"):raise ValueError("not a 2026 article")
            n=norms[norm]
            canonical=n.get("snapshot_of") or n.get("historical_of") or norm
            ident=f"{canonical}:2026:{art}"
            issues=[]
            if ident in seen:issues.append("duplicate")
            seen.add(ident)
            if ident in old or key in old:issues.append("prior cohort")
            if (canonical,art) in linked or (norm,art) in linked:issues.append("linked on base")
            path=root/n["local_path"]
            if path not in cache:
                x=extract_source(path)
                cache[path]=(x.sha256,{p["key"]:p for p in x.precepts})
            sha,index=cache[path]
            src=index[art]
            if src["derogated"]:issues.append("derogated")
            if sha!=n["sha256"]:issues.append("source digest")
            meta=dict(source=n["local_path"],source_sha256=sha,version=n["commit"],lines=[src["line"],src["end_line"]])
            for k,v in dict(meta,norm=norm,article=art,tax_year=2026,line=src["line"],source_path=n["local_path"]).items():
                if k in u and u[k]!=v:issues.append(k)
            if issues:errors.append(dict(unit=key,errors=issues))
            checks.append(dict(unit=key,**meta))
        except (KeyError,ValueError,OSError) as exc:
            errors.append(dict(unit=key,errors=[str(exc)]))
    return dict(ok=not errors,checks=checks,errors=errors)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cohort",type=Path)
    parser.add_argument("--root",type=Path,default=BASE)
    args=parser.parse_args()
    try:
        result=check(json.loads(args.cohort.read_text()),args.root)
    except (ValueError,TypeError,KeyError,OSError) as exc:
        result=dict(ok=False,errors=[str(exc)])
    print(json.dumps(result,ensure_ascii=False))
    raise SystemExit(0 if result["ok"] else 1)
