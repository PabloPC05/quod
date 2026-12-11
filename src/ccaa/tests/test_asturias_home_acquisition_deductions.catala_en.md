> Using Asturias_home_acquisition_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AS-06. Vivienda habitual con discapacidad (art. 4) y vivienda habitual protegida (art. 6)

Los cuatro umbrales del ticket se prueban en sus tres puntos de frontera (`u - 0,01`, `u`,
`u + 0,01`), y cada base se prueba además en `$0` y en `$0.01`:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$15,000.00` | art. 4.5, base máxima | base de la deducción del art. 4 | 3 % de 14.999,99 = 449,9997 → 450,00 €; 15.000,00 → 450,00 €; 15.000,01 → 450,00 € (el tope recorta la base y el céntimo no llega a mover el 3 %); con 20.000,00 sigue en 450,00 y no en 600,00, que es donde se ve el tope |
| `$5,000.00` | art. 6.1, límite del ejercicio de la operación | deducción del art. 6, primer ejercicio | 4.999,99 → 4.999,99 €; 5.000,00 → 5.000,00 €; 5.000,01 → 5.000,00 €; 8.000,00 → 5.000,00 € |
| `$1,000.00` | art. 6.1, límite de los ejercicios sucesivos | deducción del art. 6, ejercicio sucesivo | 999,99 → 999,99 €; 1.000,00 → 1.000,00 €; 1.000,01 → 1.000,00 €; 3.000,00 → 1.000,00 € |
| `3 %` | art. 4.1, «el 3 por ciento» | deducción del art. 4 | 1.500,00 → 45,00 €; 1.666,66 → 49,9998 → 50,00 €; 333,33 → 9,9999 → 10,00 €; 16,66 → 0,4998 → 0,50 € |

Las dos bases se prueban además en `$0` y en `$0.01`: el 3 % de un céntimo es 0,0003 y no llega a
céntimo de deducción; en el art. 6 el céntimo de gasto sí se deduce entero porque la deducción es el
100 por ciento del gasto acotado.

Las dos clases de entrada del ticket se cubren así:

- `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador y la
  salida se acota en `$0`, porque ninguna deducción en cuota puede ser negativa (ADR 003 §4.1, regla
  de las deducciones). Se prueba en los dos *scope*.
- `zero_divisor`: `taxpayers_sharing_deduction = 0` es un valor fuera de contrato (precondición:
  entero mayor o igual que 1) que se blinda con `Integer.max of (…, 1)`; el *scope* no divide por
  cero y se comporta como si hubiera un solo contribuyente con derecho (ADR 003 §4.4).

Los importes esperados están calculados a mano desde los arts. 4 y 6, con una sola conversión a
`money` por deducción (ADR 003 §3.c.1 y §3.d.1): art. 4, `3 % × min(cantidades; 15.000 ÷ n)`; art. 6,
`min(gasto efectivo; 5.000 o 1.000) ÷ n` (notas 3 y 4 del backlog y ADR 007 §6).

## 1. Artículo 4 — base máxima de 15.000 euros (art. 4.5)

```catala
#[test]
declaration scope Test_W2AS06_Art4_Base_Maxima_Frontera_Inferior:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Base_Maxima_Frontera_Inferior:
  # Art. 4.5: frontera `u - 0,01` de la base máxima, 14.999,99 × 3 % = 449,9997 -> 450,00 euros.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $14,999.99
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Base_Maxima_En_El_Limite:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Base_Maxima_En_El_Limite:
  # Art. 4.5: en el límite, 15.000,00 × 3 % = 450,00 euros.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $15,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Base_Maxima_Frontera_Superior:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Base_Maxima_Frontera_Superior:
  # Art. 4.5: frontera `u + 0,01`; el tope recorta la base en 15.000 y el 3 % sigue dando 450,00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $15,000.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Base_Maxima_Tope_Visible:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Base_Maxima_Tope_Visible:
  # Art. 4.5: 20.000,00 satisfechos dan 450,00 y no 600,00: el tope de la base es lo que recorta.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $20,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $450.00
```

## 2. Artículo 4 — el 3 por ciento (art. 4.1)

