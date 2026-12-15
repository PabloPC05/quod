> Using BalearicIslands_education_deductions
> Using Fiscal_types

# Tests de frontera — W2-IB-07. Deducciones por libros de texto, aprendizaje extraescolar de idiomas
# y estudios superiores fuera de la isla de residencia (Illes Balears)

Los importes esperados están calculados a mano desde el texto de los arts. 4, 4 bis y 4 ter del
Decreto Legislativo 1/2014, de 6 de junio (Illes Balears), sin ejecutar el módulo. La cadena de
cada deducción se arrastra en `decimal` y se convierte a `money` una sola vez al final (ADR 003
§3.d.1), con el suelo en `$0` en cada sumando y en el total (ADR 003 §4.1) y los divisores blindados
con `Integer.max` (ADR 003 §4.4).

Fronteras en dinero, una por umbral del texto legal, con `u-0.01`, `u` y `u+0.01`:

- **Art. 4.1 y 4.4.** Los topes por hijo de 220 y de 350 euros, y los límites de base imponible total
  de 33.000 euros (individual) y 52.800 (conjunta) del art. 4.3 con sus cuatro incrementos del
  art. 4.4, párrafo segundo: 39.600 y 63.360 al 20 % y 42.900 y 68.640 al 30 %. `$0` se prueba en
  `$0` y `$0.01`, y el 100 % del art. 4.1 en un gasto sin tope.
- **Art. 4 bis.1.** El tope global de 110 euros por hijo, y los límites de base imponible total de
  33.000 y 52.800 euros del art. 4 bis.3, que no llevan incrementos. El 15 % se prueba en un gasto
  que no llega al tope.
- **Art. 4 ter.1 y 3.b).** El tope del 50 % de la cuota íntegra autonómica —con la cuota por debajo,
  justo en el corte y por encima de los 1.800 euros por descendiente— y los límites de base
  imponible total de 33.000 y 52.800 euros.

El umbral de 8.000 euros del art. 4 ter.3.c) —«rentas superiores a 8.000 euros»— y los de 30 años y
30 créditos de los arts. 4.4 y 4 ter.3.a) no son umbrales del módulo: son hechos del llamador, que
entrega el número de descendientes ya depurado. Se dejan aquí como contrato explícito: con rentas de
`$7,999.99` el descendiente computa, con `$8,000` también —la exclusión pide rentas «superiores»— y
con `$8,000.01` ya no computa; un contribuyente de 29 años cumple el art. 4.4 y uno de 30 no; y un
curso de 29 créditos no da derecho a la deducción del art. 4 ter mientras que 30 sí. El módulo no
los reconstruye (ADR 003 §4.2).

Las tres clases de entrada del ticket se cubren así: `negative_money`, con gastos, descendientes y
cuotas íntegras negativas que dejan la deducción en `$0`; `zero_divisor`, con
`taxpayers_sharing_deduction` en `0`, que el módulo acota a `1`; y `empty_and_singleton_list`, con la
lista vacía y la de un solo hijo en los dos `scope` que reciben listas.

## Artículo 4. Deducción por gastos de adquisición de libros de texto

```catala
#[test]
declaration scope Test_W2IB07_1_Lista_Vacia:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Lista_Vacia:
  definition result.textbook_expenses equals []
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Clase `empty_and_singleton_list`: sin hijos computables no hay sumandos y la deducción es cero (art. 4.1 y 4.2).
  # `Decimal.sum` de una lista vacía es cero, así que no hace falta una regla aparte.
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Gasto_Cero:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Gasto_Cero:
  definition result.textbook_expenses equals [$0]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Base de la deducción en `$0`: el 100 % de cero es cero (art. 4.1).
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Gasto_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Gasto_Un_Centimo:
  definition result.textbook_expenses equals [$0.01]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Base de la deducción en `$0.01`: el 100 % es el céntimo entero, por debajo del tope de 220 (art. 4.1).
  assertion result.textbooks_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2IB07_1_Tope_220_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Tope_220_Menos_Un_Centimo:
  definition result.textbook_expenses equals [$219.99]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.1: un gasto de 219,99 euros está por debajo del límite de 220 y entra entero.
  assertion result.textbooks_deduction = $219.99
```

```catala
#[test]
declaration scope Test_W2IB07_1_Redondeo_Por_Sumando:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Redondeo_Por_Sumando:
  definition result.textbook_expenses equals [$220.00; $220.00; $220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  # Art. 4.2 y ADR 004 §8: cada hijo da 220,00 ÷ 3 = 73,33 ya redondeados y la salida es su suma,
  # 219,99, no el redondeo del total (220,00).
  assertion result.textbooks_deduction = $219.99
```

