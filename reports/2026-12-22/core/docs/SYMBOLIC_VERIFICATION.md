# Verificación simbólica sobre el IR de Catala 1.3.2 (piloto `scripts/verify_symbolic.py`)

Documento del piloto pedido en la auditoría `audit/symbolic-20261214` —**detectar conflictos,
reglas inalcanzables, huecos e invariantes directamente sobre Catala o su IR**— y de su revisión
de precisión `audit/symbolic-precision-20261214`. Todo lo que sigue está comprobado contra el
binario `catala` 1.3.2 del `devShell` de este repositorio; nada viene de memoria ni de la
documentación de otra versión. Los resultados de la entrega anterior se conservan, con su commit,
en §10.

Resumen de la entrega:

| Pieza | Ruta |
| :--- | :--- |
| Piloto | `scripts/verify_symbolic.py` |
| Tests (151: 103 sin Catala, 48 de integración) | `tests/symbolic/test_conditions.py`, `tests/symbolic/test_analysis.py`, `tests/symbolic/test_pilot_catala.py` |
| Fixtures con defectos inyectados y controles negativos | `tests/symbolic/fixtures/*.catala_en.md` |
| Este documento | `docs/SYMBOLIC_VERIFICATION.md` |

---

## 1. Qué se puede y qué no se puede hacer con el toolchain instalado

Catala 1.3.2 **no tiene SMT ni capa de prueba**. Lo comprobado:

- `catala --help` no ofrece ningún comando de verificación ni de *proof*; los únicos plugins
  instalados en el cierre del `devShell` son `explain` y `lazy`
  (`$out/lib/ocaml/*/site-lib/catala/plugins/{explain,lazy_interpreter,python}.cmxs`).
- `strings` sobre el binario instalado no contiene `z3`, `cvc5`, `alt-ergo` ni `smt`, y el
  `devShell` de `flake.nix` no empaqueta ningún solucionador.
- Lo que **sí** hay, y es lo que usa el piloto: `typecheck`, `interpret`, `dcalc` (IR de bloques
  por defecto), `scalc`, `lcalc`, `exceptions --output-format=json`, `json-schema`,
  `dependency-graph` y `clerk` (`build`, `test`, `run`, `exceptions`, `json-schema`, `report`,
  `raw-target`).

Es decir: la verificación posible hoy es **decisión exacta sobre un fragmento** de las
condiciones, más **validación de cada contraejemplo contra el runtime real**. Eso es lo que hace
el piloto, y lo que no alcanza se publica como `unknown`: nunca como verde.

## 2. Interfaces reales utilizadas

Cada orden se comprobó ejecutándola; las salidas de ejemplo son literales de esta máquina.

### 2.1 `catala exceptions --output-format=json` — el árbol de prioridades

```bash
catala exceptions -W -I src/… -s <Scope> -v <variable> --output-format=json <fichero>
```

Devuelve la estructura de definiciones por defecto que el compilador **ya construyó**:

```json
{"scope":"S","variable":"e","is_condition":false,"trees":[{"label":"three","rules":[
  {"pos":{"filename":"…","start_line":29,…}}],
  "exceptions":[{"label":"three_b","rules":[
    {"pos":{…},"condition_pos":{…},"condition_text":"a"}],
    "exceptions":[{"label":"exception_to_three_b","rules":[
      {"pos":{…},"condition_text":"b"}],"exceptions":[]}]}]}]}
```

Cuatro cosas que esto aporta y que el código fuente no da hechas: la **etiqueta** de cada nodo,
la **posición** de cada regla, el **texto literal de su `under condition`** (`condition_text`,
impreso por el compilador con `&&`, `||`, `≥` y `match … with | C → …`) y la **forma del árbol**
—quién es excepción de quién—, que es lo que fija la prioridad real (§3). `-v` es obligatorio
(una invocación por variable).

Para una **entrada** o una **llamada a otro `scope`** (`base_scale scope Fiscal_math.ProgressiveScale`)
el compilador contesta `Unexpected error: key 'base_scale' not found in map`: no hay definición
que ordenar. El piloto lo distingue de un árbol ausente de verdad y lo informa como nota, no como
hallazgo (§7).

### 2.2 `catala dcalc -s <Scope>` — el IR de bloques por defecto

```bash
catala dcalc -W -I src/… -s <Scope> <fichero>
```

Empieza por las declaraciones de tipo locales (`type X_in = { … }`) y sigue con
`let get … : TIPO = … in` (entradas), `let set … : TIPO = … in` (internas, salidas y llamadas a
sub-scopes). El piloto solo lee esa cabecera —nombres y tipos— porque es lo que fija el dominio
de cada variable. `dcalc` ajusta el volcado a un ancho fijo y parte la ligadura en dos sitios
distintos: con un nombre largo deja el tipo en la línea siguiente (`let get nombre_largo :` /
`bool =`) y, si el tipo es corto, deja el `=` en la siguiente (`let get nombre_largo : bool` /
`=`). Las dos formas se unen antes de leer (`join_wrapped_bindings`); sin eso la entrada
desaparecía de la interfaz y una condición que la usara salía como «condición no booleana» (caso
medido: las dos entradas booleanas de `IvaAgricultureCompensationRefund`).

`dcalc` **no** imprime los campos de los tipos importados (`LargeFamilySituation`,
`Fiscal_types.…`): esos salen del esquema (§2.3).

### 2.3 `catala json-schema -s <Scope>` — la forma exacta del JSON y los tipos de los campos

```bash
catala json-schema -W -I src/… -s <Scope> <fichero>
```

Publica el JSON de entrada y el de salida como JSON Schema, con `definitions` para cada tipo. De
ahí salen tres cosas que usa el piloto:

- la forma exacta de la entrada (`required`, `money`/`date`/`decimal` como `oneOf`, `optional`
  como `"Absent"`/`{"Present": …}`), para fabricar testigos válidos sin adivinar el formato;
- los **constructores de cada enumeración** (`"enum": ["None", "AtLeast65"]`), que cierran el
  dominio de una variable de enumeración;
- los **campos de cada estructura** y su tipo (`Situation → {special_category: boolean,
  months_meeting_requirements: integer}`), que es lo único que permite decidir
  `situation.special_category` (§4).

### 2.4 `catala interpret -s <Scope> --input=<json>` — el runtime como oráculo

```bash
catala interpret -W -F json -I src/… -s <Scope> --input='{…}' <fichero>
```

| Situación | Línea que emite el runtime |
| :--- | :--- |
| conflicto | `…: [ERROR] During evaluation: conflict between multiple valid consequences for assigning the same variable.` |
| hueco | `…: [ERROR] During evaluation: no applicable rule to define this variable in this situation.` |
| éxito | `{"x":"2","y":"10",…}` (con `-F json`) |

Un hallazgo solo se publica como `reproduced` si el runtime contesta lo que la condición predecía.
Si contesta otra cosa hay dos desenlaces distintos y **no se confunden** (§7): `hypothesis` cuando
el testigo habla de variables internas dependientes, `mismatch` cuando no.

### 2.5 `catala typecheck --message-format=gnu` — lo que el compilador ya ve

Tres diagnósticos estáticos se recogen tal cual, en lugar de reimplementarlos:

- `…: [ERROR] …` → hallazgo `compiler_error` (bloqueante) con fichero y línea. Un módulo que no
  compila no se analiza: el piloto publica el error y no sigue. Antes solo se leían dos avisos y
  un módulo roto pasaba por silencio.
- `…: [WARNING] In scope "S", the variable "x" is declared but never defined; did you forget
  something?` → hallazgo `undefined_variable` (hueco) con fichero y línea. El aviso nombra **su**
  `scope`, y el piloto lo publica solo ahí: antes el barrido lo repetía en cada `scope` del
  fichero (1.019 filas para 274 variables) y con el filtro cada variable sale una vez, en el
  `scope` que la declara. El mensaje llega partido por el ancho de la terminal, así que se lee
  hasta la siguiente marca `[WARNING]`/`[ERROR]`/`[RESULT]`, no hasta el fin de línea.
- `…: [WARNING] Multiple conflicting definitions: these have the same conditions and will always
  trigger a conflict at runtime.` → hallazgo `compiler_conflict`, prueba del propio compilador de
  que hay conflicto seguro. Es un **WARNING**, no un ERROR: no bloquea `clerk typecheck`, y por eso
  conviene verlo.

Lo que el compilador **no** hace: no compara condiciones *distintas* que se solapan
(`age >= 65` frente a `disability_level = AtLeast65`), ni compara ramas del árbol entre sí. Ese es
el hueco que cubre el decisor de §4.

## 3. Semántica del árbol de excepciones: orden parcial, no niveles

El árbol de `catala exceptions` **no es una cadena de prioridades**. Sus seis hechos, comprobados
ejecutando el runtime (`catala interpret`) sobre módulos sintéticos de `tests/symbolic/fixtures/`:

| # | Comprobación | Entrada | Runtime |
| :--- | :--- | :--- | :--- |
| 1 | padre e hijo (cadena) ciertos | `chain`: `age >= 18` → $2,000, excepción `age >= 65` → $4,000; `age = 70` | `4000.00`, **sin conflicto**: el descendiente tapa a su ancestro |
| 2 | la condición del padre **no** hace falta | `Probe`: `a1` con `age >= 18` → $2,000, `a2` (excepción de `a1`) con `age >= 10` → $4,000; `age = 15` | `4000.00`: `a2` se aplica con `a1` falsa |
| 3 | descendiente de una rama **y** hermana de su padre, ciertos | `Probe`: `a2` (`age >= 10`, profundidad 2) y `b1` (`age >= 60`, profundidad 1, excepción de `base`); `age = 65` | `conflict between multiple valid consequences` (código 123), señalado en la línea de `b1` |
| 4 | dos descendientes de ramas distintas, ciertos | `Twodesc`: `a2` (`age >= 30`) y `b2` (`age >= 50`); `age = 45` y `age = 55` | conflicto en las dos entradas |
| 5 | hermanas de un mismo nodo, ciertas | `labeled_siblings_conflict`: `age >= 60` y `age >= 50`; `age = 60` | conflicto, sea cual sea su `label` |
| 6 | **varias raíces** | `multiple_roots`: `age >= 18` y `age >= 60`, ninguna excepción de la otra; `age = 30` / `60` / `10` | `1000.00` / conflicto / `no applicable rule…` |

De ahí sale el modelo —y el motivo de que el agrupado por profundidad fuera **incorrecto**:

- La regla `r` **se aplica si su condición `c_r` se cumple**, sin mirar la de sus ancestros (hecho 2).
- `r` **solo cede ante sus descendientes** (hecho 1). Hermanas, raíces distintas y nodos de ramas
  distintas son **incomparables**: si las dos se aplican, el runtime levanta conflicto aunque estén
  a distinta profundidad (hechos 3, 4, 5 y 6).

Con eso, para una variable con reglas `r` y condiciones `c_r`, «`r ≁ s`» = ni `r` es ancestro de
`s` ni al revés (las reglas del mismo nodo también son incomparables):

