# Cola de impacto normativo LG19 (`scripts/lg_cola.py`)

`scripts/lg_cola.py` es el **adaptador** de la línea Legalize LG19 al scheduler de tareas que ya
existe (`scripts/wave2c_scheduler.py`) y al registro normativo versionado
(`scripts/normative_impact.py`). No es un motor nuevo: recibe eventos de los demás módulos
(`lg_auditoria`, `lg_backlog`, `lg_grafo`, `lg_integracion`, `lg_monitor`, `lg_temporal`…), decide
qué evidencia deja de valer, y traduce el impacto a tareas del motor real —Planner, corrección,
revisión jurídica y regresión— sin tocar la cola viva.

Lo que **no** hace: no edita `sources/` ni `src/`, no escribe `docs/COVERAGE.md`, no lanza agentes
y no sustituye la revisión jurídica (`AGENTS.md` §2, rol 3). Un evento bloqueado es una duda para
una persona, no un reintento automático.

## Contrato común de la línea

Cada `scripts/lg_<nombre>.py` expone `run(root: pathlib.Path, events: list[dict]) -> list[dict]`
offline (sin red y sin procesos) y una CLI que imprime JSON. El evento de entrada y el de salida
comparten el mismo sobre de ocho claves; **`null` cuando falta el dato**, nunca un valor inventado:

| Clave | Tipo | Significado |
| :--- | :--- | :--- |
| `kind` | str | Nombre del módulo emisor **sin** `lg_` (`grafo`, `auditoria`, `temporal`…). En la salida es `cola`. |
| `boe_id` | str \| null | Identificador del BOE (`BOE-A-2006-20764`) o `id` del `MANIFEST` (`LIRPF_35_2006`, `CCAA_BIZKAIA`). |
| `article` | str \| null | Precepto: `24`, `art. 24`, `art-24`, `DA 61.ª`, `DF única` → se normaliza a `art-24`, `da-61`, `df-unica`. |
| `tax_year` | int \| null | Ejercicio. Si falta se toma el de la entrada fijada del `MANIFEST`; si tampoco lo hay, el evento se bloquea. |
| `source_commit` | str \| null | Commit de legalize-es o huella fijada de la fuente (`sha256`, `original_sha256` en las forales). |
| `evidence` | list[str] | Pruebas citadas: ruta `sources/…:línea`, fragmento del BOE, URL oficial… |
| `review_required` | bool | El evento pide revisión jurídica antes de tocar código. |
| `payload` | object | Datos libres del módulo; este adaptador reconoce las claves de la tabla siguiente y **conserva** el resto. |

### `payload` de entrada

| Clave | Tipo | Uso |
| :--- | :--- | :--- |
| `targets` | list[str] | Rutas del repo afectadas que el módulo ya conoce (se suman a las del grafo). Deben estar bajo `src/`, `tests/`, `docs/ADR/` o `docs/glossary_proposals/`; `clerk.toml` y los índices que regenera el `merge_worker` bloquean el evento (`ruta_no_valida`). |
| `depends_on` | list[str] | Claves de evidencia de las que depende este evento (`LIRPF_35_2006#art-24`). Si esa evidencia se invalida, esta versión se invalida en cascada. |
| `urls` / `url` | list[str] \| str | Fuentes externas citadas. Cada host se valida contra la lista de dominios oficiales; una URL no oficial bloquea el evento (`fuente_no_oficial`). |
| `apartado`, `cambio`, `ticket`, … | cualquiera | Informativos: viajan en el evento de salida dentro de `payload`, sin efecto en las tareas. |

### `payload` de salida

Una salida por resultado, con `payload.accion` como discriminante:

| `accion` | Cuándo | Claves de `payload` |
| :--- | :--- | :--- |
| `tarea` | Tarea nueva para el scheduler | `tarea` (dict con los campos de `Task`, el mismo JSON que `tasks add --json`), `depende_de`, `dependencias_sin_tarea`, más `origen`, `fuente`, `impacto`, `version`. |
| `sin_cambios` | La tarea ya estaba en la cola (deduplicada) | `motivo`, `tarea_id`. |
| `invalidacion` | Una versión de evidencia deja de valer | `clave`, `version` (la invalidada), `motivo` (`sustituida` \| `dependencia_invalidada`), `por`, y `depende_de`/`via` cuando aplica. |
| `bloqueo` | No se ha creado nada | `motivos` (lista, todos los del evento). |

Todas llevan además `simulado` (bool), `origen` (el `kind` de entrada), `fuente`
(`source_id`, `boe_id`, `source_commit`, `local_path`), `impacto` (`disponible`, `instantanea`,
`motivo`, `modules`, `tests`, `adrs`), `filtros` (qué no se ha creado y por qué) y
`motivo_revision`. El `evidence` de salida es el del evento **más** la evidencia del grafo
(`modulo:… cita art-24 (fichero:línea)`, `test:…`, `adr:…`) y la que declara el propio evento
(`modulo:… cita … (evento)`) cuando no hay instantánea del registro.

