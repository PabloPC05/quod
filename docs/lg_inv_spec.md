# Borradores de especificación por regla para el Planner (INV19)

`scripts/lg_inv_spec.py` cruza el **artefacto de planificación congelado** —el fragmento de una
oleada con su `planner_freeze` y, por ticket, su `catala_metadata`, sus `boundary_thresholds`, sus
`edge_classes`, sus `produces`/`consumes` y su `oracle_test_file`— con el **texto fijado** de
`sources/`, resuelto contra `sources/MANIFEST.json`, y emite un **borrador de especificación por
regla** con la evidencia `fichero:línea` de cada afirmación. Cumple el contrato común de los
`scripts/lg_<nombre>.py` (`run(root, events) -> list[dict]` offline y CLI JSON) y su `kind` es
`inv_spec`.

No modela Derecho, no escribe en `sources/`, `src/` ni en el backlog, no ejecuta Catala y no
aprueba nada. Su valor es lo que **no** hace:

- **no aprueba**: un borrador está en `borrador`, `escalado` o `no_arrancable`; el estado
  `aprobado` no lo escribe este módulo y una promoción que llegue de un evento se rechaza;
- **no simplifica una regla ambigua**: la transcribe entera, la escala y pide ADR;
- **no arranca sin spec congelada**: sin huella verificada, el borrador sale `no_arrancable`
  (AGENTS.md §5.1);
- **no atribuye una remisión a la norma más probable**: sin norma expresa, `norma: null` y motivo;
- **no inventa umbrales ni fronteras**: deriva `u±0.01` de los umbrales del ticket y declara sin
  derivar lo que no sabe leer;
- **no abre el código del Coder al Oracle**: el bloque `oracle` se construye solo con texto,
  metadata congelada, límites y clases de entrada.

## 1. La regla: artículo, apartado, letra

Una **regla** es una unidad del precepto, y su identificador es el del precepto más el camino de la
unidad (`unit_path`, lista de strings; vacía cuando la regla es el artículo):

| Texto | `article` | `unit_path` | `rule_id` |
| :--- | :--- | :--- | :--- |
| Artículo sin apartados (art. 24 LIRPF) | `art-24` | `[]` | `LIRPF_35_2006#art-24` |
| Preámbulo de un artículo con apartados | `art-110` | `[]` | `RIRPF_439_2007#art-110` |
| Apartado 1 | `art-110` | `["1"]` | `RIRPF_439_2007#art-110.1` |
| Letra b) del apartado 1 | `art-110` | `["1", "b"]` | `RIRPF_439_2007#art-110.1.b` |

La descomposición se lee del texto consolidado: `1\.` abre un apartado, `a)` abre una letra, y los
sub-items `1.º`/`2.º` se quedan dentro de su letra (son el mismo enunciado). Las notas
`> <small>…</small>` y los encabezados **no** son texto operativo: salen del literal y se emiten en
`payload.notas` con su línea, su clase (`reforma`, `vigencia`, `nota`) y su fecha de efectos.

## 2. Vigencia: qué entrada se cita

La entrada del `MANIFEST` que rige el ejercicio se resuelve como en el inventario de LG19
(`lg_backlog.source_entries_by_precepto`): una **instantánea** que declare el precepto en su
`use_for` manda sobre la entrada base.

- Si la instantánea **transcribe** la unidad, `payload.source_id`, `source_commit`, `boe_id` y
  `literal_span.fichero` son los de la instantánea.
- Si la instantánea **declara el precepto y no trae esa unidad**, la unidad se lee de la entrada
  base, con `transcrita_en_la_instantanea: false`, cita el commit de la base y queda en `escalado`:
  nunca se presenta como la redacción del ejercicio.

Ejemplo real de por qué esto importa: el `MANIFEST` declara `RIRPF art. 110.5` en la instantánea
`pre2027` y esa instantánea no tiene el apartado 5 —existía solo en la redacción de 2027—. El
borrador de `RIRPF_439_2007#art-110.5` lo dice en vez de rellenarlo con la base como si fuera 2026.

