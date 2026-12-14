# Mutation testing del motor (piloto)

Cómo se mide la fuerza de los tests de un módulo Catala: `scripts/mutation_test.py` introduce
defectos pequeños y deliberados en una **copia temporal** del módulo, ejecuta los tests del módulo
y clasifica cada mutante en detectado, sobreviviente o inválido. Un sobreviviente es un hueco de
cobertura localizado —el caso que lo mata es el que falta, no una aserción más que suba un
porcentaje— y, en un motor fiscal, la pregunta que contesta es la que importa: «¿algún test
distingue el diez por ciento legal del once por ciento?».

La puerta de calidad sigue siendo `python3 scripts/check_repo.py` y `clerk test` en los tres
backends (`AGENTS.md` §3). Esto **no** los sustituye: los mide.

## 1. Qué muta y dónde

Solo el cuerpo de código de los bloques ```` ```catala ```` del módulo indicado. Se quedan fuera la
prosa, el texto literal del BOE, los comentarios (`#`) y la `catala-metadata` congelada por el
Planner: un mutante ahí no es un defecto de implementación, es un cambio de spec que solo el
Planner puede hacer.

Los mutantes **nunca** se aplican al checkout. Cada uno se escribe en una copia temporal de
`clerk.toml` y sus `include_dirs` (`tempfile.mkdtemp`), con su propio `CLERK_BUILD_DIR` dentro de
esa copia, y se borra al terminar. El módulo real, su `_build` y los `_target` del worktree quedan
intactos, de modo que el piloto puede correr mientras otros agentes compilan en sus worktrees.

Cada ejecución pasa por `scripts/clerk_slot.sh`, la plaza `flock` compartida de la máquina: el
límite de `QUOD_CLERK_SLOTS` compilaciones simultáneas (`AGENTS.md` §1.6) vale también aquí, aunque
se pidan `--jobs 2` copias temporales.

| Operador | Qué cambia | Ejemplo |
| :--- | :--- | :--- |
| `comparador` | el sentido de una comparación | `>= 20%` → `> 20%` |
| `aritmetica` | un `+` por un `-`, solo binarios | `(a - b)` → `(a + b)` |
| `tasa` | un tipo porcentual, ±1 punto | `20%` → `21%` y `19%` |
| `umbral` | un importe en dinero, ±1 céntimo | `$0` → `$0.01` |
| `techo_suelo` | un suelo por un techo | `Money.max` → `Money.min` |
| `booleano` | un literal booleano | `true` → `false` |

Los identificadores de mutante son un hash del operador, el reemplazo y la línea de código, sin el
número de línea: **sobreviven a un `rebase`**, de modo que una excepción sigue apuntando al mismo
mutante aunque el fichero se mueva.

## 1 bis. La línea base se mide antes y tiene que estar verde

Antes del primer mutante, el piloto ejecuta la suite **sin mutar** en la misma copia temporal (un
`clerk test` más, unos segundos) y guarda el resultado en `baseline` del informe. Si esa ejecución
no sale en verde, la tanda **no se puntúa**: no se lanza ningún mutante, `summary.killed` y
`summary.survived` quedan a cero, `summary.score` a `null` y la puerta se cierra con el motivo.

La razón es que sin línea base la puntuación no mide nada: con los tests ya en rojo, cualquier
mutante —incluso uno que no cambia el comportamiento— sale «detectado» y el piloto informaría de
una cobertura del 100 % que no existe. Un `error` de la línea base (`clerk` caído, tiempo agotado,
salida ilegible) tampoco se cuenta como mutante detectado: es un fallo del arnés y cierra la puerta.

## 2. Los cuatro estados, y por qué la diferencia importa

| Estado | Qué significa | Cuenta en la puntuación |
| :--- | :--- | :--- |
| `killed` (detectado) | los tests del módulo fallan | sí, en el numerador |
| `survived` (sobreviviente) | los tests siguen en verde | sí, en el denominador |
| `invalid` (inválido) | el mutante no compila (sintaxis o tipos) | no, y su tasa se vigila |
| `error` | fallo del arnés (tiempo agotado, `clerk` caído, salida ilegible) | falla la puerta |

`no_tests` es el quinto: un mutante que deja el fichero de tests en **cero casos ejecutados** no es
un sobreviviente, es un fichero que ya no corre, el veneno de `ADR 007 §17`. Falla la puerta y no
se puede confundir con un «cero fallos» (`docs/WAVE2C_SAFETY_NET.md` §6).

