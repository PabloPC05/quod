"""Write role reports after checking the relevant evidence for each role."""
import sys,json
from plan300 import root,save,read,sha,Path
role=sys.argv[1]
if role not in ("planner","coder"):raise ValueError(role)
if role=="coder":
    stages=[json.loads(line) for line in Path(sys.argv[2]).read_text().splitlines()]
    if [r["stage"] for r in stages]!=["typecheck","ocaml","python","c"] or any(
        r["code"] or (r["stage"]!="typecheck" and not r["passed"]==r["total"]==r["expected"]==3268) for r in stages):
        raise ValueError("Incomplete cross-check")
for l in "abcdef":
    public=root/f"public_{l}.json"
    plan=root/f"{l}.json"
    freeze=read(root/f"freeze_{l}.json")
    if sha(public.read_bytes())!=freeze["public_sha256"] or sha(plan.read_bytes())!=freeze["planner_sha256"]:raise ValueError(l)
    for u,p,f in zip(read(public)["units"],read(plan),freeze["tickets"],strict=True):
        if sha(Path(u["source"]).read_bytes())!=u["source_sha256"] or p["doubt"] or f["id"]!=u["id"]:raise ValueError(u["id"])
        note=u["scope_es"]
        cmd="python3 scripts/lab_fiscal/plan300.py "+l
        if role=="coder":
            cmd="nix develop --command scripts/clerk_slot.sh python3 scripts/lab_fiscal/run300.py /tmp/q300/cross1"
            note="Comprobación de la cláusula aislada en OCaml, Python y C. Aplicabilidad externa mediante conditions_met."
        unit="%" if p["kind"]=="percent" else p["unit"]
        save(Path("docs/ticket_reports")/(u["id"]+"__"+role+".json"),
             dict(ticket_id=u["id"],module=u["module"],role=role,thresholds_verified=[p["value"]+" "+unit],
                  edge_classes_verified=[],decisions=[dict(article=u["article"],summary=note,adr=None)],
                  checks_run=[dict(command=cmd,status="ok")],open_doubts=[]))
