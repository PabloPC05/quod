> Using LaRioja_sport_and_ela_deductions
> Using Fiscal_types

# Tests (Coder) — W2-LR-12 Deducciones por ejercicio físico y práctica deportiva y por ELA (La Rioja)

Los dos umbrales del ticket se prueban en su frontera y con el valor que la ley fija a cada lado,
con los importes esperados calculados a mano desde los arts. 32.17 y 32.18 de la Ley 10/2017, sin
ejecutar el módulo. La deducción del art. 32.17 cambia el porcentaje al 100 % por dos circunstancias
alternativas —«mayores de 65 años» y «un grado de discapacidad igual o superior al 33 %»—, de modo
que cada una lleva sus tres puntos y el caso con las dos a la vez.

- **65 años (art. 32.17).** El umbral no lo calcula el módulo: la `catala-metadata` congelada recibe
  el booleano `beneficiary_over_65`, que el llamador resuelve con el ADR 002 (`completed_age >= 65`
  a la fecha de devengo). Se prueba en los 64 años cumplidos (`false`, 30 %), en los 65 exactos
  (`true`, 100 %) y en los 66 (`true`, 100 %).
- **33 % de discapacidad (art. 32.17).** El grado es `Fiscal_types.DisabilityLevel`, que no tiene
  valores intermedios en porcentaje: `None` es el grado que no llega al 33 %, `Between33And65` el
  primero que lo alcanza y `AtLeast65` el siguiente. Los tres puntos del umbral son, por tanto,
  `None` (30 %), `Between33And65` (100 %) y `AtLeast65` (100 %), que es el mismo criterio con el que
  la Oleada 1 prueba el art. 60.3 LIRPF.
- **300 euros anuales (art. 32.17) y 2.000 euros anuales (art. 32.18).** Son topes, no
  comparaciones: por debajo la deducción es el porcentaje exacto del gasto, en el tope es el tope y
  por encima el tope absorbe el exceso. Se prueban en `u-0,01`, `u` y `u+0,01`, con el porcentaje
  general y con el del 100 %, y también en el punto en que el prorrateo del límite deja de morder.
- **Prorrateo «por partes iguales».** Las cantidades satisfechas y el límite se reparten entre los
  contribuyentes con derecho, así que con dos el límite de 300,00 queda en 150,00 y con tres en
  100,00; en el art. 32.18 el tope de 2.000,00 entre tres es 666,67. Los dos topes se prueban además
  con siete contribuyentes, que es el divisor que lleva la fracción de céntimo al límite mismo
  —300,00 / 7 = 42,857… da 42,86 y 2.000,00 / 7 = 285,714… da 285,71—, con el tope decidiendo en un
  caso y por encima de la cantidad en el otro.

`$0` se prueba en `$0.00` y en `$0.01` en las dos deducciones. Clases de entrada del ticket:
`negative_money` con cantidades satisfechas y gastos negativos; `zero_divisor` con
`taxpayers_sharing_deduction` en 0; `empty_and_singleton_list` con la lista de personas vacía y con
un solo elemento; y `boundary_dates` con el 31 de diciembre de 2022, el 1 y el 2 de enero de 2023
—efectos del precepto— y la fecha de devengo de fin de año del 31 de diciembre de 2026.

El art. 32.18 no tiene umbral de edad ni de grado, ni límite de renta: sus únicas fronteras son el
porcentaje, el tope y el prorrateo.

### Art. 32.17 — el 30 % de los gastos de cada persona

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Thirty_Percent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Thirty_Percent:
  # Art. 32.17: el 30 % de 100,00 euros de gastos de una persona que no es mayor de 65 años y no
  # acredita grado de discapacidad es 30,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $30.00
```

### Art. 32.17 — frontera de los 65 años

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Age_Below_65:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Age_Below_65:
  # Frontera inferior del umbral de edad: 64 años cumplidos a la fecha de devengo. El llamador
  # resuelve `beneficiary_over_65` con el ADR 002 (`completed_age >= 65`), de modo que este caso
  # llega con `false` y cobra el 30 %: 100,00 × 0,30 = 30,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Age_Exactly_65:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Age_Exactly_65:
  # Frontera del umbral de edad: 65 años cumplidos a la fecha de devengo (ADR 002, «mayores de 65
  # años» es `completed_age >= 65`). El booleano llega a `true` y la deducción es el 100 % del
  # gasto: 100,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Age_Above_65:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Age_Above_65:
  # Frontera superior del umbral de edad: 66 años cumplidos. El 100 % se mantiene:
  # 200,00 × 1,00 = 200,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $200.00
```

