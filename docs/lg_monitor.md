# Monitor normativo (`scripts/lg_monitor.py`, LG19)

`scripts/lg_monitor.py` vigila la línea de fuentes de Quod sin tocar `sources/` ni `src/`: dice
**qué cambió, dónde y con qué evidencia**, y deja los textos nuevos (si se piden) en un área de
candidatos del estado derivado. No reemplaza fuentes, no fija commits y no declara nada
«validado»: eso sigue siendo del rol 3 (`AGENTS.md` §2).

Reutiliza el registro de [`docs/NORMATIVE_IMPACT.md`](NORMATIVE_IMPACT.md): el índice de preceptos
de cada fuente y la comparación artículo a artículo son los de `scripts/normative_impact.py`
(`extract_source`, `describe_source`, `diff_snapshots`), no una reimplementación paralela.

## Contrato común de la línea LG

```python
import pathlib
import sys

sys.path.insert(0, "scripts")
import lg_monitor

eventos = lg_monitor.run(pathlib.Path("."), [])   # offline: solo lee, no escribe
```

- `run(root, events)` devuelve `list[dict]`. Es **offline**: no abre red, no escribe ficheros y no
  muta `events`.
- Cada evento lleva exactamente estas claves:

| Clave | Tipo | Contenido |
| :--- | :--- | :--- |
| `kind` | `str` | `"monitor"` (nombre del módulo sin `lg_`) |
| `boe_id` | `str \| None` | BOE ID de la norma (`BOE-A-2006-20764`, `BON-n-2008-90013`); `null` si la fuente no lo tiene (foral) |
| `article` | `str \| None` | clave del precepto (`art-24`, `da-61`); `null` cuando el evento no es de un artículo |
| `tax_year` | `int \| None` | `tax_year` del `MANIFEST`; `null` si falta (descubrimientos) |
| `source_commit` | `str \| None` | commit de legalize-es fijado para la norma; `null` si falta |
| `evidence` | `list[str]` | líneas legibles: entrada del `MANIFEST`, huellas, commits, clasificación, ruta del candidato |
| `review_required` | `bool` | si alguien tiene que leerlo antes de fusionar |
| `payload` | `dict` | detalle estructurado; siempre con `code`, `scope`, `fingerprint` y `key` |

- `payload.key` es la huella de identidad del evento (`code`, `scope`, `boe_id`, `article`,
  `source_commit` y `fingerprint`). `events` es la memoria de lo ya emitido: al pasarla, los
  eventos con la misma `key` **no se repiten** y la lista devuelta es solo lo nuevo. El orden es
  estable (por `code`, `boe_id`, `article` y `key`).
- `validate_event(event)` devuelve la lista de incumplimientos del contrato (lista vacía si el
  evento está bien); los tests la usan sobre cada evento emitido.

## Códigos de evento y su `payload`

| `code` | Cuándo | `article` | `review_required` |
| :--- | :--- | :--- | :--- |
| `cambio_articulo` | el texto de un precepto cambió, apareció o desapareció | clave del precepto | `true` |
| `cambio_fichero` | el fichero cambió y no hay precepto que lo explique (foral/PDF, o cambio sin índice) | `null` | `true` |
| `cambio_commit` | cambió el commit fijado sin cambio de texto detectable | `null` | `true` |
| `cambio_vigencia` | cambió la evidencia de vigencia (`source_effective_date`, `last_updated`, `entry_into_force`, `status`) | `null` | `true` |
| `cambio_publicacion` | cambió la fecha o el medio de publicación que declara la fuente | `null` | `true` |
| `nota_efectos` | nota de efectos fuera de todo precepto (preámbulo o texto introductorio) | `null` | `true` |
| `alta_fuente` | una entrada aparece en el `MANIFEST` respecto al baseline | `null` | `true` |
| `baja_fuente` | el baseline conserva una entrada que el `MANIFEST` ya no declara | `null` | `true` |
| `deriva_local` | el SHA-256 del fichero fijado no es el que declara el `MANIFEST` | `null` | `true` |
| `ambiguedad_fuente` | dos fuentes principales comparten BOE ID, no hay principal o una instantánea declara un `snapshot_of` que no existe | `null` | `true` |
| `manifiesto_sin_pin` | `pinned_commit` del `MANIFEST` es `null` | `null` | `false` |
| `descubrimiento` | el catálogo trae un BOE ID que no está en el `MANIFEST` | `null` | `true` |
| `catalogo_commit` | el commit del catálogo y el fijado no coinciden para el mismo BOE ID | `null` | `true` |
| `catalogo_contenido` | el blob de git del catálogo no es el del fichero fijado (cambió el origen, sin descargar) | `null` | `true` |
| `cobertura` | no hay baseline o no hay catálogo en caché: lo que **no** se ha podido mirar | `null` | `false` |

