> Using Minimo_personal_2025
> Using Fiscal_types

# Tests de frontera — mínimos personales y familiares 2025 (arts. 56 a 61 LIRPF)

Cada umbral del texto legal se prueba en sus cuatro puntos: `0` cuando el umbral es un importe, y `u-1`, `u`, `u+1` cuando es una edad entera (los arts. 57.2, 59.1 y 59.2 usan comparaciones estrictas «superior a», y el art. 58.1 «menor de»). Los umbrales probados son los del texto: 65 y 75 años (arts. 57.2, 59.1 y 59.2), 25 y 3 años (arts. 58.1 y 58.2), 8.000 euros de rentas (arts. 58.1 y 59.1), 1.800 euros de la declaración (art. 61.2.ª), la mitad del período impositivo (art. 61.5.ª) y la fecha de devengo como fecha de cómputo (art. 61.3.ª).

El prorrateo del art. 61.1.ª se prueba por persona: cada `Descendant` y cada `Ascendant` lleva su propio `taxpayers_sharing_minimum`, de modo que la misma declaración puede repartir un hijo entre dos progenitores y un padre entre tres hermanos. La sección final del art. 61 recoge esos casos, el prorrateo con un solo redondeo y la edad de los descendientes y ascendientes fallecidos (arts. 61.3.ª y 61.4.ª).


## Artículo 57. Mínimo del contribuyente (umbrales de edad 65 y 75)

```catala
#[test]
declaration scope Test_Art57_Age_0_2025:
  output result scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
scope Test_Art57_Age_0_2025:
  # Frontera inferior: edad 0.
  definition result.taxpayer_birth_date equals |2025-06-01|
  definition result.accrual_date equals |2025-12-31|
  assertion result.taxpayer_personal_allowance = $5,550
```
```catala
#[test]
declaration scope Test_Art57_Age_64_2025:
  output result scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
scope Test_Art57_Age_64_2025:
  # u-1 del umbral 65.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2025-12-31|
  assertion result.taxpayer_personal_allowance = $5,550
```
```catala
#[test]
declaration scope Test_Art57_Age_65_2025:
  output result scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
scope Test_Art57_Age_65_2025:
  # u del umbral 65: con 65 cumplidos aplica el incremento (ADR 002: «superior a 65» = 65 o más, criterio AEAT).
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2025-12-31|
  assertion result.taxpayer_personal_allowance = $6,700
```
```catala
#[test]
declaration scope Test_Art57_Age_66_2025:
  output result scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
scope Test_Art57_Age_66_2025:
  # u+1 del umbral 65.
  definition result.taxpayer_birth_date equals |1959-01-01|
  definition result.accrual_date equals |2025-12-31|
  assertion result.taxpayer_personal_allowance = $6,700
```
```catala
#[test]
declaration scope Test_Art57_Age_74_2025:
  output result scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
scope Test_Art57_Age_74_2025:
  # u-1 del umbral 75.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2025-12-31|
  assertion result.taxpayer_personal_allowance = $6,700
```
```catala
#[test]
declaration scope Test_Art57_Age_75_2025:
  output result scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
scope Test_Art57_Age_75_2025:
  # u del umbral 75: con 75 cumplidos aplica el incremento adicional (ADR 002).
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2025-12-31|
  assertion result.taxpayer_personal_allowance = $8,100
```
```catala
#[test]
declaration scope Test_Art57_Age_76_2025:
  output result scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
scope Test_Art57_Age_76_2025:
  # u+1 del umbral 75: 5.550 + 1.150 + 1.400.
  definition result.taxpayer_birth_date equals |1949-01-01|
  definition result.accrual_date equals |2025-12-31|
  assertion result.taxpayer_personal_allowance = $8,100
```
```catala
#[test]
declaration scope Test_Art57_Age_Day_Before_65_2025:
  output result scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
scope Test_Art57_Age_Day_Before_65_2025:
  # El día anterior al 65.º cumpleaños aún tiene 64 años (art. 61.3.ª).
  definition result.taxpayer_birth_date equals |1960-12-31|
  definition result.accrual_date equals |2025-12-30|
  assertion result.taxpayer_personal_allowance = $5,550
```
```catala
#[test]
declaration scope Test_Art57_Age_On_65_Birthday_2025:
  output result scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
scope Test_Art57_Age_On_65_Birthday_2025:
  # El mismo contribuyente cumple 65 años en la fecha de devengo.
  definition result.taxpayer_birth_date equals |1960-12-31|
  definition result.accrual_date equals |2025-12-31|
  assertion result.taxpayer_personal_allowance = $6,700
```

