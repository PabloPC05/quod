"""Medir lote y caché nativa de Clerk en un worktree desechable ya cruzado."""
import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cross_check_wave2 import backend_result, resolve_ticket
from generate import REGISTRY, render


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def clean():
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("el worktree debe estar limpio")
    return git("rev-parse", "HEAD")


def main():
    root = Path.cwd()
    head = clean()
    if any(Path(p).exists() for p in ("_build", "_target")):
        raise ValueError("se necesita un worktree nuevo")
    groups = []
    for item in json.loads(REGISTRY.read_text()):
        t, _ = resolve_ticket(root, item["ticket"])
        for path, content in render(item).items():
            if Path(path).read_text() != content:
                raise ValueError(path)
        groups.append([t["test_file"], t["oracle_test_file"]])
    for phase in ("cold", "warm", "separate"):
        if clean() != head:
            raise ValueError("cambio de revisión")
        for backend in ("typecheck", "ocaml", "python", "c"):
            batches = groups if phase == "separate" and backend != "typecheck" else [sum(groups, [])]
            for paths in batches:
                args = ["clerk", "typecheck"] if backend == "typecheck" else [
                    "clerk", "test", "--backend", backend, "--color=never", *paths]
                start = time.perf_counter()
                proc = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
                row = dict(head=head, phase=phase, backend=backend, seconds=round(time.perf_counter()-start, 3),
                           code=proc.returncode)
                if backend != "typecheck":
                    parsed = backend_result(proc.stdout, backend)
                    row.update(passed=parsed["passed"], total=parsed["total"])
                    if parsed["status"] != "ok" or parsed["total"] != sum(
                            Path(p).read_text().count("#[test]") for p in paths):
                        raise RuntimeError(row)
                print(json.dumps(row), flush=True)
                proc.check_returncode()
    if clean() != head:
        raise ValueError("cambio de revisión")


if __name__ == "__main__":
    main()
