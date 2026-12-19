# Grafo de citas y remisiones (`scripts/lg_grafo.py`, línea Legalize LG19)

`scripts/lg_grafo.py` es el primer módulo de la línea **LG19**. Extiende
[`scripts/normative_impact.py`](NORMATIVE_IMPACT.md) —no lo reimplementa: consume su registro y su
índice de citas— con cuatro cosas que el prototipo dejaba fuera:

1. resolver citas ambiguas con **norma explícita y contexto**, sin inventar la que falta;
2. tratar los **apartados** (`art. 24.1.a`, `DA 61.1`) como parte del nodo y verificar que el texto
   los lleva;
3. extraer las **remisiones** entre preceptos, con **ciclos** y **procedencia**;
4. calcular el **impacto transitivo** de un cambio hasta scopes, tests y ADR.

No edita `sources/` ni `src/`, no modela Derecho y no sustituye a la revisión del rol 3
(`AGENTS.md` §2). Un vínculo que no se puede sostener con evidencia se emite como no resuelto, con
su motivo.

## Estado en `main` al escribir esto (2026-12-19)

| Medición | Antes (`normative_impact.py`) | Después (`lg_grafo.py`) |
| :--- | ---: | ---: |
| Aristas del grafo | 12 694 | 29 617 |
| Ocurrencias de cita | 53 011 | 55 351 |
| Citas no atribuidas | **6 327** | **4 485** |
| Remisiones no atribuidas | — (no existían) | 2 334 |
| Vínculos marcados para revisión | 0 (no había marca) | 2 575 |
| Ciclos entre preceptos | — | 649 |

El total de «después» (6 819) es mayor que el de «antes» (6 327) porque incluye dos poblaciones
distintas: las citas de `src/` y ADR (que bajan de 6 327 a 4 485) y las remisiones del texto legal,
que el prototipo no extraía y que ahora se miden aparte. Comparar los totales mezcla las dos.

Reproducible con:

```bash
python3 scripts/lg_grafo.py medir --summary
```

La medición es del repositorio tal y como está: incluye las citas que este mismo ADR y esta misma
página hacen (una arista y nueve citas sin fuente), porque el corpus que se mide es el fichero que se
entrega.

## Contrato común de la línea

Todo `scripts/lg_<nombre>.py` expone `run(root, events) -> list[dict]` (offline, determinista) y una
CLI que emite JSON. Cada evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"grafo"`: el nombre del módulo sin el prefijo `lg_` |
| `boe_id` | identificador BOE de la fuente, o `null` |
| `article` | precepto con apartado si lo hay (`LIRPF_35_2006#art-24.1`), o `null` |
| `tax_year` | ejercicio de la fuente (`int`) o `null` |
| `source_commit` | commit fijado de la fuente en `sources/MANIFEST.json`, o `null` |
| `evidence` | lista de cadenas `fichero:línea …` con el hecho que sostiene el vínculo |
| `review_required` | `true` si el vínculo lo sostiene una inferencia o un impacto transitivo |
| `payload` | objeto libre; `payload.tipo` dice qué es el evento |

`payload.tipo` toma cuatro valores (`ciclo` es el quinto, con el camino del bucle):

| `tipo` | `payload` | Cuándo |
| :--- | :--- | :--- |
| `cita` | `origen` (precepto), `destino` (`rule:`/`module:`/`test:`/`adr:`), `kind_arista` (`cita`/`documenta`/`usa`), `modo`, `confianza`, `ocurrencias`, `clave`, `apartado`, `apartado_estado` | un vínculo artículo → regla, test o ADR |
| `remision` | `origen`, `destino`, `tipo_remision` (`articulo`/`apartado`/`relativa`/`apartados_anteriores`), `confianza` (`marcador_explicito`/`ley_propia`), `clave`, `apartado` | una remisión de un precepto a otro |
| `no_resuelto` | `origen` (fichero o `events`), `linea`, `cita`, `motivo`, `detalle`, `clave`, `apartado` | lo que no se puede atribuir; `article` va a `null` y, en un cambio sin precepto identificable, `boe_id` y `tax_year` conservan los que declaró el evento |
| `ciclo` | `camino`, `longitud` | un ciclo de remisiones entre preceptos |
| `impacto` | `nodo`, `tipo_nodo` (`regla`/`scope`/`modulo`/`test`/`adr`), `kind_arista`, `via`, `profundidad`, `procedencia`, `marcadores` | solo si la entrada trae cambios |

### Los cambios de la entrada

