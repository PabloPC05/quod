# Inventario maestro determinista e incremental (INV19 3/12)

`scripts/lg_inv_inventario.py` es la **capa de estado** del inventario normativo: no vuelve a leer el
corpus ni a decidir qué está formalizado —eso es `scripts/lg_backlog.py`, con la medición de
cobertura de la ronda 2— y añade lo que faltaba para que el inventario sirva a varios módulos a la
vez sin perder historial ni contar dos veces:

1. **clave por versión y unidad**, no por fichero ni por línea;
2. **delta incremental idempotente**: `run(root, events)` devuelve solo lo que cambió;
3. **almacén local reconstruible** desde el manifiesto y los registros, con huella SHA-256;
4. **exportación JSON** estable para los demás módulos de la línea.

No escribe en `sources/` ni en `src/`, no descarga, no ejecuta Catala y no muta los eventos que
recibe. Cumple el contrato común de los `scripts/lg_<nombre>.py`
(`run(root: Path, events: list[dict]) -> list[dict]` offline) y su CLI imprime JSON.

## 1. Qué reutiliza de LG19 (y qué no repite)

| Pieza de `lg_backlog` | Para qué la usa este módulo |
| :--- | :--- |
| `load_manifest` | fuentes fijadas, `boe_id`, `tax_year`, `commit`, `sha256`, `local_path`, rol (`base`, `snapshot_of`, `historical_of`) |
| `build_inventory` | estado de inventario por precepto **y apartado**, evidencia `fichero:línea`, `gaps`, `source_entry` y `review_required` |
| `_use_for_preceptos` | qué precepto (y qué apartado) declara una instantánea o una histórica: la atribución de la redacción vigente, tal cual |
| `_EJE_POR_ESTADO`, `_EJE_APARTADO` | los ejes `completa`, `parcial`, `cita`, `exclusion`, `planificado`, `sin_evidencia` |
| `build_cobertura` | los denominadores de la ronda 2, para contrastar que el almacén no cuenta dos veces |
| `index_preceptos` | el texto de cada precepto en cada entrada del manifiesto (huella de texto) |

Si `lg_backlog` no expone esa API (rama sin la ronda 2), el módulo **falla con un mensaje explícito**
en lugar de degradar en silencio: integrar `origin/feat/lg19-r2-cobertura` es requisito.

## 2. El evento

Ocho campos del contrato común, ni uno más:

```json
{
  "kind": "inv_inventario",
  "boe_id": "BOE-A-2006-20764",
  "article": "art-24",
  "tax_year": 2026,
  "source_commit": "dd330ae0614f9cf0baed9f67923437b00efbd706",
  "evidence": ["sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md#art-24", "commit:dd330ae…", "src/lirpf/2026/real_estate_income.catala_en.md:667"],
  "review_required": false,
  "payload": {
    "schema": "quod.lg.inv.unidad/1",
    "clave": "LIRPF_35_2006|2026|dd330ae0…|f6d1505b…|art-24.1",
    "source_id": "LIRPF_35_2006",
    "unidad_id": "art-24.1",
    "unit_path": ["1"],
    "nivel": "apartado",
    "version": {"entradas": ["LIRPF_35_2006_PRE2027_A"], "rol": "instantanea", "tax_year": 2026, "commit": "dd330ae0…", "sha256": "f6d1505b…"},
    "estado": "nuevo",
    "huella": "b1f…",
    "huella_texto": "9ac…",
    "resumen": {},
    "historial": [{"huella": "b1f…", "estado": "nuevo", "version": {…}, "resumen": {…}}],
    "cambios": [],
    "datos": {…},
    "ingesta": {"total": 0, "por_kind": {}, "evidencia": []},
    "cuenta": true,
    "motivo_no_cuenta": null
  }
}
```

`article` es **el identificador completo** del precepto (`art-24`, `da-61`, `dt-9`, `dd-2`, `df-1`).
`unit_path` es la lista de apartados —vacía si la unidad es el artículo— y `unidad_id` la compone:
`art-24` o `art-24.1`. Los datos que faltan van a `null` (nunca a `""` ni a `0`).

`schema()` devuelve esta descripción y `validar_eventos(events)` la comprueba de verdad (campos de
más y de menos, `kind`, tipos, `huella` de 64 hex, `historial` que cierra con la huella del evento).

