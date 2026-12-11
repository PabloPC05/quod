> Using Cantabria_health_expense_deductions
> Using Fiscal_types

# Tests de frontera — W2-CB-06. Deducciones por gastos de enfermedad: honorarios sanitarios,
# enfermedades raras y esclerosis lateral amiotrófica (art. 2.7)

Los umbrales en dinero del ticket —22.946 y 31.485 euros de base liquidable, y los topes de 500,
600/700/800/900, 1.000, 1.200 y 2.000 euros— se prueban en `u-0.01`, `u` y `u+0.01`. Los umbrales
de los topes no son alcanzables como importe final por arriba (el propio tope los devuelve al
importe legal), así que su `u±0.01` se mide sobre la base que hace que el producto sin tope quede a
un céntimo por debajo y por encima de él: 5.000,00 euros de honorarios con el 10 % y el tope de 500,
5.000,00 euros de gasto con el 20 % y el tope de 1.000 (6.000,00 en conjunta con el de 1.200) y
4.000,00 euros de gasto con el 50 % y el tope de 2.000.

Los dos porcentajes que deciden el importe —10 %, 20 % y 50 %— no son umbrales de decisión
monetarios: se fijan en el valor exacto del tope y en los dos céntimos de base que los cruzan. El 65
% de discapacidad del art. 2.7.1 se prueba por el número de declarantes que lo acreditan (0, 1 y 2),
que es lo que la entrada del módulo representa, y con el incremento individual acotado a uno.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con honorarios y gastos
negativos que dejan la deducción en `$0` (ADR 003 §4.1); y `zero_divisor`, con
`taxpayers_with_right_for_same_expenses` a 0 en los dos `scope` que prorratean, protegido con
`Integer.max of (…, 1)`.

El caso base `$0` y `$0.01` de cada una de las tres bases está en los tests `_Base_Cero` y
`_Base_Un_Centimo` de cada artículo. Todos los importes esperados están calculados a mano desde el
art. 2.7 de la Ley de Cantabria 6/2008, sin ejecutar el módulo.

## Artículo 2.7.1. Honorarios profesionales por servicios sanitarios


  # `$0` de honorarios: el 10 % es 0 y no llega al céntimo.
```catala
#[test]
declaration scope Test_W2CB06_1_1_Base_Cero:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_1_Base_Cero:
  definition result.health_service_fees_paid equals $0
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.health_expense_deduction = $0.00
```

  # `$0.01` de honorarios: el 10 % son 0,001 euros, que la conversión única a `money`
  # redondea a 0,00 (ADR 003 §3.d.1).
```catala
#[test]
declaration scope Test_W2CB06_1_2_Base_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_2_Base_Un_Centimo:
  definition result.health_service_fees_paid equals $0.01
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.health_expense_deduction = $0.00
```

  # u-0.01 del tope de 500 euros: 10 % de 4.999,90 = 499,99, un céntimo por debajo del tope.
```catala
#[test]
declaration scope Test_W2CB06_1_3_Tope_Quinientos_Menos_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_3_Tope_Quinientos_Menos_Un_Centimo:
  definition result.health_service_fees_paid equals $4,999.90
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.health_expense_deduction = $499.99
```

  # u del tope: 10 % de 5.000,00 = 500,00 exactos.
```catala
#[test]
declaration scope Test_W2CB06_1_4_Tope_Quinientos_Exacto:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_4_Tope_Quinientos_Exacto:
  definition result.health_service_fees_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.health_expense_deduction = $500.00
```

  # u+0.01 del tope: 10 % de 5.000,10 = 500,01, que el límite anual devuelve a 500,00.
```catala
#[test]
declaration scope Test_W2CB06_1_5_Tope_Quinientos_Mas_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_5_Tope_Quinientos_Mas_Un_Centimo:
  definition result.health_service_fees_paid equals $5,000.10
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.health_expense_deduction = $500.00
```

  # Sin contribuyente con el 65 % acreditado el tope individual es de 500 euros.
```catala
#[test]
declaration scope Test_W2CB06_1_6_Discapacidad_Individual_Cero:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_6_Discapacidad_Individual_Cero:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.health_expense_deduction = $500.00
```

  # Un contribuyente con el 65 %: 500 + 100 = 600 euros de tope.
```catala
#[test]
declaration scope Test_W2CB06_1_7_Discapacidad_Individual_Uno:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_7_Discapacidad_Individual_Uno:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.health_expense_deduction = $600.00
```

  # Entrada fuera de dominio en tributación individual (nota 2): el incremento del párrafo
  # tercero es único, así que dos declarantes con el 65 % no duplican el tope.
