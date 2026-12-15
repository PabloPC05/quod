# Plan nocturno en DAG (`scripts/night_dag.py`)

Un plan de una noche es un **DAG cerrado de raíces independientes** con deadline absoluto, no un
supervisor nuevo. El ejecutor, el sondeo y la clasificación de estados son los del pipeline
versionado; aquí solo se añade la decisión de qué lanzar, cuándo parar y qué cuenta como entrega.

## Qué reutiliza (no lo reescribe)

| Pieza | De dónde sale |
| :--- | :--- |
| Lanzar un agente en worktree aislado | `wave2c_scheduler.T3PoolRunner.start` (`t3 thread start` sin `--wait`) |
| Estado de un hilo | `wave2c_scheduler.classify_thread` (`t3 thread show --json`) |
| Proveedor, modelo y opción de razonamiento | `run_wave2_queue.T3_PROVIDER/T3_MODEL/T3_EFFORT_OPTION` |
| `ROOT`, `TARGET_DIR`, `AgentRun`, `executor` | `run_wave2_queue` |
| Semáforo de compilación (2 plazas) | `scripts/clerk_slot.sh`, exigido en los prompts |

`T3PoolRunner.start` acepta `extra_options` para pasar las opciones del plan (por ejemplo
`mode=auto-approve`) sin duplicar la construcción de `argv`.

## Plan

El plan es **dato**, no código: `python3 scripts/night_dag.py check --plan <plan.json>` lo valida
antes de lanzar nada. Claves:

| Clave | Contenido |
| :--- | :--- |
| `deadline` | ISO con zona (`2026-12-16T08:00:00+01:00`). Sin deadline no hay noche. |
| `base_sha`, `base_branch` | Commit exacto de `main` sobre el que se crean los worktrees. |
| `project_id`, `provider`, `model`, `model_options`, `thinking` | Destino T3 y opciones del modelo. |
| `expected_runtime_mode` | `full-access` por defecto; si un hilo sale con otro modo, **fail closed**. |
| `limits` | `supervisors` (objetivo de responsables), `supervisors_relaxed`, `agents_total`, `children_per_lead`, `new_launches`, `fix_rounds_per_task`, `launch_attempts_per_task`. |
| `target_useful_agents` | Objetivo sostenido de agentes **útiles** (6 en la noche de Pazos). |
| `resources` + `resources.relaxed` | Guardas de carga, memoria y disco; `relaxed.sustained_ticks` habilita el cupo ampliado. |
| `phases[]` | Raíces independientes: `id`, `branch`, `phase`, `independent`. |
| `prompts` | `preamble`, `work[<id>]`, `audit`, `fix`, `wrap_warning`, `wrap_stop`. |
| `adopted[]` | Hilos que ya existían y se **vigilan**, nunca se relanzan. |

Ejemplo mínimo (una raíz y su auditoría implícita):

```json
{
  "version": 1,
  "deadline": "2026-12-16T08:00:00+01:00",
  "base_sha": "6a076f2ffcbe2ed5121dc0840d36d3fdd8596275",
  "base_branch": "main",
  "project_id": "<id del proyecto T3>",
  "limits": {"supervisors": 6, "agents_total": 8, "children_per_lead": 2,
             "new_launches": 24, "fix_rounds_per_task": 2, "launch_attempts_per_task": 2},
  "target_useful_agents": 6,
  "resources": {"load_per_cpu_max": 1.5, "mem_available_mb_min": 1000, "disk_free_gb_min": 6,
                "relaxed": {"load_per_cpu_max": 0.6, "mem_available_mb_min": 3000,
                            "disk_free_gb_min": 12, "sustained_ticks": 3}},
  "phases": [{"phase": 1, "id": "WORK-A", "branch": "night/a", "independent": true}],
  "prompts": {"preamble": "Tarea {task_id}…", "work": {"WORK-A": "…"},
              "audit": "…{pr} {sha}…", "fix": "…{findings}…",
              "wrap_warning": "…", "wrap_stop": "…"},
  "adopted": []
}
```

Los prompts de Pazos viven junto al plan de la noche, **fuera del repositorio**: el plan genérico
está aquí y el contenido concreto de cada noche es configuración.

## Reglas de decisión

1. **Raíces independientes, no fases seriales.** Cada tick rellena todos los huecos que queden: si
   quedan plazas, entran varias raíces en el mismo tick (con `launch_stagger_seconds` entre ellas,
   no 50 s por cada una).
