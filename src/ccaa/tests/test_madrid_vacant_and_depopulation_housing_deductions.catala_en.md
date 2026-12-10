> Using Madrid_vacant_and_depopulation_housing_deductions

# Tests (Coder) — W2-M-09 Deducción por el arrendamiento de viviendas vacías y por cambio de residencia a un municipio en riesgo de despoblación (arts. 8 ter y 10 bis)

Cubre los cinco umbrales del ticket: la cuantía de **1.000,00 euros por inmueble** del art. 8 ter, el
máximo de **cinco inmuebles** del art. 8 ter.4.c), la edad de **treinta y cinco años** y los
**2.500 habitantes** del art. 10 bis.1 y el importe fijo de **1.000,00 euros** de esa misma deducción.
El umbral de tres años del art. 8 ter.4.a) no es una comparación del módulo —la `catala-metadata`
congelada no recibe duración—: se ejerce por `lease_requirements_met`, que es la entrada con la que
un contrato que no alcanza los tres años sin la salvedad de la letra a) llega en `false`.

La cuantía de 1.000,00 euros del art. 8 ter no es una cota contra la que se compare una base, sino el
importe unitario que se prorratea: se fija con los importes exactos que produce el prorrateo
(250,00 euros al 25 %, 1.000,00 euros al 100 % sobre un inmueble y al 50 % sobre dos, 1.250,00 euros al
25 % sobre cinco) y con el céntimo a cada lado de los 1.000,00 (999,99 y 1.000,01 euros con cuotas de
49,9995 % y 50,0005 % sobre dos inmuebles). El prorrateo tiene una sola conversión a `money`
(ADR 003 §3.d.1): con tres inmuebles al 33,3333 % la deducción es 1.000,00 euros —999,999 arrastrados
en `decimal`— y no los 999,99 que daría redondear el importe de cada inmueble por separado.

La edad de 35 y los 2.500 habitantes se prueban en `u - 1`, `u` y `u + 1`, porque son enteros y no
admiten un céntimo a cada lado: 35 años cumplidos y 2.500 habitantes exactos quedan fuera de la
deducción (ADR 003 §1.1, «menores de» e «inferior a» son estrictos).

Clase de entrada del ticket, `zero_divisor`: la cuota de propiedad a `0.0` y el número de inmuebles a
`0` dan `$0.00`; el prorrateo del art. 8 ter.3 es un producto, no un cociente, así que ningún dato
puede llegar a dividir por cero. Se añade el acotado en `$0` de ADR 003 §4.1 —una cuota negativa es un
dato fuera de dominio del llamador y no puede generar una minoración de cuota— y el límite del ticket
en los dos importes del extremo inferior: `$0.00` y `$0.01`.

## 1. Art. 8 ter — la cuantía de 1.000,00 euros por inmueble y el prorrateo

```catala
#[test]
declaration scope Test_Art8ter_One_Dwelling_Full_Ownership:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_One_Dwelling_Full_Ownership:
  # Art. 8 ter.1 y 8 ter.3: un inmueble arrendado con el 100 % de la propiedad son los 1.000,00 euros
  # íntegros del precepto.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.00

#[test]
declaration scope Test_Art8ter_Prorated_Quarter_Share:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Prorated_Quarter_Share:
  # Art. 8 ter.3: con una cuota de propiedad del 25 % la deducción de un inmueble son 250,00 euros.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 0.25
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $250.00

#[test]
declaration scope Test_Art8ter_Two_Dwellings_Half_Share_At_Threshold:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Two_Dwellings_Half_Share_At_Threshold:
  # Frontera `u` de los 1.000,00 euros: dos inmuebles al 50 % son 2 x 1.000,00 x 0,50 = 1.000,00
  # euros, el importe unitario del precepto.
  definition result.leased_dwellings_count equals 2
  definition result.property_ownership_share equals 0.5
  definition result.owned_dwelling_count equals 2
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.00

#[test]
declaration scope Test_Art8ter_Below_Threshold:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Below_Threshold:
  # Frontera `u - 0,01` de los 1.000,00 euros: dos inmuebles al 49,9995 % son 999,99 euros, un céntimo
  # por debajo del importe unitario.
  definition result.leased_dwellings_count equals 2
  definition result.property_ownership_share equals 0.499995
  definition result.owned_dwelling_count equals 2
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $999.99

#[test]
declaration scope Test_Art8ter_Above_Threshold:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Above_Threshold:
  # Frontera `u + 0,01` de los 1.000,00 euros: el prorrateo no está topado en el importe unitario, así
  # que dos inmuebles al 50,0005 % dan 1.000,01 euros.
  definition result.leased_dwellings_count equals 2
  definition result.property_ownership_share equals 0.500005
  definition result.owned_dwelling_count equals 2
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.01

#[test]
declaration scope Test_Art8ter_Five_Dwellings_Quarter_Share:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Five_Dwellings_Quarter_Share:
  # Cinco inmuebles —el máximo de la letra c)— al 25 % de la propiedad: 5 x 1.000,00 x 0,25 = 1.250,00
  # euros. La cuantía unitaria no es un techo de la deducción.
  definition result.leased_dwellings_count equals 5
  definition result.property_ownership_share equals 0.25
  definition result.owned_dwelling_count equals 5
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,250.00

#[test]
declaration scope Test_Art8ter_One_Cent_Deduction:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_One_Cent_Deduction:
  # El extremo inferior del ticket, `$0.01`: un inmueble con una cuota del 0,001 % da
  # 1.000,00 x 0,00001 = 0,01 euros.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 0.00001
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.01

#[test]
declaration scope Test_Art8ter_Three_Dwellings_Third_Share_Single_Rounding:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Three_Dwellings_Third_Share_Single_Rounding:
  # Un solo redondeo (ADR 003 §3.c.1 y §3.d.1): 3 x 1.000,00 x 0,333333 = 999,999 en `decimal`, que
  # se convierte a `money` una única vez y da 1.000,00 euros. Redondear cada inmueble por separado
  # (333,333 -> 333,33 y por tres) daría 999,99: el céntimo que separa las dos cadenas.
  definition result.leased_dwellings_count equals 3
  definition result.property_ownership_share equals 0.333333
  definition result.owned_dwelling_count equals 3
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.00
```

