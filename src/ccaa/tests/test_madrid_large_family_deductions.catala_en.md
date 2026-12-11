> Using Madrid_large_family_deductions
> Using Fiscal_types

# Tests (Coder) — W2-M-14 Deducción por la obtención de la condición de familia numerosa y para familias con dos o más descendientes e ingresos reducidos (arts. 13 bis y 14)

Los dos *scope* del ticket tienen un porcentaje y un tope, y los dos se prueban en su frontera de
céntimo:

- **Art. 13 bis:** el 50 % (categoría general) y el 100 % (categoría especial) de la cuota íntegra
  autonómica, con los topes de **6.186,00** euros individuales y **12.372,00** conjuntos en la
  categoría general, y de **12.372,00** individuales y **24.744,00** conjuntos en la especial. El tope
  recae sobre la deducción —no sobre la cuota—, así que su frontera se prueba con la cuota que
  produce justo el tope: 12.372,00 euros en la categoría general individual, 24.744,00 en la general
  conjunta y 12.372,00 en la especial individual (donde el 100 % de la cuota ya vale el tope) y
  24.744,00 en la especial conjunta. Cada uno de los cuatro topes se prueba en `u − 0,01`, `u` y
  `u + 0,01` de la **cuota**, y los tres puntos de la deducción (6.185,99 / 6.186,00 / el tope) se
  comprueban además en el importe ya acotado.
- **Art. 14:** el **10 %** del importe que resulta de minorar la cuota íntegra autonómica en el resto
  de deducciones autonómicas y en la parte estatal aplicada sobre ella, con el umbral de **24.744,00**
  euros sobre la suma de bases imponibles, probado en 24.743,99 / 24.744,00 / 24.744,01.

Los topes se contrastan con el Manual práctico de Renta 2025 de la AEAT (Parte 2, Deducciones
autonómicas, Comunidad de Madrid, «Por la obtención de la condición de familia numerosa de categoría
general o especial»), que los presenta como «límites máximos» de la deducción, y el umbral, con el
Manual de ayuda de Renta 2025 (Modelo 100, epígrafe 10.12.7), que además excluye del «resto de
deducciones autonómicas» la deducción «Por inversiones de nuevos contribuyentes procedentes del
extranjero» y la aplica en último lugar. Ambas lecturas quedan razonadas en las notas del módulo
(decisiones 1, 4 y 7).

Se cubren además los dos extremos del importe cero —`$0` y `$0,01` de cuota en el art. 13 bis y
`$0` y `$0,01` de base del art. 14 tras la minoración— y la clase de entrada del ticket,
`negative_money`: una cuota íntegra autonómica negativa devuelve `$0` en los dos *scope*, porque una
deducción en cuota es una minoración y su importe nunca es negativo (ADR 003 §4.1). El redondeo es
único en las dos cadenas (ADR 003 §3.d.1): el porcentaje se arrastra en `decimal` y se convierte a
`money` una sola vez, de modo que 0,01 euros al 50 % son 0,01 euros y 0,09 euros al 10 % son 0,01,
mientras que 0,04 euros al 10 % son 0,00.

## Art. 13 bis — categoría general, 50 % y tope de 6.186,00 euros (tributación individual)

```catala
#[test]
declaration scope Test_Art13bis_General_Individual_Cap_Lower_Neighbour:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Individual_Cap_Lower_Neighbour:
  # Frontera del tope por abajo: el 50 % de 12.371,98 euros son 6.185,99, un céntimo por debajo del
  # límite de 6.186,00 euros de la categoría general individual.
  definition result.regional_gross_tax equals $12,371.98
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $6,185.99
```

```catala
#[test]
declaration scope Test_Art13bis_General_Individual_Cap_Reached:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Individual_Cap_Reached:
  # Art. 13 bis.1: el 50 % de 12.372,00 euros son 6.186,00, el tope exacto del texto.
  definition result.regional_gross_tax equals $12,372.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $6,186.00
```

```catala
#[test]
declaration scope Test_Art13bis_General_Individual_Cap_Upper_Neighbour:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Individual_Cap_Upper_Neighbour:
  # Frontera del tope por arriba: el 50 % de 12.372,02 euros son 6.186,01, y el límite del art. 13
  # bis.1 lo devuelve a 6.186,00.
  definition result.regional_gross_tax equals $12,372.02
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $6,186.00
```

```catala
#[test]
declaration scope Test_Art13bis_General_Individual_Far_Above_Cap:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Individual_Far_Above_Cap:
  # El límite no depende de lo alta que sea la cuota: 20.000,00 euros al 50 % son 10.000,00 y el
  # tope de la categoría general individual los deja en 6.186,00.
  definition result.regional_gross_tax equals $20,000.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $6,186.00
```

