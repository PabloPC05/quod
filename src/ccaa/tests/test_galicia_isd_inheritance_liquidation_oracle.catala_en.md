> Using Galicia_isd_inheritance_liquidation
> Using Isd_state_tariff_and_tax
> Using Fiscal_types

# W7-SUC-03 · Títulos sucesorios y liquidación gallega

Oracle ciego. ADR 079 y ADR 003 §3.d. Contrato congelado
`55ee738ad039b72bc6316e5d3cb7f2e24300c7830088377b4f6e06a982daa081`.

- `sources/isd_29_1987/2026/BOE-A-1987-28141.md:120-130`
- `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:751-789`
- `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:799-815`
- `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1132-1178`
- `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1182-1196`
- `sources/isd_29_1987/2026/BOE-A-1987-28141.md:486-515`
- `sources/isd_29_1987/2026/BOE-A-1987-28141.md:575-581`
- `sources/isd_29_1987/2026/BOE-A-1987-28141.md:641-647`
- `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1416-1430`
- `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1520-1526`

## Devengo y exclusión del transmitente

El 29 de febrero es la fecha de un pacto anterior. Los devengos de estos casos corresponden a 2026.

```catala
#[test]
declaration scope Test_W7SUC03_Ordinary_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_W7SUC03_Ordinary_Oracle:
  definition result.succession_kind equals OrdinaryInheritance
  definition result.agreement_date equals Absent
  definition result.deceased_on equals Present content |2026-01-31|
  assertion result.accrual_date = Present content |2026-01-31|
  assertion result.present_transfer = false
  assertion result.transferor_gain_or_loss_excluded = true
```

```catala
#[test]
declaration scope Test_W7SUC03_AwaitingDeath_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_W7SUC03_AwaitingDeath_Oracle:
  definition result.succession_kind equals OrdinaryInheritance
  definition result.agreement_date equals Absent
  definition result.deceased_on equals Absent
  assertion result.accrual_date = Absent
  assertion result.present_transfer = false
  assertion result.transferor_gain_or_loss_excluded = false
```

```catala
#[test]
declaration scope Test_W7SUC03_Present_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_W7SUC03_Present_Oracle:
  definition result.succession_kind equals PresentImprovementAgreement
  definition result.agreement_date equals Present content |2026-01-01|
  definition result.deceased_on equals Absent
  assertion result.accrual_date = Present content |2026-01-01|
  assertion result.present_transfer = true
  assertion result.transferor_gain_or_loss_excluded = true
```

```catala
#[test]
declaration scope Test_W7SUC03_DeathLater_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_W7SUC03_DeathLater_Oracle:
  definition result.succession_kind equals PresentImprovementAgreement
  definition result.agreement_date equals Present content |2026-06-30|
  definition result.deceased_on equals Present content |2026-07-01|
  assertion result.accrual_date = Present content |2026-06-30|
  assertion result.present_transfer = true
  assertion result.transferor_gain_or_loss_excluded = true
```

```catala
#[test]
declaration scope Test_W7SUC03_Apartacion_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_W7SUC03_Apartacion_Oracle:
  definition result.succession_kind equals ApartacionAgreement
  definition result.agreement_date equals Present content |2026-12-31|
  definition result.deceased_on equals Absent
  assertion result.accrual_date = Present content |2026-12-31|
  assertion result.present_transfer = true
  assertion result.transferor_gain_or_loss_excluded = true
```

```catala
#[test]
declaration scope Test_W7SUC03_SameDay_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_W7SUC03_SameDay_Oracle:
  definition result.succession_kind equals ApartacionAgreement
  definition result.agreement_date equals Present content |2026-02-28|
  definition result.deceased_on equals Present content |2026-02-28|
  assertion result.accrual_date = Present content |2026-02-28|
  assertion result.present_transfer = true
  assertion result.transferor_gain_or_loss_excluded = true
```

```catala
#[test]
declaration scope Test_W7SUC03_DeferredPending_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_W7SUC03_DeferredPending_Oracle:
  definition result.succession_kind equals DeferredImprovementAgreement
  definition result.agreement_date equals Present content |2024-02-29|
  definition result.deceased_on equals Absent
  assertion result.accrual_date = Absent
  assertion result.present_transfer = false
  assertion result.transferor_gain_or_loss_excluded = false
```

