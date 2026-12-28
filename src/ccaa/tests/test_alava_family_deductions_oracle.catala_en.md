> Using Alava_family_deductions

# W2-VI-10 · Descendientes, discapacidad y fecha de referencia familiar

ADR 081 · CCAA_ALAVA 79 · CCAA_ALAVA 82 · CCAA_ALAVA 84

```catala
#[test]
declaration scope Test_Alava_10_Ordinal0_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Ordinal0_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals []
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Ordinal1_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Ordinal1_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Ordinal2_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Ordinal2_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2004-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 2)
  assertion (result.descendant_ordinal_amount = $1,644.50)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $1,644.50)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Ordinal3_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Ordinal3_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2004-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2005-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 3)
  assertion (result.descendant_ordinal_amount = $3,176.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $3,176.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Ordinal4_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Ordinal4_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2004-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2005-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 4)
  assertion (result.descendant_ordinal_amount = $4,988.50)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $4,988.50)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Ordinal5_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Ordinal5_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2004-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2005-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2007-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 5)
  assertion (result.descendant_ordinal_amount = $7,354.60)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $7,354.60)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Ordinal6_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Ordinal6_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2004-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2005-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2007-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2008-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 6)
  assertion (result.descendant_ordinal_amount = $9,720.70)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $9,720.70)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age6Eve_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age6Eve_Oracle:
  definition result.accrual_date equals |2026-06-29|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2020-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $424.60)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $1,159.40)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age6Birthday_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age6Birthday_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2020-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $68.20)
  assertion (result.descendants_deduction = $803.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age6After_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age6After_Oracle:
  definition result.accrual_date equals |2026-07-01|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2020-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $68.20)
  assertion (result.descendants_deduction = $803.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age16Eve_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age16Eve_Oracle:
  definition result.accrual_date equals |2026-06-29|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2010-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $68.20)
  assertion (result.descendants_deduction = $803.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age16Birthday_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age16Birthday_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2010-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age16After_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age16After_Oracle:
  definition result.accrual_date equals |2026-07-01|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2010-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age30Eve_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age30Eve_Oracle:
  definition result.accrual_date equals |2026-06-29|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |1996-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age30Birthday_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age30Birthday_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |1996-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age30After_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age30After_Oracle:
  definition result.accrual_date equals |2026-07-01|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |1996-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age31Eve_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age31Eve_Oracle:
  definition result.accrual_date equals |2026-06-29|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |1995-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age31Birthday_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age31Birthday_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |1995-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age31After_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age31After_Oracle:
  definition result.accrual_date equals |2026-07-01|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |1995-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age65Eve_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age65Eve_Oracle:
  definition result.accrual_date equals |2026-06-29|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Other
      -- birth_date: |1961-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.33
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Age65Birthday_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age65Birthday_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Other
      -- birth_date: |1961-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.33
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,025.64)

#[test]
declaration scope Test_Alava_10_Age65After_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Age65After_Oracle:
  definition result.accrual_date equals |2026-07-01|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Other
      -- birth_date: |1961-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.33
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,025.64)

#[test]
declaration scope Test_Alava_10_Newborn_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Newborn_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2026-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $424.60)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $1,159.40)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_DeathBeforeBirthday_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_DeathBeforeBirthday_Oracle:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2020-06-30|
      -- deceased_on: Present content |2026-06-29|
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $424.60)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $1,159.40)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_DeathOnBirthday_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_DeathOnBirthday_Oracle:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2020-06-30|
      -- deceased_on: Present content |2026-06-30|
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $68.20)
  assertion (result.descendants_deduction = $803.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_MixedAges_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_MixedAges_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2011-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2021-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 2)
  assertion (result.descendant_ordinal_amount = $1,644.50)
  assertion (result.under_six_supplement = $424.60)
  assertion (result.school_age_supplement = $68.20)
  assertion (result.descendants_deduction = $2,137.30)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Population0_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Population0_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2023-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals true
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals true
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $845.02)
  assertion (result.under_six_supplement = $424.60)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $1,269.62)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Population3999_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Population3999_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2023-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals true
  definition result.municipality_population equals 3999
  definition result.main_interests_in_municipality equals true
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $845.02)
  assertion (result.under_six_supplement = $424.60)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $1,269.62)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Population4000_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Population4000_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2023-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals true
  definition result.municipality_population equals 4000
  definition result.main_interests_in_municipality equals true
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $424.60)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $1,159.40)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Population4001_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Population4001_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2023-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals true
  definition result.municipality_population equals 4001
  definition result.main_interests_in_municipality equals true
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $424.60)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $1,159.40)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_InterestsElsewhere_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_InterestsElsewhere_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals true
  definition result.municipality_population equals 3999
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_ResidenceElsewhere_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_ResidenceElsewhere_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 3999
  definition result.main_interests_in_municipality equals true
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

# (734.80 + 68.20) / 3 = 267.666…
#[test]
declaration scope Test_Alava_10_SharedThirds_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_SharedThirds_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2012-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 3
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $244.93)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $22.73)
  assertion (result.descendants_deduction = $267.67)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_ZeroAscendants_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_ZeroAscendants_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2022-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 0
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_JudicialExclusive_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_JudicialExclusive_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: false
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 0
      -- judicial_support_exclusive: true
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_JudicialShared_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_JudicialShared_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: false
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 0
      -- judicial_support_exclusive: false
      -- judicial_support_shared: true
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $367.40)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $367.40)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_FilterOtherFamilyUnitAboveMinimumWage_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_FilterOtherFamilyUnitAboveMinimumWage_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: true
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_FilterFilesOwnTaxReturn_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_FilterFilesOwnTaxReturn_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: true
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_FilterMustFileTaxReturn_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_FilterMustFileTaxReturn_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: true
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_FilterEntitledAscendantDegree_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_FilterEntitledAscendantDegree_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: false
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_FilterCoexistsWithTaxpayer_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_FilterCoexistsWithTaxpayer_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2003-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: false
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Equivalent_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Equivalent_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Equivalent
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_NegativeIncome_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_NegativeIncome_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: -$1.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_MinimumWageBelow_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_MinimumWageBelow_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $15,999.99
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_MinimumWageAt_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_MinimumWageAt_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $16,000.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_MinimumWageAbove_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_MinimumWageAbove_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $16,000.01
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_AscendantBelow_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_AscendantBelow_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Ascendant
      -- birth_date: |1950-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $31,999.99
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.65
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,464.54)

#[test]
declaration scope Test_Alava_10_OtherBelow_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_OtherBelow_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Other
      -- birth_date: |1950-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $31,999.99
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.65
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,464.54)

#[test]
declaration scope Test_Alava_10_AscendantAt_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_AscendantAt_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Ascendant
      -- birth_date: |1950-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $32,000.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.65
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,464.54)

#[test]
declaration scope Test_Alava_10_OtherAt_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_OtherAt_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Other
      -- birth_date: |1950-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $32,000.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.65
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_AscendantAbove_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_AscendantAbove_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Ascendant
      -- birth_date: |1950-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $32,000.01
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.65
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_OtherAbove_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_OtherAbove_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Other
      -- birth_date: |1950-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $32,000.01
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.65
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Disability33Below_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Disability33Below_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Taxpayer
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.3299
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_Disability33At_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Disability33At_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Taxpayer
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.33
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,025.64)

#[test]
declaration scope Test_Alava_10_Disability33Above_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Disability33Above_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Taxpayer
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.3301
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,025.64)

#[test]
declaration scope Test_Alava_10_Disability65Below_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Disability65Below_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Taxpayer
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.6499
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,025.64)

#[test]
declaration scope Test_Alava_10_Disability65At_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Disability65At_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Taxpayer
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.65
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,464.54)

#[test]
declaration scope Test_Alava_10_Disability65Above_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Disability65Above_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Taxpayer
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.6501
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,464.54)

#[test]
declaration scope Test_Alava_10_Dependency1_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Dependency1_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Spouse
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $50,000.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.33
      -- dependency_grade: 1
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,464.54)

#[test]
declaration scope Test_Alava_10_Dependency2_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Dependency2_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Spouse
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $50,000.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.33
      -- dependency_grade: 2
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,756.75)

#[test]
declaration scope Test_Alava_10_Dependency3_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Dependency3_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Spouse
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $50,000.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.33
      -- dependency_grade: 3
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $2,191.03)

#[test]
declaration scope Test_Alava_10_Collateral3_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Collateral3_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Collateral
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 1
      -- kinship_degree: 3
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,464.54)

#[test]
declaration scope Test_Alava_10_Collateral4_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Collateral4_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Collateral
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 1
      -- kinship_degree: 4
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $1,464.54)

#[test]
declaration scope Test_Alava_10_Collateral5_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_Collateral5_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Collateral
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 1
      -- kinship_degree: 5
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_OlderDescendant_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_OlderDescendant_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |1990-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.33
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $1,025.64)

#[test]
declaration scope Test_Alava_10_AssignedElsewhere_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_AssignedElsewhere_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |1990-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.33
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: false
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $734.80)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $734.80)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_ResidentialCare_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_ResidentialCare_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Ascendant
      -- birth_date: |1950-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: false
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 2
      -- kinship_degree: 1
      -- eligible_residential_care_paid: true
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 2
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $878.38)

#[test]
declaration scope Test_Alava_10_NoEligibleCare_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_NoEligibleCare_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Ascendant
      -- birth_date: |1950-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: false
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 2
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_ZeroTaxpayers_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_ZeroTaxpayers_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Ascendant
      -- birth_date: |1950-01-01|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0
      -- dependency_grade: 2
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 0
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 0)
  assertion (result.descendant_ordinal_amount = $0.00)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $0.00)
  assertion (result.disability_or_dependency_deduction = $0.00)

#[test]
declaration scope Test_Alava_10_SeparateShares_Oracle:
  result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_Alava_10_SeparateShares_Oracle:
  definition result.accrual_date equals |2026-06-30|
  definition result.family_members equals [
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Alava_family_deductions.AlavaFamilyRelation.Descendant
      -- birth_date: |2006-06-30|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 2
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.65
      -- dependency_grade: 0
      -- kinship_degree: 1
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 3
    }
  ]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion (result.eligible_descendants = 1)
  assertion (result.descendant_ordinal_amount = $367.40)
  assertion (result.under_six_supplement = $0.00)
  assertion (result.school_age_supplement = $0.00)
  assertion (result.descendants_deduction = $367.40)
  assertion (result.disability_or_dependency_deduction = $488.18)
```
