> Using Extremadura_primary_housing_deductions
> Using Fiscal_types

# Tests de frontera — W2-EX-05. Deducciones por adquisición de vivienda para jóvenes y víctimas del
# terrorismo y por arrendamiento de vivienda habitual (arts. 8 y 9)

Los umbrales en dinero del ticket se prueban en `u-0.01`, `u` y `u+0.01`: la base máxima de 9.040
euros del art. 8.2, y los límites de rentas de 30.000 euros (individual) y 55.000 (conjunta) de los
arts. 8.1.d) y 9.1.f). Las dos bases de deducción se prueban en `$0` y `$0.01`. Los topes de 1.000 y
1.500 euros del art. 9 y los tipos del 6 %, 10 % y 30 % se prueban en su valor exacto y en los
valores contiguos que los hacen cambiar de lado. La edad se fija en 35/36/37 años, el grado de
discapacidad en `Between33And65`/`AtLeast65` y la población en 2.999/3.000/3.001 habitantes.

Los importes esperados están calculados a mano desde el texto del BOE, sin ejecutar el módulo. La
cadena del art. 8 es `6 % o 10 % × min(cantidad; 9.040)` y la del art. 9 `min(30 % × alquiler;
límite prorrateado)`, con una sola conversión a `money` y el resultado acotado en `$0` (ADR 003
§3.c.1, §3.d.1 y §4.1).

Las clases de entrada del ticket se cubren así: `negative_money`, con cantidades satisfechas y
alquileres negativos que dejan la deducción en `$0`; `zero_divisor`, con `savings_tax_base` en `$0`
—base del art. 9.1.f)— y con cero cotitulares en el art. 9.3, que el divisor blindado resuelve como
uno; y `boundary_dates`, con nacimientos el 31 de diciembre —el aniversario cae en la propia fecha de
devengo— y el 29 de febrero de un año bisiesto, además de la fecha de devengo del 31 de diciembre de
2026.

## Artículo 8. Deducción por adquisición de vivienda para jóvenes y víctimas del terrorismo

