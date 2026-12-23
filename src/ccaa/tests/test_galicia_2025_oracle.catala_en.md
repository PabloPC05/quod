# Test & Oracle ciego — mínimos y escala de Galicia 2025

> Module Test_galicia_2025_oracle
> Using Fiscal_types
> Using Minimo_personal
> Using Galicia_scale_2025
> Using Galicia_minimum_2025

```catala
#[test]
declaration scope Test_Galicia_Taxpayer_Minimum_Age_Boundaries_Oracle_2025:
  taxpayer_64 scope Galicia_minimum_2025.GaliciaTaxpayerAllowance2025
  taxpayer_65 scope Galicia_minimum_2025.GaliciaTaxpayerAllowance2025
  taxpayer_74 scope Galicia_minimum_2025.GaliciaTaxpayerAllowance2025
  taxpayer_75 scope Galicia_minimum_2025.GaliciaTaxpayerAllowance2025
  output all_cases_pass content boolean
scope Test_Galicia_Taxpayer_Minimum_Age_Boundaries_Oracle_2025:
  definition taxpayer_64.taxpayer_birth_date equals |1961-12-31|
  definition taxpayer_64.accrual_date equals |2025-12-31|
  definition taxpayer_65.taxpayer_birth_date equals |1960-12-31|
  definition taxpayer_65.accrual_date equals |2025-12-31|
  definition taxpayer_74.taxpayer_birth_date equals |1951-12-31|
  definition taxpayer_74.accrual_date equals |2025-12-31|
  definition taxpayer_75.taxpayer_birth_date equals |1950-12-31|
  definition taxpayer_75.accrual_date equals |2025-12-31|
  definition all_cases_pass equals
    taxpayer_64.regional_taxpayer_personal_allowance = $5789.00
    and taxpayer_65.regional_taxpayer_personal_allowance = $6988.00
    and taxpayer_74.regional_taxpayer_personal_allowance = $6988.00
    and taxpayer_75.regional_taxpayer_personal_allowance = $8448.00
  assertion all_cases_pass

#[test]
declaration scope Test_Galicia_Scale_Bracket_Edges_Oracle_2025:
  zero scope Galicia_scale_2025.GaliciaGeneralScale2025
  b1_below scope Galicia_scale_2025.GaliciaGeneralScale2025
  b1_at scope Galicia_scale_2025.GaliciaGeneralScale2025
  b1_above scope Galicia_scale_2025.GaliciaGeneralScale2025
  b2_below scope Galicia_scale_2025.GaliciaGeneralScale2025
  b2_at scope Galicia_scale_2025.GaliciaGeneralScale2025
  b2_above scope Galicia_scale_2025.GaliciaGeneralScale2025
  b3_below scope Galicia_scale_2025.GaliciaGeneralScale2025
  b3_at scope Galicia_scale_2025.GaliciaGeneralScale2025
  b3_above scope Galicia_scale_2025.GaliciaGeneralScale2025
  b4_below scope Galicia_scale_2025.GaliciaGeneralScale2025
  b4_at scope Galicia_scale_2025.GaliciaGeneralScale2025
  b4_above scope Galicia_scale_2025.GaliciaGeneralScale2025
  output all_cases_pass content boolean
scope Test_Galicia_Scale_Bracket_Edges_Oracle_2025:
  definition zero.general_taxable_base equals $0.00
  definition zero.minimum_in_general_base equals $0.00
  definition b1_below.general_taxable_base equals $12985.34
  definition b1_below.minimum_in_general_base equals $0.00
  definition b1_at.general_taxable_base equals $12985.35
  definition b1_at.minimum_in_general_base equals $0.00
  definition b1_above.general_taxable_base equals $12985.36
  definition b1_above.minimum_in_general_base equals $0.00
  definition b2_below.general_taxable_base equals $21068.59
  definition b2_below.minimum_in_general_base equals $0.00
  definition b2_at.general_taxable_base equals $21068.60
  definition b2_at.minimum_in_general_base equals $0.00
  definition b2_above.general_taxable_base equals $21068.61
  definition b2_above.minimum_in_general_base equals $0.00
  definition b3_below.general_taxable_base equals $35199.99
  definition b3_below.minimum_in_general_base equals $0.00
  definition b3_at.general_taxable_base equals $35200.00
  definition b3_at.minimum_in_general_base equals $0.00
  definition b3_above.general_taxable_base equals $35200.01
  definition b3_above.minimum_in_general_base equals $0.00
  definition b4_below.general_taxable_base equals $59999.99
  definition b4_below.minimum_in_general_base equals $0.00
  definition b4_at.general_taxable_base equals $60000.00
  definition b4_at.minimum_in_general_base equals $0.00
  definition b4_above.general_taxable_base equals $60000.01
  definition b4_above.minimum_in_general_base equals $0.00
  definition all_cases_pass equals
    zero.regional_general_gross_tax = $0.00
    and b1_below.regional_general_gross_tax = $1168.68
    and b1_at.regional_general_gross_tax = $1168.68
    and b1_above.regional_general_gross_tax = $1168.68
    and b2_below.regional_general_gross_tax = $2110.38
    and b2_at.regional_general_gross_tax = $2110.38
    and b2_above.regional_general_gross_tax = $2110.38
    and b3_below.regional_general_gross_tax = $4215.96
    and b3_at.regional_general_gross_tax = $4215.96
    and b3_above.regional_general_gross_tax = $4215.96
    and b4_below.regional_general_gross_tax = $8779.16
    and b4_at.regional_general_gross_tax = $8779.16
    and b4_above.regional_general_gross_tax = $8779.16
  assertion all_cases_pass


#[test]
declaration scope Test_Galicia_Renta_Web_Open_2025_Oracle_2025:
  rwo_30000 scope Galicia_scale_2025.GaliciaGeneralScale2025
  rwo_16000 scope Galicia_scale_2025.GaliciaGeneralScale2025
  output all_cases_pass content boolean
scope Test_Galicia_Renta_Web_Open_2025_Oracle_2025:
  # RWO: 0505 es la base liquidable general; 0520 es el mínimo autonómico.
  definition rwo_30000.general_taxable_base equals $26050.00
  definition rwo_30000.minimum_in_general_base equals $5789.00
  definition rwo_16000.general_taxable_base equals $5847.00
  definition rwo_16000.minimum_in_general_base equals $5789.00
  definition all_cases_pass equals
    rwo_30000.regional_general_gross_tax = $2331.60
    and rwo_16000.regional_general_gross_tax = $5.22
  assertion all_cases_pass


#[test]
declaration scope Test_Galicia_Disability_Minimum_Thresholds_Oracle_2025:
  no_disability scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
  disability_33 scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
  disability_65 scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
  disability_33_assistance scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
  output all_cases_pass content boolean
scope Test_Galicia_Disability_Minimum_Thresholds_Oracle_2025:
  definition no_disability.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition no_disability.contributor_requires_assistance_or_reduced_mobility equals false
  definition no_disability.allowance_generating_descendants equals []
  definition no_disability.allowance_generating_ascendants equals []
  definition disability_33.contributor_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition disability_33.contributor_requires_assistance_or_reduced_mobility equals false
  definition disability_33.allowance_generating_descendants equals []
  definition disability_33.allowance_generating_ascendants equals []
  definition disability_65.contributor_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition disability_65.contributor_requires_assistance_or_reduced_mobility equals false
  definition disability_65.allowance_generating_descendants equals []
  definition disability_65.allowance_generating_ascendants equals []
  definition disability_33_assistance.contributor_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition disability_33_assistance.contributor_requires_assistance_or_reduced_mobility equals true
  definition disability_33_assistance.allowance_generating_descendants equals []
  definition disability_33_assistance.allowance_generating_ascendants equals []
  definition all_cases_pass equals
    no_disability.regional_disability_allowance = $0.00
    and disability_33.regional_disability_allowance = $3129.00
    and disability_65.regional_disability_allowance = $12516.00
    and disability_33_assistance.regional_disability_allowance = $6258.00
  assertion all_cases_pass

#[test]
declaration scope Test_Galicia_Descendant_Ranks_And_YoungChild_Oracle_2025:
  regional_descendants scope Galicia_minimum_2025.GaliciaDescendantsAllowance2025
  output expected_result content boolean
scope Test_Galicia_Descendant_Ranks_And_YoungChild_Oracle_2025:
  definition regional_descendants.accrual_date equals |2025-12-31|
  definition regional_descendants.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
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
    Minimo_personal.Descendant {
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
    Minimo_personal.Descendant {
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
    Minimo_personal.Descendant {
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
  definition expected_result equals regional_descendants.regional_descendants_allowance = $17105.00
  assertion expected_result

#[test]
declaration scope Test_Galicia_Ascendant_Age_Boundaries_Oracle_2025:
  regional_ascendants scope Galicia_minimum_2025.GaliciaAscendantsAllowance2025
  output expected_result content boolean
scope Test_Galicia_Ascendant_Age_Boundaries_Oracle_2025:
  definition regional_ascendants.accrual_date equals |2025-12-31|
  definition regional_ascendants.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1960-12-31|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1951-12-31|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1950-12-31|
      -- disability_level: Fiscal_types.DisabilityLevel.None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0.00
      -- files_declaration: false
      -- declaration_income: $0.00
      -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2025-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1945-12-31|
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
  definition expected_result equals regional_ascendants.regional_ascendants_allowance = $7716.00
  assertion expected_result

#[test]
declaration scope Test_Galicia_Relative_Disability_Thresholds_Oracle_2025:
  desc_33 scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
  desc_65 scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
  desc_assistance scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
  asc_33 scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
  asc_65 scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
  asc_assistance scope Galicia_minimum_2025.GaliciaDisabilityAllowance2025
  output all_cases_pass content boolean
scope Test_Galicia_Relative_Disability_Thresholds_Oracle_2025:
  definition desc_33.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition desc_33.contributor_requires_assistance_or_reduced_mobility equals false
  definition desc_33.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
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
  definition desc_33.allowance_generating_ascendants equals []
  definition desc_65.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition desc_65.contributor_requires_assistance_or_reduced_mobility equals false
  definition desc_65.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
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
  definition desc_65.allowance_generating_ascendants equals []
  definition desc_assistance.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition desc_assistance.contributor_requires_assistance_or_reduced_mobility equals false
  definition desc_assistance.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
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
  definition desc_assistance.allowance_generating_ascendants equals []
  definition asc_33.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition asc_33.contributor_requires_assistance_or_reduced_mobility equals false
  definition asc_33.allowance_generating_descendants equals []
  definition asc_33.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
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
  definition asc_65.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition asc_65.contributor_requires_assistance_or_reduced_mobility equals false
  definition asc_65.allowance_generating_descendants equals []
  definition asc_65.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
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
  definition asc_assistance.contributor_disability_level equals Fiscal_types.DisabilityLevel.None
  definition asc_assistance.contributor_requires_assistance_or_reduced_mobility equals false
  definition asc_assistance.allowance_generating_descendants equals []
  definition asc_assistance.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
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
    desc_33.regional_descendants_disability_allowance = $3129.00
    and desc_65.regional_descendants_disability_allowance = $12516.00
    and desc_assistance.regional_descendants_disability_allowance = $6258.00
    and asc_33.regional_ascendants_disability_allowance = $3129.00
    and asc_65.regional_ascendants_disability_allowance = $12516.00
    and asc_assistance.regional_ascendants_disability_allowance = $6258.00
  assertion all_cases_pass
```
