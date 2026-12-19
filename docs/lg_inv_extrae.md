# Extracción de jerarquía y apartados (`scripts/lg_inv_extrae.py`, línea INV19 2/12)

`scripts/lg_inv_extrae.py` extrae de las fuentes fijadas en `sources/` la **jerarquía Markdown** del
texto consolidado y sus **apartados y letras**, cada uno con **ancla exacta** (línea, columna y
desplazamiento de caracteres) y **texto intacto** (el corte literal del fichero, con su `sha256`).

Extiende [`scripts/normative_impact.py`](NORMATIVE_IMPACT.md) —no lo reimplementa: usa su
`extract_source`, su `describe_source` y su `parse_precept_heading`— y reutiliza de
[`scripts/lg_grafo.py`](lg_grafo.md) los marcadores de apartado (`APARTADO_NUM_RE`,
`APARTADO_LETRA_RE`) y el formato del identificador (`NORMA#art-24.1.a`), para que las dos salidas
no puedan discrepar sobre qué es un apartado.

No edita `sources/` ni `src/`, no modela Derecho, no resuelve citas ni remisiones (eso es
`lg_grafo.py`) y no clasifica ni encola (eso es `lg_backlog.py` y `lg_cola.py`). Lo que no puede
ubicar se emite con su motivo, nunca se descarta.

## Contrato de eventos

`run(root: pathlib.Path, events: list[dict]) -> list[dict]`, offline y determinista. Cada evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"inv_extrae"` |
| `boe_id` | identificador BOE de la fuente, o `null` |
| `article` | precepto con apartado si lo hay (`CCAA_CATALUNA#art-684-2.5.a`), o `null` |
| `tax_year` | ejercicio de la fuente (`int`) o `null` |
| `source_commit` | commit fijado de la fuente en `sources/MANIFEST.json`, o `null` |
| `evidence` | lista de cadenas `fichero:línea[:columna] …` con el hecho que sostiene el evento |
| `review_required` | `true` cuando el ancla no basta para dar la extracción por buena |
| `payload` | objeto; `payload.tipo` dice qué es el evento |

| `payload.tipo` | Trae | Cuándo |
| :--- | :--- | :--- |
| `fuente` | `source_id`, `path`, `estructura`, `sha256`, `preceptos`, `unidades`, `encabezados`, `avisos` | una fuente fijada analizada |
| `estructura` | `source_id`, `nivel`, `titulo`, `ancestro`, `es_precepto` | un encabezado Markdown |
| `precepto` | `source_id`, `key`, `label`, `kind`, `number`, `suffix`, `qualifier`, `titulo`, `jerarquia`, `unit_path` (`[]`), `linea`, `linea_fin`, `ancla`, `offset`, `offset_fin`, `texto`, `texto_sha256`, `cuerpo_sha256`, `caracteres`, `unidades`, `notas`, `motivos` | un precepto del índice |
| `unidad` | `source_id`, `key`, `nivel` (`apartado`/`letra`/`ordinal`), `marcador`, `unit_path`, `linea`, `columna`, `linea_fin`, `ancla`, `offset`, `offset_fin`, `texto`, `texto_sha256`, `caracteres`, `serie`, `repite_identificador_de`, `motivos` | un apartado, letra u ordinal |
| `duplicado` | `source_id`, `key`, `lineas`, `motivo` | dos encabezados con la misma clave en la misma fuente |
| `sin_indice` | `source_id`, `path`, `motivo` | la fuente no trae encabezados (extracción de PDF) |
| `no_extraido` | `solicitado`, `motivo`, `detalle` | se pidió un precepto que no se puede extraer |

`run` acepta eventos de entrada con `article` (`NORMA#art-684-2`, `art-24.1` o `art-24`) —y
opcionalmente `payload.source_id`— y limita la extracción a esos preceptos: es la forma de
encadenarlo con `lg_grafo.py` sin acoplarse a su payload (solo se leen esos dos campos; la lista de
entrada no se toca). Sin eventos de entrada, extrae el corpus entero.

## Comandos

```bash
python3 scripts/lg_inv_extrae.py extraer --summary                    # recuento del corpus
python3 scripts/lg_inv_extrae.py extraer --articulo CCAA_CATALUNA#art-684-2
python3 scripts/lg_inv_extrae.py extraer --articulo LIRPF_35_2006#art-24 --sin-texto
python3 scripts/lg_inv_extrae.py extraer --events cambios.json --out _target/lg19/extrae.json
```

`--root` apunta a otro repositorio (los tests lo usan), `--sin-texto` deja `texto: null` y conserva
la huella, `--summary` da el recuento en texto y `--out` escribe el informe. La CLI sale `0` si el
trabajo termina y `2` si algún precepto pedido no se ha podido extraer.

