# LG19 — versiones históricas y reformas simuladas (`scripts/lg_temporal.py`)

`scripts/lg_temporal.py` contesta una pregunta concreta: **para este precepto, este ejercicio y
esta fecha de consulta, ¿qué redacción del texto fijado se aplica, desde cuándo y hasta cuándo, y
qué parte no se puede demostrar con el corpus de `sources/`?**

Es el primer módulo de la familia `lg_*`. Comparte con los demás (LG20 y siguientes) el contrato
común de eventos y no reimplementa nada de `scripts/normative_impact.py`: reutiliza su lector de
frontmatter, su analizador de fechas y su clasificador de notas, y añade lo que a ese registro le
falta —la **selección por ejercicio**, las **fases por precepto** y la **simulación**.

Como el registro de `docs/NORMATIVE_IMPACT.md`, es una herramienta de auditoría: no edita
`sources/` ni `src/`, no escribe ficheros y no sustituye a la revisión del rol 3 (`AGENTS.md` §2).

## Los tres conceptos que no se mezclan

| Concepto | Campo del payload | De dónde sale | Si no hay dato |
| :--- | :--- | :--- | :--- |
| **Publicación** | `redaccion.publicacion` | `publication_date`, `enactment_date` y `official_journal` del frontmatter | `null`, `evidencia: sin_dato` |
| **Vigencia desde/hasta** | `redaccion.vigencia` | `source_effective_date` del `MANIFEST` (= `last_updated` del frontmatter) y `entry_into_force`; el `hasta` solo con evidencia (siguiente instantánea con el mismo texto o nota fechada) | `null` |
| **Efectos por precepto** | `redaccion.efectos`, `retroactividad` | la fecha literal de la nota del precepto y la norma que la nota cita | `null`, `motivo: nota_sin_fecha_de_efectos` |

`source_updated_at`, `retrieved_at` y el `mtime` del fichero **no** son fechas de vigencia ni de
efectos: no se usan. La etiqueta de una instantánea nunca infiere vigencia.

## Contrato de eventos

`run(root: pathlib.Path, events: list[dict]) -> list[dict]` es offline y determinista: lee
`sources/MANIFEST.json` y los ficheros fijados bajo `root` y no escribe nada.

Cada evento —de entrada y de salida— tiene exactamente estas claves:

| Clave | Tipo | Contenido |
| :--- | :--- | :--- |
| `kind` | `str` | `"temporal"`: el nombre del módulo sin `lg_` |
| `boe_id` | `str` | identificador del BOE de la norma (`BOE-A-2006-20764`) |
| `article` | `str` | cita del precepto tal como se escribe (`art. 68.1`, `art. 684-2`, `DA 61.ª`) |
| `tax_year` | `int` o `null` | ejercicio consultado |
| `source_commit` | `str` o `null` | commit de origen de la redacción elegida; `null` si no hay ninguna |
| `evidence` | `list[str]` | hechos citables (`fichero:línea`, campo del `MANIFEST`, texto de la nota) |
| `review_required` | `bool` | la respuesta necesita revisión humana (ver más abajo) |
| `payload` | `object` | en la entrada, las opciones; en la salida, el resultado |

Un dato que falta es `null`, nunca un valor supuesto.

### Entrada: opciones de la consulta (`payload`)

| Clave | Tipo | Efecto |
| :--- | :--- | :--- |
| `as_of` | `YYYY-MM-DD` o `null` | fecha de consulta; por defecto, el cierre del ejercicio (`tax_year-12-31`) |
| `knowledge_date` | `YYYY-MM-DD` o `null` | fecha de conocimiento: con ella se decide si una reforma era conocida |
| `reformas` | `list[object]` o `null` | reformas a simular (ver «Simulación») |
| `requiere_as_enacted` | `bool` | pide el texto original publicado; al no existir, fuerza revisión |
| `etiqueta` | `str` o `null` | nombre libre del caso, se copia en el resultado |

