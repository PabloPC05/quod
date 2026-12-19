# INV19 1/12 — adaptador XML BOE → registros (`scripts/lg_inv_xml.py`)

`scripts/lg_inv_xml.py` contesta una pregunta concreta: **¿qué gana Quod si lee el XML consolidado
del BOE en vez del Markdown que fija hoy en `sources/`, y a qué precio?** Para contestarla hace dos
cosas, y solo dos: convierte el XML en **registros con bloque, fechas y trazabilidad**, y enfrenta
campo a campo lo que ese registro sabe con lo que sabe el `.md` fijado.

Es el primer módulo de la línea **INV19** (`inv_xml` es su `kind`), no de la línea LG19: consume el
contrato de eventos de `docs/lg_integracion.md`, reutiliza el lector de fuentes de
`scripts/normative_impact.py` y no reimplementa ninguno de los seis módulos LG19. Tampoco toca
`sources/`, `src/` ni `docs/`: `run()` es de solo lectura y la CLI escribe por la salida estándar.

> **Hallazgo de partida.** El `MANIFEST` de Quod no fija **ningún** `.xml`: las 44 entradas del
> `MANIFEST` son Markdown renderizado. Por eso, sobre el corpus real, el adaptador responde
> `review_required: true` con el motivo `sin_fuente_xml_fijada` en vez de inventar una estructura que
> no tiene. Lo que demuestra el módulo es el adaptador sobre XML (sintético y con la forma real del
> BOE) y la tabla de lo que se ganaría; la decisión de fijar XML es de otra ficha.

---

## 1. Auditoría de `legalize-dev/legalize-pipeline`

**Qué se ha leído.** El árbol completo del commit `add9727cf313f9d6092b10bd81fef4c9552916dd`
(2026-12-18T23:33:40Z, el *merge* del PR #218 «fix(es): the daily saw only the first 50 updated laws
of a day»), descargado como instantánea a un directorio temporal y **sin instalar**: ni
`pip install`, ni `uv sync`, ni una sola ejecución del pipeline ni de su suite. Todo lo que sigue son
lecturas del código, contrastadas con sus propios comentarios, no resultados medidos por nosotros.

| Dato | Valor | Dónde |
| :--- | :--- | :--- |
| Licencia | **MIT**, «Copyright (c) 2026 Legalize» | `LICENSE:1-3`, `pyproject.toml` (`license = "MIT"`) |
| Versión | `0.1.0` | `src/legalize/__init__.py:3`, `pyproject.toml` |
| Python | `>= 3.12` | `pyproject.toml` |
| Dependencias | `lxml`, `requests`, `pyyaml`, `click`, `rich`, `pdfplumber`, `pypdfium2` | `pyproject.toml` |
| Tamaño | 209 módulos `.py` en `src/legalize/`, 139 ficheros de test, 2 487 funciones `test_` | recuento del árbol |
| Idiomas | 34 *fetchers* de país; el de España es `fetcher/es/` | `ARCHITECTURE.md`, `src/legalize/countries.py` |

### 1.1. Los modelos (`src/legalize/models.py`)

El modelo es multi-país y de tres capas: **norma → bloque → versión → párrafo**.

| Clase | Línea | Papel |
| :--- | :--- | :--- |
| `Rank` | 20 | Rango normativo como cadena libre con constantes; incluye las forales (`ley_foral`, `decreto_foral_legislativo`…) |
| `CommitType`, `NormStatus`, `TextState` | 87, 98, 108 | Tipos de commit, estado de la norma y **qué es el cuerpo**: `point_in_time`, `current`, `as_enacted` |
| `ParagraphRole` + `HEADING_ROLES` | 129, 165 | 18 papeles (`article`, `chapter`, `annex`…) y el conjunto que abre unidad |
| `Paragraph` | 181 | `css_class`, `text`, `role`, `expiry_date` |
| `Version` | 194 | `norm_id`, `publication_date`, `effective_date`, `paragraphs`, `superseded_before_commencement`, `text_state`, `source` |
| `Block` | 224 | `id`, `block_type`, `title`, `versions`, `expiry_date` |
| `NormMetadata` | 244 | Identificador, país, rango, fechas, `extra` con los campos de país |
| `Reform` | 296 | `date`, `norm_id`, `affected_blocks`, `change_note`, `effective_date` |