```catala
#[test]
declaration scope Test_W2EX05_8_Base_Cero:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Base_Cero:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Base de la deducción en `$0`: el 6 % es 0,00.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Base_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Base_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.01
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 6 % de 0,01 son 0,0006 euros, que la conversión única a `money` redondea a 0,00.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Base_Maxima_Menos_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Base_Maxima_Menos_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,039.99
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 6 % de 9.039,99 = 542,3994 euros, que la conversión única a `money` redondea a 542,40.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Base_Maxima_Exacta:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Base_Maxima_Exacta:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Base exactamente en el límite: 6 % de 9.040 = 542,40.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Base_Maxima_Mas_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Base_Maxima_Mas_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.01
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # El céntimo que excede la base máxima no se computa: la base queda en 9.040 y la deducción no cambia.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Tipo_Seis_Por_Ciento:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Tipo_Seis_Por_Ciento:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Tipo general del art. 8.1: 6 % de 5.000 = 300,00.
  assertion result.young_or_terrorism_victim_housing_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Rural_Diez_Por_Ciento:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Rural_Diez_Por_Ciento:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  # Art. 8.4: con menos de 3.000 habitantes no se exige la calificación de vivienda protegida.
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Art. 8.4: 10 % de 5.000 = 500,00.
  assertion result.young_or_terrorism_victim_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Poblacion_2999:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Poblacion_2999:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 2.999 habitantes es «inferior a 3.000»: 10 % de 9.040 = 904,00 sin exigir vivienda protegida.
  assertion result.young_or_terrorism_victim_housing_deduction = $904.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Poblacion_3000:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Poblacion_3000:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 3.000 habitantes no es «inferior a 3.000»: no hay tipo incrementado ni exención de la calificación, y sin vivienda protegida no hay deducción.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Poblacion_3000_Con_Proteccion:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Poblacion_3000_Con_Proteccion:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # A partir de 3.000 habitantes rige el tipo general: 6 % de 9.040 = 542,40.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Poblacion_3001:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Poblacion_3001:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Un habitante más confirma el límite superior: tipo general del 6 %.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Limite_Individual_Menos_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Limite_Individual_Menos_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Suma de bases 29.999,99: por debajo del límite individual de 30.000.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Limite_Individual_Exacto:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Limite_Individual_Exacto:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # «No sea superior a 30.000»: el valor exacto queda dentro.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Limite_Individual_Mas_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Limite_Individual_Mas_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Un céntimo por encima del límite individual: no hay deducción.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Limite_Conjunta_Menos_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Limite_Conjunta_Menos_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Suma de bases 54.999,99: por debajo del límite conjunto de 55.000.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Limite_Conjunta_Exacto:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Limite_Conjunta_Exacto:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # «No sea superior a 55.000» en tributación conjunta: el valor exacto queda dentro.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Limite_Conjunta_Mas_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Limite_Conjunta_Mas_Un_Centimo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Un céntimo por encima del límite conjunto: no hay deducción.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Edad_35:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Edad_35:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 35 años cumplidos: «menos de 36» se cumple.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Edad_36_El_Mismo_Dia_Del_Devengo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Edad_36_El_Mismo_Dia_Del_Devengo:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  # Nacido el 31 de diciembre de 1990: cumple 36 años el propio día de devengo (31-12-2026).
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 36 años exactos ya no son «menos de 36»: no hay deducción.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Edad_37:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Edad_37:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1989-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 37 años: fuera del límite de edad.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Nacido_En_Bisiesto:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Nacido_En_Bisiesto:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  # Nacido el 29 de febrero de un año bisiesto: el aniversario se recorta al 28 de febrero en 2026.
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 38 años cumplidos en 2026: no hay deducción.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Victima_Mayor_De_36:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Victima_Mayor_De_36:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  # Art. 8.5: la condición de víctima exime del límite de edad.
  definition result.victim_of_terrorism_or_affected_person equals true
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # 46 años pero víctima del terrorismo: la deducción se aplica una sola vez.
  assertion result.young_or_terrorism_victim_housing_deduction = $542.40
```
```catala
#[test]
declaration scope Test_W2EX05_8_Sin_Residencia_En_Extremadura:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Sin_Residencia_En_Extremadura:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals false
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Sin residencia habitual en Extremadura no se cumple el art. 8.1.a).
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Sin_Primera_Vivienda:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Sin_Primera_Vivienda:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Art. 8.1.c) y 13.1.f): no es primera vivienda.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Sin_Vivienda_Protegida_Urbana:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Sin_Vivienda_Protegida_Urbana:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Municipio de 5.000 habitantes sin el 10 % del art. 8.4: la calificación de vivienda protegida es requisito.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Art_12bis_Familia_Numerosa:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Art_12bis_Familia_Numerosa:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  # Bases muy por encima de 30.000: el art. 12 bis excluye el límite.
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $50,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  # Municipio de 2.000 habitantes: tipo del 10 %; el art. 12 bis elimina el límite de rentas.
  assertion result.young_or_terrorism_victim_housing_deduction = $904.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Art_12bis_Sin_Titulo_No_Excluye:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Art_12bis_Sin_Titulo_No_Excluye:
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.protected_housing_with_maximum_legal_price equals false
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $50,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Municipio pequeño sin familia numerosa: el art. 12 bis no excluye el límite y la suma de bases lo supera.
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_8_Cantidad_Negativa:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraYoungOrTerrorismVictimHousingDeduction
scope Test_W2EX05_8_Cantidad_Negativa:
  # Dato fuera de dominio del llamador: la base se acota en `$0` y la deducción nunca es negativa.
  definition result.housing_acquisition_or_rehabilitation_amounts equals -$100.00
  definition result.protected_housing_with_maximum_legal_price equals true
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_or_terrorism_victim_housing_deduction = $0.00
```

## Artículo 9. Deducción por arrendamiento de vivienda habitual