## 2. Art. 8 ter.4.c) — el máximo de cinco inmuebles

```catala
#[test]
declaration scope Test_Art8ter_Owned_Dwellings_Four:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Owned_Dwellings_Four:
  # Cuatro inmuebles destinados a vivienda: por debajo del máximo de la letra c) y con derecho.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 4
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.00

#[test]
declaration scope Test_Art8ter_Owned_Dwellings_Five:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Owned_Dwellings_Five:
  # Frontera `u` de la letra c): «un máximo de cinco inmuebles» incluye el cinco exacto (ADR 003 §1.1),
  # así que con cinco inmuebles la deducción se practica íntegra.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 5
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.00

#[test]
declaration scope Test_Art8ter_Owned_Dwellings_Six:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Owned_Dwellings_Six:
  # Frontera `u + 1` de la letra c): con seis inmuebles el contribuyente no es titular de «un máximo de
  # cinco» y pierde el derecho a la deducción.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 6
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.00
```

## 3. Art. 8 ter.4.a) y b) — los requisitos del contrato

Los requisitos de la duración de tres años con su salvedad y de la condición del arrendatario llegan
resueltos en `lease_requirements_met`, porque la `catala-metadata` congelada no recibe ni fechas ni
duración del contrato.

```catala
#[test]
declaration scope Test_Art8ter_Contract_Requirements_Failed:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Contract_Requirements_Failed:
  # Art. 8 ter.4.a) y b): un contrato que no alcanza los tres años sin acogerse a la salvedad de la
  # expectativa de alquiler, o un arrendatario que es cónyuge o pariente hasta el tercer grado, dejan
  # el requisito en `false` y no hay deducción.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals false
  assertion result.vacant_housing_lease_deduction = $0.00

#[test]
declaration scope Test_Art8ter_Contract_Requirements_Met_With_Two_Dwellings:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Contract_Requirements_Met_With_Two_Dwellings:
  # Los requisitos del contrato cumplidos —tres años de duración efectiva y arrendatario no pariente—
  # con dos inmuebles en el ejercicio y el máximo de cinco ya alcanzado: 2 x 1.000,00 x 1,00 = 2.000,00
  # euros.
  definition result.leased_dwellings_count equals 2
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 5
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $2,000.00
```

## 4. Clase `zero_divisor` y el acotado de la deducción

```catala
#[test]
declaration scope Test_Art8ter_Zero_Ownership_Share:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Zero_Ownership_Share:
  # Clase `zero_divisor`: la cuota de propiedad a `0.0`. El prorrateo del art. 8 ter.3 es un producto,
  # así que una cuota nula no divide nada: la deducción es 0,00 euros y no hay cociente indefinido.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 0.0
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.00

#[test]
declaration scope Test_Art8ter_Zero_Leased_Dwellings:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Zero_Leased_Dwellings:
  # Clase `zero_divisor`: ningún inmueble arrendado en el ejercicio, el otro extremo del producto. La
  # deducción del art. 8 ter.1 es por cada inmueble, así que sin ninguno son 0,00 euros.
  definition result.leased_dwellings_count equals 0
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.00

#[test]
declaration scope Test_Art8ter_Negative_Ownership_Share_Capped_At_Zero:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction

scope Test_Art8ter_Negative_Ownership_Share_Capped_At_Zero:
  # ADR 003 §4.1, regla de las deducciones: una cuota de propiedad negativa es un dato fuera de
  # dominio del llamador (ADR 003 §4.4) y no puede convertirse en una minoración de la cuota íntegra
  # autonómica. El acotado en `$0` la deja en 0,00 euros.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals -0.5
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.00
```

