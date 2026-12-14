# Barrido simbólico completo (`scripts/scan_symbolic.py`)

Documento del runner pedido en la auditoría `audit/symbolic-batch-20261214`: recorrer **todos**
los *scopes* de los módulos registrados de `src/` con el piloto
[`scripts/verify_symbolic.py`](verify_symbolic) —sin modificarlo—, contabilizar lo analizado y lo
que queda sin analizar, y publicar el resultado sin convertir nunca un fallo ni una omisión en
verde. No introduce Lean, no usa SMT y **no corrige ningún módulo fiscal**: solo mide.

| Pieza | Ruta |
| :--- | :--- |
| Runner | `scripts/scan_symbolic.py` |
| Verificador reutilizado (sin cambios) | `scripts/verify_symbolic.py` |
| Tests (46, sin Catala) | `tests/symbolic_scan/` |
| Este documento | `docs/SYMBOLIC_SCAN.md` |

La semántica de lo que el piloto prueba y lo que no está en
[`docs/SYMBOLIC_VERIFICATION.md`](SYMBOLIC_VERIFICATION.md): el decisor es exacto para un
fragmento declarado de las condiciones, y cada conflicto o hueco solo se publica como
`reproduced` si el runtime real lo levanta con un testigo. El barrido hereda esas garantías y
sus límites; no añade ninguna prueba nueva.

## 1. Descubrimiento de *scopes*

El inventario no se teclea ni se deduce de `clerk.toml` a ojo:

1. **Registro.** `clerk.toml` da el conjunto de módulos registrados y su target
   (`lirpf_2026`, `ccaa_2026`, `iva_2026`, …). Un módulo registrado dos veces o sin `name` se
   anota como problema.
2. **Metadata.** Cada `.catala_en.md` de `src/` (excluyendo `tests/`) se parsea con
   `scripts/generate_symbol_index.py`, la misma fuente que genera
   [`docs/SYMBOLS_INDEX.md`](SYMBOLS_INDEX.md). De ahí salen los `declaration scope` y las
   dependencias `> Using`.
3. **Contraste con el índice.** El recuento de *scopes* por módulo se compara con la tabla de
   `docs/SYMBOLS_INDEX.md`. Una discrepancia se publica en `discovery.index_drift`; manda la
   metadata, así que un índice desfasado no borra *scopes* ni los convierte en verdes.

Cada unidad de trabajo es `Módulo:Scope` (los nombres de *scope* no son únicos entre módulos).
Las cuentas de `counts.scopes` son disjuntas: `discovered = eligible + skipped`, y
`eligible = analyzed + not_analyzed`. Un módulo **no registrado** aporta sus *scopes* a
`skipped` con `module_not_registered`; un módulo registrado **sin fichero** no puede enumerar
*scopes* y se publica como `counts.modules.missing_file` más un problema
`registered_module_missing`. Ninguno de los dos casos se resta en silencio del total.

## 2. Orden por lotes (impuesto y oleada)

Los *scopes* se agrupan y se ejecutan en este orden, el pedido por la auditoría:

| Grupo | Oleada | Área | *Scopes* (2026-12-14) |
| :--- | :--- | :--- | ---: |
| `01_w1_core_lirpf` | 1 | `src/core`, `src/lirpf` | 83 |
| `02_w4c_iva` | 4C | `src/iva` | 71 |
| `03_w4b_lis` | 4B | `src/lis` | 26 |
| `04_w6a_lgt` | 6A | `src/lgt` | 33 |
| `05_w4a_lgss` | 4A | `src/lgss` | 19 |
| `06_w5b_isd` | 5B | `src/isd` | 11 |
| `07_w4d_lsc` | 4D | `src/lsc` | 24 |
| `08_w2_ccaa_1..3` | 2 | `src/ccaa/2026/<CCAA>` en tres tandas contiguas | 509 |

