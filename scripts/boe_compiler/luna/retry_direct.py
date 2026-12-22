"""One counterfactual repair per saved first draft. No second-turn output in prompts."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import sys
import time
from experiment import generate, save
from check import check

EVIDENCE=Path(__file__).parent/"evidence"

def repair(article):
    folder=out/article.name
    body=(article/"article.md").read_text()
    first=json.loads((article/"direct-1/turn.json").read_text())
    log=(EVIDENCE/"control"/(article.name+"-direct-1")/"ocaml.excerpt.txt").read_text()
    diagnostic=log.partition("ERROR")[2][:480].split("➤")[0]
    assert "Syntax error" in diagnostic
    feedback="Repara la respuesta anterior sin modificar el contrato.\n"+first["answer"]+"\nDiagnóstico: "+diagnostic
    try:
        generate(folder,"direct",body,feedback)
    except ValueError as exc:
        save(folder/"rejected.json",{"reason":str(exc)})
        return
    path=folder/"candidate.catala_en.md"
    original=path.read_text()
    assert original.startswith(body)
    text="".join(line for line in body.splitlines(True)
                 if not re.fullmatch(r"> <small>.*</small>",line.rstrip()))
    path.write_text(text+original[len(body):])
    return folder,json.loads((article/"oracle.json").read_text())

if __name__=="__main__":
    start=time.monotonic()
    out=Path(sys.argv[1]).resolve()
    out.mkdir()
    with ThreadPoolExecutor(2) as pool:
        for item in pool.map(repair,sorted((EVIDENCE/"evaluation").glob("*/"))):
            if item:
                folder,cases=item
                reports=check(folder,cases,out/"build")
                print(folder.name,{k:v["exit"] for k,v in reports.items()},flush=True)
    save(out/"elapsed.json",{"total":time.monotonic()-start})