### Art. 32.17 — frontera del 33 % de discapacidad

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Disability_Below_33:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Disability_Below_33:
  # Frontera inferior del grado: `DisabilityLevel.None` es el grado que no alcanza el 33 %, que es
  # como el art. 60.3 LIRPF representa la discapacidad en todo Quod. Cobra el 30 %:
  # 100,00 × 0,30 = 30,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Disability_Exactly_33:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Disability_Exactly_33:
  # Frontera del grado: `Between33And65` es el primer valor del enumerado que acredita «un grado de
  # discapacidad igual o superior al 33 %», de modo que 33 % exactos ya cobran el 100 %: 100,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: Between33And65 }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Disability_Above_65_Percent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Disability_Above_65_Percent:
  # Frontera superior del grado: 65 % o más (`AtLeast65`). El art. 32.17 no distingue escalones por
  # encima del 33 %, así que el porcentaje sigue siendo el 100 %: 100,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: AtLeast65 }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Both_Circumstances_Once:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Both_Circumstances_Once:
  # Las dos circunstancias del 100 % son alternativas y no se acumulan: mayor de 65 años y grado
  # acreditado dan 100,00 y no 200,00 ni 130,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: true -- beneficiary_disability_level: AtLeast65 }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

### Art. 32.17 — frontera del tope de 300 euros

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Cap_Below:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Cap_Below:
  # Frontera inferior del tope de 300 euros: con el 100 %, 299,99 euros de gasto dan 299,99 de
  # deducción, que se cobran íntegros porque todavía no alcanzan el límite.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $299.99 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Cap_At_Threshold:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Cap_At_Threshold:
  # El tope exacto: 300,00 euros de gasto al 100 % dan 300,00 de deducción.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $300.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Cap_Above:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Cap_Above:
  # Frontera superior del tope: 300,01 euros de gasto al 100 % darían 300,01 y el límite de 300
  # euros los deja en 300,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $300.01 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Cap_Absorbs_Large_Expense:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Cap_Absorbs_Large_Expense:
  # El tope es anual y único por declaración, no proporcional al gasto: 1.000,00 euros al 100 %
  # darían 1.000,00 y la deducción se queda en 300,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $1,000.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Cap_Below_With_Thirty_Percent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Cap_Below_With_Thirty_Percent:
  # El mismo tope con el porcentaje general: 30 % de 999,90 = 299,97, por debajo de 300,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $999.90 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $299.97
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Cap_At_With_Thirty_Percent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Cap_At_With_Thirty_Percent:
  # El tope exacto con el porcentaje general: 30 % de 1.000,00 = 300,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $1,000.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Cap_Above_With_Thirty_Percent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Cap_Above_With_Thirty_Percent:
  # El tope por encima con el porcentaje general: 30 % de 1.000,10 = 300,03, que el límite deja en
  # 300,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $1,000.10 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```

### Art. 32.17 — prorrateo por partes iguales del importe y del límite

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Proration_Two_Taxpayers:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Proration_Two_Taxpayers:
  # «las cantidades satisfechas y el límite de la misma se prorratearán por partes iguales»: con dos
  # contribuyentes con derecho, 600,00 euros de gasto al 100 % dan 300,00 de cantidad y el límite
  # queda en 150,00, que es lo que se deduce.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $600.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Proration_Three_Taxpayers:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Proration_Three_Taxpayers:
  # Con tres contribuyentes con derecho: 900,00 euros al 100 % son 300,00 de cantidad y 100,00 de
  # límite, de modo que la deducción es 100,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $900.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Proration_Below_Cap:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Proration_Below_Cap:
  # El prorrateo sin tope de por medio: 30 % de 500,00 = 150,00 entre dos contribuyentes son 75,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $500.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.sport_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Proration_Rounds_Once:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Proration_Rounds_Once:
  # El porcentaje y el prorrateo se arrastran en `decimal`: el 30 % de 100,01 es 30,003 y su tercera
  # parte 10,001, que se convierte a `money` una sola vez al final de la cadena (ADR 003 §3.d.1):
  # 10,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.01 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.sport_deduction = $10.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Proration_And_Cap_Together:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Proration_And_Cap_Together:
  # Dos personas al 100 % (600,00 y 200,00) y dos contribuyentes con derecho: la cantidad es
  # 800,00 / 2 = 400,00 y el límite prorrateado 150,00, de modo que se deduce 150,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $600.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }; LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Proration_Seven_Cap_Rounds:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Proration_Seven_Cap_Rounds:
  # Caso discriminante del reparto del tope con un divisor que no da un céntimo exacto: siete
  # contribuyentes con derecho, tope prorrateado 300,00 / 7 = 42,857142…, que se convierte a `money`
  # una sola vez y da 42,86. El 100 % de 1.000,00 son 1.000,00 de cantidad y su séptima parte
  # 142,857142…, así que decide el tope. Un tope que no se prorrateara daría 300,00; el valor solo
  # baja a 42,85 truncando, y ADR 003 §3.e.1 reserva el truncamiento para el art. 80.2 LIRPF
  # (ADR 003 §3.d.1 y decisión 4).
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $1,000.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.sport_deduction = $42.86
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Proration_Seven_Below_Cap:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Proration_Seven_Below_Cap:
  # El mismo divisor con el tope por encima de la cantidad: 30 % de 701,00 = 210,30 y su séptima
  # parte 30,042857…, que se convierte a `money` una sola vez y da 30,04, por debajo de los 42,86
  # del tope prorrateado.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $701.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.sport_deduction = $30.04
