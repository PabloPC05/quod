> Using Isd_comunitat_valenciana_inheritance_reductions
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CV-05 · Oracle · 10

```catala
#[test]
declaration scope Test_Isd_CV05_Age0_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Age0_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 0
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $15,000.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $156,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $344,000.00
  assertion result.theoretical_taxable_base = $344,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Age13_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Age13_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 13
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $15,000.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $156,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $344,000.00
  assertion result.theoretical_taxable_base = $344,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Age14_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Age14_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 14
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $15,000.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $156,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $344,000.00
  assertion result.theoretical_taxable_base = $344,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Age15_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Age15_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 15
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $15,000.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $148,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $352,000.00
  assertion result.theoretical_taxable_base = $352,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Age20_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Age20_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 20
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $15,000.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $108,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $392,000.00
  assertion result.theoretical_taxable_base = $392,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Age21_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Age21_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 21
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $15,000.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $400,000.00
  assertion result.theoretical_taxable_base = $400,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Age22_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Age22_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 22
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $15,000.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $400,000.00
  assertion result.theoretical_taxable_base = $400,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_BelowZero_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_BelowZero_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals -$0.01
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_AtZero_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_AtZero_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $0.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_AboveZero_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_AboveZero_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $0.01
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_Isd_CV05_Below8000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Below8000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 20
  definition result.taxable_base equals $107,999.99
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $7,999.99
  assertion result.relationship_reduction = $108,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $7,999.99
```

```catala
#[test]
declaration scope Test_Isd_CV05_At8000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_At8000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 20
  definition result.taxable_base equals $108,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $8,000.00
  assertion result.relationship_reduction = $108,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $8,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Above8000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Above8000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 20
  definition result.taxable_base equals $108,000.01
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $8,000.01
  assertion result.relationship_reduction = $108,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $8,000.02
```

```catala
#[test]
declaration scope Test_Isd_CV05_Below100000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Below100000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 21
  definition result.taxable_base equals $99,999.99
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_At100000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_At100000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 21
  definition result.taxable_base equals $100,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Above100000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Above100000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 21
  definition result.taxable_base equals $100,000.01
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_Isd_CV05_Below120000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Below120000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $119,999.99
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $120,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_At120000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_At120000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $120,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $120,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Above120000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Above120000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $120,000.01
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $120,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_Isd_CV05_Below150000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Below150000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $149,999.99
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals true
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $142,499.99
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $257,500.01
  assertion result.theoretical_taxable_base = $257,500.01
```

```catala
#[test]
declaration scope Test_Isd_CV05_At150000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_At150000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $150,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals true
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $142,500.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $257,500.00
  assertion result.theoretical_taxable_base = $257,500.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Above150000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Above150000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $150,000.01
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals true
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $142,500.01
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $257,499.99
  assertion result.theoretical_taxable_base = $257,499.99
```

```catala
#[test]
declaration scope Test_Isd_CV05_Below156000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Below156000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 14
  definition result.taxable_base equals $155,999.99
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $156,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_At156000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_At156000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 14
  definition result.taxable_base equals $156,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $156,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Above156000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Above156000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 14
  definition result.taxable_base equals $156,000.01
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $156,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_Isd_CV05_Below240000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Below240000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $239,999.99
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $240,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_At240000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_At240000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $240,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $240,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Above240000_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Above240000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $240,000.01
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $240,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_Isd_CV05_Mental_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Mental_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.permanent_mental_disability equals true
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $5,000.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $10,000.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $240,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $154,000.00
  assertion result.theoretical_taxable_base = $164,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Disability_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Disability_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $120,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $280,000.00
  assertion result.theoretical_taxable_base = $280,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_BeforeReform_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_BeforeReform_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-10|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $9,500.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $9,900.00
  definition result.share_reduction equals $4,000.00
  definition result.agricultural_reduction equals $1,000.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $375,600.00
  assertion result.theoretical_taxable_base = $375,600.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_AtReform_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_AtReform_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-11|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $9,500.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $9,900.00
  definition result.share_reduction equals $4,000.00
  definition result.agricultural_reduction equals $1,000.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $385,100.00
  assertion result.theoretical_taxable_base = $385,100.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_AfterReform_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_AfterReform_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-12|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $9,500.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $9,900.00
  definition result.share_reduction equals $4,000.00
  definition result.agricultural_reduction equals $1,000.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $385,100.00
  assertion result.theoretical_taxable_base = $385,100.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_LegacyGroupIII_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_LegacyGroupIII_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-10|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $7,993.46
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $492,006.54
  assertion result.theoretical_taxable_base = $492,006.54
```

```catala
#[test]
declaration scope Test_Isd_CV05_GroupIV_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_GroupIV_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $500,000.00
  assertion result.theoretical_taxable_base = $500,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_PastCap_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_PastCap_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 14
  definition result.taxable_base equals $155,999.99
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $1,250.00
  assertion result.relationship_reduction = $156,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $1,250.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_NegativeReduction_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_NegativeReduction_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals -$0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $500,000.00
  assertion result.theoretical_taxable_base = $500,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Collateral64Years2_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Collateral64Years2_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 64
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $7,993.46
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $200,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $492,006.54
  assertion result.theoretical_taxable_base = $492,006.54
```

