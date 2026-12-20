#!/usr/bin/env python3
"""Reproduce por ticket los escalados de una tanda en una copia aislada del árbol.

**Por qué existe.** La receta que quedó escrita en las notas de QNEXT19 no se podía ejecutar
tal cual: le faltaba el `nix develop` que pone `clerk` en `PATH` y los targets de `clerk build`,
y los recuentos que publica la cola —«31 fallidos de 34»— no son el número de casos
divergentes. El artefacto de Python ejecuta los tests de un fichero como un módulo y el primer
`assert` que falla aborta el resto, así que `clerk` cuenta como fallidos los casos que **ni
siquiera se han ejecutado**. Lo que se mide aquí son dos cosas distintas y las dos hacen falta
para reintentar:

- `python`/`ocaml`/`c`: la puerta que corre la cola, para reconocer el escalado (su cifra de
  fallidos incluye los casos no ejecutados).
- `interpret`: el intérprete de Catala evalúa *cada* scope de test por separado, así que su
  cifra de fallidos **sí** es el número de casos divergentes, con su nombre y su aserción.

Cada ticket se reproduce en un `git worktree` temporal de `--base` (por defecto la del
manifiesto) y el worktree se borra siempre: el árbol de trabajo del repositorio y sus ramas no
se tocan. El manifiesto dice cómo se arma cada ticket —un parche o la rama del Coder más el
fichero del Oracle— y las cifras esperadas; si una medida no cuadra, el script sale con 1.

Uso:

    nix develop --command python3 scripts/reproduce_escalations.py \\
        --manifest patches/qnext19-tests/reproduce.json --all
    nix develop --command python3 scripts/reproduce_escalations.py \\
        --manifest patches/qnext19-tests/reproduce.json --ticket W5-IP-04 --json

Opciones: `--base REF` (ignora la del manifiesto), `--backend` (repetible; por defecto
`python` e `interpret`), `--keep` (deja los worktrees para mirarlos), `--list`.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import cross_check_wave2  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[1]
WORK_ROOT = Path(os.environ.get("QUOD_REPRO_DIR") or "/tmp/quod-reproduce-escalations")
# El intérprete etiqueta su fila como «Interpreted» en el cuadro de `clerk test`.
INTERPRET_LABEL = "interpreted"
SCOPE_FAILED_RE = re.compile(r"■ scope (\S+) failed")
ASSERTION_FAILED_RE = re.compile(r"^\s*(\S+?):(\d+)\.\d+-\d+ Assertion failed: (.+)$", re.MULTILINE)


# ------------------------------------------------------------------------------------------
# Manifiesto
# ------------------------------------------------------------------------------------------


class ManifestError(ValueError):
    """El manifiesto no describe una reproducción posible."""


@dataclass(frozen=True)
class Ticket:
    """Un escalado reproducible: su id, cómo se arma y qué cifras tiene que dar."""

    id: str
    task: str
    kind: str
    files: tuple[str, ...]
    expect: dict[str, dict[str, int]]
    patch: str = ""
    coder: str = ""
    oracle: str = ""
    checkout: tuple[str, ...] = ()
    merge_blocked: str = ""

    @property
    def needs_clerk(self) -> bool:
        return not self.merge_blocked


@dataclass(frozen=True)
class Manifest:
    path: Path
    base: str
    tickets: tuple[Ticket, ...] = field(default_factory=tuple)


def load_manifest(path: Path) -> Manifest:
    """Lee y valida el manifiesto: un ticket sin ficheros o con un `kind` raro no vale."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ManifestError(f"no existe el manifiesto {path}") from exc
    except json.JSONDecodeError as exc:
        raise ManifestError(f"{path} no es JSON válido: {exc}") from exc
    if not isinstance(data, dict):
        raise ManifestError(f"{path} tiene que ser un objeto JSON")
    base = str(data.get("base") or "").strip()
    if not base:
        raise ManifestError(f"{path}: falta 'base' (la copia sobre la que se reproduce)")
    raw_tickets = data.get("tickets")
    if not isinstance(raw_tickets, list) or not raw_tickets:
        raise ManifestError(f"{path}: 'tickets' tiene que ser una lista no vacía")
    tickets = tuple(_ticket(path, entry) for entry in raw_tickets)
    ids = [ticket.id for ticket in tickets]
    duplicated = sorted({ticket for ticket in ids if ids.count(ticket) > 1})
    if duplicated:
        raise ManifestError(f"{path}: tickets repetidos: {', '.join(duplicated)}")
    return Manifest(path=path, base=base, tickets=tickets)


