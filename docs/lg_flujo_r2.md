# LG19 segunda ronda — el flujo con dos instantáneas y la traza hasta la tarea

`scripts/lg_integracion.py` es el integrador de la línea Legalize LG19. `docs/lg_integracion.md`
describe el contrato y los comandos. Este documento cubre **la segunda ronda del flujo**: qué se
corrigió, qué se exige ahora y qué se ha ejecutado para comprobarlo.

| Qué se corrigió | Antes | Ahora |
| :--- | :--- | :--- |
| La simulación | dos semillas escritas a mano con `payload.cambio: modificacion\|alta` | el **diff real** de dos instantáneas del corpus fijado; la clase de cambio sale del texto |
| Las cifras | contaban todo evento de `monitor`/`temporal`, todo `grafo`, todo `backlog` | solo lo atribuible a la reforma; el resto se cuenta aparte en `actividad_ajena` |
| La cadena | «seis etapas ejecutadas» bastaba | cada reforma tiene que llegar a una **tarea en la cola**; si no, `sin_trazabilidad` |
| El contrato del cambio | el integrador declaraba `cambio` en sus semillas | `payload.cambio` es la clave canónica, `payload.change` el alias legado, y se normaliza |
| Sin reforma | el flujo no tenía estado propio para eso | `sin_reforma`, con salida 3 (control negativo) |

## 1. La reforma sale de comparar dos textos

`simulate` ya no se inventa los cambios. Busca en `sources/MANIFEST.json` los pares
`(instantánea, versión fijada)` del mismo corpus —los que declaran `snapshot_of` o `historical_of`, con
los dos ficheros en disco—, **elige el par que menos preceptos cambia** (empatando por el orden del
`MANIFEST`, así que la elección es determinista) y publica **solo** lo que encuentra el diff.

- El índice de preceptos y la comparación son los de `scripts/normative_impact.py`
  (`extract_source`, `describe_source`, `diff_snapshots`), el mismo módulo que usa `lg_monitor.py`.
  Aquí no se reimplementa ninguno de los dos.
- Las dos fichas se identifican con el `id` de la versión fijada. Con ids distintos el diff sería un
  alta y una baja de fichero entero; con el mismo `id`, precepto con precepto.
- Una semilla por precepto cambiado, `kind: monitor`, con la clase de cambio (`alta`, `modificacion`,
  `baja`), las líneas de antes y después, las fechas de efectos y las notas sin fecha que da el diff.
- La evidencia es lo que el `MANIFEST` sostiene: la ruta de la instantánea base y la de la versión
  fijada, cada una con su precepto (`sources/…pre2027….md#art-24`), más `sha256:` de la versión fijada
  y `commit:` de su commit. En modo `fijada` verifican.
- Sin red, sin corpus nuevo y **sin eventos intermedios**: la cadena recibe las semillas y nada más.

`--snapshot-base <id>` y `--snapshot-head <id>` fijan el par a mano para trazar un precepto concreto;
si el par no está en el `MANIFEST` o no cambia nada, la CLI sale con 2 y no inventa una reforma.

Si el repo **no tiene ningún par de instantáneas**, `synthetic_events()` devuelve la lista vacía y el
flujo queda `sin_reforma` (salida 3). No hay un camino en el que una reforma aparezca sin dos textos
que la sostengan.

## 2. El contrato del cambio: `payload.cambio`, alias `payload.change`

`payload.cambio` (`alta`, `modificacion`, `baja`) es la clave canónica: es la que filtra
`lg_grafo.py` al calcular el impacto. `lg_monitor.py` publica hoy la misma clase de cambio como
`payload.change`. El integrador:

1. lee las dos claves (`change_kind()`), de modo que un evento del monitor vale como reforma;
2. **normaliza** la canónica en la copia que pasa a la etapa siguiente, sin borrar el alias que el
   módulo publicó (`canonicalise_changes()`), y lo cuenta en `contrato_cambio.alias_normalizados`;
3. si un evento trae las dos claves con valores distintos, manda la canónica y la discrepancia se
   informa en `contrato_cambio.discrepancias` y en el informe Markdown. No se arregla en silencio.

Con eso, la interfaz monitor → grafo queda cerrada **en el integrador**: es la red de seguridad que
permite encadenar los módulos tal como están publicados.