Separar `invalid` de `survived` es lo que evita el error clásico de las herramientas de mutación: un
operador que solo produce ruido sintáctico inflaría la puntuación si contara como detectado. El
piloto informa cada inválido con la cola del compilador y vigila su tasa (`max_invalid_ratio`).

## 3. Umbrales y excepciones

La puerta vive en `tests/mutation/exceptions.json` (esquema `quod.mutation.exceptions.v1`), con
valores globales y por módulo; la línea de órdenes manda sobre el fichero.

```json
{
  "schema": "quod.mutation.exceptions.v1",
  "global": { "min_score": 0.8, "max_invalid_ratio": 0.25 },
  "modules": {
    "Lsc_legal_reserve": {
      "min_score": 0.95,
      "min_score_by_operator": { "tasa": 0.9 },
      "exceptions": [
        {
          "mutant": "tasa-18f8cc48",
          "reason": "…por qué este sobreviviente no es un hueco de cobertura…",
          "reference": "ADR 030 §3.3",
          "until": "2027-06-30"
        }
      ]
    }
  }
}
```

Una excepción **exige `reason`**: sin motivo no se aplica y se avisa. `until` es opcional; a partir
de esa fecha la excepción caduca, el mutante vuelve a contar y la puerta se pone en rojo, que es la
forma de que una excepción no sea eterna. Se informan dos avisos más:

- **huérfana**: el identificador ya no casa con ningún mutante generado (el código cambió). Un
  operador que no entra en la tanda no convierte en huérfanas las excepciones de los demás.
- **no aplicada**: el mutante existe pero ya no sobrevive —los tests mejoraron—, así que la
  excepción se puede retirar.

La puntuación es `detectados / (detectados + sobrevivientes)` sobre los mutantes que compilan, con
las excepciones aplicadas fuera del denominador. Los inválidos y los errores nunca suman.

## 4. Uso

```bash
# Enumerar los mutantes de un módulo, sin ejecutar nada.
python3 scripts/mutation_test.py list --module Lsc_legal_reserve

# Piloto completo, con el informe máquina-legible (esquema quod.mutation.v1).
LD_LIBRARY_PATH= nix develop --command python3 scripts/mutation_test.py run \
    --module Lsc_legal_reserve --jobs 2 --report /tmp/lsc_legal_reserve.json

# Solo un operador y los primeros mutantes, para una comprobación rápida.
python3 scripts/mutation_test.py run --module Lsc_legal_reserve \
    --operators comparador --max-mutants 3
```

Códigos de salida: `0` puerta en verde, `1` puerta en rojo, `2` uso incorrecto (módulo u operador
desconocido). El informe JSON lleva `summary` (recuentos, puntuación global y por operador),
`gate` (`ok`, `reasons`, umbrales aplicados, excepciones huérfanas y no aplicadas), `warnings` y un
registro por mutante con operador, línea, original, reemplazo, estado, casos que lo matan y
segundos.

`--no-nix` usa el `clerk` del `PATH` (útil dentro del devShell ya abierto).

## 5. El piloto reproducido: `Lsc_legal_reserve`

Módulo representativo elegido por juntar las cuatro familias que el arnés muta: dos umbrales
porcentuales sobre `money` con redondeo único (arts. 274.1 y 326 LSC), una comparación en `decimal`
contra la fracción exacta del capital (`ADR 003 §3.a`), techos y suelos `Money.min`/`Money.max`
(`ADR 003 §4.1`) y un `internal` que ninguna salida consume.

Ejecución de referencia (commit `f8bb0d0c`, Catala 1.3.2, backend `interpret`, `--jobs 2`):

```text
Mutation testing · Lsc_legal_reserve (src/lsc/2026/lsc_legal_reserve.catala_en.md)
Tests: src/lsc/tests/test_lsc_legal_reserve.catala_en.md,
       src/lsc/tests/test_lsc_legal_reserve_oracle.catala_en.md · backend interpret
       30 mutantes en 50.62s

OPERADOR        DETECTADOS  SOBREVIVEN  INVÁLIDOS  EXCEPCIONES  PUNTUACIÓN
aritmetica               3           0          0            0        100%
comparador               3           0          0            0        100%
tasa                    12           0          0            2        100%
techo_suelo              6           0          0            0        100%
umbral                   4           0          0            0        100%

Detectados 28 · sobrevivientes 0 · inválidos 0 · excepciones 2 · errores 0 ·
sin tests 0 · puntuación 100% sobre 28 mutantes válidos

Resultado: PUERTA EN VERDE (puntuación mínima 95%)
```

