# Oleada 2C (forales) con dos Opus en paralelo

Guía operativa para producir Navarra, Bizkaia, Gipuzkoa y Álava **sin tiempos muertos** en dos
máquinas, con un orquestador Opus en cada una y sin pisarse. El bucle mecánico lo lleva
`scripts/run_wave2_queue.py --watch`; los Opus solo revisan Planners, resuelven `ESCALATE_OPUS` y
cierran territorios.

Rama de trabajo de este documento: `feat/pipe-wave2c-watch-dual-opus`. Nada de lo que sigue se ha
lanzado todavía: el arranque es el Paso 0 y el Paso 4.

## 1. Reparto de territorios

| Máquina | Rama base | Comunidades | Ticket | Demonio | Opus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `dev-machine` | `main` (territorios en `wave-2c/navarra`, `wave-2c/bizkaia`) | Navarra (`navarra`) + Bizkaia (`bizkaia`) | `W2-NA-*`, `W2-BI-*` | `tasks run --watch --max-workers 9` (§4 bis) | **Opus-dev** |
| `luffy` | `feat/wave2c-luffy` | Gipuzkoa (`gipuzkoa`) + Álava (`alava`) | `W2-SS-*`, `W2-VI-*` | `--ccaa gipuzkoa alava` | **Opus-luffy** |

Siglas de ticket (`W2-<sigla>-NN`, únicas en todos los fragmentos, ver `AGENTS.md` §5.1): `NA`
Navarra, `BI` Bizkaia, `SS` Gipuzkoa, `VI` Álava. Están libres frente a las 15 siglas de la 2A/2B
(`AN AR AS CA CB CL CM CT CV EX GA IB LR M MU`), así que ningún id puede colisionar.

Los cuatro fragmentos del Planner (`docs/wave2_backlog/{navarra,bizkaia,gipuzkoa,alava}.json`) se
congelan en `main` en el Paso 0. A partir de ahí **cada demonio lanza solo los suyos** porque lleva
`--ccaa` explícito: `main` contiene los cuatro fragmentos, y sin ese filtro el demonio de
`dev-machine` se quedaría con los tickets de Gipuzkoa y Álava que son de `luffy`.

## 2. Las cuatro reglas de aislamiento obligatorio

1. **Territorios disjuntos.** `dev-machine` no toca `gipuzkoa` ni `alava`; `luffy` no toca
   `navarra` ni `bizkaia`. Ni por `--ccaa`, ni editando su fragmento, ni fusionando sus ramas
   `wave2/<ticket>/<rol>`. Los ficheros de módulo, tests y cierres son disjuntos por construcción
   (`src/ccaa/2026/<ccaa>/…`, `src/ccaa/tests/test_<modulo>…`): el único recurso compartido son los
   índices que se regeneran (Paso 6).
2. **Único dueño de `main`: Opus-dev.** Solo él fusiona y empuja `main`. Opus-luffy escribe
   **únicamente** en `feat/wave2c-luffy` (su demonio lleva `--base feat/wave2c-luffy` y su
   `--auto-push-every` empuja esa rama, nunca `main`). Cuando su territorio cruce, cierra su rama y
   avisa: la unión en `main` la hace Opus-dev con el procedimiento del Paso 6.
3. **Un fichero ADR por territorio, nunca compartido.** `docs/ADR/ADR_2C_navarra_bizkaia.md`
   (Opus-dev) y `docs/ADR/ADR_2C_gipuzkoa_alava.md` (Opus-luffy). Ninguno de los dos abre el ADR del
   otro ni crea un ADR por su cuenta fuera de su fichero. Es el cauce para las dudas que el
   `collect_reports.py --strict` rechaza: una duda con `needs_adr`, una de severidad `alta` o un
   `check` en `fail` no se resuelven "hablando", se resuelven con una entrada fechada en el ADR del
   territorio y, si toca, recongelando el fragmento.
   Nota de ruta: el directorio del repo es `docs/ADR/` (mayúsculas). En macOS el sistema de ficheros
   no distingue mayúsculas, en `dev-machine` sí: se escribe siempre así.