El impacto tiene dos fuentes, en este orden: la instantánea de `_target/normative_registry/` y lo
que **declara el evento** (`payload.destino` como `module:<nombre>`, `payload.modules/tests/adrs` y
las rutas `src/**`/`tests/**` de su `evidence`). Sin instantánea el impacto pasa a
`disponible: true` con `motivo: impacto_declarado_en_evento`; sin una cosa ni la otra sigue siendo
`false` con su motivo.

## Qué crea, con deduplicación

Un ticket sintético `LG19-<norma>-<artículo>-<ejercicio>` por evento válido, y cuatro tipos de
tarea con el id `…:<rol>:<version>`:

| Tarea | `role` / `phase` | Prioridad | Estado inicial | `files_owned` |
| :--- | :--- | :--- | :--- | :--- |
| Planner | `planner` / `F0` | `P0` | `READY` | vacío (congela spec; no toca `clerk.toml` ni índices) |
| Revisión jurídica | `auditor` / `F2` | `P1` | `BLOCKED` tras el Planner | su cierre `docs/ticket_reports/<ticket>__auditor.json` |
| Corrección | `coder` / `P4` | `P0` si toca un módulo (`src/`), `P4` si solo documentación | `BLOCKED` tras Planner (+ revisión) | módulos que citan el precepto + `payload.targets` |
| Regresión | `fuzz` / `F3` (`kind: mechanical`) | `P1` | `BLOCKED` tras la corrección | tests que citan el precepto |

La revisión jurídica se crea con `review_required: true` y también cuando el evento **no tiene
destino ejecutable**: sin ficheros que tocar no se inventa una corrección, se escala a revisión
(`payload.filtros` dice por qué, `payload.motivo_revision` da el motivo). La corrección exige
destino y la regresión exige tests citados; lo que se filtra queda contado en `payload.filtros`
(`correccion_sin_destino`, `regresion_sin_destino`, `revision_por_defecto`,
`dependencia_ciclica`). El detalle y la medición están en `docs/lg_cola_r2.md`.

Cada tarea se valida con las puertas reales del scheduler (`scheduler.task_problems`) antes de
escribirse; si una no pasa, el evento se bloquea con `tarea_invalida`. La **deduplicación** es por
id: la versión de una evidencia es `sha256(norma, source_commit, article, tax_year)` (12
caracteres), así que el mismo evento dos veces no duplica tareas —la evidencia de los dos se acumula
en la misma versión— y un commit nuevo **sí** genera trabajo nuevo, que es lo que distingue
«repetido» de «refrescado». La norma entra en la huella desde la segunda ronda: el commit fijado es
el del fichero y no identifica la norma, y sin ella dos normas con el mismo commit y el mismo
número de artículo compartían versión. Los ids no colisionan con los de las oleadas: las ramas van
a `lg19/<ticket>/<rol>/<version>`.

El encargo de cada tarea va en `brief` (el campo que `wave2c_scheduler.build_prompt` inyecta como
`## Encargo`), no en `feedback` (que es el texto de «reintento» y se vacía al relanzar): fuente
fijada, precepto, evidencia recortada con el total dicho y, en la corrección, los ficheros que
puede tocar.

## Registro de evidencias (separado, por versión y dependencias)

`_target/lg_cola/registry.json` (`schema: quod.lg.cola.registry/1`), **fuera** de la cola de tareas:

```json
{
  "schema": "quod.lg.cola.registry/1",
  "evidencias": {
    "LIRPF_35_2006#art-24": {
      "boe_id": "BOE-A-2006-20764",
      "source_id": "LIRPF_35_2006",
      "article": "art-24",
      "tax_year": 2026,
      "versions": [
        {
          "version": "v1a2b3c4d5e6f",
          "source_commit": "688dc2066620c95c604b1d2673bcc8e1b8c5386b",
          "tax_year": 2026,
          "kind": "grafo",
          "estado": "invalidada",
          "evidencia": ["sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1234 art. 24"],
          "depende_de": [],
          "instantanea": "2026-12-19",
          "creado": "2026-12-19T16:00:00Z",
          "tareas": ["LG19-LIRPF_35_2006-art-24-2026:planner:v1a2b3c4d5e6f"],
          "invalidada_por": {"clave": "LIRPF_35_2006#art-24", "version": "v9f8e…", "source_commit": "…"},
          "motivo_invalidacion": "sustituida"
        }
      ]
    }
  }
}
```

