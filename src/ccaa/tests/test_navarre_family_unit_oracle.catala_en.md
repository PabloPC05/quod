> Using Navarre_family_unit

# Oracle ciego W2-NA-43 — arts. 70, 71 y 72

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Empty_Unit:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Empty_Unit:
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 0
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Absent
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_type = SpousesAndChildren
  assertion result.family_unit_member_count = 2
  assertion result.joint_filing_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Singleton_No_Children:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Singleton_No_Children:
  definition result.marital_status equals LegallySeparatedOrSingle
  definition result.children_minor_or_with_curatorship_count equals 0
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Absent
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_type = SingleParentAndChildren
  assertion result.family_unit_member_count = 1
  assertion result.joint_filing_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Not_All_Elect:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Not_All_Elect:
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Absent
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals false
  assertion result.family_unit_type = SpousesAndChildren
  assertion result.family_unit_member_count = 3
  assertion result.joint_filing_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Death_December_30:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Death_December_30:
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Present content |2026-12-30|
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_type = SpousesAndChildren
  assertion result.family_unit_member_count = 2
  assertion result.joint_filing_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Death_December_31:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Death_December_31:
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Present content |2026-12-31|
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_type = SpousesAndChildren
  assertion result.family_unit_member_count = 2
  assertion result.joint_filing_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Two_Independent_Children:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Two_Independent_Children:
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 3
  definition result.children_living_independently_with_consent_count equals 2
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Absent
  definition result.joint_filing_elected equals false
  definition result.all_members_wish_joint_filing equals false
  assertion result.family_unit_member_count = 3
```
