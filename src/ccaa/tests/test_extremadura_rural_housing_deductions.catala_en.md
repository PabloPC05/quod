> Using Extremadura_rural_housing_deductions
> Using Fiscal_types

# Tests de frontera — W2-EX-09. Deducciones por adquisición o rehabilitación de vivienda en zonas
# rurales y por intereses de financiación ajena para jóvenes (arts. 11 bis y 11 quater)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`: los 180.000 euros y los
9.040 euros del art. 11 bis.2 (`$179,999.99`, `$180,000.00`, `$180,000.01` y `$9,039.99`,
`$9,040.00`, `$9,040.01`); los 1.000 euros del art. 11 quater.1 (`$999.99`, `$1,000.00`,
`$1,000.01`); y los 30.000 y 55.000 euros del art. 11 quater.1.d (`$29,999.99`, `$30,000.00`,
`$30,000.01` en individual y `$54,999.99`, `$55,000.00`, `$55,000.01` en conjunta). La base de las dos
deducciones se prueba en `$0` y en `$0.01`.

La población de 3.000 habitantes del art. 11 bis.1.a y del art. 12 bis es un entero y se prueba en
2.999, 3.000 y 3.001: «inferior a 3.000» es `<` (ADR 003 §1.1), de modo que 3.000 exactos no dan
derecho. La fecha del 1 de enero de 2022 del art. 11 bis.1.b se prueba en `|2021-12-31|`,
`|2022-01-01|` y `|2022-01-02|`: «a partir de» incluye el primer día. La edad de 36 años del art. 11
quater.1.b es un entero de años cumplidos y se prueba con la fecha de devengo en el trigésimo sexto
aniversario (`|1990-12-31|`), el día anterior (`|1991-01-01|`, 35 años) y el siguiente
(`|1989-12-31|`, 37 años).

El importe esperado de cada caso está calculado a mano desde el texto legal, sin ejecutar el módulo.
El art. 11 bis es `10 % × min(cantidades satisfechas; 9.040; min(180.000; cantidades) −
subvenciones)`, con la base acotada en `$0`; el art. 11 quater es `25 % × min(intereses; 1.000)`,
también con la base acotada en `$0`. En las dos cadenas el producto se compone en `decimal` y se
convierte a `money` una sola vez (ADR 003 §3.d.1), de modo que el céntimo de las fronteras es el del
producto exacto.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con una cantidad satisfecha
negativa en el art. 11 bis y un interés negativo en el art. 11 quater, que el suelo en `$0` lleva a
0,00 (ADR 003 §4.1); y `boundary_dates`, con la fecha de adquisición el 29 de febrero de 2024 y el
31 de enero, y con un nacimiento el 29 de febrero de 1988 comprobado a un devengo del 29 de febrero
de 2024, que es donde `Fiscal_types.CompletedAge` recorta el aniversario (ADR 003 §2.2).

## Artículo 11 bis — base máxima total de 180.000 euros

```catala
#[test]
declaration scope Test_W2EX09_1_Tope_Total_Menos_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Tope_Total_Menos_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $179,999.99
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # `u-0.01` del tope total del art. 11 bis.2: la base máxima total son 179.999,99 euros, pero la
  # base del ejercicio la recorta el tope anual de 9.040 y el 10 % son 904,00.
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Tope_Total_Exacto:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Tope_Total_Exacto:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $180,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # `u` del art. 11 bis.2: la base máxima total son 180.000,00 euros y el tope anual de 9.040 deja
  # la base del año en 9.040,00.
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Tope_Total_Mas_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Tope_Total_Mas_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $180,000.01
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # `u+0.01`: el céntimo que excede los 180.000 euros no supera el tope total y, en todo caso, el
  # tope anual deja la base del ejercicio en 9.040,00.
  assertion result.rural_primary_residence_deduction = $904.00
```

## Artículo 11 bis — base máxima anual de 9.040 euros

