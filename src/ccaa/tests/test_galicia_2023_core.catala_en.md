> Using Galicia_scale_2023
> Using Galicia_minimum_2023
> Using Minimo_personal
> Using Fiscal_types

# IR23-GA — Galicia 2023

```catala
#[test]
declaration scope Test_Galicia2023_RWO_30000_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_RWO_30000_2023:
  definition result.general_taxable_base equals $26,050.00
  definition result.minimum_in_general_base equals $5,789.00
  assertion result.regional_general_gross_tax = $2,331.60
#[test]
declaration scope Test_Galicia2023_RWO_16000_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_RWO_16000_2023:
  definition result.general_taxable_base equals $5,847.00
  definition result.minimum_in_general_base equals $5,789.00
  assertion result.regional_general_gross_tax = $5.22


## Mínimo del contribuyente
#[test]
declaration scope Test_Galicia2023_Minimum_Age_64_2023:
  output result scope Galicia_minimum_2023.GaliciaTaxpayerAllowance2023
scope Test_Galicia2023_Minimum_Age_64_2023:
  definition result.taxpayer_birth_date equals |1959-01-02|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $5,789.00
#[test]
declaration scope Test_Galicia2023_Minimum_Age_65_2023:
  output result scope Galicia_minimum_2023.GaliciaTaxpayerAllowance2023
scope Test_Galicia2023_Minimum_Age_65_2023:
  definition result.taxpayer_birth_date equals |1958-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $6,988.00
#[test]
declaration scope Test_Galicia2023_Minimum_Age_74_2023:
  output result scope Galicia_minimum_2023.GaliciaTaxpayerAllowance2023
scope Test_Galicia2023_Minimum_Age_74_2023:
  definition result.taxpayer_birth_date equals |1949-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $6,988.00

#[test]
declaration scope Test_Galicia2023_Minimum_Age_75_2023:
  output result scope Galicia_minimum_2023.GaliciaTaxpayerAllowance2023
scope Test_Galicia2023_Minimum_Age_75_2023:
  definition result.taxpayer_birth_date equals |1948-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $8,448.00


## Fronteras de los umbrales de la escala autonómica
#[test]
declaration scope Test_Galicia2023_Bracket_1_En_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_1_En_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00
#[test]
declaration scope Test_Galicia2023_Bracket_1_Sobre_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_1_Sobre_2023:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00
#[test]
declaration scope Test_Galicia2023_Bracket_2_Bajo_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_2_Bajo_2023:
  definition result.general_taxable_base equals $12,985.34
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68
#[test]
declaration scope Test_Galicia2023_Bracket_2_En_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_2_En_2023:
  definition result.general_taxable_base equals $12,985.35
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68
#[test]
declaration scope Test_Galicia2023_Bracket_2_Sobre_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_2_Sobre_2023:
  definition result.general_taxable_base equals $12,985.36
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68
#[test]
declaration scope Test_Galicia2023_Bracket_3_Bajo_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_3_Bajo_2023:
  definition result.general_taxable_base equals $21,068.59
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38
#[test]
declaration scope Test_Galicia2023_Bracket_3_En_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_3_En_2023:
  definition result.general_taxable_base equals $21,068.60
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38
#[test]
declaration scope Test_Galicia2023_Bracket_3_Sobre_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_3_Sobre_2023:
  definition result.general_taxable_base equals $21,068.61
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38
#[test]
declaration scope Test_Galicia2023_Bracket_4_Bajo_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_4_Bajo_2023:
  definition result.general_taxable_base equals $35,199.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96
#[test]
declaration scope Test_Galicia2023_Bracket_4_En_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_4_En_2023:
  definition result.general_taxable_base equals $35,200.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96
#[test]
declaration scope Test_Galicia2023_Bracket_4_Sobre_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_4_Sobre_2023:
  definition result.general_taxable_base equals $35,200.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96
#[test]
declaration scope Test_Galicia2023_Bracket_5_Bajo_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_5_Bajo_2023:
  definition result.general_taxable_base equals $59,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16
#[test]
declaration scope Test_Galicia2023_Bracket_5_En_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_5_En_2023:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16
#[test]
declaration scope Test_Galicia2023_Bracket_5_Sobre_2023:
  output result scope Galicia_scale_2023.GaliciaGeneralScale2023
scope Test_Galicia2023_Bracket_5_Sobre_2023:
  definition result.general_taxable_base equals $60,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16



## Ahorro 2023 y remanente del mínimo
#[test]
declaration scope Test_Galicia2023_Descendants_1_2023:
  output result scope Galicia_minimum_2023.GaliciaDescendantsAllowance2023
scope Test_Galicia2023_Descendants_1_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503.00
#[test]
declaration scope Test_Galicia2023_Descendants_2_2023:
  output result scope Galicia_minimum_2023.GaliciaDescendantsAllowance2023
scope Test_Galicia2023_Descendants_2_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,319.00
#[test]
declaration scope Test_Galicia2023_Descendants_3_2023:
  output result scope Galicia_minimum_2023.GaliciaDescendantsAllowance2023
scope Test_Galicia2023_Descendants_3_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,491.00
#[test]
declaration scope Test_Galicia2023_Descendants_4_2023:
  output result scope Galicia_minimum_2023.GaliciaDescendantsAllowance2023
scope Test_Galicia2023_Descendants_4_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2008-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,185.00
#[test]
declaration scope Test_Galicia2023_Descendant_Under_Three_2023:
  output result scope Galicia_minimum_2023.GaliciaDescendantsAllowance2023
scope Test_Galicia2023_Descendant_Under_Three_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,423.00


## Ascendientes y discapacidad
#[test]
declaration scope Test_Galicia2023_Ascendant_1_2023:
  output result scope Galicia_minimum_2023.GaliciaAscendantsAllowance2023
scope Test_Galicia2023_Ascendant_1_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1953-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2023-01-01| -- end: |2023-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,199.00
#[test]
declaration scope Test_Galicia2023_Ascendant_2_2023:
  output result scope Galicia_minimum_2023.GaliciaAscendantsAllowance2023
scope Test_Galicia2023_Ascendant_2_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1947-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2023-01-01| -- end: |2023-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,659.00
#[test]
declaration scope Test_Galicia2023_Descendants_Zero_2023:
  output result scope Galicia_minimum_2023.GaliciaDescendantsAllowance2023
scope Test_Galicia2023_Descendants_Zero_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0.00
#[test]
declaration scope Test_Galicia2023_Descendant_Age_Three_2023:
  output result scope Galicia_minimum_2023.GaliciaDescendantsAllowance2023
scope Test_Galicia2023_Descendant_Age_Three_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2020-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503.00
#[test]
declaration scope Test_Galicia2023_Ascendant_Age_74_2023:
  output result scope Galicia_minimum_2023.GaliciaAscendantsAllowance2023
scope Test_Galicia2023_Ascendant_Age_74_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1949-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2023-01-01| -- end: |2023-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,199.00
#[test]
declaration scope Test_Galicia2023_Ascendant_Age_75_2023:
  output result scope Galicia_minimum_2023.GaliciaAscendantsAllowance2023
scope Test_Galicia2023_Ascendant_Age_75_2023:
  definition result.accrual_date equals |2023-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2023-01-01| -- end: |2023-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,659.00

#[test]
declaration scope Test_Galicia2023_Disability_1_2023:
  output result scope Galicia_minimum_2023.GaliciaDisabilityAllowance2023
scope Test_Galicia2023_Disability_1_2023:
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,129.00
#[test]
declaration scope Test_Galicia2023_Disability_2_2023:
  output result scope Galicia_minimum_2023.GaliciaDisabilityAllowance2023
scope Test_Galicia2023_Disability_2_2023:
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,516.00
#[test]
declaration scope Test_Galicia2023_Disability_3_2023:
  output result scope Galicia_minimum_2023.GaliciaDisabilityAllowance2023
scope Test_Galicia2023_Disability_3_2023:
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,258.00
```