```catala
#[test]
declaration scope Test_Art13bis_General_Individual_Zero_Cuota:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Individual_Zero_Cuota:
  # Extremo inferior del importe: sin cuota íntegra autonómica no hay deducción.
  definition result.regional_gross_tax equals $0.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art13bis_General_Individual_One_Cent_Cuota:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Individual_One_Cent_Cuota:
  # Un céntimo de cuota al 50 % son 0,005 euros: el redondeo único de la cadena (ADR 003 §3.d.1),
  # con la mitad al alza que aplica `money`, da 0,01 euros.
  definition result.regional_gross_tax equals $0.01
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Art13bis_General_Individual_Single_Rounding_Of_The_Half:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Individual_Single_Rounding_Of_The_Half:
  # 3,33 euros al 50 % son 1,665 y la deducción es 1,67: un solo redondeo al céntimo.
  definition result.regional_gross_tax equals $3.33
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $1.67
```

```catala
#[test]
declaration scope Test_Art13bis_General_Individual_Negative_Cuota:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Individual_Negative_Cuota:
  # Clase de entrada `negative_money`: una cuota íntegra autonómica negativa es un dato fuera de
  # dominio del llamador y la deducción se acota en `$0` (ADR 003 §4.1 y §4.4).
  definition result.regional_gross_tax equals -$1,000.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $0.00
```

## Art. 13 bis — categoría general, 50 % y tope de 12.372,00 euros (tributación conjunta)

```catala
#[test]
declaration scope Test_Art13bis_General_Joint_Cap_Lower_Neighbour:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Joint_Cap_Lower_Neighbour:
  # El 50 % de 24.743,98 euros son 12.371,99, un céntimo por debajo del tope conjunto.
  definition result.regional_gross_tax equals $24,743.98
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,371.99
```

```catala
#[test]
declaration scope Test_Art13bis_General_Joint_Cap_Reached:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Joint_Cap_Reached:
  # Art. 13 bis.1: 12.372 euros en tributación conjunta para la categoría general.
  definition result.regional_gross_tax equals $24,744.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Art13bis_General_Joint_Cap_Upper_Neighbour:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Joint_Cap_Upper_Neighbour:
  # El 50 % de 24.744,02 euros son 12.372,01 y el tope conjunto los deja en 12.372,00.
  definition result.regional_gross_tax equals $24,744.02
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Art13bis_General_Joint_Far_Above_Cap:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Joint_Far_Above_Cap:
  # 30.000,00 euros al 50 % son 15.000,00 y el tope de la categoría general conjunta los deja en
  # 12.372,00.
  definition result.regional_gross_tax equals $30,000.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Art13bis_General_Joint_Zero_Cuota:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Joint_Zero_Cuota:
  # Sin cuota íntegra autonómica tampoco hay deducción en la modalidad conjunta.
  definition result.regional_gross_tax equals $0.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art13bis_General_Joint_Negative_Cuota:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_General_Joint_Negative_Cuota:
  # `negative_money` en la otra modalidad de la categoría general: el acotado en `$0` no depende de
  # la modalidad ni del tope aplicable.
  definition result.regional_gross_tax equals -$1.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $0.00
```

## Art. 13 bis — categoría especial, 100 % y tope de 12.372,00 euros (tributación individual)

```catala
#[test]
declaration scope Test_Art13bis_Special_Individual_Below_Cap:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_Special_Individual_Below_Cap:
  # El 100 % de 12.371,99 euros son 12.371,99: un céntimo por debajo del tope especial individual.
  definition result.regional_gross_tax equals $12,371.99
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $12,371.99
```

```catala
#[test]
declaration scope Test_Art13bis_Special_Individual_Cap_Reached:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_Special_Individual_Cap_Reached:
  # El 100 % de 12.372,00 euros son el tope exacto de la categoría especial individual.
  definition result.regional_gross_tax equals $12,372.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Art13bis_Special_Individual_Cap_Upper_Neighbour:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_Special_Individual_Cap_Upper_Neighbour:
  # El 100 % de 12.372,01 euros son 12.372,01 y el tope los devuelve a 12.372,00.
  definition result.regional_gross_tax equals $12,372.01
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Art13bis_Special_Individual_Far_Above_Cap:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_Special_Individual_Far_Above_Cap:
  # 20.000,00 euros son el 100 % de la cuota y el tope especial individual los deja en 12.372,00.
  definition result.regional_gross_tax equals $20,000.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $12,372.00
```

