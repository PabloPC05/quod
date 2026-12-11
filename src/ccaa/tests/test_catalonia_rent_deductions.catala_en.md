> Using Catalonia_rent_deductions
> Using Fiscal_types

# Tests de frontera — W2-CT-05. Deducción por alquiler de la vivienda habitual y por alquiler de la
# vivienda habitual de víctimas de violencia machista (arts. 612-3 y 612-11)

Los umbrales en dinero del ticket —30.000, 45.000, 500, 1.000 y 1.200 euros— se prueban en
`u-0.01`, `u` y `u+0.01`, y las dos bases de las deducciones en `$0` y `$0.01`. Los tres topes (500,
1.000 y 1.200 euros) cortan el resultado por arriba, de modo que su `u+0.01` no es alcanzable como
importe final: se prueba sobre el producto sin tope, que el límite devuelve al importe legal. Los
porcentajes del ticket —10 %, 20 % y 25 %— y la edad de 35 años, los 183 días, el 65 % de
discapacidad y los tres ejercicios consecutivos no son umbrales de decisión monetarios sino el tipo
aplicable o el requisito de la letra a): se fijan en su valor exacto y en los dos puntos que los
hacen cambiar de lado (34/35/36 años, 182/183/184 días, `Between33And65`/`AtLeast65`, 2/3/4
ejercicios).

El caso de control del ADR 005 §4 —dos declarantes del apartado 1 con 6.000 euros de gasto total dan
300,00 euros cada uno, no 250,00— está en `Test_W2CT05_3_Reparto_Caso_De_Control_300` y su
contraste en `Test_W2CT05_3_Reparto_Sin_Tope_Del_Dividendo_250`, que distingue repartir el dividendo
topado de topar la parte de cada uno.

Las tres clases de entrada del ticket se cubren así: `negative_money`, con un gasto y una cantidad
satisfecha negativos que dejan la deducción en `$0` (ADR 003 §4.1); `zero_divisor`, con
`taxpayers_with_right_for_same_dwelling` a 0, que es la precondición que el ADR 003 §4.4 deja al
llamador y el módulo acota con `Integer.max`; y `boundary_dates`, con nacimientos en fin de mes y
el 29 de febrero de un año bisiesto, además de la fecha de devengo del 31 de diciembre.

Los importes esperados están calculados a mano desde los arts. 612-3 y 612-11 del Decreto
Legislativo 1/2024, sin ejecutar el módulo. En el art. 612-3 la cadena es
`min(10 % × gasto total; 1.000) / declarantes`, topada después por los 500 o 1.000 euros del
apartado 1, 2 o 3, con una sola conversión a `money`.

## Artículo 612-3. Deducción por alquiler de la vivienda habitual


