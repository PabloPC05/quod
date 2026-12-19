# Remisiones entre leyes y dependencias por unidad (`scripts/lg_inv_remisiones.py`, línea INV19)

`scripts/lg_inv_remisiones.py` es el módulo de **remisiones** de la línea INV19. No extrae nada por
su cuenta: consume [`scripts/lg_grafo.py`](lg_grafo.md) (`load_corpus`, `construir_grafo`,
`calcular_impacto`, `apartado_en_texto`) y cambia de grano. `lg_grafo` habla de preceptos
(`NORMA#art-24.1`); aquí la unidad es el **apartado y la letra**, y el grafo se recompone sobre las
mismas aristas:

1. **Unidad como nodo.** Cada evento lleva `article` (la clave del registro, `art-24`),
   `payload.source_id` y `payload.unit_path` (lista de apartado/letra, vacía en el artículo). El
   identificador completo con la unidad dentro (`art-24.1.a`) no se publica en `article`: se
   recompone con los dos, y los eventos lo llevan en `payload.origen`/`payload.destino`. La
   excepción declarada son las referencias sin resolver que viven en un fichero que no es una norma
   fijada: ahí `article` es `null`, `unit_path` vacía y el precepto citado queda en
   `payload.clave`/`payload.apartado`.
2. **Dependencias transitivas por unidad**, de ida y de vuelta, con profundidad y el salto anterior.
3. **Ciclos** entre unidades, marcando los que solo se pueden nombrar con la unidad.
4. **Remisiones entre leyes**, separadas de las internas y agregadas por par ordenado de leyes.
5. **Referencias ambiguas y ausentes**, con las normas candidatas y el dato que decidiría.
6. **Efecto de un cambio** en reglas, tests y ADR, y las unidades que dependen de la cambiada.

No edita `sources/` ni `src/`, no modifica `lg_grafo.py`, no re-resuelve citas, no modela Derecho y
no sustituye a la revisión del rol 3 (`AGENTS.md` §2). Lo que no se puede sostener con evidencia sale
como no resuelto, con su motivo, igual que en LG19.

## Estado al escribir esto (2026-12-19)

Sobre la base provisional `ef1140a1` (`origin/feat/lg19-integracion`), que ya trae el grafo de LG19:

| Medición | Valor |
| :--- | ---: |
| Eventos del flujo completo | 24 207 |
| Remisiones (aristas por unidad) | 10 895 |
| Aristas que remiten a una unidad (`art-68.4`) | 5 444 |
| Remisiones que cruzan de ley | **1 597** |
| Pares de leyes implicados | 260 |
| Ciclos entre unidades | 1 499 |
| … de ellos, solo nombrables con la unidad | **1 416** |
| Unidades con dependencias transitivas | 4 734 |
| Dependencias transitivas publicadas | 77 153 |
| Referencias ambiguas | 2 268 |
| Referencias ausentes | 4 551 |
| Eventos con revisión obligatoria | 16 091 |

Reproducible con:

```bash
python3 scripts/lg_inv_remisiones.py resolver --summary
```

El flujo completo en JSON son ≈65 MB y ≈1 minuto en frío (la caché de `_target/lg_grafo/` la
comparte con `lg_grafo.py`). Para eso existe `--summary` y para eso el detalle por unidad se pide
con `dependencias --unidad`.

## Contrato común de la línea

Todo `scripts/lg_<nombre>.py` expone `run(root, events) -> list[dict]` (offline, determinista) y una
CLI que emite JSON. Cada evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"inv_remisiones"` |
| `boe_id` | BOE de la norma del sujeto del evento, o `null` |
| `article` | clave del registro del sujeto (`art-24`); la unidad va en `payload.unit_path`. `null` si el evento no habla de un precepto |
| `tax_year` | ejercicio de la fuente (`int`) o `null` |
| `source_commit` | commit fijado de la fuente en `sources/MANIFEST.json`, o `null` |
| `evidence` | lista de localizadores `fichero:línea` (o anclas `fichero#art-N`) que sostienen el vínculo; el texto literal que se leyó en esa línea va en `payload` |
| `review_required` | `true` si el vínculo lo sostiene una inferencia, no una prueba |
| `payload` | objeto; `payload.tipo` dice qué es, y siempre lleva `source_id` y `unit_path` |