La capa territorial se reparte en tres tandas por comunidad autónoma en orden alfabético, con
tamaños lo más iguales posible (`split_thirds`), para que un barrido interrumpido deje tandas
completas. Cualquier módulo fuera de esas áreas cae en `99_other` y se ejecuta al final: no se
descarta. `--group` restringe la ejecución y deja el resto como `not_analyzed` con
`group_not_selected`; eso **no** es cobertura completa y el runner sale con 3.

## 3. Estados, y por qué ninguno es verde por accidente

Cada *scope* analizado tiene un único estado, derivado de los hallazgos del verificador con esta
precedencia (el peor manda):

| Estado | Significado |
| :--- | :--- |
| `error` | El verificador no pudo analizarlo: código 2, timeout, caída, JSON ilegible, `compiler_error`. |
| `mismatch` | Predicción del decisor desmentida por el runtime, o conflicto que el runtime atribuye a otras reglas. |
| `reproduced` | Hallazgo **ejecutado** contra el runtime real y atribuido a ese par o a esa variable (conflicto, hueco). |
| `unknown` | El decisor no alcanza el fragmento, el árbol no se soporta o no se puede atribuir el error. |
| `unsupported` | Condición o árbol fuera del fragmento decidible: no se decidió, no es que el decisor se rindiera. |
| `diagnosed` | Solo avisos del compilador (`undefined_variable`): diagnóstico, **no** hecho del runtime. |
| `symbolic` | Prueba dentro del fragmento (inalcanzable, nivel muerto) o testigo simbólico sin replay. |
| `clean` | El verificador terminó en 0 **con** `--strict` y sin hallazgos. |

`clean` es el único estado verde. Un *scope* con hallazgos `unknown` no es verde aunque no haya
`ConflictError`; un `error` no es «sin hallazgos». Los diagnósticos del compilador van a su propio
cajón (`counts.diagnostics`) y **no** suman en `reproduced`: el informe con 82 *scopes*
`reproduced` de la entrega anterior contaba así 1 019 avisos de `typecheck` que el runtime nunca
ejecutó. Códigos de salida del runner:

- `0`: todos los *scopes* elegibles analizados y todos `clean`.
- `1`: cobertura completa con algún estado no limpio (hallazgo, `unknown`, `mismatch` o `error`
  parcial).
- `2`: error del propio runner o del entorno (argumentos, verificador ausente, estado corrupto,
  bloqueo ocupado, o **todos** los *scopes* con `error`, que delata un toolchain roto).
- `3`: cobertura incompleta (`--limit`, `--group` o interrupción). El resumen lo dice en
  `run.complete = false` y lista cada *scope* en `coverage.not_analyzed` con su motivo.

## 4. Caché y reanudación con testigos

La clave de caché de un *scope* es el SHA-256 de un JSON con:

- el **commit** (`git rev-parse HEAD`; `no-git` fuera de un repositorio),
- el **SHA-256 del verificador** (cambiar `verify_symbolic.py` invalida todo),
- el **toolchain**: `catala --version`, el **SHA-256 del binario** (dos compilaciones de la 1.3.2
  no son la misma herramienta) y la versión de Python,
- la **huella de dependencias transitiva**: SHA-256 del fichero del módulo y de todos los
  módulos alcanzables por `> Using`. Cambiar una fuente importada invalida el *scope* que la usa
  aunque su fichero no se haya tocado; cambiar un módulo no relacionado no invalida nada,
- los **`--include-dir`** que se le pasan al verificador: salen del contenido de `src/`, así que
  un módulo nuevo en otro directorio cambia la línea de órdenes y tiene que invalidar,
- el **árbol sucio** (`git status --porcelain`, con ficheros sin seguimiento): un registro hecho
  sobre un commit limpio no se reutiliza sobre ficheros que ya no son los de ese commit,
- el nombre del *scope* y el modo `--strict`.

