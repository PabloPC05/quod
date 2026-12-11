> Using Valencia_fertility_treatment_deduction

# Tests (Oracle) — W2-CV-23 Deducción por tratamientos de fertilidad (art. 4.Uno.ab)

Escenarios independientes de la deducción por tratamientos de fertilidad de la Comunitat
Valenciana, calculados a mano desde el texto fijado y la `catala-metadata` congelada (huella
`169426e30921b583e6340e7eea718e4fab1f698a81d3cc58de62a2b3b4d263c9`). Este fichero prueba el
`scope` con lo que la ley requiere, no con la implementación del Coder.

## 1. Texto legal de referencia

`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`, líneas 676–678 (norma
`BOE-A-1998-8202`, commit `fe91e63d31181f172770bac1a8323c7060837d8b`):

```text
ab) Por las cantidades satisfechas en el periodo impositivo por mujeres con una edad comprendida entre 40 y 45 años en tratamientos de fertilidad realizados en clínicas o centros autorizados: 100 euros.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no será superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.
```

El párrafo primero del apartado Cuatro de la misma norma fija el límite de renta (30.000 euros
en individual y 47.000 en conjunta); el módulo no recalcula la base, sino que recibe el hecho ya
resuelto en `general_income_limit_met` (W2-CV-03), igual que el coeficiente de minoración del
art. 4.Cinco.1 llega en `deduction_amount_coefficient`.

## 2. Regla que se deduce del texto

- La deducción es una **cuantía fija de 100 euros**: no es un porcentaje ni un «hasta» y no
  depende de la magnitud del gasto (la nota del backlog lo confirma: «La cuantía no depende del
  gasto»). Por eso el importe se mantiene en 100,00 con cualquier gasto positivo, sin tope propio.
- Hay deducción solo si existen **«cantidades satisfechas … en tratamientos de fertilidad»**: un
  gasto positivo. Un gasto de $0,00 o negativo no es una cantidad satisfecha y no devenga nada.
- La edad es un **tramo cerrado** «entre 40 y 45 años»: 40 y 45 incluidos (ADR 003 §1.2).
- Se exige que se cumpla el límite de renta del apartado Cuatro (`general_income_limit_met`).
- Es una deducción de cuantía fija, así que el coeficiente del art. 4.Cinco.1 multiplica el
  importe (ADR 005 §12): `100,00 × coeficiente`, la cadena en `decimal` y una sola conversión a
  `money` al final (ADR 003 §3.d). El resultado nunca es negativo: suelo `$0` (ADR 003 §4.1).

## 3. Escenarios — fronteras de edad y del límite de renta

Edad de referencia con gasto positivo ($1,000.00), límite de renta cumplido y coeficiente 1,0.
El resultado esperado es 100,00 × 1,0 = 100,00.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Age_40_Exact:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Age_40_Exact:
  # u inferior del tramo «entre 40 y 45 años», en su valor exacto: 40 años incluidos. 100 × 1 = 100,00.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Age_39_Below:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Age_39_Below:
  # u−1 del umbral inferior: 39 años quedan fuera de «entre 40 y 45 años» → $0,00.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 39
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Age_41_Above:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Age_41_Above:
  # u+1 del umbral inferior: 41 años siguen dentro del tramo → 100,00.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 41
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Age_44_Below_Upper:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Age_44_Below_Upper:
  # u−1 del umbral superior: 44 años están dentro del tramo cerrado → 100,00.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 44
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Age_45_Exact:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Age_45_Exact:
  # u superior del tramo, en su valor exacto: 45 años incluidos («comprendida entre 40 y 45»). 100,00.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 45
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Age_46_Above_Upper:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Age_46_Above_Upper:
  # u+1 del umbral superior: 46 años ya no están «entre 40 y 45» → $0,00.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 46
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Age_80_Far_Above_Upper:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Age_80_Far_Above_Upper:
  # Fuera del tramo por arriba sin ambigüedad: con 80 años no hay deducción aunque el gasto sea
  # positivo y el límite de renta se cumpla → $0,00.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 80
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Income_Limit_Not_Met:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Income_Limit_Not_Met:
  # Remisión al apartado Cuatro: el booleano llega resuelto en `false` (base liquidable por encima
  # del límite) y la deducción es $0 aunque la edad (40) y el gasto se cumplan.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0.00
