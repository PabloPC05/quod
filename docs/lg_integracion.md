# Línea LG19 — integración de extremo a extremo (reforma → impacto → tickets)

`scripts/lg_integracion.py` es el integrador de la línea Legalize LG19: comprueba el contrato de los
seis módulos de la línea, los encadena en el orden Reforma → Impacto → Tickets, valida sus
evidencias y deja los tickets en una **cola temporal**. No reimplementa ninguno de los seis módulos
y no toca `sources/`, `src/` ni `main`.

| Módulo | Etapa | Qué aporta al flujo |
| :--- | :--- | :--- |
| `scripts/lg_monitor.py` | `monitor` | detecta la reforma publicada frente al `MANIFEST` |
| `scripts/lg_temporal.py` | `temporal` | fija la vigencia por ejercicio y fecha de conocimiento |
| `scripts/lg_grafo.py` | `grafo` | impacto artículo → módulo/test/ADR |
| `scripts/lg_auditoria.py` | `auditoria` | revisión de texto literal y evidencias del corpus |
| `scripts/lg_backlog.py` | `backlog` | convierte el impacto en peticiones de ticket |
| `scripts/lg_cola.py` | `cola` | adapta el impacto a tareas del scheduler en una cola propia |

`integracion` no es una etapa más: es el `kind` del evento de cierre que emite la función `run()` de
este script, con el informe del flujo en su `payload`.

## 1. El contrato común

Todo `scripts/lg_<nombre>.py` de la línea cumple dos cosas.

### `run(root, events) -> list[dict]`, offline

```python
def run(root: pathlib.Path, events: list[dict]) -> list[dict]:
    """Recibe la historia acumulada y devuelve eventos del contrato."""
```

- **Offline**: no lee la red y no necesita `clerk` ni Catala. (`lg_monitor.py` puede descargar del
  repositorio de legalize-es cuando se le pide; en el flujo corre en su modo local, y su import de
  `urllib` se informa como aviso.)
- **Determinista**: la misma entrada da la misma salida; la fecha de hoy no entra en el cálculo.
- **Sin efectos fuera de lo suyo**: `sources/`, `src/` y `docs/` no se tocan. La cola del flujo se
  anuncia por `QUOD_LG19_QUEUE_DIR`; la etapa `cola`, además, solo escribe en su directorio propio
  (`_target/lg_cola/`) y nunca en una cola viva.
- **Sin mutar la entrada**: el integrador entrega a cada etapa una **copia** de la historia y compara
  antes/después. Si un módulo añade o vacía en el sitio, se informa (`muta_entrada`) y aun así la
  historia del flujo queda intacta.

**Dos lecturas del retorno, las dos aceptadas.** Unos módulos devuelven solo sus eventos (`monitor`,
`temporal`, `cola`) y otros devuelven la lista que reciben con los suyos añadidos (`auditoria`). El
contrato no elige por ellos: si la salida **empieza por la entrada tal cual**, el integrador
incorpora solo la cola (lo añadido) y lo deja dicho; si no, incorpora todo. Sin esa regla, un módulo
acumulador duplicaría la historia en cada etapa y las cifras del informe mentirían.

### CLI que imprime sus eventos en JSON

Los seis módulos se escribieron en paralelo y **no comparten CLI**: `monitor` exige subcomando
(`scan`), `temporal` imprime un documento con `events`, `auditoria` audita el repo con `--json` y
`cola` responde en `run --format json`. El contrato no finge una forma única: exige que **una** de
las formas documentadas devuelva los eventos del contrato, y el informe publica cuál funciona
(`cli` en el JSON de `contract`).

| Etapa | Formas que se prueban, en orden |
| :--- | :--- |
| `monitor` | `--root {root} scan --no-write --all` |
| `temporal` | `--root {root} --events {events}` |
| `cola` | `run --root {root} --events {events} --format json` |
| cualquiera | `--root {root} --events {events} --json`, `--root {root} --events {events}`, `--root {root} --json` |