```catala
#[test]
declaration scope Test_W2CB06_1_8_Discapacidad_Individual_Dos_Acotada:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_8_Discapacidad_Individual_Dos_Acotada:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 2
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.health_expense_deduction = $600.00
```

  # Tributación conjunta sin discapacidad acreditada: tope de 700 euros.
```catala
#[test]
declaration scope Test_W2CB06_1_9_Discapacidad_Conjunta_Cero:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_9_Discapacidad_Conjunta_Cero:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $30,000
  assertion result.health_expense_deduction = $700.00
```

  # u: un declarante con el 65 % en conjunta: 700 + 100 = 800 euros.
```catala
#[test]
declaration scope Test_W2CB06_1_10_Discapacidad_Conjunta_Uno:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_10_Discapacidad_Conjunta_Uno:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  definition result.taxpayer_income_minus_allowance equals $30,000
  assertion result.health_expense_deduction = $800.00
```

  # u+1: dos declarantes con el 65 % en conjunta: 700 + 2 x 100 = 900 euros.
```catala
#[test]
declaration scope Test_W2CB06_1_11_Discapacidad_Conjunta_Dos:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_11_Discapacidad_Conjunta_Dos:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  definition result.taxpayer_income_minus_allowance equals $30,000
  assertion result.health_expense_deduction = $900.00
```

  # u-0.01 del umbral de 22.946 euros: la deducción se practica.
```catala
#[test]
declaration scope Test_W2CB06_1_12_Base_Liquidable_Individual_Menos_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_12_Base_Liquidable_Individual_Menos_Un_Centimo:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  assertion result.health_expense_deduction = $500.00
```

  # u del umbral: «inferior a» es `<` (ADR 003 §1.1), así que 22.946,00 exactos no dan derecho.
```catala
#[test]
declaration scope Test_W2CB06_1_13_Base_Liquidable_Individual_Exacta:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_13_Base_Liquidable_Individual_Exacta:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  assertion result.health_expense_deduction = $0.00
```

  # u+0.01 del umbral individual: tampoco.
```catala
#[test]
declaration scope Test_W2CB06_1_14_Base_Liquidable_Individual_Mas_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_14_Base_Liquidable_Individual_Mas_Un_Centimo:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $22,946.01
  assertion result.health_expense_deduction = $0.00
```

  # u-0.01 del umbral de 31.485 euros en conjunta: la deducción se practica.
```catala
#[test]
declaration scope Test_W2CB06_1_15_Base_Liquidable_Conjunta_Menos_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_15_Base_Liquidable_Conjunta_Menos_Un_Centimo:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  assertion result.health_expense_deduction = $700.00
```

  # u del umbral conjunto: 31.485,00 exactos quedan fuera.
```catala
#[test]
declaration scope Test_W2CB06_1_16_Base_Liquidable_Conjunta_Exacta:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_16_Base_Liquidable_Conjunta_Exacta:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  assertion result.health_expense_deduction = $0.00
```

  # u+0.01 del umbral conjunto: sin deducción.
```catala
#[test]
declaration scope Test_W2CB06_1_17_Base_Liquidable_Conjunta_Mas_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_17_Base_Liquidable_Conjunta_Mas_Un_Centimo:
  definition result.health_service_fees_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  assertion result.health_expense_deduction = $0.00
```

  # Gasto negativo: la base se acota en `$0` y la deducción no resta (ADR 003 §4.1).
```catala
#[test]
declaration scope Test_W2CB06_1_18_Honorarios_Negativos:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_W2CB06_1_18_Honorarios_Negativos:
  definition result.health_service_fees_paid equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.health_expense_deduction = $0.00
```


## Artículo 2.7.2. Enfermedades raras


  # `$0` de gasto: el 20 % es 0.
```catala
#[test]
declaration scope Test_W2CB06_2_1_Base_Cero:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_1_Base_Cero:
  definition result.rare_disease_expenses_paid equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.rare_disease_expense_deduction = $0.00
```

  # `$0.01` de gasto: el 20 % son 0,002 euros, que la conversión única redondea a 0,00.
```catala
#[test]
declaration scope Test_W2CB06_2_2_Base_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_2_Base_Un_Centimo:
  definition result.rare_disease_expenses_paid equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.rare_disease_expense_deduction = $0.00
```

  # u-0.01 del tope de 1.000 euros: 20 % de 4.999,90 = 999,98.
```catala
#[test]
declaration scope Test_W2CB06_2_3_Tope_Mil_Menos_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_3_Tope_Mil_Menos_Un_Centimo:
  definition result.rare_disease_expenses_paid equals $4,999.90
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.rare_disease_expense_deduction = $999.98
```

  # u del tope: 20 % de 5.000,00 = 1.000,00 exactos.