## 3. La identidad de una reforma entre etapas

Cada módulo direcciona el precepto a su manera, y comparar cadenas literales hacía que la traza no
encontrara nada (o encontrara demasiado):

| Etapa | Dónde está la fuente | Dónde está el precepto |
| :--- | :--- | :--- |
| semillas (`monitor`) | `payload.source_id` y el prefijo de `article` | `article` = `LIRPF_35_2006#art-24`, `payload.precepto` |
| `grafo` | prefijo `NORMA#` de `article` | el apartado va en `article` (`art-24.2`) |
| `backlog` | `payload.ticket.norm.id` | `article` (`art-24`) |
| `cola` | `payload.fuente.source_id` | `article` (`art-24`) |

`event_identity()` compone **(fuente, precepto)**: la fuente del evento y el precepto sin apartado
(`LIRPF_35_2006#art-24.2` → `(LIRPF_35_2006, art-24)`). El `boe_id` no sirve para esto: la versión
fijada y su instantánea lo comparten, y el grafo publica en `article` la norma que **cita**, no la
citada.

Las semillas publican `article` con la fuente delante porque es como `lg_grafo` direcciona un
precepto (`--cambio LIRPF_35_2006#art-24`). Con la clave pelada, el grafo impacta **todos** los
`art-24` de todas las normas: 37 000 eventos de otra gente que no son el impacto de esta reforma.

## 4. Qué cuenta cada cifra, y qué es actividad ajena

| Cifra | Qué cuenta |
| :--- | :--- |
| `reforma` | eventos de `monitor`/`temporal` que declaran clase de cambio (la semilla incluida; `semilla` lo dice aparte) |
| `cambios` | reformas distintas: una por (fuente, precepto) |
| `impacto` | eventos de `grafo` con `payload.tipo: impacto` del precepto reformado |
| `tickets` | eventos de `backlog`/`cola` del precepto reformado |
| `revision` | eventos con `review_required: true` |
| `actividad_ajena` | el resto: cobertura e integridad del monitor, lagunas del temporal, revisión del auditor, el grafo de citas entero y el inventario del backlog para preceptos que no se han reformado |

`lg_grafo.run` publica **todo** el grafo (`cita`, `remision`, `no_resuelto`, `ciclo`) y, aparte, los
eventos `impacto` del cambio que se le pasa. Solo esos últimos son impacto de la reforma; contar los
demás sería contar el corpus y llamarlo éxito. Lo mismo con `lg_backlog.run`, que devuelve el
inventario completo del repo (379 tickets en este corpus): los que no son del precepto reformado van a
`actividad_ajena`.

## 5. La traza: de la reforma a la tarea

`trazabilidad` tiene una fila por reforma y se comprueba en cinco pasos:

1. **reforma**: evento de `monitor`/`temporal` con clase de cambio (y cuántos).
2. **impacto**: eventos `tipo: impacto` del grafo para esa identidad, con sus nodos
   (`module:…`, `test:…`, `rule:…`, `adr:…`).
3. **ticket**: el `payload.ticket.id` que el backlog publica para ese precepto.
4. **tarea**: la `payload.tarea.id` que la cola creó para ese precepto.
5. **en cola**: esa tarea está de verdad en un fichero de la cola (`payload.tarea` del directorio del
   flujo o `tasks[]` de `_target/lg_cola/queue.json`). Una tarea declarada y sin fichero se lista en
   `tareas_sin_fichero` y rompe la traza.

La fila es `ok` solo si hay impacto, ticket, tarea y la tarea está en disco. El ticket y la tarea se
enlazan **por identidad**, no por id: el backlog numera `LG19-RIRPF-art-85` y la cola
`LG19-RIRPF_439_2007-art-85-2026:planner:v…`; son convenciones distintas y comparar los ids habría
hecho imposible la traza sin tocar ninguno de los dos módulos.

Estados y códigos:

| `estado` | Cuándo | Salida |
| :--- | :--- | :--- |
| `completo` | seis etapas ejecutadas y **todas** las reformas trazadas hasta una tarea en cola | `0` |
| `incompleto` | falta un módulo | `3` |
| `sin_reforma` | no hay reforma que trazar (sin pares de instantáneas, o instantáneas idénticas) | `3` |
| `sin_trazabilidad` | hay reforma, pero no llega a una tarea en la cola | `3` |
| `fallido` | una etapa revienta o devuelve eventos inválidos | `1` |

