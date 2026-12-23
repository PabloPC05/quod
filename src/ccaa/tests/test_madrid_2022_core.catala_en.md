> Using Madrid_scale_2022
> Using Madrid_minimum_2022
> Using Minimo_personal
> Using Fiscal_types

# IRPF autonómico 2022 — Madrid

## Fronteras de cada tramo: 0, u − 0,01, u y u + 0,01

```catala
#[test]
declaration scope Test_MadridBracket1_Cero_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket1_Cero_2022:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_MadridBracket1_Cero_mas_001_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket1_Cero_mas_001_2022:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_MadridBracket2_U_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket2_U_2022:
  definition result.general_taxable_base equals $12,960.45
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,101.64
  assertion result.regional_general_gross_tax = $1,101.64

#[test]
declaration scope Test_MadridBracket2_U_menos_001_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket2_U_menos_001_2022:
  definition result.general_taxable_base equals $12,960.44
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,101.64
  assertion result.regional_general_gross_tax = $1,101.64

#[test]
declaration scope Test_MadridBracket2_U_mas_001_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket2_U_mas_001_2022:
  definition result.general_taxable_base equals $12,960.46
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,101.64
  assertion result.regional_general_gross_tax = $1,101.64

#[test]
declaration scope Test_MadridBracket3_U_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket3_U_2022:
  definition result.general_taxable_base equals $18,433.20
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,687.22
  assertion result.regional_general_gross_tax = $1,687.22

#[test]
declaration scope Test_MadridBracket3_U_menos_001_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket3_U_menos_001_2022:
  definition result.general_taxable_base equals $18,433.19
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,687.22
  assertion result.regional_general_gross_tax = $1,687.22

#[test]
declaration scope Test_MadridBracket3_U_mas_001_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket3_U_mas_001_2022:
  definition result.general_taxable_base equals $18,433.21
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,687.22
  assertion result.regional_general_gross_tax = $1,687.22

#[test]
declaration scope Test_MadridBracket4_U_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket4_U_2022:
  definition result.general_taxable_base equals $34,360.50
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,725.91
  assertion result.regional_general_gross_tax = $3,725.91

#[test]
declaration scope Test_MadridBracket4_U_menos_001_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket4_U_menos_001_2022:
  definition result.general_taxable_base equals $34,360.49
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,725.91
  assertion result.regional_general_gross_tax = $3,725.91

#[test]
declaration scope Test_MadridBracket4_U_mas_001_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket4_U_mas_001_2022:
  definition result.general_taxable_base equals $34,360.51
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,725.91
  assertion result.regional_general_gross_tax = $3,725.91

#[test]
declaration scope Test_MadridBracket5_U_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket5_U_2022:
  definition result.general_taxable_base equals $55,596.90
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,421.04
  assertion result.regional_general_gross_tax = $7,421.04

#[test]
declaration scope Test_MadridBracket5_U_menos_001_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket5_U_menos_001_2022:
  definition result.general_taxable_base equals $55,596.89
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,421.04
  assertion result.regional_general_gross_tax = $7,421.04

#[test]
declaration scope Test_MadridBracket5_U_mas_001_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket5_U_mas_001_2022:
  definition result.general_taxable_base equals $55,596.91
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,421.04
  assertion result.regional_general_gross_tax = $7,421.04
```

# IRPF autonómico 2022 — Madrid

## Mínimo del contribuyente: fronteras 64/65/74/75
```catala
#[test]
declaration scope Test_MadridTaxpayerAge64_2022:
  output result scope Madrid_minimum_2022.MadridTaxpayerPersonalAllowance2022
scope Test_MadridTaxpayerAge64_2022:
  definition result.taxpayer_birth_date equals |1958-12-31|
  definition result.accrual_date equals |2022-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,777.55

#[test]
declaration scope Test_MadridTaxpayerAge65_2022:
  output result scope Madrid_minimum_2022.MadridTaxpayerPersonalAllowance2022
scope Test_MadridTaxpayerAge65_2022:
  definition result.taxpayer_birth_date equals |1957-12-31|
  definition result.accrual_date equals |2022-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,974.70

#[test]
declaration scope Test_MadridTaxpayerAge74_2022:
  output result scope Madrid_minimum_2022.MadridTaxpayerPersonalAllowance2022
scope Test_MadridTaxpayerAge74_2022:
  definition result.taxpayer_birth_date equals |1948-12-31|
  definition result.accrual_date equals |2022-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,974.70

#[test]
declaration scope Test_MadridTaxpayerAge75_2022:
  output result scope Madrid_minimum_2022.MadridTaxpayerPersonalAllowance2022
scope Test_MadridTaxpayerAge75_2022:
  definition result.taxpayer_birth_date equals |1947-12-31|
  definition result.accrual_date equals |2022-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,432.10

```