```catala
#[test]
declaration scope Test_W2IB07_1_Tope_220_Exacto:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Tope_220_Exacto:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.1: «hasta el límite máximo de 220 euros por hijo» incluye el importe exacto.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Tope_220_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Tope_220_Mas_Un_Centimo:
  definition result.textbook_expenses equals [$220.01]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.1: el céntimo que supera los 220 euros ya no se deduce.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Tope_Reforzado_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Tope_Reforzado_Menos_Un_Centimo:
  definition result.textbook_expenses equals [$349.99]
  definition result.enhanced_cap_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4: con una circunstancia del apartado 4 el tope es de 350 euros; 349,99 entra entero.
  assertion result.textbooks_deduction = $349.99
```

```catala
#[test]
declaration scope Test_W2IB07_1_Tope_Reforzado_Exacto:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Tope_Reforzado_Exacto:
  definition result.textbook_expenses equals [$350]
  definition result.enhanced_cap_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4: «el límite máximo ... será de 350 euros por hijo» incluye el importe exacto.
  assertion result.textbooks_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Tope_Reforzado_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Tope_Reforzado_Mas_Un_Centimo:
  definition result.textbook_expenses equals [$350.01]
  definition result.enhanced_cap_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4: 350,01 euros de gasto se acotan en los 350 del tope reforzado.
  assertion result.textbooks_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Tipo_Cien_Por_Ciento:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Tipo_Cien_Por_Ciento:
  definition result.textbook_expenses equals [$123.45]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.1: «se deducirá el 100% de los importes destinados a estos gastos», sin porcentaje corrector.
  assertion result.textbooks_deduction = $123.45
```

```catala
#[test]
declaration scope Test_W2IB07_1_Tope_Por_Hijo_No_Agregado:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Tope_Por_Hijo_No_Agregado:
  definition result.textbook_expenses equals [$500; $20]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # El tope es por hijo (ADR 004 §8): 220,00 del primer hijo más los 20,00 del segundo dan 240,00, no los 220,00 de un tope agregado.
  assertion result.textbooks_deduction = $240.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Prorrateo_Dos_Contribuyentes:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Prorrateo_Dos_Contribuyentes:
  definition result.textbook_expenses equals [$400; $100]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # Art. 4.2, párrafo segundo: se prorratean las cantidades satisfechas y el tope. Con dos declarantes el tope por hijo es de 110,00 y los gastos de 400,00 y 100,00 llegan como 200,00 y 50,00: 110,00 + 50,00.
  assertion result.textbooks_deduction = $160.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Divisor_Cero:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Divisor_Cero:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` fuera de contrato se acota a 1 con `Integer.max`, de modo que no divide por cero y la deducción es el gasto entero (ADR 003 §4.4).
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Gasto_Negativo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Gasto_Negativo:
  definition result.textbook_expenses equals [-$1,000]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Clase `negative_money`: un gasto negativo no genera deducción; el suelo en `$0` del sumando lo lleva a cero (ADR 003 §4.1).
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Gasto_Negativo_Con_Otro_Positivo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Gasto_Negativo_Con_Otro_Positivo:
  definition result.textbook_expenses equals [-$50; $300]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Clase `negative_money`: el gasto negativo de un hijo aporta `$0` y no resta de la deducción del otro, que se acota en su tope de 220.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_Individual_Menos_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.3: con una base imponible total de 32.999,99 euros, un céntimo por debajo del límite individual de 33.000, la deducción se aplica entera.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_Individual_Exacta:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_Individual_Exacta:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.3: «no supere el importe de ... 33.000 euros» conserva el derecho en el importe exacto del límite.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_Individual_Mas_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.3: un céntimo por encima de los 33.000 euros retira la deducción.
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_Ahorro_Suma_Al_Limite:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_Ahorro_Suma_Al_Limite:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $33,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.3: la base imponible total es la suma de la general y del ahorro, así que el ahorro de 33.000,01 euros agota el límite por sí solo.
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_Base_Negativa:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_Base_Negativa:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals -$1,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Una base imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma queda muy por debajo del límite y la deducción se aplica.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_Conjunta_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_Conjunta_Menos_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.3: en tributación conjunta el límite es de 52.800 euros; 52.799,99 está dentro.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_Conjunta_Exacta:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_Conjunta_Exacta:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.3: el límite exacto de 52.800 euros en tributación conjunta conserva la deducción.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_Conjunta_Mas_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.3: 52.800,01 euros en tributación conjunta superan el límite y la deducción desaparece.
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_39600_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_39600_Menos_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,599.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: familia numerosa general o monoparental incrementa el límite individual un 20 %, hasta 39.600 euros; 39.599,99 está dentro.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_39600_Exacta:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_39600_Exacta:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,600
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: el límite incrementado de 39.600 euros conserva el derecho en su importe exacto.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_39600_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_39600_Mas_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,600.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: 39.600,01 euros superan el límite incrementado al 20 %.
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_42900_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_42900_Menos_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,899.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: la familia numerosa de categoría especial incrementa el límite individual un 30 %, hasta 42.900 euros; 42.899,99 está dentro.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_42900_Exacta:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_42900_Exacta:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,900
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: el límite de 42.900 euros de la categoría especial conserva el derecho en su importe exacto.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_42900_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_42900_Mas_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,900.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: 42.900,01 euros superan el límite de la categoría especial.
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_63360_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_63360_Menos_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $63,359.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: en tributación conjunta el incremento del 20 % lleva el límite a 63.360 euros; 63.359,99 está dentro.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_63360_Exacta:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_63360_Exacta:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $63,360
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: el límite conjunto incrementado de 63.360 euros conserva el derecho.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_63360_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_63360_Mas_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $63,360.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: 63.360,01 euros en conjunta superan el límite incrementado al 20 %.
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_68640_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_68640_Menos_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $68,639.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: en tributación conjunta el incremento del 30 % lleva el límite a 68.640 euros; 68.639,99 está dentro.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_68640_Exacta:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_68640_Exacta:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $68,640
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: el límite conjunto de 68.640 euros de la categoría especial conserva el derecho.
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_1_Renta_68640_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_W2IB07_1_Renta_68640_Mas_Un_Centimo:
  definition result.textbook_expenses equals [$220]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $68,640.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4.4, párrafo segundo: 68.640,01 euros en conjunta superan el límite de la categoría especial.
  assertion result.textbooks_deduction = $0.00