- **conflicto**: existe un par incomparable cuyas **condiciones efectivas** son satisfacibles a la
  vez, donde la efectiva de una regla es su condición y la ausencia de sus descendientes
  (`c_r ∧ ⋀_{q descendiente de r} ¬c_q`). No hace falta ningún «nivel superior que no aplique»: los
  ancestros nunca tapan. La condición efectiva importa para la **atribución**: con la conjunción
  cruda, una regla tapada por un descendiente protagonizaba un conflicto que el runtime nunca le
  atribuye (la consecuencia elegida es la del descendiente) y el mismo choque salía dos veces. La
  parte tapada no se pierde: la cubre el par del descendiente con la hermana.
- **hueco**: `⋀_r ¬c_r` satisfacible (ninguna regla de ningún nodo se cumple).
- **regla inalcanzable**: `c_r ∧ ⋀_{q descendiente de r} ¬c_q` insatisfacible: `r` nunca puede ser
  la consecuencia elegida porque su descendencia siempre la tapa (o su condición es imposible).
  Un solape permanente con una **hermana** no se cuenta aquí: se informa como conflicto.
- **nodo muerto**: todas las reglas de un mismo nodo tienen condición insatisfacible.

Qué hacía mal el agrupado por profundidad (modelo de `main` `d1a8107d`, rama
`audit/integration-review-20261214`), con las mismas entradas:

1. **Ocultaba el conflicto entre ramas de distinta profundidad.** En el hecho 3 el modelo de
   profundidad calculaba los conflictos del nivel 1 con el prefijo «ningún nivel más profundo
   aplica» (`¬F_2`), así que el par `a1`/`b1` salía insatisfacible y el par `a2`/`b1` ni se
   planteaba: **cero hallazgos** con un módulo que el runtime rechaza. El fixture
   `descendant_vs_sibling.catala_en.md` reproduce exactamente eso y el piloto nuevo publica el
   conflicto reproducido con testigo `{"completed_age": 17, "disability_level": "AtLeast65"}`.
2. **Llamaba muerto a un nivel que sí se aplica.** Si una regla de profundidad 2 se cumplía
   siempre que una de profundidad 1, el modelo de profundidad publicaba `DEAD_LEVEL`/`UNREACHABLE`
   para el nivel 1: una prueba de inalcanzabilidad sobre un nivel que **sí** se aplica y cuyo
   defecto real es el conflicto. El piloto nuevo publica el `conflict` (reproducido) y no la
   inalcanzabilidad.
3. **Descartaba las raíces múltiples** como «no soportado» sin ejecutar nada (hecho 6).

El modelo nuevo es, además, el que explica por qué `branch_with_descendant` (padre `>= 18`,
descendiente `>= 65`, hermana `disability = AtLeast65 ∧ < 18`) **no** tiene hallazgos: el
descendiente no choca con la hermana de su padre porque sus condiciones son disjuntas.

## 4. El fragmento decidible (y lo que queda fuera)

**Dentro**, con decisión exacta:

- combinaciones booleanas `and`/`or`/`not` (y `&&`, `||`, `!`);
- átomos de **una variable** contra una constante o contra **otra variable**: `=`, `!=`, `<`,
  `<=`, `>`, `>=`;
- dominios: `boolean` (dos valores), entero, `money` (céntimos), `decimal` (racional exacto),
  `date` (ordinal) y enumeraciones por **nombre de constructor** (cerradas por el esquema cuando
  lo publica);
- `match x with | C1 → cond1 | C2 → cond2` sobre una **enumeración cerrada**, con o sin rama `_`:
  el compilador ya comprobó que el match es exhaustivo, así que `⋁ (x = Cᵢ ∧ condᵢ)` es
  exactamente la condición. La rama `_` se traduce a `x ≠ Cᵢ ∧ cond_default`;
- **acceso a campos** de una estructura de una sola variable (`situation.special_category`,
  `situation.months_meeting_requirements`), con el tipo del campo resuelto por `catala
  json-schema`; el testigo se anida en el JSON de entrada;
- **aritmética conservadora**: constantes y **diferencias de dos variables** (`x - 1 >= 65` →
  `x >= 66`; `x + $100.00 > y` → `x > y + $100.00`). Una **suma de dos variables**
  (`a + b <= $24,744.00`) o una relación de tres términos quedan fuera: exigirían un decisor
  lineal (LP) que este fichero no implementa.

Técnica: forma normal disyuntiva con tope (`MAX_DNF_CLAUSES = 512`) y, por conjunción,
resolución por variable (intervalo + puntos excluidos + valor fijado), con comprobación final del
testigo evaluando **todos** los átomos. Un `sat` es siempre un testigo verificado; un `unsat` por
intervalo vacío es una prueba; lo demás es `unknown`. Para comparaciones entre dos variables se
propaga lo que fijan los demás átomos y se busca un testigo verificado en una rejilla dirigida: si
no aparece, `unknown` (nunca `unsat` sin prueba).

En dominios **densos** (`decimal`, `date`) un intervalo con extremo estricto no se representa con
el propio extremo: el testigo es un punto interior (punto medio racional, o `lo+1`/`hi-1` en
enteros) que respeta además los puntos excluidos, y un intervalo de un solo punto con extremo
estricto es insatisfacible. Antes el representante era el extremo, no cumplía sus propios átomos y
el piloto publicaba `UNREACHABLE`/`DEAD_LEVEL` **falsos** sobre reglas que el runtime sí aplica
(caso medido: `ResidentialLeaseReduction`). Si no aparece un representante verificable, el
resultado es `unknown`; nunca `unsat`.

**Fuera**, marcado `unknown` con su motivo (y contado en el informe):

- `exists … among … such that`, `number of`, `Decimal.sum of`, `for all … we have`;
- `match` sobre `optional` (`Absent` / `Present x → …`), con ligadura de variable;
- productos, cocientes y sumas de dos o más variables; llamadas a funciones;
- variables de tipo `list of …` u `optional of …` cuando se usan en un átomo (dominio `complex`);
- variables de un tipo que no aparece ni en `dcalc` ni en el esquema.

