# Scheduler de unidades del inventario INV19 (`scripts/lg_inv_scheduler.py`)

`scripts/lg_inv_scheduler.py` es la pieza **10/12** de la serie INV19. Convierte una **unidad del
inventario** —el identificador completo del precepto (`art-24`, `art-684-2`, `da-61`) más su
`unit_path` de apartado/letra/ordinal— en tareas del scheduler que ya existe
(`scripts/wave2c_scheduler.py`) y resuelve el ticket de esa unidad para que el despacho real pueda
construir su prompt. Cierra el hueco que la segunda ronda de la cola LG19 dejó escrito: «la cola
sigue sin runner… `find_ticket` resuelve tickets de `docs/wave*_backlog/`, no tickets sintéticos».

No es un motor nuevo, no edita `scripts/wave2c_scheduler.py`, no toca `sources/`, `src/` ni una cola
viva, no lanza agentes y no sustituye a la revisión jurídica (`AGENTS.md` §2, rol 3).

| Pieza | De dónde sale | Para qué |
| :--- | :--- | :--- |
| sobre de ocho claves, fuentes fijadas, dominios oficiales, grafo de impacto | `lg_cola` | no se reimplementa el contrato de la línea |
| `Task`, `TaskStore`, `task_problems`, `report_blockers`, prioridades y fases | `wave2c_scheduler` | la interfaz **real** del motor |
| `T3Runner`/`T3PoolRunner`, `CommandResult`, `BASE_BRANCH` | `run_wave2_queue` | el `argv` de T3 y el ejecutor inyectable |
| `build_coder_prompt`, `build_oracle_prompt`, `build_auditor_prompt` | `orchestrate_wave2` | el prompt de la ejecución es el del motor, no uno paralelo |
| `sha256_text`, `write_json` | `normative_impact` | huellas y escritura atómica |

De la **ronda 2 de la cola LG19** se reutilizan sus conclusiones (leídas de
`origin/feat/lg19-r2-cola`, sin fusionar la rama): el encargo viaja en `brief` y no en `feedback`,
la versión de la evidencia incluye la norma, no hay ejecución sin destino ni regresión sin tests, y
la revisión no toca código.

## 1. El evento

`run(root: pathlib.Path, events: list[dict]) -> list[dict]` es offline y determinista: lee
`sources/MANIFEST.json` y los ficheros fijados bajo `root`, y no escribe nada salvo que se pida
`apply=True`.

Cada evento —de entrada y de salida— tiene las ocho claves del formato LG19:

| Clave | Tipo | Contenido |
| :--- | :--- | :--- |
| `kind` | `str` | `inv_scheduler` en la salida; el del módulo emisor en la entrada |
| `boe_id` | `str \| null` | identificador del BOE o `id` del `MANIFEST` |
| `article` | `str \| null` | **identificador completo** de INV19: `art-24`, `art-684-2`, `da-61` |
| `tax_year` | `int \| null` | ejercicio (admite `"2026"`) |
| `source_commit` | `str \| null` | commit de la redacción citada (base o instantánea) |
| `evidence` | `list[str]` | pruebas citadas; al menos una bajo `sources/` |
| `review_required` | `bool` | la unidad pide revisión jurídica antes de ejecutar |
| `payload` | `object` | `source_id`, `unit_path`, `unidad_id`, `rule_id` y los datos del resultado |

Un dato que falta es `null`, nunca un valor supuesto.

### 1.1. Qué historia consume

| `kind` de entrada | Uso |
| :--- | :--- |
| `inv_inventario` (y cualquier otro con `article`) | la **unidad**: `payload.source_id`, `payload.unit_path`, `payload.unidad_id`, `payload.version` (`commit`, `sha256`, `tax_year`), `payload.cuenta`, `payload.estado`, `payload.targets`, `payload.tests`, `payload.depends_on` |
| `inv_spec` | el **borrador de spec** de la unidad (`payload.rule_id`, `payload.estado`, `payload.aprobado`, `payload.needs_adr`, `payload.ticket`, `payload.freeze`, `payload.limites`, `payload.edge_classes`), que decide el prerrequisito de la spec congelada y compone el ticket |
| `inv_vigencia` | la **resolución de vigencia** de la unidad (`payload.estado`, `payload.bloqueos`), que decide `vigencia_resuelta` |

