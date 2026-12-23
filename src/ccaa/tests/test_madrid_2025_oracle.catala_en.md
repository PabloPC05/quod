# Test & Oracle ciego — mínimos y escala de Madrid 2025

> Module Test_madrid_2025_oracle
> Using Fiscal_types
> Using Minimo_personal
> Using Madrid_scale_2025
> Using Madrid_minimum_2025

```catala
#[test]
declaration scope Test_Madrid_Taxpayer_Minimum_Age_Boundaries_Oracle_2025:
  taxpayer_64 scope Madrid_minimum_2025.MadridTaxpayerPersonalAllowance2025
  taxpayer_65 scope Madrid_minimum_2025.MadridTaxpayerPersonalAllowance2025
  taxpayer_74 scope Madrid_minimum_2025.MadridTaxpayerPersonalAllowance2025
  taxpayer_75 scope Madrid_minimum_2025.MadridTaxpayerPersonalAllowance2025
  output all_cases_pass content boolean
scope Test_Madrid_Taxpayer_Minimum_Age_Boundaries_Oracle_2025:
  definition taxpayer_64.taxpayer_birth_date equals |1961-12-31|
  definition taxpayer_64.accrual_date equals |2025-12-31|
  definition taxpayer_65.taxpayer_birth_date equals |1960-12-31|
  definition taxpayer_65.accrual_date equals |2025-12-31|
  definition taxpayer_74.taxpayer_birth_date equals |1951-12-31|
  definition taxpayer_74.accrual_date equals |2025-12-31|
  definition taxpayer_75.taxpayer_birth_date equals |1950-12-31|
  definition taxpayer_75.accrual_date equals |2025-12-31|
  definition all_cases_pass equals
    taxpayer_64.regional_taxpayer_personal_allowance = $5956.65
    and taxpayer_65.regional_taxpayer_personal_allowance = $7190.91
    and taxpayer_74.regional_taxpayer_personal_allowance = $7190.91
    and taxpayer_75.regional_taxpayer_personal_allowance = $8693.49
  assertion all_cases_pass

#[test]
declaration scope Test_Madrid_Scale_Bracket_Edges_Oracle_2025:
  zero scope Madrid_scale_2025.MadridGeneralScale2025
  b1_below scope Madrid_scale_2025.MadridGeneralScale2025
  b1_at scope Madrid_scale_2025.MadridGeneralScale2025
  b1_above scope Madrid_scale_2025.MadridGeneralScale2025
  b2_below scope Madrid_scale_2025.MadridGeneralScale2025
  b2_at scope Madrid_scale_2025.MadridGeneralScale2025
  b2_above scope Madrid_scale_2025.MadridGeneralScale2025
  b3_below scope Madrid_scale_2025.MadridGeneralScale2025
  b3_at scope Madrid_scale_2025.MadridGeneralScale2025
  b3_above scope Madrid_scale_2025.MadridGeneralScale2025
  b4_below scope Madrid_scale_2025.MadridGeneralScale2025
  b4_at scope Madrid_scale_2025.MadridGeneralScale2025
  b4_above scope Madrid_scale_2025.MadridGeneralScale2025
  output all_cases_pass content boolean
scope Test_Madrid_Scale_Bracket_Edges_Oracle_2025:
  definition zero.general_taxable_base equals $0.00
  definition zero.minimum_in_general_base equals $0.00
  definition b1_below.general_taxable_base equals $13362.21
  definition b1_below.minimum_in_general_base equals $0.00
  definition b1_at.general_taxable_base equals $13362.22
  definition b1_at.minimum_in_general_base equals $0.00
  definition b1_above.general_taxable_base equals $13362.23
  definition b1_above.minimum_in_general_base equals $0.00
  definition b2_below.general_taxable_base equals $19004.62
  definition b2_below.minimum_in_general_base equals $0.00
  definition b2_at.general_taxable_base equals $19004.63
  definition b2_at.minimum_in_general_base equals $0.00
  definition b2_above.general_taxable_base equals $19004.64
  definition b2_above.minimum_in_general_base equals $0.00
  definition b3_below.general_taxable_base equals $35425.67
  definition b3_below.minimum_in_general_base equals $0.00
  definition b3_at.general_taxable_base equals $35425.68
  definition b3_at.minimum_in_general_base equals $0.00
  definition b3_above.general_taxable_base equals $35425.69
  definition b3_above.minimum_in_general_base equals $0.00
  definition b4_below.general_taxable_base equals $57320.39
  definition b4_below.minimum_in_general_base equals $0.00
  definition b4_at.general_taxable_base equals $57320.40
  definition b4_at.minimum_in_general_base equals $0.00
  definition b4_above.general_taxable_base equals $57320.41
  definition b4_above.minimum_in_general_base equals $0.00
  definition all_cases_pass equals
    zero.regional_general_gross_tax = $0.00
    and b1_below.regional_general_gross_tax = $1135.79
    and b1_at.regional_general_gross_tax = $1135.79
    and b1_above.regional_general_gross_tax = $1135.79
    and b2_below.regional_general_gross_tax = $1739.53
    and b2_at.regional_general_gross_tax = $1739.53
    and b2_above.regional_general_gross_tax = $1739.53
    and b3_below.regional_general_gross_tax = $3841.42
    and b3_at.regional_general_gross_tax = $3841.42
    and b3_above.regional_general_gross_tax = $3841.42
    and b4_below.regional_general_gross_tax = $7651.10
    and b4_at.regional_general_gross_tax = $7651.10
    and b4_above.regional_general_gross_tax = $7651.10
  assertion all_cases_pass


#[test]
declaration scope Test_Madrid_Renta_Web_Open_2025_Oracle_2025:
  rwo_30000 scope Madrid_scale_2025.MadridGeneralScale2025
  rwo_65000 scope Madrid_scale_2025.MadridGeneralScale2025
  rwo_16000 scope Madrid_scale_2025.MadridGeneralScale2025
  rwo_160001 scope Madrid_scale_2025.MadridGeneralScale2025
  rwo_30000_no_ss scope Madrid_scale_2025.MadridGeneralScale2025
  rwo_80000_individual scope Madrid_scale_2025.MadridGeneralScale2025
  rwo_80000_joint scope Madrid_scale_2025.MadridGeneralScale2025
  rwo_50000_individual scope Madrid_scale_2025.MadridGeneralScale2025
  rwo_50000_joint scope Madrid_scale_2025.MadridGeneralScale2025
  output all_cases_pass content boolean
scope Test_Madrid_Renta_Web_Open_2025_Oracle_2025:
  # 0505 es la base liquidable general; 0520 es el mínimo autonómico, acotado a 0505.
  definition rwo_30000.general_taxable_base equals $26050.00
  definition rwo_30000.minimum_in_general_base equals $5956.65
  definition rwo_65000.general_taxable_base equals $58775.00
  definition rwo_65000.minimum_in_general_base equals $5956.65
  definition rwo_16000.general_taxable_base equals $5847.00
  definition rwo_16000.minimum_in_general_base equals $5847.00
  definition rwo_160001.general_taxable_base equals $5847.03
  definition rwo_160001.minimum_in_general_base equals $5847.03
  definition rwo_30000_no_ss.general_taxable_base equals $28000.00
  definition rwo_30000_no_ss.minimum_in_general_base equals $5956.65
  definition rwo_80000_individual.general_taxable_base equals $73775.00
  definition rwo_80000_individual.minimum_in_general_base equals $5956.65
  definition rwo_80000_joint.general_taxable_base equals $70375.00
  definition rwo_80000_joint.minimum_in_general_base equals $5956.65
  definition rwo_50000_individual.general_taxable_base equals $43775.00
  definition rwo_50000_individual.minimum_in_general_base equals $5956.65
  definition rwo_50000_joint.general_taxable_base equals $86150.00
  definition rwo_50000_joint.minimum_in_general_base equals $5956.65
  definition all_cases_pass equals
    rwo_30000.regional_general_gross_tax = $2135.02
    and rwo_65000.regional_general_gross_tax = $7442.97
    and rwo_16000.regional_general_gross_tax = $0.00
    and rwo_160001.regional_general_gross_tax = $0.00
    and rwo_30000_no_ss.regional_general_gross_tax = $2384.62
    and rwo_80000_individual.regional_general_gross_tax = $10517.97
    and rwo_80000_joint.regional_general_gross_tax = $9820.97
    and rwo_50000_individual.regional_general_gross_tax = $4787.88
    and rwo_50000_joint.regional_general_gross_tax = $13054.85
  assertion all_cases_pass


#[test]
declaration scope Test_Madrid_Disability_Minimum_Thresholds_Oracle_2025:
  no_disability scope Madrid_minimum_2025.MadridDisabilityAllowance2025
  disability_33 scope Madrid_minimum_2025.MadridDisabilityAllowance2025
  disability_65 scope Madrid_minimum_2025.MadridDisabilityAllowance2025
  disability_33_assistance scope Madrid_minimum_2025.MadridDisabilityAllowance2025
  output all_cases_pass content boolean
scope Test_Madrid_Disability_Minimum_Thresholds_Oracle_2025:
  definition no_disability.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition no_disability.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition no_disability.allowance_generating_descendants equals []
  definition no_disability.allowance_generating_ascendants equals []
  definition disability_33.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition disability_33.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition disability_33.allowance_generating_descendants equals []
  definition disability_33.allowance_generating_ascendants equals []
  definition disability_65.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition disability_65.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition disability_65.allowance_generating_descendants equals []
  definition disability_65.allowance_generating_ascendants equals []
  definition disability_33_assistance.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition disability_33_assistance.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition disability_33_assistance.allowance_generating_descendants equals []
  definition disability_33_assistance.allowance_generating_ascendants equals []
  definition all_cases_pass equals
    no_disability.regional_disability_allowance = $0.00
    and disability_33.regional_disability_allowance = $3219.81
    and disability_65.regional_disability_allowance = $12879.25
    and disability_33_assistance.regional_disability_allowance = $6439.62
  assertion all_cases_pass

#[test]
declaration scope Test_Madrid_Descendant_Ranks_And_YoungChild_Oracle_2025:
  regional_descendants scope Madrid_minimum_2025.MadridDescendantsAllowance2025
  output expected_result content boolean
scope Test_Madrid_Descendant_Ranks_And_YoungChild_Oracle_2025:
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
  definition expected_result equals regional_descendants.regional_descendants_allowance = $17828.84
  assertion expected_result

#[test]
declaration scope Test_Madrid_Ascendant_Age_Boundaries_Oracle_2025:
  regional_ascendants scope Madrid_minimum_2025.MadridAscendantsAllowance2025
  output expected_result content boolean
scope Test_Madrid_Ascendant_Age_Boundaries_Oracle_2025:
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
  definition expected_result equals regional_ascendants.regional_ascendants_allowance = $7942.20
  assertion expected_result

#[test]
declaration scope Test_Madrid_Relative_Disability_Thresholds_Oracle_2025:
  desc_33 scope Madrid_minimum_2025.MadridDisabilityAllowance2025
  desc_65 scope Madrid_minimum_2025.MadridDisabilityAllowance2025
  desc_assistance scope Madrid_minimum_2025.MadridDisabilityAllowance2025
  asc_33 scope Madrid_minimum_2025.MadridDisabilityAllowance2025
  asc_65 scope Madrid_minimum_2025.MadridDisabilityAllowance2025
  asc_assistance scope Madrid_minimum_2025.MadridDisabilityAllowance2025
  output all_cases_pass content boolean
scope Test_Madrid_Relative_Disability_Thresholds_Oracle_2025:
  definition desc_33.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition desc_33.taxpayer_requires_assistance_or_reduced_mobility equals false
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
  definition desc_65.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition desc_65.taxpayer_requires_assistance_or_reduced_mobility equals false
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
  definition desc_assistance.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition desc_assistance.taxpayer_requires_assistance_or_reduced_mobility equals false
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
  definition asc_33.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition asc_33.taxpayer_requires_assistance_or_reduced_mobility equals false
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
  definition asc_65.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition asc_65.taxpayer_requires_assistance_or_reduced_mobility equals false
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
  definition asc_assistance.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition asc_assistance.taxpayer_requires_assistance_or_reduced_mobility equals false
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
    desc_33.regional_disability_allowance = $3219.81
    and desc_65.regional_disability_allowance = $12879.25
    and desc_assistance.regional_disability_allowance = $6439.62
    and asc_33.regional_disability_allowance = $3219.81
    and asc_65.regional_disability_allowance = $12879.25
    and asc_assistance.regional_disability_allowance = $6439.62
  assertion all_cases_pass
```
