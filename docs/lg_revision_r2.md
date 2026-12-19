# LG19, segunda ronda: revisión e integración independiente

Esta es la bitácora del **revisor e integrador** de la segunda ronda de la línea LG19. No es la
bitácora de ninguno de los siete agentes de la ronda: aquí se decide qué se integra, qué se rechaza
y qué queda pendiente, con la evidencia de cada decisión.

| Pieza | Dónde |
| :--- | :--- |
| Pruebas independientes de la ronda | [`tests/normative/test_lg_revision_r2.py`](../tests/normative/test_lg_revision_r2.py) |
| Ramas revisadas | `origin/feat/lg19-r2-{contrato,flujo,cola,auditoria,cobertura,ci,simplifica}` |
| Base de la integración | `ef1140a1`, punta de `origin/feat/lg19-integracion` |
| Rama de integración | `feat/lg19-r2-revision` |

**Lo que esta ronda no hace:** no toca `sources/`, ni `src/`, ni `clerk.toml`, ni ninguna cola viva;
no abre PR; no hace *force push*; no escribe en `main` ni en las ramas de los siete agentes. La
integración es solo de lectura sobre las ramas ajenas y de escritura sobre la propia.

## 1. La base, verificada antes de tocar nada

| Comprobación | Resultado |
| :--- | :--- |
| `git rev-parse HEAD` del worktree | `ef1140a1c7a9df43e1d30d36958f0804b7f1dc5e` |
| Punta de `origin/feat/lg19-integracion` | `ef1140a1c7a9df43e1d30d36958f0804b7f1dc5e` (el mismo) |
| Commits de la rama sobre la base | `0` |
| `unittest discover -s tests/normative -p 'test_*.py'` | `Ran 415 tests`, `OK` |
| `unittest discover -s tests/normative -p 'test_lg_*.py'` | `Ran 369 tests`, `OK` |
| `scripts/check_repo.py` | `OK` (152 avisos), salida `0`, 2 min 42 s |
| `scripts/lg_integracion.py contract --no-cli` | `correcto`, salida `0` (3 avisos) |
| `scripts/lg_integracion.py simulate --json` | `estado: completo`, 79 218 eventos, 1 971 tareas |

Los tres avisos del contrato en la base son los declarados por los propios módulos y no se tocan:
`monitor` importa `urllib` (su modo de red; el flujo lo usa en modo local), `auditoria` muta la lista
de entrada y `auditoria` emite un evento sin `evidence`.

## 2. Cómo se reproduce

```bash
# Las pruebas independientes de la ronda (sin red, sin Catala, sin tocar el repo)
python3 -m unittest tests.normative.test_lg_revision_r2 -v

# La suite de la línea entera
python3 -m unittest discover -s tests/normative -p 'test_lg_*.py' -t tests/normative

# La suite completa de tests/normative (incluye normative_impact)
python3 -m unittest discover -s tests/normative -p 'test_*.py' -t tests/normative

# Las puertas de la línea
python3 scripts/lg_integracion.py contract --json --out _target/lg19/contrato.json
python3 scripts/lg_integracion.py simulate --json --out _target/lg19/simulacion.json

# La cola temporal aislada y su veredicto de lanzabilidad (no arranca nada)
rm -rf _target/lg_cola
python3 scripts/lg_cola.py audit --format json --root .

# La puerta del repo entero
python3 scripts/check_repo.py
```

`tests/normative/test_lg_revision_r2.py` construye su propio repo de juguete en un
`TemporaryDirectory` (una ley, un módulo que cita su art. 24, un test que cubre ese scope) y pasa
`scripts/` como `scripts_dir`, así que ejercita los seis módulos de verdad sin red y sin depender del
corpus real.

## 3. El diferencial «sin cambios / con cambios»

La prueba central de la ronda es un **mismo fichero ejecutado dos veces**: sobre la base
`ef1140a1` y sobre la rama integrada. No hace falta ninguna variable de entorno ni ninguna copia
distinta del test; lo que cambia es el código bajo prueba.

| Ejecución | Resultado |
| :--- | :--- |
| Sobre `ef1140a1` (worktree desacoplado) | `Ran 32 tests`, **22 OK / 5 FAIL / 5 ERROR** |
| Sobre `feat/lg19-r2-revision` (integrada) | `Ran 32 tests`, **32 OK** |

Los diez que no pasan en la base son exactamente lo que la ronda tenía que cerrar:

| Caso | Estado en la base | Causa |
| :--- | :--- | :--- |
| `test_la_reforma_del_monitor_produce_impacto_en_el_grafo` | FAIL | H1 |
| `test_el_impacto_es_transitivo_y_no_solo_la_cita_directa` | FAIL | H1 |
| `test_el_integrador_lee_las_dos_formas_de_retorno` | FAIL | H3 |
| `test_la_reforma_produce_la_tarea_correcta_en_la_cola` | FAIL | H8 |
| `test_con_destino_declarado_la_correccion_si_se_encola` | FAIL | H8 |
| `test_el_flujo_encadena_las_seis_etapas_y_no_finge_una_traza` | ERROR | `trazabilidad` no existe en el informe de la base |
| `PuertaCiTestCase` (4 casos) | ERROR | `scripts/lg_ci_r2.py` no existe en la base |