Medida sobre `src/` (654 bloques `under condition`, conteo propio con la misma máquina):

| Construcción | Bloques | Decidible con este fragmento |
| :--- | ---: | :--- |
| plano (comparaciones y booleanos) | 637 | sí |
| acceso a campos | 8 | 1 (las otras 7 van dentro de `exists … among` o de `Decimal.sum of`) |
| `match … with` | 5 | 0 (los cinco son sobre `optional`, que sigue fuera) |
| aritmética | 3 | 0 (`Decimal.sum of` y una suma de dos variables) |
| `number of` | 2 | 0 |

Es decir: el fragmento cubre hoy las condiciones corrientes del repositorio y **declara** el resto.
Las tres construcciones que quedan fuera (suma de dos variables, `Decimal.sum of`, `number of`)
necesitan un decisor lineal o modelar agregados; el piloto no las aproxima.

## 5. Invariantes

`--invariant "Scope: condición"` (repetible) comprueba una condición sobre las **salidas**. Lo que
hace: recorre los caminos simbólicos del árbol (un testigo representativo por camino), ejecuta el
runtime con cada uno y evalúa el invariante sobre la salida JSON real.

- Si el runtime lo incumple → `invariant_violation`, con la entrada exacta y la salida completa.
- Si no lo incumple en ningún camino → `invariant_ok` con estado `no_violation_found` y la nota
  «no es una demostración». **El piloto no promete demostrar invariantes**: informa de que no ha
  encontrado violación en los caminos cubiertos. Probarlos de verdad exigiría análisis de
  intervalos sobre los términos de `dcalc` (posible, no implementado aquí).

## 6. Evidencia empírica

### 6.1 Fixtures (defectos inyectados, límites y controles negativos)

Todos los fixtures están en `tests/symbolic/fixtures/` y los cubre
`tests/symbolic/test_pilot_catala.py`, que compara el hallazgo **y** lo ejecuta en el runtime.

| Fixture | Defecto inyectado | Lo que devuelve el piloto |
| :--- | :--- | :--- |
| `conflict_siblings.catala_en.md` | dos excepciones hermanas con condiciones solapadas | `CONFLICT [reproduced]`, testigo `{"completed_age": 65, "disability_level": "AtLeast65"}` y conflicto del runtime |
| `gap_conditional.catala_en.md` | única regla condicionada | `GAP [reproduced]`, testigo `{"completed_age": 64}` y `no applicable rule…` |
| `unreachable_rules.catala_en.md` (`Shadowed`) | base tapada por una excepción incondicional | `UNREACHABLE [unsat]` sobre **la base** (línea 16), condición `false`; ningún `DEAD_LEVEL`, porque ese nodo sí se aplica |
| `unreachable_rules.catala_en.md` (`Impossible`) | condición insatisfacible `> 100 and < 50` | `UNREACHABLE [unsat]` y `DEAD_LEVEL [unsat]` de ese nodo |
| `clean_control.catala_en.md` | **ninguno**: hermanas disjuntas y base incondicional | **cero hallazgos** (control negativo contra falsos positivos) |
| `labeled_siblings_conflict.catala_en.md` | hermanas de etiquetas distintas solapadas | `CONFLICT [reproduced]`, testigo `{"completed_age": 60}` |
| `labeled_siblings_disjoint.catala_en.md` | **ninguno**: hermanas disjuntas | **cero hallazgos** |
| `branch_with_descendant.catala_en.md` | **ninguno**: descendiente y hermana del padre disjuntos | **cero hallazgos**; el runtime devuelve `4000.00` con `age = 70` |
| `descendant_vs_sibling.catala_en.md` | descendiente de una rama **que choca** con la hermana de su padre (hermanas disjuntas entre sí) | `CONFLICT [reproduced]`, testigo `{"completed_age": 17, "disability_level": "AtLeast65"}`; el agrupado por profundidad daba cero hallazgos |
| `multiple_roots.catala_en.md` | dos raíces independientes solapadas | `CONFLICT [reproduced]` (`age = 60`) y `GAP [reproduced]` (`age = 17`); con `age = 30` el runtime devuelve `1000.00` |
| `enum_match.catala_en.md` (`Enum_match`) | `match` sobre enumeración cerrada con una rama condicionada | `CONFLICT [reproduced]`, testigo `{"completed_age": 60, "level": "AtLeast65"}`, condición traducida a `level = AtLeast65 ⋁ (level = AtLeast33 ∧ completed_age ≥ 33)` |
| `enum_match.catala_en.md` (`Enum_match_optional`) | `match` sobre `optional` | `UNSUPPORTED [unknown]` con el motivo; `--strict` devuelve 1 |
| `struct_field.catala_en.md` (`Struct_field`) | condiciones sobre campos de una estructura | `CONFLICT [reproduced]`, testigo anidado `{"situation": {"special_category": true, "months_meeting_requirements": 12}}` |
| `struct_field.catala_en.md` (`Struct_field_limit`) | `number of` sobre una lista | `UNSUPPORTED [unknown]` con el motivo |
| `closed_enum_gap.catala_en.md` (`Closed_enum_gap`) | **ninguno**: las dos reglas cubren los dos únicos constructores | **cero hallazgos**: el hueco `filing_mode ≠ Individual ∧ ≠ Joint` es insatisfacible |
| `closed_enum_gap.catala_en.md` (`Open_enum_gap`) | enumeración de tres constructores con dos reglas | `GAP [reproduced]` con testigo `{"filing_mode": "SeparateDeclaration"}`, el constructor que falta (no «el primero de la lista») |
| `decimal_chain.catala_en.md` | **ninguno**: cuatro umbrales `decimal` disjuntos | **cero hallazgos** y las cuatro reglas se aplican en el runtime (`0.18 → 1/5`, `0.12 → 3/20`, `0.05 → 1/10`, `0.3 → 3/10`); regresión del representante de intervalos estrictos |
| `undefined_in_other_scope.catala_en.md` | interna declarada y nunca definida en uno de los dos `scope` | `UNDEFINED_VARIABLE [reproduced]` solo en `Undefined_here`; en `Defined_there`, cero hallazgos |
| `internal_conflict.catala_en.md` | conflicto que depende de una interna **dependiente** y realizable | `COMPILER_CONFLICT [proved_by_compiler]` y `CONFLICT [reproduced]` con `{"first_condition": true, "second_condition": true}` |
| `internal_hypothesis.catala_en.md` | conflicto simbólico sobre dos internas **mutuamente excluyentes** (`tenant ∧ ¬landlord`, `landlord ∧ ¬tenant`) | `CONFLICT [hypothesis]`: el testigo no es una entrada y el runtime no lo reproduce; ninguna de las cuatro entradas del control negativo levanta conflicto |
| `nested_unsupported.catala_en.md` | condición **mixta**: `flag and first_base + second_base <= $24,744.00` | `UNSUPPORTED [unknown]` con el motivo `suma de dos variables`; sin `conflict` ni `gap`. La parte fuera del fragmento va anidada detrás de un `and`, y antes no se contaba |
| `unsupported_condition.catala_en.md` | `exists … among …` sobre `list of money` | `UNSUPPORTED [unknown]`; `--strict` devuelve 1 |
| `invariants.catala_en.md` (`Flored`/`Unflored`) | suelo `Money.max of $0, …` / total negativo posible | `INVARIANT_OK [no_violation_found]` / `INVARIANT_VIOLATION [reproduced]` con `{"taxable_base": -1}` |
| `compiler_error.catala_en.md` | el módulo **no compila** | `COMPILER_ERROR [error]` con fichero y línea; código de salida 1 |