Lo que este modelo acierta y Quod debe copiar **como idea**: la redacción es una lista de versiones
con **dos fechas por versión** y una fecha de caducidad por bloque. Lo que no acierta del todo: el
`Reform.change_note` se declara «deliberadamente libre» (`models.py:301`) y por eso no es
citable; la caducidad solo existe por bloque, no por unidad.

### 1.2. El parser XML (`src/legalize/transformer/xml_parser.py`)

- `parse_text_xml(bytes) -> list[Block]` (l. 327) recorre `root.iter("bloque")` (l. 340) y, dentro de
  cada bloque, los `<version>` **hijos directos**.
- Lee `fecha_publicacion` y `fecha_vigencia` de cada `<version>`; `_parse_date` (l. 51) devuelve
  `None` para la cadena vacía, para el centinela `99999999` y para cualquier año `> 2100`.
- **Una versión sin `fecha_publicacion` se descarta en silencio** (l. 381, `continue`): su texto
  desaparece del corpus sin aviso. Es el defecto que este módulo no repite (§2.5).
- `get_block_at_date` (l. 433) elige por `in_force_from` (`effective_date or publication_date`,
  `models.py:212`) y no por publicación; si el bloque caducó antes de la fecha, solo sobreviven las
  versiones que entraron en vigor con la caducidad (l. 447-454).
- Usa `lxml` con `recover=True` (l. 335): un XML mal formado no revienta. `xml.etree` de la stdlib es
  estricto, y el adaptador lo paga con un aviso explícito en vez de con un documento a medias.
- `extract_reforms` (l. 418) y la versión de `fetcher/es/parser.py:60` **no coinciden**: la genérica
  agrupa por `(publicación, norma)` y pierde la fecha de efectos; la de España agrupa por
  `(publicación, norma, efectos)` (l. 66) y conserva las etapas de entrada en vigor. Dos lecturas del
  mismo XML en el mismo repo.

### 1.3. Las versiones

El pipeline resuelve el problema de las versiones en tres piezas que conviene entender juntas:

1. **`fecha_vigencia` por versión**, con `None` cuando el BOE calla y `in_force_from` cayendo a la
   publicación. Su propio comentario (`models.py:215-218`) cifra el desacuerdo en el **88,6 % de las
   normas** españolas (7 525 posteriores, 233 retroactivas, 808 con más de 30 días). Quod comparte la
   distinción: `docs/lg_temporal.md` la separa en tres campos y el corpus ya trae la instantánea
   `pre2027` justo por esto.
2. **`fecha_caducidad` por bloque**, y la regla de la l. 447-454 como forma de no publicar como
   vigente el último texto vivo de un precepto derogado. Su comentario cifraba el defecto en
   «622 de 9 723 bloques (6,4 %)».
3. **`superseded_before_commencement`** (`fetcher/es/parser.py:21`, `_mark_superseded_wording`): la
   heurística para detectar una redacción proyectada que nunca llegó a regir, comparando la cita
   literal que trae la versión posterior. Es la respuesta del pipeline al mismo problema que Quod
   resuelve a mano con `pre2027`.

### 1.4. La licencia, y qué permite

MIT permite usar, copiar, modificar y distribuir **conservando el aviso de copyright y la licencia**.
Es decir: copiar código del pipeline a Quod sería legal con tal de arrastrar su `LICENSE` y su
titularidad a un repo que no es MIT. **La decisión de este módulo es no copiar ni una línea**: lo que
se reutiliza es el *formato* (`<bloque>/<version>/<p>` y el significado de sus fechas), que es del
BOE, más las ideas de §1.1-1.3, que se reimplementan en stdlib y se citan aquí. El adaptador
depende solo de `xml.etree.ElementTree` y de `scripts/normative_impact.py`.

---

## 2. El adaptador

### 2.1. De XML a registro

