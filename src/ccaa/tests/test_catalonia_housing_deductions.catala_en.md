> Using Catalonia_housing_deductions
> Using Fiscal_types

# Tests de frontera — W2-CT-06. Deducciones de vivienda habitual: rehabilitación y tramo autonómico de
# la inversión (arts. 612-4 y 613-1)

Los umbrales en dinero del ticket —9.040 euros del art. 612-4.2 y 30.000 euros del art. 613-1.2,
párrafo final— se prueban en `u-0.01`, `u` y `u+0.01`: `$9,039.99`, `$9,040.00` y `$9,040.01` en
`Test_W2CT06_1_Tope_Menos_Un_Centimo`, `Test_W2CT06_1_Tope_Exacto` y
`Test_W2CT06_1_Tope_Mas_Un_Centimo`, y `$29,999.99`, `$30,000.00` y `$30,000.01` en
`Test_W2CT06_2_Renta_Treinta_Mil_Menos_Un_Centimo`, `Test_W2CT06_2_Renta_Treinta_Mil_Exactos` y
`Test_W2CT06_2_Renta_Treinta_Mil_Mas_Un_Centimo`. Las base de las dos deducciones se prueban en
`$0` y `$0.01` (`Test_W2CT06_1_Base_Cero`, `Test_W2CT06_1_Base_Un_Centimo`,
`Test_W2CT06_2_Base_Cero` y `Test_W2CT06_2_Base_Un_Centimo`).

Los porcentajes del ticket —1,5 %, 7,5 %, 15 % y 9 %— no son umbrales de decisión monetarios sino el
tipo que se aplica a una base, así que se fijan con un importe que los discrimina:
`Test_W2CT06_1_Porcentaje_Un_Punto_Cinco` (1,5 % de 1.234,56 euros son 18,52),
`Test_W2CT06_2_Porcentaje_General_Siete_Y_Medio` (7,5 % de 10.000 euros son 750,00),
`Test_W2CT06_2_Obras_De_Adecuacion_Quince_Por_Ciento` (15 % de 2.000 euros son 300,00) y
`Test_W2CT06_2_Porcentaje_Nueve_Sustituye_Al_General` (9 % de 10.000 euros son 900,00, no 1.650,00:
el 9 % no se suma al 7,5 %, ADR 005 §7).

Los umbrales de las cuatro situaciones del art. 613-1.2 se prueban en los dos lados del corte: la edad
de treinta y dos años en 31, 32 y 33 años cumplidos; los 183 días en 182, 183 y 184; el 65 % de
discapacidad con `Between33And65` y `AtLeast65`; y la letra d) con y sin hijo en la unidad familiar.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con una cantidad satisfecha
negativa en cada deducción que deja el resultado en `$0.00` (ADR 003 §4.1); y `boundary_dates`, con
un nacimiento el último día de un mes (`|1994-01-31|`), otro el 29 de febrero de un año bisiesto
(`|1996-02-29|`) y la fecha de devengo del 31 de diciembre en todos los casos.

Los importes esperados están calculados a mano desde los arts. 612-4 y 613-1 del Decreto Legislativo
1/2024, sin ejecutar el módulo. El art. 612-4 es `1,5 % × min(cantidades; 9.040)` con una sola
conversión a `money`; el art. 613-1 es `porcentaje × inversión + 15 % × obras`, con los dos sumandos
en `decimal` y un único redondeo al céntimo (ADR 003 §3.d.1).

## Artículo 612-4. Deducción por rehabilitación de la vivienda habitual