### 6.2 Código real de Quod

Barrido sobre los módulos de `src/` con el modelo de orden parcial y `--max-replays 1`
(medido en esta máquina, toolchain 1.3.2 del `devShell`):

| Métrica | Valor |
| :--- | ---: |
| `declaration scope` recorridos | 776 |
| `scope` sin hallazgos | 667 (666 con la nota de variables sin árbol por diseño) |
| `scope` con algún hallazgo | 109 |
| Hallazgos | 611 |
| Tiempo | 160,4 s (4 hilos, `--max-replays 1`; entre 143 y 160 s según la carga) |
| Errores de herramienta | 0 |
| Commit de esta medida | `c758d575` (el verificador medido) |

| Hallazgo | Estado | `guarantee` | Cuántos |
| :--- | :--- | :--- | ---: |
| `unsupported` | `unknown` | `limit` | 300 |
| `undefined_variable` | `reproduced` | `compiler_warning` | 274 |
| `conflict` | `reproduced` | `runtime_fact` | 36 (hoy 0: §6.3) |
| `conflict` | `hypothesis` | `hypothesis` | 1 |

Los 36 conflictos reproducidos son los de `ObjectiveEstimationLimits` de la entrega anterior (§10):
ni el modelo de orden parcial ni el decisor nuevo los cambian, porque son reales. Los 300
`unsupported` son el fragmento declarando lo que no decide (§4); con `--strict` fallan, es decir,
ninguno se disfraza de verde. Sobre `src/` **no hay ningún `unreachable` ni ningún `dead_level`**:
los 22 que publicaba `main` eran falsos (abajo). Los 274 `undefined_variable` son avisos del
compilador, uno por variable y `scope` que la declara (81 `scope`); en `main` el mismo aviso salía
en cada `scope` del fichero y sumaban 1.019 filas. Comprobado en tres módulos que la unión de los
avisos por `scope` es exactamente la lista del fichero (`IvaAgricultureScope` 8/8,
`IvaBaseModification` 25/25, `IvaAgricultureCompensation` 0/0).

Contraste con el modelo de profundidad de `main` (`d1a8107d`) sobre los mismos 776 `scope`:

| Hallazgo | `main` | Esta revisión |
| :--- | ---: | ---: |
| `conflict [reproduced]` | 36 | 36 |
| `conflict [symbolic]` / `[hypothesis]` | 1 | 1 (ahora `hypothesis`) |
| `dead_level [unsat]` | 11 | **0** |
| `unreachable [unsat]` | 11 | **0** |
| `undefined_variable [reproduced]` | 1.019 | 274 (filtrados por `scope`) |
| `unsupported [unknown]` | 299 | 300 |

Cambian 15 `scope`, y cada cambio tiene su motivo comprobado:

- **1 `scope`**, `FamilyUnitEligibility`: `conflict [symbolic]` → `conflict [hypothesis]` (§6.2
  arriba). El testigo no es una entrada y el runtime no lo reproduce; no bloquea.
- **8 `scope`**: desaparecen los 11 `dead_level` y 11 `unreachable` de `main`, que eran **falsos**.
  Los disparaba el decisor, no el modelo: con un extremo estricto en un dominio denso tomaba el
  propio extremo como testigo, no cumplía sus átomos y concluía `unsat`. `ResidentialLeaseReduction`
  (4 pares) es el caso grande; le siguen `AsturiasTaxLiability`,
  `CastileLaManchaRuralResidenceDeduction`, `CastileAndLeonLargeFamilyDeduction`,
  `CastileAndLeonMultipleBirthDeduction`, `LaRiojaTaxLiability`,
  `MurciaElectricVehiclePurchaseDeduction` y `MurciaRenewableEnergyInstallationDeduction` (1 par
  cada uno). Ninguna de esas reglas es inalcanzable: el runtime las aplica.
