# INV19 — vigencia por ejercicio y fecha de conocimiento (`scripts/lg_inv_vigencia.py`)

`scripts/lg_inv_vigencia.py` contesta, para una unidad del inventario INV19 —el identificador
completo del precepto (`art-24`, `art-684-2`, `da-61`) más su `unit_path` de apartado o letra—,
tres preguntas que la oleada necesita antes de leer texto alguno:

1. **qué redacción del corpus fijado rige** en el ejercicio consultado (o en su `as_of`);
2. **qué se podía conocer** en la fecha de conocimiento declarada;
3. **qué tramos no se pueden demostrar** con `sources/` y, por tanto, bloquean la respuesta.

Es el **adaptador** entre el contrato de eventos de INV19 y el de LG19. No reimplementa la
decisión: `scripts/lg_temporal.py` ya selecciona la redacción, deduce las fases por huella
SHA-256, clasifica la retroactividad y emite las lagunas. Este módulo traduce el identificador y
el grano de INV19, aplica la fecha de conocimiento, controla las **versiones desconocidas** del
consumidor y convierte todo eso en un `estado` explícito.

| Pieza | De dónde sale |
| :--- | :--- |
| redacción aplicable, rol, cobertura, vigencia | `lg_temporal.resolve` |
| fases del precepto y lagunas | `lg_temporal.resolve` |
| efectos por precepto y clase de retroactividad | `lg_temporal.resolve` |
| `art-24` → cita `art. 24` y grano de la `unit_path` | este módulo |
| fecha de conocimiento aplicada a la redacción elegida | este módulo |
| versiones desconocidas, versión esperada y `estado` | este módulo |

Como el resto de la familia `lg_*`, es una herramienta de auditoría: no edita `sources/` ni
`src/`, no escribe ficheros y no sustituye a la revisión del rol 3 (`AGENTS.md` §2).

## Contrato de eventos

`run(root: pathlib.Path, events: list[dict]) -> list[dict]` es offline y determinista: lee
`sources/MANIFEST.json` y los ficheros fijados bajo `root` y no escribe nada.

Cada evento —de entrada y de salida— tiene exactamente las claves del formato LG19:

| Clave | Tipo | Contenido |
| :--- | :--- | :--- |
| `kind` | `str` | `"inv_vigencia"` |
| `boe_id` | `str` | identificador del BOE de la norma (`BOE-A-2006-20764`) |
| `article` | `str` | **identificador completo** de INV19: `art-24`, `art-684-2`, `da-61` |
| `tax_year` | `int` o `null` | ejercicio consultado (admite `"2026"`) |
| `source_commit` | `str` o `null` | commit de la redacción aplicable; `null` si no hay ninguna |
| `evidence` | `list[str]` | hechos citables del `MANIFEST`, del fichero y de la nota |
| `review_required` | `bool` | la respuesta está bloqueada (ver «Bloqueos») |
| `payload` | `object` | en la entrada, las opciones; en la salida, el resultado |

Un dato que falta es `null`, nunca un valor supuesto.

### Entrada: opciones de la consulta (`payload`)

| Clave | Tipo | Efecto |
| :--- | :--- | :--- |
| `unit_path` | `list[str]` | apartado/letra de la unidad; `[]` (o ausente) = el precepto entero |
| `as_of` | `YYYY-MM-DD` o `null` | fecha de consulta; por defecto, el cierre del ejercicio |
| `knowledge_date` | `YYYY-MM-DD` o `null` | fecha de conocimiento (ver «Conocimiento») |
| `known_source_ids` | `list[str]` o `null` | versiones que el consumidor ya tiene fijadas |
| `expected_source_id` | `str` o `null` | versión que el consumidor cree aplicable |
| `etiqueta` | `str` o `null` | nombre libre del caso, se copia en el resultado |

`payload.reformas` —la simulación de reformas— es de LG19 y este módulo no la reexpone: para
simular se usa `lg_temporal.py` directamente.

## Identificador y grano de la `unit_path`

`article` es el identificador completo de INV19, que coincide con la clave canónica de LG19:
`<kind>-<número>[-<sufijo>|-<cualificador>]`, con `kind` en `art`, `da`, `dt`, `dd`, `df`. Se
traduce a la cita que LG19 entiende (`art-24` → `art. 24`, `art-684-2` → `art. 684-2`,
`da-61` → `DA 61.ª`) y se **comprueba de vuelta** contra la clave y el `pin` que devuelve LG19: si
LG19 lee otro precepto, el evento se bloquea en vez de responder por el artículo equivocado.

