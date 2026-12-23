> Using Galicia_scale_2024
> Using Galicia_minimum_2024
> Using Minimo_personal
> Using Fiscal_types

# IRPF autonómico de Galicia — ejercicio 2024

## Escala autonómica: fronteras de cada tramo
```catala
#[test]
declaration scope Test_Galicia_Scale_Zero_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_Zero_2024:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00


#[test]
declaration scope Test_Galicia_Scale_B1_Below_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B1_Below_2024:
  definition result.general_taxable_base equals $12,985.34
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68


#[test]
declaration scope Test_Galicia_Scale_B1_At_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B1_At_2024:
  definition result.general_taxable_base equals $12,985.35
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68


#[test]
declaration scope Test_Galicia_Scale_B1_Above_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B1_Above_2024:
  definition result.general_taxable_base equals $12,985.36
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68


#[test]
declaration scope Test_Galicia_Scale_B2_Below_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B2_Below_2024:
  definition result.general_taxable_base equals $21,068.59
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38


#[test]
declaration scope Test_Galicia_Scale_B2_At_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B2_At_2024:
  definition result.general_taxable_base equals $21,068.60
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38


#[test]
declaration scope Test_Galicia_Scale_B2_Above_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B2_Above_2024:
  definition result.general_taxable_base equals $21,068.61
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38


#[test]
declaration scope Test_Galicia_Scale_B3_Below_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B3_Below_2024:
  definition result.general_taxable_base equals $35,199.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96


#[test]
declaration scope Test_Galicia_Scale_B3_At_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B3_At_2024:
  definition result.general_taxable_base equals $35,200.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96


#[test]
declaration scope Test_Galicia_Scale_B3_Above_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B3_Above_2024:
  definition result.general_taxable_base equals $35,200.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96


#[test]
declaration scope Test_Galicia_Scale_B4_Below_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B4_Below_2024:
  definition result.general_taxable_base equals $59,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16


#[test]
declaration scope Test_Galicia_Scale_B4_At_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B4_At_2024:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16


#[test]
declaration scope Test_Galicia_Scale_B4_Above_2024:
  output result scope Galicia_scale_2024.GaliciaGeneralScale2024
scope Test_Galicia_Scale_B4_Above_2024:
  definition result.general_taxable_base equals $60,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16


```

## Mínimo del contribuyente: edades 64, 65, 74 y 75
```catala
#[test]
declaration scope Test_Galicia_Taxpayer_Age_64_2024:
  output result scope Galicia_minimum_2024.GaliciaTaxpayerAllowance2024
scope Test_Galicia_Taxpayer_Age_64_2024:
  definition result.taxpayer_birth_date equals |1960-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,789.00


#[test]
declaration scope Test_Galicia_Taxpayer_Age_65_2024:
  output result scope Galicia_minimum_2024.GaliciaTaxpayerAllowance2024
scope Test_Galicia_Taxpayer_Age_65_2024:
  definition result.taxpayer_birth_date equals |1959-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,988.00


#[test]
declaration scope Test_Galicia_Taxpayer_Age_74_2024:
  output result scope Galicia_minimum_2024.GaliciaTaxpayerAllowance2024
scope Test_Galicia_Taxpayer_Age_74_2024:
  definition result.taxpayer_birth_date equals |1950-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,988.00


#[test]
declaration scope Test_Galicia_Taxpayer_Age_75_2024:
  output result scope Galicia_minimum_2024.GaliciaTaxpayerAllowance2024
scope Test_Galicia_Taxpayer_Age_75_2024:
  definition result.taxpayer_birth_date equals |1949-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,448.00


```

## Descendientes: ordinal, edad y prorrateo
```catala
#[test]
declaration scope Test_Galicia_Descendants_1_2024:
  output result scope Galicia_minimum_2024.GaliciaDescendantsAllowance2024
scope Test_Galicia_Descendants_1_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503.00


#[test]
declaration scope Test_Galicia_Descendants_2_2024:
  output result scope Galicia_minimum_2024.GaliciaDescendantsAllowance2024
scope Test_Galicia_Descendants_2_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,319.00


#[test]
declaration scope Test_Galicia_Descendants_3_2024:
  output result scope Galicia_minimum_2024.GaliciaDescendantsAllowance2024
scope Test_Galicia_Descendants_3_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,491.00


#[test]
declaration scope Test_Galicia_Descendants_4_2024:
  output result scope Galicia_minimum_2024.GaliciaDescendantsAllowance2024
scope Test_Galicia_Descendants_4_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,185.00


#[test]
declaration scope Test_Galicia_Descendant_Age3_2024:
  output result scope Galicia_minimum_2024.GaliciaDescendantsAllowance2024
scope Test_Galicia_Descendant_Age3_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2021-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503.00


#[test]
declaration scope Test_Galicia_Descendant_Age2_2024:
  output result scope Galicia_minimum_2024.GaliciaDescendantsAllowance2024
scope Test_Galicia_Descendant_Age2_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2022-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,423.00


```

## Ascendientes: 74/75 años y discapacidad
```catala
#[test]
declaration scope Test_Galicia_Ascendant_Age74_2024:
  output result scope Galicia_minimum_2024.GaliciaAscendantsAllowance2024
scope Test_Galicia_Ascendant_Age74_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2024-01-01| -- end: |2024-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,199.00


#[test]
declaration scope Test_Galicia_Ascendant_Age75_2024:
  output result scope Galicia_minimum_2024.GaliciaAscendantsAllowance2024
scope Test_Galicia_Ascendant_Age75_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1949-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2024-01-01| -- end: |2024-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,659.00


```

## Discapacidad: 33 %, 65 % y gastos de asistencia
```catala
#[test]
declaration scope Test_Galicia_Disability_None_false_2024:
  output result scope Galicia_minimum_2024.GaliciaDisabilityAllowance2024
scope Test_Galicia_Disability_None_false_2024:
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0.00
  assertion result.regional_disability_allowance = $0.00


#[test]
declaration scope Test_Galicia_Disability_Between33And65_false_2024:
  output result scope Galicia_minimum_2024.GaliciaDisabilityAllowance2024
scope Test_Galicia_Disability_Between33And65_false_2024:
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,129.00
  assertion result.regional_disability_allowance = $3,129.00


#[test]
declaration scope Test_Galicia_Disability_AtLeast65_false_2024:
  output result scope Galicia_minimum_2024.GaliciaDisabilityAllowance2024
scope Test_Galicia_Disability_AtLeast65_false_2024:
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,516.00
  assertion result.regional_disability_allowance = $12,516.00


#[test]
declaration scope Test_Galicia_Disability_Between33And65_true_2024:
  output result scope Galicia_minimum_2024.GaliciaDisabilityAllowance2024
scope Test_Galicia_Disability_Between33And65_true_2024:
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,258.00
  assertion result.regional_disability_allowance = $6,258.00


```
