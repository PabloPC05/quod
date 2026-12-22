"""Diagnose independent groups without changing, replacing or skipping any test."""
import subprocess,re,json
from pathlib import Path
for f in sorted(Path('src/full20/tests').glob("test_raw_waste_weight*.catala_en.md")):
    scopes=re.findall("declaration scope (\\w+):",f.read_text())
    failed=[]
    for scope in scopes:
        p=subprocess.run(["catala","interpret","-I","src/full20/2026","-s",scope,f],capture_output=True)
        if p.returncode:failed.append(scope)
    print(json.dumps(dict(file=f.name,total=len(scopes),failed=failed)))
