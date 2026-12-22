"""Inventario físico y lógico de los fragmentos. Las familias son pistas de revisión."""
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backlog_fragments import load_fragments
from check_boundaries import module_has_code
from generate import TEMPLATES, digest

FAMILIES = {
    "scale": r"_scale$|tariff",
    "settlement": r"settlement|tax_liability",
    "deduction": r"deduction|credit|minoracion",
    "exemption": r"exempt",
    "valuation": r"valuation|deposits|shares|assets",
    "bases": r"base|integration|reductions",
    "income": r"income|employment|capital_gains|business|estimation",
}


def main():
    root = Path.cwd()
    modules = [p for p in Path("src").rglob("*.catala_en.md") if "tests" not in p.parts]
    code = {str(p): module_has_code(p.read_text()) for p in modules}
    audit = json.loads(subprocess.check_output(
        [sys.executable, "scripts/generate_ccaa_modules.py", "audit", "--json"]))
    original = {t["id"] for t in audit["tickets"] if t["generable"]}
    pending, known, by_wave = [], set(), Counter()
    for path, data in load_fragments(root):
        for t in data["tickets"]:
            key, target = t["id"], t["target_file"]
            if key in known:
                raise ValueError(key)
            known.add(key)
            if code.get(target):
                continue
            family = next((name for name, rx in FAMILIES.items()
                           if re.search(rx, t["module_name"].lower())), "custom")
            frozen = t.get("catala_metadata", "")
            by_wave[path.stem] += 1
            pending.append(dict(ticket=key, target=target, articles=t["articles"], family=family,
                                status="skeleton" if target in code else "missing",
                                metadata_ok=bool(frozen and digest(frozen.encode()) ==
                                                 t.get("catala_metadata_sha256")),
                                template=TEMPLATES.get(key), original=key in original))
    print(json.dumps(dict(files=len(modules), effective=sum(code.values()), tickets=len(known),
                          original_total=audit["total"], original_generable=len(original),
                          generable_pending=sum(t["original"] for t in pending),
                          pending=len(pending), by_fragment=by_wave,
                          by_family=Counter(t["family"] for t in pending),
                          by_status=Counter(t["status"] for t in pending), rows=pending),
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