```catala
#[test]
declaration scope Test_W7SUC03_Deferred_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_W7SUC03_Deferred_Oracle:
  definition result.succession_kind equals DeferredImprovementAgreement
  definition result.agreement_date equals Present content |2024-02-29|
  definition result.deceased_on equals Present content |2026-03-01|
  assertion result.accrual_date = Present content |2026-03-01|
  assertion result.present_transfer = false
  assertion result.transferor_gain_or_loss_excluded = true
```

## Reducciones y saldos

Cada grupo se contrasta con su derecho completo y con el saldo pendiente. Las bandas de discapacidad representan los intervalos que separan el 33 % y el 65 %.

```catala
#[test]
declaration scope Test_W7SUC03_Loss_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_Loss_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_Zero_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_Cent_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_Cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_Age0_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_Age0_Oracle:
  definition result.taxable_base equals $1,550,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $2,475.00
  assertion result.net_tax = $25.00
```

```catala
#[test]
declaration scope Test_W7SUC03_Age15_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_Age15_Oracle:
  definition result.taxable_base equals $1,550,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $2,475.00
  assertion result.net_tax = $25.00
```

```catala
#[test]
declaration scope Test_W7SUC03_Age16_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_Age16_Oracle:
  definition result.taxable_base equals $1,550,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 16
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $2,475.00
  assertion result.net_tax = $25.00
```

```catala
#[test]
declaration scope Test_W7SUC03_Age17_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_Age17_Oracle:
  definition result.taxable_base equals $1,450,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 17
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,400,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $2,475.00
  assertion result.net_tax = $25.00
```

```catala
#[test]
declaration scope Test_W7SUC03_Age20_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_Age20_Oracle:
  definition result.taxable_base equals $1,150,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $2,475.00
  assertion result.net_tax = $25.00
```

```catala
#[test]
declaration scope Test_W7SUC03_Age21_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_Age21_Oracle:
  definition result.taxable_base equals $1,050,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_Age22_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_Age22_Oracle:
  definition result.taxable_base equals $1,050,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 22
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_GroupIICapBelow_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_GroupIICapBelow_Oracle:
  definition result.taxable_base equals $999,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_GroupIICapAt_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_GroupIICapAt_Oracle:
  definition result.taxable_base equals $1,000,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_GroupIICapAbove_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_GroupIICapAbove_Oracle:
  definition result.taxable_base equals $1,000,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_GroupICapBelow_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_GroupICapBelow_Oracle:
  definition result.taxable_base equals $1,499,999.99
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 16
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_GroupICapAt_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_GroupICapAt_Oracle:
  definition result.taxable_base equals $1,500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 16
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_GroupICapAbove_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_GroupICapAbove_Oracle:
  definition result.taxable_base equals $1,500,000.01
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 16
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_OneYearRemainingBelow_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_OneYearRemainingBelow_Oracle:
  definition result.taxable_base equals $99,999.99
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_OneYearRemainingAt_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_OneYearRemainingAt_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_OneYearRemainingAbove_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_OneYearRemainingAbove_Oracle:
  definition result.taxable_base equals $100,000.01
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_GroupIIIBelow_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_GroupIIIBelow_Oracle:
  definition result.taxable_base equals $24,999.99
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 45
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_GroupIIIAt_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_GroupIIIAt_Oracle:
  definition result.taxable_base equals $25,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 45
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_GroupIIIAbove_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_GroupIIIAbove_Oracle:
  definition result.taxable_base equals $25,000.01
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 45
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_ModerateDisabilityBelow_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_ModerateDisabilityBelow_Oracle:
  definition result.taxable_base equals $149,999.99
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_ModerateDisabilityAt_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_ModerateDisabilityAt_Oracle:
  definition result.taxable_base equals $150,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_ModerateDisabilityAbove_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_ModerateDisabilityAbove_Oracle:
  definition result.taxable_base equals $150,000.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,000.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_SevereDisabilityBelow_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_SevereDisabilityBelow_Oracle:
  definition result.taxable_base equals $299,999.99
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 60
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_SevereDisabilityAt_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_SevereDisabilityAt_Oracle:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 60
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_SevereDisabilityAbove_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_SevereDisabilityAbove_Oracle:
  definition result.taxable_base equals $300,000.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 60
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthDisabilityZero_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthDisabilityZero_Oracle:
  definition result.taxable_base equals $1,350,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $1,350,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthDisabilityBelow_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthDisabilityBelow_Oracle:
  definition result.taxable_base equals $1,350,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $2,999,999.99
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $1,350,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthDisabilityAt_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthDisabilityAt_Oracle:
  definition result.taxable_base equals $1,350,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $3,000,000.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $1,350,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthDisabilityAbove_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthDisabilityAbove_Oracle:
  definition result.taxable_base equals $1,350,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $3,000,000.01
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $300,000.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_SevereMinor_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_SevereMinor_Oracle:
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $100,000.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,100,000.00
  assertion result.disability_reduction = $1,900,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_ReducedBalances_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_ReducedBalances_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $920,000.00
  definition result.previous_disability_reduction equals $110,000.00
  definition result.life_insurance_reduction equals $9,000.00
  definition result.other_compatible_reductions equals $21,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $80,000.00
  assertion result.disability_reduction = $40,000.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_BothExhausted_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_BothExhausted_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,100,000.00
  definition result.previous_disability_reduction equals $300,000.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00
```

