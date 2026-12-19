"""Guardia externa de RSS por árbol de procesos y validación de las 44 normas de INV19.

`scripts/lg_inv_guard.py` no es un componente de la línea: no publica eventos, no entra en el flujo,
no escribe en `sources/` ni en `src/` y no activa nada. Es la pieza que pone **por fuera** el tope de
memoria que macOS no deja poner por dentro, y la que ejecuta la validación de las 44 normas en
secuencia.

## Por qué el tope va por fuera

`apply_memory_limit` de `scripts/lg_inv_integra.py` pide `RLIMIT_AS` y, si la plataforma lo rechaza,
prueba el siguiente recurso de `LIMIT_RESOURCES`. En macOS no queda ninguno: el propio informe lo
declara (`tope_memoria.aplicado: false`) y la ejecución sigue sin tope. Un tope que el proceso no
puede ponerse a sí mismo no desaparece por declararlo: se pone desde el padre, midiendo el **árbol
entero** —el hijo y todos sus descendientes— y matándolo cuando el RSS sumado pasa del límite.

Lo que se mide y lo que se mata:

| Pieza | Decisión |
| :--- | :--- |
| Sujeto medido | el árbol del hijo: él y todos sus descendientes por `ppid`, no solo el proceso raíz |
| Medida | suma del RSS de `ps -axo pid=,ppid=,rss=` en MiB; somera a propósito (cuenta dos veces las páginas compartidas, así que falla del lado seguro) |
| Sujeto que mide | este proceso, que queda **fuera** del árbol medido: su propio RSS no se cuenta |
| Corte | `SIGKILL` al grupo de procesos que arrancó el hijo, un solo disparo |

Un árbol que pasa del tope no se informa como fallo del código: se informa como `guardia:
"rss_excedido"`, con el pico medido, y sale con `EXIT_GUARDIA` para que quien llame no confunda un
recorte de memoria con un defecto del flujo. Si `ps` no se puede leer, la medida no es fiable y
también se corta (`motivo: "medicion_rota"`): una guardia que no mide no puede dar un verde.

## Qué valida

`validate` recorre las 44 normas del `MANIFEST` —no un recorte— con los once componentes de la
línea, en secuencia y con un solo proceso pesado en vuelo, y publica un eje por promesa:

| Eje | De dónde sale | Verde si |
| :--- | :--- | :--- |
| `contratos` | `lg_inv_integra.py contract` | ningún componente incumple ni falta |
| `cobertura` | `resumen.normas` del piloto | cubre las 44 normas del `MANIFEST` |
| `source_id` | `resumen.sin_atribucion` | cero eventos sin `payload.source_id` |
| `fichero_linea` | `resumen.evidencia` | cero migas en `prosa` |
| `idempotencia` | `doble_pasada` | estable, determinista, sin filas nuevas ni duplicados |
| `planificador` | `planner` y `t3` | hay tareas del Planner y de T3 simuladas, y **cero enviadas** |
| `recortes` | `simulate --max-events` | un subconjunto se declara `subconjunto` y no cierra como corpus |

El piloto corre **por lotes** (`--batch-size`, por defecto `LOTE_NORMAS`): el integrador reparte las
44 normas en ventanas y deja la historia consolidada en disco, así que el pico es el del lote más
caro. Un lote no es un recorte —se recorren las 44 normas y el piloto lo declara
`alcance: "corpus"`—, pero el informe de la guardia publica con cuántas normas por ventana se midió,
porque sin ese dato un RSS menor no se puede atribuir a nada.

Ningún eje se deduce de otro y ninguno se da por bueno si su paso no llegó a correr: un paso que la
guardia cortó deja sus ejes `pendiente`, no `ok`. El estado global solo es `acreditado` cuando los
siete ejes están verdes, el piloto declara `alcance: "corpus"` y ninguna guardia se disparó.

## Precondiciones

La validación no arranca si la máquina no está en condiciones de sostenerla: presión de memoria
normal (`memory_pressure -Q`), memoria disponible suficiente (el doble del tope, para que el sistema
pueda conceder el tope sin recurrir al swap) y swap quieto. Si la plataforma no publica la presión,
no se puede afirmar que sea normal y la validación se queda en `bloqueado` en vez de suponerlo.

## Un proceso pesado como máximo

`validate` toma un `flock` exclusivo en `_target/inv19/validacion.lock` y no espera: si otra
ejecución pesada de la línea lo tiene, sale `3` con el bloqueo dicho. Los pasos van uno detrás de
otro, nunca en paralelo, y cada uno es un hijo nuevo bajo la guardia.
"""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Sequence

SCHEMA_GUARDIA = "quod.inv19.guardia/1"
SCHEMA_VALIDACION = "quod.inv19.validacion/1"

#: Tope por defecto del árbol entero, en MiB. Es el que pidió la ronda: 2 GiB.
LIMITE_MB = 2048
#: Normas por lote con el que corre el piloto. Se pasa tal cual a `lg_inv_integra.py pilot`; el
#: valor tiene que ser el mismo que el defecto del integrador, o la validación mediría otro flujo
#: que el que corre por defecto. Medido con esta guardia sobre 8 de las 44 normas: 1 400 MB de pico
#: sin lotes, 916 MB con lotes de 4 y 812 MB con lotes de 2.
LOTE_NORMAS = 2