Un evento afirma una unidad (`article` + `payload.unit_path`) solo cuando esa unidad tiene norma: si
la cita vive en un fichero que no es una fuente fijada (un módulo, un test, un ADR), `article` va a
`null`, `unit_path` vacía y el precepto citado se queda en `payload.clave`/`payload.apartado`.

`payload.tipo`:

| `tipo` | Qué es | Cuándo |
| :--- | :--- | :--- |
| `remision` | una arista de remisión por unidad, con su marcador | siempre |
| `ley` | agregado de un par ordenado de leyes | siempre que haya cruce |
| `ciclo` | un bucle del grafo de unidades | siempre que exista |
| `dependencia` | el cierre transitivo **de una unidad** | siempre que sea no vacío |
| `referencia_ambigua` | una referencia con más de una lectura posible | si `lg_grafo` no la resolvió |
| `referencia_ausente` | una referencia sin precepto indexado | si `lg_grafo` no la resolvió |
| `cambio` | el cambio de entrada ya identificado | con eventos de entrada |
| `efecto` | regla, test, ADR o scope alcanzado por un cambio | con eventos de entrada |
| `cambio_no_resuelto` | por qué un cambio no se pudo impactar | con eventos de entrada |
| `truncado` | un tope alcanzado, con lo publicado y el tope | si se alcanza |

Los nombres de nodo de `payload` (`origen`, `destino`, `nodo`, `procedencia`, `via`, `desde`) están
en la forma de `lg_grafo` (`NORMA#art-24.1`) para que encadenen con su impacto; `article` +
`payload.unit_path` dan esa misma unidad descompuesta. Las remisiones conservan además el
identificador completo en `payload.origen_article`/`payload.destino_article` y el texto literal del
marcador en `payload.marcadores`.

## Comandos

```bash
python3 scripts/lg_inv_remisiones.py resolver                    # flujo completo (JSON)
python3 scripts/lg_inv_remisiones.py resolver --summary
python3 scripts/lg_inv_remisiones.py dependencias --unidad LIRPF_35_2006#art-68.4 --summary
python3 scripts/lg_inv_remisiones.py ciclos --solo-unidad --summary
python3 scripts/lg_inv_remisiones.py ambiguas --summary
python3 scripts/lg_inv_remisiones.py impacto --cambio LIRPF_35_2006#art-24.1 --summary
python3 scripts/lg_inv_remisiones.py impacto --events cambios.json
```

## La unidad como nodo

`lg_grafo` escribe el **origen** de una remisión en el precepto (`LEY#art-24`) y el **destino** puede
llevar apartado (`LEY#art-68.4`). Eso fija lo que este grano puede y no puede decir, y el módulo lo
dice en vez de disimularlo:

- el apartado vive en el destino y en el camino que lo alcanza, no en el origen;
- una remisión al artículo entero cubre a sus apartados (`se_solapan` de LG19), así que el cierre de
  `art-24` expande lo escrito en `art-24.1` y el de `art-24.1` no arrastra lo de `art-24.2`;
- `unit_path` es la descomposición del nodo del evento: `art-24.1.a` → `["1", "a"]`, `art-24` →
  `[]`. El ordinal del precepto **no** es una unidad (`art-7.º` → `[]`), y el del apartado no se
  parte (`3.ª` → `["3.ª"]`, no `["3", "ª"]`). Un test comprueba que la clave y el camino no se
  contradicen con el nodo en ningún evento.

## Remisiones entre leyes

Una arista cruza de ley cuando `ley_origen != ley_destino`. Un cruce **solo** puede venir de un
marcador explícito —la oración nombra la norma o su alias—, porque la convención `ley_propia` de LG19
(una remisión sin norma nombrada es de la ley que se transcribe) nunca puede producir un cruce. Aun
así, cada remisión con `confianza == "ley_propia"` sale con `review_required: true`: es una
convención declarada, no una prueba.

El evento `ley` agrega el par ordenado (cuántas remisiones, cuántas unidades de origen, qué
confianza, hasta cinco muestras de nodos), no repite la arista: las aristas se leen en `remision`.
Ejemplo real del corpus: `CCAA_ANDALUCIA → CCAA_EXTREMADURA`, 4 remisiones; `CCAA_ANDALUCIA →
CODIGO_CIVIL`, 1.