```

### Art. 32.17 — clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Zero_Divisor:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Zero_Divisor:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` tiene la precondición `>= 1` y el `scope` la
  # blinda con `Integer.max of (…, 1)` (ADR 003 §4.4), así que un cero fuera de contrato no divide
  # por cero y la deducción es la del contribuyente único: 100,00 al 100 %.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Empty_List:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Empty_List:
  # Clase `empty_and_singleton_list`, extremo vacío: sin personas con gasto no hay base y la
  # deducción es `$0.00`, sin regla aparte.
  definition result.expenses equals []
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Singleton_List:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Singleton_List:
  # Clase `empty_and_singleton_list`, extremo de un elemento: una sola persona mayor de 65 años con
  # 100,00 de gasto da 100,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Zero_Expense:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Zero_Expense:
  # `$0` se prueba en `$0.00`: sin gasto no hay deducción.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $0.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_One_Cent_Expense:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_One_Cent_Expense:
  # `$0` se prueba en `$0.01`: el 30 % de un céntimo es 0,003, que redondeado al céntimo es `$0.00`.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $0.01 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Negative_Expense:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Negative_Expense:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio y no puede
  # convertirse en una deducción negativa (ADR 003 §4.1), así que la salida es `$0.00` y no
  # -15,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: -$50.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Negative_And_Positive_Expenses:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Negative_And_Positive_Expenses:
  # El suelo `$0` es de cada sumando (ADR 003 §4.1): la persona con -50,00 aporta 0,00 y la persona
  # con 100,00 aporta 30,00, de modo que la deducción es 30,00 y no 15,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: -$50.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }; LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Before_2023:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Before_2023:
  # Clase `boundary_dates`: la deducción tiene efectos desde el 1 de enero de 2023, así que un
  # período que se devenga el 31 de diciembre de 2022 no la origina: `$0.00` aunque haya 100,00 de
  # gasto.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2022-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_From_2023_01_01:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_From_2023_01_01:
  # El primer día con derecho: la fecha de devengo del 1 de enero de 2023 (ADR 003 §1.1, «a partir
  # de» con el umbral como primer día) ya devenga la deducción: 100,00 al 100 %.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2023-01-01|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Day_After_2023_01_01:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Day_After_2023_01_01:
  # Un día después del umbral de efectos: 2 de enero de 2023 devenga la deducción igual que el
  # primero: 100,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2023-01-02|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_End_Of_Month_Accrual:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_End_Of_Month_Accrual:
  # La fecha de devengo de fin de año —fin de mes en el calendario— no altera el cálculo: 30 % de
  # 100,00 = 30,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $30.00
```

### Art. 32.17 — varias personas en la misma declaración

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Cap_On_The_Sum:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Cap_On_The_Sum:
  # El tope de 300 euros es único por declaración y se aplica a la suma: dos personas mayores de 65
  # años con 200,00 cada una darían 400,00 y la deducción se queda en 300,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }; LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_17_Mixed_People:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Art32_17_Mixed_People:
  # Cada persona lleva su propio porcentaje: 200,00 al 100 % (200,00) y 100,00 al 30 % (30,00) suman
  # 230,00, por debajo del tope.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }; LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $230.00
```

### Art. 32.18 — el 50 % de los gastos

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Half:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Half:
  # Art. 32.18: el 50 % de 1.000,00 euros de gastos de diagnóstico y tratamiento de la ELA es 500,00.
  definition result.amounts_paid equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Two_Thousand:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Two_Thousand:
  # El 50 % de 2.000,00 euros es 1.000,00, todavía por debajo del límite.
  definition result.amounts_paid equals $2,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $1,000.00