2. **Cupos.** `supervisors` responsables (adoptados + nuestros), `agents_total` contando hijos, y el
   tope de `children_per_lead`. El cupo ampliado (`supervisors_relaxed`) solo se activa con holgura
   sostenida; el cupo normal es el objetivo, no una obligación de lanzar.
3. **Agentes útiles.** `useful_n` cuenta los que trabajan de verdad: ni el hilo que instaló la
   noche, ni los que están en `waiting` esperando una respuesta que este proceso no da (cuestiones
   jurídicas o secretos no se contestan nunca desde aquí). Si `useful_n` queda por debajo del
   objetivo, el resumen trae el motivo en `blockers`.
4. **Deadline.** Desde `deadline - stop_new_task_minutes_before_deadline` no se lanza nada; al
   llegar, se avisa a los hilos propios para que cierren y guarden, y el bucle termina.
5. **Entrega y auditoría.** Una entrega es una PR real: se detecta con `gh pr list --head <rama>` y
   se toma el `headRefOid`. Después se lanza un `AUD-*` en un worktree sobre ese SHA exacto, que
   devuelve `{"verdict": "PASS|BLOCK", "sha": "<40 hex>", "paths": […], "reparable": bool}`. Solo un
   `PASS` con el SHA exacto verifica. `BLOCK` reparable abre una corrección en la misma rama; como
   máximo `fix_rounds_per_task` rondas. Nada de merge automático a `main`.
6. **Tope de lanzamientos.** `new_launches` cuenta todo lo lanzado, incluidas auditorías y
   correcciones. Nada de reintentos infinitos: `launch_attempts_per_task` y, si el camino de
   lanzamiento falla tres veces seguidas, `halt=launch-path-unsupported`.
7. **Fail closed.** Sin lectura de `t3 thread list` no se lanza. Si `state.json` no se puede
   interpretar, el proceso muere en vez de pisarlo. Si un hilo no sale con el `expected_runtime_mode`,
   el lanzamiento no se cuenta y el bucle se para.

## Estado y logs (fuera de git)

`_target/` está en `.gitignore`, así que una noche no ensucia el repositorio:

| Fichero | Contenido |
| :--- | :--- |
| `_target/night_dag/state.json` | Tareas, hilos, PRs, SHA, intentos, rondas y contadores. Escritura atómica. |
| `_target/night_dag/night.log` | JSONL append-only: `launched`, `pr-detected`, `verdict`, `verified`, `blocked`, `tick`. |
| `_target/night_dag/night_dag.lock` | `flock`: un solo bucle por plan y directorio. |

## Migración desde el supervisor privado (sin pérdida de estado)

La noche en curso puede haber empezado con un script privado (`state.json` propio). El adaptador
importa ese estado tal cual:

```sh
# 1) parar el supervisor anterior (no mata agentes: son hilos aparte)
systemctl --user stop <unidad-anterior>
# 2) importar el estado
python3 scripts/night_dag.py migrate --plan <plan.json> --from <state-anterior.json>
# 3) seguir con el pipeline versionado
python3 scripts/night_dag.py run --plan <plan.json>
```

`migrate` conserva `launches_total`, hilos, PRs, SHA auditados, intentos, rondas, `wrap_sent`,
`backoff_until` y `halt`, y anota `migrated_from` con los ticks y lanzamientos de origen. No relanza
nada: el título del hilo (`"<prefijo> <tarea>"`) es la clave de recuperación, así que un reinicio
adopta el hilo existente en vez de duplicarlo. El destino por defecto es `_target/night_dag/state.json`
y no se sobrescribe sin `--force`.

## Modo continuo

`run` tiene final siempre: el `deadline` del plan, o `--until`/`--max-hours` si es **anterior**. Un
`--until` posterior al deadline se rechaza: prolongar la ejecución es una decisión explícita, no un
efecto de arrancar un bucle. No hay ejecución indefinida por omisión.

## Comandos

```sh
python3 scripts/night_dag.py check   --plan <plan.json>          # valida y resume el plan
python3 scripts/night_dag.py tick    --plan <plan.json> --dry-run # un tick real, sin lanzar
python3 scripts/night_dag.py status  --plan <plan.json>          # estado persistente
python3 scripts/night_dag.py migrate --plan <plan.json> --from <state>.json
python3 scripts/night_dag.py run     --plan <plan.json> [--until <iso>] [--max-hours N]
```

Tests: `python3 -m unittest scripts.tests.test_night_dag`.
