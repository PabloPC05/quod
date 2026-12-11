> Using Asturias_emancipation_and_vital_expenses_deductions
> Using Fiscal_types

# Tests de frontera — W2-AS-15. Emancipación de jóvenes y gastos vitales de hasta 35 años

Los seis umbrales en dinero del ticket —1.000, 35.000, 45.000, 28.000, 2.000 y 1.500 euros— se
prueban en `u-0.01`, `u` y `u+0.01`. Los tres topes (1.000, 2.000 y 1.500 euros) cortan el resultado
por arriba, de modo que su `u+0.01` no es alcanzable como importe final: se prueba sobre el gasto
satisfecho, que el tope devuelve al importe legal. Los gastos de las dos deducciones se prueban
además en `$0` y `$0.01`, el umbral de 1.000 y 28.000 se miden en las dos modalidades o en la única
que el precepto fija, y los umbrales de edad se prueban en los años enteros que los flanquean: 34,
35 y 36 en el art. 14 terdecies; 24, 25, 26, 29, 30, 31, 35 y 36 en el art. 14 sexdecies, con el año
30 en el tramo inferior porque así lo resuelve el Manual práctico de Renta 2025.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con gastos negativos en los dos
`scope`; `zero_divisor`, con las dos bases imponibles a `$0` —el campo que el módulo suma antes de
comparar y el único denominador posible de este contrato—, que devuelve el límite de base cumplido y
la deducción viva.

Los importes esperados están calculados a mano desde los arts. 14 terdecies y 14 sexdecies del
Decreto Legislativo 2/2014, sin ejecutar el módulo.

## Artículo 14 terdecies. Deducción por emancipación

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Tope_U_Menos:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Tope_U_Menos:
  definition result.emancipation_expenses equals $999.99
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u-0.01 del tope de 1.000 euros del art. 14 terdecies.1: el 100 % de 999,99 no alcanza el tope.
  assertion result.emancipation_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Tope_U:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Tope_U:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u del tope: 1.000,00 euros exactos son el máximo legal del apartado 1.
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Tope_U_Mas:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Tope_U_Mas:
  definition result.emancipation_expenses equals $1,000.01
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u+0.01 del tope: el céntimo que rebasa los 1.000 euros no se deduce.
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Base_Individual_U_Menos:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Base_Individual_U_Menos:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u-0.01 del umbral de 35.000 euros en individual (art. 14 terdecies.4).
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Base_Individual_U:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Base_Individual_U:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u del umbral individual: «no resulte superior a 35.000 euros» es `<=` y el importe exacto
  # conserva el derecho (ADR 003 §1.1).
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Base_Individual_U_Mas:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Base_Individual_U_Mas:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u+0.01 del umbral individual: el céntimo siguiente retira el derecho.
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Base_Conjunta_U_Menos:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Base_Conjunta_U_Menos:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # u-0.01 del umbral de 45.000 euros en conjunta.
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Base_Conjunta_U:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Base_Conjunta_U:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # u del umbral de la conjunta: 45.000,00 euros exactos conservan la deducción.
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Base_Conjunta_U_Mas:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Base_Conjunta_U_Mas:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # u+0.01 del umbral de la conjunta: sin derecho, importe cero.
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Umbral_Por_Modalidad:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Umbral_Por_Modalidad:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Joint
  # 41.000,00 euros de base imponible —la suma de las dos bases con su signo— rebasan los 35.000 de
  # la individual pero caben en los 45.000 de la conjunta: la modalidad elige el umbral.
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Edad_34:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Edad_34:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 34
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u-1 de la edad: 34 años a la fecha de la emancipación, dentro del «hasta 35 años».
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Edad_35:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Edad_35:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 35
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u de la edad: 35 años cumplidos a la emancipación entran («de hasta 35 años», ADR 002).
  assertion result.emancipation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Edad_36:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Edad_36:
  definition result.emancipation_expenses equals $1,000.00
  definition result.taxpayer_age_at_emancipation equals 36
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u+1 de la edad: emanciparse con 36 años ya cumplidos queda fuera del precepto.
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Gasto_Cero:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Gasto_Cero:
  definition result.emancipation_expenses equals $0
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Sin gastos no hay importe que deducir: 0,00 euros.
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Gasto_Cero_Centimo:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Gasto_Cero_Centimo:
  definition result.emancipation_expenses equals $0.01
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo de gasto es un céntimo de deducción.
  assertion result.emancipation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Gasto_Negativo:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Gasto_Negativo:
  definition result.emancipation_expenses equals -$1,000
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Una base negativa del llamador no puede producir una deducción negativa: suelo 0,00 euros
  # (ADR 003 §4.1).
  assertion result.emancipation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Emancipacion_Bases_Cero:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasEmancipationDeduction
scope Test_W2AS15_Emancipacion_Bases_Cero:
  definition result.emancipation_expenses equals $500.00
  definition result.taxpayer_age_at_emancipation equals 30
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Las dos bases a cero: la suma es 0,00 y el límite del apartado 4 se cumple; la deducción son los
  # 500,00 euros de gasto, por debajo del tope.
  assertion result.emancipation_deduction = $500.00