Los dos únicos sobrevivientes de la primera pasada —antes de declarar las excepciones— fueron
`tasa-18f8cc48` y `tasa-fdd85c73`, los dos sobre la línea 153,
`definition reserve_ceiling equals share_capital * 20%` de `LscLegalReserveAvailability`. Ese campo
es un `internal` que ninguna salida consume: es la celda que la nota 8 del módulo y `ADR 030 §3.3`
documentan, con el aviso «Unused variable» de `clerk typecheck`, y un `#[test]` solo lee las salidas
del scope, así que el mutante es **inobservable por construcción** —el equivalente del mutante
equivalente en la literatura—. Van como excepción con motivo, referencia y caducidad
(2027-06-30), no como verde silencioso.

La misma tanda con los umbrales por defecto y sin excepciones da **28 de 30 (93 %)** y una puerta
en verde con `min_score` 0.8; con `--min-score 0.9` y sin excepciones, **rojo**:

```text
tasa                     6           2          0            0         75%
Detectados 6 · sobrevivientes 2 · … puntuación 75% sobre 8 mutantes válidos
Resultado: PUERTA EN ROJO
  - puntuación 75% por debajo del umbral 90% (6/8 mutantes válidos detectados)
```

Esa es la prueba de que la puerta discrimina: distingue los dos mutantes inobservables de los 28
que los tests sí matan, y falla cuando se le pide más de lo que el fichero da.

## 6. Tests del arnés

`tests/mutation/test_mutation_test.py` (57 casos, sin `nix` ni `clerk`: la ejecución se inyecta como
función) cubre generación de cada operador, el recorte de prosa, comentarios y `catala-metadata`, la
estabilidad de los identificadores ante un desplazamiento de líneas, el anclaje de `apply_mutant`,
el parseo del informe de `clerk` con el ruido del `shellHook`, la clasificación de los cinco
estados, la precedencia de umbrales, las excepciones caducadas, sin motivo, huérfanas y no
aplicadas, el aislamiento de las copias temporales (el módulo real queda byte a byte igual), la
ejecución con dos copias y los códigos de salida de la CLI.

`tests/mutation/test_pilot_lsc_legal_reserve.py` es el piloto de punta a punta contra `clerk` de
verdad, desactivado por defecto porque necesita el devShell y una plaza de compilación:

```bash
LD_LIBRARY_PATH= QUOD_MUTATION_PILOT=1 nix develop --command \
    python3 -m unittest discover -s tests/mutation -p 'test_pilot*.py' -v
```

## 7. Limitaciones del piloto

- **Un módulo, no el motor.** Los 30 mutantes de `Lsc_legal_reserve` no dicen nada de los 200
  módulos restantes; generalizar exige correr el arnés por módulo, y ese coste (~1 min por módulo
  con 30 mutantes y `--jobs 2`) es el que hay que presupuestar antes de meterlo en una puerta.
- **Solo `interpret`.** El piloto ejecuta el intérprete, que es el backend que no aborta en el
  primer fallo (`ADR 026 §6`) y da el recuento de casos por mutante. Los backends `ocaml`, `python`
  y `c` no se han medido y son más caros por mutante.
- **Mutantes de primer orden, textuales.** El arnés no hace mutación semántica: no sabe que
  `20% * share_capital` y `share_capital * 20%` son lo mismo, ni genera mutantes de dos operadores
  a la vez. Un sobreviviente es una pista, no una sentencia: se confirma leyendo el caso que
  debería matarlo.
- **Equivalentes inobservables.** Un `internal` que ninguna salida consume no se puede matar con
  `#[test]`; el piloto lo detecta y lo documenta como excepción, pero la decisión de retirar el
  campo del contrato es del Planner (recongelación de la `catala-metadata`).
- **No sustituye a `check_repo.py`** ni a las fronteras de `scripts/check_boundaries.py`: mide la
  calidad de los tests, no la literalidad del texto ni la cobertura de fronteras.