#: Cadencia de medida. `ps` sobre ~850 procesos cuesta ~15 ms: a 0,25 s no llega al 6 % de un núcleo.
INTERVALO_S = 0.25
#: Lo que se guarda de la salida de un hijo en el informe. El texto completo se reenvía al llamar.
LIMITE_SALIDA = 4_000
#: Tope de pared por paso, en segundos. Un paso que no termina ni se pasa del tope de memoria no
#: puede quedarse corriendo sin cota: la guardia lo corta y lo dice.
TIEMPO_MAX_S = 1800.0
MIB = 1024 * 1024

EXIT_OK = 0
EXIT_FALLO = 1
EXIT_USO = 2
EXIT_PENDIENTE = 3
EXIT_GUARDIA = 4

#: Presión normal: por debajo de este porcentaje libre el sistema está trabajando para liberar
#: memoria, no sirviendo la prueba. Es el umbral que el propio `memory_pressure` publica.
LIBRE_MINIMO = 20
#: Swap quieto. Si la prueba necesita swap, el tope de 2 GiB no se está honrando.
SWAP_MAX_MB = 0

INV19 = "lg_inv_integra.py"
TARGET_REL = Path("_target") / "inv19"


class GuardError(Exception):
    """La guardia no puede medir o no puede arrancar: se trata como fallo, nunca como verde."""


# ---------------------------------------------------------------------------------------------
# Medida del árbol
# ---------------------------------------------------------------------------------------------


def parse_ps(text: str) -> dict[int, tuple[int, int]]:
    """`ps -axo pid=,ppid=,rss=` → `{pid: (ppid, rss_kb)}`. Una línea rota se ignora."""

    table: dict[int, tuple[int, int]] = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) != 3:
            continue
        try:
            pid, ppid, rss = (int(part) for part in parts)
        except ValueError:
            continue
        table[pid] = (ppid, rss)
    return table


def descendants(table: dict[int, tuple[int, int]], root_pid: int) -> set[int]:
    """El árbol de `root_pid`, él incluido. Un `ppid` que ya no está no aporta nada."""

    children: dict[int, list[int]] = {}
    for pid, (ppid, _rss) in table.items():
        children.setdefault(ppid, []).append(pid)
    seen = {root_pid}
    pending = [root_pid]
    while pending:
        pid = pending.pop()
        for child in children.get(pid, ()):
            if child not in seen:
                seen.add(child)
                pending.append(child)
    return seen


def tree_rss_mb(root_pid: int, *, table: dict[int, tuple[int, int]] | None = None) -> tuple[float, int]:
    """RSS sumado del árbol de `root_pid`, en MiB, y cuántos procesos lo forman."""

    table = read_ps() if table is None else table
    pids = descendants(table, root_pid)
    total_kb = sum(table[pid][1] for pid in pids if pid in table)
    return total_kb / 1024.0, len(pids)


