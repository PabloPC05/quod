# Verificación simbólica sobre el IR de Catala 1.3.2 (piloto `scripts/verify_symbolic.py`)

Documento del piloto pedido en la auditoría `audit/symbolic-20261214`: **detectar conflictos,
reglas inalcanzables, huecos e invariantes directamente sobre Catala o su IR**, sin una segunda
formalización de la ley y sin Lean. Todo lo que sigue está comprobado contra el binario
`catala` 1.3.2 del `devShell` de este repositorio; nada viene de memoria ni de la documentación
de otra versión.

Resumen de la entrega:

| Pieza | Ruta |
| :--- | :--- |
| Piloto | `scripts/verify_symbolic.py` |
| Tests (78: 59 sin Catala, 19 de integración) | `tests/symbolic/test_conditions.py`, `tests/symbolic/test_analysis.py`, `tests/symbolic/test_pilot_catala.py` |
| Fixtures con defectos inyectados | `tests/symbolic/fixtures/*.catala_en.md` |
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
el piloto, y lo que no alcanza se publica como `unknown`, nunca como verde.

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

Tres cosas que esto aporta y que el código fuente no da hechas: la **etiqueta** de cada nivel de
prioridad, la **posición** de cada regla y el **texto literal de su `under condition`**
(`condition_text`). `-v` es obligatorio (una invocación por variable). El `condition_text` no es
el texto fuente: es el que imprime el compilador, con `&&`, `||` y `≥` — el analizador los acepta.

### 2.2 `catala dcalc -s <Scope>` — el IR de bloques por defecto

```bash
catala dcalc -W -I src/… -s <Scope> <fichero>
```

Empieza por las declaraciones de tipo (`type X_in = { … }`) y sigue con
`let get … : TIPO = … in` (entradas) y `let set … : TIPO = … in` (internas y salidas). El piloto
solo lee esa cabecera —nombres y tipos— porque es lo que fija el dominio de cada variable en el
decisor. El tipo puede partirse en dos líneas (`: money =` al final de una), detalle que ya está
contemplado.

### 2.3 `catala json-schema -s <Scope>` — la forma exacta del JSON de entrada

```bash
catala json-schema -W -I src/… -s <Scope> <fichero>
```

Publica las dos mitades (entrada y salida) con las codificaciones que acepta el runtime, que es
lo que permite fabricar testigos válidos sin adivinar: `money` es un `oneOf` de entero (céntimos),
número y cadena; `integer` entero o cadena; `date` `"YYYY-MM-DD"` o `{year,month,day}`; las
enumeraciones son cadenas con la lista cerrada de constructores; `optional` es `"Absent"` o
`{"Present": …}`; las listas son arrays.

### 2.4 `catala interpret --input=… --message-format=gnu` — el oráculo

```bash
catala interpret -W -s <Scope> --input='{"a":true,"b":true,"n":5}' -F json <fichero>
```

Con `--message-format=gnu` los diagnósticos salen en una línea, que es lo que el piloto clasifica:

| Situación | Línea que emite el runtime |
| :--- | :--- |
| conflicto | `…: [ERROR] During evaluation: conflict between multiple valid consequences for assigning the same variable.` |
| hueco | `…: [ERROR] During evaluation: no applicable rule to define this variable in this situation.` |
| éxito | `{"x":"2","y":"10",…}` (con `-F json`) |

Un hallazgo solo se publica como `reproduced` si el runtime contesta lo que la condición predecía.
Si contesta otra cosa, el hallazgo se marca `mismatch` con la respuesta literal: el piloto no
puede mentir sobre sí mismo.

### 2.5 `catala typecheck --message-format=gnu` — lo que el compilador ya ve

Dos diagnósticos estáticos del compilador se recogen tal cual, en lugar de reimplementarlos:

- `…: [WARNING] In scope "S", the variable "x" is declared but never defined; did you forget
  something?` → hallazgo `undefined_variable` (hueco) con fichero y línea.
- `…: [WARNING] Multiple conflicting definitions: these have the same conditions and will always
  trigger a conflict at runtime.` → hallazgo `compiler_conflict`, prueba del propio compilador de
  que hay conflicto seguro. Es un **WARNING**, no un ERROR: no bloquea `clerk typecheck`, y por eso
  conviene verlo.

Lo que el compilador **no** hace: no compara condiciones *distintas* que se solapan (`age >= 65`
frente a `disability_level = AtLeast65`), que es el hueco que cubre el decisor de §4.

## 3. Modelo de análisis

Para una variable, los nodos del árbol de prioridades se agrupan en **niveles por profundidad**:
un nodo de profundidad *i* tiene más prioridad que uno de profundidad *i-1* y **todos los nodos
de la misma profundidad comparten prioridad**, sean del `label` que sean. El modelo sale de tres
comprobaciones hechas con el binario, no de la documentación:

| Comprobación | Entrada | Resultado del runtime |
| :--- | :--- | :--- |
| dos hermanas de **etiquetas distintas** con las dos condiciones ciertas | `labeled_siblings_conflict.catala_en.md`, `completed_age = 60` | `conflict between multiple valid consequences` (código 123) |
| la condición del padre **no** hace falta para que la hija se aplique | base `age >= 100`, excepción `age < 18`, `age = 10` | devuelve la excepción (`2000.00`) |
| ninguna regla se cumple | base `age >= 100`, excepción `age < 18`, `age = 50` | `no applicable rule to define this variable` |

La primera fila es la que obliga a agrupar por profundidad: un recorrido en post-orden devuelve
una **cadena total**, coloca una hermana por encima de la otra y, con ello, se come el conflicto
real entre ellas y puede llamar inalcanzable a una regla viva. La rama
`audit/integration-review-20261214` corrigió ese aplanado.

Con `F_i = ⋁_{r ∈ nivel i} c_r` («alguna regla del nivel *i* se cumple»):

- **conflicto** en el nivel *i*: `⋀_{j>i} ¬F_j ∧ ⋁_{r<s} (c_r ∧ c_s)`.
- **hueco**: `⋀_i ¬F_i`.
- **nivel muerto**: `⋀_{j>i} ¬F_j ∧ F_i` insatisfacible.
- **regla inalcanzable**: `⋀_{j>i} ¬F_j ∧ c_r` insatisfacible (la regla no puede llegar a
  aplicarse: o su condición es imposible, o un nivel superior la tapa siempre).
  Que una regla no pueda ser la **única** que se cumpla es un conflicto con su hermana y se
  informa como tal, no como inalcanzable.

Cada fórmula se decide con el decisor de §4 y, si sale satisfacible, se construye el testigo
concreto (JSON de entrada) y se ejecuta en el runtime.

## 4. El fragmento decidible (y lo que queda fuera)

**Dentro**, con decisión exacta:

- combinaciones booleanas `and`/`or`/`not` (y `&&`, `||`, `!`);
- átomos de **una sola variable** contra una constante: `=`, `!=`, `<`, `<=`, `>`, `>=`;
- dominios: `boolean` (dos valores), entero, `money` (céntimos), `decimal` (racional exacto),
  `date` (ordinal) y enumeraciones por nombre de constructor.

Técnica: forma normal disyuntiva con tope (`MAX_DNF_CLAUSES = 512`) y, por conjunción,
resolución por variable (intervalo + puntos excluidos + valor fijado), con comprobación final del
testigo evaluando **todos** los átomos. Un `sat` es siempre un testigo verificado; un `unsat` por
intervalo vacío es una prueba; lo demás es `unknown`. Para comparaciones entre dos variables
(`a < b`) se usa propagación de cotas y búsqueda de testigo sobre la rejilla de constantes: si no
aparece testigo, `unknown` (nunca `unsat` sin prueba).

**Fuera**, marcado `unknown` y contado en el informe:

- `match … with`, `exists … among … such that`, `for all … we have`;
- acceso a campos de una estructura (`situation.special_category`);
- aritmética dentro de una condición (`a - b < c`), llamadas a funciones (`is_Present (find …)`);
- variables de tipo `list of …` u `optional of …` (dominio `complex`);
- variables de un tipo que no aparece ni en `dcalc` ni en el esquema.

## 5. Invariantes

`--invariant "Scope: condición"` (repetible) comprueba una condición sobre las **salidas**. Lo que
hace: recorre los caminos simbólicos del árbol (un testigo representativo por camino), ejecuta el
runtime con cada uno y evalúa el invariante sobre la salida JSON real.

- Si el runtime lo incumple → `invariant_violation`, con la entrada exacta y la salida completa.
- Si no lo incumple en ningún camino → `invariant_ok` con estado `no_violation_found` y la nota
  «no es una demostración». **El piloto no promete demostrar invariantes**: informa de que no ha
  encontrado violación en los caminos cubiertos. Probar invariantes de valor exigiría análisis de
  intervalos sobre los términos de `dcalc` (posible, no implementado aquí).

## 6. Evidencia empírica

### 6.1 Fixtures (defectos inyectados, tests negativos y control positivo)

Todos los fixtures están en `tests/symbolic/fixtures/` y los cubre
`tests/symbolic/test_pilot_catala.py`.

