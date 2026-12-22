"""Retain public responses, reconstruct prompts and repeat backend checks without Luna."""
from collections import Counter
import argparse
from assess import *
from oracle import build as reference

def audit(root,repeat):
    assert read(HERE/"oracle.json")==reference()
    selected=read(HERE/"cohort.json")["units"]
    assert len({r["unit"] for r in selected})==20
    assert not {r["unit"] for r in selected}.intersection(read(HERE/"excluded.json"))
    result=[]
    with tempfile.TemporaryDirectory() as work:
        build=Path(work)
        (build/"clerk.toml").write_text('[project]\nname = "d20"\n')
        for item in items():
            key,method,body=item
            feedback=""
            for attempt in (1,2):
                directory=root/key/f"{method}-{attempt}"
                trial=build/"temp"/key/directory.name
                trial.mkdir(parents=True)
                gen=read(directory/"generation.json")
                raw=read(directory/"turn.json")
                report=read(directory/"evaluation.json")
                prompt="\n".join([COMMON,INSTRUCTIONS[method],feedback,"Artículo:",body])
                assert digest(prompt.encode())==raw["prompt_sha256"]
                assert report["cases"]==len(reference()[key]["cases"])
                answer=raw.get("answer","")
                typed=False
                if answer:
                    if method=="ir":
                        try:
                            validate(json.loads(answer),schema)
                            typed=True
                        except ValueError:pass
                    try:
                        status=render(body,method,answer,trial)
                    except ValueError as exc:
                        assert str(exc)[:500]==gen["error"]
                        status="rejected"
                    assert status==gen["status"],(key,method,status)
                else:
                    assert gen["status"]=="transport"
                compiled=False
                if report["engines"]:
                    assert set(report["engines"])=={"ocaml","python","c"}
                    for filename in ["candidate.catala_en.md"]+(["anchors.json"] if method=="ir" else []):
                        assert (trial/filename).read_bytes()==(directory/filename).read_bytes()
                    compiled=all(x["verified"] or "assertion" in x.get("detail","").lower()
                                 for x in report["engines"].values())
                    if repeat:
                        retest=check(trial,build,reference()[key]["cases"])
                        for k in retest:
                            for field in ("exit","verified"):
                                assert retest[k][field]==report["engines"][k][field],(key,method,k,field)
                result.append(dict(id=key,method=method,attempt=attempt,
                    family="deduction" if int(key[1:])<=10 else "bonus",
                    status=gen["status"],outcome=report["outcome"],cases=report["cases"],
                    typed=typed,compiled=compiled,model_s=raw["seconds"],
                    check_s=sum(x["seconds"] for x in report["engines"].values()),
                    **raw.get("usage",{})))
                if not report["feedback"] or attempt==2:
                    break
                feedback=make_feedback(directory)
    return result

def summarize(rows):
    for method in ["ir","direct"]:
        group=[r for r in rows if r["method"]==method]
        for n in (1,2):
            used=[r for r in group if r["attempt"]<=n]
            latest=list({r["id"]:r for r in used}.values())
            assert len(latest)==20
            print(method,n,dict(Counter(r["outcome"] for r in latest)),
                  "passed by stratum",dict(Counter(r["family"] for r in latest if r["outcome"]=="pass")),
                  "fully passed cases",sum(r["cases"] for r in latest if r["outcome"]=="pass"),
                  "compiled",sum(r["compiled"] for r in latest),
                  "cumulative totals",{k:round(sum(r.get(k,0) for r in used),2)
                     for k in ("model_s","check_s","tokens_in","tokens_out")})

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=HERE/"evidence")
    p.add_argument("--repeat",action="store_true")
    p.add_argument("--record",action="store_true")
    a=p.parse_args()
    rows=audit(a.root,a.repeat)
    summarize(rows)
    if a.record:save(a.root/"results.json",rows)
    else:assert rows==read(a.root/"results.json")