Los cinco `ERROR` no son un fallo del fichero: son casos que ejercitan piezas que la ronda crea
(`lg_ci_r2`, la clave `trazabilidad` del informe). También cuentan como diferencial: en la base no hay
nada que ejecutar.

Los 22 que pasan en la base son los invariantes que **no** pueden romperse al cerrar los diez: el
contrato de los seis módulos, la forma de los eventos, la firma `run(root, events)`, el
determinismo, la deduplicación de la cola, el bloqueo por commit no fijado, la gramática de
evidencias y el inventario sin falsos positivos.

## 4. Hallazgos de la revisión

Cada hallazgo lleva su prueba. «Base» significa que se reproduce en `ef1140a1` sin ningún cambio.

### H1 — La interfaz `monitor → grafo` no estaba cerrada (base)

`lg_monitor` publica sus detecciones con `payload.code` y `payload.change`, y el precepto como clave
suelta (`art-24`). `lg_grafo._es_cambio` exige `payload.cambio` y resuelve el impacto contra las
claves del registro (`LEY_A#art-24`). Con las dos cosas a la vez, **una reforma detectada por el
monitor produce cero eventos de impacto**:

```
$ python3 -c '... lg_grafo.run(root, lg_monitor.run(root, [])) ...'
GRAFO total: 4  impacto: 0
```

El mismo cambio, escrito a mano con la clave del registro y `payload.cambio`, produce 419 eventos de
impacto sobre el corpus real (`LIRPF_35_2006#art-24` → `module:Real_estate_income`,
`test:src/lirpf/tests/test_real_estate_income.catala_en.md`, …). Es decir: el motor de impacto
funciona; lo que no estaba conectado era la entrada.

Esto ya estaba **declarado como límite** en [`lg_integracion.md`](lg_integracion.md) §3 («la interfaz
monitor → grafo no está cerrada en la línea»). Un límite declarado sigue siendo un límite: mientras
no se cierre, la promesa «reforma → impacto → tickets» no se cumple sin inyectar eventos.

### H2 — `resumen.impacto` cuenta eventos de `grafo`, no impacto (base)

`lg_integracion.summarize` calcula `impacto = total(IMPACT_KINDS)` y `IMPACT_KINDS == ("grafo",)`.
Como `lg_grafo` emite citas, remisiones, ciclos y no resueltos **además** del impacto, la cifra
`impacto: 37 085` de la simulación no dice «37 085 impactos de la reforma»: dice «37 085 eventos de
la etapa `grafo`». Con la semilla sintética el impacto real es **cero** (H1), así que la cifra
tranquiliza sin sostener nada.

La cifra no se cambia de tapadillo —rompería la lectura histórica del informe—: se documenta aquí y
el flujo gana una cifra que distingue el impacto real (ver §5, C2).

### H3 — Una etapa acumuladora que no añade nada duplicaba la historia (base)

`lg_integracion.new_events` acepta dos lecturas del retorno: «solo lo mío» y «la historia con lo mío
añadido». Le faltaba la tercera: «la historia tal cual», que es lo que devuelve `lg_auditoria.run`
cuando no encuentra hallazgos, porque extiende en el sitio y no añade nada.

```
$ lg.new_events([{'kind':'monitor','n':1}], [{'kind':'monitor','n':1}], 1)
[{'kind': 'monitor', 'n': 1}]          # ← debía ser []
```

Con un repo sin divergencias, la etapa `auditoria` se atribuye la historia entera: los eventos ya
contados se cuentan dos veces (`reforma`, `impacto`, `revision`) y el informe miente sin que ninguna
etapa falle. La prueba es `test_una_auditoria_sin_hallazgos_no_duplica_la_historia`, que ejerce el
módulo real sobre el repo de juguete.

### H4 — El patrón de alcance de la CI rechazaba los ficheros de la ronda (base)

El paso *Alcance del cambio* de `.github/workflows/legalize.yml` admitía
`tests/normative/test_lg_[a-z]+\.py` y `docs/lg_[a-z]+\.md`. Un fichero con sufijo de ronda
(`test_lg_revision_r2.py`, `lg_revision_r2.md`) no casa `[a-z]+` y se clasifica como «código
inesperado»: la propia rama del revisor habría roto el job.

El arreglo es el mínimo: `[a-z0-9_]+` en las tres alternativas. No relaja ninguna comprobación —sigue
admitiendo solo ficheros `lg_*` de la línea y sigue rechazando `sources/` y `src/`— y alinea el
patrón con el filtro `paths:` del propio workflow, que ya usaba `lg_*.py`.

### H5 — Dos nociones de impacto conviviendo (base, límite)

`lg_cola.impact_for` no lee el grafo de `lg_grafo`: lee las instantáneas de
`normative_impact.Registry` (`_target/normative_registry/`). Son dos grafos distintos sobre el mismo
corpus, con resoluciones distintas (`lg_grafo.medir()` compara explícitamente «antes» —lo que declara
`normative_impact`— con «después» —lo suyo—).