def _ticket(path: Path, entry: object) -> Ticket:
    if not isinstance(entry, dict):
        raise ManifestError(f"{path}: cada ticket tiene que ser un objeto")
    ticket_id = str(entry.get("id") or "").strip()
    if not ticket_id:
        raise ManifestError(f"{path}: ticket sin 'id'")
    kind = str(entry.get("kind") or "").strip()
    if kind not in ("patch", "branches"):
        raise ManifestError(f"{path}: {ticket_id} declara kind '{kind}'; vale 'patch' o 'branches'")
    files = tuple(str(name) for name in entry.get("files") or ())
    if not files:
        raise ManifestError(f"{path}: {ticket_id} no declara los ficheros que hay que ejecutar")
    patch = str(entry.get("patch") or "").strip()
    if kind == "patch" and not patch:
        raise ManifestError(f"{path}: {ticket_id} es un parche y no declara 'patch'")
    coder = str(entry.get("coder") or "").strip()
    if kind == "branches" and not coder:
        raise ManifestError(f"{path}: {ticket_id} se arma con ramas y no declara 'coder'")
    blocked = str(entry.get("merge_blocked") or "").strip()
    return Ticket(
        id=ticket_id,
        task=str(entry.get("task") or ticket_id),
        kind=kind,
        files=files,
        # Un ticket bloqueado no se puede medir: lo que se documenta es el choque, no una cifra.
        expect={} if blocked else _expect(path, ticket_id, entry.get("expect") or {}),
        patch=patch,
        coder=coder,
        oracle=str(entry.get("oracle") or "").strip(),
        checkout=tuple(str(name) for name in entry.get("checkout") or ()),
        merge_blocked=blocked,
    )


def _expect(path: Path, ticket_id: str, raw: object) -> dict[str, dict[str, int]]:
    if not isinstance(raw, dict) or not raw:
        raise ManifestError(f"{path}: {ticket_id} no declara las cifras esperadas ('expect')")
    expect: dict[str, dict[str, int]] = {}
    for backend, counts in raw.items():
        if not isinstance(counts, dict):
            raise ManifestError(f"{path}: {ticket_id}.{backend} no es un objeto de cifras")
        try:
            expect[str(backend)] = {
                key: int(counts[key]) for key in ("failed", "passed", "total")
            }
        except (KeyError, TypeError, ValueError) as exc:
            raise ManifestError(
                f"{path}: {ticket_id}.{backend} necesita 'failed', 'passed' y 'total' enteros"
            ) from exc
    return expect


# ------------------------------------------------------------------------------------------
# Medida
# ------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class CommandResult:
    """Salida de un comando y su código de salida."""

    returncode: int
    output: str


def run(argv: list[str], cwd: Path) -> CommandResult:
    """Ejecuta con `LD_LIBRARY_PATH` vacío, como exige el devShell de Quod."""
    environment = dict(os.environ)
    environment["LD_LIBRARY_PATH"] = ""
    result = subprocess.run(
        argv, cwd=cwd, capture_output=True, text=True, env=environment, check=False
    )
    return CommandResult(result.returncode, f"{result.stdout}\n{result.stderr}")


def clerk_command(files: tuple[str, ...], backend: str, root: Path) -> list[str]:
    """`clerk test` detrás de las plazas de compilación compartidas, si están."""
    slot = root / "scripts" / "clerk_slot.sh"
    prefix = [str(slot)] if slot.is_file() else []
    return [*prefix, "clerk", "test", *files, "--backend", backend]


