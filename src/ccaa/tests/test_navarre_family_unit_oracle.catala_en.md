> Using Navarre_family_unit

# Oracle ciego W2-NA-43 — arts. 70, 71 y 72

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Empty_Unit_Oracle:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Empty_Unit_Oracle:
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 0
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Absent
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_type = SpousesAndChildren
  assertion result.family_unit_member_count = 2
  assertion result.joint_filing_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Singleton_No_Children_Oracle:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Singleton_No_Children_Oracle:
  definition result.marital_status equals LegallySeparatedOrSingle
  definition result.children_minor_or_with_curatorship_count equals 0
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Absent
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_type = SingleParentAndChildren
  assertion result.family_unit_member_count = 1
  assertion result.joint_filing_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Not_All_Elect_Oracle:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Not_All_Elect_Oracle:
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Absent
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals false
  assertion result.family_unit_type = SpousesAndChildren
  assertion result.family_unit_member_count = 3
  assertion result.joint_filing_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Death_December_30_Oracle:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Death_December_30_Oracle:
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Present content |2026-12-30|
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_type = SpousesAndChildren
  assertion result.family_unit_member_count = 2
  assertion result.joint_filing_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Death_December_31_Oracle:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Death_December_31_Oracle:
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Present content |2026-12-31|
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_type = SpousesAndChildren
  assertion result.family_unit_member_count = 2
  assertion result.joint_filing_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Two_Independent_Children_Oracle:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Two_Independent_Children_Oracle:
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 3
  definition result.children_living_independently_with_consent_count equals 2
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Absent
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals false
  definition result.all_members_wish_joint_filing equals false
  assertion result.family_unit_member_count = 3
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA43_Death_Survivor_Remarried_Oracle:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_Oracle_Navarre_W2NA43_Death_Survivor_Remarried_Oracle:
  # Art. 71.3: el matrimonio del supérstite antes de terminar el año excluye la conjunta.
  definition result.marital_status equals MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Present content |2026-03-01|
  definition result.surviving_spouse_remarried_before_year_end equals true
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.joint_filing_applies = false
```