## Dependencias transitivas

`dependencias(unidades, nodo)` devuelve el cierre de ida con BFS, conjunto de visitados y
`(filas, truncado)`: el primer camino que llega es el más corto, y cada fila lleva `procedencia`
(el camino entero), `marcadores` (el hecho de cada salto) y `confianza`. `dependientes(...)` hace lo
mismo al revés y responde a «qué depende de esta unidad», que es la pregunta de un cambio.

En el flujo de eventos se publica **un evento por unidad** con su cierre (`profundidad >= 2`, que es
lo que la arista no dice). Una fila por par en el flujo multiplicaría el corpus por su cierre
(334 838 filas), así que cada evento lista las `max_nodos` más cercanas (20 por defecto), dice
cuántas publica (`publicadas`) y avisa si quedan fuera (`truncado`). La cadena entera y la evidencia
de cada marcador se piden con `dependencias --unidad`, que no tiene ese tope (200 por defecto,
`--max-nodos`).

## Ciclos

Los ciclos se detectan sobre la **misma expansión** que recorre el cierre: DFS con colores y conjunto
de visitados, camino canonizado para no publicar el mismo bucle dos veces. Recorrer la arista exacta
dejaría el salto `art-68.4 → …` sin salida (LG19 no escribe orígenes con apartado), y entonces el
bucle que de verdad recorre un impacto no aparecería.

Cada ciclo lleva `camino`, `longitud`, `proyeccion` (los artículos) y `solo_en_la_unidad`: `true`
cuando el camino lleva alguna unidad, es decir cuando el artículo **no puede** decir qué apartados
cierran el bucle. En el corpus actual son 1 416 de 1 499: el grano de artículo pierde casi todos. Los
auto-lazos se dejan fuera, igual que `lg_grafo` descarta una auto-referencia.

## Referencias ambiguas y ausentes

Los `no_resueltos` de `lg_grafo` se clasifican y se les añade lo que faltaba para decidir:

| Clase | Motivos |
| :--- | :--- |
| `referencia_ambigua` | `fuente_ambigua`, `evidencia_en_conflicto`, `remision_sin_norma`, `sin_fuente` |
| `referencia_ausente` | `precepto_no_indexado`, `remision_no_indexada`, `fuente_sin_indice`, `apartado_no_indexado`, `ordinal_no_interpretable` |

El payload lleva `candidatos`: cada norma que **transcribe** el precepto, con su `boe_id`, su
ejercicio y, si la cita trae apartado, si ese apartado **existe** en su texto
(`apartado_en_texto` de LG19). No se resuelve nada aquí: se publica el dato que decidiría, y el
evento sale con `review_required: true`.

Del corpus actual: 2 203 de las 2 268 ambiguas tienen más de una candidata y 1 237 tienen candidatas
que **discrepan** sobre el apartado, que es justo la evidencia que faltaba. Un caso: la cita
«disposición final 2.14» de `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md:64` sigue sin
resolver con 29 candidatas, y la tabla dice que el apartado solo existe en `CCAA_ARAGON` y en las
tres instantáneas de la LIRPF. El dato está delante de quien revise; el vínculo no lo crea este
módulo.

### El identificador de una referencia

Una cita sin resolver **no tiene norma**, y ese es el dato: `lg_grafo` no pudo decidir de qué norma
es. Por eso el evento se identifica por el fichero que la hace —`payload.origen` y `payload.linea`,
que son la miga rastreable— y no por el precepto citado. `payload.source_id` es la norma del fichero
citante cuando ese fichero **es** una fuente fijada (la cita vive en el texto de la norma y la unidad
es suya) y `null` cuando no lo es (un módulo de `src/`, un test, un ADR: un fichero no es una norma).
En ese segundo caso el evento no publica `article` ni `payload.unit_path`.