## Salida: el payload del resultado

| Clave | Contenido |
| :--- | :--- |
| `consulta` | `boe_id`, `article`, `precepto` normalizado (`key`, `kind`, `number`, `suffix`, `pin`, `label`), `tax_year`, `as_of`, `knowledge_date`, `ejercicio` (`{desde, hasta}` o `null`), `etiqueta` |
| `norma` | `boe_id`, `title`, `ccaa`, `entradas` del `MANIFEST` y `instantaneas` (`snapshot_of`/`historical_of`) |
| `redaccion` | la elegida: `source_id`, `local_path`, `commit`, `tax_year_del_manifest`, `rol`, `cobertura`, `motivo`, `publicacion`, `vigencia`, `precepto_en_el_texto` (`linea`, `fin`, `sha256`, `derogado`), `efectos`, `motivo_declarado` (el `reason` del `MANIFEST`) o `null` |
| `versiones` | todas las redacciones fijadas de la norma con su rol, vigencia, la entrada de `use_for` que cubre el precepto (`use_for`, o `null`), presencia y huella del precepto y si es la seleccionada |
| `fases` | intervalos `{desde, hasta, source_id, rol, motivo, detalle, review_required}` del precepto |
| `retroactividad` | `clase`, `reformas` (notas fechadas con su norma y su clase), `evidencia`, `review_required`, `afecta_al_ejercicio`, `detalle` |
| `simulacion` | una entrada por reforma del payload con su clase, aplicabilidad, conocimiento y consecuencia |
| `as_enacted` | `disponible` (siempre `false` hoy), `motivo`, `detalle`, `redaccion`, `evidencia` |
| `lagunas` | tramos sin redacción demostrable: `{desde, hasta, motivo, detalle, afecta_al_devengo, review_required}` |
| `avisos` | divergencias y rarezas del corpus: `{source_id, motivo, detalle}` |
| `revision` | `requiere` y `motivos` (lista ordenada) |

`rol` de la redacción elegida: `vigente_del_ejercicio` (la declara el `use_for`), `vigente`
(consolidación anterior a la fecha de consulta), `reforma_futura` (solo hay redacciones
posteriores), `derogada` (el precepto aparece `**(Derogado)**`/`**(Suprimido)**`) o `sin_redaccion`.

`cobertura`: `use_for_del_ejercicio`, `vigencia_declarada` o `sin_redaccion_vigente_fijada`.

Si la fecha de consulta cae en una laguna que el `use_for` no declara cubierta, la redacción más
cercana se devuelve igualmente como **candidata** —para que el revisor pueda leer el texto—, pero
con `rol: sin_redaccion`, `cobertura: sin_redaccion_vigente_fijada`, un `motivo` que la nombra y
su `commit` en `source_commit`. No es una redacción demostrada: el evento pide revisión.

## Cómo se elige la redacción

1. **`use_for` del ejercicio.** Una instantánea (`snapshot_of`/`historical_of`) que declara el
   precepto en su `use_for` y cuyo `tax_year` es el pedido. Es la declaración explícita del
   `MANIFEST` y gana siempre; su motivo se copia en la evidencia.
2. **Vigencia declarada.** La redacción fijada con la `source_effective_date` más tardía que no
   sea posterior a la fecha de consulta.
3. **Reforma futura.** Si solo hay redacciones fijadas posteriores, se devuelve la más próxima
   marcada `reforma_futura` y con laguna `sin_redaccion_vigente_fijada`.
4. **Derogación.** Si el cuerpo del precepto en la redacción elegida está derogado, el rol pasa a
   `derogada` y se emite la laguna `precepto_derogado`.

Que una instantánea declare el ejercicio para **cuatro** preceptos no la convierte en inútil para
los demás: sigue siendo la consolidación completa de esa fecha. Por eso `art. 68.1` en 2026 se lee
en `LIRPF_35_2006_PRE2027_A` (la consolidación a 2026-11-26) aunque ese artículo no esté en su
`use_for`, y se informa `cobertura: vigencia_declarada`.