## 3. La clave: versión y unidad

```
clave = source_id | tax_year | commit | sha256 | unidad_id
```

| Pieza | De dónde sale |
| :--- | :--- |
| `source_id` | la norma **base**: en una instantánea o una histórica, la norma que sustituyen |
| `tax_year`, `commit`, `sha256` | la entrada del `MANIFEST` que declara la redacción de esa unidad |
| `unidad_id` | `art-24` (artículo) o `art-24.1` (apartado) |

Consecuencias que se comprueban en los tests:

- **La clave no lleva el fichero ni la línea.** Mover una definición dentro de un módulo no crea una
  unidad nueva; cambiar el `commit` de la fuente, sí.
- **La misma unidad tiene una clave por versión.** El art. 24 de la LIRPF en 2026 (`PRE2027_A`) y su
  redacción con efectos 2027 (la entrada base) son **dos** registros, no uno que se pisa.
- **Sin `commit` ni `sha256` la clave lleva discriminante** (`…|entrada:LEY_7_2020|art-3`): dos
  entradas sin huella no se funden en una sola clave por accidente.
- **Mismo `(commit, sha256)` es una sola versión.** Si dos entradas del manifiesto traen la misma
  huella, producen un único registro y `version.entradas` las lista todas: eso es lo que impide
  contar dos veces la misma redacción.

## 4. Unidades: hojas y contenedores

| Nivel | `unit_path` | ¿Cuenta? |
| :--- | :--- | :--- |
| `apartado` | `["1"]`, `["11"]` | Sí, si es la versión vigente |
| `articulo` de un precepto **sin** apartados numerados (`art. 22`, una DA) | `[]` | Sí, si es la versión vigente |
| `articulo` **contenedor** de un precepto con apartados (`art. 24`) | `[]` | **No**: su estado se deriva de sus hojas |

El contenedor se publica porque hace falta para leer el inventario por artículo (y para el export de
nivel `articulo`), pero `cuenta: false` y `motivo_no_cuenta: "contenedor_de_apartados:N"` lo dejan
fuera de cualquier denominador.

## 5. Sin doble conteo

| Regla | Cómo se ve en el almacén |
| :--- | :--- |
| Solo cuenta la hoja | `cuenta: false` en todo contenedor (`contenedor_no_cuenta`) |
| Una sola versión cuenta por unidad | `cuenta: false` + `redaccion_sustituida_por:<entrada>` en la versión que LG19 ya no atribuye |
| La redacción histórica se conserva y no cuenta | `rol: historica`, `cuenta: false`, `redaccion_historica:2012` |
| Mismo `(commit, sha256)`, una sola versión | `version.entradas` con varias entradas y **un** registro (`versiones_fundidas`) |

En la ejecución de referencia (44 fuentes, 5 769 preceptos): 15 792 unidades, 13 050 contables, 2 729
contenedores fuera del denominador, 13 redacciones sustituidas y 1 histórica. Los contables
**cuadran exactamente** con el denominador de apartados de la cobertura medida de la ronda 2
(13 050) y los preceptos cubiertos con su denominador de preceptos (5 769): ese es el invariante
`denominador_coincide_con_lg_backlog`.

## 6. Sin perder historial

`payload.historial` acumula **una entrada por huella distinta**, en orden de llegada, con su versión y
un resumen compacto. Los estados del delta son:

| `payload.estado` | Cuándo | ¿Se emite? |
| :--- | :--- | :--- |
| `nuevo` | la clave no estaba en la historia recibida | Sí |
| `actualizado` | estaba y la huella cambió | Sí, con `cambios` |
| `sin_cambio` | estaba y la huella es la misma | No: se cuenta en `delta.por_estado` |
| `retirado` | está en la historia y ya no en el manifiesto | Sí, con `datos: null` |

Nada se borra:

- una redacción sustituida sigue siendo su propio registro, con su historial;
- una unidad retirada conserva sus huellas y su última versión (solo pierde `datos`, que ya no se
  puede releer), y su motivo pasa a `retirada_del_manifiesto`;
- reaplicar el delta no añade entradas repetidas: `almacen(root, delta + delta)` deja
  `sin_cambio` en todo y el historial con la misma longitud que antes.