## Artículo 58. Mínimo por descendientes (umbrales 25, 3, 8.000 y 1.800)

```catala
#[test]
declaration scope Test_Art58_No_Descendants_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_No_Descendants_2025:
  # Frontera inferior 0: sin descendientes.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals []
  assertion result.descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art58_First_Position_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_First_Position_2025:
  # Un descendiente de 10 años, 2.400 euros.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Income_Zero_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Income_Zero_2025:
  # Frontera inferior: rentas 0.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Income_Below_Threshold_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Income_Below_Threshold_2025:
  # u-0,01 del umbral 8.000.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $7,999.99 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Income_At_Threshold_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Income_At_Threshold_2025:
  # u del umbral 8.000: 8.000 no es «superior a 8.000».
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $8,000 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Income_Above_Threshold_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Income_Above_Threshold_2025:
  # u+0,01 del umbral 8.000.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $8,000.01 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art58_Age_24_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Age_24_2025:
  # u-1 del umbral 25 (menor de 25 años).
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2001-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Age_25_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Age_25_2025:
  # u del umbral 25: sin discapacidad ya no genera derecho.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2000-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art58_Age_25_With_Disability_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Age_25_With_Disability_2025:
  # «con discapacidad cualquiera que sea su edad».
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2001-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Declaration_Zero_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Declaration_Zero_2025:
  # Frontera inferior 0 del art. 61.2.ª.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: true -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Declaration_First_Cent_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Declaration_First_Cent_2025:
  # Frontera inferior del $0: con un céntimo de renta en la declaración del
  # descendiente (art. 61.2.ª, «rentas superiores a 1.800 euros») el mínimo se
  # mantiene íntegro.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: true -- declaration_income: $0.01 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Declaration_Below_Threshold_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Declaration_Below_Threshold_2025:
  # u-0,01 del umbral 1.800.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: true -- declaration_income: $1,799.99 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Declaration_At_Threshold_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Declaration_At_Threshold_2025:
  # u del umbral 1.800: «superiores a 1.800».
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: true -- declaration_income: $1,800 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Declaration_Above_Threshold_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Declaration_Above_Threshold_2025:
  # u+0,01 del umbral 1.800.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: true -- declaration_income: $1,800.01 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art58_Declaration_Above_Without_Filing_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Declaration_Above_Without_Filing_2025:
  # Sin presentar declaración el art. 61.2.ª no se activa.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $1,800.01 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Not_Living_With_Taxpayer_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Not_Living_With_Taxpayer_2025:
  # «siempre que conviva con el contribuyente».
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art58_Age_Two_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Age_Two_2025:
  # u-1 del umbral 3: 2.400 + 2.800.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2023-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $5,200
```
```catala
#[test]
declaration scope Test_Art58_Age_Three_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Age_Three_2025:
  # u del umbral 3: «menor de tres años» no incluye los tres.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Adoption_Period_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Adoption_Period_2025:
  # Art. 58.2, segundo párrafo: el aumento se aplica con independencia de la edad.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $5,200
```
```catala
#[test]
declaration scope Test_Art58_Scale_Three_Descendants_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Scale_Three_Descendants_2025:
  # 2.400 + 2.700 + 4.000.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $9,100
```
```catala
#[test]
declaration scope Test_Art58_Scale_Five_Descendants_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Scale_Five_Descendants_2025:
  # Cuarto y siguientes a 4.500: 13.600 + 4.500.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2010-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2008-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $18,100
```
```catala
#[test]
declaration scope Test_Art58_Deceased_Second_Descendant_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Deceased_Second_Descendant_2025:
  # Art. 61.4.ª: el segundo, fallecido, pasa de 2.700 a 2.400 euros.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2025-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $4,800
```
```catala
#[test]
declaration scope Test_Art58_Deceased_Under_Three_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Deceased_Under_Three_2025:
  # Art. 61.4.ª fija la cuantía completa: no se suma el aumento de 2.800 del art. 58.2.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2025-03-31| -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Sharing_Two_Taxpayers_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Sharing_Two_Taxpayers_2025:
  # Art. 61.1.ª: 9.100 por partes iguales entre dos.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }
      ; Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }
      ; Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.descendants_allowance = $4,550
```