Consecuencia práctica: aunque se cierre H1, el campo `impacto` de la tarea encolada sigue vacío
(`disponible: false`, `motivo: sin_registro_normativo`) salvo que exista una instantánea del
registro. El flujo une monitor, temporal, grafo, auditoría, backlog y cola, pero **el impacto del
grafo no viaja a la tarea**; el que viaja es el del prototipo, y solo si alguien construyó la
instantánea antes.

Es una duplicación de diseño, no un descuido de una línea: unificarla exige decidir cuál de los dos
grafos es el canónico, y eso es una decisión de la línea, no del integrador. Queda como límite con
recomendación (§6).

### H6 — La evidencia del monitor no es verificable por la gramática del integrador (base)

`lg_monitor` escribe evidencias con prosa delante (`fuente fijada: sources/ley_a.md`). La gramática
de `lg_integracion` toma **el primer token** como ruta, así que `fuente` no es una ruta y la evidencia
queda `sin_esquema`: todo evento del monitor marca su flujo como pendiente de revisión y `--strict`
falla por diseño. Se fija con
`test_la_evidencia_del_monitor_es_prosa_no_verificable` para que el día que se unifique la forma, el
test lo delate.

### H7 — `estructural` no comprueba que el fichero exista (base, límite declarado)

En modo `estructural` —el de `simulate` y el de la CI— una ruta que no existe se clasifica
`forma_ok`. Solo `fijada` distingue `ruta_ausente`. Está documentado, pero es la razón de que
`evidencia_ok: true` en la simulación **no** signifique «la evidencia existe». Se fija con
`test_una_ruta_inexistente_solo_se_ve_en_modo_fijado`, que comprueba las dos mitades.

### H8 — La cola creaba ejecución sin destino (base)

Con un evento de reforma y sin instantánea del registro normativo, `lg_cola` creaba las cuatro
tareas del ticket, incluidas `coder` y `fuzz` **sin un solo fichero**: una corrección que no sabe
qué corregir y una regresión que no sabe qué cubrir. El destino que el evento ya declaraba en
`payload.targets`/`payload.tests` se ignoraba.

Medido en esta integración sobre el repo de juguete: base `4` tareas y cero ficheros; tras la ronda,
`2` tareas (`planner` + `auditor`) con `filtros: ["correccion_sin_destino"]` y la revisión pedida.
Se fija con `test_la_reforma_produce_la_tarea_correcta_en_la_cola` y, para que el filtro no se
confunda con un muro, con `test_con_destino_declarado_la_correccion_si_se_encola`, que declara el
módulo y el test citados y exige las cuatro tareas con sus `files_owned` exactos.

### H9 — La puerta de la CI no conocía los estados del flujo (cruce de dos ramas)

`feat/lg19-r2-flujo` añade `sin_reforma` y `sin_trazabilidad` al informe; `feat/lg19-r2-ci` juzgaba
**cualquier** estado distinto de `completo` como «desconocido» y lo convertía en fallo duro. Cada rama
es correcta por separado; juntas dejaban el job en rojo por un estado que sí está clasificado:

```
$ python3 scripts/lg_ci_r2.py gate --report _target/lg19/simulacion.json
ERROR - el flujo LG19 declara un estado desconocido: 'sin_trazabilidad'
EXIT=1
```

Se resuelve en `flow_problems`: los dos estados valen lo mismo que `incompleto` —aviso fuera del
contexto estricto, fallo dentro—, que es exactamente lo que `flujo` dice con su salida 3 y lo que
`ci` ya hacía con `incompleto`. Un estado que nadie publica sigue siendo error siempre, y un flujo
`completo` sin una sola tarea sigue siendo error aunque no sea estricto. Se fija con
`PuertaCiTestCase` (cuatro casos: aviso, fallo estricto, estado inventado y completo sin tareas).

### H10 — La cola encolaba correcciones sobre `src/` sin revisión efectiva (base, medido aquí)

`lg_cola` pedía revisión solo si el evento la pedía (`review_required`). El `monitor` emite un cambio
de artículo con `review_required: false` y sus destinos dentro de `src/`, así que la cola construía
`planner → coder → fuzz` con la corrección esperando **solo** al planner: en cuanto el planner se
fusionaba, `unblock()` la ponía `READY` y la corrección se ejecutaba sobre código fiscal sin que
nadie la hubiera revisado. Medido sobre la cola temporal aislada, con las siete puntas ya integradas
y la cola borrada antes de la pasada: **190** tareas de ejecución sobre `src/` sin auditor en su
ticket, de 526 de ejecución que tocan `src/` (`383` `coder` + `143` `fuzz`).

Corrección, en `scripts/lg_cola.py` y en esta rama: si los destinos de la tarea incluyen una ruta
`src/` y el evento no pedía revisión, la cola **la pide** —`filtros: ["codigo_fiscal_sin_revision"]`
y `motivo_revision` con el mismo nombre—, crea el auditor y deja la corrección `BLOCKED` con el
auditor entre sus dependencias. La regresión no salta la puerta: espera a la corrección, que espera a
la revisión. El sobre no cambia lo que el evento declaró (`review_required` sigue siendo `false`): la
escalera se publica en `payload`, donde ya se publicaban los demás filtros.