## 3. Spec congelada: dos huellas y un `no_arrancable`

Cada evento lleva `payload.freeze` con dos bloques y la huella **recalculada** en cada uno:

| Bloque | Qué verifica |
| :--- | :--- |
| `freeze.fragmento` | `planner_freeze.catala_metadata` contra `catala_metadata_sha256` del fragmento |
| `freeze.ticket` | `catala_metadata` del ticket contra su `catala_metadata_sha256`, y sus `scopes` |

La metadata congelada viaja **una sola vez** en el evento, en `freeze.ticket.bloques`: los bloques
literales de la `catala-metadata` de los `scopes` del ticket (los sub-scopes comentados se marcan
como tales) y `freeze.ticket.scopes` es el inventario de todos los scopes de la metadata. El
borrador los copia tal cual, sin reescribirlos. Estados: `congelada` (huella coincide),
`huella_no_casa` (la spec cambió sin recongelar) y `ausente`.

Sin ninguna de las dos huellas verificadas el borrador sale **`no_arrancable`**: el Planner congela
antes de que exista prompt de Coder (AGENTS.md §5.1).

## 4. Enunciados detectados

Por cada unidad, el borrador lista los enunciados con el marcador y la línea:

| Tipo | Marcadores (vocabulario, no semántica) |
| :--- | :--- |
| `condicion` | `cuando`, `en el supuesto de`, `en el caso de`, `en caso de`, `siempre que`, `a condición de`, `en tanto que` |
| `limite` | `no podrá ser inferior`, `no podrá exceder`, `no podrá superar`, `no inferior a`, `no superior a`, `como mínimo`, `como máximo`, `con el límite de`, `en ningún caso` |
| `excepcion` | `no obstante`, `salvo`, `excepto`, `con excepción de`, `exceptuando`, `no será de aplicación`, `no se aplicará`, `sin perjuicio de`, `siempre que no` |
| `definicion` | `se entiende por`, `tendrá la consideración de`, `a los efectos de`, `se considera`… |
| `calculo` | `se obtendrá`, `se minorará`, `se incrementará`, `se deducirá`, `resultará`, `consistirá en`… |
| `ambiguedad` | `en su caso`, `cuando proceda`, `según se determine`, `reglamentariamente`, `podrá`, `a juicio de`, `discrecional`, `análoga`, `equitativa`, `estimará`, `según los criterios`… |

Un «no podrá ser inferior» es un **suelo**, no una facultad: el `podrá` que forma parte de una
expresión de límite del propio texto no se cuenta como ambigüedad. El texto se compara sin acentos y
con los espacios colapsados, porque el consolidado parte los párrafos a mitad de frase.

## 5. Ambigüedad: se transcribe, se escala y no se simplifica

Cada `ambiguedad` lleva su `severidad` y la unidad queda en `escalado`. La severidad **solo** decide
`needs_adr` (`alta` sí, `media` y `baja` no); no rebaja ni autoriza nada:

| Severidad | Marcadores |
| :--- | :--- |
| `alta` | `a juicio de`, `discrecional`, `análoga`, `equitativa`, `estimará`, `según los criterios`, `resolución del ministerio` |
| `media` | `reglamentariamente`, `en su caso`, `cuando proceda`, `según se determine` |
| `baja` | `podrá`, `en la forma que` |

`payload.simplificacion.permitida` es **`false` siempre**, con dos motivos posibles: regla ambigua
(«prohibido simplificarla», AGENTS.md §1.2 y §5.14) o regla limpia («este módulo no autoriza
simplificaciones: la decisión es del Planner»). El literal completo se copia al borrador en los dos
casos: ninguna regla se colapsa a una condición ni a una expresión.

## 6. Límites y fronteras

Los límites son los `boundary_thresholds` del ticket, cada uno con su `threshold_articles`, y se
marcan como `de_esta_unidad` cuando su artículo nombra exactamente la regla (`art. 110.1.b)` nombra
al `1.b` y no al `1`). Las fronteras se derivan del umbral:

| Umbral | Fronteras | Cómo |
| :--- | :--- | :--- |
| `$10,000.00` | `$9,999.99`, `$10,000.00`, `$10,000.01` | `check_boundaries.parse_money` + `boundary_points` + `format_money` |
| `$0` | `$0.00`, `$0.01` | el punto inferior sería negativo y no se propone |
| `4 %` | `3,99 %`, `4,00 %`, `4,01 %` | mismo paso `±0.01` sobre el porcentaje |
| `veinte` | `veinte` con `derivado: false` | no es dinero ni porcentaje: no se deriva |

Un umbral sin derivar no llega al Oracle como caso. AGENTS.md §4 exige las cuatro fronteras por
umbral (`0`, `u-0.01`, `u`, `u+0.01`): el módulo entrega las tres del umbral y el `$0` cuando el
ticket lo declara, que es lo que el backlog escribe.

## 7. Clases de entrada

`edge_classes` se contrasta con la lista cerrada de `check_boundaries.EDGE_CLASSES`
(`negative_money`, `zero_divisor`, `empty_and_singleton_list`, `boundary_dates`). Una clase que no
está en la lista se conserva en `desconocidas`, se nombra en el borrador y añade un motivo de
revisión: nunca se acepta en silencio ni se traduce a otra. `zero_divisor_fields` viaja al Oracle
como caso `zero_divisor`.

## 8. Dependencias y remisiones

`payload.dependencias` lleva `produces`, `consumes` y `depends_on` del ticket, más las
**remisiones** que el literal hace (`lg_backlog.extract_refs`), cada una con su precepto destino, su
norma y el motivo de la atribución:

| Caso | `norma` | `motivo` |
| :--- | :--- | :--- |
| «…del artículo 85 de esta ley» | la norma del precepto | la frase remite a la propia norma |
| «…de la Ley 2/2020» (una sola norma nombrada) | esa norma | la frase nombra una única norma |
| «…de la normativa aplicable» | `null` | la frase no nombra la norma de la remisión |
| dos normas en la misma frase | `null` | la frase nombra más de una norma |

Una cita que el analizador no sabe leer se emite como `cita sin resolver` con su texto, no se
descarta.

## 9. Oracle independiente

`payload.oracle` es lo que el Test & Oracle puede ver y lo que no (AGENTS.md §5.2):

- `puede_ver`: el span de la regla y su `source_id`, los **nombres** de los scopes congelados (el
  texto está en `payload.freeze.ticket.bloques` y aquí se dice), los límites y las clases de
  entrada, y la referencia a `payload.literal` (el literal no se duplica);
- `no_puede_ver`: `target_file` y `test_file` del ticket, nombrados como prohibidos;
- `fichero`: el `oracle_test_file` del ticket;
- `casos`: las fronteras de los límites **de esta regla**, cada clase de entrada y cada
  `zero_divisor_fields`, con su `evidencia`;
- `calculo`: «a mano desde el BOE (texto literal y spec congelada); nunca desde el código del Coder».

El módulo no abre `src/` para construirlo: ni la evidencia del borrador ni el bloque del Oracle citan
un fichero de implementación, y los tests lo comprueban con un marcador plantado en el módulo del
Coder.

## 10. Estados y eventos

| Estado | Cuándo | Qué significa para el Planner |
| :--- | :--- | :--- |
| `borrador` | spec congelada verificada, unidad transcrita, sin ambigüedad | hay borrador; sigue sin aprobar |
| `escalado` | regla ambigua, unidad no transcrita en la instantánea, huella que no casa, clase desconocida | hay que decidir (ADR si `needs_adr`) antes de que el ticket arranque |
| `no_arrancable` | sin `planner_freeze` ni `catala_metadata` verificados | no se emite prompt de Coder ni de Oracle (§5.1) |