`{events}` es un fichero temporal con **un evento válido** (el primero de la semilla sintética), no
una lista vacía: una CLI que solo sabe impactar un cambio real no demuestra nada con cero eventos
—`grafo` sale con «sin cambios que impactar»— y el contrato se convertiría en un falso negativo. La
salida puede ser un **array** de eventos o un **documento** con `events`/`eventos`; en los dos casos
se validan los ocho campos de cada evento. Los logs de arranque antes del JSON se toleran (se busca
el último array JSON de la salida) y el código 1 se acepta si la salida es válida, porque un módulo
puede usarlo como aviso propio (`cola`: «algún evento bloqueado»).

## 2. El evento

```json
{
  "kind": "monitor",
  "boe_id": "BOE-A-2006-20764",
  "article": "art-24",
  "tax_year": 2026,
  "source_commit": "688dc2066620c95c604b1d2673bcc8e1b8c5386b",
  "evidence": ["sources/lirpf_35_2006/2026/BOE-A-2006-20764.md#art-24", "commit:688dc20…"],
  "review_required": false,
  "payload": {"tipo": "reforma_publicada"}
}
```

| Campo | Tipo | Regla que comprueba el integrador |
| :--- | :--- | :--- |
| `kind` | `str` | el nombre del módulo sin `lg_`; `integracion` solo aparece en el cierre |
| `boe_id` | `str` o `null` | si viene, cadena no vacía; la forma de boletín (`BOE-A-2006-20764`, `BOCM-m-2010-90068`) solo se avisa |
| `article` | `str` o `null` | precepto (`art-24`, `da-61`); `null` si el cambio es de fichero entero |
| `tax_year` | `int` o `null` | entero entre 1900 y 2100, nunca una cadena ni un booleano; `null` si no aplica |
| `source_commit` | `str` o `null` | SHA-1 de 40 hex en minúsculas; `null` si no se conoce |
| `evidence` | `list[str]` | lista de cadenas no vacías; vacía se avisa (`sin_evidencia`) y se cuenta |
| `review_required` | `bool` | **no** admite `null`: es una decisión, no un dato que falte |
| `payload` | `object` | lo que necesite cada módulo (ver §3) |

Reglas de honestidad:

1. Un dato que falta va a `null`. No se rellena con `0`, `""`, `"desconocido"` ni con la fecha de hoy.
2. Un evento sin evidencia se acepta, pero **se avisa y se cuenta**; el informe dice cuántos son.
3. Un campo de más no rompe el contrato (`campo_desconocido`, aviso), para que un módulo lleve
   contexto propio sin renegociar el esquema.
4. Una etapa que devuelve eventos inválidos deja el flujo en `fallido`: no se descartan en silencio.
5. Los avisos se recortan a 20 por etapa (con «… y N más»): el informe no es una pared de 194 líneas
   iguales, y el recorte se dice.

## 3. `payload` de cada etapa

`payload` es del módulo que lo emite; el integrador solo reserva claves y no lo interpreta. Lo que
está reservado y documentado:

| Etapa | Claves | Contenido |
| :--- | :--- | :--- |
| `monitor` | `code`, `key`, `detail`, `sintetico`, `tipo`, `titulo`, `cambio`, `precepto`, `source_id` | la detección (`integridad`, `baseline`, `catalogo`, `candidato`, `cobertura`…); en las semillas: `sintetico: true`, la clase de cambio que da el diff, el precepto y su fuente |
| `temporal` | `lagunas`, `vigencia`, `ejercicio`, `fecha_de_conocimiento`, `version` | la vigencia que el texto sostiene; `null`/laguna cuando no la sostiene |
| `grafo` | `modules`, `tests`, `adrs`, `modo`, `confianza`, `evidencia` | el impacto con su evidencia y cómo se atribuyó cada vínculo |
| `auditoria` | `tipo`, `clase`, `severidad`, `detalle`, `valores`, `modulo` | `resumen`, `cobertura` y cada hallazgo con su clase y severidad |
| `backlog` | `ticket`, `origen`, `edge_classes`, `boundary_thresholds` | la petición de ticket derivada del impacto |
| `cola` | `accion`, `simulado`, `origen`, `fuente`, `impacto`, `version`, `tarea`, `motivos` | `tarea`, `sin_cambios`, `invalidacion` o `bloqueo`, con la tarea serializada |
| `integracion` | `schema`, `estado`, `resumen`, `etapas`, `pendientes`, `queue_dir`, `tickets_en_cola` | el informe del flujo (ver §4) |