## Artículo 59. Mínimo por ascendientes (umbrales 65, 75, 8.000, 1.800 y mitad del período)

```catala
#[test]
declaration scope Test_Art59_No_Ascendants_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_No_Ascendants_2025:
  # Frontera inferior 0: sin ascendientes.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals []
  assertion result.ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art59_Age_64_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Age_64_2025:
  # u-1 del umbral 65: sin discapacidad no genera derecho.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1961-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art59_Age_65_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Age_65_2025:
  # u del umbral 65: con 65 cumplidos genera el mínimo (ADR 002).
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Art59_Age_66_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Age_66_2025:
  # u+1 del umbral 65.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1959-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Art59_Age_75_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Age_75_2025:
  # u del umbral 75: con 75 cumplidos aplica el aumento del art. 59.2 (ADR 002).
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $2,550
```
```catala
#[test]
declaration scope Test_Art59_Age_76_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Age_76_2025:
  # u+1 del umbral 75: 1.150 + 1.400.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1949-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $2,550
```
```catala
#[test]
declaration scope Test_Art59_Income_At_Threshold_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Income_At_Threshold_2025:
  # u del umbral 8.000.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $8,000 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Art59_Income_Above_Threshold_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Income_Above_Threshold_2025:
  # u+0,01 del umbral 8.000.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $8,000.01 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art59_Declaration_At_Threshold_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Declaration_At_Threshold_2025:
  # u del umbral 1.800 del art. 61.2.ª.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: true -- declaration_income: $1,800 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Art59_Declaration_Above_Threshold_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Declaration_Above_Threshold_2025:
  # u+0,01 del umbral 1.800 del art. 61.2.ª.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: true -- declaration_income: $1,800.01 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art59_Cohabitation_Half_Period_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Cohabitation_Half_Period_2025:
  # Art. 61.5.ª: 183 de los 365 días de 2025 (más de la mitad).
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-07-02| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Art59_Cohabitation_Below_Half_Period_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Cohabitation_Below_Half_Period_2025:
  # Art. 61.5.ª: 182 de los 365 días, menos de la mitad.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-07-03| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art59_Cohabitation_After_Death_At_Half_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Cohabitation_After_Death_At_Half_2025:
  # Art. 61.5.ª con fallecimiento: 91 de los 181 días hasta el fallecimiento.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-04-01| -- end: |2025-06-30| } -- death_date: Present content |2025-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Art59_Cohabitation_After_Death_Below_Half_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Cohabitation_After_Death_Below_Half_2025:
  # Art. 61.5.ª con fallecimiento: 90 de los 181 días, menos de la mitad.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-04-02| -- end: |2025-06-30| } -- death_date: Present content |2025-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art59_Deceased_Ascendant_Over_75_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Deceased_Ascendant_Over_75_2025:
  # Art. 61.4.ª: el ascendiente fallecido se queda en 1.150, sin el aumento de 1.400.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Present content |2025-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Art59_Disabled_At_Any_Age_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Disabled_At_Any_Age_2025:
  # «con discapacidad cualquiera que sea su edad».
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1986-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Art59_Sharing_Two_Taxpayers_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Sharing_Two_Taxpayers_2025:
  # Art. 61.1.ª: 2.550 por partes iguales entre dos.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.ascendants_allowance = $1,275
```

## Artículo 60. Mínimo por discapacidad (grados 33 y 65 por ciento)

