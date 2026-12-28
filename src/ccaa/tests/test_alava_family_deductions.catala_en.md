> Using Alava_family_deductions

# W2-VI-10 · Descendientes, discapacidad y fecha de referencia familiar · Coder

```catala
#[test]
declaration scope Test_VI10_ordinal_0:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_ordinal_0:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals []
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_ordinal_1:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_ordinal_1:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_ordinal_2:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_ordinal_2:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2005-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 2
  assertion result.descendant_ordinal_amount = $1,644.50
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $1,644.50
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_ordinal_3:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_ordinal_3:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2005-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2004-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 3
  assertion result.descendant_ordinal_amount = $3,176.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $3,176.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_ordinal_4:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_ordinal_4:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2005-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2004-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2003-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 4
  assertion result.descendant_ordinal_amount = $4,988.50
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $4,988.50
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_ordinal_5:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_ordinal_5:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2005-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2004-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2003-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2002-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 5
  assertion result.descendant_ordinal_amount = $7,354.60
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $7,354.60
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_ordinal_6:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_ordinal_6:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2005-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2004-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2003-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2002-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2001-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 6
  assertion result.descendant_ordinal_amount = $9,720.70
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $9,720.70
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_child_0:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_child_0:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2026-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $424.60
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $1,159.40
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_child_5:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_child_5:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2021-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $424.60
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $1,159.40
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_child_6:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_child_6:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2020-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $68.20
  assertion result.descendants_deduction = $803.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_child_7:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_child_7:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2019-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $68.20
  assertion result.descendants_deduction = $803.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_child_15:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_child_15:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2011-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $68.20
  assertion result.descendants_deduction = $803.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_child_16:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_child_16:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2010-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_child_17:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_child_17:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2009-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_child_29:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_child_29:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1997-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_child_30:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_child_30:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1996-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_child_31:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_child_31:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1995-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_other_0:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_other_0:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |2026-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 2
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_other_64:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_other_64:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |1962-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 2
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_other_65:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_other_65:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |1961-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 2
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,756.75
```

```catala
#[test]
declaration scope Test_VI10_other_66:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_other_66:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |1960-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 2
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,756.75
```

```catala
#[test]
declaration scope Test_VI10_date_6_14:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_6_14:
  definition result.accrual_date equals |2026-06-14|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2020-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $424.60
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $1,159.40
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_16_14:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_16_14:
  definition result.accrual_date equals |2026-06-14|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2010-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $68.20
  assertion result.descendants_deduction = $803.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_30_14:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_30_14:
  definition result.accrual_date equals |2026-06-14|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1996-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_31_14:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_31_14:
  definition result.accrual_date equals |2026-06-14|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1995-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_65_14:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_65_14:
  definition result.accrual_date equals |2026-06-14|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |1961-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_6_15:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_6_15:
  definition result.accrual_date equals |2026-06-15|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2020-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $68.20
  assertion result.descendants_deduction = $803.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_16_15:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_16_15:
  definition result.accrual_date equals |2026-06-15|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2010-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_30_15:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_30_15:
  definition result.accrual_date equals |2026-06-15|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1996-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_31_15:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_31_15:
  definition result.accrual_date equals |2026-06-15|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1995-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_65_15:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_65_15:
  definition result.accrual_date equals |2026-06-15|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |1961-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,464.54
```

```catala
#[test]
declaration scope Test_VI10_date_6_16:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_6_16:
  definition result.accrual_date equals |2026-06-16|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2020-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $68.20
  assertion result.descendants_deduction = $803.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_16_16:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_16_16:
  definition result.accrual_date equals |2026-06-16|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2010-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_30_16:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_30_16:
  definition result.accrual_date equals |2026-06-16|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1996-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_31_16:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_31_16:
  definition result.accrual_date equals |2026-06-16|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1995-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_date_65_16:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_date_65_16:
  definition result.accrual_date equals |2026-06-16|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |1961-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,464.54
```

```catala
#[test]
declaration scope Test_VI10_death:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_death:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2020-06-15|
      -- deceased_on: Present content |2026-05-31|
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: $0.00
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $424.60
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $1,159.40
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_disability_0:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_disability_0:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Taxpayer
      -- birth_date: |1986-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_disability_0_3299:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_disability_0_3299:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Taxpayer
      -- birth_date: |1986-06-15|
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
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_disability_0_33:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_disability_0_33:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Taxpayer
      -- birth_date: |1986-06-15|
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
      -- disability_percentage: 0.3300
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,025.64
```

```catala
#[test]
declaration scope Test_VI10_disability_0_3301:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_disability_0_3301:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Taxpayer
      -- birth_date: |1986-06-15|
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
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,025.64
```

```catala
#[test]
declaration scope Test_VI10_disability_0_6499:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_disability_0_6499:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Taxpayer
      -- birth_date: |1986-06-15|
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
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,025.64
```

```catala
#[test]
declaration scope Test_VI10_disability_0_65:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_disability_0_65:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Taxpayer
      -- birth_date: |1986-06-15|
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
      -- disability_percentage: 0.6500
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,464.54
```

```catala
#[test]
declaration scope Test_VI10_disability_0_6501:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_disability_0_6501:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Taxpayer
      -- birth_date: |1986-06-15|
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
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,464.54
```

```catala
#[test]
declaration scope Test_VI10_kinship_0:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_kinship_0:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Collateral
      -- birth_date: |1976-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 3
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $2,191.03
```

```catala
#[test]
declaration scope Test_VI10_kinship_3:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_kinship_3:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Collateral
      -- birth_date: |1976-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 3
      -- kinship_degree: 3
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $2,191.03
```

```catala
#[test]
declaration scope Test_VI10_kinship_4:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_kinship_4:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Collateral
      -- birth_date: |1976-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 3
      -- kinship_degree: 4
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $2,191.03
```

