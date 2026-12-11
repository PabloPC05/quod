# Cola continua de la Oleada 2B (`scripts/run_wave2_queue.py`)

Reporte del punto 2 de las mejoras del flujo de `docs/PLAN.md` (§Oleada 2): sustituir las tandas
manuales de la 2A por una cola continua que mantenga N agentes ocupados, lance Coder y Oracle en
paralelo, corra el cruce ciego y solo escale a Opus lo que de verdad lo necesita.

Estado: **implementado y probado** en `feat/pipe-continuous-queue` (commits `539c10a` del script y
`c5cfa6d` de las pruebas). No se ha lanzado ningún agente real: el arranque en `dev-machine` es el
paso que queda por hacer.

## 1. Qué hace

| Pieza | Dónde |
| :--- | :--- |
| Descubrimiento, DAG y plan | `discover()`, `blocking_dependencies()`, `resolve_order()`, `plan_of()` |
| Estado reanudable | `QueueState` / `TicketState` → `_target/wave2_queue_state.json` |
| Runner enchufable | `T3Runner` (producción) y `MockRunner` (tests y `--runner mock`) |
| Semáforo y flota | `Wave2Queue.run_queue()` + `threading.BoundedSemaphore` |
| *Backoff* | `Wave2Queue.backoff_delay()` / `_launch()` / `_send()` |
| Cruce y veredicto | `verify_scope()`, `cross_check()`, `judge()` |
| Aislamiento del Oracle | `oracle_feedback()`, `redact_for_oracle()`, `assert_oracle_isolation()` |
| Escalado | `_escalate()` → `_target/wave2_escalations/<ticket>.md` |
| Integración | `merge()` bajo `flock` (`--auto-merge`) |

### 1.1 Descubrimiento e integración

Se leen **solo** los fragmentos del Planner (`docs/wave2_backlog/*.json`); la fusión
`docs/WAVE2_BACKLOG.json` se usa para saber qué está integrado, no para contar tickets (leerla
también duplicaría cada ticket de Galicia y Madrid).

