#!/usr/bin/env python3
"""Cruce ciego Coder × Oracle de un ticket del Planner sobre un worktree desechable.

En la Oleada 2A el Integrador juntaba a mano las dos ramas de cada ticket, corría `clerk` y
apuntaba a mano quién fallaba. Con 13 comunidades en la 2B eso no escala, así que este script lo
hace mecánicamente y **sin que el Oracle vea nunca el código del Coder**: solo ejecuta y reporta
números, porque el valor del Oracle es que sus casos se deducen del BOE y no de la implementación
(`AGENTS.md` §5.2).

Qué hace, en este orden:

1. Localiza el ticket en cualquier fragmento del Planner (`docs/wave2_backlog/<ccaa>.json`,
   `docs/wave4_backlog/sociedades.json`, `docs/wave5_backlog/isd_donaciones.json`, …) con
   `scripts/backlog_fragments.py` y, si no está en ninguno, en la fusión del Integrador
   (`docs/WAVE2_BACKLOG.json`). El cruce es el mismo para un ticket autonómico y para uno estatal:
   corre los dos ficheros que declara el ticket (`test_file` del Coder y `oracle_test_file`).
2. Crea un directorio temporal con `mktemp -d` y dentro un `git worktree add --detach` sobre la
   base (`main` por defecto). **Nunca usa un fichero ni un directorio fijo de `/tmp`**: otros
   agentes trabajan en paralelo y se pisarían.
3. Fusiona sobre esa base las dos ramas: la del Coder (`--coder-branch`) y la del Oracle
   (`--oracle-branch`).
4. Comprueba que el fichero del Oracle empieza por el `> Using` del módulo del ticket y que todos
   sus `declaration scope` llevan el prefijo propio de la comunidad (`Test_<Comunidad>_`).
5. Comprueba las **fronteras de los umbrales y las clases de borde** del ticket con la lógica de
   `scripts/check_boundaries.py`, pero solo contra los ficheros de tests que declara ese ticket en
   el worktree fusionado. Si falta cualquiera de `u-0.01`, `u` o `u+0.01`, o la evidencia de una
   clase de borde (`-$…`, divisor 0, lista vacía/unitaria, fecha bisiesta), el cruce **no puede ser
   verde**: los huecos salen en el informe y la cola los devuelve al Coder o al Oracle en el
   reintento automático, en vez de que los descubra el Integrador a mano.
6. Ejecuta `clerk typecheck` (global) y `clerk test --backend ocaml|python|c` sobre el fichero del
   Oracle **y** sobre el del Coder. Un backend cuyo resumen trae `total == 0` es un error y deja el
   cruce en rojo: «cero fallos» sobre cero casos no acredita nada (ADR 007 §17).
7. Imprime un resumen —pasados y fallidos por backend y las aserciones fallidas— y **siempre**
   elimina el worktree y el directorio temporal, también cuando algo falla.

Uso:
    python3 scripts/cross_check_wave2.py <ticket_id> --coder-branch B1 --oracle-branch B2 [--json]

Código de salida: 1 si el ticket no existe, si el worktree o las fusiones fallan, si el fichero del
Oracle no cumple su contrato, si faltan fronteras o clases de borde del ticket, si algún backend
deja tests en rojo o no ejecuta ninguno, o si la limpieza no se puede completar.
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
from typing import Callable, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (hermano del script, no un paquete)
import check_boundaries  # noqa: E402  (hermano del script, no un paquete)
import orchestrate_wave2  # noqa: E402  (hermano del script, no un paquete)

ROOT = Path(__file__).resolve().parents[1]
# Raíz de herramientas: el checkout que aporta este script y `scripts/clerk_slot.sh`. Puede no ser el
# árbol de datos que se cruza (`root`), que es el `cwd` de `scripts/pipeline_api.py` (`P4`).
TOOLS_ROOT = ROOT
# Plaza de compilación compartida por toda la máquina (`flock`, 2 por defecto): ver el script. Se
# resuelve siempre desde `TOOLS_ROOT`, nunca desde el árbol de datos.
CLERK_SLOT = str(TOOLS_ROOT / "scripts" / "clerk_slot.sh")

BACKENDS = ("ocaml", "python", "c")
BASE_BRANCH = "main"
USING_RE = re.compile(r"^>\s*Using\s+([A-Za-z0-9_.]+)\s*$")
SCOPE_DECL_RE = re.compile(r"^declaration\s+scope\s+([A-Za-z0-9_.]+)\s*:", re.MULTILINE)
ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
# Una fila del cuadro de `clerk test`: el backend y sus cuatro cifras, con el marco del cuadro
# (`┃   Python   0   71   71   100 %`) delante y detrás.
SUMMARY_ROW_RE = re.compile(
    r"^[^\w\n]*([A-Za-z]+)[ \t]+(\d+)[ \t]+(\d+)[ \t]+(\d+)[ \t]+(\d+)[ \t]*%", re.MULTILINE
)
# Aserción fallida: `[ERROR] At fichero:línea:columna: mensaje`. La localización acaba en el
# último ':' de la línea, así que se toma con avidez.
FAILED_ASSERTION_RE = re.compile(
    r"^(?:\[ERROR\]\s*)?At\s+(?P<location>\S+):\s*(?P<message>\S.*?)\s*$", re.MULTILINE
)
MAX_FAILED_ASSERTIONS = 20


@dataclass(frozen=True)
class CommandResult:
    """Resultado de un comando: lo justo para decidir y reportar."""

    returncode: int
    stdout: str = ""
    stderr: str = ""

    @property
    def output(self) -> str:
        return ANSI_RE.sub("", f"{self.stdout}\n{self.stderr}")


Runner = Callable[[Sequence[str], Path], CommandResult]


def run_command(argv: Sequence[str], cwd: Path) -> CommandResult:
    """Ejecutor real: subprocess con `LD_LIBRARY_PATH` vacío (el devShell de Quod lo exige)."""
    environment = dict(os.environ)
    environment["LD_LIBRARY_PATH"] = ""
    completed = subprocess.run(
        list(argv), cwd=cwd, text=True, capture_output=True, env=environment, check=False
    )
    return CommandResult(completed.returncode, completed.stdout, completed.stderr)


def in_nix_shell(environ: dict | None = None) -> bool:
    """Si ya estamos dentro del devShell (`nix develop` exporta `IN_NIX_SHELL`)."""
    return bool((os.environ if environ is None else environ).get("IN_NIX_SHELL"))


def clerk_argv(*args: str, nix_shell: bool | None = None) -> list[str]:
    """`clerk …` dentro de su plaza de compilación, con o sin `nix develop --command` delante.

    Dentro del devShell (`IN_NIX_SHELL`, que es como lo invoca `quod-pipeline`, contrato 1.0 §2.1)
    un `nix develop --command` interior volvería a evaluar el flake por cada llamada: se omite. Fuera
    de él se conserva, que es el uso manual de siempre. Cada llamada toma y suelta su propia plaza
    de `clerk_slot.sh` (`P8`: sin envoltura exterior ni variable de reentrada).
    """
    inside = in_nix_shell() if nix_shell is None else nix_shell
    prefix = [] if inside else ["nix", "develop", "--command"]
    return [*prefix, CLERK_SLOT, "clerk", *args]


def executor(run: Runner | None) -> Runner:
    """El ejecutor pedido o el real. Se resuelve en cada llamada para poder inyectarlo en tests."""
    return run_command if run is None else run


# --------------------------------------------------------------------------------------------
# Ticket y contrato del fichero del Oracle
# --------------------------------------------------------------------------------------------


def resolve_ticket(root: Path, ticket_id: str) -> tuple[dict, dict]:
    """(ticket, backlog) del ticket de cualquier fragmento, o un error de negocio si no existe.

    El fragmento es la fuente de verdad, así que se busca primero ahí con el helper
    (`backlog_fragments.find_ticket`, que recorre todas las oleadas). Solo si el ticket no está en
    ningún fragmento se cae a `orchestrate_wave2.find_ticket`, que además lee la fusión del
    Integrador: hay tickets de la Oleada 2 registrados en `docs/WAVE2_BACKLOG.json` cuyo fragmento
    ya no los repite.
    """
    found = backlog_fragments.find_ticket(root, ticket_id)
    if found is not None:
        ticket, data, path = found
        return ticket, orchestrate_wave2.wrap_backlog(data, path.relative_to(root).as_posix())
    found = orchestrate_wave2.find_ticket(root, ticket_id)
    if found is None:
        raise LookupError(
            f"Ticket no encontrado: {ticket_id} (el Planner tiene que escribirlo en su fragmento "
            "de docs/wave2_backlog/<ccaa>.json o de docs/wave4_backlog/, docs/wave5_backlog/ …)"
        )
    return found


def own_markers(ticket_id: str, module_name: str) -> tuple[str, ...]:
    """Marcas que identifican a un ticket en el nombre de sus scopes de test.

    Vale el token de su comunidad (`Galicia`), el nombre de su módulo (`Galicia_scale`) o su
    identificador sin guiones (`W2GA01`). El typecheck es del proyecto entero y comparte espacio de
    nombres: un scope de test sin marca propia es el que acaba chocando con el de otro ticket.
    """
    markers = (module_name.split("_")[0], module_name, ticket_id.replace("-", ""))
    return tuple(dict.fromkeys(marker for marker in markers if marker))


def oracle_contract_problems(text: str, ticket_id: str, module_name: str) -> list[str]:
    """El fichero del Oracle empieza por su `> Using` y sus scopes llevan marca propia del ticket."""
    problems: list[str] = []
    first = next((line.strip() for line in text.splitlines() if line.strip()), "")
    if first != f"> Using {module_name}":
        problems.append(
            f"el fichero del Oracle no empieza por `> Using {module_name}` (empieza por `{first}`)"
        )

    markers = own_markers(ticket_id, module_name)
    scopes = SCOPE_DECL_RE.findall(text)
    if not scopes:
        problems.append("el fichero del Oracle no declara ningún `declaration scope` (`Test_…`)")
    for scope in scopes:
        if not any(marker in scope for marker in markers):
            problems.append(
                f"el scope '{scope}' del Oracle no lleva ninguna marca propia del ticket "
                f"({', '.join(markers)}): los nombres repetidos entre tickets rompen el "
                "typecheck global"
            )
    return problems


# --------------------------------------------------------------------------------------------
# Fronteras de los umbrales y clases de borde del ticket (`check_boundaries.py`)
# --------------------------------------------------------------------------------------------


def _boundary_problems(root: Path, ticket_id: str, ticket: dict) -> list[str]:
    """Huecos de fronteras y de clases de borde de los ficheros que declara el ticket.

    Reutiliza `scripts/check_boundaries.py` en vez de reimplementar las reglas: los tres puntos de
    cada umbral (`u-0.01`, `u`, `u+0.01`, con los importes normalizados a céntimos) y la evidencia
    de cada clase de borde (`negative_money`, `zero_divisor`, `empty_and_singleton_list`,
    `boundary_dates`). Aquí **los avisos también bloquean**: el cruce es la última puerta antes de
    que el ticket llegue al Integrador, y una frontera que falta es exactamente lo que obligaba a
    parar la integración a mano.
    """
    errors: list[str] = []
    warnings: list[str] = []
    if check_boundaries.money_thresholds(ticket):
        check_boundaries.check_money_boundaries(ticket, ticket_id, root, warnings)
    if ticket.get("edge_classes") or ticket.get("edge_classes_strict"):
        check_boundaries.check_edge_classes(ticket, ticket_id, root, errors, warnings)
    return warnings + errors


def boundary_gaps(root: Path, ticket_id: str, ticket: dict) -> dict:
    """Fronteras y clases de borde del ticket en el worktree fusionado.

    Devuelve ``{"problems": [...], "per_role": {"coder": [...], "oracle": [...]}}``:

    - `problems`: los huecos del conjunto de ficheros declarados, que es lo que compara
      `check_boundaries.py` a nivel de repo. Es lo que decide si el cruce puede ser verde.
    - `per_role`: los mismos huecos atribuidos al fichero de cada rol, para que la cola devuelva a
      cada agente **su** hueco en el reintento automático sin mezclar material del otro.

    Solo se miran los ficheros de este ticket: el resto del repo puede estar incompleto (otros
    tickets sin integrar) sin que eso ensucie el veredicto. En el conjunto entra el fichero del
    Oracle aunque el backlog solo declare `test_file`, porque en el cruce las dos entregas cuentan.
    """
    oracle_rel = str(ticket.get("oracle_test_file") or "").strip()
    union = dict(ticket)
    union["test_files"] = [
        name
        for name in dict.fromkeys([*check_boundaries.ticket_test_files(ticket), oracle_rel])
        if name
    ]

    per_role: dict[str, list[str]] = {}
    for role, key in (("coder", "test_file"), ("oracle", "oracle_test_file")):
        rel = str(ticket.get(key) or "").strip()
        if not rel:
            per_role[role] = []
            continue
        scoped = dict(ticket)
        scoped["test_file"] = rel
        scoped["test_files"] = [rel]
        per_role[role] = _boundary_problems(root, ticket_id, scoped)
    return {"problems": _boundary_problems(root, ticket_id, union), "per_role": per_role}


# --------------------------------------------------------------------------------------------
# Parseo de `clerk`
# --------------------------------------------------------------------------------------------


def parse_test_output(output: str) -> dict:
    """Cifras de `clerk test`: pasados/fallidos por backend y las aserciones que fallaron."""
    text = ANSI_RE.sub("", output)
    backends: dict[str, dict] = {}
    for match in SUMMARY_ROW_RE.finditer(text):
        name = match.group(1).lower()
        failed, passed, total, ratio = (int(match.group(n)) for n in (2, 3, 4, 5))
        backends[name] = {
            "failed": failed,
            "passed": passed,
            "total": total,
            "ratio": f"{ratio} %",
            "status": "ok" if failed == 0 else "fail",
        }

    assertions: list[dict] = []
    for match in FAILED_ASSERTION_RE.finditer(text):
        assertions.append(
            {"location": match.group("location"), "message": match.group("message")}
        )
        if len(assertions) >= MAX_FAILED_ASSERTIONS:
            break

    if not backends:
        status = "error"
    elif any(entry["failed"] for entry in backends.values()):
        status = "fail"
    else:
        status = "ok"
    return {"status": status, "backends": backends, "failed_assertions": assertions}


def backend_result(output: str, backend: str) -> dict:
    """Cifras del backend pedido en una salida de `clerk test`, con sus aserciones fallidas.

    Un resumen con `total == 0` no es un backend en verde: «cero fallos» sobre cero casos
    ejecutados no acredita nada (ADR 007 §17), así que se marca como `error` y el cruce no puede
    quedar verde.
    """
    parsed = parse_test_output(output)
    row = dict(
        parsed["backends"].get(
            backend,
            {"passed": 0, "failed": 0, "total": 0, "ratio": "—", "status": "error"},
        )
    )
    if parsed["status"] == "error" or not row["total"]:
        row["status"] = "error"
    row["failed_assertions"] = parsed["failed_assertions"]
    return row


def typecheck_status(result: CommandResult, *, error_limit: int | None = 8) -> dict:
    """Resultado de `clerk typecheck`: estado, código de salida y la cola del mensaje."""
    tail = [line.strip() for line in result.output.splitlines() if line.strip()][-6:]
    report = {
        "status": "ok" if result.returncode == 0 else "fail",
        "exit_code": result.returncode,
        "tail": tail,
    }
    if result.returncode != 0:
        # La cola cruda de `clerk` son los bordes de la caja (`│ ‾‾‾‾`), no el error: el mensaje
        # útil (`fichero:posición: frase`) se extrae de la salida completa, como hace el cableado.
        import wire_wave2  # noqa: PLC0415  (import perezoso: evita ciclos al cargar el script)

        report["errors"] = [
            line for line in wire_wave2.clerk_errors(ANSI_RE.sub("", result.output), error_limit).splitlines() if line.strip()
        ]
    return report


def summarise_failures(report: dict) -> list[str]:
    """Una línea por aserción fallida, con el rol, el backend y su localización."""
    lines: list[str] = []
    for role, per_backend in report["files"].items():
        for backend, data in per_backend.items():
            for assertion in data.get("failed_assertions", []):
                lines.append(
                    f"{role} · {backend} · {assertion['location']}: {assertion['message']}"
                )
    return lines


# --------------------------------------------------------------------------------------------
# Worktree temporal
# --------------------------------------------------------------------------------------------


@dataclass
class Worktree:
    """Worktree desechable: el directorio de `mktemp -d` y la ruta del worktree dentro de él."""

    temp_dir: Path | None = None
    path: Path | None = None
    created: bool = False
    removed: bool = False
    problems: list[str] = field(default_factory=list)


def create_worktree(root: Path, base: str, run: Runner | None = None) -> Worktree:
    """`mktemp -d` + `git worktree add --detach` sobre la base del cruce."""
    run = executor(run)
    worktree = Worktree()
    temp = run(["mktemp", "-d"], root)
    location = temp.stdout.strip().splitlines()[:1]
    if temp.returncode != 0 or not location or not location[0]:
        worktree.problems.append(
            f"no se pudo crear el directorio temporal con `mktemp -d`: {temp.output.strip()}"
        )
        return worktree
    worktree.temp_dir = Path(location[0])
    worktree.path = worktree.temp_dir / "worktree"

    added = run(["git", "worktree", "add", "--detach", str(worktree.path), base], root)
    if added.returncode != 0:
        worktree.problems.append(
            f"`git worktree add --detach {worktree.path} {base}` falló: {added.output.strip()}"
        )
        return worktree
    worktree.created = True
    return worktree


def merge_branch(root: Path, worktree: Path, branch: str, run: Runner | None = None) -> str:
    """Fusiona una rama sobre la base del worktree. Devuelve el error, o `""` si fue bien."""
    run = executor(run)
    merged = run(["git", "merge", "--no-ff", "--no-edit", branch], worktree)
    if merged.returncode == 0:
        return ""
    run(["git", "merge", "--abort"], worktree)
    return f"la fusión de la rama '{branch}' falló: {merged.output.strip()}"


def cleanup_worktree(
    root: Path, worktree: Worktree, run: Runner | None = None, *, prune: bool = True
) -> None:
    """Elimina el worktree y el temporal. Se llama siempre, también si el cruce falla.

    Con `prune=False` (lo pide `scripts/pipeline_api.py gate cross-check`) un `remove` fallido no
    dispara `git worktree prune`: bajo `quod-pipeline` el repositorio comparte worktrees con otros
    agentes y la poda es decisión del pipeline, no de una puerta.
    """
    run = executor(run)
    if worktree.created and worktree.path is not None:
        removed = run(["git", "worktree", "remove", "--force", str(worktree.path)], root)
        worktree.removed = removed.returncode == 0 and not worktree.path.exists()
        if removed.returncode != 0:
            # Un `git worktree remove` fallido dejaría basura registrada: se poda y se borra a mano
            # (salvo bajo `pipeline_api.py`, que no poda worktrees ajenos).
            if prune:
                run(["git", "worktree", "prune"], root)
            worktree.problems.append(
                f"`git worktree remove --force` falló: {removed.output.strip()}"
            )
    if worktree.temp_dir is not None:
        shutil.rmtree(worktree.temp_dir, ignore_errors=True)


# --------------------------------------------------------------------------------------------
# Cruce
# --------------------------------------------------------------------------------------------


def cross_check(
    root: Path,
    ticket_id: str,
    coder_branch: str,
    oracle_branch: str,
    *,
    base: str = BASE_BRANCH,
    backends: Sequence[str] = BACKENDS,
    run: Runner | None = None,
    prune: bool = True,
    nix_shell: bool | None = None,
) -> dict:
    """Cruce completo. Devuelve el informe; nunca deja el worktree temporal detrás.

    `root` es el árbol de datos (el repositorio cuyas ramas se cruzan); `CLERK_SLOT` sale siempre de
    la raíz de herramientas. `prune=False` y `nix_shell` los fija `pipeline_api.py` (`B2`, `P8`).
    """
    run = executor(run)
    ticket, _backlog = resolve_ticket(root, ticket_id)
    module = str(ticket.get("module_name") or "")
    oracle_file = str(ticket.get("oracle_test_file") or "")
    coder_file = str(ticket.get("test_file") or "")
    report: dict = {
        "ticket": ticket_id,
        "module": module,
        "base": base,
        "branches": {"coder": coder_branch, "oracle": oracle_branch},
        "files": {"oracle": {}, "coder": {}},
        "oracle_file": oracle_file,
        "coder_file": coder_file,
        "typecheck": None,
        "contract_problems": [],
        "boundaries": {"problems": [], "per_role": {}},
        "problems": [],
        "worktree": {"created": False, "removed": False},
        "ok": False,
    }

    for label, branch in (("coder", coder_branch), ("oracle", oracle_branch)):
        if not branch.strip():
            report["problems"].append(f"falta la rama del {label} (`--{label}-branch`)")
    for label, rel in (("oracle", oracle_file), ("coder", coder_file)):
        if not rel.strip():
            report["problems"].append(f"el ticket no declara el fichero de tests del {label}")
    if report["problems"]:
        return report

    worktree = create_worktree(root, base, run)
    try:
        report["worktree"]["created"] = worktree.created
        if worktree.problems:
            report["problems"].extend(worktree.problems)
            return report
        assert worktree.path is not None

        for label, branch in (("coder", coder_branch), ("oracle", oracle_branch)):
            error = merge_branch(root, worktree.path, branch, run)
            if error:
                report["problems"].append(error)
                return report

        oracle_path = worktree.path / oracle_file
        if not oracle_path.is_file():
            report["problems"].append(
                f"la rama del Oracle no aporta el fichero declarado '{oracle_file}'"
            )
            return report
        report["contract_problems"] = oracle_contract_problems(
            oracle_path.read_text(encoding="utf-8"), ticket_id, module
        )
        # Puerta de fronteras: un umbral sin sus tres puntos o una clase de borde sin evidencia
        # deja el cruce en rojo con los huecos exactos, que es lo que la cola devuelve al rol.
        report["boundaries"] = boundary_gaps(worktree.path, ticket_id, ticket)

        report["typecheck"] = typecheck_status(
            run(clerk_argv("typecheck", nix_shell=nix_shell), worktree.path)
        )
        if report["typecheck"]["status"] != "ok":
            # Sin typecheck no hay nada que ejecutar: se informa y no se pierde el resumen.
            return report

        for role, rel in (("oracle", oracle_file), ("coder", coder_file)):
            for backend in backends:
                result = run(
                    clerk_argv("test", "--backend", backend, "--color=never", rel, nix_shell=nix_shell),
                    worktree.path,
                )
                report["files"][role][backend] = backend_result(result.output, backend)
                if not report["files"][role][backend]["total"]:
                    # Un backend sin casos es un error, no un backend en verde: es el fallo de
                    # W2-CB-05, cuyos 35 casos marcados con `##[test]` no ejecutaban ninguno.
                    report["problems"].append(
                        f"{role} · {backend}: `clerk test` informa de 0 tests sobre {rel}, así que "
                        "ese backend no ejecuta ningún caso y no acredita nada (ADR 007 §17: el "
                        "fichero tiene que marcar sus casos con `#[test]` dentro de un bloque "
                        "`catala`)"
                    )
    finally:
        cleanup_worktree(root, worktree, run, prune=prune)
        report["worktree"]["removed"] = worktree.removed
        report["problems"].extend(worktree.problems)

    report["ok"] = (
        not report["problems"]
        and not report["contract_problems"]
        and not (report["boundaries"] or {}).get("problems")
        and (report["typecheck"] or {}).get("status") == "ok"
        and all(
            data.get("status") == "ok"
            for per_backend in report["files"].values()
            for data in per_backend.values()
        )
        and all(report["files"].values())
    )
    return report


# --------------------------------------------------------------------------------------------
# Presentación
# --------------------------------------------------------------------------------------------


def render_report(report: dict) -> str:
    """Resumen legible: ramas, contrato del Oracle, typecheck y cifras por backend."""
    lines = [
        f"=== cross-check {report['ticket']} · {report['module']} ===",
        f"Ramas: coder={report['branches']['coder']} · oracle={report['branches']['oracle']} · base={report['base']}",
        f"Worktree temporal: {'creado' if report['worktree']['created'] else 'no creado'} · "
        f"{'eliminado' if report['worktree']['removed'] else 'NO eliminado'}",
        f"Fichero del Oracle: {report['oracle_file']}",
    ]
    if report["contract_problems"]:
        lines.append("Contrato del fichero del Oracle: INCUMPLIDO")
        lines.extend(f"  - {problem}" for problem in report["contract_problems"])
    else:
        lines.append("Contrato del fichero del Oracle: OK")

    boundaries = report.get("boundaries") or {}
    if boundaries.get("problems"):
        lines.append(f"Fronteras y clases de borde: {len(boundaries['problems'])} hueco(s)")
        lines.extend(f"  - {problem}" for problem in boundaries["problems"])
    else:
        lines.append("Fronteras y clases de borde: OK")

    typecheck = report["typecheck"] or {}
    lines.append(f"clerk typecheck: {typecheck.get('status', 'no ejecutado').upper()}")
    for line in (typecheck.get("tail") or []) if typecheck.get("status") == "fail" else []:
        lines.append(f"  {line}")

    for role, label in (("oracle", "Oracle"), ("coder", "Coder ")):
        per_backend = report["files"][role]
        if not per_backend:
            lines.append(f"{label}: sin ejecutar")
            continue
        for backend, data in per_backend.items():
            lines.append(
                f"{label} · {backend}: {data['passed']} pasados, {data['failed']} fallidos "
                f"({data['total']} tests, {data.get('ratio', '?')}) [{data['status']}]"
            )

    failures = summarise_failures(report)
    if failures:
        lines.append("Aserciones fallidas:")
        lines.extend(f"  - {failure}" for failure in failures)
    else:
        lines.append("Aserciones fallidas: ninguna")

    for problem in report["problems"]:
        lines.append(f"ERROR: {problem}")
    lines.append("Resultado: CRUCE EN VERDE" if report["ok"] else "Resultado: CRUCE EN ROJO")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cruce ciego Coder × Oracle de la Oleada 2")
    parser.add_argument(
        "--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)"
    )
    parser.add_argument("ticket_id", help="Ticket del fragmento (p. ej. W2-GA-01)")
    parser.add_argument("--coder-branch", required=True, help="Rama del Coder que se fusiona")
    parser.add_argument("--oracle-branch", required=True, help="Rama del Oracle que se fusiona")
    parser.add_argument("--base", default=BASE_BRANCH, help=f"Base del cruce (por defecto {BASE_BRANCH})")
    parser.add_argument(
        "--backends",
        default=",".join(BACKENDS),
        help=f"Backends de `clerk test`, separados por comas (por defecto {','.join(BACKENDS)})",
    )
    parser.add_argument("--json", action="store_true", help="imprime el informe como JSON")
    args = parser.parse_args(argv)

    backends = [backend.strip() for backend in args.backends.split(",") if backend.strip()]
    unknown = [backend for backend in backends if backend not in BACKENDS]
    if unknown:
        print(
            f"Backend desconocido: {', '.join(unknown)}. Los válidos son: {', '.join(BACKENDS)}",
            file=sys.stderr,
        )
        return 1

    try:
        report = cross_check(
            args.root, args.ticket_id, args.coder_branch, args.oracle_branch,
            base=args.base, backends=backends,
        )
    except LookupError as error:
        print(str(error), file=sys.stderr)
        return 1

    report["ok"] = report["ok"] and report["worktree"]["removed"]
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(render_report(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
