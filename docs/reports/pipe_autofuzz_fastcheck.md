# Pipeline 3/4 — `check_legal_text.py --file` y generador automático de fuzzing autonómico

- **Fecha:** 2026-12-11
- **Rama:** `feat/pipe-autofuzz-fastcheck`
- **Máquina de medida:** portátil de desarrollo, 6 núcleos; `python3` 3.13.15 para los
  scripts y el `python3` del `devShell` (3.14.10) para el fuzzing; `_target/python`
  generado con `LD_LIBRARY_PATH= nix develop --command clerk build` (Catala 1.3.2).
- **Alcance:** solo `scripts/check_legal_text.py`, `scripts/generate_ccaa_fuzzing.py`, sus
  tests y este informe. **No se ha tocado ningún módulo de `src/` ni
  `tests/fuzzing/test_invariants.py`.**

## 1. Veredicto

| Objetivo | Resultado |
| :--- | :--- |
| (A) Comprobar un solo módulo sin pagar el BOE entero | **Sí: 11,02 s → 0,32 s (−34,8×) y 55,0 MB → 14,5 MB de pico (−3,8×)** con `--file src/ccaa/2026/galicia/galicia_scale.catala_en.md`, sin cambiar una coma del comportamiento sin `--file`. |
| (B) Generar estrategias e invariantes sin escribirlas a mano | **Sí: 80 tests de los 80 *scope* implementados de `ccaa_2026` en 0,8 s**, con las cuatro familias de entradas del ticket, listas a cero/uno/varios, fechas 29-02/31-12/01-01 y guiones cero-`Conflict`/cero-`DivisionByZero`. |
| Validación empírica real | **Sí: 70 de 80 *scope* en verde en 32,5 s** con `QUOD_FUZZ_PROFILE=fast -n auto`. Los 10 fallos son un único patrón fuera de dominio (§4.5), no conflictos ni divisiones por cero. |

El generador sustituye 5.460 líneas escritas a mano (`strategies.py` + `test_invariants.py`)
por 2.879 líneas generadas que cubren **más** del doble de *scope*, y además descubre un
hueco real de la capa autonómica: 43 de los 82 módulos registrados en `ccaa_2026` son
esqueletos de `wire_wave2.py` sin implementación, cuyo backend solo lanza `NoValue`.

## 2. Parte A — `check_legal_text.py --file <ruta>` (repetible)

### 2.1 Qué se construyó

`--file <ruta>` (repetible, también programático como `run(root, files=[...])`):

1. **Solo comprueba esos módulos.** `resolve_module_files` resuelve las rutas, exige que
   sean módulos `src/**/*.catala_en.md` existentes y fuera de `tests/`, y el CLI aborta con
   un mensaje claro (`exit 2`) si alguna no lo es. Las tres comprobaciones (texto literal,
   redacción 2027 y condiciones negativas) reciben esa lista.
2. **Solo indexa las fuentes que ese módulo puede citar** (`reachable_norm_ids`):
   - la norma de su comunidad, deducida por la ruta `src/ccaa/2026/<ccaa>/` y el campo
     `ccaa` del `MANIFEST` (no por el nombre del fichero);
   - `LIRPF_35_2006` y `RIRPF_439_2007`, porque las escalas del ahorro, el mínimo del
     art. 56.2 y los arts. 73 a 76 se transcriben de la ley estatal en **todos** los módulos
     autonómicos;
   - las instantáneas (`snapshot_of`/`historical_of`) de cualquiera de las normas ya
     seleccionadas —la redacción `pre2027` y la histórica de 2012 son referencias literales;
   - cualquier otra norma **citada por ruta** dentro del propio módulo
     (`sources/… .md`), lo que cubre las normas auxiliares cuando el módulo las usa.
3. **Fallback seguro a todas las fuentes** en cuanto un módulo no se puede clasificar
   (fuera de `src/ccaa/2026/`, comunidad sin norma en el `MANIFEST`, o ninguna fuente
   reconocida). Medido: `--file src/lirpf/2026/state_gross_tax.catala_en.md` indexa las 27
   fuentes y sigue tardando 0,77 s, porque lo que ahorra ahí es comparar un módulo en lugar
   de 104.
4. El resumen final informa de **módulos comprobados** y **fuentes indexadas**, y `stats`
   añade `fuentes_indexadas`, `parrafos_fuente` y `modulos_comprobados` para poder medir.

### 2.2 Mediciones (antes / después)

