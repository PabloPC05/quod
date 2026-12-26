> Using Navarre_family_unit

# W2-NA-43 — Unidad familiar, fallecimiento y opción conjunta

```catala
#[test]
declaration scope Test_NA43_Unit_Married:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_NA43_Unit_Married:
  definition result.marital_status equals Navarre_family_unit.NavarreMaritalStatus.MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 2
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Absent
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_type = Navarre_family_unit.NavarreFamilyUnitType.SpousesAndChildren
  assertion result.family_unit_member_count = 4
  assertion result.joint_filing_applies
```

```catala
#[test]
declaration scope Test_NA43_Unit_Stable_Partner:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_NA43_Unit_Stable_Partner:
  definition result.marital_status equals Navarre_family_unit.NavarreMaritalStatus.StablePartner
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 1
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Absent
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals false
  assertion result.family_unit_type = Navarre_family_unit.NavarreFamilyUnitType.StablePartnerAndChildren
  assertion result.family_unit_member_count = 2
  assertion not result.joint_filing_applies
```

```catala
#[test]
declaration scope Test_NA43_Unit_Single_Parent:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_NA43_Unit_Single_Parent:
  definition result.marital_status equals Navarre_family_unit.NavarreMaritalStatus.LegallySeparatedOrSingle
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 1
  definition result.judicial_custody_count equals 1
  definition result.member_death_date equals Absent
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_type = Navarre_family_unit.NavarreFamilyUnitType.SingleParentAndChildren
  assertion result.family_unit_member_count = 4
  assertion result.joint_filing_applies
```

```catala
#[test]
declaration scope Test_NA43_Death_On_Year_End:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_NA43_Death_On_Year_End:
  definition result.marital_status equals Navarre_family_unit.NavarreMaritalStatus.MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Present content |2026-12-31|
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_member_count = 2
```

```catala
#[test]
declaration scope Test_NA43_Death_Before_Year_End:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_NA43_Death_Before_Year_End:
  definition result.marital_status equals Navarre_family_unit.NavarreMaritalStatus.MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Present content |2026-12-30|
  definition result.surviving_spouse_remarried_before_year_end equals false
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion result.family_unit_member_count = 2
```

```catala
#[test]
declaration scope Test_NA43_Two_Independent_Children:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_NA43_Two_Independent_Children:
  definition result.marital_status equals Navarre_family_unit.NavarreMaritalStatus.MarriedNotLegallySeparated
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
declaration scope Test_NA43_Death_Survivor_Remarried:
  output result scope Navarre_family_unit.NavarreFamilyUnit
scope Test_NA43_Death_Survivor_Remarried:
  definition result.marital_status equals Navarre_family_unit.NavarreMaritalStatus.MarriedNotLegallySeparated
  definition result.children_minor_or_with_curatorship_count equals 1
  definition result.children_living_independently_with_consent_count equals 0
  definition result.guardianship_or_foster_care_count equals 0
  definition result.judicial_custody_count equals 0
  definition result.member_death_date equals Present content |2026-03-01|
  definition result.surviving_spouse_remarried_before_year_end equals true
  definition result.joint_filing_elected equals true
  definition result.all_members_wish_joint_filing equals true
  assertion not result.joint_filing_applies
```