- **3 `scope`**: el `unsupported` desaparece porque la condición ya se traduce.
  `LargeFamilyDeduction` y `CataloniaBirthOrAdoptionDeduction` por acceso a campo y enumeración
  cerrada (§4); `IvaNonDeductibleExpenses` porque dos entradas de nombre largo que `dcalc` partía en
  dos líneas no llegaban a la interfaz (§2.2).
- **3 `scope`**: el `unsupported` **aparece** (4 hallazgos) porque la parte fuera del fragmento iba
  anidada detrás de un `and` y solo se miraba el nodo de arriba: `LgtPenaltyFailureToPay`
  (`infringement_class`), `IsdMadridRelationshipAssimilation` (`assimilated_group`,
  `effective_relationship_group`) e `IvaInvestmentGoodsRegularisationAmount`
  (`regularisation_period_of_liquidation`). Es lo contrario de un falso positivo: el estado es
  `unknown`, dice qué falta y solo hace fallar con `--strict`.

El barrido es de esta revisión, con el runner propio de la auditoría y el `devShell` de la máquina.
El runner de barrido del otro agente (`scripts/scan_symbolic.py` de
`audit-symbolic-batch-20-…`, que no se ha tocado) se ejecutó **contra este verificador** con sus
propios `--root`/`--verifier`: analiza por subproceso, así que lo que se comprueba es el contrato de
CLI y de JSON, no la API importable.

| Comprobación | Resultado |
| :--- | :--- |
| 6 `scope` con `--limit 6` | 6 `clean`, informe con `sha256` del verificador y código de salida **3** (cobertura incompleta, nunca verde) |
| `FamilyUnitEligibility` (`conflict [hypothesis]`) | el runner lo clasifica `unknown`; `hypothesis` no está en sus `SYMBOLIC_STATUSES` |
| `ObjectiveEstimationLimits` (36 `conflict [reproduced]`, antes de corregir `W1-07`) | clasificado `reproduced` |
| `unsupported_condition` (`unsupported [unknown]`) | clasificado `unknown` |

Es decir: el barrido del otro agente sigue funcionando sin cambios y **no** puede leer como verde
ninguno de los estados nuevos.

Contraste con el modelo de profundidad de `main` (`d1a8107d`) sobre una muestra de módulos, con la
misma máquina y el mismo compilador:

| Módulo::scope | Modelo de profundidad | Modelo de orden parcial |
| :--- | :--- | :--- |
| `lirpf/2026/joint_filing::FamilyUnitEligibility` | `conflict [symbolic]` | `conflict [hypothesis]` con las internas nombradas en la nota |
| `lirpf/2026/differential_deductions::LargeFamilyDeduction` | `unsupported [unknown]` en `special_category_increment` | sin hallazgo: `situation.special_category` ya entra en el fragmento |
| `lirpf/2026/business_objective_and_reductions::ObjectiveEstimationLimits` | 36 `conflict [reproduced]` | 36 `conflict [reproduced]` en la medición; hoy **0** tras corregir `W1-07` (§6.3) |
| `ccaa/2026/madrid/madrid_regional_gross_tax::MadridGeneralScale` | sin hallazgos | sin hallazgos, y una nota que dice que sus 4 entradas y sus 5 llamadas a sub-scopes no tienen árbol por diseño |

El caso del ticket —`FamilyUnitEligibility.family_unit_modality`— es el ejemplo canónico de la
diferencia entre **entrada libre** e **interna dependiente**: sus dos excepciones hermanas hablan
de `spouses_modality_available` y `parent_and_children_modality_available`, que el propio `scope`
define a partir de las entradas y que son mutuamente excluyentes
(`marital_bond ∧ ¬legally_separated` frente a `(legally_separated ∨ ¬marital_bond) ∧ …`). El
decisor encuentra el solape de las dos variables simbólicas; el runtime no puede realizarlo con
ninguna entrada, así que el piloto publica **`hypothesis`**, con las internas nombradas, y **no**
un conflicto. La entrega anterior lo publicaba como `symbolic` sin explicar por qué; ahora la nota
dice qué variables lo hacen inviable y `--strict` lo trata como no resuelto.

Ninguno de estos hallazgos se corrige desde una rama de auditoría: los conflictos de
`ObjectiveEstimationLimits` y el solape simbólico de `FamilyUnitEligibility` son defectos o
límites del modelo de `src/`, y se publican para que la Oleada 1 los decida.

### 6.3 Barrido final del motor (después de corregir `W1-07`)

La tabla de §6.2 es la del momento de esta revisión. Después de fusionar el ticket `W1-07` —causas
como disyunción y límites transitorios de 2026— y esta rama en `main` `969dcfdb`, el barrido completo
de los 776 `scope`, con el verificador de `main` y árbol limpio, da:

| Métrica | Valor |
| :--- | ---: |
| `declaration scope` recorridos | 776 (0 no analizados, 0 errores) |
| `scope` `clean` | 668 |
| `scope` `diagnosed` (solo avisos del compilador) | 81 |
| `scope` `unsupported` | 26 |
| `scope` `unknown` | 1 |
| `scope` `reproduced` | **0** |
| Hallazgos | 575: 274 `undefined_variable [diagnosed]`, 300 `unsupported [unknown]`, 1 `conflict [hypothesis]` |
| Tiempo | 274,0 s de pared con 2 workers |

El `conflict [hypothesis]` es el de `FamilyUnitEligibility.family_unit_modality` (§6.2): variables
internas sin entrada realizable, no un hecho. **No queda ningún conflicto reproducido en el motor.**
Las cifras del barrido, grupo a grupo y con su SHA, están en `docs/SYMBOLIC_SCAN.md` §10.

## 7. Garantías explícitas (y lo que no se promete)

