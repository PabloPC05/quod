"""Compara versiones fijadas del BOE sin sustituir el texto aplicable."""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from normative_impact import extract_source


def index(norm):
    extraction = extract_source(Path(norm["local_path"]))
    if extraction.sha256 != norm["sha256"]:
        raise ValueError(norm["id"])
    by_article = defaultdict(list)
    for row in extraction.precepts:
        by_article[row["key"]].append(row["sha256"])
    return by_article


def compare():
    norms = {n["id"]: n for n in json.loads(Path("sources/MANIFEST.json").read_text())["norms"]}
    for previous in norms.values():
        if not previous.get("snapshot_of"):
            continue
        current = norms[previous["snapshot_of"]]
        before, after = index(previous), index(current)
        yield dict(before=previous["id"], after=current["id"], use_for=previous.get("use_for"),
                   changed=sorted(k for k in before.keys() & after.keys() if before[k] != after[k]),
                   added=sorted(after.keys() - before.keys()), removed=sorted(before.keys() - after.keys()),
                   ambiguous=sorted(k for k in before.keys() | after.keys()
                                    if max(len(before.get(k, [])), len(after.get(k, []))) > 1))


if __name__ == "__main__":
    print(json.dumps(list(compare()), ensure_ascii=False, indent=2))