```catala
#[test]
declaration scope Test_W2CT06_1_Base_Cero:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_W2CT06_1_Base_Cero:
  definition result.rehabilitation_amounts_paid equals $0
  # `$0` de cantidades satisfechas: el 1,5 % es 0 y la deducción no llega al céntimo.
  assertion result.rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT06_1_Base_Un_Centimo:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_W2CT06_1_Base_Un_Centimo:
  definition result.rehabilitation_amounts_paid equals $0.01
  # `$0.01` de cantidades satisfechas: el 1,5 % son 0,00015 euros, que la conversión única a `money`
  # redondea a 0,00 (ADR 003 §3.d.1).
  assertion result.rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT06_1_Cantidades_Negativas:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_W2CT06_1_Cantidades_Negativas:
  # Clase de entrada `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio
  # del llamador y el importe de la deducción es una minoración, así que la base se acota en `$0`
  # (ADR 003 §4.1).
  definition result.rehabilitation_amounts_paid equals -$1,000.00
  assertion result.rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT06_1_Tope_Menos_Un_Centimo:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_W2CT06_1_Tope_Menos_Un_Centimo:
  definition result.rehabilitation_amounts_paid equals $9,039.99
  # `u-0.01` del tope del art. 612-4.2: la base es la cantidad satisfecha y el 1,5 % son 135,59985
  # euros, que redondean a 135,60.
  assertion result.rehabilitation_deduction = $135.60
```

```catala
#[test]
declaration scope Test_W2CT06_1_Tope_Exacto:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_W2CT06_1_Tope_Exacto:
  definition result.rehabilitation_amounts_paid equals $9,040.00
  # `u` del art. 612-4.2: la base máxima de 9.040 euros; el 1,5 % son 135,60 exactos.
  assertion result.rehabilitation_deduction = $135.60
```

```catala
#[test]
declaration scope Test_W2CT06_1_Tope_Mas_Un_Centimo:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_W2CT06_1_Tope_Mas_Un_Centimo:
  definition result.rehabilitation_amounts_paid equals $9,040.01
  # `u+0.01` del art. 612-4.2: el céntimo que excede el tope ya no se computa, así que la deducción
  # se queda en los mismos 135,60 euros del tope exacto.
  assertion result.rehabilitation_deduction = $135.60
```

```catala
#[test]
declaration scope Test_W2CT06_1_Cantidades_Por_Encima_Del_Tope:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_W2CT06_1_Cantidades_Por_Encima_Del_Tope:
  definition result.rehabilitation_amounts_paid equals $20,000.00
  # El tope del art. 612-4.2 es de la base: 20.000 euros de cantidades satisfechas dan el 1,5 % de
  # 9.040, no el 1,5 % de 20.000 (que serían 300,00).
  assertion result.rehabilitation_deduction = $135.60
```

```catala
#[test]
declaration scope Test_W2CT06_1_Porcentaje_Un_Punto_Cinco:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_W2CT06_1_Porcentaje_Un_Punto_Cinco:
  definition result.rehabilitation_amounts_paid equals $1,234.56
  # Umbral del 1,5 % del art. 612-4.1: 1.234,56 por 0,015 son 18,5184 euros, que redondean a 18,52
  # con la conversión única a `money` (ADR 003 §3.d.1). Con el 2 % serían 24,69.
  assertion result.rehabilitation_deduction = $18.52
