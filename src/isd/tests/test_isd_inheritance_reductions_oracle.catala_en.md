> Using Isd_inheritance_reductions
> Using Isd_state_tariff_and_tax
> Using Fiscal_types

# W7-SUC-02 · Reducciones estatales

Oracle ciego. ADR 079 y ADR 003 §3.d. Contrato congelado
`f4f0e40186f22b727e4723a846499edba893db89e10280adcf0ff5300ceccfb9`.

- `sources/isd_29_1987/2026/BOE-A-1987-28141.md:326-358`
- `sources/isd_29_1987/2026/BOE-A-1987-28141.md:200-200`
- `sources/ip_19_1991/2026/BOE-A-1991-14392.md:162-210`
- `sources/aux/2026/BOE-A-2009-20375.md:1280-1294`

## Bases, edades y discapacidad

El contrato usa bandas. Los grados de 32,99 %, 33 %, 33,01 % y 64,99 %, 65 %, 65,01 % se entregan clasificados. El suplemento anual se aísla en las bases situadas a ambos lados de 3.990,72 y en la suma con el mínimo de grupo II.

```catala
#[test]
declaration scope Test_W7SUC02_Loss_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Loss_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_Zero_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_Cent_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01
```

```catala
#[test]
declaration scope Test_W7SUC02_YoungAdultBelow_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_YoungAdultBelow_Oracle:
  definition result.taxable_base equals $15,956.86
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_YoungAdultAt_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_YoungAdultAt_Oracle:
  definition result.taxable_base equals $15,956.87
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_YoungAdultAbove_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_YoungAdultAbove_Oracle:
  definition result.taxable_base equals $15,956.88
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01
```

```catala
#[test]
declaration scope Test_W7SUC02_ThirdGroupBelow_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_ThirdGroupBelow_Oracle:
  definition result.taxable_base equals $7,993.45
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_ThirdGroupAt_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_ThirdGroupAt_Oracle:
  definition result.taxable_base equals $7,993.46
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_ThirdGroupAbove_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_ThirdGroupAbove_Oracle:
  definition result.taxable_base equals $7,993.47
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01
```

```catala
#[test]
declaration scope Test_W7SUC02_ChildCapBelow_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_ChildCapBelow_Oracle:
  definition result.taxable_base equals $47,858.58
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 13
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $47,858.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_ChildCapAt_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_ChildCapAt_Oracle:
  definition result.taxable_base equals $47,858.59
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 13
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $47,858.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_ChildCapAbove_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_ChildCapAbove_Oracle:
  definition result.taxable_base equals $47,858.60
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 13
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $47,858.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01
```

```catala
#[test]
declaration scope Test_W7SUC02_AnnualBelow_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_AnnualBelow_Oracle:
  definition result.taxable_base equals $3,990.71
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_AnnualAt_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_AnnualAt_Oracle:
  definition result.taxable_base equals $3,990.72
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_AnnualAbove_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_AnnualAbove_Oracle:
  definition result.taxable_base equals $3,990.73
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_Disability33Below_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Disability33Below_Oracle:
  definition result.taxable_base equals $47,858.58
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 41
  definition result.taxpayer_disability_level equals Between33And65
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $47,858.59
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_Disability33At_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Disability33At_Oracle:
  definition result.taxable_base equals $47,858.59
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 41
  definition result.taxpayer_disability_level equals Between33And65
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $47,858.59
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_Disability33Above_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Disability33Above_Oracle:
  definition result.taxable_base equals $47,858.60
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 41
  definition result.taxpayer_disability_level equals Between33And65
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $47,858.59
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01
```

```catala
#[test]
declaration scope Test_W7SUC02_Disability65Below_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Disability65Below_Oracle:
  definition result.taxable_base equals $150,253.02
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 65
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,253.03
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_Disability65At_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Disability65At_Oracle:
  definition result.taxable_base equals $150,253.03
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 65
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,253.03
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_Disability65Above_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Disability65Above_Oracle:
  definition result.taxable_base equals $150,253.04
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 65
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,253.03
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01
```