```catala
#[test]
declaration scope Test_W2EX09_1_Tope_Anual_Menos_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Tope_Anual_Menos_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,039.99
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # `u-0.01` del tope anual: 9.039,99 por 10 % son 903,999 euros, que redondean a 904,00 con la
  # conversión única a `money` (ADR 003 §3.d.1).
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Tope_Anual_Exacto:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Tope_Anual_Exacto:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # `u` del tope anual: el 10 % de 9.040,00 son 904,00 exactos.
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Tope_Anual_Mas_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Tope_Anual_Mas_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.01
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # `u+0.01`: el céntimo que excede el tope anual ya no se computa y la deducción se queda en los
  # mismos 904,00 del tope exacto.
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Tope_Anual_Por_Encima:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Tope_Anual_Por_Encima:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # El tope anual es de la base: 20.000 euros de cantidades satisfechas dan el 10 % de 9.040, no el
  # 10 % de 20.000 (que serían 2.000,00).
  assertion result.rural_primary_residence_deduction = $904.00
```

## Artículo 11 bis — subvenciones de la Junta

```catala
#[test]
declaration scope Test_W2EX09_1_Subvencion_Minora_La_Base:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Subvencion_Minora_La_Base:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.public_subsidies_received equals $1,000.00
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # Art. 11 bis.2: la base máxima total es min(180.000; 5.000) − 1.000 = 4.000 y el 10 % son 400,00.
  assertion result.rural_primary_residence_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Subvencion_Deja_La_Base_Bajo_El_Tope_Anual:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Subvencion_Deja_La_Base_Bajo_El_Tope_Anual:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $10,000.00
  definition result.public_subsidies_received equals $9,040.00
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # La subvención deja la base máxima total en 960,00, por debajo del tope anual: el 10 % son 96,00.
  assertion result.rural_primary_residence_deduction = $96.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Subvencion_Agota_La_Base:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Subvencion_Agota_La_Base:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.public_subsidies_received equals $6,000.00
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # Las subvenciones superan el importe de la vivienda: la base máxima total se acota en `$0` y no
  # hay deducción (ADR 003 §4.1).
  assertion result.rural_primary_residence_deduction = $0.00
```

## Artículo 11 bis — fronteras de la base en `$0`

```catala
#[test]
declaration scope Test_W2EX09_1_Base_Cero:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Base_Cero:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # Base cero: el 10 % es cero.
  assertion result.rural_primary_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Base_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Base_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.01
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # El 10 % de 0,01 euros son 0,001 euros, que la conversión única a `money` redondea a 0,00
  # (ADR 003 §3.d.1).
  assertion result.rural_primary_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Cantidad_Negativa:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Cantidad_Negativa:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del
  # llamador y la deducción es una minoración, así que la base se acota en `$0` (ADR 003 §4.1).
  definition result.housing_acquisition_or_rehabilitation_amounts equals -$1,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $0.00
```

## Artículo 11 bis.1.a — población inferior a 3.000 habitantes

```catala
#[test]
declaration scope Test_W2EX09_1_Poblacion_Menos_Uno:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Poblacion_Menos_Uno:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # 2.999 habitantes: «inferior a 3.000» se cumple y la deducción es el 10 % de la base anual.
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Poblacion_Exacta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Poblacion_Exacta:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 3000
  definition result.patrimony_increase_verified equals true
  # 3.000 habitantes exactos no son «inferiores a 3.000»: no hay deducción (ADR 003 §1.1).
  assertion result.rural_primary_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Poblacion_Mas_Uno:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Poblacion_Mas_Uno:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 3001
  definition result.patrimony_increase_verified equals true
  # 3.001 habitantes: fuera del ámbito del art. 11 bis.1.a.
  assertion result.rural_primary_residence_deduction = $0.00
```

## Artículo 11 bis.1.b — adquisición a partir del 1 de enero de 2022