```

## Artículo 4 bis. Deducción por gastos de aprendizaje extraescolar de idiomas extranjeros

```catala
#[test]
declaration scope Test_W2IB07_2_Lista_Vacia:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Lista_Vacia:
  definition result.language_expenses equals []
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Clase `empty_and_singleton_list`: sin hijos computables el tope global es cero y no hay gasto que deducir.
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Gasto_Cero:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Gasto_Cero:
  definition result.language_expenses equals [$0]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Base de la deducción en `$0`: el 15 % de cero es cero (art. 4 bis.1).
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Gasto_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Gasto_Un_Centimo:
  definition result.language_expenses equals [$0.01]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Base de la deducción en `$0.01`: el 15 % son 0,0015 euros, que la conversión única a `money` redondea a 0,00 (ADR 003 §3.d.1).
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Tipo_Quince_Por_Ciento:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Tipo_Quince_Por_Ciento:
  definition result.language_expenses equals [$200]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.1: «se deducirá el 15 %»; el 15 % de 200,00 euros son 30,00, muy por debajo del tope.
  assertion result.foreign_language_learning_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Tope_110_Casi:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Tope_110_Casi:
  definition result.language_expenses equals [$733.27]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.1: el 15 % de 733,27 euros son 109,9905, que redondeados una sola vez son 109,99; el tope de 110,00 todavía no aprieta.
  assertion result.foreign_language_learning_deduction = $109.99
