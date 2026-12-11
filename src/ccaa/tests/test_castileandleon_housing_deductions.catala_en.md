> Using CastileAndLeon_housing_deductions
> Using Fiscal_types

# Tests de frontera — W2-CL-09. Deducciones en materia de vivienda (art. 7 de Castilla y León)

Los umbrales del ticket son las bases máximas de 10.000 y 20.000 euros, el valor máximo de la
vivienda de 150.000,00 euros, el alquiler mensual de 300 euros, las poblaciones de 10.000 y 3.000
habitantes, la distancia de 30 kilómetros, la edad de 36 años, la fecha de 1 de enero de 2023 y el
tipo del 15 %. Los importes en `money` se prueban en `u - 0.01`, `u` y `u + 0.01`; las poblaciones y
la distancia, que son `integer`, en `u - 1`, `u` y `u + 1`. `$0` se prueba en `$0` y en `$0.01`.

Los importes esperados están calculados a mano desde el texto legal: el 15 % de la base, con la base
acotada antes del producto en su máximo legal y un solo redondeo al céntimo (ADR 003 §3.d.1). Así,
12.000,00 euros de cantidad satisfecha con un tope de 10.000 dan 1.500,00 (el 15 % de 10.000,00) y no
1.800,00, y 6.666,61 dan 999,99 porque el producto exacto es 999,9915. En las bases acotadas al tope
el céntimo por encima del máximo no cambia el resultado —el 15 % de 10.000,01 redondea a 1.500,00
igual que el de 10.000,00—, de modo que la frontera del tope se documenta con un importe claramente
superior al máximo y la de `u ± 0.01` con el céntimo de debajo.

El requisito de municipio del art. 7.1.c) se prueba con los dos umbrales de la letra: hasta 10.000
habitantes con carácter general y hasta 3.000 «si dista menos de 30 kilómetros de la capital de la
provincia», que es la excepción que endurece el límite para los municipios cercanos. Los casos de
2.999, 3.000, 3.001 y 5.000 habitantes, cruzados con 29, 30, 31 y 40 kilómetros, fijan la
comparación de la población, de la distancia y del umbral que selecciona la distancia (ADR 003 §1.2,
reglas 3 y 5).

Las dos clases de entrada del ticket se cubren así: `boundary_dates`, con el devengo en |2026-12-31|
—fin de mes—, con el 36.º cumpleaños el mismo día del devengo (|1990-12-31|) y con la fecha de
adquisición en |2022-12-31| y |2023-01-01|; y `negative_money`, con cantidades satisfechas e
invertidas negativas, que son datos fuera de dominio del llamador y que el suelo en `$0` acota (ADR
003 §4.1 y §4.4).