Las unidades se indexan por `(source_id, article, unit_path)`; las specs también por
`payload.rule_id`; las vigencias por la misma terna. Los eventos de otros módulos con `article` se
leen como unidades: su evidencia y su `review_required` cuentan, y no se reordenan.

### 1.2. Qué emite (`payload.accion`)

| `accion` | Cuándo | Claves de `payload` |
| :--- | :--- | :--- |
| `tarea` | Tarea nueva para el scheduler | `tarea` (el JSON de `Task`, el mismo de `tasks add --json`), `depende_de`, `prerrequisitos`, `filtros`, `motivo_revision`, `dependencias_sin_tarea`, `impacto` |
| `sin_cambios` | La tarea ya está en la cola o en el lote (deduplicada) | `motivo`, `tarea_id`, `prerrequisitos` |
| `bloqueo` | No se ha creado nada | `motivos` (lista, todos los del evento) |

Todas llevan además `schema`, `source_id`, `unit_path`, `unidad_id`, `rule_id`, `ticket` y
`version`. Ninguna publica `unit_path` sin `article` —el integrador lo rechaza
(`unidad_sin_articulo`) y con razón, porque un apartado sin precepto no es inventariable—: si el
precepto no se pudo interpretar, la ruta no se publica y el texto original que sí se leyó queda en
`payload.unidad_original`, para no perder de qué unidad se está hablando.

## 2. Identificador, unidad y ticket

`article` es el identificador **completo** de INV19 y no se normaliza a la clave de LG19:
`art-684-2` y `art-684` no son el mismo precepto y no pueden compartir ticket.

Se aceptan las tres formas que el contrato de la línea da por buenas: el precepto suelto
(`art-24`), el calificado con su fuente (`LIRPF_35_2006#art-24`, que es como lo publica el
extractor) y la ruta de la unidad pegada al identificador (`LIRPF_35_2006#art-24.1.a`), que se
**separa** en precepto y `unit_path` sin inventar nada. Si la ruta pegada no casa con el grano
(`identificador_no_interpretable`) o no coincide con `payload.unit_path`
(`unidad_incoherente`), la unidad se bloquea en vez de elegir una de las dos.

| Texto | `article` | `unit_path` | `unidad_id` | `rule_id` |
| :--- | :--- | :--- | :--- | :--- |
| Artículo sin apartados | `art-24` | `[]` | `art-24` | `LIRPF_35_2006#art-24` |
| Apartado 1 | `art-24` | `["1"]` | `art-24.1` | `LIRPF_35_2006#art-24.1` |
| Letra b) del apartado 1 | `art-110` | `["1","b"]` | `art-110.1.b` | `RIRPF_439_2007#art-110.1.b` |
| Ordinal 1 del apartado 2.a | `art-17` | `["2","a","1"]` | `art-17.2.a.1` | `LIRPF_35_2006#art-17.2.a.1` |

El grano es el de `lg_inv_clasifica`: apartado, letra y ordinal. Una ruta más profunda, un tramo
vacío o una letra en la primera posición **bloquea** la unidad (`unit_path_no_interpretable`,
`unit_path_demasiado_profundo`); el módulo no inventa la unidad que no sabe leer.

El ticket es `INV19-<norma>-<unidad>-<ejercicio>` (`INV19-LIRPF_35_2006-art-24.1-2026`) y su
versión es `sha256(source_id, commit, article, unit_path, tax_year, sha256)` en 12 caracteres. El
`unit_path` entra en la versión —dos apartados del mismo artículo son dos unidades— y el `sha256`
de la redacción entra cuando el evento lo trae: un texto que cambia sin cambiar de commit es
trabajo nuevo, no un duplicado.

## 3. Tareas

| Tarea | `role` / `phase` | Prioridad | Estado inicial | `files_owned` |
| :--- | :--- | :--- | :--- | :--- |
| Planner de Quod en sandbox | `planner` / `F0` | `P0` | `READY` | vacío (congela la spec; no toca código) |
| Revisión jurídica | `auditor` / `F2` | `P1` | `BLOCKED` tras el Planner | su cierre `docs/ticket_reports/<ticket>__auditor.json` |
| Corrección | `coder` / `P4` | `P0` si toca `src/`, `P4` si solo documentación | `BLOCKED` | `payload.targets` + módulos que citan el precepto |
| Regresión | `fuzz` / `F3` (`kind: mechanical`) | `P1` | `BLOCKED` tras la corrección | tests que citan el precepto + `payload.tests` |