```

```catala
#[test]
declaration scope Test_W2IB07_2_Tope_110_Exacto:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Tope_110_Exacto:
  definition result.language_expenses equals [$733.33]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.1: el 15 % de 733,33 euros son 109,9995 y la conversión única los lleva a 110,00, justo el límite de 110 euros por hijo.
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Tope_110_Superado:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Tope_110_Superado:
  definition result.language_expenses equals [$733.34]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.1: el 15 % de 733,34 euros son 110,001, que el tope de 110 euros recorta a 110,00.
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Tope_110_Muy_Superado:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Tope_110_Muy_Superado:
  definition result.language_expenses equals [$1,000]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.1: con 1.000,00 euros de gasto el 15 % son 150,00 y el tope los recorta a 110,00.
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Tope_Global_Dos_Hijos:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Tope_Global_Dos_Hijos:
  definition result.language_expenses equals [$400; $400]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.1 con la lectura global del Manual de la AEAT: el tope de dos hijos es de 220,00 y el 15 % de 800,00 euros son 120,00, que no lo alcanzan.
  assertion result.foreign_language_learning_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Limite_Global_Dos_Hijos_Desiguales:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Limite_Global_Dos_Hijos_Desiguales:
  definition result.language_expenses equals [$2,000; $100]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # La lectura global de la spec se separa de la lectura por hijo cuando un hijo agota el tope: con gastos de 2.000,00 y 100,00 euros, `min(15 % × 2.100,00; 110,00 × 2) = 220,00`, y no `110,00 + 15,00 = 125,00`.
  assertion result.foreign_language_learning_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Prorrateo_Dos_Contribuyentes:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Prorrateo_Dos_Contribuyentes:
  definition result.language_expenses equals [$1,000]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # Art. 4 bis.2, párrafo segundo: se prorratean el gasto y el tope. Con dos declarantes, 1.000,00 euros llegan como 500,00 (15 % = 75,00) y el tope de un hijo es 55,00.
  assertion result.foreign_language_learning_deduction = $55.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Divisor_Cero:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Divisor_Cero:
  definition result.language_expenses equals [$200]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  # Clase `zero_divisor`: un `taxpayers_sharing_deduction` de cero se acota a 1 y la deducción es el 15 % del gasto (ADR 003 §4.4).
  assertion result.foreign_language_learning_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Gasto_Negativo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Gasto_Negativo:
  definition result.language_expenses equals [-$100]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Clase `negative_money`: el 15 % de un gasto negativo es negativo y el suelo en `$0` lo lleva a cero (ADR 003 §4.1).
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Renta_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Renta_Individual_Menos_Un_Centimo:
  definition result.language_expenses equals [$200]
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.3: 32.999,99 euros de base imponible total están por debajo del límite individual de 33.000.
  assertion result.foreign_language_learning_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Renta_Individual_Exacta:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Renta_Individual_Exacta:
  definition result.language_expenses equals [$200]
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.3: el límite individual exacto de 33.000 euros conserva el derecho.
  assertion result.foreign_language_learning_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Renta_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Renta_Individual_Mas_Un_Centimo:
  definition result.language_expenses equals [$200]
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.3: 33.000,01 euros superan el límite individual y la deducción desaparece.
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Renta_Conjunta_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Renta_Conjunta_Menos_Un_Centimo:
  definition result.language_expenses equals [$200]
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.3: 52.799,99 euros están por debajo del límite conjunto de 52.800.
  assertion result.foreign_language_learning_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Renta_Conjunta_Exacta:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Renta_Conjunta_Exacta:
  definition result.language_expenses equals [$200]
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.3: el límite conjunto exacto de 52.800 euros conserva el derecho.
  assertion result.foreign_language_learning_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2IB07_2_Renta_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Renta_Conjunta_Mas_Un_Centimo:
  definition result.language_expenses equals [$200]
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.3: 52.800,01 euros superan el límite conjunto y la deducción desaparece.
  assertion result.foreign_language_learning_deduction = $0.00
