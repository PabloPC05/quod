> Using Canarias_deduction_limits
> Using Fiscal_types

# Tests (Coder) — W2-CA-03 Normas comunes de las deducciones: renta, ayudas públicas y límite conjunto

Cubre las cuatro fronteras del ticket, cada una en sus tres puntos: **46.455,00 euros** (art. 10.2 y
art. 15.1.a), en `$46,454.99`, `$46,455.00` y `$46,455.01`; **61.770,00 euros** (la misma pareja en
tributación conjunta del art. 10.2), en `$61,769.99`, `$61,770.00` y `$61,770.01`; el **incremento de
15.315,00 euros** del art. 15.1.a), que se prueba sumado a los 46.455,00 del umbral individual
—`$15,314.99`, `$15,315.00` y `$15,315.01` dan 61.769,99, 61.770,00 y 61.770,01, las tres orillas del
umbral de la conjunta—; y el suelo **`$0`** del art. 18.1, probado en `$0` y en `$0.01`.

Las dos clases de entrada del ticket están cubiertas:

- `negative_money`: una base imponible negativa —arts. 48.a y 49 LIRPF, que conservan el signo— cumple
  siempre el límite de renta, porque el módulo no la recorta (ADR 003 §4.1); en cambio, la base de la
  deducción del art. 18.3 y cada sumando del art. 18.1 sí se acotan en `$0`, porque son minoraciones y
  nunca pueden ser negativas.
- `empty_and_singleton_list`: el art. 18.1 suma una lista, y se prueban los dos extremos del recorrido,
  la lista vacía (`[]`, contribuyente sin deducciones) y la lista de un solo importe (`[$1,000.00]`).

## 1. Art. 17 y art. 10.2 — 46.455,00 euros en tributación individual

```catala
#[test]
declaration scope Test_W2CA03_Individual_One_Cent_Below_The_46_455_Limit:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Individual_One_Cent_Below_The_46_455_Limit:
  # Frontera `u - 0,01`: 46.454,99 euros de base imponible (general más ahorro) quedan por debajo del
  # umbral del art. 10.2 en tributación individual y el contribuyente conserva la deducción.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2CA03_Individual_At_The_46_455_Limit:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Individual_At_The_46_455_Limit:
  # Frontera `u`: «no hayan obtenido rentas … por importe superior a 46.455 euros» deja dentro el
  # importe exacto (ADR 003 §1.1), así que 46.455,00 euros conservan el derecho.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2CA03_Individual_One_Cent_Above_The_46_455_Limit:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Individual_One_Cent_Above_The_46_455_Limit:
  # Frontera `u + 0,01`: 46.455,01 euros superan el umbral y la deducción no procede.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  assertion result.income_limit_met = false

#[test]
declaration scope Test_W2CA03_Individual_Base_Split_At_The_Limit:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Individual_Base_Split_At_The_Limit:
  # Art. 17: lo que se compara es la suma de la base imponible general y la del ahorro, no una sola de
  # ellas. 30.000,00 + 16.455,00 son los 46.455,00 exactos del umbral.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2CA03_Individual_Base_Split_One_Cent_Above:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Individual_Base_Split_One_Cent_Above:
  # Las dos bases repartidas: 30.000,00 + 16.455,01 superan el umbral aunque ninguna de las dos, por
  # separado, se acerque a él.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.01
  assertion result.income_limit_met = false

#[test]
declaration scope Test_W2CA03_Individual_Zero_Rents:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Individual_Zero_Rents:
  # El extremo inferior del umbral: sin rentas no hay nada que supere los 46.455,00 euros.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  assertion result.income_limit_met = true
```

