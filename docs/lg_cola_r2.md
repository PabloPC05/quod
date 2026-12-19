# Segunda ronda de la cola de impacto LG19 (`scripts/lg_cola.py`)

Auditoría de calidad de la cola que la línea LG19 genera de verdad —«1971 tareas en una cola
temporal»— con recuentos por causa, duplicados, tareas sin evidencia, trabajo irrelevante y muestreo
estratificado reproducible, y las correcciones de filtros, idempotencia, dependencias, prioridades y
separación revisión/ejecución que salieron de esa medición.

Base: `ef1140a1` (`origin/feat/lg19-integracion`). Rama: `feat/lg19-r2-cola`. Todo lo que sigue se
midió **offline**, sobre una copia del repositorio en un directorio temporal y con la cola propia
(`_target/lg_cola/`), nunca sobre la cola viva y sin tocar `sources/`, `src/` ni `docs/` (salvo este
documento y `docs/lg_cola.md`).

## 1. Cómo se reproduce y se mide

```bash
# 1. Raíz temporal con una copia del repo (no se toca el árbol de trabajo).
TMP=$(mktemp -d); mkdir -p "$TMP/root"
tar -C <repo> --exclude=.git --exclude=_target -cf - . | tar -C "$TMP/root" -xf -

# 2. Flujo de los seis módulos con las semillas sintéticas del integrador: es lo que encola las
#    ~1971 tareas (grafo expande el corpus, backlog y cola traducen cada evento).
cd "$TMP/root" && python3 scripts/lg_integracion.py simulate --json --out "$TMP/sim.json"

# 3. Auditoría de la cola resultante.
python3 scripts/lg_cola.py audit --root "$TMP/root" --sample 3          # JSON
python3 scripts/lg_cola.py audit --root "$TMP/root" --format text      # resumen
```

La pasada completa son **≈78 000 eventos, ≈1:06–1:27 de reloj y ≈395–410 MB de RSS** en esta
máquina de 8 núcleos (medido con `/usr/bin/time -v`); se hizo dos veces por escenario para medir
idempotencia. El `audit` es de solo lectura: no escribe cola, registro ni `.lock`.

### Qué cuenta cada bloque del informe `quod.lg.cola.audit/1`

| Bloque | Contenido |
| :--- | :--- |
| `por_rol`, `por_fase`, `por_estado`, `por_prioridad` | Recuento directo de las tareas de la cola. |
| `por_causa` | `origen` = módulo de la línea que emitió el evento (`grafo`, `backlog`, `auditoria`…), leído de la versión de evidencia del registro que lista la tarea; `origen_por_rol`; `estado_evidencia` (`vigente`, `pendiente_revision`, `invalidada`); `sin_registro` = tareas que el registro no explica. |
| `duplicados` | Ids repetidos en el fichero de cola, tickets con más de una versión y **versiones compartidas por varias claves de evidencia** (la colisión de la huella). |
| `sin_evidencia` | `sin_ficheros` (por rol), `sin_encargo` (brief vacío), `encargo_sin_cita` (brief sin ninguna ruta o marca comprobable), `agente_sin_rama`, y `total` = tareas sin encargo **o** sin ficheros (el Planner se excluye de lo segundo: su trabajo es congelar la spec y no toca código). |
| `irrelevantes` | `ejecucion_sin_destino` (corrección/regresión sin `files_owned`), `regresion_sin_tests` (fuzz sin ningún test citado) y `revision_duplicada` (más revisiones que versiones para el mismo ticket). |
| `dependencias` | Declaradas, dentro del ticket, **entre tickets**, **colgantes** (id que no está en la cola) y tareas sin dependencias. |
| `separacion` | `ejecucion_toca_src_sin_revision` (corrección que toca `src/` sin revisión en su ticket), `revision_toca_codigo` (revisión con ficheros que no son su informe) y `ejecucion_toca_informe`. |
| `muestreo` | Estratos `(rol | causa)`, tamaño de cada uno y la muestra (ver §4). |

### Muestreo estratificado reproducible

Los estratos son `(rol, causa)` — ocho en la pasada real. Dentro de cada estrato las tareas se
ordenan por **`sha256(id)` ascendente** y se toman las primeras `--sample`; no entra el azar, ni el
orden del fichero, ni la fecha, así que la misma cola da siempre la misma muestra y dos máquinas
enseñan lo mismo. Cada elemento de la muestra lleva `id`, `estado`, `prioridad`, número de ficheros
y los primeros 160 caracteres del encargo. En la cola de la segunda ronda, el estrato `coder|backlog` tiene 282 tareas y su muestra de 3
empieza por `LG19-LIVA_37_1992-art-135-2026:coder:vcd46c1c03ec0`, que es la de menor
`sha256(id)` de ese estrato: reproducible sin semilla que guardar.