4. **Cuota compartida de Claude Max / Mistral Vibe.** El bucle mecánico (lanzar Coder y Oracle,
   cruzar, reintentar, fusionar) lo paga `run_wave2_queue.py --watch`; las llamadas de los Opus son
   el recurso escaso y compartido entre las dos máquinas. Por eso un Opus **no** lanza agentes a
   mano, no relanza tickets y no repite el trabajo del demonio: revisa Planners, decide los
   `ESCALATE_OPUS` y cierra territorios. Un ticket bloqueado por una dependencia no se desbloquea a
   mano: lo detecta el demonio en su siguiente ciclo.

## 3. Paso 0 — antes del minuto cero

Ninguna cola arranca hasta que los cuatro fragmentos estén congelados y cableados en `main`.

1. **Fijar las cuatro leyes forales en `sources/`.** Cada norma, con su commit y su huella, en
   `sources/MANIFEST.json` y en `sources/ccaa/2026/<ccaa>/` (mismo procedimiento que la 2B, ver
   `scripts/fetch_norm.sh` y `sources/README.md`). Norma matriz de cada territorio, a verificar en
   `legalize-es` antes de fijarla (consolidación y redacción vigente en 2026, con sus
   modificaciones):
   - Navarra: Decreto Foral Legislativo 4/2008, de 2 de junio, por el que se aprueba el Texto
     Refundido de la Ley Foral del Impuesto sobre la Renta de las Personas Físicas (id
     `BON-n-2008-90013`, en `legalize-es` `es-nc/4c/BON-n-2008-90013.md`). La Ley Foral 22/1998
     no es la norma vigente: el texto refundido la sustituyó.
   - Bizkaia: Norma Foral 13/2013, del Impuesto sobre la Renta de las Personas Físicas.
   - Gipuzkoa: Norma Foral 3/2014, del Impuesto sobre la Renta de las Personas Físicas.
   - Álava: Norma Foral 33/2013, del Impuesto sobre la Renta de las Personas Físicas.

   Los cuatro territorios tienen **ley propia**, no una variante de la LIRPF estatal: la escala, los
   mínimos y las deducciones no se heredan de `src/lirpf/2026/`, y el cierre de cada territorio
   consume sus propios módulos.
2. **Habilitar los slugs forales en el orquestador.** `scripts/orchestrate_wave2.py` solo conoce los
   15 slugs de régimen común (`COMMON_REGIME_CCAA`) y `prompt-planner` **rechaza** cualquier otro,
   así que `navarra`, `bizkaia`, `gipuzkoa` y `alava` se añaden ahí (con su identificador y su
   entrada de `docs/GLOSSARY.md`, `AGENTS.md` §1.4) antes de lanzar un Planner. Es un cambio fuera de
   los ficheros de esta rama.
3. **Lanzar los cuatro Planners en paralelo** y revisarlos jurídicamente: uno por comunidad, dos en
   cada máquina (`python3 scripts/orchestrate_wave2.py prompt-planner <ccaa>`). El Planner congela
   en su fragmento los `scopes`, la `catala-metadata` con su `catala_metadata_sha256`, los umbrales,
   las `edge_classes` con `edge_classes_strict: true`, la partición en tickets de ≤3 artículos y el
   par `test_file` + `oracle_test_file`. El backlog lo escribe quien lee la ley: no se copia de otra
   comunidad.
4. **Congelar y cablear los esqueletos en `main`**, uno por comunidad, y comprobar que el repo sigue
   en verde antes del minuto cero:

   ```bash
   for ccaa in navarra bizkaia gipuzkoa alava; do
     python3 scripts/wire_wave2.py "$ccaa" || exit 1
   done
   python3 scripts/wire_wave2.py navarra --check
   python3 scripts/check_repo.py
   git add docs/wave2_backlog docs/COVERAGE.md docs/SYMBOLS_INDEX.md clerk.toml src/ccaa
   git commit -m "feat(wave2c): congela y cablea los cuatro territorios forales"
   git push origin main
   ```

5. **Crear la rama de `luffy`** a partir de ese `main` ya congelado (una sola vez, antes de arrancar):

   ```bash
   # en luffy
   git fetch origin main
   git checkout -B feat/wave2c-luffy origin/main
   git push -u origin feat/wave2c-luffy
   ```

