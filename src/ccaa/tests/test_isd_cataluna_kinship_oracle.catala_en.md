> Using Isd_cataluna_kinship

# W8-CT-01 · Pareja, hijos y acogimiento

Los arts. 634-1 a 634-5 distinguen la pareja acreditada, los vínculos asimilados y la filiación natural o adoptiva.

```catala
#[test]
declaration scope Test_W8CT01_NoLink_Oracle:
  result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_NoLink_Oracle:
  definition result.stable_partnership_proven equals false
  definition result.partner_child_link equals false
  definition result.current_or_former_lawful_foster_care equals false
  definition result.child_by_adoption equals false
  definition result.natural_child equals false
  assertion (result.equivalent_spouse = false)
  assertion (result.parent_child_equivalence = false)
  assertion (result.child_link = false)
```

```catala
#[test]
declaration scope Test_W8CT01_StablePartnership_Oracle:
  result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_StablePartnership_Oracle:
  definition result.stable_partnership_proven equals true
  definition result.partner_child_link equals false
  definition result.current_or_former_lawful_foster_care equals false
  definition result.child_by_adoption equals false
  definition result.natural_child equals false
  assertion (result.equivalent_spouse = true)
  assertion (result.parent_child_equivalence = false)
  assertion (result.child_link = false)
```

```catala
#[test]
declaration scope Test_W8CT01_SpousesChild_Oracle:
  result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_SpousesChild_Oracle:
  definition result.stable_partnership_proven equals false
  definition result.partner_child_link equals true
  definition result.current_or_former_lawful_foster_care equals false
  definition result.child_by_adoption equals false
  definition result.natural_child equals false
  assertion (result.equivalent_spouse = false)
  assertion (result.parent_child_equivalence = true)
  assertion (result.child_link = true)
```

```catala
#[test]
declaration scope Test_W8CT01_LawfulFosterCare_Oracle:
  result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_LawfulFosterCare_Oracle:
  definition result.stable_partnership_proven equals false
  definition result.partner_child_link equals false
  definition result.current_or_former_lawful_foster_care equals true
  definition result.child_by_adoption equals false
  definition result.natural_child equals false
  assertion (result.equivalent_spouse = false)
  assertion (result.parent_child_equivalence = true)
  assertion (result.child_link = true)
```

```catala
#[test]
declaration scope Test_W8CT01_Adoption_Oracle:
  result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_Adoption_Oracle:
  definition result.stable_partnership_proven equals false
  definition result.partner_child_link equals false
  definition result.current_or_former_lawful_foster_care equals false
  definition result.child_by_adoption equals true
  definition result.natural_child equals false
  assertion (result.equivalent_spouse = false)
  assertion (result.parent_child_equivalence = false)
  assertion (result.child_link = true)
```

```catala
#[test]
declaration scope Test_W8CT01_NaturalChild_Oracle:
  result scope Isd_cataluna_kinship.CataloniaIsdKinship

scope Test_W8CT01_NaturalChild_Oracle:
  definition result.stable_partnership_proven equals false
  definition result.partner_child_link equals false
  definition result.current_or_former_lawful_foster_care equals false
  definition result.child_by_adoption equals false
  definition result.natural_child equals true
  assertion (result.equivalent_spouse = false)
  assertion (result.parent_child_equivalence = false)
  assertion (result.child_link = true)
```