def parse_measures(output: str) -> dict[str, dict[str, object]]:
    """Cifras por backend de una salida de `clerk test`, con los casos divergentes.

    `cross_check_wave2.parse_test_output` lee el cuadro de resumen; aquí se le añaden los
    nombres de los scopes que el intérprete marca como fallidos y las aserciones fallidas
    con su localización, que es lo que permite separar «fallo» de «no ejecutado».
    """
    parsed = cross_check_wave2.parse_test_output(output)
    text = cross_check_wave2.ANSI_RE.sub("", output)
    scopes = sorted(set(SCOPE_FAILED_RE.findall(text)))
    assertions = [
        {"location": f"{match.group(1)}:{match.group(2)}", "message": match.group(3).strip()}
        for match in ASSERTION_FAILED_RE.finditer(text)
    ]
    measures: dict[str, dict[str, object]] = {}
    for backend, row in parsed["backends"].items():
        measures[backend] = {
            **row,
            "failed_scopes": scopes,
            "failed_assertions": assertions,
        }
    return measures


def compare(found: dict[str, int] | None, expected: dict[str, int]) -> list[str]:
    """Diferencias entre lo medido y lo declarado, en texto; vacío si cuadra."""
    if found is None:
        return ["sin resumen de `clerk test`: la puerta no ha corrido"]
    return [
        f"{key}: esperado {expected[key]}, medido {found.get(key)}"
        for key in ("failed", "passed", "total")
        if found.get(key) != expected[key]
    ]


# ------------------------------------------------------------------------------------------
# Copia aislada
# ------------------------------------------------------------------------------------------


class ReproductionError(RuntimeError):
    """El ticket no se ha podido armar en la copia aislada."""


def _git(root: Path, *args: str) -> CommandResult:
    return run(["git", *args], root)


def prepare(root: Path, worktree: Path, ticket: Ticket, base: str) -> None:
    """Crea el worktree del ticket sobre `base` y aplica el parche o fusiona el Coder.

    Nunca toca el árbol del repositorio: el worktree es un `--detach` en un directorio
    temporal y el llamador lo borra al terminar.
    """
    if worktree.exists():
        shutil.rmtree(worktree)
    added = _git(root, "worktree", "add", "--detach", "--quiet", str(worktree), base)
    if added.returncode != 0:
        raise ReproductionError(f"{ticket.id}: `git worktree add {base}` falló: {added.output.strip()}")
    if ticket.kind == "patch":
        applied = _git(worktree, "apply", str(root / ticket.patch))
        if applied.returncode != 0:
            raise ReproductionError(f"{ticket.id}: el parche no aplica: {applied.output.strip()}")
        return
    merged = _git(worktree, "merge", "--no-ff", "--no-commit", ticket.coder)
    if merged.returncode != 0:
        _git(worktree, "merge", "--abort")
        raise ReproductionError(f"{ticket.id}: la rama del Coder no fusiona: {merged.output.strip()}")
    for name in ticket.checkout:
        checked = _git(worktree, "checkout", ticket.oracle, "--", name)
        if checked.returncode != 0:
            raise ReproductionError(f"{ticket.id}: no se pudo tomar {name} del Oracle")


def clean_worktree(root: Path, worktree: Path) -> None:
    """Borra el worktree temporal y su registro, aunque el ticket haya fallado."""
    _git(root, "worktree", "remove", "--force", str(worktree))
    if worktree.exists():
        shutil.rmtree(worktree, ignore_errors=True)


# ------------------------------------------------------------------------------------------
# Informe
# ------------------------------------------------------------------------------------------