### `cambio_articulo`

```json
{
  "code": "cambio_articulo",
  "scope": "manifiesto",
  "entry_id": "LIRPF_35_2006",
  "source_id": "LIRPF_35_2006",
  "source_path": "sources/lirpf_35_2006/2026/BOE-A-2006-20764.md",
  "article_label": "art. 24",
  "cambio": "modificacion",
  "change": "modificacion",
  "clasificaciones": ["publicacion", "efectos"],
  "lineas_antes": 14,
  "lineas_despues": 15,
  "article_sha256": {"baseline": "…", "head": "…"},
  "efectos_con_fecha": ["2027-01-01"],
  "notas_sin_fecha": [],
  "compare": {
    "baseline": {"label": "2026-12-19T101500Z", "sha256": "…", "commit": "688dc206…", "path": "sources/…md"},
    "head": {"label": "MANIFEST actual", "sha256": "…", "commit": "688dc206…", "path": "sources/…md"}
  },
  "fingerprint": "…",
  "key": "…"
}
```

`scope` es `manifiesto` (frente al baseline) o `candidato` (frente a un texto descargado).
`cambio` es `alta`, `baja` o `modificacion`; `change` es el nombre anterior y lleva el mismo
valor (ver «Clase de cambio» más abajo). `clasificaciones` son las de
`normative_impact.diff_snapshots` (`publicacion`, `efectos`, `vigencia`). `efectos_con_fecha` solo
lleva fechas **escritas en la nota**; una nota que habla de efectos sin fecha aparece en
`notas_sin_fecha` y no se fecha a ojo.

### Eventos sin artículo

`cambio_fichero`, `cambio_commit`, `cambio_vigencia`, `cambio_publicacion` y `nota_efectos` llevan
`entry_id`, `source_id`, `structure` (`con_encabezados` / `sin_encabezados`), `compare` y lo propio
de su caso:

| `code` | Claves extra del `payload` |
| :--- | :--- |
| `cambio_fichero` | `cambio` (`modificacion`) y su alias `change`; en candidatos, la ruta va en `compare.head.path` |
| `cambio_commit` | `commit_before`, `commit_after` |
| `cambio_vigencia` | `fields`: filas de `vigencia` del diff (`campo`, `antes`, `despues`, `evidencia`) |
| `cambio_publicacion` | `fields`: filas de `publicacion` del diff (sin `publicacion.commit` ni `source_updated_at`, que no son fechas de publicación) |
| `nota_efectos` | `notes`: filas de `efectos` (`cambio`, `clase`, `fecha`, `nota`) |
| `deriva_local` | `declared_sha256`, `local_sha256` |
| `alta_fuente` / `baja_fuente` | `cambio` (`alta`/`baja`) y su alias `change`; en `baja_fuente`, la fuente ya no existe en el `MANIFEST` |
| `ambiguedad_fuente` | `reason` (`varias_fuentes_principales`, `sin_fuente_principal`, `instantanea_sin_principal`), `sources` |
| `descubrimiento` | `catalog_path`, `prefix`, `blob_sha`, `size`, `raw_url`, `catalog_commit` |
| `catalogo_commit` | `catalog_path`, `manifest_commit`, `catalog_commit`, `commit_date` |
| `catalogo_contenido` | `catalog_path`, `catalog_blob_sha`, `local_blob_sha`, `catalog_commit` |
| `cobertura` | `coverage` (`sin_baseline`, `sin_catalogo`) |

El `blob_sha` del catálogo es un **SHA-1 de blob de git** (lo que devuelve la API para un fichero),
no el SHA-256 del `MANIFEST`. Sirve para saber que el origen cambió sin descargarlo, y la evidencia
lo dice con esas palabras. Las fuentes forales no tienen BOE ID: se informan con `boe_id: null` y,
como no traen encabezados de precepto, sus cambios salen siempre como `cambio_fichero`.

### Clase de cambio: `payload.cambio` (y su alias `change`)

`cambio_articulo`, `cambio_fichero`, `alta_fuente` y `baja_fuente` declaran la clase de cambio en
`payload.cambio`, que solo admite `alta`, `modificacion` o `baja`. `payload.change` es el **nombre
anterior** de la misma clave:

- se **lee** el que venga (`lg_monitor.cambio_de_payload()`), porque los eventos ya guardados en
  `_target/lg_monitor/events.json` solo traen `change`;
- se **emiten las dos con el mismo valor**, para que un consumidor antiguo no se rompa;
- si las dos vienen y **no coinciden**, o una trae un valor fuera de esas tres clases, el evento se
  rechaza con `MonitorError` (y `validate_event()` lo devuelve como incumplimiento): no se elige una
  de las dos en silencio.

