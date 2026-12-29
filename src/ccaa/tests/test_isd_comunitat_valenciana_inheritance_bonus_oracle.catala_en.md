> Using Isd_comunitat_valenciana_inheritance_bonus
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CV-09 · Oracle · 12 bis

```catala
#[test]
declaration scope Test_Isd_CV09_GroupI_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_GroupI_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_GroupII_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_GroupII_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_Unrelated_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_Unrelated_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_Affinity_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_Affinity_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_BeforeJune_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_BeforeJune_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-05-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_JuneFirst_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_JuneFirst_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-06-01|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.25
  assertion result.regional_bonus_amount = $250.00
  assertion result.net_tax = $750.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_JuneSecond_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_JuneSecond_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-06-02|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.25
  assertion result.regional_bonus_amount = $250.00
  assertion result.net_tax = $750.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_YearEnd_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_YearEnd_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.25
  assertion result.regional_bonus_amount = $250.00
  assertion result.net_tax = $750.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_PartialCollateral_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_PartialCollateral_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $50,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $200.00
  assertion result.bonus_rate = 0.25
  assertion result.regional_bonus_amount = $100.00
  assertion result.net_tax = $700.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_Partial_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_Partial_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $50,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $200.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $396.00
  assertion result.net_tax = $404.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_PriorRequest_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_PriorRequest_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $0.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_Empty_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_Empty_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $0.00
  definition result.reduced_taxable_base equals $0.00
  definition result.tax_liability equals $0.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_Exhausted_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_Exhausted_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $1,001.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_NegativeDeduction_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_NegativeDeduction_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals -$0.01
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_OneCent_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_OneCent_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $0.01
  definition result.reduced_taxable_base equals $0.01
  definition result.tax_liability equals $0.01
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_Moderate_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_Moderate_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_Mental_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_Mental_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.permanent_mental_disability equals true
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_Severe_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_Severe_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_SevereRelative_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_SevereRelative_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
```

```catala
#[test]
declaration scope Test_Isd_CV09_SevereCollateral_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_SevereCollateral_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals true
  definition result.declared_reduced_base equals $100,000.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
```

0,50 × 0,99 × 1/3 = 0,165. El saldo exacto es 0,335 (ADR 082 §1.8).

```catala
#[test]
declaration scope Test_Isd_CV09_SingleRounding_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_SingleRounding_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $1.00
  definition result.reduced_taxable_base equals $3.00
  definition result.tax_liability equals $0.50
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $0.17
  assertion result.net_tax = $0.34
```

```catala
#[test]
declaration scope Test_Isd_CV09_TwoThirds_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_TwoThirds_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $2.00
  definition result.reduced_taxable_base equals $3.00
  definition result.tax_liability equals $1.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $0.66
  assertion result.net_tax = $0.34
```

```catala
#[test]
declaration scope Test_Isd_CV09_OneInHundredThousand_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_OneInHundredThousand_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $1.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $999.99
```

```catala
#[test]
declaration scope Test_Isd_CV09_DeclaredThird_Oracle:
  output result scope Isd_comunitat_valenciana_inheritance_bonus.IsdComunitatValencianaInheritanceBonus

scope Test_Isd_CV09_DeclaredThird_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.accrual_date equals |2026-08-31|
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.permanent_mental_disability equals false
  definition result.second_or_third_degree_blood_collateral equals false
  definition result.declared_reduced_base equals $10,000.00
  definition result.reduced_taxable_base equals $30,000.00
  definition result.tax_liability equals $1,000.00
  definition result.prior_deductions equals $0.00
  assertion result.bonus_rate = 0.99
  assertion result.regional_bonus_amount = $330.00
  assertion result.net_tax = $670.00
```
