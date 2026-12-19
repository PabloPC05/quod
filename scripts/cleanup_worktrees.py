#!/usr/bin/env python3
"""Limpieza segura de los worktrees que generan las colas. **Simulación por defecto.**

Los worktrees de Quod los crean tres cosas: el pool del scheduler
(`<repo>/../quod-pool/wt-st-NN`), T3 (`~/.t3/worktrees/quod/<slug>`) y el cruce ciego
(`mktemp -d`), que borra el suyo salvo cuando el proceso muere a mitad. Ninguna tiene una salida
ordenada, así que se acumulan: en `dev-machine` el disco llegó al 87 % con worktrees de ramas ya
fusionadas y con dos `/tmp/tmp.*/worktree` huérfanos de un cruce que no llegó a limpiar.

Este script no adivina: lee el estado real de la cola y solo propone borrar lo que no puede perder
nada.

- **Simulación por defecto.** Sin `--apply` no toca nada: imprime el plan y el motivo de cada
  worktree que se conserva.
- **Se conserva todo lo activo:** un proceso con su `cwd` dentro, un slot del pool ocupado o en
  cuarentena, o la rama de una tarea que no está `MERGED` —también las `VERIFYING`, porque el
  `merge_worker` rebasa su rama desde otro worktree—.
- **Se conserva todo lo sucio:** cualquier cambio sin commitear, incluidos los ficheros sin
  rastrear. Nadie sabe si importan.
- **Se conserva lo no publicado:** el `HEAD` tiene que estar ya contenido en la base, en una
  referencia remota o en `origin/<rama>` sin commits por delante. Un `HEAD` suelto solo se toca si
  está contenido en la base o en un remoto.
- **Se conserva lo dudoso:** `git worktree lock`, enlaces simbólicos, rutas fuera de las raíces
  permitidas, `git status` que falla, registros `prunable` (esos los recoge `git worktree prune`) y
  lo tocado dentro de la ventana de gracia (`--grace-hours`, 24 h).
- **Nunca `--force`.** El borrado es `git worktree remove <ruta>`; si git se niega, se informa y se
  sigue. **No se borra ninguna rama**: de las ramas ya fusionadas se ocupa
  `Scheduler.prune_merged_branches`, que sabe qué tareas las referencian.

Uso:

    python3 scripts/cleanup_worktrees.py                          # simulación: pool + temporales
    python3 scripts/cleanup_worktrees.py --root ~/.t3/worktrees/quod --json
    python3 scripts/cleanup_worktrees.py --root ~/.t3/worktrees/quod --apply --limit 5
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_wave2_queue as rq  # noqa: E402

DISK_STATE = Path("_target") / "wave_state_dev.json"
DISK_POOL = Path("_target") / "wave_state_pool.json"
POOL_DIR_NAME = "quod-pool"
PROTECTED_BRANCHES = ("main", "master", "auto/staging")
PROTECTED_BRANCH_PREFIXES = ("auto/",)
DEFAULT_GRACE_HOURS = 24.0


# --------------------------------------------------------------------------------------------
# Modelo
# --------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Worktree:
    """Un asiento de `git worktree list --porcelain`."""

    path: Path
    head: str = ""
    branch: str = ""
    detached: bool = False
    locked: bool = False
    prunable: bool = False


@dataclass
class Verdict:
    """Qué se propone para un worktree y por qué."""

    worktree: Worktree
    action: str = "keep"  # keep | remove
    reason: str = ""
    published: str = ""
    dirty: int = 0
    age_hours: float = 0.0
    size: int = 0
    error: str = ""

    @property
    def path(self) -> str:
        return str(self.worktree.path)

    def to_dict(self) -> dict:
        return {
            "path": self.path,
            "branch": self.worktree.branch,
            "head": self.worktree.head,
            "detached": self.worktree.detached,
            "action": self.action,
            "reason": self.reason,
            "published": self.published,
            "dirty": self.dirty,
            "age_hours": round(self.age_hours, 1),
            "size_bytes": self.size,
            "error": self.error,
        }


@dataclass
class Context:
    """Todo lo que hace falta para decidir, ya leído de disco y de git."""

    repo: Path
    base: str
    roots: list[Path]
    grace_hours: float
    active_paths: dict[str, str] = field(default_factory=dict)  # ruta resuelta → motivo
    live_branches: dict[str, str] = field(default_factory=dict)  # rama → tarea
    process_cwds: set[Path] = field(default_factory=set)
    run: Callable[..., rq.CommandResult] = rq.run_command
    sizes: bool = False


# --------------------------------------------------------------------------------------------
# Lecturas (git y estado de la cola)
# --------------------------------------------------------------------------------------------


def git(run: Callable[..., rq.CommandResult], cwd: Path, *argv: str) -> rq.CommandResult:
    """`git --no-optional-locks`: ni `status` ni `rev-parse` refrescan el índice ajeno."""
    return run(["git", "--no-optional-locks", *argv], cwd, None)


def one_line(text: str, limit: int = 200) -> str:
    """Primera línea útil de un error, acotada: el plan no lleva cajas de git enteras."""
    for line in (text or "").splitlines():
        line = line.strip()
        if line:
            return line[:limit]
    return ""


def parse_worktrees(porcelain: str) -> list[Worktree]:
    """Convierte la salida de `git worktree list --porcelain` en `Worktree`s."""
    worktrees: list[Worktree] = []
    current: dict[str, str] = {}

    def flush() -> None:
        if not current:
            return
        path = current.get("worktree", "")
        branch = current.get("branch", "")
        if branch.startswith("refs/heads/"):
            branch = branch[len("refs/heads/") :]
        if current.get("branch"):
            branch = branch or "?"
        worktrees.append(
            Worktree(
                path=Path(path),
                head=current.get("HEAD", ""),
                branch=branch,
                detached=current.get("detached") == "yes",
                locked=current.get("locked") == "yes",
                prunable=current.get("prunable") == "yes",
            )
        )
        current.clear()

    for line in (porcelain or "").splitlines():
        if not line.strip():
            flush()
            continue
        key, _, value = line.partition(" ")
        if key in ("detached", "locked", "prunable"):
            current[key] = "yes"
            if value.strip():
                current.setdefault(f"{key}_reason", value.strip())
        else:
            current[key] = value.strip()
    flush()
    return worktrees


def load_state(path: Path) -> list[dict]:
    """Tareas del fichero de la cola. Un fichero ilegible **aborta**: sin estado no hay permiso."""
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise SystemExit(f"{path}: estado ilegible ({error}); no se puede decidir qué está activo")
    if isinstance(data, list):
        return [item for item in data if isinstance(item, dict)]
    tasks = data.get("tasks") if isinstance(data, dict) else None
    return [item for item in tasks or [] if isinstance(item, dict)]


def load_pool(path: Path) -> dict:
    """Inventario y cuarentena del pool (`{worktrees, quarantined}`); vacío si no existe."""
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def path_key(path: Path | str) -> str:
    """Ruta resuelta y sin barra final, como clave de comparación."""
    return str(Path(path).expanduser().resolve(strict=False))


def active_index(tasks: Sequence[dict], pool: dict) -> tuple[dict[str, str], dict[str, str]]:
    """Rutas ocupadas y ramas vivas según la cola.

    Una rama cuenta como viva hasta que su tarea está `MERGED`: el `merge_worker` la rebasa desde el
    worktree del pool, así que quitarle ese worktree la dejaría sin sitio donde rebasar. Una ruta
    solo es `activo` con la tarea en `RUNNING`/`MERGING` o el slot en cuarentena; un slot que
    conserva el `pool_slot` de una tarea ya escalada es el sitio donde se revisa esa entrega.
    """
    paths: dict[str, str] = {}
    branches: dict[str, str] = {}
    for task in tasks:
        state = str(task.get("state") or "")
        identifier = str(task.get("id") or "?")
        if state in ("", "MERGED"):
            continue
        branch = str(task.get("branch") or "").strip()
        if branch:
            branches[branch] = f"{identifier} en {state}"
        busy = state in ("RUNNING", "MERGING")
        slot = str(task.get("pool_slot") or "").strip()
        worktree = str(task.get("worktree") or "").strip()
        slot_path = slot_path_of(pool, slot) if slot else None
        label = (
            f"activo: tarea {identifier} en {state}"
            if busy
            else f"workspace de una entrega sin cerrar: {identifier} en {state}"
        ) + (f" (slot {slot})" if slot else "")
        for path in (Path(worktree) if worktree else None, slot_path):
            if path is not None:
                paths[path_key(path)] = label
    for slot in pool.get("quarantined") or {}:
        slot_path = slot_path_of(pool, slot)
        if slot_path:
            paths[path_key(slot_path)] = f"cuarentena del pool: slot {slot} sin liberar"
    return paths, branches


def slot_path_of(pool: dict, slot: str) -> Path | None:
    """Ruta de un slot del pool: la del inventario o la del directorio deducido."""
    entry = (pool.get("worktrees") or {}).get(slot) or {}
    candidate = str(entry.get("path") or "").strip()
    if candidate:
        return Path(candidate)
    pool_dir = pool_dir_of(pool)
    return None if pool_dir is None else pool_dir / slot


def pool_dir_of(pool: dict) -> Path | None:
    """Directorio del pool deducido de su inventario (`None` si no se puede)."""
    for entry in (pool.get("worktrees") or {}).values():
        candidate = str((entry or {}).get("path") or "").strip()
        if candidate:
            return Path(candidate).parent
    return None


def process_cwds(proc: Path = Path("/proc")) -> set[Path]:
    """`cwd` de los procesos vivos. En macOS no hay `/proc`: se devuelve vacío y manda la gracia."""
    cwds: set[Path] = set()
    try:
        entries = list(proc.iterdir())
    except OSError:
        return cwds
    for entry in entries:
        if not entry.name.isdigit():
            continue
        try:
            cwds.add(Path(os.readlink(entry / "cwd")).resolve(strict=False))
        except OSError:
            continue
    return cwds


def directory_size(path: Path) -> int:
    """Tamaño en bytes sin seguir enlaces simbólicos `--sizes`; `0` si no se puede leer."""
    total = 0
    for root, dirs, files in os.walk(path, onerror=lambda _error: None):
        dirs[:] = [name for name in dirs if not (Path(root) / name).is_symlink()]
        for name in files:
            try:
                total += (Path(root) / name).lstat().st_size
            except OSError:
                continue
    return total


def default_roots(repo: Path, pool: dict) -> list[Path]:
    """Raíces que el scheduler y el cruce ciego usan; nunca el resto del disco."""
    roots = [repo.parent / POOL_DIR_NAME]
    pool_dir = pool_dir_of(pool)
    if pool_dir is not None:
        roots.append(pool_dir)
    roots.append(Path(tempfile.gettempdir()))
    return list(dict.fromkeys(root.resolve(strict=False) for root in roots))


def inside(path: Path, roots: Iterable[Path]) -> bool:
    """¿Está `path` dentro de alguna raíz? Se resuelven las dos partes (`/var` → `/private/var`)."""
    resolved = path.resolve(strict=False)
    for root in roots:
        root = root.resolve(strict=False)
        if resolved == root or root in resolved.parents:
            return True
    return False


# --------------------------------------------------------------------------------------------
# Decisión
# --------------------------------------------------------------------------------------------


def branch_exists(run: Callable[..., rq.CommandResult], repo: Path, ref: str) -> bool:
    if not ref:
        return False
    return git(run, repo, "rev-parse", "--verify", "--quiet", ref).returncode == 0


def is_ancestor(run: Callable[..., rq.CommandResult], repo: Path, ancestor: str, ref: str) -> bool:
    if not ancestor or not ref:
        return False
    return git(run, repo, "merge-base", "--is-ancestor", ancestor, ref).returncode == 0


def commits_ahead(run: Callable[..., rq.CommandResult], repo: Path, base: str, ref: str) -> int | None:
    """Commits de `ref` que no están en `base`; `None` si git no contesta."""
    result = git(run, repo, "rev-list", "--count", f"{base}..{ref}")
    if result.returncode != 0:
        return None
    try:
        return int((result.stdout or "0").strip())
    except ValueError:
        return None


def remote_containing(run: Callable[..., rq.CommandResult], repo: Path, head: str) -> str:
    """Primera referencia remota que ya contiene `head` (`''` si ninguna)."""
    result = git(run, repo, "for-each-ref", "--contains", head, "--format=%(refname)", "refs/remotes")
    if result.returncode != 0:
        return ""
    for line in (result.stdout or "").splitlines():
        name = line.strip()
        if name:
            return name
    return ""


def publication(run: Callable[..., rq.CommandResult], repo: Path, wt: Worktree, base: str) -> tuple[str, str]:
    """(`publicado en …`, motivo para conservar). Una de las dos es vacía."""
    if not wt.head:
        return "", "`HEAD` ilegible"
    if is_ancestor(run, repo, wt.head, base):
        return f"contenido en `{base}`", ""
    if wt.branch:
        origin = f"origin/{wt.branch}"
        if branch_exists(run, repo, origin):
            ahead = commits_ahead(run, repo, origin, wt.branch)
            if ahead is None:
                return "", f"no se pudo comparar `{wt.branch}` con `{origin}`"
            if ahead > 0:
                return "", f"{ahead} commit(s) de `{wt.branch}` sin publicar en `{origin}`"
            return f"publicado en `{origin}`", ""
    remote = remote_containing(run, repo, wt.head)
    if remote:
        return f"contenido en `{remote}`", ""
    return "", "ni en la base ni en ningún remoto (no publicado)"


def classify(wt: Worktree, ctx: Context, *, now: float | None = None) -> Verdict:
    """Veredicto del primer criterio que aplica, del más protector al más permissivo."""
    verdict = Verdict(worktree=wt)
    path = wt.path
    resolved = path.resolve(strict=False)

    if wt.prunable:
        verdict.reason = "registro `prunable`: lo recoge `git worktree prune`, no hay directorio"
        return verdict
    if resolved == ctx.repo.resolve(strict=False):
        verdict.reason = "checkout principal del repo"
        return verdict
    if path.is_symlink():
        verdict.reason = "es un enlace simbólico"
        return verdict
    if not path.is_dir():
        verdict.reason = "no existe en disco"
        return verdict
    if wt.locked:
        verdict.reason = "`git worktree lock`: alguien lo protegió a mano"
        return verdict
    if not inside(path, ctx.roots):
        verdict.reason = (
            "fuera de las raíces permitidas ("
            + ", ".join(str(root) for root in ctx.roots)
            + ")"
        )
        return verdict
    cwd = Path.cwd().resolve(strict=False)
    if cwd == resolved or resolved in cwd.parents:
        verdict.reason = "es el directorio actual"
        return verdict
    blocker = ctx.active_paths.get(path_key(path))
    if blocker:
        verdict.reason = blocker
        return verdict
    if wt.branch and wt.branch in ctx.live_branches:
        verdict.reason = f"rama viva: `{wt.branch}` ({ctx.live_branches[wt.branch]})"
        return verdict
    if wt.branch in PROTECTED_BRANCHES or wt.branch.startswith(PROTECTED_BRANCH_PREFIXES):
        verdict.reason = f"rama protegida `{wt.branch}`"
        return verdict
    if wt.branch and wt.branch == ctx.base:
        verdict.reason = f"es la rama base `{ctx.base}`"
        return verdict
    for process_cwd in ctx.process_cwds:
        if process_cwd == resolved or resolved in process_cwd.parents:
            verdict.reason = f"hay un proceso vivo dentro ({process_cwd})"
            return verdict

    status = git(ctx.run, path, "status", "--porcelain")
    if status.returncode != 0:
        verdict.reason = "`git status` falló: no se puede saber si está limpio"
        return verdict
    dirty = [line for line in (status.stdout or "").splitlines() if line.strip()]
    verdict.dirty = len(dirty)
    if dirty:
        verdict.reason = f"sucio: {len(dirty)} cambio(s) sin commitear (incluye sin rastrear)"
        return verdict

    published, blocker = publication(ctx.run, ctx.repo, wt, ctx.base)
    if blocker:
        verdict.reason = blocker
        return verdict
    verdict.published = published

    now = time.time() if now is None else now
    try:
        verdict.age_hours = max(0.0, (now - path.stat().st_mtime) / 3600.0)
    except OSError:
        verdict.reason = "no se pudo leer la fecha del worktree"
        return verdict
    if verdict.age_hours < ctx.grace_hours:
        verdict.reason = f"uso reciente (hace {verdict.age_hours:.1f} h < {ctx.grace_hours:g} h)"
        return verdict

    if ctx.sizes:
        verdict.size = directory_size(path)
    verdict.action = "remove"
    verdict.reason = (
        f"limpio y publicado ({published}), sin tarea viva; último uso hace {verdict.age_hours / 24:.1f} d"
    )
    return verdict


def build_plan(
    repo: Path,
    *,
    state_path: Path,
    pool_path: Path,
    roots: Sequence[Path] | None = None,
    grace_hours: float = DEFAULT_GRACE_HOURS,
    base: str = rq.BASE_BRANCH,
    run: Callable[..., rq.CommandResult] | None = None,
    sizes: bool = False,
    cwds: set[Path] | None = None,
    now: float | None = None,
) -> list[Verdict]:
    """Plan completo: un `Verdict` por worktree registrado en el repo."""
    runner = rq.executor(run)
    listed = git(runner, repo, "worktree", "list", "--porcelain")
    if listed.returncode != 0:
        raise SystemExit(f"{repo}: `git worktree list` falló: {one_line(listed.output)}")
    if not state_path.is_file():
        # Sin el estado de la cola no se sabe qué está activo: la ausencia del dato no es permiso.
        raise SystemExit(
            f"{state_path}: falta el estado de la cola; pasa `--state` con el fichero de la tanda "
            "que corre en este checkout (sin él no se puede decidir qué está activo)"
        )
    tasks = load_state(state_path)
    pool = load_pool(pool_path)
    active_paths, live_branches = active_index(tasks, pool)
    live_cwds = process_cwds() if cwds is None else {Path(item).resolve(strict=False) for item in cwds}
    context = Context(
        repo=repo,
        base=base,
        roots=list(roots) if roots else default_roots(repo, pool),
        grace_hours=float(grace_hours),
        active_paths=active_paths,
        live_branches=live_branches,
        process_cwds=live_cwds,
        run=runner,
        sizes=sizes,
    )
    return [classify(wt, context, now=now) for wt in parse_worktrees(listed.stdout)]


# --------------------------------------------------------------------------------------------
# Aplicar (sin `--force`, con relectura del estado antes de cada borrado)
# --------------------------------------------------------------------------------------------


def apply_plan(
    verdicts: Sequence[Verdict],
    repo: Path,
    *,
    state_path: Path,
    pool_path: Path,
    roots: Sequence[Path] | None = None,
    grace_hours: float = DEFAULT_GRACE_HOURS,
    base: str = rq.BASE_BRANCH,
    run: Callable[..., rq.CommandResult] | None = None,
    limit: int = 0,
    log: Callable[[str], None] = print,
) -> list[Verdict]:
    """Borra los candidatos que sigan siéndolo y devuelve los borrados.

    Un candidato que ya no lo es se queda y se anota en su veredicto; si git se niega, el veredicto
    pasa a `keep` con el error en `error` en vez de forzar el borrado.
    """
    runner = rq.executor(run)
    removed: list[Verdict] = []
    candidates = [verdict for verdict in verdicts if verdict.action == "remove"]
    for verdict in candidates:
        if limit and len(removed) >= limit:
            break
        # El estado de la cola pudo cambiar entre el plan y el borrado: se vuelve a preguntar.
        fresh = build_plan(
            repo,
            state_path=state_path,
            pool_path=pool_path,
            roots=roots,
            grace_hours=grace_hours,
            base=base,
            run=runner,
        )
        current = next((item for item in fresh if path_key(item.path) == path_key(verdict.path)), None)
        if current is None or current.action != "remove":
            verdict.action = "keep"
            verdict.reason = "ya no es candidato: " + (current.reason if current else "no aparece en el repo")
            continue
        result = git(runner, repo, "worktree", "remove", str(verdict.worktree.path))
        if result.returncode != 0:
            verdict.action = "keep"
            verdict.error = one_line(result.output)
            verdict.reason = f"`git worktree remove` se negó: {verdict.error}"
            log(f"conservar {verdict.path}: {verdict.reason}")
            continue
        removed.append(verdict)
        log(f"borrado  {verdict.path}")
    if removed:
        git(runner, repo, "worktree", "prune")
    return removed


# --------------------------------------------------------------------------------------------
# Salida
# --------------------------------------------------------------------------------------------


def render(
    verdicts: Sequence[Verdict],
    repo: Path,
    *,
    simulate: bool,
    json_output: bool = False,
    removed: Sequence[Verdict] = (),
) -> str:
    """Texto del plan (o JSON), con una línea por worktree y el resumen al final."""
    removable = [verdict for verdict in verdicts if verdict.action == "remove"]
    if json_output:
        return json.dumps(
            {
                "repo": str(repo),
                "mode": "simulate" if simulate else "apply",
                "removed": [verdict.to_dict() for verdict in removed],
                "candidates": [verdict.to_dict() for verdict in removable],
                "worktrees": [verdict.to_dict() for verdict in verdicts],
                "summary": {
                    "worktrees": len(verdicts),
                    "remove": len(removable),
                    "keep": len(verdicts) - len(removable),
                    "removed": len(removed),
                    "bytes": sum(verdict.size for verdict in removable),
                },
            },
            ensure_ascii=False,
            indent=1,
        )
    lines = [
        ("SIMULACIÓN (no se borra nada)" if simulate else "APLICADO")
        + f" · {repo} · {len(verdicts)} worktree(s) tras la pasada"
    ]
    for verdict in verdicts:
        mark = "quitar   " if verdict.action == "remove" else "conservar"
        branch = verdict.worktree.branch or "(detached)"
        size = f" {verdict.size / 1024**2:.0f} MiB" if verdict.size else ""
        lines.append(f"  {mark} {verdict.path} [{branch}]{size}\n            {verdict.reason}")
    total = sum(verdict.size for verdict in removable)
    extra = f" ({total / 1024**2:.0f} MiB)" if total else ""
    lines.append(
        f"{len(removed)} borrado(s), {len(removable)} candidato(s) a quitar{extra}, "
        f"{len(verdicts) - len(removable)} se conservan"
    )
    if simulate and removable:
        lines.append("Repite con `--apply` cuando el plan sea el que quieres.")
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Limpieza segura de worktrees de las colas: simula por defecto y nunca usa `--force`."
    )
    parser.add_argument(
        "--repo", type=Path, default=rq.ROOT, help=f"checkout del repo (por defecto {rq.ROOT})"
    )
    parser.add_argument(
        "--root",
        type=Path,
        action="append",
        default=None,
        help="raíz permitida (repetible); por defecto el pool del scheduler y el directorio temporal",
    )
    parser.add_argument(
        "--state", type=Path, default=None, help=f"estado de la cola (por defecto {DISK_STATE})"
    )
    parser.add_argument(
        "--pool-file", type=Path, default=None, help=f"inventario del pool (por defecto {DISK_POOL})"
    )
    parser.add_argument("--base", default=rq.BASE_BRANCH, help="rama base contra la que se comprueba la publicación")
    parser.add_argument(
        "--grace-hours",
        type=float,
        default=DEFAULT_GRACE_HOURS,
        help=f"horas de gracia desde el último uso (por defecto {DEFAULT_GRACE_HOURS:g})",
    )
    parser.add_argument("--limit", type=int, default=0, help="máximo de worktrees a borrar en esta pasada")
    parser.add_argument("--sizes", action="store_true", help="mide el tamaño de los candidatos (más lento)")
    parser.add_argument("--json", action="store_true", help="salida JSON")
    parser.add_argument("--apply", action="store_true", help="borra de verdad los candidatos")
    args = parser.parse_args(argv)

    repo = args.repo.resolve()
    state_path = args.state or repo / DISK_STATE
    pool_path = args.pool_file or repo / DISK_POOL
    roots = [root.expanduser() for root in args.root] if args.root else None

    verdicts = build_plan(
        repo,
        state_path=state_path,
        pool_path=pool_path,
        roots=roots,
        grace_hours=args.grace_hours,
        base=args.base,
        sizes=args.sizes,
    )
    removed: list[Verdict] = []
    if args.apply:
        removed = apply_plan(
            verdicts,
            repo,
            state_path=state_path,
            pool_path=pool_path,
            roots=roots,
            grace_hours=args.grace_hours,
            base=args.base,
            limit=args.limit,
            log=lambda message: None if args.json else print(message),
        )
        # El plan se relee tras la pasada: el informe dice lo que queda, no lo que se intentó.
        verdicts = build_plan(
            repo,
            state_path=state_path,
            pool_path=pool_path,
            roots=roots,
            grace_hours=args.grace_hours,
            base=args.base,
            sizes=args.sizes,
        )
    print(
        render(verdicts, repo, simulate=not args.apply, json_output=args.json, removed=removed)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
