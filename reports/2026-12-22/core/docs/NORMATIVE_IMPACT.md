# Registro normativo versionado y grafo de impacto (prototipo)

`scripts/normative_impact.py` construye un **registro** derivado de `sources/MANIFEST.json` y de
las fuentes fijadas en `sources/`, y un **grafo artículo → regla/scope → test → ADR** deducido de
las citas de `src/` y `docs/ADR/`. Con dos instantáneas del registro se obtiene un **informe de
impacto**: qué se publicó, qué cambió de vigencia, qué efectos fechados aparecieron y qué módulos,
tests y ADR citan los preceptos afectados.

Es un prototipo de auditoría: **no** edita `sources/` ni `src/`, no modela Derecho y no sustituye
a la revisión del rol 3 (`AGENTS.md` §2). Lo que sí hace es no inventarse nada:

- ninguna fecha se deduce: se lee de donde está escrita;
- ningún vínculo se atribuye por parecido: cada uno lleva `modo`, `confianza` y `fichero:línea`;
- lo que no se puede atribuir **se lista** con su motivo, en vez de desaparecer.

## Por qué tres conceptos y no uno

`sources/README.md` documenta el error que este prototipo evita: la versión fijada de la LIRPF
aplica en el cuerpo reformas con efectos 1-1-2027, así que «lo que se publicó» y «lo que rige este
ejercicio» no son lo mismo. El registro separa:

| Concepto | Campo | Evidencia | Si no hay dato |
| :--- | :--- | :--- | :--- |
| **Publicación** | `publicacion.fecha` | `publication_date` del frontmatter de legalize-es | `null`, `evidencia: sin_dato` |
| **Vigencia** | `vigencia.fecha` | `source_effective_date` del `MANIFEST` (= `last_updated` del frontmatter) y `entry_into_force` | `null`, `evidencia: sin_dato` |
| **Efectos** | `notas[].fecha` | la fecha literal de la nota (`«con efectos desde el 1 de enero de 2027»`, `1-1-2027`, `31-12-2012`) | `null`, `evidencia: nota_sin_fecha` |

`retrieved_at`, `source_updated_at` (consolidación en el origen) y el `mtime` del fichero **no** son
fecha de efectos ni de vigencia: viven en `contexto` y así se etiquetan. Una nota que habla de
efectos sin fecha no se fecha a ojo.

Una fuente sin estructura Markdown (la norma foral de Bizkaia, extraída de PDF) se registra con
`estructura: sin_encabezados` y `preceptos: []`; el informe dice que sus cambios solo se ven a nivel
de fichero, en vez de fingir un índice vacío.

## Qué guarda una instantánea

```bash
python3 scripts/normative_impact.py build --label 2026-12-14
```

```
instantánea `2026-12-14` → _target/normative_registry/snapshots/2026-12-14.json
  fuentes: 41 (extraídas 41, reutilizadas 0)
  src/ y ADR: 350 módulos, 685 tests, 36 ADR (analizados 1071, reutilizados 0)
  grafo: 12096 aristas; vínculos no resueltos: 5841
```

- `sources.<id>`: huella, commit, `publicacion`, `vigencia`, `contexto`, `preceptos` (con la huella
  del texto de cada precepto) y `notas` de efectos; más `avisos` cuando el `MANIFEST` y el frontmatter
  discrepan (`vigencia_divergente`, `huella_divergente`, `sin_indice_de_preceptos`…).
- `use_for`: el mapeo precepto → instantánea que declaran las entradas `snapshot_of`/`historical_of`.
- `graph`: `modules`, `tests`, `adrs`, `edges` y `unresolved`.
- `incremental`: cuántas fuentes y ficheros se extrajeron y cuántos se reutilizaron.

El registro es estado **derivado**: vive en `_target/normative_registry/` (ya en `.gitignore`,
excluido por `clerk.toml` y por `check_repo.py`), con `cache.json` (extracciones por SHA-256) y
`snapshots/<etiqueta>.json`. Nada de esto se commitea; la versión de verdad sigue siendo el commit
de legalize-es y el SHA-256 que fija el `MANIFEST`.

Tres garantías de escritura, porque una instantánea es la evidencia de una comparación:

- **La etiqueta es un nombre, no una ruta.** `--label` acepta letras, dígitos, `.`, `-` y `_`
  (máximo 64 caracteres) y empieza por letra o dígito: `../fuera`, `/tmp/x` o `a/b` se rechazan con
  error, así que `build` no puede escribir fuera de `snapshots/`.
