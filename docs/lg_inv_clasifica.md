# Clasificación por unidad con etiquetas múltiples (INV19 6/12)

`scripts/lg_inv_clasifica.py` parte cada precepto de una fuente fijada en **unidades** —artículo,
apartado, letra y ordinal— y clasifica **cada unidad** con siete etiquetas que se suman: `calculo`,
`definicion`, `condicion`, `excepcion`, `tramite`, `remision` y `revision`. Cada etiqueta viaja con
la prueba literal que la sostiene (`sources/…md:3546 «con el límite de 22.000 euros anuales»`) y,
cuando la unidad no se puede leer, el módulo **se abstiene con su motivo** en vez de dejarla vacía.

Es la pieza 6/12 de la serie INV19 sobre la línea Legalize (LG19). No modela Derecho, no escribe en
`sources/` ni en `src/`, no ejecuta Catala y no toca colas vivas ni datos privados.

## 1. Qué añade sobre el backlog

| Pieza | `lg_backlog` (r1/r2) | Este módulo |
| :--- | :--- | :--- |
| Granularidad | un precepto (`art-24`, `da-61`) | la **unidad**: `art-24`, `art-24.1`, `art-24.1.d`, `art-17.2.a.1` |
| Clasificación | un eje por precepto, binario | **etiquetas acumulativas** por unidad (de 0 a 7) |
| Evidencia | `fichero:línea` del precepto | `fichero:línea «fragmento literal»` de **cada etiqueta** |
| `excepcion`, `definicion`, `tramite`, `remision`, `revision` | ejes léxicos del precepto | se heredan como etiquetas de la unidad que los sostiene |
| `calculo`, `condicion` | no existen | nuevas: magnitud cuantificada y supuesto de hecho |
| Cuando no se puede leer | se salta la fuente | **abstención** con motivo, publicada |

La diferencia importa porque el Planner no congela una spec por artículo: la congela por apartado.
`art-96.1` obliga a declarar (`tramite`), fija límites (`calculo`), los remite a condiciones
(`condicion`) y los deja a lo que se establezca reglamentariamente (`revision`). Un inventario que
dijera solo «art-96: procedimiento» perdería tres de las cuatro cosas que hay que modelar.

## 2. La unidad

`payload.unit_path` es la ruta de la unidad como lista de cadenas:

| `unit_path` | Qué es | Ejemplo real |
| :--- | :--- | :--- |
| `[]` | el artículo entero, o su texto previo al primer apartado | `art-24` |
| `["1"]` | apartado 1 (`1\.`) | `art-96.1` |
| `["1","d"]` | letra d) del apartado 1 (`d)`) | `art-17.1.d` |
| `["2","a","1"]` | ordinal 1.ª de la letra a) del apartado 2 (`1.ª`) | `art-17.2.a.1` |

Reglas de la segmentación:

1. Abre unidad un marcador al principio de línea: apartado (`1\.` o `1.`), letra (`a)`) u ordinal
   (`1.ª`, `1.º`). Lo que sigue sin marcador continúa la unidad abierta.
2. Un precepto sin marcadores es **una** unidad con `unit_path` vacío. Si hay texto antes del primer
   apartado, ese texto es una unidad con `unit_path` vacío: es el artículo, no un apartado.