`validate_event()` exige además que un `cambio_articulo` lleve el precepto como clave
(`art-24`, no `art. 24`) en `article` y su fuente en `payload.source_id`; el `boe_id`, el
`tax_year` y el `source_commit` son los del `MANIFEST`.

## Estado derivado

Todo se escribe en `_target/lg_monitor/` (excluido por `.gitignore`, por `clerk.toml` y por
`check_repo.py`). **Nunca** se escribe en `sources/` ni en `src/`.

| Fichero | Contenido |
| :--- | :--- |
| `baseline.json` | foto del corpus fijado (fuentes con preceptos, notas y huellas), con `content_sha256` |
| `snapshots/<etiqueta>.json` | instantáneas archivadas; no se pisan sin `--force` y se verifican con `--verify` |
| `events.json` | eventos ya emitidos (memoria de `run`); crece con lo nuevo, deduplicado por `key` |
| `catalog.json` | catálogo con `repo`, `ref`, `source_commit`, `pages`, `requests`, `truncated`, `filters` y `entries` |
| `candidates/index.json` | candidatos descargados: `sha256`, `bytes`, `blob_sha`, `url`, `catalog_commit`, `fetched_at` |
| `candidates/<boe>/<sha12>.md` | texto descargado (área de candidatos; **no** es una fuente fijada) |
| `http_cache/<hash>.json` | caché HTTP por URL, con el cuerpo exacto en base64 y su `fetched_at` |
| `config.json` | opcional: filtros del catálogo y ajustes de red (ver abajo) |

`baseline.json` y cada instantánea llevan `content_sha256` (la huella de `normative_impact.
snapshot_digest`): se recalculan al leer y un fichero editado o truncado se rechaza con error en
vez de compararse contra un estado falso. Las instantáneas se archivan con `scan --label` y no se
borran solas; una etiqueta que ya existe no se pisa sin `--force`.

El baseline es **incremental**: una fuente cuyo SHA-256 y cuyos datos del `MANIFEST` no cambiaron
reutiliza la ficha anterior en lugar de volver a analizarse (`incremental.fuentes_reutilizadas`).

## Comandos

```bash
# 1. Foto inicial y comprobación del corpus fijado (offline, sin red).
python3 scripts/lg_monitor.py scan
python3 scripts/lg_monitor.py scan --label 2026-12-19        # además archiva la instantánea
python3 scripts/lg_monitor.py scan --no-write --all          # solo mira: no escribe ni recuerda
python3 scripts/lg_monitor.py scan --fail-on-review          # sale 1 si algo exige revisión

# 2. Catálogo de legalize-es (red con caché; --offline usa solo la caché).
python3 scripts/lg_monitor.py catalog --limit 200
python3 scripts/lg_monitor.py catalog --repo legalize-dev/legalize-es --ref main --with-file-commits

# 3. Descarga opcional al área de candidatos (verifica el blob del catálogo).
python3 scripts/lg_monitor.py download --max 20
python3 scripts/lg_monitor.py download --boe-id BOE-A-2006-20764 --dry-run

# 4. Instantáneas y cron.
python3 scripts/lg_monitor.py snapshots --verify
python3 scripts/lg_monitor.py cron
```

Todos los comandos emiten **JSON por stdout** (`schema`, `kind` y el detalle de la operación). El
`scan` incluye `events` y un `summary` (`total`, `review_required`, `por_code`). Códigos de salida:
`0` correcto; `1` con `--fail-on-review` si hay eventos que exigen revisión (o con `snapshots
--verify` si una instantánea no cuadra con su huella), y `1` en `download` si alguna descarga falló;
`2` error de uso, de lectura o de red (incluido el modo offline sin caché).

`--state-dir` permite trabajar con otro estado derivado (los tests lo usan con directorios
temporales). `--offline` (global) prohíbe abrir red: sirve la caché tal cual, aunque esté caducada,
y falla con error si la URL no está cacheada.

## Filtros del descubrimiento

Se leen de `_target/lg_monitor/config.json`, sección `filters` (y se guardan, tal cual, en el
catálogo para que una pasada posterior sepa qué se miró):

```json
{
  "catalog": {"repo": "legalize-dev/legalize-es", "ref": "main", "prefixes": [], "page_size": 100, "max_pages": 50},
  "filters": {
    "boe_id_prefixes": ["BOE-A-"],
    "include_regex": "^es/[0-9a-f]{2}/BOE-A-",
    "exclude_regex": "BORME",
    "prefixes": ["es"]
  },
  "http": {"timeout": 20.0, "retries": 3, "backoff": 1.5, "cache_ttl": 86400},
  "download": {"max_items": 20}
}
```

- `boe_id_prefixes`: una entrada entra si su BOE ID empieza por alguno (vacío = todas).
- `prefixes`: jurisdicción del repositorio (`es`, `es-nc`, …). Vacío = las que usan las fuentes
  fijadas del `MANIFEST`; si el `MANIFEST` no las declara, `es`.