```

### Art. 32.18 — frontera del tope de 2.000 euros

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Cap_Below:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Cap_Below:
  # Frontera inferior del tope de 2.000 euros: el 50 % de 3.999,98 euros es 1.999,99, que se cobra
  # íntegro.
  definition result.amounts_paid equals $3,999.98
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $1,999.99
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Cap_At_Threshold:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Cap_At_Threshold:
  # El tope exacto: el 50 % de 4.000,00 euros son 2.000,00.
  definition result.amounts_paid equals $4,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Cap_Above:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Cap_Above:
  # Frontera superior del tope: el 50 % de 4.000,02 euros son 2.000,01 antes de acotar y el límite
  # de 2.000 euros anuales los deja en 2.000,00.
  definition result.amounts_paid equals $4,000.02
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Cap_Half_Cent_Above:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Cap_Half_Cent_Above:
  # El céntimo que decide: el 50 % de 4.000,01 euros es 2.000,005, que redondeado al céntimo es
  # 2.000,01 y el tope devuelve a 2.000,00.
  definition result.amounts_paid equals $4,000.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Cap_Absorbs_Large_Expense:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Cap_Absorbs_Large_Expense:
  # El tope es anual y no proporcional al gasto: el 50 % de 10.000,00 serían 5.000,00 y la deducción
  # se queda en 2.000,00.
  definition result.amounts_paid equals $10,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $2,000.00
```

### Art. 32.18 — prorrateo por partes iguales del importe y del límite

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Proration_Two_Taxpayers:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Proration_Two_Taxpayers:
  # «las cantidades satisfechas y el límite de la misma se prorratearán por partes iguales»:
  # 1.000,00 euros de gasto entre dos contribuyentes con derecho son 500,00 de cantidad y 1.000,00 de
  # límite, de modo que se deduce 250,00.
  definition result.amounts_paid equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ela_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Proration_Two_And_Cap:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Proration_Two_And_Cap:
  # Con dos contribuyentes y el tope a la vista: el 50 % de 4.000,00 es 2.000,00, la mitad son
  # 1.000,00 y el límite prorrateado también 1.000,00.
  definition result.amounts_paid equals $4,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ela_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Proration_Three_Cap_Rounds:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Proration_Three_Cap_Rounds:
  # Con tres contribuyentes: el 50 % de 12.000,00 es 6.000,00 y su tercera parte 2.000,00, mientras
  # el límite prorrateado es 2.000,00 / 3 = 666,666…, que se redondea una sola vez a 666,67. La
  # deducción es 666,67.
  definition result.amounts_paid equals $12,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.ela_deduction = $666.67
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Proration_Four_Cap:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Proration_Four_Cap:
  # Con cuatro contribuyentes: el 50 % de 8.000,00 es 4.000,00 y su cuarta parte 1.000,00, pero el
  # límite prorrateado es 500,00, que es lo que se deduce.
  definition result.amounts_paid equals $8,000.00
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.ela_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Proration_Seven_Cap_Rounds:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Proration_Seven_Cap_Rounds:
  # Caso discriminante del tope con un divisor de céntimo inexacto: siete contribuyentes con
  # derecho, límite prorrateado 2.000,00 / 7 = 285,714285…, que se convierte a `money` una sola vez y
  # da 285,71. El 50 % de 4.500,00 es 2.250,00 y su séptima parte 321,428571…, así que decide el
  # tope. Un tope no prorrateado daría 2.000,00 (ADR 003 §3.d.1 y decisión 4).
  definition result.amounts_paid equals $4,500.00
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.ela_deduction = $285.71
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Proration_Seven_Below_Cap:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Proration_Seven_Below_Cap:
  # El mismo divisor con el tope por encima: el 50 % de 1.000,00 es 500,00 y su séptima parte
  # 71,428571…, que se convierte a `money` una sola vez y da 71,43, por debajo de los 285,71 del
  # límite prorrateado.
  definition result.amounts_paid equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.ela_deduction = $71.43
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Proration_Below_Cap:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Proration_Below_Cap:
  # Prorrateo sin tope de por medio: el 50 % de 3.000,00 es 1.500,00 y su mitad 750,00.
  definition result.amounts_paid equals $3,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ela_deduction = $750.00
```

### Art. 32.18 — clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Zero_Divisor:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Zero_Divisor:
  # Clase `zero_divisor`: el divisor se acota con `Integer.max of (…, 1)` (ADR 003 §4.4), así que
  # `taxpayers_sharing_deduction` fuera de contrato en 0 no divide por cero: 1.000,00 al 50 % dan
  # 500,00.
  definition result.amounts_paid equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.ela_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Zero_Expense:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Zero_Expense:
  # `$0` se prueba en `$0.00`: sin gasto no hay deducción.
  definition result.amounts_paid equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_One_Cent_Expense:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_One_Cent_Expense:
  # `$0` se prueba en `$0.01`: el 50 % de un céntimo es 0,005, que redondeado al céntimo alejándose
  # de cero es `$0.01`.
  definition result.amounts_paid equals $0.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2LR12_Art32_18_Negative_Expense:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Art32_18_Negative_Expense:
  # Clase `negative_money`: un gasto negativo es un dato fuera de dominio y no puede convertirse en
  # una deducción negativa (ADR 003 §4.1), así que la salida es `$0.00` y no -50,00.
  definition result.amounts_paid equals -$100.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $0.00
```