En contexto estricto —la integración de la línea— un 3 es un fallo de la puerta, igual que ya lo era
`incompleto`: `sin_trazabilidad` no deja verde un flujo que no cierra.

## 6. El control negativo

Dos instantáneas **idénticas** no producen ningún cambio: `synthetic_events()` devuelve `[]`, el flujo
queda `sin_reforma`, `reforma`/`impacto`/`tickets`/`cambios` valen 0, `trazabilidad` sale vacía y la
CLI sale con 3. La actividad que las etapas generen por su cuenta se cuenta en `actividad_ajena` y no
se suma a ninguna cifra: **un flujo que no traza nada no es un éxito**. Está fijado en
`tests/normative/test_lg_flujo_r2.py::TraceabilityTests::test_control_negativo_sin_reforma` y, con
actividad real de las etapas, en `test_la_actividad_ajena_no_es_un_exito`.

## 7. Cómo se comprueba

```bash
# La línea entera, offline y sin Catala (390 tests en esta máquina)
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"

# La segunda ronda del flujo
python3 -m unittest tests.normative.test_lg_flujo_r2 -v

# El contrato de los seis módulos (sale 3 si falta alguno, 1 si alguno incumple)
python3 scripts/lg_integracion.py contract

# La simulación: diff de dos instantáneas, informe con traza y cola temporal
python3 scripts/lg_integracion.py simulate --json --out /tmp/lg19/simulacion.json
python3 scripts/lg_integracion.py simulate --snapshot-base LIRPF_35_2006_PRE2027_A \
    --snapshot-head LIRPF_35_2006 --json --out /tmp/lg19/lirpf.json

# Un flujo con eventos reales (la evidencia se comprueba contra el MANIFEST)
python3 scripts/lg_integracion.py pipeline --events eventos.json --queue-dir /tmp/cola-lg19
```

Los tests nuevos (`tests/normative/test_lg_flujo_r2.py`, 21 tests) construyen un repo de juguete con
**dos instantáneas de verdad** (art. 24 cambia, el 25 desaparece, el 26 aparece) y módulos de prueba
que encadenan de una etapa a la siguiente; no usan red, ni el corpus salvo la lectura del par
`pre2027` de la LIRPF, ni colas vivas.

## 8. Evidencia ejecutada (2026-12-19, worktree `feat/lg19-r2-flujo`, base `ef1140a1`)

Con los **seis módulos reales**, offline, cola en un directorio temporal limpio y `_target/` como
único estado derivado (≈80 000 eventos por pasada, ≈60 s, ≈2 000 tareas en `_target/lg_cola/queue.json`):

| Ejecución | Reformas | Impacto | Tickets | Tareas de la reforma en cola | `estado` | Salida |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| `simulate` (par por defecto: `CCAA_CATALUNA_PRE2027_A → CCAA_CATALUNA`) | 1 | 21 | 0 | 0 | `sin_trazabilidad` | 3 |
| `simulate --snapshot-base RIRPF_439_2007_PRE2027_A --snapshot-head RIRPF_439_2007` | 4 | 90 | 13 | 3 (art. 85) | `sin_trazabilidad` | 3 |

Lo que dicen esos números, sin adornos:

- **Cataluña, art. 684-2** (el diff entre la instantánea `pre2027` y la versión fijada): la reforma sí
  encuentra impacto —21 nodos reales: `module:Catalonia_scale`, `rule:Catalonia_tax_liability.…`,
  `test:src/ccaa/tests/test_catalonia_scale.catalonia_en.md`…— pero el **backlog no tiene ni un ticket
  de `CCAA_CATALUNA`**. La reforma no llega a trabajo.