`state.jsonl` es *append-only*: un registro JSON por *scope* con estado, motivo, código de
salida, duración, hallazgos completos y sus **testigos**. `--resume` reutiliza el último registro
de cada *scope* si la clave coincide; los `error` se reintentan siempre. La última línea a medias
de una escritura cortada se descarta y se avisa. Un registro **malformado** (sin `status`, con
`findings` que no es lista de objetos, con `status` fuera del vocabulario o con un estado distinto
de `clean` y cero hallazgos) se descarta y se cuenta en `counts.state_discarded`: antes tumbaba el
barrido con `KeyError` después de consumir el estado y antes de escribir el resumen, con salida 1
indistinguible de «barrido con hallazgos». Una versión de estado distinta también se descarta
registro a registro —la versión ya está en la clave de caché, así que no se habría reutilizado—;
una línea corrupta *en medio* sigue siendo error 2, nunca verde silencioso. `--no-cache` ignora el
estado anterior.

## 5. Timeouts y concurrencia

- `--scope-timeout` (600 s por defecto): el proceso se lanza en su propio grupo y, al agotarse,
  se mata el grupo entero (`SIGKILL`), no solo el wrapper. El *scope* queda `error`/`timeout`.
- `--max-workers` admite **1 o 2**, y nada más: es la concurrencia conservadora que evita saturar
  el host. Por defecto 1.
- Cada invocación se envuelve en `scripts/clerk_slot.sh`, que comparte las plazas `flock` de
  compilación de toda la máquina (`QUOD_CLERK_SLOTS`), igual que el resto de la flota. Con dos
  workers se ocupan como mucho dos plazas.
- El directorio de estado se bloquea con `flock`: dos barridos no comparten estado ni se pisan.
  Si otra flota está compilando, el barrido espera su plaza en vez de abrir más compilaciones.

## 6. Salida

- `summary.json` (en `--out`, por defecto `_target/symbolic_scan/`): resumen completo con
  `tool`, `run` (commit, rama, árbol sucio, toolchain, `include_dirs`, línea de órdenes del
  verificador sin valores, duración, `complete`), `counts`
  (módulos, *scopes*, estados, hallazgos por tipo y estado, **`diagnostics`** aparte, registros
  descartados, errores y motivos), `discovery`
  (problemas, desfases de índice, omitidos), `coverage` (elegibles, analizados y no analizados),
  `root_cause_groups` y el detalle por *scope* con hallazgos y testigos.
- `stdout`: la misma información sin el detalle *scope* a *scope*, para poder leerla de un
  vistazo. Rutas siempre relativas al repositorio; `sanitize` sustituye la raíz y el `$HOME` por
  `<root>` y `<home>`.
- `progress.log`/stderr: una línea por *scope* con su estado y duración.

Los testigos son entradas **sintéticas** fabricadas a partir de `catala json-schema` (importes,
edades, enumeraciones); no hay datos de clientes en el estado ni en el resumen, y el estado vive
en `_target/`, que está ignorado por git.

## 7. Agrupación por causa raíz

`root_cause_groups` agrupa los hallazgos por `(tipo, estado, condición normalizada, detalle)` y
los errores por `(motivo, firma de la salida)`, con el número de hallazgos, los *scopes*
afectados, posiciones de muestra y el primer testigo. Los avisos del compilador, que no traen
condición ni detalle, se agrupan además por fichero: si no, cientos de avisos de módulos
distintos caerían en un único grupo y la causa raíz no orientaría. Sirve para ver un mismo patrón repetido en
compañías y módulos en lugar de una lista de cientos de entradas sueltas.

## 8. Uso

```bash
# Inventario y plan, sin analizar (no es un verde: no analiza)
python3 scripts/scan_symbolic.py --list

# Barrido completo desde el devShell; usa una plaza de compilación por scope
LD_LIBRARY_PATH= nix develop --command python3 scripts/scan_symbolic.py --resume \
    --scope-timeout 300

# Una tanda, o un avance acotado y reanudable
LD_LIBRARY_PATH= nix develop --command python3 scripts/scan_symbolic.py \
    --group 05_w4a_lgss --limit 4
LD_LIBRARY_PATH= nix develop --command python3 scripts/scan_symbolic.py --resume

# Tests del runner (no necesitan Catala)
python3 -m unittest discover -s tests/symbolic_scan -v
```