**La clase de cambio es `payload.cambio`.** `lg_grafo.run` filtra por
`payload.cambio in {alta, modificacion, baja}`; un evento de reforma sin esa clave no genera impacto,
por mucho que traiga `boe_id` y `article`. `payload.change` es el alias legado que publica
`lg_monitor.py`: el integrador lee las dos claves y **normaliza la canónica** en la historia que pasa a
la etapa siguiente, sin borrar el alias y contándolo en `contrato_cambio.alias_normalizados`; si las
dos traen valores distintos, manda la canónica y la discrepancia se informa. Así la interfaz
monitor → grafo queda cerrada en el integrador sin editar ningún módulo (ver
[la segunda ronda](lg_flujo_r2.md) §2).

**El `article` de una semilla lleva la fuente delante** (`LIRPF_35_2006#art-24`) porque es como
`lg_grafo` direcciona un precepto. Con la clave pelada, el impacto es el de todos los `art-24` de todas
las normas: ≈37 000 eventos que no son de esta reforma.

Ninguna de esas claves es obligatoria para el flujo: cada módulo pone lo suyo. Lo que el flujo sí
exige es que lo que se declara encolado **se pueda ver en disco**: el integrador inspecciona las
rutas que cada etapa declara en `STAGE_ARTIFACTS` (hoy `_target/lg_cola/queue.json` y
`_target/lg_cola/registry.json`) y cuenta las tareas.

## 4. El flujo

Cada etapa recibe la historia acumulada —la semilla más lo que han devuelto las anteriores— y su
aporte se añade a la historia. Las tres cifras del cierre:

| Cifra | Cuenta los eventos de |
| :--- | :--- |
| **reforma** | `monitor` y `temporal` (la semilla incluida, informada aparte en `semilla`) |
| **impacto** | `grafo` |
| **tickets** | `backlog` y `cola` |
| **revisión** | eventos con `review_required: true` |

Estados posibles del flujo:

| `estado` | Cuándo | Salida de la CLI |
| :--- | :--- | :--- |
| `completo` | las seis etapas se ejecutaron, ninguna devolvió errores y **todas** las reformas llegan a una tarea en la cola | `0` |
| `incompleto` | falta un módulo, pero lo que hay se ejecutó | `3` |
| `sin_reforma` | no hay reforma que trazar (sin pares de instantáneas o instantáneas idénticas) | `3` |
| `sin_trazabilidad` | hay reforma, pero no llega a una tarea del backlog en la cola | `3` |
| `fallido` | una etapa revienta o devuelve eventos que no cumplen el contrato | `1` |

`sin_reforma` y `sin_trazabilidad` salen con 3 a propósito: un flujo que no traza nada, o que traza a
medias, no es un éxito. En contexto estricto (la integración de la línea) el 3 es un fallo de la
puerta.

### La traza

Cada reforma —una por (fuente, precepto)— tiene que llegar a un evento de impacto del grafo, a un
ticket del backlog y a una tarea de la cola **que exista en disco**. `trazabilidad.filas` lo detalla y
`solo los eventos que de verdad son de la reforma cuentan`: la cobertura del monitor, las lagunas del
temporal, la revisión del auditor, el resto del grafo de citas y el inventario del backlog para otros
preceptos se cuentan en `resumen.actividad_ajena`. Detalles y evidencia ejecutada en
[la segunda ronda](lg_flujo_r2.md) §4, §5 y §8.

Y las etapas, vistas por separado: `ejecutada`, `ausente` (no hay fichero o no expone `run`),
`fallo` (`run` lanzó), `salida_invalida` (devolvió algo que no es `list[dict]` válida) y
`no_ejecutada` (no se llegó a ella porque una anterior falló). Un flujo `incompleto` **no** es un
éxito parcial: el 3 lo dice y el informe lista en `pendientes` lo que no corrió.