Lo que se corrigió aquí, y por qué: publicar el precepto citado como `article` de un evento con
`payload.source_id: null` afirmaba una unidad que ninguna norma sostiene. En el corpus fijado eran
**4 492** eventos (`payload_sin_source_id` del arnés adversario, hallazgo 7 de
[`lg_inv_integra.md`](lg_inv_integra.md) §11) y, además, fundía en una sola clave de identificador
(«», `art-73`, `[]`) las citas de **51** ficheros distintos. Medido antes y después sobre el mismo
corpus y la misma pasada, con el arnés del adversario como medidor:

| Medición (`resolver`, 44 fuentes) | Antes | Después |
| :--- | ---: | ---: |
| Eventos del flujo | 25 138 | 25 138 |
| `payload_sin_source_id` | 4 492 | **0** |
| `articulo_no_interpretable` | 6 694 | 3 961 |
| `unit_path_invalido` | 59 | 7 |
| Hallazgos nuevos | — | **0** |
| `identificadores_irresolubles` (integrador, `dd-?`) | 371 | 371 |
| `sin_atribucion` (integrador) | 4 568 | 4 568 |

Lo que baja de `articulo_no_interpretable` y de `unit_path_invalido` es la misma cita disfrazada de
unidad (`art-48.a`, `["ª"]`): el precepto citado no se pierde, se queda en `payload.clave` y
`payload.apartado`. Lo que **no** se mueve es el bloqueo del identificador irresoluble (`dd-?`),
porque esas citas sí viven en una norma fijada: ahí el evento sigue publicando su unidad y el
integrador la sigue marcando. `sin_atribucion` tampoco se mueve: son eventos sin norma y contarlos
es lo honesto; acotar ese recuento a los eventos que de verdad afirman una unidad es una decisión
del integrador, no de este módulo.

Esa tabla es la medición de la rama que trajo este contrato. La rama que trajo la evidencia
rastreable y la clave de precepto (`fix/qnext19-evidencia`) mide el mismo corpus con estas dos filas
más abajo —`articulo_no_interpretable` a **1 364** y `unit_path_invalido` a **0**, con
`evidencia_sin_procedencia` de 23 033 a **0**—, y este árbol integra las dos mitades: la cita de un
fichero que no es norma no afirma unidad (`article` a `null`, `unit_path` vacía) y la que sí la tiene
publica la clave del registro en `article` con los tramos en `payload.unit_path`. El número conjunto
sobre las 44 fuentes lo da el piloto del coordinador, no este documento.

## Efectos de un cambio

Un evento de entrada declara el cambio con `article` (con o sin `NORMA#` delante), `payload.cambio`
(`alta`, `modificacion`, `baja`; se sigue leyendo el `payload.change` anterior, y las dos claves que
se contradicen rechazan el evento con `RemisionError` y salida 2) y, si hace falta, `boe_id`,
`payload.source_id`/`entry_id` y `payload.unit_path`.

La unidad se identifica por la fuente declarada, por el `boe_id` o por el único precepto del corpus
que la lleva; `identidad` dice por cuál de las tres. `apartado_estado` avisa cuando el texto
transcrito no lleva el marcador del apartado citado. Un cambio que no se puede identificar se emite
como `cambio_no_resuelto` con su motivo (`sin_precepto`, `fuente_desconocida`, `precepto_no_indexado`,
`precepto_ambiguo`, `boe_ambiguo`, `boe_desconocido`, `sin_clase_de_cambio`): no se impacta, pero
tampoco desaparece.

Con la unidad resuelta salen dos cosas: el evento `cambio` con las unidades que dependen de ella
(`dependientes`, hasta 100, con `dependientes_total` y su marca de truncado) y los eventos `efecto`,
que son las filas de `lg_grafo.calcular_impacto` —regla, test, ADR, scope que usa la regla— con su
`profundidad`, `procedencia` y `via`. Ejemplo real: un `modificacion` en `LIRPF_35_2006#art-24.1`
alcanza 18 tests, 8 scopes, 4 módulos y 1 ADR, y marca el apartado como no transcrito.

## Límites conocidos

- **El grano de unidad está en el destino, no en el origen.** `lg_grafo` no escribe orígenes con
  apartado, así que «la unidad que remite» se nombra siempre en el artículo. Afinar eso es un cambio
  de `lg_grafo.py`, no de este módulo, y aquí no se toca.