Módulo de referencia: `src/ccaa/2026/galicia/galicia_scale.catala_en.md` (38 párrafos).
Mediana de 3 ejecuciones con el reloj de pared, más una pasada con `tracemalloc` para el
pico de memoria.

| Medición | Sin `--file` | Con `--file` | Ganancia |
| :--- | ---: | ---: | ---: |
| `run()` completo, mediana | **11,024 s** | **0,317 s** | **34,8×** |
| muestras | 11,055 / 11,024 / 10,694 | 0,322 / 0,317 / 0,310 | — |
| pico `tracemalloc` | **55,0 MB** | **14,5 MB** | **3,8×** menos |
| RSS del proceso con `tracemalloc` | 146,8 MB | 50,6 MB | 2,9× menos |
| RSS del proceso sin `tracemalloc` | 72,1 MB | 31,9 MB | 2,3× menos |
| fuentes indexadas | 27 de 27 | **6 de 27** | 4,5× menos |
| párrafos de fuente indexados | 35.793 | **6.960** | 5,1× menos |
| módulos comparados | 104 | 1 | 104× menos |
| párrafos revisados | 2.329 | 38 | 61× menos |

Desglose del indexado solo (`SourceIndex.from_manifest`), sin comparar párrafos:

| Indexado | Mediana | Pico `tracemalloc` |
| :--- | ---: | ---: |
| todas las fuentes | 0,644 s | 28,1 MB |
| fuentes de `galicia_scale` | **0,177 s** | **9,7 MB** |

De ahí sale el dato que explica el cuello de botella real: de los 11 s del modo completo,
unos 0,64 s son el índice y **10,4 s son las comparaciones `difflib` de los 2.329 párrafos
de los 104 módulos**. `--file` ataca las dos cosas —índice selectivo y menos párrafos—, por
eso la ganancia es de dos órdenes de magnitud en el caso de un módulo.

Con `--file` repetible: dos módulos (Galicia + Madrid) indexan **7** fuentes y tardan
0,54 s en la fase de texto literal.

### 2.3 Que el modo rápido no miente

- `scripts/tests/test_check_legal_text.py` gana 15 tests (`FileModeTest`): que solo se
  revisa el módulo indicado (el texto alterado de otra comunidad **no** se reporta), que el
  texto alterado del módulo indicado **sí** se reporta, que la redacción 2027 se sigue
  detectando con la instantánea `pre2027` de la LIRPF, que los avisos de otros módulos no se
  cuelan, que los dos modos coinciden para el mismo módulo
  (`test_el_modo_file_coincide_con_el_completo_en_su_modulo`), las tres rutas de fallback y
  el rechazo de rutas que no son módulos o están en `tests/`.
- Sin `--file`, `run()` sigue recibiendo `modules=None` y `norm_ids=None`, que es el camino
  de siempre: mismo `module_paths`, mismo `MANIFEST` completo, mismo orden de iteración. La
  suite entera de comprobadores (35 tests del fichero, 419 del repositorio) sigue en verde,
  y `python3 scripts/check_repo.py` también.

### 2.4 Limitaciones conocidas del modo `--file`

- Un párrafo copiado de **otra comunidad** dentro de un módulo de Galicia no se detecta en
  modo `--file` (esa norma no se indexa). El modo completo sí lo detecta, y es el que corre
  CI (`python3 scripts/check_legal_text.py`, sin `--file`). Es el precio explícito de no
  indexar 12,6 MB de texto en cada iteración de un agente.
- Las normas auxiliares (`sources/aux/`, 4,5 MB) solo entran si el módulo las cita por ruta;
  hoy los 82 módulos autonómicos citan siempre su ley y la LIRPF, así que la selección es
  exacta para el caso de uso, y si no se reconoce nada se indexa todo.

## 3. Parte B — `scripts/generate_ccaa_fuzzing.py`

### 3.1 De dónde sale la verdad

- Declaraciones `scope`/`structure`/`enumeration` de los bloques `catala-metadata` de cada
  módulo de `src/ccaa/2026/<ccaa>/`, leídas con el **mismo analizador** que
  `generate_symbol_index.py` (sin depender del compilador).
- Umbrales y clases de entrada congelados por el Planner en `docs/wave2_backlog/<ccaa>.json`
  (`boundary_thresholds` y `edge_classes` de cada ticket, indexados por `module_name`).
  Los importes vienen en formato inglés (`$12,985.35`) y los tipos en español (`11,65 %`),
  así que el parser acepta los dos (`_split_amount`), con `$280.00` como céntimos y
  `$1.234` como separador de millar.