3. Las notas de consolidación del BOE (`> <small>…</small>») **no** se clasifican: se excluyen y se
   cuentan en `payload.notas_excluidas`. Una nota dice qué reformó el artículo, no qué regula. Un
   bloque de cita (`> «Uno. El importe se obtendrá…»`) sí se clasifica: es texto legal transcrito,
   no una nota.
4. Un ordinal anida bajo la última letra abierta. Si el BOE numera 1.ª algo que cuelga del apartado
   y no de la letra, la ruta lo refleja igual y el texto de la unidad lo desmiente a la vista.

## 3. Las siete etiquetas

| Etiqueta | Qué marca | Señales que la sostienen | Ejemplo medido |
| :--- | :--- | :--- | :--- |
| `calculo` | una magnitud que se obtiene, se limita o se cuantifica | «será el resultado de», verbos de operación, cuantías en euros/%/puntos, `límite`, `cociente`, `porcentaje`, `escala`, `importe` | `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:3534 «con el límite de 22.000 euros anuales»` |
| `definicion` | una calificación o definición legal | «se considerarán», «tendrá la consideración de», «se entiende por», «a los efectos de esta…» | `:696 «Se considerarán rendimientos íntegros del trabajo»` |
| `condicion` | un supuesto de hecho que hay que cumplir | «si…», «cuando…», «siempre que», «condiciones», «requisitos», «supuestos de», «tratándose de» | `:976 «Cuando el adquirente… sea el cónyuge»` |
| `excepcion` | una salvedad a la regla que la precede | «salvo», «excepto», «no obstante», «sin perjuicio de(l)», «en ningún caso» | `:706 «excepto los de locomoción»` |
| `tramite` | una actuación ante la Administración | «presentar», «declaración», «solicitud», «plazo», «notificación», «requerimiento», «registro», «expediente» | `:3530 «presentar y suscribir declaración»` |
| `remision` | un reenvío a otro precepto o a otra norma | las citas que ya extrae `lg_backlog.extract_refs` (salvo al propio precepto) y las normas con número y año | `:976 «el artículo 85»` |
| `revision` | una fórmula que el texto deja abierta | «reglamentariamente», «podrá» (si no va negado), «en su caso», «cuando proceda», «que se establezcan», «a juicio de» | `:3530 «que reglamentariamente se establezcan»` |

Detalles que la tabla esconde:

- **«no podrá ser inferior» no es potestativo.** La señal de `revision` excluye `podrá` cuando va
  negado: es un suelo cuantitativo (`calculo`), no una fórmula abierta. Sin esa distinción,
  `art-24` salía con `revision` por una frase que fija un mínimo.
- **`condiciones` cuenta aunque no vaya con «en las».** «Con los límites y condiciones que
  reglamentariamente se establezcan» (`art-96.1`) es una condición en toda regla, y la señal la
  reconoce sin exigir la preposición.
- **«acreditar» no es un trámite por sí solo.** «Acrediten necesitar ayuda de terceras personas»
  (`art-19.2.f`) es un requisito de hecho; el trámite exige `acreditación`, registro, expediente,
  solicitud, plazo, declaración o notificación.
- **«obtenidas» no es un cálculo.** «Las rentas obtenidas» es el hecho gravado; el cálculo es «se
  obtendrá» o «será el resultado de». La señal solo casa la forma verbal de la operación.

Una unidad lleva **todas** las etiquetas que su texto sostiene, en el orden fijo
`calculo → definicion → condicion → excepcion → tramite → remision → revision`
(`payload.orden_etiquetas`), con `payload.etiquetas_multiples` cuando hay más de una.

## 4. Evidencia

Formato de cada pieza: `fichero:línea «fragmento»`, con el fragmento recortado de la línea
**original**. El módulo compara contra una versión sin acentos que **mide lo mismo** (traducción
1:1), así que el recorte cae exactamente donde casó la señal y la comilla no se inventa nunca.

| Campo | Contenido | Tope |
| :--- | :--- | :--- |
| `evidence` (sobre) | la evidencia de todas las etiquetas, sin repetir | 8 |
| `payload.evidencia_por_etiqueta` | la evidencia de cada etiqueta, por separado | 3 por etiqueta |
| `payload.ocurrencias` | cuántas veces casó cada señal (no cuántas piezas se publican) | — |

Una unidad **con texto y sin coincidencias** no es una abstención: es una unidad sin etiqueta
(`payload.sin_etiqueta: true`) y su sobre lleva la primera línea literal de la unidad anotada como
tal. La diferencia es la que hay entre «no lo he mirado» y «lo he mirado y no hay nada».

## 5. Abstención

| Motivo | Cuándo | Medido en el corpus real |
| :--- | :--- | :--- |
| `fuente_ausente` | el `local_path` del `MANIFEST` no existe | 0 |
| `fuente_sin_indice` | la fuente no trae encabezados `###### Artículo …` | 1 (`CCAA_BIZKAIA`, norma foral de PDF) |
| `sin_texto` | el precepto solo trae notas de consolidación | 7 (Código Civil, arts. 307 a 313, «(Sin contenido)») |
| `precepto_no_indexado` | un evento de entrada pide un artículo que la fuente no indexa | 0 (solo con entrada) |
| `unidad_no_existe` | un evento de entrada pide un `unit_path` que el precepto no tiene | 0 (solo con entrada) |

Una abstención lleva `review_required: true`, `etiquetas: []` y su `detalle`, y **nunca** una unidad
inventada. La de un precepto conserva `article`; la de una fuente entera lo deja en `null` porque no
hay artículo que nombrar — y por eso `lg_cola` la bloquea con `articulo_no_interpretable`, que es lo
correcto: no se rellena un artículo para poder encolarla.

## 6. Contrato de eventos y CLI

`run(root: pathlib.Path, events: list[dict]) -> list[dict]`, offline y determinista. Cada evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"inv_clasifica"` |
| `boe_id` | `BOE-A-…` de la fuente fijada, o `null` |
| `article` | identificador completo del precepto (`art-24`, `da-61`, `df-unica`) o `null` |
| `tax_year` | ejercicio de la fuente (int) o `null` |
| `source_commit` | commit fijado en el `MANIFEST`, o `null` |
| `evidence` | `fichero:línea «fragmento»` |
| `review_required` | `true` con `revision`, con abstención o si lo pide el evento de entrada |
| `payload` | `tipo` (`unidad`/`abstencion`), `source_id`, `unit_path`, `unidad`, `etiquetas`, `ocurrencias`, `evidencia_por_etiqueta`, `gaps_precepto`, `linea`, `lineas`, `apartados`, `notas_excluidas` |

Con eventos de entrada (`article` y, opcionalmente, `payload.unit_path`) el módulo responde **solo**
a lo pedido, conserva la evidencia entrante (`payload.evidencia_entrante`) y no rebaja la revisión
que ya pedía el emisor. Los eventos repetidos se colapsan por `(fuente, artículo, unidad)`.

```bash
python3 scripts/lg_inv_clasifica.py run                        # 26 420 unidades + abstenciones
python3 scripts/lg_inv_clasifica.py run --norma LIRPF_35_2006 --pretty
python3 scripts/lg_inv_clasifica.py unidades --solo-etiquetadas # solo unidades, con etiqueta
python3 scripts/lg_inv_clasifica.py evalua                      # muestra IRPF + medición
python3 scripts/lg_inv_clasifica.py evalua --strict             # código 1 si no llega al umbral
python3 scripts/lg_inv_clasifica.py run --events eventos.json   # responde a lo que piden
```

Códigos de salida: `0` correcto; `1` con `--fail-on-review` si algo pide revisión o con `--strict`
si la muestra no llega al umbral; `2` error de uso (raíz inexistente, eventos ilegibles o `--norma`
que no está en el `MANIFEST`). Coste medido del corpus entero: 26 428 eventos en 30–45 s, sin red y
sin estado derivado en disco (no cachea nada: no hay `_target/` que limpiar).

## 7. Muestra identificable de IRPF

`MUESTRA_IRPF` son doce unidades de la LIRPF con la etiqueta que su literal sostiene, fijadas antes
de escribir el clasificador y no ajustadas después:

| Unidad | Esperado | Obtenido |
| :--- | :--- | :--- |
| `art-17.1` | `definicion` | `definicion` |
| `art-17.1.d` | `calculo`, `excepcion`, `revision` | igual |
| `art-17.2.a.1` | `excepcion`, `remision` | igual |
| `art-19.1` | `calculo` | `calculo` |
| `art-19.2.f` | `calculo`, `condicion`, `revision` | igual |
| `art-24` | `calculo`, `condicion`, `remision` | + `tramite` ← **discrepancia publicada** |
| `art-96.1` | `calculo`, `condicion`, `revision`, `tramite` | igual |
| `art-96.2` | `excepcion`, `tramite` | igual |
| `art-96.2.a` | `calculo` | `calculo` |
| `art-96.3.a.1` | `calculo`, `condicion` | igual |
| `art-99.1` | `definicion`, `revision` | igual |
| `art-99.2` | `calculo`, `condicion`, `excepcion`, `remision`, `revision` | igual |

**Acuerdo: 11 de 12 unidades (0,9167), umbral 0,9.** Cobertura de cada etiqueta sobre la muestra:
1,0 en las siete. Precisión: 1,0 salvo `tramite` (0,6667), que es la discrepancia.

La discrepancia es de lectura, no de código: el clasificador etiqueta `tramite` en `art-24` por «no
hubiera sido notificado al titular» (la Administración notifica el valor catastral), y la
expectativa no lo contaba. Se publica en vez de ajustarse: si el criterio del Planner es que la
notificación del valor catastral no es un trámite, la discrepancia es el sitio donde decirlo.

Una expectativa sí se corrigió al leer la evidencia: `art-99.2` se había anotado como
`remision`+`revision` y su literal trae además «a ingresar su importe» (`calculo`), «en los casos y
en la forma que se establezcan» (`condicion`) y «En ningún caso estarán obligadas… las misiones
diplomáticas» (`excepcion`). La corrección está en la nota de la muestra y se ve en
`unidades_evaluadas`.

## 8. Medición de la LIRPF (texto fijado de `ef1140a1`)

| Medida | Valor |
| :--- | :--- |
| Unidades | 1 490 en 226 preceptos |
| Reparto por granularidad | artículo 92 · apartado 687 · letra 601 · ordinal 110 |
| Con alguna etiqueta | 1 191 · sin etiqueta 299 · abstenciones 0 |
| `review_required` | 362 (24,3 %) |
| Unidades por etiqueta | `calculo` 605 · `definicion` 119 · `condicion` 572 · `excepcion` 236 · `tramite` 182 · `remision` 609 · `revision` 362 |
| Etiquetas por unidad | 1: 404 · 2: 367 · 3: 232 · 4: 110 · 5: 58 · 6: 19 · 7: 1 |

El reparto multi-etiqueta es el resultado que justifica la ronda: **787 de las 1 191 unidades
etiquetadas llevan dos o más etiquetas** y 188 llevan cuatro o más. Una clasificación de una sola
etiqueta por artículo habría tenido que elegir y habría perdido la mitad del texto.

### Contraste con los ejes del precepto

Los cinco ejes que `lg_backlog` ya publica por precepto se comparan con las etiquetas por unidad:

| Etiqueta | Preceptos con el eje | Preceptos con al menos una unidad etiquetada | Preceptos sin unidad |
| :--- | ---: | ---: | ---: |
| `excepcion` | 83 | 80 | 3 |
| `definicion` | 70 | 66 | 4 |
| `tramite` | 72 | 66 | 6 |
| `remision` | 194 | 175 | 19 |
| `revision` | 127 | 116 | 11 |

Los 19 preceptos con `remision` y sin unidad de remisión son el hallazgo más útil: la cita que
dispara el eje vive en la **nota de consolidación**, no en el cuerpo. `art-19` es el caso limpio: su
eje sale de «por el art. 1.11 de la Ley 26/2014» dentro de un `> <small>`, y ninguna de sus unidades
remite a nada. El módulo no lo hereda y **lo publica** (`ejes_sin_unidad`) en vez de reasignar la
cita al artículo.

En el otro sentido, 51 unidades llevan una etiqueta cuyo eje no está activo en su precepto
(`excepcion` 23, `tramite` 15, `remision` 6, `revision` 6, `definicion` 1): la unidad gana la
etiqueta con su propio texto aunque el eje del precepto —léxico y sobre el texto con notas— no la
vea. Las dos granularidades se publican juntas para que la diferencia se mida, no para taparla.

## 9. Qué reutiliza y qué no toca

Reutiliza `scripts/lg_backlog.py` (la versión de `origin/feat/lg19-r2-cobertura`, cuyo inventario y
API son los de la base `ef1140a1`):

| Función | Para qué |
| :--- | :--- |
| `load_manifest` | normas fijadas, `boe_id`, `tax_year`, `commit`, `local_path`, rol de instantánea |
| `index_preceptos` | encabezados de precepto y apartados declarados del texto fijado |
| `extract_refs` | citas del BOE para la etiqueta `remision` (sin reimplementar el analizador) |
| `classify_precepto` | los ejes del precepto que se publican al lado de la etiqueta de la unidad |

No registra una etapa nueva en `KINDS` de `lg_integracion` (la línea de seis módulos no cambia), no
toca `sources/`, `src/`, `clerk.toml`, `docs/COVERAGE.md`, la cola viva ni datos privados, y no
escribe estado derivado. Los tests fijan las dos cosas: `run` no modifica ni un byte del repo
sintético y dos ejecuciones dan exactamente los mismos eventos.

Las 32 señales léxicas de la tabla (8 de `calculo`, 5 de `condicion`, 5 de `tramite`, 5 de
`revision`, 4 de `definicion`, 3 de `excepcion` y 2 de `remision`, más la cita que resuelve
`extract_refs`) no reemplazan a los ejes de `lg_backlog`: los complementan con granularidad y prueba
literal.

## 10. Límites conocidos

1. **Es un detector léxico, no semántico.** Una unidad puede sostener una etiqueta sin que la señal
   esté (299 de 1 490 unidades de la LIRPF quedan sin etiqueta: «es un tributo de carácter personal
   y directo» define el impuesto y ninguna señal lo ve) y una señal puede casar en un contexto que
   no la merece. Por eso `revision` no crea etiquetas y las discrepancias se publican.
2. **Los ordinales anidan bajo la última letra.** Si el BOE numera `1.ª` algo que cuelga del
   apartado y no de la letra, la ruta queda `["2","b","1"]`. La regla es determinista y está dicha
   aquí; el texto de la unidad permite verlo.
3. **La abstención de una fuente no tiene artículo.** `lg_cola` la bloquea por diseño: no se rellena
   un identificador para poder encolarla.
4. **El eje `transitoria` de `lg_backlog` queda fuera de las siete etiquetas.** Una DT se clasifica
   por su texto (`condicion`, `calculo`, `remision`…), no por ser DT.
5. **La CI de la línea no cubre esta rama.** El workflow `legalize.yml` se dispara con
   `feat/lg19-*`, no con `feat/inv19-*`, y su paso «Alcance del cambio» de `ef1140a1` filtra con
   `scripts/lg_[a-z]+\.py`, patrón que no admite `inv_clasifica` (guion bajo). El arreglo vive en la
   rama R2 de CI (`scripts/lg_ci_r2.py`, nombres `[a-z0-9_]+`), todavía en revisión; esta rama no
   toca el workflow. Las pruebas de aquí son las locales: `python3 -m unittest discover -s
   tests/normative -p "test_lg_*.py"` (426 tests, 57 de este módulo).
6. **R2 sigue en revisión.** Este módulo solo usa la API de `lg_backlog` presente en la base
   `ef1140a1`, así que no depende de código sin revisar ni duplica la medición de cobertura de R2.

## 11. Reproducir

```bash
python3 scripts/lg_inv_clasifica.py evalua --pretty | head -40
python3 scripts/lg_inv_clasifica.py evalua --strict           # 0: acuerdo 0,9167 ≥ 0,9
python3 scripts/lg_inv_clasifica.py run --norma LIRPF_35_2006 > /tmp/unidades.json
python3 -m unittest tests.normative.test_lg_inv_clasifica -v  # 57 tests
```