```catala
#[test]
declaration scope Test_W2CL09_Coder_01_Base_Acotada_Al_Maximo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_01_Base_Acotada_Al_Maximo:
  # Art. 7.1, párrafo de la base máxima: «La base máxima de esta deducción será de 10.000 euros anuales». Con
  # 12.000,00 euros satisfechos la base se acota en 10.000,00 y el 15 % son 1.500,00, no los
  # 1.800,00 del 15 % de la cantidad sin tope.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_02_Tipo_Del_15_Por_Ciento:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_02_Tipo_Del_15_Por_Ciento:
  # Art. 7.1, párrafo primero: «podrán deducirse el 15 % de las cantidades satisfechas». 5.000,00
  # euros por debajo del tope dan 750,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_03_Redondeo_Unico_A_La_Baja:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_03_Redondeo_Unico_A_La_Baja:
  # ADR 003 §3.d.1: un solo redondeo al céntimo al final. El 15 % de 6.666,61 es 999,9915, que se
  # redondea a 999,99; no hay redondeo intermedio que lo suba a 1.000,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $6,666.61
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_04_Redondeo_Unico_Al_Alza:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_04_Redondeo_Unico_Al_Alza:
  # ADR 003 §3.d.1: el 15 % de 6.666,67 es 1.000,0005 y redondea a 1.000,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $6,666.67
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_05_Base_Cero:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_05_Base_Cero:
  # Art. 7.1: sin cantidades satisfechas no hay base y la deducción es 0,00 (frontera del `$0`).
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_06_Base_Un_Centimo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_06_Base_Un_Centimo:
  # Frontera del `$0` por arriba: el 15 % de 0,01 es 0,0015 y redondea a 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.01
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_07_Cantidad_Negativa:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_07_Cantidad_Negativa:
  # `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador y la
  # deducción en cuota nunca es negativa (ADR 003 §4.1 y §4.4): la salida se acota en 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals -$1,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_08_Base_Maxima_Menos_Un_Centimo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_08_Base_Maxima_Menos_Un_Centimo:
  # Art. 7.1, párrafo de la base máxima: 10.000,00 − 0,01 de base. El 15 % de 9.999,99 es 1.499,9985 y
  # redondea a 1.500,00, el mismo importe que en el tope exacto.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,999.99
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_09_Base_Maxima_Exacta:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_09_Base_Maxima_Exacta:
  # Art. 7.1, párrafo de la base máxima: el tope exacto de 10.000,00 euros da el 15 %, 1.500,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $10,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_10_Base_Maxima_Mas_Un_Centimo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_10_Base_Maxima_Mas_Un_Centimo:
  # Art. 7.1, párrafo de la base máxima: 10.000,01 de base se acota con `Money.min` en 10.000,00 y el 15 %
  # sigue siendo 1.500,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $10,000.01
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_11_Edad_35_El_Dia_Del_Devengo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_11_Edad_35_El_Dia_Del_Devengo:
  # Art. 7.1.a): quien cumple los 36 años el 1 de enero siguiente tiene 35 a la fecha de devengo y
  # conserva la deducción. `boundary_dates`: el devengo en |2026-12-31| es fin de mes.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_12_Edad_36_El_Dia_Del_Devengo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_12_Edad_36_El_Dia_Del_Devengo:
  # Art. 7.1.a): «menos de 36 años» es `completed_age < 36` (ADR 003 §1.1). Quien cumple los 36 el
  # mismo día del devengo ya no tiene menos de 36. `boundary_dates`: aniversario el 31 de diciembre.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_13_Poblacion_10_000:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_13_Poblacion_10_000:
  # Art. 7.1.c): «no exceda de 10.000 habitantes, con carácter general»; el límite exacto entra
  # (ADR 003 §1.1) y la distancia no interviene en esta rama.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 10000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_14_Poblacion_10_001_Sin_Cerca_De_La_Capital:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_14_Poblacion_10_001_Sin_Cerca_De_La_Capital:
  # Art. 7.1.c): 10.001 habitantes a 40 kilómetros de la capital no cumplen ninguna de las dos ramas.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 10001
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_15_Poblacion_10_001_Cerca_De_La_Capital:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_15_Poblacion_10_001_Cerca_De_La_Capital:
  # Art. 7.1.c): 10.001 habitantes a 29 kilómetros. La cercanía no salva el exceso de población,
  # porque la rama de 3.000 habitantes exige las dos condiciones a la vez.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 10001
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_16_Poblacion_3_001:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_16_Poblacion_3_001:
  # Art. 7.1.c): 3.001 habitantes a 29 kilómetros. A menos de 30 kilómetros rige el umbral especial
  # de 3.000 habitantes, que aquí se excede por un habitante, así que no hay deducción.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 3001
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_15b_Poblacion_5_000_Cerca_De_La_Capital:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_15b_Poblacion_5_000_Cerca_De_La_Capital:
  # Art. 7.1.c): el caso que discrimina las dos lecturas de la letra c). 5.000 habitantes a 29
  # kilómetros: por debajo de la regla general de 10.000 pero por encima del umbral especial de
  # 3.000, que es el que rige a menos de 30 kilómetros; el 15 % de 12.000,00 sería 1.500,00 si el
  # umbral general se aplicara también aquí.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_17_Poblacion_3_000:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_17_Poblacion_3_000:
  # Art. 7.1.c): 3.000 habitantes exactos a 29 kilómetros cumplen la rama de la letra c) por los dos
  # lados: población en el límite y distancia por debajo de 30.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 3000
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_18_Poblacion_2_999:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_18_Poblacion_2_999:
  # Art. 7.1.c): 2.999 habitantes a 29 kilómetros, por debajo de la rama de 3.000.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2999
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_19_Distancia_30_Kilometros:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_19_Distancia_30_Kilometros:
  # Art. 7.1.c): 30 kilómetros exactos no son «menos de 30», así que la rama de la distancia no se
  # cumple; el municipio de 2.999 habitantes sigue cumpliendo por la rama general.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2999
  definition result.distance_to_provincial_capital_km equals 30
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_20_Distancia_31_Kilometros:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_20_Distancia_31_Kilometros:
  # Art. 7.1.c): 31 kilómetros de la capital, por encima del umbral de 30; la rama general de 10.000
  # habitantes sigue cumpliéndose con 2.999 habitantes.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2999
  definition result.distance_to_provincial_capital_km equals 31
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_21_Valor_149_999_99:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_21_Valor_149_999_99:
  # Art. 7.1.c): «tenga un valor … menor de 150.000,00 euros», la frontera por debajo del umbral.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $149,999.99
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_22_Valor_150_000:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_22_Valor_150_000:
  # Art. 7.1.c): «menor de 150.000,00 euros» es `<` (ADR 003 §1.1), así que el valor exacto queda
  # fuera y no hay deducción.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $150,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_23_Valor_150_000_01:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_23_Valor_150_000_01:
  # Art. 7.1.c): el céntimo por encima del valor máximo queda fuera del requisito.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $150,000.01
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_24_Adquisicion_31_12_2022:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_24_Adquisicion_31_12_2022:
  # Art. 7.1.e): «a partir del 1 de enero de 2023». `boundary_dates`: el día anterior al umbral queda
  # fuera, aunque sea fin de mes.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2022-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_25_Adquisicion_01_01_2023:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_25_Adquisicion_01_01_2023:
  # Art. 7.1.e): «a partir del 1 de enero de 2023» nombra el primer día del plazo y la comparación es
  # `>=` (ADR 003 §1.1), de modo que el 1 de enero de 2023 sí entra.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_26_No_Es_Primera_Vivienda:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_26_No_Es_Primera_Vivienda:
  # Art. 7.1.b) y art. 10.2.g): sin la condición de primera vivienda no hay derecho.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals false
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_27_No_Es_Nueva_Ni_Rehabilitada:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_27_No_Es_Nueva_Ni_Rehabilitada:
  # Art. 7.1.d): «vivienda de nueva construcción o de una rehabilitación conforme al concepto
  # establecido en el apartado 6»; sin ninguna de las dos no se cumple el requisito.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals false
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_28_Limite_Individual_18_900:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_28_Limite_Individual_18_900:
  # Art. 10.1: «no serán de aplicación a los contribuyentes cuya base imponible total, menos el
  # mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual». La
  # exclusión opera con «supere», así que el límite exacto conserva la deducción (ADR 003 §1.1).
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_29_Limite_Individual_18_900_01:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_29_Limite_Individual_18_900_01:
  # Art. 10.1: el céntimo que supera los 18.900 euros en tributación individual deja la deducción en
  # 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_30_Limite_Conjunta_31_500:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_30_Limite_Conjunta_31_500:
  # Art. 10.1: 31.500 euros en el caso de tributación conjunta, con la base del ahorro sumada a la
  # general (art. 10.2.h)).
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,500.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_31_Limite_Conjunta_31_500_01:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_31_Limite_Conjunta_31_500_01:
  # Art. 10.1: 31.500,01 euros en tributación conjunta superan el umbral y la deducción es 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,500.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_32_Minimo_Estatal_Restado:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_32_Minimo_Estatal_Restado:
  # Art. 10.1 y art. 10.2.i): la base imponible total se minora en el mínimo personal y familiar
  # estatal. 20.000,00 + 2.000,00 − 3.100,01 = 18.899,99 y el límite se cumple.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $3,100.01
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_33_Minimo_Estatal_Un_Centimo_Menos:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_W2CL09_Coder_33_Minimo_Estatal_Un_Centimo_Menos:
  # Art. 10.1 y art. 10.2.i): 20.000,00 + 2.000,00 − 3.099,99 = 18.900,01, que supera el umbral
  # individual por un céntimo y anula la deducción.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $12,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $3,099.99
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_34_Rehabilitacion_Subvencionada:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_34_Rehabilitacion_Subvencionada:
  # Art. 7.2: el 15 % de las inversiones. 11.000,00 euros por debajo del tope dan 1.650,00.
  definition result.rehabilitation_investment_amounts equals $11,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $1,650.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_35_Rehabilitacion_Subvencionada_Tope:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_35_Rehabilitacion_Subvencionada_Tope:
  # Art. 7.2, párrafo de la base de la deducción: «con el límite máximo de 20.000 euros». 25.000,00 euros de
  # inversión dan 3.000,00 (el 15 % de 20.000,00) y no los 3.750,00 del 15 % sin tope.
  definition result.rehabilitation_investment_amounts equals $25,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_36_Rehabilitacion_Subvencionada_19_999_99:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_36_Rehabilitacion_Subvencionada_19_999_99:
  # Art. 7.2, párrafo de la base de la deducción: 20.000,00 − 0,01 de inversión; el 15 % de 19.999,99 es 2.999,9985 y
  # redondea a 3.000,00.
  definition result.rehabilitation_investment_amounts equals $19,999.99
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_37_Rehabilitacion_Subvencionada_Tope_Exacto:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_37_Rehabilitacion_Subvencionada_Tope_Exacto:
  # Art. 7.2, párrafo de la base de la deducción: el tope exacto de 20.000,00 euros da 3.000,00.
  definition result.rehabilitation_investment_amounts equals $20,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_38_Rehabilitacion_Subvencionada_Tope_Mas_Un_Centimo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_38_Rehabilitacion_Subvencionada_Tope_Mas_Un_Centimo:
  # Art. 7.2, párrafo de la base de la deducción: 20.000,01 euros de inversión se acotan en el tope y dan 3.000,00.
  definition result.rehabilitation_investment_amounts equals $20,000.01
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_39_Rehabilitacion_Subvencionada_Cero:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_39_Rehabilitacion_Subvencionada_Cero:
  # Art. 7.2: sin inversión no hay base y la deducción es 0,00.
  definition result.rehabilitation_investment_amounts equals $0.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_40_Rehabilitacion_Subvencionada_Un_Centimo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_40_Rehabilitacion_Subvencionada_Un_Centimo:
  # Art. 7.2: el céntimo de base da 0,0015 y redondea a 0,00 (frontera del `$0` por arriba).
  definition result.rehabilitation_investment_amounts equals $0.01
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_41_Rehabilitacion_Subvencionada_Negativa:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_41_Rehabilitacion_Subvencionada_Negativa:
  # `negative_money`: una inversión negativa es un dato fuera de dominio del llamador y la salida
  # se acota en 0,00 (ADR 003 §4.1 y §4.4).
  definition result.rehabilitation_investment_amounts equals -$1,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_42_Subvencion_No_Cobrada_En_El_Periodo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_42_Subvencion_No_Cobrada_En_El_Periodo:
  # Art. 7.2, párrafo final: «La deducción se practicará en el ejercicio en el que se perciba el
  # pago de la subvención». Sin cobro en el período no hay deducción, aunque la obra esté hecha.
  definition result.rehabilitation_investment_amounts equals $11,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals false
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_43_Vivienda_Fuera_De_La_Comunidad:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_43_Vivienda_Fuera_De_La_Comunidad:
  # Art. 7.2: las actuaciones han de ser sobre «viviendas situadas en la Comunidad de Castilla y
  # León»; una vivienda fuera de la Comunidad no da derecho.
  definition result.rehabilitation_investment_amounts equals $11,000.00
  definition result.dwelling_in_castile_and_leon equals false
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_44_Rehabilitacion_Subvencionada_Sin_Subvencion:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_44_Rehabilitacion_Subvencionada_Sin_Subvencion:
  # Art. 7.2: la actuación tiene que estar «subvencionada en el marco de programas regulados en
  # planes estatales o autonómicos de vivienda».
  definition result.rehabilitation_investment_amounts equals $11,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals false
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_45_Rehabilitacion_Subvencionada_Sin_Residencia_Habitual:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_W2CL09_Coder_45_Rehabilitacion_Subvencionada_Sin_Residencia_Habitual:
  # Art. 7.2: las viviendas deben «constituyan o vayan a constituir su vivienda habitual».
  definition result.rehabilitation_investment_amounts equals $11,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals false
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_46_Rehabilitacion_Rural_Alquiler:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_46_Rehabilitacion_Rural_Alquiler:
  # Art. 7.3: el 15 % de las cantidades invertidas. 8.000,00 euros por debajo del tope dan 1.200,00.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_47_Alquiler_299_99:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_47_Alquiler_299_99:
  # Art. 7.3.c): «no supere los 300 euros», la frontera por debajo del umbral del alquiler mensual.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $299.99
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_48_Alquiler_300_01:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_48_Alquiler_300_01:
  # Art. 7.3.c): el céntimo que supera los 300 euros de alquiler mensual deja la deducción en 0,00.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.01
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_49_Alquiler_Cero:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_49_Alquiler_Cero:
  # Art. 7.3.c): la frontera del `$0` en el alquiler mensual se prueba en 0,00, que no supera los
  # 300 euros y conserva la deducción.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $0.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_50_Rehabilitacion_Rural_Tope:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_50_Rehabilitacion_Rural_Tope:
  # Art. 7.3, párrafo de la base de la deducción: «con el límite máximo de 20.000 euros». 25.000,00 euros de inversión
  # dan 3.000,00 y no los 3.750,00 del 15 % sin tope.
  definition result.rehabilitation_amounts equals $25,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_51_Rehabilitacion_Rural_19_999_99:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_51_Rehabilitacion_Rural_19_999_99:
  # Art. 7.3, párrafo de la base de la deducción: 20.000,00 − 0,01 de inversión; el 15 % de 19.999,99 redondea a
  # 3.000,00.
  definition result.rehabilitation_amounts equals $19,999.99
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_52_Rehabilitacion_Rural_Tope_Exacto:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_52_Rehabilitacion_Rural_Tope_Exacto:
  # Art. 7.3, párrafo de la base de la deducción: el tope exacto de 20.000,00 euros da 3.000,00.
  definition result.rehabilitation_amounts equals $20,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_53_Rehabilitacion_Rural_Tope_Mas_Un_Centimo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_53_Rehabilitacion_Rural_Tope_Mas_Un_Centimo:
  # Art. 7.3, párrafo de la base de la deducción: 20.000,01 euros de inversión se acotan en el tope y dan 3.000,00.
  definition result.rehabilitation_amounts equals $20,000.01
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_54_Rehabilitacion_Rural_Cero:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_54_Rehabilitacion_Rural_Cero:
  # Art. 7.3: sin cantidades invertidas no hay base y la deducción es 0,00.
  definition result.rehabilitation_amounts equals $0.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_55_Rehabilitacion_Rural_Un_Centimo:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_55_Rehabilitacion_Rural_Un_Centimo:
  # Art. 7.3: el céntimo de base da 0,0015 y redondea a 0,00.
  definition result.rehabilitation_amounts equals $0.01
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_56_Rehabilitacion_Rural_Negativa:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_56_Rehabilitacion_Rural_Negativa:
  # `negative_money`: una inversión negativa es un dato fuera de dominio y la salida se acota en
  # 0,00 (ADR 003 §4.1 y §4.4).
  definition result.rehabilitation_amounts equals -$1,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_57_Rehabilitacion_Rural_Valor_150_000:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_57_Rehabilitacion_Rural_Valor_150_000:
  # Art. 7.3, párrafo primero, por remisión a la letra c) del apartado 1: el valor de 150.000,00
  # euros no es «menor de 150.000,00 euros» y la deducción es 0,00 (duda D-18 del Planner).
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $150,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_58_Rehabilitacion_Rural_Valor_149_999_99:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_58_Rehabilitacion_Rural_Valor_149_999_99:
  # Art. 7.3, párrafo primero, por remisión a la letra c) del apartado 1: 149.999,99 euros cumplen
  # el requisito del valor.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $149,999.99
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_59_Rehabilitacion_Rural_Poblacion_10_001:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_59_Rehabilitacion_Rural_Poblacion_10_001:
  # Art. 7.3, párrafo primero, por remisión a la letra c) del apartado 1: 10.001 habitantes a 40
  # kilómetros no cumplen el requisito de municipio.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 10001
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_60_Rehabilitacion_Rural_Poblacion_10_000:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_60_Rehabilitacion_Rural_Poblacion_10_000:
  # Art. 7.3, párrafo primero, por remisión a la letra c) del apartado 1: 10.000 habitantes exactos
  # cumplen el requisito general.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 10000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_61_Rehabilitacion_Rural_Poblacion_3_000:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_61_Rehabilitacion_Rural_Poblacion_3_000:
  # Art. 7.3, párrafo primero, por remisión a la letra c) del apartado 1: 3.000 habitantes a 29
  # kilómetros de la capital de la provincia.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 3000
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_62_Rehabilitacion_Rural_Poblacion_3_001:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_62_Rehabilitacion_Rural_Poblacion_3_001:
  # Art. 7.3, párrafo primero, por remisión a la letra c) del apartado 1: 3.001 habitantes a 29
  # kilómetros exceden el umbral especial de 3.000 que rige a menos de 30 kilómetros, así que no
  # hay deducción.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 3001
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_63_Rehabilitacion_Rural_Distancia_30:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_63_Rehabilitacion_Rural_Distancia_30:
  # Art. 7.3, párrafo primero, por remisión a la letra c) del apartado 1: 30 kilómetros no son
  # «menos de 30»; con 2.999 habitantes el requisito se cumple por la rama general.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 2999
  definition result.distance_to_provincial_capital_km equals 30
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_64_Rehabilitacion_Rural_Distancia_31:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_64_Rehabilitacion_Rural_Distancia_31:
  # Art. 7.3, párrafo primero, por remisión a la letra c) del apartado 1: 31 kilómetros, por encima
  # del umbral de 30.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 2999
  definition result.distance_to_provincial_capital_km equals 31
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_65_Rehabilitacion_Rural_Sin_Alquiler_Acreditado:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_65_Rehabilitacion_Rural_Sin_Alquiler_Acreditado:
  # Art. 7.3.a): los cinco años de alquiler a personas distintas del cónyuge, ascendientes,
  # descendientes o familiares hasta el tercer grado son condición de la deducción.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals false
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_66_Rehabilitacion_Rural_Sin_Oferta:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_66_Rehabilitacion_Rural_Sin_Oferta:
  # Art. 7.3.b): en los períodos en que la vivienda no está efectivamente alquilada debe estar
  # ofertada para el alquiler.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals false
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL09_Coder_67_Rehabilitacion_Rural_Sin_Fianza:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_W2CL09_Coder_67_Rehabilitacion_Rural_Sin_Fianza:
  # Art. 7.3.d): la fianza legal arrendaticia debe estar depositada conforme a la normativa
  # aplicable.
  definition result.rehabilitation_amounts equals $8,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 40
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals false
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```