La revisión jurídica solo se crea con `review_required: true` (o cuando la unidad no tiene destino
ejecutable). La corrección nace **siempre** `BLOCKED`: la spec la aprueba el Planner (`REVIEW_OPUS`)
y hay prerrequisitos que este plan solo deja pendientes. Fases, roles y prioridades son las del
motor real, así que `scheduler.task_problems` las valida antes de escribir nada.

Filtros (los de la ronda 2, con nombre y motivo en el evento):

| Filtro | Cuándo |
| :--- | :--- |
| `planner_en_sandbox` | siempre: el Planner de la unidad no implementa, congela |
| `correccion_sin_destino` | ningún módulo cita la unidad y el evento no declara `payload.targets` |
| `revision_por_defecto` | sin destino no se crea corrección y la revisión pasa a obligatoria |
| `regresion_sin_destino` | hay destino pero no tests citados: no se crea la tarea mecánica |
| `unidad_no_ejecutable` | fuente, unidad o evidencia no se sostienen: el Planner no nace lanzable |

## 4. Prerrequisitos

Cada unidad lleva su lista de prerrequisitos, cada uno con `estado` (`cumple`, `pendiente`,
`bloqueado`), `bloqueante`, `motivo` y `evidencia`:

| `id` | Qué comprueba | Bloqueante |
| :--- | :--- | :--- |
| `fuente_fijada` | `boe_id` resuelve a una entrada del `MANIFEST` con commit y `local_path` existente | sí |
| `unidad_hoja` | `payload.cuenta` no es `false` y la unidad no está `retirado` | sí |
| `evidencia_literal` | hay al menos una evidencia bajo `sources/` | sí |
| `spec_congelada` | el borrador `inv_spec` trae la spec congelada y su huella **verifica** (o queda `pendiente`/`bloqueado` si no) | sí |
| `spec_aprobada` | `payload.aprobado` es `true`; este módulo nunca aprueba | sí |
| `vigencia_resuelta` | la resolución `inv_vigencia` de la unidad está `resuelto` (o `bloqueado` con su motivo) | sí |
| `cierre_de_revision` | el cierre del auditor no tiene dudas con `needs_adr` ni comprobaciones en `fail` (`scheduler.report_blockers`) | sí |
| `destino_ejecutable` | hay ficheros donde formalizar la unidad | sí |
| `tests_de_regresion` | hay tests citados que puedan servir de regresión | no |

`pendiente` significa que lo satisface otra tarea del propio plan (el Planner congela y el
`REVIEW_OPUS` aprueba); `bloqueado`, que este plan no lo puede satisfacer y la ejecución no debe
nacer lanzable. La spec congelada solo se acepta cuando la metadata reconstruida desde
`payload.freeze.ticket.bloques` casa con la huella declarada: una huella que no casa deja la
metadata vacía y la spec en `pendiente`, en vez de entregarle al Coder un texto que no es el
congelado.

## 5. Bloqueos de revisión

- Un cierre `docs/ticket_reports/<ticket>__auditor.json` con una duda `needs_adr`, con severidad
  `alta` o con un `check` en `fail` bloquea `cierre_de_revision` y con él la corrección: es una
  decisión, no un reintento (`AGENTS.md` §5.6 y §5.14).
- La revisión no toca código (solo su informe) y la ejecución no toca el informe de la revisión.
- Una unidad con `review_required: true` crea la revisión y deja la corrección esperándola.
- Una spec `no_arrancable` bloquea `spec_congelada`: no se emite prompt de Coder ni de Oracle
  (`AGENTS.md` §5.1).

## 6. Deduplicación

La deduplicación es por id determinista (`<ticket>:<rol>:<version>`), contra la cola propia y
contra el propio lote:

- el mismo evento dos veces en el lote produce `tarea` la primera vez y `sin_cambios` la segunda;
- un evento ya encolado (`apply=True` previo) produce `sin_cambios`;
- un commit nuevo —o un `sha256` nuevo de la redacción— cambia la versión y **sí** genera trabajo
  nuevo;
- dos versiones distintas de la **misma** unidad en el mismo lote son una duda, no una carrera:
  ninguna de las dos se encola (`unidad_en_conflicto`).

