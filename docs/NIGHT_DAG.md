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
| `limits` | `supervisors` (responsables), `supervisors_relaxed`, `agents_total` (responsables + hijos), `children_per_lead`, `new_launches`, `fix_rounds_per_task`, `launch_attempts_per_task`. |
| `delegation` | `required`, `max_children_per_parent`, `max_simultaneous_children`, `max_depth`, `second_child_needs_free_global_slot`. |
| `target_useful_agents` | Objetivo sostenido de agentes **útiles** (6 en la noche de Pazos). |
| `resources` + `resources.relaxed` | Guardas de carga, memoria y disco; `relaxed.sustained_ticks` habilita el cupo ampliado. |
| `phases[]` | Raíces independientes: `id`, `branch`, `phase`, `independent`. |
| `prompts` | `preamble`, `work[<id>]`, `audit`, `fix`, `wrap_warning`, `wrap_stop`. |
| `adopted[]` | Hilos que ya existían y se **vigilan**, nunca se relanzan. |

Los prompts deben llevar siempre este bloque (adaptado del plan de Pazos), porque es lo que hace
que seis responsables quepan sin saturar su contexto:

```
Delegación obligatoria con presupuesto. Plan breve y al menos un trabajo acotado y separable
(fuente/contrato, código, Oracle ciego, adversarios o revisión) delegado a un subagente; si no hay
ninguno separable, dilo en el JSON final. Hasta 2 hijos, profundidad 1 (los hijos no delegan), mismo
modelo y permisos, worktrees y contratos disjuntos; el segundo hijo solo si queda plaza global
(6 responsables + 6 hijos) y los recursos lo permiten. Conserva el contexto principal como
integrador; del hijo acepta solo un informe compacto con rutas, SHAs y resultados. El Oracle nunca
lee la implementación ni los esperados del Coder. Un auditor subordinado del mismo autor no es el
auditor independiente de aceptación.
```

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
2. **Cupos, contados por separado.** `supervisors` responsables (adoptados + nuestros) y
   `agents_total` que incluye hijos: 6 responsables + 6 hijos = 12 activos con el plan de Pazos. El
   objetivo de agentes útiles cuenta **solo responsables**: un hijo no sustituye a un padre. El
   cupo ampliado (`supervisors_relaxed`) solo se activa con holgura sostenida; el cupo es un objetivo,
   no una obligación de lanzar cuando los recursos o la cuota no acompañan.
3. **Delegación con presupuesto (obligatoria en los prompts).** Cada responsable hace un plan breve y
   delega al menos un trabajo acotado y separable (fuente/contrato, código, Oracle ciego, adversarios
   o revisión) a un subagente; si no hay ninguno separable, lo dice en su JSON final. Límites: hasta
   2 hijos por responsable, profundidad 1 (los hijos no delegan), mismo modelo y permisos,
   worktrees y contratos disjuntos. El segundo hijo solo si queda plaza global y los recursos lo
   permiten. El padre conserva el contexto principal como integrador y del hijo acepta solo un
   informe compacto con rutas, SHAs y resultados. El Oracle nunca lee la implementación ni los
   esperados del Coder, y un auditor subordinado del mismo autor no es el auditor independiente de
   aceptación.
4. **Cómo se cuentan los hijos.** `t3 thread list --json` trae `parentThreadId`, así que el cupo de
   hijos y la profundidad se miden sobre el estado real, no sobre lo que diga un agente: un hijo es
   un hilo con `parentThreadId` de un responsable y estado activo. Si esa lectura no estuviera
   disponible, el adaptador mantiene el cupo conservador y lo reporta en `blockers` en vez de
   suponer que no hay hijos.
5. **Agentes útiles.** `useful_n` cuenta los que trabajan de verdad: ni el hilo que instaló la
   noche, ni los que están en `waiting` esperando una respuesta que este proceso no da (cuestiones
   jurídicas o secretos no se contestan nunca desde aquí). Si `useful_n` queda por debajo del
   objetivo, el resumen trae el motivo en `blockers`.