```

## 4. Escenarios — cuantía fija y su independencia del gasto

El precepto asigna «100 euros» planos: el gasto solo acredita que hay cantidades satisfechas. Se
prueban los tres puntos de frontera del importe fijo (99,99 / 100,00 / 100,01) y un gasto mayor,
todos positivos y por tanto con deducción de 100,00.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Amount_99_99:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Amount_99_99:
  # u−0,01 del importe fijo: 99,99 es una cantidad satisfecha positiva; la deducción no es el gasto
  # sino la cuantía fija → 100,00 (no 99,99).
  definition result.treatment_amount equals $99.99
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Amount_100_Exact:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Amount_100_Exact:
  # u del importe fijo: gasto de 100,00 → deducción fija de 100,00.
  definition result.treatment_amount equals $100.00
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Amount_100_01:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Amount_100_01:
  # u+0,01 del importe fijo: 100,01 sigue dando la cuantía fija → 100,00 (no hay cola de céntimos).
  definition result.treatment_amount equals $100.01
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Amount_Large:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Amount_Large:
  # Gasto muy superior a la cuantía: 10.000,00 no se deduce ni topa la deducción, que sigue siendo
  # 100,00 («La cuantía no depende del gasto»).
  definition result.treatment_amount equals $10,000.00
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Amount_One_Cent:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Amount_One_Cent:
  # Gasto positivo mínimo: 0,01 euros ya son «cantidades satisfechas» y la cuantía fija no se
  # reduce al gasto → 100,00.
  definition result.treatment_amount equals $0.01
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Amount_Zero:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Amount_Zero:
  # Gasto $0,00: no hay «cantidades satisfechas» en tratamientos de fertilidad, así que no nace la
  # deducción aunque la edad y el límite se cumplan → $0,00.
  definition result.treatment_amount equals $0.00
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Negative_Amount:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Negative_Amount:
  # Clase `negative_money`: un gasto negativo (−1.000,00) está fuera de dominio y no es una cantidad
  # satisfecha; la deducción en cuota no puede ser negativa ni nacer de un gasto negativo → $0,00
  # (ADR 003 §4.1).
  definition result.treatment_amount equals -$1,000.00
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0.00
```

## 5. Escenarios — coeficiente del art. 4.Cinco.1

Es una deducción de cuantía fija, así que el coeficiente multiplica el importe de 100,00
(ADR 005 §12), no un límite en euros. La cadena va en `decimal` con un solo redondeo final.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Coefficient_Half:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Coefficient_Half:
  # Coeficiente 0,5: 100,00 × 0,5 = 50,00.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.fertility_treatment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Coefficient_Near_One:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Coefficient_Near_One:
  # Coeficiente 0,9989: 100,00 × 0,9989 = 99,89 (exacto, sin redondeo intermedio).
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.9989
  assertion result.fertility_treatment_deduction = $99.89
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Coefficient_One_Third:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Coefficient_One_Third:
  # Coeficiente 0,3333: 100,00 × 0,3333 = 33,33.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.3333
  assertion result.fertility_treatment_deduction = $33.33
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Coefficient_One_Thousandth:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Coefficient_One_Thousandth:
  # Coeficiente 0,001: 100,00 × 0,001 = 0,10 (redondeo único al céntimo).
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.001
  assertion result.fertility_treatment_deduction = $0.10
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Coefficient_Zero:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Coefficient_Zero:
  # Coeficiente 0: el límite del apartado Cuatro se cumple, pero el porcentaje anula el importe
  # → 100,00 × 0 = 0,00.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Negative_Coefficient_Floor_At_Zero:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Negative_Coefficient_Floor_At_Zero:
  # Entrada fuera de dominio (el coeficiente del 4.Cinco.1 no es negativo): 100,00 × (−0,5) =
  # −50,00. Una deducción en cuota nunca es negativa y se acota en $0 (ADR 003 §4.1).
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 42
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.fertility_treatment_deduction = $0.00
```

## 6. Escenarios — combinaciones de frontera

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Age_45_Coefficient_Half:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Age_45_Coefficient_Half:
  # Borde superior del tramo de edad con minoración: 45 años incluidos y coeficiente 0,5 →
  # 100,00 × 0,5 = 50,00.
  definition result.treatment_amount equals $1,000.00
  definition result.taxpayer_age equals 45
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.fertility_treatment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Age_40_Negative_Amount:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Age_40_Negative_Amount:
  # Borde inferior del tramo de edad con gasto negativo: aunque la edad sea la del umbral, sin
  # cantidades satisfechas positivas no hay deducción → $0,00.
  definition result.treatment_amount equals -$250.00
  definition result.taxpayer_age equals 40
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV23_Age_46_Income_Limit_Met:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_Oracle_Valencia_W2CV23_Age_46_Income_Limit_Met:
  # Fuera del tramo por arriba con todo lo demás cumplido (gasto positivo, límite de renta y
  # coeficiente 1): la edad sola impide la deducción → $0,00.
  definition result.treatment_amount equals $5,000.00
  definition result.taxpayer_age equals 46
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0.00
```

## 7. Lo que este fichero no prueba

- **El cálculo del coeficiente** (fórmula del art. 4.Cinco.1 a partir de la suma de las bases
  liquidables) y **el del límite de renta** (30.000 / 47.000 del apartado Cuatro) son de W2-CV-03:
  aquí llegan resueltos en `deduction_amount_coefficient` y `general_income_limit_met`, y solo se
  comprueba su efecto sobre la cuantía fija.
- **La condición de mujer** y la **autorización de la clínica o centro** no tienen entrada en la
  `catala-metadata` congelada: se dan por acreditadas por el llamador.
- **La incompatibilidad con otras deducciones**: el art. 4.Uno.ab) no declara ninguna, así que no
  hay cadena de `label`/`exception` que probar en este ticket.