Cada hallazgo lleva un campo `guarantee` en el informe JSON y una línea `garantía:` en el humano:

| Resultado | `guarantee` | Qué significa |
| :--- | :--- | :--- |
| `COMPILER_ERROR [error]` | `compiler_error` | **Hecho**: `catala typecheck` da ERROR en esa línea; el módulo no compila y no se analiza su IR. Bloqueante. |
| `COMPILER_CONFLICT [proved_by_compiler]` | `compiler_proof` | **Prueba del compilador**: dos definiciones con las mismas condiciones conflictúan siempre. |
| `CONFLICT [reproduced]` | `runtime_fact` | **Hecho**: el runtime levanta el conflicto con la entrada publicada. |
| `GAP [reproduced]` | `runtime_fact` | **Hecho**: el runtime contesta «no applicable rule…» con la entrada publicada. |
| `UNDEFINED_VARIABLE [diagnosed]` | `compiler_warning` | **Diagnóstico**, no hecho del runtime: `catala typecheck` avisa de que la variable está declarada y nunca definida en **ese** `scope`. No se contó como conflicto fiscal ni como `reproduced`; el runtime no se ejecuta para este hallazgo. |
| `UNREACHABLE [unsat]` / `DEAD_LEVEL [unsat]` | `fragment_proof` | **Prueba dentro del fragmento**: ninguna entrada del fragmento alcanza la regla. Fuera del fragmento sería `unknown`. |
| `INVARIANT_VIOLATION [reproduced]` | `runtime_fact` | **Hecho**: la salida real incumple el invariante con la entrada publicada. |
| `INVARIANT_OK [no_violation_found]` | `not_a_proof` | **No es una demostración**: no se encontró violación en los caminos cubiertos. |
| `CONFLICT [hypothesis]` / `GAP [hypothesis]` | `hypothesis` | **Hipótesis**: el testigo habla de variables internas **dependientes**, no es una entrada y el runtime no lo reprodujo. No bloquea; con `--strict` hace fallar la ejecución. |
| `CONFLICT [unknown]` / `GAP [unknown]` | `limit` | Fuera del fragmento decidible, o el runtime no permite atribuir el error al par. No bloquea; con `--strict` hace fallar. |
| `UNSUPPORTED [unknown]` | `limit` | Límite declarado (condición fuera del fragmento, árbol ausente o inesperado). No bloquea; con `--strict` hace fallar. |
| `mismatch` | `limit` | La predicción simbólica **no** la reprodujo el runtime y no había variables internas que lo explicaran: es un fallo del piloto o de su lectura del árbol, y se publica con la respuesta literal. |

Las **notas** (`notes` en el JSON, líneas `nota:` en el humano) no son hallazgos: dicen qué
variables no tienen árbol de prioridades **por diseño** (entradas y llamadas a sub-scopes) y
cuántas se analizaron. Un scope sin hallazgos y solo con notas sale con código 0 y `--strict` no
lo penaliza; un scope con una condición fuera del fragmento sí.

Lo que el piloto **no** hace ni promete:

- no demuestra que una variable esté siempre definida fuera del fragmento, ni que un invariante se
  cumpla siempre;
- no razona sobre valores (`total ≥ 0` se comprueba, no se demuestra) ni sobre agregados
  (`Decimal.sum of`, `number of`);
- no prueba la insatisfacibilidad de comparaciones entre dos variables (sin testigo, `unknown`);
- no es exhaustivo: analiza los `scope` que se le piden, no el repositorio entero, y no sustituye a
  `tests/fuzzing/` (10.000 ejemplos por test) ni a `clerk test`;
- no genera código ni toca `src/`, `clerk.toml` ni la configuración de Nix.

## 7 bis. Cómo se decide que el runtime **demuestra ese par**

Un `conflict between multiple valid consequences` dice que hay un conflicto en el `scope`, no cuál.
El pie del piloto es la atribución, y el `reproduced` de un par exige las tres cosas:

1. **La entrada del testigo** se construye desde los valores concretos del decisor; si habla de
   variables internas dependientes, es una hipótesis hasta que el runtime la reproduce.
2. **La causa**: el runtime tiene que levantar el mismo tipo de error (`conflict` para un conflicto,
   `no applicable rule…` para un hueco). Cualquier otro error deja el hallazgo en `unknown` con la
   salida literal.
3. **Las reglas**: `catala interpret` señala la línea de la **consecuencia** de una de las reglas que
   chocan, así que el informe publica el tramo de cada regla (desde su `label` hasta donde empieza la
   siguiente) y exige que la posición del runtime caiga dentro de uno de los dos tramos. Antes se
   aceptaba cualquier conflicto del `scope`: un error en otras reglas —o en otra variable— «probaba»
   el par. Hoy eso es `mismatch`, con la posición que el runtime publicó en la nota.

Cuando el runtime no publica posiciones, la causa está confirmada pero la atribución no se
demuestra: el hallazgo queda en `unknown`, no en `reproduced`.

## 8. Uso

```bash
# un scope
LD_LIBRARY_PATH= nix develop --command python3 scripts/verify_symbolic.py \
    --scope MadridGrossTax src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md

# solo algunas variables, informe JSON (con `summary`, `notes` y `guarantee` por hallazgo)
… python3 scripts/verify_symbolic.py --scope MadridGrossTax \
    --variables regional_gross_tax,minimum_in_general_base --json \
    src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md

# invariante sobre una salida
… python3 scripts/verify_symbolic.py --scope Flored --invariant 'Flored: total >= $0' \
    tests/symbolic/fixtures/invariants.catala_en.md

# tests del piloto (151: 103 sin Catala, 48 de integración con el runtime)
# los de integración necesitan el `devShell` y `clerk start` hecho en el checkout (_build/libcatala)
LD_LIBRARY_PATH= nix develop --command python3 -m unittest discover -s tests/symbolic -p 'test_*.py'
python3 -m unittest discover -s tests/symbolic -p 'test_*.py'   # sin Catala: los de integración se saltan
```