## Fases: el `hasta` no se supone

El `hasta` de una redacción no es la fecha de la instantánea siguiente: se compara la **huella
SHA-256 del cuerpo del precepto** entre redacciones consecutivas.

- Texto idéntico → la fase llega hasta la siguiente instantánea.
- Texto distinto y una **nota fechada** del precepto sitúa el cambio → la fase se parte en esa
  fecha. Si la nota coincide con el borde (`hasta`), el cambio es justo el que separa las dos
  redacciones y la fase anterior queda cerrada.
- Texto distinto y **ninguna nota fechada** lo sitúa → tramo sin redacción
  (`cambio_de_redaccion_sin_fecha_declarada`). No se rellena por parecido.
- Antes de la primera instantánea fijada no hay cobertura (`sin_instantanea_fijada_antes_de_la_primera`),
  y `entry_into_force` solo se usa como cota inferior del tramo, nunca como vigencia demostrada.

Motivos de laguna que emite el módulo:

| `motivo` | Significado |
| :--- | :--- |
| `sin_instantanea_fijada_antes_de_la_primera` | el `MANIFEST` no fija redacción anterior a la primera |
| `cambio_de_redaccion_sin_fecha_declarada` | el texto cambió entre dos instantáneas y ninguna nota lo fecha |
| `cambio_de_redaccion_sin_redaccion_fijada` | entre dos cambios fechados no hay redacción fijada |
| `devengo_en_periodo_sin_redaccion_fijada` | la fecha de consulta cae en un tramo sin redacción |
| `periodo_del_ejercicio_sin_redaccion_fijada` | el `use_for` declara el ejercicio pero hay un subtramo sin redacción |
| `sin_redaccion_vigente_fijada` | solo hay redacciones posteriores a la consulta |
| `precepto_derogado` | el precepto está derogado/suprimido en la redacción elegida |
| `precepto_no_indexado_en_ninguna_redaccion` | ninguna redacción tiene ese encabezado |
| `norma_no_fijada` | el `boe_id` no está en el `MANIFEST` |
| `precepto_no_interpretable` / `tax_year_no_interpretable` | la consulta no se puede leer |
| `evento_ilegible` | el evento de entrada no es un objeto |

`lagunas[].review_required` marca el tramo como no resuelto; `revision.requiere` (y el
`review_required` del evento) marcan que **la respuesta de esta consulta** necesita revisión: solo
las lagunas con `afecta_al_devengo: true`, la derogación, la retroactividad que toca el periodo,
una reforma simulada problemática, un `as_enacted` pedido o un precepto/norma ilegible. Un hueco
de 2013 que no toca el devengo de 2026 se lista, pero no bloquea.

## Efectos por precepto y retroactividad

Cada nota del precepto se decodifica así: **fecha de efectos** (solo si está escrita detrás de
«efectos»), **norma citada** y **fecha que la nota le atribuye** (`«... por el art. 6.3.1 del Real
Decreto-ley 29/2026, de 6 de octubre»` → `Real Decreto-ley 29/2026`, `2026-10-06`).

| `retroactividad` | Regla |
| :--- | :--- |
| `retroactiva` | efectos **anteriores** a la fecha de la norma citada |
| `diferida` | efectos **posteriores** |
| `inmediata` | coinciden |
| `indeterminada` | la nota no da la fecha de la norma (o no da la de efectos) |

La clase agregada (`retroactividad.clase`) resume las notas que modifican el precepto:
`retroactiva`, `diferida`, `inmediata`, `indeterminada`, `mixta` o `sin_reformas_fechadas`. Una
reforma `retroactiva` **solo obliga a revisar si su tramo `[efectos, norma)` toca el periodo
consultado**: la retroactividad del Real Decreto-ley 20/2011 sobre el art. 68.1 se informa siempre,
pero no ensucia la respuesta de 2012 ni la de 2026.