Los eventos de entrada que disparan el impacto declaran la clase de cambio en `payload.cambio`
(`alta`, `modificacion`, `baja`). `payload.change` es el nombre anterior: se sigue leyendo para no
romper un evento ya emitido, y si las dos claves vienen y no coinciden el evento se **rechaza** con
`GrafoError` (la CLI sale `2`): no se impacta la mitad de lo que dice. El resto del payload se
ignora, para poder encadenar módulos sin acoplarse a su formato.

El precepto puede venir cualificado (`LEY_A#art-24`) o con su sola clave (`art-24`, que es lo que
emite `lg_monitor.py`). La norma se resuelve, por este orden, y solo con evidencia del corpus:

| Orden | Evidencia | `identificacion.por` |
| :--- | :--- | :--- |
| 1 | el precepto ya trae su norma y la fuente indexa ese precepto | `cualificado` |
| 2 | `payload.source_id` / `payload.entry_id` nombra una fuente del corpus que lo indexa | `payload.source_id` |
| 3 | el `boe_id` del evento casa con una sola fuente que lo indexa | `boe_id` |
| 4 | una sola fuente del corpus indexa ese precepto | `precepto_unico` |

Si las candidatas de los dos últimos casos son varias, decide la **principal** (sin `snapshot_of`
ni `historical_of`): una instantánea no desplaza a su ley. Con más de una principal el cambio queda
ambiguo (`boe_ambiguo` / `precepto_ambiguo`) y se informa.

El evento de impacto sale con el `boe_id`, el `tax_year` y el `source_commit` **reales de esa
fuente** (el ejercicio se lee como número aunque el `MANIFEST` lo declare como texto). Si el evento
declara un `boe_id` y la fuente del precepto tiene otro, se rechaza con `GrafoError`: no se impacta
media verdad. Y lo que no se puede identificar no se impacta **ni se descarta en silencio**: sale
como `no_resuelto` con `origen: "events"` y el `motivo` (`precepto_no_indexado`, `precepto_ambiguo`,
`boe_ambiguo`, `sin_precepto`, `sin_clase_de_cambio`), que la CLI escribe también en `stderr` y en
`sin_identificar` del JSON.

## Comandos

```bash
python3 scripts/lg_grafo.py resolver                 # JSON: resumen + todos los eventos
python3 scripts/lg_grafo.py resolver --summary       # el mismo resumen, en texto
python3 scripts/lg_grafo.py impacto --cambio LIRPF_35_2006#art-24
python3 scripts/lg_grafo.py impacto --cambio LIRPF_35_2006#art-68.4 --summary
python3 scripts/lg_grafo.py impacto --events cambios.json          # eventos de otro módulo
python3 scripts/lg_grafo.py medir                    # antes/después en JSON
python3 scripts/lg_grafo.py medir --summary
```

`--root` apunta a otro repositorio (los tests lo usan) y `--no-cache` evita leer y escribir
`_target/lg_grafo/`. La CLI sale `0` si el trabajo termina y `2` si falta un cambio que impactar o si
un evento de entrada se contradice (dos clases de cambio distintas, o un BOE que no es el de la
fuente). Un cambio que no se puede identificar no rompe la ejecución: se informa por `stderr` y en
`sin_identificar`, y no produce impacto.

## Cómo se resuelve una cita

El primer intento es el del prototipo (`ruta_explicita`, `alias`, `use_for`,
`fuente_unica_del_precepto`, `ambito_del_modulo`, `heredado_del_modulo`). Solo si responde
`fuente_ambigua` o `sin_fuente` se aplican los tres modos nuevos, **y solo si coinciden en una
única norma**:

| Modo | Evidencia | Se lee de |
| :--- | :--- | :--- |
| `apartado_en_el_texto` | el apartado citado solo existe en una de las normas candidatas | cuerpo del precepto en `sources/` |
| `precepto_transcrito` | el documento transcribe `## Artículo N. Título` y ese título casa con el de una sola fuente | el propio fichero de `src/` o el ADR |
| `norma_en_la_seccion` | la sección **presenta** una sola norma candidata antes de la cita | encabezados y líneas previas del fichero |

Si dos modos deciden normas distintas, la cita queda sin resolver con motivo
`evidencia_en_conflicto` y el desacuerdo en `detalle`: no se desempata a dedo. Así quedan 125 en el
corpus actual, por ejemplo `docs/ADR/014-dudas-planner-iva-nucleo.md:317` («arts. 21.1.5.º»), donde
el apartado apunta a la LIVA y la sección a su reglamento (RIVA).

Tres detalles que cuestan citas y son deliberados:

- la norma tiene que estar **antes** de la cita en la sección. En
  `src/isd/tests/test_isd_donation_reductions_oracle.catala_en.md`, el apartado «0.1 La cadena del
  art. 20» habla del art. 20 del ISD y menciona la Ley 22/2009 **más abajo**; esa mención posterior
  no decide nada (la resuelve el apartado, que es la evidencia buena);
- el modo `norma_en_la_seccion` es el más débil de los tres y siempre sale con
  `review_required: true`: una sección que nombra una norma no demuestra que cada artículo suelto
  de la sección sea suyo;
- una cita sin candidatas en el fichero (no menciona ninguna fuente) se puede resolver por la norma
  que la sección presenta, pero también con revisión.

## Apartados

El apartado viaja en el nodo (`LIRPF_35_2006#art-24.1`), viene del `pin` que el prototipo ya
calculaba y se verifica contra los marcadores del texto transcrito (`1\.`, `1.`, `a)`): una mención
«en el apartado 6» dentro de un párrafo no acredita nada, el marcador sí. Estado del corpus:

| Apartados | Cifra |
| :--- | ---: |
| Citados en el corpus | 9 555 |
| Marcador confirmado en el texto | 7 614 |
| Sin marcador en el texto (revisar) | 1 939 |
| Sin cuerpo indexado que comprobar | 2 |

Un apartado que el texto no lleva no invalida el vínculo al precepto (el precepto existe) pero lo
marca para revisión y lo dice en `evidence`: `… no lleva el marcador del apartado 6`.

En el impacto, dos identificadores se solapan si uno es el otro o un apartado suyo: un cambio en
`art-24` alcanza a quien cita `art-24` y `art-24.6`; un cambio en `art-24.7` **no** alcanza a quien
cita `art-24.6`, pero sí a quien cita `art-24`.

## Remisiones, ciclos y procedencia

De los textos fijados se extraen las remisiones de cada precepto, con el marcador literal:

| Forma en el texto | Tipo | Norma |
| :--- | :--- | :--- |
| `el artículo 68.4 de esta Ley` | `articulo` | la propia, por el marcador |
| `el apartado 2 de este artículo` | `apartado` | la propia, mismo precepto |
| `los artículos 51 y 53` (sin nombrar ley) | `articulo` | la propia, por convención `ley_propia` |
| `el artículo anterior` / `siguiente` | `relativa` | el precepto anterior/siguiente del índice |
| `los apartados anteriores de este artículo` | `apartados_anteriores` | el mismo precepto: no genera arista |

`ley_propia` es una convención declarada, no una deducción: dentro del texto de una ley, una
referencia a un artículo sin norma es de esa ley. Deja de aplicarse cuando el precepto va con otra
norma («el artículo 3 de la Ley 8/1998»), que entonces queda como `remision_no_indexada` si esa
norma no está en `sources/`.

Los ciclos son entre **preceptos** (el apartado no parte el nodo del ciclo), se detectan por DFS con
colores y se informan canonizados, sin repetir el mismo bucle:

```
CCAA_ASTURIAS#art-20 → CCAA_ASTURIAS#art-24 → CCAA_ASTURIAS#art-20
LEY_31_2022_IPREM#art-64 → LIRPF_35_2006#art-81 → LEY_31_2022_IPREM#art-64
```

La clausura de impacto recorre las remisiones al revés con conjunto de visitados: un ciclo no cuelga
el recorrido, el primer camino que llega a un precepto es el más corto y cada precepto impactado
guarda su **procedencia** —la cadena de preceptos— y los **marcadores** que justifican cada salto.

## Impacto transitivo

```
precepto cambiado
  → preceptos que remiten a él (transitivo, con ciclos cortados)
    → reglas, tests y ADR que lo citan
      → scopes de otros módulos que usan ese scope (`Modulo.Scope`)
        → tests de esos scopes
```

Cada fila conserva `profundidad`, `procedencia` y si necesita revisión (toda la cadena transitiva lo
necesita; la asociación directa precepto→test de un scope, no). Cifras reales en el corpus actual:

| Cambio | Nodos impactados | Desglose |
| :--- | ---: | :--- |
| `LIRPF_35_2006#art-24` | 419 | 217 tests, 152 scopes, 36 módulos, 10 ADR, 4 reglas |
| `LIRPF_35_2006#art-68.4` | 402 | 178 tests, 108 reglas, 78 scopes, 35 módulos, 3 ADR |
| `LIRPF_35_2006#art-101.11` | 489 | 201 reglas, 173 tests, 53 módulos, 53 scopes, 9 ADR |