- **No re-extrae ni re-resuelve.** Una cita que LG19 deja sin resolver sigue sin resolver; este
  módulo solo añade candidatas y clasificación. Si el dato que decide está en la tabla, quien revisa
  lo ve, pero el vínculo no se crea aquí.
- **Depende de `lg_grafo.py` tal y como esté.** Está escrito contra la versión de la base
  `ef1140a1` y funciona igual con la de `origin/feat/lg19-r2-contrato` (que R2 sigue revisando):
  solo usa `load_corpus`, `construir_grafo`, `calcular_impacto`, `apartado_en_texto`,
  `clave_de_articulo`, `se_solapan` y las constantes de apartado, presentes en las dos.
- **El flujo completo es grande**: 24 207 eventos y ≈65 MB de JSON, un orden de magnitud por encima
  de lo cómodo para leer a ojo. `--summary` da el estado y `dependencias --unidad` el detalle; el
  flujo entero es para consumo de programa.
- **`dependientes` es a grano de artículo** porque los orígenes lo son: dice qué artículo depende,
  no qué apartado.
- **Los topes están a la vista.** `truncado` se emite cuando se alcanza `MAX_DEPENDENCIAS_EN_EVENTO`,
  `MAX_NODOS_POR_UNIDAD`, `MAX_CICLOS`, `MAX_REFERENCIAS` o `MAX_DEPENDIENTES`, y ningún recorte es
  silencioso.
- **No está enganchado a `check_repo.py`**: es una herramienta de auditoría, no una puerta. Tampoco
  toca Catala, así que no pasa por `clerk`.
- **Rendimiento**: ≈1 min en frío sobre el corpus actual (44 fuentes, 1 123 ficheros), casi todo en
  `lg_grafo`; la caché de `_target/lg_grafo/` se comparte.

## Tests

```bash
python3 tests/normative/test_lg_inv_remisiones.py     # 46 tests, sin red y sin Catala
python3 tests/normative/test_lg_inv_evidencia.py      # 25 tests de localizador, clave y unidad
pytest tests/normative/                               # junto con los demás de la línea
```

`test_lg_inv_evidencia.py` se llama así —y no con el nombre de la rama que lo trajo— porque el
patrón canónico de la línea (`test_lg_inv_*.py`) es el que `scripts/lg_ci_r2.py scope --line inv19`
acepta y el que `unittest discover` de `.github/workflows/inv19.yml` ejecuta: un fichero con otro
nombre ni entraba en el alcance ni se descubría, así que sus 25 casos no contaban.

Construyen un repo mínimo con dos leyes (una con artículos 24, 25, 30, 51 y 68 con apartados, otra
con 24 y 25), una remisión entre leyes, cuatro módulos, dos tests y un ADR, y fijan: el contrato de
eventos y la coherencia `article`/`unit_path`, el cruce de ley y su agregado por par, la convención
`ley_propia` marcada para revisión, el cierre transitivo con profundidad y camino, que un ciclo no
cuelgue el recorrido, los ciclos que exigen la unidad y los que no, las candidatas de una referencia
ambigua, que un precepto ausente no se confunda con uno ambiguo, la identificación de un cambio por
BOE, por fuente y por precepto único, sus efectos en reglas/tests/ADR, el rechazo de un evento que se
contradice y los códigos de la CLI.

## Decisiones

- **Un evento por unidad con su cierre** en vez de una fila por par: el flujo de eventos se compone
  con `via` y `publicadas`/`truncado` lo acotan, y la fila por par se obtiene con la CLI sin tope.
- **Ciclos sobre la expansión**, no sobre la arista exacta: es el bucle que recorre un impacto y el
  único que puede nombrar el apartado que cierra el bucle.
- **Las candidatas se publican, la decisión no se toma**: dos evidencias que discrepan siguen siendo
  un dato, no un empate que se rompa a dedo.
- **Un cambio contradictorio no se impacta a medias**: `cambio` y `change` distintos rechazan el
  evento y la CLI sale con 2.

El porqué de la línea —y las reglas que este módulo hereda en vez de redefinir— está en
[`docs/lg_grafo.md`](lg_grafo.md). El contrato de eventos vive en `docs/lg_contrato_r2.md`, que la
rama `feat/lg19-r2-contrato` mantiene en revisión y todavía no está en esta base; por eso aquí no se
enlaza.
