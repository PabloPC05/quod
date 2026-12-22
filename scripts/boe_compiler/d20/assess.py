"""Serialized checks, concurrent isolated repairs. Never put case inputs or answers in feedback."""
import concurrent.futures
import fcntl
import tempfile
from turns import *

def read(path):
    return json.loads(path.read_text())
def money(cents):
    return f"${cents//100}.{cents%100:02d}"
def tests(cases):
    code=["```catala"]
    for i,(base,age,wealth,value) in enumerate(cases or [(0,0,0,None)]):
        code.extend(["#[test]",f"declaration scope Test_{i}:","  output trial scope Benefit",
                     f"scope Test_{i}:",f"  definition trial.base_amount equals {money(base)}",
                     f"  definition trial.completed_age equals {age}",
                     f"  definition trial.net_wealth equals {money(wealth)}"])
        if value is not None:
            code.append(f"  assertion trial.benefit_amount = {money(value)}")
    return "\n".join(code+["```",""])

def check(folder,build,cases):
    program=(folder/"candidate.catala_en.md").read_text()
    (build/"trial.catala_en.md").write_text(program+"\n"+tests(cases))
    engines={}
    for backend in ("ocaml","python","c"):
        start=time.monotonic()
        try:
            proc=subprocess.run(["clerk","test","--backend",backend,"trial.catala_en.md"],
                    cwd=build,capture_output=True,text=True,timeout=100)
            log=re.sub(r"\x1b\[[0-9;]*m","",proc.stdout+proc.stderr)
            rc=proc.returncode
        except subprocess.TimeoutExpired:
            log,rc="timeout",124
        (folder/f"{backend}.log").write_text(log)
        passed=rc==0 and bool(re.search(rf"\b0\s+{len(cases) or 1}\s+{len(cases) or 1}\s+100 %",log))
        excerpt=log.partition("[ERROR]")[2].split("➤")[0][:430].strip()
        engines[backend]=dict(exit=rc,verified=passed,seconds=time.monotonic()-start,
                              detail=log[-330:] if passed else excerpt or "see log")
    return engines

def evaluate(root,item,attempt,build):
    key,method,_=item
    folder=root/key/f"{method}-{attempt}"
    gen=read(folder/"generation.json")
    cases=read(HERE/"oracle.json")[key]["cases"]
    status=gen["status"]
    engines={}
    feedback=""
    if status in ("complete","partial"):
        engines=check(folder,build,cases)
        if all(x["verified"] for x in engines.values()):
            status="pass" if cases else "unscored"
        else:
            status="failed"
            detail=next(v["detail"] for v in engines.values() if not v["verified"])
            feedback=("Fallo de prueba, comprueba los requisitos y el cálculo." if
                      any(s in detail.lower() for s in ("assert","test","trial","see log","$"))
                      else detail[:260])
    elif status=="rejected":
        feedback=gen["error"][:220]
    report=dict(outcome=status,cases=len(cases),engines=engines,feedback=feedback)
    save(folder/"evaluation.json",report)
    print(key,method,attempt,status,flush=True)
    return report

def make_feedback(folder):
    prev=read(folder/"turn.json")["answer"]
    diagnostic=read(folder/"evaluation.json")["feedback"]
    return "Repara el borrador anterior. Mantén el contrato.\n"+prev+"\nDiagnóstico: "+diagnostic

def run(root,build):
    start=time.time()
    (build/"clerk.toml").write_text('[project]\nname = "d20"\n')
    waiting=list(items())
    repairs={}
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        while waiting:
            for item in waiting.copy():
                key,method,_=item
                folder=root/key/(method+"-1")
                if not (folder/"generation.json").is_file():continue
                waiting.remove(item)
                report=evaluate(root,item,1,build)
                if report["feedback"]:
                    repairs[pool.submit(turn,root,item,2,make_feedback(folder))]=item
            if waiting:time.sleep(1)
        for future in concurrent.futures.as_completed(repairs):
            future.result()
            evaluate(root,repairs[future],2,build)
    save(root/"elapsed.json",dict(total=time.time()-read(root/"start.json")["start"],
                                  evaluator=time.time()-start))
if __name__=="__main__":
    root=Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory() as tmp,(root/"lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        run(root,Path(tmp))