`--max-depth` corta la clausura (por defecto 4) y `max_nodos` la lista de filas (400 por cambio).
El impacto es «posible»: que un módulo cite el art. 24 no demuestra que lo implemente.

## Qué resuelve y qué no (medición completa)

Citas de `src/` y ADR, por motivo:

| Motivo | Antes | Después | Lectura |
| :--- | ---: | ---: | :--- |
| `fuente_ambigua` | 2 813 | 1 273 | 1 540 citas atribuidas por los tres modos nuevos |
| `sin_fuente` | 1 228 | 801 | 427 por la norma que presenta la sección |
| `evidencia_en_conflicto` | — | 125 | dos evidencias que no coinciden: se dejan para un humano |
| `precepto_no_indexado` | 2 285 | 2 285 | la fuente elegida no tiene el precepto: casi siempre otra ley |
| `fuente_sin_indice` | 1 | 1 | norma foral extraída de PDF, sin encabezados |
| **Total** | **6 327** | **4 485** | 1 842 citas atribuidas y 125 conflictos explícitos |

Aristas nuevas por modo: `norma_en_la_seccion` 416, `apartado_en_el_texto` 213,
`precepto_transcrito` 134 (2 340 ocurrencias de cita, porque una arista agrega varias).

Remisiones, que antes no se medían: 10 895 aristas (13 406 cláusulas del texto) y 2 334 sin atribuir
(`remision_no_indexada` 2 265, `remision_sin_norma` 69).

## Límites conocidos

- **El grafo sigue siendo de citas, no de semántica.** Un vínculo nuevo no demuestra que el módulo
  implemente el precepto; por eso los tres modos nuevos salen con `review_required: true` y con la
  evidencia al lado.
- **`norma_en_la_seccion` es contexto, no prueba.** Es el modo más débil y el que más atribuciones
  aporta (416). En `src/lirpf/2026/capital_gains_rules.catala_en.md:356` («la regla general del
  art. 34») la sección habla del Código Civil y la cita queda atribuida a él: puede ser el art. 34
  de la LIRPF. Está marcada para revisión; ese es el precio de no dejarla sin resolver.
- **El prototipo no se ha tocado.** `normative_impact.py` sigue resolviendo como antes y su
  `graph.unresolved` no cambia; este script re-resuelve por su cuenta. La diferencia entre los dos
  números es la medición de arriba.
- **`use_for` se aplica a nivel de precepto**, no de apartado: la entrada `LIRPF art. 101.11` del
  `MANIFEST` sigue llevando todas las citas del art. 101 a la instantánea, que es lo que hace el
  prototipo. Afinarlo es un cambio de contrato del `MANIFEST`, no de este script.
- **La enumeración de ciclos no está acotada por tamaño**: enumera los bucles elementales y sus
  variantes; en el corpus actual da 649 y el coste es lineal en aristas, pero un grafo mucho más
  denso pediría un tope.
- **El vocabulario de remisiones es el del BOE consolidado** (artículos, apartados, letras y
  disposiciones). «El precepto citado en la disposición adicional tercera» o una remisión a un
  reglamento no se extraen.
- **Rendimiento**: ≈45 s en frío y ≈40 s con la caché de `_target/lg_grafo/` (44 fuentes y 1 123
  ficheros). No está enganchado a `check_repo.py`: es una herramienta de auditoría, no una puerta.
- **Nada de esto se commitea como estado**: la instantánea y la caché viven en `_target/`. La
  versión de verdad sigue siendo el commit de legalize-es y el SHA-256 del `MANIFEST`.

## Tests

```bash
python3 tests/normative/test_lg_grafo.py     # 45 tests, sin red y sin Catala
python3 tests/normative/test_lg_contrato_r2.py   # contrato de cambio con el monitor
pytest tests/normative/                      # junto con los del prototipo
```

Construyen un repo mínimo con dos leyes que comparten un `art. 24` (una con apartados 1, 2, 6 y 7;
otra con 1 y 2 y otro título), seis módulos, dos tests y un ADR, y fijan: los tres modos de
resolución y que el desacuerdo quede sin resolver, que una norma nombrada después de la cita no
decida, que el apartado viaje en el nodo y se verifique, las cinco formas de remisión, la convención
`ley_propia`, los ciclos y su procedencia, el impacto hasta scopes/tests/ADR con profundidad, el
contrato de eventos (`null` donde falta el dato), la medición antes/después y los códigos de la CLI.

## Decisiones

El porqué de cada regla —y lo que se descartó— está en
[ADR-056](ADR/056-linea-lg19-grafo-de-citas-y-remisiones.md).
