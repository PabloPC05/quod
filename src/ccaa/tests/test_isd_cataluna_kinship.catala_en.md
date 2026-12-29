> Using Isd_cataluna_kinship

# W8-CT-01 · Pruebas de CataloniaIsdKinship

```catala
#[test]
declaration scope Test_W8CT01_Coder_NoLink:
  output result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_Coder_NoLink:
  definition result.stable_partnership_proven equals false
  definition result.partner_child_link equals false
  definition result.current_or_former_lawful_foster_care equals false
  definition result.child_by_adoption equals false
  definition result.natural_child equals false
  assertion result.equivalent_spouse = false
  assertion result.parent_child_equivalence = false
  assertion result.child_link = false

#[test]
declaration scope Test_W8CT01_Coder_Partner:
  output result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_Coder_Partner:
  definition result.stable_partnership_proven equals true
  definition result.partner_child_link equals false
  definition result.current_or_former_lawful_foster_care equals false
  definition result.child_by_adoption equals false
  definition result.natural_child equals false
  assertion result.equivalent_spouse = true
  assertion result.parent_child_equivalence = false
  assertion result.child_link = false

#[test]
declaration scope Test_W8CT01_Coder_Stepchild:
  output result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_Coder_Stepchild:
  definition result.stable_partnership_proven equals false
  definition result.partner_child_link equals true
  definition result.current_or_former_lawful_foster_care equals false
  definition result.child_by_adoption equals false
  definition result.natural_child equals false
  assertion result.equivalent_spouse = false
  assertion result.parent_child_equivalence = true
  assertion result.child_link = true

#[test]
declaration scope Test_W8CT01_Coder_FormerFosterChild:
  output result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_Coder_FormerFosterChild:
  definition result.stable_partnership_proven equals false
  definition result.partner_child_link equals false
  definition result.current_or_former_lawful_foster_care equals true
  definition result.child_by_adoption equals false
  definition result.natural_child equals false
  assertion result.equivalent_spouse = false
  assertion result.parent_child_equivalence = true
  assertion result.child_link = true

#[test]
declaration scope Test_W8CT01_Coder_Adoption:
  output result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_Coder_Adoption:
  definition result.stable_partnership_proven equals false
  definition result.partner_child_link equals false
  definition result.current_or_former_lawful_foster_care equals false
  definition result.child_by_adoption equals true
  definition result.natural_child equals false
  assertion result.equivalent_spouse = false
  assertion result.parent_child_equivalence = false
  assertion result.child_link = true

#[test]
declaration scope Test_W8CT01_Coder_NaturalChild:
  output result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_Coder_NaturalChild:
  definition result.stable_partnership_proven equals false
  definition result.partner_child_link equals false
  definition result.current_or_former_lawful_foster_care equals false
  definition result.child_by_adoption equals false
  definition result.natural_child equals true
  assertion result.equivalent_spouse = false
  assertion result.parent_child_equivalence = false
  assertion result.child_link = true
```