### Activación de la escritura

Las etapas que simulan por defecto declaran `apply` en su `run` (`lg_cola.run(root, events, *,
apply=False, …)`). El flujo respeta la firma del contrato y añade **solo** lo que la firma ya
declara: `apply=True` cuando existe. Así el flujo deja tickets de verdad en la cola temporal sin
cambiar el comportamiento de quien llame a `run(root, events)` a secas.

## 5. Evidencias

`evidence` es una lista de cadenas y cada una tiene que poder atribuirse a algo. Gramática:

| Forma | Significado | `fijada` | `estructural` |
| :--- | :--- | :--- | :--- |
| `sources/<ruta>[#<precepto>]` | fuente de `sources/` | el fichero existe **y** su `local_path` está en `sources/MANIFEST.json` | `forma_ok` |
| `commit:<40 hex>` | commit de origen | es el `commit` de alguna entrada del `MANIFEST` | `forma_ok` |
| `boe:BOE-…` | norma por identificador | el `boe_id` está en el `MANIFEST` | `forma_ok` |
| `sha256:<64 hex>` | huella de un fichero fijado | la huella está en el `MANIFEST` | `forma_ok` |
| `src/…`, `docs/…`, `tests/…`, `scripts/…` | ruta del repo | el fichero existe | `forma_ok` |
| cualquier otra cosa | prosa, URL, recuerdo | `sin_esquema`: no verifica | `sin_esquema` |

Una ruta admite `:<línea>` al final y puede llevar **prosa detrás** (`src/…md:3 sección «Tests
(Coder)»`, como las escribe `lg_auditoria.py`): se toma el primer token como ruta. Estados posibles
de una evidencia: `ok`, `forma_ok`, `sin_esquema`, `ruta_ausente`, `ruta_ilegible` (el sistema de
ficheros no puede ni comprobarla), `fuente_no_fijada`, `commit_no_fijado`, `commit_invalido`,
`boe_no_fijado`, `sha256_no_fijado`. Solo `ok` (modo `fijada`) y `forma_ok` (modo
`estructural`) cuentan como verificadas; el resto se lista con su motivo y marca el evento como
pendiente de revisión.

`estructural` es el modo de la **simulación sintética**: comprueba la forma y el informe dice que
**no** se ha comprobado contra el `MANIFEST`. `fijada` es el modo de un flujo con eventos reales.

## 6. La cola es un directorio temporal

- La cola del flujo se anuncia por `QUOD_LG19_QUEUE_DIR`; sin `--queue-dir` es un `mkdtemp()` por
  ejecución y el informe publica la ruta. Nada persiste entre ejecuciones.
- `--queue-dir` se acepta, pero se rechaza si cae dentro de `sources/` o `src/`.
- `cola_ficheros` lista los ficheros **reales** del directorio del flujo.
- `cola_artefactos` lista los ficheros que la etapa `cola` declara (`_target/lg_cola/queue.json` y
  `registry.json`) con su recuento de tareas. Es estado derivado, ya ignorado por git.
- **Ninguna tarea real se activa**: no hay cron, ni systemd, ni servicio, ni scheduler. La cola es un
  directorio para probar el flujo; `lg_cola.py` se niega a escribir en las colas vivas y su
  `TaskStore` no lanza nada.

## 7. Comandos

