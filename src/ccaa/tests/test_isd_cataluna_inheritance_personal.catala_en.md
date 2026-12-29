> Using Isd_cataluna_inheritance_personal
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CT-05 · Pruebas de CataloniaIsdInheritancePersonal

```catala
#[test]
declaration scope Test_W8CT05_Coder_Child0:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Child0:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 0
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $196,000.00
  assertion result.relationship_reduction_exact = 196000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $195,999.99
  assertion result.relationship_reduction < $196,000.01

#[test]
declaration scope Test_W8CT05_Coder_Child12:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Child12:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 12
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $196,000.00
  assertion result.relationship_reduction_exact = 196000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $195,999.99
  assertion result.relationship_reduction < $196,000.01

#[test]
declaration scope Test_W8CT05_Coder_Child13:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Child13:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 13
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $196,000.00
  assertion result.relationship_reduction_exact = 196000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $195,999.99
  assertion result.relationship_reduction < $196,000.01

#[test]
declaration scope Test_W8CT05_Coder_Child14:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Child14:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 14
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $184,000.00
  assertion result.relationship_reduction_exact = 184000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $183,999.99
  assertion result.relationship_reduction < $184,000.01

#[test]
declaration scope Test_W8CT05_Coder_Child20:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Child20:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $112,000.00
  assertion result.relationship_reduction_exact = 112000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $111,999.99
  assertion result.relationship_reduction < $112,000.01
  assertion (result.relationship_reduction - $100,000.00) > $11,999.99
  assertion (result.relationship_reduction - $100,000.00) = $12,000.00
  assertion (result.relationship_reduction - $100,000.00) < $12,000.01

#[test]
declaration scope Test_W8CT05_Coder_Child21:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Child21:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $100,000.00
  assertion result.relationship_reduction_exact = 100000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $99,999.99
  assertion result.relationship_reduction < $100,000.01

#[test]
declaration scope Test_W8CT05_Coder_Child22:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Child22:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 22
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $100,000.00
  assertion result.relationship_reduction_exact = 100000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $99,999.99
  assertion result.relationship_reduction < $100,000.01

#[test]
declaration scope Test_W8CT05_Coder_OtherDescendant:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_OtherDescendant:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $50,000.00
  assertion result.relationship_reduction_exact = 50000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $49,999.99
  assertion result.relationship_reduction < $50,000.01

#[test]
declaration scope Test_W8CT05_Coder_Ascendant:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Ascendant:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals true
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $30,000.00
  assertion result.relationship_reduction_exact = 30000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $29,999.99
  assertion result.relationship_reduction < $30,000.01

#[test]
declaration scope Test_W8CT05_Coder_Collateral:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Collateral:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $8,000.00
  assertion result.relationship_reduction_exact = 8000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $7,999.99
  assertion result.relationship_reduction < $8,000.01

#[test]
declaration scope Test_W8CT05_Coder_Unrelated:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Unrelated:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT05_Coder_Partner:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Partner:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals true
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $100,000.00
  assertion result.relationship_reduction_exact = 100000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $99,999.99
  assertion result.relationship_reduction < $100,000.01

#[test]
declaration scope Test_W8CT05_Coder_FosterChild:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_FosterChild:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 20
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals true
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $112,000.00
  assertion result.relationship_reduction_exact = 112000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $111,999.99
  assertion result.relationship_reduction < $112,000.01
  assertion (result.relationship_reduction - $100,000.00) > $11,999.99
  assertion (result.relationship_reduction - $100,000.00) = $12,000.00
  assertion (result.relationship_reduction - $100,000.00) < $12,000.01

#[test]
declaration scope Test_W8CT05_Coder_FosterParent:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_FosterParent:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals true
  definition result.ascending_link equals true
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $30,000.00
  assertion result.relationship_reduction_exact = 30000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $29,999.99
  assertion result.relationship_reduction < $30,000.01

#[test]
declaration scope Test_W8CT05_Coder_MutualSupport:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_MutualSupport:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals true
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals false
  assertion result.relationship_reduction = $50,000.00
  assertion result.relationship_reduction_exact = 50000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $49,999.99
  assertion result.relationship_reduction < $50,000.01

#[test]
declaration scope Test_W8CT05_Coder_Senior74:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Senior74:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 74
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Between33And65
  definition result.senior_option equals true
  assertion result.relationship_reduction = $50,000.00
  assertion result.relationship_reduction_exact = 50000.0
  assertion result.disability_reduction = $275,000.00
  assertion result.disability_reduction_exact = 275000.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $49,999.99
  assertion result.relationship_reduction < $50,000.01
  assertion result.disability_reduction > $274,999.99
  assertion result.disability_reduction < $275,000.01

#[test]
declaration scope Test_W8CT05_Coder_Senior75:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Senior75:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 75
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Between33And65
  definition result.senior_option equals true
  assertion result.relationship_reduction = $50,000.00
  assertion result.relationship_reduction_exact = 50000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $275,000.00
  assertion result.senior_reduction_exact = 275000.0
  assertion result.relationship_reduction > $49,999.99
  assertion result.relationship_reduction < $50,000.01
  assertion result.senior_reduction > $274,999.99
  assertion result.senior_reduction < $275,000.01

#[test]
declaration scope Test_W8CT05_Coder_Senior76:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Senior76:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 76
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Between33And65
  definition result.senior_option equals true
  assertion result.relationship_reduction = $50,000.00
  assertion result.relationship_reduction_exact = 50000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $275,000.00
  assertion result.senior_reduction_exact = 275000.0
  assertion result.relationship_reduction > $49,999.99
  assertion result.relationship_reduction < $50,000.01
  assertion result.senior_reduction > $274,999.99
  assertion result.senior_reduction < $275,000.01

#[test]
declaration scope Test_W8CT05_Coder_SeniorOutside:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_SeniorOutside:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 75
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals None
  definition result.senior_option equals true
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT05_Coder_DisabilityOption:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_DisabilityOption:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 75
  definition result.spouse_or_child equals true
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.senior_option equals false
  assertion result.relationship_reduction = $100,000.00
  assertion result.relationship_reduction_exact = 100000.0
  assertion result.disability_reduction = $650,000.00
  assertion result.disability_reduction_exact = 650000.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.relationship_reduction > $99,999.99
  assertion result.relationship_reduction < $100,000.01
  assertion result.disability_reduction > $649,999.99
  assertion result.disability_reduction < $650,000.01

#[test]
declaration scope Test_W8CT05_Coder_Disability33:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Disability33:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals Between33And65
  definition result.senior_option equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $275,000.00
  assertion result.disability_reduction_exact = 275000.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.disability_reduction > $274,999.99
  assertion result.disability_reduction < $275,000.01

#[test]
declaration scope Test_W8CT05_Coder_Disability65:
  output result scope Isd_cataluna_inheritance_personal.CataloniaIsdInheritancePersonal

scope Test_W8CT05_Coder_Disability65:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.spouse_or_child equals false
  definition result.equivalent_spouse equals false
  definition result.parent_child_equivalence equals false
  definition result.ascending_link equals false
  definition result.mutual_support_equivalence equals false
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.senior_option equals false
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
  assertion result.disability_reduction = $650,000.00
  assertion result.disability_reduction_exact = 650000.0
  assertion result.senior_reduction = $0.00
  assertion result.senior_reduction_exact = 0.0
  assertion result.disability_reduction > $649,999.99
  assertion result.disability_reduction < $650,000.01
```