6. **Deadline.** Desde `deadline - stop_new_task_minutes_before_deadline` no se lanza nada; al
   llegar, se avisa a los hilos propios para que cierren y guarden, y el bucle termina.
7. **Entrega y auditoría.** Una entrega es una PR real: se detecta con `gh pr list --head <rama>` y
   se toma el `headRefOid`. Después se lanza un `AUD-*` en un worktree sobre ese SHA exacto, que
   devuelve `{"verdict": "PASS|BLOCK", "sha": "<40 hex>", "paths": […], "reparable": bool}`. Solo un
   `PASS` con el SHA exacto verifica. `BLOCK` reparable abre una corrección en la misma rama; como
   máximo `fix_rounds_per_task` rondas. Nada de merge automático a `main`.
8. **Tope de lanzamientos.** `new_launches` cuenta todo lo lanzado, incluidas auditorías y
   correcciones. Nada de reintentos infinitos: `launch_attempts_per_task` y, si el camino de
   lanzamiento falla tres veces seguidas, `halt=launch-path-unsupported`.
9. **Fail closed.** Sin lectura de `t3 thread list` no se lanza. Si `state.json` no se puede
   interpretar, el proceso muere en vez de pisarlo. Si un hilo no sale con el `expected_runtime_mode`,
   el lanzamiento no se cuenta y el bucle se para.

## Estados terminales monotónicos y reconciliación por SHA

Un trabajo `VERIFIED` no vuelve atrás. El hecho se guarda con su SHA exacto en `verified_sha`, y
`reconcile()` comprueba en cada tick que el head de la PR sigue siendo ese SHA. Si se mueve:

- el trabajo sigue `VERIFIED` (no se pierde el hecho) y se marca `head_drift` con el head nuevo;
- se abre una auditoría **nueva** (`AUD-<tarea>-r<n>`) de ese head, que pasa a `AUDITED_STALE` si el
  head se vuelve a mover durante la auditoría;
- un `PASS` de un SHA que ya no es el head **no verifica** nada.

Las correcciones se procesan una sola vez: al entregar pasan a `FIX_DELIVERED` (terminal) y no
reabren el trabajo que ya estaba verificado. Esto cierra el bug real de la noche del 15: tres `FIX`
quedaban en `LAUNCHED`, el trabajo volvía a `PR_READY`/`AUDIT_PENDING` y el DAG se quedaba sin
candidatas 7,5 h con las plazas libres.

### Auditorías de un SHA ya acreditado

Tres reglas impiden que un SHA verificado vuelva a generar trabajo (bug real del 16-12: `WORK-D`
estaba `VERIFIED` en `8742b263e51e` con `AUD-WORK-D-r4` y `r5` en `PENDING` tras cinco rondas):

1. **`AUDITED_STALE` es terminal.** Antes se reprocesaba en cada tick, incrementaba `audit_round` y
   creaba una auditoría nueva por tick: el `audit_round` 5 de `WORK-D` venía de ahí.
2. **Un SHA no se audita dos veces a la vez.** `ensure_audit` reutiliza la auditoría viva del mismo
   par `(trabajo, SHA)`; una auditoría ya cerrada (`AUDITED_*`) no se reutiliza, porque una ronda
   nueva lleva su propio identificador.
3. **Retirada con motivo.** Al final de cada tick, las auditorías en cola de un SHA ya acreditado o
   de un trabajo cerrado pasan a `RETIRED_VERIFIED` / `RETIRED_SUPERSEDED` / `RETIRED_DUPLICATE`,
   con `retired_reason`, `retired_at` y evento `audit-retired` en el log. No se borra historia.

Además, una auditoría que sale `stale` ahora se abre **del head real** (`work.sha = head`), no del SHA
que ya no está en la rama; si el head vuelve al SHA acreditado no se abre ninguna auditoría.

Simulación sobre una copia del estado real del 16-12 (`tick --dry-run`, sin tocar el servicio):
`AUD-WORK-D-r4` y `r5` → `RETIRED_VERIFIED` con motivo `already-verified`; `WORK-D` sigue `VERIFIED`
en `8742b263e51e`; los lanzamientos del tick son 0.