```bash
# 1. Contrato de los seis módulos. Sale 0 si están y cumplen, 3 si falta alguno, 1 si alguno incumple.
python3 scripts/lg_integracion.py contract
python3 scripts/lg_integracion.py contract --json --out _target/lg19/contrato.json
python3 scripts/lg_integracion.py contract --no-cli        # sin lanzar la CLI de cada módulo

# 2. Simulación offline: el diff de dos instantáneas del corpus fijado (sin red ni eventos a mano).
python3 scripts/lg_integracion.py simulate --tax-year 2026
python3 scripts/lg_integracion.py simulate --json --out _target/lg19/simulacion.json
python3 scripts/lg_integracion.py simulate --json --max-events 0     # el JSON con todos los eventos
#    con un par concreto de instantáneas del MANIFEST:
python3 scripts/lg_integracion.py simulate --snapshot-base LIRPF_35_2006_PRE2027_A \
    --snapshot-head LIRPF_35_2006 --json

# 3. Flujo de extremo a extremo con eventos reales.
python3 scripts/lg_integracion.py pipeline --events eventos.json --queue-dir /tmp/cola-lg19
python3 scripts/lg_integracion.py pipeline --events eventos.json --strict   # evidencia obligatoria

# 4. Evidencias de una lista de eventos.
python3 scripts/lg_integracion.py evidence --events eventos.json
python3 scripts/lg_integracion.py evidence --events eventos.json --mode estructural

# 5. Cobertura e impacto de un flujo ya ejecutado (o de una lista de eventos).
python3 scripts/lg_integracion.py report --report _target/lg19/simulacion.json
python3 scripts/lg_integracion.py report --events eventos.json --json
```

`--events -` (o sin `--events` en `evidence` y `report`) lee la lista de la entrada estándar. Un
fichero de eventos puede ser la lista o un objeto `{"events": [...]}`.

Códigos de salida: `0` correcto; `1` contrato incumplido, etapa fallida o hallazgo de evidencia con
`--strict`; `2` error de uso (JSON inválido, `--events` ausente, par de instantáneas inexistente, cola
dentro de `sources/` o `src/`); `3` pendiente (falta un módulo, una etapa no se ejecutó, no hay
reforma que trazar o la reforma no llega a una tarea en la cola).

### Informe

`--json` da el informe completo (`schema: quod.lg19.integracion/1`) con `estado`, `etapas`,
`resumen`, `impacto`, `cobertura`, `trazabilidad`, `contrato_cambio`, `origen_cambios`, `evidencia`,
`cola_ficheros`, `cola_artefactos`, `pendientes` y `eventos`. La lista de `eventos` se recorta a `--max-events` (2000 por defecto) y el recorte se
declara en `eventos_truncados` / `eventos_incluidos` / `eventos_totales`: **las cifras se calculan
sobre la historia completa antes del recorte**, así que truncar el JSON no cambia ningún número y
solo evita publicar cien megas. Sin `--json` sale un Markdown con las secciones:

1. **Etapas** — estado, entrada, salida, segundos y el motivo de cada etapa no ejecutada.
2. **Impacto posible** — por norma, precepto y ejercicio: etapas que lo tocan, eventos, si pide
   revisión y si su evidencia verifica. Es impacto de **citas**: sale de lo que devuelve `grafo` y
   no acredita que el módulo implemente el precepto.
3. **Cobertura por etapa** — módulo presente, contrato, eventos, normas, preceptos y revisiones.
4. **Evidencias** — modo, estados y cada hallazgo con su motivo.
5. **Cola temporal** — los ficheros del directorio del flujo y los artefactos declarados, con tareas.
6. **Trazabilidad reforma → impacto → ticket → tarea** — una fila por reforma, con sus nodos de
   impacto, su ticket, su tarea y si la tarea está en la cola.
7. **Pendientes** — lo que no se ejecutó y por qué.

## 8. Cómo se integraron las seis ramas

La línea se publica en seis ramas
(`origin/feat/lg19-{monitor,temporal,grafo,backlog,auditoria,cola}`) y este integrador las incorpora
**solo a la rama de integración**, con `git fetch` y `git merge --no-ff`; no se toca `main`, ni las
fuentes, ni otros trabajos. El orden de fusión es el del flujo
(`monitor → temporal → grafo → auditoria → backlog → cola`), y después se corren los tests de cada
módulo, el contrato y la simulación sobre el resultado.