```catala
#[test]
declaration scope Test_W2EX09_1_Fecha_Anterior:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Fecha_Anterior:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2021-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # Un día antes de la entrada en vigor de la ley de medidas: no hay derecho.
  assertion result.rural_primary_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Fecha_Exacta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Fecha_Exacta:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # «A partir de» incluye el primer día: la adquisición el 1 de enero de 2022 da derecho.
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Fecha_Posterior:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Fecha_Posterior:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-01-02|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  # Un día después del umbral: el derecho se mantiene.
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Fecha_Bisiesto:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Fecha_Bisiesto:
  # Clase `boundary_dates`: fecha de adquisición el 29 de febrero de un año bisiesto, con devengo a
  # fin de año. La frontera del 1 de enero de 2022 la supera y no hay cómputo de plazo que se rompa.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2024-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Fecha_Fin_De_Mes:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Fecha_Fin_De_Mes:
  # Clase `boundary_dates`: adquisición el último día de enero y devengo el 31 de diciembre.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2026-01-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_W2EX09_1_Patrimonio_No_Acreditado:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_W2EX09_1_Patrimonio_No_Acreditado:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $0
  definition result.acquisition_or_rehabilitation_date equals |2022-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals false
  # Art. 11 bis.5: sin el aumento patrimonial comprobado no hay deducción.
  assertion result.rural_primary_residence_deduction = $0.00
```

## Artículo 11 quater.1 — base máxima de 1.000 euros

```catala
#[test]
declaration scope Test_W2EX09_2_Base_Tope_Menos_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Base_Tope_Menos_Un_Centimo:
  definition result.mortgage_interest_paid equals $999.99
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # `u-0.01` del tope: el 25 % de 999,99 euros son 249,9975 euros, que redondean a 250,00 con la
  # conversión única a `money` (ADR 003 §3.d.1).
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Base_Tope_Exacto:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Base_Tope_Exacto:
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # `u` del tope: el 25 % de 1.000,00 euros son 250,00 exactos.
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Base_Tope_Mas_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Base_Tope_Mas_Un_Centimo:
  definition result.mortgage_interest_paid equals $1,000.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # `u+0.01`: el céntimo que excede los 1.000 euros no entra en la base y la deducción sigue en
  # 250,00.
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Base_Por_Encima_Del_Tope:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Base_Por_Encima_Del_Tope:
  definition result.mortgage_interest_paid equals $1,234.56
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2024-02-29|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # El tope es de la base: 1.234,56 euros de intereses dan el 25 % de 1.000, no el 25 % de 1.234,56
  # (que serían 308,64). El devengo del 29 de febrero de 2024 es una `boundary_dates` sin efecto
  # sobre la base.
  assertion result.young_mortgage_interest_deduction = $250.00
```

## Artículo 11 quater — fronteras de la base en `$0`

```catala
#[test]
declaration scope Test_W2EX09_2_Base_Cero:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Base_Cero:
  definition result.mortgage_interest_paid equals $0
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Base cero: el 25 % es cero.
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Base_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Base_Un_Centimo:
  definition result.mortgage_interest_paid equals $0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # El 25 % de 0,01 euros son 0,0025 euros, que la conversión única a `money` redondea a 0,00.
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Interes_Negativo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Interes_Negativo:
  # Clase `negative_money`: un interés negativo es un dato fuera de dominio del llamador y la base
  # se acota en `$0` (ADR 003 §4.1).
  definition result.mortgage_interest_paid equals -$100.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

## Artículo 11 quater.1.d — límite de 30.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2EX09_2_Renta_Individual_Menos_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Renta_Individual_Menos_Un_Centimo:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # `u-0.01` de los 30.000 individuales: la suma de bases es 29.999,99, el límite se cumple y la
  # deducción es el 25 % de los 1.000 euros de base máxima.
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Renta_Individual_Exacta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Renta_Individual_Exacta:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # `u`: «no supere» es `<=` (ADR 003 §1.1), así que 30.000,00 exactos conservan el derecho.
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Renta_Individual_Mas_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Renta_Individual_Mas_Un_Centimo:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # `u+0.01`: la suma de 30.000,01 supera el límite individual y no hay deducción.
  assertion result.young_mortgage_interest_deduction = $0.00
```