Un ticket cuenta como **integrado** si su `id` está en la fusión **y** su `target_file` contiene un
bloque ```` ```catala ```` con código efectivo (`check_repo.has_effective_catala`). Que el fichero
exista no basta: `wire_wave2.py` deja esqueletos con la `catala-metadata` congelada y nada más, y
un esqueleto no es una entrega. Ese detalle es el que evita relanzar Andalucía, Cataluña y la
Comunitat Valenciana enteras, cuyos esqueletos ya están cableados.

### 1.2 DAG y cierres

- `depends_on` manda: un ticket no se lanza hasta que sus dependencias están integradas (o
  `READY_TO_MERGE` en el estado). Un ciclo es un error del Planner y la cola lo dice
  (`ValueError`, salida 1) en vez de tragarse tickets.
- El ticket de `closing_interface` se lanza **al final de su comunidad**, aunque el Planner no haya
  declarado el `depends_on` completo: Extremadura (`W2-EX-16`) y Baleares (`W2-IB-15`) lo dejaron
  vacío y sin esta regla el cierre de esas dos comunidades arrancaría el primero.
- Orden estable: comunidades en el orden de `docs/GLOSSARY.md` (`COMMON_REGIME_CCAA`) y, dentro de
  cada una, por `id`, con el cierre al final.

### 1.3 Estados y reanudación

`PENDING` → `READY` → `RUNNING` → `CROSS_CHECKING` → (`READY_TO_MERGE` | `ESCALATE_OPUS`), más
`INTEGRATED`, `NOT_FROZEN` y `MERGED`. El estado se guarda de forma atómica (fichero `.tmp` +
`os.replace`) en `_target/wave2_queue_state.json` (`_target/` está en `.gitignore`): al arrancar,
`resume()` devuelve a `READY` lo que quedó `RUNNING`/`CROSS_CHECKING` y **no** repite lo que ya
cruzó. Un estado corrupto no tumba la cola: se rehace el plan.

### 1.4 Concurrencia y *backoff*

- `--max-workers` cuenta **agentes**, no tickets: con 12 vuelan 6 tickets y 12 agentes. El ticket
  reserva dos permisos y lanza Coder y Oracle en dos hilos; con un solo permiso disponible los
  encadena en vez de saltarse el semáforo. Máximo 20 (`MAX_WORKERS_LIMIT`).
- *Backoff* exponencial (`base`, `2·base`, `4·base`… con tope `--max-backoff`) **solo** ante 429,
  rate-limit o timeout (`RETRYABLE_KINDS`). Un agente que termina mal (compilación, aserciones) no
  se relanza igual: eso lo resuelve el bucle del cruce con el *feedback* acotado.

### 1.5 Bucle de un ticket

1. `orchestrate_wave2.build_coder_prompt` / `build_oracle_prompt` (spec congelada obligatoria; sin
   ella el ticket queda `NOT_FROZEN` y no se lanza).
2. Worktrees con `mktemp -d` + `git worktree add -b` (uno por rol; nunca una ruta fija de `/tmp`).
3. `verify-scope --role coder|oracle` en el worktree de cada rol.
4. `scripts/cross_check_wave2.py <ticket> --coder-branch … --oracle-branch … --json` (tres
   backends, typecheck global y contrato del fichero del Oracle).
5. `judge()` reparte el veredicto y se reenvía el *feedback* al rol que corresponda, hasta
   `--max-retries` (2 por defecto: 3 intentos).
6. Verde + `collect_reports` sin `needs_adr` ni dudas `alta` ni `check` en rojo →
   `READY_TO_MERGE` (o integración bajo `flock` con `--auto-merge`). Lo demás → `ESCALATE_OPUS` con
   informe.

### 1.6 Aislamiento Coder/Oracle (lo que no se puede romper)

`AGENTS.md` §5.2 y §5.13: el Oracle no ve el código del Coder. En la cola eso son tres barreras:

1. **El prompt** lo construye `orchestrate_wave2.py prompt-oracle`, que no lleva ni el módulo ni los
   tests del Coder (probado en `test_los_prompts_del_planner_separan_a_los_dos_roles`).
2. **El reparto del cruce** (`judge()`): el typecheck global solo acusa a un rol si su fichero
   aparece en la cola del error, y las aserciones fallidas se filtran por el nombre del fichero del
   rol. Un fallo del módulo del Coder, de su `test_file` o de su `verify-scope` no llega jamás al
   Oracle.
3. **La red**: `redact_for_oracle()` tacha rutas y ramas del Coder del mensaje (también si el
   Oracle se salió de su contrato y `verify-scope` nombra ficheros ajenos) y
   `assert_oracle_isolation()` **aborta el envío** con `IsolationError` si algo se escapa: rutas del
   Coder, su rama o un diff.

Al Oracle solo se le dice qué caso suyo divergió y se le pide verificar su cálculo **a mano contra
el BOE**; si el texto no lo sostiene, abre duda con `needs_adr: true` en su cierre. Un ticket con
`needs_adr: true` en el backlog ni se lanza: se escala sin gastar cuota.

## 2. Salida real del `--dry-run`

`python3 scripts/run_wave2_queue.py --dry-run` sobre este checkout (`main` al día + esta rama):

```text
Cola de la Oleada 2 · 246 tickets en docs/wave2_backlog/*.json
  ya integrados: 39 · listos (Ready): 187 · bloqueados por depends_on: 20
  sin congelar: 0 · escalados a Opus: 0 · en READY_TO_MERGE/MERGED: 0

CCAA                   tickets  integ  ready  block  otros
andalucia                   12      3      8      1      0
aragon                      14      0     13      1      0
asturias                    20      0     18      2      0
illes_balears               15      0     14      1      0
canarias                    18      0     17      1      0
cantabria                   18      0     17      1      0
castilla_y_leon             15      0     14      1      0
castilla_la_mancha          14      0     13      1      0
cataluna                    13      1     11      1      0
extremadura                 16      0     15      1      0
galicia                     15     15      0      0      0
la_rioja                    16      0      9      7      0
madrid                      18     18      0      0      0
murcia                      18      0     17      1      0
comunitat_valenciana        24      2     21      1      0

Cierres de comunidad pendientes (van al final de su CCAA):
  W2-AN-12    andalucia            PENDING
  W2-AR-14    aragon               PENDING
  W2-IB-15    illes_balears        PENDING
  W2-CA-18    canarias             PENDING
  W2-CB-18    cantabria            PENDING
  W2-CL-15    castilla_y_leon      PENDING
  W2-CM-14    castilla_la_mancha   PENDING
  W2-CT-13    cataluna             PENDING
  W2-EX-16    extremadura          PENDING
  W2-LR-16    la_rioja             PENDING
  W2-MU-18    murcia               PENDING
  W2-CV-24    comunitat_valenciana PENDING
  W2-AS-20    asturias             PENDING

Cola lista (187); los primeros 20:
  W2-AN-03    andalucia            Andalucia_housing_deductions                   módulo
  W2-AN-04    andalucia            Andalucia_birth_and_adoption_deductions        módulo
  W2-AN-05    andalucia            Andalucia_family_deductions                    módulo
  W2-AN-06    andalucia            Andalucia_education_deduction                  módulo
  W2-AN-07    andalucia            Andalucia_disability_deductions                módulo
  W2-AN-08    andalucia            Andalucia_care_deductions                      módulo
  W2-AN-10    andalucia            Andalucia_legal_defence_and_donations_deductions módulo
  W2-AN-11    andalucia            Andalucia_sport_veterinary_and_celiac_deductions módulo
  W2-AR-01    aragon               Aragon_scale                                   módulo
  W2-AR-02    aragon               Aragon_birth_and_disability_deductions         módulo
  W2-AR-03    aragon               Aragon_adoption_and_first_child_deductions     módulo
  W2-AR-04    aragon               Aragon_dependent_care_deduction                módulo
  W2-AR-05    aragon               Aragon_ecological_and_research_donations_deduction módulo
  W2-AR-06    aragon               Aragon_rural_housing_deductions                módulo
  W2-AR-07    aragon               Aragon_investment_deductions                   módulo
  W2-AR-08    aragon               Aragon_school_materials_deduction              módulo
  W2-AR-09    aragon               Aragon_rent_deductions                         módulo
  W2-AR-10    aragon               Aragon_senior_and_transport_deductions         módulo
  W2-AR-11    aragon               Aragon_childcare_deduction                     módulo
  W2-AR-12    aragon               Aragon_support_classes_and_autonomy_training_deductions módulo
  … y 167 más

No se ha lanzado ningún agente. Para arrancar la flota:
  python3 scripts/run_wave2_queue.py run --confirm --max-workers 12
```

Lectura: 246 tickets en los fragmentos, **39 ya integrados** (Galicia 15, Madrid 18, Andalucía 3
—`W2-AN-01`, `02` y `09`—, Cataluña 1 y Comunitat Valenciana 2) y **187 listos** para llenar la
flota. Los 20 bloqueados son los 13 cierres de comunidad (que esperan a su CCAA) más siete tickets
con `depends_on` real: `W2-LR-02` (espera `W2-LR-01`), `W2-LR-06`, `W2-LR-09`, `W2-LR-10` y
`W2-LR-14` (esperan `W2-LR-03`), `W2-LR-15` (espera `W2-LR-14`) y `W2-AS-01`, que el Planner declaró
dependiente de `W2-AS-02` a `W2-AS-04`. Ningún ticket está sin congelar: los 15 fragmentos traen su
`catala-metadata` con su SHA-256.

`python3 scripts/run_wave2_queue.py status` con la cola sin arrancar:

```text
Estado: …/_target/wave2_queue_state.json
  vacío: todavía no se ha lanzado ningún ticket
```

## 3. Pruebas

```text
$ python3 -m unittest discover -s scripts/tests -v
Ran 332 tests in 17.906s
OK
```

Las 29 nuevas (`python3 -m unittest scripts.tests.test_run_wave2_queue -v`) cubren exactamente lo
que puede romper el flujo:

| Grupo | Qué prueba |
| :--- | :--- |
| `DagTest` | `depends_on` antes del cierre; cierre sin `depends_on` declarado que aun así espera a su CCAA; ciclo del Planner que falla con salida 1; esqueleto que no cuenta como entrega. |
| `ConcurrencyTest` | El semáforo llena los 4 permisos pedidos (`Barrier(4)` sin romperse, pico 4); con un solo permiso el pico es 1; `--max-workers` 0 y 21 rechazados. |
| `BackoffTest` | 429 dos veces → esperas `[1.0, 2.0]` y un tercer lanzamiento; timeout reintentado y fallo normal no; tope del *backoff*. |
| `IsolationTest` | El prompt del Oracle no lleva el módulo ni el centinela del Coder; el *feedback* al Oracle no lleva rutas, rama ni aserciones del Coder; mensaje sucio → `IsolationError`; `verify-scope` del Oracle que nombra ficheros ajenos se sanea; typecheck global que solo acusa a quien aparece. |
| `EscalationTest` | Escalado tras agotar los 2 reintentos (un lanzamiento, dos reenvíos, informe en `_target/wave2_escalations/`); escalado con `needs_adr` sin reenviar nada; `needs_adr` en el backlog sin gastar un solo lanzamiento; verde → `READY_TO_MERGE`; `--auto-merge` con las dos fusiones bajo `flock`. |
| `StateTest` | Estado que se guarda y se reanuda (el `READY_TO_MERGE` no se relanza, el `RUNNING` sí); estado corrupto que no tumba la cola; `status`/`--dry-run` que no lanzan nada; `run` sin `--confirm` con salida 2. |
| `RunnerTest` | Comando de `t3 thread start` con `--provider`/`--model`/`--wait`/`--json` y el prompt por *stdin*; clasificación de fallos; `WorktreeFactory` con `mktemp -d` y reutilización de una rama existente. |

Ninguna prueba lanza agentes, toca `src/` ni escribe fuera de un `tempfile.mkdtemp()`.

## 4. Cómo activarlo en `dev-machine`

Requisitos: el servidor de T3 con la CLI `t3` en `PATH`, sesión iniciada con
`acpRegistry_mistral_vibe` y el modelo `deepseek-v4-1-flash-1017` disponible, `nix develop` de Quod
funcionando (`clerk`) y `git` con permiso para crear worktrees.

```bash
# 1. Traer la rama y ver el plan real (no lanza nada)
git fetch && git switch feat/pipe-continuous-queue
python3 scripts/run_wave2_queue.py --dry-run

# 2. Humo con un solo ticket y dos agentes: valida runner, worktrees y cruce
python3 scripts/run_wave2_queue.py run --confirm --max-workers 2 --tickets W2-AN-03

# 3. Comprobar el resultado antes de abrir la mano
python3 scripts/run_wave2_queue.py status
python3 scripts/run_wave2_queue.py --dry-run      # W2-AN-03 debe salir integrado o en READY_TO_MERGE

# 4. Flota completa (12 agentes = 6 tickets a la vez)
nohup python3 scripts/run_wave2_queue.py run --confirm --max-workers 12 > _target/cola.log 2>&1 &

# 5. Seguimiento
tail -f _target/cola.log
python3 scripts/run_wave2_queue.py status
ls _target/wave2_escalations/          # lo que Opus tiene que mirar

# 6. Integración automática (opcional, con flock)
python3 scripts/run_wave2_queue.py run --confirm --max-workers 12 --auto-merge
```

Tras un corte basta con repetir el paso 4: `resume()` devuelve a `READY` lo que quedó en vuelo y
respeta lo que ya cruzó.

### Ajustes

| Bandera | Por defecto | Para qué |
| :--- | :--- | :--- |
| `--max-workers` | 12 | Agentes en paralelo (1–20). Subir a 16 solo si el proveedor no devuelve 429. |
| `--max-retries` | 2 | Reintentos del cruce antes de escalar. |
| `--backoff-base` / `--max-backoff` | 30 s / 600 s | *Backoff* del primer reintento y su tope. |
| `--auto-merge` | off | Integra las dos ramas del ticket bajo `flock` al cruzar en verde. |
| `--tickets` | todos | Subconjunto de tickets a lanzar (para el humo y para reintentar a mano). |
| `--runner mock` | `t3` | Recorre el bucle entero sin gastar cuota. |

## 5. Límites y lo que queda por validar

- **`t3 thread start` con el worktree como proyecto.** El runner le pasa la ruta del worktree del
  rol como `<project>` (es el mismo patrón con el que `cross_check_wave2.py` crea su worktree
  desechable). Hay que confirmarlo en `dev-machine` con el paso 2 del §4; si el servidor exigiera un
  proyecto registrado, la alternativa es `--worktree <base> --branch <rama>` y resolver la ruta con
  `git worktree list --porcelain`. Hasta probarlo, esa es la única pieza no verificada contra el
  servidor real.
- **`--auto-merge` fusiona las dos ramas pero no regenera** `docs/WAVE2_BACKLOG.json`,
  `clerk.toml` ni `docs/SYMBOLS_INDEX.md`: ese cableado sigue siendo del script determinista al
  integrar (`wire_wave2.py`), como dice `docs/PLAN.md`.
- **El cierre de cada CCAA no se lanza hasta que su comunidad está integrada del todo**, también con
  `--auto-merge` a medias: es deliberado, importa los módulos de todos sus tickets.
- **El informe de escalado no incluye el código del Coder** a propósito: Opus decide con las ramas
  (`wave2/<ticket>/coder`, `wave2/<ticket>/oracle`) y los worktrees anotados, sin romper el
  aislamiento del Oracle.