- Estructuras compartidas de otros módulos (`Minimo_personal.Descendant`,
  `Minimo_personal.Ascendant`, `Period` del runtime) y enumeraciones
  (`Fiscal_types.FilingMode`, `DisabilityLevel` y las propias de cada módulo).

### 3.2 Qué emite

Un fichero de pytest/Hypothesis autocontenido: importa `_bridge`, llama a
`_bridge.bootstrap()` para tener el runtime, fija `max_examples` desde
`QUOD_FUZZ_PROFILE`/`QUOD_FUZZ_EXAMPLES` (perfiles `default`/`ci`/`fast`, los mismos de
`tests/fuzzing/conftest.py`) con `database=None`, y emite un test `@given` por *scope*.

| Tipo de entrada | Estrategia generada |
| :--- | :--- |
| `money` | `signed_money(extra)`: fronteras legales ±1 céntimo, las del ticket, `0`, negativos y hasta 500.000 € |
| `integer` | `bounded_integer()`: `-1, 0, 1, 2, 3`, edades umbral (3, 18, 25, 35, 40, 65, 75), contadores (183, 365, 366) y hasta 400 |
| `decimal` | `fraction(rates)`: `-1`, fracciones, `0`, `1`, `3/2`, `2` y los tipos del ticket (**por encima de `1.0` incluido**) |
| `boolean` | `st.booleans().map(Bool)` |
| `date` | `boundary_date()`: 29-02 (1960 y 2024), 31-12 (devengo), 01-01, fronteras de edad y fechas de contrato (2002-12-31, 2003-01-01, 2003-01-02) |
| enumeración | `enum_of(cls)`: todas las variantes del paquete como `(code, Unit())`, con contenido cuando la variante lo declara |
| `optional of t` | `Option(None)` y el sorteo de `t` |
| `list of t` | `Array` de 0, 1 y hasta 3 elementos |
| estructura | un `st.builds` por estructura con sus campos `data` |

Invariantes que comprueba cada test:

1. **Cero `ConflictError`, cero `DivisionByZero`, cero `NoValue`**: el *scope* se invoca sin
   `try/except`, así que cualquiera de las tres hace fallar el test con el contraejemplo que
   encoge Hypothesis. No hay ninguna captura en el fichero generado (un test lo verifica).
2. **Ninguna salida en cuota negativa**: toda salida monetaria `*_deduction`, `*_gross_tax`,
   `*_net_tax_liability` o `*_allowance` es `>= 0` (ADR 003 §4.1 y ADR 004 §9), salvo los
   ajustes con signo explícito (`*_adjustment`, p. ej. `regional_allowance_adjustment`), que
   se documentan en un comentario y no se acotan.

Detalle que costó una iteración y queda fijado con test: `clerk` renombra las entradas del
*scope* con el sufijo `_in` en `<Scope>In` (162 de 162 *scope* del repo lo cumplen) y los
campos de las estructuras conservan su nombre; y las fronteras de `money`/`integer` hay que
envolverlas en `Money`/`Integer`, porque el runtime compara con `type(self) is not
type(other)` y un céntimo «pelado» revienta con `UncomparableValues`.

### 3.3 Cobertura medida

```
$ python3 scripts/generate_ccaa_fuzzing.py --out /tmp/test_impl.py
generate_ccaa_fuzzing.py OK: 80 tests de 80 scopes en 39 módulos (0 omitidos)
INFO - 43 módulos sin implementar omitidos (solo `catala-metadata`): …
```

| Dato | Valor |
| :--- | ---: |
| *scope* declarados en `src/ccaa/2026/` | 162 (82 módulos) |
| *scope* con implementación (un `catala` con `definition`/`rule`/`exception`/`label`) | **80 (39 módulos)** |
| módulos esqueleto de `wire_wave2.py` (solo `catala-metadata`) | **43** |
| tests emitidos | **80**, ninguno omitido por tipo sin resolver |
| tiempo de generación de toda la capa | **0,77 s** |
| enumeraciones distintas cubiertas | 4 (`FilingMode`, `DisabilityLevel`, `MadridLargeFamilyCategory`, más las locales) |
| estructuras resueltas | 32 (incluidas `Minimo_personal.Descendant`/`Ascendant` y `Period`) |

Los esqueletos se omiten por defecto (`--include-skeletons` los fuerza) porque su backend
solo lanza `NoValue`: fuzzearlos no mide la ley, mide que no están implementados. Fue el
primer resultado de la validación —92 fallos, casi todos `NoValue`— y el motivo de añadir
la detección de implementación.

