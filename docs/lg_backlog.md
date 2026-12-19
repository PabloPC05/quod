# Inventario por artículo y apartado y backlog de la línea Legalize (LG19)

`scripts/lg_backlog.py` construye, sin red y sin escribir nada, el **inventario normativo por
precepto y apartado** de las fuentes fijadas en `sources/MANIFEST.json` frente a los módulos de
`src/`, y de ahí un **backlog de Planner deduplicado** con evidencia (`fichero:línea`), prioridad
y dependencias. Es la pieza `lg_backlog` de la línea Legalize: cumple el contrato común de los
`scripts/lg_<nombre>.py` (`run(root, events) -> list[dict]` offline y CLI JSON).

No modela Derecho, no edita `sources/` ni `src/`, no escribe estado derivado y no ejecuta Catala.
Su valor es no inventarse nada:

- **no da por formalizado lo meramente citado**: copiar el texto legal, mencionar el artículo en
  la prosa, listarlo en `## Alcance del módulo`, en una tabla o en `docs/COVERAGE.md`, o citarlo
  en un test es una cita, no una formalización;
- **no atribuye una cita a la norma más probable**: si el texto no dice de qué norma es, o cita
  una norma que no está fijada, la mención queda sin atribuir y se cuenta;
- **no fecha ni prioriza a ojo**: cada prioridad lleva sus motivos y cada exclusión su evidencia.

## 1. La regla: cita frente a formalización

El script clasifica cada mención de un precepto por la **zona** del módulo en la que aparece:

| Zona | Dónde está | ¿Formaliza? |
| :--- | :--- | :--- |
| `cuerpo_scope` | comentario dentro de un bloque `catala` de un `scope` (junto a una `definition`, `label`, `exception` u `output`) | Sí, si el `scope` tiene implementación |
| `docstring_scope` | comentario pegado a la línea `declaration scope X:` o `scope X:` | Sí, si el `scope` tiene implementación |
| `metadatos_scope` | comentario dentro del `catala-metadata` de un `scope` que después tiene implementación | Sí (precisión `articulo` o `apartado`) |
| `alcance` | `## Alcance del módulo` | No: declara intención |
| `prosa` | prosa del fichero (cabecera, notas, explicaciones) | No |
| `tabla` | tabla Markdown del módulo | No |
| `comentario_modulo` | comentario en un bloque de código que no es de un `scope` | No |
| `test` | `src/*/tests/*.catala_en.md` | No: un test cita y ejercita, no formaliza |

El **texto legal copiado** (`## 1. Texto legal` y sus `### Artículo …`) no se lee como cita: es
transcripción de la fuente y no dice nada del modelo. Por eso un módulo que copia el art. 22 y
solo modela el apartado 2 sale `formalizado_parcial` con el apartado 1 pendiente, no
`formalizado`.

Una cita **con apartado** (`art. 23.1`, `arts. 68.1 a 68.9`) habla de ese apartado; una cita
**sin apartado** (`art. 23`) habla del artículo entero y se marca con `evidence_precision:
"articulo"`. Lo específico manda sobre lo general en las dos direcciones:

- una exclusión explícita del `23.3` no la tapa una cita ancha de `art. 23`;
- una formalización explícita del `23.1` no la tapa una exclusión ancha de `art. 23`.

## 2. Qué lee

| Entrada | Uso |
| :--- | :--- |
| `sources/MANIFEST.json` | normas fijadas, `boe_id`, `tax_year`, `commit`, `sha256`, `local_path`, instantáneas (`snapshot_of`, `historical_of`) y su `use_for` |
| `sources/**/*.md` | índice de preceptos: `###### Artículo N.`, `###### Disposición adicional/transitoria/derogatoria/final …`, con sus apartados numerados |
| `src/**/*.catala_en.md` | menciones con zona, `scope` y evidencia; tests aparte |
| `docs/COVERAGE.md` | tabla `Norma \| Artículo \| … \| Estado`: cobertura declarada y `no_computacional` |
| `docs/wave*_backlog/*.json`, `docs/WAVE*_BACKLOG.json`, `docs/PHASE3_BACKLOG.json`, `docs/bloque0_backlog.json` | tickets ya planificados (`articles`, `additional_articles`) y alias de comunidad (`source_norm`) |
| `events` de otros `lg_*` | evidencia adicional y `review_required` del precepto que declaran |

El título oficial se lee del frontmatter o de la primera cabecera de la fuente cuando el
`MANIFEST` no lo trae; de ahí salen alias como `Ley 35/2006` → `LIRPF_35_2006`.

## 3. Inventario: estados y apartados

