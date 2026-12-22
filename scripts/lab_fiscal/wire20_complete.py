"""Registro de un lote ya generado en un worktree experimental."""
import json
import subprocess
from pathlib import Path
root=Path("docs/full20")
read=lambda p: json.loads(p.read_text())

mapping = Path("docs/NORMATIVE_COVERAGE_MAP.json")
data = json.loads(mapping.read_text())
clerk = Path("clerk.toml")
coverage = Path("docs/COVERAGE.md")
heading = "\n## Lote R20 de 2026\n"
rows = [heading, "| Ticket | Módulo | Archivo | Estado |", "| --- | --- | --- | --- |"]
names = []
for u in read(root/"public.json")["units"]:
    path = f"src/full20/2026/{u['module'].lower()}.catala_en.md"
    if not Path(path).exists():
        continue
    names.append(u["module"])
    data["module_mappings"][path] = dict(wave="R20", norms={u["norm"]:[u["article"]]})
    rows.append(f"| {u['id']} | `{u['module']}` | `{path}` | `pendiente` |")
if len(set(names)) != 1:
    raise ValueError(len(names))
mapping.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n")
coverage.write_text(coverage.read_text().split(heading)[0].rstrip()+"\n"+"\n".join(rows)+"\n")
prefix='\n[[target]]\nname = "full20_2026"\n'
clerk.write_text(clerk.read_text().split(prefix)[0].rstrip()+"\n"+prefix+"modules = "+json.dumps(names)+
                 '\ntests = ["src/full20/tests/"]\nbackends = ["ocaml", "python", "c"]\n')
for script in ["generate_symbol_index","build_coverage"]:
    subprocess.run(["python3",f"scripts/{script}.py"],check=True)