Medido, misma pasada y misma cola borrada antes de cada medida:

| Cifra | Antes | Después |
| :--- | :--- | :--- |
| Ejecución sobre `src/` sin revisión (`separacion`) | **190** | **0** |
| Tareas `coder` / `fuzz` | 383 / 143 | **383 / 143** (los mismos tickets) |
| Tareas `auditor` | 419 | **554** (+135: uno por ticket escalado) |
| Tareas totales | 1 499 | **1 634** |
| De las 526 de ejecución sobre `src/`, en `READY` en reposo | 0 | **0** |
| De esas 526, liberadas por `unblock()` tras fusionar **sólo** los planners | **142** | **0** |

La fila del reposo explica por qué el defecto no se veía a simple vista: en la cola aislada las 526
están `BLOCKED` antes y después, porque en reposo no hay nada fusionado. Lo que cambia es lo que pasa
cuando el trabajo avanza. Fusionando **sólo** los planners y llamando a la puerta real del *scheduler*
—`wave2c_scheduler.Scheduler.unblock()`, sobre las tareas leídas del disco—, antes salían **142**
tareas de ejecución sobre `src/` listas para lanzar sin que nadie las hubiera revisado; ahora salen
**0**. Y con el planner y el auditor fusionados, la corrección pasa a `READY` y la regresión sigue
`BLOCKED` hasta que la corrección se fusione: la revisión no se puede saltar por la puerta de atrás.
Se fija en
`CodigoFiscalTestCase` (cuatro casos, con control inverso para que la regla no bloquee un destino que
no es código fiscal) y en las expectativas de `test_lg_cola.py`/`test_lg_cola_r2.py`, que ahora
cuentan cuatro tareas donde contaban tres: el auditor que antes no existía. No se ha borrado ni
relajado ninguna aserción; las que cambian de número dicen además qué rol nuevo aparece, en qué
estado y de qué depende.

### H11 — `find_ticket` no admite un ticket LG19 (base; bloqueo no corregido)

El arranque de una tarea pasa por `wave2c_scheduler.build_prompt` → `find_ticket`, que solo lee
`orchestrate_wave2` y `docs/wave*_backlog/*.json`. Los tickets de esta línea se llaman `LG19-…` y la
cola no escribe esos fragmentos. Comprobado en ensayo temporal, de solo lectura y sin arrancar
ningún agente:

```
$ python3 -c "import sys; sys.path.insert(0,'scripts'); import wave2c_scheduler as s; s.find_ticket('.', 'LG19-LEY_A-art-24-2026')"
RuntimeError: LG19-LEY_A-art-24-2026: no está en docs/wave*_backlog/*.json
```

Control, mismo ensayo: `W4-IS-01`, `W5-ISD-GA-05` y `W2-GA-01` sí se localizan. La consecuencia ya
estaba en el código: `launch_gate()` devuelve «la puerta de lanzamiento no se puede leer: …»,
`launchable()` filtra la tarea y `launch()` escala en vez de arrancar. Es decir: **la cola LG19 no es
ejecutable**, aunque sus tareas estén `READY`. No se ha corregido: hacerlo exige escribir el fragmento
de backlog de la línea o enseñar al *scheduler* a leer tickets LG19, y ninguna de las dos es de esta
rama. Lo que sí se ha hecho es **medirlo y publicarlo**, para que nadie lea «encolado» como
«ejecutable»: `audit` devuelve ahora `lanzable` (§5bis).

### H12 — Ocho eventos del flujo sin ninguna evidencia (base; diagnósticos, no evidencia)

`simulate` cierra con `evidencia.eventos_sin_evidencia = [5, 6, 7, 37993, 38378, 38379, 38380,
75797]`, y la puerta lo emite como aviso. Clasificados uno a uno sobre el flujo completo:

| Índice | `kind` | Qué es | `source_commit` | `evidence` |
| :--- | :--- | :--- | :--- | :--- |
| 5, 6, 7 | `temporal` | diagnóstico de redacción, fases y retroactividad | `null` | `[]` |
| 37993 | `auditoria` | agregación por severidad, sin hallazgos que citar | `null` | `[]` |
| 38378, 38379, 38380, 75797 | `cola` | `accion: bloqueo`: la cola diciendo que no construye tarea | `null` | `[]` |

Ninguno de los ocho es evidencia de una reforma: son diagnósticos (tres), un resumen (uno) y cuatro
negativas (cuatro). Pasados por `lg_cola.validate_event` con el `MANIFEST` y el registro reales, los
ocho dan `ok=False` con `sin_evidencia` y `commit_invalido`, y producen **0** tareas; los cuatro de
`cola` además ya venían con `accion: bloqueo`. No habilitan ejecución, no la pueden habilitar y no se
han contado como evidencia en ningún sitio: el validador los lleva en una lista aparte
(`eventos_sin_evidencia`) y la CI los trata como aviso, nunca como puerta verde. Se fija en
`EventosSinEvidenciaTestCase`, con control inverso: la misma reforma **con** su evidencia y su commit
sí abre trabajo.