## 5. Art. 10 bis.1 — la edad de treinta y cinco años

```catala
#[test]
declaration scope Test_Art10bis_Age_Thirty_Four:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Age_Thirty_Four:
  # Frontera `u - 1` de la edad: 34 años cumplidos son «menores de treinta y cinco años» y dan derecho
  # a los 1.000,00 euros del art. 10 bis.1.
  definition result.taxpayer_age equals 34
  definition result.municipality_population equals 2000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $1,000.00

#[test]
declaration scope Test_Art10bis_Age_Thirty_Five:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Age_Thirty_Five:
  # Frontera `u` de la edad: 35 años cumplidos no son «menores de treinta y cinco años» (ADR 003 §1.1,
  # «menor de N años» es `completed_age < N`) y no hay deducción.
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 2000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0.00

#[test]
declaration scope Test_Art10bis_Age_Thirty_Six:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Age_Thirty_Six:
  # Frontera `u + 1` de la edad, del mismo lado que los 35 años.
  definition result.taxpayer_age equals 36
  definition result.municipality_population equals 2000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0.00
```

## 6. Art. 10 bis.1 — los 2.500 habitantes del municipio

```catala
#[test]
declaration scope Test_Art10bis_Population_2499:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Population_2499:
  # Frontera `u - 1` de la población: 2.499 habitantes son «una población inferior a 2.500» y dan
  # derecho a la deducción.
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $1,000.00

#[test]
declaration scope Test_Art10bis_Population_2500:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Population_2500:
  # Frontera `u` de la población: 2.500 habitantes exactos no son «inferiores a 2.500» (ADR 003 §1.1,
  # «inferior a» es `<`) y el municipio no tiene la consideración de riesgo de despoblación.
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 2500
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0.00

#[test]
declaration scope Test_Art10bis_Population_2501:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Population_2501:
  # Frontera `u + 1` de la población, del mismo lado que los 2.500 habitantes.
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 2501
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0.00
```

## 7. Art. 10 bis.1 y art. 18.2 — permanencia en el municipio y límite de base imponible

```catala
#[test]
declaration scope Test_Art10bis_Residence_Not_Maintained:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Residence_Not_Maintained:
  # Art. 10 bis.1: «siempre y cuando el contribuyente mantenga su residencia en dicho municipio durante
  # el período impositivo en el que se produce el traslado de residencia y en los tres períodos
  # impositivos siguientes». Sin la permanencia no hay deducción, aunque todo lo demás se cumpla.
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0.00

#[test]
declaration scope Test_Art10bis_Income_Limit_Failed:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Income_Limit_Failed:
  # Art. 18.2: 30.930 euros por miembro de la unidad familiar como límite de base imponible, que llega
  # resuelto de `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (W2-M-17). Superado el límite no
  # hay deducción.
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.depopulation_residence_change_deduction = $0.00

#[test]
declaration scope Test_Art10bis_Maintenance_And_Income_Limit_Failed:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Maintenance_And_Income_Limit_Failed:
  # Los dos requisitos incumplidos a la vez: una sola deducción, y nula, sin `Conflict` entre reglas
  # (AGENTS.md §1.2 y ADR 003 §4.3).
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals false
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.depopulation_residence_change_deduction = $0.00
```

## 8. Art. 10 bis.1 — el importe fijo de 1.000,00 euros

```catala
#[test]
declaration scope Test_Art10bis_Tiny_Municipality_Same_Amount:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Tiny_Municipality_Same_Amount:
  # El importe del art. 10 bis.1 es fijo: un municipio de 100 habitantes no multiplica ni prorratea los
  # 1.000,00 euros del precepto.
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 100
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $1,000.00

#[test]
declaration scope Test_Art10bis_Zero_Population:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Zero_Population:
  # Clase `zero_divisor` en el segundo `scope`: el cero de la población no divide nada —la frontera es
  # una comparación— y un municipio sin habitantes publicados queda por debajo de los 2.500 del
  # precepto.
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 0
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $1,000.00

#[test]
declaration scope Test_Art10bis_Youngest_Taxpayer:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction

scope Test_Art10bis_Youngest_Taxpayer:
  # El extremo inferior de la edad: un contribuyente de 18 años cumplidos es «menor de treinta y cinco
  # años» y la deducción es la misma de 1.000,00 euros.
  definition result.taxpayer_age equals 18
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $1,000.00
```
