> Using Aragon_support_classes_and_autonomy_training_deductions
> Using Fiscal_types

# Tests de frontera (Coder) — W2-AR-12. Deducciones por clases de apoyo o refuerzo y por formación
# para la autonomía y la vida independiente (arts. 110-21 y 110-22)

Los umbrales del ticket son los ocho importes de las tablas del art. 110-21.2 (los mismos del art.
110-22.2) y se prueban en sus tres puntos —`u-0.01`, `u` y `u+0.01`—, con el `0` en `$0` y `$0.01`.
Los dos umbrales restantes del backlog —el 65 por 100 de discapacidad y los 18 años— no son entradas
de estos dos *scope*: la spec congelada entrega `descendants` ya depurada por el llamador, de modo que
se documentan en el módulo y no se prueban aquí.

El límite por descendiente se agota por descendiente: en casi todos los casos basta un descendiente
con un gasto de 4.000,00 euros, cuyo 25 por 100 (1.000,00 euros) supera cualquier tope de la tabla, de
modo que la deducción esperada es exactamente el tope del tramo. Los casos de porcentaje, de redondeo
y de minoración por ayudas usan gastos más pequeños.

Las tres clases de entrada del ticket se cubren así: `empty_and_singleton_list`, con la lista vacía y
con la de un solo descendiente en los dos *scope*; `negative_money`, con un gasto negativo y con una
base imponible general negativa, que conserva su signo y deja la suma de bases por debajo del primer
tramo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1); y `zero_divisor`, con una base imponible general en
`$0`, que es el valor que fija el tramo inferior de la tabla.

