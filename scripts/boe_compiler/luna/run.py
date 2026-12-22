"""Run from worktree root. No benchmark inputs are read."""
import concurrent.futures
import fcntl
import json
import re
import sys
import time
from pathlib import Path
from check import check, oracle
from experiment import digest, generate, save

def prepare(region,root):
    norm, = [n for n in json.loads(Path("sources/MANIFEST.json").read_text())["norms"]
             if f"/ccaa/2026/{region}/" in n["local_path"]]
    data=Path(norm["local_path"]).read_bytes()
    assert digest(data)==norm["sha256"]
    source=data.decode()
    start=re.search(r"^###### Artículo .*escala",source,re.I|re.M).start()
    body=re.split(r"\n(?=#{1,6} )",source[start:],maxsplit=1)[0]+"\n"
    dest=root/region
    dest.mkdir()
    (dest/"article.md").write_text(body)
    save(dest/"source.json",dict(norm,article_sha256=digest(body.encode()),start=source[:start].count("\n")+1))
    # Adapt ONLY the oracle reader to printed column numbering, blank zero and grouped spaces.
    table=[]
    for line in body.splitlines():
        if re.match(r"^\| (?:\d|–)",line):
            cols=line.strip("|").split("|")[-4:]
            cols[0]=cols[0].replace("–","0")
            table.append("|"+"|".join(cols).replace(" ","")+"|")
    cases=oracle("\n".join(table))
    save(dest/"oracle.json",cases)
    return dest,body,cases

def run(item,method):
    dest,body,cases=item
    feedback=""
    for attempt in (1,2):
        folder=dest/f"{method}-{attempt}"
        start=time.monotonic()
        try:
            generate(folder,method,body,feedback)
            with (dest.parent/"lock").open("a") as lock:
                fcntl.flock(lock,fcntl.LOCK_EX)
                checks=check(folder,cases,dest.parent/"build")
            if all(x["exit"]==0 and "100 %" in x["tail"] for x in checks.values()):
                result="passed"
            else:
                log=(folder/"ocaml.log").read_text()
                result="failed"
                diagnostic=log.partition("ERROR")[2][:480].split("➤")[0] if "ERROR" in log else "Fallo de pruebas."
        except ValueError as exc:
            result="rejected"
            diagnostic=str(exc)[:360]
        save(folder/"result.json",dict(result=result,seconds=time.monotonic()-start))
        print(dest.name,method,attempt,result,flush=True)
        if result=="passed" or attempt==2:
            break
        previous=json.loads((folder/"turn.json").read_text())
        if "failure" in previous:
            break
        feedback="Repara la respuesta anterior sin modificar el contrato.\n"+previous["answer"]+"\nDiagnóstico: "+diagnostic

if __name__=="__main__":
    start=time.monotonic()
    root=Path(sys.argv[1]).resolve()
    root.mkdir()
    items=[prepare(region,root) for region in ("asturias","canarias","castilla_la_mancha")]
    prepared=time.monotonic()
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        futures=[pool.submit(run,item,method) for item in items for method in ("ir","direct")]
        for f in futures:
            f.result()
    save(root/"elapsed.json",dict(preparation=prepared-start,total=time.monotonic()-start))
