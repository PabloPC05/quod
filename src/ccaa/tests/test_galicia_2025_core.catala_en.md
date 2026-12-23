> Using Galicia_scale_2025
> Using Galicia_minimum_2025
> Using Minimo_personal
> Using Fiscal_types
> Using Galicia_tax_liability_2025

# IR25-GA-01 — Galicia 2025

Cobertura de fronteras por umbral `u` (`$0`, `u - $0.01`, `u`, `u + $0.01`, p. ej. `$12,985.34`, `$12,985.35`, `$12,985.36`, `$60,000.00`, `$60,000.01`) y mínimos personales/familiares junto con su Oracle ciego independiente.

## Casos Renta WEB Open 2025

```catala
#[test]
declaration scope Test_Galicia2025_RWO_30000:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_RWO_30000:
  definition result.general_taxable_base equals $26,050.00
  definition result.minimum_in_general_base equals $5,789.00
  assertion result.regional_general_gross_tax = $2,331.60

#[test]
declaration scope Test_Galicia2025_RWO_16000:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_RWO_16000:
  definition result.general_taxable_base equals $5,847.00
  definition result.minimum_in_general_base equals $5,789.00
  assertion result.regional_general_gross_tax = $5.22
```

## Mínimo del contribuyente

```catala
#[test]
declaration scope Test_Galicia2025_Minimum_Age_64:
  output result scope Galicia_minimum_2025.GaliciaTaxpayerAllowance2025
scope Test_Galicia2025_Minimum_Age_64:
  definition result.taxpayer_birth_date equals |1961-01-02|
  definition result.accrual_date equals |2025-01-01|
  assertion result.regional_taxpayer_personal_allowance = $5,789.00

#[test]
declaration scope Test_Galicia2025_Minimum_Age_65:
  output result scope Galicia_minimum_2025.GaliciaTaxpayerAllowance2025
scope Test_Galicia2025_Minimum_Age_65:
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2025-01-01|
  assertion result.regional_taxpayer_personal_allowance = $6,988.00

#[test]
declaration scope Test_Galicia2025_Minimum_Age_75:
  output result scope Galicia_minimum_2025.GaliciaTaxpayerAllowance2025
scope Test_Galicia2025_Minimum_Age_75:
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2025-01-01|
  assertion result.regional_taxpayer_personal_allowance = $8,448.00
```

## Fronteras de los umbrales de la escala autonómica

```catala

#[test]
declaration scope Test_Galicia2025_Bracket_1_En:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_1_En:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Galicia2025_Bracket_1_Sobre:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_1_Sobre:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Galicia2025_Bracket_2_Bajo:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_2_Bajo:
  definition result.general_taxable_base equals $12,985.34
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_Galicia2025_Bracket_2_En:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_2_En:
  definition result.general_taxable_base equals $12,985.35
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_Galicia2025_Bracket_2_Sobre:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_2_Sobre:
  definition result.general_taxable_base equals $12,985.36
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_Galicia2025_Bracket_3_Bajo:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_3_Bajo:
  definition result.general_taxable_base equals $21,068.59
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_Galicia2025_Bracket_3_En:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_3_En:
  definition result.general_taxable_base equals $21,068.60
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_Galicia2025_Bracket_3_Sobre:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_3_Sobre:
  definition result.general_taxable_base equals $21,068.61
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_Galicia2025_Bracket_4_Bajo:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_4_Bajo:
  definition result.general_taxable_base equals $35,199.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_Galicia2025_Bracket_4_En:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_4_En:
  definition result.general_taxable_base equals $35,200.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_Galicia2025_Bracket_4_Sobre:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_4_Sobre:
  definition result.general_taxable_base equals $35,200.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_Galicia2025_Bracket_5_Bajo:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_5_Bajo:
  definition result.general_taxable_base equals $59,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16

#[test]
declaration scope Test_Galicia2025_Bracket_5_En:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_5_En:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16

#[test]
declaration scope Test_Galicia2025_Bracket_5_Sobre:
  output result scope Galicia_scale_2025.GaliciaGeneralScale2025
scope Test_Galicia2025_Bracket_5_Sobre:
  definition result.general_taxable_base equals $60,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,779.16

```

## Ahorro 2025 y remanente del mínimo