## Tarifas del artículo 9

Se toman el suelo y la cuota publicada de cada fila. Al exceso sobre ese suelo se aplica el tipo de la fila. El punto interior de 100 € de exceso distingue tipos que coinciden al céntimo junto al límite. En el grupo II el millón ya se consumió antes de la ventana de acumulación.

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow00At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow00At_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow00Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow00Above_Oracle:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow00Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow00Interior_Oracle:
  definition result.taxable_base equals $100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.gross_tax = $5.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $5.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $5.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow01Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow01Below_Oracle:
  definition result.taxable_base equals $49,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $49,999.99
  assertion result.theoretical_taxable_base = $49,999.99
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow01At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow01At_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow01Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow01Above_Oracle:
  definition result.taxable_base equals $50,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.01
  assertion result.theoretical_taxable_base = $50,000.01
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow01Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow01Interior_Oracle:
  definition result.taxable_base equals $50,100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,100.00
  assertion result.theoretical_taxable_base = $50,100.00
  assertion result.gross_tax = $2,507.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,507.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,507.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow02Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow02Below_Oracle:
  definition result.taxable_base equals $124,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $124,999.99
  assertion result.theoretical_taxable_base = $124,999.99
  assertion result.gross_tax = $7,750.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $7,750.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,750.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow02At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow02At_Oracle:
  definition result.taxable_base equals $125,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $125,000.00
  assertion result.theoretical_taxable_base = $125,000.00
  assertion result.gross_tax = $7,750.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $7,750.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,750.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow02Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow02Above_Oracle:
  definition result.taxable_base equals $125,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $125,000.01
  assertion result.theoretical_taxable_base = $125,000.01
  assertion result.gross_tax = $7,750.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $7,750.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,750.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow02Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow02Interior_Oracle:
  definition result.taxable_base equals $125,100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $125,100.00
  assertion result.theoretical_taxable_base = $125,100.00
  assertion result.gross_tax = $7,759.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $7,759.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,759.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow03Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow03Below_Oracle:
  definition result.taxable_base equals $299,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $299,999.99
  assertion result.theoretical_taxable_base = $299,999.99
  assertion result.gross_tax = $23,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $23,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $23,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow03At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow03At_Oracle:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $300,000.00
  assertion result.theoretical_taxable_base = $300,000.00
  assertion result.gross_tax = $23,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $23,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $23,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow03Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow03Above_Oracle:
  definition result.taxable_base equals $300,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $300,000.01
  assertion result.theoretical_taxable_base = $300,000.01
  assertion result.gross_tax = $23,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $23,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $23,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow03Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow03Interior_Oracle:
  definition result.taxable_base equals $300,100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $300,100.00
  assertion result.theoretical_taxable_base = $300,100.00
  assertion result.gross_tax = $23,511.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $23,511.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $23,511.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow04Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow04Below_Oracle:
  definition result.taxable_base equals $799,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $799,999.99
  assertion result.theoretical_taxable_base = $799,999.99
  assertion result.gross_tax = $78,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $78,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $78,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow04At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow04At_Oracle:
  definition result.taxable_base equals $800,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $800,000.00
  assertion result.theoretical_taxable_base = $800,000.00
  assertion result.gross_tax = $78,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $78,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $78,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow04Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow04Above_Oracle:
  definition result.taxable_base equals $800,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $800,000.01
  assertion result.theoretical_taxable_base = $800,000.01
  assertion result.gross_tax = $78,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $78,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $78,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow04Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow04Interior_Oracle:
  definition result.taxable_base equals $800,100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $800,100.00
  assertion result.theoretical_taxable_base = $800,100.00
  assertion result.gross_tax = $78,515.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $78,515.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $78,515.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow05Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow05Below_Oracle:
  definition result.taxable_base equals $1,599,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,599,999.99
  assertion result.theoretical_taxable_base = $1,599,999.99
  assertion result.gross_tax = $198,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $198,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $198,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow05At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow05At_Oracle:
  definition result.taxable_base equals $1,600,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,600,000.00
  assertion result.theoretical_taxable_base = $1,600,000.00
  assertion result.gross_tax = $198,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $198,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $198,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow05Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow05Above_Oracle:
  definition result.taxable_base equals $1,600,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,600,000.01
  assertion result.theoretical_taxable_base = $1,600,000.01
  assertion result.gross_tax = $198,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $198,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $198,500.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIIRow05Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIIRow05Interior_Oracle:
  definition result.taxable_base equals $1,600,100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,600,100.00
  assertion result.theoretical_taxable_base = $1,600,100.00
  assertion result.gross_tax = $198,518.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $198,518.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $198,518.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow00At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow00At_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow00Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow00Above_Oracle:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow00Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow00Interior_Oracle:
  definition result.taxable_base equals $100.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.gross_tax = $7.65
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $15.30
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $15.30
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow01Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow01Below_Oracle:
  definition result.taxable_base equals $7,993.45
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $7,993.45
  assertion result.theoretical_taxable_base = $7,993.45
  assertion result.gross_tax = $611.50
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $1,223.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $1,223.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow01At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow01At_Oracle:
  definition result.taxable_base equals $7,993.46
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $7,993.46
  assertion result.theoretical_taxable_base = $7,993.46
  assertion result.gross_tax = $611.50
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $1,223.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $1,223.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow01Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow01Above_Oracle:
  definition result.taxable_base equals $7,993.47
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $7,993.47
  assertion result.theoretical_taxable_base = $7,993.47
  assertion result.gross_tax = $611.50
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $1,223.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $1,223.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow01Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow01Interior_Oracle:
  definition result.taxable_base equals $8,093.46
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $8,093.46
  assertion result.theoretical_taxable_base = $8,093.46
  assertion result.gross_tax = $620.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $1,240.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $1,240.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow02Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow02Below_Oracle:
  definition result.taxable_base equals $15,980.90
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $15,980.90
  assertion result.theoretical_taxable_base = $15,980.90
  assertion result.gross_tax = $1,290.43
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $2,580.86
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,580.86
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow02At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow02At_Oracle:
  definition result.taxable_base equals $15,980.91
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $15,980.91
  assertion result.theoretical_taxable_base = $15,980.91
  assertion result.gross_tax = $1,290.43
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $2,580.86
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,580.86
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow02Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow02Above_Oracle:
  definition result.taxable_base equals $15,980.92
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $15,980.92
  assertion result.theoretical_taxable_base = $15,980.92
  assertion result.gross_tax = $1,290.43
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $2,580.86
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,580.86
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow02Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow02Interior_Oracle:
  definition result.taxable_base equals $16,080.91
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $16,080.91
  assertion result.theoretical_taxable_base = $16,080.91
  assertion result.gross_tax = $1,299.78
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $2,599.56
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,599.56
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow03Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow03Below_Oracle:
  definition result.taxable_base equals $23,968.35
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $23,968.35
  assertion result.theoretical_taxable_base = $23,968.35
  assertion result.gross_tax = $2,037.26
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $4,074.52
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $4,074.52
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow03At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow03At_Oracle:
  definition result.taxable_base equals $23,968.36
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $23,968.36
  assertion result.theoretical_taxable_base = $23,968.36
  assertion result.gross_tax = $2,037.26
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $4,074.52
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $4,074.52
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow03Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow03Above_Oracle:
  definition result.taxable_base equals $23,968.37
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $23,968.37
  assertion result.theoretical_taxable_base = $23,968.37
  assertion result.gross_tax = $2,037.26
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $4,074.52
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $4,074.52
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow03Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow03Interior_Oracle:
  definition result.taxable_base equals $24,068.36
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $24,068.36
  assertion result.theoretical_taxable_base = $24,068.36
  assertion result.gross_tax = $2,047.46
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $4,094.92
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $4,094.92
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow04Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow04Below_Oracle:
  definition result.taxable_base equals $31,955.80
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $31,955.80
  assertion result.theoretical_taxable_base = $31,955.80
  assertion result.gross_tax = $2,851.98
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $5,703.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $5,703.96
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow04At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow04At_Oracle:
  definition result.taxable_base equals $31,955.81
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $31,955.81
  assertion result.theoretical_taxable_base = $31,955.81
  assertion result.gross_tax = $2,851.98
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $5,703.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $5,703.96
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow04Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow04Above_Oracle:
  definition result.taxable_base equals $31,955.82
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $31,955.82
  assertion result.theoretical_taxable_base = $31,955.82
  assertion result.gross_tax = $2,851.98
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $5,703.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $5,703.96
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow04Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow04Interior_Oracle:
  definition result.taxable_base equals $32,055.81
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $32,055.81
  assertion result.theoretical_taxable_base = $32,055.81
  assertion result.gross_tax = $2,863.03
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $5,726.06
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $5,726.06
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow05Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow05Below_Oracle:
  definition result.taxable_base equals $39,943.25
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $39,943.25
  assertion result.theoretical_taxable_base = $39,943.25
  assertion result.gross_tax = $3,734.59
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $7,469.18
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,469.18
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow05At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow05At_Oracle:
  definition result.taxable_base equals $39,943.26
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $39,943.26
  assertion result.theoretical_taxable_base = $39,943.26
  assertion result.gross_tax = $3,734.59
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $7,469.18
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,469.18
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow05Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow05Above_Oracle:
  definition result.taxable_base equals $39,943.27
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $39,943.27
  assertion result.theoretical_taxable_base = $39,943.27
  assertion result.gross_tax = $3,734.59
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $7,469.18
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,469.18
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow05Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow05Interior_Oracle:
  definition result.taxable_base equals $40,043.26
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $40,043.26
  assertion result.theoretical_taxable_base = $40,043.26
  assertion result.gross_tax = $3,746.49
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $7,492.98
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,492.98
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow06Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow06Below_Oracle:
  definition result.taxable_base equals $47,930.71
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $47,930.71
  assertion result.theoretical_taxable_base = $47,930.71
  assertion result.gross_tax = $4,685.10
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $9,370.20
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $9,370.20
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow06At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow06At_Oracle:
  definition result.taxable_base equals $47,930.72
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $47,930.72
  assertion result.theoretical_taxable_base = $47,930.72
  assertion result.gross_tax = $4,685.10
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $9,370.20
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $9,370.20
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow06Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow06Above_Oracle:
  definition result.taxable_base equals $47,930.73
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $47,930.73
  assertion result.theoretical_taxable_base = $47,930.73
  assertion result.gross_tax = $4,685.10
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $9,370.20
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $9,370.20
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow06Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow06Interior_Oracle:
  definition result.taxable_base equals $48,030.72
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $48,030.72
  assertion result.theoretical_taxable_base = $48,030.72
  assertion result.gross_tax = $4,697.85
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $9,395.70
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $9,395.70
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow07Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow07Below_Oracle:
  definition result.taxable_base equals $55,918.16
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $55,918.16
  assertion result.theoretical_taxable_base = $55,918.16
  assertion result.gross_tax = $5,703.50
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $11,407.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $11,407.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow07At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow07At_Oracle:
  definition result.taxable_base equals $55,918.17
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $55,918.17
  assertion result.theoretical_taxable_base = $55,918.17
  assertion result.gross_tax = $5,703.50
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $11,407.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $11,407.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow07Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow07Above_Oracle:
  definition result.taxable_base equals $55,918.18
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $55,918.18
  assertion result.theoretical_taxable_base = $55,918.18
  assertion result.gross_tax = $5,703.50
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $11,407.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $11,407.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow07Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow07Interior_Oracle:
  definition result.taxable_base equals $56,018.17
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $56,018.17
  assertion result.theoretical_taxable_base = $56,018.17
  assertion result.gross_tax = $5,717.10
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $11,434.20
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $11,434.20
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow08Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow08Below_Oracle:
  definition result.taxable_base equals $63,905.61
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $63,905.61
  assertion result.theoretical_taxable_base = $63,905.61
  assertion result.gross_tax = $6,789.79
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $13,579.58
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $13,579.58
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow08At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow08At_Oracle:
  definition result.taxable_base equals $63,905.62
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $63,905.62
  assertion result.theoretical_taxable_base = $63,905.62
  assertion result.gross_tax = $6,789.79
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $13,579.58
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $13,579.58
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow08Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow08Above_Oracle:
  definition result.taxable_base equals $63,905.63
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $63,905.63
  assertion result.theoretical_taxable_base = $63,905.63
  assertion result.gross_tax = $6,789.79
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $13,579.58
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $13,579.58
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow08Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow08Interior_Oracle:
  definition result.taxable_base equals $64,005.62
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $64,005.62
  assertion result.theoretical_taxable_base = $64,005.62
  assertion result.gross_tax = $6,804.24
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $13,608.48
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $13,608.48
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow09Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow09Below_Oracle:
  definition result.taxable_base equals $71,893.06
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $71,893.06
  assertion result.theoretical_taxable_base = $71,893.06
  assertion result.gross_tax = $7,943.98
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $15,887.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $15,887.96
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow09At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow09At_Oracle:
  definition result.taxable_base equals $71,893.07
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $71,893.07
  assertion result.theoretical_taxable_base = $71,893.07
  assertion result.gross_tax = $7,943.98
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $15,887.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $15,887.96
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow09Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow09Above_Oracle:
  definition result.taxable_base equals $71,893.08
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $71,893.08
  assertion result.theoretical_taxable_base = $71,893.08
  assertion result.gross_tax = $7,943.98
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $15,887.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $15,887.96
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow09Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow09Interior_Oracle:
  definition result.taxable_base equals $71,993.07
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $71,993.07
  assertion result.theoretical_taxable_base = $71,993.07
  assertion result.gross_tax = $7,959.28
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $15,918.56
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $15,918.56
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow10Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow10Below_Oracle:
  definition result.taxable_base equals $79,880.51
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $79,880.51
  assertion result.theoretical_taxable_base = $79,880.51
  assertion result.gross_tax = $9,166.06
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $18,332.12
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $18,332.12
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow10At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow10At_Oracle:
  definition result.taxable_base equals $79,880.52
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $79,880.52
  assertion result.theoretical_taxable_base = $79,880.52
  assertion result.gross_tax = $9,166.06
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $18,332.12
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $18,332.12
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow10Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow10Above_Oracle:
  definition result.taxable_base equals $79,880.53
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $79,880.53
  assertion result.theoretical_taxable_base = $79,880.53
  assertion result.gross_tax = $9,166.06
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $18,332.12
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $18,332.12
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow10Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow10Interior_Oracle:
  definition result.taxable_base equals $79,980.52
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $79,980.52
  assertion result.theoretical_taxable_base = $79,980.52
  assertion result.gross_tax = $9,182.21
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $18,364.42
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $18,364.42
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow11Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow11Below_Oracle:
  definition result.taxable_base equals $119,757.66
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $119,757.66
  assertion result.theoretical_taxable_base = $119,757.66
  assertion result.gross_tax = $15,606.22
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $31,212.44
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $31,212.44
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow11At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow11At_Oracle:
  definition result.taxable_base equals $119,757.67
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $119,757.67
  assertion result.theoretical_taxable_base = $119,757.67
  assertion result.gross_tax = $15,606.22
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $31,212.44
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $31,212.44
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow11Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow11Above_Oracle:
  definition result.taxable_base equals $119,757.68
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $119,757.68
  assertion result.theoretical_taxable_base = $119,757.68
  assertion result.gross_tax = $15,606.22
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $31,212.44
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $31,212.44
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow11Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow11Interior_Oracle:
  definition result.taxable_base equals $119,857.67
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $119,857.67
  assertion result.theoretical_taxable_base = $119,857.67
  assertion result.gross_tax = $15,624.92
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $31,249.84
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $31,249.84
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow12Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow12Below_Oracle:
  definition result.taxable_base equals $159,634.82
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $159,634.82
  assertion result.theoretical_taxable_base = $159,634.82
  assertion result.gross_tax = $23,063.25
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $46,126.50
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $46,126.50
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow12At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow12At_Oracle:
  definition result.taxable_base equals $159,634.83
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $159,634.83
  assertion result.theoretical_taxable_base = $159,634.83
  assertion result.gross_tax = $23,063.25
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $46,126.50
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $46,126.50
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow12Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow12Above_Oracle:
  definition result.taxable_base equals $159,634.84
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $159,634.84
  assertion result.theoretical_taxable_base = $159,634.84
  assertion result.gross_tax = $23,063.25
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $46,126.50
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $46,126.50
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow12Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow12Interior_Oracle:
  definition result.taxable_base equals $159,734.83
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $159,734.83
  assertion result.theoretical_taxable_base = $159,734.83
  assertion result.gross_tax = $23,084.50
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $46,169.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $46,169.00
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow13Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow13Below_Oracle:
  definition result.taxable_base equals $239,389.12
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $239,389.12
  assertion result.theoretical_taxable_base = $239,389.12
  assertion result.gross_tax = $40,011.04
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $80,022.08
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $80,022.08
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow13At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow13At_Oracle:
  definition result.taxable_base equals $239,389.13
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $239,389.13
  assertion result.theoretical_taxable_base = $239,389.13
  assertion result.gross_tax = $40,011.04
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $80,022.08
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $80,022.08
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow13Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow13Above_Oracle:
  definition result.taxable_base equals $239,389.14
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $239,389.14
  assertion result.theoretical_taxable_base = $239,389.14
  assertion result.gross_tax = $40,011.04
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $80,022.08
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $80,022.08
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow13Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow13Interior_Oracle:
  definition result.taxable_base equals $239,489.13
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $239,489.13
  assertion result.theoretical_taxable_base = $239,489.13
  assertion result.gross_tax = $40,036.54
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $80,073.08
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $80,073.08
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow14Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow14Below_Oracle:
  definition result.taxable_base equals $398,777.53
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $398,777.53
  assertion result.theoretical_taxable_base = $398,777.53
  assertion result.gross_tax = $80,655.08
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $161,310.16
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $161,310.16
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow14At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow14At_Oracle:
  definition result.taxable_base equals $398,777.54
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $398,777.54
  assertion result.theoretical_taxable_base = $398,777.54
  assertion result.gross_tax = $80,655.08
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $161,310.16
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $161,310.16
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow14Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow14Above_Oracle:
  definition result.taxable_base equals $398,777.55
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $398,777.55
  assertion result.theoretical_taxable_base = $398,777.55
  assertion result.gross_tax = $80,655.08
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $161,310.16
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $161,310.16
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow14Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow14Interior_Oracle:
  definition result.taxable_base equals $398,877.54
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $398,877.54
  assertion result.theoretical_taxable_base = $398,877.54
  assertion result.gross_tax = $80,684.83
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $161,369.66
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $161,369.66
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow15Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow15Below_Oracle:
  definition result.taxable_base equals $797,555.07
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $797,555.07
  assertion result.theoretical_taxable_base = $797,555.07
  assertion result.gross_tax = $199,291.40
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $398,582.80
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $398,582.80
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow15At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow15At_Oracle:
  definition result.taxable_base equals $797,555.08
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $797,555.08
  assertion result.theoretical_taxable_base = $797,555.08
  assertion result.gross_tax = $199,291.40
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $398,582.80
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $398,582.80
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow15Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow15Above_Oracle:
  definition result.taxable_base equals $797,555.09
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $797,555.09
  assertion result.theoretical_taxable_base = $797,555.09
  assertion result.gross_tax = $199,291.40
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $398,582.80
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $398,582.80
```

```catala
#[test]
declaration scope Test_W7SUC03_TariffIVRow15Interior_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_TariffIVRow15Interior_Oracle:
  definition result.taxable_base equals $797,655.08
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $797,655.08
  assertion result.theoretical_taxable_base = $797,655.08
  assertion result.gross_tax = $199,325.40
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $398,650.80
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $398,650.80
```

## Coeficientes del artículo 10

La base liquidable es siempre 1.000. La cuota íntegra vale 76,50 en III y IV, y 50 en II. Cada extremo superior se contrasta antes de pasar al siguiente multiplicador.

```catala
#[test]
declaration scope Test_W7SUC03_WealthIIILimit1Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIIILimit1Below_Oracle:
  definition result.taxable_base equals $26,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.10
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $121.50
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $121.50
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIIILimit1At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIIILimit1At_Oracle:
  definition result.taxable_base equals $26,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.11
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $121.50
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $121.50
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIIILimit1Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIIILimit1Above_Oracle:
  definition result.taxable_base equals $26,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.12
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $127.57
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $127.57
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIIILimit2Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIIILimit2Below_Oracle:
  definition result.taxable_base equals $26,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.42
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $127.57
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $127.57
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIIILimit2At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIIILimit2At_Oracle:
  definition result.taxable_base equals $26,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $127.57
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $127.57
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIIILimit2Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIIILimit2Above_Oracle:
  definition result.taxable_base equals $26,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.44
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $133.65
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $133.65
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIIILimit3Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIIILimit3Below_Oracle:
  definition result.taxable_base equals $26,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.97
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $133.65
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $133.65
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIIILimit3At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIIILimit3At_Oracle:
  definition result.taxable_base equals $26,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $133.65
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $133.65
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIIILimit3Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIIILimit3Above_Oracle:
  definition result.taxable_base equals $26,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_liability = $145.80
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $145.80
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIVLimit1Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIVLimit1Below_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.10
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $153.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $153.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIVLimit1At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIVLimit1At_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.11
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $153.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $153.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIVLimit1Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIVLimit1Above_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.12
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_liability = $160.65
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $160.65
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIVLimit2Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIVLimit2Below_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.42
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_liability = $160.65
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $160.65
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIVLimit2At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIVLimit2At_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_liability = $160.65
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $160.65
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIVLimit2Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIVLimit2Above_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.44
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_liability = $168.30
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $168.30
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIVLimit3Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIVLimit3Below_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.97
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_liability = $168.30
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $168.30
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIVLimit3At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIVLimit3At_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_liability = $168.30
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $168.30
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIVLimit3Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIVLimit3Above_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $76.50
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_liability = $183.60
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $183.60
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIILimit1Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIILimit1Below_Oracle:
  definition result.taxable_base equals $1,001,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.10
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $50.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $50.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIILimit1At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIILimit1At_Oracle:
  definition result.taxable_base equals $1,001,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.11
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $50.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $50.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIILimit1Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIILimit1Above_Oracle:
  definition result.taxable_base equals $1,001,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.12
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $50.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $50.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIILimit2Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIILimit2Below_Oracle:
  definition result.taxable_base equals $1,001,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.42
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $50.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $50.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIILimit2At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIILimit2At_Oracle:
  definition result.taxable_base equals $1,001,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $50.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $50.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIILimit2Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIILimit2Above_Oracle:
  definition result.taxable_base equals $1,001,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.44
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $50.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $50.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIILimit3Below_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIILimit3Below_Oracle:
  definition result.taxable_base equals $1,001,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.97
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $50.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $50.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIILimit3At_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIILimit3At_Oracle:
  definition result.taxable_base equals $1,001,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $50.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $50.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_W7SUC03_WealthIILimit3Above_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_WealthIILimit3Above_Oracle:
  definition result.taxable_base equals $1,001,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.gross_tax = $50.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $50.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $50.00