```catala
#[test]
declaration scope Test_W2AS06_Art4_Tipo_Tres_Por_Ciento:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Tipo_Tres_Por_Ciento:
  # Art. 4.1: 1.500,00 × 3 % = 45,00 euros.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $1,500.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $45.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Tipo_Tres_Por_Ciento_Redondeo_Unico:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Tipo_Tres_Por_Ciento_Redondeo_Unico:
  # Art. 4.1: 1.666,66 × 3 % = 49,9998 -> 50,00 euros con una sola conversión a `money`.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $1,666.66
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Tipo_Tres_Por_Ciento_Un_Centimo_De_Deduccion:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Tipo_Tres_Por_Ciento_Un_Centimo_De_Deduccion:
  # Art. 4.1: 333,33 × 3 % = 9,9999 -> 10,00 euros; y 16,66 × 3 % = 0,4998 -> 0,50.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $333.33
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $10.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Tipo_Tres_Por_Ciento_Medio_Euro:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Tipo_Tres_Por_Ciento_Medio_Euro:
  # Art. 4.1: 16,66 × 3 % = 0,4998 -> 0,50 euros.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $16.66
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $0.50
```

## 3. Artículo 4 — base en `$0` y en `$0.01`, prorrateo y requisito

```catala
#[test]
declaration scope Test_W2AS06_Art4_Base_Cero:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Base_Cero:
  # Art. 4.4: sin cantidades satisfechas no hay base y la deducción es cero.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Base_Un_Centimo:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Base_Un_Centimo:
  # Art. 4.1: el 3 % de un céntimo es 0,0003 y no llega al céntimo de deducción.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $0.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Prorrateo_Dos_Contribuyentes:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Prorrateo_Dos_Contribuyentes:
  # Art. 4.6: la base máxima se divide antes del 3 %: 15.000 / 2 = 7.500, 3 % = 225,00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $15,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_housing_deduction = $225.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Prorrateo_Dos_Contribuyentes_Supera_La_Parte:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Prorrateo_Dos_Contribuyentes_Supera_La_Parte:
  # Art. 4.6: 30.000,00 satisfechos por uno de los dos copropietarios: su parte del tope es 7.500
  # y la deducción 225,00, no 450,00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $30,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_housing_deduction = $225.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Prorrateo_Tres_Contribuyentes:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Prorrateo_Tres_Contribuyentes:
  # Art. 4.6: 15.000 / 3 = 5.000; 3 % de 5.000 = 150,00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $15,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_housing_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Prorrateo_Base_Menor_Que_La_Parte:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Prorrateo_Base_Menor_Que_La_Parte:
  # Art. 4.4 y 4.6: con 100,00 satisfechos y cuatro contribuyentes (parte del tope 3.750) manda
  # la base: 3 % de 100,00 = 3,00.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $100.00
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.disabled_housing_deduction = $3.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Divisor_Cero:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Divisor_Cero:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction = 0` está fuera de contrato (entero >= 1) y
  # `Integer.max of (…, 1)` evita la división por cero: se comporta como un solo contribuyente.
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals $10,000.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.disabled_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Sin_Requisito_De_Discapacidad:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Sin_Requisito_De_Discapacidad:
  # Arts. 4.1 y 4.2: sin el grado de discapacidad acreditado no hay deducción.
  definition result.qualifying_disability_requirement_met equals false
  definition result.amounts_paid equals $15,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art4_Cantidades_Negativas:
  output result scope Asturias_home_acquisition_deductions.AsturiasDisabledHousingDeduction

scope Test_W2AS06_Art4_Cantidades_Negativas:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio y la
  # deducción en cuota se acota en `$0` (ADR 003 §4.1, regla de las deducciones).
  definition result.qualifying_disability_requirement_met equals true
  definition result.amounts_paid equals -$1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_housing_deduction = $0.00
```

## 4. Artículo 6 — límite de 5.000 euros del ejercicio de la operación (art. 6.1)

```catala
#[test]
declaration scope Test_W2AS06_Art6_Limite_5000_Frontera_Inferior:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Limite_5000_Frontera_Inferior:
  # Art. 6.1 y 6.2: frontera `u - 0,01`, 4.999,99 de gasto efectivo -> 4.999,99 euros.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $4,999.99
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $4,999.99
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Limite_5000_En_El_Limite:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Limite_5000_En_El_Limite:
  # Art. 6.1 y 6.2: en el límite, 5.000,00 de gasto -> 5.000,00 euros.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $5,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Limite_5000_Frontera_Superior:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Limite_5000_Frontera_Superior:
  # Art. 6.2: frontera `u + 0,01`; «el importe total … no podrá superar en ningún caso» los 5.000.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $5,000.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Limite_5000_Gasto_Muy_Superior:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Limite_5000_Gasto_Muy_Superior:
  # Art. 6.2: 8.000,00 de gasto en el primer ejercicio siguen topados en 5.000,00.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $8,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $5,000.00