```catala
#[test]
declaration scope Test_W7SUC02_OneYearBelow_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_OneYearBelow_Oracle:
  definition result.taxable_base equals $19,947.58
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_OneYearAt_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_OneYearAt_Oracle:
  definition result.taxable_base equals $19,947.59
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC02_OneYearAbove_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_OneYearAbove_Oracle:
  definition result.taxable_base equals $19,947.60
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01
```

```catala
#[test]
declaration scope Test_W7SUC02_Age0_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Age0_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $47,858.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $152,141.41
```

```catala
#[test]
declaration scope Test_W7SUC02_Age12_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Age12_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 12
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $47,858.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $152,141.41
```

```catala
#[test]
declaration scope Test_W7SUC02_Age14_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Age14_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 14
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $43,891.91
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $156,108.09
```

```catala
#[test]
declaration scope Test_W7SUC02_Age19_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Age19_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 19
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $23,938.31
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $176,061.69
```

```catala
#[test]
declaration scope Test_W7SUC02_Age20_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Age20_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $180,052.41
```

```catala
#[test]
declaration scope Test_W7SUC02_Age21_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Age21_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $184,043.13
```

```catala
#[test]
declaration scope Test_W7SUC02_Age22_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Age22_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 22
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $184,043.13
```

```catala
#[test]
declaration scope Test_W7SUC02_DisabilityAndKin_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_DisabilityAndKin_Oracle:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 60
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $150,253.03
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $133,790.10
```

## Contratos de seguro

El ordinario suma dos contratos de 5.000. El excepcional añade 12.000 aun con derecho al régimen transitorio.

```catala
#[test]
declaration scope Test_W7SUC02_OrdinaryBelow_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_OrdinaryBelow_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $9,195.48
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $9,195.48
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $24,847.65
```

```catala
#[test]
declaration scope Test_W7SUC02_OrdinaryAt_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_OrdinaryAt_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $9,195.49
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $9,195.49
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $24,847.64
```

```catala
#[test]
declaration scope Test_W7SUC02_OrdinaryAbove_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_OrdinaryAbove_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $9,195.50
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $9,195.49
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $24,847.64
```

```catala
#[test]
declaration scope Test_W7SUC02_Combined_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Combined_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $10,000.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $12,000.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $21,195.49
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $12,847.64
```

```catala
#[test]
declaration scope Test_W7SUC02_Transitional_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Transitional_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $10,000.00
  definition result.transitional_insurance_relief_applies equals true
  definition result.exceptional_life_insurance equals $12,000.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $12,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $22,043.13
```

```catala
#[test]
declaration scope Test_W7SUC02_UnrelatedExceptional_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_UnrelatedExceptional_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $22,000.00
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $22,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $28,000.00
```

## Vivienda y empresa

El cociente 122.606,47 / 0,95 queda entre 129.059,44 y 129.059,45. El mantenimiento de 10 años y el tercer grado empresarial son indicadores externos. Se distingue el fallecimiento anticipado de la venta en el noveno año.

```catala
#[test]
declaration scope Test_W7SUC02_NominalCapBelow_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_NominalCapBelow_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $122,606.46
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $116,476.14
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $267,566.99
```

```catala
#[test]
declaration scope Test_W7SUC02_NominalCapAt_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_NominalCapAt_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $122,606.47
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $116,476.15
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $267,566.98
```

```catala
#[test]
declaration scope Test_W7SUC02_NominalCapAbove_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_NominalCapAbove_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $122,606.48
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $116,476.16
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $267,566.97
```

```catala
#[test]
declaration scope Test_W7SUC02_HomeValueBelow_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_HomeValueBelow_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $129,059.43
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.46
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $261,436.67
```

