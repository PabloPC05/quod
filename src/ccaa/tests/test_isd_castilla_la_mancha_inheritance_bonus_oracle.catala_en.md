> Using Isd_castilla_la_mancha_inheritance_bonus
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CM-04 · Oracle · 17, 18.1–2

```catala
#[test]
declaration scope Test_Isd_CM04_Below175000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Below175000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $174,999.99
  definition result.theoretical_taxable_base equals $174,999.99
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 1.0
  assertion result.regional_bonus_amount = $1,000.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_At175000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_At175000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $175,000.00
  definition result.theoretical_taxable_base equals $175,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Above175000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Above175000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $175,000.01
  definition result.theoretical_taxable_base equals $175,000.01
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Below225000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Below225000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $224,999.99
  definition result.theoretical_taxable_base equals $224,999.99
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_At225000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_At225000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $225,000.00
  definition result.theoretical_taxable_base equals $225,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Above225000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Above225000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $225,000.01
  definition result.theoretical_taxable_base equals $225,000.01
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Below275000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Below275000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $274,999.99
  definition result.theoretical_taxable_base equals $274,999.99
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.9
  assertion result.regional_bonus_amount = $900.00
  assertion result.net_tax = $100.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_At275000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_At275000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $275,000.00
  definition result.theoretical_taxable_base equals $275,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.85
  assertion result.regional_bonus_amount = $850.00
  assertion result.net_tax = $150.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Above275000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Above275000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $275,000.01
  definition result.theoretical_taxable_base equals $275,000.01
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.85
  assertion result.regional_bonus_amount = $850.00
  assertion result.net_tax = $150.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Below300000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Below300000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $299,999.99
  definition result.theoretical_taxable_base equals $299,999.99
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.85
  assertion result.regional_bonus_amount = $850.00
  assertion result.net_tax = $150.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_At300000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_At300000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $300,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.8
  assertion result.regional_bonus_amount = $800.00
  assertion result.net_tax = $200.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Above300000_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Above300000_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $300,000.01
  definition result.theoretical_taxable_base equals $300,000.01
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.8
  assertion result.regional_bonus_amount = $800.00
  assertion result.net_tax = $200.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_GroupI_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_GroupI_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Empty_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Empty_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.theoretical_tax_liability equals $0.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_OneCent_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_OneCent_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.theoretical_tax_liability equals $0.01
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.01
  assertion result.bonus_rate = 1.0
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_HalfBase_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_HalfBase_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $500.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $380.00
  assertion result.net_tax = $20.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Exhausted_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Exhausted_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $1,100.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_NegativeDeduction_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_NegativeDeduction_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals -$0.01
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_DisabilityAndProtection_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_DisabilityAndProtection_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 1.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $997.50
  assertion result.net_tax = $2.50
```

0,11 × (0,95 + 0,05 × 0,5 × 0,95) = 0,1071125.

```catala
#[test]
declaration scope Test_Isd_CM04_SingleRounding_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_SingleRounding_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $0.11
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.5
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.11
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $0.11
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_HalfProtected_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_HalfProtected_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.5
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $973.75
  assertion result.net_tax = $26.25
```

```catala
#[test]
declaration scope Test_Isd_CM04_DisabilityOnly_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_DisabilityOnly_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Below65_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Below65_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_WholeProtected_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_WholeProtected_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 1.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_AlmostWholeProtected_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_AlmostWholeProtected_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.99
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $940.50
  assertion result.net_tax = $59.50
```

```catala
#[test]
declaration scope Test_Isd_CM04_Foster_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Foster_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals true
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Partner0_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Partner0_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals true
  definition result.partnership_in_public_document equals true
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Partner1_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Partner1_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 1
  definition result.registered_partner equals true
  definition result.partnership_in_public_document equals true
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Partner2_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Partner2_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 2
  definition result.registered_partner equals true
  definition result.partnership_in_public_document equals true
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_Partner3_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_Partner3_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 3
  definition result.registered_partner equals true
  definition result.partnership_in_public_document equals true
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.95
  assertion result.regional_bonus_amount = $950.00
  assertion result.net_tax = $50.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_NoProof_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_NoProof_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 2
  definition result.registered_partner equals true
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_NoRegistration_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_NoRegistration_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 2
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals true
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CM04_FirstExhausts_Oracle:
  output result scope Isd_castilla_la_mancha_inheritance_bonus.IsdCastillaLaManchaInheritanceBonus

scope Test_Isd_CM04_FirstExhausts_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.theoretical_tax_liability equals $1,000.00
  definition result.cohabitation_years equals 0
  definition result.registered_partner equals false
  definition result.partnership_in_public_document equals false
  definition result.permanent_or_preadoptive_foster_care equals false
  definition result.protected_contribution_share equals 0.0
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.bonus_rate = 1.0
  assertion result.regional_bonus_amount = $1,000.00
  assertion result.net_tax = $0.00
```