## 2. Lo que se encontró (medido sobre la cola de `ef1140a1`)

La cola de la base tiene **1971 tareas de 555 evidencias** (una por `norma#precepto`) y 0
duplicados por id. Los defectos no estaban en la deduplicación del lote, sino en **qué tareas se
creaban**:

| # | Hallazgo | Medición en la base |
| :--- | :--- | :--- |
| 1 | **Tareas de ejecución sin destino.** Sin instantánea del registro (`sin_registro_normativo`, el caso de un checkout limpio y de la CI) la corrección y la regresión nacían con `files_owned: []`: el agente no tiene nada que abrir ni diff que verificar. | 1110 de 1110 tareas de ejecución (`coder` 555, `fuzz` 555) sin un solo fichero; 1665 de 1971 tareas en total sin `files_owned`. |
| 2 | **Encargo en el campo equivocado.** `brief_of` escribía en `feedback`; `wave2c_scheduler.build_prompt` inyecta `brief` como `## Encargo` y usa `feedback` como «reintento», que además **se vacía al relanzar**. | 1971 de 1971 tareas con `brief` vacío y `feedback` lleno. |
| 3 | **El evento traía su destino y se tiraba.** `lg_grafo` emite `payload.destino: "module:<Nombre>"` y la evidencia `src/…:lín cita «art. 24»`; el adaptador solo miraba la instantánea y `payload.targets`. | 383 de 555 evidencias citan módulos (`src/**/*.catala_en.md`) y 216 citan tests en su propia evidencia. |
| 4 | **Regresión imposible.** La tarea `fuzz` se creaba siempre, también sin tests citados: una tarea mecánica que solo corre `find_ticket` + fuzz de un módulo que no existe. | 555 de 555 `fuzz` sin tests propios. |
| 5 | **Versión sin la norma.** `version_of(commit, article, tax_year)` no incluye la norma, y el commit fijado es **del fichero**: dos normas con el mismo commit y el mismo número de artículo producen la misma versión, el registro se pisa entre claves y la cascada `_invalidate_dependents` salta la versión de la otra norma. | Latente en este corpus (0 colisiones: cada norma trae commits distintos); reproducido en el repo de juguete (test `test_dos_normas_con_el_mismo_commit_no_comparten_registro_ni_tareas`). |
| 6 | **Prioridad plana.** Toda corrección nacía `PRIORITY_FIX` (P0), también la que solo toca `docs/glossary_proposals/`: un glosario adelantaba a un cálculo. | P0 = 1110 (Planner 555 + corrección 555), P1 = 861. |
| 7 | **`payload.depends_on` no llegaba a la cola.** El registro invalidaba en cascada, pero la corrección de la evidencia dependiente no esperaba a la de la evidencia origen. | 0 dependencias entre tickets (el corpus no declara `depends_on`: no se puede medir aquí); ids colgantes 0. |
| 8 | **Idempotencia del lote**: bien. | 2ª pasada idéntica: 1971 tareas, mismos ids, 555 versiones, registro sin cambios. |

## 3. Lo que se cambió

Todo en `scripts/lg_cola.py` (y dos aserciones de `tests/normative/test_lg_cola.py`, ver §6). No se
tocaron los otros cinco módulos, ni el scheduler, ni `sources/`, ni `src/`.

