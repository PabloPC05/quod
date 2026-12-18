#!/usr/bin/env python3
"""Demonio de cola continua de la Oleada 2B (`docs/PLAN.md` §Oleada 2, mejoras del flujo, punto 2).

En la 2A el Integrador lanzaba a mano tandas de dos agentes por ticket y esperaba a que cerraran.
Con 13 comunidades en la 2B eso deja la flota parada entre tanda y tanda. Este script mantiene la
cola llena: descubre los tickets pendientes de `docs/wave2_backlog/*.json`, resuelve su DAG de
`depends_on`, lanza `Coder` y `Oracle` de cada ticket en paralelo y en worktrees aislados, corre el
cruce ciego (`verify-scope` + `scripts/cross_check_wave2.py`) y reintenta con el *feedback* acotado
hasta que el ticket cruza, o lo escala a Opus.

Reglas que este script **no** puede saltarse (son las de `AGENTS.md` §5):

1. **El Oracle nunca ve el código del Coder.** Su prompt lo construye
   `orchestrate_wave2.py prompt-oracle`, que solo lleva la spec congelada y el texto fijado; el
   *feedback* de reintento pasa por `oracle_feedback()`, que solo puede citar el fichero del Oracle,
   su contrato y sus propias aserciones, y por `assert_oracle_isolation()`, que **aborta** el envío
   si aparece la ruta del Coder, la de sus tests, su rama o un diff.
2. **Sin `catala-metadata` congelada no se arranca nada.** El ticket que no la tiene queda
   `NOT_FROZEN` y solo lo puede desbloquear el Planner.
3. **Un ticket son 1 a 3 artículos** y la puerta de archivos por rol es `verify-scope`: un agente
   que se sale de su módulo no pasa el cruce.

Velocidad: el punto donde se gana o se pierde la tanda son las llamadas al modelo y la evaluación
del devShell. `--thinking-policy adaptive` baja el razonamiento a `low` en el primer intento de las
deducciones estándar y lo deja en `high` donde hay cálculo fino (escalas, mínimos, topes y cierres)
o en cuanto un ticket reintenta; `--cache-nix-env` evalúa el devShell **una vez** con
`nix print-dev-env` y reutiliza su entorno en cada `verify-scope` y cada `cross_check_wave2.py`.

Reparto entre máquinas (`--ccaa` / `--exclude-ccaa`): la Oleada 2B se puede partir entre
`dev-machine` (x86_64-linux) y Luffy (aarch64-darwin, macOS nativo). Cada comunidad la lleva
exactamente una máquina; los comandos están en `docs/LUFFY.md`. Un slug que no esté en
`docs/wave2_backlog/*.json` o un solape entre las dos listas es un error de argumentos (código 2).
Las opciones van **después** del subcomando (`status --ccaa …`).

Limpieza de worktrees (`--cleanup-worktrees` / `--no-cleanup-worktrees`): por defecto se activa con
`--auto-merge`. Al integrar un ticket en la base se borran los worktrees de los dos roles con
`git worktree remove --force` y sus ramas temporales con `git branch -d` (nunca `-D`: si la rama no
está fusionada, se queda y el ticket lo dice). Quince tickets con dos worktrees cada uno llenan el
disco libre de `dev-machine` (~29 GB). Un ticket escalado (`ESCALATE_OPUS`) o con la fusión fallida
**conserva** sus worktrees: son la única forma de inspeccionarlo.

Estados de un ticket (`_target/wave2_queue_state.json`, reanudable tras un corte):

| Estado | Significado |
| :--- | :--- |
| `INTEGRATED` | Ya está en `docs/WAVE2_BACKLOG.json` y su módulo tiene código efectivo. |
| `PENDING` | Pendiente y bloqueado por `depends_on` o por el cierre de su comunidad. |
| `NOT_FROZEN` | Al Planner le falta congelar la `catala-metadata` del ticket. |
| `NOT_LAUNCHABLE` | El ticket declara `launch: false` o su contrato (o un scope) está bloqueado: no se lanza hasta que la revisión lo levante (ADR 038 §17.10). |
| `READY` | Se puede lanzar: sus dependencias están integradas. |
| `RUNNING` / `CROSS_CHECKING` | En vuelo. Un corte los devuelve a `READY` al reanudar. |
| `READY_TO_MERGE` | Cruzó al 100 % y `collect_reports` no pide ADR. |
| `MERGED` | Integrado en la rama base (solo con `--auto-merge`). |
| `ESCALATE_OPUS` | Discrepancia persistente tras `--max-retries` o un `needs_adr`. |

Reanudar no relanza lo que ya está entregado: antes de cada `t3 thread start` se mira git
(`git rev-list --count <base>..wave2/<id>/<rol>`). Si los dos roles tienen commits se va directo a
`verify-scope` y al cruce; si solo uno, arranca únicamente el que falta. Una rama que existe con 0 commits
por delante de la base es el worktree huérfano de un arranque roto: se retira si está limpio y el
lanzamiento usa el siguiente sufijo `-rN` libre, para que `t3 thread start --branch` nunca choque
con una rama preexistente y el ticket no escale en falso.

Modo demonio (`--watch`, Oleada 2C): sin `--watch` el proceso termina en cuanto no queda nada
lanzable *en ese instante*, así que un ticket bloqueado por `depends_on` espera a que un humano
vuelva a arrancar la cola. Con `--watch` el demonio no se va: si en el alcance seleccionado
(`--ccaa`, `--exclude-ccaa`, `--tickets`) queda algún ticket que no está en `DONE_STATUSES`, duerme
`--watch-interval` segundos, recarga el estado de disco y vuelve a descubrir el backlog, de modo que
un ticket que se desbloquea porque se integró su dependencia, porque el Planner congeló su
`catala-metadata` (ADR subido por Opus) o porque un `ESCALATE_OPUS` se resolvió a mano arranca solo,
sin intervención humana. Sale limpio cuando todo el alcance está integrado o cuando se agota
`max_watch_cycles` (solo en tests: en producción es infinito). `--watch-fetch` hace además un
`git fetch origin` de solo lectura en cada ciclo de espera (no toca el árbol de trabajo).

Respaldo por lotes (`--auto-push-every N`): con `--auto-merge` e `N > 0`, cada `N` fusiones
exitosas —y al cerrar la ronda si quedan fusiones sin empujar— se ejecuta `git push origin <base>`
bajo el mismo `flock` de integración. Un `git push` que falla (sin red, sin credenciales) queda como
aviso en el log: no aborta la cola, no escala ningún ticket y se reintenta en el lote siguiente.

Uso:
    python3 scripts/run_wave2_queue.py --dry-run          # plan de cola, no lanza nada
    python3 scripts/run_wave2_queue.py status             # estado persistente
    python3 scripts/run_wave2_queue.py run --confirm      # lanza la flota (12 agentes)
    python3 scripts/run_wave2_queue.py --thinking-policy adaptive --cache-nix-env \
        run --confirm                                     # valores por defecto de la 2B
    python3 scripts/run_wave2_queue.py --base feat/wave2c-luffy --max-workers 12 \
        run --confirm --ccaa gipuzkoa alava --watch --watch-interval 45 --auto-merge \
        --cleanup-worktrees --auto-push-every 6           # demonio de la 2C en `luffy`

Scheduler de tareas (`tasks`, Oleada 2C en `dev-machine`): el modo por tickets conserva su
semántica (`--max-workers 18` = 9 tickets de Coder + Oracle). `tasks` cuenta **agentes**:
`tasks run --confirm --watch --max-workers 9` mantiene 9 agentes vivos, cada rol es una tarea
propia, sin barreras de lote, con un pool de 14 worktrees persistentes y un `merge_worker`
secuencial. Todo está en `scripts/wave2c_scheduler.py` y en `docs/WAVE2C_DUAL_OPUS.md` §4 bis:

    python3 scripts/run_wave2_queue.py tasks pool init       # una vez: pool + `t3 project add`
    python3 scripts/run_wave2_queue.py tasks add --planner navarra
    python3 scripts/run_wave2_queue.py tasks run --confirm --watch --max-workers 9
    python3 scripts/run_wave2_queue.py tasks status          # = _target/wave2c_status.json
    python3 scripts/run_wave2_queue.py tasks approve F0-navarra:planner

Los flags de la máquina (`--root`, `--base`, `--max-workers`, `--thinking-policy`,
`--cache-nix-env`, `--state`) van **antes** del subcomando; los del alcance y del demonio
(`--ccaa`, `--exclude-ccaa`, `--tickets`, `--watch…`, `--auto-merge`, `--auto-push-every`) van
después, en `run`.

Código de salida: 1 si el plan no se puede construir (backlog ilegible, DAG con ciclo) o si algún
ticket queda escalado tras `run`; 2 si los argumentos no son válidos o falta `--confirm`.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait as wait_futures
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Iterable, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (fragmentos de todas las oleadas)
import check_repo  # noqa: E402  (hermano del script, no un paquete)
import collect_reports  # noqa: E402
import orchestrate_wave2  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]

# Estado y artefactos del demonio: `_target/` está en `.gitignore`, así que un corte no ensucia la
# rama y la reanudación no depende de nada versionado.
TARGET_DIR = Path("_target")
STATE_FILE = TARGET_DIR / "wave2_queue_state.json"
LOCK_FILE = TARGET_DIR / "wave2_queue.lock"
ESCALATION_DIR = TARGET_DIR / "wave2_escalations"
STATE_VERSION = 1

BACKLOG_FRAGMENT_DIR = Path("docs") / "wave2_backlog"
AGGREGATED_BACKLOG = Path("docs") / "WAVE2_BACKLOG.json"

DEFAULT_MAX_WORKERS = 12
MAX_WORKERS_LIMIT = 20
DEFAULT_MAX_RETRIES = 2
BASE_BRANCH = "main"

# Modo demonio (`--watch`): sin él la cola termina en cuanto no queda nada lanzable en ese instante.
# 45 s es el ciclo de espera por defecto: ni tan corto que el log se llene de ciclos vacíos ni tan
# largo que un ticket recién desbloqueado espere minutos a que lo vea el demonio.
DEFAULT_WATCH_INTERVAL = 45.0

# Respaldo por lotes de la base (`--auto-push-every`): 0 lo desactiva (comportamiento de la 2B).
DEFAULT_AUTO_PUSH_EVERY = 0

# Rama de cada rol (`wave2/<ticket>/coder|oracle`). Un relanzamiento se apoya en la anterior y usa
# el sufijo `-r<attempt>`; una rama huérfana de un arranque roto obliga a buscar un sufijo libre.
BRANCH_PREFIX = "wave2"
REUSE_SUFFIX_LIMIT = 9

# Un ticket lanza dos agentes en paralelo (Coder y Oracle), así que el semáforo cuenta **agentes**,
# no tickets: con `--max-workers 12` vuelan 6 tickets y 12 agentes.
AGENTS_PER_TICKET = 2

# Runner por defecto: el de `dev-machine` (T3 Code con el registro ACP de Mistral Vibe).
T3_PROVIDER = "acpRegistry_mistral_vibe"
T3_MODEL = "deepseek-v4-1-flash-1017"
T3_EFFORT_OPTION = "thinking"

# *Backoff* exponencial ante 429 / rate-limit / timeout del proveedor.
DEFAULT_BACKOFF_BASE = 30.0
DEFAULT_MAX_BACKOFF = 600.0
DEFAULT_BACKOFF_RETRIES = 5
# Solo estos fallos se reintentan con *backoff*: un agente que termina mal (compilación, aserciones)
# se resuelve por el bucle del cruce, no repitiendo el mismo lanzamiento.
RETRYABLE_KINDS = ("rate_limit", "timeout")
RATE_LIMIT_RE = re.compile(
    r"\b429\b|rate[\s_-]?limit|too many requests|quota|overloaded|capacity",
    re.IGNORECASE,
)
TIMEOUT_RE = re.compile(r"timed?[\s_-]?out|timeout|ETIMEDOUT|deadline exceeded", re.IGNORECASE)

# Política de `thinking` del modelo (`--option thinking=…`). `t3 thread start --help` lo pasa como
# opción del modelo y el registro ACP de Mistral Vibe declara `thinking` con `off|low|high|max`
# (por defecto `high` para `deepseek-v4-1-flash-1017`). Bajarlo a `low` casi duplica la velocidad
# por turno; subirlo a `high` es lo que necesita el cálculo de una escala o un cierre.
THINKING_POLICIES = ("adaptive", "high", "low")
DEFAULT_THINKING_POLICY = "adaptive"
THINKING_FAST = "low"
THINKING_CAREFUL = "high"
# Módulos donde `low` no es negociable: escalas, mínimos, cierres y topes de deducciones.
THINKING_CAREFUL_MARKERS = (
    "_scale",
    "_gross_tax",
    "_minimum",
    "_tax_liability",
    "_settlement",
    "_deduction_limits",
)

# Variables del devShell que se propagan a los subprocesos de verificación cuando el entorno se
# pre-calienta con `nix print-dev-env` (el resto es ruido y puede confundir a `clerk`).
NIX_ENV_VARS = (
    "PATH",
    "HOST_PATH",
    "IN_NIX_SHELL",
    "OCAMLPATH",
    "OCAMLFIND_DESTDIR",
    "NIX_PATH",
    "PKG_CONFIG_PATH",
    "CMAKE_PREFIX_PATH",
    "PYTHONPATH",
    "LIBRARY_PATH",
    "CPATH",
    "C_INCLUDE_PATH",
    "LOCALE_ARCHIVE",
    "TZDIR",
    "SSL_CERT_FILE",
    "NIX_SSL_CERT_FILE",
    "NIX_CC",
    "VIRTUAL_ENV",
)
NIX_BIN_DIR = TARGET_DIR / "nix-bin"

# Estados en los que el ticket ya no ocupa cola: su módulo existe (o va a existir) en la base.
DONE_STATUSES = ("MERGED", "READY_TO_MERGE")
# Estados de los que se reanuda: un corte a mitad deja el ticket en vuelo y hay que relanzarlo.
INTERRUPTED_STATUSES = ("RUNNING", "CROSS_CHECKING")


def utc_now() -> str:
    """Marca de tiempo del estado, siempre en UTC y ordenable como texto."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# --------------------------------------------------------------------------------------------
# Ejecución de comandos (inyectable en tests, como en `cross_check_wave2.py`)
# --------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class CommandResult:
    """Resultado de un comando: lo justo para decidir y reportar."""

    returncode: int
    stdout: str = ""
    stderr: str = ""

    @property
    def output(self) -> str:
        return f"{self.stdout}\n{self.stderr}"


# `stdin` es el prompt del agente: `t3 thread start|send` lo lee de la entrada estándar con `-`.
Run = Callable[..., CommandResult]


def run_command(
    argv: Sequence[str],
    cwd: Path,
    stdin: str | None = None,
    env: dict[str, str] | None = None,
) -> CommandResult:
    """Ejecutor real. `LD_LIBRARY_PATH` vacío porque el devShell de Quod lo exige.

    `env` es el entorno pre-calentado del devShell (`NixEnvironment.environ()`): se superpone al
    del proceso para que el subproceso no tenga que volver a evaluar el flake.
    """
    environment = dict(os.environ)
    if env:
        environment.update({key: str(value) for key, value in env.items()})
    environment["LD_LIBRARY_PATH"] = ""
    completed = subprocess.run(
        list(argv),
        cwd=cwd,
        text=True,
        input=stdin,
        capture_output=True,
        env=environment,
        check=False,
    )
    return CommandResult(completed.returncode, completed.stdout, completed.stderr)


def executor(run: Run | None) -> Run:
    """El ejecutor pedido o el real."""
    return run_command if run is None else run


def python_script(argv: Sequence[str]) -> list[str]:
    """Comando de un script del repo con el intérprete que está corriendo este proceso."""
    return [sys.executable, *argv]



# --------------------------------------------------------------------------------------------
# DevShell pre-calentado (para no evaluar el flake de Nix en cada cruce)
# --------------------------------------------------------------------------------------------


def nix_variable_value(entry: object) -> str:
    """Valor de una variable de `nix print-dev-env --json`.

    El formato real de Nix (`{'bashFunctions': …, 'variables': {'PATH': {'type': 'exported',
    'value': [...o 'cadena'…]}}}`) envuelve cada variable en `{type, value}` y las rutas vienen
    como lista; versiones antiguas devuelven un objeto plano de cadenas. Se aceptan las dos formas.
    """
    if isinstance(entry, dict):
        entry = entry.get("value")
    if isinstance(entry, list):
        return ":".join(str(item) for item in entry if str(item))
    return "" if entry is None else str(entry)


