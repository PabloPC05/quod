> Using Galicia_scale_2022
> Using Galicia_minimum_2022
> Using Minimo_personal
> Using Fiscal_types

# IRPF autonómico 2022 — Galicia

## Fronteras de cada tramo: 0, u − 0,01, u y u + 0,01

```catala
#[test]
declaration scope Test_GaliciaBracket1_Cero_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket1_Cero_2022:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_GaliciaBracket1_Cero_mas_001_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket1_Cero_mas_001_2022:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_GaliciaBracket2_U_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket2_U_2022:
  definition result.general_taxable_base equals $12,985.35
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_GaliciaBracket2_U_menos_001_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket2_U_menos_001_2022:
  definition result.general_taxable_base equals $12,985.34
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_GaliciaBracket2_U_mas_001_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket2_U_mas_001_2022:
  definition result.general_taxable_base equals $12,985.36
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,168.68
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_GaliciaBracket3_U_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket3_U_2022:
  definition result.general_taxable_base equals $21,068.60
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_GaliciaBracket3_U_menos_001_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket3_U_menos_001_2022:
  definition result.general_taxable_base equals $21,068.59
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_GaliciaBracket3_U_mas_001_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket3_U_mas_001_2022:
  definition result.general_taxable_base equals $21,068.61
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,110.38
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_GaliciaBracket4_U_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket4_U_2022:
  definition result.general_taxable_base equals $35,200.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_GaliciaBracket4_U_menos_001_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket4_U_menos_001_2022:
  definition result.general_taxable_base equals $35,199.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_GaliciaBracket4_U_mas_001_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket4_U_mas_001_2022:
  definition result.general_taxable_base equals $35,200.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,215.96
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_GaliciaBracket5_U_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket5_U_2022:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.regional_general_gross_tax = $8,779.16

#[test]
declaration scope Test_GaliciaBracket5_U_menos_001_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket5_U_menos_001_2022:
  definition result.general_taxable_base equals $59,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.regional_general_gross_tax = $8,779.16

#[test]
declaration scope Test_GaliciaBracket5_U_mas_001_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket5_U_mas_001_2022:
  definition result.general_taxable_base equals $60,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,779.16
  assertion result.regional_general_gross_tax = $8,779.16
```

# IRPF autonómico 2022 — Galicia

## Mínimo del contribuyente: fronteras 64/65/74/75
```catala
#[test]
declaration scope Test_GaliciaTaxpayerAge64_2022:
  output result scope Galicia_minimum_2022.GaliciaTaxpayerAllowance2022
scope Test_GaliciaTaxpayerAge64_2022:
  definition result.taxpayer_birth_date equals |1958-12-31|
  definition result.accrual_date equals |2022-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,789.00

#[test]
declaration scope Test_GaliciaTaxpayerAge65_2022:
  output result scope Galicia_minimum_2022.GaliciaTaxpayerAllowance2022
scope Test_GaliciaTaxpayerAge65_2022:
  definition result.taxpayer_birth_date equals |1957-12-31|
  definition result.accrual_date equals |2022-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,988.00

#[test]
declaration scope Test_GaliciaTaxpayerAge74_2022:
  output result scope Galicia_minimum_2022.GaliciaTaxpayerAllowance2022
scope Test_GaliciaTaxpayerAge74_2022:
  definition result.taxpayer_birth_date equals |1948-12-31|
  definition result.accrual_date equals |2022-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,988.00

#[test]
declaration scope Test_GaliciaTaxpayerAge75_2022:
  output result scope Galicia_minimum_2022.GaliciaTaxpayerAllowance2022
scope Test_GaliciaTaxpayerAge75_2022:
  definition result.taxpayer_birth_date equals |1947-12-31|
  definition result.accrual_date equals |2022-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,448.00

```

