> Using Madrid_scale_2023
> Using Madrid_minimum_2023
> Using Minimo_personal
> Using Fiscal_types

# IR23-MA — Madrid 2023

```catala
#[test]
declaration scope Test_Madrid2023_RWO_30000_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_RWO_30000_2023:
  definition result.general_taxable_base equals $26,050.00
  definition result.minimum_in_general_base equals $5,956.65
  assertion result.regional_general_gross_tax = $2,135.02
#[test]
declaration scope Test_Madrid2023_RWO_65000_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_RWO_65000_2023:
  definition result.general_taxable_base equals $58,775.00
  definition result.minimum_in_general_base equals $5,956.65
  assertion result.regional_general_gross_tax = $7,442.97
#[test]
declaration scope Test_Madrid2023_RWO_16000_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_RWO_16000_2023:
  definition result.general_taxable_base equals $5,847.00
  definition result.minimum_in_general_base equals $5,956.65
  assertion result.regional_general_gross_tax = $0.00
#[test]
declaration scope Test_Madrid2023_RWO_160001_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_RWO_160001_2023:
  definition result.general_taxable_base equals $5,847.03
  definition result.minimum_in_general_base equals $5,956.65
  assertion result.regional_general_gross_tax = $0.00
#[test]
declaration scope Test_Madrid2023_RWO_30000_No_Social_Security_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_RWO_30000_No_Social_Security_2023:
  definition result.general_taxable_base equals $28,000.00
  definition result.minimum_in_general_base equals $5,956.65
  assertion result.regional_general_gross_tax = $2,384.62


## Mínimo del contribuyente
#[test]
declaration scope Test_Madrid2023_Minimum_Age_64_2023:
  output result scope Madrid_minimum_2023.MadridTaxpayerPersonalAllowance2023
scope Test_Madrid2023_Minimum_Age_64_2023:
  definition result.taxpayer_birth_date equals |1959-01-02|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $5,956.65
#[test]
declaration scope Test_Madrid2023_Minimum_Age_65_2023:
  output result scope Madrid_minimum_2023.MadridTaxpayerPersonalAllowance2023
scope Test_Madrid2023_Minimum_Age_65_2023:
  definition result.taxpayer_birth_date equals |1958-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
#[test]
declaration scope Test_Madrid2023_Minimum_Age_74_2023:
  output result scope Madrid_minimum_2023.MadridTaxpayerPersonalAllowance2023
scope Test_Madrid2023_Minimum_Age_74_2023:
  definition result.taxpayer_birth_date equals |1949-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91

#[test]
declaration scope Test_Madrid2023_Minimum_Age_75_2023:
  output result scope Madrid_minimum_2023.MadridTaxpayerPersonalAllowance2023
scope Test_Madrid2023_Minimum_Age_75_2023:
  definition result.taxpayer_birth_date equals |1948-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $8,693.49


## Fronteras de los umbrales de la escala autonómica
#[test]
declaration scope Test_Madrid2023_Bracket_1_En_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_1_En_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00
#[test]
declaration scope Test_Madrid2023_Bracket_1_Sobre_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_1_Sobre_2023:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00
#[test]
declaration scope Test_Madrid2023_Bracket_2_Bajo_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_2_Bajo_2023:
  definition result.general_taxable_base equals $13,362.21
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,135.79
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,135.79
#[test]
declaration scope Test_Madrid2023_Bracket_2_En_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_2_En_2023:
  definition result.general_taxable_base equals $13,362.22
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,135.79
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,135.79
#[test]
declaration scope Test_Madrid2023_Bracket_2_Sobre_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_2_Sobre_2023:
  definition result.general_taxable_base equals $13,362.23
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,135.79
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,135.79
#[test]
declaration scope Test_Madrid2023_Bracket_3_Bajo_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_3_Bajo_2023:
  definition result.general_taxable_base equals $19,004.62
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,739.53
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,739.53
#[test]
declaration scope Test_Madrid2023_Bracket_3_En_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_3_En_2023:
  definition result.general_taxable_base equals $19,004.63
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,739.53
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,739.53
#[test]
declaration scope Test_Madrid2023_Bracket_3_Sobre_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_3_Sobre_2023:
  definition result.general_taxable_base equals $19,004.64
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,739.53
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,739.53
#[test]
declaration scope Test_Madrid2023_Bracket_4_Bajo_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_4_Bajo_2023:
  definition result.general_taxable_base equals $35,425.67
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,841.42
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,841.42
#[test]
declaration scope Test_Madrid2023_Bracket_4_En_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_4_En_2023:
  definition result.general_taxable_base equals $35,425.68
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,841.42
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,841.42
#[test]
declaration scope Test_Madrid2023_Bracket_4_Sobre_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_4_Sobre_2023:
  definition result.general_taxable_base equals $35,425.69
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,841.42
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,841.42
#[test]
declaration scope Test_Madrid2023_Bracket_5_Bajo_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_5_Bajo_2023:
  definition result.general_taxable_base equals $57,320.39
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,651.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,651.10
#[test]
declaration scope Test_Madrid2023_Bracket_5_En_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_5_En_2023:
  definition result.general_taxable_base equals $57,320.40
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,651.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,651.10
#[test]
declaration scope Test_Madrid2023_Bracket_5_Sobre_2023:
  output result scope Madrid_scale_2023.MadridGeneralScale2023
scope Test_Madrid2023_Bracket_5_Sobre_2023:
  definition result.general_taxable_base equals $57,320.41
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,651.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,651.10



## Ahorro 2023 y remanente del mínimo
#[test]
declaration scope Test_Madrid2023_Descendants_1_2023:
  output result scope Madrid_minimum_2023.MadridDescendantsAllowance2023
scope Test_Madrid2023_Descendants_1_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,575.85
#[test]
declaration scope Test_Madrid2023_Descendants_2_2023:
  output result scope Madrid_minimum_2023.MadridDescendantsAllowance2023
scope Test_Madrid2023_Descendants_2_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,473.68
#[test]
declaration scope Test_Madrid2023_Descendants_3_2023:
  output result scope Madrid_minimum_2023.MadridDescendantsAllowance2023
scope Test_Madrid2023_Descendants_3_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,873.68
#[test]
declaration scope Test_Madrid2023_Descendants_4_2023:
  output result scope Madrid_minimum_2023.MadridDescendantsAllowance2023
scope Test_Madrid2023_Descendants_4_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,823.68
#[test]
declaration scope Test_Madrid2023_Descendant_Under_Three_2023:
  output result scope Madrid_minimum_2023.MadridDescendantsAllowance2023
scope Test_Madrid2023_Descendant_Under_Three_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,581.01


## Ascendientes y discapacidad
#[test]
declaration scope Test_Madrid2023_Ascendant_1_2023:
  output result scope Madrid_minimum_2023.MadridAscendantsAllowance2023
scope Test_Madrid2023_Ascendant_1_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1953-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2023-01-01| -- end: |2023-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,234.26
#[test]
declaration scope Test_Madrid2023_Ascendant_2_2023:
  output result scope Madrid_minimum_2023.MadridAscendantsAllowance2023
scope Test_Madrid2023_Ascendant_2_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1947-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2023-01-01| -- end: |2023-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,736.84
#[test]
declaration scope Test_Madrid2023_Descendants_Zero_2023:
  output result scope Madrid_minimum_2023.MadridDescendantsAllowance2023
scope Test_Madrid2023_Descendants_Zero_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0.00
#[test]
declaration scope Test_Madrid2023_Descendant_Age_Three_2023:
  output result scope Madrid_minimum_2023.MadridDescendantsAllowance2023
scope Test_Madrid2023_Descendant_Age_Three_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2020-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,575.85
#[test]
declaration scope Test_Madrid2023_Ascendant_Age_74_2023:
  output result scope Madrid_minimum_2023.MadridAscendantsAllowance2023
scope Test_Madrid2023_Ascendant_Age_74_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1949-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2023-01-01| -- end: |2023-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,234.26
#[test]
declaration scope Test_Madrid2023_Ascendant_Age_75_2023:
  output result scope Madrid_minimum_2023.MadridAscendantsAllowance2023
scope Test_Madrid2023_Ascendant_Age_75_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2023-01-01| -- end: |2023-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,736.84

#[test]
declaration scope Test_Madrid2023_Disability_1_2023:
  output result scope Madrid_minimum_2023.MadridDisabilityAllowance2023
scope Test_Madrid2023_Disability_1_2023:
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,219.81
#[test]
declaration scope Test_Madrid2023_Disability_2_2023:
  output result scope Madrid_minimum_2023.MadridDisabilityAllowance2023
scope Test_Madrid2023_Disability_2_2023:
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,879.25
#[test]
declaration scope Test_Madrid2023_Disability_3_2023:
  output result scope Madrid_minimum_2023.MadridDisabilityAllowance2023
scope Test_Madrid2023_Disability_3_2023:
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $6,439.62
```