Estado de la rama de integración: las seis ramas están fusionadas con `--no-ff` y, sobre el
resultado, el contrato sale `correcto`, `simulate` sale `completo` y el flujo deja las tareas en la
cola temporal. La incorporación se verifica SHA a SHA con
`git merge-base --is-ancestor origin/feat/lg19-<módulo> HEAD` y comparando el segundo padre de cada
`merge` con el tip remoto: si una rama se mueve después, el padre ya no coincide y se ve. Ningún
módulo se sustituye por otro: lo que falta se lista como pendiente. Incompatibilidades encontradas y cómo se resolvieron, todas en el integrador y sin
tocar el comportamiento que cada módulo declara en sus tests:

| Incompatibilidad | Resolución |
| :--- | :--- |
| `lg_auditoria.run` devuelve la lista recibida con sus eventos añadidos (y la muta) | `new_events()` toma solo lo añadido; cada etapa recibe una copia y la mutación se informa |
| `lg_monitor.py`, `lg_temporal.py`, `lg_auditoria.py` y `lg_cola.py` tienen CLI distintas | tabla de invocaciones por etapa; un documento con `events` es una salida válida |
| `lg_cola.run` simula por defecto | el flujo activa `apply=True` porque la firma lo declara |
| `lg_cola.py` solo escribe en `_target/lg_cola/` | se inspeccionan esos artefactos (`cola_artefactos`) en vez de suponer que la cola está donde el flujo la anunció |
| identificadores de boletín que no son del BOE (`BOCM-…`) | la comprobación de forma deja de ser exclusiva del BOE |
| 194 avisos idénticos en un módulo grande | recorte por etapa con «… y N más» |
| `lg_grafo.py` exige `payload.cambio` y un `--root` **antes** del subcomando `impacto` | forma de invocación propia (`--root {root} impacto --events {events}`) y semillas con `cambio`; la interfaz monitor → grafo queda documentada como límite |
| `lg_cola.py` sale 1 cuando bloquea algún evento | la sonda acepta 0 y 1 si la salida es un array de eventos válidos |
| `lg_auditoria.py` escribe la evidencia como `ruta:línea prosa` | se parsea el primer token y la prosa se tolera |
| un `run` que solo simula (`cola`) deja la cola vacía | `apply=True` por firma + inspección de `_target/lg_cola/queue.json` |
| el corpus real produce ≈79.000 eventos en una pasada | recorte de eventos publicados; la clasificación de evidencias se cachea por cadena |

Lo que no se hizo nunca: relajar una comprobación del integrador, borrar un caso ni dar por bueno un
evento sin evidencia para que el flujo salga verde.

## 9. CI aislada

`.github/workflows/legalize.yml` corre solo esta línea, con `permissions: contents: read` (sin
permisos de escritura en el repositorio), sin Nix, sin Catala, sin secretos y sin programación. Se
dispara con cambios en `scripts/lg_*.py`, `tests/normative/test_lg_*.py`, `docs/lg_*.md`, el ADR de
la línea y el propio workflow, en `push` (a `main` y a `feat/lg19-*`), en `pull_request` y a mano.

Pasos:

1. **Suite completa de la línea**: `python3 -m unittest discover -s tests/normative -p
   "test_lg_*.py"` — los seis módulos y el integrador (369 tests). Un test de un módulo no se puede
   quedar sin correr por el filtro.
2. **Alcance del cambio**: `git diff origin/<base>...HEAD` solo puede tocar ficheros de la línea
   (`scripts/lg_*.py`, `tests/normative/test_lg_*.py`, `docs/lg_*.md`, el ADR 056 y este workflow).
   Cualquier otro fichero —`sources/`, `src/`, `clerk.toml`, el `ci.yml` compartido— es «código
   inesperado» y el job falla.
3. **Contrato**: `lg_integracion.py contract`. El 1 (módulo que incumple) falla siempre; el 3
   (módulo ausente) falla en contexto estricto y solo avisa en una rama de módulo.
4. **Flujo**: `lg_integracion.py simulate`. En contexto estricto, un 3 (`incompleto`, `sin_reforma` o
   `sin_trazabilidad`) es un fallo; y si termina `completo`, exige tareas de verdad en la cola
   temporal («completo y sin tickets» tampoco es verde).
5. **El flujo no ha tocado el repositorio**: `git status --porcelain` tiene que quedar vacío. La
   línea escribe solo en `_target/` (derivado, ignorado por git) y nunca en la cola viva.