## 4. Arrancar el demonio continuo (comandos exactos)

En `dev-machine` el bucle mecánico es el **scheduler de tareas** del §4 bis; el bloque siguiente
queda como alternativa (modo por tickets, mismo script) por si hubiera que volver a él.

`dev-machine` (dueño de `main`, Navarra + Bizkaia), modo por tickets:

```bash
cd ~/quod
QUOD_CLERK_SLOTS=2 python3 scripts/run_wave2_queue.py \
  --base main --max-workers 8 \
  run --confirm \
  --ccaa navarra bizkaia \
  --watch --watch-interval 45 --watch-fetch \
  --auto-merge --cleanup-worktrees --auto-push-every 6
```

`luffy` (Gipuzkoa + Álava, rama `feat/wave2c-luffy`, sin dormir la máquina):

```bash
cd ~/quod
caffeinate -i env QUOD_CLERK_SLOTS=4 python3 scripts/run_wave2_queue.py \
  --base feat/wave2c-luffy --max-workers 12 \
  run --confirm \
  --ccaa gipuzkoa alava \
  --watch --watch-interval 45 --watch-fetch \
  --auto-merge --cleanup-worktrees --auto-push-every 6
```

Los flags de la máquina (`--base`, `--max-workers`, `--thinking-policy`, `--cache-nix-env`) van
**antes** del subcomando `run`; `argparse` no los admite detrás. El alcance y los del demonio
(`--ccaa`, `--exclude-ccaa`, `--tickets`, `--watch*`, `--auto-merge`, `--auto-push-every`) van
después.

Qué hace cada pieza (y por qué esos números):

| Flag | Efecto |
| :--- | :--- |
| `--ccaa <slug…>` | Alcance del demonio: solo lanza, espera y cuenta los tickets de esas comunidades. |
| `--max-workers 8` (12) | Semáforo de **agentes**: 2 agentes por ticket, así que 8 agentes son 4 tickets a la vez (12 → 6). Tope: 20. |
| `QUOD_CLERK_SLOTS=2` (4) | Plazas de compilación de la máquina (`scripts/clerk_slot.sh`, `flock` compartido por todos los worktrees). Los agentes piensan en paralelo, pero no compilan más de N a la vez: `dev-machine` tiene 6 vCPU. |
| `--watch` | Si queda algo del alcance en `PENDING`, `NOT_FROZEN` o `ESCALATE_OPUS`, no termina: duerme, recarga `_target/wave2_queue_state.json`, re-descubre `docs/wave2_backlog/*.json` y lanza lo que se haya desbloqueado. |
| `--watch-interval 45` | Segundos de cada ciclo de espera (por defecto 45; validado `> 0`). |
| `--watch-fetch` | `git fetch origin` de solo lectura en cada ciclo (no toca el árbol de trabajo; un fallo de red solo deja aviso). |
| `--auto-merge` | Integra las dos ramas del ticket en la base bajo `flock` en cuanto el cruce está verde. |
| `--cleanup-worktrees` | Borra los dos worktrees y las ramas temporales al integrar (`git worktree remove --force` + `git branch -d`). Un ticket escalado o con la fusión fallida los conserva. |
| `--auto-push-every 6` | Cada 6 fusiones —y al cerrar la ronda si quedan pendientes— `git push origin <base>` bajo el mismo `flock`. Un push que falla (sin red, sin credenciales) es un aviso en el log: no aborta la cola, no escala ningún ticket y se reintenta en el lote siguiente. |

Detalles que conviene tener a mano:

- **Cuándo sale.** Todos los tickets del alcance en `MERGED`/`READY_TO_MERGE` (o integrados). Un
  `Ctrl-C`/SIGTERM sale limpio con el estado ya en disco: al volver a arrancar, `resume()` devuelve a
  `READY` lo que quedó en vuelo y **no** relanza lo entregado (mira `git rev-list --count` de cada
  rama del rol).
- **Dónde se mira lo que se atasca.** Estado: `_target/wave2_queue_state.json` (`status` por ticket
  con sus ramas, hilos, intentos e historial). Informe de escalado, listo para leer sin reproducir el
  cruce: `_target/wave2_escalations/<ticket>.md`.