`unit_path` es una lista de tramos, del más grueso al más fino: `[]` el artículo, `["1"]` el
apartado 1, `["1","a"]` la letra a del apartado 1. LG19 solo puede expresar **un apartado**
numérico sin anidar —su `pin` descarta las letras y une los números, así que `24.1.2` acabaría en
`pin 12`— y por eso el adaptador se detiene donde LG19 llega:

| `unit_path` | Grano que se resuelve | `estado` |
| :--- | :--- | :--- |
| `[]` | el precepto | `resuelto` |
| `["1"]` | el apartado 1 | `resuelto` |
| `["1","a"]` | el apartado 1, con bloqueo por letra | `bloqueado` |
| `["1","2"]` | el apartado 1, con bloqueo por anidamiento | `bloqueado` |
| `["a"]`, `"1"`, `[1]` | nada | `bloqueado` |

Una letra **no** se resuelve como si estuviera probada: la huella que LG19 compara es la del
**cuerpo del artículo** y sus notas se filtran por apartado, de modo que la vigencia de una letra
no se puede demostrar con el corpus fijado. El adaptador devuelve la del apartado que la
contiene —para que el revisor pueda leer el texto y decidir— y bloquea el evento con
`unidad_mas_fina_que_el_apartado`. La respuesta nunca finge el grano que no tiene: `precepto.grano`
y `precepto.pin` dicen qué se resolvió realmente, y `unit_path` conserva lo pedido.

## Salida: el `payload` del resultado

| Clave | Contenido |
| :--- | :--- |
| `estado` | `resuelto` o `bloqueado` |
| `source_id` | redacción aplicable (o candidata, si el evento está bloqueado); `null` si no hay |
| `unit_path` | la ruta pedida, normalizada |
| `precepto` | `identifier`, `key`, `kind`, `numero`, `sufijo`, `cualificador`, `cita_lg19`, `etiqueta`, `grano`, `pin` |
| `consulta` | `tax_year`, `as_of`, `devengo`, `knowledge_date`, `ejercicio`, `etiqueta` |
| `norma` | `boe_id`, `title`, `ccaa`, `entradas`, `instantaneas` |
| `vigencia` | `desde`, `hasta`, `desde_evidencia`, `entry_into_force`, `rol`, `cobertura`, `motivo` |
| `fases` | `desde`, `hasta`, `source_id`, `rol`, `motivo`, `detalle`, `review_required`, `es_la_del_devengo` |
| `retroactividad` | `clase`, `efectos`, `afecta_al_ejercicio`, `review_required`, `detalle` |
| `conocimiento` | `fecha`, `ancla`, `conocida`, `motivo`, `reformas_posteriores` |
| `versiones` | las redacciones fijadas con su rol, vigencia, `use_for`, presencia del precepto y si son la aplicable |
| `versiones_desconocidas` | las que el consumidor no declaró, con sus tramos |
| `lagunas` | tramos sin redacción demostrable, tal como los emite LG19 |
| `avisos` | divergencias del corpus (`huella_divergente`, `tax_year_no_casa_con_vigencia`, ...) |
| `bloqueos` | `motivo`, `origen` (`inv19` o `lg19_temporal`) y `detalle` |
| `revision` | `requiere` y `motivos` (lista ordenada) |

`rol` y `cobertura` son los de LG19 (`vigente_del_ejercicio`, `vigente`, `reforma_futura`,
`derogada`, `sin_redaccion` / `use_for_del_ejercicio`, `vigencia_declarada`,
`sin_redaccion_vigente_fijada`). Un evento bloqueado **sí** devuelve `source_id`: es la candidata
—la redacción más cercana que el corpus fija—, no una respuesta demostrada.

## Conocimiento

La fecha de conocimiento no selecciona la redacción —eso lo hace LG19 con el ejercicio y el
`as_of`—, sino que decide si **el texto aplicable se podía conocer** en esa fecha. El ancla es la
fecha que la propia nota del precepto atribuye a la norma que lo modifica (la más reciente de las
fechadas); si no hay ninguna nota fechada, la `publication_date` del frontmatter. No se usan
`source_updated_at`, `retrieved_at` ni el `mtime` del fichero: no son fechas de publicación ni de
efectos.

| `conocimiento.conocida` | Cuándo | `motivo` |
| :--- | :--- | :--- |
| `true` | el ancla no es posterior a `knowledge_date` | `texto_publicado_antes_de_la_fecha_de_conocimiento` |
| `false` | el ancla es posterior: la redacción incorpora una reforma que aún no se había publicado | `reforma_publicada_despues_de_la_fecha_de_conocimiento` |
| `null` | no hay `knowledge_date`, o no hay fecha escrita que sitúe el texto | `sin_fecha_de_conocimiento` / `sin_fecha_que_situe_el_texto` |

