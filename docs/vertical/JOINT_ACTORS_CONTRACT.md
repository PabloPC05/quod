# Contrato congelado — ejecución conjunta por actor y ejercicio (WORK-G)

*Especificación de `engine/vertical_joint_actors.py`. No es asesoramiento ni un informe fiscal: fija
qué publica la ejecución, con qué nombre y con qué estado, para que el Oracle ciego calcule sus
esperados sin leer la implementación.*

- Base: `main` `6a076f2ffcbe2ed5121dc0840d36d3fdd8596275`.
- Rama de la ejecución: `pazos/cont-joint-actores-20261216`.
- Rol que congela: Integrador. El Oracle lee **este** fichero y `docs/COVERAGE.md`, nunca
  `engine/vertical_joint_actors.py` ni sus esperados.

## 1. Qué compara la ejecución

La **misma operación** —retribución real del trabajo más donación genuina y separable del
ascendiente— declarada en los dos ejercicios del horizonte, y publicada **por actor y ejercicio**:
persona física (`socio_a`), sociedad (`sociedad_x`) y donante (`donante_d`). El eje de comparación es
`(actor, ejercicio)`, no una alternativa contra otra: no hay dos opciones del mismo hecho y por eso
no hay nada que ordenar.

Los hechos son sintéticos y genéricos. Ni un dato de personas reales, ni de Pablo, ni de Pazos.

## 2. Constantes congeladas

| Constante | Valor | Por qué |
| :--- | :--- | :--- |
| `EXERCISES` | `(2026, 2027)` | los dos ejercicios del horizonte, en orden y sin reordenar |
| `BASE_EXERCISE` | `2026` | ejercicio de descuento: el primero del horizonte |
| `DISCOUNT_RATE` | `Fraction(6, 100)` | supuesto **declarado** del perfil sintético; no es una norma ni un tipo del BOE |
| `DISCOUNT_TIMING` | `"flujo al cierre del ejercicio"` | momento del flujo para descontar |
| `CHAIN_ORDER` | `("impuesto_sociedades", "irpf_estatal", "irpf_autonomico", "isd")` | orden de la cadena; ninguna tabla se ordena alfabéticamente |
| `MODELLED_EXERCISES` | derivado de `sources/MANIFEST.json` (`tax_year` de las normas) ∩ `EXERCISES`; hoy `(2026,)` | si no hay instantánea normativa del ejercicio, no se calcula con la de otro |
| `JOINT_PERIMETER` | `socio_a → (irpf_estatal, irpf_autonomico, isd)`; `sociedad_x → (impuesto_sociedades,)`; `donante_d → (isd,)` | el perímetro se publica entero: un par omitido no es «no hay impuesto» |

Actores: `socio_a` (`persona_fisica`, residencia `GA`), `sociedad_x` (`sociedad`, domicilio
`comun`), `donante_d` (`persona_fisica`, ascendiente del socio, residencia `GA`).

## 3. Caja declarada (hecho, no carga)

Por actor y **en cada ejercicio del horizonte**, los mismos importes porque es la misma operación:

| Actor | Ejercicio | Concepto | Céntimos | Signo |
| :--- | :---: | :--- | ---: | :--- |
| `socio_a` | 2026 y 2027 | `salario_bruto` | 4000000 | entra |
| `sociedad_x` | 2026 y 2027 | `salario_y_cotizacion` | 4200000 | sale |
| `donante_d` | 2026 y 2027 | `donacion_entregada` | 4000000 | sale |

`CashPosition.net_cents()` es la suma con signo de los flujos declarados de un `(actor, ejercicio)`.
La caja **no** incluye ninguna cuota: las cuotas son la otra serie (carga). Ninguna caja se suma a
ninguna carga, y ninguna carga se resta de una caja.

## 4. NVP declarada

Para una serie `x` con un valor por ejercicio del horizonte:

```
NVP(x) = Σ_{e ∈ EXERCISES} x_e / (1 + DISCOUNT_RATE)^(e - BASE_EXERCISE)
```

- aritmética exacta (`fractions.Fraction`), **un solo redondeo** al final, a céntimos, mitad hacia
  arriba;
- `DISCOUNT_RATE` es un supuesto del perfil, escrito en el informe: no se toma de ninguna norma;
- `NVP(caja)` es `determined` si y solo si la caja de **todos** los ejercicios del horizonte está
  declarada;
- `NVP(carga)` es `determined` si y solo si **todas** las cuotas del horizonte están `determined`;
  hoy no lo está y se publica `unavailable` con los ejercicios que faltan;
- una serie incompleta **nunca** produce un número: no se descuenta un hueco como si fuera cero.

El contrato **no** publica los importes de `NVP(caja)`: los deriva el Oracle de §3 y §4 y los
compara después con la ejecución. Un esperado copiado del registro no es un esperado.

## 5. Estados y sus reglas mecánicas

| Estado | Cuándo | ¿Lleva importe? |
| :--- | :--- | :--- |
| `determined` | lo calcula un *scope* catalán ejecutado, o es un hecho declarado | sí |
| `unavailable` | falta la instantánea normativa del ejercicio, un módulo o un hecho | no, y lleva motivo |
| `not_applicable` | el impuesto no existe en el perímetro de estos hechos | no, y lleva el hecho que lo excluye |

Reglas que la ejecución hace cumplir (y que el Oracle puede comprobar sin ver el código):

1. **Sin instantánea, ni `determined` ni `not_applicable`.** Un término de un ejercicio que no está
   en `MODELLED_EXERCISES` es `unavailable`, con `blocked_by` que nombra la instantánea
   (`sources/MANIFEST.json`) y el hueco (`G-04`). No se ejecuta la cadena de 2026 como si fuera la
   de 2027, ni se copia la cifra de 2026 al ejercicio siguiente.