```

## 5. Artículo 6 — límite de 1.000 euros de los ejercicios sucesivos (art. 6.1)

```catala
#[test]
declaration scope Test_W2AS06_Art6_Limite_1000_Frontera_Inferior:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Limite_1000_Frontera_Inferior:
  # Art. 6.1: frontera `u - 0,01` en un ejercicio sucesivo, 999,99 -> 999,99 euros.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $999.99
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Limite_1000_En_El_Limite:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Limite_1000_En_El_Limite:
  # Art. 6.1: 1.000,00 de gasto -> 1.000,00 euros.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Limite_1000_Frontera_Superior:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Limite_1000_Frontera_Superior:
  # Art. 6.2: 1.000,01 de gasto en un ejercicio sucesivo siguen topados en 1.000,00.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $1,000.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Limite_1000_Gasto_Muy_Superior:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Limite_1000_Gasto_Muy_Superior:
  # Art. 6.1 y 6.2: 3.000,00 de gasto en un ejercicio sucesivo dan 1.000,00 y no 5.000,00.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $3,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $1,000.00
```

## 6. Artículo 6 — base en `$0` y en `$0.01`, prorrateo y valores fuera de dominio

```catala
#[test]
declaration scope Test_W2AS06_Art6_Gasto_Cero:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Gasto_Cero:
  # Art. 6.3: sin cantidades satisfechas no hay deducción.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Gasto_Un_Centimo:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Gasto_Un_Centimo:
  # Arts. 6.1 y 6.2: la deducción es el 100 por ciento del gasto acotado, así que un céntimo de
  # gasto se deduce entero.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $0.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Prorrateo_Despues_Del_Limite:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Prorrateo_Despues_Del_Limite:
  # Art. 6.6: se acota primero y se divide después. 5.000 / 3 = 1.666,6666… -> 1.666,67 euros con
  # una sola conversión a `money`.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $5,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.protected_housing_deduction = $1,666.67
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Prorrateo_Ejercicio_Sucesivo:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Prorrateo_Ejercicio_Sucesivo:
  # Art. 6.1 y 6.6: 1.000 / 3 = 333,3333… -> 333,33 euros.
  definition result.first_year_of_acquisition_or_rehabilitation equals false
  definition result.eligible_expenditure equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.protected_housing_deduction = $333.33
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Prorrateo_Gasto_Menor_Que_El_Limite:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Prorrateo_Gasto_Menor_Que_El_Limite:
  # Art. 6.2 y 6.6: con 600,00 de gasto el límite no muerde y lo que se reparte es el importe de la
  # deducción: 600,00 / 2 = 300,00 euros por contribuyente.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $600.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.protected_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Prorrateo_Cuatro_Contribuyentes:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Prorrateo_Cuatro_Contribuyentes:
  # Art. 6.6: 3.000,00 de gasto acotado por el límite de 5.000 y dividido entre cuatro: 750,00.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $3,000.00
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.protected_housing_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Divisor_Cero:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Divisor_Cero:
  # Clase `zero_divisor`: el número de contribuyentes fuera de contrato se blinda con
  # `Integer.max of (…, 1)` y no divide por cero.
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals $5,000.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.protected_housing_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2AS06_Art6_Gasto_Negativo:
  output result scope Asturias_home_acquisition_deductions.AsturiasProtectedHousingDeduction

scope Test_W2AS06_Art6_Gasto_Negativo:
  # Clase `negative_money`: un gasto negativo está fuera de dominio y la deducción en cuota se acota
  # en `$0` (ADR 003 §4.1, regla de las deducciones).
  definition result.first_year_of_acquisition_or_rehabilitation equals true
  definition result.eligible_expenditure equals -$100.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.protected_housing_deduction = $0.00
```
