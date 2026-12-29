> Using Isd_cataluna_inheritance_personal
> Using Isd_state_tariff_and_tax
> Using Fiscal_types

# W8-CT-05 · reducciones personales

Los arts. 631-2 a 631-4 fijan importes de salida. Se comparan con los céntimos vecinos y se verifica el incremento anual antes del tope. Fiscal_types clasifica los grados de discapacidad antes de la llamada.

```catala
#[test]
declaration scope Test_W8CT05_Age0_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Age0_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 0
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $196,000.00)
  assertion (result.relationship_reduction_exact = 196000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $195,999.99)
  assertion (result.relationship_reduction < $196,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Age12_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Age12_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 12
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $196,000.00)
  assertion (result.relationship_reduction_exact = 196000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $195,999.99)
  assertion (result.relationship_reduction < $196,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Age13_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Age13_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 13
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $196,000.00)
  assertion (result.relationship_reduction_exact = 196000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $195,999.99)
  assertion (result.relationship_reduction < $196,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Age14_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Age14_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 14
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $184,000.00)
  assertion (result.relationship_reduction_exact = 184000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT05_Age20_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Age20_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 20
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $112,000.00)
  assertion (result.relationship_reduction_exact = 112000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion ((result.relationship_reduction - $100,000.00) = $12,000.00)
  assertion ((result.relationship_reduction - $100,000.00) > $11,999.99)
  assertion ((result.relationship_reduction - $100,000.00) < $12,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Age21_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Age21_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 21
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $100,000.00)
  assertion (result.relationship_reduction_exact = 100000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $99,999.99)
  assertion (result.relationship_reduction < $100,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Age22_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Age22_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 22
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $100,000.00)
  assertion (result.relationship_reduction_exact = 100000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $99,999.99)
  assertion (result.relationship_reduction < $100,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_OtherDescendant_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_OtherDescendant_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 21
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $50,000.00)
  assertion (result.relationship_reduction_exact = 50000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $49,999.99)
  assertion (result.relationship_reduction < $50,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Ascendant_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Ascendant_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 70
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals true
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $30,000.00)
  assertion (result.relationship_reduction_exact = 30000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $29,999.99)
  assertion (result.relationship_reduction < $30,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Collateral_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Collateral_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.completed_age equals 21
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $8,000.00)
  assertion (result.relationship_reduction_exact = 8000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $7,999.99)
  assertion (result.relationship_reduction < $8,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Unrelated_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Unrelated_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 21
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $0.00)
  assertion (result.relationship_reduction_exact = 0.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT05_StablePartner_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_StablePartner_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 21
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals true
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $100,000.00)
  assertion (result.relationship_reduction_exact = 100000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $99,999.99)
  assertion (result.relationship_reduction < $100,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_FosterChild_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_FosterChild_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 21
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals true
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $100,000.00)
  assertion (result.relationship_reduction_exact = 100000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $99,999.99)
  assertion (result.relationship_reduction < $100,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_FosterParent_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_FosterParent_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 55
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals true
  definition result.ascending_link equals true
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $30,000.00)
  assertion (result.relationship_reduction_exact = 30000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $29,999.99)
  assertion (result.relationship_reduction < $30,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_MutualSupport_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_MutualSupport_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 21
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $50,000.00)
  assertion (result.relationship_reduction_exact = 50000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $49,999.99)
  assertion (result.relationship_reduction < $50,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Senior74_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Senior74_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 74
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals true
  assertion (result.relationship_reduction = $50,000.00)
  assertion (result.relationship_reduction_exact = 50000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $49,999.99)
  assertion (result.relationship_reduction < $50,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Senior75_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Senior75_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 75
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals true
  assertion (result.relationship_reduction = $50,000.00)
  assertion (result.relationship_reduction_exact = 50000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $275,000.00)
  assertion (result.senior_reduction_exact = 275000.0)
  assertion (result.relationship_reduction > $49,999.99)
  assertion (result.relationship_reduction < $50,000.01)
  assertion (result.senior_reduction > $274,999.99)
  assertion (result.senior_reduction < $275,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Senior76_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Senior76_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 76
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals true
  assertion (result.relationship_reduction = $50,000.00)
  assertion (result.relationship_reduction_exact = 50000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $275,000.00)
  assertion (result.senior_reduction_exact = 275000.0)
  assertion (result.relationship_reduction > $49,999.99)
  assertion (result.relationship_reduction < $50,000.01)
  assertion (result.senior_reduction > $274,999.99)
  assertion (result.senior_reduction < $275,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_SeniorOtherGroup_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_SeniorOtherGroup_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.completed_age equals 75
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals true
  assertion (result.relationship_reduction = $8,000.00)
  assertion (result.relationship_reduction_exact = 8000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $7,999.99)
  assertion (result.relationship_reduction < $8,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Below33_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Below33_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 40
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $100,000.00)
  assertion (result.relationship_reduction_exact = 100000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $99,999.99)
  assertion (result.relationship_reduction < $100,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_At33_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_At33_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 40
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $100,000.00)
  assertion (result.relationship_reduction_exact = 100000.0)
  assertion (result.disability_reduction = $275,000.00)
  assertion (result.disability_reduction_exact = 275000.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $99,999.99)
  assertion (result.relationship_reduction < $100,000.01)
  assertion (result.disability_reduction > $274,999.99)
  assertion (result.disability_reduction < $275,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_Below65_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Below65_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 75
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $100,000.00)
  assertion (result.relationship_reduction_exact = 100000.0)
  assertion (result.disability_reduction = $275,000.00)
  assertion (result.disability_reduction_exact = 275000.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $99,999.99)
  assertion (result.relationship_reduction < $100,000.01)
  assertion (result.disability_reduction > $274,999.99)
  assertion (result.disability_reduction < $275,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_At65_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_At65_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 75
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.senior_option equals false
  assertion (result.relationship_reduction = $100,000.00)
  assertion (result.relationship_reduction_exact = 100000.0)
  assertion (result.disability_reduction = $650,000.00)
  assertion (result.disability_reduction_exact = 650000.0)
  assertion (result.senior_reduction = $0.00)
  assertion (result.senior_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $99,999.99)
  assertion (result.relationship_reduction < $100,000.01)
  assertion (result.disability_reduction > $649,999.99)
  assertion (result.disability_reduction < $650,000.01)
```

```catala
#[test]
declaration scope Test_W8CT05_ElectAge_Oracle:
  result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_ElectAge_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 75
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.senior_option equals true
  assertion (result.relationship_reduction = $100,000.00)
  assertion (result.relationship_reduction_exact = 100000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.senior_reduction = $275,000.00)
  assertion (result.senior_reduction_exact = 275000.0)
  assertion (result.relationship_reduction > $99,999.99)
  assertion (result.relationship_reduction < $100,000.01)
  assertion (result.senior_reduction > $274,999.99)
  assertion (result.senior_reduction < $275,000.01)
```
