"""Measure the frozen CLI against whole manifest articles and audit scale boundaries."""
import hashlib
import json
import re
import subprocess
import sys
import time
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

COMPILER = Path(__file__).with_name("compiler.py")
FROZEN = "57223a2b6f32d0951cadbf1c0c8c78f333f7d8542a9065dee2985e1ad49eff89"


def audit_scale(body, path):
    # Independent reading of the printed columns, in cents. Ignore quoted notes.
    rows = []
    for line in body.splitlines():
        if not re.match(r"^\s*\|\s*\d", line):
            continue
        low, fixed, _, percent = line.strip().strip("|").split("|")
        def parse(cell):
            return Decimal(cell.replace(".", "").replace(",", ".").strip(" %\t"))
        rows.append((parse(low), parse(fixed), parse(percent)))
    if not rows:
        raise ValueError("no numeric rows")
    cases = {Decimal(0)}
    for floor, _, _ in rows:
        for delta in ("-0.01", "0", "0.01", "1", "100"):
            cases.add(max(Decimal(0), floor + Decimal(delta)))
    errors = []
    for base in sorted(cases):
        low, fixed, percent = max(row for row in rows if row[0] <= base)
        expected = (fixed * 100 + (base - low) * percent).quantize(Decimal(1), ROUND_HALF_UP)
        result = subprocess.run(["catala", "interpret", "-s", "ProgressiveScale",
                                 "--input", '{"base_amount":' + str(base) + '}', str(path)],
                                capture_output=True, text=True)
        found = re.search(r"scale_gross_tax = \$([\d,.]+)", result.stdout)
        if result.returncode or not found or Decimal(found[1].replace(",", "")) * 100 != expected:
            errors.append([str(base), str(expected), result.stdout, result.stderr])
    return len(cases), errors


def measure(entry, directory, norms):
    start = time.perf_counter()
    norm = norms[entry["path"]]
    data = Path(entry["path"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != norm["sha256"]:
        raise ValueError("manifest mismatch")
    lines = data.decode().splitlines(True)
    matches = [i for i, line in enumerate(lines) if line.rstrip() == entry["heading"].rstrip()]
    first, = matches
    stop = next((i for i in range(first+1, len(lines)) if re.match("^#{1,6} ", lines[i])), len(lines))
    body = "".join(lines[first:stop])
    directory.mkdir()
    article = directory / "input.md"
    article.write_bytes(body.encode())
    out = directory / "out"
    ready = time.perf_counter()
    cmd = [sys.executable, str(COMPILER), str(article), "--source", norm["id"],
           "--year", str(norm["tax_year"]), "--out", str(out)]
    run = subprocess.run(cmd, capture_output=True, text=True)
    end = time.perf_counter()
    if run.returncode not in (0, 2):
        raise RuntimeError(run.stderr)
    model = json.loads((out / "article.json").read_text())
    if "".join(p["text"] for p in model["coverage"]) != body:
        raise ValueError("literal mismatch")
    path = out / "article.catala_en.md"
    errors, count = [], 0
    if path.exists():
        check = subprocess.run(["catala", "typecheck", str(path)], capture_output=True, text=True)
        if check.returncode:
            errors.append(check.stdout + check.stderr)
        elif model["kind"] == "scale":
            count, errors = audit_scale(body, path)
    return dict(entry, sha256=model["sha256"], status=model["status"], pending=model["pending"],
                emitted=path.exists(), cases=count, errors=errors,
                preparation_s=ready-start, compiler_s=end-ready, verification_s=time.perf_counter()-end)


if __name__ == "__main__":
    start = time.perf_counter()
    if hashlib.sha256(COMPILER.read_bytes()).hexdigest() != FROZEN:
        raise SystemExit("compiler changed")
    selection, output = map(Path, sys.argv[1:])
    output.mkdir()
    norms = {n["local_path"]: n for n in json.loads(Path("sources/MANIFEST.json").read_text())["norms"]}
    report = []
    for i, entry in enumerate(json.loads(selection.read_text())):
        try:
            report.append(measure(entry, output / str(i), norms))
        except Exception as exc:
            report.append(dict(entry, failure=repr(exc)))
    result = dict(compiler=FROZEN, articles=report, elapsed_s=time.perf_counter()-start)
    (output / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(result, ensure_ascii=False))