### 3.4 Validación empírica real

Fichero temporal en `mktemp -d`, `clerk build` ya hecho, perfil `fast` (200 ejemplos/test):

```
$ python3 scripts/generate_ccaa_fuzzing.py --ccaa galicia --ccaa madrid --out $TMP/test_gm.py
generate_ccaa_fuzzing.py OK: 66 tests de 66 scopes en 33 módulos (0 omitidos)

$ LD_LIBRARY_PATH= nix develop --command bash -c \
    "cd $TMP && QUOD_FUZZ_PROFILE=fast PYTHONPATH=$PWD/tests/fuzzing \
     python3 -m pytest test_gm.py -q -p no:cacheprovider -n auto"
7 failed, 59 passed in 31.02s
```

| Ejecución | Tests | Tiempo | Resultado |
| :--- | ---: | ---: | :--- |
| Galicia + Madrid, `fast`, en serie | 66 | 72,13 s | 59 pasan, 7 fallan |
| Galicia + Madrid, `fast`, `-n auto` | 66 | **31,02 s** | 59 pasan, 7 fallan |
| Toda la capa implementada, `fast`, `-n auto` | 80 | **32,48 s** | **70 pasan, 10 fallan** |
| Simulacro con 20 ejemplos (iteración) | 66 | 9,5 s | 59 pasan, 7 fallan |

Ni un solo `Conflict`, `DivisionByZero` ni error de evaluación en ~16.000 ejemplos. Los dos
modos (en serie y en paralelo) fallan exactamente en los mismos *scope* con los mismos
contraejemplos: la suite es determinista.

Comparación de coste con el fuzzing escrito a mano:

| | Escrito a mano | Generado |
| :--- | :--- | :--- |
| Líneas mantenidas | 1.973 (`strategies.py`) + 3.487 (`test_invariants.py`) = **5.460** | **2.879** para 80 *scope* (2.416 para los 66 de Galicia+Madrid) |
| *scope* cubiertos | 33 módulos / 57 tests | **80 *scope* / 39 módulos implementados** (162 si se incluyen los esqueletos) |
| Coste de añadir un ticket | estrategia + test a mano | `python3 scripts/generate_ccaa_fuzzing.py` (0,8 s) |

### 3.5 Hallazgos (los 10 fallos)

Los diez fallos son **el mismo patrón**: una entrada monetaria que es *salida de otro
*scope* del mismo módulo* entra fuera de su dominio (negativa, o un mínimo mayor que su
base) y la resta correspondiente no está acotada en `$0`. No hay conflictos, divisiones por
cero ni valores ausentes.

| *Scope* | Contraejemplo encogido | Por qué está fuera de dominio |
| :--- | :--- | :--- |
| `Galicia_scale.galicia_general_scale` | `base=0, mínimo_en_base=99` → cuota `−0,09 €` | art. 56.2: el mínimo en la base nunca excede la base (lo garantiza `GaliciaMinimumAllocation`) |
| `Galicia_scale.galicia_savings_scale` | `base=0, mínimo_en_base=99` → `−0,09 €` | ídem, art. 76.2.º |
| `Galicia_minimum.galicia_personal_and_family_allowance` | un componente `−500.000 €` → total `−500.000 €` | los cuatro componentes son salidas no negativas de los *scope* vecinos |
| `Madrid_regional_gross_tax.madrid_general_scale` | `base=0, minimum_in_general_base=99` → `−0,08 €` | art. 56.2 |
| `Madrid_regional_gross_tax.madrid_savings_scale` | `base=0, minimum_in_savings_base=99` → `−0,09 €` | art. 76.2.º |
| `Madrid_regional_gross_tax.madrid_gross_tax` | componente de mínimo negativo → total negativo | suma de componentes no negativos |
| `Madrid_regional_settlement.madrid_regional_settlement` | `general_base_regional_gross_tax=−500.000 €` → cuota general negativa | la cuota de entrada viene de `MadridGrossTax`, no negativa |
| `Andalucia_scale.andalucia_general_scale` / `andalucia_savings_scale` | ídem | ídem |
| `Andalucia_minimum.andalucia_personal_and_family_allowance` | componente negativo | ídem |

Es la misma clase de defecto que la Oleada 2 ya corrigió en `GaliciaMinimumAllocation` y
`MadridGrossTax` (ADR 003 §4.1, «Regla de las deducciones»): las estrategias escritas a mano
no lo ven porque sortean importes no negativos y derivan el mínimo de la base. **No he
tocado `src/`**: el veredicto es del Coder y del auditor. Hay dos salidas legítimas, y el
generador no debe decidir por ellos:

1. acotar en el modelo la resta de escalas y la suma de componentes con `Money.max of $0, …`
   como ya se hizo en los mínimos del art. 56.2; o
2. declarar la precondición cruzada (el mínimo en la base `<=` base) y fuzzear el *scope*
   con entradas consistentes, que es lo que hacen las estrategias a mano.

Mientras no se decida, la ejecución se acota con `-k` o con
`python3 scripts/generate_ccaa_fuzzing.py --module …`. Nada de esto es un fallo del
generador: reproduce exactamente el invariante que pide el ticket.

## 4. Otro hallazgo: 43 de 82 módulos de `ccaa_2026` no tienen implementación

`clerk build` compila los esqueletos que crea `scripts/wire_wave2.py` con la
`catala-metadata` congelada, y para un *scope* declarado y no implementado el backend Python
genera una función que solo lanza `NoValue`. Medido con el generador (`--include-skeletons`):

- Andalucía: 3 de 12 módulos implementados.
- Cataluña: 1 de 13.
- Comunitat Valenciana: 2 de 24.
- Galicia: 15 de 15. Madrid: 18 de 18.

No es un defecto del pipeline, pero conviene que la Oleada 2B lo sepa: hasta que esos
tickets tengan `catala`, ningún fuzzing puede decir nada de ellos, y un test que los incluya
solo reporta `NoValue`. El generador los detecta y los lista (`INFO - 43 módulos sin
implementar omitidos`).

## 5. Puertas en verde

```
$ python3 -m unittest discover -s scripts/tests -v
Ran 349 tests in 15.151s
OK

$ python3 scripts/check_repo.py
check_repo.py OK: … texto legal y fronteras en regla (18 avisos).

$ python3 scripts/check_legal_text.py
check_legal_text.py OK: 2329 párrafos revisados, … 27 fuentes indexadas: 9.58s + 0.15s

$ python3 scripts/check_legal_text.py --file src/ccaa/2026/galicia/galicia_scale.catala_en.md
check_legal_text.py OK: 38 párrafos revisados, 27 idénticos byte a byte al BOE, …
(1 módulos y 6 fuentes indexadas: 0.33s + 0.03s)
```

Tests nuevos: 15 en `scripts/tests/test_check_legal_text.py`, 30 en
`scripts/tests/test_generate_ccaa_fuzzing.py`. Entre ellos, los que impiden que esto se
degrade: `.catala_en` con esqueleto omitido, `_in` en las entradas, fronteras envueltas en
`Money`/`Integer`, ajustes con signo no acotados, ausencia de `except` en el fichero
generado y compilación del texto emitido.

## 6. Reproducción

```bash
# A) medida del modo rápido
python3 scripts/check_legal_text.py
python3 scripts/check_legal_text.py --file src/ccaa/2026/galicia/galicia_scale.catala_en.md

# B) generación y ejecución real del fuzzing
LD_LIBRARY_PATH= nix develop --command clerk build
TMP=$(mktemp -d)
python3 scripts/generate_ccaa_fuzzing.py --ccaa galicia --ccaa madrid --out "$TMP/test_ccaa.py"
LD_LIBRARY_PATH= nix develop --command bash -c \
  "cd $TMP && QUOD_FUZZ_PROFILE=fast PYTHONPATH=$PWD/tests/fuzzing \
   python3 -m pytest test_ccaa.py -q -n auto"

# puertas
python3 -m unittest discover -s scripts/tests -v
python3 scripts/check_repo.py
```

## 7. Siguiente paso propuesto

1. Que el Coder decida sobre los diez casos de §3.5 (acotar en el modelo o declarar la
   precondición). Si se acotan, la promesa es que la ejecución de los 80 tests pase a verde
   sin tocar el generador.
2. Que el Integrador registre, cuando lo decida, un shard de CI para el fichero generado:
   hoy `tests/fuzzing/conftest.py` exige que todo test de `tests/fuzzing/` esté en
   `_TESTS_BY_SHARD`, y el generador no puede añadirse ahí desde esta rama. El fichero
   generado ya trae su propio `-n auto`-compatible `@settings`, así que basta con copiarlo y
   declarar el shard.
3. Que la Oleada 2B genere el fichero tras implementar cada ticket: `--module` permite
   limitarlo a un módulo y el coste es de menos de un segundo.
