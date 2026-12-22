"""Reproduce exclusivamente los dos borradores revisados. No admite salida libre de modelos."""
import argparse
import json
import re
from pathlib import Path
from generate import digest, REGISTRY, validate, render

DOC = Path(__file__).resolve().parents[2] / "docs/lab_fiscal"


def candidate(item, repair):
    t, _, _ = validate(item)
    record, = [r for r in map(json.loads, (DOC / "draft.jsonl").read_text().splitlines())
               if r["ticket"] == t["id"]]
    answer = (DOC / "drafts" / (t["id"] + ".txt")).read_text()
    if digest(answer.encode()) != record["sha256"]:
        raise ValueError("borrador distinto")
    if repair:
        answer = re.sub(r"^  (?:internal|output) (\w+)(?: content money)? equals ",
                        r"  definition \1 equals ", answer, flags=re.M)
        answer = answer.replace("money of (", "$1.00 * (")
        answer = re.sub(r"decimal of (Money.max of \([^()]*\))", r"decimal of (\1)", answer)
    path = t["target_file"]
    header = render(item)[path].rsplit("```catala\n", 1)[0]
    return Path(path), header + "```catala\n" + answer + "\n```\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("--repair", action="store_true")
    args = parser.parse_args()
    args.out.mkdir(exist_ok=False)
    for item in json.loads(REGISTRY.read_text()):
        if item["ticket"] == "W5-IP-05":
            continue
        path, text = candidate(item, args.repair)
        dest = args.out / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text)