```catala
#[test]
declaration scope Test_Galicia2025_Savings_300000:
  output result scope Galicia_tax_liability_2025.GaliciaTaxLiability2025
scope Test_Galicia2025_Savings_300000:
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $300,000
  definition result.regional_personal_and_family_allowance equals $0
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Galicia2025_Savings_300000_01:
  output result scope Galicia_tax_liability_2025.GaliciaTaxLiability2025
scope Test_Galicia2025_Savings_300000_01:
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_personal_and_family_allowance equals $0
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Galicia2025_Minimum_Remains_For_Savings:
  output result scope Galicia_tax_liability_2025.GaliciaTaxLiability2025
scope Test_Galicia2025_Minimum_Remains_For_Savings:
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $10,000
  definition result.regional_personal_and_family_allowance equals $10,000
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals []
  assertion result.minimum_in_general_base = $0
  assertion result.minimum_in_savings_base = $10,000
  assertion result.regional_savings_gross_tax = $0

#[test]
declaration scope Test_Galicia2025_Regional_Deduction_Negative_Item_Does_Not_Offset_Positive:
  output result scope Galicia_tax_liability_2025.GaliciaTaxLiability2025
scope Test_Galicia2025_Regional_Deduction_Negative_Item_Does_Not_Offset_Positive:
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $6,000
  definition result.regional_personal_and_family_allowance equals $0
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals [-$500.00; $200.00]
  assertion result.regional_net_tax_liability = $370.00

#[test]
declaration scope Test_Galicia2025_Regional_Negative_Deduction_Is_Zero:
  output result scope Galicia_tax_liability_2025.GaliciaTaxLiability2025
scope Test_Galicia2025_Regional_Negative_Deduction_Is_Zero:
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $6,000
  definition result.regional_personal_and_family_allowance equals $0
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals [-$500.00]
  assertion result.regional_net_tax_liability = $570.00
```

## Mínimo por descendientes: ordinales y menor de tres años

```catala
#[test]
declaration scope Test_Galicia2025_Descendants_1:
  output result scope Galicia_minimum_2025.GaliciaDescendantsAllowance2025
scope Test_Galicia2025_Descendants_1:
  definition result.accrual_date equals |2025-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503.00

#[test]
declaration scope Test_Galicia2025_Descendants_2:
  output result scope Galicia_minimum_2025.GaliciaDescendantsAllowance2025
scope Test_Galicia2025_Descendants_2:
  definition result.accrual_date equals |2025-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,319.00

#[test]
declaration scope Test_Galicia2025_Descendants_3:
  output result scope Galicia_minimum_2025.GaliciaDescendantsAllowance2025
scope Test_Galicia2025_Descendants_3:
  definition result.accrual_date equals |2025-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,491.00

#[test]
declaration scope Test_Galicia2025_Descendants_4:
  output result scope Galicia_minimum_2025.GaliciaDescendantsAllowance2025
scope Test_Galicia2025_Descendants_4:
  definition result.accrual_date equals |2025-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
     Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,185.00

#[test]
declaration scope Test_Galicia2025_Descendant_Under_Three:
  output result scope Galicia_minimum_2025.GaliciaDescendantsAllowance2025
scope Test_Galicia2025_Descendant_Under_Three:
  definition result.accrual_date equals |2025-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2024-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,423.00
```

## Ascendientes y discapacidad

```catala
#[test]
declaration scope Test_Galicia2025_Ascendant_1:
  output result scope Galicia_minimum_2025.GaliciaAscendantsAllowance2025
scope Test_Galicia2025_Ascendant_1:
  definition result.accrual_date equals |2025-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1955-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,199.00

#[test]
declaration scope Test_Galicia2025_Ascendant_2:
  output result scope Galicia_minimum_2025.GaliciaAscendantsAllowance2025
scope Test_Galicia2025_Ascendant_2:
  definition result.accrual_date equals |2025-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1949-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,659.00

#[test]
declaration scope Test_Galicia2025_Disability_1:
  output result scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
scope Test_Galicia2025_Disability_1:
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,129.00

#[test]
declaration scope Test_Galicia2025_Disability_2:
  output result scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
scope Test_Galicia2025_Disability_2:
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,516.00

#[test]
declaration scope Test_Galicia2025_Disability_3:
  output result scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
scope Test_Galicia2025_Disability_3:
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,258.00
```