Códigos de salida: `0` sin hallazgos, `1` con hallazgos bloqueantes (o, con `--strict`, con
cualquier `unknown`, `mismatch`, `hypothesis`, `diagnosed` o `error`), `2` error de herramienta o
de uso. «Bloqueante» son solo las garantías `runtime_fact`, `fragment_proof`, `compiler_proof`,
`compiler_error` y `compiler_warning`: un `limit` o una `hypothesis` no bloquean, que es lo que dice
la tabla del §7 y lo que el código hacía mal.
Medidos en esta máquina, uno por caso:

| Caso | Sin `--strict` | Con `--strict` |
| :--- | ---: | ---: |
| `clean_control.catala_en.md` (cero hallazgos) | 0 | 0 |
| `conflict_siblings.catala_en.md` | 1 | 1 |
| `unsupported_condition.catala_en.md` | 0 | 1 |
| `nested_unsupported.catala_en.md` | 0 | 1 |
| `internal_hypothesis.catala_en.md` | 0 | 1 |
| `compiler_error.catala_en.md` | 1 | 1 |
| `--scope` inexistente | 2 | 2 |
| fichero inexistente | 2 | 2 |

Opciones: `--variables`, `--invariant`, `--max-replays`, `--json`, `--strict`, `--catala`,
`--include-dir` (por defecto, todos los directorios de `src/` con módulos, que es lo que
`clerk.toml` declara como `include_dirs`).

API importable (la usa el barrido de otro agente): `CatalaToolchain`, `default_include_dirs`,
`analyze_scope(toolchain, path, scope, variables, invariants, max_replays, notes=None)`,
`flatten_levels`, `attach_conditions`, `analyze_levels`, `Finding`, `Level`, `Rule`,
`findings_to_json`, `findings_summary`, `render_human`, `BLOCKING_KINDS`, `guarantee_of`,
`blocking_findings`, `unresolved_findings`, `EXIT_OK`, `EXIT_FINDINGS`, `EXIT_TOOL_ERROR`. Los
hallazgos conservan `kind`/`status`/`condition`/`labels`/`positions`/`witness`/`runtime`/`detail`/
`note` y añaden `guarantee`; los estados nuevos (`hypothesis`) no se suman a los verdes.

## 9. Por dónde seguiría (sin prometer nada)

1. **Decisor lineal** para las tres construcciones que quedan fuera y que sí aparecen en `src/`:
   suma de dos variables (`a + b <= $K`), `Decimal.sum of` y `number of`. Las dos últimas exigen
   modelar agregados, no solo condiciones.
2. **Prueba de invariantes de valor** con intervalos sobre los términos de `dcalc` (`+ - * min max
   if`), que convertiría `no_violation_found` en una prueba parcial. Requiere analizar el término
   de valor de cada variable, no solo su árbol de prioridades.
3. **Cierre del hueco de las internas dependientes**: con el IR de `dcalc` se podría intentar
   sustituir una interna por su definición cuando tiene una sola regla incondicional; hoy el
   árbol de excepciones no trae el cuerpo y por eso esos testigos se quedan en `hypothesis`.
4. **Un SMT de verdad** si algún día entra en el cierre de Nix (hoy no hay `z3` ni `cvc5`): el
   decisor de este fichero podría sustituirse por una traducción de las mismas fórmulas, sin
   cambiar ni el modelo ni los hallazgos.

## 10. Histórico: entrega anterior (`audit/symbolic-20261214`)

Resultados medidos con el modelo de **niveles por profundidad** y publicados en el commit
`17bbb040` (integrado en `main` como `1c9051f6`). Se conservan como referencia; las cifras de §6
son las de esta revisión.

| Pieza | Estado en `17bbb040` |
| :--- | :--- |
| Tests | 78 (59 sin Catala, 19 de integración) |
| Modelo del árbol | niveles por profundidad; varias raíces = `unknown` |
| Fragmento | booleanos, una variable contra constante, comparaciones entre dos variables por testigo |
| Estados publicados | `reproduced`, `symbolic`, `mismatch`, `unknown`, `unsat`, `proved_by_compiler` |

Barrido de la entrega anterior (7 módulos de `lirpf_2026`, todas sus `declaration scope`, con el
compilador ya arrancado):

| Métrica | Valor |
| :--- | :--- |
| `declaration scope` recorridos | 19 |
| Hallazgos | 37: 36 `conflict [reproduced]` y 1 `conflict [symbolic]` |
| Tiempo | 24,9 s |

Los 36 conflictos reproducidos son de `ObjectiveEstimationLimits.objective_estimation_applies`
(`src/lirpf/2026/business_objective_and_reductions.catala_en.md`, nueve excepciones hermanas de
etiquetas distintas entre las líneas 222 y 274): dos motivos de exclusión simultáneos —por ejemplo
`prior_year_purchases_volume > $150,000.00` y `prior_year_agricultural_gross_income > $250,000.00`—
hacen que `catala interpret` aborte con `conflict between multiple valid consequences` (código
123). Es un defecto preexistente en `main`, no del piloto, y esta revisión lo sigue publicando
igual (36 `conflict [reproduced]`, contraste de §6.2). La corrección de la regla (una sola
condición disyuntiva, o una cadena con prioridad explícita) queda fuera de una rama de auditoría:
es una regla de la Oleada 1.

El único `conflict [symbolic]` de entonces era `FamilyUnitEligibility.family_unit_modality`; hoy es
`conflict [hypothesis]` con la explicación de por qué el testigo es inviable (§6.2).