@dataclass
class NixEnvironment:
    """DevShell evaluado una sola vez, para reutilizarlo en cada verificación.

    `scripts/cross_check_wave2.py` llama a `nix develop --command clerk …` por cada backend y por
    cada fichero: con 12 agentes eso son decenas de evaluaciones del flake por minuto. Aquí se
    evalúa **una vez** con `nix print-dev-env --json`, se guardan las variables del devShell y se
    deja un `nix` de guardia en `_target/nix-bin/` que reenvía `nix develop --command X` a `X` con
    ese entorno ya resuelto. Cualquier otro uso de `nix` se delega al binario real, y si
    `print-dev-env` falla se sigue con el `nix develop` de siempre (fallback limpio).

    Detalle que costó siete tickets escalados en falso: `nix print-dev-env --json` devuelve el
    entorno **antes** de ejecutar el `shellHook` de `flake.nix`. Su `PATH` no lleva
    `${packages.catala-ocamlc}/bin`, o sea el `ocamlc` envuelto que expone `zarith`; sin él,
    `clerk test` falla en los tres backends con «0 fallidos de 0 (—)» y el cruce ciego culpa al
    agente. Por eso el `PATH` se toma de `nix develop --command printenv PATH`, que sí pasa por el
    hook, y si esa consulta falla **no se cachea**: servir un `PATH` sin `catala-ocamlc` es peor que
    ir despacio con `nix develop` en cada cruce.
    """

    root: Path = ROOT
    enabled: bool = True
    variables: dict[str, str] = field(default_factory=dict)
    problems: list[str] = field(default_factory=list)
    ready: bool = False
    nix_binary: str = ""
    shim_dir: Path | None = None

    def prepare(
        self, run: "Run | None" = None, which: Callable[[str], str | None] | None = None
    ) -> bool:
        """Evalúa el devShell y deja el `nix` de guardia. Devuelve si el caché quedó listo.

        `which` se resuelve en la llamada (y no como valor por defecto) para que un test pueda
        parchear `shutil.which` y no dependa de si la máquina tiene `nix` instalado: en el runner
        de GitHub Actions no lo hay y `shutil.which("nix")` devuelve None.
        """
        if not self.enabled:
            self.problems.append("cacheo del devShell desactivado (`--no-cache-nix-env`)")
            return False
        nix = (which or shutil.which)("nix")
        if not nix:
            self.problems.append("no hay `nix` en PATH: se sigue con `nix develop` en cada cruce")
            return False
        self.nix_binary = nix
        result = executor(run)(
            [nix, "print-dev-env", "--json"], self.root, None, {"LD_LIBRARY_PATH": ""}
        )
        if result.returncode != 0:
            self.problems.append(
                "`nix print-dev-env --json` falló (se sigue con `nix develop` en cada cruce): "
                + (result.output.strip().splitlines() or [""])[-1]
            )
            return False
        try:
            data = json.loads(result.stdout or "{}")
        except json.JSONDecodeError as error:
            self.problems.append(
                f"`nix print-dev-env --json` no devolvió JSON ({error}): se sigue con `nix develop`"
            )
            return False
        if not isinstance(data, dict):
            self.problems.append("`nix print-dev-env --json` no devolvió un objeto: sin caché")
            return False
        # `nix print-dev-env --json` envuelve todo en `variables`; otras versiones dan un objeto
        # plano con las variables en la raíz.
        payload = data.get("variables") if isinstance(data.get("variables"), dict) else data
        variables: dict[str, str] = {}
        for key, entry in (payload or {}).items():
            name = str(key)
            if not (name in NIX_ENV_VARS or name.startswith("NIX_")):
                continue
            value = nix_variable_value(entry)
            if value.strip():
                variables[name] = value
        if "PATH" not in variables:
            self.problems.append("el devShell no declara `PATH`: sin caché, no habría `clerk`")
            return False
        # `print-dev-env` no ejecuta el `shellHook`, y el de Quod antepone `catala-ocamlc` (el
        # `ocamlc` que encuentra zarith): sin él, `clerk test` falla en los tres backends con
        # «Required OCaml library not found … zarith» y el cruce da «0 de 0». El PATH se toma
        # de un `nix develop` real, una sola vez.
        hooked = executor(run)(
            [nix, "develop", "--command", "printenv", "PATH"], self.root, None, {"LD_LIBRARY_PATH": ""}
        )
        hooked_path = ((hooked.stdout or "").strip().splitlines() or [""])[-1].strip()
        if hooked.returncode != 0 or not hooked_path.startswith("/"):
            self.problems.append(
                "`nix develop --command printenv PATH` falló: sin el PATH del `shellHook` el caché "
                "no encontraría zarith (se sigue con `nix develop` en cada cruce)"
            )
            return False
        variables["PATH"] = hooked_path
        self.variables = variables
        self.shim_dir = self._write_shim()
        self.ready = True
        return True

    def _write_shim(self) -> Path | None:
        """Deja `_target/nix-bin/nix`: `develop --command X` ejecuta `X` sin re-evaluar el flake."""
        try:
            directory = self.root / NIX_BIN_DIR
            directory.mkdir(parents=True, exist_ok=True)
            shim = directory / "nix"
            shim.write_text(
                "#!/bin/sh\n"
                "# `nix` de guardia de la cola de la Oleada 2B: `nix develop --command X` ejecuta X\n"
                "# con el devShell ya evaluado (`nix print-dev-env`), sin volver a evaluar el flake.\n"
                "# Cualquier otro uso se delega al binario real.\n"
                'if [ "$1" = "develop" ]; then\n'
                '  case "$2" in\n'
                "    --command|-c)\n"
                "      shift 2\n"
                '      if [ $# -gt 0 ]; then exec "$@"; fi\n'
                '      echo "nix-shim: `nix develop --command` sin comando" >&2\n'
                "      exit 2\n"
                "      ;;\n"
                "  esac\n"
                "fi\n"
                f'exec "{self.nix_binary}" "$@"\n',
                encoding="utf-8",
            )
            shim.chmod(0o755)
            return directory
        except OSError as error:
            self.problems.append(f"no se pudo escribir el `nix` de guardia ({error}): sin caché")
            self.shim_dir = None
            return None

    def environ(self) -> dict[str, str] | None:
        """Entorno a superponer a los subprocesos de verificación, o None si no hay caché."""
        if not self.ready:
            return None
        environment = dict(self.variables)
        # `nix develop` antepone el PATH del devShell al del llamador, no lo sustituye: sin el del
        # anfitrión faltan herramientas como `flock` y `scripts/clerk_slot.sh` esperaría para siempre.
        host_path = os.environ.get("PATH", "")
        if host_path:
            environment["PATH"] = f"{environment.get('PATH', '')}:{host_path}"
        if self.shim_dir is not None:
            environment["PATH"] = f"{self.shim_dir}:{environment.get('PATH', '')}"
        return environment

    def describe(self) -> str:
        """Línea de log: qué se cacheó o por qué no se pudo."""
        if self.ready:
            return (
                f"devShell cacheado con `nix print-dev-env`: {len(self.variables)} variable(s), "
                f"`PATH` del `shellHook` (con el `ocamlc` de `catala-ocamlc`) y "
                f"`nix develop --command` resuelto sin re-evaluar el flake ({self.shim_dir})"
            )
        return "devShell sin cachear: " + ("; ".join(self.problems) or "sin motivo declarado")


# --------------------------------------------------------------------------------------------
# Descubrimiento de tickets
# --------------------------------------------------------------------------------------------


@dataclass
class Ticket:
    """Un ticket de la Oleada 2 con lo que la cola necesita para lanzarlo y cerrarlo."""

    id: str
    ccaa: str
    batch: str
    module_name: str
    target_file: str
    test_file: str
    oracle_test_file: str
    depends_on: tuple[str, ...]
    articles: tuple[str, ...]
    needs_adr: bool
    is_closing: bool
    fragment: str
    raw: dict = field(repr=False, default_factory=dict)
    backlog: dict = field(repr=False, default_factory=dict)

    @property
    def closing_label(self) -> str:
        return "cierre" if self.is_closing else "módulo"

    @property
    def launch_problems(self) -> list[str]:
        """Por qué la cola no puede lanzar este ticket (ADR 038 §17.10).

        La lectura de `launch`, `contract_state` y `scope_states` es la de
        `orchestrate_wave2.launch_gate_problems`: si la cola y el *scheduler* la escribieran cada uno a
        su manera, una de las dos se quedaría atrás.
        """
        return orchestrate_wave2.launch_gate_problems(self.raw, self.backlog)


@dataclass
class Discovery:
    """Lo que dice el backlog: tickets, cuáles están integrados y qué ticket cierra cada CCAA."""

    tickets: dict[str, Ticket] = field(default_factory=dict)
    integrated: set[str] = field(default_factory=set)
    not_frozen: dict[str, list[str]] = field(default_factory=dict)
    problems: list[str] = field(default_factory=list)

    def of_ccaa(self, ccaa: str) -> list[Ticket]:
        """Tickets de una comunidad en orden de id, que es el orden del Planner."""
        return sorted(
            (ticket for ticket in self.tickets.values() if ticket.ccaa == ccaa),
            key=lambda ticket: ticket.id,
        )

    def ccaa_order(self) -> list[str]:
        """Las comunidades con tickets, en el orden de `docs/GLOSSARY.md` y luego alfabético."""
        present = {ticket.ccaa for ticket in self.tickets.values()}
        known = [ccaa for ccaa in orchestrate_wave2.COMMON_REGIME_CCAA if ccaa in present]
        return known + sorted(present - set(known))


def fragment_paths(root: Path = ROOT) -> list[Path]:
    """Fragmentos del Planner de todas las oleadas, sin sus esquemas.

    Los localiza `scripts/backlog_fragments.py`: `docs/wave2_backlog/<ccaa>.json` en la Oleada 2 y
    `docs/wave4_backlog/<slug>.json`, `docs/wave5_backlog/<slug>.json`, … en las estatales, donde el
    nombre del fragmento es su `identifier` (`sociedades`, `isd_donaciones`).
    """
    try:
        return backlog_fragments.fragment_paths(root)
    except (OSError, json.JSONDecodeError):
        return []


def backlog_slug(backlog: dict) -> str:
    """Slug de un backlog cargado: su `ccaa` (Oleada 2), su `identifier` o el nombre del fichero."""
    for key in ("ccaa", "identifier"):
        value = backlog.get(key)
        if isinstance(value, str) and value:
            return value
    path = str(backlog.get("path") or "")
    return Path(path).stem if path else ""