## Mantenimiento de cachés de compilación (simulación)

Cada worktree deja `_build/` (ignorado por git: `.gitignore` líneas 1-2 ignoran `_build/` y
`_target/`). Es lo que llena el disco, y el disco es el recurso que más veces ha parado la noche.
`maintain` mide qué se podría recuperar **sin borrar nada**:

```sh
python3 scripts/night_dag.py maintain --plan <plan.json> \
  --worktrees-root ~/.t3/worktrees/quod [--cache-dirs _build] [--report-out informe.json]
```

`--apply` existe solo para fallar con código 2 y el mensaje de que esta versión simula. Reglas de
elegibilidad (todas obligatorias; el primer fallo es el motivo que se publica):

| Condición | Motivo si falla |
| :--- | :--- |
| ruta validada: nombre esperado, dentro del árbol, sin symlink, fuera del estado | `ruta:*` |
| ni la ruta ni el título del worktree apuntan a un hilo vivo | `hilo-vivo` |
| dueño identificado por el estado o por la **rama exacta** de una única tarea | `worktree-desconocido` |
| tarea en estado terminal (`VERIFIED`, `BLOCKED*`, `STALLED`…) | `tarea-no-terminada:<estado>` |
| commit preservado (PR o `verified_sha`) | `commit-sin-preservar` |
| `git status --porcelain` limpio | `git:<salida>` |

La atribución por rama es necesaria porque `t3 thread list --json` **no publica `worktreePath`** en
esta versión (0 de 96 hilos); `t3 thread show` sí lo trae, pero se consulta solo por tarea. Nunca se
adivina por el nombre de la carpeta, y dos tareas con la misma rama dejan el worktree sin atribuir.

Informe real del 16-12 15:33 CET (`~/.t3/worktrees/quod`):

| Métrica | Valor |
| :--- | :--- |
| cachés `_build` inventariadas | 15, **3,76 GB** |
| elegibles | 2, **0,14 GB** (`WORK-K` PR 97, `WORK-I` PR 96, atribuidas por rama) |
| mayor caché excluida | **2,89 GB**, `PR_READY` (`pazos-cont-ss-iva-frontera-20261216`) |
| resto excluido | 6 `AUDITED_BLOCK`, 2 `AUDITED_PASS`, 2 `FIX_DELIVERED`, 1 `REVIEW_FIX_DELIVERED`, 1 `INTEGRATION_PR_READY` |
| disco libre / umbral | 2,8 GB / 6 GB → `would_unblock: false` (2,8 + 0,14 < 6) |
| plazas `clerk_slot` | 2 libres en `/run/user/1000/quod-clerk-slots` |

Conclusión medida: **limpiar las cachés elegibles no desbloquea la noche**. El disco es 97 GiB con
90 GiB usados y no hay espacio sin asignar en el disco virtual (vda 102400 MiB = 512 + 101886 + 2 de
alineación), ni LVM, ni segundo volumen. `/nix/store` son 24 GB con `nix-store --gc --print-dead` = 0
rutas muertas: no hay basura que recoger. El `swapfile` de 6 GB es la palanca no destructiva más
grande sin tocar el hipervisor.

### Qué soporta Clerk para mantenimiento

No hay `clerk clean` ni subcomando de caché: los que aparecen en el repositorio son `clerk start`,
`clerk typecheck`, `clerk test` y `clerk build`. El mecanismo soportado es de directorio: las salidas
viven en `_build/` o en `$CLERK_BUILD_DIR` (`scripts/mutation_test.py` ya lo redirige a un sandbox), y
se regeneran con `clerk start` / `clerk typecheck`. Por eso una activación futura sería: reservar
**todas** las plazas con `scripts/clerk_slot.sh`, borrar solo `_build/` elegibles y volver a calentar
cada worktree con `clerk start` dentro del mismo cerrojo de compilación.