```catala
#[test]
declaration scope Test_W2CB06_2_4_Tope_Mil_Exacto:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_4_Tope_Mil_Exacto:
  definition result.rare_disease_expenses_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.rare_disease_expense_deduction = $1,000.00
```

  # u+0.01 del tope: 20 % de 5.000,10 = 1.000,02, que el límite anual devuelve a 1.000,00.
```catala
#[test]
declaration scope Test_W2CB06_2_5_Tope_Mil_Mas_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_5_Tope_Mil_Mas_Un_Centimo:
  definition result.rare_disease_expenses_paid equals $5,000.10
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.rare_disease_expense_deduction = $1,000.00
```

  # u-0.01 del tope de 1.200 euros en conjunta: 20 % de 5.999,90 = 1.199,98.
```catala
#[test]
declaration scope Test_W2CB06_2_6_Tope_Conjunto_Menos_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_6_Tope_Conjunto_Menos_Un_Centimo:
  definition result.rare_disease_expenses_paid equals $5,999.90
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $30,000
  assertion result.rare_disease_expense_deduction = $1,199.98
```

  # u del tope conjunto: 20 % de 6.000,00 = 1.200,00 exactos.
```catala
#[test]
declaration scope Test_W2CB06_2_7_Tope_Conjunto_Exacto:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_7_Tope_Conjunto_Exacto:
  definition result.rare_disease_expenses_paid equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $30,000
  assertion result.rare_disease_expense_deduction = $1,200.00
```

  # u+0.01 del tope conjunto: 20 % de 6.000,10 = 1.200,02, devuelto a 1.200,00.
```catala
#[test]
declaration scope Test_W2CB06_2_8_Tope_Conjunto_Mas_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_8_Tope_Conjunto_Mas_Un_Centimo:
  definition result.rare_disease_expenses_paid equals $6,000.10
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $30,000
  assertion result.rare_disease_expense_deduction = $1,200.00
```

  # Tope de 1.000 euros repartido por partes iguales entre los dos contribuyentes declarantes
  # con derecho (nota 4): 1.000,00 / 2 = 500,00 cada uno.
```catala
#[test]
declaration scope Test_W2CB06_2_9_Prorrateo_Dos_Declarantes:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_9_Prorrateo_Dos_Declarantes:
  definition result.rare_disease_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 2
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.rare_disease_expense_deduction = $500.00
```

  # 1.000,00 / 3 = 333,333... que la conversión única a `money` redondea a 333,33.
```catala
#[test]
declaration scope Test_W2CB06_2_10_Prorrateo_Tres_Declarantes:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_10_Prorrateo_Tres_Declarantes:
  definition result.rare_disease_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 3
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.rare_disease_expense_deduction = $333.33
```

  # `zero_divisor`: el divisor entra con `Integer.max of (…, 1)`, así que un 0 fuera de dominio
  # deja la deducción entera en manos de un único declarante en lugar de romper el cálculo.
```catala
#[test]
declaration scope Test_W2CB06_2_11_Divisor_Cero:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_11_Divisor_Cero:
  definition result.rare_disease_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.rare_disease_expense_deduction = $1,000.00
```

  # u-0.01 del umbral de 22.946 euros: la deducción se practica.
```catala
#[test]
declaration scope Test_W2CB06_2_12_Base_Liquidable_Individual_Menos_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_12_Base_Liquidable_Individual_Menos_Un_Centimo:
  definition result.rare_disease_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  assertion result.rare_disease_expense_deduction = $1,000.00
```

  # u del umbral: «inferior a» es `<` (ADR 003 §1.1).
```catala
#[test]
declaration scope Test_W2CB06_2_13_Base_Liquidable_Individual_Exacta:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_13_Base_Liquidable_Individual_Exacta:
  definition result.rare_disease_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  assertion result.rare_disease_expense_deduction = $0.00
```

  # u+0.01 del umbral individual: sin deducción.
```catala
#[test]
declaration scope Test_W2CB06_2_14_Base_Liquidable_Individual_Mas_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_14_Base_Liquidable_Individual_Mas_Un_Centimo:
  definition result.rare_disease_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $22,946.01
  assertion result.rare_disease_expense_deduction = $0.00
```

  # u-0.01 del umbral de 31.485 euros en conjunta: la deducción se practica.
```catala
#[test]
declaration scope Test_W2CB06_2_15_Base_Liquidable_Conjunta_Menos_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_15_Base_Liquidable_Conjunta_Menos_Un_Centimo:
  definition result.rare_disease_expenses_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  assertion result.rare_disease_expense_deduction = $1,200.00
```

  # u del umbral conjunto: 31.485,00 exactos quedan fuera.