def measure_ticket(
    root: Path, ticket: Ticket, base: str, backends: tuple[str, ...], keep: bool = False
) -> dict:
    """Reproduce un ticket y devuelve sus medidas, con las diferencias frente al manifiesto."""
    report: dict = {"id": ticket.id, "task": ticket.task, "kind": ticket.kind}
    if ticket.merge_blocked:
        report["blocked"] = ticket.merge_blocked
        return report
    worktree = WORK_ROOT / ticket.id
    try:
        prepare(root, worktree, ticket, base)
        report["measures"] = {}
        report["problems"] = {}
        for backend in backends:
            key = INTERPRET_LABEL if backend == "interpret" else backend
            if key not in ticket.expect:
                continue
            result = run(clerk_command(ticket.files, backend, root), worktree)
            measures = parse_measures(result.output)
            row = measures.get(key)
            report["measures"][backend] = {
                "exit_code": result.returncode,
                **(row or {"failed": None, "passed": None, "total": None}),
            }
            report["problems"][backend] = compare(
                None if row is None else {"failed": row["failed"], "passed": row["passed"], "total": row["total"]},
                ticket.expect[key],
            )
    except ReproductionError as exc:
        report["error"] = str(exc)
    finally:
        if not keep:
            clean_worktree(root, worktree)
    return report


def failures(report: dict) -> list[str]:
    """Motivos por los que un ticket no se puede dar por reproducido."""
    return [
        f"{backend}: {'; '.join(problems)}"
        for backend, problems in sorted(report.get("problems", {}).items())
        if problems
    ]


def render(report: dict) -> str:
    """Fila legible de un ticket: la puerta de la cola y el número de casos divergentes."""
    header = f"{report['id']}  ({report['task']})"
    if report.get("blocked"):
        return f"{header}\n  no reproducible: {report['blocked']}"
    if report.get("error"):
        return f"{header}\n  error: {report['error']}"
    lines = [header]
    for backend, row in report.get("measures", {}).items():
        scopes = row.get("failed_scopes") or []
        lines.append(
            f"  {backend:10s} fallidos={row.get('failed')} pasados={row.get('passed')} "
            f"total={row.get('total')} casos_divergentes={len(scopes)} exit={row.get('exit_code')}"
        )
        for scope in scopes:
            lines.append(f"      · {scope}")
    for problem in failures(report):
        lines.append(f"  NO CUADRA: {problem}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--repo", type=Path, default=REPO_ROOT)
    parser.add_argument("--base", default="", help="ignora la base del manifiesto")
    parser.add_argument("--ticket", action="append", default=[])
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--backend", action="append", default=[])
    parser.add_argument("--keep", action="store_true")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--json", action="store_true")
    options = parser.parse_args(argv)

    try:
        manifest = load_manifest(options.manifest)
    except ManifestError as exc:
        print(f"reproduce_escalations.py: {exc}", file=sys.stderr)
        return 2
    if options.list:
        for ticket in manifest.tickets:
            print(f"{ticket.id:10s} {ticket.kind:8s} {', '.join(ticket.files)}")
        return 0

    selected = [ticket for ticket in manifest.tickets if ticket.id in options.ticket]
    if options.all or not options.ticket:
        selected = list(manifest.tickets)
    if not selected:
        print("reproduce_escalations.py: ningún ticket del manifiesto coincide", file=sys.stderr)
        return 2
    if any(ticket.needs_clerk for ticket in selected) and not shutil.which(
        "clerk", path=os.environ.get("PATH", "")
    ):
        print(
            "reproduce_escalations.py: `clerk` no está en PATH; ejecuta el script con\n"
            "  nix develop --command python3 scripts/reproduce_escalations.py …",
            file=sys.stderr,
        )
        return 2

    base = options.base or manifest.base
    backends = tuple(options.backend or ("python", "interpret"))
    WORK_ROOT.mkdir(parents=True, exist_ok=True)
    reports = []
    for ticket in selected:
        report = measure_ticket(options.repo, ticket, base, backends, options.keep)
        reports.append(report)
        if not options.json:
            print(render(report))
    if options.json:
        print(json.dumps(reports, indent=2, ensure_ascii=False))
    if options.keep:
        print(f"worktrees conservados en {WORK_ROOT}", file=sys.stderr)
    return 1 if any(failures(report) for report in reports) else 0


if __name__ == "__main__":
    raise SystemExit(main())