- **Cómo se desbloquea un `ESCALATE_OPUS`.** Opus lo resuelve en su ADR; si hay que reencolarlo,
  edita `_target/wave2_queue_state.json` (pon el ticket en `PENDING`) y el demonio recarga el estado
  en el ciclo siguiente y lo relanza, sin reiniciar nada. Un ticket marcado `needs_adr: true` en el
  fragmento no basta con eso: el plan lo devuelve a `ESCALATE_OPUS` en cada pasada, así que hay que
  **recongelar el fragmento** reflejando lo que decidió el ADR. Un `NOT_FROZEN` se desbloquea igual:
  recongelando.
- **Otro proveedor.** Por defecto usa el proveedor de Mistral Vibe; con OpenCode Go,
  `--provider opencode --model opencode-go/deepseek-v4.1-flash --effort-option variant`.

## 4 bis. `dev-machine`: scheduler de tareas (9 agentes continuos)

En `dev-machine` el demonio por tickets (§4) se sustituye por el **scheduler de tareas**
(`run_wave2_queue.py tasks`, código en `scripts/wave2c_scheduler.py`). La diferencia de fondo es la
unidad: el modo por tickets reserva Coder + Oracle a la vez (`--max-workers 18` = 9 tickets) y
espera a los dos; `tasks` programa **tareas** sueltas y `--max-workers 9` son exactamente 9 agentes
vivos. El modo por tickets no cambia y sigue siendo el de `luffy` (§4).

### Arranque (comandos exactos)

```bash
cd ~/actualizar-ramas/quod
# 1. Una vez: los 14 worktrees del pool en ../quod-pool/wt-2c-01..14, registrados como proyectos
#    de T3 (`t3 project add <ruta> --title quod-pool-NN`). Idempotente: repetirlo no duplica nada.
python3 scripts/run_wave2_queue.py tasks pool init
# 2. Rescate de lo que la cola por tickets dejó atascado (W2-CV-10: su Oracle bueno es r2-r2).
python3 scripts/run_wave2_queue.py tasks import-legacy _target/wave2_queue_state_cv.json \
  --branch W2-CV-10:oracle=wave2/W2-CV-10/oracle-r2-r2
# 3. Los Planners de F0 (P0) y el backfill P4 que toque (HANDOFF_2C.md §3).
python3 scripts/run_wave2_queue.py tasks add --planner navarra
python3 scripts/run_wave2_queue.py tasks add --planner bizkaia
python3 scripts/run_wave2_queue.py tasks add --ticket W2-LR-15
# 4. El scheduler, continuo.
QUOD_CLERK_SLOTS=2 python3 scripts/run_wave2_queue.py tasks run --confirm --watch --max-workers 9
```

`--max-workers` vale delante o detrás de `tasks run`; **dilo siempre** (el valor por defecto del
script es 12, el de la cola por tickets).

### Qué hace