Cuando la consulta fija apartado (`art. 68.1`), solo cuentan las notas que enumeran ese apartado
(`«los apartados 1.1 y 4.1 y 2»` sí; `«el apartado 7»` no). Una nota que no enumera apartados se
toma como del artículo completo.

## Simulación de reformas

Cada objeto de `payload.reformas` admite `norma`, `publicacion`, `efectos_desde`, `preceptos` y
`detalle`. Por cada uno se informa:

- `clase`: `ordinaria` (efectos ≥ publicación), `retroactiva` (efectos < publicación), `diferida`
  (efectos > publicación) o `sin_fechas`;
- `aplica_al_ejercicio`: `efectos_desde` no es posterior al cierre del ejercicio (o al `as_of`);
- `conocida_en_la_fecha_de_conocimiento`: `publicacion <= knowledge_date` (`null` si falta alguno);
- `incorporada_en_la_redaccion_seleccionada`: `efectos_desde <= vigencia.desde` de la elegida;
- `consecuencia`: `aplicable_y_conocida`, `aplicable_sin_conocimiento`,
  `aplicable_sin_fecha_de_conocimiento`, `publicada_para_ejercicio_posterior`,
  `no_aplicable_ni_conocida`, `sin_fecha_de_efectos`, `no_incorporada_en_la_redaccion_seleccionada`
  o `reforma_ilegible`.

Las consecuencias que dejan la respuesta abierta llevan `review_required: true` y viajan a
`revision.motivos` como `reforma_<consecuencia>`.

## Texto «as enacted»

`sources/` guarda texto **consolidado** de legalize-es (`source_notice` del frontmatter). El texto
original publicado no está transcrito ni fijado en el repo, así que `as_enacted.disponible` es
`false` con su motivo (`solo_texto_consolidado`), la redacción afectada y la evidencia de por qué
(`source_notice`, `consolidation_status` y el `pdf_url` del BOE, que **no** está fijado). Pedirlo
con `requiere_as_enacted: true` añade `as_enacted_no_disponible` a la revisión: no se inventa una
transcripción.

## Casos verificados

| Caso | Entrada | Resultado |
| :--- | :--- | :--- |
| IRPF art. 68.1, 2012 | `tax_year: 2012`, `as_of: 2012-12-31` | `LIRPF_35_2006_PRE2013` (`use_for` + `tax_year`), vigencia `2012-10-31 → 2013-01-01`; la nota de la Ley 16/2012 fecha el cierre |
| IRPF art. 24, 2026 | `tax_year: 2026` | `LIRPF_35_2006_PRE2027_A`, `vigente_del_ejercicio`, `hasta: 2027-01-01` |
| IRPF art. 24, 2027 | `tax_year: 2027` | `LIRPF_35_2006`, `vigente`, `hasta: null`; el texto difiere del de 2026 |
| IRPF art. 68.1, 2015 | `tax_year: 2015` | sin redacción fijada: rol `sin_redaccion` (candidata `PRE2013`), `devengo_en_periodo_sin_redaccion_fijada` y revisión |
| IRPF art. 24, 2026-06-01 | `as_of: 2026-06-01` | ídem: la consolidación de 2026 es de noviembre, así que junio queda en laguna |
| IRPF art. 68.1, 2026 | `tax_year: 2026` | la consolidación `pre2027` por vigencia declarada (el artículo no está en su `use_for`) |
| Cataluña art. 684-2, 2026 | `tax_year: 2026` | `CCAA_CATALUNA_PRE2027_A`, `hasta: 2027-02-01` |
| Cataluña art. 684-2, 2027 | `tax_year: 2027` | `CCAA_CATALUNA` con el precepto `**(Derogado)**`: rol `derogada` y revisión |