- **Nada se borra**: una versión pasada queda `invalidada` con su `invalidada_por` y su motivo.
- `estado`: `vigente` | `pendiente_revision` (`review_required`) | `invalidada`.
- **Cascada**: si una versión declara `depends_on` de otra clave y esa clave se sustituye, la
  versión dependiente pasa a `invalidada` con `motivo_invalidacion: dependencia_invalidada`,
  `invalidada_por.clave` de la clave origen y `via` cuando el encadenado es indirecto.
- La escritura es atómica (temporal + `os.replace`, `normative_impact.write_json`) y **solo** se
  produce si el registro cambió: una tanda bloqueada no deja artefactos.

## Modo simulación y cola temporal

`run(root, events)` es **simulación por defecto**: calcula el registro, construye y valida las
tareas, deduplica contra la cola de destino en lectura y **no escribe nada** (ni el registro ni un
`.lock`). Escribir exige `apply=True` / `--apply`, y solo en las rutas propias:

| Ruta | Por defecto |
| :--- | :--- |
| Cola de tareas | `_target/lg_cola/queue.json` (interfaz real: `scheduler.TaskStore`) |
| Registro de evidencias | `_target/lg_cola/registry.json` |

Cualquier ruta de escritura que apunte a la cola viva (`_target/wave_state_dev.json`,
`_target/wave_2c_dev.json`, `_target/wave_state_status.json`, `_target/wave2c_queue_state.json`,
`_target/wave_state_pool.json`) o que se llame como una de ellas se rechaza con error (código 2).
Para probar en una cola temporal se usa una raíz temporal (`run(root_temporal, …)`) o un nombre
propio dentro de `_target/lg_cola/` con `--queue`/`--registry`.

## CLI

```bash
# Simulación sobre eventos de un fichero (JSON, lista, objeto suelto o JSONL):
python3 scripts/lg_cola.py run --events eventos.json
python3 scripts/lg_cola.py run --events a.json b.jsonl --format text

# Escritura en la cola y el registro propios:
python3 scripts/lg_cola.py run --events eventos.json --apply

# Estado de la cola y del registro (JSON o texto):
python3 scripts/lg_cola.py status
python3 scripts/lg_cola.py status --format text

# Auditoría de calidad de la cola (causas, duplicados, evidencia, muestreo; solo lee):
python3 scripts/lg_cola.py audit --sample 3
python3 scripts/lg_cola.py audit --format text
```

`run` acepta además `--root`, `--queue`, `--registry`, `--impact-snapshot <etiqueta>` y
`--impact-registry <directorio>`. `--events -` (por defecto) lee la entrada estándar. `audit`
acepta `--root`, `--queue`, `--registry`, `--sample` (tareas por estrato; `0` no muestrea) y
`--format`; su método y sus cifras están en `docs/lg_cola_r2.md`.

| Código | Significado |
| :---: | :--- |
| 0 | Todo validado: hay tareas planificadas o nada que hacer. |
| 1 | Algún evento quedó bloqueado (incertidumbre); el JSON dice por qué. |
| 2 | Argumentos, ruta de escritura o JSON de entrada no válidos. |

## Bloqueo ante incertidumbre

Un evento con cualquiera de estos motivos **no** crea tareas ni toca el registro:

| Motivo | Qué falta |
| :--- | :--- |
| `evento_invalido`, `kind_invalido`, `payload_invalido` | El sobre no es un objeto, el módulo no tiene nombre válido o `payload` no es objeto. |
| `fuente_sin_identificar` | No hay `boe_id`. |
| `fuente_no_fijada` | `boe_id` no está en `sources/MANIFEST.json`. |
| `fuente_ausente` | La fuente fijada no declara `local_path` o el fichero no existe. |
| `commit_no_fijado` | `source_commit` no es el commit ni la huella fijada de esa norma. |
| `tax_year_divergente` / `tax_year_desconocido` | El ejercicio no casa con el fijado o no se puede determinar. |
| `articulo_no_interpretable` | El artículo no se puede normalizar (ordinal en palabras, cita múltiple). |
| `precepto_no_indexado` | La instantánea del registro tiene índice y no contiene ese precepto. |
| `sin_evidencia` / `evidencia_invalida` | El evento no cita ninguna prueba. |
| `fuente_no_oficial` | Una URL citada no es de un dominio oficial. |
| `ruta_no_valida` | `payload.targets` se sale del repo o pisa un fichero que regenera el `merge_worker`. |
| `dependencia_invalida` | `payload.depends_on` no son claves `NORMA#art-N`. |
| `eventos_en_conflicto` | Dos eventos del lote fijan commits distintos para la misma clave. |
| `tarea_invalida` | La tarea no pasa `scheduler.task_problems`. |