## Descendientes: ordinal, aumento por edad y listas vacías
```catala
#[test]
declaration scope Test_MadridDescendantsOrdinal1_2022:
  output result scope Madrid_minimum_2022.MadridDescendantsAllowance2022
scope Test_MadridDescendantsOrdinal1_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,498.40

#[test]
declaration scope Test_MadridDescendantsOrdinal2_2022:
  output result scope Madrid_minimum_2022.MadridDescendantsAllowance2022
scope Test_MadridDescendantsOrdinal2_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,309.10

#[test]
declaration scope Test_MadridDescendantsOrdinal3_2022:
  output result scope Madrid_minimum_2022.MadridDescendantsAllowance2022
scope Test_MadridDescendantsOrdinal3_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,709.10

#[test]
declaration scope Test_MadridDescendantsOrdinal4_2022:
  output result scope Madrid_minimum_2022.MadridDescendantsAllowance2022
scope Test_MadridDescendantsOrdinal4_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,659.10

#[test]
declaration scope Test_MadridDescendantUnderThree_2022:
  output result scope Madrid_minimum_2022.MadridDescendantsAllowance2022
scope Test_MadridDescendantUnderThree_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2020-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,413.20

#[test]
declaration scope Test_MadridDescendantAgeThree_2022:
  output result scope Madrid_minimum_2022.MadridDescendantsAllowance2022
scope Test_MadridDescendantAgeThree_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2019-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,498.40

#[test]
declaration scope Test_MadridDescendantsEmpty_2022:
  output result scope Madrid_minimum_2022.MadridDescendantsAllowance2022
scope Test_MadridDescendantsEmpty_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0

```

## Ascendientes: frontera de 75 años y discapacidad
```catala
#[test]
declaration scope Test_MadridAscendantAge74_2022:
  output result scope Madrid_minimum_2022.MadridAscendantsAllowance2022
scope Test_MadridAscendantAge74_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2022-01-01| -- end: |2022-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,197.15

#[test]
declaration scope Test_MadridAscendantAge75_2022:
  output result scope Madrid_minimum_2022.MadridAscendantsAllowance2022
scope Test_MadridAscendantAge75_2022:
  definition result.accrual_date equals |2022-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1947-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2022-01-01| -- end: |2022-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,654.55

```

## Discapacidad: ninguno, 33 %, 65 % y gastos de asistencia
```catala
#[test]
declaration scope Test_MadridTaxpayerDisabilityNone_2022:
  output result scope Madrid_minimum_2022.MadridDisabilityAllowance2022
scope Test_MadridTaxpayerDisabilityNone_2022:
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $0.00

#[test]
declaration scope Test_MadridTaxpayerDisability33_2022:
  output result scope Madrid_minimum_2022.MadridDisabilityAllowance2022
scope Test_MadridTaxpayerDisability33_2022:
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,123.00

#[test]
declaration scope Test_MadridTaxpayerDisability65_2022:
  output result scope Madrid_minimum_2022.MadridDisabilityAllowance2022
scope Test_MadridTaxpayerDisability65_2022:
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,492.00

#[test]
declaration scope Test_MadridTaxpayerDisability33Assist_2022:
  output result scope Madrid_minimum_2022.MadridDisabilityAllowance2022
scope Test_MadridTaxpayerDisability33Assist_2022:
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $6,246.00

```

```catala
#[test]
declaration scope Test_MadridBracket2_ZeroFloor_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket2_ZeroFloor_2022:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_MadridBracket3_ZeroFloor_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket3_ZeroFloor_2022:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_MadridBracket4_ZeroFloor_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket4_ZeroFloor_2022:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_MadridBracket5_ZeroFloor_2022:
  output result scope Madrid_scale_2022.MadridGeneralScale2022
scope Test_MadridBracket5_ZeroFloor_2022:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00
```

## Discapacidad de familiares
```catala
#[test]
declaration scope Test_MadridDisabledDescendant_2022:
  output result scope Madrid_minimum_2022.MadridDisabilityAllowance2022
scope Test_MadridDisabledDescendant_2022:
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,492.00
#[test]
declaration scope Test_MadridDisabledAscendant_2022:
  output result scope Madrid_minimum_2022.MadridDisabilityAllowance2022
scope Test_MadridDisabledAscendant_2022:
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2022-01-01| -- end: |2022-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,492.00
```
