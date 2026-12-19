# Revisión y corrección de la PR #113 — `engine/marginal.py` (2026-12-19)

Rama de corrección: `fix/qfix19-pr113`, derivada del head real de la PR
(`feat/wave7-marginal-cliffs-20261219`, `06d3d4d6d7f5202c0143533ae9af5cda6d2a1cd4`). No se ha tocado
la rama de la PR.

## 1. Qué se ha ejecutado sobre el head

```
pytest tests/engine/test_marginal.py -q       → 63 passed, 1 skipped (el que pide _target/python)
pytest tests/engine -q                        → 3 failed, 239 passed, 64 skipped
```

Los 3 fallos son de `tests/engine/test_vertical_contract.py` y son **previos**: exigen
`_target/python` (el adaptador vertical reevalúa contra el backend). Se reproducen igual en `main` y
en esta rama sin backend; la PR ya los declara.

## 2. Revisión del diseño

Comprobado leyendo el módulo y con sondas independientes (no con sus tests):

- **Contrato del evaluador**: `Mapping[Tax, int]` con los mismos impuestos en cada punto;
  `_Profile` lo exige (`un impuesto que aparece o desaparece no se interpreta como cero`) y lo
  comprobé con un evaluador que cambia de claves: `ValueError`. Correcto.
- **Clasificación a escala de rejilla**: sondeé 300 evaluadores sintéticos aleatorios (una
  discontinuidad por escenario, escalones de 100 a 10.000 céntimos, bases de 0 a 50.000 €, ventanas
  de 1.000 a 20.000 €) comparando `effective_rate` y `severity` con el cálculo exacto
  `(C(end) − C(start)) / Δ` y con `classify`: **0 discrepancias**.
- **Localización al céntimo**: en los mismos 300 escenarios, cuando hay `kind="jump"` el umbral
  publicado es el último céntimo antes del salto y está dentro de la ventana: **0 discrepancias**.
  Con dos discontinuidades en el mismo tramo de rejilla se localiza una (la mitad con más variación,
  la izquierda a igualdad) y el módulo lo declara como límite; no hay `step_cents` que las separe.
- **Un céntimo de salto no se ve** con `step_cents = 100 €`: un salto de 1 € es el 1 % del tramo y
  cae en `normal`. Es la consecuencia inevitable de clasificar a escala de rejilla —declarada en el
  módulo— y no un fallo: para verlo hay que bajar `step_cents`.
- **Descensos de carga** no se marcan (`rate < 0` → `normal`): comprobado con un escalón de −1.000 €.
  Coherente con lo declarado.
- **`MarginalUnavailable`**: `route_scope_gaps()`, falta de fecha de nacimiento, `FactsIncomplete` y
  término no `determined` bloquean sin publicar cifras; el caso base se evalúa antes del barrido.
- **Serialización**: sin `float` (enteros y `Fraction`), claves ordenadas, doble ejecución
  determinista.

## 3. Defecto encontrado y corregido

**`kind="slope"` publicaba como `jump_cents` el Δcarga del tramo entero y como
`first_income_over_cents` el céntimo siguiente al inicio del tramo.** En una pendiente continua del
120 % sobre un escalón de 100 €, el JSON decía `jump_cents = 12.000` (120 €) cuando el primer céntimo
por encima del umbral no salta nada: son 12.000 céntimos repartidos entre 10.000 céntimos de renta.
Un consumidor del informe leía un precipicio de 120 € que no existe.

Corrección (`engine/marginal.py`, `_make_cliff`): en `slope` se publica `jump_cents = 0` y
`first_income_over_cents = threshold_income_cents`; el coste por euro sigue en `effective_rate` y el
desglose por impuesto en el segmento. `kind="jump"` no cambia: umbral `u`, primero que paga `u + 1`,
salto de la celda. Se documenta en el docstring de `TaxCliff` y en el comentario del código.

Casos añadidos (`tests/engine/test_marginal.py`):

- `test_una_pendiente_continua_no_publica_el_salto_de_miles_de_euros_que_no_existe`: pendiente del
  120 %, comprueba `Δcarga = 12.000` en el segmento, `jump_cents == 0`,
  `first_income_over_cents == threshold` y el JSON publicado.
- `test_un_salto_localizado_sigue_publicando_el_umbral_y_el_primero_que_paga`: el salto real conserva
  `u`, `u + 1` y `jump_cents > 0` (que la corrección no arrastra el caso discontinuo).

## 4. Fuera de alcance de esta corrección (declarado, no oculto)

- Una discontinuidad dominante por tramo de rejilla: dos saltos en el mismo tramo exigen `step_cents`
  menor. El módulo ya lo declara en sus reglas 4.
- La clasificación depende de `step_cents` y `min_jump_cents` (1 € por defecto): un salto menor que
  ese umbral no se publica como salto aunque se clasifique `anomalous`/`cliff`.
- `coverage`/`golden_registry` no intervienen aquí: el módulo no cita módulos Catala, sus cifras son
  un detector y no evidencia fiscal (`validado_aeat` no cambia).

## 5. Verificación tras la corrección

```
pytest tests/engine/test_marginal.py -q   → 65 passed, 1 skipped
pytest tests/engine -q                    → 3 failed (previos, sin backend), 241 passed, 64 skipped
python3 scripts/check_repo.py             → OK
```