`cambios` nombra los campos que se movieron (`texto`, `estado_inventario`, `precision`,
`evidencia_de_formalizacion`, `evidencia_de_exclusion`, `apartados`, `modulos`, `gaps`,
`review_required`, `version`).

## 7. La huella

```
huella = sha256( canónico( clave_version + unidad_id + proyección ) )
```

| Entra | No entra |
| :--- | :--- |
| el texto del precepto **en esa versión** (`huella_texto`) | los números de línea |
| el estado de inventario (`formalizado`, `cita_sin_formalizar`…) y la precisión | el orden de los eventos recibidos |
| los `gaps` y los módulos que citan el precepto | marcas de tiempo |
| los **ficheros** que lo formalizan o lo excluyen (sin `:línea`) | rutas de tests como si formalizaran |

Por eso un cambio de maquetación de un módulo no mueve la huella, pero que un módulo entre o salga
de la formalización sí. La huella de texto es la del **precepto entero**: el inventario de LG19
indexa apartados por identificador, no por texto aislado, así que un cambio de redacción en el
apartado 2 mueve la huella de todas las hojas de ese precepto (está en `limites`).

## 8. Ingestión de eventos

| Entrada | Qué hace |
| :--- | :--- |
| eventos `inv_inventario` | son la **historia**: se toma `payload.historial` (o, si no viene, `huella` + `version`) y se funde por clave sin perder entradas ni repetir huellas consecutivas |
| eventos de los demás `lg_*` (`monitor`, `temporal`, `grafo`, `auditoria`, `backlog`, `cola`) | se pasan a `lg_backlog.build_inventory` como evidencia (un impacto sube `review_required`) y se anotan en la unidad que declaran (`boe_id` + `article`) en `payload.ingesta` |

`ingesta` del almacén resume: `recibidos`, `propios`, `ajenos`, `por_kind`, `descartados` (eventos
propios sin clave o sin huella) y `unidades_anotadas`. Un evento que declara un precepto que el
corpus no tiene **no crea** una unidad.

## 9. El almacén

```json
{
  "schema": "quod.lg.inv.almacen/1",
  "manifiesto": {"fuentes": 44, "huella": "5eeb…"},
  "fuentes": [{"id": "LIRPF_35_2006_PRE2027_A", "source_id": "LIRPF_35_2006", "rol": "instantanea", "suma_al_denominador": false, "preceptos_indexados": 4}],
  "versiones": [{"id": "LIRPF_35_2006|2026|688d…|37c4…|*", "unidades": 5 765, "unidades_contables": 5 761}],
  "unidades": [ …los registros, ordenados por clave… ],
  "registros": [ …el diario: los eventos que produjeron el almacén… ],
  "indice": {"por_source_id": {}, "por_nivel": {}, "por_estado_inventario": {}, "por_eje": {}},
  "delta": {"por_estado": {"nuevo": 0, "actualizado": 0, "sin_cambio": 15 792, "retirado": 0}, "claves": {}},
  "no_doble_conteo": {"reglas": [], "contenedores": 2 729, "redacciones_sustituidas": 13, "redacciones_historicas": 1, "versiones_fundidas": 0},
  "ingesta": {"recibidos": 0, "propios": 0, "ajenos": 0, "por_kind": {}, "descartados": 0, "unidades_anotadas": 0},
  "invariantes": [{"id": "claves_unicas", "ok": true, "detalle": "…"}],
  "huella": {"manifiesto": "5eeb…", "unidades": "…", "almacen": "…"},
  "limites": ["…"]
}
```

- **`registros` es el diario, y son eventos del contrato**: alimentarlos a `run` reconstruye el
  almacén sin emitir delta. Por eso el fichero ocupa el doble que las unidades; su destino natural
  es `_target/` (ignorado por git), no el repositorio.
- **`huella.almacen`** se calcula sobre todo el contenido menos el propio bloque de huellas, el
  delta, los invariantes, la cobertura y los límites: así un almacén reconstruido desde el
  manifiesto y los registros da **la misma** huella, y un fichero manipulado se detecta
  (`almacen_guardado_integro`).
- **`verificar`** reconstruye el almacén, lo compara con el fichero guardado y pasa los invariantes.

## 10. Invariantes