## 4bis. Las siete ramas

Todas se han traído con `git fetch` y `git merge --no-ff` sobre esta rama, un commit real cada una, y
se ha comprobado con `git merge-base --is-ancestor <sha> HEAD` que **cada SHA es ancestro** de la
integración. Ninguna se ha sustituido, reescrito ni *cherry-picked*.

| Rama | SHA integrado | Commits | Asunto |
| :--- | :--- | :--- | :--- |
| `contrato` | `70ca340e8ae6e92addadb5be0891ce92271e926d` | 1 | LG19-R2: el contrato de cambio une monitor y grafo (cambio/change, precepto, BOE y ejercicio) |
| `flujo` | `c40859ea94c200e32e3257fb5cb53cf8f5949bfb` | 1 | LG19 segunda ronda: el flujo arranca del diff de dos instantáneas y exige traza hasta la tarea |
| `cola` | `f7c58ef74efa86be2520c49dbca8353fe544ff33` | 1 | LG19 r2: la cola solo crea ejecución con destino y audita sus tareas |
| `auditoria` | `b850fcaedddf8d7794cf16725e7c98f591d56f3b` | 1 | LG19 r2: el auditor no muta entradas, cita la línea exacta y no fabrica respaldos |
| `cobertura` | `2cf08a04b7e709bd17010af584f2a186b72e00f7` | 1 | LG19 r2: cobertura medida por norma, artículo y apartado con denominadores y evidencia |
| `ci` | `3bc290c391015b124eb66e42cf1447d38d762a5a` | 1 | LG19 r2: la CI engancha la puerta de check_repo, cierra el alcance y no deja verde un flujo sin traza |
| `simplifica` | `57f35c4c19638b4b34fc44088e8bc1880367949a` | 1 | LG19 ronda 2: auditoria de duplicacion y complejidad, y simplificacion segura de lg_temporal |

Comprobaciones de revisión sobre las siete, todas por igual:

| Comprobación | Resultado |
| :--- | :--- |
| La base `ef1140a1` es ancestro de cada rama | sí, las siete |
| Commits reales por rama (sin sustitutos) | 1 cada una, 7 en total |
| Ficheros tocados fuera de la familia `lg_*` | ninguno; `scripts/check_repo.py` lo admite `ci` porque la puerta LG19 vive ahí |
| `sources/` o `src/` tocados | no |
| Aserciones borradas o relajadas en tests existentes | ninguna (`grep` de las líneas `-.*assert` en los tests de la línea: 0) |
| `skipTest` / `expectedFailure` añadidos | ninguno |
| Tests nuevos que traen | 62 (`ci`), 38 (`cobertura`), 21 (`flujo`), 19 (`cola`), los de `contrato`, `auditoria` y `simplifica` |

Dos excepciones revisadas a mano, con su motivo:

1. **`cola` cambia dos aserciones de `tests/normative/test_lg_cola.py`.** No las relaja: la cola deja
   de crear tareas de ejecución sin destino, así que el recuento esperado baja de 3 a 2 y de 6 a 5, y
   **añade** una aserción nueva por cada caso (`roles` y `filtros`). Es un cambio de comportamiento
   documentado en `docs/lg_cola_r2.md` §6, no un valor retocado para cuadrar.
2. **`contrato`, `simplifica` y `cobertura` cambian el patrón de alcance de la CI** a `[a-z0-9_]+`,
   cada uno por separado y con el mismo cambio funcional; `ci` lo sustituye después por
   `lg_ci_r2.py scope`. Resuelto una sola vez, en el merge de `contrato`, y sustituido al integrar
   `ci`.

## 5. Correcciones aplicadas en esta integración

Todas son de la línea LG19, ninguna toca `sources/` ni `src/`, y todas llegan con su prueba en
`tests/normative/test_lg_revision_r2.py`. Ninguna borra, comenta ni relaja un caso, un umbral o una
aserción existente.

La mayor parte de lo que había que corregir vino corregido en las ramas, y se integró tal cual (§4).
Lo que el integrador tuvo que añadir es solo lo que ninguna rama cubría:

| # | Origen | Cambio | Prueba |
| :--- | :--- | :--- | :--- |
| C1 | `feat/lg19-r2-contrato` | `payload.cambio` canónico con lectura del `payload.change` anterior, rechazo cuando las dos claves se contradicen, y cualificación del precepto por `source_id`/`entry_id`/`boe_id`/precepto único; lo que no se puede identificar sale como `no_resuelto` con su motivo | `test_la_reforma_del_monitor_produce_impacto_en_el_grafo`, `test_el_impacto_es_transitivo_y_no_solo_la_cita_directa` |
| C2 | **integración** | `new_events` reconoce la tercera lectura —la historia devuelta sin añadir nada— y no la cuenta como nueva | `test_el_integrador_lee_las_dos_formas_de_retorno` |
| C3 | `feat/lg19-r2-cola` | filtro de destino, `merge_impact` del impacto declarado, versión con la norma, `depends_on` traducido y `audit` de la cola | `test_la_reforma_produce_la_tarea_correcta_en_la_cola`, `test_con_destino_declarado_la_correccion_si_se_encola` |
| C4 | `feat/lg19-r2-simplifica` | patrón de alcance de la CI a `[a-z0-9_]+` (repetido por `contrato` y `cobertura`; resuelto una sola vez) | el paso *Alcance del cambio* del workflow |
| C5 | **integración** | `codigo_fiscal_sin_revision`: un destino `src/` obliga a revisión efectiva aunque el evento no la pida; el auditor entra en las dependencias de la corrección y la regresión hereda la puerta (H10) | `CodigoFiscalTestCase` (4 casos), `test_lg_cola.py`, `test_lg_cola_r2.py` |
| C6 | **integración** | `launchability()` y la clave `lanzable` en el `audit`: si el *scheduler* localiza el ticket de la cola, con qué motivo y con cuántas tareas arrancables (H11) | `LanzabilidadTestCase` (5 casos) |
| C7 | **integración** | `EventosSinEvidenciaTestCase`: los diagnósticos con `evidence: []` no abren trabajo, con control inverso (H12) | `test_lg_revision_r2.py` |

C2, C5, C6 y C7 son los cambios propios de la integración. Se aplicaron después de comprobar con
`git diff --stat` de cada rama contra la base que ninguna tocaba `scripts/lg_integracion.py` ni
`scripts/lg_cola.py`. C5 no relaja nada de lo que había: endurece la cola y actualiza los recuentos
que cambiaban a consecuencia (3 → 4 tareas donde el evento toca `src/`), añadiendo en el mismo sitio
la aserción del rol nuevo, su estado y su dependencia.

## 5bis. Medidas antes / después

Todo medido en esta máquina, offline, sobre el corpus fijado. «Antes» es un worktree desacoplado en
`ef1140a1`; «después», esta rama.

### Las puertas

| Puerta | Antes (`ef1140a1`) | Siete puntas | Con H10–H12 |
| :--- | :--- | :--- | :--- |
| `unittest discover -s tests/normative -p 'test_*.py'` | 415 OK | 652 OK | **664 OK** |
| `unittest discover -s tests/normative -p 'test_lg_*.py'` | 369 OK | 606 OK | **618 OK** |
| `unittest discover -s scripts/tests` | 1102 OK (6 omitidos) | 1102 OK (6 omitidos) | **1102 OK (6 omitidos)** |
| `scripts/check_repo.py` | OK, 152 avisos | OK, 153 avisos | **OK, 153 avisos** (el aviso nuevo es el `urllib` de `lg_monitor`) |
| `lg_integracion.py contract` | correcto, 0 | correcto, 0 | **correcto, 0** (4 avisos, los declarados) |
| `tests/normative/test_lg_revision_r2.py` | 27 OK / 5 FAIL | 32 OK | **44 OK** |
| `lg_integracion.py simulate` | `completo` | `sin_trazabilidad`, salida 3 | **`sin_trazabilidad`, salida 3** |
| Alcance de la CI sobre el diff | — | 36 ficheros | **36 ficheros, todos de la línea** (`lg_ci_r2.py scope`) |

### El flujo y la traza

| Cifra | Antes | Después |
| :--- | :--- | :--- |
| Semilla de la reforma | 2 semillas **escritas a mano** con `payload.cambio` | **diff real** de `CCAA_CATALUNA_PRE2027_A` → `CCAA_CATALUNA`, precepto `art-684` |
| `estado` | `completo` | **`sin_trazabilidad`** (salida 3) |
| `impacto` | `37 085` — todos los eventos de `grafo`, impacto real de la semilla: **0** (H1) | **`21`** — solo lo atribuible a la reforma |
| Actividad que no es la reforma | mezclada en las cifras | **`actividad_ajena: 78 128`**, contada aparte |
| Traza reforma → tarea | no existía | **1 fila**: impacto 21, tickets 0, tareas 0 → `sin_trazabilidad` |
| Idempotencia (dos pasadas) | igual salvo `queue_dir` | **igual salvo `queue_dir`** (`resumen`, `cobertura`, `trazabilidad`, `origen_cambios`, `cola_artefactos`) |

El cambio de `completo` a `sin_trazabilidad` **no es un retroceso**: el `completo` de antes era vacío
—la semilla no producía ni un evento de impacto—, y el de ahora cuenta una reforma de verdad que no
llega a ticket porque el inventario no abre tickets para preceptos de norma autonómica (§6).

### La cola temporal

Medido sobre `_target/lg_cola/queue.json`, con la cola **borrada** antes de la pasada de después (si no,
quedan dentro las tareas que escribió el código anterior: el fichero es estado derivado que persiste).