Con `conocida: false` el evento se **bloquea** (`vigencia_no_conocida_en_la_fecha_de_conocimiento`)
en lugar de dar por aplicable un texto que el consumidor no podía leer, y
`conocimiento.reformas_posteriores` enumera las normas publicadas después con su fecha de efectos.

## Versiones desconocidas

Dos sentidos, ambos explícitos:

- **Del consumidor** (`known_source_ids`): toda versión que aparezca en la respuesta —la aplicable
  o cualquier fase— y no esté en la lista se informa en `versiones_desconocidas` con sus tramos
  (`desde`, `hasta`, `motivo`), si es la aplicable y si el `MANIFEST` la fija. Si la **aplicable**
  es desconocida, el evento se bloquea (`version_aplicable_no_declarada`): no se puede consumir un
  texto que no se tiene.
- **Del `MANIFEST`** (`expected_source_id`): si el consumidor espera una versión que el `MANIFEST`
  no fija, o que no es la que rige, el evento se bloquea
  (`version_esperada_no_fijada_en_el_manifest` / `version_esperada_no_coincide`). Si coincide, no
  añade nada: la respuesta ya lo dice.

Sin `known_source_ids` no hay nada que reprochar y `versiones_desconocidas` es `[]`: el módulo no
supone qué versiones tiene el consumidor.

## Bloqueos

`review_required` y `estado` salen de una sola cosa: la lista `bloqueos`. Se bloquea cuando

| `motivo` | Cuándo |
| :--- | :--- |
| `evento_ilegible` | el evento de entrada no es un objeto |
| `articulo_no_interpretable` | el identificador no es la forma de INV19, o LG19 lee otro precepto |
| `unit_path_no_interpretable` | la ruta no es una lista de tramos no vacíos, o no empieza por apartado |
| `unidad_mas_fina_que_el_apartado` | hay letra o anidamiento: LG19 no puede probarlo |
| `fecha_de_consulta_ilegible` / `fecha_de_conocimiento_ilegible` | la fecha escrita no es ISO válida |
| `consulta_sin_ejercicio_ni_fecha` | no hay `tax_year` ni `as_of`: la pregunta no está acotada a un periodo |
| `vigencia_ambigua_por_use_for_duplicado` | dos instantáneas declaran el precepto para el mismo ejercicio |
| `vigencia_ambigua_por_misma_fecha_de_vigencia` | dos redacciones fijadas con la misma fecha de vigencia y el precepto presente |
| `versiones_declaradas_ilegibles` | `known_source_ids` no es una lista de cadenas, o `expected_source_id` no es una cadena |
| `version_aplicable_no_declarada` | la redacción aplicable no está en `known_source_ids` |
| `version_esperada_no_fijada_en_el_manifest` | `expected_source_id` no existe en el `MANIFEST` |
| `version_esperada_no_coincide` | `expected_source_id` existe pero no es la aplicable |
| `vigencia_no_conocida_en_la_fecha_de_conocimiento` | el ancla del texto es posterior a la fecha de conocimiento |

Los motivos que ya emite LG19 se copian sin reinterpretarlos, con `origen: lg19_temporal`:
`norma_no_fijada`, `precepto_no_indexado_en_ninguna_redaccion`, `precepto_derogado`,
`devengo_en_periodo_sin_redaccion_fijada`, `cambio_de_redaccion_sin_fecha_declarada`,
`reforma_retroactiva_en_el_periodo_consultado`, ... Una laguna de LG19 que no toca el devengo se
informa en `lagunas` pero **no** bloquea: es el mismo criterio que LG19 documenta.

`bloqueos` se deduplica por `motivo` conservando el primero —los del adaptador van antes—, y
`revision.motivos` los resume ordenados.

## Casos verificados