| `id` | Qué comprueba |
| :--- | :--- |
| `claves_unicas` | una sola unidad por clave |
| `suma_del_delta` | `nuevo + actualizado + sin_cambio` = unidades vigentes, y `retirado` = las demás |
| `historial_coherente` | el historial no está vacío, cierra con la huella del registro y no repite huellas consecutivas |
| `una_version_contable_por_unidad` | como mucho una versión contable por `(norma, unidad)` |
| `contenedor_no_cuenta` | ningún contenedor de apartados entra en el denominador |
| `cita_no_formaliza` | una unidad del eje `cita` no lleva evidencia de formalización |
| `evidencia_obligatoria` | toda unidad vigente lleva evidencia y toda formalizada nombra un fichero |
| `reconstruible_desde_registros` | el diario reproduce las huellas de las unidades |
| `preceptos_indexados` | los contenedores no superan los preceptos que indexa LG19 |
| `denominador_coincide_con_lg_backlog` | los contables cuadran con los denominadores de la ronda 2 (solo con `--cobertura`) |
| `almacen_guardado_integro` | la huella del fichero guardado coincide con su contenido (solo con `--almacen`) |
| `almacen_guardado_coincide` | el fichero guardado es el que se reconstruye del repo (solo con `--almacen`) |
| `almacen_al_dia` | los contadores del delta guardado son los de la reconstrucción (solo con `--almacen`) |
| `delta_cumple_el_esquema` | los eventos del delta pasan `validar_eventos` |
| `delta_es_idempotente` | reaplicar el delta no emite nada |

Si uno falla, la CLI sale con `1` y el informe nombra el invariante y su detalle.

## 11. Exportación para los demás

`exportar(root, events, nivel=…, norma=…, limite=…)` publica el inventario consolidado:

```json
{
  "schema": "quod.lg.inv.export/1",
  "contrato": {"evento": {…}, "payload": {…}},
  "huella": {"manifiesto": "…", "unidades": "…", "almacen": "…", "export": "…"},
  "resumen": {"unidades": 10 019, "contables": 10 006, "retiradas": 0, "por_nivel": {"articulo": 0, "apartado": 10 019}, "delta": {…}},
  "fuentes": [ … ],
  "versiones": [ … ],
  "unidades": [{"clave": "…", "source_id": "…", "article": "art-10", "unit_path": ["1"], "unidad_id": "art-10.1", "nivel": "apartado", "version": {…}, "cuenta": true, "motivo_no_cuenta": null, "estado": "nuevo", "estado_inventario": "formalizado", "eje": "completa", "precision": "apartado", "review_required": true, "modulos": ["…"], "gaps": ["ambiguedad"], "huella": "…", "huella_texto": "…", "evidence": ["…"]}],
  "limites": [ … ],
  "detalle": {"nivel": "apartado", "filtro_norma": null, "limite": 0, "truncado": false}
}
```

- `nivel`: `apartado` (solo hojas), `articulo` (solo artículos y contenedores) o `todo`.
- `norma`: filtra por `source_id`.
- `limite`: recorta la lista y marca `detalle.truncado`.
- `huella.export`: huella de la selección publicada; con los mismos eventos y el mismo corpus es la
  misma, y dos exportaciones que difieren en una unidad cambian.

Para consumirla basta indexar `unidades` por `(source_id, article, unit_path)`: la clave está
compuesta para que ese índice sea directo.

## 12. CLI

| Comando | Qué hace |
| :--- | :--- |
| `run` | delta de eventos `inv_inventario` (JSON en la salida estándar o `--out`) |
| `almacen` | almacén completo; `--cobertura` añade los denominadores de la ronda 2 |
| `exportar` | inventario consolidado para los demás módulos |
| `verificar` | reconstruye, compara con `--almacen` y comprueba los invariantes |
| `esquema` | descripción comprobable del evento y del almacén |

```bash
python3 scripts/lg_inv_inventario.py run       --root . --pretty
python3 scripts/lg_inv_inventario.py almacen   --root . --out _target/lg19/inv19/almacen.json
python3 scripts/lg_inv_inventario.py exportar  --root . --nivel apartado --norma LIRPF_35_2006
python3 scripts/lg_inv_inventario.py verificar --root . --almacen _target/lg19/inv19/almacen.json --cobertura
python3 scripts/lg_inv_inventario.py esquema --pretty
```