```catala
#[test]
declaration scope Test_W7SUC02_HomeValueAt_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_HomeValueAt_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $129,059.44
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.47
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $261,436.66
```

```catala
#[test]
declaration scope Test_W7SUC02_HomeValueAbove_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_HomeValueAbove_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $129,059.45
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.47
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $261,436.66
```

```catala
#[test]
declaration scope Test_W7SUC02_AboveCapBelow_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_AboveCapBelow_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $129,059.44
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.47
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $261,436.66
```

```catala
#[test]
declaration scope Test_W7SUC02_AboveCapAt_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_AboveCapAt_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $129,059.45
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.47
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $261,436.66
```

```catala
#[test]
declaration scope Test_W7SUC02_AboveCapAbove_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_AboveCapAbove_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $129,059.46
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.47
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $261,436.66
```

```catala
#[test]
declaration scope Test_W7SUC02_Collateral64Years2_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Collateral64Years2_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 64
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $20,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $42,006.54
```

```catala
#[test]
declaration scope Test_W7SUC02_Collateral65Years2_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Collateral65Years2_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $20,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $42,006.54
```

```catala
#[test]
declaration scope Test_W7SUC02_Collateral66Years0_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Collateral66Years0_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $20,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $42,006.54
```

```catala
#[test]
declaration scope Test_W7SUC02_Collateral66Years1_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Collateral66Years1_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $20,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $42,006.54
```

```catala
#[test]
declaration scope Test_W7SUC02_Collateral66Years2_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Collateral66Years2_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $20,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $19,000.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $23,006.54
```

```catala
#[test]
declaration scope Test_W7SUC02_Collateral66Years3_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_Collateral66Years3_Oracle:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $20,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $19,000.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $23,006.54
```

```catala
#[test]
declaration scope Test_W7SUC02_SaleYearNine_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_SaleYearNine_Oracle:
  definition result.taxable_base equals $600,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $200,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $300,000.00
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $584,043.13
```

```catala
#[test]
declaration scope Test_W7SUC02_DeathYearNine_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_DeathYearNine_Oracle:
  definition result.taxable_base equals $600,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $200,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $300,000.00
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.47
  assertion result.family_business_reduction = $285,000.00
  assertion result.taxable_base_after_state_reductions = $176,436.66
```

```catala
#[test]
declaration scope Test_W7SUC02_RetentionTenYears_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_RetentionTenYears_Oracle:
  definition result.taxable_base equals $600,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $200,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $300,000.00
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.47
  assertion result.family_business_reduction = $285,000.00
  assertion result.taxable_base_after_state_reductions = $176,436.66
```

```catala
#[test]
declaration scope Test_W7SUC02_SecondDegree_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_SecondDegree_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 68
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $300,000.00
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.family_business_reduction = $285,000.00
  assertion result.taxable_base_after_state_reductions = $112,006.54
```

```catala
#[test]
declaration scope Test_W7SUC02_ThirdDegreeNoDescendants_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_ThirdDegreeNoDescendants_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 68
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $300,000.00
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.family_business_reduction = $285,000.00
  assertion result.taxable_base_after_state_reductions = $112,006.54
```

```catala
#[test]
declaration scope Test_W7SUC02_ThirdDegreeWithDescendants_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_ThirdDegreeWithDescendants_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 68
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $300,000.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $397,006.54
```

```catala
#[test]
declaration scope Test_W7SUC02_FourthDegree_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_FourthDegree_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 68
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $100,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $300,000.00
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $405,000.00
```

```catala
#[test]
declaration scope Test_W7SUC02_ExactAggregate_Oracle:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_W7SUC02_ExactAggregate_Oracle:
  definition result.taxable_base equals $20,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0.00
  definition result.habitual_home_value equals $100.10
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $100.10
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $95.10
  assertion result.family_business_reduction = $95.10
  assertion result.taxable_base_after_state_reductions = $3,852.94
```
