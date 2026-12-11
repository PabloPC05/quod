> Using Andalucia_family_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AN-05 Deducciones por familia monoparental (con ascendientes mayores de 75
# años) y por familia numerosa

Umbrales en dinero del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`, escritos como literal `$…`
en los bloques `catala`: los 80.000 euros del art. 13.1, párrafo segundo, en tributación individual;
los 100.000 euros del mismo párrafo en tributación conjunta; los 25.000 euros del art. 14.3 en
individual; y los 30.000 euros del art. 14.3 en conjunta. Los cuatro se miden sobre la suma de las
bases imponibles general y del ahorro, de modo que cada frontera se prueba con la base general sola y,
además, con las dos bases repartidas, que es como llegan del cierre de la Oleada 1 (W1-13). «No sea
superior» es `<=` (ADR 003 §1.1): el valor exacto del umbral da derecho y el céntimo siguiente lo
quita.

El quinto umbral del ticket, los 75 años del art. 13.2, no es dinero y no se modela como edad: el
contrato congelado recibe `cohabiting_ascendants_over_75_count`, el número de ascendientes que
conviven con la familia monoparental y que ya generan el derecho al mínimo por ascendientes mayores
de 75 años de los arts. 59 y 61 LIRPF. «Mayor de 75 años» es `completed_age >= 75` con la edad medida
a la fecha de devengo (ADR 002 y ADR 003 §1.3), y esa calificación la hace el llamador porque el
`scope` no recibe edades ni fechas (ADR 003 §4.2). Sus fronteras se prueban en el contador: 0, 1 y 2
ascendientes.

Las cuantías de 100, 200 y 400 euros y el incremento de 100 euros por ascendiente son importes fijos,
no umbrales de comparación: se prueban por su valor exacto y por el que resulta de combinarlos (100 +
100 = 200 con un ascendiente; 100 + 200 = 300 con dos; 200 + 200 = 400 en categoría especial). La
clase de entrada `zero_divisor` del ticket se cubre con `taxpayers_sharing_deduction` a 0 —precondición
entero ≥ 1 que el módulo blinda con `Integer.max`— y con las dos bases imponibles a `$0.00`.

Los importes esperados están calculados a mano desde los arts. 4, 5, 13 y 14 de la Ley 5/2021, sin
ejecutar el módulo.

## Artículo 13 — cuantía, incremento por ascendientes y límites de base imponible

### Art. 13.1 — cuantía base de 100 euros y ausencia de derecho

```catala
#[test]
declaration scope Test_W2AN05_Art13_Base_Amount:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Base_Amount:
  # Art. 13.1: 100 euros para la madre o el padre de familia monoparental, sin ascendientes, con un
  # solo contribuyente con derecho y con la suma de las bases imponibles por debajo del límite.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Not_A_Single_Parent_Family:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Not_A_Single_Parent_Family:
  # Arts. 4 y 13.1: el derecho nace de ser madre o padre de familia monoparental a la fecha de
  # devengo. Sin ese hecho, y aunque la base imponible esté muy por debajo del límite, no hay
  # deducción: la regla base de importe cero se aplica sin ninguna condición negativa.
  definition result.single_parent_family equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```

### Art. 13.2 — frontera del contador de ascendientes mayores de 75 años

```catala
#[test]
declaration scope Test_W2AN05_Art13_Ascendants_Count_0:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Ascendants_Count_0:
  # Frontera inferior del contador: sin ascendientes que convivan con la familia monoparental y
  # generen el mínimo de mayores de 75 años, la deducción se queda en los 100 euros del art. 13.1.
  # Se prueba en `$100.00` y el caso siguiente documenta el primer escalón positivo.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Ascendants_Count_1:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Ascendants_Count_1:
  # Art. 13.2: un ascendiente que conviva y genere el mínimo de mayores de 75 años suma 100 euros
  # adicionales a los 100 del apartado 1: 100,00 + 100,00 = 200,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Ascendants_Count_2:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Ascendants_Count_2:
  # Art. 13.2: el incremento es por cada ascendiente, no una vez por familia: con dos ascendientes la
  # deducción es 100,00 + 2 x 100,00 = 300,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $300.00
```

### Art. 13.3 — prorrateo por partes iguales y denominador fuera de contrato

```catala
#[test]
declaration scope Test_W2AN05_Art13_Shared_Between_Two_Taxpayers:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Shared_Between_Two_Taxpayers:
  # Art. 13.3: con varios contribuyentes con derecho, el importe se reparte por partes iguales.
  # 100,00 + 2 x 100,00 = 300,00 entre dos contribuyentes = 150,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.single_parent_family_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Shared_Thirds_Single_Rounding:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Shared_Thirds_Single_Rounding:
  # Art. 13.3 con redondeo único (ADR 003 §3.c.1 y §3.d.1): 100,00 + 100,00 = 200,00 entre tres
  # contribuyentes son 66,6666… y se convierte a céntimos una sola vez: 66,67. Repartir un importe
  # ya redondeado o dividir dos veces sobre `money` daría otro céntimo.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.single_parent_family_deduction = $66.67
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Zero_Divisor:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Zero_Divisor:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` es una precondición (entero >= 1) y el valor
  # fuera de contrato 0 se acota a 1 con `Integer.max of (..., 1)`, sin dividir por cero: el importe
  # queda entero (200,00) en lugar de desbordarse.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Zero_Bases:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Zero_Bases:
  # Clase `zero_divisor` por el otro lado del cociente: las dos bases imponibles a `$0.00` dejan el
  # límite holgadamente cumplido y la deducción intacta en los 100 euros del art. 13.1.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```

### Art. 13.1, párrafo segundo — frontera de los 80.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2AN05_Art13_Limit_Individual_79_999_99:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Limit_Individual_79_999_99:
  # `u - 0,01` del umbral de 80.000 euros en tributación individual: la suma de las bases imponibles
  # general y del ahorro es $79,999.99 y el límite se cumple, así que la deducción es de 100 euros.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Limit_Individual_80_000_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Limit_Individual_80_000_00:
  # `u` del umbral: «no sea superior a 80.000 euros» es `<=` (ADR 003 §1.1), de modo que la suma de
  # bases en $80,000.00 exactos sigue dando derecho a los 100 euros del art. 13.1.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Limit_Individual_80_000_01:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Limit_Individual_80_000_01:
  # `u + 0,01` del umbral: con la suma de bases en $80,000.01 la deducción se pierde, y el contador de
  # ascendientes o el número de contribuyentes no la rescatan.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Limit_Individual_Split_Below:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Limit_Individual_Split_Below:
  # El límite se mide sobre la suma: 79.000,00 de base general más 999,99 de base del ahorro son
  # 79.999,99 y quedan dentro del umbral, aunque ninguna de las dos bases se acerque a él.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $79,000.00
  definition result.savings_tax_base equals $999.99
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Limit_Individual_Split_Above:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Limit_Individual_Split_Above:
  # La suma es la que decide: 80.000,00 de base general más un céntimo de base del ahorro son
  # 80.000,01 y el derecho desaparece, con la base general exactamente en el umbral.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```

### Art. 13.1, párrafo segundo — frontera de los 100.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2AN05_Art13_Limit_Joint_99_999_99:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Limit_Joint_99_999_99:
  # `u - 0,01` del umbral de 100.000 euros en tributación conjunta: $99,999.99 queda dentro y la
  # deducción es de 100 euros.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $99,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Limit_Joint_100_000_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Limit_Joint_100_000_00:
  # `u` del umbral en conjunta: $100,000.00 exactos siguen dentro y la deducción se mantiene.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Limit_Joint_100_000_01:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Limit_Joint_100_000_01:
  # `u + 0,01` del umbral en conjunta: $100,000.01 deja sin deducción al contribuyente.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $100,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Limit_Joint_Split_Above:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Limit_Joint_Split_Above:
  # En conjunta el límite también se mide sobre la suma: 60.000,00 de base general más 40.000,01 de
  # base del ahorro son 100.000,01 y el derecho se pierde.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $40,000.01
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art13_Individual_Limit_Does_Not_Bind_Joint:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_W2AN05_Art13_Individual_Limit_Does_Not_Bind_Joint:
  # Los dos umbrales no se sustituyen: una suma de $80,000.01 pierde la deducción en individual y la
  # conserva en conjunta, donde el techo es de 100.000 euros.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```

## Artículo 14 — cuantía por categoría, hermanos huérfanos, límites y reparto

### Art. 14.1 y 14.2 — cuantías y derecho sin título

```catala
#[test]
declaration scope Test_W2AN05_Art14_General_Category:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_General_Category:
  # Art. 14.1: 200 euros para la familia numerosa de categoría general con el título vigente, un solo
  # contribuyente con derecho y bases imponibles dentro del límite.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Special_Category:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Special_Category:
  # Art. 14.1, segunda mitad: 400 euros para la categoría especial. El importe se fija por categoría y
  # no se prorratea por hijo.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Orphan_Siblings_Without_Title:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Orphan_Siblings_Without_Title:
  # Art. 14.2: los hermanos huérfanos de los párrafos d) y e) del art. 2.2 de la Ley 40/2003 tienen
  # derecho «de igual forma», sin título de familia numerosa, y su cuantía es la de la categoría
  # general: 200 euros.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_No_Title_No_Orphan_Siblings:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_No_Title_No_Orphan_Siblings:
  # Arts. 5.2 y 14.1: sin título vigente a la fecha de devengo y sin la condición de hermano huérfano
  # del art. 14.2 no hay derecho, aunque la base imponible esté muy por debajo del límite.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

### Art. 14.4 — reparto por partes iguales y denominador fuera de contrato

```catala
#[test]
declaration scope Test_W2AN05_Art14_Shared_Between_Two_Taxpayers:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Shared_Between_Two_Taxpayers:
  # Art. 14.4: 200 euros entre dos contribuyentes con derecho son 100,00 para cada uno.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Shared_Thirds_Single_Rounding:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Shared_Thirds_Single_Rounding:
  # Art. 14.4 con redondeo único (ADR 003 §3.c.1 y §3.d.1): 400 euros de categoría especial entre
  # tres contribuyentes son 133,3333… y se convierten a céntimos una sola vez: 133,33, no 133,34.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $133.33
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Zero_Divisor:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Zero_Divisor:
  # Clase `zero_divisor`: el valor fuera de contrato 0 de `taxpayers_sharing_deduction` se acota a 1
  # con `Integer.max of (..., 1)` y el importe queda entero (400,00) en lugar de dividir por cero.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Zero_Bases:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Zero_Bases:
  # Clase `zero_divisor` por el otro lado del cociente: las dos bases imponibles a `$0.00` dejan el
  # límite holgadamente cumplido y la deducción intacta en los 200 euros de la categoría general.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```

### Art. 14.3 — frontera de los 25.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2AN05_Art14_Limit_Individual_24_999_99:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Limit_Individual_24_999_99:
  # `u - 0,01` del umbral de 25.000 euros en tributación individual: $24,999.99 queda dentro y la
  # deducción es de 200 euros.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Limit_Individual_25_000_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Limit_Individual_25_000_00:
  # `u` del umbral: «no sea superior a 25.000 euros» es `<=` (ADR 003 §1.1), de modo que $25,000.00
  # exactos dan derecho. La frontera se prueba con la categoría especial para fijar además que el
  # límite no depende de la cuantía: 400 euros.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Limit_Individual_25_000_01:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Limit_Individual_25_000_01:
  # `u + 0,01` del umbral en individual: con $25,000.01 la deducción de familia numerosa se pierde.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Limit_Individual_Split_Above:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Limit_Individual_Split_Above:
  # El límite se mide sobre la suma de las dos bases: 20.000,00 de base general más 5.000,01 de base
  # del ahorro son 25.000,01 y la deducción desaparece.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

### Art. 14.3 — frontera de los 30.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2AN05_Art14_Limit_Joint_29_999_99:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Limit_Joint_29_999_99:
  # `u - 0,01` del umbral de 30.000 euros en tributación conjunta: $29,999.99 queda dentro y la
  # deducción es de 200 euros.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Limit_Joint_30_000_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Limit_Joint_30_000_00:
  # `u` del umbral en conjunta: $30,000.00 exactos siguen dentro y la deducción se mantiene.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $30,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Limit_Joint_30_000_01:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Limit_Joint_30_000_01:
  # `u + 0,01` del umbral en conjunta: $30,000.01 deja sin la deducción de familia numerosa.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Individual_Limit_Does_Not_Bind_Joint:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Individual_Limit_Does_Not_Bind_Joint:
  # Los dos umbrales del art. 14.3 no se sustituyen: 25.000,01 pierde la deducción en individual y la
  # conserva en conjunta, donde el techo es de 30.000 euros.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN05_Art14_Limit_Joint_Orphan_Siblings:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_W2AN05_Art14_Limit_Joint_Orphan_Siblings:
  # Art. 14.2 y 14.3: el límite del apartado 3 alcanza también a los hermanos huérfanos, porque su
  # requisito se refiere a «esta deducción» sin distinguir apartados. Con $30,000.01 en conjunta no
  # hay deducción aunque el derecho del apartado 2 esté acreditado.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals true
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```