- `include_regex` / `exclude_regex`: se aplican sobre la **ruta** del fichero en el repositorio.
  Una expresión inválida es error de uso, no un filtro silenciosamente ignorado.
- Los filtros se aplican dos veces: al construir el catálogo y otra vez al leerlo en `run`, así que
  una caché vieja sin filtrar no cuela entradas que la configuración actual excluye.

## Caché, paginación, reintentos y offline

- **Paginación**: se lista cada directorio con la API de contenidos (`per_page`, `page`) hasta que
  una página llega incompleta o vacía. Si se alcanza `max_pages`, el catálogo queda
  `truncated: true`: no se finge un listado completo. `pages` y `requests` cuentan lo pedido.
- **Caché**: cada URL se guarda en `http_cache/<hash>.json` con el cuerpo exacto en base64, su
  SHA-256 y `fetched_at`. Con `cache_ttl` (24 h por defecto) una respuesta caducada se vuelve a
  pedir; en `--offline` se acepta caducada, porque la alternativa es no tener dato.
- **Reintentos**: 3 por defecto, con espera exponencial (`backoff` × 2ⁿ) en `429`, `500`, `502`,
  `503`, `504` y en errores de red. Un `404` no se reintenta: se informa y se sigue.
- **Offline**: `run` no tiene red por diseño y `scan` es puramente local. `catalog` y `download`
  aceptan `--offline`; sin caché fallan con `OfflineError` y código 2.
- **Verificación de descargas**: cada candidato se comprueba contra el `blob_sha` del catálogo
  antes de escribirse. Si no cuadra, se rechaza y se informa en `errors` (no se escribe un fichero
  que el catálogo no respalda).

## Cron local

`scan` no programa nada: el cron se instala a mano. `python3 scripts/lg_monitor.py cron` imprime
estas líneas (con `flock` para no solapar pasadas; no usa `clerk`, así que no entra en
`clerk_slot.sh`):

```cron
15 3 * * * cd /ruta/a/quod && flock -n .lg-monitor.lock python3 scripts/lg_monitor.py catalog --limit 200 >> _target/lg_monitor/cron.log 2>&1
30 3 * * * cd /ruta/a/quod && flock -n .lg-monitor.lock python3 scripts/lg_monitor.py download --max 20 >> _target/lg_monitor/cron.log 2>&1
45 3 * * * cd /ruta/a/quod && flock -n .lg-monitor.lock python3 scripts/lg_monitor.py scan >> _target/lg_monitor/cron.log 2>&1
```

El log vive en el estado derivado, que no se versiona. Ninguna línea escribe en `sources/`, y la
primera pasada de `scan` sin baseline solo deja constancia (`cobertura: sin_baseline`).

## Tests

```bash
python3 tests/normative/test_lg_monitor.py      # sin red, sin Catala, sin tocar sources/
pytest tests/normative/test_lg_monitor.py       # también con pytest
```

Los tests construyen un repo mínimo (`sources/` de juguete, `MANIFEST` con dos leyes, una
instantánea `pre2027` y una fuente foral sin encabezados) y fijan el contrato del evento, la
detección de cambios (artículo, commit, vigencia, foral, deriva), el descubrimiento con filtros, la
paginación, la caché, los reintentos, el modo offline, la verificación de descargas, la
preservación de instantáneas y los códigos de salida de la CLI.

El contrato de la clase de cambio (las dos claves, su lectura y el rechazo de una contradicción) y
la cadena con el grafo se fijan en `tests/normative/test_lg_contrato_r2.py`, junto con la reforma
del art. 24 del 10 al 12 por ciento (ver [`lg_contrato_r2.md`](lg_contrato_r2.md)).

## Límites conocidos

- **Detecta, no decide.** No cambia el `MANIFEST`, no reemplaza fuentes, no fija nada y no valida.
  Un evento con `review_required: true` es trabajo del rol 3.
- **El grafo de citas no está enganchado.** El monitor compara texto y vigencia; para saber qué
  módulos y tests citan el artículo cambiado se usa `normative_impact.py diff` con dos
  instantáneas del registro.
- **El índice de preceptos es el de legalize-es.** Una fuente con otra estructura (PDF foral) queda
  a nivel de fichero, y el evento lo dice en vez de presentar un índice vacío.
- **El catálogo depende de la API pública de GitHub.** Sin red y sin caché no hay descubrimiento:
  se informa como `cobertura: sin_catalogo`, no como «no hay normas nuevas».
- **`--with-file-commits` cuesta una petición por fichero.** Solo tiene sentido con `--limit`
  pequeño y con caché caliente.
- **La primera pasada no compara nada.** Sin baseline solo deja constancia de la foto inicial; las
  siguientes son las que detectan cambios.