Cada precepto del inventario (`inventory["preceptos"]`) tiene `norm_id`, `id` (`art-24`, `da-61`,
`dt-9`, `dd-2`, `df-1`), `title`, `line_start`/`line_end`, `source_entry`, `status`, `gaps`,
`classification`, `modules`, `planned`, `coverage`, `exclusion`, `review_required`, `evidence` y
`apartados`.

| `status` | Significado | ¿Ticket? |
| :--- | :--- | :--- |
| `formalizado` | Todos los apartados computables tienen evidencia de formalización. | No |
| `formalizado_parcial` | Algunos la tienen y otros no. | Sí, por los que faltan |
| `declarado_sin_formalizar` | Se declara (alcance, prosa, tabla, metadatos sin implementación) pero no hay formalización. | Sí |
| `cita_sin_formalizar` | Solo aparece en prosa no declarativa o en tests. | Sí |
| `planificado` | Sin formalizar, pero ya hay un ticket de una oleada que lo declara. | No: deduplicado |
| `exclusion_justificada` | El repo lo excluye con motivo (frase o `no_computacional`). | No |
| `sin_citar` | La norma lo tiene y ningún fichero del repo lo menciona. | Solo con `--include-uncited` |

`sources/MANIFEST.json` manda sobre la redacción: si una instantánea declara el precepto en su
`use_for`, `source_entry` es la instantánea y el evento lleva **su** `commit`, no el de la entrada
base.

Cada apartado (`apartados[]`) lleva `id`, `status` (`formalizado`, `exclusion_justificada`,
`declarado_sin_formalizar`, `cita_sin_formalizar`, `sin_evidencia`), `evidence_precision`
(`apartado` o `articulo`), `formalized_in`, `excluded_by`, `declared_in` y `cited_in`, todos con
`fichero:línea`.

## 4. Ejes de clasificación (`gaps`)

| Gap | Qué detecta |
| :--- | :--- |
| `excepcion` | `salvo`, `excepto`, `no obstante`, `no se aplicará`, `siempre que no`… |
| `transitoria` | es una disposición transitoria o remite a una |
| `remision` | cita otros preceptos (propios o de otra norma fijada) |
| `procedimiento` | `procedimiento`, `plazo`, `solicitud`, `notificación`, `requerimiento`, `registro`… |
| `definicion` | `se entiende por`, `tendrá la consideración de`, `a los efectos de`, `se considera`… |
| `ambiguedad` | `en su caso`, `cuando proceda`, `reglamentariamente`, `podrá`, `a juicio de`, `según los criterios`… |
| `exclusion_justificada` | frase de exclusión del modelo en la misma frase de la cita |

Una ambigüedad **no crea un ticket por sí sola**: sube `review_required` del ticket que ya existe
y deja la evidencia en el inventario. El script nunca decide por el Auditor si una fórmula es
modelable.

## 5. Exclusiones justificadas

Tres fuentes, con su evidencia:

1. **Frase del módulo** en la misma frase de la cita: `no se modela`, `no se modelan`,
   `no modelado/da`, `queda copiado pero no modelado`, `fuera del alcance`,
   `no forma parte del alcance`, `no se implementa`, `no se formaliza`, `no computacional`,
   `no se recoge`, `no entra en el alcance`, `se excluye del modelo`. Solo en prosa o
   comentarios: dentro del texto legal copiado «no se aplicará» es Derecho, no una exclusión.
2. **`docs/COVERAGE.md`** con estado `no_computacional`, con la línea como evidencia.
3. Nunca una exclusión de un test: un test no decide el alcance del modelo.

La exclusión solo excusa los apartados **sin** evidencia de formalización. Si un módulo
formaliza el 23.1 y la prosa excluye el 23.3, el 23.1 sigue formalizado y el 23.3 justificado.

## 6. Tickets de Planner

Un ticket por `(norma, precepto)`. Dos módulos que citan el mismo artículo producen **un** ticket
con la evidencia de los dos. Un precepto ya declarado por un ticket de una oleada existente no
produce ticket nuevo: queda `planificado`.

Id estable y legible: `LG19-<ALIAS>-<precepto>` (`LG19-LIRPF-art-24`, `LG19-RIRPF-da-1`,
`LG19-GALICIA-art-4`).

Prioridad determinista (`priority` y `priority_score`, con `priority_reasons` en texto):

| Señal | Puntos |
| :--- | :--- |
| formalización parcial | +2 |
| el repo declara el precepto sin formalizarlo | +2 |
| el texto contiene magnitudes computables (`%`, `por ciento`, `euros`, `escala`, `límite`…) | +2 |
| citado por más de un módulo | +1 |
| figura en `docs/COVERAGE.md` | +1 |
| es destino de remisiones de otros preceptos | +1 |
| contiene fórmulas ambiguas | +1 |
| precepto procedimental sin magnitudes | −1 |
| solo con `--include-uncited` (nadie lo menciona) | −2 |