```

## Artículo 4 ter. Deducción para cursar estudios de educación superior fuera de la isla de residencia habitual

```catala
#[test]
declaration scope Test_W2IB07_3_Cero_Descendientes:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Cero_Descendientes:
  definition result.qualifying_descendants_count equals 0
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.1: sin descendientes computables no hay cuantía que deducir. El tope del 50 % de 7.000,00 euros son 3.500,00 y no llega a aplicarse.
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Un_Descendiente:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Un_Descendiente:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.1: 1.800 euros por descendiente, por debajo del tope del 50 % de 7.000,00 euros (3.500,00).
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Dos_Descendientes:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Dos_Descendientes:
  definition result.qualifying_descendants_count equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.1: dos descendientes dan 3.600,00 euros y el 50 % de una cuota íntegra de 7.000,00 son 3.500,00, así que el tope recorta la deducción en 100,00 euros.
  assertion result.higher_education_away_from_island_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Tope_Cincuenta_Por_Ciento_Bajo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Tope_Cincuenta_Por_Ciento_Bajo:
  definition result.qualifying_descendants_count equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,700
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.1: con tres descendientes la deducción son 5.400,00 euros, pero el 50 % de una cuota íntegra de 10.700,00 son 5.350,00 y el tope manda.
  assertion result.higher_education_away_from_island_deduction = $5,350.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Tope_Cincuenta_Por_Ciento_Exacto:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Tope_Cincuenta_Por_Ciento_Exacto:
  definition result.qualifying_descendants_count equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,800
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.1: con una cuota íntegra de 10.800,00 euros el tope son 5.400,00, exactamente la deducción por tres descendientes; el importe se mantiene.
  assertion result.higher_education_away_from_island_deduction = $5,400.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Tope_Cincuenta_Por_Ciento_Superado:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Tope_Cincuenta_Por_Ciento_Superado:
  definition result.qualifying_descendants_count equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,900
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.1: con una cuota íntegra de 10.900,00 euros el tope son 5.450,00 y la deducción se queda en los 5.400,00 de los tres descendientes.
  assertion result.higher_education_away_from_island_deduction = $5,400.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Tope_Al_Centimo_Medio:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Tope_Al_Centimo_Medio:
  definition result.qualifying_descendants_count equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,799.99
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.1: el 50 % de una cuota de 10.799,99 euros son 5.399,995; restados de los 5.400,00 de la deducción, el tope queda un céntimo por debajo, y la conversión única a `money` redondea los 5.399,995 a 5.400,00 (ADR 003 §3.d.1).
  assertion result.higher_education_away_from_island_deduction = $5,400.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Prorrateo_Dos_Contribuyentes:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Prorrateo_Dos_Contribuyentes:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 2
  # Art. 4 ter.2: la deducción se prorratea por partes iguales entre los ascendientes que tributan individualmente; con dos declarantes son 900,00 euros.
  assertion result.higher_education_away_from_island_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Prorrateo_Tres_Contribuyentes:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Prorrateo_Tres_Contribuyentes:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 3
  # Art. 4 ter.2: con tres ascendientes la deducción de un descendiente son 600,00 euros.
  assertion result.higher_education_away_from_island_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Divisor_Cero:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Divisor_Cero:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 0
  # Clase `zero_divisor`: un `taxpayers_sharing_deduction` de cero se acota a 1 con `Integer.max` (ADR 003 §4.4).
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Cuota_Negativa:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Cuota_Negativa:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals -$5,000
  definition result.taxpayers_sharing_deduction equals 1
  # Clase `negative_money`: una cuota íntegra autonómica negativa deja el tope del 50 % en -2.500,00 y el suelo en `$0` anula la deducción (ADR 003 §4.1).
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Descendientes_Negativos:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Descendientes_Negativos:
  definition result.qualifying_descendants_count equals -1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 1
  # Clase `negative_money`: un contador de descendientes fuera de contrato se acota en cero y no resta a la deducción.
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Renta_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Renta_Individual_Menos_Un_Centimo:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.3.b): 32.999,99 euros de base imponible total están por debajo del límite individual de 33.000.
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Renta_Individual_Exacta:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Renta_Individual_Exacta:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.3.b): el límite individual exacto de 33.000 euros conserva el derecho, porque la exclusión pide una base «superior a» ese importe.
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Renta_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Renta_Individual_Mas_Un_Centimo:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.3.b): 33.000,01 euros superan el límite individual y la deducción no es aplicable.
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Renta_Conjunta_Menos_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Renta_Conjunta_Menos_Un_Centimo:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.3.b): 52.799,99 euros están por debajo del límite conjunto de 52.800.
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Renta_Conjunta_Exacta:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Renta_Conjunta_Exacta:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.3.b): el límite conjunto exacto de 52.800 euros conserva el derecho.
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2IB07_3_Renta_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_W2IB07_3_Renta_Conjunta_Mas_Un_Centimo:
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $7,000
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 ter.3.b): 52.800,01 euros superan el límite conjunto y la deducción no es aplicable.
  assertion result.higher_education_away_from_island_deduction = $0.00
```

## Fronteras completadas en la revisión de la tanda (art. 4 bis.1, tope de 110 euros por hijo)

El tope de 110 euros por hijo del art. 4 bis.1 estaba probado en `u - 0.01` (109,99), en `u` (110,00)
y en dos importes por encima cuyo 15 % no llega al céntimo de más. Falta el punto `u + 0.01` del
tope: el gasto cuyo 15 % son exactamente 110,01 euros. Como en los demás topes de la tanda, el
`u + 0.01` no se puede aseverar como resultado, pero sí fijar el importe previo al tope, que es el
que discrimina el céntimo.

```catala
#[test]
declaration scope Test_W2IB07_2_Tope_110_Mas_Un_Centimo:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_W2IB07_2_Tope_110_Mas_Un_Centimo:
  definition result.language_expenses equals [$733.40]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 4 bis.1: el 15 % de 733,40 euros son 110,01 exactos, el punto `u + 0.01` del tope de 110
  # euros por hijo. Sin tope la deducción sería $110.01 y el límite la deja en $110.00.
  assertion result.foreign_language_learning_deduction = $110.00
```