## Art. 13 bis — categoría especial, 100 % y tope de 24.744,00 euros (tributación conjunta)

```catala
#[test]
declaration scope Test_Art13bis_Special_Joint_Cap_Lower_Neighbour:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_Special_Joint_Cap_Lower_Neighbour:
  # El 100 % de 24.743,99 euros son 24.743,99: un céntimo por debajo del tope especial conjunto.
  definition result.regional_gross_tax equals $24,743.99
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $24,743.99
```

```catala
#[test]
declaration scope Test_Art13bis_Special_Joint_Cap_Reached:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_Special_Joint_Cap_Reached:
  # Art. 13 bis.1: 24.744 euros en tributación conjunta para la categoría especial.
  definition result.regional_gross_tax equals $24,744.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $24,744.00
```

```catala
#[test]
declaration scope Test_Art13bis_Special_Joint_Cap_Upper_Neighbour:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_Special_Joint_Cap_Upper_Neighbour:
  # El 100 % de 24.744,01 euros son 24.744,01 y el tope conjunto los deja en 24.744,00.
  definition result.regional_gross_tax equals $24,744.01
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $24,744.00
```

```catala
#[test]
declaration scope Test_Art13bis_Special_Joint_Far_Above_Cap:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_Special_Joint_Far_Above_Cap:
  # 30.000,00 euros son el 100 % de la cuota y el tope especial conjunto los deja en 24.744,00.
  definition result.regional_gross_tax equals $30,000.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $24,744.00
```

```catala
#[test]
declaration scope Test_Art13bis_Special_Joint_Small_Cuota:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Art13bis_Special_Joint_Small_Cuota:
  # Por debajo del tope el 100 % devuelve la cuota íntegra autonómica tal cual, sin redondear nada.
  definition result.regional_gross_tax equals $0.03
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $0.03
```

## Art. 14 — umbral de 24.744,00 euros sobre la suma de bases imponibles

```catala
#[test]
declaration scope Test_Art14_Bases_Sum_Lower_Neighbour:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Bases_Sum_Lower_Neighbour:
  # La suma de bases imponibles es 24.743,99, un céntimo por debajo del umbral: la deducción es el
  # 10 % de la cuota íntegra autonómica minorada (10.000,00 euros).
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,743.99
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Art14_Bases_Sum_At_Threshold:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Bases_Sum_At_Threshold:
  # «no sea superior a 24.744 euros» es una desigualdad no estricta (ADR 003 §1.1): el valor exacto
  # mantiene el derecho y la deducción sigue siendo 1.000,00 euros.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,744.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Art14_Bases_Sum_Upper_Neighbour:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Bases_Sum_Upper_Neighbour:
  # Un céntimo por encima del umbral deja el supuesto fuera del art. 14 y la deducción en `$0`.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,744.01
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art14_Savings_Base_Brings_Sum_To_Threshold:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Savings_Base_Brings_Sum_To_Threshold:
  # El umbral se compara con la suma de las dos bases del art. 14, párrafo tercero: 24.744,00 de
  # base general y 0,00 de ahorro llegan justos al umbral y la deducción es 500,00 euros.
  definition result.regional_gross_tax equals $5,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $24,744.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Art14_Zero_Bases_Sum:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Zero_Bases_Sum:
  # Extremo inferior de la suma: sin bases imponibles la suma es 0,00, muy por debajo del umbral, y
  # el requisito de ingresos reducidos se cumple.
  definition result.regional_gross_tax equals $2,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $200.00
```

## Art. 14 — «dos o más descendientes» con derecho al mínimo

```catala
#[test]
declaration scope Test_Art14_One_Descendant:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_One_Descendant:
  # Frontera inferior del contador: con un solo descendiente con derecho al mínimo no hay deducción,
  # aunque la cuota íntegra autonómica y las bases imponibles cumplan.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 1
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art14_Zero_Descendants:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Zero_Descendants:
  # Un contador a cero es el otro extremo fuera de dominio del requisito y deja la deducción en `$0`.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 0
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art14_Three_Descendants:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Three_Descendants:
  # «dos o más» incluye tres: el contador no multiplica la deducción, que sigue siendo el 10 % del
  # importe minorado.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 3
  assertion result.low_income_large_family_deduction = $1,000.00
```

## Art. 14 — la base minorada: deducciones autonómicas y parte estatal