```text
<response><data>
  <metadatos>  identificador, fecha_publicacion, fecha_vigencia, fecha_disposicion,
               fecha_actualizacion, fecha_derogacion, titulo, url_eli…
  <texto>
    <bloque id="a24" tipo="precepto" titulo="Artículo 24. …" fecha_caducidad="AAAAMMDD">
      <version id_norma="BOE-A-…" fecha_publicacion="AAAAMMDD" fecha_vigencia="AAAAMMDD">
        <p class="parrafo">1. …</p>          ← el número del texto abre el apartado
        <p class="parrafo_2">a) …</p>        ← la letra del texto abre la letra
        <blockquote><p class="nota_pie">…</p></blockquote>   ← la reforma fechada, no una unidad
```

Una fila por **(bloque, versión, unidad)**:

```json
{"article": "art-24",
 "bloque":  {"id": "a24", "tipo": "precepto", "titulo": "Artículo 24. …", "caducidad": null},
 "version": {"id_norma": "BOE-A-2006-20764", "publicacion": "2006-11-29",
             "vigencia": "2007-01-01", "en_vigor_desde": "2007-01-01"},
 "unidad":  {"ruta": ["1", "a"], "parrafos": 1, "huella": "…", "referencias": ["BOE-A-2014-…"]}}
```

El bloque que declara el precepto, las fechas de la redacción que lo escribió y la huella SHA-256 de
la unidad concreta. `registros()` es esa función, pura y sin evento de por medio; `run()` la usa para
contestar.

### 2.2. El precepto sale del título, no del `id`

`titulo="Artículo 24. …"` → `art-24`; `titulo="Disposición adicional sexagésima primera. …"` →
`da-61`. La normalización es la de `normative_impact.parse_precept_heading` (misma tabla de ordinales
que usan `lg_temporal` y `lg_grafo`), así que `art. 24`, `Artículo 24`, `art 24 bis`, `DA 61` y
`DF única` caen en la misma clave que el resto de la línea.

Si el título no se deja leer se prueba el `id` del BOE (`a24` → `art-24`, `da61` → `da-61`), pero
**solo** para bloques con `tipo="precepto"`: en el XML real de la Constitución, `a1` es un encabezado
y `art-1` de verdad es `<bloque id="a1" tipo="precepto">`; confundirlos sería peor que no resolver.

### 2.3. Las fechas

| Concepto | Campo del registro | Si el BOE calla |
| :--- | :--- | :--- |
| Publicación de la redacción | `version.publicacion` | `null`, y la versión **se conserva** con aviso |
| Vigencia declarada | `version.vigencia` | `null` (el centinela `99999999` es `null`, no una fecha) |
| En vigor desde | `version.en_vigor_desde` = vigencia o publicación | la publicación, que es lo que significa el silencio |
| Caducidad del bloque | `bloque.caducidad` | `null` |
| Devengo de la consulta | `payload.devengo` = `as_of` o `tax_year-12-31` | `null` y revisión |

### 2.4. La selección: vigencia, no publicación

1. Candidatas: las versiones con `en_vigor_desde <= devengo`.
2. Se elige el máximo por `(en_vigor_desde, publicación, id_norma)` — desempate estable.
3. Se calcula **también** la lectura por publicación y se informa `seleccion.coinciden`. Cuando las
   dos lecturas eligen normas distintas, el evento lleva `review_required: true` y el motivo
   `lectura_por_publicacion_distinta`: es el caso del texto publicado en 2026 con efectos 2027, el
   que Quod ya esquiva con la instantánea `pre2027` y el que el pipeline audita con
   `_mark_superseded_wording`.
4. Si el bloque caducó antes del devengo y ninguna versión entra en vigor con la caducidad →
   `bloque_caducado_antes_del_devengo`, **sin** devolver el último texto vivo. Si la derogación está
   materializada como una versión más, esa es la que responde: es la misma regla del pipeline
   (§1.3.2), reimplementada.
5. Si solo hay redacciones posteriores al devengo → `solo_redaccion_posterior_al_devengo` y
   `version: null`. Un texto de 2027 nunca se devuelve como derecho de 2026.

### 2.5. Donde el adaptador es más conservador que el pipeline

| Caso | `legalize-pipeline` | `lg_inv_xml.py` |
| :--- | :--- | :--- |
| `<version>` sin `fecha_publicacion` | se descarta en silencio (`xml_parser.py:381`) | se conserva sin fecha + aviso + `review_required` |
| XML mal formado | `lxml` con `recover=True` lee lo que pueda | aviso `xml_ilegible`, cero bloques, revisión |
| Redacción futura sin redacción previa | `get_block_at_date` devuelve `None` | `None` **y** motivo explícito con la fecha de la más antigua |
| Apartados y letras | no se extraen; el render los deja como prosa | `unit_path` con revisión cuando la numeración se reinicia o una unidad se reabre |