def read_ps() -> dict[int, tuple[int, int]]:
    """Tabla de procesos del sistema. No poder leerla es un fallo de la guardia, no un aprobado."""

    try:
        done = subprocess.run(
            ["ps", "-axo", "pid=,ppid=,rss="],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:  # pragma: no cover - defensivo
        raise GuardError(f"no se puede ejecutar `ps`: {exc}") from exc
    if done.returncode != 0:
        raise GuardError(f"`ps` salió {done.returncode}: {(done.stderr or '').strip()}")
    table = parse_ps(done.stdout)
    if not table:  # pragma: no cover - solo con un `ps` roto
        raise GuardError("`ps` no devolvió ni un proceso: la medida no es fiable")
    return table


# ---------------------------------------------------------------------------------------------
# Estado de memoria de la máquina
# ---------------------------------------------------------------------------------------------

#: `The system has 25769803776 (1572864 pages with a page size of 16384).`
TOTAL_RE = re.compile(r"The system has (\d+)")
#: `System-wide memory free percentage: 44%`
LIBRE_RE = re.compile(r"free percentage:\s*(\d+)%")
#: `total = 0.00M  used = 0.00M  free = 0.00M  (encrypted)`
SWAP_RE = re.compile(r"used = ([\d.]+)([KMG])")


def _mib(value: float, unit: str) -> float:
    factor = {"K": 1 / 1024, "M": 1.0, "G": 1024.0}[unit]
    return value * factor


def parse_memory_pressure(text: str) -> dict[str, Any]:
    """Lo que `memory_pressure -Q` publica: memoria total y porcentaje libre del sistema."""

    total = TOTAL_RE.search(text)
    libre = LIBRE_RE.search(text)
    return {
        "total_mb": round(int(total.group(1)) / MIB, 1) if total else None,
        "libre_porcentaje": int(libre.group(1)) if libre else None,
    }


def parse_swapusage(text: str) -> float | None:
    """Swap en uso, en MiB, desde `sysctl -n vm.swapusage`."""

    found = SWAP_RE.search(text)
    return round(_mib(float(found.group(1)), found.group(2)), 1) if found else None


def read_system_memory() -> dict[str, Any]:
    """Foto de la memoria del sistema. Lo que la plataforma no publica queda en `None`, no en cero."""

    memory: dict[str, Any] = {
        "total_mb": None,
        "libre_porcentaje": None,
        "disponible_mb": None,
        "swap_usado_mb": None,
        "presion_conocida": False,
        "fuente": "memory_pressure -Q + sysctl vm.swapusage",
    }
    try:
        pressure = subprocess.run(
            ["memory_pressure", "-Q"], capture_output=True, text=True, timeout=30, check=False
        )
    except (OSError, subprocess.SubprocessError):
        pressure = None
    if pressure is not None and pressure.returncode == 0:
        memory.update(parse_memory_pressure(pressure.stdout))
        memory["presion_conocida"] = memory["libre_porcentaje"] is not None
    if memory["total_mb"] is not None and memory["libre_porcentaje"] is not None:
        memory["disponible_mb"] = round(memory["total_mb"] * memory["libre_porcentaje"] / 100, 1)
    try:
        swap = subprocess.run(
            ["sysctl", "-n", "vm.swapusage"], capture_output=True, text=True, timeout=30, check=False
        )
    except (OSError, subprocess.SubprocessError):
        swap = None
    if swap is not None and swap.returncode == 0:
        memory["swap_usado_mb"] = parse_swapusage(swap.stdout)
    return memory


def evaluar_precondiciones(
    memory: dict[str, Any],
    *,
    limite_mb: float,
    libre_minimo: int = LIBRE_MINIMO,
    disponible_minimo_mb: float | None = None,
    swap_max_mb: float = SWAP_MAX_MB,
) -> dict[str, Any]:
    """Los tres requisitos de arranque, cada uno con su cifra y su motivo si no se cumple.

    `disponible_minimo_mb` vale por defecto el doble del tope: el sistema tiene que poder conceder
    el tope entero sin recurrir al swap, o el tope no significa nada.
    """

    tope = float(disponible_minimo_mb if disponible_minimo_mb is not None else limite_mb * 2)
    bloqueos: list[str] = []
    libre = memory.get("libre_porcentaje")
    disponible = memory.get("disponible_mb")
    swap = memory.get("swap_usado_mb")
    if not memory.get("presion_conocida") or libre is None:
        bloqueos.append(
            "la plataforma no publica la presión de memoria (`memory_pressure -Q`): no se puede "
            "afirmar que la presión sea normal"
        )
    elif libre < libre_minimo:
        bloqueos.append(
            f"presión de memoria alta: {libre}% libre, por debajo del mínimo de {libre_minimo}%"
        )
    if disponible is None:
        bloqueos.append("no se puede medir la memoria disponible")
    elif disponible < tope:
        bloqueos.append(
            f"memoria disponible insuficiente: {disponible} MB libres para un tope de "
            f"{limite_mb:g} MB (mínimo exigido {tope:g} MB)"
        )
    if swap is None:
        bloqueos.append("no se puede leer el swap (`sysctl vm.swapusage`)")
    elif swap > swap_max_mb:
        bloqueos.append(
            f"swap en uso: {swap} MB (máximo {swap_max_mb:g} MB); con swap el tope de "
            f"{limite_mb:g} MB no se está honrando"
        )
    return {
        "memoria": memory,
        "limites": {
            "limite_mb": limite_mb,
            "libre_minimo": libre_minimo,
            "disponible_minimo_mb": tope,
            "swap_max_mb": swap_max_mb,
        },
        "ok": not bloqueos,
        "bloqueos": bloqueos,
    }


# ---------------------------------------------------------------------------------------------
# La guardia
# ---------------------------------------------------------------------------------------------


def _kill_tree(pid: int) -> None:
    """Mata el grupo entero. El hijo se arranca en sesión nueva, así que su `pgid` es su `pid`."""

    for killer in (lambda: os.killpg(pid, signal.SIGKILL), lambda: os.kill(pid, signal.SIGKILL)):
        try:
            killer()
            return
        except (ProcessLookupError, PermissionError):
            continue


def _leer_salida(handle: Any, cap: int | None) -> str:
    handle.seek(0)
    if cap is None:
        return handle.read()
    text = handle.read(cap + 1)
    if len(text) > cap:
        return text[:cap] + f"\n[truncado a {cap} caracteres]"
    return text


def run_guarded(
    argv: Sequence[str],
    *,
    limite_mb: float = LIMITE_MB,
    intervalo: float = INTERVALO_S,
    cwd: Path | None = None,
    cap_salida: int | None = LIMITE_SALIDA,
    tiempo_max_s: float | None = None,
) -> dict[str, Any]:
    """Ejecuta `argv` bajo la guardia y devuelve el resultado con el pico medido del árbol.

    La salida del hijo va a ficheros temporales, no a una tubería: si se llenara el búfer del tubo
    mientras se mide, el hijo se quedaría parado esperando y el pico medido no sería el suyo.

    `tiempo_max_s` acota además la pared: un paso pesado que no termina ni se pasa del tope de
    memoria no puede quedarse corriendo indefinidamente. Corta la guardia igual, con
    `motivo: "tiempo_excedido"`, porque es ella la que para la ejecución.
    """

    argv = list(argv)
    started = time.perf_counter()
    if tiempo_max_s is not None and tiempo_max_s <= 0:
        # `--tiempo-max 0` es «no acotes»: un cero no puede cortar el paso nada más arrancar.
        tiempo_max_s = None
    pico = 0.0
    procesos = 0
    motivo = "ok"
    with tempfile.TemporaryFile(mode="w+", encoding="utf-8") as out_file, tempfile.TemporaryFile(
        mode="w+", encoding="utf-8"
    ) as err_file:
        try:
            proc = subprocess.Popen(
                argv,
                cwd=str(cwd) if cwd is not None else None,
                stdin=subprocess.DEVNULL,
                stdout=out_file,
                stderr=err_file,
                start_new_session=True,
            )
        except OSError as exc:
            raise GuardError(f"no se puede arrancar `{argv[0]}`: {exc}") from exc
        while proc.poll() is None:
            try:
                mb, count = tree_rss_mb(proc.pid)
            except GuardError as exc:
                motivo = f"medicion_rota: {exc}"
                _kill_tree(proc.pid)
                break
            if mb > pico:
                pico, procesos = mb, count
            if mb > limite_mb:
                motivo = "rss_excedido"
                _kill_tree(proc.pid)
                break
            if tiempo_max_s is not None and (time.perf_counter() - started) > tiempo_max_s:
                motivo = "tiempo_excedido"
                _kill_tree(proc.pid)
                break
            time.sleep(intervalo)
        code = proc.wait()
        stdout = _leer_salida(out_file, cap_salida)
        stderr = _leer_salida(err_file, cap_salida)
    return {
        "argv": argv,
        "code": code if motivo == "ok" else EXIT_GUARDIA,
        "code_hijo": code,
        "guardia": motivo,
        "limite_mb": limite_mb,
        "rss_pico_mb": round(pico, 1),
        "procesos_pico": procesos,
        "segundos": round(time.perf_counter() - started, 3),
        "stdout": stdout,
        "stderr": stderr,
    }


# ---------------------------------------------------------------------------------------------
# La validación de las 44 normas
# ---------------------------------------------------------------------------------------------


def expected_norms(root: Path) -> int:
    """Cuántas normas fija el `MANIFEST`. Es el denominador de la cobertura, no el informe del flujo."""

    manifest = Path(root) / "sources" / "MANIFEST.json"
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise GuardError(f"no se puede leer `{manifest}`: {exc}") from exc
    norms = data.get("norms")
    if not isinstance(norms, list) or not norms:
        raise GuardError(f"`{manifest}` no declara una lista `norms` con contenido")
    return len(norms)


def _leer_json(path: Path) -> dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def _eje(estado: str, detalle: str) -> dict[str, Any]:
    return {"estado": estado, "detalle": detalle}


def evaluar_ejes(
    *,
    contrato: dict[str, Any] | None,
    piloto: dict[str, Any] | None,
    recorte: dict[str, Any] | None,
    codigos: dict[str, int],
    normas_esperadas: int,
) -> dict[str, Any]:
    """Un eje por promesa. Un eje sin medida es `pendiente`; nunca se hereda el verde de otro.

    `contrato`, `piloto` y `recorte` son los informes JSON; `codigos` los códigos de salida. Un
    informe ausente deja sus ejes `pendiente` con el motivo, no en verde.
    """

    ejes: dict[str, Any] = {}

    if contrato is None:
        ejes["contratos"] = _eje("pendiente", "el informe del contrato no existe")
    else:
        incumplen = list(contrato.get("incumplen") or [])
        pendientes = list(contrato.get("pendientes") or [])
        if incumplen:
            ejes["contratos"] = _eje("fallo", f"incumplen el contrato: {', '.join(incumplen)}")
        elif pendientes:
            ejes["contratos"] = _eje("fallo", f"faltan componentes: {', '.join(pendientes)}")
        elif codigos.get("contrato") != EXIT_OK:
            ejes["contratos"] = _eje(
                "fallo", f"el contrato salió {codigos.get('contrato')} sin decir qué incumple"
            )
        else:
            ejes["contratos"] = _eje(
                "ok", f"{len(contrato.get('kinds') or [])} componente(s) con el contrato cumplido"
            )

    if piloto is None:
        for name in ("cobertura", "source_id", "fichero_linea", "idempotencia", "planificador"):
            ejes[name] = _eje("pendiente", "el informe del piloto no existe")
    else:
        resumen = piloto.get("resumen") or {}
        cubiertas = resumen.get("normas")
        if cubiertas is None:
            ejes["cobertura"] = _eje("pendiente", "el piloto no publica `resumen.normas`")
        elif cubiertas != normas_esperadas:
            ejes["cobertura"] = _eje(
                "fallo", f"cubre {cubiertas} de las {normas_esperadas} normas del MANIFEST"
            )
        else:
            ejes["cobertura"] = _eje(
                "ok", f"{cubiertas} de {normas_esperadas} normas; {resumen.get('eventos')} evento(s)"
            )

        sin_atribucion = resumen.get("sin_atribucion")
        if sin_atribucion is None:
            ejes["source_id"] = _eje("pendiente", "el piloto no publica `resumen.sin_atribucion`")
        elif sin_atribucion:
            ejes["source_id"] = _eje(
                "fallo", f"{sin_atribucion} evento(s) sin `payload.source_id`"
            )
        else:
            ejes["source_id"] = _eje("ok", "ni un evento sin `payload.source_id`")

        evidencia = resumen.get("evidencia") or {}
        prosa = evidencia.get("prosa")
        ancladas = sum(
            int(evidencia.get(name) or 0) for name in ("fijada", "manifest", "estructurada")
        )
        if prosa is None:
            ejes["fichero_linea"] = _eje("pendiente", "el piloto no publica `resumen.evidencia`")
        elif prosa:
            ejes["fichero_linea"] = _eje(
                "fallo", f"{prosa} miga(s) de evidencia sin `fichero:línea` ({ancladas} ancladas)"
            )
        else:
            ejes["fichero_linea"] = _eje("ok", f"{ancladas} miga(s) con ancla, ninguna en prosa")

        doble = piloto.get("doble_pasada") or {}
        inventario = piloto.get("inventario") or {}
        inestable = []
        if not doble.get("estable"):
            inestable.append("la huella cambia entre pasadas")
        if not doble.get("determinista"):
            inestable.append("dos ejecuciones no coinciden")
        if inventario.get("nuevas_en_segunda"):
            inestable.append(f"{inventario['nuevas_en_segunda']} fila(s) nueva(s) en la segunda")
        if inventario.get("duplicados"):
            inestable.append(f"{inventario['duplicados']} duplicado(s)")
        if not doble:
            ejes["idempotencia"] = _eje("pendiente", "el piloto no publica `doble_pasada`")
        elif inestable:
            ejes["idempotencia"] = _eje("fallo", "; ".join(inestable))
        else:
            ejes["idempotencia"] = _eje(
                "ok",
                f"huella estable ({doble.get('eventos_pasada_1')} → {doble.get('eventos_pasada_2')} "
                f"eventos) y determinista",
            )

        planner = piloto.get("planner") or {}
        t3 = piloto.get("t3") or {}
        tareas = int(planner.get("tareas") or 0)
        simuladas = int(t3.get("tareas") or 0)
        enviadas = t3.get("enviadas")
        if enviadas is None:
            ejes["planificador"] = _eje("pendiente", "el piloto no publica `t3.enviadas`")
        elif enviadas:
            ejes["planificador"] = _eje(
                "fallo", f"el piloto dice haber enviado {enviadas} tarea(s) de T3 reales"
            )
        elif not tareas or not simuladas:
            ejes["planificador"] = _eje(
                "fallo",
                f"sin proyección: {tareas} tarea(s) del Planner y {simuladas} de T3 simulada(s)",
            )
        else:
            ejes["planificador"] = _eje(
                "ok", f"{tareas} tarea(s) del Planner → {simuladas} de T3 simulada(s), 0 enviadas"
            )

    if recorte is None:
        ejes["recortes"] = _eje("pendiente", "el informe del recorte no existe")
    elif recorte.get("alcance") != "subconjunto":
        ejes["recortes"] = _eje(
            "fallo",
            f"el recorte se declara `{recorte.get('alcance')}`: un subconjunto tiene que decir que lo es",
        )
    elif codigos.get("recorte") == EXIT_OK:
        ejes["recortes"] = _eje(
            "fallo", "un recorte cerró como el corpus entero: un subconjunto no acredita las 44"
        )
    else:
        ejes["recortes"] = _eje(
            "ok",
            f"subconjunto de {recorte.get('limite_eventos')} evento(s) declarado y sin cerrar como corpus",
        )

    return ejes


def _estado_global(
    ejes: dict[str, Any], *, guardia_rota: bool, alcance_piloto: Any, codigo_piloto: int | None
) -> tuple[str, list[str]]:
    """El estado del conjunto y lo que lo bloquea. Un eje pendiente impide acreditar."""

    bloqueos: list[str] = []
    if guardia_rota:
        return "guardia_excedida", ["la guardia externa cortó la ejecución: el árbol pasó del tope"]
    fallos = [name for name, eje in ejes.items() if eje["estado"] == "fallo"]
    pendientes = [name for name, eje in ejes.items() if eje["estado"] == "pendiente"]
    for name in fallos:
        bloqueos.append(f"`{name}`: {ejes[name]['detalle']}")
    for name in pendientes:
        bloqueos.append(f"`{name}` sin medir: {ejes[name]['detalle']}")
    if alcance_piloto != "corpus":
        bloqueos.append(
            f"el piloto declara alcance `{alcance_piloto}`: un recorte no acredita las 44 normas"
        )
        return "bloqueado", bloqueos
    if codigo_piloto == EXIT_FALLO and not fallos:
        bloqueos.append("el piloto salió 1 (una etapa reventó) sin un eje en fallo")
        return "fallido", bloqueos
    if codigo_piloto == EXIT_PENDIENTE and not fallos:
        bloqueos.append(
            "el piloto salió 3 (pendiente) sin un eje en fallo: su propio cierre lo bloquea"
        )
        return "bloqueado", bloqueos
    if fallos:
        return "fallido", bloqueos
    if pendientes:
        return "bloqueado", bloqueos
    return "acreditado", bloqueos


def _tomar_lock(path: Path) -> int:
    """`flock` exclusivo y sin espera: una sola ejecución pesada de la línea a la vez."""

    path.parent.mkdir(parents=True, exist_ok=True)
    handle = os.open(path, os.O_CREAT | os.O_RDWR, 0o644)
    try:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as exc:
        os.close(handle)
        raise GuardError(
            f"ya hay una ejecución pesada de INV19 en curso (lock `{path}` tomado): {exc}"
        ) from exc
    return handle


def validate(
    root: Path,
    *,
    limite_mb: float = LIMITE_MB,
    intervalo: float = INTERVALO_S,
    memory: dict[str, Any] | None = None,
    workdir: Path | None = None,
    tiempo_max_s: float | None = TIEMPO_MAX_S,
    lote_normas: int = LOTE_NORMAS,
) -> dict[str, Any]:
    """Las 44 normas, en secuencia, bajo la guardia externa. Devuelve el informe y su estado.

    `memory` se inyecta en los tests: en producción se lee de la máquina.
    """

    base = Path(root)
    target = Path(workdir) if workdir is not None else base / TARGET_REL
    started = time.perf_counter()
    report: dict[str, Any] = {
        "schema": SCHEMA_VALIDACION,
        "root": str(base),
        "guardia": {
            "limite_mb": limite_mb,
            "intervalo_s": intervalo,
            "tiempo_max_s": tiempo_max_s,
            "lote_normas": int(lote_normas),
            "externa": True,
            "arbol": "el hijo y todos sus descendientes por ppid",
            "corte": "SIGKILL al grupo de procesos",
        },
        "pasos": [],
        "ejes": {},
        "estado": "bloqueado",
        "bloqueos": [],
        "sin_servicios": True,
        "t3_real": False,
    }
    normas_esperadas = expected_norms(base)
    report["normas_esperadas"] = normas_esperadas

    memoria = memory if memory is not None else read_system_memory()
    pre = evaluar_precondiciones(memoria, limite_mb=limite_mb)
    report["precondiciones"] = pre
    if not pre["ok"]:
        report["bloqueos"] = list(pre["bloqueos"])
        report["segundos"] = round(time.perf_counter() - started, 3)
        return report

    handle = _tomar_lock(target / "validacion.lock")
    try:
        target.mkdir(parents=True, exist_ok=True)
        scripts = base / "scripts"
        pasos = [
            (
                "contrato",
                [
                    sys.executable,
                    str(scripts / INV19),
                    "--root",
                    str(base),
                    "contract",
                    "--json",
                    "--out",
                    str(target / "validacion_contrato.json"),
                ],
            ),
            (
                "piloto",
                [
                    sys.executable,
                    str(scripts / INV19),
                    "--root",
                    str(base),
                    "pilot",
                    "--all-sources",
                    # El lote va después de `--all-sources` para que la traza de la llamada siga
                    # diciendo, tal cual, qué modo de corpus se pidió.
                    "--batch-size",
                    str(int(lote_normas)),
                    "--json",
                    "--max-rss-mb",
                    str(int(limite_mb)),
                    "--out",
                    str(target / "validacion_piloto.json"),
                ],
            ),
            (
                "recorte",
                [
                    sys.executable,
                    str(scripts / INV19),
                    "--root",
                    str(base),
                    "simulate",
                    "--max-events",
                    "20",
                    "--json",
                    "--out",
                    str(target / "validacion_recorte.json"),
                ],
            ),
        ]
        codigos: dict[str, int] = {}
        rota = False
        for nombre, argv in pasos:
            # Cada paso es un hijo nuevo: que la guardia corte el piloto no invalida la medida del
            # recorte, que es otro proceso. Se sigue, y el corte queda dicho paso a paso.
            run = run_guarded(
                argv,
                limite_mb=limite_mb,
                intervalo=intervalo,
                cwd=base,
                tiempo_max_s=tiempo_max_s,
            )
            codigos[nombre] = run["code"]
            report["pasos"].append(
                {
                    "nombre": nombre,
                    "guardia": run["guardia"],
                    "code": run["code"],
                    "code_hijo": run["code_hijo"],
                    "rss_pico_mb": run["rss_pico_mb"],
                    "procesos_pico": run["procesos_pico"],
                    "segundos": run["segundos"],
                    "stderr": run["stderr"] if run["code"] not in (EXIT_OK, EXIT_PENDIENTE) else "",
                }
            )
            if run["code"] == EXIT_GUARDIA:
                rota = True

        contrato = _leer_json(target / "validacion_contrato.json") or None
        piloto = _leer_json(target / "validacion_piloto.json") or None
        recorte = _leer_json(target / "validacion_recorte.json") or None

        ejes = evaluar_ejes(
            contrato=contrato,
            piloto=piloto,
            recorte=recorte,
            codigos=codigos,
            normas_esperadas=normas_esperadas,
        )
        report["ejes"] = ejes
        estado, bloqueos = _estado_global(
            ejes,
            guardia_rota=rota,
            alcance_piloto=(piloto or {}).get("alcance"),
            codigo_piloto=codigos.get("piloto"),
        )
        report["estado"] = estado
        report["bloqueos"] = bloqueos
        if rota:
            report["bloqueos"] = list(
                dict.fromkeys(
                    bloqueos
                    + [f"`{paso['nombre']}`: {paso['guardia']}" for paso in report["pasos"] if paso["guardia"] != "ok"]
                )
            )
        report["cobertura"] = {
            "normas_esperadas": normas_esperadas,
            "normas_cubiertas": (piloto or {}).get("resumen", {}).get("normas"),
            "alcance_piloto": (piloto or {}).get("alcance"),
        }
        # Lo que el propio piloto bloquea se copia tal cual: el eje dice lo que se midió y esto dice
        # lo que el flujo ya sabía de sí mismo. No se descarta para que el rol 3 lo juzgue.
        report["piloto"] = {
            "estado": (piloto or {}).get("estado"),
            "ok": (piloto or {}).get("ok"),
            "code": codigos.get("piloto"),
            "bloqueos": list((piloto or {}).get("bloqueos") or []),
        }
        # El plan de lotes del piloto se copia para que el informe de la guardia diga con cuántas
        # normas por ventana se midió el pico: sin ese dato, un RSS menor no se puede atribuir a nada.
        report["lotes"] = (piloto or {}).get("lotes")
        report["rss_pico_mb"] = max(
            (paso.get("rss_pico_mb") or 0 for paso in report["pasos"]), default=0
        )
        report["segundos"] = round(time.perf_counter() - started, 3)
        return report
    finally:
        os.close(handle)


def exit_code(estado: str) -> int:
    return {
        "acreditado": EXIT_OK,
        "fallido": EXIT_FALLO,
        "bloqueado": EXIT_PENDIENTE,
        "guardia_excedida": EXIT_GUARDIA,
    }.get(estado, EXIT_FALLO)


def _informe_bloqueado(root: Path, motivo: str, *, limite_mb: float) -> dict[str, Any]:
    """El informe mínimo de una validación que no llegó a arrancar, con el motivo dicho."""

    return {
        "schema": SCHEMA_VALIDACION,
        "root": str(root),
        "guardia": {"limite_mb": limite_mb, "externa": True},
        "precondiciones": {
            "memoria": {},
            "limites": {"limite_mb": limite_mb},
            "ok": False,
            "bloqueos": [motivo],
        },
        "pasos": [],
        "ejes": {},
        "estado": "bloqueado",
        "bloqueos": [motivo],
        "sin_servicios": True,
        "t3_real": False,
        "segundos": 0.0,
    }


# ---------------------------------------------------------------------------------------------
# Presentación
# ---------------------------------------------------------------------------------------------


def render_markdown(report: dict[str, Any]) -> str:
    """Informe legible de la validación: precondiciones, pasos y un eje por promesa."""

    lines = ["# Validación de las 44 normas (INV19)", ""]
    lines.append(f"- estado: **{report['estado']}**")
    if report.get("cobertura"):
        cobertura = report["cobertura"]
        lines.append(
            f"- cobertura: {cobertura.get('normas_cubiertas')} de {cobertura.get('normas_esperadas')} "
            f"normas (alcance `{cobertura.get('alcance_piloto')}`)"
        )
    lines.append(
        f"- guardia: {report['guardia']['limite_mb']:g} MB del árbol entero, externa · "
        f"lotes de {report['guardia'].get('lote_normas', LOTE_NORMAS)} norma(s)"
    )
    lines.append(f"- RSS máximo medido: {report.get('rss_pico_mb')} MB")
    lines.append(f"- segundos: {report.get('segundos')}")
    lines.append("")
    lines.extend(["## Precondiciones", ""])
    memoria = report["precondiciones"]["memoria"]
    lines.extend(
        [
            "| Requisito | Valor |",
            "| :--- | :--- |",
            f"| Memoria total | {memoria.get('total_mb')} MB |",
            f"| Libre | {memoria.get('libre_porcentaje')} % |",
            f"| Disponible | {memoria.get('disponible_mb')} MB |",
            f"| Swap en uso | {memoria.get('swap_usado_mb')} MB |",
            "",
        ]
    )
    for bloqueo in report["precondiciones"]["bloqueos"]:
        lines.append(f"- bloqueo: {bloqueo}")
    lines.append("")
    lines.extend(["## Pasos (en secuencia, uno cada vez)", ""])
    lines.extend(["| Paso | Guardia | Salida | RSS pico | Segundos |", "| :--- | :--- | :--- | :--- | :--- |"])
    for paso in report["pasos"]:
        lines.append(
            f"| {paso['nombre']} | {paso['guardia']} | {paso['code']} | "
            f"{paso.get('rss_pico_mb')} MB | {paso.get('segundos')} |"
        )
    lines.append("")
    lines.extend(["## Ejes", ""])
    lines.extend(["| Eje | Estado | Detalle |", "| :--- | :--- | :--- |"])
    for name, eje in report["ejes"].items():
        lines.append(f"| `{name}` | {eje['estado']} | {eje['detalle']} |")
    lines.append("")
    if report["bloqueos"]:
        lines.extend(["## Bloqueos", ""])
        lines.extend(f"- {bloqueo}" for bloqueo in report["bloqueos"])
        lines.append("")
    return "\n".join(lines)


def _emit(payload: Any, *, out: Path | None, json_format: bool) -> None:
    text = json.dumps(payload, ensure_ascii=False, indent=2) if json_format else str(payload)
    if not text.endswith("\n"):
        text += "\n"
    if out is None:
        sys.stdout.write(text)
        sys.stdout.flush()
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")


# ---------------------------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------------------------


def cmd_guard(args: argparse.Namespace) -> int:
    run = run_guarded(
        list(args.command),
        limite_mb=args.limite_mb,
        intervalo=args.intervalo,
        cwd=args.root,
        cap_salida=None,
        tiempo_max_s=args.tiempo_max,
    )
    if run["stdout"]:
        sys.stdout.write(run["stdout"])
    if run["stderr"]:
        sys.stderr.write(run["stderr"])
    if args.json:
        report = {key: run[key] for key in run if key not in ("stdout", "stderr")}
        _emit(report, out=args.out, json_format=True)
    return int(run["code"])


def cmd_validate(args: argparse.Namespace) -> int:
    try:
        report = validate(
            args.root,
            limite_mb=args.limite_mb,
            intervalo=args.intervalo,
            workdir=args.workdir,
            tiempo_max_s=args.tiempo_max,
            lote_normas=args.lote_normas,
        )
    except GuardError as exc:
        report = _informe_bloqueado(args.root, str(exc), limite_mb=args.limite_mb)
    out = args.out
    if out is None and not args.no_write:
        out = (Path(args.workdir) if args.workdir else Path(args.root) / TARGET_REL) / "validacion.json"
    if args.json:
        _emit(report, out=None if args.no_write else out, json_format=True)
    else:
        _emit(render_markdown(report), out=out, json_format=False)
    return exit_code(report["estado"])


def cmd_estado(args: argparse.Namespace) -> int:
    """Lo que la máquina publica ahora mismo: presión, memoria disponible y swap. No ejecuta nada."""

    memoria = read_system_memory()
    pre = evaluar_precondiciones(memoria, limite_mb=args.limite_mb)
    payload = {
        "schema": SCHEMA_GUARDIA,
        "memoria": memoria,
        "limites": pre["limites"],
        "ok": pre["ok"],
        "bloqueos": pre["bloqueos"],
    }
    if args.json:
        _emit(payload, out=args.out, json_format=True)
    else:
        lines = [
            "# Estado de memoria y guardia",
            "",
            f"- memoria total: {memoria.get('total_mb')} MB",
            f"- libre: {memoria.get('libre_porcentaje')} %",
            f"- disponible: {memoria.get('disponible_mb')} MB",
            f"- swap en uso: {memoria.get('swap_usado_mb')} MB",
            f"- tope por árbol: {args.limite_mb:g} MB",
            f"- precondiciones: {'ok' if pre['ok'] else 'bloqueado'}",
        ]
        lines.extend(f"- bloqueo: {bloqueo}" for bloqueo in pre["bloqueos"])
        _emit("\n".join(lines) + "\n", out=args.out, json_format=False)
    return EXIT_OK if pre["ok"] else EXIT_PENDIENTE


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_inv_guard.py",
        description=(
            "Guardia externa de RSS por árbol de procesos (macOS) y validación de las 44 normas de "
            "INV19. No activa nada: no hay servicios, no hay T3 real y no se escribe fuera de "
            "`_target/`."
        ),
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    sub = parser.add_subparsers(dest="command", required=True)

    guard = sub.add_parser("guard", help="ejecuta un comando bajo la guardia de RSS del árbol")
    guard.add_argument("--limite-mb", type=float, default=LIMITE_MB, help="tope del árbol en MiB")
    guard.add_argument("--intervalo", type=float, default=INTERVALO_S, help="cadencia de medida (s)")
    guard.add_argument(
        "--tiempo-max",
        type=float,
        default=TIEMPO_MAX_S,
        help="tope de pared del comando en segundos (0 para no acotar)",
    )
    guard.add_argument("--json", action="store_true")
    guard.add_argument("--out", type=Path, default=None)
    guard.add_argument("command", nargs=argparse.REMAINDER, help="comando (tras `--`)")
    guard.set_defaults(func=cmd_guard)

    val = sub.add_parser("validate", help="valida las 44 normas en secuencia bajo la guardia")
    val.add_argument("--limite-mb", type=float, default=LIMITE_MB)
    val.add_argument("--intervalo", type=float, default=INTERVALO_S)
    val.add_argument(
        "--tiempo-max",
        type=float,
        default=TIEMPO_MAX_S,
        help="tope de pared de cada paso en segundos",
    )
    val.add_argument(
        "--batch-size",
        "--lote-normas",
        dest="lote_normas",
        type=int,
        default=LOTE_NORMAS,
        metavar="N",
        help=f"normas por lote del piloto (por defecto {LOTE_NORMAS})",
    )
    val.add_argument("--workdir", type=Path, default=None)
    val.add_argument("--json", action="store_true")
    val.add_argument("--out", type=Path, default=None)
    val.add_argument("--no-write", action="store_true", help="no escribe el informe")
    val.set_defaults(func=cmd_validate)

    estado = sub.add_parser("estado", help="publica presión, memoria disponible y swap")
    estado.add_argument("--limite-mb", type=float, default=LIMITE_MB)
    estado.add_argument("--json", action="store_true")
    estado.add_argument("--out", type=Path, default=None)
    estado.set_defaults(func=cmd_estado)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if getattr(args, "command", None) is not None:
        # `argparse.REMAINDER` deja el `--` delante cuando se escribe: no es parte del comando.
        if args.command and args.command[0] == "--":
            args.command = args.command[1:]
        if not args.command:
            parser.error("falta el comando a ejecutar tras `--`")
    try:
        return int(args.func(args))
    except GuardError as exc:
        sys.stderr.write(f"lg_inv_guard.py: {exc}\n")
        return EXIT_GUARDIA


if __name__ == "__main__":
    sys.exit(main())