Coste medido en este repo (44 fuentes, 8 083 preceptos): ≈6 s y 81 MB de JSON con texto, 50 MB con
`--sin-texto`. No escribe estado derivado: no hay caché que se quede obsoleta.

## Jerarquía

Cada encabezado del fichero (`#` libro, `##` título, `###` capítulo, `####` sección, `#####`
subsección) se emite con su nivel, su línea y la cadena de encabezados que lo contiene, y cada
precepto viaja con esa cadena:

```
jerarquía: LIBRO SEXTO. Relativo a los tributos cedidos › TÍTULO VIII. Obligaciones formales y
normas de aplicación (artículo 681-1 - artículo 684-2) › CAPÍTULO IV. Obligaciones formales en los
tributos sobre el juego
```

El frontmatter YAML no cuenta como encabezado. Un encabezado de nivel 6 que **no** es un precepto
(`###### ANEXO. …`) se emite como `estructura` con `review_required: true`: el índice del registro
no lo ve y alguien tiene que decidir qué es.

## Apartados, letras y ordinales

De los marcadores los define `lg_grafo.py`, y de ahí sale `unit_path`:

| Forma en el texto | `nivel` | `unit_path` |
| :--- | :--- | :--- |
| `1\.` / `1.` | `apartado` | `["1"]` |
| `a)` | `letra` | `["1","a"]` (dentro del apartado 1) |
| `1.º` | `ordinal` | `["1","a","1º"]` |

Tres reglas de anidamiento, y ninguna inventa texto:

1. el **ordinal** cuelga del apartado y la letra en curso;
2. la **letra** cuelga del apartado vigente, y dentro de cada apartado la serie vuelve a `a`;
3. el **número** continúa la serie de apartados; si no la continúa, es una enumeración anidada en el
   apartado o la letra en curso (el texto consolidado numera así algunos bloques, p. ej. el art. 52
   de la ley andaluza del juego) y se queda ahí mientras siga la serie anidada.

El identificador del evento es `NORMA#clave.ruta`: `RGAT_1065_2007#art-54-bis.2.a`. El apartado del
ordinal se escribe sin punto (`3.º` → `3º`) para no partir el identificador, que usa el punto como
separador de niveles.

El texto de una unidad va **desde su marcador hasta el marcador siguiente que no anida en ella** (o
el final del precepto) y **no incluye la nota** `> <small>` de consolidación: la nota es una
acotación al margen del precepto entero, no texto de su última letra. La nota sigue estando en el
`texto` del precepto y su línea aparece en `payload.notas`.

## Texto intacto: qué se puede comprobar

El texto de cada precepto y de cada unidad es el corte `fuente.texto[offset:offset_fin]`, sin
normalizar, sin recortar el interior y sin reescribir nada. Tres comprobaciones lo sostienen, y las
tres están en los tests:

- `texto == fuente[offset:offset_fin]` carácter a carácter, y `texto_sha256 == sha256(texto)`;
- `cuerpo_sha256` del precepto **coincide con el `sha256` que guarda el registro**
  (`preceptos[].sha256` de `normative_impact`) para los 167 preceptos de la fuente catalana:
  el corte literal y la huella del prototipo no pueden divergir;
- `ancla` (`fichero:línea:columna`) apunta al marcador: `linea[columna-1:]` empieza por el marcador
  tal y como está escrito (`1\.`, `a)`, `1.º`).

## Artículo compuesto y cualificativo: el arreglo en `normative_impact.py`

El índice del prototipo truncaba el identificador: `Artículo 684-1` y `Artículo 684-2` daban los dos
`art-684`, y `Artículo 177 sexies` daba `art-177`. Con dos preceptos en la misma clave, uno se come
al otro en `_precept_map`, `_source_has_precept` y el grafo, y nadie se entera. El arreglo está en
`scripts/normative_impact.py`, es el único fichero de otro rol que se toca, y **no cambia ninguna
clave que antes fuera correcta**:

| Caso | Antes | Ahora |
| :--- | :--- | :--- |
| `Artículo 684-1` / `684-2` | `art-684` (los dos) | `art-684-1`, `art-684-2` |
| `Artículo 177 sexies` | `art-177` | `art-177-sexies` |
| `Artículo 1976` | `art-?1976` | `art-1976` |
| `Artículo 24`, `54 bis`, `DA 61`, `DF única` | `art-24`, `art-54-bis`, `da-61`, `df-unico` | **igual** |
| `arts. 24 a 26` | `art-24`, `art-25`, `art-26` | **igual** |
| `arts. 41-42` (rango con guion) | `art-41` | **igual** |
| `Artículo 301 a 324.` (encabezado de rango) | `art-301` | **igual** |

Cómo se decide, sin adivinar:

- **Sufijo compuesto.** `684-2` se toma como parte del número solo cuando la parte de detrás es menor
  que la base (`611-1`, `684-2`). Con la parte mayor (`arts. 41-42`) el guion separa un rango y la
  cita se queda en el primer artículo, como antes: en el corpus hay 2 636 menciones con guion y solo
  4 tienen la parte mayor.
- **Cualificativo en un encabezado.** Es la palabra suelta que va delante del punto del título
  (`177 sexies. Asistencia…`), así que se reconoce por su forma y no por una lista: una lista cerrada
  es lo que volvería a truncar el próximo `duotricies`.
- **Cualificativo en una cita.** Ahí sí hay tabla (`QUALIFIER_WORDS`, 41 formas del BOE), porque
  detrás de `art. 24` va cualquier palabra del español: en `src/` y `docs/ADR/` hay 271 distintas
  (`exige`, `suma`, `sobre`, `gala`…). Aceptarlas inventaría artículos que no existen.
- **Cuatro cifras.** `\d{1,4}(?!\d)`: el Código Civil llega al art. 1976 y con tres cifras el número
  se partía (`art-?1976`, una clave provisional que no resolvía ninguna cita).
- **`CDCAT`.** El `use_for` de la instantánea catalana dice `Libro sexto CDCAT art. 684-2`; la sigla
  no estaba en el alias ni en el pre-filtro de raíces, así que la entrada quedaba en
  `no_interpretados`. Con las dos cosas, la instantánea `pre2027` cubre `CCAA_CATALUNA#art-684-2`,
  que es lo que el `MANIFEST` declara.

Medición del arreglo sobre las fuentes fijadas y el corpus de `src/`+ADR (comparado con el módulo
anterior, ejecutado en paralelo sobre el mismo corpus):

| Medición | Antes | Después |
| :--- | ---: | ---: |
| Claves de precepto distintas | 7 579 | **8 049** |
| Claves de precepto que se pisan | 94 | **33** |
| Líneas de `src/`+ADR con la clave de cita cambiada | — | 3 502 (de 54 186 ocurrencias) |
| Claves de cita nuevas y distintas | — | 138 |
| `use_for` del `MANIFEST` interpretados | 8 de 9 | **9 de 9** |
| Fuente catalana: claves distintas / que se pisan | 30 / 15 | **166 / 1** |

Las 33 claves que se siguen pisando son duplicados **del propio texto**, y ahora se ven:
`Artículo 632-28` está dos veces en el Código tributario de Cataluña (líneas 1313 y 1341),
`Disposición final única` aparece dos veces donde la ley trae anexo, y en el Código Civil los
encabezados de rango (`Artículo 301 a 324.`) comparten clave con el artículo suelto. El único
fichero que gana colisiones es ese último (1 → 2), y a cambio el resto baja de 94 a 33.

## El caso del ticket, sobre las fuentes fijadas

```
sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:2285  ###### Artículo 684-1. Obligaciones formales…
sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:2291  ###### Artículo 684-2. Obligación de suministro…
```

- `CCAA_CATALUNA#art-684-1` y `CCAA_CATALUNA#art-684-2`: dos eventos, dos anclas, dos huellas de
  texto distintas (1 385 y 457 caracteres; el segundo es `(Derogado)` desde el 1 de febrero de 2027 y
  su instantánea `pre2027` es la que rige en 2026).
- `RGAT_1065_2007#art-54`, `art-54-bis`, `art-54-ter`, `art-55`, `art-56` y `art-57`: seis preceptos
  distintos en `sources/lgt_58_2003/2026/BOE-A-2007-15984.md`, con el `54 bis` en 8 apartados, 3 de
  ellos con letras (`2.a` a `2.d`, `6.a` a `6.d`, `8.a` a `8.d`), y 20 unidades en total.
- Las disposiciones salen con su clave (`da-61`, `df-unico`, `dt-1`…) y su `unit_path` vacío en el
  precepto; sus apartados, como unidades (`RGAT_1065_2007#da-1.1`).

## Qué se marca para revisión

`review_required` no significa «mal extraído»: significa que el ancla es exacta pero la lectura del
texto es una hipótesis. Estado del corpus (38 829 eventos, 2 230 marcados, 5,7 %):

| Motivo | Unidades | Qué es |
| :--- | ---: | :--- |
| `identidad_repetida` | 1 585 | el texto repite un marcador bajo el mismo padre (listas de letras que reinician sin numeración, bloques repetidos): el identificador no es único y se dice |
| `numeracion_no_continua` | 842 | hueco o reinicio en la serie (`1, 3`; `a, b, a`) |
| `ordinal_no_interpretable` | 141 | el ordinal escrito no está en la tabla del BOE (clave `art-?…`) |
| `marcador_repetido` | 43 | dos marcadores iguales seguidos |
| `clave_repetida_en_la_fuente` | 33 | dos encabezados dan la misma clave; se informan con sus dos líneas |
| `encabezado_fuera_del_nivel_boe` | 1 | un precepto que no va a nivel 6 |
| `sin_encabezados` | 1 | la norma foral extraída de PDF |