Todos los importes están calculados a mano desde el texto de los arts. 110-21 y 110-22, sin ejecutar
el módulo.

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_649999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_649999:
  # Individual sin familia numerosa: `u-0.01` del umbral de 6.500 euros; sigue en la letra b.1) con el tope de 100 euros.
  definition result.general_tax_base equals $6,499.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_6500:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_6500:
  # Individual sin familia numerosa: `u` del umbral de 6.500 euros. La letra b.1) dice «no supere los 6.500 euros», así que el importe exacto entra y el tope es de 100 euros (ADR 003 §1.2).
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_650001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_650001:
  # Individual sin familia numerosa: `u+0.01` del umbral de 6.500 euros; estrena la letra b.2) con el tope de 80 euros.
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_999999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_999999:
  # Individual sin familia numerosa: `u-0.01` del umbral de 10.000 euros, dentro de la letra b.2).
  definition result.general_tax_base equals $9,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_10000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_10000:
  # Individual sin familia numerosa: `u` del umbral de 10.000 euros; la letra b.2) llega «hasta 10.000,00 euros» y el tope sigue siendo de 80 euros.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_1000001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_1000001:
  # Individual sin familia numerosa: `u+0.01` del umbral de 10.000 euros; estrena la letra b.3) con el tope de 50 euros.
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $50
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_1249999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_1249999:
  # Individual sin familia numerosa: `u-0.01` del umbral de 12.500 euros, dentro de la letra b.3).
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $50
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_12500:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_12500:
  # Individual sin familia numerosa: `u` del umbral de acceso de 12.500 euros de la letra b); «no supere» es `<=` y la deducción se practica con el tope de 50 euros.
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $50
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_1250001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_1250001:
  # Individual sin familia numerosa: `u+0.01` del umbral de acceso de 12.500 euros; la suma de bases supera el límite y no hay deducción.
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_1199999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_1199999:
  # Conjunta sin familia numerosa: `u-0.01` del umbral de 12.000 euros; letra b.1) con el tope de 200 euros.
  definition result.general_tax_base equals $11,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $200
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_12000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_12000:
  # Conjunta sin familia numerosa: `u` del umbral de 12.000 euros; «no supere los 12.000 euros» es `<=`, así que el tope es de 200 euros.
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $200
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_1200001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_1200001:
  # Conjunta sin familia numerosa: `u+0.01` del umbral de 12.000 euros; estrena la letra b.2) con el tope de 100 euros.
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_1999999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_1999999:
  # Conjunta sin familia numerosa: `u-0.01` del umbral de 20.000 euros, dentro de la letra b.2).
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_20000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_20000:
  # Conjunta sin familia numerosa: `u` del umbral de 20.000 euros; la letra b.2) llega «hasta 20.000,00 euros» y el tope sigue siendo de 100 euros.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_2000001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_2000001:
  # Conjunta sin familia numerosa: `u+0.01` del umbral de 20.000 euros; estrena la letra b.3) con el tope de 80 euros.
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_2499999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_2499999:
  # Conjunta sin familia numerosa: `u-0.01` del umbral de 25.000 euros, dentro de la letra b.3).
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_25000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_25000:
  # Conjunta sin familia numerosa: `u` del umbral de acceso de 25.000 euros de la letra b); el importe exacto da derecho con el tope de 80 euros.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_2500001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_2500001:
  # Conjunta sin familia numerosa: `u+0.01` del umbral de acceso de 25.000 euros; no hay deducción.
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_Numerosa_2999999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_Numerosa_2999999:
  # Individual con familia numerosa: `u-0.01` del umbral de acceso de 30.000 euros de la letra a); el tope es el único de 300 euros.
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $300
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_Numerosa_30000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_Numerosa_30000:
  # Individual con familia numerosa: `u` del umbral de 30.000 euros; el importe exacto da derecho a los 300 euros.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $300
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_Numerosa_3000001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_Numerosa_3000001:
  # Individual con familia numerosa: `u+0.01` del umbral de 30.000 euros; supera el límite de la letra a) y no hay deducción.
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_Numerosa_3999999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_Numerosa_3999999:
  # Conjunta con familia numerosa: `u-0.01` del umbral de acceso de 40.000 euros de la letra a).
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $300
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_Numerosa_40000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_Numerosa_40000:
  # Conjunta con familia numerosa: `u` del umbral de 40.000 euros; el importe exacto da derecho a los 300 euros.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $300
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Conjunta_Numerosa_4000001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Conjunta_Numerosa_4000001:
  # Conjunta con familia numerosa: `u+0.01` del umbral de 40.000 euros; supera el límite y no hay deducción.
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_Base_Cero:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_Base_Cero:
  # Frontera inferior de la suma de bases: `$0` de base imponible general y `$0` de base del ahorro; el primer tramo de la letra b.1) da el tope de 100 euros.
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_Base_Cero_Uno:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_Base_Cero_Uno:
  # Frontera inferior de la suma de bases: `$0.01` de base imponible general; sigue en el primer tramo con 100 euros.
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_Base_Repartida:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_Base_Repartida:
  # La suma de las dos bases es la que fija el tramo: 6.500,00 euros exactos entre base general y del ahorro dan el tope de 100 euros de la letra b.1).
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Individual_Base_Repartida_Mas_Uno:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Individual_Base_Repartida_Mas_Uno:
  # La suma de las dos bases es la que fija el tramo: un céntimo más que 6.500,00 euros estrena la letra b.2) con el tope de 80 euros.
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $500.01
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Porcentaje_Sin_Tope:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Porcentaje_Sin_Tope:
  # Art. 110-21.2: el 25 por 100 de 300,00 euros son 75,00 euros, por debajo del tope de 100 euros del primer tramo.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $300.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $75
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Porcentaje_Redondeo_Arriba:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Porcentaje_Redondeo_Arriba:
  # Un solo redondeo por sumando (ADR 003 §3.d.1): el 25 por 100 de 800,02 euros son 200,005 y se convierten en 200,01, sin tocar el límite de 300 euros.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $800.02 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $200.01
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Porcentaje_Redondeo_Medio:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Porcentaje_Redondeo_Medio:
  # Un solo redondeo por sumando: el 25 por 100 de 999,98 euros son 249,995 y se alejan de cero hasta 250,00.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $999.98 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $250
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Porcentaje_Igual_Al_Tope:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Porcentaje_Igual_Al_Tope:
  # El 25 por 100 de 1.200,00 euros coincide con el tope de 300 euros: no hay céntimo que redondear.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $1,200.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $300
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Porcentaje_Sobre_El_Tope:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Porcentaje_Sobre_El_Tope:
  # El 25 por 100 de 1.200,04 euros son 300,01 y el tope de 300 euros los recorta; la acotación va antes de la conversión a `money`.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $1,200.04 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $300
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Ayuda_Parcial:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Ayuda_Parcial:
  # Art. 110-21.3: la deducción de 100 euros del descendiente se minora en una ayuda de 40,00 euros que cubre parte del gasto.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $40.00 }]
  assertion result.support_classes_deduction = $60
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Ayuda_Un_Centimo_Menos:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Ayuda_Un_Centimo_Menos:
  # Art. 110-21.3 en el céntimo: una ayuda de 99,99 euros deja 0,01 euros de deducción sobre los 100 del tope.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $99.99 }]
  assertion result.support_classes_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Ayuda_Igual_A_La_Deduccion:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Ayuda_Igual_A_La_Deduccion:
  # Art. 110-21.3: una ayuda igual a la deducción del descendiente la deja en cero.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $100.00 }]
  assertion result.support_classes_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Ayuda_Mayor_Que_La_Deduccion:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Ayuda_Mayor_Que_La_Deduccion:
  # Suelo en `$0` por sumando (ADR 003 §4.1): una ayuda de 150,00 euros sobre una deducción de 100 euros no genera un sumando negativo.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $150.00 }]
  assertion result.support_classes_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Lista_Vacia:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes con derecho al mínimo del art. 58 LIRPF no hay sumandos y la deducción es cero.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals []
  assertion result.support_classes_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Dos_Descendientes:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Dos_Descendientes:
  # El límite se agota por descendiente y no globalmente (ADR 004 §8): dos descendientes con 800,02 y 400,00 euros de gasto aportan 200,01 y 100,00 euros.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $800.02 -- public_aid_for_same_expenses: $0 }; Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $400.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $300.01
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Dos_Descendientes_Tope:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Dos_Descendientes_Tope:
  # Dos descendientes con un gasto que supera el tope en los dos casos aportan 100,00 euros cada uno, aunque la suma supere el tope: el límite no es global.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }; Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $200
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Gasto_Negativo:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Gasto_Negativo:
  # Clase `negative_money`: un gasto negativo fuera de dominio no puede producir una deducción negativa y el sumando se acota en `$0`.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: -$1,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Apoyo_Base_Negativa:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_W2AR12_Coder_Apoyo_Base_Negativa:
  # Clase `negative_money` y `zero_divisor`: una base imponible general negativa conserva su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1) y deja la suma por debajo del primer tramo, con el tope de 100 euros; la base del ahorro en `$0` no altera la suma.
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.support_classes_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_649999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_649999:
  # Art. 110-22.2.2.b.1): `u-0.01` del umbral de 6.500 euros en individual sin familia numerosa.
  definition result.general_tax_base equals $6,499.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_6500:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_6500:
  # Art. 110-22.2.2.b.1): `u` del umbral de 6.500 euros; «no supere» es `<=` y el tope es de 100 euros.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_650001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_650001:
  # Art. 110-22.2.2.b.2): `u+0.01` del umbral de 6.500 euros, con el tope de 80 euros.
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_999999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_999999:
  # Art. 110-22.2.2.b.2): `u-0.01` del umbral de 10.000 euros.
  definition result.general_tax_base equals $9,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_10000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_10000:
  # Art. 110-22.2.2.b.2): `u` del umbral de 10.000 euros, con el tope de 80 euros.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_1000001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_1000001:
  # Art. 110-22.2.2.b.3): `u+0.01` del umbral de 10.000 euros, con el tope de 50 euros.
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $50
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_1249999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_1249999:
  # Art. 110-22.2.2.b.3): `u-0.01` del umbral de 12.500 euros.
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $50
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_12500:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_12500:
  # Art. 110-22.2.2.b): `u` del umbral de acceso de 12.500 euros en individual sin familia numerosa; da derecho con el tope de 50 euros.
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $50
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_1250001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_1250001:
  # Art. 110-22.2.2.b): `u+0.01` del umbral de acceso de 12.500 euros; no hay deducción.
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_1199999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_1199999:
  # Art. 110-22.2.1.b.1): `u-0.01` del umbral de 12.000 euros en conjunta sin familia numerosa.
  definition result.general_tax_base equals $11,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $200
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_12000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_12000:
  # Art. 110-22.2.1.b.1): `u` del umbral de 12.000 euros, con el tope de 200 euros.
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $200
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_1200001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_1200001:
  # Art. 110-22.2.1.b.2): `u+0.01` del umbral de 12.000 euros, con el tope de 100 euros.
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_1999999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_1999999:
  # Art. 110-22.2.1.b.2): `u-0.01` del umbral de 20.000 euros.
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_20000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_20000:
  # Art. 110-22.2.1.b.2): `u` del umbral de 20.000 euros, con el tope de 100 euros.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_2000001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_2000001:
  # Art. 110-22.2.1.b.3): `u+0.01` del umbral de 20.000 euros, con el tope de 80 euros.
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_2499999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_2499999:
  # Art. 110-22.2.1.b.3): `u-0.01` del umbral de 25.000 euros.
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_25000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_25000:
  # Art. 110-22.2.1.b): `u` del umbral de acceso de 25.000 euros en conjunta sin familia numerosa, con el tope de 80 euros.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $80
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_2500001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_2500001:
  # Art. 110-22.2.1.b): `u+0.01` del umbral de acceso de 25.000 euros; no hay deducción.
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_Numerosa_2999999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_Numerosa_2999999:
  # Art. 110-22.2.2.a): `u-0.01` del umbral de 30.000 euros en individual con familia numerosa, con el tope único de 300 euros.
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $300
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_Numerosa_30000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_Numerosa_30000:
  # Art. 110-22.2.2.a): `u` del umbral de 30.000 euros en individual con familia numerosa.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $300
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Individual_Numerosa_3000001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Individual_Numerosa_3000001:
  # Art. 110-22.2.2.a): `u+0.01` del umbral de 30.000 euros; no hay deducción.
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_Numerosa_3999999:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_Numerosa_3999999:
  # Art. 110-22.2.1.a): `u-0.01` del umbral de 40.000 euros en conjunta con familia numerosa.
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $300
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_Numerosa_40000:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_Numerosa_40000:
  # Art. 110-22.2.1.a): `u` del umbral de 40.000 euros en conjunta con familia numerosa.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $300
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Conjunta_Numerosa_4000001:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Conjunta_Numerosa_4000001:
  # Art. 110-22.2.1.a): `u+0.01` del umbral de 40.000 euros; no hay deducción.
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Base_Cero:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Base_Cero:
  # Frontera inferior de la suma de bases en el art. 110-22.2: `$0` de base imponible general y `$0` de base del ahorro dan el tope de 100 euros del primer tramo.
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $100
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Porcentaje_Sin_Tope:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Porcentaje_Sin_Tope:
  # Art. 110-22.2: el 25 por 100 de 300,00 euros son 75,00 euros, por debajo del tope de 100 euros.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $300.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $75
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Porcentaje_Redondeo:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Porcentaje_Redondeo:
  # Un solo redondeo por sumando en el art. 110-22.2: el 25 por 100 de 800,02 euros son 200,005 y quedan en 200,01.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $800.02 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $200.01
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Ayuda_Parcial:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Ayuda_Parcial:
  # Art. 110-22.3: la deducción de 100 euros del descendiente se minora en una ayuda de 40,00 euros.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $40.00 }]
  assertion result.autonomy_training_deduction = $60
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Ayuda_Mayor_Que_La_Deduccion:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Ayuda_Mayor_Que_La_Deduccion:
  # Art. 110-22.3 con suelo en `$0` por sumando (ADR 003 §4.1): una ayuda de 150,00 euros sobre 100,00 euros de deducción deja el sumando en cero.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $4,000.00 -- public_aid_for_same_expenses: $150.00 }]
  assertion result.autonomy_training_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Lista_Vacia:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes con derecho no hay sumandos y la deducción es cero.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals []
  assertion result.autonomy_training_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR12_Coder_Formacion_Gasto_Negativo:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_W2AR12_Coder_Formacion_Gasto_Negativo:
  # Clase `negative_money`: un gasto negativo fuera de dominio se acota en `$0` y no minora la cuota.
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.descendants equals [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: -$1,000.00 -- public_aid_for_same_expenses: $0 }]
  assertion result.autonomy_training_deduction = $0
```
