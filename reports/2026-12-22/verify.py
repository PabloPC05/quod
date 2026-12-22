"""Verify the frozen report archive with Python's standard library."""
from collections import Counter
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
errors = []
counts = Counter()
for name, entry in manifest.items():
    path = root / name
    if not path.is_file() or path.is_symlink() or root not in path.resolve().parents:
        errors.append(name)
        continue
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != entry["sha256"]:
        errors.append(name)
        continue
    if path.suffix == ".json":
        json.loads(raw)
    if path.suffix == ".jsonl":
        for line in raw.splitlines():
            if line.strip():
                json.loads(line)
    counts[name.split("/")[0]] += 1
if errors:
    raise SystemExit("Missing or modified files: " + ", ".join(errors))
print(f"{sum(counts.values())} verified files", dict(sorted(counts.items())))