```catala
#[test]
declaration scope Test_Isd_CV05_Collateral65Years2_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Collateral65Years2_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 65
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $7,993.46
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $200,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $492,006.54
  assertion result.theoretical_taxable_base = $492,006.54
```

```catala
#[test]
declaration scope Test_Isd_CV05_Collateral66Years0_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Collateral66Years0_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 66
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $7,993.46
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $200,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $492,006.54
  assertion result.theoretical_taxable_base = $492,006.54
```

```catala
#[test]
declaration scope Test_Isd_CV05_Collateral66Years1_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Collateral66Years1_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 66
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $7,993.46
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $200,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $492,006.54
  assertion result.theoretical_taxable_base = $492,006.54
```

```catala
#[test]
declaration scope Test_Isd_CV05_Collateral66Years2_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Collateral66Years2_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 66
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $7,993.46
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $200,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $150,000.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $342,006.54
  assertion result.theoretical_taxable_base = $342,006.54
```

```catala
#[test]
declaration scope Test_Isd_CV05_Collateral66Years3_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Collateral66Years3_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 66
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $7,993.46
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $200,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $150,000.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $342,006.54
  assertion result.theoretical_taxable_base = $342,006.54
```

```catala
#[test]
declaration scope Test_Isd_CV05_CapBelow_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_CapBelow_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $157,894.73
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals true
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $149,999.99
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $250,000.01
  assertion result.theoretical_taxable_base = $250,000.01
```

```catala
#[test]
declaration scope Test_Isd_CV05_CapAt_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_CapAt_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $157,894.74
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals true
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $150,000.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $250,000.00
  assertion result.theoretical_taxable_base = $250,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_CapAbove_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_CapAbove_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $157,894.75
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.home_direct_relative_or_spouse equals true
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $150,000.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $250,000.00
  assertion result.theoretical_taxable_base = $250,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_NoRetention_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_NoRetention_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $200,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals true
  definition result.cultural_assets_value equals $0.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $400,000.00
  assertion result.theoretical_taxable_base = $400,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture0_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture0_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 0.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $500,000.00
  assertion result.theoretical_taxable_base = $500,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture4_99_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture4_99_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 4.99
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $500,000.00
  assertion result.theoretical_taxable_base = $500,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture5_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture5_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 5.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $500,000.00
  assertion result.theoretical_taxable_base = $500,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture5_01_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture5_01_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 5.01
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $500.00
  assertion result.reduced_taxable_base = $499,500.00
  assertion result.theoretical_taxable_base = $499,500.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture9_99_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture9_99_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 9.99
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $500.00
  assertion result.reduced_taxable_base = $499,500.00
  assertion result.theoretical_taxable_base = $499,500.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture10_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture10_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 10.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $500.00
  assertion result.reduced_taxable_base = $499,500.00
  assertion result.theoretical_taxable_base = $499,500.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture10_01_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture10_01_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 10.01
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $750.00
  assertion result.reduced_taxable_base = $499,250.00
  assertion result.theoretical_taxable_base = $499,250.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture19_99_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture19_99_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 19.99
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $750.00
  assertion result.reduced_taxable_base = $499,250.00
  assertion result.theoretical_taxable_base = $499,250.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture20_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture20_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 20.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $750.00
  assertion result.reduced_taxable_base = $499,250.00
  assertion result.theoretical_taxable_base = $499,250.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture20_01_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture20_01_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 20.01
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $950.00
  assertion result.reduced_taxable_base = $499,050.00
  assertion result.theoretical_taxable_base = $499,050.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture5_00274_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture5_00274_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 5.00274
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $500.00
  assertion result.reduced_taxable_base = $499,500.00
  assertion result.theoretical_taxable_base = $499,500.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture10_00274_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture10_00274_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 10.00274
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $750.00
  assertion result.reduced_taxable_base = $499,250.00
  assertion result.theoretical_taxable_base = $499,250.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_Culture20_00274_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_Culture20_00274_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 20.00274
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $950.00
  assertion result.reduced_taxable_base = $499,050.00
  assertion result.theoretical_taxable_base = $499,050.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_LateRegistration_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_LateRegistration_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals false
  definition result.eligible_free_cultural_assignment equals true
  definition result.assignment_years equals 21.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $500,000.00
  assertion result.theoretical_taxable_base = $500,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV05_NoAssignment_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_reductions.IsdComunitatValencianaInheritanceReductions

scope Test_Isd_CV05_NoAssignment_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.completed_age equals 40
  definition result.taxable_base equals $500,000.00
  definition result.state_relationship_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.state_business_reduction equals $0.00
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.home_direct_relative_or_spouse equals false
  definition result.cultural_assets_value equals $1,000.00
  definition result.registered_by_deadline equals true
  definition result.eligible_free_cultural_assignment equals false
  definition result.assignment_years equals 21.0
  definition result.family_business_reduction equals $0.00
  definition result.share_reduction equals $0.00
  definition result.agricultural_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.cultural_reduction = $0.00
  assertion result.reduced_taxable_base = $500,000.00
  assertion result.theoretical_taxable_base = $500,000.00
```
