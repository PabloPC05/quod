#!/usr/bin/env python3
"""Verificador falso para los tests de `scripts/scan_symbolic.py`.

No toca Catala: imita la interfaz de `scripts/verify_symbolic.py` (`FILE --scope S --json
--strict [--catala …]`) y responde según un plan JSON cuya ruta llega en `SCAN_FAKE_PLAN`:

    {"ScopeA": {"exit": 0, "findings": [], "sleep": 0, "stdout": null, "stderr": ""}}

Un *scope* ausente del plan responde `exit 0` sin hallazgos. Cada invocación se anota como una
línea JSON en `SCAN_FAKE_LOG` (si está definida), que es lo que permite comprobar caché y
reanudación sin el toolchain real.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--scope", required=True)
    parser.add_argument("--variables")
    parser.add_argument("--invariant", action="append", default=[])
    parser.add_argument("--max-replays", type=int, default=4)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--catala")
    parser.add_argument("--include-dir", action="append", default=[])
    args = parser.parse_args(argv)

    log = os.environ.get("SCAN_FAKE_LOG")
    if log:
        with Path(log).open("a", encoding="utf-8") as handle:
            handle.write(
                json.dumps(
                    {
                        "scope": args.scope,
                        "file": args.file,
                        "strict": args.strict,
                        "catala": args.catala,
                        "json": args.json,
                    },
                    sort_keys=True,
                )
                + "\n"
            )

    plan_path = os.environ.get("SCAN_FAKE_PLAN")
    plan = json.loads(Path(plan_path).read_text(encoding="utf-8")) if plan_path else {}
    behavior = plan.get(args.scope) or {}
    sleep = behavior.get("sleep") or 0
    if sleep:
        time.sleep(float(sleep))
    stderr = behavior.get("stderr") or ""
    if stderr:
        print(stderr, file=sys.stderr)
    if behavior.get("stdout") is not None:
        print(behavior["stdout"])
        return int(behavior.get("exit", 0))
    findings = behavior.get("findings") or []
    if args.json:
        print(json.dumps({"findings": findings}, ensure_ascii=False, sort_keys=True))
    else:
        print("ok")
    return int(behavior.get("exit", 0))


if __name__ == "__main__":
    sys.exit(main())
