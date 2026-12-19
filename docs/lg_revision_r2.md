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
| Sobre `ef1140a1` (worktree desacoplado) | `Ran 28 tests`, **23 OK / 5 FAIL** |
| Sobre `feat/lg19-r2-revision` (integrada) | `Ran 28 tests`, **28 OK** |

Los cinco que fallan en la base son exactamente lo que la ronda tenía que cerrar, y están agrupados
en `ReformaAImpactoTestCase` a propósito:

1. `test_la_reforma_del_monitor_produce_impacto_en_el_grafo` (H1)
2. `test_el_impacto_es_transitivo_y_no_solo_la_cita_directa` (H1, misma causa)
3. `test_el_integrador_lee_las_dos_formas_de_retorno` (H3)
4. `test_la_reforma_produce_la_tarea_correcta_en_la_cola` (H8)
5. `test_con_destino_declarado_la_correccion_si_se_encola` (H8, control inverso)

Los 23 que pasan en la base son los invariantes que **no** pueden romperse al cerrar los cinco: el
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

C2 es el único cambio de código propio de la integración. Se aplicó después de comprobar con
`git diff --stat` de cada rama contra la base que ninguna tocaba `scripts/lg_integracion.py`.

## 6. Límites y pendientes

Lo que **no** queda resuelto, con el motivo:

1. **H2, la cifra `impacto`.** Distinguir «impacto real» de «eventos de `grafo`» cambia el
   significado de una clave publicada del informe (`quod.lg19.integracion/1`). Merece su propio
   cambio con su versión de esquema, no un retoque del integrador en una ronda de revisión.
2. **H5, los dos grafos.** Unificar `lg_grafo` y `normative_impact` es una decisión de la línea. La
   recomendación es que el flujo pase el impacto de `lg_grafo` a `lg_cola` por el argumento que ya
   existe (`impact_snapshot`), en vez de que la cola lea un registro distinto.
3. **H6, la evidencia del monitor.** Unificar la forma (ruta primero, prosa detrás) es un cambio de
   `lg_monitor`, que es de otro agente de la ronda.
4. **La separación coder/oracle** de `AGENTS.md` §2 sigue sin ejecutarse en la línea: la cola crea
   `planner`, `auditor`, `coder` y `fuzz` por ticket, no un par coder/oracle ciego. Es coherencia con
   la política vigente, no un defecto de esta ronda.