```catala
#[test]
declaration scope Test_W2EX05_9_Base_Cero:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Base_Cero:
  definition result.rent_amounts_paid equals $0
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Base en `$0`: el 30 % es 0,00.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Base_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Base_Un_Centimo:
  definition result.rent_amounts_paid equals $0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # 30 % de 0,01 son 0,003 euros, que la conversión única a `money` redondea a 0,00.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Tipo_Treinta_Por_Ciento:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Tipo_Treinta_Por_Ciento:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Tipo del art. 9.1: 30 % de 1.000 = 300,00, por debajo del tope de 1.000.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Tope_Mil_Menos_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Tope_Mil_Menos_Un_Centimo:
  definition result.rent_amounts_paid equals $3,333.30
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # 30 % de 3.333,30 = 999,99, justo por debajo del tope de 1.000.
  assertion result.primary_residence_rent_deduction = $999.99
```
```catala
#[test]
declaration scope Test_W2EX05_9_Tope_Mil:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Tope_Mil:
  definition result.rent_amounts_paid equals $3,334.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # 30 % de 3.334 = 1.000,20, recortado al tope de 1.000.
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Tope_Mas_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Tope_Mas_Un_Centimo:
  definition result.rent_amounts_paid equals $3,334.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Ya por encima del tope: la deducción sigue en 1.000.
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Rural_Tope_Mil_Quinientos:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Rural_Tope_Mil_Quinientos:
  definition result.rent_amounts_paid equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 9.2: medio rural, 30 % de 5.000 = 1.500,00, tope incrementado.
  assertion result.primary_residence_rent_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Rural_Bajo_El_Tope:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Rural_Bajo_El_Tope:
  definition result.rent_amounts_paid equals $4,999.97
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # 30 % de 4.999,97 = 1.499,991 euros, que la conversión única redondea a 1.499,99.
  assertion result.primary_residence_rent_deduction = $1,499.99
```
```catala
#[test]
declaration scope Test_W2EX05_9_Poblacion_3000_No_Es_Rural:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Poblacion_3000_No_Es_Rural:
  definition result.rent_amounts_paid equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # 3.000 habitantes no es «inferior a 3.000»: tope general de 1.000, que recorta los 1.500 del 30 %.
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Poblacion_3001:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Poblacion_3001:
  definition result.rent_amounts_paid equals $3,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Fuera del medio rural: 30 % de 3.000 = 900,00.
  assertion result.primary_residence_rent_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Prorrateo_Dos_Cotitulares:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Prorrateo_Dos_Cotitulares:
  definition result.rent_amounts_paid equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 2
  # Art. 9.3: el tope de 1.500 se prorratea entre dos contribuyentes; la deducción queda en 750,00.
  assertion result.primary_residence_rent_deduction = $750.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Prorrateo_Tres_Cotitulares:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Prorrateo_Tres_Cotitulares:
  definition result.rent_amounts_paid equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 3
  # Tope general de 1.000 entre tres: 1.000 ÷ 3 = 333,333…, convertido una sola vez a 333,33.
  assertion result.primary_residence_rent_deduction = $333.33
```
```catala
#[test]
declaration scope Test_W2EX05_9_Cero_Cotitulares:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Cero_Cotitulares:
  definition result.rent_amounts_paid equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  # Dato fuera de dominio: el divisor blindado con `Integer.max of (…, 1)` evita la división por cero y el tope queda entero.
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.primary_residence_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Limite_Individual_Menos_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Limite_Individual_Menos_Un_Centimo:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Suma de bases 29.999,99: por debajo del límite individual de 30.000.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Limite_Individual_Exacto:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Limite_Individual_Exacto:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # «No sea superior a 30.000»: el valor exacto queda dentro.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Limite_Individual_Mas_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Limite_Individual_Mas_Un_Centimo:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Un céntimo por encima del límite individual: no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Limite_Conjunta_Menos_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Limite_Conjunta_Menos_Un_Centimo:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Suma de bases 54.999,99: por debajo del límite conjunto de 55.000.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Limite_Conjunta_Exacto:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Limite_Conjunta_Exacto:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # «No sea superior a 55.000» en tributación conjunta: el valor exacto queda dentro.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Limite_Conjunta_Mas_Un_Centimo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Limite_Conjunta_Mas_Un_Centimo:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Un céntimo por encima del límite conjunto: no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Edad_35:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Edad_35:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # 35 años: «menos de treinta y seis» se cumple.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Edad_36_El_Mismo_Dia_Del_Devengo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Edad_36_El_Mismo_Dia_Del_Devengo:
  definition result.rent_amounts_paid equals $1,000.00
  # Nacido el 31 de diciembre de 1990: cumple 36 años el propio día de devengo.
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # 36 años exactos: ya no son «menos de treinta y seis» y no concurre otra circunstancia del art. 9.1.a).
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Edad_37:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Edad_37:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1989-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # 37 años sin otra circunstancia: fuera del art. 9.1.a).
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Discapacidad_Al_Menos_65:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Discapacidad_Al_Menos_65:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  # Art. 9.1.a) 3.ª: grado «igual o superior al 65 %».
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # 46 años pero discapacidad del 65 % o más: concurre la circunstancia 3.ª.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Discapacidad_Entre_33_Y_65:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Discapacidad_Entre_33_Y_65:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  # El grado inferior al 65 % no cumple el umbral de la circunstancia 3.ª.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # 46 años y grado entre 33 y 65: no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Incapacitacion_Judicial:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Incapacitacion_Judicial:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  # Art. 9.1.a) 3.ª: la incapacitación judicial o la curatela representativa también abren la deducción.
  definition result.judicial_incapacitation_or_representative_curatorship equals true
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Familia_Numerosa_O_Monoparental:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Familia_Numerosa_O_Monoparental:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  # Art. 9.1.a) 2.ª: familia numerosa o ascendiente separado con dos hijos.
  definition result.large_family_or_single_parent_with_two_children equals true
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Sin_Arrendamiento_En_Extremadura:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Sin_Arrendamiento_En_Extremadura:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  # Falla el art. 9.1.b) o c): no es el arrendamiento de la vivienda habitual en Extremadura con el impuesto justificado.
  definition result.rental_in_extremadura_and_tax_justified equals false
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Con_Derecho_A_Deduccion_Inversion:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Con_Derecho_A_Deduccion_Inversion:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  # Art. 9.1.d): tiene derecho a deducción por inversión en vivienda habitual.
  definition result.no_housing_investment_deduction_right equals false
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Otra_Vivienda_A_Menos_De_75_Km:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Otra_Vivienda_A_Menos_De_75_Km:
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  # Art. 9.1.e): hay otra vivienda a menos de 75 kilómetros (el llamador resuelve la distancia).
  definition result.no_other_dwelling_within_75_km equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Art_12bis_Familia_Numerosa:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Art_12bis_Familia_Numerosa:
  definition result.rent_amounts_paid equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  # Bases muy por encima de 30.000: el art. 12 bis excluye el límite de rentas.
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $50,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Municipio de 2.000 habitantes: medio rural con tope de 1.500; el art. 12 bis levanta el límite de rentas.
  assertion result.primary_residence_rent_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2EX05_9_Alquiler_Negativo:
  output result scope Extremadura_primary_housing_deductions.ExtremaduraPrimaryResidenceRentDeduction
scope Test_W2EX05_9_Alquiler_Negativo:
  # Dato fuera de dominio del llamador: la deducción nunca es negativa.
  definition result.rent_amounts_paid equals -$100.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_or_single_parent_with_two_children equals false
  definition result.taxpayer_disability_level equals None
  definition result.judicial_incapacitation_or_representative_curatorship equals false
  definition result.rental_in_extremadura_and_tax_justified equals true
  definition result.no_housing_investment_deduction_right equals true
  definition result.no_other_dwelling_within_75_km equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
