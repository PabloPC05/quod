"""Cronometra el tipado y la ejecución selectiva sin volcar casos al informe."""
import json
import sys
import time
import subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cross_check_wave2 import backend_result

out = Path(sys.argv[1])
out.mkdir(exist_ok=False)
files = sorted(Path("src/full20/tests").glob("*.catala_en.md"))
assert len(files) in (20,40,41) and 20==len(list(Path("src/full20/2026").glob("*.catala_en.md")))
count = sum(f.read_text().count("#[test]") for f in files)
ok = True
for stage in ("typecheck","ocaml","python","c"):
    cmd = ["clerk","typecheck"] if stage=="typecheck" else ["clerk","test","--backend",stage,"--color=never",*files]
    start = time.perf_counter()
    res = subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    (out/stage).write_text(res.stdout)
    row = dict(stage=stage,seconds=round(time.perf_counter()-start,3),code=res.returncode)
    if stage!="typecheck":
        result = backend_result(res.stdout,stage)
        row.update(passed=result["passed"],total=result["total"],expected=count)
        ok &= result["passed"] == result["total"] == count and count>0
    print(json.dumps(row),flush=True)
    ok &= res.returncode==0
    if stage=="typecheck" and not ok:
        break
sys.exit(not ok)