| Pieza | Comportamiento |
| :--- | :--- |
| Fichero de tareas | `_target/wave_2c_dev.json`, releído en cada ciclo; toda escritura es leer-modificar-escribir bajo `flock` (`.lock` hermano) y `os.replace`. Opus puede `tasks add` / `approve` / `retry` en caliente. |
| Estados | `BLOCKED` → `READY` → `RUNNING` → `VERIFYING` → (`REVIEW_OPUS`, solo Planner) → `MERGING` → `MERGED`; `ESCALATED`. |
| Prioridad | Sin barreras ni `wait_all`: cada slot libre lo ocupa la `READY` de menor `priority` (desempate FIFO). P0 `F0` y `rebase_only` · P1 `F1` Navarra · P2 `F1` Bizkaia (rellena lo que Navarra no ocupa) · P3 `F2` auditor y `F3` fuzz (se crean solos al fusionarse su `F1`) · P4 backfill (`target_branch: main`). |
| Ramas | `F0`/`F1`/`F2`/`F3` de cada territorio van a `wave-2c/navarra` o `wave-2c/bizkaia` (se crean desde `main` la primera vez); cada tarea trabaja en `wave-2c/<ticket>/<rol>`. |
| Lanzamiento | `t3 thread start <worktree del pool> -` **sin** `--wait` ni `--worktree`; `STAGGER_SEC = 4` entre lanzamientos (`--stagger`). El estado se sondea con `t3 thread show <id> --json`. |
| Timeouts | `TASK_TIMEOUT_SEC = 1800` (`--task-timeout`) e `IDLE_TIMEOUT_SEC = 300` sin cambios en el hilo (`updatedAt`, `itemCount`) ni en el worktree (`HEAD`, `git status`) (`--idle-timeout`). `t3` v0.1.15 no tiene interrupt por CLI: la tarea pasa a `ESCALATED`, el slot se libera al instante y el worktree queda en **cuarentena** hasta que su hilo esté ocioso; si la cuarentena agota el pool, se repone uno nuevo (`wt-2c-15`…, hasta 6 de más). |
| Reintentos | `MAX_RETRIES = 2` (`--task-max-retries`): más de 2 fallos → `ESCALATED`. Un 429 / rate limit no gasta intento: backoff exponencial **de esa tarea** (30 s, 60 s… hasta 600 s), nunca pausa global. Un reintento que no mueve la rama no cuenta como entrega. |
| Pool | 14 worktrees persistentes, desacoplados de los slots. Al asignar: `git switch` a la rama de la tarea (o `-C <rama> <target>`), con `git clean -fdx` que respeta `_build`, `_target/nix-bin`, `.direnv` y `result`; al devolver, desacoplado en la base. Fallback `--pool-mode t3-worktree`: `t3 thread start --worktree <base> --branch <rama>` y pool lógico de 14 plazas. |
| `merge_worker` | Un único hilo, una unidad cada vez. Unidad = ticket (Coder + Oracle los dos en `VERIFYING`) o tarea suelta (auditor, Planner aprobado, fuzz, `cross_check`). Pasos: rebase de cada rama sobre su `target_branch` en un worktree del pool → `verify-scope --base <target>` → `cross_check_wave2.py` → `check_boundaries.py` → smoke `clerk typecheck` global (con `scripts/clerk_slot.sh`) → fast-forward del target → `integrate_wave2.py <ticket>` + `generate_symbol_index.py` (tras un Planner, `wire_wave2.py <ccaa>`) con su commit en el target. |
| Fallos de merge | Rebase en conflicto → la tarea vuelve a `READY` con `priority 0` y `rebase_only` (un agente que solo rebasa y resuelve dentro de sus `files_owned`). Cruce en rojo → *feedback* del `judge` (el del Oracle pasa por `oracle_feedback` y `assert_oracle_isolation`) y reintento hasta `MAX_RETRIES`. Cada `ESCALATED` deja `_target/wave2c_escalations/<tarea>.diff` y `<tarea>.err` (error de una línea). |
| Planner | Al terminar pasa a `REVIEW_OPUS`. `tasks approve F0-<ccaa>:planner` lo manda al `merge_worker`, que lo fusiona, corre `wire_wave2.py <ccaa>` y lo **expande** en tareas F1 (Coder + Oracle por ticket) con `files_owned` disjuntos; ninguna F1 puede tocar `clerk.toml` ni los índices. |
| Territorio | Toda tarea de `gipuzkoa`, `alava`, `W2-SS-*` o `W2-VI-*` se rechaza (`tasks add` sale con 2; una metida a mano queda `ESCALATED` sin lanzarse). |
| Huérfanos | Al arrancar y en cada ciclo de `--watch`: `RUNNING` sin hilo vivo → `VERIFYING` si su rama ya tiene la entrega (o `REVIEW_OPUS` si es un Planner), si no `READY`; un hilo que sigue vivo se adopta; `MERGING` → `VERIFYING`. Un solo `tasks run` por checkout (`_target/wave2c_scheduler.lock`). |
| Status | `_target/wave2c_status.json`, reescrito en cada ciclo: `updated_at`, `slots` {max, busy}, `pool` {free, busy, quarantined}, `active` [{task, role, elapsed_s}], `ready`, `blocked`, `verifying`, `review_opus`, `merged`, `escalated` [{task, error_1_linea}] y `post_merge_errors`. Es lo único que lee Opus-dev; `tasks status` imprime lo mismo. |