### 2.6. `unit_path`: apartado y letra, del texto

La regla la decide **el texto del párrafo**, no la clase CSS:

| Párrafo | Unidad |
| :--- | :--- |
| `1. …` / `2.º …` / `3.ª …` | apartado `["1"]`, `["2"]`, `["3"]` |
| `a) …` tras un apartado | `["1", "a"]` |
| `a) …` sin apartado (disposiciones) | `["a"]` |
| `a') …` dentro de `a)` | `["1", "a'"]` (la prima es del BOE, se conserva) |
| texto sin marca | sigue en la unidad vigente; el artículo entero es `[]` |
| `2015. …` (cuatro cifras) | no es apartado |
| `<blockquote>`, `<table>`, `<ol>` | no abren unidad: la cita se guarda como nota y la tabla se cuenta en avisos |

Por qué **no** se usa la clase CSS: el pipeline mapea 59 clases a Markdown
(`transformer/markdown.py:38`) y 48 más a papeles (`transformer/structure.py:32`), pero el propio
BOE usa `parrafo` para el primer nivel de apartado y `parrafo_2` tanto para letras como para
sangrados de continuación. La clase dice sangría; el número dice unidad.

Cuando la partición es dudosa —numeración reiniciada, unidad reabierta, elemento sin unidad— el
registro se conserva **tal cual** y el evento pide revisión. No hay `"?"`, ni `""`, ni un ordinal
supuesto: un camino que no consta no se emite.

### 2.7. Trazabilidad

| Dato | De dónde |
| :--- | :--- |
| `trazabilidad.local_path` | `local_path` de la entrada del `MANIFEST` |
| `trazabilidad.commit` | `commit` de la entrada, solo si es SHA-1 de 40 hex; si no, `null` |
| `trazabilidad.sha256` | `sha256` fijado en el `MANIFEST`; si falta, se calcula del fichero |
| `trazabilidad.id_norma` | `id_norma` del `<version>` elegido: la norma que redactó el precepto |
| `trazabilidad.bloque_id` | `id` del `<bloque>` del BOE |
| `payload.referencias` | `referencia` de las `<a class="refPost">` del texto elegido |
| `payload.notas` | notas `<blockquote>` con su fecha de efectos, resuelta con `normative_impact.find_dates` |

Las `evidence` del evento son el **ancla del precepto en el fichero fijado**
(`sources/<ruta>#art-24`): lo único que un consumidor puede seguir hasta la fuente. La huella
(`sha256`), el commit y el `boe_id` identifican la fuente pero **no** la línea, así que no se
publican como evidencia: viajan en `payload.trazabilidad` y en `source_commit`, donde nadie los
confunde con una cita. Sin precepto no hay ancla que ofrecer y la lista va vacía, en vez de llevar
una miga legible.

### 2.8. Contrato

```python
def run(root: pathlib.Path, events: list[dict]) -> list[dict]:
```

| Clave | Regla |
| :--- | :--- |
| `kind` | `"inv_xml"` |
| `boe_id` | el del evento; `null` si no venía y no hay de dónde sacarlo |
| `article` | identificador completo (`art-24`, `da-61`); `null` si el evento no nombra precepto (no se deduce) |
| `tax_year` | entero o `null` |
| `source_commit` | commit de la fuente usada, 40 hex, o `null` |
| `evidence` | ancla del precepto en el fichero fijado (§2.7); vacía cuando no hay precepto o no hay fuente |
| `review_required` | decisión, nunca `null` |
| `payload` | `schema`, `modo`, `boe_id`, `source_id`, `unit_path`, `devengo`, `registros`, `bloques`, `preceptos`, `seleccion`, `bloque`, `version`, `fechas`, `unidades`, `unidad`, `referencias`, `notas`, `trazabilidad`, `avisos` y, según el modo, `comparacion` o `markdown` |

Modos (`payload.modo`):