```catala
#[test]
declaration scope Test_Art14_Other_Regional_And_State_Deductions:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Other_Regional_And_State_Deductions:
  # Caso tipo: 20.000,00 de cuota íntegra autonómica menos 5.000,00 de otras deducciones
  # autonómicas y 2.500,00 de la parte estatal aplicada sobre ella dejan 12.500,00, y el 10 % son
  # 1.250,00 euros.
  definition result.regional_gross_tax equals $20,000.00
  definition result.other_regional_deductions equals $5,000.00
  definition result.state_deductions_against_regional_gross_tax equals $2,500.00
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $1,250.00
```

```catala
#[test]
declaration scope Test_Art14_State_Deductions_Only:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_State_Deductions_Only:
  # La minoración también admite la parte estatal en solitario: 8.000,00 − 0,00 − 3.500,00 dejan
  # 4.500,00 y el 10 % son 450,00 euros.
  definition result.regional_gross_tax equals $8,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $3,500.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $500.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Art14_Remaining_Base_Zero:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Remaining_Base_Zero:
  # Las otras deducciones autonómicas consumen la cuota íntegra exactamente: la base minorada es
  # 0,00 y la deducción también.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $10,000.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art14_Remaining_Base_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Remaining_Base_One_Cent:
  # Extremo superior de la frontera del cero: 0,01 euros de base minorada al 10 % son 0,001 y el
  # único redondeo los devuelve a 0,00 (ADR 003 §3.d.1).
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $9,999.99
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art14_Deductions_Exceed_Cuota:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Deductions_Exceed_Cuota:
  # ADR 004 §3: si el resto de deducciones y la parte estatal superan la cuota íntegra autonómica,
  # la base minorada se acota en cero y la deducción es `$0`; no genera un importe negativo.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $6,000.00
  definition result.state_deductions_against_regional_gross_tax equals $4,000.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art14_Other_Deductions_Exceed_Cuota_By_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Other_Deductions_Exceed_Cuota_By_One_Cent:
  # El exceso de un solo céntimo también se acota en cero: 6.186,00 de cuota y 6.186,01 de otras
  # deducciones autonómicas no producen una deducción negativa.
  definition result.regional_gross_tax equals $6,186.00
  definition result.other_regional_deductions equals $6,186.01
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art14_State_Deductions_Exceed_Cuota:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_State_Deductions_Exceed_Cuota:
  # La parte estatal aplicada sobre la cuota autonómica acota igual que el resto de deducciones
  # autonómicas: 1.000,00 − 0,00 − 1.000,01 no dejan base.
  definition result.regional_gross_tax equals $1,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $1,000.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art14_Negative_Cuota:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Negative_Cuota:
  # `negative_money` en el art. 14: una cuota íntegra autonómica negativa deja la base minorada en
  # cero y la deducción en `$0` (ADR 003 §4.1 y §4.4).
  definition result.regional_gross_tax equals -$1,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

## Art. 14 — el redondeo único del 10 por 100

```catala
#[test]
declaration scope Test_Art14_Single_Rounding_Of_Ten_Percent:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Single_Rounding_Of_Ten_Percent:
  # 1.234,57 euros al 10 % son 123,457 y la deducción es 123,46 con un solo redondeo al céntimo.
  definition result.regional_gross_tax equals $1,234.57
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Art14_Single_Rounding_At_Half_Cent:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Single_Rounding_At_Half_Cent:
  # 1.234,55 euros al 10 % son 123,455: la mitad exacta de céntimo se redondea al alza, 123,46.
  definition result.regional_gross_tax equals $1,234.55
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Art14_Small_Cuota_Rounds_Up:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Small_Cuota_Rounds_Up:
  # 0,09 euros al 10 % son 0,009, que el único redondeo de la cadena lleva a 0,01.
  definition result.regional_gross_tax equals $0.09
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Art14_Small_Cuota_Rounds_Down:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Art14_Small_Cuota_Rounds_Down:
  # 0,04 euros al 10 % son 0,004 y el redondeo al céntimo más próximo los deja en 0,00.
  definition result.regional_gross_tax equals $0.04
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M14_Audit_Negative_Deductions_Do_Not_Raise_The_Base_Of_Art_14:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_W2M14_Audit_Negative_Deductions_Do_Not_Raise_The_Base_Of_Art_14:
  # Wave Gate 2A: las dos deducciones que minoran la cuota se acotan en `$0` antes de restarse, así
  # que un importe negativo fuera de dominio no aumenta la base del 10 % por encima del límite legal
  # (ADR 003 §4.1). Con 10.000,00 de cuota íntegra y 0,00 de deducciones reales, la deducción es
  # $1,000.00; sin el acotado, −100.000,00 de deducciones estatales darían una base de 110.000,00 y
  # una deducción de $11,000.00, por encima del 10 % de la cuota íntegra.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals -$100,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $1,000.00
```