## 2. Art. 10.2 — 61.770,00 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2CA03_Joint_One_Cent_Below_The_61_770_Limit:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Joint_One_Cent_Below_The_61_770_Limit:
  # Frontera `u - 0,01`: 61.769,99 euros de la declaración conjunta quedan por debajo de los 61.770,00
  # que el art. 10.2 fija para la unidad familiar.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2CA03_Joint_At_The_61_770_Limit:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Joint_At_The_61_770_Limit:
  # Frontera `u`: el importe exacto del umbral de la conjunta conserva el derecho.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2CA03_Joint_One_Cent_Above_The_61_770_Limit:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Joint_One_Cent_Above_The_61_770_Limit:
  # Frontera `u + 0,01`: 61.770,01 euros superan el umbral de la unidad familiar.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.01
  assertion result.income_limit_met = false

#[test]
declaration scope Test_W2CA03_Individual_Above_The_Individual_Limit_Is_Out:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Individual_Above_The_Individual_Limit_Is_Out:
  # Las dos modalidades no comparten umbral: 61.770,00 euros caben en la conjunta y no en la
  # individual, donde el límite es de 46.455,00.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  assertion result.income_limit_met = false

#[test]
declaration scope Test_W2CA03_Joint_Above_The_Individual_Limit_Is_In:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Joint_Above_The_Individual_Limit_Is_In:
  # El céntimo que en individual queda fuera —46.455,01— entra en la conjunta, con 15.314,99 euros de
  # margen hasta su propio umbral.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  assertion result.income_limit_met = true
```

## 3. Art. 15.1.a) — el incremento de 15.315,00 euros que compone el umbral de la conjunta

```catala
#[test]
declaration scope Test_W2CA03_Joint_Increment_One_Cent_Below_15_315:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Joint_Increment_One_Cent_Below_15_315:
  # Art. 15.1.a): «Este importe se incrementará en 15.315 euros en el supuesto de opción por la
  # tributación conjunta». Con 46.455,00 euros de base general y 15.314,99 de incremento la suma es
  # 61.769,99, un céntimo por debajo del umbral de la conjunta.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,314.99
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2CA03_Joint_Increment_At_15_315:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Joint_Increment_At_15_315:
  # Frontera `u` del incremento: 46.455,00 + 15.315,00 = 61.770,00, el umbral exacto que repite el
  # art. 10.2 para la unidad familiar.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,315.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2CA03_Joint_Increment_One_Cent_Above_15_315:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Joint_Increment_One_Cent_Above_15_315:
  # Frontera `u + 0,01` del incremento: 46.455,00 + 15.315,01 = 61.770,01 quedan fuera del umbral.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,315.01
  assertion result.income_limit_met = false
```

## 4. Art. 18.3 — la base de la deducción se minora con las ayudas exentas

```catala
#[test]
declaration scope Test_W2CA03_Aid_Base_Without_Aids:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase

scope Test_W2CA03_Aid_Base_Without_Aids:
  # Sin ayudas públicas la base de la deducción es el gasto íntegro.
  definition result.gross_deductible_expenses equals $3,000.00
  definition result.exempt_public_aid_covering_expenses equals $0.00
  assertion result.deductible_base = $3,000.00

#[test]
declaration scope Test_W2CA03_Aid_Base_Partially_Covered:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase

scope Test_W2CA03_Aid_Base_Partially_Covered:
  # Art. 18.3: «se minorarán en el importe de las ayudas … que cubran la totalidad o parte de los
  # gastos». 3.000,00 − 1.000,00.
  definition result.gross_deductible_expenses equals $3,000.00
  definition result.exempt_public_aid_covering_expenses equals $1,000.00
  assertion result.deductible_base = $2,000.00

#[test]
declaration scope Test_W2CA03_Aid_Base_Fully_Covered:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase

scope Test_W2CA03_Aid_Base_Fully_Covered:
  # La ayuda cubre la totalidad del gasto: la base queda en cero, no en un importe negativo.
  definition result.gross_deductible_expenses equals $3,000.00
  definition result.exempt_public_aid_covering_expenses equals $3,000.00
  assertion result.deductible_base = $0.00

#[test]
declaration scope Test_W2CA03_Aid_Base_Aid_One_Cent_Above_The_Expense:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase

scope Test_W2CA03_Aid_Base_Aid_One_Cent_Above_The_Expense:
  # Un céntimo más de ayuda que de gasto: la resta daría −0,01 y el suelo en `$0` la deja en cero
  # (ADR 003 §4.1, regla de las deducciones).
  definition result.gross_deductible_expenses equals $3,000.00
  definition result.exempt_public_aid_covering_expenses equals $3,000.01
  assertion result.deductible_base = $0.00

#[test]
declaration scope Test_W2CA03_Aid_Base_Zero_Expense:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase

scope Test_W2CA03_Aid_Base_Zero_Expense:
  # Frontera `$0`: sin gasto que dé derecho a la deducción no hay base.
  definition result.gross_deductible_expenses equals $0.00
  definition result.exempt_public_aid_covering_expenses equals $0.00
  assertion result.deductible_base = $0.00

#[test]
declaration scope Test_W2CA03_Aid_Base_One_Cent_Expense:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase

scope Test_W2CA03_Aid_Base_One_Cent_Expense:
  # Frontera `$0.01`: el céntimo de gasto es base de deducción y no se pierde.
  definition result.gross_deductible_expenses equals $0.01
  definition result.exempt_public_aid_covering_expenses equals $0.00
  assertion result.deductible_base = $0.01

#[test]
declaration scope Test_W2CA03_Aid_Base_Negative_Expense:
  output result scope Canarias_deduction_limits.CanariasAidReducedDeductionBase

scope Test_W2CA03_Aid_Base_Negative_Expense:
  # Clase `negative_money`: un gasto negativo es un dato fuera de dominio y no puede convertir la base
  # de la deducción en una minoración negativa; el suelo en `$0` la deja en cero (ADR 003 §4.1).
  definition result.gross_deductible_expenses equals -$1,000.00
  definition result.exempt_public_aid_covering_expenses equals $0.00
  assertion result.deductible_base = $0.00