2. **El donante de una donación de dinero no es contribuyente del ISD** (el sujeto pasivo es el
   adquirente, art. 5.b ISD) y la donación de dinero no le genera ganancia patrimonial. En el
   ejercicio modelado su término `isd` es `not_applicable`, sin importe, con ese hecho y ese motivo.
3. **Una ausencia no es un cero.** Ningún término `unavailable` ni `not_applicable` lleva importe; el
   importe `0` solo aparece como `determined` acreditado.
4. **`subtotal` ≠ `total`.** `subtotal_cents` suma solo los términos `determined` del actor en el
   ejercicio. `total_cents` es `None` mientras el perímetro no esté cerrado o quede un término sin
   cifra, y `blockers` dice por qué. La ejecución declara el perímetro `partial` con sus piezas de
   fuera, así que **hoy ningún total se publica**.
5. **Sin orden y sin `Recommendation`.** `ordering_allowed` es `False` siempre: la ejecución compara
   la misma operación en dos ejercicios y no dos opciones del mismo hecho. No existe ninguna clave
   `recommendation` en la salida.
6. **La cadena no se reordena.** Los términos de cada actor se publican en `CHAIN_ORDER`; ni las
   tablas ni el JSON se ordenan alfabéticamente por nombre de impuesto.

## 6. Delta contra el baseline real de `main`

Baseline = `engine/vertical_joint_smoke.py` de `main` (alternativas A «retribución real del trabajo»
y B «donación genuina»), ejecutado **sin modificar**: la prueba de que es el de `main` es que su
`git hash-object` es igual a `git rev-parse main:engine/vertical_joint_smoke.py` y que
`git diff --name-only main -- engine/` solo nombra el módulo nuevo de esta rama.

Mapa declarado de comparación, por impuesto (qué alternativa del baseline tiene el hecho
comparable):

| Impuesto | Alternativa del baseline | Por qué |
| :--- | :--- | :--- |
| `irpf_estatal`, `irpf_autonomico` | `A` | la renta del socio es la retribución del trabajo; la donación no es renta del IRPF |
| `impuesto_sociedades` | `A` | los hechos del IS son los de A: el resultado contable ya lleva el salario como gasto |
| `isd` | `B` | el hecho del ISD es la donación genuina |

`BaselineDelta.delta_cents = joint − baseline`; es `None` si falta un lado y el estado es
`unavailable` con el motivo. Casos esperados:

- los términos de 2026 del socio, la sociedad y el ISD **coinciden** con su alternativa de
  referencia: Δ = 0;
- `donante_d` no existe como actor en el baseline: Δ `unavailable` («el baseline no publica al
  donante como actor»), no Δ = 0;
- el ejercicio 2027 no existe en el baseline: Δ `unavailable` («el baseline no publica 2027»).

## 7. Interfaz congelada

```python
import vertical_joint_actors as joint

j = joint.build()            # -> JointActors
joint.render_markdown(j)     # -> str (Markdown del registro)
joint.main(["run"])          # JSON por stdout
joint.main(["doc", "--write"])  # regenera docs/vertical/JOINT_ACTORS.md

joint.EXERCISES, joint.BASE_EXERCISE, joint.DISCOUNT_RATE, joint.DISCOUNT_TIMING,
joint.CHAIN_ORDER, joint.JOINT_PERIMETER, joint.ACTORS, joint.MODELLED_EXERCISES

j.runs        # tuple[ActorExerciseRun]: .actor .exercise .terms .notes .executed
j.cash        # tuple[CashPosition]: .actor .exercise .facts .net_cents()
j.npv         # tuple[NetPresentValue]: .actor .series("caja"|"carga") .value_cents .state .reason
j.burden      # tuple[BurdenPosition]: .actor .exercise .subtotal_cents .total_cents .blockers
j.deltas      # tuple[BaselineDelta]: .tax .actor .exercise .baseline_alternative
              #                       .baseline_cents .joint_cents .delta_cents .state .note
j.baseline    # BaselineProof: .main_commit .module .module_sha256 .main_module_sha256
              #               .unchanged_since_main .engine_files_only_this_branch
j.perimeter   # .taxes_by_actor .complete(False) .outside((item, why), ...)
j.ordering_allowed  # False, siempre
j.as_json()   # dict con las claves: generated_by, commit, backend, build_command,
              # module_sha256, actors, exercises, base_exercise, modelled_exercises,
              # discount, perimeter, runs, cash, npv, burden, baseline, deltas,
              # ordering_allowed, notes, limits
```

`states.Term` y las claves de `as_json()` de cada objeto son las de `engine/vertical_states.py` y
`engine/vertical_joint_smoke.py`: `tax`, `actor`, `exercise`, `state`, `amount_cents`, `reason`,
`blocked_by`, `evidence`.

## 8. Lo que el Oracle debe poder calcular sin leer el código

1. `NVP(caja)` por actor (§4) con su derivación paso a paso y el redondeo único.
2. Que la caja neta por actor y ejercicio es la de §3, con su signo.
3. Que los 2027 términos fiscales de los tres actores son `unavailable` y no llevan importe.
4. Que el `isd` del donante en 2026 es `not_applicable` y no lleva importe.
5. Que ningún `total_cents` es un número mientras el perímetro sea parcial, y que `subtotal_cents`
   solo suma `determined`.
6. Que no hay clave `recommendation` y que `ordering_allowed` es `False`.
7. Que el orden de los términos de cada actor es `CHAIN_ORDER` y no alfabético.
8. Que los Δ de 2026 son 0 en los términos comparables y `None` (`unavailable`) donde falta un lado.