## 7. `find_ticket` de los tickets `INV19-…`

El scheduler compartido resuelve tickets de `docs/wave*_backlog/` y levanta `RuntimeError` con un
ticket sintético. Este módulo aporta la resolución **sin editarlo**:

- `find_ticket(root, ticket_id, tickets_path=…)` lee `_target/lg_inv_scheduler/tickets.json` y
  devuelve `(ticket, backlog)` con la forma que leen `prompt_scope`, `freeze_problems` y
  `launch_gate_problems`.
- `tickets_resueltos(root)` es el contexto que envuelve `scheduler.find_ticket` y cae a la función
  original para los tickets de las oleadas; se restaura al salir.
- La simulación no escribe el registro: `simular` compone en memoria los mismos `ticket_record`
  (`registros_de_la_simulacion`) y los pasa al contexto.

El ticket lleva `module_name`, `target_file`, `test_file`, `oracle_test_file`, `articles`,
`catala_metadata` congelada, `catala_metadata_sha256`, `boundary_thresholds`, `edge_classes`,
`scopes` y, en `inv19`, la unidad (`source_id`, `article`, `unit_path`, `rule_id`, `version`,
`estado_spec`, `needs_adr`). El `backlog` imita un fragmento de oleada (`wave`, `identifier`,
`source_norm`, `norm_ids`, `freeze`, `tickets`) para que los builders reales no necesiten ningún
caso especial.

## 8. Simulación del despacho hasta el comando de T3

`simular(root, events)` ejecuta el contrato, arma las tareas, construye el prompt real de las
lanzables y arranca el runner **con un ejecutor falso**:

```python
def run(argv, cwd, stdin=None, env=None):
    comandos.append({"argv": list(argv), "cwd": str(cwd)})
    return rq.CommandResult(0, json.dumps({"threadId": ..., "worktreePath": ...}), "")
```

El `argv` capturado es el de `T3PoolRunner` (el mismo de `wave2c_scheduler`):

```
t3 thread start <worktree> - --title <ticket:rol> --provider <p> --model <m> \
    --option thinking=high --json
```

No hay `--wait`, no se abre ningún hilo, no se gasta cuota y la CLI **no ofrece** ningún camino que
ejecute un `t3` de verdad. La simulación no escribe la cola ni el registro.

## 9. CLI

```bash
# Simulación sobre eventos de un fichero (JSON, lista, objeto suelto o JSONL):
python3 scripts/lg_inv_scheduler.py run --events unidades.json
python3 scripts/lg_inv_scheduler.py run --events a.json b.jsonl --format text

# Escritura en la cola y el registro propios:
python3 scripts/lg_inv_scheduler.py run --events unidades.json --apply

# Despacho simulado hasta el comando de T3 (ejecutor falso):
python3 scripts/lg_inv_scheduler.py simular --events unidades.json --format text

# Registro de tickets y estado de la cola propia:
python3 scripts/lg_inv_scheduler.py tickets
python3 scripts/lg_inv_scheduler.py status --format text
```

`run` acepta además `--root`, `--queue`, `--tickets`, `--impact-snapshot` y `--impact-registry`;
`--events -` (por defecto) lee la entrada estándar.

| Código | Significado |
| :---: | :--- |
| 0 | Todo validado: hay tareas planificadas o nada que hacer. |
| 1 | Algún evento quedó bloqueado (incertidumbre); el JSON dice por qué. |
| 2 | Argumentos, ruta de escritura o JSON de entrada no válidos. |

## 10. Escritura: solo lo propio

| Ruta | Por defecto |
| :--- | :--- |
| Cola de tareas | `_target/lg_inv_scheduler/cola.json` (interfaz real: `scheduler.TaskStore`) |
| Registro de tickets | `_target/lg_inv_scheduler/tickets.json` (`schema: quod.inv.scheduler.tickets/1`) |

Cualquier ruta que apunte a una cola viva (`_target/wave_state_dev.json`,
`_target/wave_2c_dev.json`, `_target/wave_state_status.json`, `_target/wave2c_queue_state.json`,
`_target/wave_state_pool.json`) o que quede fuera de `_target/lg_inv_scheduler/` se rechaza con
error (código 2). `run` sin `--apply` no crea ni el directorio.

## 11. Ejecución de referencia

