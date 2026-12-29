> Using Isd_illes_balears_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-IB-15 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB15_LiabilityZero:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_LiabilityZero:
  definition result.tax_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $0.00

#[test]
declaration scope Test_W8IB15_LiabilityBelow:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_LiabilityBelow:
  definition result.tax_liability equals -$0.01
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $0.00

#[test]
declaration scope Test_W8IB15_LiabilityAt:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_LiabilityAt:
  definition result.tax_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $0.00

#[test]
declaration scope Test_W8IB15_LiabilityAbove:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_LiabilityAbove:
  definition result.tax_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.01
  assertion result.tax_after_bonuses = $0.00

#[test]
declaration scope Test_W8IB15_GroupI:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_GroupI:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupI
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $90.00
  assertion result.tax_after_bonuses = $0.00

#[test]
declaration scope Test_W8IB15_GroupII:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_GroupII:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $90.00
  assertion result.tax_after_bonuses = $0.00

#[test]
declaration scope Test_W8IB15_GroupIII:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_GroupIII:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $60.00
  assertion result.tax_after_bonuses = $30.00

#[test]
declaration scope Test_W8IB15_GroupIV:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_GroupIV:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIV
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $90.00

#[test]
declaration scope Test_W8IB15_CompetingChild:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_CompetingChild:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals true
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $35.00
  assertion result.tax_after_bonuses = $55.00

#[test]
declaration scope Test_W8IB15_OtherGroupIII:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_OtherGroupIII:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $35.00
  assertion result.tax_after_bonuses = $55.00

#[test]
declaration scope Test_W8IB15_StateConsumesBalance:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_StateConsumesBalance:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $110.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $0.00

#[test]
declaration scope Test_W8IB15_LimitedByBalance:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_LimitedByBalance:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $80.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $20.00
  assertion result.tax_after_bonuses = $0.00

#[test]
declaration scope Test_W8IB15_MissingDeed:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_MissingDeed:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals false
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $90.00

#[test]
declaration scope Test_W8IB15_MissingElection:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_MissingElection:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals false
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $90.00

#[test]
declaration scope Test_W8IB15_MissingSecondDeed:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_MissingSecondDeed:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $90.00

#[test]
declaration scope Test_W8IB15_SeparateRounding:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_W8IB15_SeparateRounding:
  definition result.tax_liability equals $0.10
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.04
  assertion result.tax_after_bonuses = $0.07
```