Dependencias que no están en esta rama: los slugs forales en `scripts/orchestrate_wave2.py` (sin
ellos `verify-scope <ccaa> --role planner` y el prompt del Planner rechazan `navarra`/`bizkaia`) y
`build_auditor_prompt` con el rol `auditor` en `verify-scope`. Mientras falten, la tarea afectada
queda `ESCALATED` con el motivo exacto en su `.err`.

## 5. Prompts listos para copiar y pegar

### 5.1 Hilo de Opus-dev (dueño de `main`, Navarra + Bizkaia)

```text
Eres Opus-dev: el único dueño de `main` en la Oleada 2C de Quod (regímenes forales).

TERRITORIO: Navarra (`navarra`, tickets W2-NA-*) y Bizkaia (`bizkaia`, W2-BI-*). Nada más.
El scheduler `scripts/run_wave2_queue.py tasks run --confirm --watch --max-workers 9` corre en
`dev-machine` (§4 bis de `docs/WAVE2C_DUAL_OPUS.md`): es él quien lanza Planners, Coders, Oracles y
auditores, corre el cruce ciego, reintenta, fusiona en `wave-2c/navarra` y `wave-2c/bizkaia` e
integra. Su estado está en `_target/wave2c_status.json` (no leas logs largos). Tú NO lanzas agentes, no relanzas tickets y no repites lo que hace el demonio: la cuota de
Claude Max / Mistral Vibe es compartida con la otra máquina y es el recurso escaso.

TUS TRES TRABAJOS, en este orden:
1. Revisar los Planners de `docs/wave2_backlog/navarra.json` y `docs/wave2_backlog/bizkaia.json`:
   `scopes` y `catala-metadata` congelada, umbrales, `edge_classes_strict`, partición en tickets de
   ≤3 artículos, y texto literal contra `sources/ccaa/2026/<ccaa>/`. Si un fragmento no se sostiene,
   se recongela antes de que su ticket se lance: no se "arregla" el código para que cuadre con una
   spec floja.
2. Resolver los `ESCALATED` del status: lee `_target/wave2c_escalations/<tarea>.err` (y su
   `.diff`) y decide con el BOE delante si la divergencia es del Coder, del Oracle o del Planner. Lo
   que sea criterio jurídico va a `docs/ADR/ADR_2C_navarra_bizkaia.md`, fechado y con el texto que
   lo sostiene. Para reencolar: `tasks retry <tarea>`; para un Planner revisado:
   `tasks approve F0-<ccaa>:planner`. El scheduler lo ve en el ciclo siguiente.
3. Cerrar el territorio: cuando Navarra y Bizkaia estén íntegras en `main`, ejecuta
   `python3 scripts/check_repo.py`, `python3 scripts/collect_reports.py --strict`,
   `python3 -m unittest discover -s scripts/tests` y el gate de Catala (`clerk typecheck`,
   `clerk test` en los tres backends), y deja el cierre en el ADR del territorio. Cuando `luffy`
   avise de que su territorio cruzó, haces tú la unión de `feat/wave2c-luffy` en `main` (Paso 6 de
   `docs/WAVE2C_DUAL_OPUS.md`).

REGLAS QUE NO PUEDES SALTARTE (AGENTS.md §1 y §5):
- Territorios disjuntos: no tocas `gipuzkoa`, `alava`, sus fragmentos, sus módulos ni la rama
  `feat/wave2c-luffy`. Ni para "ayudar".
- Único dueño de `main`: eres tú. Nadie más fusiona ni empuja `main` en esta oleada; tú no empujas
  nada que no haya pasado `check_repo.py`, `collect_reports.py --strict` y el gate de Catala.
- Un ADR por territorio y nunca compartido: solo `docs/ADR/ADR_2C_navarra_bizkaia.md`. El de `luffy`
  no se abre.
- El Oracle no ve el código del Coder. No pegues diffs del Coder en el hilo del Oracle ni adaptes un
  caso del Oracle a lo que devuelve el módulo: eso escala como duda `needs_adr`.
- Redondeo único al final (ADR 003 §3.d) y suelo en `$0` de las deducciones en cuota.
- Texto legal literal desde `sources/`: prohibido resumir o parafrasear el BOE.

CUOTA: antes de lanzar un trabajo largo, pregúntate si el demonio ya lo va a hacer. Un ticket
bloqueado por `depends_on` no se desbloquea a mano: lo detecta el demonio.

Empieza confirmando en una línea el estado del scheduler (`python3 scripts/run_wave2_queue.py tasks
status`) y qué es lo siguiente que te toca de los tres trabajos.
```

