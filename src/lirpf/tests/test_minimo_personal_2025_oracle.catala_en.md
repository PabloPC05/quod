# Test & Oracle ciego — mínimo personal estatal 2025

> Module Test_minimo_personal_2025_oracle
> Using Fiscal_types
> Using Minimo_personal_2025

```catala

#[test]
declaration scope Test_Taxpayer_Personal_Minimum_Age_Boundaries_Oracle_2025:
  taxpayer_64 scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
  taxpayer_65 scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
  taxpayer_74 scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
  taxpayer_75 scope Minimo_personal_2025.TaxpayerPersonalAllowance2025
  output all_cases_pass content boolean
scope Test_Taxpayer_Personal_Minimum_Age_Boundaries_Oracle_2025:
  definition taxpayer_64.taxpayer_birth_date equals |1961-12-31|
  definition taxpayer_64.accrual_date equals |2025-12-31|
  definition taxpayer_65.taxpayer_birth_date equals |1960-12-31|
  definition taxpayer_65.accrual_date equals |2025-12-31|
  definition taxpayer_74.taxpayer_birth_date equals |1951-12-31|
  definition taxpayer_74.accrual_date equals |2025-12-31|
  definition taxpayer_75.taxpayer_birth_date equals |1950-12-31|
  definition taxpayer_75.accrual_date equals |2025-12-31|
  definition all_cases_pass equals
    taxpayer_64.taxpayer_personal_allowance = $5550.00
    and taxpayer_65.taxpayer_personal_allowance = $6700.00
    and taxpayer_74.taxpayer_personal_allowance = $6700.00
    and taxpayer_75.taxpayer_personal_allowance = $8100.00
  assertion all_cases_pass

#[test]
declaration scope Test_Descendant_Order_YoungChild_And_Sharing_Oracle_2025:
  four_descendants scope Minimo_personal_2025.DescendantsAllowance2025
  two_taxpayers scope Minimo_personal_2025.DescendantsAllowance2025
  three_taxpayers scope Minimo_personal_2025.DescendantsAllowance2025
  output all_cases_pass content boolean
scope Test_Descendant_Order_YoungChild_And_Sharing_Oracle_2025:
  definition four_descendants.accrual_date equals |2025-12-31|
  definition four_descendants.descendants equals [
    Minimo_personal_2025.Descendant2025 {
      -- descendant_birth_date: |2024-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal_2025.Descendant2025 {
      -- descendant_birth_date: |2020-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal_2025.Descendant2025 {
      -- descendant_birth_date: |2019-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal_2025.Descendant2025 {
      -- descendant_birth_date: |2018-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition two_taxpayers.accrual_date equals |2025-12-31|
  definition two_taxpayers.descendants equals [
    Minimo_personal_2025.Descendant2025 {
      -- descendant_birth_date: |2024-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 2
    }
  ]
  definition three_taxpayers.accrual_date equals |2025-12-31|
  definition three_taxpayers.descendants equals [
    Minimo_personal_2025.Descendant2025 {
      -- descendant_birth_date: |2024-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 3
    }
  ]
  definition all_cases_pass equals
    four_descendants.descendants_allowance = $16400.00
    and two_taxpayers.descendants_allowance = $2600.00
    and three_taxpayers.descendants_allowance = $1733.33
  assertion all_cases_pass

#[test]
declaration scope Test_Contributor_Disability_Thresholds_Oracle_2025:
  no_disability scope Minimo_personal_2025.DisabilityAllowance2025
  disability_33 scope Minimo_personal_2025.DisabilityAllowance2025
  disability_65 scope Minimo_personal_2025.DisabilityAllowance2025
  disability_33_assistance scope Minimo_personal_2025.DisabilityAllowance2025
  disability_65_assistance scope Minimo_personal_2025.DisabilityAllowance2025
  output all_cases_pass content boolean
scope Test_Contributor_Disability_Thresholds_Oracle_2025:
  definition no_disability.period_start equals |2025-01-01|
  definition no_disability.accrual_date equals |2025-12-31|
  definition no_disability.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition no_disability.contributor_requires_assistance_or_reduced_mobility equals false
  definition no_disability.descendants equals []
  definition no_disability.ascendants equals []
  definition disability_33.period_start equals |2025-01-01|
  definition disability_33.accrual_date equals |2025-12-31|
  definition disability_33.contributor_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition disability_33.contributor_requires_assistance_or_reduced_mobility equals false
  definition disability_33.descendants equals []
  definition disability_33.ascendants equals []
  definition disability_65.period_start equals |2025-01-01|
  definition disability_65.accrual_date equals |2025-12-31|
  definition disability_65.contributor_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition disability_65.contributor_requires_assistance_or_reduced_mobility equals false
  definition disability_65.descendants equals []
  definition disability_65.ascendants equals []
  definition disability_33_assistance.period_start equals |2025-01-01|
  definition disability_33_assistance.accrual_date equals |2025-12-31|
  definition disability_33_assistance.contributor_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition disability_33_assistance.contributor_requires_assistance_or_reduced_mobility equals true
  definition disability_33_assistance.descendants equals []
  definition disability_33_assistance.ascendants equals []
  definition disability_65_assistance.period_start equals |2025-01-01|
  definition disability_65_assistance.accrual_date equals |2025-12-31|
  definition disability_65_assistance.contributor_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition disability_65_assistance.contributor_requires_assistance_or_reduced_mobility equals true
  definition disability_65_assistance.descendants equals []
  definition disability_65_assistance.ascendants equals []
  definition all_cases_pass equals
    no_disability.disability_allowance = $0.00
    and disability_33.disability_allowance = $3000.00
    and disability_65.disability_allowance = $12000.00
    and disability_33_assistance.disability_allowance = $6000.00
    and disability_65_assistance.disability_allowance = $12000.00
  assertion all_cases_pass

#[test]
declaration scope Test_Ascendant_Age_Boundaries_And_Sharing_Oracle_2025:
  age_64 scope Minimo_personal_2025.AscendantsAllowance2025
  age_65 scope Minimo_personal_2025.AscendantsAllowance2025
  age_74 scope Minimo_personal_2025.AscendantsAllowance2025
  age_75 scope Minimo_personal_2025.AscendantsAllowance2025
  shared_by_two scope Minimo_personal_2025.AscendantsAllowance2025
  shared_by_three scope Minimo_personal_2025.AscendantsAllowance2025
  output all_cases_pass content boolean
scope Test_Ascendant_Age_Boundaries_And_Sharing_Oracle_2025:
  definition age_64.period_start equals |2025-01-01|
  definition age_64.accrual_date equals |2025-12-31|
  definition age_64.ascendants equals [
    Minimo_personal_2025.Ascendant2025 {
      -- ascendant_birth_date: |1961-12-31|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition age_65.period_start equals |2025-01-01|
  definition age_65.accrual_date equals |2025-12-31|
  definition age_65.ascendants equals [
    Minimo_personal_2025.Ascendant2025 {
      -- ascendant_birth_date: |1960-12-31|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition age_74.period_start equals |2025-01-01|
  definition age_74.accrual_date equals |2025-12-31|
  definition age_74.ascendants equals [
    Minimo_personal_2025.Ascendant2025 {
      -- ascendant_birth_date: |1951-12-31|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition age_75.period_start equals |2025-01-01|
  definition age_75.accrual_date equals |2025-12-31|
  definition age_75.ascendants equals [
    Minimo_personal_2025.Ascendant2025 {
      -- ascendant_birth_date: |1950-12-31|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition shared_by_two.period_start equals |2025-01-01|
  definition shared_by_two.accrual_date equals |2025-12-31|
  definition shared_by_two.ascendants equals [
    Minimo_personal_2025.Ascendant2025 {
      -- ascendant_birth_date: |1950-12-31|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 2
    }
  ]
  definition shared_by_three.period_start equals |2025-01-01|
  definition shared_by_three.accrual_date equals |2025-12-31|
  definition shared_by_three.ascendants equals [
    Minimo_personal_2025.Ascendant2025 {
      -- ascendant_birth_date: |1950-12-31|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 3
    }
  ]
  definition all_cases_pass equals
    age_64.ascendants_allowance = $0.00
    and age_65.ascendants_allowance = $1150.00
    and age_74.ascendants_allowance = $1150.00
    and age_75.ascendants_allowance = $2550.00
    and shared_by_two.ascendants_allowance = $1275.00
    and shared_by_three.ascendants_allowance = $850.00
  assertion all_cases_pass


#[test]
declaration scope Test_Relative_Disability_Thresholds_Oracle_2025:
  desc_33 scope Minimo_personal_2025.DisabilityAllowance2025
  desc_65 scope Minimo_personal_2025.DisabilityAllowance2025
  desc_assistance scope Minimo_personal_2025.DisabilityAllowance2025
  asc_33 scope Minimo_personal_2025.DisabilityAllowance2025
  asc_65 scope Minimo_personal_2025.DisabilityAllowance2025
  asc_assistance scope Minimo_personal_2025.DisabilityAllowance2025
  output all_cases_pass content boolean
scope Test_Relative_Disability_Thresholds_Oracle_2025:
  definition desc_33.period_start equals |2025-01-01|
  definition desc_33.accrual_date equals |2025-12-31|
  definition desc_33.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition desc_33.contributor_requires_assistance_or_reduced_mobility equals false
  definition desc_33.descendants equals [
    Minimo_personal_2025.Descendant2025 {
      -- descendant_birth_date: |2020-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.Between33And65
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition desc_33.ascendants equals []
  definition desc_65.period_start equals |2025-01-01|
  definition desc_65.accrual_date equals |2025-12-31|
  definition desc_65.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition desc_65.contributor_requires_assistance_or_reduced_mobility equals false
  definition desc_65.descendants equals [
    Minimo_personal_2025.Descendant2025 {
      -- descendant_birth_date: |2020-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.AtLeast65
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition desc_65.ascendants equals []
  definition desc_assistance.period_start equals |2025-01-01|
  definition desc_assistance.accrual_date equals |2025-12-31|
  definition desc_assistance.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition desc_assistance.contributor_requires_assistance_or_reduced_mobility equals false
  definition desc_assistance.descendants equals [
    Minimo_personal_2025.Descendant2025 {
      -- descendant_birth_date: |2020-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.Between33And65
      -- requires_assistance_or_reduced_mobility: true
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition desc_assistance.ascendants equals []
  definition asc_33.period_start equals |2025-01-01|
  definition asc_33.accrual_date equals |2025-12-31|
  definition asc_33.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition asc_33.contributor_requires_assistance_or_reduced_mobility equals false
  definition asc_33.descendants equals []
  definition asc_33.ascendants equals [
    Minimo_personal_2025.Ascendant2025 {
      -- ascendant_birth_date: |1950-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.Between33And65
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition asc_65.period_start equals |2025-01-01|
  definition asc_65.accrual_date equals |2025-12-31|
  definition asc_65.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition asc_65.contributor_requires_assistance_or_reduced_mobility equals false
  definition asc_65.descendants equals []
  definition asc_65.ascendants equals [
    Minimo_personal_2025.Ascendant2025 {
      -- ascendant_birth_date: |1950-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.AtLeast65
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition asc_assistance.period_start equals |2025-01-01|
  definition asc_assistance.accrual_date equals |2025-12-31|
  definition asc_assistance.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition asc_assistance.contributor_requires_assistance_or_reduced_mobility equals false
  definition asc_assistance.descendants equals []
  definition asc_assistance.ascendants equals [
    Minimo_personal_2025.Ascendant2025 {
      -- ascendant_birth_date: |1950-06-01|
      -- disability_level: Fiscal_types.DisabilityLevel.Between33And65
      -- requires_assistance_or_reduced_mobility: true
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }
  ]
  definition all_cases_pass equals
    desc_33.descendants_disability_allowance = $3000.00
    and desc_65.descendants_disability_allowance = $12000.00
    and desc_assistance.descendants_disability_allowance = $6000.00
    and asc_33.ascendants_disability_allowance = $3000.00
    and asc_65.ascendants_disability_allowance = $12000.00
    and asc_assistance.ascendants_disability_allowance = $6000.00
  assertion all_cases_pass
```