`review_required` es `true` en **todos** los eventos y `aprobado` es `false` siempre. Un evento de
entrada que afirme `payload.estado: aprobado`/`validado` o `payload.aprobado: true` no promociona
nada: se copia en `payload.promociones_rechazadas` con su evidencia y el borrador sigue igual. El
resto de eventos de entrada con `article` se guardan en `evidencia_previa` y añaden un motivo de
revisión; no filtran ni reordenan la salida.

Contrato del evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"inv_spec"` |
| `boe_id` | BOE de la entrada citada, o `null` |
| `article` | identificador completo del precepto (`art-24`, `art-110`, `da-61`), sin apartado |
| `tax_year` | ejercicio de la entrada citada, o `null` |
| `source_commit` | commit fijado de la entrada citada, o `null` |
| `evidence` | `fichero:línea …` de cada afirmación (texto, ticket, umbral, huella, nota) |
| `review_required` | `true` |
| `payload` | `schema`, `source_id`, `unit_path`, `rule_id`, `norma`, `precepto`, `literal`, `literal_span`, `transcrita_en_la_instantanea`, `enunciados`, `limites`, `edge_classes`, `dependencias`, `excepciones`, `ambiguedades`, `notas`, `ticket`, `freeze`, `oracle`, `estado`, `aprobado`, `needs_adr`, `simplificacion`, `revision`, `evidencia_previa`, `promociones_rechazadas`, `borrador` |

`payload.borrador` es el texto markdown del borrador (once secciones: fuente, texto literal,
enunciados, límites, clases de entrada, dependencias, excepciones, regla ambigua, spec congelada,
Oracle y revisión). Los tickets cuya especificación no se puede leer como precepto (norma no fijada,
precepto ausente en la fuente) también emiten evento, con `article: null` o el precepto pedido, sin
borrador por regla: se declaran en vez de adivinarse.

## 11. CLI

```bash
python3 scripts/lg_inv_spec.py borradores                        # todo el repo, JSON
python3 scripts/lg_inv_spec.py --ticket W4-PF-01 --summary       # un ticket, en texto
python3 scripts/lg_inv_spec.py --article RIRPF_439_2007#art-110  # un precepto
python3 scripts/lg_inv_spec.py --ejemplo --summary               # el ejemplo IRPF probado
python3 scripts/lg_inv_spec.py --events eventos.json --pretty    # con evidencia previa
python3 scripts/lg_inv_spec.py --sin-borrador                    # volcado sin el markdown
python3 scripts/lg_inv_spec.py --ticket W1-04 --check            # sale 1 si algo pide revisión
```

Sin `--events`, `run` recorre todos los ficheros que declaran tickets
(`backlog_fragments.ticket_source_paths`: las fusiones de oleada, los fragmentos de todas las
oleadas y `docs/bloque0_backlog.json`) y deduplica por `id` de ticket. El JSON sale con `schema`,
`kind`, `events` y `summary` (`eventos`, `review_required`, `por_estado`, `aprobados` —siempre 0—,
`ambiguas`, `tickets`).

## 12. El ejemplo IRPF probado

Dos tickets reales, que se ejecutan en la suite:

| Ticket | Qué demuestra |
| :--- | :--- |
| `W4-PF-01` (`docs/wave4_backlog/pagos_a_cuenta.json`, RIRPF art. 110) | spec congelada verificada de fragmento y ticket, límites con su artículo, `edge_classes` strict, Oracle independiente y las reglas del precepto (apartados y letras) |
| `W1-04` (`docs/WAVE1_BACKLOG.json`, LIRPF art. 24) | el identificador `art-24` con `unit_path` vacío, la redacción 2026 de la instantánea `pre2027`, la remisión al art. 85 y `no_arrancable` porque su fragmento no declara `planner_freeze` |

```bash
$ python3 scripts/lg_inv_spec.py --ejemplo --summary
lg_inv_spec: 59 borrador(es) de 2 ticket(s), 59 con revisión obligatoria, 0 aprobados
estados: borrador=24, escalado=13, no_arrancable=22
reglas ambiguas: 20
  [borrador] RIRPF_439_2007#art-110.1.b (unit_path=['1', 'b']) — W4-PF-01 RIRPF_439_2007_PRE2027_A@42269705
  [escalado] RIRPF_439_2007#art-110.5 (unit_path=['5']) — W4-PF-01 RIRPF_439_2007@d21982c4
  [no_arrancable] LIRPF_35_2006#art-24 (unit_path=[]) — W1-04 LIRPF_35_2006_PRE2027_A@dd330ae0