**Contexto estricto** (`STRICT`): integración final (`push` a `feat/lg19-integracion`), `push` a
`main`, `pull_request` contra `main` y `workflow_dispatch`. Ahí faltar un módulo **no** deja verde
un flujo parcial: el job falla. En una rama de módulo (`feat/lg19-<módulo>`) faltar los otros cinco
es lo esperable y se anuncia como aviso; ese verde no acredita la línea, el de la integración sí.

Los informes se publican como artefacto del job. Nada de eso escribe en el repositorio, y el job no
toca la cola viva: `lg_cola.py` se niega a escribir fuera de `_target/lg_cola/`.

## 10. Límites conocidos

- **No valida el fondo jurídico.** Comprueba forma, contrato y trazabilidad de la evidencia; que un
  evento salga limpio no acredita que el precepto esté bien transcrito. Eso es la revisión del rol 3
  de `AGENTS.md` §2.
- **El impacto es de citas.** Sale de `lg_grafo.py`; el informe lo llama «impacto posible» y da la
  evidencia para que lo juzgue un humano.
- **Un módulo corre en el proceso del integrador.** Que no llame a la red no se puede impedir desde
  aquí: los imports de red se detectan de forma estática y se informan como aviso (`lg_monitor.py`
  importa `urllib` para su modo de descarga, que el flujo no usa).
- **La cola no es una cola de producción.** Es un directorio temporal para probar el flujo; no hay
  tareas programadas y no se activa nada.
- **`simulate` no inventa la reforma, pero es de prueba.** Las semillas salen del diff de dos
  instantáneas del corpus fijado (`snapshot_of`/`historical_of` en el `MANIFEST`) y el informe se
  marca `sintetico: true`; la evidencia se comprueba en modo `estructural`. La evidencia verificada
  (`fijada`) es la de `pipeline --events`.
- **El flujo con los módulos reales es pesado**: el grafo expande el corpus entero (≈37 000 eventos de
  impacto), el auditor añade ≈900 y la cola traduce cada uno a varias tareas; una pasada completa son
  ≈79 000 eventos, ≈75 s y ≈400 MB de RSS en esta máquina, con ≈2 000 tareas en la cola. Es una
  pasada de auditoría, no un test unitario.
- **La interfaz monitor → grafo se cierra aquí, no en los módulos** (ver §3): el integrador normaliza
  el alias `change` a `cambio`; si la línea la cierra en sus ramas, esta normalización queda como red
  de seguridad.
- **Una reforma sin ticket no es verde.** Con el corpus de hoy la simulación termina
  `sin_trazabilidad` porque el inventario del Planner no cubre los preceptos reformados (`art-684` de
  Cataluña, `art-109`/`art-85`/`art-110`/DT 22.ª del RIRPF). La evidencia está en
  [la segunda ronda](lg_flujo_r2.md) §8.
- **La traza depende de que la cola cree la tarea en esa pasada**: si la tarea ya estaba en
  `_target/lg_cola/queue.json`, `lg_cola` responde `sin_cambios` y no restata la tarea, así que la
  traza no puede verla. Los tests y la evidencia usan una cola temporal limpia.

## Tests

```bash
python3 tests/normative/test_lg_integracion.py       # 84 tests: contrato, flujo, evidencia y cola, sin red ni Catala
python3 tests/normative/test_lg_flujo_r2.py         # 21 tests: instantáneas, traza, control negativo y alias
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"   # la línea entera: 390 tests
```

Los tests de este script construyen un repo mínimo (`sources/MANIFEST.json`, una fuente fijada, un
ADR) y escriben sus propios `scripts/lg_<kind>.py` de mentira, así que fijan la orquestación y no el
contenido de los módulos reales: contrato (firma, retorno, no mutación, eventos, CLI), las cuatro
formas de romper una etapa, las dos lecturas del retorno, la cadena Reforma → Impacto → Tickets con
su cola en disco, la clasificación de evidencias con sus motivos, el informe de cobertura e impacto y
los códigos de salida de la CLI.