Unidad real del corpus fijado —LIRPF art. 24 en la instantánea `pre2027`, sin apartados— con el
commit del `MANIFEST` y su rastro `:976`:

```bash
python3 scripts/lg_inv_scheduler.py run --events art24.json --format text
```

```text
[tarea] art-24 planner INV19-LIRPF_35_2006_PRE2027_A-art-24-2026:planner:vb201386e8239 (READY) pendientes=spec_congelada,spec_aprobada,vigencia_resuelta
[tarea] art-24 coder INV19-LIRPF_35_2006_PRE2027_A-art-24-2026:coder:vb201386e8239 (BLOCKED) pendientes=spec_congelada,spec_aprobada,vigencia_resuelta
[tarea] art-24 fuzz INV19-LIRPF_35_2006_PRE2027_A-art-24-2026:fuzz:vb201386e8239 (BLOCKED) pendientes=spec_congelada,spec_aprobada,vigencia_resuelta
```

La instantánea se acepta por su propio `id` (no es una fuente divergente) y el Planner nace
`READY`; la ejecución espera la spec congelada, su aprobación y la vigencia. `simular` sobre el
mismo evento emite un comando de T3 con `--option thinking=high` y `--json`.

## 12. Límites conocidos

- **No edita el motor compartido.** La resolución de `find_ticket` vive aquí y se engancha con
  `tickets_resueltos`; engancharla dentro de `wave2c_scheduler.find_ticket` exige un cambio de ese
  fichero y una decisión de integración que este ticket no toma.
- **No escribe en una cola viva ni lanza agentes.** La CLI solo simula el despacho; el camino real
  (`Scheduler.run_loop`) no se invoca desde aquí.
- **No está enganchado a CI.** `.github/workflows/legalize.yml` dispara con `feat/lg19-*` y
  `scripts/lg_*.py`; una rama `feat/inv19-*` no lo arranca. La puerta de esta pieza es su suite y
  `check_repo.py`, que se ejecutan a mano.
- **El grafo de impacto es de precepto, no de unidad.** `lg_cola.impact_for` indexa claves de LG19
  y une sufijos (`art-684` para `art-684-2`); el módulo lo intenta con el identificador completo y
  con su precepto base (`payload.impacto.article_usado`), y no bloquea por impacto: la autoridad
  sobre la unidad es el inventario y la fuente fijada.
- **La existencia y el estado de la unidad no se re-verifican.** Que el apartado exista, que el
  contenedor no cuente o que la redacción esté sustituida es lo que dicen `lg_inv_xml`,
  `lg_inv_clasifica` y `lg_inv_inventario`; aquí se valida la coherencia del evento y de la fuente.
- **La metadata congelada solo se usa si su huella verifica.** `inv_spec` viaja con los bloques de
  la spec; si la reconstrucción no casa con la huella declarada, la metadata queda vacía y la
  ejecución bloqueada (no se finge la spec).
- **No valida el fondo jurídico.** Ni los prerrequisitos ni las tareas dicen si el precepto está
  bien transcrito: eso es la revisión del rol 3 (`AGENTS.md` §2).
- **La aprobación de la spec no la escribe este módulo.** `spec_aprobada` queda `pendiente` por
  diseño; aprobarla es del Planner con `REVIEW_OPUS`.
- **El prompt del auditor necesita la rama entregada.** `build_auditor_prompt` hace el diff contra
  la base, así que en una unidad sin entrega no se puede construir; `despachar` lo reporta como
  «no lanza» con su motivo y no tumba el lote.

## 13. Tests

```bash
python3 tests/normative/test_lg_inv_scheduler.py                          # 67 tests
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"         # la línea entera
```

Sin red, sin Catala, sin agentes y sin procesos: el repo de juguete se construye en un directorio
temporal y el despacho se ejercita con el ejecutor falso. Fijan el contrato de ocho claves y la
`payload` de INV19, la normalización de la unidad y el identificador compuesto, los bloqueos de
fuente/commit/evidencia/unidad, los prerrequisitos y sus estados, los bloqueos de revisión, la
deduplicación (lote, cola escrita y versión nueva), la resolución de `find_ticket` con y sin
contexto, el prompt real del Coder y el del Planner en sandbox, el `argv` exacto del comando de T3 y
que ni `run` ni `simular` escriben fuera de `_target/lg_inv_scheduler/` ni tocan una cola viva.
