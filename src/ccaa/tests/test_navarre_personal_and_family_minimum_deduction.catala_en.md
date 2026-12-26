> Using Navarre_personal_and_family_minimum_deduction
> Using Fiscal_types

# W2-NA-30 — Fronteras monetarias y clases de entrada

```catala
#[test]
declaration scope Test_NA30_Personal_17500_Below:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_17500_Below:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $17,499.99
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_17500_At:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_17500_At:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $17,500.00
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_17500_Above:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_17500_Above:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $17,500.01
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_30000_Below:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_30000_Below:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $29,999.99
  assertion result.personal_minimum_deduction = $1,234.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_30000_At:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_30000_At:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $30,000.00
  assertion result.personal_minimum_deduction = $1,234.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_30000_Above:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_30000_Above:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $30,000.01
  assertion result.personal_minimum_deduction = $1,234.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_32000_Below:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_32000_Below:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $31,999.99
  assertion result.personal_minimum_deduction = $1,084.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_32000_At:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_32000_At:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $32,000.00
  assertion result.personal_minimum_deduction = $1,084.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_32000_Above:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_32000_Above:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $32,000.01
  assertion result.personal_minimum_deduction = $1,084.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_17500_Zero:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_17500_Zero:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $0.00
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_30000_Zero:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_30000_Zero:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $0.00
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_NA30_Personal_32000_Zero:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Personal_32000_Zero:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $0.00
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_NA30_Family_20000_Zero:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Family_20000_Zero:
  definition result.ascendant_completed_age equals 0
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 10
  definition result.descendant_ordinal equals 1
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $676.20
```

```catala
#[test]
declaration scope Test_NA30_Family_20000_Below:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Family_20000_Below:
  definition result.ascendant_completed_age equals 0
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 10
  definition result.descendant_ordinal equals 1
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $19,999.99
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $676.20
```

```catala
#[test]
declaration scope Test_NA30_Family_20000_At:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Family_20000_At:
  definition result.ascendant_completed_age equals 0
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 10
  definition result.descendant_ordinal equals 1
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $20,000.00
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $676.20
```

```catala
#[test]
declaration scope Test_NA30_Family_20000_Above:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Family_20000_Above:
  definition result.ascendant_completed_age equals 0
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 10
  definition result.descendant_ordinal equals 1
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $20,000.01
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $676.20
```

```catala
#[test]
declaration scope Test_NA30_Family_30000_Below:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Family_30000_Below:
  definition result.ascendant_completed_age equals 0
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 10
  definition result.descendant_ordinal equals 1
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $29,999.99
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $555.45
```

```catala
#[test]
declaration scope Test_NA30_Family_30000_At:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Family_30000_At:
  definition result.ascendant_completed_age equals 0
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 10
  definition result.descendant_ordinal equals 1
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $30,000.00
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $555.45
```

```catala
#[test]
declaration scope Test_NA30_Family_30000_Above:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Family_30000_Above:
  definition result.ascendant_completed_age equals 0
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 10
  definition result.descendant_ordinal equals 1
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $30,000.01
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $483.00
```

```catala
#[test]
declaration scope Test_NA30_Zero_Divisor_Is_Protected:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Zero_Divisor_Is_Protected:
  definition result.ascendant_completed_age equals 65
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 10
  definition result.descendant_ordinal equals 0
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $0.00
  definition result.taxpayers_sharing_deduction equals 0
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.ascendants_deduction = $264.00
```

```catala
#[test]
declaration scope Test_NA30_Negative_Income_Is_Bounded_By_Threshold:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_NA30_Negative_Income_Is_Bounded_By_Threshold:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals -$0.01
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_NA30_Family_Minimum_Degree_Priority_Blocks:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Family_Minimum_Degree_Priority_Blocks:
  definition result.ascendant_completed_age equals 75
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 10
  definition result.descendant_ordinal equals 1
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals false
  definition result.iprem equals $10,000.00
  assertion result.family_minimum_deduction = $0.00
```

```catala
#[test]
declaration scope Test_NA30_Closest_Degree_Positive_At_IPREM:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Closest_Degree_Positive_At_IPREM:
  definition result.ascendant_completed_age equals 64
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 20
  definition result.descendant_ordinal equals 1
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.00
  definition result.taxpayer_is_closest_degree_holder equals false
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $676.20
```

```catala
#[test]
declaration scope Test_NA30_Closest_Degree_Positive_Over_IPREM:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_NA30_Closest_Degree_Positive_Over_IPREM:
  definition result.ascendant_completed_age equals 64
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 20
  definition result.descendant_ordinal equals 1
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals false
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $0.00
```