- **Escritura atómica.** El JSON se escribe en un temporal del mismo directorio con `fsync` y se
  publica con `os.replace`; si el proceso muere a mitad no queda un fichero truncado, y el temporal
  se borra también cuando la serialización falla.
- **Huella del propio contenido.** Cada instantánea lleva `content_sha256` (SHA-256 del JSON
  canónico sin ese campo) y `load` la verifica al leer: un fichero editado o cortado no se carga.
  Es integridad, no firma: cualquiera puede recalcularla, así que no acredita autoría.

Incremental de verdad: un segundo `build` sin tocar nada reutiliza las 41 fuentes y los 1071
ficheros (≈7 s frente a ≈13 s en frío, en este repo).

## Nodos, aristas y cómo se resuelve una cita

Nodos: `article:<NORMA>#<precepto>`, `module:<Módulo>`, `rule:<Módulo>.<Scope>.<campo>`,
`test:<ruta>`, `adr:<NNN>`. Aristas: `cita` (artículo → módulo/regla/test), `cubre` (test → scope)
y `documenta` (ADR → artículo).

Una cita (`art. 24`, `arts. 51, 53 y 54`, `DA 61.ª`, `disposición adicional sexagésima primera`)
se atribuye a una fuente fijada en este orden, y cada paso deja su `confianza`:

| Paso | `confianza` | Qué evidencia usa |
| :--- | :--- | :--- |
| 1 | `ruta_explicita` / `ruta_proxima` | una mención `sources/…/fichero.md` en el mismo párrafo o comentario, la más próxima a la cita |
| 2 | `alias` | `LIRPF`, `RIRPF`, `LIS`, `LIVA`, `LGT`, `CC`… y los alias **derivados del título oficial** del `MANIFEST` (`Ley 5/2021`, `Decreto Legislativo 1/2011`) |
| 3 | `use_for` | si el precepto está declarado en el `use_for` de una instantánea, gana la instantánea: esa es la redacción vigente del ejercicio |
| 4 | `fuente_unica_del_precepto` / `ambito_del_modulo` | una sola fuente del módulo contiene el precepto, o es la norma de su comunidad (`src/ccaa/2026/<ccaa>/`) |
| 5 | `heredado_del_modulo` | en un test, las fuentes de los módulos que declara con `> Using` |

Una instantánea (`snapshot_of`/`historical_of`) solo cubre los preceptos de su `use_for`; fuera de
ese conjunto manda la entrada principal. Sin esa regla, cualquier artículo de la LIRPF de 2012
competiría con el de 2026 por el mero hecho de existir en los dos ficheros.

Cuando nada de lo anterior decide, la cita va a `graph.unresolved` con `origen`, `linea`, `cita`,
`motivo` y, si lo hay, `detalle`:

| `motivo` | Significado |
| :--- | :--- |
| `sin_fuente` | ni ruta, ni alias, ni fuente en el módulo: el texto no dice de qué norma es |
| `fuente_ambigua` | dos o más fuentes fijadas encajan y ninguna gana por evidencia |
| `precepto_no_indexado` | la fuente elegida no tiene ese precepto (suele ser una cita de otra ley) |
| `fuente_sin_indice` | la fuente no tiene encabezados de precepto (extracción de PDF) |
| `fuente_no_fijada` | el alias apunta a una norma que no está en el `MANIFEST` |
| `ordinal_no_interpretable` | el ordinal del precepto no está en la tabla del BOE |

Estado actual en `main` (2026-12-14): 9.731 aristas `cita`, 1.755 `cubre`, 610 `documenta` y 5.841
citas no resueltas (41 % de las citas del corpus; casi todas `fuente_ambigua` o
`precepto_no_indexado` de citas a leyes que no están fijadas). El informe nunca las cuenta como
resueltas.

## Informe de impacto entre instantáneas

```bash
python3 scripts/normative_impact.py diff --base base --head head          # markdown
python3 scripts/normative_impact.py diff --base a.json --head b.json --format json
python3 scripts/normative_impact.py diff --base base --head head --fail-on-impact   # sale 1
```

Secciones: **1. Publicación** (huella, `commit`, `source_updated_at`), **2. Vigencia** (fechas y
mapeos `use_for`/`snapshot_of`), **3. Efectos** (notas fechadas que entran o salen), **4. Impacto
posible** (por precepto: reglas, tests y ADR que lo citan, con su evidencia) y **5. Vínculos no
resueltos**. Cada precepto modificado lleva sus `clasificaciones`: `publicacion` si el texto cambió,
`efectos` si además cambió una nota con fecha y `vigencia` si cambió la evidencia de vigencia.