```catala
#[test]
declaration scope Test_Art60_No_Disability_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_No_Disability_2025:
  # Frontera inferior 0: sin discapacidad acreditada.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals []
  definition result.ascendants equals []
  assertion result.contributor_disability_allowance = $0
  assertion result.descendants_disability_allowance = $0
  assertion result.ascendants_disability_allowance = $0
  assertion result.disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art60_Contributor_Between33And65_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Contributor_Between33And65_2025:
  # Art. 60.1: 3.000 euros por discapacidad.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals []
  definition result.ascendants equals []
  assertion result.contributor_disability_allowance = $3,000
  assertion result.disability_allowance = $3,000
```
```catala
#[test]
declaration scope Test_Art60_Contributor_Between33And65_Assistance_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Contributor_Between33And65_Assistance_2025:
  # Art. 60.1: 3.000 + 3.000 de gastos de asistencia.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.descendants equals []
  definition result.ascendants equals []
  assertion result.contributor_disability_allowance = $6,000
  assertion result.disability_allowance = $6,000
```
```catala
#[test]
declaration scope Test_Art60_Contributor_AtLeast65_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Contributor_AtLeast65_2025:
  # Art. 60.1: 9.000 por grado ≥ 65 por ciento más 3.000 de asistencia.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals []
  definition result.ascendants equals []
  assertion result.contributor_disability_allowance = $12,000
  assertion result.disability_allowance = $12,000
```
```catala
#[test]
declaration scope Test_Art60_Contributor_Assistance_Without_Disability_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Contributor_Assistance_Without_Disability_2025:
  # Art. 60.3: sin grado acreditado no hay persona con discapacidad ni aumento.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.descendants equals []
  definition result.ascendants equals []
  assertion result.contributor_disability_allowance = $0
  assertion result.disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art60_Disabled_Descendant_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Disabled_Descendant_2025:
  # Art. 60.2: 3.000 por descendiente con discapacidad.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.ascendants equals []
  assertion result.descendants_disability_allowance = $3,000
  assertion result.disability_allowance = $3,000
```
```catala
#[test]
declaration scope Test_Art60_Disabled_Descendant_Assistance_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Disabled_Descendant_Assistance_2025:
  # Art. 60.2: 3.000 más 3.000 de gastos de asistencia por ese descendiente.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.ascendants equals []
  assertion result.descendants_disability_allowance = $6,000
  assertion result.disability_allowance = $6,000
```
```catala
#[test]
declaration scope Test_Art60_Severely_Disabled_Descendant_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Severely_Disabled_Descendant_2025:
  # Art. 60.2: 9.000 por grado ≥ 65 por ciento más 3.000 de asistencia.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.ascendants equals []
  assertion result.descendants_disability_allowance = $12,000
  assertion result.disability_allowance = $12,000
```
```catala
#[test]
declaration scope Test_Art60_Descendant_Not_Generating_Right_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Descendant_Not_Generating_Right_2025:
  # Art. 60.2 exige que el descendiente genere derecho al mínimo del art. 58.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $8,000.01 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.ascendants equals []
  assertion result.descendants_disability_allowance = $0
  assertion result.disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art60_Disabled_Ascendant_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Disabled_Ascendant_2025:
  # Art. 60.2: 3.000 por ascendiente con discapacidad.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals []
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_disability_allowance = $3,000
  assertion result.disability_allowance = $3,000
```
```catala
#[test]
declaration scope Test_Art60_Sum_Of_Minimums_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Sum_Of_Minimums_2025:
  # Art. 60, primer párrafo: suma del mínimo del contribuyente y de ascendientes y descendientes.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1960-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.contributor_disability_allowance = $3,000
  assertion result.descendants_disability_allowance = $3,000
  assertion result.ascendants_disability_allowance = $3,000
  assertion result.disability_allowance = $9,000
```
```catala
#[test]
declaration scope Test_Art60_Sharing_Two_Taxpayers_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Sharing_Two_Taxpayers_2025:
  # Art. 61.1.ª: se prorratea el mínimo de los descendientes, no el del contribuyente.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.ascendants equals []
  assertion result.contributor_disability_allowance = $3,000
  assertion result.descendants_disability_allowance = $1,500
  assertion result.disability_allowance = $4,500
```

## Artículo 61. Prorrateo por persona (61.1.ª) y edad de los fallecidos (61.3.ª y 61.4.ª)