```

## Artículo 613-1. Deducción por inversión en la vivienda habitual

```catala
#[test]
declaration scope Test_W2CT06_2_Base_Cero:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Base_Cero:
  definition result.housing_investment_amounts_paid equals $0
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # `$0` en las dos bases: ni el 7,5 % ni el 15 % llegan al céntimo.
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Base_Un_Centimo:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Base_Un_Centimo:
  definition result.housing_investment_amounts_paid equals $0.01
  definition result.disability_adaptation_works_amounts_paid equals $0.01
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # `$0.01` en cada base: el 7,5 % son 0,00075 euros y el 15 % 0,0015, que suman 0,00225 y redondean
  # a 0,00 en la conversión única (ADR 003 §3.d.1).
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Porcentaje_General_Siete_Y_Medio:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Porcentaje_General_Siete_Y_Medio:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # Art. 613-1.1.a): «Con carácter general, el 7,5 %». El 7,5 % de 10.000 euros son 750,00.
  assertion result.primary_residence_investment_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Porcentaje_Nueve_Sustituye_Al_General:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Porcentaje_Nueve_Sustituye_Al_General:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |2000-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # Art. 613-1.2: 26 años, vivienda adquirida antes del 30 de julio de 2011 y renta por debajo de
  # 30.000 euros: el 9 % de 10.000 son 900,00. No son 1.650,00 porque el 9 % sustituye al 7,5 % y no
  # se le suma (ADR 005 §7), ni 1.575,00 porque no hay dos bases sobre la misma inversión.
  assertion result.primary_residence_investment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Porcentaje_Nueve_Sin_Adquisicion_Antes_De_2011:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Porcentaje_Nueve_Sin_Adquisicion_Antes_De_2011:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |2000-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # Art. 613-1.2: sin adquisición ni pagos anteriores al 30 de julio de 2011 no se aplica el 9 %
  # aunque se cumpla la letra a); rige el 7,5 % del apartado 1.
  assertion result.primary_residence_investment_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Porcentaje_Nueve_Sin_Situacion_Del_Apartado_Dos:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Porcentaje_Nueve_Sin_Situacion_Del_Apartado_Dos:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # Art. 613-1.2: con 40 años, sin días de paro, sin discapacidad y sin hijos no concurre ninguna de
  # las situaciones de las letras a) a d), así que se aplica el 7,5 % general.
  assertion result.primary_residence_investment_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Obras_De_Adecuacion_Quince_Por_Ciento:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Obras_De_Adecuacion_Quince_Por_Ciento:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $2,000.00
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals AtLeast65
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # Art. 613-1.1.b): el 15 % sobre su propia base, las obras de adecuación del art. 68.1.4 LIRPF,
  # son 300,00, que se suman a los 750,00 del 7,5 % sobre la inversión (ADR 005 §7).
  assertion result.primary_residence_investment_deduction = $1,050.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Obras_De_Adecuacion_Con_El_Nueve:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Obras_De_Adecuacion_Con_El_Nueve:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $2,000.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |2000-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # Las dos bases del art. 613-1 con sus dos porcentajes: 9 % de 10.000 son 900,00 y el 15 % de
  # 2.000 son 300,00, que suman 1.200,00 (ADR 005 §7). El 15 % no compite con el 9 %.
  assertion result.primary_residence_investment_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Edad_Treinta_Y_Uno:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Edad_Treinta_Y_Uno:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # 31 años a la fecha de devengo: «treinta y dos años o menos» se cumple y el 9 % da 900,00.
  assertion result.primary_residence_investment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Edad_Treinta_Y_Dos_El_Mismo_Dia_Del_Devengo:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Edad_Treinta_Y_Dos_El_Mismo_Dia_Del_Devengo:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1994-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # `u` de los treinta y dos años del art. 613-1.2.a): 32 años cumplidos exactamente el día del
  # devengo, 31 de diciembre (ADR 001 y ADR 003 §1.3). El 9 % da 900,00.
  assertion result.primary_residence_investment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Edad_Treinta_Y_Tres:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Edad_Treinta_Y_Tres:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1993-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # `u+1` de los treinta y dos años: 33 años cumplidos el día del devengo quedan fuera del
  # «treinta y dos años o menos» y rige el 7,5 % general, 750,00.
  assertion result.primary_residence_investment_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Paro_Ciento_Ochenta_Y_Dos_Dias:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Paro_Ciento_Ochenta_Y_Dos_Dias:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 182
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # `u-1` de los 183 días del art. 613-1.2.b): «ciento ochenta y tres días o más» no se cumple con
  # 182 y el porcentaje es el 7,5 % general.
  assertion result.primary_residence_investment_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Paro_Ciento_Ochenta_Y_Tres_Dias:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Paro_Ciento_Ochenta_Y_Tres_Dias:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 183
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # `u` de los 183 días: el día exacto cumple «o más» y el 9 % da 900,00.
  assertion result.primary_residence_investment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Paro_Ciento_Ochenta_Y_Cuatro_Dias:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Paro_Ciento_Ochenta_Y_Cuatro_Dias:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 184
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # `u+1` de los 183 días: también cumple y el 9 % da 900,00.
  assertion result.primary_residence_investment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Discapacidad_Treinta_Y_Tres_A_Sesenta_Y_Cinco:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Discapacidad_Treinta_Y_Tres_A_Sesenta_Y_Cinco:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals Between33And65
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # `u-1` del 65 % del art. 613-1.2.c): el grado del art. 60.3 LIRPF `Between33And65` no alcanza el
  # 65 % y el porcentaje es el 7,5 % general.
  assertion result.primary_residence_investment_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Discapacidad_Sesenta_Y_Cinco:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Discapacidad_Sesenta_Y_Cinco:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals AtLeast65
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # `u` del 65 %: «igual o superior al 65 %» se cumple con `AtLeast65` y el 9 % da 900,00.
  assertion result.primary_residence_investment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Hijo_En_La_Unidad_Familiar:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Hijo_En_La_Unidad_Familiar:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals true
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # Art. 613-1.2.d): formar parte de una unidad familiar con por lo menos un hijo a la fecha de
  # devengo abre el 9 %, así que la deducción son 900,00.
  assertion result.primary_residence_investment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Renta_Treinta_Mil_Menos_Un_Centimo:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Renta_Treinta_Mil_Menos_Un_Centimo:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |2000-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $29,999.99
  # `u-0.01` del límite del párrafo final del art. 613-1.2: por debajo de 30.000 euros el 9 % se
  # aplica y la deducción son 900,00.
  assertion result.primary_residence_investment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Renta_Treinta_Mil_Exactos:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Renta_Treinta_Mil_Exactos:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |2000-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.00
  # `u` del límite: «no exceda de 30.000 euros» es `<=`, así que el importe exacto mantiene el 9 %
  # y la deducción son 900,00 (ADR 003 §1.1).
  assertion result.primary_residence_investment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Renta_Treinta_Mil_Mas_Un_Centimo:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Renta_Treinta_Mil_Mas_Un_Centimo:
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |2000-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.01
  # `u+0.01` del límite: un céntimo por encima de 30.000 euros deja fuera el 9 % y vuelve el 7,5 %
  # general, 750,00. El límite solo condiciona el 9 %, no el 15 % de las obras ni el 7,5 %.
  assertion result.primary_residence_investment_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Inversion_Negativa:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Inversion_Negativa:
  # Clase de entrada `negative_money` en la base del 7,5 % (ADR 003 §4.1).
  definition result.housing_investment_amounts_paid equals -$1,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # El sumando del 7,5 % se acota en `0.0` y la deducción es 0,00, no negativa.
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Obras_Negativas:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Obras_Negativas:
  # Clase de entrada `negative_money` en la base del 15 % (ADR 003 §4.1).
  definition result.housing_investment_amounts_paid equals $0
  definition result.disability_adaptation_works_amounts_paid equals -$1,000.00
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals AtLeast65
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # El sumando del 15 % se acota en `0.0` y la deducción es 0,00, no negativa.
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Redondeo_Unico_De_La_Suma:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Redondeo_Unico_De_La_Suma:
  definition result.housing_investment_amounts_paid equals $100.10
  definition result.disability_adaptation_works_amounts_paid equals $100.10
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals AtLeast65
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  # Discriminante del redondeo único (ADR 003 §3.d.1): el 7,5 % de 100,10 son 7,5075 euros y el 15 %
  # de 100,10 son 15,015; la suma exacta es 22,5225 y redondea a 22,52. Redondeando cada sumando
  # antes de sumar saldría 7,51 + 15,02 = 22,53, que es la cifra que este test descarta.
  assertion result.primary_residence_investment_deduction = $22.52
```

```catala
#[test]
declaration scope Test_W2CT06_2_Nacimiento_Fin_De_Mes:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Nacimiento_Fin_De_Mes:
  # Clase de entrada `boundary_dates`: nacimiento el último día de un mes, donde se rompen los
  # cómputos de aniversario (ADR 003 §2.2). Nacido el 31 de enero de 1994, el 31 de diciembre de 2026
  # tiene 32 años cumplidos y se aplica el 9 % (900,00).
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1994-01-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT06_2_Nacimiento_Veintinueve_De_Febrero:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_W2CT06_2_Nacimiento_Veintinueve_De_Febrero:
  # Clase de entrada `boundary_dates`: nacimiento el 29 de febrero de un año bisiesto. Nacido el 29 de
  # febrero de 1996, en 2026 (no bisiesto) su aniversario es el 28 de febrero y a 31 de diciembre
  # tiene 30 años cumplidos: el 9 % da 900,00 (ADR 003 §2.2).
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```