Avisos reales que el módulo levanta sobre el corpus fijado: `tax_year_no_casa_con_vigencia` en
`LIRPF_35_2006` (`tax_year: 2026`, vigencia `2027-01-01`) y en `CCAA_CATALUNA` (`tax_year: 2026`,
vigencia `2027-02-01`), y `nota_de_reforma_sin_fecha_de_efectos` en las notas que solo dicen «se
deja sin efecto ...» sin fecha.

## CLI

```bash
# Casos de referencia (los de la tabla anterior), JSON por stdout
python3 scripts/lg_temporal.py --cases --pretty

# Un evento suelto
python3 scripts/lg_temporal.py --event '{"kind":"temporal","boe_id":"BOE-A-2006-20764",
  "article":"art. 24","tax_year":2026,"payload":{"as_of":"2026-12-31"}}'

# Un fichero con eventos (lista) o stdin; --check sale 1 si algún evento pide revisión
python3 scripts/lg_temporal.py --events consultas.json
python3 scripts/lg_temporal.py --events - --check < consultas.json
```

`--root` fija la raíz del repo (por defecto, el directorio actual). La salida es
`{"schema": "quod.lg.temporal/1", "kind": "temporal", "events": [...], "summary": {"eventos",
"review_required", "lagunas"}}`.

Códigos de salida: `0` correcto; `1` con `--check` cuando algún evento lleva
`review_required: true`; `2` error de uso o JSON ilegible.

## Límites conocidos

- **No es una puerta de CI.** No está enganchado a `check_repo.py`: es auditoría, como
  `normative_impact.py`.
- **El índice de preceptos es el de legalize-es.** Un fichero sin encabezados (la norma foral
  extraída de PDF) no se puede atribuir por artículo: se avisa `fuente_sin_indice` y el precepto
  acaba en laguna.
- **El artículo compuesto se conserva aquí, no en el registro.** `normative_impact.py` colapsa
  `Artículo 684-1` y `Artículo 684-2` en `art-684`; este módulo usa `art-684-1` y `art-684-2`,
  informa de las claves compartidas como aviso y no toca el otro script.
- **Las notas se atribuyen al artículo, no al apartado.** El cuerpo del precepto es el del
  artículo completo, así que el `sha256` cambia si se reforma **cualquier** apartado; el «efectos
  por precepto» de un apartado lo da el filtro de las notas que lo enumeran, no una huella por
  apartado.
- **Las reformas en plural.** `normative_impact.classify_note` solo reconoce el singular
  (`se modifica`); el módulo acepta además `se modifican`, `se añaden`, `se suprimen`, ... por la
  forma verbal, sin modificar el clasificador compartido.
- **`references_subsequent` del frontmatter no se interpreta.** Es prosa con varias normas y
  preceptos por frase; las fechas de efectos se leen de las notas del cuerpo, que sí son por
  precepto.
- **La fecha de la norma citada es la que la nota escribe.** No se reconstruye la publicación real
  del BOE ni se consulta el diario: si la nota no la trae, la retroactividad queda `indeterminada`.
- **No hay texto «as enacted».** Ver arriba: `disponible: false`.
- **No hay umbral de revisión fijado.** El módulo dice qué necesita revisión y por qué; decidir si
  un caso concreto es aceptable es del rol 3 (`AGENTS.md` §2).

## Tests

```bash
python3 tests/normative/test_lg_temporal.py       # 55 tests, sin red y sin Catala
pytest tests/normative/                           # junto al resto de tests normativos
```

Fijan el contrato de eventos, la separación publicación/vigencia/efectos, la selección por
ejercicio en los tres casos de referencia, la deducción del `hasta`, las lagunas, la retroactividad
(con y sin revisión), la simulación de reformas, `as_enacted`, los avisos de divergencia del
`MANIFEST`, la normalización de artículos compuestos y apartados, los códigos de salida de la CLI y
que `run()` no escribe nada en el árbol.