```catala
#[test]
declaration scope Test_W2CT05_3_Base_Cero:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Base_Cero:
  definition result.total_dwelling_rent_expenditure equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # `$0` de gasto total: el 10 % es 0 y la deducción no llega al céntimo.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Base_Un_Centimo:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Base_Un_Centimo:
  definition result.total_dwelling_rent_expenditure equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # `$0.01` de gasto total: el 10 % son 0,001 euros, que la conversión única a
  # `money` redondea a 0,00 (ADR 003 §3.d.1).
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Edad_Treinta_Y_Cuatro:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Edad_Treinta_Y_Cuatro:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # 34 años a la fecha de devengo: la letra a) pide «35 años o menos» y se cumple.
  # 10 % de 6.000 son 600, topados a 500 por el apartado 1.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Edad_Treinta_Y_Cinco_El_Mismo_Dia_Del_Devengo:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Edad_Treinta_Y_Cinco_El_Mismo_Dia_Del_Devengo:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # 35 años cumplidos exactamente el día del devengo (31 de diciembre): el aniversario
  # cuenta y la circunstancia se cumple (ADR 001 y ADR 003 §1.3).
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Edad_Treinta_Y_Cinco_Fin_De_Mes:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Edad_Treinta_Y_Cinco_Fin_De_Mes:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-01-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # Nacimiento en fin de mes: el aniversario del 31 de enero ya pasó y la edad es 35.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Edad_Treinta_Y_Seis:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Edad_Treinta_Y_Seis:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # 36 años a la fecha de devengo: se pasa del umbral de la letra a) y, sin ninguna otra
  # circunstancia, no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Paro_Ciento_Ochenta_Y_Dos_Dias:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Paro_Ciento_Ochenta_Y_Dos_Dias:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 182
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # 182 días en paro: la letra a) pide «183 días o más» y no se cumple.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Paro_Ciento_Ochenta_Y_Tres_Dias:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Paro_Ciento_Ochenta_Y_Tres_Dias:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 183
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # 183 días en paro: el umbral exacto de la letra a) abre el derecho.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Paro_Ciento_Ochenta_Y_Cuatro_Dias:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Paro_Ciento_Ochenta_Y_Cuatro_Dias:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 184
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # 184 días en paro: por encima del umbral se sigue cumpliendo la letra a).
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Discapacidad_Sin_Grado:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Discapacidad_Sin_Grado:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # Sin grado de discapacidad acreditado no concurre la tercera circunstancia de la
  # letra a).
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Discapacidad_Entre_Treinta_Y_Tres_Y_Sesenta_Y_Cinco:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Discapacidad_Entre_Treinta_Y_Tres_Y_Sesenta_Y_Cinco:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals Between33And65
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # Grado entre el 33 % y el 65 %: la letra a) pide «igual o superior al 65 %» y no se
  # alcanza.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Discapacidad_Al_Menos_Sesenta_Y_Cinco:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Discapacidad_Al_Menos_Sesenta_Y_Cinco:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals AtLeast65
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # Grado igual o superior al 65 %: se cumple la tercera circunstancia de la letra a).
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Viudedad_Sin_Edad:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Viudedad_Sin_Edad:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # El llamador no acredita la viudedad con 65 años o más: la cuarta circunstancia de
  # la letra a) no concurre.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Viudedad_Con_Sesenta_Y_Cinco_Anios:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Viudedad_Con_Sesenta_Y_Cinco_Anios:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals true
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # Viudedad con 65 años o más: la cuarta circunstancia de la letra a) abre el derecho
  # aunque el contribuyente tenga más de 35 años.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Limite_Renta_Individual_U_Menos:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Limite_Renta_Individual_U_Menos:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $29,999.99
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u-0.01 del límite de la letra b): 29.999,99 euros no superan los 30.000 y la
  # deducción se aplica.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Limite_Renta_Individual_U:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Limite_Renta_Individual_U:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.00
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u del límite de la letra b): «no sea superior a 30.000 euros» es `<=`, así que el
  # importe exacto cumple (ADR 003 §1.1).
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Limite_Renta_Individual_U_Mas:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Limite_Renta_Individual_U_Mas:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.01
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u+0.01 del límite de la letra b): un céntimo por encima ya no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Limite_Renta_Conjunta_U_Menos:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Limite_Renta_Conjunta_U_Menos:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $44,999.99
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u-0.01 del límite de la unidad familiar del apartado 3: 44.999,99 euros no superan
  # los 45.000. Con el tope de 1.000 de la conjunta, 600 de dividendo no llegan al tope.
  assertion result.primary_residence_rent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Limite_Renta_Conjunta_U:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Limite_Renta_Conjunta_U:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $45,000.00
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u del límite de la unidad familiar del apartado 3: el importe exacto cumple.
  assertion result.primary_residence_rent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Limite_Renta_Conjunta_U_Mas:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Limite_Renta_Conjunta_U_Mas:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $45,000.01
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u+0.01 del límite de la unidad familiar: 45.000,01 euros lo superan y, como el
  # contribuyente no cumple la letra b), no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Tope_Quinientos_U_Menos:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Tope_Quinientos_U_Menos:
  definition result.total_dwelling_rent_expenditure equals $4,999.90
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u-0.01 del tope de 500 euros: el 10 % de 4.999,90 son 499,99 y aún no se alcanza.
  assertion result.primary_residence_rent_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2CT05_3_Tope_Quinientos_U:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Tope_Quinientos_U:
  definition result.total_dwelling_rent_expenditure equals $5,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u del tope: el 10 % de 5.000 son 500,00, justo el máximo del apartado 1.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Tope_Quinientos_U_Mas:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Tope_Quinientos_U_Mas:
  definition result.total_dwelling_rent_expenditure equals $5,000.10
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u+0.01 del tope: el 10 % de 5.000,10 serían 500,01 y el límite lo devuelve a 500,00.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Tope_Quinientos_Base_Alta:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Tope_Quinientos_Base_Alta:
  definition result.total_dwelling_rent_expenditure equals $12,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # Base muy por encima del tope: 1.200 de producto sin tope quedan en 500,00.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Tope_Mil_Familia_U_Menos:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Tope_Mil_Familia_U_Menos:
  definition result.total_dwelling_rent_expenditure equals $9,999.90
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u-0.01 del tope de 1.000 euros del apartado 2: 999,99 todavía no lo alcanzan.
  assertion result.primary_residence_rent_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2CT05_3_Tope_Mil_Familia_U:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Tope_Mil_Familia_U:
  definition result.total_dwelling_rent_expenditure equals $10,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u del tope del apartado 2: son 1.000,00 exactos, el máximo legal y también el tope
  # del dividendo del apartado 5.
  assertion result.primary_residence_rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Tope_Mil_Familia_U_Mas:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Tope_Mil_Familia_U_Mas:
  definition result.total_dwelling_rent_expenditure equals $10,000.10
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # u+0.01 del tope del apartado 2: el producto serían 1.000,01 y el dividendo del
  # apartado 5 ya está topado en 1.000,00.
  assertion result.primary_residence_rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Familia_Sin_Letra_B:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Familia_Sin_Letra_B:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.01
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # El apartado 2 exige además el requisito de la letra b): con 30.000,01 euros de base
  # menos el mínimo personal y familiar tampoco hay deducción para la familia numerosa.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Familia_Sube_El_Tope_De_Quinientos_A_Mil:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Familia_Sube_El_Tope_De_Quinientos_A_Mil:
  definition result.total_dwelling_rent_expenditure equals $8,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # Mismo gasto de 8.000 euros: con familia numerosa o monoparental el tope es de 1.000
  # y el 10 % (800,00) pasa entero; sin ella el apartado 1 lo dejaría en 500,00.
  assertion result.primary_residence_rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Conjunta_Tope_Mil_Del_Apartado_Tres:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Conjunta_Tope_Mil_Del_Apartado_Tres:
  definition result.total_dwelling_rent_expenditure equals $20,000
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # En tributación conjunta el apartado 3 eleva el tope a 1.000 euros: el dividendo ya
  # está topado en 1.000 y el 10 % de 20.000 no los supera.
  assertion result.primary_residence_rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Conjunta_Sin_Circunstancias:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Conjunta_Sin_Circunstancias:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # En conjunta sin circunstancias de la letra a) ni familia numerosa o monoparental el
  # apartado 3 no se activa y no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Reparto_Caso_De_Control_300:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Reparto_Caso_De_Control_300:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  # Caso de control del ADR 005 §4: dos declarantes del apartado 1 con 6.000 euros de
  # gasto total. El dividendo es el 10 % del gasto total (600), se divide por dos (300) y
  # el tope de 500 no lo recorta: 300,00 euros cada uno, no 250,00.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Reparto_Sin_Tope_Del_Dividendo_250:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Reparto_Sin_Tope_Del_Dividendo_250:
  definition result.total_dwelling_rent_expenditure equals $5,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  # Contraste del reparto: con 5.000 euros de gasto total el dividendo es 500 y la parte
  # de cada declarante 250,00. La entrada es el gasto de la vivienda, no lo que paga cada
  # uno, así que el importe no depende del número de declarantes hasta que actúa el tope
  # del dividendo.
  assertion result.primary_residence_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Reparto_Tres_Declarantes:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Reparto_Tres_Declarantes:
  definition result.total_dwelling_rent_expenditure equals $9,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 3
  # Tres declarantes con 9.000 euros de gasto total: dividendo 900, parte 300,00 y el
  # tope de 500 no recorta.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Reparto_Cap_Tope_Individual_Despues:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Reparto_Cap_Tope_Individual_Despues:
  definition result.total_dwelling_rent_expenditure equals $30,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  # El orden de las tres operaciones del apartado 5: dividendo min(3.000; 1.000) = 1.000,
  # reparto 500 y tope individual de 500 después, que no recorta. Topar antes de repartir
  # habría dado lo mismo aquí, pero no en el caso de dos declarantes del apartado 2.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Reparto_Familia_Dos_Declarantes:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Reparto_Familia_Dos_Declarantes:
  definition result.total_dwelling_rent_expenditure equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals true
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  # Dos declarantes de familia numerosa: dividendo min(2.000; 1.000) = 1.000, parte 500
  # y el tope del apartado 2 (1.000) no recorta. La vivienda deduce 1.000 euros entre los
  # dos, el máximo del apartado 5.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Divisor_Cero:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Divisor_Cero:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 0
  # `zero_divisor`: el contrato deja al llamador la precondición `>= 1` y el módulo acota
  # el divisor con `Integer.max` (ADR 003 §4.4), de modo que el reparto no divide por cero
  # y la deducción es la del declarante único.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Base_Negativa:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Base_Negativa:
  definition result.total_dwelling_rent_expenditure equals -$6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # `negative_money`: un gasto de -6.000 euros está fuera de dominio, pero la deducción
  # en cuota es una minoración y nunca es negativa (ADR 003 §4.1): 0,00.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Base_Negativa_Con_Reparto:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Base_Negativa_Con_Reparto:
  definition result.total_dwelling_rent_expenditure equals -$1,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 2
  # `negative_money` con reparto: el suelo en 0,00 se aplica a la parte del declarante.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Boundary_Fecha_Nacimiento_Veintinueve_Febrero:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Boundary_Fecha_Nacimiento_Veintinueve_Febrero:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # `boundary_dates`: nacido el 29 de febrero de un año bisiesto; en 2026 el aniversario
  # se recorta al 28 de febrero (ADR 001) y la edad a 31 de diciembre es 34, así que la
  # letra a) se cumple.
  assertion result.primary_residence_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT05_3_Sin_Ninguna_Circunstancia:
  output result scope Catalonia_rent_deductions.CataloniaPrimaryResidenceRentDeduction
scope Test_W2CT05_3_Sin_Ninguna_Circunstancia:
  definition result.total_dwelling_rent_expenditure equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.widow_or_widower_aged_65_or_over equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.family_unit_income_minus_allowance equals $20,000
  definition result.large_or_single_parent_family equals false
  definition result.taxpayers_with_right_for_same_dwelling equals 1
  # Ninguna de las cuatro circunstancias de la letra a) ni el apartado 2: el requisito de
  # la letra b) no basta por sí solo y la deducción es 0,00.
  assertion result.primary_residence_rent_deduction = $0.00
```