| Caso | Entrada | Resultado |
| :--- | :--- | :--- |
| IRPF art. 24, 2026 (`pre2027`) | `article: art-24`, `tax_year: 2026` | `LIRPF_35_2006_PRE2027_A`, vigencia `2026-11-26 → 2027-01-01`, `resuelto`; `source_commit` `dd330ae0…` |
| IRPF art. 68.1, 2012 | `article: art-68`, `unit_path: ["1"]`, `tax_year: 2012` | `LIRPF_35_2006_PRE2013`, vigencia `2012-10-31 → 2013-01-01`, `resuelto`; clase `retroactiva` informada sin bloquear |
| IRPF art. 24, 2027 | `article: art-24`, `tax_year: 2027` | `LIRPF_35_2006`, `vigente`, `hasta: null`, `resuelto` |
| IRPF art. 24, 2027, conocimiento 2026-06-01 | `knowledge_date: 2026-06-01` | `bloqueado`: ancla `2026-10-06` (Real Decreto-ley 29/2026) posterior a la fecha de conocimiento |
| IRPF art. 24 letra a | `unit_path: ["1","a"]` | `bloqueado`: `unidad_mas_fina_que_el_apartado`; devuelve el apartado 1 y su `source_id` |
| IRPF art. 24, 2026, versión esperada `LIRPF_35_2006` | `expected_source_id` | `bloqueado`: `version_esperada_no_coincide` |
| IRPF art. 500 | `article: art-500` | `bloqueado`: `precepto_no_indexado_en_ninguna_redaccion`, `source_id: null` |
| Cataluña art. 684-2, 2026 | `boe_id: BOE-A-2024-6951` | `CCAA_CATALUNA_PRE2027_A`, `hasta: 2027-02-01`, `resuelto` |
| Cataluña art. 684-2, 2027 | `tax_year: 2027` | `bloqueado`: `precepto_derogado`, `rol: derogada` |
| LIRPF DA 61.ª, 2026 | `article: da-61` | `bloqueado`: `reforma_retroactiva_en_el_periodo_consultado` (tramo `2026-01-01 → 2026-02-17`) |

## CLI

```bash
# Casos de referencia (los de la tabla anterior), JSON por stdout
python3 scripts/lg_inv_vigencia.py --cases --pretty

# Un evento suelto
python3 scripts/lg_inv_vigencia.py --event '{"kind":"inv_vigencia","boe_id":"BOE-A-2006-20764",
  "article":"art-24","tax_year":2026,"payload":{"unit_path":[],"as_of":"2026-12-31"}}'

# Un fichero con eventos (lista) o stdin; --check sale 1 si algún evento está bloqueado
python3 scripts/lg_inv_vigencia.py --events consultas.json
python3 scripts/lg_inv_vigencia.py --events - --check < consultas.json
```

`--root` fija la raíz del repo (por defecto, el directorio actual). La salida es
`{"schema": "quod.inv.vigencia/1", "kind": "inv_vigencia", "events": [...], "summary": {"eventos",
"bloqueados", "resueltos", "versiones_desconocidas"}}`.

Códigos de salida: `0` correcto; `1` con `--check` cuando algún evento está bloqueado; `2` error
de uso o JSON ilegible.

## Límites conocidos

- **No es una puerta de CI.** No está enganchado a `check_repo.py`: es auditoría, como
  `lg_temporal.py`.
- **El grano máximo demostrable es el apartado.** La letra se bloquea a propósito; ver «Identificador
  y grano de la `unit_path`». Aceptar la respuesta del apartado que la contiene es decisión del
  revisor, no del módulo.
- **El identificador es el de INV19, no prosa.** `art. 24` no se acepta: la unidad del inventario es
  `art-24`. La traducción se valida contra LG19 y un desacuerdo bloquea.
- **La fecha de conocimiento no crea variantes de texto.** Dice si el texto aplicable era conocible;
  no reconstruye lo que un consumidor concreto sabía de cada apartado.
- **El ancla del conocimiento es la de la nota, no la del BOE.** No se consulta el diario ni se
  reconstruye la publicación real: si la nota no fecha la norma, se usa la `publication_date` del
  frontmatter y, si tampoco hay, `conocida` queda `null`.
- **Las ambigüedades del corpus se detectan, no se resuelven.** Si dos instantáneas compiten por el
  mismo ejercicio o comparten fecha de vigencia, el evento se bloquea en lugar de elegir por orden
  del `MANIFEST`.
- **No hay umbral de aceptación fijado.** El módulo dice qué está bloqueado y por qué; decidir si un
  bloqueo es aceptable es del rol 3 (`AGENTS.md` §2).

## Tests

```bash
python3 tests/normative/test_lg_inv_vigencia.py   # 74 tests, sin red y sin Catala
pytest tests/normative/                           # junto al resto de tests normativos
```

Fijan el contrato de eventos, que la resolución es la de LG19 (contraste directo contra
`lg_temporal.resolve`), la traducción del identificador completo, el grano de la `unit_path` y sus
bloqueos, la fecha de conocimiento en los dos sentidos, las versiones desconocidas del consumidor y
la versión esperada, las ambigüedades del corpus (dos `use_for` para el mismo ejercicio, dos
redacciones con la misma fecha), la retroactividad que toca y que no toca el ejercicio, los casos
reales de IRPF (2026 `pre2027`, 2012 art. 68.1, 2027), el artículo compuesto catalán, la derogación,
que `run()` no escribe nada en el árbol y los códigos de salida de la CLI.