```

## Acumulación y deducción

El llamador aporta el historial acumulable dentro de 3 o 4 años según el título. Fuera de plazo solo persiste el consumo. Con 50.000 actuales y 75.000 anteriores la fracción es 2/5. En la prueba de redondeo, 0,50 × 99 % = 0,495 y 0,50 × 1 % = 0,005.

```catala
#[test]
declaration scope Test_W7SUC03_PresentThreeYears_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_PresentThreeYears_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $75,000.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $125,000.00
  assertion result.gross_tax = $7,750.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $3,100.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $3,100.00
```

```catala
#[test]
declaration scope Test_W7SUC03_DeathFourYears_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_DeathFourYears_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,100,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $75,000.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $125,000.00
  assertion result.gross_tax = $7,750.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $3,100.00
  assertion result.group_i_deduction = $3,069.00
  assertion result.net_tax = $31.00
```

```catala
#[test]
declaration scope Test_W7SUC03_OutsideWindow_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_OutsideWindow_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,100,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $2,475.00
  assertion result.net_tax = $25.00
```

```catala
#[test]
declaration scope Test_W7SUC03_OnlyPrevious_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_OnlyPrevious_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50,000.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_RoundingTie_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_RoundingTie_Oracle:
  definition result.taxable_base equals $1,100,010.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $10.00
  assertion result.theoretical_taxable_base = $10.00
  assertion result.gross_tax = $0.50
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.50
  assertion result.group_i_deduction = $0.50
  assertion result.net_tax = $0.01
```

```catala
#[test]
declaration scope Test_W7SUC03_AccumulatedFraction_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_AccumulatedFraction_Oracle:
  definition result.taxable_base equals $1,100,001.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $49,999.00
  assertion result.relationship_reduction = $1,100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.05
  assertion result.group_i_deduction = $0.05
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC03_ThirdGroupFraction_Oracle:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_W7SUC03_ThirdGroupFraction_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $500,000.00
  definition result.previous_relationship_reduction equals $25,000.00
  definition result.previous_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $6,993.46
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $7,993.46
  assertion result.gross_tax = $611.50
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $127.57
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $127.57
```
