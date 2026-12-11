> Module Valencia_fertility_treatment_deduction
> Using Fiscal_types

# W2-CV-23 — Deducción por tratamientos de fertilidad (art. 4.Uno.ab)

Deducción de cuantía fija de 100 euros de la cuota íntegra autonómica valenciana por las
cantidades satisfechas en el período impositivo en tratamientos de fertilidad realizados en
clínicas o centros autorizados, para mujeres de entre 40 y 45 años ambos inclusive, con la suma
de la base liquidable general y de la base liquidable del ahorro dentro de los límites del
párrafo primero del apartado Cuatro del art. 4.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, líneas 676 y 678). Es la redacción vigente en el
ejercicio 2026 y la nota de consolidación del artículo no alcanza a la letra ab).

## Artículo 4.Uno.ab). Deducción por tratamientos de fertilidad

ab) Por las cantidades satisfechas en el periodo impositivo por mujeres con una edad comprendida entre 40 y 45 años en tratamientos de fertilidad realizados en clínicas o centros autorizados: 100 euros.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no será superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

## El `scope` del ticket

La `catala-metadata` es la congelada por el Planner para `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-23`, huella `169426e30921b583e6340e7eea718e4fab1f698a81d3cc58de62a2b3b4d263c9`) y se
reproduce completa y sin cambios.

```catala-metadata
declaration scope ValenciaFertilityTreatmentDeduction:
  # Art. 4.Uno.ab): «Por las cantidades satisfechas en el periodo impositivo por mujeres con una
  # edad comprendida entre 40 y 45 años en tratamientos de fertilidad realizados en clínicas o
  # centros autorizados: 100 euros».
  input treatment_amount content money
  input taxpayer_age content integer
  # «La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no
  # será superior a los límites establecidos en el párrafo primero del apartado cuatro de este
  # artículo».
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  output fertility_treatment_deduction content money
```

## Decisiones de modelado

1. **La edad es un tramo cerrado por los dos extremos.** «una edad comprendida entre 40 y 45 años»
   es el intervalo `[40, 45]`: 40 y 45 años incluidos, y 39 o 46 fuera (ADR 003 §1.2). La edad llega
   calculada a la fecha de devengo como entero (ADR 003 §1.3).
2. **La cuantía es fija y no escala con el gasto.** El precepto concede «100 euros» sin porcentaje ni
   límite propio, así que el importe no crece ni se recorta con las cantidades satisfechas (nota del
   backlog y ADR 005 §12). El gasto sí es el hecho que abre la deducción: «Por las cantidades
   satisfechas … en tratamientos de fertilidad» exige que se hayan satisfecho cantidades, de modo que
   un gasto nulo o negativo —dato fuera de dominio— no devenga deducción (ADR 003 §4.1).
3. **El límite de renta llega resuelto del llamador.** «La suma de la base liquidable general y de la
   base liquidable del ahorro del contribuyente no será superior a los límites establecidos en el
   párrafo primero del apartado cuatro» remite a los 30.000 euros individuales y 47.000 conjuntos que
   publica `Valencia_deduction_limits` (ticket W2-CV-03). El módulo no lee bases liquidables ni
   recalcula el perímetro: recibe `general_income_limit_met` (ADR 003 §4.2).
4. **El coeficiente del art. 4.Cinco minora el importe.** La letra ab) figura en la lista del párrafo
   primero del apartado Cuatro y el apartado Cinco reduce «los importes y límites de deducción»; al
   ser una deducción de cuantía fija, el coeficiente multiplica los 100 euros (ADR 005 §12). La
   cadena se arrastra en `decimal` y se convierte a `money` una sola vez, al final (ADR 003 §3.d.1).
5. **Suelo en cero.** El producto se acota en `0.0` para que un coeficiente negativo fuera de dominio
   no devuelva una deducción negativa: toda deducción en cuota es una minoración (ADR 003 §4.1).
6. **Sin duplicación en conjunta.** El art. 7 impide multiplicar los importes por el número de
   miembros de la unidad familiar y el `scope` publica un único importe por declaración (ADR 005 §16).

## El cálculo de la deducción

La regla base es un importe cero con su `label`; la concede la única `exception`, cuya condición es
la conjunción positiva de la edad, el gasto satisfecho y el límite de renta, sin ningún `not` que
silencie un `Conflict` (AGENTS.md §1.2). El importe se compone en `decimal` con el coeficiente del
art. 4.Cinco y se acota en `0.0` antes de la única conversión a `money` (ADR 003 §3.d.1 y §4.1).

```catala
scope ValenciaFertilityTreatmentDeduction:
  # Art. 4.Uno.ab): sin una mujer de 40 a 45 años, sin cantidades satisfechas en el tratamiento y
  # sin el límite de renta del párrafo primero del apartado Cuatro no hay deducción. Es la regla base
  # del importe y la concede la excepción positiva de abajo, sin ningún `not` (AGENTS.md §1.2).
  label no_right_to_fertility_treatment_deduction_art_4_uno_ab
  definition fertility_treatment_deduction equals $0

  # Art. 4.Uno.ab): «Por las cantidades satisfechas en el periodo impositivo por mujeres con una
  # edad comprendida entre 40 y 45 años en tratamientos de fertilidad realizados en clínicas o
  # centros autorizados: 100 euros». La edad es el tramo cerrado [40, 45] (ADR 003 §1.2); las
  # cantidades satisfechas abren el derecho pero no escalan el importe, que es fijo (decisión 2);
  # el límite de renta llega resuelto de W2-CV-03 (decisión 3) y el coeficiente del art. 4.Cinco
  # multiplica el importe porque la deducción es de cuantía fija (ADR 005 §12). La cadena se
  # arrastra en `decimal`, se acota en 0 —una deducción en cuota nunca es negativa, ADR 003 §4.1—
  # y la conversión a `money` es única, al final (ADR 003 §3.d.1).
  label fertility_treatment_deduction_art_4_uno_ab
  exception no_right_to_fertility_treatment_deduction_art_4_uno_ab
  definition fertility_treatment_deduction
  under condition
    taxpayer_age >= 40
    and taxpayer_age <= 45
    and treatment_amount > $0
    and general_income_limit_met
  consequence equals
    $1.00 * (Decimal.max of 0.0, (100.0 * deduction_amount_coefficient))
```