| Hallazgo | Cambio | Test |
| :--- | :--- | :--- |
| 1, 3 | **Filtro de destino**: la corrección solo existe con módulos que citan el precepto (de la instantánea **o** de lo que declara el evento) o con `payload.targets`. Sin destino, el evento **se escala a revisión jurídica** (`revision_por_defecto`, `motivo_revision: sin_destino_ejecutable`) en lugar de crear una corrección vacía. | `test_sin_destino_no_crea_ejecucion_y_escala_a_revision`, `test_impacto_declarado_por_el_evento_da_destino`, `test_destino_de_un_modulo_desconocido_no_inventa_fichero` |
| 3 | **Impacto declarado por el evento**: `payload.destino` (`module:` / `test:` / `adr:`), `payload.modules/tests/adrs` y las rutas `src/**`/`tests/**` de la evidencia; la instantánea sigue mandando cuando existe (`merge_impact`). | `test_la_instantanea_manda_sobre_lo_que_declara_el_evento` |
| 2 | **Encargo en `brief`** con fuente, precepto, evidencia (8 + «… y N más») y los ficheros que puede tocar; `feedback` queda vacío. | `test_el_encargo_va_en_brief_y_cita_la_fuente`, `test_el_encargo_recorta_la_evidencia_y_dice_cuantas_quedan` |
| 4 | **Filtro de regresión**: `fuzz` solo con tests citados y corrección previa (`regresion_sin_destino` en el resto). | `test_regresion_solo_con_tests_citados_y_correccion_previa` |
| 5 | **Versión con la norma**: `sha256(norma, commit, artículo, ejercicio)`; el registro se actualiza en la clave de la evidencia, no buscando la versión por todas las claves. | `test_version_incluye_la_norma`, `test_dos_normas_con_el_mismo_commit_no_comparten_registro_ni_tareas` |
| 6 | **Prioridad por impacto**: `PRIORITY_FIX` si la corrección toca `src/`, `PRIORITY_BACKFILL` si solo documentación. Revisión en `PRIORITY_AUDIT` y regresión en `PRIORITY_AUDIT` (sin cambios: es la escalera del motor). | `test_prioridad_de_la_correccion_depende_del_impacto` |
| 7 | **Dependencias entre evidencias**: `payload.depends_on` se traduce al id de la tarea de la cola (corrección si existe, si no Planner); sin tarea la clave va a `dependencias_sin_tarea`, nunca un id colgante. Guardián `break_cycles` para declaraciones cruzadas. | `test_dependencia_entre_evidencias_se_enlaza_si_la_tarea_existe`, `test_dependencia_sin_tarea_se_informa_y_no_deja_id_colgante`, `test_el_guardian_rompe_el_ciclo_y_lo_dice` |
| 8 | **Idempotencia** re-verificada sobre la cola nueva (ids estables, registro byte a byte). | `test_apply_dos_veces_es_idempotente` |
| — | **`audit`** (subcomando y `audit_queue`) para que la medición de este documento sea reproducible con el propio módulo. | `AuditTestCase` (4 tests) |

Detalles de comportamiento:

- La revisión jurídica **no toca código** (`files_owned` = su cierre) y la ejecución **no toca el
  informe** de la revisión; el `audit` cuenta las dos cosas.
- La revisión se crea con `review_required: true` **o** cuando no hay destino ejecutable. El sobre
  de salida conserva el `review_required` de la entrada (`false` en la escala): la decisión del
  evento no se reescribe, se informa en `payload.motivo_revision`.
- El `fuzz` sigue naciendo **sin rama**, como las tareas mecánicas que crea el propio motor
  (`wave2c_scheduler.followups_for`): no es un olvido y no se ha «arreglado».

## 4. Antes / después (misma máquina, misma semilla, misma raíz temporal)

| Cifra | Antes (`ef1140a1`) | Después | Lectura |
| :--- | ---: | ---: | :--- |
| Tareas en la cola | 1971 | 1501 | −470 (−23,9 %): fuera lo que no tenía destino |
| Planner | 555 | 555 | una spec por evidencia |
| Revisión jurídica | 306 | 420 | +114 escalados por no tener destino |
| Corrección | 555 | 383 | solo con módulos o `targets` |
| Regresión | 555 | 143 | solo donde hay tests citados |
| Tareas sin `files_owned` | 1665 | 555 | quedan los Planner (por diseño) |
| Tareas sin `brief` | 1971 | 0 | el encargo va donde el motor lo lee |
| Tareas sin evidencia (`sin_evidencia.total`) | 1971 | 0 | encargo con fuente o ficheros |
| Ejecución sin destino | 1110 | 0 | filtro de destino |
| Regresión sin tests | 555 | 0 | filtro de regresión |
| Duplicados por id | 0 | 0 | sin regresión |
| Versiones compartidas por varias claves | 0 | 0 | la colisión queda cubierta por test |
| Ids colgantes en `depends_on` | 0 | 0 | y ahora se enlazan dependencias entre evidencias |
| Dependencias declaradas | 1684 | 1187 | menos tareas, ninguna colgante |
| Prioridad P0 / P1 | 1110 / 861 | 938 / 563 | corrección de módulo P0; solo-docs P4 |
| `ejecucion_toca_src_sin_revision` | 0 | 190 | **deuda**: ver §5 |
| Flujo `simulate` | `completo`, 79 218 eventos | `completo`, 78 127 eventos | la CI sigue verde y con tareas |
| Idempotencia (2ª pasada) | 1971 → 1971, registro igual | 1501 → 1501, registro igual | sin duplicados ni invalidaciones falsas |