| Modo | Qué devuelve |
| :--- | :--- |
| `registro` (defecto) | un evento con la unidad citada (o el artículo entero) |
| `inventario` | un evento por unidad citable del precepto, más el artículo entero (`[]`) |
| `comparar` | el registro **y** `payload.comparacion`: la tabla XML ↔ Markdown |
| `markdown` | el registro desde el `.md` fijado, sin XML: lo que el corpus sabe hoy |

La entrada no se muta: el integrador compara antes/después y un módulo que escribe en el sitio le
rompe la contabilidad.

---

## 3. XML frente a Markdown

La comparación no es prosa: `modo: "comparar"` emite 11 filas con `xml`, `markdown`,
`disponible_en`, `comparable` y `coincide`. Una fila que un lado no puede dar **no coincide ni deja
de coincidir**: queda `coincide: null` con `comparable: false` y el motivo.

| Campo | XML (`<texto>` + `<metadatos>`) | Markdown (`sources/`) |
| :--- | :--- | :--- |
| `identificador` | `<identificador>` | `identifier` del frontmatter |
| `publicacion`, `disposicion`, `vigencia_de_la_norma`, `actualizacion` | `<metadatos>` | `publication_date`, `enactment_date`, `entry_into_force`, `last_updated` |
| `precepto` | `<bloque tipo="precepto">` + `titulo` | encabezado `###### Artículo 24. …` |
| `fecha_de_la_redaccion` | `fecha_publicacion` de **cada** versión | **no existe**: un fichero por norma y fecha |
| `procedimiento_de_la_redaccion` | `id_norma` de **cada** versión | **no existe** como campo; la norma reformadora solo se cita en prosa |
| `caducidad_del_bloque` | `fecha_caducidad` por bloque | **no existe**: la derogación solo llega como texto `(Derogado)` o nota |
| `inventario_de_unidades` | apartados y letras por redacción | **no existe** como índice |
| `referencias_explicitas` | `referencia` del ancla del BOE | el render conserva el enlace, no el identificador |

Lo que se gana: **fechas por precepto y por redacción**, el nombre de la norma que redactó cada
tramo, la caducidad por bloque y las remisiones tipadas. Es exactamente lo que `lg_temporal` hoy tiene
que deducir del frontmatter (una fecha para todo el fichero) y de las notas `<small>`.

Lo que se pierde: el frontmatter del `.md` es más rico que `<metadatos>` porque agrega catálogo,
sumario y boletín (`article_count`, `provision_count`, `subjects`, `summary`, `department`,
`pdf_url`, `journal_issue`, `page_start/page_end`, `reuse_conditions`…). El XML de `<texto>` no los
trae: viven en otros dos endpoints (`/metadatos` y el sumario) y en `config.yaml`. Quien fije XML
tendrá que seguir pidiendo el catálogo aparte.

Y una advertencia de receta: la huella de un precepto **no** es comparable entre los dos lados —el
`.md` hashea el texto renderizado con sus líneas y el XML hashea los párrafos originales—, por eso el
adaptador no la empareja y lo dice.

---

## 4. Reutilización concreta recomendada

Ordenado por lo que más aprieta, con lo que hay que hacer y lo que cuesta. Nada de esto implica
copiar código del pipeline (§1.4).

1. **Adoptar el modelo de dos fechas por redacción.** En `lg_temporal` la fecha de la redacción sale
   de `source_effective_date` del `MANIFEST` y de las notas del precepto: una por instantánea. El
   XML da `fecha_publicacion` + `fecha_vigencia` por `<version>` y por bloque. Acción: si algún día
   se fija XML, `lg_temporal` debe leer `en_vigor_desde` por precepto en vez de la fecha del fichero,
   y quitar la rama `cambio_de_redaccion_sin_fecha_declarada` para los preceptos que el XML fecha.
2. **Adoptar la regla de caducidad del bloque** (§2.4.4) como criterio de `lg_auditoria`: hoy la
   derogación se detecta por el texto `(Derogado)` de la redacción elegida; con XML hay una fecha
   por bloque que permite decir «este precepto no regía el 31-12» sin leer el cuerpo.
3. **Adoptar `unit_path` como vocabulario común.** `lg_grafo` ya emite `apartado` en sus aristas y
   `lg_backlog` cita `art. 68.4`; el adaptador produce la ruta estructurada (`["68","4"]`). Acción:
   que la cita de un precepto viaje como `unit_path` y no como cadena parseada por cada módulo.