```catala
#[test]
declaration scope Test_Art61_Shared_Child_Two_And_Father_Three_2025:
  output hijos scope Minimo_personal_2025.DescendantsAllowance2025
  output padre scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art61_Shared_Child_Two_And_Father_Three_2025:
  # Art. 61.1.ª: el prorrateo es por persona, no por declaración. En la misma
  # declaración conviven un hijo compartido por dos progenitores (2.400 / 2) y un
  # padre compartido por tres hermanos (1.150 / 3 = 383,333…).
  definition hijos.accrual_date equals |2025-12-31|
  definition hijos.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition padre.period_start equals |2025-01-01|
  definition padre.accrual_date equals |2025-12-31|
  definition padre.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1955-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion hijos.descendants_allowance = $1,200
  assertion padre.ascendants_allowance = $383.33
```
```catala
#[test]
declaration scope Test_Art61_Single_Rounding_Two_Ascendants_Shared_By_Three_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art61_Single_Rounding_Two_Ascendants_Shared_By_Three_2025:
  # ADR 003 §3.c.1: el prorrateo se lleva en `decimal` y se redondea una sola vez.
  # 1.150 / 3 + 1.150 / 3 = 766,666… son 766,67 y no los 766,66 de redondear cada
  # parte por separado.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1955-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }
      ; Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1955-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.ascendants_allowance = $766.67
```
```catala
#[test]
declaration scope Test_Art61_Sharing_Zero_Returns_Zero_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art61_Sharing_Zero_Returns_Zero_2025:
  # ADR 065: cero contribuyentes con derecho produce aportación cero, sin
  # división por cero ni fabricación del mínimo completo.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art61_Sharing_One_Two_And_Three_2025:
  output uno scope Minimo_personal_2025.DescendantsAllowance2025
  output dos scope Minimo_personal_2025.DescendantsAllowance2025
  output tres scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art61_Sharing_One_Two_And_Three_2025:
  # El importe fijo de 2.400 euros se prorratea exactamente en decimal:
  # divisores 1, 2 y 3 producen 2.400, 1.200 y 800 euros.
  definition uno.accrual_date equals |2025-12-31|
  definition uno.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition dos.accrual_date equals |2025-12-31|
  definition dos.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition tres.accrual_date equals |2025-12-31|
  definition tres.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion uno.descendants_allowance = $2,400
  assertion dos.descendants_allowance = $1,200
  assertion tres.descendants_allowance = $800
```
```catala
#[test]
declaration scope Test_Art61_Sharing_Zero_Ascendant_And_Disability_2025:
  output ascendiente scope Minimo_personal_2025.AscendantsAllowance2025
  output discapacidad scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art61_Sharing_Zero_Ascendant_And_Disability_2025:
  definition ascendiente.period_start equals |2025-01-01|
  definition ascendiente.accrual_date equals |2025-12-31|
  definition ascendiente.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1955-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  definition discapacidad.period_start equals |2025-01-01|
  definition discapacidad.accrual_date equals |2025-12-31|
  definition discapacidad.contributor_disability_level equals None
  definition discapacidad.contributor_requires_assistance_or_reduced_mobility equals false
  definition discapacidad.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  definition discapacidad.ascendants equals []
  assertion ascendiente.ascendants_allowance = $0
  assertion discapacidad.descendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art59_Deceased_Before_65_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Deceased_Before_65_2025:
  # Art. 61.3.ª y 61.4.ª: nacido el 15-08-1961 y fallecido el 10-04-2025 tiene 64
  # años; el 31-12-2025 habría cumplido 65, pero un fallecido no cumple años
  # después de morir. Sin discapacidad no genera derecho por edad.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1961-08-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Present content |2025-04-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art59_Deceased_Before_65_With_Disability_2025:
  output result scope Minimo_personal_2025.AscendantsAllowance2025
scope Test_Art59_Deceased_Before_65_With_Disability_2025:
  # Art. 59.1: «con discapacidad cualquiera que sea su edad», así que el mismo
  # ascendiente del caso anterior sí genera derecho por discapacidad; la cuantía
  # es la del art. 61.4.ª porque ha fallecido.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1961-08-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Present content |2025-04-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Art58_Deceased_Before_25_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Deceased_Before_25_2025:
  # Art. 58.1 y 61.4.ª: fallecido a los 24 años (nacido el 15-08-2001, fallecido
  # el 01-02-2025), el descendiente genera derecho aunque el 31-12-2025 habría
  # cumplido 25. La cuantía es la del art. 61.4.ª.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2001-08-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2025-02-01| -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art58_Deceased_At_25_Before_Accrual_2025:
  output result scope Minimo_personal_2025.DescendantsAllowance2025
scope Test_Art58_Deceased_At_25_Before_Accrual_2025:
  # El mismo umbral por el otro lado: fallecido el día que cumplía 25 años, ya no
  # es «menor de veinticinco años» (art. 58.1) y no hay mínimo.
  definition result.accrual_date equals |2025-12-31|
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2000-08-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2025-08-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art60_Shared_Descendant_Two_And_Ascendant_Three_2025:
  output result scope Minimo_personal_2025.DisabilityAllowance2025
scope Test_Art60_Shared_Descendant_Two_And_Ascendant_Three_2025:
  # Art. 61.1.ª en el mínimo por discapacidad: se prorratea por persona (3.000 / 2
  # y 12.000 / 3) y no se prorratea el mínimo del contribuyente.
  definition result.period_start equals |2025-01-01|
  definition result.accrual_date equals |2025-12-31|
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.descendants equals
      [Minimo_personal_2025.Descendant2025 { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.ascendants equals
      [Minimo_personal_2025.Ascendant2025 { -- ascendant_birth_date: |1950-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.descendants_disability_allowance = $1,500
  assertion result.ascendants_disability_allowance = $4,000
  assertion result.disability_allowance = $5,500
```

