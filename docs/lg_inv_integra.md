# Línea INV19 — inventario por precepto y apartado hasta tareas

`scripts/lg_inv_integra.py` es el integrador de la línea INV19: comprueba el contrato de los once
componentes de la ronda, los encadena sobre el corpus fijado de `sources/` y proyecta el inventario a
tareas del Planner y a tareas de T3 **simuladas**. No reimplementa ningún componente, no toca
`sources/`, `src/` ni `main` y no activa nada: no se crea ningún hilo de T3 y no se escribe en
ninguna cola viva.

| Componente | Qué aporta al flujo |
| :--- | :--- |
| `xml` | deja la fuente fijada en la forma estructurada que consume el resto de la línea |
| `extrae` | saca el texto del precepto y de sus apartados, con su ancla verificable |
| `inventario` | una fila por precepto y apartado: qué hay que modelar y dónde está |
| `vigencia` | ata cada fila al ejercicio, a la instantánea y a su fecha de efectos |
| `remisiones` | citas y remisiones entre preceptos, sin contarlas como impacto resuelto |
| `clasifica` | qué clase de precepto es cada fila (umbral, mínimo, escala, exención, …) |
| `scopes` | a qué `scope` de Catala corresponde cada fila del inventario |
| `spec` | la spec congelada que el Planner necesita para un ticket |
| `faltantes` | lo que el corpus declara y el repositorio no cubre todavía |
| `scheduler` | convierte el inventario en tareas ordenadas, sin activar ninguna |
| `adversarial` | casos negativos: lo que tiene que romperse para que el flujo no mienta |

`integracion` no es una etapa más: es el `payload.stage` del evento de cierre que emite la función
`run()` de este script, con el informe del flujo en su `payload.data`.

## 1. El contrato común

Todo componente de la línea es un `scripts/<componente>.py` (también se aceptan
`scripts/lg_inv_<componente>.py` y `scripts/inv19_<componente>.py`) que cumple dos cosas.

### `run(root, events) -> list[dict]`, offline

```python
def run(root: pathlib.Path, events: list[dict]) -> list[dict]:
    """Recibe la historia acumulada y devuelve eventos del contrato."""
```

- **Offline**: no lee la red y no necesita `clerk` ni Catala.
- **Determinista**: la misma entrada da la misma salida; la fecha de hoy no entra en el cálculo.
- **Sin efectos fuera de lo suyo**: no escribe en `sources/` ni en `src/`, y no toca una cola viva.
- **Sin mutar la entrada**: el integrador entrega una **copia** y compara antes/después; si un
  componente muta su argumento se informa (`muta la lista que recibe`) y, además, la cola que añade
  se mide siempre contra la instantánea **previa** a la llamada, así que la mutación no puede
  disfrazar sus propios eventos de «entrada».

### El evento

La línea publicó —como LG19— **un `kind` por componente** (`inv_vigencia`, `inv_inventario`, …) y
reserva `inv_integra` para las semillas y para el evento de cierre del integrador. El formato es el
mismo en todos: ocho claves de LG19 y un `payload` con `source_id` y `unit_path`. El integrador no
impone un `kind` único; exige que el evento sea de la línea y lee la etapa de su `kind` (con
`payload.stage` como respaldo, que es lo que usan semilla y cierre).