| Fixture | Defecto inyectado | Lo que devuelve el piloto |
| :--- | :--- | :--- |
| `conflict_siblings.catala_en.md` | dos excepciones hermanas con condiciones que se solapan | `CONFLICT [reproduced]` con condición `(completed_age >= 65) and (disability_level = AtLeast65)`, testigo `{"completed_age": 65, "disability_level": "AtLeast65"}` y el conflicto levantado por el runtime |
| `gap_conditional.catala_en.md` | única regla condicionada | `GAP [reproduced]` con condición `not (completed_age >= 65)`, testigo `{"completed_age": 64}` y `no applicable rule…` del runtime |
| `unreachable_rules.catala_en.md` (`Shadowed`) | base tapada por una excepción incondicional | `UNREACHABLE [unsat]` y `DEAD_LEVEL [unsat]`, condición `false` |
| `unreachable_rules.catala_en.md` (`Impossible`) | condición insatisfacible `> 100 and < 50` | `UNREACHABLE [unsat]` con esa condición |
| `clean_control.catala_en.md` | **ninguno**: hermanas disjuntas y base incondicional | **cero hallazgos** (control negativo contra falsos positivos) |
| `unsupported_condition.catala_en.md` | `exists … among …` sobre `list of money` | `UNSUPPORTED [unknown]`; `--strict` devuelve 1 |
| `invariants.catala_en.md` (`Flored`) | ninguno: suelo `Money.max of $0, …` | `INVARIANT_OK [no_violation_found]` |
| `invariants.catala_en.md` (`Unflored`) | `total` puede ser negativo | `INVARIANT_VIOLATION [reproduced]` con `{"taxable_base": -1}` y `{"total": "-1.00"}` del runtime |
| `labeled_siblings_conflict.catala_en.md` | dos excepciones hermanas de **etiquetas distintas** con condiciones solapadas | `CONFLICT [reproduced]` con etiquetas `over_50_rule`/`over_60_rule`, testigo `{"completed_age": 60}` y el `conflict between multiple valid consequences` del runtime |
| `labeled_siblings_disjoint.catala_en.md` | **ninguno**: hermanas de etiquetas distintas y disjuntas que no cubren el dominio | **cero hallazgos** |
| `branch_with_descendant.catala_en.md` | **ninguno**: descendiente (`senior`) bajo una rama y hermana de la rama (`minor_disabled`) | **cero hallazgos** (con el aplanado anterior, el descendiente tapaba a la hermana) |
| `internal_conflict.catala_en.md` | el conflicto depende de una variable **interna** | `COMPILER_CONFLICT [proved_by_compiler]` (aviso del typecheck) y `CONFLICT [reproduced]` con el testigo `{"first_condition": true, "second_condition": true}` encontrado ejecutando el runtime |

### 6.2 Código real de Quod

Barrido propio, medido en esta máquina con el modelo corregido (7 módulos de `lirpf_2026`, todas
sus `declaration scope`):

```bash
LD_LIBRARY_PATH= nix develop --command python3 -c "
import re, sys; from pathlib import Path
sys.path.insert(0, 'scripts'); import verify_symbolic as vs
root = Path('.').resolve(); tc = vs.CatalaToolchain(workdir=root)
for rel in ['src/lirpf/2026/business_objective_and_reductions.catala_en.md']:
    source = (root/rel).read_text()
    for scope in sorted(set(re.findall(r'^scope ([A-Za-z_]\w*):', source, re.M))):
        for f in vs.analyze_scope(tc, root/rel, scope, None, [], 3):
            print(f.kind, f.status, f.scope, f.variable, f.condition.render() if f.condition else '')
"
```

| Métrica | Valor |
| :--- | :--- |
| `declaration scope` recorridos | 19 |
| Hallazgos | **37**: 36 `conflict [reproduced]` y 1 `conflict [symbolic]` |
| Tiempo | 24,9 s (una invocación del compilador por variable) |

Los 36 conflictos reproducidos salen todos de la misma variable, `ObjectiveEstimationLimits.
objective_estimation_applies` (`src/lirpf/2026/business_objective_and_reductions.catala_en.md`,
nueve excepciones hermanas de etiquetas distintas entre las líneas 222 y 274). **Es un defecto
real y preexistente en `main`**, no del piloto: dos motivos de exclusión simultáneos —por ejemplo
`prior_year_purchases_volume > $150,000.00` y `prior_year_agricultural_gross_income > $250,000.00`—
hacen que `catala interpret` aborte con `conflict between multiple valid consequences` (código
123, reproducido a mano). Con el aplanado anterior el piloto no podía verlo porque ordenaba las
nueve hermanas en una cadena. La corrección de la regla (una sola condición disyuntiva, o una
cadena con prioridad explícita) queda fuera de esta tanda: es una regla de la Oleada 1 y no se
toca desde una rama de auditoría.