La caída de eventos del flujo (79 218 → 78 127) es la de las tareas que ya no se crean: `tickets`
cuenta eventos de `backlog` y `cola`, y la cola emite uno por tarea.

## 5. Limitaciones y pendientes

1. **190 correcciones tocan `src/` sin revisión previa** porque el evento no la pedía
   (`review_required: false`). No se ha cambiado la política de la línea —la revisión la decide
   quien emite el evento— pero la medición la deja a la vista: si la línea quiere «nadie toca un
   módulo sin revisión», `lg_auditoria`/`lg_backlog` tienen que emitir `review_required: true` en
   los eventos que citan módulos, o se promueve aquí y se acepta el cambio de contrato con sus
   tests.
2. **Sin instantánea del registro, el impacto es declarado por el evento** (aristas de
   `lg_grafo`). Es una cita, no una semántica: que un módulo cite el art. 24 no demuestra que lo
   implemente. La instantánea, cuando existe, manda.
3. **La cola sigue sin runner.** El despacho real (`tasks run`, `build_coder_prompt`,
   `find_ticket`, `_mechanical`) resuelve tickets de `docs/wave*_backlog/`, no tickets sintéticos
   `LG19-…`: estas tareas son válidas para el motor (`Task`, `TaskStore`, `task_problems`) y
   deduplican con su interfaz, pero no se lanzan desde aquí. No se ha inventado un runner paralelo.
4. **Dependencias entre evidencias no ejercitadas con el corpus**: ningún evento del corpus declara
   `payload.depends_on` (0 de 555), así que la traducción a ids de tareas solo está cubierta por
   tests sintéticos. Medirla en real exige que `lg_backlog`/`lg_auditoria` la emitan.
5. **El guardián de ciclos es defensivo**: hoy el planificador por lotes no puede crear un ciclo
   (la dependencia se resuelve contra tareas que ya existen), y el test lo verifica como unidad.
6. **Una sola pasada de corpus y una sola máquina.** Las cifras son de `simulate` con las semillas
   sintéticas del integrador (2 eventos → 37 085 de impacto), no de una reforma real. Con un corpus
   mayor el reparto puede moverse; el `audit` es la herramienta para volver a medirlo.
7. **Las versiones de la ronda 1 no se reutilizan**: al entrar la norma en la huella, todos los ids
   cambian. Una cola vieja (`_target/lg_cola/queue.json` anterior) queda con ids que ya no se
   generan; es estado derivado y se descarta, no se migra.
8. **No se valida el fondo jurídico.** Ni el `audit` ni las tareas dicen si el precepto está bien
   transcrito: eso es la revisión del rol 3 de `AGENTS.md` §2.

## 6. Cambios de contrato respecto a la ronda 1

- `version_of` pasa a `(source_id, source_commit, article, tax_year)`; los ids de tarea cambian una
  vez. Motivo y medición en §2 (hallazgo 5).
- La salida gana `payload.filtros`, `payload.motivo_revision` y `payload.dependencias_sin_tarea`;
  `payload.impacto.modules` puede traer rutas del evento cuando no hay instantánea.
- Un evento **sin destino ejecutable** ya no crea corrección ni regresión: crea Planner + revisión.
  Eso cambia el valor esperado de dos aserciones de `test_lg_cola.py`
  (`test_foral_acepta_su_huella_original_y_no_inventa_indice`: 3 → 2 tareas;
  `test_cli_lee_jsonl`: 6 → 5 salidas). Las dos se han actualizado **conservando** lo que fijaban
  (la fuente foral se acepta por su huella y no se inventa un índice; el JSONL se lee entero) y
  añadiendo la comprobación de los filtros; no se ha relajado ninguna otra.
- El encargo viaja en `brief` y `feedback` queda vacío.

## 7. Pruebas

```bash
python3 tests/normative/test_lg_cola_r2.py                          # 19 tests de esta ronda
python3 tests/normative/test_lg_cola.py                             # 32 tests de la ronda 1
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"   # la línea entera: 388 tests
```

Sin red, sin Catala, sin agentes y sin procesos (el `audit` de la CLI se lanza con `subprocess`
sobre el repo de juguete temporal, igual que el resto de la línea). El flujo de los seis módulos se
ejecutó a mano sobre la copia temporal (§1), no dentro de la suite: son ≈90 s y ≈390 MB por pasada.