```

## 5. Art. 18.1 — la suma de las deducciones acotada a la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2CA03_Total_Empty_List:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Empty_List:
  # Clase `empty_and_singleton_list`, extremo inferior: el contribuyente no aplica ninguna deducción y
  # la suma de una lista vacía es cero, sin regla aparte.
  definition result.regional_deductions equals []
  definition result.regional_gross_tax equals $5,000.00
  assertion result.applied_regional_deductions_total = $0.00

#[test]
declaration scope Test_W2CA03_Total_Singleton_List:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Singleton_List:
  # Clase `empty_and_singleton_list`, extremo superior: una sola deducción que cabe en la cuota.
  definition result.regional_deductions equals [$1,000.00]
  definition result.regional_gross_tax equals $5,000.00
  assertion result.applied_regional_deductions_total = $1,000.00

#[test]
declaration scope Test_W2CA03_Total_Two_Deductions_Fit_In_The_Gross_Tax:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Two_Deductions_Fit_In_The_Gross_Tax:
  # 300,00 + 700,00 = 1.000,00, por debajo de una cuota íntegra de 5.000,00.
  definition result.regional_deductions equals [$300.00; $700.00]
  definition result.regional_gross_tax equals $5,000.00
  assertion result.applied_regional_deductions_total = $1,000.00

#[test]
declaration scope Test_W2CA03_Total_Sum_Exactly_Equals_The_Gross_Tax:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Sum_Exactly_Equals_The_Gross_Tax:
  # Frontera `u` del límite: la suma igual a la cuota íntegra autonómica cabe entera.
  definition result.regional_deductions equals [$600.00; $400.00]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $1,000.00

#[test]
declaration scope Test_W2CA03_Total_Sum_One_Cent_Above_The_Gross_Tax:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Sum_One_Cent_Above_The_Gross_Tax:
  # Frontera `u + 0,01`: 600,00 + 400,01 superan la cuota íntegra y la minoración practicada es la
  # cuota, no la suma.
  definition result.regional_deductions equals [$600.00; $400.01]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $1,000.00

#[test]
declaration scope Test_W2CA03_Total_Sum_One_Cent_Below_The_Gross_Tax:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Sum_One_Cent_Below_The_Gross_Tax:
  # Frontera `u - 0,01`: 999,99 caben íntegros y el tope no recorta nada.
  definition result.regional_deductions equals [$600.00; $399.99]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_regional_deductions_total = $999.99

#[test]
declaration scope Test_W2CA03_Total_Gross_Tax_Zero:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Gross_Tax_Zero:
  # Frontera `$0` del art. 18.1: sin cuota íntegra autonómica no hay nada que minorar.
  definition result.regional_deductions equals [$500.00]
  definition result.regional_gross_tax equals $0.00
  assertion result.applied_regional_deductions_total = $0.00

#[test]
declaration scope Test_W2CA03_Total_Gross_Tax_One_Cent:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Gross_Tax_One_Cent:
  # Frontera `$0.01`: el céntimo de cuota íntegra acota la deducción a ese céntimo.
  definition result.regional_deductions equals [$500.00]
  definition result.regional_gross_tax equals $0.01
  assertion result.applied_regional_deductions_total = $0.01

#[test]
declaration scope Test_W2CA03_Total_Negative_Gross_Tax:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Negative_Gross_Tax:
  # Clase `negative_money`: una cuota íntegra negativa no deja nada que minorar y el tope se acota en
  # `$0` en lugar de convertir la deducción en un aumento de cuota (ADR 003 §4.1).
  definition result.regional_deductions equals [$500.00]
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.applied_regional_deductions_total = $0.00

#[test]
declaration scope Test_W2CA03_Total_Negative_Deduction_In_The_List:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Negative_Deduction_In_The_List:
  # Clase `negative_money` en un sumando: −100,00 no resta de los 200,00 de la otra deducción, porque
  # cada sumando se acota en `$0` por separado antes de sumar (ADR 003 §4.1).
  definition result.regional_deductions equals [-$100.00; $200.00]
  definition result.regional_gross_tax equals $5,000.00
  assertion result.applied_regional_deductions_total = $200.00

#[test]
declaration scope Test_W2CA03_Total_Two_Five_Hundred_Caps_Of_The_Household_Deductions:
  output result scope Canarias_deduction_limits.CanariasDeductionsTotalLimit

scope Test_W2CA03_Total_Two_Five_Hundred_Caps_Of_The_Household_Deductions:
  # Caso de control del ADR 006 §3: las dos deducciones del 20 % sobre las mismas cuotas de la
  # Seguridad Social del empleado del hogar son compatibles y cada una lleva su propio tope de 500,00
  # euros; su suma —1.000,00— es la que se compara con la cuota íntegra autonómica del art. 18.1.
  definition result.regional_deductions equals [$500.00; $500.00]
  definition result.regional_gross_tax equals $5,000.00
  assertion result.applied_regional_deductions_total = $1,000.00
```

## 6. Art. 17 — bases negativas que cumplen el límite de renta

```catala
#[test]
declaration scope Test_W2CA03_Individual_Negative_Tax_Base:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Individual_Negative_Tax_Base:
  # Clase `negative_money`: el art. 17 remite a los arts. 48 y 49 LIRPF, que conservan el signo de una
  # base negativa; una base de −10.000,00 no supera los 46.455,00 euros y el límite se cumple.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2CA03_Individual_Both_Bases_Negative:
  output result scope Canarias_deduction_limits.CanariasDeductionIncomeLimit

scope Test_W2CA03_Individual_Both_Bases_Negative:
  # Las dos bases negativas: la suma es −50.000,00 y el módulo la conserva (no la recorta) porque solo
  # la deducción se acota en `$0`, no la base (ADR 003 §4.1).
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$40,000.00
  assertion result.income_limit_met = true
```