```

El evento de `LIRPF_35_2006#art-24` (recortado a lo que fija el contrato):

```json
{
  "kind": "inv_spec",
  "boe_id": "BOE-A-2006-20764",
  "article": "art-24",
  "tax_year": 2026,
  "source_commit": "dd330ae0614f9cf0baed9f67923437b00efbd706",
  "review_required": true,
  "payload": {
    "source_id": "LIRPF_35_2006_PRE2027_A",
    "unit_path": [],
    "rule_id": "LIRPF_35_2006#art-24",
    "estado": "no_arrancable",
    "aprobado": false,
    "needs_adr": false,
    "dependencias": {
      "remisiones": [
        {
          "precepto": "art-85",
          "norma": "LIRPF_35_2006",
          "motivo": "la frase remite a la propia norma",
          "evidencia": "sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md:976 remisión a art-85"
        }
      ]
    }
  }
}
```

Y el arranque del borrador de `RIRPF_439_2007#art-110.1.b`, con la evidencia de cada línea:

```text
### Borrador de especificación — RIRPF_439_2007#art-110.1.b

**Estado**: `borrador` · **sin aprobar** · revisión del Planner obligatoria.

#### 1. Fuente

- Norma: `RIRPF_439_2007_PRE2027_A` (instantánea de RIRPF_439_2007), BOE `BOE-A-2007-6820`, ejercicio 2026.
- Commit fijado: `42269705b9fe77b1a0287b361335ad251c6f0702`.
- Precepto: `art-110` «Importe del fraccionamiento.».
- Unidad: `1.b` (`unit_path` = `['1', 'b']`).
- Líneas: `sources/lirpf_35_2006/2026/pre2027/BOE-A-2007-6820.pre2027-42269705b9fe.md:3296-3301`.
```

## 13. Límites del módulo

- **No escribe**: no toca `sources/`, `src/`, el backlog ni `docs/COVERAGE.md`, y no encola tickets.
  El borrador se queda en el evento (y en `payload.borrador`) hasta que el Planner lo adopte.
- **No decide**: no asigna la regla a un `scope`, no propone nombres del glosario (los `label` de las
  excepciones son propuestas marcadas `propuesta: true`) y no ordena tickets.
- **No valida el esquema del fragmento**: eso es `check_repo.py` y `collect_reports.py`; aquí solo se
  lee y se verifica la huella de la spec congelada.
- **No reimplementa LG19**: consume `backlog_fragments.py`, `lg_backlog.py`, `check_boundaries.py` y
  `normative_impact.py`, y usa sus eventos como evidencia previa; el inventario, el impacto, la cola,
  el grafo y el monitor siguen siendo suyos.
- **Rendimiento**: el recorrido completo del repo son ~8.400 reglas en ~25 s (stdlib, sin red, sin
  caché en disco) y el volcado completo pesa ~150 MB, porque cada regla lleva su texto literal, su
  borrador y su evidencia. Para trabajar se filtra por `--ticket`/`--article`; para el repo entero,
  `--summary` (texto) o `--sin-borrador` (JSON sin el markdown, ~100 MB).

## 14. Tests

`tests/normative/test_lg_inv_spec.py` (44 casos, sin red y sin Catala): un repo de mentira con la
forma de los ficheros reales para el contrato, la descomposición, la vigencia, la spec congelada, los
límites y fronteras, las clases de entrada, la ambigüedad, el Oracle y la regla de no aprobar; y el
repo de verdad para el ejemplo IRPF. Se ejecutan como el resto de la línea:

```bash
python3 -m unittest tests.normative.test_lg_inv_spec -v
```