```catala
#[test]
declaration scope Test_W2CB06_2_16_Base_Liquidable_Conjunta_Exacta:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_16_Base_Liquidable_Conjunta_Exacta:
  definition result.rare_disease_expenses_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  assertion result.rare_disease_expense_deduction = $0.00
```

  # u+0.01 del umbral conjunto: sin deducción.
```catala
#[test]
declaration scope Test_W2CB06_2_17_Base_Liquidable_Conjunta_Mas_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_17_Base_Liquidable_Conjunta_Mas_Un_Centimo:
  definition result.rare_disease_expenses_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  assertion result.rare_disease_expense_deduction = $0.00
```

  # Gasto negativo: la base se acota en `$0` (ADR 003 §4.1).
```catala
#[test]
declaration scope Test_W2CB06_2_18_Gastos_Negativos:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_W2CB06_2_18_Gastos_Negativos:
  definition result.rare_disease_expenses_paid equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000
  assertion result.rare_disease_expense_deduction = $0.00
```


## Artículo 2.7.3. Esclerosis lateral amiotrófica


  # `$0` de gasto: el 50 % es 0.
```catala
#[test]
declaration scope Test_W2CB06_3_1_Base_Cero:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_W2CB06_3_1_Base_Cero:
  definition result.als_expenses_paid equals $0
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $0.00
```

  # `$0.01` de gasto: el 50 % son 0,005 euros, que la conversión única a `money` redondea al
  # alza a 0,01 (medio céntimo exacto, ADR 003 §3.d.1).
```catala
#[test]
declaration scope Test_W2CB06_3_2_Base_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_W2CB06_3_2_Base_Un_Centimo:
  definition result.als_expenses_paid equals $0.01
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $0.01
```

  # u-0.01 del tope de 2.000 euros: 50 % de 3.999,90 = 1.999,95.
```catala
#[test]
declaration scope Test_W2CB06_3_3_Tope_Dos_Mil_Menos_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_W2CB06_3_3_Tope_Dos_Mil_Menos_Un_Centimo:
  definition result.als_expenses_paid equals $3,999.90
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $1,999.95
```

  # u del tope: 50 % de 4.000,00 = 2.000,00 exactos.
```catala
#[test]
declaration scope Test_W2CB06_3_4_Tope_Dos_Mil_Exacto:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_W2CB06_3_4_Tope_Dos_Mil_Exacto:
  definition result.als_expenses_paid equals $4,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $2,000.00
```

  # u+0.01 del tope: 50 % de 4.000,10 = 2.000,05, que el límite anual devuelve a 2.000,00.
```catala
#[test]
declaration scope Test_W2CB06_3_5_Tope_Dos_Mil_Mas_Un_Centimo:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_W2CB06_3_5_Tope_Dos_Mil_Mas_Un_Centimo:
  definition result.als_expenses_paid equals $4,000.10
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $2,000.00
```

  # Tope de 2.000 euros repartido por partes iguales entre los dos contribuyentes declarantes
  # con derecho (nota 4): 2.000,00 / 2 = 1.000,00 cada uno.
```catala
#[test]
declaration scope Test_W2CB06_3_6_Prorrateo_Dos_Declarantes:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_W2CB06_3_6_Prorrateo_Dos_Declarantes:
  definition result.als_expenses_paid equals $8,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 2
  assertion result.als_expense_deduction = $1,000.00
```

  # 2.000,00 / 3 = 666,666... que la conversión única a `money` redondea a 666,67.
```catala
#[test]
declaration scope Test_W2CB06_3_7_Prorrateo_Tres_Declarantes:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_W2CB06_3_7_Prorrateo_Tres_Declarantes:
  definition result.als_expenses_paid equals $8,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 3
  assertion result.als_expense_deduction = $666.67
```

  # `zero_divisor`: el divisor entra con `Integer.max of (…, 1)` y el importe queda entero en un
  # único declarante.
```catala
#[test]
declaration scope Test_W2CB06_3_8_Divisor_Cero:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_W2CB06_3_8_Divisor_Cero:
  definition result.als_expenses_paid equals $8,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 0
  assertion result.als_expense_deduction = $2,000.00
```

  # Gasto negativo: la base se acota en `$0` (ADR 003 §4.1).
```catala
#[test]
declaration scope Test_W2CB06_3_9_Gastos_Negativos:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_W2CB06_3_9_Gastos_Negativos:
  definition result.als_expenses_paid equals -$500.00
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $0.00
```