Antes de un barrido hace falta el cierre de biblioteca estándar del proyecto (`clerk start`, que
crea `_build/libcatala`); sin él `catala` no encuentra `Stdlib_en` y cada *scope* acabaría en
`error`.

## 9. Tests

`tests/symbolic_scan/` (52 tests, `unittest`, sin Catala ni red) usa un verificador falso que
reproduce la interfaz de `verify_symbolic.py` y repositorios sintéticos con bloques
`catala-metadata` reales:

- `test_discovery.py`: recuentos registro/metadata/índice, módulo huérfano y registrado sin
  fichero, desfase de índice, orden core → IVA → CCAA y reparto en tandas.
- `test_runner.py`: `clean` como único verde, `reproduced`, `unknown`, `mismatch`, `symbolic`,
  código 2 como error, timeout con `--scope-timeout 1`, JSON ilegible, toolchain enteramente
  roto, grupos de causa raíz y límites de concurrencia.
- `test_cache.py`: la clave cambia con commit, toolchain (incluida la huella del binario),
  verificador, dependencias, `--include-dir` y árbol sucio; la huella es transitiva; `--resume` no
  vuelve a llamar al verificador; cambiar una fuente importada invalida solo a sus importadores;
  los `error` se reintentan; `--no-cache` lo ignora todo.
- `test_resume.py`: `--limit` y `--group` dejan `not_analyzed` con motivo y salida 3, la
  reanudación completa la cobertura en tandas, el testigo sobrevive, la cola truncada se
  descarta y una línea corrupta o una versión distinta son error 2.

## 10. Resultados de la ejecución del 2026-12-14

Ejecución del **2026-12-14** sobre `origin/main`, árbol limpio:

| Dato | Valor |
| :--- | :--- |
| Commit | `d1a8107d2191bfbb53115bcb6bfb43a1ddab79f6` (`main`) |
| Toolchain | Catala 1.3.2, Python 3.14.10 (`nix develop`) |
| Cobertura | 776/776 *scopes* elegibles analizados; 0 no analizados; 0 omitidos |
| Módulos | 350 registrados, 0 huérfanos, 0 sin fichero, 0 desfases de índice |
| Errores / timeouts / mismatch | 0 / 0 / 0 |
| Tiempo de análisis sumado | 830,5 s (1 worker, 300 s por *scope*, `clerk_slot.sh`) |

| Grupo | *Scopes* | `clean` | `reproduced` | `symbolic` | `unknown` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `01_w1_core_lirpf` | 83 | 75 | 2 | 2 | 4 |
| `02_w4c_iva` | 71 | 23 | 41 | 0 | 7 |
| `03_w4b_lis` | 26 | 12 | 14 | 0 | 0 |
| `04_w6a_lgt` | 33 | 27 | 6 | 0 | 0 |
| `05_w4a_lgss` | 19 | 9 | 10 | 0 | 0 |
| `06_w5b_isd` | 11 | 11 | 0 | 0 | 0 |
| `07_w4d_lsc` | 24 | 24 | 0 | 0 | 0 |
| `08_w2_ccaa_1` | 162 | 159 | 0 | 1 | 2 |
| `08_w2_ccaa_2` | 155 | 146 | 1 | 3 | 5 |
| `08_w2_ccaa_3` | 192 | 171 | 8 | 3 | 10 |
| **Total** | **776** | **657** | **82** | **9** | **28** |

No es un verde global: 119 *scopes* (15,3 %) no están `clean`. Los 1.377 hallazgos se reparten
así (el verificador repite en cada *scope* los avisos del compilador, que son del módulo):

