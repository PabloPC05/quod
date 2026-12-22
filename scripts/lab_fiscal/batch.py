"""Regenera el lote revisado en un directorio nuevo. No publica ni aprueba tickets."""
import argparse
import json
import subprocess
import time
from pathlib import Path
from generate import REGISTRY, render

REVIEW = "134e47365624c0831dd0c2108cdee434e8f80a63"


def reviewed(path):
    return subprocess.check_output(["git", "show", f"{REVIEW}:{path}"])


def run(item, out):
    key = item["ticket"]
    files = render(item)
    reports = [json.loads(reviewed(f"docs/ticket_reports/{key}__{role}.json"))
               for role in ("planner", "coder", "oracle", "auditor")]
    blocked = any(d["needs_adr"] or d["severity"] == "alta"
                  for report in reports for d in report["open_doubts"])
    failed = any(c["status"] == "fail" for report in reports for c in report["checks_run"])
    status = "blocked" if blocked or failed else "candidate"
    for path, content in files.items():
        if Path(path).exists() or reviewed(path) != content.encode():
            raise ValueError(f"{path} ya existe o difiere del lote revisado")
    for path, content in files.items():
        dest = out / status / key / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content)
    return status


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=False)
    failed = False
    for item in json.loads(REGISTRY.read_text()):
        start = time.perf_counter()
        row = dict(ticket=item["ticket"])
        try:
            row["status"] = run(item, args.out)
        except (ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
            row.update(status="error", error=str(error))
            failed = True
        print(json.dumps(dict(**row, seconds=round(time.perf_counter()-start, 5))))
    raise SystemExit(int(failed))