`alta` ≥ 6, `media` ≥ 3, `baja` el resto.

`depends_on` son ids de tickets a los que el texto del precepto remite (`art. 27` que cita el
`art. 24` depende de `LG19-LIRPF-art-24`). `remisiones` documenta **todas** las remisiones con su
resolución: `ticket` cuando existe, `reason: "sin_ticket"` cuando el destino está formalizado,
excluido o planificado, y `reason: "norma_no_fijada"` cuando la norma citada no está en el
`MANIFEST`. Un ciclo entre dos artículos que se citan mutuamente se conserva tal cual.

## 7. Contrato común

```python
def run(root: pathlib.Path, events: list[dict]) -> list[dict]
```

Offline, puro y determinista: lee el repo, no escribe, no descarga y no ejecuta Catala. Devuelve
la lista de **eventos** (uno por ticket). `build_inventory(root, events, include_uncited=False)`
devuelve el inventario completo y `tickets(root, events, include_uncited=False)` solo los tickets.

Cada evento tiene exactamente estas claves, con `null` cuando falta el dato:

| Campo | Tipo | Contenido |
| :--- | :--- | :--- |
| `kind` | `str` | `"backlog"` (el nombre del módulo sin `lg_`) |
| `boe_id` | `str \| null` | `boe_id` de la norma base; `null` si el `MANIFEST` no lo trae |
| `article` | `str` | id canónico del precepto: `art-24`, `da-61`, `dt-9`, `dd-2`, `df-1` |
| `tax_year` | `int \| null` | ejercicio declarado por la norma |
| `source_commit` | `str \| null` | commit de la entrada cuya redacción se indexa (la instantánea si hay `use_for`) |
| `evidence` | `list[str]` | `fichero:línea`, tickets de oleada y evidencia de eventos de entrada |
| `review_required` | `bool` | hay ambigüedad o un evento de entrada lo pide |
| `payload` | `object` | `{"schema": "quod.lg.backlog.ticket/1", "ticket": {…}}` |

`payload.ticket`:

| Campo | Contenido |
| :--- | :--- |
| `id` | `LG19-<ALIAS>-<precepto>` |
| `ticket_type` | `precepto` o `apartado` (formalización parcial) |
| `status` | estado del inventario que lo origina |
| `priority`, `priority_score`, `priority_reasons` | prioridad y sus motivos |
| `depends_on` | ids de tickets de los que depende |
| `remisiones` | `[{target, ticket, reason}]` |
| `gaps` | ejes del precepto |
| `review_required` | revisión humana pendiente |
| `apartados_faltantes` | apartados sin evidencia |
| `apartados` | inventario apartado a apartado |
| `modules` | módulos que lo citan (sin tests) |
| `evidence`, `planned`, `exclusion` | evidencia, planificación existente y exclusión |
| `norm` | `id`, `alias`, `boe_id`, `tax_year`, `commit`, `sha256`, `local_path` de la entrada indexada |
| `precepto` | `id`, `kind`, `number`, `title`, `line_start`, `line_end`, `source_entry` |
| `proposed_area` | área de `src/` donde ya se cita (`lirpf`, `ccaa`…), o `null` |

### Eventos de otros módulos `lg_*`

Se consumen como evidencia adicional: un evento con `kind` distinto de `backlog` se casa por
`(boe_id, article)` con el precepto, suma su `evidence`, propaga su `review_required` y, si su
`payload.exclusion` es una cadena, cuenta como exclusión. Los que no casan se cuentan como
`ignored`; los mal formados no rompen la ejecución. El resumen vive en
`inventory["incoming_events"]` (`received`, `matched`, `ignored`, `by_kind`).

## 8. CLI

```bash
python3 scripts/lg_backlog.py run       --root . --pretty          # eventos (por defecto)
python3 scripts/lg_backlog.py inventory --root . --pretty          # inventario completo
python3 scripts/lg_backlog.py tickets   --root . --pretty          # solo tickets
python3 scripts/lg_backlog.py run --root . --events otros.json --fail-on-review
python3 scripts/lg_backlog.py tickets --root . --include-uncited
```

| Flag | Efecto |
| :--- | :--- |
| `--root RUTA` | raíz del repo (por defecto, el directorio actual) |
| `--events FICHERO` | eventos de otros `lg_*`; `-` lee stdin; admite lista o `{"events": […]}` |
| `--pretty` | JSON con indentación |
| `--include-uncited` | genera tickets también para preceptos que nadie menciona |
| `--fail-on-review` | sale con 1 si algún evento devuelto pide revisión |
| `--fail-on-gaps` | sale con 1 si hay tickets |

Códigos de salida: `0` correcto; `1` con `--fail-on-review` o `--fail-on-gaps` cuando procede;
`2` error de uso, raíz inexistente o fichero de eventos ilegible.