Comunes: `--root`, `--events` (`-` para stdin), `--pretty`, `--out`. Códigos de salida: `0`
correcto; `1` con `--fail-on-review` si algún evento pide revisión, si el delta no cumple el esquema
o si `verificar` encuentra un fallo; `2` error de uso o fichero ilegible.

Flujo incremental típico:

```bash
python3 scripts/lg_inv_inventario.py run  --root . --out _target/lg19/inv19/delta.json
python3 scripts/lg_inv_inventario.py almacen --root . --events _target/lg19/inv19/delta.json \
    --out _target/lg19/inv19/almacen.json
# la pasada siguiente parte del diario guardado y solo emite lo que cambió
python3 scripts/lg_inv_inventario.py run --root . --events _target/lg19/inv19/almacen.json
```

## 13. Límites conocidos

- **Es medición de inventario, no de Derecho**: que una unidad salga `formalizado` no acredita que el
  precepto esté bien transcrito; eso es la revisión del rol 3 de `AGENTS.md` §2.
- **La huella de texto es por precepto**, no por apartado (ver §7): un cambio en un apartado mueve
  todas sus hojas y su contenedor.
- **La huella no lleva líneas**: el detalle `fichero:línea` está en `datos` y en `evidence`, pero no
  identifica la unidad.
- **`datos` lleva una muestra** de la evidencia (hasta 8 referencias) con su total; la lista completa
  sigue saliendo de `python3 scripts/lg_backlog.py inventory`. La huella usa la lista completa.
- **Una unidad retirada pierde su `datos`** (no está en el manifiesto), no su historial.
- **El almacén incluye el diario** y por eso ocupa el doble: es un artefacto de `_target/`, no algo
  que se versione.
- **`verificar` cuesta caro**: una lectura del corpus sin cobertura (reconstrucción) y dos con
  ella (la del inventario y la de la cobertura medida), más la comprobación de idempotencia. En
  este repo, ~57 s sin cobertura y ~2 min con ella.
- **No está enganchado a `check_repo.py`**: la puerta que lo ejecuta es la suite de la línea
  (`.github/workflows/legalize.yml`); engancharlo al cierre del repo exige decidir antes si el número
  de unidades sin evidencia es un umbral aceptable.
- **Depende de la API de `lg_backlog` con la ronda 2**: sin `origin/feat/lg19-r2-cobertura` integrado,
  falla con mensaje explícito.

## 14. Tests

```bash
python3 -m unittest tests.normative.test_lg_inv_inventario -v
python3 tests/normative/test_lg_inv_inventario.py
```

51 tests, sin red y sin Catala, sobre un repo temporal con la forma de los reales (manifiesto con
base, instantánea, espejo e histórica, fuentes con `###### Artículo N.` y un módulo que formaliza
algunos apartados). Fijan: el contrato del evento y del payload, la clave por versión y unidad (con
su discriminante), hoja frente a contenedor, una sola versión contable, la histórica conservada sin
contar, las entradas con la misma huella fundidas, el cuadre con el denominador de la cobertura,
`nuevo`/`actualizado`/`sin_cambio`/`retirado`, el historial sin pérdidas ni duplicados, la ingestión
de eventos propios y ajenos, la huella del manifiesto y del almacén, la reconstrucción desde los
registros, `verificar` (incluido el almacén manipulado), la exportación por nivel y norma, el esquema
comprobable y la CLI con sus códigos de salida.

## 15. Ejecución de referencia (2026-12-19, base `ef1140a1` + ronda 2)

```
fuentes: 44   versiones: 42   preceptos indexados: 5 769
unidades: 15 792 (13 050 contables)   apartado: 10 019   articulo: 5 773 (2 729 contenedores)
por eje: sin_evidencia 13 003 · completa 1 466 · cita 1 057 · exclusion 114 · planificado 77 · parcial 75
delta de la primera pasada: nuevo 15 792;  reaplicado: 0
almacen: 98 MB en /tmp (incluye el diario)      export apartado: 10,8 MB
run: 39 s      verificar (sin cobertura): 57 s      verificar --cobertura: ~2 min
invariantes: 10/10 en verde; contables 13 050 = apartados de la cobertura 13 050
```

Nota: la primera pasada emite una unidad por evento (15 792). Las siguientes no emiten nada mientras
el corpus no cambie; ese es el sentido del delta.