## Descendientes: ordinal, aumento por edad y listas vacías
```catala
#[test]
declaration scope Test_GaliciaDescendantsOrdinal1_2022:
  output result scope Galicia_minimum_2022.GaliciaDescendantsAllowance2022
scope Test_GaliciaDescendantsOrdinal1_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503.00

#[test]
declaration scope Test_GaliciaDescendantsOrdinal2_2022:
  output result scope Galicia_minimum_2022.GaliciaDescendantsAllowance2022
scope Test_GaliciaDescendantsOrdinal2_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,319.00

#[test]
declaration scope Test_GaliciaDescendantsOrdinal3_2022:
  output result scope Galicia_minimum_2022.GaliciaDescendantsAllowance2022
scope Test_GaliciaDescendantsOrdinal3_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,491.00

#[test]
declaration scope Test_GaliciaDescendantsOrdinal4_2022:
  output result scope Galicia_minimum_2022.GaliciaDescendantsAllowance2022
scope Test_GaliciaDescendantsOrdinal4_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,185.00

#[test]
declaration scope Test_GaliciaDescendantUnderThree_2022:
  output result scope Galicia_minimum_2022.GaliciaDescendantsAllowance2022
scope Test_GaliciaDescendantUnderThree_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2020-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,423.00

#[test]
declaration scope Test_GaliciaDescendantAgeThree_2022:
  output result scope Galicia_minimum_2022.GaliciaDescendantsAllowance2022
scope Test_GaliciaDescendantAgeThree_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2019-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503.00

#[test]
declaration scope Test_GaliciaDescendantsEmpty_2022:
  output result scope Galicia_minimum_2022.GaliciaDescendantsAllowance2022
scope Test_GaliciaDescendantsEmpty_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0

```

## Ascendientes: frontera de 75 años y discapacidad
```catala
#[test]
declaration scope Test_GaliciaAscendantAge74_2022:
  output result scope Galicia_minimum_2022.GaliciaAscendantsAllowance2022
scope Test_GaliciaAscendantAge74_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2022-01-01| -- end: |2022-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,199.00

#[test]
declaration scope Test_GaliciaAscendantAge75_2022:
  output result scope Galicia_minimum_2022.GaliciaAscendantsAllowance2022
scope Test_GaliciaAscendantAge75_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1947-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2022-01-01| -- end: |2022-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,659.00

```

## Discapacidad: ninguno, 33 %, 65 % y gastos de asistencia
```catala
#[test]
declaration scope Test_GaliciaTaxpayerDisabilityNone_2022:
  output result scope Galicia_minimum_2022.GaliciaDisabilityAllowance2022
scope Test_GaliciaTaxpayerDisabilityNone_2022:
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0.00

#[test]
declaration scope Test_GaliciaTaxpayerDisability33_2022:
  output result scope Galicia_minimum_2022.GaliciaDisabilityAllowance2022
scope Test_GaliciaTaxpayerDisability33_2022:
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,129.00

#[test]
declaration scope Test_GaliciaTaxpayerDisability65_2022:
  output result scope Galicia_minimum_2022.GaliciaDisabilityAllowance2022
scope Test_GaliciaTaxpayerDisability65_2022:
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,516.00

#[test]
declaration scope Test_GaliciaTaxpayerDisability33Assist_2022:
  output result scope Galicia_minimum_2022.GaliciaDisabilityAllowance2022
scope Test_GaliciaTaxpayerDisability33Assist_2022:
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,258.00

```

```catala
#[test]
declaration scope Test_GaliciaBracket2_ZeroFloor_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket2_ZeroFloor_2022:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_GaliciaBracket3_ZeroFloor_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket3_ZeroFloor_2022:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_GaliciaBracket4_ZeroFloor_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket4_ZeroFloor_2022:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_GaliciaBracket5_ZeroFloor_2022:
  output result scope Galicia_scale_2022.GaliciaGeneralScale2022
scope Test_GaliciaBracket5_ZeroFloor_2022:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00
```

## Discapacidad de familiares
```catala
#[test]
declaration scope Test_GaliciaDisabledDescendant_2022:
  output result scope Galicia_minimum_2022.GaliciaDisabilityAllowance2022
scope Test_GaliciaDisabledDescendant_2022:
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,516.00
#[test]
declaration scope Test_GaliciaDisabledAscendant_2022:
  output result scope Galicia_minimum_2022.GaliciaDisabilityAllowance2022
scope Test_GaliciaDisabledAscendant_2022:
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2022-01-01| -- end: |2022-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,516.00
```