| Cifra | Antes | Después |
| :--- | :--- | :--- |
| Tareas | 1 971 | **1 499** |
| Tickets | 555 | 554 |
| Identificadores repetidos | 0 | **0** |
| `depends_on` colgantes | 0 | **0** |
| Agentes sin rama | 0 | **0** |
| Tareas no-Planner sin `depends_on` | 0 | **0** |
| **Tareas de ejecución sin un solo fichero** | **1 110** | **0** |
| **Tareas sin encargo en `brief`** | **1 971** (mediana 0 caracteres) | **0** (mediana 761) |
| Tareas por ticket | 3 roles: 249, 4 roles: 306 | 2: 251, 3: 215, 4: 88 |

Las dos últimas filas son el cambio de fondo: la cola de antes creaba corrección y regresión sin
decirle a nadie qué fichero tocar y dejaba el encargo en un campo que el motor no lee. Ahora cada
tarea de ejecución lleva sus ficheros o no existe, y lleva su encargo donde se lee.

### La cola temporal, con la corrección de H10

Medida con la cola borrada antes de la pasada, sobre la misma reforma y el mismo corpus:

| Cifra | Siete puntas | Con H10 |
| :--- | :--- | :--- |
| Tareas | 1 499 | **1 634** |
| Tickets | 554 | **554** |
| Ejecución sobre `src/` sin revisión | **190** | **0** |
| `coder` / `fuzz` | 383 / 143 | **383 / 143** |
| `auditor` | 419 | **554** |
| Identificadores repetidos | 0 | **0** |
| `depends_on` colgantes | 0 | **0** |
| Tareas de ejecución sin un solo fichero | 0 | **0** |
| Agentes sin rama | 0 | **0** |
| De las 526 de ejecución sobre `src/`, liberadas por `unblock()` con sólo los planners fusionados | **142** | **0** |

Lo que cambia es exactamente lo que tenía que cambiar: +135 auditores, los mismos 526 tickets de
ejecución, cero duplicados, cero dependencias colgantes y ninguna corrección sobre `src/` sin revisión
que se pueda liberar.
Reenviar el mismo evento sigue sin duplicar: dos pasadas de `simulate`, con la cola borrada entre
ellas, dan el mismo informe salvo `queue_dir` y los `segundos` de cada etapa, que son reloj.

### La puerta de lanzamiento

`audit` publica ahora si la cola se puede **arrancar**, con la prueba que lo decide y sin arrancar
nada:

```
$ python3 scripts/lg_cola.py audit --format json     # la clave `lanzable` del informe
{
  "veredicto": "no",
  "motivo": "el *scheduler* no localiza `LG19-CCAA_ANDALUCIA-art-10-2026` en sus
             fragmentos: LG19-CCAA_ANDALUCIA-art-10-2026: no está en
             docs/wave*_backlog/*.json de … La puerta de lanzamiento se cierra para todo
             ticket LG19, así que la cola no es ejecutable aunque haya tareas en `READY`.",
  "ticket_probado": "LG19-CCAA_ANDALUCIA-art-10-2026",
  "tareas_con_ticket": 1634,
  "ejecutables": 0,
  "prueba": "wave2c_scheduler.find_ticket"
}
```

Es una llamada de lectura (`find_ticket`), con un ticket de la propia cola: no crea agentes, no escribe
ficheros y no toca ninguna cola viva. Sin `--root` el veredicto no se inventa: queda
`sin_comprobar`. Se fija en `LanzabilidadTestCase`, que además comprueba con huellas que la prueba no
deja ni un fichero escrito.

### Cobertura

`lg_backlog.py` publica la cobertura por norma, artículo y apartado con numerador, denominador y
evidencia (`docs/lg_cobertura.md`). Lo que esta revisión comprueba de ella es que **no cambia la
semántica del inventario**: el mismo repo da los mismos 379 tickets, y los preceptos que nadie cita
siguen sin generar ticket (§3, `InventarioTestCase`).

## 6. Límites y pendientes

Lo que **no** queda resuelto, con el motivo. Hay dos bloqueos declarados (1 y 5): mientras sigan
abiertos, la línea no se declara verde ni ejecutable.

1. **BLOQUEO: el job LG19 de la CI queda en rojo en contexto estricto.** Con el flujo nuevo, la
   reforma que el corpus sostiene (Cataluña, `art-684`) **no llega a ticket**: `lg_backlog` abre
   tickets para preceptos de las normas `base`, y `CCAA_CATALUNA#art-684` no lo es, así que la traza
   termina en `sin_trazabilidad` y la salida es `3`. `lg_ci_r2.py gate --strict` la convierte en fallo
   (correcto), y el job la ejecuta con `STRICT` en PRs, `main` y `feat/lg19-integracion`. **No se ha
   arreglado inventando el ticket**: hacerlo sería exactamente el falso positivo que la ronda
   persigue. Se arregla cerrando el inventario de la capa autonómica (que abra tickets para preceptos
   de norma autonómica citados) o eligiendo como semilla un par de norma `base`; ninguna de las dos
   cosas es de esta integración. Mientras no se cierre, la línea **no puede declararse verde**.