- **RIRPF, cuatro preceptos** (art. 101 → aquí art. 109/110/85 y la DT 22.ª, según el diff):
  - **art. 85**: cadena completa. 44 nodos de impacto (`module:Withholdings`, `adr:028`,
    `rule:Differential_deductions.…`), ticket `LG19-RIRPF-art-85`, **3 tareas** de la cola y las tres
    con su fichero en `_target/lg_cola/queue.json`. Fila `ok`.
  - **art. 110**: 1 nodo de impacto y ticket `LG19-RIRPF-art-110`, pero **sin tarea**.
  - **art. 109**: 3 tareas en la cola, pero **sin impacto ni ticket** de su fuente: los tickets de ese
    precepto los publica el backlog con la **instantánea** como norma (`RIRPF_439_2007_PRE2027_A`),
    que comparte `boe_id` con la versión fijada. El backlog inventaría las instantáneas como normas y
    la cola resuelve la fuente por `boe_id`, que es ambiguo entre una versión y su instantánea.
  - **DT 22.ª** (alta): 45 nodos de impacto y **sin ticket** en el inventario.
  Como la reforma son cuatro preceptos y no los cuatro cierran, el flujo queda `sin_trazabilidad`.

**Conclusión de la ronda**: la maquinaria funciona de punta a punta —diff real → impacto real → ticket
→ tarea → fichero en la cola— y lo que impide el verde no es el integrador: es que el inventario del
Planner no cubre los preceptos que la reforma toca, y que el backlog y la cola no coinciden al nombrar
la fuente cuando hay instantáneas. El flujo lo dice en vez de contarlo como éxito.

## 9. Dependencias: lo que no se duplica

Esta ronda **no toca** los seis módulos (`lg_monitor.py`, `lg_temporal.py`, `lg_grafo.py`,
`lg_auditoria.py`, `lg_backlog.py`, `lg_cola.py`), ni `sources/`, ni `src/`, ni la cola viva. Depende
de lo que otros están cerrando en sus ramas y así queda anotado:

| Dependencia | Qué se espera | Qué hace esta rama mientras |
| :--- | :--- | :--- |
| `feat/lg19-r2-contrato` | que la línea cierre la interfaz monitor → grafo (`payload.cambio` canónico en todos los módulos) | normaliza el alias legado en el integrador y lo cuenta; no edita los módulos |
| `scripts/normative_impact.py` (compartido con `lg_monitor.py`) | el índice de preceptos y el diff de instantáneas | lo usa tal cual: no lo reimplementa ni lo modifica |
| `feat/lg19-r2-ci` | la CI y los tiempos de la simulación | no edita `.github/workflows/legalize.yml`; los estados nuevos (`sin_reforma`, `sin_trazabilidad`) salen con 3 y la CI ya trata el 3 como pendiente (fallo en contexto estricto) |
| `feat/lg19-r2-cola` | la cola y sus artefactos | lee `payload.tarea`, `payload.fuente` y `_target/lg_cola/queue.json`; no cambia su contrato |
| `feat/lg19-r2-revision` / `-simplifica` / `-cobertura` / `-auditoria` | sus propios ficheros | no toca `docs/lg_integracion.md` más allá de lo que este cambio de contrato exige, ni sus tests |

## 10. Límites y pendientes

- **La CI de la línea pasará a rojo en contexto estricto** mientras el backlog no cubra los preceptos
  reformados (hoy: `art-684` de Cataluña; `art-109`/`art-85`/`art-110`/`DT 22.ª` del RIRPF). Es el
  comportamiento pedido —una reforma sin tarea no es verde— y hay que decidirlo en la integración: o
  el Planner cubre esos preceptos, o la puerta se ajusta con un ADR.
- **La clave del precepto pierde el subnúmero**: `###### Artículo 684-2.` se indexa como `art-684`
  (`normative_impact.NUMBERED_RE` admite tres dígitos y no el `-2`). El diff y la traza funcionan,
  pero la clave no distingue 684-1 de 684-2, y eso explica parte de los desajustes con el backlog.
  No se corrige aquí: es del módulo compartido y de su rama.
- **El grafo y el backlog siguen expandiendo el corpus entero** en cada pasada (≈80 000 eventos,
  ≈60 s): la traza los filtra, no los evita. Reducir esa carga es de `r2-ci`/`r2-cola`.
- **La traza es de citas**, no de fondo jurídico: que un módulo esté impactado no acredita que su
  Catala implemente el precepto. Eso es la revisión del rol 3 de `AGENTS.md` §2.
- **`simulate` sigue siendo sintético en el sentido de «de prueba»**: las instantáneas son del corpus
  fijado y el diff es real, pero el informe se marca `sintetico: true` y la evidencia se comprueba en
  modo `estructural`. La evidencia verificada (`fijada`) es la de `pipeline --events`.