def aggregated_ticket_ids(root: Path = ROOT) -> set[str]:
    """Ids de las fusiones `docs/WAVE<N>_BACKLOG.json`, que son las que mantiene el Integrador.

    Cada oleada tiene la suya (`WAVE2_BACKLOG.json`, `WAVE4_BACKLOG.json`, …); se leen todas las que
    existan y una oleada sin fusión todavía no aporta ningún integrado.
    """
    ids: set[str] = set()
    for path in sorted((root / "docs").glob("WAVE*_BACKLOG.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict):
            continue
        ids |= {
            str(ticket.get("id"))
            for ticket in data.get("tickets") or []
            if isinstance(ticket, dict) and ticket.get("id")
        }
    return ids


def is_integrated(root: Path, ticket: dict, aggregated: set[str]) -> bool:
    """Un ticket está integrado si su fusión lo recoge y su módulo ya tiene código efectivo.

    Que el fichero exista no basta: `wire_wave2.py` deja esqueletos con la `catala-metadata`
    congelada y nada más, y un esqueleto no es una entrega (`check_repo.py`, cierre de Oleada 2).
    """
    if str(ticket.get("id")) not in aggregated:
        return False
    return bool(check_repo.implemented_target_files(root, ticket))


def ticket_needs_adr(ticket: dict) -> bool:
    """El Planner marcó el ticket como dependiente de un ADR antes de implementarlo."""
    if ticket.get("needs_adr") is True:
        return True
    for doubt in ticket.get("open_doubts") or []:
        if isinstance(doubt, dict) and doubt.get("needs_adr") is True:
            return True
    return False


def build_ticket(raw: dict, backlog: dict) -> Ticket:
    """Ticket tipado a partir del JSON del Planner."""
    depends_on = raw.get("depends_on") or []
    if not isinstance(depends_on, list):
        depends_on = []
    articles = raw.get("articles") or []
    if not isinstance(articles, list):
        articles = []
    return Ticket(
        id=str(raw.get("id") or ""),
        ccaa=str(backlog.get("ccaa") or raw.get("ccaa") or backlog_slug(backlog)),
        batch=str(raw.get("batch") or ""),
        module_name=str(raw.get("module_name") or ""),
        target_file=str(raw.get("target_file") or ""),
        test_file=str(raw.get("test_file") or ""),
        oracle_test_file=str(raw.get("oracle_test_file") or ""),
        depends_on=tuple(str(dep) for dep in depends_on if dep),
        articles=tuple(str(article) for article in articles),
        needs_adr=ticket_needs_adr(raw),
        is_closing=False,
        fragment=backlog.get("path", ""),
        raw=raw,
        backlog=backlog,
    )


def discover(root: Path = ROOT) -> Discovery:
    """Tickets del Planner, cuáles están integrados y qué ticket cierra cada comunidad.

    Se leen **solo** los fragmentos: `docs/WAVE2_BACKLOG.json` es la fusión que mantiene el
    Integrador y contarla también duplicaría cada ticket integrado.
    """
    discovery = Discovery()
    aggregated = aggregated_ticket_ids(root)
    paths = fragment_paths(root)
    if not paths:
        discovery.problems.append(
            "no hay fragmentos del Planner en docs/wave*_backlog/*.json: no hay cola que llenar"
        )
        return discovery

    for path in paths:
        relative = path.relative_to(root).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            discovery.problems.append(f"{relative}: JSON no válido ({error})")
            continue
        if not isinstance(data, dict):
            discovery.problems.append(f"{relative}: el fragmento debe ser un objeto JSON")
            continue
        backlog = orchestrate_wave2.wrap_backlog(data, relative)
        closing = str((data.get("closing_interface") or {}).get("ticket") or "")
        for raw in backlog["tickets"]:
            ticket_id = str(raw.get("id") or "")
            if not ticket_id:
                discovery.problems.append(f"{relative}: hay un ticket sin `id`")
                continue
            if ticket_id in discovery.tickets:
                discovery.problems.append(
                    f"{relative}: el ticket '{ticket_id}' ya lo declara "
                    f"{discovery.tickets[ticket_id].fragment}; dos fragmentos no pueden declararlo"
                )
                continue
            ticket = build_ticket(raw, backlog)
            ticket.is_closing = ticket_id == closing
            discovery.tickets[ticket_id] = ticket
            if is_integrated(root, raw, aggregated):
                discovery.integrated.add(ticket_id)
            problems = orchestrate_wave2.freeze_problems(raw, backlog)
            if problems:
                discovery.not_frozen[ticket_id] = problems
    return discovery


# --------------------------------------------------------------------------------------------
# Reparto por comunidad (dos máquinas, una mitad del backlog cada una)
# --------------------------------------------------------------------------------------------


def ccaa_selection_problems(
    discovery: Discovery, include: Sequence[str] = (), exclude: Sequence[str] = ()
) -> list[str]:
    """Errores del reparto pedido con `--ccaa` / `--exclude-ccaa`.

    Se validan las dos cosas que sí puede equivocar quien reparte el trabajo entre máquinas: un
    slug que no existe (una errata dejaría una cola vacía sin avisar, o tickets sin lanzar para
    siempre) y un solape entre las dos listas (el mismo ticket en las dos máquinas, que es justo la
    colisión que el reparto tiene que evitar).
    """
    available = discovery.ccaa_order()
    problems: list[str] = []
    for option, slugs in (("--ccaa", include), ("--exclude-ccaa", exclude)):
        unknown = sorted({slug for slug in slugs if slug and slug not in available})
        if unknown:
            problems.append(
                f"{option} con comunidades que no están en docs/wave*_backlog/*.json: "
                + ", ".join(unknown)
                + (f". Disponibles: {', '.join(available)}" if available else ". No hay ninguna")
            )
    overlap = sorted({slug for slug in include if slug} & {slug for slug in exclude if slug})
    if overlap:
        problems.append(
            "--ccaa y --exclude-ccaa se solapan en: "
            + ", ".join(overlap)
            + " (el mismo ticket no puede estar en las dos máquinas)"
        )
    return problems


def filter_discovery(
    discovery: Discovery, include: Sequence[str] = (), exclude: Sequence[str] = ()
) -> Discovery:
    """Descubrimiento reducido a las comunidades del reparto.

    `integrated` se conserva entero a propósito: un ticket integrado en `main` está hecho aunque su
    comunidad la lleve la otra máquina, y contarlo como pendiente bloquearía un `depends_on` que ya
    no existe. Lo que se filtra son los tickets a lanzar y sus problemas de congelación.
    """
    included = {slug for slug in include if slug}
    excluded = {slug for slug in exclude if slug}
    filtered = Discovery(integrated=set(discovery.integrated), problems=list(discovery.problems))
    for ticket_id, ticket in discovery.tickets.items():
        if included and ticket.ccaa not in included:
            continue
        if ticket.ccaa in excluded:
            continue
        filtered.tickets[ticket_id] = ticket
        if ticket_id in discovery.not_frozen:
            filtered.not_frozen[ticket_id] = discovery.not_frozen[ticket_id]
    return filtered


def selection_label(include: Sequence[str] = (), exclude: Sequence[str] = ()) -> str:
    """Texto del reparto para la cabecera del plan (`""` si no se reparte nada)."""
    parts: list[str] = []
    if any(include):
        parts.append("solo " + ", ".join(slug for slug in include if slug))
    if any(exclude):
        parts.append("todas menos " + ", ".join(slug for slug in exclude if slug))
    return " · ".join(parts)


# --------------------------------------------------------------------------------------------
# Política de `thinking` (velocidad frente a cálculo)
# --------------------------------------------------------------------------------------------


def requires_careful_thinking(ticket: Ticket) -> bool:
    """El ticket necesita `thinking: high` ya en el primer intento.

    Escalas, mínimos, topes de deducciones y cierres de comunidad son cálculo fino (tramos,
    redondeo único, agregación de todos los módulos de la CCAA): ahí bajar el razonamiento es
    tirar el ticket. Un ticket con `depends_on` también se considera estructural: su interfaz
    depende de otro módulo y el error se paga en el cruce.
    """
    haystack = f"{ticket.module_name} {Path(ticket.target_file).stem}".lower()
    if any(marker in haystack for marker in THINKING_CAREFUL_MARKERS):
        return True
    return ticket.is_closing or bool(ticket.depends_on)


def thinking_for(
    ticket: Ticket, attempt: int, policy: str = DEFAULT_THINKING_POLICY
) -> str:
    """`thinking` del modelo para este ticket en este intento, según la política pedida.

    - `high` / `low`: fija el valor para todos los intentos.
    - `adaptive`: el intento 1 de una deducción estándar va en `low` (casi el doble de rápido por
      turno) y escala, mínimo, cierre o dependiente va en `high`; **cualquier reintento** sube a
      `high`, porque un fallo ya demostró que el ticket no era trivial.
    """
    if policy in ("high", "low"):
        return policy
    if policy != "adaptive":
        raise ValueError(
            f"política de thinking desconocida: '{policy}'. Válidas: {', '.join(THINKING_POLICIES)}"
        )
    if attempt >= 2:
        return THINKING_CAREFUL
    return THINKING_CAREFUL if requires_careful_thinking(ticket) else THINKING_FAST


def thinking_plan(plan: "Plan", policy: str = DEFAULT_THINKING_POLICY) -> dict[str, int]:
    """Cuántos tickets de la cola lista arrancan en cada nivel (para `--dry-run`)."""
    counts = {THINKING_FAST: 0, THINKING_CAREFUL: 0}
    for ticket in plan.ready:
        counts[thinking_for(ticket, 1, policy)] += 1
    return counts



# --------------------------------------------------------------------------------------------
# DAG de dependencias
# --------------------------------------------------------------------------------------------


def ccaa_peers(discovery: Discovery, ticket: Ticket) -> list[str]:
    """Los demás tickets de la comunidad del ticket (los que consume su cierre)."""
    return [other.id for other in discovery.of_ccaa(ticket.ccaa) if other.id != ticket.id]


def blocking_dependencies(discovery: Discovery, ticket: Ticket, done: set[str]) -> list[str]:
    """Lo que falta para lanzar el ticket: `depends_on` sin cerrar y, en un cierre, su comunidad.

    El cierre de una comunidad importa los módulos de todos sus tickets (`closing_interface`), así
    que se lanza **siempre al final de su CCAA**, aunque el Planner no haya declarado el
    `depends_on` completo (en Extremadura y Baleares lo dejó vacío).
    """
    missing = [dep for dep in ticket.depends_on if dep not in done]
    if ticket.is_closing:
        missing.extend(peer for peer in ccaa_peers(discovery, ticket) if peer not in done)
    return sorted(dict.fromkeys(missing))


def resolve_order(discovery: Discovery) -> list[Ticket]:
    """Orden topológico estable: `depends_on` primero y el cierre de cada CCAA al final de la suya.

    Un ciclo en `depends_on` es un error del Planner y la cola lo dice en vez de tragarse tickets.
    """
    ordered: list[Ticket] = []
    placed: set[str] = set()
    pending = list(discovery.tickets.values())
    for _round in range(len(pending) + 1):
        progress = False
        for ccaa in discovery.ccaa_order():
            for ticket in discovery.of_ccaa(ccaa):
                if ticket.id in placed:
                    continue
                if any(dep in discovery.tickets and dep not in placed for dep in ticket.depends_on):
                    continue
                if ticket.is_closing and any(
                    peer not in placed for peer in ccaa_peers(discovery, ticket)
                ):
                    continue
                ordered.append(ticket)
                placed.add(ticket.id)
                progress = True
        if not progress:
            break
    leftover = [ticket.id for ticket in pending if ticket.id not in placed]
    if leftover:
        raise ValueError(
            "el DAG de depends_on tiene un ciclo (o un cierre imposible de ordenar): "
            + ", ".join(sorted(leftover))
        )
    return ordered


@dataclass
class PlanRow:
    """Una fila del plan: el ticket, el estado que le toca y por qué."""

    ticket: Ticket
    status: str
    reasons: list[str] = field(default_factory=list)


@dataclass
class Plan:
    """Plan de cola completo, en el orden en el que se lanzaría."""

    rows: list[PlanRow] = field(default_factory=list)
    ready: list[Ticket] = field(default_factory=list)
    discovery: Discovery = field(default_factory=Discovery)

    def count(self, *statuses: str) -> int:
        return sum(1 for row in self.rows if row.status in statuses)

    def by_ccaa(self) -> dict[str, list[PlanRow]]:
        grouped: dict[str, list[PlanRow]] = {}
        for row in self.rows:
            grouped.setdefault(row.ticket.ccaa, []).append(row)
        return grouped


def plan_of(discovery: Discovery, state: "QueueState | None" = None) -> Plan:
    """Estado de la cola: lo integrado, lo que se puede lanzar y lo que sigue bloqueado."""
    state = state if state is not None else QueueState(path=None)
    done = set(discovery.integrated)
    for ticket_id, ticket_state in state.tickets.items():
        if ticket_state.status in DONE_STATUSES:
            done.add(ticket_id)

    rows: list[PlanRow] = []
    ready: list[Ticket] = []
    for ticket in resolve_order(discovery):
        ticket_state = state.tickets.get(ticket.id)
        status = ticket_state.status if ticket_state else "PENDING"
        reasons: list[str] = []
        if ticket.id in discovery.integrated:
            status = "INTEGRATED"
        elif status in INTERRUPTED_STATUSES:
            # Un corte a mitad de vuelo: se reanuda como si nunca hubiera arrancado.
            status = "READY"
            reasons.append("interrumpido: se relanza")
        elif status in DONE_STATUSES or status == "ESCALATE_OPUS":
            reasons.append("estado persistente")
        elif ticket.launch_problems:
            # `launch: false` o contrato bloqueado: el ticket no se lanza aunque sus dependencias
            # estén cerradas. Antes de esta guarda salía `READY` (ADR 038 §17.8 y §17.10).
            status = "NOT_LAUNCHABLE"
            reasons.extend(ticket.launch_problems)
        elif ticket.id in discovery.not_frozen:
            status = "NOT_FROZEN"
            reasons.extend(discovery.not_frozen[ticket.id])
        elif ticket.needs_adr:
            status = "ESCALATE_OPUS"
            reasons.append("el Planner marcó `needs_adr: true` antes de implementarlo")
        else:
            missing = blocking_dependencies(discovery, ticket, done)
            if missing:
                status = "PENDING"
                reasons.append("bloqueado por depends_on: " + ", ".join(missing))
            else:
                status = "READY"
                ready.append(ticket)
        rows.append(PlanRow(ticket=ticket, status=status, reasons=reasons))

    return Plan(rows=rows, ready=ready, discovery=discovery)


# --------------------------------------------------------------------------------------------
# Estado persistente (reanudable)
# --------------------------------------------------------------------------------------------


@dataclass
class TicketState:
    """Lo que hay que recordar de un ticket para reanudarlo sin repetir trabajo."""

    status: str = "PENDING"
    attempts: int = 0
    coder_branch: str = ""
    oracle_branch: str = ""
    coder_thread: str = ""
    oracle_thread: str = ""
    thinking: str = ""
    last_error: str = ""
    updated_at: str = ""
    history: list[str] = field(default_factory=list)

    def note(self, message: str) -> None:
        """Apunta un hito del ticket, con marca de tiempo y sin crecer sin límite."""
        self.history.append(f"{utc_now()} {message}")
        del self.history[:-40]
        self.updated_at = utc_now()

    def to_dict(self) -> dict:
        return {
            "status": self.status,
            "attempts": self.attempts,
            "coder_branch": self.coder_branch,
            "oracle_branch": self.oracle_branch,
            "coder_thread": self.coder_thread,
            "oracle_thread": self.oracle_thread,
            "thinking": self.thinking,
            "last_error": self.last_error,
            "updated_at": self.updated_at,
            "history": list(self.history),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "TicketState":
        return cls(
            status=str(data.get("status") or "PENDING"),
            attempts=int(data.get("attempts") or 0),
            coder_branch=str(data.get("coder_branch") or ""),
            oracle_branch=str(data.get("oracle_branch") or ""),
            coder_thread=str(data.get("coder_thread") or ""),
            oracle_thread=str(data.get("oracle_thread") or ""),
            thinking=str(data.get("thinking") or ""),
            last_error=str(data.get("last_error") or ""),
            updated_at=str(data.get("updated_at") or ""),
            history=[str(line) for line in data.get("history") or []],
        )


@dataclass
class QueueState:
    """Estado de la cola en disco: `_target/wave2_queue_state.json`."""

    path: Path | None = None
    tickets: dict[str, TicketState] = field(default_factory=dict)
    version: int = STATE_VERSION

    @classmethod
    def load(cls, path: Path | None) -> "QueueState":
        """Carga el estado; un fichero corrupto no puede tumbar la cola (se rehace el plan)."""
        state = cls(path=path)
        if path is None or not path.is_file():
            return state
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return state
        for ticket_id, raw in (data.get("tickets") or {}).items():
            if isinstance(raw, dict):
                state.tickets[str(ticket_id)] = TicketState.from_dict(raw)
        return state

    def ticket(self, ticket_id: str) -> TicketState:
        """Estado del ticket, creándolo en `PENDING` la primera vez."""
        return self.tickets.setdefault(ticket_id, TicketState())

    def save(self) -> None:
        """Guarda de forma atómica: un corte a mitad no deja un JSON a medias."""
        if self.path is None:
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "version": self.version,
            "updated_at": utc_now(),
            "tickets": {ticket_id: state.to_dict() for ticket_id, state in self.tickets.items()},
        }
        temporary = self.path.with_suffix(self.path.suffix + ".tmp")
        temporary.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        os.replace(temporary, self.path)


def state_path_of(root: Path, override: Path | None = None) -> Path:
    """`_target/wave2_queue_state.json`, o el que pida `--state`."""
    return override if override is not None else root / STATE_FILE


# --------------------------------------------------------------------------------------------
# Runners (interfaz enchufable: T3Runner para dev-machine, MockRunner para tests)
# --------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class AgentRun:
    """Resultado de lanzar (o reenviar a) un agente."""

    thread_id: str = ""
    ok: bool = True
    exit_code: int = 0
    output: str = ""
    branch: str = ""
    worktree: str = ""
    thinking: str = ""

    @property
    def kind(self) -> str:
        """`ok`, `rate_limit`, `timeout` o `failure`: decide si se reintenta con *backoff*."""
        return failure_kind(self.output, self.exit_code)

    @property
    def rate_limited(self) -> bool:
        return self.kind == "rate_limit"

    @property
    def timed_out(self) -> bool:
        return self.kind == "timeout"


def failure_kind(output: str, exit_code: int) -> str:
    """Clasifica un fallo del runner: un 429 o un timeout se reintentan, el resto se reporta."""
    if exit_code == 0:
        return "ok"
    if RATE_LIMIT_RE.search(output or ""):
        return "rate_limit"
    if TIMEOUT_RE.search(output or ""):
        return "timeout"
    return "failure"


def thread_id_of(stdout: str) -> str:
    """Id del hilo en la salida JSON de `t3 thread start`, con reserva por expresión regular."""
    try:
        data = json.loads(stdout or "{}")
    except json.JSONDecodeError:
        match = re.search(r"\b([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\b", stdout or "")
        return match.group(1) if match else ""
    if isinstance(data, dict):
        for key in ("threadId", "thread_id", "id"):
            value = data.get(key)
            if isinstance(value, str) and value:
                return value
        thread = data.get("thread")
        if isinstance(thread, dict) and isinstance(thread.get("id"), str):
            return thread["id"]
    return ""


def worktree_path_of(stdout: str) -> str:
    """Ruta del worktree en la salida JSON de `t3 thread start`/`show`, si la trae."""
    try:
        data = json.loads(stdout or "{}")
    except json.JSONDecodeError:
        return ""
    if not isinstance(data, dict):
        return ""
    thread = data.get("thread") if isinstance(data.get("thread"), dict) else data
    for key in ("worktreePath", "worktree_path", "cwd"):
        value = thread.get(key)
        if isinstance(value, str) and value:
            return value
    return ""


class T3Runner:
    """Runner de `dev-machine`: hilos de T3 Code sobre el modelo barato de la flota.

    Comandos, con los flags tal y como los acepta `t3 v0.1.15` (`t3 thread start --help`, verificado
    en `dev-machine`; el detalle está en `docs/reports/pipe_continuous_queue.md`):

        t3 thread start <root> - --title <ticket · rol> --provider <p> --model <m> \
            --option thinking=<low|high> --worktree <base> --branch <rama> --wait --json
        t3 thread send <thread> - --wait --json
        t3 thread show <thread> --json

    Tres detalles del binario mandan aquí:

    1. `--worktree <base>` + `--branch <rama>` es la forma que tiene el servidor de crear el
       worktree aislado del rol; la ruta resultante se lee de `t3 thread show --json`
       (`thread.worktreePath`), que es lo que `verify-scope` necesita después.
    2. `--option thinking=…` **solo existe en `thread start`**: `thread send` no acepta opciones,
       así que un reintento que sube a `thinking: high` se hace con un lanzamiento nuevo sobre una
       rama derivada de la anterior (el trabajo del worktree viaja porque la base es la rama).
    3. `--option` exige `--provider` y `--model`, y se repite por cada opción; aquí solo se toca
       `thinking` (`mode` se queda en el valor por defecto del modelo).
    4. **No hay `thread archive`**: `t3 thread --help` en `dev-machine` (v0.1.15) solo lista `list`,
       `start`, `send` y `show`, y `t3 --help` no ofrece ningún subcomando de archivado. Cerrar un
       ticket no puede archivar sus hilos desde aquí, así que no se expone `--archive-threads` (sería
       un flag que promete algo que el binario no hace): los hilos se archivan a mano en la interfaz
       de T3 y lo que se libera desde la cola es el worktree (`--cleanup-worktrees`).

    `--wait` bloquea hasta que el agente termina, así que `wait()` no hace falta en el camino
    normal: se usa para resolver la ruta del worktree y para confirmar que el hilo quedó ocioso.
    """

    def __init__(
        self,
        root: Path = ROOT,
        *,
        provider: str = T3_PROVIDER,
        model: str = T3_MODEL,
        effort_option: str = T3_EFFORT_OPTION,
        run: Run | None = None,
        executable: Sequence[str] = ("t3",),
    ):
        self.root = root
        self.provider = provider
        self.model = model
        # Nombre de la opción de razonamiento del proveedor: `thinking` en Mistral Vibe y `variant`
        # en OpenCode. Los dos aceptan `low` y `high`, que es lo único que la cola pide.
        self.effort_option = effort_option
        self.run = executor(run)
        self.executable = tuple(executable)
        self.calls: list[dict] = []

    def _exec(
        self, argv: Sequence[str], cwd: Path, stdin: str | None, env: dict[str, str] | None = None
    ) -> CommandResult:
        self.calls.append({"argv": list(argv), "cwd": str(cwd)})
        return self.run(list(argv), cwd, stdin, env)

    def launch(
        self,
        ticket: Ticket,
        role: str,
        prompt: str,
        *,
        base: str = BASE_BRANCH,
        branch: str,
        thinking: str = THINKING_CAREFUL,
    ) -> AgentRun:
        """Lanza el agente del rol en un worktree nuevo basado en `base` y con su `thinking`."""
        argv = [
            *self.executable,
            "thread",
            "start",
            str(self.root),
            "-",
            "--title",
            f"{ticket.id} · {role} ({ticket.module_name})",
            "--provider",
            self.provider,
            "--model",
            self.model,
            "--option",
            f"{self.effort_option}={thinking}",
            "--worktree",
            base,
            "--branch",
            branch,
            "--wait",
            "--json",
        ]
        result = self._exec(argv, self.root, prompt)
        thread_id = thread_id_of(result.stdout)
        worktree = worktree_path_of(result.stdout)
        if thread_id and not worktree:
            # La ruta no venía en la respuesta: se pregunta al hilo, que es su fuente de verdad.
            state = self.wait(thread_id)
            worktree = str(state.get("worktree") or "")
        return AgentRun(
            thread_id=thread_id,
            ok=result.returncode == 0,
            exit_code=result.returncode,
            output=result.output,
            branch=branch,
            worktree=worktree,
            thinking=thinking,
        )

    def send(self, thread_id: str, message: str, *, cwd: Path | None = None) -> AgentRun:
        """Reencauza un reintento al mismo hilo (conserva contexto, rama y `thinking`)."""
        argv = [*self.executable, "thread", "send", thread_id, "-", "--wait", "--json"]
        result = self._exec(argv, cwd or self.root, message)
        return AgentRun(
            thread_id=thread_id,
            ok=result.returncode == 0,
            exit_code=result.returncode,
            output=result.output,
        )

    def wait(self, thread_id: str) -> dict:
        """Estado del hilo: rama, worktree y si quedó ocioso (`--wait` ya bloqueó antes)."""
        result = self._exec(
            [*self.executable, "thread", "show", thread_id, "--json"], self.root, None
        )
        try:
            data = json.loads(result.stdout or "{}")
        except json.JSONDecodeError:
            return {"idle": True, "raw": result.stdout}
        if not isinstance(data, dict):
            return {"idle": True}
        thread = data.get("thread") if isinstance(data.get("thread"), dict) else data
        busy = thread.get("busy") or thread.get("running") or thread.get("activeRunId")
        return {
            "idle": not bool(busy),
            "worktree": thread.get("worktreePath") or "",
            "branch": thread.get("branch") or "",
            "raw": data,
        }


class MockRunner:
    """Runner de mentira: no lanza nada y apunta lo que la cola le pide.

    Es el que usan los tests (y `--runner mock`, para ver el bucle entero sin gastar cuota). El
    `hook` permite forzar un resultado por llamada, bloquear para medir concurrencia o fallar.
    No crea worktrees: devuelve la ruta vacía y la cola usa su fábrica, igual que haría un runner
    que no declare `worktreePath`.
    """

    def __init__(
        self,
        hook: Callable[[str, str, str], AgentRun | None] | None = None,
        *,
        default: AgentRun | None = None,
    ):
        self.hook = hook
        # Sin `thread_id` fijo: cada lanzamiento recibe el suyo (`mock-<ticket>-<rol>`), que es lo
        # que permite comprobar a qué hilo viaja cada mensaje.
        self.default = default or AgentRun(ok=True)
        self.calls: list[dict] = []
        self.kinds: list[str] = []

    def launch(
        self,
        ticket: Ticket,
        role: str,
        prompt: str,
        *,
        base: str = BASE_BRANCH,
        branch: str,
        thinking: str = THINKING_CAREFUL,
    ) -> AgentRun:
        self.calls.append(
            {
                "kind": "launch",
                "ticket": ticket.id,
                "role": role,
                "branch": branch,
                "base": base,
                "thinking": thinking,
                "prompt": prompt,
                # El runner de mentira no crea worktrees: la cola la crea con su fábrica.
                "worktree": "",
            }
        )
        self.kinds.append(f"launch:{ticket.id}:{role}")
        run = self.hook("launch", ticket.id, role) if self.hook else None
        result = run or self.default
        return AgentRun(
            thread_id=result.thread_id or f"mock-{ticket.id}-{role}",
            ok=result.ok,
            exit_code=result.exit_code,
            output=result.output,
            branch=branch,
            thinking=thinking,
        )

    def send(self, thread_id: str, message: str, *, cwd: Path | None = None) -> AgentRun:
        self.calls.append({"kind": "send", "thread": thread_id, "message": message})
        self.kinds.append(f"send:{thread_id}")
        run = self.hook("send", thread_id, "") if self.hook else None
        return run or AgentRun(thread_id=thread_id, ok=True)

    def wait(self, thread_id: str) -> dict:
        self.calls.append({"kind": "wait", "thread": thread_id})
        return {"idle": True}

    def launched(self, role: str | None = None) -> list[dict]:
        """Llamadas de lanzamiento, opcionalmente filtradas por rol."""
        return [
            call
            for call in self.calls
            if call.get("kind") == "launch" and (role is None or call.get("role") == role)
        ]

    def sent(self) -> list[dict]:
        """Reintentos reenviados a un hilo."""
        return [call for call in self.calls if call.get("kind") == "send"]


# --------------------------------------------------------------------------------------------
# Worktrees aislados
# --------------------------------------------------------------------------------------------


@dataclass
class Workspace:
    """Worktree desechable creado con `mktemp -d` (nunca una ruta fija de `/tmp`)."""

    temp_dir: Path | None = None
    path: Path | None = None
    branch: str = ""
    created: bool = False
    removed: bool = False
    problems: list[str] = field(default_factory=list)


class WorktreeFactory:
    """Crea y destruye los worktrees de los agentes, uno por rol y ticket."""

    def __init__(self, root: Path = ROOT, *, run: Run | None = None, base: str = BASE_BRANCH):
        self.root = root
        self.run = executor(run)
        self.base = base

    def _new_workspace(self, branch: str) -> Workspace:
        """`mktemp -d` y la ruta del worktree dentro de él, con el problema apuntado si falla."""
        workspace = Workspace(branch=branch)
        temporary = self.run(["mktemp", "-d"], self.root, None)
        location = (temporary.stdout or "").strip().splitlines()[:1]
        if temporary.returncode != 0 or not location or not location[0]:
            workspace.problems.append(
                f"no se pudo crear el directorio temporal con `mktemp -d`: "
                f"{temporary.output.strip()}"
            )
            return workspace
        workspace.temp_dir = Path(location[0])
        workspace.path = workspace.temp_dir / "worktree"
        return workspace

    def create(self, branch: str, base: str | None = None) -> Workspace:
        """`mktemp -d` + `git worktree add -b <rama> <ruta> <base>`."""
        workspace = self._new_workspace(branch)
        if workspace.path is None:
            return workspace
        target = base or self.base
        added = self.run(
            ["git", "worktree", "add", "-b", branch, str(workspace.path), target], self.root, None
        )
        if added.returncode != 0 and branch_exists(self.root, branch, self.run):
            # La rama quedó de un intento anterior (un ticket reanudado): se reutiliza tal cual en
            # vez de fallar. No se mira el texto del error: git lo traduce y el `LANG` de cada
            # máquina rompería el reintento.
            added = self.run(
                ["git", "worktree", "add", str(workspace.path), branch], self.root, None
            )
        if added.returncode != 0:
            workspace.problems.append(
                f"`git worktree add -b {branch} {workspace.path} {target}` falló: "
                f"{added.output.strip()}"
            )
            return workspace
        workspace.created = True
        return workspace

    def reuse(self, branch: str) -> Workspace:
        """Worktree sobre una rama que ya existe, sin crear ninguna rama nueva.

        Es el caso del rol que ya tiene su entrega en git (ticket reanudado): `verify-scope` y el
        cruce necesitan un checkout de esa rama, y `git worktree add` sin `-b` la reutiliza tal cual
        en vez de chocar con ella.

        Si la rama ya está echada en otro worktree (el que T3 creó para el agente del intento
        anterior), git se niega a echarla dos veces: se usa ese mismo worktree, igual que cuando
        el runner declara la ruta.
        """
        checked_out = branch_worktree(self.root, branch, self.run)
        if checked_out:
            return Workspace(path=Path(checked_out), branch=branch, created=True)
        workspace = self._new_workspace(branch)
        if workspace.path is None:
            return workspace
        added = self.run(["git", "worktree", "add", str(workspace.path), branch], self.root, None)
        if added.returncode != 0:
            workspace.problems.append(
                f"`git worktree add {workspace.path} {branch}` falló: {added.output.strip()}"
            )
            return workspace
        workspace.created = True
        return workspace

    def remove(self, workspace: Workspace) -> None:
        """Elimina el worktree, su rama temporal y el directorio temporal.

        `git branch -d` (nunca `-D`) es deliberado: la rama del rol solo se borra si ya está
        fusionada en la base, así que un ticket que no cruzó conserva su entrega.
        """
        if workspace.created and workspace.path is not None:
            removed = self.run(
                ["git", "worktree", "remove", "--force", str(workspace.path)], self.root, None
            )
            workspace.removed = removed.returncode == 0 and not workspace.path.exists()
            if removed.returncode != 0:
                self.run(["git", "worktree", "prune"], self.root, None)
                workspace.problems.append(
                    f"`git worktree remove --force` falló: {removed.output.strip()}"
                )
        if workspace.branch:
            deleted = self.run(["git", "branch", "-d", workspace.branch], self.root, None)
            if deleted.returncode != 0:
                workspace.problems.append(
                    f"`git branch -d {workspace.branch}` falló: {deleted.output.strip()}"
                )
        if workspace.temp_dir is not None:
            shutil.rmtree(workspace.temp_dir, ignore_errors=True)


# --------------------------------------------------------------------------------------------
# Reanudación inteligente: qué ramas del ticket ya llevan commits sobre la base
# --------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class RoleDelivery:
    """Lo que un rol ya tiene entregado en git antes de lanzar nada."""

    branch: str = ""
    commits: int = 0

    @property
    def delivered(self) -> bool:
        """Una rama con commits sobre la base es una entrega; una sin commits es un arranque roto."""
        return bool(self.branch) and self.commits > 0


def branch_commits_ahead(root: Path, branch: str, base: str, run: Run | None = None) -> int:
    """Commits de `branch` por delante de `base` (`git rev-list --count`), o -1 si no hay rama.

    Es la única fuente de verdad sobre si una rama lleva trabajo: una rama que existe con 0
    commits por delante es el worktree huérfano de un arranque roto, no una entrega. La salida se
    exige numérica a propósito, para que un ejecutor que contesta «todo bien» a cualquier comando
    no se interprete como una rama entregada.
    """
    if not branch:
        return -1
    result = executor(run)(["git", "rev-list", "--count", f"{base}..{branch}"], root, None)
    if result.returncode != 0:
        return -1
    lines = [line.strip() for line in (result.stdout or "").splitlines() if line.strip()]
    if not lines or not lines[0].isdigit():
        return -1
    return int(lines[0])


def branch_exists(root: Path, branch: str, run: Run | None = None) -> bool:
    """Si la rama existe en el repo (`git rev-parse --verify --quiet` contesta con su sha)."""
    if not branch:
        return False
    result = executor(run)(["git", "rev-parse", "--verify", "--quiet", branch], root, None)
    return result.returncode == 0 and bool((result.stdout or "").strip())


def role_branch_candidates(ticket_id: str, role: str, registered: str = "") -> list[str]:
    """Ramas del rol a probar: la registrada en el estado (puede ser `-rN`) y la canónica."""
    canonical = f"{BRANCH_PREFIX}/{ticket_id}/{role}"
    return list(dict.fromkeys(name for name in (registered.strip(), canonical) if name))


def delivered_role_branch(
    root: Path, ticket_id: str, role: str, registered: str, base: str, run: Run | None = None
) -> RoleDelivery:
    """La primera rama del rol con commits por delante de la base, y cuántos lleva."""
    for branch in role_branch_candidates(ticket_id, role, registered):
        commits = branch_commits_ahead(root, branch, base, run)
        if commits > 0:
            return RoleDelivery(branch, commits)
    return RoleDelivery()


def free_branch_name(root: Path, preferred: str, run: Run | None = None) -> str:
    """`preferred` si está libre; si no, el primer `<preferred>-rN` libre.

    `t3 thread start --branch` y `git worktree add -b` fallan con una rama preexistente, así que el
    nombre que se lanza tiene que estar libre por construcción.
    """
    if not branch_exists(root, preferred, run):
        return preferred
    for index in range(1, REUSE_SUFFIX_LIMIT + 1):
        candidate = f"{preferred}-r{index}"
        if not branch_exists(root, candidate, run):
            return candidate
    return f"{preferred}-r{REUSE_SUFFIX_LIMIT + 1}"


def free_role_branch(
    root: Path,
    ticket_id: str,
    role: str,
    registered: str = "",
    run: Run | None = None,
) -> str:
    """Rama libre del rol: la canónica si nada la ocupa, o la canónica con el primer `-rN` libre."""
    canonical = f"{BRANCH_PREFIX}/{ticket_id}/{role}"
    if not branch_exists(root, registered, run) and not branch_exists(root, canonical, run):
        return canonical
    return free_branch_name(root, canonical, run)


def attempt_branch(current: str, attempt: int) -> str:
    """Rama del relanzamiento: `<rama base>-r<attempt>`, sin acumular sufijos `-rN`."""
    return f"{re.sub(r'-r\d+$', '', current or '')}-r{attempt}"


def branch_worktree(root: Path, branch: str, run: Run | None = None) -> str:
    """Ruta del worktree que tiene echada `branch` (`git worktree list --porcelain`), o vacía."""
    result = executor(run)(["git", "worktree", "list", "--porcelain"], root, None)
    if result.returncode != 0:
        return ""
    current = ""
    for line in (result.stdout or "").splitlines():
        if line.startswith("worktree "):
            current = line[len("worktree ") :].strip()
        elif line.strip() == f"branch refs/heads/{branch}" and current:
            return current
    return ""


def clean_orphan_worktree(root: Path, branch: str, run: Run | None = None) -> bool:
    """Quita el worktree huérfano de una rama, y solo si está limpio (sin cambios sin commitear)."""
    path = branch_worktree(root, branch, run)
    if not path:
        return False
    status = executor(run)(["git", "status", "--porcelain"], Path(path), None)
    if status.returncode != 0 or (status.stdout or "").strip():
        return False
    removed = executor(run)(["git", "worktree", "remove", "--force", path], root, None)
    return removed.returncode == 0


# --------------------------------------------------------------------------------------------
# Veredicto del cruce y feedback acotado por rol
# --------------------------------------------------------------------------------------------


@dataclass
class Verdict:
    """Lo que devuelve el cruce, ya repartido: nada del Coder va al Oracle."""

    ok: bool = False
    infra: bool = False
    coder: list[str] = field(default_factory=list)
    oracle: list[str] = field(default_factory=list)
    shared: list[str] = field(default_factory=list)
    summary: list[str] = field(default_factory=list)


class IsolationError(RuntimeError):
    """El mensaje pensado para el Oracle contenía material del Coder: se aborta, no se envía."""


def role_failures(report: dict, role: str, own_file: str) -> list[str]:
    """Fallos del fichero de un rol: sus backends y sus propias aserciones."""
    lines: list[str] = []
    per_backend = (report.get("files") or {}).get(role) or {}
    for backend, data in per_backend.items():
        if data.get("status") == "ok":
            continue
        lines.append(
            f"backend {backend}: {data.get('failed', 0)} fallidos de {data.get('total', 0)} "
            f"({data.get('ratio', '?')})"
        )
    name = Path(own_file).name
    for data in per_backend.values():
        for assertion in data.get("failed_assertions") or []:
            location = str(assertion.get("location") or "")
            # Solo se citan líneas del fichero del propio rol: el cruce corre los dos ficheros y
            # la salida de `clerk` puede traer aserciones del otro.
            if name and name not in location:
                continue
            lines.append(f"{location}: {assertion.get('message', '')}".strip())
    return lines


def judge(
    ticket: Ticket, report: dict | None, *, coder_scope: str = "", oracle_scope: str = ""
) -> Verdict:
    """Reparte el resultado del cruce entre los dos roles sin mezclar su material.

    El reparto es la regla de oro de la Oleada 2: al Oracle solo le llega **su** fichero, **su**
    typecheck y **sus** aserciones. Un fallo del módulo del Coder, de su `test_file` o de su
    `verify-scope` no se le menciona jamás.
    """
    verdict = Verdict()
    if coder_scope:
        verdict.coder.append(coder_scope)
    if oracle_scope:
        verdict.oracle.append(oracle_scope)

    if report is None:
        verdict.infra = True
        verdict.shared.append("no se pudo ejecutar el cruce ciego")
        return verdict

    for problem in report.get("problems") or []:
        verdict.shared.append(str(problem))
    for problem in report.get("contract_problems") or []:
        # El contrato de su propio fichero sí es información del Oracle, y de nadie más.
        verdict.oracle.append(str(problem))

    # Huecos de fronteras y clases de borde: el cruce ya no da verde con ellos, y cada rol recibe
    # solo el hueco de *su* fichero de tests. Si no se pueden atribuir (el ticket no declara tests),
    # el hueco es del ticket y va al canal compartido.
    boundaries = report.get("boundaries") or {}
    if boundaries.get("problems"):
        per_role = boundaries.get("per_role") or {}
        if per_role.get("coder") or per_role.get("oracle"):
            verdict.coder.extend(str(problem) for problem in per_role.get("coder") or [])
            verdict.oracle.extend(str(problem) for problem in per_role.get("oracle") or [])
        else:
            verdict.shared.extend(str(problem) for problem in boundaries["problems"])

    typecheck = report.get("typecheck") or {}
    if typecheck.get("status") == "fail":
        tail = [str(line) for line in typecheck.get("tail") or []]
        errors = [str(line) for line in typecheck.get("errors") or []]
        oracle_name = Path(ticket.oracle_test_file).name
        coder_names = [name for name in (Path(ticket.target_file).name,
                                         Path(ticket.test_file).name) if name]
        # Con `errors` (mensaje + posición extraídos de la salida completa) la atribución y el
        # detalle dejan de depender de los últimos renglones de la caja de `clerk`.
        evidence = errors + tail
        blames_oracle = bool(oracle_name) and any(oracle_name in line for line in evidence)
        blames_coder = any(any(name in line for line in evidence) for name in coder_names)
        detail = "; ".join(errors[:3] or tail[-3:]) or "sin detalle"
        if blames_oracle:
            verdict.oracle.append(f"el `clerk typecheck` global falla en tu fichero ({detail})")
        if blames_coder or not (blames_oracle or blames_coder):
            verdict.coder.append(f"el `clerk typecheck` global falla ({detail})")

    verdict.coder.extend(role_failures(report, "coder", ticket.test_file))
    verdict.oracle.extend(role_failures(report, "oracle", ticket.oracle_test_file))

    verdict.summary = [
        f"cruce: {'verde' if report.get('ok') else 'rojo'}",
        f"typecheck: {typecheck.get('status', 'no ejecutado')}",
    ]
    for role in ("coder", "oracle"):
        for backend, data in ((report.get("files") or {}).get(role) or {}).items():
            verdict.summary.append(
                f"{role} · {backend}: {data.get('passed', 0)} pasados, "
                f"{data.get('failed', 0)} fallidos [{data.get('status')}]"
            )
    verdict.ok = bool(report.get("ok")) and not (verdict.coder or verdict.oracle or verdict.shared)
    return verdict


ORACLE_FORBIDDEN_MARKERS = ("diff --git", "--- a/", "+++ b/", "git diff", "```diff")


def oracle_isolation_problems(
    message: str, ticket: Ticket, *, extra_forbidden: Sequence[str] = ()
) -> list[str]:
    """Lo que un mensaje al Oracle no puede contener nunca (`AGENTS.md` §5.2).

    Se comprueba sobre el mensaje ya construido, así que sirve de red de seguridad aunque alguien
    cambie `oracle_feedback()` en el futuro: aparece la ruta del módulo del Coder, la de sus tests,
    su rama o un diff, y el envío se aborta con `IsolationError`.
    """
    forbidden = [ticket.target_file, ticket.test_file, *extra_forbidden]
    problems = [
        f"el mensaje al Oracle menciona material del Coder: '{token}'"
        for token in forbidden
        if token and token in message
    ]
    problems.extend(
        f"el mensaje al Oracle parece llevar un diff ('{marker}')"
        for marker in ORACLE_FORBIDDEN_MARKERS
        if marker in message
    )
    return problems


def assert_oracle_isolation(
    message: str, ticket: Ticket, *, extra_forbidden: Sequence[str] = ()
) -> None:
    """Aborta el envío si el mensaje al Oracle filtra algo del Coder."""
    problems = oracle_isolation_problems(message, ticket, extra_forbidden=extra_forbidden)
    if problems:
        raise IsolationError(
            f"[{ticket.id}] mensaje al Oracle descartado por aislamiento: " + "; ".join(problems)
        )


def redact_for_oracle(
    text: str, ticket: Ticket, *, extra_forbidden: Sequence[str] = ()
) -> str:
    """Tacha del texto cualquier ruta o rama del Coder antes de que llegue al Oracle.

    No basta con no citarlas al construirlo: si el Oracle se salió de su contrato, el mensaje de
    `verify-scope` puede nombrar el módulo del Coder y entonces el filtro se activaría. Se tacha
    aquí, y `assert_oracle_isolation()` sigue siendo la red que aborta si algo se escapa.
    """
    redacted = text
    for token in (ticket.target_file, ticket.test_file, *extra_forbidden):
        if token:
            redacted = redacted.replace(token, "<fichero que no es el tuyo>")
    return redacted


def oracle_feedback(
    ticket: Ticket, verdict: Verdict, *, extra_forbidden: Sequence[str] = ()
) -> str:
    """Mensaje de reintento para el Oracle: solo su contrato, su typecheck y sus casos.

    Nunca dice qué implementó el Coder ni qué valores esperaba. Si un caso suyo divergió, se le
    pide que lo recalcule **a mano desde el BOE** y que, si el texto no sostiene el cálculo, abra
    una duda `needs_adr`: ajustar el caso para que cuadre con el código es lo que la Oleada 2
    prohíbe (`AGENTS.md` §5.2 y §5.13).
    """
    lines = [
        f"[{ticket.id}] verificación ciega de tu fichero de tests: no cuadra.",
        f"Tu fichero: {ticket.oracle_test_file} (módulo `{ticket.module_name}`).",
        "",
        "Lo que hay que revisar de tu entrega:",
    ]
    lines.extend(
        f"- {redact_for_oracle(reason, ticket, extra_forbidden=extra_forbidden)}"
        for reason in verdict.oracle
    )
    lines.extend(
        [
            "",
            "Qué hacer, en este orden:",
            "1. Recalcula a mano cada caso implicado desde el texto literal del BOE fijado en",
            "   `sources/`, sin mirar ninguna implementación: tus valores salen de la ley.",
            "2. Si tu cálculo era correcto y el texto no deja lugar a dudas, deja el caso como está",
            "   y abre una duda con `needs_adr: true` en tu cierre",
            f"   `docs/ticket_reports/{ticket.id}__oracle.json` explicando la divergencia.",
            "3. Si el error era tuyo (tramo mal leído, redondeo, frontera `u±0.01`), corrige el caso.",
            "",
            "No adaptes ningún caso a lo que devuelva el módulo: el valor del Oracle es que sus",
            "cifras se deducen del BOE y no de la implementación (`AGENTS.md` §5.2).",
        ]
    )
    return "\n".join(lines) + "\n"


def coder_feedback(ticket: Ticket, verdict: Verdict) -> str:
    """Mensaje de reintento para el Coder: su contrato, su typecheck y sus fallos."""
    lines = [
        f"[{ticket.id}] el cruce ciego sigue en rojo.",
        f"Tu módulo: {ticket.target_file} · tus tests: {ticket.test_file}.",
        "",
        "Lo que hay que corregir:",
    ]
    lines.extend(f"- {reason}" for reason in verdict.coder + verdict.shared)
    lines.extend(
        [
            "",
            "Reglas de la entrega (AGENTS.md §5):",
            "- Solo tu módulo y tu `test_file`; el fichero del Oracle no se toca.",
            "- Redondeo único al final (ADR 003 §3.d): arrastra en `decimal` y convierte a `money`",
            "  una sola vez.",
            "- Catala se detiene en el primer error de cada módulo: arregla uno y repite el mismo",
            "  comando hasta verde; no des por hecho que el que ves es el único.",
            "- Corrige el módulo, nunca la puerta: no borres, comentes ni relajes un caso o un umbral,",
            "  ni cambies un valor esperado para que cuadre con tu código (AGENTS.md §5.14). Si el BOE",
            "  no lo sostiene, abre la duda en `open_doubts` de tu cierre.",
            "- `clerk typecheck` global en verde y `clerk test` de tu módulo en verde.",
            f"- Cierre en `docs/ticket_reports/{ticket.id}__coder.json`.",
        ]
    )
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------------------------
# Verificación: verify-scope, cruce ciego y puerta de cierres
# --------------------------------------------------------------------------------------------


def verify_scope(
    worktree: Path,
    ticket: Ticket,
    role: str,
    *,
    base: str = BASE_BRANCH,
    run: Run | None = None,
    env: dict[str, str] | None = None,
) -> tuple[bool, str]:
    """`orchestrate_wave2.py verify-scope` dentro del worktree del rol. Devuelve (ok, mensaje)."""
    result = executor(run)(
        python_script(
            [
                "scripts/orchestrate_wave2.py",
                "verify-scope",
                ticket.id,
                "--role",
                role,
                "--base",
                base,
            ]
        ),
        worktree,
        None,
        env,
    )
    if result.returncode == 0:
        return True, ""
    paths = [line.strip() for line in result.output.splitlines() if line.strip().startswith("-")]
    detail = "; ".join(paths[:5]) or (result.output.strip().splitlines() or [""])[-1]
    return False, (
        f"`verify-scope --role {role}`: el agente tocó archivos fuera de su contrato "
        f"({detail or 'sin detalle'})"
    )


def cross_check(
    root: Path,
    ticket: Ticket,
    coder_branch: str,
    oracle_branch: str,
    *,
    base: str = BASE_BRANCH,
    run: Run | None = None,
    env: dict[str, str] | None = None,
) -> dict | None:
    """`scripts/cross_check_wave2.py --json` en su worktree desechable. None si no se puede leer.

    `env` es el devShell pre-calentado: el cruce arranca `nix develop --command clerk …` varias
    veces por ticket y, con el `nix` de guardia en `PATH`, esas llamadas no re-evalúan el flake.
    """
    result = executor(run)(
        python_script(
            [
                "scripts/cross_check_wave2.py",
                ticket.id,
                "--coder-branch",
                coder_branch,
                "--oracle-branch",
                oracle_branch,
                "--base",
                base,
                "--json",
            ]
        ),
        root,
        None,
        env,
    )
    text = (result.stdout or "").strip()
    if not text:
        return None
    try:
        report = json.loads(text)
    except json.JSONDecodeError:
        return None
    return report if isinstance(report, dict) else None


def escalation_reasons(worktree: Path, ticket: Ticket) -> list[str]:
    """Cierres del ticket que piden ADR o que dejan una comprobación en rojo.

    Se leen del worktree del agente (donde viven sus `docs/ticket_reports/`), no del repo base.
    """
    errors, _warnings, collection = collect_reports.collect(worktree, strict=False)
    reasons: list[str] = []
    for doubt in collection.doubts:
        if doubt.ticket_id != ticket.id:
            continue
        if doubt.needs_adr:
            reasons.append(f"duda con `needs_adr` ({doubt.role}): {doubt.summary}")
        elif doubt.severity == "alta":
            reasons.append(f"duda de severidad alta ({doubt.role}): {doubt.summary}")
    for summary in collection.reports:
        if summary.ticket_id == ticket.id and summary.checks_failed:
            reasons.append(
                f"el cierre del {summary.role} deja {summary.checks_failed} comprobación(es) en rojo"
            )
    for error in errors:
        if ticket.id in error:
            reasons.append(f"cierre inválido: {error}")
    return reasons


# --------------------------------------------------------------------------------------------
# La cola
# --------------------------------------------------------------------------------------------


@dataclass
class TicketOutcome:
    """Resultado de procesar un ticket en la cola."""

    ticket: Ticket
    status: str
    attempts: int = 0
    reasons: list[str] = field(default_factory=list)


class Wave2Queue:
    """Cola continua: semáforo de agentes, Coder + Oracle en paralelo y cruce automático."""

    def __init__(
        self,
        root: Path = ROOT,
        *,
        runner: object | None = None,
        slots: int = DEFAULT_MAX_WORKERS,
        max_retries: int = DEFAULT_MAX_RETRIES,
        base: str = BASE_BRANCH,
        state: QueueState | None = None,
        run: Run | None = None,
        sleep: Callable[[float], None] = time.sleep,
        backoff_base: float = DEFAULT_BACKOFF_BASE,
        max_backoff: float = DEFAULT_MAX_BACKOFF,
        backoff_retries: int = DEFAULT_BACKOFF_RETRIES,
        auto_merge: bool = False,
        verify: Callable[..., tuple[bool, str]] | None = None,
        cross: Callable[..., dict | None] | None = None,
        escalate: Callable[[Path, Ticket], list[str]] | None = None,
        worktrees: WorktreeFactory | None = None,
        thinking_policy: str = DEFAULT_THINKING_POLICY,
        nix: NixEnvironment | None = None,
        ccaa: Sequence[str] = (),
        exclude_ccaa: Sequence[str] = (),
        cleanup_worktrees: bool = True,
        watch: bool = False,
        watch_interval: float = DEFAULT_WATCH_INTERVAL,
        watch_fetch: bool = False,
        auto_push_every: int = DEFAULT_AUTO_PUSH_EVERY,
        log: Callable[[str], None] = print,
    ):
        if thinking_policy not in THINKING_POLICIES:
            raise ValueError(
                f"política de thinking desconocida: '{thinking_policy}'. "
                f"Válidas: {', '.join(THINKING_POLICIES)}"
            )
        if slots < 1 or slots > MAX_WORKERS_LIMIT:
            raise ValueError(
                f"--max-workers fuera de rango: {slots} (1 a {MAX_WORKERS_LIMIT}; por defecto "
                f"{DEFAULT_MAX_WORKERS})"
            )
        if watch_interval <= 0:
            raise ValueError(
                f"--watch-interval tiene que ser mayor que 0: {watch_interval:g} "
                f"(por defecto {DEFAULT_WATCH_INTERVAL:g})"
            )
        if auto_push_every < 0:
            raise ValueError(
                f"--auto-push-every no puede ser negativo: {auto_push_every} "
                "(0 lo desactiva)"
            )
        self.root = root
        self.runner = runner if runner is not None else T3Runner(root, run=run)
        self.slots = slots
        self.agents_per_ticket = min(AGENTS_PER_TICKET, slots)
        # Un ticket ocupa dos agentes: su pool es la mitad del semáforo y el semáforo es el que
        # manda cuando coincide con varios tickets a la vez.
        self.ticket_workers = max(1, slots // self.agents_per_ticket)
        self.max_retries = max_retries
        self.base = base
        self.state = state if state is not None else QueueState(path=state_path_of(root))
        self.run = executor(run)
        self.sleep = sleep
        self.backoff_base = backoff_base
        self.max_backoff = max_backoff
        self.backoff_retries = backoff_retries
        self.auto_merge = auto_merge
        self.verify = verify or verify_scope
        self.cross = cross or cross_check
        self.escalate = escalate or escalation_reasons
        self.worktrees = worktrees or WorktreeFactory(root, run=run, base=base)
        self.thinking_policy = thinking_policy
        self.nix = nix if nix is not None else NixEnvironment(root)
        self.ccaa = tuple(slug for slug in ccaa if slug)
        self.exclude_ccaa = tuple(slug for slug in exclude_ccaa if slug)
        # Sin `--cleanup-worktrees` los worktrees se quedan (el disco libre de `dev-machine` no
        # aguanta 15 checkouts vivos). Un ticket escalado los conserva siempre: hacen falta para
        # inspeccionarlo.
        self.cleanup_worktrees = cleanup_worktrees
        # Demonio continuo y respaldo por lotes de la 2C (ver el docstring del módulo).
        self.watch = watch
        self.watch_interval = watch_interval
        self.watch_fetch = watch_fetch
        self.auto_push_every = auto_push_every
        # Fusiones exitosas desde el último `git push origin <base>` (solo con `--auto-push-every`):
        # `merges_since_push` cuenta las del lote en curso y `unpushed_merges` las que aún no están
        # en el remoto (no se limpia si el push falla, para que el drenaje lo reintente).
        self.merges_since_push = 0
        self.unpushed_merges = 0
        self._push_lock = threading.RLock()
        self.environment: dict[str, str] | None = None
        self._prepared = False
        self.log = log
        self._semaphore = threading.BoundedSemaphore(slots)
        self._state_lock = threading.RLock()
        self._worktree_lock = threading.RLock()
        self.worktree_paths: dict[tuple[str, str], Path] = {}
        self.workspaces: dict[tuple[str, str], Workspace] = {}

    # -- plan y reanudación -------------------------------------------------------------------

    def discovery(self) -> Discovery:
        """Backlog descubierto, reducido al reparto de `--ccaa`/`--exclude-ccaa`."""
        return filter_discovery(
            discover(self.root), include=self.ccaa, exclude=self.exclude_ccaa
        )

    def plan(self) -> Plan:
        """Plan de cola sobre el backlog real, el reparto pedido y el estado persistente."""
        return plan_of(self.discovery(), self.state)

    def reload_state(self) -> None:
        """Recarga el estado de disco antes de cada ciclo del demonio.

        Un `ESCALATE_OPUS` que Opus resolvió a mano o un `NOT_FROZEN` que el Planner acaba de
        congelar cambian en disco, no en memoria: sin esta recarga el demonio no los vería nunca.
        Con la cola sin fichero de estado (`--state` a `None` en tests) no hay nada que recargar.
        """
        path = self.state.path
        if path is None:
            return
        self.state = QueueState.load(path)

    def in_scope(self, ticket: Ticket, wanted: set[str] | None = None) -> bool:
        """El ticket entra en el alcance del demonio: `--ccaa`, `--exclude-ccaa` y `--tickets`.

        El alcance importa en el reparto por territorios de la 2C: `main` lleva los cuatro
        fragmentos forales congelados, pero el demonio de `dev-machine` solo debe lanzar los de su
        territorio (los demás son de la otra máquina). El reparto por comunidad ya lo aplica
        `discovery()` con `filter_discovery()`; aquí se repite para los planes que no pasan por él.
        """
        if self.ccaa and ticket.ccaa not in self.ccaa:
            return False
        if ticket.ccaa in self.exclude_ccaa:
            return False
        return not wanted or ticket.id in wanted

    def resume(self) -> list[str]:
        """Devuelve a `READY` los tickets que quedaron en vuelo: un corte no los pierde.

        Además apunta qué roles tienen ya commits sobre la base. Tras un `resume()` las ramas
        `wave2/<id>/coder|oracle` suelen existir con la entrega dentro: relanzarlas haría que T3
        rechazara la rama preexistente y el ticket escalaría en falso, así que el lanzamiento solo
        arranca al rol que falta (`_launch_pair`).
        """
        resumed: list[str] = []
        with self._state_lock:
            for ticket_id, ticket_state in self.state.tickets.items():
                if ticket_state.status in INTERRUPTED_STATUSES:
                    ticket_state.status = "READY"
                    ticket_state.note("reanudado tras un corte")
                    resumed.append(ticket_id)
        # Fuera del cerrojo: cada ticket pregunta a git qué ramas ya llevan commits.
        for ticket_id in resumed:
            self._note_deliveries(ticket_id)
        if resumed:
            with self._state_lock:
                self.state.save()
        return sorted(resumed)

    def _registered_branch(self, ticket_id: str, role: str) -> str:
        """Rama que el estado recuerda del rol (puede ser la canónica o una `-rN`)."""
        ticket_state = self.state.ticket(ticket_id)
        return ticket_state.coder_branch if role == "coder" else ticket_state.oracle_branch

    def _note_deliveries(self, ticket_id: str) -> None:
        """Apunta en el estado qué ramas del ticket ya llevan commits por delante de la base."""
        ticket_state = self.state.ticket(ticket_id)
        for role in ("coder", "oracle"):
            delivery = delivered_role_branch(
                self.root,
                ticket_id,
                role,
                self._registered_branch(ticket_id, role),
                self.base,
                self.run,
            )
            if delivery.delivered:
                ticket_state.note(
                    f"{role}: `{delivery.branch}` ya lleva {delivery.commits} commit(s) sobre "
                    f"`{self.base}`; no se relanza"
                )

    def delivery_of(self, ticket: Ticket, role: str) -> RoleDelivery:
        """Rama del rol que ya lleva commits sobre la base (la registrada o la canónica)."""
        return delivered_role_branch(
            self.root,
            ticket.id,
            role,
            self._registered_branch(ticket.id, role),
            self.base,
            self.run,
        )

    def _branch_to_launch(self, ticket: Ticket, role: str) -> str:
        """Rama libre para lanzar al rol, limpiando antes el worktree huérfano si está vacío.

        Una rama que existe con 0 commits por delante de la base es un worktree huérfano de un
        arranque roto: si su worktree está limpio se retira, y en cualquier caso el lanzamiento usa
        el siguiente sufijo `-rN` libre para que `t3 thread start --branch` no falle ni escale.
        """
        registered = self._registered_branch(ticket.id, role)
        ticket_state = self.state.ticket(ticket.id)
        for branch in role_branch_candidates(ticket.id, role, registered):
            if not branch_exists(self.root, branch, self.run):
                continue
            if clean_orphan_worktree(self.root, branch, self.run):
                self.log(
                    f"[{ticket.id}] {role}: worktree huérfano de `{branch}` "
                    f"(0 commits sobre `{self.base}`) retirado"
                )
            ticket_state.note(
                f"{role}: `{branch}` existe sin commits sobre la base; se lanza en un sufijo libre"
            )
        return free_role_branch(self.root, ticket.id, role, registered, self.run)

    # -- backoff exponencial ------------------------------------------------------------------

    def backoff_delay(self, attempt: int) -> float:
        """Retardo exponencial del intento `attempt` (base, 2·base, 4·base… con tope)."""
        if attempt < 1:
            return 0.0
        return min(self.backoff_base * (2 ** (attempt - 1)), self.max_backoff)

    def _launch(
        self,
        ticket: Ticket,
        role: str,
        prompt: str,
        *,
        branch: str,
        base: str | None = None,
        thinking: str = THINKING_CAREFUL,
    ) -> AgentRun:
        """Lanza un agente reintentando con *backoff* mientras el proveedor diga 429 o timeout."""
        problems = ticket.launch_problems
        if problems:
            # Segunda línea de defensa: `plan_of` ya no lo pone en `READY`, pero un estado reanudado o
            # una llamada directa no pueden arrancar un proceso de un contrato bloqueado (ADR 038
            # §17.10).
            raise RuntimeError("no se lanza: " + "; ".join(problems))
        last = AgentRun(ok=False, output="el runner no respondió")
        for attempt in range(1, self.backoff_retries + 1):
            last = self.runner.launch(
                ticket, role, prompt, base=base or self.base, branch=branch, thinking=thinking
            )
            if last.kind not in RETRYABLE_KINDS or attempt >= self.backoff_retries:
                break
            delay = self.backoff_delay(attempt)
            with self._state_lock:
                self.state.ticket(ticket.id).note(
                    f"{role}: {last.kind} en el intento {attempt}; backoff {delay:g}s"
                )
            self.log(
                f"[{ticket.id}] {role}: {last.kind} (intento {attempt}); reintento en {delay:g}s"
            )
            self.sleep(delay)
        return last

    def _send(self, ticket: Ticket, role: str, thread_id: str, message: str) -> AgentRun:
        """Reenvía el *feedback* al mismo hilo, con el mismo tratamiento de 429 y timeouts."""
        last = AgentRun(thread_id=thread_id, ok=True)
        if not thread_id:
            return last
        for attempt in range(1, self.backoff_retries + 1):
            last = self.runner.send(thread_id, message)
            if last.kind not in RETRYABLE_KINDS or attempt >= self.backoff_retries:
                break
            delay = self.backoff_delay(attempt)
            with self._state_lock:
                self.state.ticket(ticket.id).note(
                    f"{role}: {last.kind} al reenviar (intento {attempt}); backoff {delay:g}s"
                )
            self.sleep(delay)
        return last

    # -- worktrees ----------------------------------------------------------------------------

    def _worktree_for(
        self,
        ticket: Ticket,
        role: str,
        run: "AgentRun",
        branch: str,
        base: str | None = None,
        *,
        existing: bool = False,
    ) -> Path:
        """Ruta del worktree del rol: la que declara el runner o una que crea la cola.

        En `dev-machine` el worktree lo crea el servidor de T3 (`--worktree <base> --branch <rama>`)
        y su ruta llega en `AgentRun.worktree`; aquí solo se recuerda. Si el runner no la declara
        (`MockRunner`), la cola la crea con `mktemp -d` y su propia rama, sin duplicar el trabajo.

        `existing=True` es el rol que se reutiliza tras un corte: su rama ya lleva la entrega, así
        que se hace un worktree sobre ella en vez de crear una rama nueva.
        """
        workspace: Workspace
        if run.worktree:
            workspace = Workspace(path=Path(run.worktree), branch=branch, created=True)
        else:
            workspace = (
                self.worktrees.reuse(branch)
                if existing
                else self.worktrees.create(branch, base or self.base)
            )
            if not workspace.created or workspace.path is None:
                raise RuntimeError(
                    f"[{ticket.id}] no se pudo crear el worktree del {role}: "
                    + "; ".join(workspace.problems)
                )
        with self._worktree_lock:
            self.workspaces[(ticket.id, role)] = workspace
            self.worktree_paths[(ticket.id, role)] = workspace.path
        return workspace.path

    def worktree_of(self, ticket_id: str, role: str) -> Path | None:
        """Ruta del worktree de un rol, o None si no se llegó a crear."""
        with self._worktree_lock:
            return self.worktree_paths.get((ticket_id, role))

    def release_worktrees(self, ticket_id: str) -> list[str]:
        """Elimina los worktrees del ticket cuando su rama ya lleva la entrega."""
        with self._worktree_lock:
            workspaces = [
                self.workspaces.pop(key) for key in list(self.workspaces) if key[0] == ticket_id
            ]
            for key in [key for key in self.worktree_paths if key[0] == ticket_id]:
                self.worktree_paths.pop(key, None)
        problems: list[str] = []
        for workspace in workspaces:
            self.worktrees.remove(workspace)
            problems.extend(workspace.problems)
        return problems

    # -- un ticket ----------------------------------------------------------------------------

    def _launch_pair(self, ticket: Ticket) -> tuple[AgentRun, AgentRun]:
        """Lanza solo los roles que no tienen entrega en git; los entregados se reutilizan.

        Tras un corte, `resume()` devuelve el ticket a `READY` pero sus ramas
        `wave2/<id>/coder|oracle` suelen llevar ya los commits (a veces los dos). Relanzarlas hace
        que T3 rechace la rama preexistente y el ticket escale en falso, así que se mira git antes
        de gastar cuota: con los dos roles entregados se va directo a `verify-scope` y al cruce;
        con uno, se lanza solo el que falta y el entregado se reutiliza tal cual.
        """
        coder_prompt = orchestrate_wave2.build_coder_prompt(self.root, ticket.raw, ticket.backlog)
        oracle_prompt = orchestrate_wave2.build_oracle_prompt(self.root, ticket.raw, ticket.backlog)
        ticket_state = self.state.ticket(ticket.id)
        thinking = thinking_for(ticket, 1, self.thinking_policy)
        ticket_state.thinking = thinking
        self.log(
            f"[{ticket.id}] thinking={thinking} ({self.thinking_policy}; "
            f"{'cálculo fino' if requires_careful_thinking(ticket) else 'deducción estándar'})"
        )

        prompts = {"coder": coder_prompt, "oracle": oracle_prompt}
        results: dict[str, AgentRun] = {}
        branches: dict[str, str] = {}
        reused: set[str] = set()
        pending: list[tuple[str, str, str]] = []
        for role in ("coder", "oracle"):
            delivery = self.delivery_of(ticket, role)
            if delivery.delivered:
                branches[role] = delivery.branch
                reused.add(role)
                results[role] = AgentRun(ok=True, branch=delivery.branch)
                ticket_state.note(
                    f"{role}: se reutiliza `{delivery.branch}` ({delivery.commits} commit(s) sobre "
                    f"`{self.base}`); no se relanza"
                )
                self.log(
                    f"[{ticket.id}] {role}: ya tiene entrega en `{delivery.branch}` "
                    f"({delivery.commits} commit(s) sobre `{self.base}`); no se relanza"
                )
                continue
            branches[role] = self._branch_to_launch(ticket, role)
            pending.append((role, prompts[role], branches[role]))
        ticket_state.coder_branch = branches["coder"]
        ticket_state.oracle_branch = branches["oracle"]

        def launch(role: str, prompt: str, branch: str) -> None:
            try:
                results[role] = self._launch(
                    ticket, role, prompt, branch=branch, thinking=thinking
                )
            except Exception as error:  # noqa: BLE001  (un rol caído no tumba al otro)
                results[role] = AgentRun(ok=False, output=f"el runner falló: {error}")

        if self.agents_per_ticket < AGENTS_PER_TICKET or len(pending) < AGENTS_PER_TICKET:
            # Con un solo permiso de agente los dos roles no caben a la vez: se encadenan en vez
            # de saltarse el semáforo, que es el techo real de agentes en vuelo.
            for role, prompt, branch in pending:
                launch(role, prompt, branch)
        else:
            threads = [
                threading.Thread(
                    target=launch, args=pair, name=f"{ticket.id}-{pair[0]}", daemon=True
                )
                for pair in pending
            ]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
        coder_run = results.get("coder") or AgentRun(ok=False, output="el Coder no arrancó")
        oracle_run = results.get("oracle") or AgentRun(ok=False, output="el Oracle no arrancó")

        for role, run in (("coder", coder_run), ("oracle", oracle_run)):
            if run.thread_id:
                if role == "coder":
                    ticket_state.coder_thread = run.thread_id
                else:
                    ticket_state.oracle_thread = run.thread_id
            try:
                self._worktree_for(
                    ticket, role, run, branches[role], self.base, existing=role in reused
                )
            except RuntimeError as error:
                # Sin worktree no hay `verify-scope` ni cruce: el ticket no puede seguir.
                raise RuntimeError(str(error)) from error
        return coder_run, oracle_run

    def prepare_environment(self) -> dict[str, str] | None:
        """Pre-calienta el devShell una sola vez y devuelve el entorno para las verificaciones."""
        prepared = self.nix.prepare(self.run)
        self.environment = self.nix.environ()
        self.log(self.nix.describe())
        return self.environment if prepared else None

    def _relaunch(
        self, ticket: Ticket, role: str, prompt: str, *, thinking: str, attempt: int
    ) -> AgentRun:
        """Relanza un rol con otro `thinking`: rama nueva basada en la anterior, mismo trabajo.

        `t3 thread send` no acepta `--option`, así que subir de `low` a `high` no se puede hacer
        sobre el hilo vivo. La rama anterior hace de base (`--worktree <rama>`), de modo que el
        agente arranca con el trabajo del intento anterior y con el razonamiento que necesita.
        """
        ticket_state = self.state.ticket(ticket.id)
        current = ticket_state.coder_branch if role == "coder" else ticket_state.oracle_branch
        branch = free_branch_name(self.root, attempt_branch(current, attempt), self.run)
        self.log(f"[{ticket.id}] {role}: relanzado con thinking={thinking} en `{branch}`")
        run = self._launch(
            ticket, role, prompt, branch=branch, base=current, thinking=thinking
        )
        if role == "coder":
            ticket_state.coder_branch = branch
            if run.thread_id:
                ticket_state.coder_thread = run.thread_id
        else:
            ticket_state.oracle_branch = branch
            if run.thread_id:
                ticket_state.oracle_thread = run.thread_id
        self._worktree_for(ticket, role, run, branch, current)
        return run

    def process(self, ticket: Ticket) -> TicketOutcome:
        """Bucle completo de un ticket, con los permisos de agente del semáforo reservados."""
        acquired = self.semaphore_for_ticket()
        try:
            return self._process(ticket)
        finally:
            for _permit in range(acquired):
                self._semaphore.release()

    def semaphore_for_ticket(self) -> int:
        """Reserva los permisos de agente de un ticket en el semáforo y devuelve cuántos son.

        `threading.Semaphore` no admite reservar varios permisos de golpe (`acquire` no tiene
        cuenta), así que se piden de uno en uno: el semáforo es el techo real de agentes en vuelo.
        """
        for _permit in range(self.agents_per_ticket):
            self._semaphore.acquire()
        return self.agents_per_ticket

    def _process(self, ticket: Ticket) -> TicketOutcome:
        ticket_state = self.state.ticket(ticket.id)
        if ticket_state.status in DONE_STATUSES or ticket_state.status == "ESCALATE_OPUS":
            return TicketOutcome(ticket, ticket_state.status, ticket_state.attempts)

        ticket_state.status = "RUNNING"
        ticket_state.note("lanzado")
        with self._state_lock:
            self.state.save()

        try:
            coder_run, oracle_run = self._launch_pair(ticket)
        except Exception as error:  # noqa: BLE001  (worktree, prompt o runner)
            return self._escalate(ticket, [str(error)], infra=True)

        verdict = Verdict()
        for attempt in range(1, self.max_retries + 2):
            ticket_state.attempts = attempt
            ticket_state.status = "CROSS_CHECKING"
            with self._state_lock:
                self.state.save()

            coder_scope = oracle_scope = ""
            if coder_run.ok:
                _, coder_scope = self.verify(
                    self.worktree_of(ticket.id, "coder") or self.root,
                    ticket,
                    "coder",
                    base=self.base,
                    env=self.environment,
                )
            if oracle_run.ok:
                _, oracle_scope = self.verify(
                    self.worktree_of(ticket.id, "oracle") or self.root,
                    ticket,
                    "oracle",
                    base=self.base,
                    env=self.environment,
                )
            report = None
            if coder_run.ok and oracle_run.ok and not coder_scope and not oracle_scope:
                report = self.cross(
                    self.root,
                    ticket,
                    ticket_state.coder_branch,
                    ticket_state.oracle_branch,
                    base=self.base,
                    env=self.environment,
                )
            verdict = judge(ticket, report, coder_scope=coder_scope, oracle_scope=oracle_scope)
            if not coder_run.ok:
                verdict.coder.append("tu agente terminó con error: no hay entrega que verificar")
                verdict.ok = False
            if not oracle_run.ok:
                verdict.oracle.append("tu agente terminó con error: no hay entrega que verificar")
                verdict.ok = False

            self.log(
                f"[{ticket.id}] intento {attempt}: "
                + ("verde" if verdict.ok else "rojo")
            )
            if verdict.ok:
                closure = self._closure_reasons(ticket)
                if closure:
                    return self._escalate(
                        ticket, ["el cierre pide ADR o deja una comprobación en rojo"] + closure
                    )
                return self._ready(ticket)

            reasons = verdict.coder + verdict.oracle + verdict.shared
            if attempt > self.max_retries:
                return self._escalate(
                    ticket, [f"discrepancia persistente tras {attempt} intento(s)"] + reasons
                )
            # Sin hilo vivo se relanza sobre la rama registrada; solo se escala si no hay ni hilo
            # ni rama (un ticket que nunca llegó a lanzarse no debería estar aquí).
            if not (
                ticket_state.coder_thread
                or ticket_state.oracle_thread
                or ticket_state.coder_branch
                or ticket_state.oracle_branch
            ):
                return self._escalate(
                    ticket,
                    ["no hay hilo ni rama a la que reencauzar el reintento"] + reasons,
                    infra=True,
                )
            self._retry(ticket, verdict, attempt + 1)

        return self._escalate(ticket, ["sin veredicto tras los reintentos"], infra=True)

    def _retry(self, ticket: Ticket, verdict: Verdict, next_attempt: int) -> None:
        """Reenvía el *feedback* a cada rol, subiendo el `thinking` si toca.

        Dos caminos, porque el binario manda:

        - Si el `thinking` no cambia (p. ej. política `high`, o ya se subió), se reencauza el
          *feedback* al hilo vivo con `t3 thread send`: el agente conserva su contexto.
        - Si sube (`adaptive`: `low` → `high`), `thread send` no admite `--option`, así que se
          relanza el rol en una rama derivada de la suya con el *feedback* como mensaje inicial.
          Por el mismo camino va un rol sin hilo: su rama se reutilizó tras un corte y no hay
          contexto vivo al que reenviar, así que se relanza sobre ella.
        """
        ticket_state = self.state.ticket(ticket.id)
        target = thinking_for(ticket, next_attempt, self.thinking_policy)
        escalate = target != ticket_state.thinking
        ticket_state.thinking = target
        ticket_state.note(
            f"reintento {next_attempt} con thinking={target}"
            + (" (relanzado)" if escalate else "")
        )
        with self._state_lock:
            self.state.save()

        if verdict.oracle:
            extra = [
                ticket_state.coder_branch,
                str(self.worktree_of(ticket.id, "coder") or ""),
            ]
            oracle_message = oracle_feedback(ticket, verdict, extra_forbidden=extra)
            # Red de seguridad: si el mensaje filtra algo del Coder, no se envía y se escala.
            assert_oracle_isolation(oracle_message, ticket, extra_forbidden=extra)
        else:
            oracle_message = ""

        jobs: list[tuple[str, str]] = []
        if verdict.coder or verdict.shared:
            jobs.append(("coder", coder_feedback(ticket, verdict)))
        if verdict.oracle:
            jobs.append(("oracle", oracle_message))

        threads: list[threading.Thread] = []
        for role, message in jobs:
            thread_id = (
                ticket_state.coder_thread if role == "coder" else ticket_state.oracle_thread
            )
            if escalate or not thread_id:
                threads.append(
                    threading.Thread(
                        target=self._relaunch,
                        args=(ticket, role, message),
                        kwargs={"thinking": target, "attempt": next_attempt},
                        daemon=True,
                    )
                )
            else:
                threads.append(
                    threading.Thread(
                        target=self._send,
                        args=(ticket, role, thread_id, message),
                        daemon=True,
                    )
                )
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

    def _closure_reasons(self, ticket: Ticket) -> list[str]:
        """Cierres del ticket en los dos worktrees (el Coder y el Oracle tienen cada uno el suyo)."""
        reasons: list[str] = []
        for role in ("coder", "oracle"):
            worktree = self.worktree_of(ticket.id, role)
            if worktree is None or not worktree.exists():
                continue
            reasons.extend(self.escalate(worktree, ticket))
        return sorted(dict.fromkeys(reasons))

    def _ready(self, ticket: Ticket) -> TicketOutcome:
        """El ticket cruzó: `READY_TO_MERGE` o integración inmediata con `flock`."""
        ticket_state = self.state.ticket(ticket.id)
        ticket_state.status = "READY_TO_MERGE"
        ticket_state.note("cruce en verde")
        with self._state_lock:
            self.state.save()
        self.log(f"[{ticket.id}] READY_TO_MERGE (intentos {ticket_state.attempts})")
        reasons: list[str] = []
        merged = True
        if self.auto_merge:
            merged, detail = self.merge(ticket)
            ticket_state.status = "MERGED" if merged else "READY_TO_MERGE"
            ticket_state.last_error = detail
            ticket_state.note("integrado" if merged else f"la integración falló: {detail}")
            with self._state_lock:
                self.state.save()
            self.log(
                f"[{ticket.id}] {'MERGED' if merged else 'READY_TO_MERGE'} {detail}".rstrip()
            )
            if detail:
                reasons.append(detail)
        # Los worktrees solo se borran cuando la entrega ya está en la base (o cruzó y nadie pidió
        # auto-merge). Una fusión fallida y un ticket escalado los conservan: son la única forma
        # de inspeccionarlos después.
        if merged and self.cleanup_worktrees:
            problems = self.release_worktrees(ticket.id)
            if problems:
                reasons.extend(problems)
                self.log(f"[{ticket.id}] aviso al limpiar worktrees: {'; '.join(problems)}")
        else:
            self.log(f"[{ticket.id}] worktrees conservados")
        return TicketOutcome(ticket, ticket_state.status, ticket_state.attempts, reasons)

    def merge(self, ticket: Ticket) -> tuple[bool, str]:
        """Integra las dos ramas del ticket en la base, bajo `flock` (`AGENTS.md` §1.6)."""
        ticket_state = self.state.ticket(ticket.id)
        try:
            with self.integration_lock():
                for branch in (ticket_state.coder_branch, ticket_state.oracle_branch):
                    merged = self.run(
                        ["git", "merge", "--no-ff", "--no-edit", branch], self.root, None
                    )
                    if merged.returncode != 0:
                        self.run(["git", "merge", "--abort"], self.root, None)
                        return False, f"la fusión de '{branch}' falló: {merged.output.strip()}"
                # El push va **dentro** del mismo `flock`: dos tickets no pueden empujar a la vez
                # ni empujar mientras otro está fusionando.
                self.note_merge()
        except RuntimeError as error:  # sin `fcntl`
            return False, str(error)
        return True, ""

    @contextlib.contextmanager
    def integration_lock(self):
        """`flock` exclusivo de integración: lo comparten `merge()` y el push de la base."""

        lock_path = self.root / LOCK_FILE
        lock_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            import fcntl
        except ImportError:  # pragma: no cover  (POSIX siempre en el devShell de Quod)
            raise RuntimeError("sin `fcntl`: no se puede integrar con `flock`") from None
        with open(lock_path, "w", encoding="utf-8") as lock:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(lock.fileno(), fcntl.LOCK_UN)

    def note_merge(self) -> None:
        """Suma una fusión al lote y empuja la base si se alcanzó `--auto-push-every`.

        Se llama con el `flock` de integración tomado (`merge()`), así que el contador y el push
        son atómicos respecto de las demás fusiones.
        """
        if not (self.auto_merge and self.auto_push_every > 0):
            return
        with self._push_lock:
            self.merges_since_push += 1
            self.unpushed_merges += 1
            due = self.merges_since_push >= self.auto_push_every
        if due:
            self.push_base()

    def flush_push(self) -> bool:
        """Empuja lo que quede del lote al cerrar la ronda (drenaje de la cola)."""
        if not (self.auto_merge and self.auto_push_every > 0):
            return False
        if self.unpushed_merges <= 0:
            return False
        try:
            with self.integration_lock():
                return self.push_base()
        except RuntimeError as error:  # sin `fcntl`
            self.log(f"aviso: sin `flock` no se puede empujar la base: {error}")
            return False

    def push_base(self) -> bool:
        """`git push origin <base>`; un fallo es un aviso, nunca un escalado ni un aborto.

        Se llama con el `flock` de integración tomado. El contador del lote se reinicia en cada
        intento —una red caída reintenta cada `N` fusiones, no en cada fusión, que sería un
        `git push` fallando durante 30 s dentro del cerrojo— y `unpushed_merges` solo se limpia si
        el push sale bien: eso es lo que hace que el drenaje vuelva a intentar el lote entero.
        """
        with self._push_lock:
            pending = self.unpushed_merges
            self.merges_since_push = 0
        if pending <= 0:
            return False
        result = self.run(["git", "push", "origin", self.base], self.root, None)
        if result.returncode != 0:
            detail = (result.output.strip().splitlines() or ["sin detalle"])[-1]
            self.log(
                f"aviso: `git push origin {self.base}` falló ({detail}); "
                f"{pending} fusión(es) sin empujar, se reintenta en el siguiente lote"
            )
            return False
        with self._push_lock:
            self.unpushed_merges = max(0, self.unpushed_merges - pending)
        self.log(f"`git push origin {self.base}`: {pending} fusión(es) empujadas")
        return True

    def _escalate(
        self, ticket: Ticket, reasons: list[str], *, infra: bool = False
    ) -> TicketOutcome:
        """Marca el ticket para Opus y deja un informe resumido en `_target/wave2_escalations/`."""
        ticket_state = self.state.ticket(ticket.id)
        ticket_state.status = "ESCALATE_OPUS"
        ticket_state.last_error = "; ".join(reasons[:4])
        ticket_state.note("escalado a Opus: " + "; ".join(reasons[:2]))
        with self._state_lock:
            self.state.save()
        path = self._write_escalation(ticket, reasons, infra=infra)
        self.log(f"[{ticket.id}] ESCALATE_OPUS · informe {path}")
        return TicketOutcome(ticket, "ESCALATE_OPUS", ticket_state.attempts, reasons)

    def _write_escalation(self, ticket: Ticket, reasons: list[str], *, infra: bool) -> str:
        """Informe de escalado: lo que Opus necesita para decidir sin releer todo el cruce."""
        ticket_state = self.state.ticket(ticket.id)
        directory = self.root / ESCALATION_DIR
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{ticket.id}.md"
        coder_worktree = self.worktree_of(ticket.id, "coder")
        oracle_worktree = self.worktree_of(ticket.id, "oracle")
        lines = [
            f"# Escalado a Opus · {ticket.id}",
            "",
            f"- Comunidad: `{ticket.ccaa}` · lote `{ticket.batch}` · {ticket.closing_label}",
            f"- Módulo: `{ticket.target_file}` (`{ticket.module_name}`)",
            f"- Tests del Coder: `{ticket.test_file}`",
            f"- Tests del Oracle: `{ticket.oracle_test_file}`",
            f"- Artículos: {', '.join(ticket.articles) or '—'}",
            f"- Intentos: {ticket_state.attempts} · motivo: "
            f"{'infraestructura' if infra else 'discrepancia o needs_adr'}",
            f"- Ramas: `{ticket_state.coder_branch}` (Coder) y "
            f"`{ticket_state.oracle_branch}` (Oracle)",
            f"- Worktrees: `{coder_worktree or '—'}` (Coder), "
            f"`{oracle_worktree or '—'}` (Oracle)",
            "",
            "## Por qué se escala",
            "",
        ]
        lines.extend(f"- {reason}" for reason in reasons)
        lines.extend(
            [
                "",
                "## Qué tiene que decidir Opus",
                "",
                "1. ¿La divergencia es del Coder (implementación) o del Oracle (caso mal calculado)?",
                "2. Si es del Planner (la spec congelada contra el BOE), abrir ADR y recongelar el",
                "   fragmento antes de volver a encolar el ticket.",
                "3. Si es de infraestructura (worktree, `clerk`, red), relanzar sin tocar el backlog.",
                "",
                "El informe no incluye el código del Coder: el aislamiento del Oracle se mantiene",
                "aunque el ticket se revise a mano (`AGENTS.md` §5.2, §5.13).",
            ]
        )
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path.relative_to(self.root).as_posix()

    # -- la flota -----------------------------------------------------------------------------

    def run_queue(
        self,
        selected: Iterable[str] | None = None,
        max_watch_cycles: int | None = None,
    ) -> list[TicketOutcome]:
        """Bucle continuo: mantiene el semáforo lleno hasta que no quede nada lanzable.

        Sin `--watch` hace una sola pasada: descubre, lanza y sale cuando se vacía la cola. Con
        `--watch` repite el ciclo mientras quede algo abierto en el alcance seleccionado, durmiendo
        `watch_interval` entre pasadas y recargando el estado de disco (un ticket desbloqueado por
        una integración o por un ADR arranca solo). `max_watch_cycles` acota el número de esperas:
        es lo que permite probar el demonio sin dormir ni quedarse dentro de un bucle infinito.
        """
        if not self._prepared:
            # Una sola evaluación del devShell para toda la tanda (si `--cache-nix-env`).
            self.prepare_environment()
            self._prepared = True
        wanted = set(selected or ())
        outcomes: list[TicketOutcome] = []
        cycles = 0
        try:
            while True:
                self.reload_state()
                plan = self.plan()
                discovery = plan.discovery
                candidates = [
                    row.ticket
                    for row in plan.rows
                    if row.status in ("READY", "PENDING") and self.in_scope(row.ticket, wanted)
                ]
                done = set(discovery.integrated) | {
                    ticket_id
                    for ticket_id, ticket_state in self.state.tickets.items()
                    if ticket_state.status in DONE_STATUSES
                }
                # `finished` es de este ciclo y no del demonio entero: lo que se cierra queda fuera
                # por `done`, y un ticket que Opus sacó de `ESCALATE_OPUS` tiene que poder volver a
                # la cola sin reiniciar el proceso.
                finished: set[str] = set()
                self.log(
                    f"Cola: {len(candidates)} ticket(s) encolables · {self.slots} agentes "
                    f"({self.ticket_workers} ticket(s) a la vez)"
                )
                self._drain(candidates, discovery, done, finished, outcomes)

                blocked = [ticket.id for ticket in candidates if ticket.id not in finished]
                if blocked:
                    self.log(f"Bloqueados por depends_on: {', '.join(sorted(blocked))}")
                # Respaldo por lotes: lo que quede sin empujar al cerrar la ronda sale ahora.
                self.flush_push()
                if not self.watch:
                    break
                # El plan se rehace **después** del drenaje: con el de antes de lanzar, el demonio
                # se quedaría esperando un ticket que este mismo ciclo acaba de cerrar.
                waiting = self.watch_pending(self.plan(), wanted)
                if not waiting:
                    self.log(
                        "watch: no queda ningún ticket abierto en el alcance "
                        "(todo en MERGED/READY_TO_MERGE o integrado): se cierra la cola"
                    )
                    break
                if max_watch_cycles is not None and cycles >= max_watch_cycles:
                    self.log(
                        f"watch: {max_watch_cycles} ciclo(s) de espera agotados con "
                        f"{len(waiting)} ticket(s) abiertos ({self.watch_breakdown(waiting)}): "
                        "se cierra la cola"
                    )
                    break
                cycles += 1
                self.watch_wait(waiting)
        except KeyboardInterrupt:
            # SIGINT/SIGTERM delante de un demonio de horas: se cierra sin dejar el estado a medias.
            # Lo que estaba en vuelo queda en `RUNNING`/`CROSS_CHECKING` y `resume()` lo devuelve a
            # `READY` al arrancar de nuevo.
            with self._state_lock:
                self.state.save()
            self.log(
                "watch: interrumpido por señal; el estado queda guardado en "
                f"`{self.state.path if self.state.path is not None else '(sin fichero)'}` y se "
                "reanuda al volver a arrancar"
            )
        return outcomes

    def _drain(
        self,
        candidates: list[Ticket],
        discovery: Discovery,
        done: set[str],
        finished: set[str],
        outcomes: list[TicketOutcome],
    ) -> None:
        """Vacía la cola lanzable de este ciclo: lanza mientras quepa y recoge lo que termina."""
        in_flight: dict = {}
        with ThreadPoolExecutor(max_workers=self.ticket_workers) as pool:
            while True:
                launchable = [
                    ticket
                    for ticket in candidates
                    if ticket.id not in finished
                    and ticket.id not in done
                    and not blocking_dependencies(discovery, ticket, done)
                ]
                while launchable and len(in_flight) < self.ticket_workers:
                    ticket = launchable.pop(0)
                    if ticket.id in finished:
                        continue
                    finished.add(ticket.id)
                    in_flight[pool.submit(self.process, ticket)] = ticket
                if not in_flight:
                    break
                completed, _pending = wait_futures(
                    set(in_flight), return_when=FIRST_COMPLETED
                )
                for future in completed:
                    ticket = in_flight.pop(future)
                    try:
                        outcome = future.result()
                    except Exception as error:  # noqa: BLE001  (un ticket no tumba la flota)
                        outcome = self._escalate(
                            ticket, [f"excepción en la cola: {error}"], infra=True
                        )
                    outcomes.append(outcome)
                    if outcome.status in DONE_STATUSES:
                        done.add(ticket.id)

    def watch_pending(self, plan: Plan, wanted: set[str] | None = None) -> list[PlanRow]:
        """Tickets del alcance que aún no están cerrados: por ellos sigue vivo el demonio.

        Incluye los `PENDING` (esperan una dependencia), los `READY` (un ciclo los acaba de
        descubrir), los `NOT_FROZEN` (el Planner está con su `catala-metadata`) y los
        `ESCALATE_OPUS` (Opus tiene que decidir): los tres últimos se desbloquean sin tocar el
        código del demonio, así que abandonarlos al primer ciclo vacío dejaría la 2C parada.
        """
        rows: list[PlanRow] = []
        for row in plan.rows:
            if row.status in DONE_STATUSES or row.status == "INTEGRATED":
                continue
            if not self.in_scope(row.ticket, wanted):
                continue
            rows.append(row)
        return rows

    @staticmethod
    def watch_breakdown(waiting: list[PlanRow]) -> str:
        """Reparto por estado de lo que sigue abierto, para el log del ciclo."""
        counts: dict[str, int] = {}
        for row in waiting:
            counts[row.status] = counts.get(row.status, 0) + 1
        return " · ".join(f"{status}: {count}" for status, count in sorted(counts.items()))

    def watch_wait(self, waiting: list[PlanRow]) -> None:
        """Un ciclo de espera del demonio: `git fetch` opcional y `--watch-interval` de sueño."""
        if self.watch_fetch:
            fetched = self.run(["git", "fetch", "origin"], self.root, None)
            if fetched.returncode != 0:
                # Solo lectura y sin tocar el árbol: un fallo de red no cambia lo que hay en disco.
                detail = (fetched.output.strip().splitlines() or ["sin detalle"])[-1]
                self.log(f"aviso: `git fetch origin` falló ({detail}); se sigue con lo que hay")
        self.log(
            f"watch: {len(waiting)} ticket(s) abiertos ({self.watch_breakdown(waiting)}); "
            f"siguiente descubrimiento en {self.watch_interval:g}s"
        )
        self.sleep(self.watch_interval)


# --------------------------------------------------------------------------------------------
# Presentación
# --------------------------------------------------------------------------------------------


def format_plan(
    plan: Plan,
    *,
    limit: int = 20,
    thinking_policy: str = DEFAULT_THINKING_POLICY,
    nix_line: str = "",
    scope: str = "",
) -> list[str]:
    """Plan de cola en texto: totales, tabla por comunidad y la cola lista para lanzar."""
    total = len(plan.rows)
    integrated = plan.count("INTEGRATED")
    ready = plan.count("READY")
    blocked = plan.count("PENDING")
    frozen = plan.count("NOT_FROZEN")
    gated = plan.count("NOT_LAUNCHABLE")
    escalated = plan.count("ESCALATE_OPUS")
    crossed = plan.count(*DONE_STATUSES)
    thinking = thinking_plan(plan, thinking_policy)
    lines = [
        f"Cola de la Oleada 2 · {total} tickets en docs/wave2_backlog/*.json"
        + (f" · reparto: {scope}" if scope else ""),
        f"  ya integrados: {integrated} · listos (Ready): {ready} · "
        f"bloqueados por depends_on: {blocked}",
        f"  sin congelar: {frozen} · no lanzables (`launch: false` o contrato bloqueado): {gated} · "
        f"escalados a Opus: {escalated} · en READY_TO_MERGE/MERGED: {crossed}",
        f"  thinking ({thinking_policy}): {thinking[THINKING_FAST]} en `{THINKING_FAST}` · "
        f"{thinking[THINKING_CAREFUL]} en `{THINKING_CAREFUL}`"
        + (
            " (escalas, mínimos, cierres y dependientes van siempre en `high`)"
            if thinking_policy == "adaptive"
            else ""
        ),
    ]
    if nix_line:
        lines.append(f"  {nix_line}")
    lines.extend(
        [
            "",
            f"{'CCAA':<22}{'tickets':>8}{'integ':>7}{'ready':>7}{'block':>7}{'otros':>7}",
        ]
    )
    for ccaa, rows in plan.by_ccaa().items():
        integrated_rows = sum(1 for row in rows if row.status == "INTEGRATED")
        ready_rows = sum(1 for row in rows if row.status == "READY")
        blocked_rows = sum(1 for row in rows if row.status == "PENDING")
        others = len(rows) - integrated_rows - ready_rows - blocked_rows
        lines.append(
            f"{ccaa:<22}{len(rows):>8}{integrated_rows:>7}{ready_rows:>7}{blocked_rows:>7}"
            f"{others:>7}"
        )

    closings = [row for row in plan.rows if row.ticket.is_closing and row.status != "INTEGRATED"]
    if closings:
        lines.extend(["", "Cierres de comunidad pendientes (van al final de su CCAA):"])
        for row in closings:
            lines.append(f"  {row.ticket.id:<11} {row.ticket.ccaa:<20} {row.status}")

    gated_rows = [row for row in plan.rows if row.status == "NOT_LAUNCHABLE"]
    if gated_rows:
        lines.extend(["", "No lanzables hasta que la revisión lo levante (ADR 038 §17.10):"])
        for row in gated_rows:
            lines.append(f"  {row.ticket.id:<11} {row.ticket.ccaa:<20} {'; '.join(row.reasons)}")

    if plan.ready:
        shown = plan.ready[:limit] if limit else plan.ready
        lines.extend(
            ["", f"Cola lista ({len(plan.ready)}); los primeros {len(shown)} (con su thinking):"]
        )
        for ticket in shown:
            level = thinking_for(ticket, 1, thinking_policy)
            lines.append(
                f"  {ticket.id:<11} {ticket.ccaa:<20} {ticket.module_name:<46} "
                f"{ticket.closing_label:<8} {level:<5}"
            )
        if limit and len(plan.ready) > limit:
            lines.append(f"  … y {len(plan.ready) - limit} más")
    else:
        lines.extend(
            ["", "No hay ningún ticket lanzable: todo está integrado, bloqueado o escalado."]
        )
    return lines


def format_status(state: QueueState, plan: Plan | None = None) -> list[str]:
    """Estado persistente: qué hay en `_target/wave2_queue_state.json`."""
    lines = [f"Estado: {state.path if state.path is not None else '(sin fichero)'}"]
    if not state.tickets:
        lines.append("  vacío: todavía no se ha lanzado ningún ticket")
        return lines
    counts: dict[str, int] = {}
    for ticket_state in state.tickets.values():
        counts[ticket_state.status] = counts.get(ticket_state.status, 0) + 1
    lines.append("  " + " · ".join(f"{status}: {count}" for status, count in sorted(counts.items())))
    for ticket_id in sorted(state.tickets):
        ticket_state = state.tickets[ticket_id]
        detail = f" ({ticket_state.attempts} intento(s))" if ticket_state.attempts else ""
        level = f" thinking={ticket_state.thinking}" if ticket_state.thinking else ""
        lines.append(f"  {ticket_id:<11} {ticket_state.status:<15}{detail}{level}")
        if ticket_state.last_error:
            lines.append(f"              {ticket_state.last_error[:160]}")
    resumable = sorted(
        ticket_id
        for ticket_id, ticket_state in state.tickets.items()
        if ticket_state.status in INTERRUPTED_STATUSES
    )
    if resumable:
        lines.append(
            "  reanudables tras un corte (vuelven a READY al arrancar): " + ", ".join(resumable)
        )
    if plan is not None:
        lines.append(
            f"  plan actual: {plan.count('READY')} listos · {plan.count('PENDING')} bloqueados"
        )
    return lines


# --------------------------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------------------------


def filtered_discovery(args: argparse.Namespace) -> tuple[Discovery | None, int]:
    """Descubrimiento reducido al reparto pedido, con su código de salida.

    Un slug desconocido o un solape entre `--ccaa` y `--exclude-ccaa` devuelve `(None, 2)`: una
    errata en el reparto no puede convertirse en una cola vacía silenciosa (el ticket que nadie
    lanza se queda sin implementar y nadie se entera hasta el cierre de la oleada).
    """
    discovery = discover(args.root)
    for problem in discovery.problems:
        print(f"AVISO: {problem}", file=sys.stderr)
    include = tuple(getattr(args, "ccaa", ()) or ())
    exclude = tuple(getattr(args, "exclude_ccaa", ()) or ())
    problems = ccaa_selection_problems(discovery, include, exclude)
    if problems:
        for problem in problems:
            print(f"ERROR: {problem}", file=sys.stderr)
        return None, 2
    return filter_discovery(discovery, include=include, exclude=exclude), 0


def cmd_dry_run(args: argparse.Namespace) -> int:
    """Plan de cola real: no lanza agentes ni escribe estado."""
    state = QueueState.load(state_path_of(args.root, args.state))
    discovery, code = filtered_discovery(args)
    if discovery is None:
        return code
    try:
        plan = plan_of(discovery, state)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    nix_line = (
        "devShell: se precalienta una vez al arrancar (`nix print-dev-env`)"
        if args.cache_nix_env
        else "devShell: sin cachear (`--no-cache-nix-env`)"
    )
    print(
        "\n".join(
            format_plan(
                plan,
                limit=args.limit,
                thinking_policy=args.thinking_policy,
                nix_line=nix_line,
                scope=selection_label(
                    tuple(getattr(args, "ccaa", ()) or ()),
                    tuple(getattr(args, "exclude_ccaa", ()) or ()),
                ),
            )
        )
    )
    print("")
    print("No se ha lanzado ningún agente. Para arrancar la flota:")
    # Los flags de la máquina van **antes** del subcomando (`argparse` no admite `--max-workers`
    # detrás de `run`); el reparto por comunidad vale en los dos sitios. La línea se copia tal cual.
    fleet = (
        f"  python3 scripts/run_wave2_queue.py --max-workers {args.max_workers} "
        f"--thinking-policy {args.thinking_policy} run --confirm"
    )
    for option, flag in (("ccaa", "--ccaa"), ("exclude_ccaa", "--exclude-ccaa")):
        slugs = tuple(getattr(args, option, ()) or ())
        if slugs:
            fleet += f" {flag} {' '.join(slugs)}"
    if getattr(args, "cleanup_worktrees", None) is not None:
        fleet += " --cleanup-worktrees" if args.cleanup_worktrees else " --no-cleanup-worktrees"
    print(fleet)
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    """Estado persistente de la cola, reducido al reparto si se pidió uno."""
    state = QueueState.load(state_path_of(args.root, args.state))
    discovery, code = filtered_discovery(args)
    if discovery is None:
        return code
    try:
        plan = plan_of(discovery, state)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    view = QueueState(
        path=state.path,
        tickets={
            ticket_id: ticket_state
            for ticket_id, ticket_state in state.tickets.items()
            if ticket_id in discovery.tickets
        },
    )
    print("\n".join(format_status(view, plan)))
    return 0


def cleanup_requested(args: argparse.Namespace) -> bool:
    """¿Se borran los worktrees al cerrar cada ticket?

    Por defecto sí cuando hay `--auto-merge`: es el modo en el que el ticket queda integrado y sus
    checkouts ya no hacen falta. `--cleanup-worktrees` / `--no-cleanup-worktrees` lo fuerzan en
    cualquier sentido, porque a veces se quiere inspeccionar un `READY_TO_MERGE` sin fusionar.
    """
    if args.cleanup_worktrees is not None:
        return args.cleanup_worktrees
    return args.auto_merge


def cmd_run(args: argparse.Namespace) -> int:
    """Arranca la flota. Sin `--confirm` no se lanza ni un agente."""
    if not args.confirm:
        print(
            "ERROR: `run` requiere `--confirm`: lanzar la flota ocupa a los agentes de la máquina.",
            file=sys.stderr,
        )
        return 2
    # El reparto se valida antes de lanzar nada: un slug mal escrito dejaría media oleada sin
    # arrancar y la otra máquina creyendo que la cubre.
    discovery, code = filtered_discovery(args)
    if discovery is None:
        return code
    state_path = state_path_of(args.root, args.state)
    cleanup = cleanup_requested(args)
    queue = Wave2Queue(
        args.root,
        runner=(
            T3Runner(
                args.root,
                provider=args.provider,
                model=args.model,
                effort_option=args.effort_option,
            )
            if args.runner == "t3"
            else MockRunner()
        ),
        slots=args.max_workers,
        max_retries=args.max_retries,
        base=args.base,
        state=QueueState.load(state_path),
        backoff_base=args.backoff_base,
        max_backoff=args.max_backoff,
        auto_merge=args.auto_merge,
        thinking_policy=args.thinking_policy,
        nix=NixEnvironment(args.root, enabled=args.cache_nix_env),
        ccaa=tuple(getattr(args, "ccaa", ()) or ()),
        exclude_ccaa=tuple(getattr(args, "exclude_ccaa", ()) or ()),
        cleanup_worktrees=cleanup_requested(args),
        watch=args.watch,
        watch_interval=args.watch_interval,
        watch_fetch=args.watch_fetch,
        auto_push_every=args.auto_push_every,
    )
    resumed = queue.resume()
    if resumed:
        print(f"Reanudados tras un corte: {', '.join(resumed)}")
    outcomes = queue.run_queue(selected=args.tickets)
    if not outcomes:
        print("No había ningún ticket lanzable.")
        return 0
    counts: dict[str, int] = {}
    for outcome in outcomes:
        counts[outcome.status] = counts.get(outcome.status, 0) + 1
    print("")
    print("Resumen: " + " · ".join(f"{status}: {count}" for status, count in sorted(counts.items())))
    for outcome in outcomes:
        if outcome.status == "ESCALATE_OPUS":
            print(f"  ESCALATE_OPUS {outcome.ticket.id}: {'; '.join(outcome.reasons[:3])}")
    return 1 if counts.get("ESCALATE_OPUS") else 0


def add_ccaa_arguments(parser: argparse.ArgumentParser, *, main: bool = False) -> None:
    """Opciones del reparto por comunidad, válidas en `--dry-run`, `status` y `run`.

    Se registran en el parser principal **y** en cada subcomando: en los subcomandos el valor por
    defecto es `argparse.SUPPRESS`, así que no pisan lo que ya venía del principal y tanto
    `--ccaa cantabria status` como `status --ccaa cantabria` hacen lo mismo.
    """
    default: object = () if main else argparse.SUPPRESS
    parser.add_argument(
        "--ccaa",
        nargs="*",
        default=default,
        metavar="SLUG",
        help=(
            "lanza solo estas comunidades (reparto entre máquinas); p. ej. "
            "`--ccaa cantabria castilla_la_mancha`. Un slug que no esté en "
            "docs/wave2_backlog/*.json es un error"
        ),
    )
    parser.add_argument(
        "--exclude-ccaa",
        nargs="*",
        default=default,
        metavar="SLUG",
        dest="exclude_ccaa",
        help=(
            "lanza todas menos estas comunidades; es la otra mitad del reparto y no puede solaparse "
            "con `--ccaa`"
        ),
    )


def build_parser() -> argparse.ArgumentParser:
    """CLI del demonio de cola."""
    parser = argparse.ArgumentParser(
        description="Cola continua de la Oleada 2B (Coder + Oracle en paralelo, cruce automático)"
    )
    parser.add_argument(
        "--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="imprime el plan de cola y no lanza nada (modo por defecto)",
    )
    parser.add_argument(
        "--max-workers",
        type=int,
        default=DEFAULT_MAX_WORKERS,
        help=(
            f"agentes en paralelo (1 a {MAX_WORKERS_LIMIT}; por defecto {DEFAULT_MAX_WORKERS}). "
            "En `run` (por tickets) vuelan max_workers // 2 tickets de Coder + Oracle; en "
            "`tasks run` son exactamente N agentes (9 → 9)"
        ),
    )
    parser.add_argument(
        "--max-retries",
        type=int,
        default=DEFAULT_MAX_RETRIES,
        help=f"reintentos del cruce antes de escalar (por defecto {DEFAULT_MAX_RETRIES})",
    )
    parser.add_argument(
        "--base", default=BASE_BRANCH, help=f"rama base (por defecto {BASE_BRANCH})"
    )
    parser.add_argument(
        "--thinking-policy",
        choices=THINKING_POLICIES,
        default=DEFAULT_THINKING_POLICY,
        help=(
            "razonamiento del modelo: `adaptive` (low en deducciones estándar, high en escalas, "
            "mínimos, cierres y reintentos), `high` o `low` (por defecto adaptive)"
        ),
    )
    parser.add_argument(
        "--cache-nix-env",
        action=argparse.BooleanOptionalAction,
        default=True,
        help=(
            "precalienta el devShell una sola vez con `nix print-dev-env` y reutiliza su entorno "
            "en cada verificación (por defecto activado si hay `nix`)"
        ),
    )
    parser.add_argument("--state", type=Path, default=None, help="estado alternativo (tests)")
    parser.add_argument(
        "--limit", type=int, default=20, help="cuántos tickets de la cola lista se imprimen"
    )
    add_ccaa_arguments(parser, main=True)
    sub = parser.add_subparsers(dest="cmd")

    p_status = sub.add_parser("status", help="estado persistente de la cola")
    add_ccaa_arguments(p_status)
    p_status.set_defaults(func=cmd_status)

    p_run = sub.add_parser("run", help="lanza la flota (requiere --confirm)")
    add_ccaa_arguments(p_run)
    p_run.add_argument("--confirm", action="store_true", help="confirma el lanzamiento")
    p_run.add_argument(
        "--runner",
        choices=("t3", "mock"),
        default="t3",
        help="runner de los agentes: `t3` (dev-machine) o `mock` (sin cuota)",
    )
    p_run.add_argument(
        "--provider",
        default=T3_PROVIDER,
        help=f"proveedor de T3 de los agentes (por defecto `{T3_PROVIDER}`; `opencode` para OpenCode Go)",
    )
    p_run.add_argument(
        "--model",
        default=T3_MODEL,
        help=f"modelo del proveedor (por defecto `{T3_MODEL}`; con OpenCode Go, `opencode-go/deepseek-v4.1-flash`)",
    )
    p_run.add_argument(
        "--effort-option",
        default=T3_EFFORT_OPTION,
        help=(
            f"nombre de la opción de razonamiento del proveedor (por defecto `{T3_EFFORT_OPTION}`, "
            "la de Mistral Vibe; OpenCode usa `variant`)"
        ),
    )
    p_run.add_argument("--auto-merge", action="store_true", help="integra con `flock` al cruzar")
    p_run.add_argument(
        "--auto-push-every",
        type=int,
        default=DEFAULT_AUTO_PUSH_EVERY,
        help=(
            "con `--auto-merge`: empuja la base (`git push origin <base>`) cada N fusiones y al "
            f"cerrar la ronda; 0 lo desactiva (por defecto {DEFAULT_AUTO_PUSH_EVERY})"
        ),
    )
    p_run.add_argument(
        "--watch",
        action="store_true",
        help=(
            "modo demonio: si quedan tickets del alcance en PENDING/NOT_FROZEN/ESCALATE_OPUS, "
            "duerme `--watch-interval`, recarga el estado y vuelve a descubrir el backlog en vez "
            "de terminar (un ticket desbloqueado por una integración o un ADR arranca solo)"
        ),
    )
    p_run.add_argument(
        "--watch-interval",
        type=float,
        default=DEFAULT_WATCH_INTERVAL,
        help=f"segundos que duerme cada ciclo de `--watch` (por defecto {DEFAULT_WATCH_INTERVAL:g})",
    )
    p_run.add_argument(
        "--watch-fetch",
        action="store_true",
        help="con `--watch`: `git fetch origin` de solo lectura en cada ciclo de espera",
    )
    p_run.add_argument(
        "--cleanup-worktrees",
        action=argparse.BooleanOptionalAction,
        default=None,
        help=(
            "borra el worktree y la rama temporal de los dos roles al cerrar el ticket "
            "(`git worktree remove --force` + `git branch -d`); por defecto se activa con "
            "`--auto-merge`, para no agotar el disco de `dev-machine`. Un ticket escalado o con "
            "la fusión fallida los conserva siempre"
        ),
    )
    p_run.add_argument("--tickets", nargs="*", default=[], help="subconjunto de tickets a lanzar")
    p_run.add_argument(
        "--backoff-base",
        type=float,
        default=DEFAULT_BACKOFF_BASE,
        help="segundos del primer backoff",
    )
    p_run.add_argument(
        "--max-backoff",
        type=float,
        default=DEFAULT_MAX_BACKOFF,
        help="tope del backoff, en segundos",
    )
    p_run.set_defaults(func=cmd_run)

    # Scheduler de tareas de la Oleada 2C (`tasks …`): vive en su propio módulo y no cambia nada
    # del modo por tickets. Import diferido porque `wave2c_scheduler` importa este módulo.
    import wave2c_scheduler  # noqa: PLC0415

    wave2c_scheduler.add_tasks_parser(sub)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.max_workers < 1 or args.max_workers > MAX_WORKERS_LIMIT:
        print(
            f"ERROR: --max-workers fuera de rango: {args.max_workers} (1 a {MAX_WORKERS_LIMIT})",
            file=sys.stderr,
        )
        return 2
    if args.max_retries < 0:
        print("ERROR: --max-retries no puede ser negativo", file=sys.stderr)
        return 2
    watch_interval = getattr(args, "watch_interval", DEFAULT_WATCH_INTERVAL)
    if watch_interval <= 0:
        print(
            f"ERROR: --watch-interval tiene que ser mayor que 0 (recibido {watch_interval:g})",
            file=sys.stderr,
        )
        return 2
    auto_push_every = getattr(args, "auto_push_every", DEFAULT_AUTO_PUSH_EVERY)
    if auto_push_every < 0:
        print(
            f"ERROR: --auto-push-every no puede ser negativo (recibido {auto_push_every})",
            file=sys.stderr,
        )
        return 2
    if auto_push_every > 0 and not getattr(args, "auto_merge", False):
        print(
            "AVISO: --auto-push-every sin --auto-merge no empuja nada: no hay fusiones que contar",
            file=sys.stderr,
        )
    if getattr(args, "cmd", None) is None:
        return cmd_dry_run(args)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