## Artículo 612-11. Deducción por alquiler de la vivienda habitual de víctimas de violencia machista

```catala
#[test]
declaration scope Test_W2CT05_11_Base_Cero:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Base_Cero:
  definition result.rent_amounts_paid equals $0
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # `$0` de cantidades satisfechas: no hay base sobre la que aplicar el 20 %.
  assertion result.gender_violence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Base_Un_Centimo:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Base_Un_Centimo:
  definition result.rent_amounts_paid equals $0.01
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # `$0.01` de cantidades satisfechas: el 20 % son 0,002 euros, que la conversión única a
  # `money` redondea a 0,00.
  assertion result.gender_violence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Porcentaje_Veinte:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Porcentaje_Veinte:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # El 20 % de 4.000 euros son 800,00, por debajo del máximo de 1.000 del párrafo primero.
  assertion result.gender_violence_rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Tope_Mil_U_Menos:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Tope_Mil_U_Menos:
  definition result.rent_amounts_paid equals $4,999.95
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # u-0.01 del máximo de 1.000 euros: el 20 % de 4.999,95 son 999,99 y aún no se alcanza.
  assertion result.gender_violence_rent_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2CT05_11_Tope_Mil_U:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Tope_Mil_U:
  definition result.rent_amounts_paid equals $5,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # u del máximo del párrafo primero: el 20 % de 5.000 son 1.000,00 exactos.
  assertion result.gender_violence_rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Tope_Mil_U_Mas:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Tope_Mil_U_Mas:
  definition result.rent_amounts_paid equals $5,000.05
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # u+0.01 del máximo: el producto serían 1.000,01 y el tope lo devuelve a 1.000,00.
  assertion result.gender_violence_rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Porcentaje_Veinticinco_Discapacidad:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Porcentaje_Veinticinco_Discapacidad:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals AtLeast65
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # Discapacidad igual o superior al 65 %: el porcentaje sube al 25 % y el 25 % de 4.000
  # son 1.000,00, el máximo del párrafo primero.
  assertion result.gender_violence_rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Porcentaje_Veinticinco_Hijo_Menor:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Porcentaje_Veinticinco_Hijo_Menor:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # Hijo o hija menor de edad a cargo: basta esa circunstancia para elevar el porcentaje
  # al 25 %, sin necesidad de discapacidad.
  assertion result.gender_violence_rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Tope_Mil_Doscientos_U_Menos:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Tope_Mil_Doscientos_U_Menos:
  definition result.rent_amounts_paid equals $4,799.96
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals AtLeast65
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # u-0.01 del máximo de 1.200 euros: el 25 % de 4.799,96 son 1.199,99.
  assertion result.gender_violence_rent_deduction = $1,199.99
```