Pendiente antes de activar el borrado real: (1) confirmar en la máquina que la versión de `clerk`
instalada no trae un comando de limpieza propio; (2) reservar el cerrojo con `clerk_slot.sh` y
verificar que no queda ninguna compilación en marcha; (3) decidir qué hacer con los 2,89 GB de un
worktree que otra línea de trabajo está usando; (4) medir el coste de regeneración por worktree antes
de tocar los ~3,7 GB.

## Modo continuo (sin parada horaria)

`mode: "continuous"` permite un plan sin `deadline`. A cambio, **obliga** a un límite por ventana
móvil: `limits.window = {"launches": N, "hours": H}`. No hay cap histórico que pare la producción
para siempre: pasadas H horas, esos lanzamientos salen de la ventana y vuelve a haber hueco. El modo
`window` (con `deadline`) sigue siendo el de una noche concreta.

```json
{"mode": "continuous", "limits": {"window": {"launches": 18, "hours": 6}}}
```

## Watchdog

Cada tick, si hay plazas libres y **no** hay candidata, el watchdog clasifica el motivo y lo deja por
escrito en `_target/night_dag/alerts.log` y en el evento `watchdog` del log:

| Clase | Significado |
| :--- | :--- |
| `exhausted` | todo cerrado: el DAG no tiene más trabajo de esta cola |
| `stalled` | hay tareas abiertas que no avanzan (hilo activo sin entrega, estado a medias) |
| `state-error` | algún hilo no se pudo leer |

No reinicia nada ni lanza agentes para "hacer bulto": avisa y espera. La alerta solo se repite cuando
cambia la clase o el conjunto de tareas abiertas.

## Tareas externas: revisión de PR e integración

`external_tasks` permite revisar PRs ajenas y montar el staging sin inventar trabajo:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `review` (auditoría de una PR por SHA exacto) o `integration` (staging serial) |
| `pr`, `sha`, `branch`, `pr_branch` | Número de PR, commit exacto a auditar, rama de trabajo y rama de la PR revisada |
| `prompt_key` | Clave de `prompts.extra` (el texto nunca viene de un agente) |

`review` termina en `REVIEW_PASS`, `REVIEW_BLOCK` o `REVIEW_STALE` (si el head ya no es el auditado).
`integration` termina en `INTEGRATION_PR_READY` cuando detecta la PR **borrador** de staging, o en
`INTEGRATION_NO_PR`; nunca fusiona a `main`.

## Prompts externos y recuperación de intentos

Los prompts de `prompts.extra` se rellenan por **sustitución de tokens** (`{pr}`, `{sha}`, `{branch}`,
`{base_sha}`), no con `.format`: llevan bloques JSON con llaves y un `.format` los rompería
(`KeyError: '"verdict"'`, visto en el primer tick de la reanudación).

Un lanzamiento se escribe en el estado como `INTENDED` **antes** de llamar a `t3`, para que un corte
no deje un hilo huérfano. Al cargar, todo `INTENDED` sin `thread` vuelve a `PENDING`/`REVIEW_PENDING`
y se reintenta; si el hilo sí existe, se adopta por título y no se duplica.

## Sin límite por tiempo y presupuesto de hijos

`limits.window: null` (explícito) desactiva el tope de lanzamientos por tiempo en modo continuo.
Siguen mandando los cupos de máquina, el backoff real del proveedor y `launch_attempts_per_task`.

La API local (`t3 thread list --json`) **no reporta `parentThreadId`** en esta versión: ningún hilo del
proyecto lo trae, así que el cupo de hijos no es observable. Consecuencia práctica: el presupuesto se
baja a **un hijo simultáneo por responsable** (6 + 6 = 12 activos) y el resumen publica
`children_observable: false` para que nadie confunda "0 hijos" con "no hay hijos". Si una versión
futura expone la relación, se restaura el segundo hijo.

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
python3 scripts/night_dag.py maintain --plan <plan.json> --worktrees-root ~/.t3/worktrees/quod
python3 scripts/night_dag.py run     --plan <plan.json> [--until <iso>] [--max-hours N]
```

Tests: `python3 -m unittest scripts.tests.test_night_dag` (63 pruebas; incluye mantenimiento con
árboles sintéticos, deduplicación de auditorías y transiciones de estados terminales).