### 5.2 Hilo de Opus-luffy (dueño de `feat/wave2c-luffy`, Gipuzkoa + Álava)

```text
Eres Opus-luffy: el dueño de la rama `feat/wave2c-luffy` en la Oleada 2C de Quod (regímenes
forales). NO eres dueño de `main` y no lo tocas.

TERRITORIO: Gipuzkoa (`gipuzkoa`, tickets W2-SS-*) y Álava (`alava`, W2-VI-*). Nada más.
El demonio `scripts/run_wave2_queue.py --watch` corre en `luffy` bajo `caffeinate -i` con
`--ccaa gipuzkoa alava --base feat/wave2c-luffy --max-workers 12 --watch --auto-merge
--cleanup-worktrees --auto-push-every 6`: es él quien lanza Coder y Oracle, cruza, integra en
`feat/wave2c-luffy` y empuja esa rama. Tú NO lanzas agentes ni relanzas tickets: la cuota de
Claude Max / Mistral Vibe es compartida con `dev-machine` y es el recurso escaso.

TUS TRES TRABAJOS, en este orden:
1. Revisar los Planners de `docs/wave2_backlog/gipuzkoa.json` y `docs/wave2_backlog/alava.json`:
   `scopes` y `catala-metadata` congelada, umbrales, `edge_classes_strict`, tickets de ≤3 artículos y
   texto literal contra `sources/ccaa/2026/<ccaa>/`. Los dos territorios tienen ley propia (Norma
   Foral 3/2014 y Norma Foral 33/2013): no se hereda nada de la LIRPF estatal ni de Bizkaia.
2. Resolver los `ESCALATE_OPUS` del alcance: lee `_target/wave2_escalations/<ticket>.md` y decide con
   el BOE delante. El criterio jurídico va a `docs/ADR/ADR_2C_gipuzkoa_alava.md`, fechado y con el
   texto que lo sostiene. Si hay que reencolar, pon el ticket en `PENDING` en
   `_target/wave2_queue_state.json`: el demonio lo ve en el ciclo siguiente.
3. Cerrar el territorio en `feat/wave2c-luffy` (nunca en `main`): `python3 scripts/check_repo.py`,
   `python3 scripts/collect_reports.py --strict`, `python3 -m unittest discover -s scripts/tests` y
   el gate de Catala, todo sobre tu rama. Cuando Gipuzkoa y Álava estén íntegras, empuja la rama y
   avisa a Pablo con el resultado: la unión en `main` la hace Opus-dev.

REGLAS QUE NO PUEDES SALTARTE (AGENTS.md §1 y §5):
- Territorios disjuntos: no tocas `navarra`, `bizkaia`, sus fragmentos, sus módulos ni `main`. Ni
  para "ayudar" ni para resolver un conflicto: un conflicto en `main` es de Opus-dev.
- Opus-dev es el único dueño de `main`. Tú solo escribes en `feat/wave2c-luffy`; `git push` de tu
  demonio empuja esa rama, nunca `main`.
- Un ADR por territorio y nunca compartido: solo `docs/ADR/ADR_2C_gipuzkoa_alava.md`.
- El Oracle no ve el código del Coder. No pegues diffs del Coder en el hilo del Oracle ni adaptes un
  caso del Oracle a lo que devuelve el módulo: eso escala como duda `needs_adr`.
- Redondeo único al final (ADR 003 §3.d) y suelo en `$0` de las deducciones en cuota.
- Texto legal literal desde `sources/`: prohibido resumir o parafrasear el BOE.

CUOTA: antes de lanzar un trabajo largo, pregúntate si el demonio ya lo va a hacer. Un ticket
bloqueado por `depends_on` no se desbloquea a mano: lo detecta el demonio en su siguiente ciclo.

Empieza confirmando en una línea el estado del demonio (`python3 scripts/run_wave2_queue.py status`)
y qué es lo siguiente que te toca de los tres trabajos.
```