| Tipo | Hallazgos | Elementos distintos | Módulos |
| :--- | ---: | :--- | ---: |
| `undefined_variable` (`reproduced`) | 1.019 | 260 variables declaradas y nunca definidas | 27 |
| `unsupported` (`unknown`) | 299 | 257 variables sin ninguna regla + 28 reglas fuera del fragmento | 51 |
| `conflict` (`reproduced`) | 36 | `Business_objective_and_reductions:objective_estimation_applies` | 1 |
| `conflict` (`symbolic`) | 1 | `Joint_filing:family_unit_modality` | 1 |
| `dead_level` (`unsat`) | 11 | 8 *scopes* con un nivel que nunca aplica | 7 |
| `unreachable` (`unsat`) | 11 | 8 *scopes* con una regla inalcanzable | 7 |

Hallazgos que hay que mirar (no se corrige ninguno en esta rama):

- **`Business_objective_and_reductions:ObjectiveEstimationLimits`**: 36 conflictos
  **reproducidos** sobre `objective_estimation_applies`. El decisor encuentra pares de reglas que
  se solapan —la pertenencia a una entidad de atribución con miembros no individuales frente a
  cada umbral del art. 31— y el runtime los levanta con el testigo.
- **`Joint_filing:FamilyUnitEligibility`**: 1 conflicto `symbolic` sobre `family_unit_modality`
  (sin entradas realizables, así que no se publica como reproducido).
- **`Real_estate_income:ResidentialLeaseReduction`**: cuatro niveles muertos y sus cuatro reglas
  inalcanzables en la escala de actualización del art. 23.2.a.3.ª (10 %, 15 %, 20 % y la
  referencia por encima del 20 %). Son pruebas dentro del fragmento, sin reproducción.
- **Regla no negativa del art. 77.2** (Asturias y La Rioja), **Castilla-La Mancha** (vivienda
  rural), **Castilla y León** (familia numerosa y parto múltiple) y **Murcia** (vehículo
  eléctrico y renovables): un nivel muerto y su regla inalcanzable en cada *scope*.
- **260 variables sin definir** en 27 módulos (IVA 11, ISD-Madrid 5, LGSS 4, LIS 3, LGT 2,
  Valencia 1, PF 1): es el aviso de `catala typecheck`, que el piloto recoge como hallazgo. Por
  eso 81 de los 82 *scopes* `reproduced` no tienen conflicto: el aviso del compilador manda en
  la precedencia. `root_cause_groups` los agrupa por módulo para que no ahoguen el resto.
- **109 *scopes* (51 módulos) con al menos un elemento no decidido**: 257 variables que no
  tienen ninguna regla (el piloto no las presume seguras) y 28 reglas con condiciones fuera del
  fragmento decidible. De los 109, 28 terminan en `unknown`; en el resto convive con un
  `reproduced` del aviso del compilador, que manda en la precedencia.

El estado completo (`state.jsonl`, 776 registros con testigos) y el resumen detallado
(`summary.json`) quedan en `_target/symbolic_scan/`, que git ignora: son artefactos de la
ejecución, no parte del repositorio. Se regeneran con `--resume` sin volver a llamar al
verificador (`reused_from_state: 776`).


## 11. Límites

- Un `unknown` no es una prueba de nada: dice que el decisor declarado no alcanza esa condición.
  No se convierte en hallazgo ni en verde.
- Los avisos de `catala typecheck` (variables declaradas y nunca definidas, conflictos con las
  mismas condiciones) son del **módulo**, no del *scope*: el piloto los repite en cada *scope*
  del fichero y el runner los conserva tal cual. Por eso `root_cause_groups` los agrupa y
  `counts` los suma por *scope*: no se ocultan, pero tampoco se presentan como defectos
  independientes.
- El runner no corrige ni interpreta la ley: solo ejecuta el piloto y contabiliza. Cualquier
  corrección de un módulo fiscal va en su rama y su ticket, no aquí.
- GitHub Actions sigue bloqueado por facturación: las pruebas de esta rama son locales y así se
  declara en la PR. El barrido completo depende de la máquina y del toolchain; por eso se
  registran commit, versión de Catala y cobertura exacta.