Dominios oficiales admitidos (por sufijo, subdominios incluidos): `boe.es`, `agenciatributaria.es`,
`agenciatributaria.gob.es`, `pap.hacienda.gob.es`, las diputaciones forales (`bizkaia.eus`,
`gipuzkoa.eus`, `araba.eus`, `euskadi.eus`) y los boletines autonómicos de la lista
`OFFICIAL_HOSTS` del módulo. Añadir un dominio es una decisión de fuente, no una comodidad: va en
ese tuple con su commit.

## Grafo de impacto

El impacto (`modules`, `tests`, `adrs`) sale de la última instantánea de
`_target/normative_registry/snapshots/*.json` (`python3 scripts/normative_impact.py build --label
<fecha>`), o de la que fije `--impact-snapshot`. Son los nodos `article:<norma>#<precepto>` con
aristas `cita` (→ `module:`/`rule:`/`test:`) y `documenta` (ADR), **traducidos por el `use_for`**
del registro: el grafo resuelve cada cita a la redacción vigente del ejercicio, así que un cambio en
el art. 24 del fichero principal de la LIRPF aparece enlazado bajo su instantánea `pre2027`. Sin esa
traducción el informe diría que la reforma no toca ningún módulo, que es falso. Por eso un evento
puede citar el commit de la instantánea (`source_commit`): cualquier huella fijada de esa norma y
ejercicio vale, sea la de la entrada principal o la de su instantánea. Sin instantáneas el adaptador
**no falla**: `impacto.disponible: false` con su motivo (`sin_registro_normativo`,
`instantanea_no_cargable`, `registro_ilegible`) y las tareas se crean solo con lo que declare el
evento. El grafo es de **citas**, no de semántica: que un módulo cite el art. 24 no demuestra que lo
implemente, y por eso la corrección lleva su `files_owned` con la evidencia `fichero:línea`.

## Límites conocidos

- **No lanza agentes.** Las tareas son válidas para el motor (`Task`, `TaskStore`,
  `task_problems`) y deduplican con su interfaz, pero el arranque (`tasks run`) sigue siendo del
  scheduler de oleadas y sus prompts salen del backlog de `docs/wave*_backlog/`. Lanzar esta cola
  exige el despacho de la línea LG19 (`lg_integracion`); no se ha inventado un runner paralelo.
- La cola y el registro viven en `_target/` (estado derivado, en `.gitignore`); no se commitean y
  no se enganchan a `check_repo.py`.
- No se valida el SHA-256 del fichero de la fuente en cada evento: se valida el **pin** del
  `MANIFEST` (`commit`/`sha256`/`original_sha256`) y la existencia del fichero. La huella del texto
  la comprueba `normative_impact verify` y `check_repo.py`.
- El adaptador trabaja a nivel de **precepto**: `art. 24.2` se registra como `art-24`. El apartado,
  si importa, va en `payload.apartado` y en la evidencia.
- Una cita múltiple (`arts. 51, 53 y 54`) no se reparte en silencio: se bloquea. Cada módulo emite
  un evento por precepto.
- La cascada de invalidación sigue las dependencias **declaradas** (`payload.depends_on`), no todas
  las que el grafo permitiría inferir: atribuir dependencias por parecido es exactamente lo que
  `docs/NORMATIVE_IMPACT.md` prohíbe.

## Tests

```bash
python3 tests/normative/test_lg_cola.py        # 32 tests, sin red, sin Catala y sin agentes
python3 tests/normative/test_lg_cola_r2.py     # 19 tests de la segunda ronda (filtros, auditoría)
pytest tests/normative/                        # también con pytest
```

Construyen un repo mínimo en un directorio temporal (`sources/MANIFEST.json` con una norma estatal
fijada y una foral sin encabezados, módulo, test y ADR que citan el art. 24, e instantánea del
registro) y fijan: el contrato de ocho claves, la simulación sin escrituras, las cuatro tareas y sus
dependencias, la idempotencia y la deduplicación, la traducción `use_for` de la instantánea, la
invalidación por sustitución y en cascada, los
motivos de bloqueo de la tabla, la fuente foral por su huella original, el rechazo de la cola viva y
los códigos de salida de la CLI.

Los de la segunda ronda usan un repo con **dos normas fijadas al mismo commit** (el caso que
colisionaba en la versión) y fijan: la versión por norma, los filtros de destino, el impacto
declarado por el evento, el encargo en `brief`, las dependencias entre evidencias, el guardián de
ciclos, la prioridad por impacto y el muestreo estratificado reproducible de `audit`. Dos
aserciones de la primera ronda cambiaron de valor con la segunda (un evento sin destino ya no crea
corrección ni regresión); el motivo y la medición están en `docs/lg_cola_r2.md`.
