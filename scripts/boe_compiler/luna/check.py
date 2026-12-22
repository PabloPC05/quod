"""Independent executable checks generated from the source, without access to candidates."""
import re
import subprocess
import time
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from experiment import save

def oracle(body):
    rows=[]
    for line in body.splitlines():
        if re.match(r"^\s*\|\s*\d",line):
            cols=line.strip().strip("|").split("|")
            def parse(i):
                return Decimal(cols[i].replace(".","").replace(",",".").replace("%","").strip())
            rows.append((parse(0),parse(1),parse(3)))
    assert rows and rows[0][0]==0
    cases={}
    for floor,_,_ in rows:
        for delta in ("-0.01","0","0.01","0.05","1","100"):
            base=max(Decimal(0),floor+Decimal(delta))
            start,fixed,percent=max(r for r in rows if r[0]<=base)
            tax=(100*fixed+(base-start)*percent).quantize(Decimal(1),ROUND_HALF_UP)/100
            cases[str(base)]=str(tax)
    return cases

def check(folder, cases, root):
    root.mkdir(exist_ok=True)
    (root/"clerk.toml").write_text('[project]\nname = "trial"\n')
    program=(folder/"candidate.catala_en.md").read_text()
    tests=["```catala"]
    for i,(base,tax) in enumerate(cases.items()):
        tests.extend(["#[test]",f"declaration scope Test_{i}:","  output trial scope ProgressiveScale",
                      f"scope Test_{i}:",f"  definition trial.base_amount equals ${base}",
                      f"  assertion trial.scale_gross_tax = ${tax}",""])
    (root/"trial.catala_en.md").write_text(program+"\n"+"\n".join(tests+["```",""]))
    report={}
    for backend in ("ocaml","python","c"):
        start=time.monotonic()
        result=subprocess.run(["clerk","test","--backend",backend,"trial.catala_en.md"],
                              cwd=root,capture_output=True,text=True,timeout=140)
        log=result.stdout+result.stderr
        (folder/(backend+".log")).write_text(log)
        report[backend]=dict(exit=result.returncode,seconds=time.monotonic()-start,
                             cases=len(cases),tail=log[-250:])
        save(folder/"checks.json",report)
    return report