4. **Reutilizar el analizador de preceptos de `normative_impact`** —lo que este módulo ya hace— en
   lugar de escribir una tabla de rangos: `parse_precept_heading` cubre artículos, disposiciones y
   ordinales, y es el mismo que usan los seis módulos LG19. El `Rank` del pipeline (37 constantes)
   no aporta nada a Quod: `sources/` ya trae `rank` en el frontmatter.
5. **No reutilizar el mapeo CSS → Markdown** (59 clases) ni `ParagraphRole` (18 papeles). Es la capa
   que el propio pipeline quiere dejar atrás (`structure.py:21-31`) y la que obliga a tratar el
   párrafo por su clase y no por su texto. `unit_path` lo sustituye para nuestro caso de uso.
6. **No reutilizar `lxml`.** El pipeline lo necesita por `recover=True` sobre XML real; Quod exige
   stdlib. `xml.etree` + un aviso `xml_ilegible` da la misma garantía de «no reviento» sin dependencia
   nueva, a cambio de no leer XML truncado.
7. **Si algún día se copia literalmente algo del pipeline, su `LICENSE` viaja con ello.** MIT lo
   permite; el aviso de copyright de Legalize tendría que aparecer en Quod. Hoy no hay ninguna copia:
   este módulo comparte formato y semántica, no implementación.

---

## 5. Casos verificados

| Caso | Qué demuestra |
| :--- | :--- |
| Texto publicado el 2026-11-26 con vigencia 2027-01-01 | el devengo 2026 elige la redacción anterior, `coinciden: false` y revisión; el devengo 2027 elige la nueva y no pide revisión |
| `<version>` con `fecha_vigencia="99999999"` | vigencia `null`, `en_vigor_desde` = publicación: el centinela no es fecha |
| `<version>` sin `fecha_publicacion` | se conserva con `publicacion: null` y aviso; no se descarta |
| `<bloque fecha_caducidad>` anterior al devengo | `bloque_caducado_antes_del_devengo`, sin devolver el último texto vivo |
| Caducidad materializada como versión `(Derogado)` | esa versión es la que responde |
| Única redacción posterior al devengo | `solo_redaccion_posterior_al_devengo` y `version: null` |
| Artículo `1.`, `a)`, `b)`, `2.` | `unit_path` `["1"]`, `["1","a"]`, `["1","b"]`, `["2"]` |
| Disposición con letras y sin apartados | `["a"]`, `["b"]` |
| Letra con prima `a')` | `["1","a'"]` |
| Numeración reiniciada | aviso `numeracion_reiniciada` y revisión |
| `<blockquote>` con `2.` | no abre apartado: es nota |
| `<table>` dentro de una versión | aviso `elemento_sin_unidad`, y no inventa unidad |
| XML mal formado | aviso `xml_ilegible`, cero bloques, sin excepción |
| XML con espacio de nombres | se lee igual (nombre local de la etiqueta) |
| `payload.xml` fuera de `sources/` | `xml_fuera_del_corpus`: no se abre |
| `MANIFEST` sin `.xml` (corpus real) | `sin_fuente_xml_fijada` y revisión |
| LIRPF art. 24 en el corpus real | `markdown` con `publication_date` 2006-11-29, `entry_into_force` 2007-01-01, `last_updated` 2027-01-01 y la línea del precepto |
| XML y `.md` del mismo texto | las cuatro fechas de norma y el precepto coinciden; los cinco campos de redacción salen `solo_xml` |
| `Disposición derogatoria.` sin ordinal | clave `dd-?` (convención de LG19) y reparable: `seleccionar("dd-?", …)` la encuentra |

### Sobre un XML real del BOE

Además de los casos sintéticos, el adaptador se pasó una vez —a mano, sin fijar el fichero en el
repo— sobre `tests/fixtures/constitucion-sample.xml` del commit auditado (16 727 bytes, el ejemplo
del `/texto` de la Constitución que usa el propio pipeline). Resultado:

