> Using Isd_illes_balears_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-IB-15 · ISD 2026 · Illes Balears · Sucesiones · cuota bonificada

Arts. 35, 36 y 36 bis. Con cuota corregida de 1.000 € y bonificación estatal de 100 €, los porcentajes del 60 % y del 35 % dan 600 € y 350 €. El saldo limita el 100 % a 900 €.

El parentesco de segundo o tercer grado llega ya calificado. La concurrencia solo desplaza al tipo del 35 % cuando hay descendencia no desheredada.

```catala
#[test]
declaration scope Test_IB15_Negative_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_Negative_Oracle:
  definition result.tax_liability equals -$0.01
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB15_Zero_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_Zero_Oracle:
  definition result.tax_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB15_Cent_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_Cent_Oracle:
  definition result.tax_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.01
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB15_GroupI_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_GroupI_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $900.00
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB15_GroupII_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_GroupII_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $1,000.00
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB15_SecondDegreeNoDescendants_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_SecondDegreeNoDescendants_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $600.00
  assertion result.tax_after_bonuses = $300.00
```

```catala
#[test]
declaration scope Test_IB15_ThirdDegreeDisinherited_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_ThirdDegreeDisinherited_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $600.00
  assertion result.tax_after_bonuses = $400.00
```

```catala
#[test]
declaration scope Test_IB15_CompetingDescendant_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_CompetingDescendant_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals true
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $350.00
  assertion result.tax_after_bonuses = $550.00
```

```catala
#[test]
declaration scope Test_IB15_Affinity_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_Affinity_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $350.00
  assertion result.tax_after_bonuses = $550.00
```

```catala
#[test]
declaration scope Test_IB15_FourthDegree_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_FourthDegree_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $900.00
```

```catala
#[test]
declaration scope Test_IB15_ResidualLimit_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_ResidualLimit_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $800.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $200.00
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB15_StateExhausted_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_StateExhausted_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $1,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $0.00
```

```catala
#[test]
declaration scope Test_IB15_FirstPropertyFails_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_FirstPropertyFails_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals false
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $900.00
```

```catala
#[test]
declaration scope Test_IB15_OtherPropertyFails_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_OtherPropertyFails_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $900.00
```

```catala
#[test]
declaration scope Test_IB15_NotClaimed_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_NotClaimed_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals false
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.tax_after_bonuses = $900.00
```

El 35 % de 0,10 € da 0,035 € de bonificación y deja 0,065 € de cuota.
Cada salida se redondea por separado al final (ADR 003 §3.d y ADR 084 §1.6).

```catala
#[test]
declaration scope Test_IB15_Rounding_Oracle:
  output result scope Isd_illes_balears_inheritance_bonus.BalearicIslandsIsdInheritanceBonus

scope Test_IB15_Rounding_Oracle:
  definition result.tax_liability equals $0.10
  definition result.state_bonuses equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals false
  definition result.competing_non_disinherited_descendant equals false
  definition result.property_compliant equals true
  definition result.bonus_claimed equals true
  definition result.all_other_properties_compliant equals true
  assertion result.regional_bonus_amount = $0.04
  assertion result.tax_after_bonuses = $0.07
```