El único `conflict [symbolic]` es el de `FamilyUnitEligibility.family_unit_modality`: las dos
condiciones hablan de variables **internas** (`spouses_modality_available` y
`parent_and_children_modality_available`) que el decisor trata como independientes, así que el
testigo simbólico no es realizable. Se informa `symbolic`/`not_reproduced`, nunca `reproduced`.

Esto **no** demuestra que el resto del repositorio esté libre de conflictos: demuestra que el
modelo corregido encuentra en la muestra los que el aplanado ocultaba. La cobertura completa
exigiría ejecutarlo sobre los ~500 módulos (≈1,7 s por scope con el compilador ya arrancado).

## 7. Garantías explícitas (y lo que no se promete)

| Resultado | Qué significa |
| :--- | :--- |
| `COMPILER_CONFLICT [proved_by_compiler]` | **Prueba del compilador**: `catala typecheck` avisa de que dos definiciones con las mismas condiciones conflictúan siempre. |
| `CONFLICT [reproduced]` | **Hecho**: el runtime levanta el conflicto con la entrada publicada. |
| `GAP [reproduced]` | **Hecho**: el runtime contesta «no applicable rule…» con la entrada publicada. |
| `UNREACHABLE [unsat]` / `DEAD_LEVEL [unsat]` | **Prueba dentro del fragmento**: ninguna entrada del fragmento alcanza la regla. Fuera del fragmento sería `unknown`. |
| `INVARIANT_VIOLATION [reproduced]` | **Hecho**: la salida real del runtime incumple el invariante con la entrada publicada. |
| `INVARIANT_OK [no_violation_found]` | **No es una demostración**: no se encontró violación en los caminos cubiertos. |
| `UNSUPPORTED` / `unknown` | Límite declarado. Nunca cuenta como verde; con `--strict` hace fallar la ejecución. |
| `mismatch` | La predicción simbólica no la reprodujo el runtime. Es un fallo del piloto o de su lectura del árbol, y se publica con la respuesta literal. |

Lo que el piloto **no** hace: no demuestra que una variable esté siempre definida fuera del
fragmento, no razona sobre valores (`total ≥ 0` se comprueba, no se demuestra), no sustituye a
`tests/fuzzing/` (que sigue siendo la red de 10.000 ejemplos por test) y no genera código ni toca
`src/`, `clerk.toml` ni la configuración de Nix.

## 8. Uso

```bash
# un scope
LD_LIBRARY_PATH= nix develop --command python3 scripts/verify_symbolic.py \
    --scope MadridGrossTax src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md

# solo algunas variables, informe JSON
… python3 scripts/verify_symbolic.py --scope MadridGrossTax \
    --variables regional_gross_tax,minimum_in_general_base --json \
    src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md

# invariante sobre una salida
… python3 scripts/verify_symbolic.py --scope Flored --invariant 'Flored: total >= $0' \
    tests/symbolic/fixtures/invariants.catala_en.md

# tests del piloto (59 sin Catala, 19 de integración con el runtime)
# los de integración necesitan `clerk start` hecho en el checkout (_build/libcatala)
LD_LIBRARY_PATH= nix develop --command python3 -m pytest tests/symbolic -q
python3 -m unittest discover -s tests/symbolic        # sin Catala: los de integración se saltan
```

Códigos de salida: `0` sin hallazgos, `1` con hallazgos (o con `unknown` si se pasa `--strict`),
`2` error de herramienta o de uso.

Opciones: `--variables`, `--invariant`, `--max-replays`, `--json`, `--strict`, `--catala`,
`--include-dir` (por defecto, todos los directorios de `src/` con módulos, que es lo que
`clerk.toml` declara como `include_dirs`).

## 9. Por dónde seguiría (sin prometer nada)

1. **Ampliar el fragmento** con `match … with` (enumeraciones cerradas) y acceso a campos de
   estructuras de una sola variable: cubriría 3 de las 4 condiciones fuera de fragmento medidas.
   La cuarta (una resta dentro de una comparación) pide aritmética de dos variables con cotas.
2. **Prueba de invariantes de valor** con intervalos sobre los términos de `dcalc` (`+ - * min
   max if`), que convertiría `no_violation_found` en una prueba parcial. Requiere analizar el
   término de valor de cada variable, no solo su árbol de prioridades.
3. **Barrido completo de `src/`** con caché por (fichero, variable) y salida JSON agregada, para
   una foto estructural del repositorio por oleada.
4. **Un SMT de verdad** si algún día entra en el cierre de Nix (hoy no hay `z3` ni `cvc5`): el
   decisor de este fichero podría sustituirse por una traducción de las mismas fórmulas, sin
   cambiar ni el modelo ni los hallazgos.
