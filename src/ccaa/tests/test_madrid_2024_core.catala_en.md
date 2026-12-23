> Using Madrid_scale_2024
> Using Madrid_minimum_2024
> Using Minimo_personal
> Using Fiscal_types

# IRPF autonómico de Madrid — ejercicio 2024

## Escala autonómica: fronteras de cada tramo
```catala
#[test]
declaration scope Test_Madrid_Scale_Zero_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_Zero_2024:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00


#[test]
declaration scope Test_Madrid_Scale_B1_Below_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B1_Below_2024:
  definition result.general_taxable_base equals $13,362.21
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,135.79
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,135.79


#[test]
declaration scope Test_Madrid_Scale_B1_At_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B1_At_2024:
  definition result.general_taxable_base equals $13,362.22
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,135.79
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,135.79


#[test]
declaration scope Test_Madrid_Scale_B1_Above_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B1_Above_2024:
  definition result.general_taxable_base equals $13,362.23
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,135.79
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,135.79


#[test]
declaration scope Test_Madrid_Scale_B2_Below_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B2_Below_2024:
  definition result.general_taxable_base equals $19,004.62
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,739.53
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,739.53


#[test]
declaration scope Test_Madrid_Scale_B2_At_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B2_At_2024:
  definition result.general_taxable_base equals $19,004.63
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,739.53
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,739.53


#[test]
declaration scope Test_Madrid_Scale_B2_Above_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B2_Above_2024:
  definition result.general_taxable_base equals $19,004.64
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,739.53
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,739.53


#[test]
declaration scope Test_Madrid_Scale_B3_Below_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B3_Below_2024:
  definition result.general_taxable_base equals $35,425.67
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,841.42
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,841.42


#[test]
declaration scope Test_Madrid_Scale_B3_At_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B3_At_2024:
  definition result.general_taxable_base equals $35,425.68
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,841.42
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,841.42


#[test]
declaration scope Test_Madrid_Scale_B3_Above_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B3_Above_2024:
  definition result.general_taxable_base equals $35,425.69
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,841.42
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,841.42


#[test]
declaration scope Test_Madrid_Scale_B4_Below_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B4_Below_2024:
  definition result.general_taxable_base equals $57,320.39
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,651.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,651.10


#[test]
declaration scope Test_Madrid_Scale_B4_At_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B4_At_2024:
  definition result.general_taxable_base equals $57,320.40
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,651.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,651.10


#[test]
declaration scope Test_Madrid_Scale_B4_Above_2024:
  output result scope Madrid_scale_2024.MadridGeneralScale2024
scope Test_Madrid_Scale_B4_Above_2024:
  definition result.general_taxable_base equals $57,320.41
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,651.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,651.10


```

## Mínimo del contribuyente: edades 64, 65, 74 y 75
```catala
#[test]
declaration scope Test_Madrid_Taxpayer_Age_64_2024:
  output result scope Madrid_minimum_2024.MadridTaxpayerPersonalAllowance2024
scope Test_Madrid_Taxpayer_Age_64_2024:
  definition result.taxpayer_birth_date equals |1960-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,956.65


#[test]
declaration scope Test_Madrid_Taxpayer_Age_65_2024:
  output result scope Madrid_minimum_2024.MadridTaxpayerPersonalAllowance2024
scope Test_Madrid_Taxpayer_Age_65_2024:
  definition result.taxpayer_birth_date equals |1959-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91


#[test]
declaration scope Test_Madrid_Taxpayer_Age_74_2024:
  output result scope Madrid_minimum_2024.MadridTaxpayerPersonalAllowance2024
scope Test_Madrid_Taxpayer_Age_74_2024:
  definition result.taxpayer_birth_date equals |1950-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91


#[test]
declaration scope Test_Madrid_Taxpayer_Age_75_2024:
  output result scope Madrid_minimum_2024.MadridTaxpayerPersonalAllowance2024
scope Test_Madrid_Taxpayer_Age_75_2024:
  definition result.taxpayer_birth_date equals |1949-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,693.49


```

## Descendientes: ordinal, edad y prorrateo
```catala
#[test]
declaration scope Test_Madrid_Descendants_1_2024:
  output result scope Madrid_minimum_2024.MadridDescendantsAllowance2024
scope Test_Madrid_Descendants_1_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,575.85


#[test]
declaration scope Test_Madrid_Descendants_2_2024:
  output result scope Madrid_minimum_2024.MadridDescendantsAllowance2024
scope Test_Madrid_Descendants_2_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,473.68


#[test]
declaration scope Test_Madrid_Descendants_3_2024:
  output result scope Madrid_minimum_2024.MadridDescendantsAllowance2024
scope Test_Madrid_Descendants_3_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,873.68


#[test]
declaration scope Test_Madrid_Descendants_4_2024:
  output result scope Madrid_minimum_2024.MadridDescendantsAllowance2024
scope Test_Madrid_Descendants_4_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,823.68


#[test]
declaration scope Test_Madrid_Descendant_Age3_2024:
  output result scope Madrid_minimum_2024.MadridDescendantsAllowance2024
scope Test_Madrid_Descendant_Age3_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2021-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,575.85


#[test]
declaration scope Test_Madrid_Descendant_Age2_2024:
  output result scope Madrid_minimum_2024.MadridDescendantsAllowance2024
scope Test_Madrid_Descendant_Age2_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2022-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,581.01


```

## Ascendientes: 74/75 años y discapacidad
```catala
#[test]
declaration scope Test_Madrid_Ascendant_Age74_2024:
  output result scope Madrid_minimum_2024.MadridAscendantsAllowance2024
scope Test_Madrid_Ascendant_Age74_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2024-01-01| -- end: |2024-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,234.26


#[test]
declaration scope Test_Madrid_Ascendant_Age75_2024:
  output result scope Madrid_minimum_2024.MadridAscendantsAllowance2024
scope Test_Madrid_Ascendant_Age75_2024:
  definition result.accrual_date equals |2024-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1949-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2024-01-01| -- end: |2024-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,736.84


```

## Discapacidad: 33 %, 65 % y gastos de asistencia
```catala
#[test]
declaration scope Test_Madrid_Disability_None_false_2024:
  output result scope Madrid_minimum_2024.MadridDisabilityAllowance2024
scope Test_Madrid_Disability_None_false_2024:
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $0.00


#[test]
declaration scope Test_Madrid_Disability_Between33And65_false_2024:
  output result scope Madrid_minimum_2024.MadridDisabilityAllowance2024
scope Test_Madrid_Disability_Between33And65_false_2024:
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,219.81


#[test]
declaration scope Test_Madrid_Disability_AtLeast65_false_2024:
  output result scope Madrid_minimum_2024.MadridDisabilityAllowance2024
scope Test_Madrid_Disability_AtLeast65_false_2024:
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,879.25


#[test]
declaration scope Test_Madrid_Disability_Between33And65_true_2024:
  output result scope Madrid_minimum_2024.MadridDisabilityAllowance2024
scope Test_Madrid_Disability_Between33And65_true_2024:
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $6,439.62


```