| Campo | Contenido |
| :--- | :--- |
| `kind` | `inv_<componente>` del componente que lo publica; `inv_integra` en semillas y cierre |
| `boe_id` | identificador del boletín (`BOE-A-2006-20764`) o `null` |
| `article` | identificador completo del precepto (`art-24`) o `null` |
| `tax_year` | ejercicio (`2026`) o `null` |
| `source_commit` | SHA-1 de 40 hex del que sale el texto, o `null` |
| `evidence` | rutas y anclas verificables (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:974`, `sha256:…`, `commit:…`) |
| `review_required` | `true` si el evento no se puede dar por bueno sin una persona |
| `payload.source_id` | `id` de la norma en `sources/MANIFEST.json` (`LIRPF_35_2006`) |
| `payload.unit_path` | lista de apartados y letras (`["1", "a"]`); **vacía** si el evento es del artículo entero |
| `payload.stage` | opcional; solo lo usan las semillas (`semilla`) y el cierre (`integracion`) |
| `payload.data` | los datos propios del componente; el integrador no los interpreta ni los inventa |

Reglas que se comprueban de verdad (no son adorno):

- un `payload.unit_path` que no es lista de cadenas no vacías es **error**;
- un `unit_path` no vacío sin `article` es **error**: un apartado sin precepto no es inventariable.
  La única excepción es un **bloqueo** (`payload.accion: bloqueo`), que no inventaría nada y puede
  declarar la unidad que no supo leer: entonces la referencia original viaja en
  `payload.unidad_original` y el evento queda en **aviso** (`unidad_sin_articulo_en_bloqueo`). Sin
  esa referencia el bloqueo es **error** (`bloqueo_sin_rastro`): un «no» que no dice a qué se
  refiere no se puede seguir. Un bloqueo sin `evidence` ni `unidad_original` tampoco pasa
  (`bloqueo_sin_evidencia`);
- un `unit_path` con una forma que no parece un apartado o una letra es **aviso**, no error: el
  criterio de forma no puede tirar un precepto real;
- `review_required` tiene que ser `bool` (ni `null` ni `"sí"`);
- `source_commit` tiene que ser un SHA-1 de 40 hex en minúsculas o `null`;
- `payload.source_id` es obligatorio: una cadena del `MANIFEST` **o `null`** con aviso («sin fuente
  demostrada»), porque un evento bloqueado que declara no tener versión no es un evento roto.

## 2. Las semillas salen del `MANIFEST`

La primera etapa no adivina el corpus: el integrador lee `sources/MANIFEST.json` y emite un evento
semilla por norma, con `payload.stage` = `semilla`, su `local_path`, su `sha256`, su `commit` y su
`tax_year`. Si el fichero no está en disco, falta el `sha256` o falta el `commit`, la semilla queda
con `review_required: true` y la evidencia dice **por qué** (`falta:sources/…`): «no hay fichero» no
se confunde con «no hay preceptos».

El `sha256` del `MANIFEST` **no se cree: se comprueba** con los bytes del fichero. Si no casa, la
semilla queda con `review_required: true`, `payload.fingerprint.huella_rota: true`, el `sha256`
declarado junto al calculado y la evidencia `sha256_roto:<norma>:<declarado>!=<calculado>`. Con una
huella rota el flujo queda **`incompleto`** (`pendiente` `huella_rota:<norma>`) y el piloto no cierra:
`comprobaciones.semillas_con_huella_rota > 0` apaga `sin_falso_verde`. El corpus no se toca ni se
reescribe el `MANIFEST`: se publica qué norma no cuadra y con qué dos huellas.

Un `MANIFEST.json` ausente o ilegible no es un flujo vacío: `simulate`/`inventory`/`pilot` fallan con
error de uso (código 2) y el informe lo dice.

## 3. Dos lecturas del retorno, las dos aceptadas

Unos componentes devuelven solo sus eventos y otros devuelven la lista que reciben con los suyos
añadidos. Si la salida **empieza por la entrada tal cual**, el integrador incorpora solo la cola (lo
añadido, `lectura: "acumulada"`); si no, incorpora todo (`lectura: "propia"`). Sin esa regla, un
acumulador duplicaría la historia en cada etapa y las cifras del inventario mentirían.

## 4. Deduplicación

La misma pasada dos veces no puede duplicar el inventario: un evento idéntico a otro ya presente
(misma huella canónica, con las claves ordenadas) no se incorpora y se cuenta como `duplicados` en la
etapa. Es lo que verifica la **doble pasada** del piloto y lo que separa «el flujo es idempotente» de
«el flujo vuelve a contar lo mismo».

Además, cada etapa recibe **solo lo que existe antes de ella**: ni sus propios hallazgos ni los de
las etapas que van detrás. Sin ese corte, la segunda pasada del piloto realimentaba el flujo con su
propia salida —la etapa `scheduler` volvía a leer sus `tarea`/`bloqueo` como unidades y la
`adversarial` se auditaba a sí misma— y la historia crecía en cada vuelta (medido: de 7 893 a
18 510 eventos). Con el corte, la segunda pasada da la misma huella y ni un evento nuevo.

## 5. Contrato: qué se comprueba y con qué severidad

`python3 scripts/lg_inv_integra.py contract` recorre los once componentes y, para cada uno:

1. existe (`scripts/<componente>.py`, `lg_inv_<componente>.py` o `inv19_<componente>.py`);
2. importa sin reventar;
3. expone `run` con dos parámetros posicionales (`root`, `events`);
4. no muta la lista que recibe;
5. devuelve `list[dict]` y **cada evento añadido pasa el contrato**;
6. si declara `EVENT_KIND`/`KIND`, tiene que ser `inv_integra`;
7. `--help` responde 0 (la CLI es del componente; el integrador no impone una forma única);
8. los imports de red se detectan de forma estática y se informan como **aviso** (no se pueden
   impedir desde aquí: el componente corre en el proceso del integrador).

Severidades: un componente **ausente** es `pendiente`; uno **presente que incumple** es
`incumplen`. La salida es `0` si están los once y cumplen, `1` si alguno incumple y `3` si falta
alguno. **El 3 es «no hemos terminado», no «está bien».**

## 6. El flujo

`run_pipeline` encadena las once etapas en el orden de la tabla sobre la historia acumulada:

| Estado | Cuándo | Salida de `simulate`/`inventory` |
| :--- | :--- | :--- |
| `completo` | las once presentes y `ok` | `0` |
| `incompleto` | falta alguna etapa | `3` (`1` con `--strict`) |
| `fallido` | una etapa revienta, devuelve algo que no es lista o eventos inválidos | `1` |

Una etapa que no añade eventos con la entrada que recibe es `ok` con **aviso**: puede ser legítimo
(no hay nada nuevo que decir), pero el informe no lo confunde con haber inventariado.

El resumen publica `normas`, `preceptos`, `apartados`, `eventos`, `revision` (eventos con
`review_required`), `por_etapa` y una `huella` SHA-256 canónica de la historia: es lo que se compara
entre pasadas. La etapa de cada evento se lee de su `kind`; el `payload.stage` de las semillas y del
cierre es la única excepción.

El inventario son las filas de las etapas `inventario` y `faltantes` (por su `kind`), una por
(norma, precepto, ruta de apartado). Una fila sin `source_id` demostrado se conserva y se proyecta
con `review_required`: el hueco también es un ticket.

## 6-bis. El procesamiento por lotes (`--batch-size` / `--lote-normas`)

El flujo directo arrastra la historia entera en una lista. Con el corpus completo eso no cabe: medido
sobre **8 de las 44 normas** de `sources/`, el flujo directo pasaba de 2 GiB (2 089 MB y el corte de
la guardia a los 28 s) antes de la corrección de huellas y, ya corregido, gastaba 1 400 MB donde el
modo por lotes gasta 916 MB. Con 44 normas la historia del flujo directo serían cientos de miles de
eventos vivos a la vez.

El modo por lotes recorre **el mismo corpus**, en el mismo orden de etapas y con las mismas reglas,
pero pide a cada etapa solo la ventana de un lote de normas:

| Pieza | Qué hace |
| :--- | :--- |
| `planificar_lotes` | agrupa las normas en lotes de ≤ `batch_size`, en orden de aparición y **sin partir una norma** entre dos lotes (sus dos versiones viajan juntas) |
| `AlmacenEventos` | la historia consolidada, **en disco**: un fichero JSONL por lote, y en memoria solo las huellas ya vistas (SHA-256 de 32 B) y los recuentos |
| ventana de un lote | lo que la etapa ve en ese lote: sus semillas (solo en la primera etapa) y su rebanada de lo anterior a la etapa. Después de cada lote se suelta la ventana y se llama a `gc.collect()` |
| lote común | los eventos que no se pueden atribuir a una norma se procesan igual, en su propia ventana: lo que no tiene norma no se pierde |
| fase de cruce | `remisiones` se ejecuta **una sola vez** sobre el índice consolidado, así que las aristas entre normas de lotes distintos se resuelven contra el corpus entero |

```bash
# Las 44 normas con lotes de 2 (el defecto), bajo la guardia externa de RSS:
python3 scripts/lg_inv_guard.py validate --limite-mb 2048 --batch-size 4
# El mismo corpus con lotes de 2 (menos pico, más ventanas) desde la CLI del integrador:
python3 scripts/lg_inv_integra.py pilot --all-sources --lote-normas 2 --json
# El flujo directo de siempre, explícito:
python3 scripts/lg_inv_integra.py simulate --sin-lotes --json
```

`--batch-size` y `--lote-normas` son el mismo parámetro; `--sin-lotes` pide el flujo directo. Un
tamaño de lote `0` o negativo es **error de uso** (salida `2`): un lote vacío no recorre ninguna
norma. El alcance no cambia: el modo por lotes recorre todas las normas del corpus y declara
`alcance: "corpus"`; `--max-events` sigue declarando `subconjunto` y nunca acredita el corpus.

**Remisiones entre lotes.** Con lotes de una norma, toda arista entre dos normas cruza de lote. El
informe publica `lotes.cruce` con `aristas`, `entre_leyes`, `entre_lotes` y `sin_lote`: las aristas
se leen del índice consolidado y `sin_lote` cuenta las que tienen un extremo fuera del plan, que es
el único agujero posible de esa fase. Sobre la referencia de cuatro normas que se remiten entre sí
(`IP_19_1991`, `ITSGF_38_2022`, `ISD_29_1987`, `LEY_16_1985_PATRIMONIO_HISTORICO`), las aristas son
las mismas que en el flujo directo y las 6 que cruzan de ley cruzan también de lote.

**Equivalencia con la referencia pequeña** (lo que fija `tests/normative/test_lg_inv_lotes.py`,
comparando el flujo directo con lotes de 1 y de 2):

| Qué se compara | Resultado |
| :--- | :--- |
| filas del inventario (norma, precepto, apartado, evidencia, etapas, resolución) | **idénticas** |
| remisiones entre leyes (aristas, ordenadas) | **idénticas** |
| tareas del Planner y tareas de T3 simuladas (`enviada`/`simulado`) | **idénticas** |
| `resumen.normas`, `preceptos`, `apartados` | idénticos |
| segunda pasada sobre la propia salida | `0` eventos nuevos, misma huella |
| dos ejecuciones por lotes | misma huella y mismo reparto por lote |

**Lo que no promete.** Algunas etapas deciden mirando **su ventana**, no la unidad: `adversarial`
compara afirmaciones de la ventana, `scheduler` detecta unidades en conflicto dentro del lote y
`scopes` resume lo que ve. Por eso `resumen.huella` de un flujo por lotes no coincide con la del
flujo directo —produce más hallazgos por ventana—, y tampoco coinciden `resumen.evidencia.prosa` ni
`resumen.sin_atribucion`, que cuentan esos hallazgos. Lo que sí es equivalente es lo que la ronda
promete: inventario, remisiones, Planner y T3. La doble pasada del piloto compara sus propias cifras
entre pasadas, que es donde la idempotencia se mide.

**Coste medido** (misma máquina, guardia externa de 2 048 MB, 8 de las 44 normas):

| Modo | Pico de RSS | Segundos | Eventos |
| :--- | ---: | ---: | ---: |
| directo (`--sin-lotes`) | 1 400 MB | 19 | 148 649 |
| lotes de 1 | 782 MB | 31 | 178 649 |
| lotes de 2 (defecto) | 812 MB | 27 | 178 613 |
| lotes de 4 | 916 MB | 38 | 178 595 |

Las ventanas pequeñas no solo gastan menos: `adversarial` —la etapa que manda en el pico, con casi
1 GB de coste propio— tarda menos con ventanas de dos normas que con ventanas de cuatro.

El volcado vive en `_target/inv19/lotes/paso-XXXX/` (derivado e ignorado por git) y se borra al
cerrar el informe: no queda corpus en disco entre pasadas.

## 7. El piloto reproducible

`python3 scripts/lg_inv_integra.py pilot` hace tres pasadas del flujo sobre el corpus fijado y
publica el informe en `_target/inv19/piloto.json` (más `inventario.json`, `planner.json` y
`t3_simulado.json` en el mismo directorio).

**El piloto va acotado por defecto, y lo dice.** `extrae` recorre el corpus entero en cada llamada y
emite unos 38 890 eventos; por eso el piloto usa una sola versión
(`IRPF_SOURCES = ("LIRPF_35_2006",)`) y `--max-seeds` (defecto 1) como tope declarado. Recorrer las
44 normas se pide con `--all-sources`, y desde el §6-bis se puede hacer con memoria acotada:
`--batch-size` reparte las normas en lotes y la historia vive en disco, así que el pico es el del
lote más caro. La guardia externa (`lg_inv_guard.py validate`) es quien comprueba que el árbol
entero cabe en el tope de la ronda.

1. **Pasada 1**: semillas del `MANIFEST` → eventos.
2. **Pasada 2**: semillas = los eventos de la pasada 1. Mide **idempotencia**: la huella no cambia y
   no aparece ni una fila nueva (`nuevas_en_segunda: 0`, `duplicados: 0`).
3. **Repetición** de la pasada 1: mide **determinismo** (misma huella).

**Proyección a tareas.** Solo si el flujo está `completo`:

- `planner_tasks`: una tarea por fila del inventario (norma, precepto y apartado), con `PT-INV19-NNNN`,
  la evidencia de la fila y `estado: "listo_para_planner"` — o `"pendiente_revision"` si la fila pide
  revisión;
- `t3_tasks`: tareas de T3 **simuladas** (`T3-INV19-NNNN`), con `estado: "no_enviada"` y
  `destino: "simulado"`. Ninguna sale del informe.

Un flujo `incompleto` o `fallido` **no se proyecta a tareas**: el informe deja `planner.tareas: 0` y
`t3.tareas: 0` con su motivo. Un inventario a medias no se presenta como una cola de trabajo.

**Coste medido en esta máquina.** Cada etapa barre el corpus entero por llamada y ese barrido es el
suelo aunque se acote la entrada: `extrae` 2,2 s y 38 890 eventos; `inventario` 17 s y 15 792;
`vigencia` 7,5 s y 15 792; `remisiones` 32 s y 24 207; `scopes` 41 s y 3 119; `spec` 17 s y 8 359. Con eso, una pasada del flujo ronda los 10 minutos y la
memoria la manda la historia acumulada, no el código del integrador.

**Límites de consumo.** Las pruebas caras llevan tope duro de memoria y se miden en secuencia, no en
paralelo:

```bash
# Una pasada acotada: 20 eventos por etapa, tope duro de 3 GiB, RSS por etapa en el informe.
ulimit -v 3145728
python3 scripts/lg_inv_integra.py simulate --max-events 20 --max-rss-mb 3072 --json
```

`--max-rss-mb` fija `RLIMIT_AS` en el proceso (defecto 3072 MB): un flujo que se salga muere con
`MemoryError` en la etapa y el informe la marca `fallido`, no se lleva la máquina por delante. Donde
la plataforma no admite ese recurso (macOS rechaza `RLIMIT_AS`, y también `RLIMIT_DATA`, con
«current limit exceeds maximum limit») se prueba el siguiente recurso de `LIMIT_RESOURCES` y **nunca
se pide más que el máximo duro** del sistema. Si no hay ninguno, el informe lo dice en
`tope_memoria` (`{"pedido_mb": 2048, "aplicado": false, "aviso": "…"}`) en vez de suponer que hay
tope: la ejecución sigue, el RSS se sigue midiendo con `rss_max_mb` (`getrusage` fuera de Linux) y
quien lance la prueba pone el tope externo que la plataforma sí admita. Un tope que la máquina no
sabe poner no puede convertirse en error de uso: dejaba la línea inservible fuera de Linux.
`--max-events N` acota cada etapa a N eventos de entrada y N de salida, cuenta lo descartado en
`descartados`, publica `alcance: "subconjunto"` y **sale 3** (o 1 con `--strict`): un subconjunto
mide consumo, no acredita el corpus. Cada etapa publica además su `rss_mb`, y el informe, el
`rss_max_mb` del flujo.

Medición secuencial de referencia (`--max-events 20`, una sola vez, con `ulimit -v 3145728`): 1:53 de
pared, 543 MB de RSS máximo, las once etapas `ok`, 143 eventos y el recorte contado etapa a etapa
(`extrae` descarta 38 809, `remisiones` 24 238, `inventario` 15 773).

**Corrección de memoria.** `digest` sumaba el SHA-256 de cada evento y unía el corpus entero en una
cadena; ahora suma los hashes en un entero de 256 bits, sin materializar la historia. La historia
tampoco se copia en profundidad por etapa: se copia la lista y cada evento por encima, y `run` —la
frontera pública— sigue copiando en profundidad lo que le llega, así que el llamador no ve
mutaciones. Medido en la misma máquina: antes, 12,0 GB a los 5:58 de la segunda pasada; después,
6,47 GB a los 3:26. El piloto completo no termina aquí: se ha trasladado a la máquina de pruebas
(Luffy), y este árbol deja las pruebas y la puerta en verde, no un piloto a medias presentado como
bueno.

**Evidencia y resolución.** El informe no se queda en el recuento de eventos: publica
`resumen.evidencia` con las cuatro cestas de migas (`fijada`, `manifest`, `estructurada`, `prosa`),
`resumen.identificadores_irresolubles`, `resumen.sin_atribucion`, y `resolucion` con las filas
resolubles, irresolubles, con y sin ancla, versiones legítimas, colisiones no explicadas y tareas
listas frente a pendientes. `bloqueos` enumera, con su cifra, lo que impide que una fila llegue al
Planner. Nada de eso se descarta: se publica para que el rol 3 lo juzgue.

**Caso negativo.** El piloto construye un directorio temporal con dos componentes de mentira —uno que
muta la entrada y devuelve eventos sin contrato, otro correcto— y comprueba que la puerta **no** los
da por buenos: `negativo.detectado` tiene que ser `true`. La comprobación es independiente de los once
componentes reales, así que sigue valiendo cuando la línea esté completa y cuando no.

`pilot` sale `0` solo si el flujo está completo, hay inventario y tareas, la doble pasada es estable y
determinista y el caso negativo se detecta; `1` si el flujo falla o no cierra; `3` si falta algún
componente. Nunca convierte un 3 en un 0: el verde de una rama de componente no acredita la línea.

## 8. La CI de la línea

`.github/workflows/inv19.yml` es la CI aislada y de solo lectura (`contents: read`): no levanta Nix,
no compila Catala, no corre el fuzzing y no toca `sources/` ni `src/`.

| Paso | Qué acredita |
| :--- | :--- |
| Suite `test_lg_inv_*.py` y `test_inv_*.py` | la línea se prueba sin red ni Catala |
| `lg_ci_r2.py scope --line inv19` | el cambio solo toca ficheros de la línea |
| `lg_inv_integra.py contract` | los componentes presentes cumplen el contrato |
| `lg_inv_integra.py pilot` + invariantes | el inventario llega a tareas, sin enviar T3, con doble pasada y caso negativo |
| `git status --porcelain` | el piloto no ha tocado el repositorio |

**El alcance lo decide una sola lista.** `scripts/lg_ci_r2.py` (de la revisión LG19) acepta `--line
lg19|inv19`: la misma puerta, dos familias. La lista de INV19 acepta `scripts/lg_inv_*.py`,
`scripts/inv_*.py`, `tests/normative/test_lg_inv_*.py`, `tests/normative/test_inv_*.py`,
`docs/lg_inv_*.md`, `docs/inv19_*.md`, su ADR y este workflow, más tres ficheros compartidos con su
motivo escrito al lado: `scripts/lg_ci_r2.py` (la puerta), `scripts/normative_impact.py` (artículos
compuestos como `art-684-2`, que `extrae` necesita) y `scripts/check_repo.py` (excluir los
`lg_inv_*` de las etapas de LG19 sin tocar la puerta de LG19). La excepción es de ruta, no de
contenido: el resto de esos ficheros sigue siendo compartido y lo revisa la CI de `ci.yml`. Las familias de una línea se rechazan
en la otra **antes** de mirar la lista blanca: `docs/lg_*.md` no ampara `docs/lg_inv_*.md`, y
`scripts/lg_inv_integra.py` no entra en un cambio de LG19.

**La base de la ronda es `feat/lg19-r2-revision`.** El diff del paso de alcance se mide contra esa
punta —la revisión LG19 que la línea integra antes de empezar—, así que la herencia de LG19 no
aparece como cambio ajeno. Si la referencia no existe en el clon, cae a `main` y lo dice.

**Contexto estricto (`STRICT`)**: `main`, **cualquier PR**, `workflow_dispatch` y la integración
(`feat/inv19-integra`). Ahí faltar un componente, no cerrar el piloto, una doble pasada inestable o
una sola tarea de T3 enviada **rompen el job**. En una rama de componente
(`feat/inv19-<componente>`) faltar los demás es lo esperable y se anuncia como aviso.

El piloto no se declara verde por su propio `ok`: las invariantes se comprueban en el workflow
(`enviadas == 0`, `estable`, `determinista`, `negativo.detectado`, y si el flujo está `completo` tiene
que haber filas y tareas). Un informe sin esas claves no acredita nada.

## 9. Dónde se guarda

Nada versionado. Los informes del piloto van a `_target/inv19/` (derivado e ignorado por git) y
cualquier otro informe, al `--out` que se le pida. `sources/`, `src/`, `docs/`, `clerk.toml` y las
colas vivas no se tocan; el workflow lo comprueba con `git status --porcelain`.

## 10. Límites conocidos

- **No valida el fondo jurídico.** Comprueba forma, contrato, deduplicación y trazabilidad de la
  evidencia; que un precepto salga inventariado no acredita que esté bien transcrito ni bien
  clasificado. Eso es la revisión del rol 3 de `AGENTS.md` §2.
- **El contrato es de forma, no de contenido.** Un componente que devuelve eventos válidos y vacíos
  pasa el contrato; el aviso «no añade eventos» lo dice, pero no lo convierte en un fallo.
- **Los componentes corren en el proceso del integrador.** La pureza no se puede imponer desde aquí:
  se detecta la mutación de la entrada, no una escritura en disco. Los imports de red se informan.
- **La proyección a tareas es del integrador, no de los componentes.** `planner_tasks`/`t3_tasks`
  derivan del inventario y son deterministas; no sustituyen a la cola real de LG19 ni la tocan.
- **El T3 es simulado.** No hay hilo, ni token, ni envío: `estado: "no_enviada"` es el dato que lo
  dice y el workflow falla si alguna vez dijera lo contrario.
- **La doble pasada mide idempotencia y determinismo**, no completitud: un componente mudo produce las
  mismas cifras dos veces y eso no lo hace correcto. Por eso el «completo» del piloto exige además
  inventario con filas, tareas del Planner, tareas de T3 y ninguna fila sin ancla
  (`comprobaciones.sin_falso_verde`): cero tareas no es un verde.
- **El piloto depende del corpus fijado.** Si el `MANIFEST` no tiene sus ficheros, las semillas piden
  revisión y el informe lo publica; el piloto no rellena el hueco con datos sintéticos.
- **El piloto real va con una semilla y no con las 44 normas.** Medido en esta máquina: dos semillas
  no terminaron (67 min, 5,7 GB, SIGTERM) porque cada componente barre el corpus por llamada y
  `extrae` emite ~38 890 eventos por semilla. El barrido completo queda pendiente de una máquina con
  más memoria o de componentes que acepten un subconjunto.
- **Los eventos sin `payload.source_id` quedan bloqueados, no adivinados.** `remisiones` publicaba
  4 485 eventos con `source_id` nulo (hallazgo 7 del adversario): eran citas de ficheros que no son
  normas fijadas y afirmaban la unidad citada. Corregido en su rama: esas citas ya no afirman unidad
  (0 `payload_sin_source_id` medidos, sin hallazgos nuevos) y el precepto citado sigue en
  `payload.clave`/`payload.apartado`. El integrador no cambia de criterio: una fila sin norma sigue
  siendo `resoluble: False`, la clave `payload.source_id` ausente sigue invalidando la etapa y
  `sin_atribucion` sigue contando los eventos que de verdad no tienen norma (4 568), que es lo que
  un revisor necesita ver.
- **El piloto completo queda pendiente de Luffy.** En esta máquina no se relanza: el árbol integrado,
  las pruebas y la puerta estática quedan verdes, y el informe del piloto (`_target/inv19/piloto.json`)
  se genera allí. Los resultados anteriores se conservan en `/tmp/inv19/` (sondas, suite, `check_repo`
  y las dos medidas de memoria), no en el repositorio.
- **La evidencia en prosa no se convierte en ancla.** Se clasifica y se cuenta (`prosa`), y se añade
  el ancla del `MANIFEST` cuando la fuente está fijada; una miga ilegible sigue siendo ilegible y el
  informe lo dice en vez de inventar una línea.

## 11. Los siete hallazgos de `docs/lg_inv_adversarial.md`

El informe adversario cierra con siete defectos. El integrador no los tapa: cada uno se resuelve,
se declara legítimo con su motivo, o queda bloqueado y contado. Las ramas evaluadas son las que
entraron en la integración (`xml e80080a6`, `extrae 2437e01c`, `inventario 9cea415d`,
`vigencia e9cafd82`, `remisiones 322d6c71`, `clasifica 63b7e7e7`, `scopes 7ea26778`, `spec d90a6247`,
`faltantes 8380ca2a`, `scheduler e51c79e5`, `adversarial 6d4baa54`).

| # | Hallazgo | Qué hace el integrador | Estado |
| -: | :--- | :--- | :--- |
| 1 | `inventario` `colision_commit` (16) | `version_conflicts` agrupa por precepto y apartado: dos `source_id` con commits distintos y ancla cada uno es **versión legítima** (main `688dc206…` y foto `pre2027` `dd330ae0614f…`); un mismo `source_id` con dos commits, o una versión sin ancla, es error y tumba el piloto | legítimo, con la colisión real distinguida |
| 2 | `remisiones` `article` `dd-?` (6 084) y `unit_path ["3","ª"]` (58) | `dd-?` no se reduce a una clave: la fila queda `resoluble: False` y `pendiente_revision`. `["3","ª"]` se une a `3.ª` con `normalize_unit_path` y se declara en `payload.derivado.unit_path = "ordinal"` | bloqueado el irresoluble, corregido el ordinal |
| 3 | `scopes`/`spec` sin `boe_id` (13/129) | `normalize_event` lo completa desde `sources/MANIFEST.json` y deja `payload.derivado.boe_id = "MANIFEST"`; no se inventa un boletín | corregido por derivación declarada |
| 4 | `extrae`/`scopes` `unit_path` inválido | `extrae` publica eventos estructurales sin `article` ni `unit_path`: aviso `unit_path_ausente` y no entran al inventario. `scopes` usa el ordinal partido, que se une | corregido donde se puede, avisado donde no |
| 5 | `vigencia` (92) y `xml` (26) sin `fichero:línea` | `classify_evidence` las cuenta como `estructurada` (`boe:`, `commit:`) o `prosa`; se añade el ancla `sources/MANIFEST.json:<línea>` de la fuente fijada | publicado y anclado, no borrado |
| 6 | Evidencia mayoritaria sin `fichero:línea` en seis componentes | mismo tratamiento, con las cifras por cesta en `resumen.evidencia` y una línea en `bloqueos` | publicado; corregirlo es de cada componente |
| 7 | Discrepancias de contrato (`payload_sin_source_id` 4 485 en `remisiones`) | `source_id` nulo → fila `resoluble: False`, contada en `sin_atribucion`. La clave `payload.source_id` **ausente** sigue siendo error de contrato que invalida la etapa: no se ha debilitado la puerta | **corregido en el origen** por `remisiones`: una referencia de un fichero que no es norma fijada ya no afirma unidad (`article: null`, `unit_path: []`) y el precepto citado queda en `payload.clave`/`payload.apartado`. Medido: 4 492 → 0 `payload_sin_source_id` y 0 hallazgos nuevos; `sin_atribucion` sigue en 4 568, que son los eventos sin norma |

Lo que el integrador **no** hace con estos hallazgos: no cambia la severidad para que el piloto salga
verde, no rellena identificadores que nadie puede resolver, no borra evidencia en prosa y no convierte
una versión en otra. Un defecto de un componente sigue siendo suyo; aquí solo se hace visible, se
ancla si el `MANIFEST` lo demuestra y se impide que llegue al Planner como si estuviera listo.

## Tests

```bash
python3 tests/normative/test_lg_inv_integra.py                     # integrador: contrato, flujo, piloto y alcance
python3 -m unittest discover -s tests/normative -p "test_lg_inv_*.py"
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"  # la línea LG19 entera, sin cambios
```

Los tests del integrador construyen un repo mínimo (`sources/MANIFEST.json` y una fuente fijada) y
escriben sus propios componentes de mentira, así que fijan la orquestación y no el contenido de los
once componentes reales: contrato (firma, retorno, no mutación, eventos, CLI), las formas de romper
una etapa, las dos lecturas del retorno, la deduplicación, la proyección a tareas, el piloto con su
caso negativo y su doble pasada, y el alcance de las dos líneas.