> **Cobertura medida.** La medición de cuánto del corpus está formalizado —por norma, artículo y
> apartado, con denominadores, evidencia y límites— es la ronda 2 y vive en
> [`docs/lg_cobertura.md`](lg_cobertura.md), con las decisiones y los hallazgos en
> [`docs/lg_cobertura_r2.md`](lg_cobertura_r2.md). No cambia los estados, los tickets ni este
> contrato de eventos: `python3 scripts/lg_backlog.py cobertura --root .` es una medición aparte.

## 9. Cómo se atribuye una cita a una norma

| Paso | `confidence` | Evidencia |
| :--- | :--- | :--- |
| 1 | `alias` | alias fijado en la misma frase (`LIRPF`, `RIRPF`, `LIS`, `LIVA`, `LGT`, `LSC`, `CC`, `Ley 35/2006`, `Decreto Legislativo 1/2011`…); gana el más próximo a la cita |
| 2 | `norma_no_fijada` | la frase cita una norma que **no** está en el `MANIFEST` (`Ley 29/1994`, `Real Decreto-ley 7/2019`): no se atribuye a la norma del módulo |
| 3 | `ambito_del_modulo` | no hay alias: `src/lirpf/` → LIRPF, `src/ccaa/2026/<ccaa>/` → la norma de esa comunidad, `src/ccaa/tests/test_<ccaa>_…` → esa comunidad |
| 4 | `sin_norma` | nada lo decide (`src/core/`, citas sueltas): se cuenta en `unmatched_mentions` |

Una cita genérica `art. 2 de la Ley 29/1994` no se convierte en el art. 2 de la LIRPF. Los alias
de título se deducen de la cabecera de la fuente cuando el `MANIFEST` no trae `title`.

## 10. Límites conocidos

- **El grafo es de citas, no de semántica**: que un módulo cite el art. 24 no demuestra que lo
  implemente. Solo formaliza lo que está en el comentario de un `scope` implementado, y el
  inventario distingue la precisión (`apartado` frente a `articulo`).
- **La cita ancha sobre-afirma por diseño**: `art. 23` en el cuerpo de un `scope` cubre el
  artículo entero; para el detalle hace falta la cita con apartado. El campo `evidence_precision`
  lo deja a la vista y `formalizado_parcial` acota lo que falta.
- **Un precepto que nadie menciona no genera ticket** salvo con `--include-uncited`: el backlog no
  inventa trabajo que ninguna oleada haya pedido. `sin_citar` sigue en el inventario.
- **Las fuentes sin encabezados de precepto** (la norma foral de Bizkaia, extraída de PDF) salen
  con `preceptos_indexados: 0` y se avisa en `limits`; no se finge un índice vacío.
- **Los ordinales** se leen solo de las formas tabuladas del BOE
  (`sexagésima primera` = 61, `centésima décima cuarta` = 114); una forma no tabulada se descarta.
- **Las dependencias son remisiones textuales**: un ciclo entre dos artículos que se citan
  mutuamente se conserva; no es un orden de ejecución.
- **No está enganchado a `check_repo.py`**: es una herramienta de auditoría del Planner, no una
  puerta de CI. Engancharlo exige decidir antes si el número de menciones no atribuidas (5 326 en
  la ejecución de referencia) es aceptable como umbral.
- **No escribe**: no hay instantánea en disco ni caché; cada ejecución relee el corpus (≈25 s en
  este repo con 44 normas, 1 072 módulos y 5 769 preceptos).

## 11. Tests

```bash
python3 tests/normative/test_lg_backlog.py     # 46 tests, sin red y sin Catala
pytest tests/normative/test_lg_backlog.py      # también con pytest, si está instalado
```

Construyen un repo mínimo (`sources/`, `src/`, `docs/`) y fijan: el contrato de eventos y la CLI,
que la mera cita no formaliza, el inventario por apartado con su precisión, las exclusiones con su
evidencia y su precedencia, la deduplicación por precepto y contra lo planificado, la prioridad y
las dependencias de remisión, la atribución de normas (incluida la norma no fijada), los `null`
cuando falta el dato y la determinación del resultado.

## 12. Ejecución de referencia (2026-12-19, `main` de la rama `feat/lg19-backlog`)

```
normas: 44   preceptos: 5 769   tickets: 379
formalizado: 403   formalizado_parcial: 74   declarado_sin_formalizar: 21
cita_sin_formalizar: 284   planificado: 173   exclusion_justificada: 21   sin_citar: 4 793
review_required: 436   menciones no atribuidas: 5 326
tickets por prioridad: alta 71, media 183, baja 124
```

Los números son una foto, no un umbral: cambian con el corpus y con cada oleada que formaliza o
planifica preceptos.