## 6. Fusión de `feat/wave2c-luffy` en `main` (la hace Opus-dev)

Al cerrar el territorio de `luffy`, `main` y `feat/wave2c-luffy` se han movido por separado. La
unión es **por `id` de backlog**, no "un lado gana": cada fragmento es de una comunidad distinta
(`navarra`/`bizkaia` en `main`, `gipuzkoa`/`alava` en la rama), así que lo que choca son los índices
compartidos, no el trabajo.

1. **Traer la rama y fusionar sin fast-forward**, desde `main` limpio:

   ```bash
   git checkout main && git pull --ff-only origin main
   git fetch origin feat/wave2c-luffy
   git merge --no-ff origin/feat/wave2c-luffy
   ```

2. **Resolver los conflictos de los cuatro ficheros compartidos** (los únicos que pueden chocar):

   | Fichero | Resolución |
   | :--- | :--- |
   | `docs/WAVE2_BACKLOG.json` | **Unión por `id`**: ni `--ours` ni `--theirs`. Un id repetido o un lado ganador rompe la puerta de cierres de `check_repo.py`. |
   | `clerk.toml` (target `ccaa_2026`) | Unión de `modules`, conservando el orden existente y sin duplicar. |
   | `docs/COVERAGE.md` | Unión de filas; una fila por ticket, con su módulo y su estado. |
   | `docs/SYMBOLS_INDEX.md` | **No se fusiona a mano**: se regenera (`git checkout --ours` y el generador del paso 4). |

   La unión de la fusión por `id`, tal cual:

   ```bash
   python3 - <<'PY'
   import json
   from pathlib import Path

   path = Path("docs/WAVE2_BACKLOG.json")
   data = json.loads(path.read_text(encoding="utf-8"))
   by_id: dict[str, dict] = {}
   for ticket in data.get("tickets") or []:
       by_id[str(ticket.get("id"))] = ticket  # el último gana; el contenido es el mismo ticket
   data["tickets"] = [by_id[key] for key in sorted(by_id)]
   path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
   print(f"{len(by_id)} ticket(s) en la fusión, sin ids repetidos")
   PY
   ```

3. **Cablear lo que llegó, en modo comprobación** (idempotente: nunca pisa un fichero existente):

   ```bash
   python3 scripts/wire_wave2.py gipuzkoa --check
   python3 scripts/wire_wave2.py alava --check
   ```

4. **Regenerar lo derivado** (nunca a mano, nunca fusionado):

   ```bash
   python3 scripts/wire_wave2.py gipuzkoa
   python3 scripts/wire_wave2.py alava
   python3 scripts/generate_symbol_index.py
   python3 scripts/generate_symbol_index.py --check
   ```

5. **Verificar la unión** antes de empujar nada:

   ```bash
   python3 scripts/check_repo.py
   python3 scripts/collect_reports.py --strict
   python3 -m unittest discover -s scripts/tests
   # gate de Catala, dentro del devShell
   nix develop --command bash -euo pipefail -c 'clerk typecheck && clerk test --backend ocaml && clerk test --backend python && clerk test --backend c'
   ```

6. **Empujar** solo con la verificación en verde (`git push origin main`) y anotar el cierre de la
   oleada en `docs/ADR/ADR_2C_navarra_bizkaia.md`.

Si el paso 5 falla por un ticket concreto, no se fuerza la fusión: el ticket vuelve a `PENDING` en
`_target/wave2_queue_state.json` de su máquina y el demonio lo relanza con el estado integrado de
`main` delante.

## 7. Qué no cubre esta guía

- No decide el reparto de artículos entre tickets (lo fija cada Planner al leer su ley).
- No sustituye la revisión jurídica: el ADR del territorio y el texto literal de `sources/` siguen
  siendo el único criterio.
- No toca el gate de la Wave Gate (fuzzing completo y coincidencia al céntimo contra el Manual
  Práctico AEAT de `AGENTS.md` §3): la cola deja los tickets integrados y auditados, el cierre de la
  oleada se paga aparte.
