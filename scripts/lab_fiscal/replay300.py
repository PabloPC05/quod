"""Recreate only developer files in a disposable directory and compare bytes."""
import subprocess,sys,shutil,tempfile
from pathlib import Path
base=Path.cwd()
with tempfile.TemporaryDirectory() as temp:
    tmp=Path(temp)
    (tmp/"sources").symlink_to(base/"sources")
    shutil.copytree("docs/f300",tmp/"docs/f300")
    for step in ("plan300","build300"):
        subprocess.run([sys.executable,str(base/f"scripts/lab_fiscal/{step}.py"),*"abcdef"],cwd=tmp,check=True)
    matches=0
    for p in tmp.rglob("*"):
        if not p.is_file():continue
        rel=p.relative_to(tmp)
        if p.read_bytes()!=(base/rel).read_bytes():raise ValueError(rel)
        matches+=rel.parts[0]=="src"
    if matches!=600:raise ValueError(matches)
    print("Matched",matches)