```catala
#[test]
declaration scope Test_W2CT05_11_Tope_Mil_Doscientos_U:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Tope_Mil_Doscientos_U:
  definition result.rent_amounts_paid equals $4,800
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # u del máximo del párrafo segundo: el 25 % de 4.800 son 1.200,00 exactos.
  assertion result.gender_violence_rent_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Tope_Mil_Doscientos_U_Mas:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Tope_Mil_Doscientos_U_Mas:
  definition result.rent_amounts_paid equals $4,800.04
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals true
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # u+0.01 del máximo del párrafo segundo: el producto serían 1.200,01 y el tope lo
  # devuelve a 1.200,00.
  assertion result.gender_violence_rent_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Discapacidad_Entre_Treinta_Y_Tres_Y_Sesenta_Y_Cinco:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Discapacidad_Entre_Treinta_Y_Tres_Y_Sesenta_Y_Cinco:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals Between33And65
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # Grado entre el 33 % y el 65 %: el párrafo segundo exige «igual o superior al 65 %»,
  # así que el porcentaje sigue siendo el 20 % y el tope 1.000.
  assertion result.gender_violence_rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Sin_Acreditacion:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Sin_Acreditacion:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals false
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # Sin la condición de víctima acreditada por los medios de la Ley 5/2008 no hay
  # deducción, por mucho que se satisfagan cantidades de alquiler.
  assertion result.gender_violence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Limite_Renta_U_Menos:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Limite_Renta_U_Menos:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $29,999.99
  definition result.years_applying_deduction equals 1
  # u-0.01 del límite de renta: 29.999,99 euros no superan los 30.000 anuales.
  assertion result.gender_violence_rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Limite_Renta_U:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Limite_Renta_U:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.00
  definition result.years_applying_deduction equals 1
  # u del límite de renta: «no sea superior a 30.000 euros anuales» es `<=` y el importe
  # exacto cumple (ADR 003 §1.1).
  assertion result.gender_violence_rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Limite_Renta_U_Mas:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Limite_Renta_U_Mas:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.01
  definition result.years_applying_deduction equals 1
  # u+0.01 del límite de renta: un céntimo por encima y no hay deducción.
  assertion result.gender_violence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Ejercicio_Segundo:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Ejercicio_Segundo:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 2
  # Segundo ejercicio consecutivo: dentro del máximo de tres del párrafo tercero.
  assertion result.gender_violence_rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Ejercicio_Tercero:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Ejercicio_Tercero:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 3
  # Tercer ejercicio consecutivo: sigue dentro del máximo de tres del párrafo tercero.
  assertion result.gender_violence_rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Ejercicio_Cuarto:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Ejercicio_Cuarto:
  definition result.rent_amounts_paid equals $4,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 4
  # Cuarto ejercicio consecutivo: se agota el máximo de tres del párrafo tercero y la
  # deducción es 0,00.
  assertion result.gender_violence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Cantidad_Negativa:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Cantidad_Negativa:
  definition result.rent_amounts_paid equals -$1,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals None
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # `negative_money`: una cantidad satisfecha negativa está fuera de dominio, pero la
  # deducción nunca es negativa (ADR 003 §4.1): 0,00.
  assertion result.gender_violence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT05_11_Cantidad_Negativa_Con_Elevacion:
  output result scope Catalonia_rent_deductions.CataloniaGenderViolenceRentDeduction
scope Test_W2CT05_11_Cantidad_Negativa_Con_Elevacion:
  definition result.rent_amounts_paid equals -$1,000
  definition result.gender_violence_victim_accredited equals true
  definition result.disability_level equals AtLeast65
  definition result.has_dependent_minor_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000
  definition result.years_applying_deduction equals 1
  # `negative_money` con el porcentaje y el tope elevados: el suelo en 0,00 se mantiene.
  assertion result.gender_violence_rent_deduction = $0.00
```