Las columnas de `motivos` no se deduplican a la baja: una unidad puede llevar `marcador_repetido` y
`numeracion_no_continua` a la vez, y el recuento por motivo cuenta marcas, no unidades.

## Límites conocidos

- **El anidamiento es una lectura, no un dato.** El texto consolidado no dice si un `1.` es un
  apartado nuevo o una enumeración dentro de una letra; las tres reglas de arriba son la convención
  declarada, y lo que no cuadra sale marcado. Un texto con otra convención pedirá otra regla.
- **Un marcador repetido no se renumera.** Donde el texto repite `a)` bajo el mismo apartado, el
  `article` se repite: se marca con `identidad_repetida` y con la línea de la primera aparición, pero
  no se inventa un componente (`a#2`) que la ley no escribe.
- **Los encabezados de rango siguen indexándose como su primer artículo** (`Artículo 301 a 324.` →
  `art-301`), como antes; ahora eso se ve como `duplicado` en vez de perderse. Tratarlos como
  contenedor es un cambio del índice del prototipo, no de este módulo.
- **Las citas solo reconocen el cualificativo tabulado.** Un `art. 24 <palabra>` cuya palabra no esté
  en `QUALIFIER_WORDS` se queda en `art-24`, como antes. La tabla cubre las 41 formas que aparecen en
  las fuentes fijadas.
- **No hay remisiones ni citas aquí.** Que un artículo tenga 8 apartados no dice nada de lo que
  implementa el repo: eso lo resuelve `lg_grafo.py` y lo juzga una persona.
- **El registro no se cachea.** `run` vuelve a leer las 44 fuentes en cada llamada (≈6 s) a cambio de
  no arrastrar estado obsoleto; `_target/` no se escribe.
- **No está en `check_repo.py`.** Es auditoría, no puerta de CI, igual que el prototipo. La puerta de
  alcance de `.github/workflows/legalize.yml` de la base admite `scripts/lg_[a-z]+.py`, que no cubre
  el guion bajo de este nombre; la ampliación a `[a-z0-9_]+` vive en la rama de la ronda 2 de la
  línea (`feat/lg19-r2-contrato`) y no se toca aquí.
- **La nota de límite de `docs/lg_temporal.md`** («`normative_impact.py` colapsa `Artículo 684-1` y
  `Artículo 684-2` en `art-684`») deja de ser cierta con este cambio; actualizarla es de esa rama.
- **`lg_cola.normalise_article` sigue truncando** `art-684-2` a `art-684` al leer un `article` de un
  evento. No se toca aquí (no es fichero de esta tarea) y conviene alinearlo.

## Tests

```bash
python3 tests/normative/test_lg_inv_extrae.py                      # 62 tests, sin red y sin Catala
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"   # la línea entera (431)
python3 -m unittest discover -s tests/normative -p "test_*.py"      # con el prototipo (477)
```

Construyen un repo mínimo con cuatro fuentes —una ley con artículo compuesto, una con los artículos
54 a 57 y un hueco de numeración, una sin encabezados y una con una clave repetida y un anexo— y,
además, se apoyan en las **fuentes fijadas** del repo para el caso del ticket (se saltan si faltan).
Fijan: que `684-1` y `684-2` son dos preceptos con texto y huella distintos, que las claves de
siempre y los rangos no cambian, que los 41 cualificativos del BOE dan clave propia y que una palabra
cualquiera detrás del número no lo es, que el `use_for` del `MANIFEST` resuelve `684-2` a su
instantánea `pre2027`, la jerarquía y su cadena, los `unit_path` de apartados, letras y ordinales, el
ancla exacta, el corte literal contra la fuente, la coincidencia de huellas con el registro, el hueco
de numeración, el marcador y la identidad repetidos, la clave duplicada, la fuente sin índice, el
precepto pedido que no existe, los ocho campos del contrato, la determinación, y los códigos de
salida y las opciones de la CLI.

## Decisiones

El porqué del arreglo del índice y de la frontera entre «lo que se puede afirmar» y «lo que se marca»
está en el propio código (constantes `QUALIFIER_WORDS`, `NUMBERED_RE`, `numerar_unidades`) y en la
tabla de arriba. Se consultó la rama `feat/lg19-r2-contrato` con `git show` para no divergir del
contrato de cambio (`payload.cambio`, `source_id`, `boe_id` y `tax_year` en el evento); no se fusiona
ninguna rama de la ronda 2 en esta.