```

## Artículo 14 sexdecies. Deducción por gastos vitales

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Base_U_Menos:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Base_U_Menos:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $27,999.99
  definition result.savings_tax_base equals $0
  # u-0.01 del umbral de 28.000 euros del art. 14 sexdecies.1.
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Base_U:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Base_U:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $28,000.00
  definition result.savings_tax_base equals $0
  # u del umbral: 28.000,00 euros exactos conservan el derecho y el tope del tramo 26-30 es 1.500,00.
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Base_U_Mas:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Base_U_Mas:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $28,000.01
  definition result.savings_tax_base equals $0
  # u+0.01 del umbral: sin derecho, 0,00 euros.
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Base_Dos_Bases_Suman_U:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Base_Dos_Bases_Suman_U:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $2,000.00
  # Caso de control del ADR 007 §7: el umbral se mide sobre la suma de las dos bases (26.000 + 2.000
  # = 28.000,00, en el límite) y el tope del tramo 26-30 devuelve 1.500,00 sobre 3.000 de gasto.
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Base_Dos_Bases_Suman_U_Mas:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Base_Dos_Bases_Suman_U_Mas:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $26,000.01
  definition result.savings_tax_base equals $2,000.00
  # Frontera superior del ADR 007 §7: 28.000,01 euros de suma retiran el derecho.
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Conjunta_Base_Agregada:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Conjunta_Base_Agregada:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  # Caso del ADR 007 §7: en la conjunta con dos miembros de 27 y 40 años y 40.000,00 euros de base
  # agregada, la declaración entera se queda sin deducción; no hay umbral de 45.000 que la salve.
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Edad_24:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Edad_24:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 24
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # u-1 de la edad: 24 años, tramo de hasta 25 con tope de 2.000,00 euros.
  assertion result.vital_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Edad_25:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Edad_25:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 25
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # u de la edad: 25 años entran en «hasta 25 años» (ADR 003 §1.2), tope 2.000,00.
  assertion result.vital_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Edad_26:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Edad_26:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 26
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # u+1 de la edad: 26 años abren el tramo de 26 a 30, tope 1.500,00.
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Tope_Dos_Mil_U_Menos:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Tope_Dos_Mil_U_Menos:
  definition result.vital_expenses equals $1,999.99
  definition result.youngest_completed_age_in_period equals 25
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # u-0.01 del tope de 2.000 euros: el gasto cabe entero.
  assertion result.vital_expenses_deduction = $1,999.99
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Tope_Dos_Mil_U:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Tope_Dos_Mil_U:
  definition result.vital_expenses equals $2,000.00
  definition result.youngest_completed_age_in_period equals 25
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # u del tope: 2.000,00 euros son el máximo del tramo de hasta 25 años.
  assertion result.vital_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Tope_Dos_Mil_U_Mas:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Tope_Dos_Mil_U_Mas:
  definition result.vital_expenses equals $2,000.01
  definition result.youngest_completed_age_in_period equals 25
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # u+0.01 del tope: el céntimo que lo rebasa no se deduce.
  assertion result.vital_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Tope_Mil_Quinientos_U_Menos:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Tope_Mil_Quinientos_U_Menos:
  definition result.vital_expenses equals $1,499.99
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # u-0.01 del tope de 1.500 euros: el gasto cabe entero.
  assertion result.vital_expenses_deduction = $1,499.99
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Tope_Mil_Quinientos_U:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Tope_Mil_Quinientos_U:
  definition result.vital_expenses equals $1,500.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # u del tope: 1.500,00 euros son el máximo del tramo de 26 a 30 años.
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Tope_Mil_Quinientos_U_Mas:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Tope_Mil_Quinientos_U_Mas:
  definition result.vital_expenses equals $1,500.01
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # u+0.01 del tope: el céntimo que lo rebasa no se deduce.
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Edad_29:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Edad_29:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 29
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # Víspera de la frontera de 30 años: sigue en el tramo de 1.500,00.
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Edad_30:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Edad_30:
  definition result.vital_expenses equals $3,000.00
  definition result.youngest_completed_age_in_period equals 30
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # Año 30: el texto solapa los dos tramos y el Manual práctico de Renta 2025 lo asigna al de mayor
  # cuantía, de modo que el tope es 1.500,00 y no 1.000,00.
  assertion result.vital_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Edad_31:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Edad_31:
  definition result.vital_expenses equals $1,200.00
  definition result.youngest_completed_age_in_period equals 31
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # 31 años abre el tramo de 1.000,00 euros de tope.
  assertion result.vital_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Edad_35:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Edad_35:
  definition result.vital_expenses equals $1,500.00
  definition result.youngest_completed_age_in_period equals 35
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # 35 años siguen dentro de «hasta 35 años» y del tramo de 1.000,00 euros.
  assertion result.vital_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Edad_36:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Edad_36:
  definition result.vital_expenses equals $1,000.00
  definition result.youngest_completed_age_in_period equals 36
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # 36 años quedan fuera del art. 14 sexdecies: sin deducción.
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Gasto_Cero:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Gasto_Cero:
  definition result.vital_expenses equals $0
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # Sin gastos vitales no hay importe que deducir.
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Gasto_Cero_Centimo:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Gasto_Cero_Centimo:
  definition result.vital_expenses equals $0.01
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # Un céntimo de gasto es un céntimo de deducción.
  assertion result.vital_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Gasto_Negativo:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Gasto_Negativo:
  definition result.vital_expenses equals -$5,000
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  # Un gasto negativo del llamador no resta ni vence al tope: suelo 0,00 euros (ADR 003 §4.1).
  assertion result.vital_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS15_Vitales_Bases_Cero:
  output result scope Asturias_emancipation_and_vital_expenses_deductions.AsturiasVitalExpensesDeduction
scope Test_W2AS15_Vitales_Bases_Cero:
  definition result.vital_expenses equals $300.00
  definition result.youngest_completed_age_in_period equals 27
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  # Las dos bases a cero: la suma es 0,00 y los 28.000 euros del apartado 1 se cumplen; la deducción
  # son los 300,00 euros de gasto, por debajo del tope.
  assertion result.vital_expenses_deduction = $300.00
```