## Artículo 11 quater.1.d — límite de 55.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2EX09_2_Renta_Conjunta_Menos_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Renta_Conjunta_Menos_Un_Centimo:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $14,999.99
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # `u-0.01` de los 55.000 conjuntos: 54.999,99 cumplen el límite y la deducción es 250,00.
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Renta_Conjunta_Exacta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Renta_Conjunta_Exacta:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # `u`: 55.000,00 exactos conservan el derecho en tributación conjunta.
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Renta_Conjunta_Mas_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Renta_Conjunta_Mas_Un_Centimo:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # `u+0.01`: 55.000,01 superan el límite conjunto y no hay deducción.
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Renta_Conjunta_Supera_El_Umbral_Individual:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Renta_Conjunta_Supera_El_Umbral_Individual:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # La misma suma de 30.000,01 que en individual no da derecho supera el límite individual pero
  # cumple el conjunto de 55.000: el umbral se elige por `filing_mode` (ADR 003 §1.1).
  assertion result.young_mortgage_interest_deduction = $250.00
```

## Artículo 11 quater.1.b — menos de 36 años a la fecha de devengo

```catala
#[test]
declaration scope Test_W2EX09_2_Edad_Treinta_Y_Cinco:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Edad_Treinta_Y_Cinco:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 35 años cumplidos al devengo: «menos de 36» se cumple.
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Edad_Treinta_Y_Seis_Exactos:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Edad_Treinta_Y_Seis_Exactos:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 36 años exactos el mismo día del devengo: ya no es «menos de 36» y no hay derecho.
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Edad_Treinta_Y_Siete:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Edad_Treinta_Y_Siete:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1989-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 37 años cumplidos: fuera del ámbito subjetivo del art. 11 quater.1.b).
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Edad_Bisiesto_Fin_De_Mes:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Edad_Bisiesto_Fin_De_Mes:
  # Clase `boundary_dates`: nacimiento el 29 de febrero de 1988 y devengo el 29 de febrero de 2024.
  # `Fiscal_types.CompletedAge` cuenta 36 años exactos y recorta el aniversario si el día no existe
  # en el año de referencia (ADR 003 §2.2); 36 años no cumplen «menos de 36».
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Edad_Bisiesto_Un_Dia_Antes:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Edad_Bisiesto_Un_Dia_Antes:
  # El día anterior al trigésimo sexto aniversario el contribuyente tiene 35 años y sí deduce.
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-28|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

## Artículo 11 quater.1.a) y c) — residencia y primera vivienda

```catala
#[test]
declaration scope Test_W2EX09_2_Sin_Residencia:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Sin_Residencia:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals false
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Sin residencia habitual en Extremadura no hay derecho (art. 11 quater.1.a).
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Sin_Primera_Vivienda:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Sin_Primera_Vivienda:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Sin primera vivienda no hay derecho (art. 11 quater.1.c).
  assertion result.young_mortgage_interest_deduction = $0.00
```

## Artículo 12 bis — exclusión del límite de renta

```catala
#[test]
declaration scope Test_W2EX09_2_Art_12_Bis_Familia_Numerosa:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Art_12_Bis_Familia_Numerosa:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  # Art. 12 bis: con residencia en un municipio de menos de 3.000 habitantes y título de familia
  # numerosa no existe límite de renta, así que los 100.000 euros de base no impiden la deducción.
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Art_12_Bis_Monoparental:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Art_12_Bis_Monoparental:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  # La letra b) del art. 12 bis es una vía alternativa a la familia numerosa y también excluye el
  # límite de renta.
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Art_12_Bis_Poblacion_Exacta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Art_12_Bis_Poblacion_Exacta:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  # «Población inferior a 3.000 habitantes» es `< 3000`: con 3.000 exactos el art. 12 bis no
  # excluye el límite y la base de 100.000 euros lo supera.
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX09_2_Sin_Art_12_Bis_Supera_La_Renta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_W2EX09_2_Sin_Art_12_Bis_Supera_La_Renta:
  definition result.mortgage_interest_paid equals $2,500.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Residir en el municipio pequeño no basta: sin familia numerosa ni ascendiente con dos hijos,
  # el art. 12 bis no aplica y el límite de renta del art. 11 quater.1.d) se impone.
  assertion result.young_mortgage_interest_deduction = $0.00
```