```catala
#[test]
declaration scope Test_VI10_kinship_5:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_kinship_5:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Collateral
      -- birth_date: |1976-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 3
      -- kinship_degree: 5
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_rural_0:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_rural_0:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2023-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals true
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals true
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $845.02
  assertion result.under_six_supplement = $424.60
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $1,269.62
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_rural_3999:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_rural_3999:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2023-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals true
  definition result.municipality_population equals 3999
  definition result.main_interests_in_municipality equals true
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $845.02
  assertion result.under_six_supplement = $424.60
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $1,269.62
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_rural_4000:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_rural_4000:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2023-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals true
  definition result.municipality_population equals 4000
  definition result.main_interests_in_municipality equals true
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $424.60
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $1,159.40
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_rural_4001:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_rural_4001:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2023-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals true
  definition result.municipality_population equals 4001
  definition result.main_interests_in_municipality equals true
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $424.60
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $1,159.40
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_no_interests:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_no_interests:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2017-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals true
  definition result.municipality_population equals 3999
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $68.20
  assertion result.descendants_deduction = $803.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_wage_0:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_wage_0:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_wage_15999_99:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_wage_15999_99:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_wage_16000:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_wage_16000:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_wage_16000_01:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_wage_16000_01:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_double_Ascendant_0:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_double_Ascendant_0:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Ascendant
      -- birth_date: |1960-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,464.54
```

```catala
#[test]
declaration scope Test_VI10_double_Other_0:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_double_Other_0:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |1960-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,464.54
```

```catala
#[test]
declaration scope Test_VI10_double_Ascendant_31999_99:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_double_Ascendant_31999_99:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Ascendant
      -- birth_date: |1960-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,464.54
```

```catala
#[test]
declaration scope Test_VI10_double_Other_31999_99:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_double_Other_31999_99:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |1960-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,464.54
```

```catala
#[test]
declaration scope Test_VI10_double_Ascendant_32000:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_double_Ascendant_32000:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Ascendant
      -- birth_date: |1960-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,464.54
```

```catala
#[test]
declaration scope Test_VI10_double_Other_32000:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_double_Other_32000:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |1960-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_double_Ascendant_32000_01:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_double_Ascendant_32000_01:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Ascendant
      -- birth_date: |1960-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_double_Other_32000_01:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_double_Other_32000_01:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Other
      -- birth_date: |1960-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_no_divisors:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_no_divisors:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2021-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 1
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 0
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_exclusive:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_exclusive:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2016-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $68.20
  assertion result.descendants_deduction = $803.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_joint:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_joint:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2021-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $367.40
  assertion result.under_six_supplement = $212.30
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $579.70
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_care:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_care:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Ascendant
      -- birth_date: |1944-06-15|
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
      -- disability_percentage: 0.6500
      -- dependency_grade: 3
      -- kinship_degree: 0
      -- eligible_residential_care_paid: true
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 2
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $1,095.52
```

```catala
#[test]
declaration scope Test_VI10_age_exception:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_age_exception:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1994-06-15|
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
      -- disability_percentage: 0.3300
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: false
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_mixed:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_mixed:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |1995-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Equivalent
      -- birth_date: |2023-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2016-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    };
    Alava_family_deductions.AlavaFamilyMember {
      -- relation: Spouse
      -- birth_date: |1981-06-15|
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
      -- disability_percentage: 0.4000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 2
  assertion result.descendant_ordinal_amount = $1,277.10
  assertion result.under_six_supplement = $212.30
  assertion result.school_age_supplement = $68.20
  assertion result.descendants_deduction = $1,557.60
  assertion result.disability_or_dependency_deduction = $1,025.64
```

```catala
#[test]
declaration scope Test_VI10_thirds:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_thirds:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2022-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $244.93
  assertion result.under_six_supplement = $141.53
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $386.47
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_negative_income:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_negative_income:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
      -- deceased_on: Absent
      -- coexists_with_taxpayer: true
      -- annual_non_exempt_income: (-$1.00)
      -- other_family_unit_above_minimum_wage: false
      -- files_own_tax_return: false
      -- must_file_tax_return: false
      -- entitled_ascendant_degree: true
      -- ascendants_sharing_the_deduction: 1
      -- judicial_support_exclusive: false
      -- judicial_support_shared: false
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 1
  assertion result.descendant_ordinal_amount = $734.80
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $734.80
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_files_own_tax_return:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_files_own_tax_return:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_must_file_tax_return:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_must_file_tax_return:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_other_family_unit_above_minimum_wage:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_other_family_unit_above_minimum_wage:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_entitled_ascendant_degree:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_entitled_ascendant_degree:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI10_coexists_with_taxpayer:
  output result scope Alava_family_deductions.AlavaFamilyDeductions

scope Test_VI10_coexists_with_taxpayer:
  definition result.accrual_date equals |2026-12-31|
  definition result.family_members equals
    [Alava_family_deductions.AlavaFamilyMember {
      -- relation: Descendant
      -- birth_date: |2006-06-15|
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
      -- disability_percentage: 0.0000
      -- dependency_grade: 0
      -- kinship_degree: 0
      -- eligible_residential_care_paid: false
      -- disability_deduction_assigned_here: true
      -- taxpayers_sharing_the_deduction: 1
    }]
  definition result.minimum_wage equals $16,000.00
  definition result.residence_in_alava_municipality equals false
  definition result.municipality_population equals 0
  definition result.main_interests_in_municipality equals false
  assertion result.eligible_descendants = 0
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.under_six_supplement = $0.00
  assertion result.school_age_supplement = $0.00
  assertion result.descendants_deduction = $0.00
  assertion result.disability_or_dependency_deduction = $0.00
```