## Artículo 56. Suma del mínimo personal y familiar (art. 56.3)

```catala
#[test]
declaration scope Test_Art56_Sum_No_Adjustment_2025:
  output result scope Minimo_personal_2025.TotalPersonalAndFamilyAllowance2025
scope Test_Art56_Sum_No_Adjustment_2025:
  # Art. 56.3 sin modulación autonómica.
  definition result.taxpayer_personal_allowance equals $5,550
  definition result.descendants_allowance equals $9,100
  definition result.ascendants_allowance equals $1,150
  definition result.disability_allowance equals $3,000
  definition result.regional_allowance_adjustment equals $0
  assertion result.state_personal_and_family_allowance = $18,800
  assertion result.total_personal_and_family_allowance = $18,800
```
```catala
#[test]
declaration scope Test_Art56_Regional_Increase_2025:
  output result scope Minimo_personal_2025.TotalPersonalAndFamilyAllowance2025
scope Test_Art56_Regional_Increase_2025:
  # Art. 56.3: «incrementados».
  definition result.taxpayer_personal_allowance equals $5,550
  definition result.descendants_allowance equals $9,100
  definition result.ascendants_allowance equals $1,150
  definition result.disability_allowance equals $3,000
  definition result.regional_allowance_adjustment equals $1,000
  assertion result.state_personal_and_family_allowance = $18,800
  assertion result.total_personal_and_family_allowance = $19,800
```
```catala
#[test]
declaration scope Test_Art56_Regional_Decrease_2025:
  output result scope Minimo_personal_2025.TotalPersonalAndFamilyAllowance2025
scope Test_Art56_Regional_Decrease_2025:
  # Art. 56.3: «o disminuidos».
  definition result.taxpayer_personal_allowance equals $5,550
  definition result.descendants_allowance equals $9,100
  definition result.ascendants_allowance equals $1,150
  definition result.disability_allowance equals $3,000
  definition result.regional_allowance_adjustment equals -$1,000
  assertion result.state_personal_and_family_allowance = $18,800
  assertion result.total_personal_and_family_allowance = $17,800
```
```catala
#[test]
declaration scope Test_Art56_All_Zero_2025:
  output result scope Minimo_personal_2025.TotalPersonalAndFamilyAllowance2025
scope Test_Art56_All_Zero_2025:
  # Frontera inferior 0.
  definition result.taxpayer_personal_allowance equals $0
  definition result.descendants_allowance equals $0
  definition result.ascendants_allowance equals $0
  definition result.disability_allowance equals $0
  definition result.regional_allowance_adjustment equals $0
  assertion result.state_personal_and_family_allowance = $0
  assertion result.total_personal_and_family_allowance = $0
```