Ejemplo real (simulado sobre una copia del corpus, cambiando el art. 15 LIS y su nota de efectos):

```
| Fuentes altas | Fuentes bajas | Fuentes modificadas | Preceptos modificados | Notas de efectos | Vínculos de impacto | Vínculos no resueltos |
| 0 | 0 | 1 | 1 | 1 | 8 | 5841 |

## 2. Vigencia
| `LIS_27_2014` | `vigencia.fecha` | 2026-11-21 | 2027-01-01 | `MANIFEST.source_effective_date` |

## 3. Efectos
| `LIS_27_2014` | `art-15` | alta | 2027-01-01 | `fecha_en_la_nota` | Se modifica por el artículo 2.3 del Real Decreto-ley 99/2026… |

## 4. Impacto posible
| `LIS_27_2014#art-15` | modificacion | vigencia, efectos, publicacion |
  `module:Lis_non_deductible_expenses`, `test:…test_lis_non_deductible_expenses_oracle…`,
  `test:…test_lis_related_party_transactions_oracle…`, `adr:011`, `adr:013`, `adr:020`, `adr:025`, `adr:028` |
```

Otras órdenes: `list` (instantáneas del registro), `show --snapshot <etiqueta> [--article
NORMA#art-24]` (grafo de un precepto, con dirección y evidencia) y `verify --snapshot <etiqueta>`
(deriva: sale 1 si alguna fuente ya no da la huella registrada).

## Flujo de trabajo propuesto

1. `build --label <fecha>` con el `main` de hoy: esa es la línea base.
2. Refrescar fuentes con `scripts/fetch_norm.sh` (fuera de este prototipo) y `build --label <fecha+n>`.
3. `diff --base … --head … --fail-on-impact` en la PR del refresco: si hay clasificación `vigencia` o
   `efectos`, alguien tiene que revisar los módulos y tests de la sección 4 antes de fusionar.
4. `verify` en CI ligera (sin GitHub Actions): detecta que el corpus fijado cambió sin pasar por el
   `MANIFEST`.

## Límites conocidos

- El grafo es de **citas**, no de semántica: que un módulo cite el art. 24 no demuestra que lo
  implemente. El informe lo llama «impacto posible» y muestra la evidencia para que lo juzgue un
  humano.
- El índice de preceptos reconoce los encabezados de legalize-es; otra estructura queda sin índice.
- Los ordinales se leen de la tabla del BOE (`sexagésima primera` = 61). Una forma no tabulada va a
  `ordinal_no_interpretable`.
- `cache.json` pesa decenas de MB (guarda la ventana de contexto de cada cita): es caché, se puede
  borrar en cualquier momento.
- Ni el registro ni el informe están enganchados a `check_repo.py`: son una herramienta de auditoría,
  no una puerta de CI. Engancharlos exige decidir antes si el número de vínculos no resueltos es
  aceptable como umbral.
- **Los vínculos no resueltos no son huecos tapados, pero tampoco están cerrados.** El informe los
  lista con su motivo y su `confianza`, y una cita puede no resolverse por una norma que no está en
  `sources/`, por un encabezado con otra forma o por una mención ambigua. Que aparezcan no significa
  que el módulo no implemente el precepto, ni que lo implemente: significa que el prototipo no lo
  puede atribuir. Son 5 841 en la instantánea de referencia y no hay umbral fijado.
- **La etiqueta no infiere vigencia.** `label` es el nombre que pone quien construye la instantánea;
  el prototipo no compara la etiqueta con ninguna fecha, así que una etiqueta `2026` no acredita que
  el contenido sea de 2026. La vigencia sale siempre del `MANIFEST` y del frontmatter, y si falta
  queda `null`.

## Tests

```bash
python3 tests/normative/test_normative_impact.py       # 46 tests, sin red y sin Catala
pytest tests/normative/                                # también con pytest
```

Los tests construyen un repo mínimo (`sources/`, `src/`, `docs/ADR/`) y fijan: separación
publicación/vigencia/efectos, que no se inventen fechas, el índice de preceptos, los cinco modos de
resolución, los motivos de no resolución, la clasificación del diff, el impacto con reglas, tests y
ADR, los códigos de salida de la CLI y el comportamiento incremental.