| Medida | Valor |
| :--- | :--- |
| Bloques | 17 (`precepto` 10, `encabezado` 5, `preambulo` 1, `firma` 1) |
| Bloques con precepto resuelto | 10 (`art-1`, `art-2`, `art-3`, `art-10`, `art-13`, `art-49`, `art-135`, `da-1`, `dd-?`, `df-?`) |
| Registros (bloque × versión × unidad) | 43 |
| Avisos | 0: ni numeración reiniciada ni elementos sin unidad |
| `<metadatos>` | vacío, y `boe_id` `null`: el `/texto` no los trae, se piden a `/metadatos` |

Los dos títulos sin ordinal del final de la Constitución salen como `dd-?` y `df-?`, que es lo que
produce la propia convención de LG19 (`normative_impact.parse_precept_heading`) y por eso se aceptan
como `article` de entrada: una clave que el módulo publica tiene que poder pedirse de vuelta.

---

## 6. CLI

```bash
python3 scripts/lg_inv_xml.py --cases
python3 scripts/lg_inv_xml.py --event '{"kind":"inv_xml","boe_id":"BOE-A-2006-20764",
  "article":"art-24","tax_year":2026,"payload":{}}' --pretty
python3 scripts/lg_inv_xml.py --events consultas.json
python3 scripts/lg_inv_xml.py --events - --check          # 1 si algo pide revisión
python3 scripts/lg_inv_xml.py --events consultas.json --root /ruta/al/repo
```

Códigos de salida: `0` correcto, `1` con `--check` cuando algún evento lleva `review_required: true`,
`2` error de uso o JSON ilegible. No escribe ficheros y no toca `_target/`.

---

## 7. Límites conocidos

- **El corpus real no tiene XML.** El adaptador está probado sobre XML sintético con la forma del BOE
  y sobre el Markdown fijado, no sobre los XML de las normas de Quod: no hay ninguno. Un XML real
  puede traer variantes (anexos con `<table>`, imágenes, `caduca` por párrafo) que aquí solo se
  avisan.
- **`xml.etree` es estricto.** Un XML truncado no se lee a medias: se avisa y el evento pide revisión.
  El pipeline, con `lxml recover=True`, sí lo intenta.
- **La partición en apartados y letras es heurística por el texto.** El BOE numera `1.`, pero también
  hay artículos que usan `1.º`, `—` o `(1)`. Lo que no se reconoce se queda en la unidad vigente y se
  avisa; no se adivina. Los casos dudosos salen con `review_required`.
- **Una sola lectura de fechas.** No se implementa `superseded_before_commencement`: detectar que una
  redacción proyectada no llegó a regir exige comparar citas literales entre versiones y aquí no se
  hace (§1.3.3 queda como recomendación).
- **Los metadatos vienen en otra llamada.** El BOE sirve `<texto>` y `<metadatos>` en dos endpoints;
  el adaptador lee los dos si el documento los trae (como la instantánea de prueba) y no los pide.
- **`payload.xml` solo admite rutas de `sources/`.** Es deliberado: un evento no puede hacer que el
  adaptador abra `/etc/passwd` ni un fichero de fuera del corpus.
- **El nombre no casa con el guardián de alcance de la CI LG19 en la base de esta ficha.**
  `.github/workflows/legalize.yml:96` acepta `scripts/lg_[a-z]+\.py`; `lg_inv_xml.py` lleva dos
  guiones bajos y ese filtro lo rechazaría. Comprobado contra las ramas de la ronda 2: el guardián
  nuevo (`scripts/lg_ci_r2.py` en `feat/lg19-r2-ci`, aún en revisión) ya usa `[a-z0-9_]+` y lo
  acepta, y su `unittest discover -p "test_*.py"` corre este test sin tocar nada. No se modifica el
  workflow en esta ficha (no es de la línea INV19); queda anotado para el integrador.
- **No se ejecutó el pipeline auditado.** Ni su suite, ni `clerk`, ni `nix`. La auditoría es lectura.

---

## 8. Tests

```bash
python3 tests/normative/test_lg_inv_xml.py            # 64 tests, sin red y sin Catala
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"   # la línea entera: 433
```

Cubren el contrato de eventos, el adaptador (bloques, versiones, fechas, `unit_path`,
trazabilidad), la selección por vigencia frente a publicación, la tabla XML ↔ Markdown, el corpus
real de la LIRPF y la CLI con sus códigos de salida.