2. **H2, la cifra `impacto`.** `flujo` ya separa lo atribuible a la reforma (21 eventos) de
   `actividad_ajena` (78 128), que es la corrección de fondo. Lo que no se toca es el significado de
   la clave `resumen.impacto` del esquema publicado (`quod.lg19.integracion/1`): merece su propio
   cambio con su versión de esquema.
3. **H5, los dos grafos.** `lg_grafo` y `normative_impact.Registry` siguen siendo dos grafos sobre el
   mismo corpus. La cola ya acepta el impacto declarado por el evento (`merge_impact`), que es el
   camino para pasarle el del grafo, pero el flujo todavía no se lo pasa: el campo `impacto` de la
   tarea sigue vacío sin instantánea del registro.
4. **H6, la evidencia del monitor.** `lg_monitor` sigue escribiendo «fuente fijada: sources/…», que la
   gramática del integrador clasifica `sin_esquema`. Es de otro agente de la ronda.
5. **BLOQUEO: la cola LG19 no es ejecutable con el *scheduler* real.** `wave2c_scheduler.find_ticket`
   solo lee `docs/wave*_backlog/*.json` y ningún ticket `LG19-…` está ahí (H11), así que la puerta de
   lanzamiento se cierra para todas las tareas de la línea. La cola se mide, se encola y se audita;
   arrancarla, hoy, no. Se cierra escribiendo el fragmento de backlog de la línea o enseñando al
   *scheduler* a leer tickets LG19, y ninguna de las dos es de esta rama. Hasta entonces el `audit`
   publica `lanzable.veredicto: "no"` con `ejecutables: 0`, y la documentación no dice «ejecutable».
6. **Las correcciones sobre `src/` sin revisión** que `cola` midió en 190: **resueltas y medidas** en
   esta rama (H10). Ya no quedan tareas de ejecución sobre `src/` sin auditor y ninguna se libera sin
   que la revisión esté fusionada. No era un límite, era un defecto, y se corrigió con sus pruebas.
7. **`sin_reforma` y `sin_trazabilidad` no son un éxito con otro nombre.** La salida `3` los distingue
   del `1` (fallo) y del `0` (correcto), y la puerta los trata como `incompleto`. Es la única lectura
   compatible con «integrar no es validar».

## 7. Qué se puede afirmar y qué no

**Se puede afirmar, con la ejecución delante:**

- Las siete ramas de la ronda están integradas en `feat/lg19-r2-revision` como commits reales, con su
  SHA verificado como ancestro y sin sustitutos (§4bis).
- La base era `ef1140a1`, punta de `origin/feat/lg19-integracion`, y sigue siendo ancestro de todo.
- Las puertas verdes: 664 tests de `tests/normative`, 618 de la línea, 1102 de `scripts/tests`,
  `check_repo.py` (153 avisos, ninguno nuevo de esta corrección) y `contract` (0 errores, 4 avisos
  declarados).
- La cadena reforma → impacto → tarea se puede recorrer **sin inyectar el evento**: el candidato lo
  publica el test en el estado derivado del monitor y el evento lo emite `lg_monitor.run`. En el repo
  de juguete produce impacto, tareas de planner y auditor y la revisión pedida; con el destino
  declarado, las cuatro tareas con sus `files_owned` exactos.
- Una reforma real del corpus (`CCAA_CATALUNA_PRE2027_A` → `CCAA_CATALUNA`) produce **21** eventos de
  impacto y **no** produce ni un ticket inventado.
- El inventario no genera tickets para preceptos que nadie cita, y su control inverso sí los genera.
- El flujo es idempotente y la cola temporal no duplica tareas al reenviar el mismo evento.
- Ninguna corrección sobre código fiscal (`src/`) se arranca sin revisión efectiva: la cola pedía
  revisión solo si el evento la pedía, y ahora la pide también cuando el destino es `src/`. Medido:
  190 → **0**; las 526 tareas de ejecución que tocan `src/` están `BLOCKED`, y `unblock()` no libera
  ninguna mientras el auditor no esté `MERGED` (H10).
- Los ocho eventos del flujo sin evidencia son diagnósticos, resúmenes y negativas: ninguno habilita
  ejecución, y su control inverso (la misma reforma con evidencia y commit) sí abre trabajo (H12).
- La cola **no** se declara ejecutable: `audit` publica `lanzable.veredicto: "no"` con `ejecutables: 0`
  y el ticket probado (H11).

**No se puede afirmar:**

- Que la línea esté validada. Integrar no es validar (`AGENTS.md`, política de verificación).
- Que el job LG19 de la CI esté verde: está rojo en contexto estricto por el bloqueo de §6.1.
- Que la traza reforma → tarea se cierre sobre el corpus real. Hoy se cierra sobre el repo de juguete
  y no sobre el corpus, por el mismo motivo.
- Que `src/` esté auditado: ninguna de las siete ramas escribe en `src/` y esta integración tampoco.
- Que la cola LG19 se pueda **arrancar**: el *scheduler* no localiza sus tickets (§6.5, H11). Que las
  tareas estén encoladas y bloqueadas correctamente no las hace ejecutables.
