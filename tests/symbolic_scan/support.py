"""Utilidades de los tests del barrido simbólico: repos sintéticos y verificador falso.

Los tests no necesitan Catala ni el devShell: `scan_symbolic` se ejecuta sobre una raíz temporal
cuyos módulos llevan bloques `catala-metadata` reales (los lee el mismo parser que el índice) y
el verificador es `fake_verifier.py`, que reproduce su interfaz de línea de órdenes.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import textwrap
from pathlib import Path
from typing import Iterable

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import scan_symbolic  # noqa: E402

FAKE_VERIFIER = HERE / "fake_verifier.py"


def module_text(name: str, scopes: Iterable[str] = (), uses: Iterable[str] = ()):
    """Módulo Catala mínimo, con la cabecera y las declaraciones que lee el índice."""
    lines = [f"> Module {name}"]
    for dependency in uses:
        lines.append(f"> Using {dependency}")
    lines.append("")
    lines.append("```catala-metadata")
    for scope in scopes:
        lines.append(f"declaration scope {scope}:")
        lines.append("  input amount content money")
        lines.append("  internal computed content money")
        lines.append("  output result content money")
    lines.append("```")
    lines.append("")
    return "\n".join(lines)


def write_module(root: Path, relative: str, name: str, scopes: Iterable[str], uses=()) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(module_text(name, scopes, uses), encoding="utf-8")


def write_registry(root: Path, targets: dict[str, list[str]]) -> None:
    lines = ["[project]", 'name = "synthetic"', 'include_dirs = ["src"]', ""]
    for target, modules in targets.items():
        lines.append("[[target]]")
        lines.append(f'name = "{target}"')
        lines.append("modules = [" + ", ".join(f'"{module}"' for module in modules) + "]")
        lines.append("")
    (root / "clerk.toml").write_text("\n".join(lines), encoding="utf-8")


def write_index(root: Path, rows: dict[str, tuple[str, int]]) -> None:
    """Índice mínimo con la misma forma que `docs/SYMBOLS_INDEX.md`."""
    lines = [
        "| Módulo | Archivo | Scopes | Estructuras | Enumeraciones | Dependencias |",
        "| :--- | :--- | ---: | ---: | ---: | :--- |",
    ]
    for module, (path, scopes) in rows.items():
        lines.append(f"| `{module}` | `{path}` | {scopes} | 0 | 0 | — |")
    lines.append("")
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "SYMBOLS_INDEX.md").write_text("\n".join(lines), encoding="utf-8")


def fake_catala(root: Path, version: str = "1.3.2") -> Path:
    """`catala --version` falso y estable; no pisa una versión que el test haya cambiado."""
    path = root / "fake_catala"
    if not path.exists():
        path.write_text(f"#!/bin/sh\necho {version}\n", encoding="utf-8")
        path.chmod(0o755)
    return path


def write_plan(path: Path, plan: dict[str, dict]) -> Path:
    path.write_text(json.dumps(plan, ensure_ascii=False), encoding="utf-8")
    return path


def simple_repo(root: Path) -> dict[str, str]:
    """Repositorio mínimo con un scope limpio en core y dos en LIRPF."""
    write_module(
        root,
        "src/core/fiscal_types.catala_en.md",
        "Fiscal_types",
        ["CoreScope"],
    )
    write_module(
        root,
        "src/lirpf/2026/employment_gross.catala_en.md",
        "Employment_gross",
        ["GrossIncome", "GrossDeductions"],
        uses=("Fiscal_types",),
    )
    write_registry(root, {"lirpf_2026": ["Fiscal_types", "Employment_gross"]})
    return {"core": "CoreScope", "a": "GrossIncome", "b": "GrossDeductions"}


def out_dir(args: list[str]) -> Path:
    return Path(args[args.index("--out") + 1])


def run_scan(args: list[str]) -> tuple[int, dict, str]:
    """Ejecuta `scan_symbolic.main` y devuelve (código, resumen, stderr).

    El resumen es el de `summary.json` (detalle completo); si no se escribió (p. ej. `--list`),
    se usa el JSON de stdout.
    """
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        code = scan_symbolic.main(args)
    summary_path = out_dir(args) / "summary.json"
    if summary_path.is_file():
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
    else:
        text = stdout.getvalue()
        summary = json.loads(text) if text.strip() else {}
    return code, summary, stderr.getvalue()


def scan_args(
    root: Path,
    *extra: str,
    plan: Path | None = None,
    log: Path | None = None,
) -> list[str]:
    args = [
        "--root",
        str(root),
        "--out",
        str(root / "scan_out"),
        "--verifier",
        str(FAKE_VERIFIER),
        "--python",
        sys.executable,
        "--catala",
        str(fake_catala(root)),
        "--no-slot",
        "--quiet",
        *extra,
    ]
    if plan is not None:
        os.environ["SCAN_FAKE_PLAN"] = str(plan)
    if log is not None:
        os.environ["SCAN_FAKE_LOG"] = str(log)
    return args


def invocations(log: Path) -> list[dict]:
    if not log.is_file():
        return []
    return [
        json.loads(line)
        for line in log.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def finding(kind: str, status: str, **extra) -> dict:
    payload = {
        "kind": kind,
        "scope": "S",
        "variable": "result",
        "status": status,
        "condition": "amount > $0",
        "labels": ["a", "b"],
        "positions": [{"file": "src/x.catala_en.md", "line": 10}],
        "witness": {"amount": 100},
        "runtime": {"outcome": status},
        "detail": "",
        "note": "",
    }
    payload.update(extra)
    return payload


def read_summary(root: Path) -> dict:
    return json.loads((root / "scan_out" / "summary.json").read_text(encoding="utf-8"))


def state_lines(root: Path) -> list[dict]:
    path = root / "scan_out" / "state.jsonl"
    if not path.is_file():
        return []
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def dedented(text: str) -> str:
    return textwrap.dedent(text).strip()
