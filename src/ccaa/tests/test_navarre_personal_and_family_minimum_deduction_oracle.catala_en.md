> Using Navarre_personal_and_family_minimum_deduction
> Using Fiscal_types

# Oracle ciego W2-NA-30 — arts. 62.9.a) y 62.9.b)

Los importes esperados salen de la escala literal del art. 62.9. El aumento por rentas del mínimo personal es 1.280 hasta 17.500; después se resta 0,0904 por euro hasta 30.000; después se resta 0,075 por euro hasta 32.000. La base personal general es 1.084.

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_17500_Less_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_17500_Less_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $17,499.99
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_17500_Exact_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_17500_Exact_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $17,500.00
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_17500_More_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_17500_More_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $17,500.01
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_Zero_For_17500_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_Zero_For_17500_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $0.00
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_30000_Less_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_30000_Less_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $29,999.99
  assertion result.personal_minimum_deduction = $1,234.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_30000_Exact_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_30000_Exact_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $30,000.00
  assertion result.personal_minimum_deduction = $1,234.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_30000_More_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_30000_More_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $30,000.01
  assertion result.personal_minimum_deduction = $1,234.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_Zero_For_30000_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_Zero_For_30000_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $0.00
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_32000_Less_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_32000_Less_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $31,999.99
  assertion result.personal_minimum_deduction = $1,084.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_32000_Exact_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_32000_Exact_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $32,000.00
  assertion result.personal_minimum_deduction = $1,084.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_32000_More_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_32000_More_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $32,000.01
  assertion result.personal_minimum_deduction = $1,084.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Personal_Income_Zero_For_32000_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Personal_Income_Zero_For_32000_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals $0.00
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Family_Income_Zero_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Family_Income_Zero_Oracle:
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
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $676.20
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Family_Income_20000_Less_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Family_Income_20000_Less_Oracle:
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
  definition result.taxpayer_income_including_exempt equals $19,999.99
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $676.20
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Family_Income_20000_Exact_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Family_Income_20000_Exact_Oracle:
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
  definition result.taxpayer_income_including_exempt equals $20,000.00
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $676.20
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Family_Income_20000_More_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Family_Income_20000_More_Oracle:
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
  definition result.taxpayer_income_including_exempt equals $20,000.01
  definition result.taxpayers_sharing_deduction equals 1
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.descendants_deduction = $676.20
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Negative_Income_Edge_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarrePersonalMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Negative_Income_Edge_Oracle:
  definition result.taxpayer_completed_age equals 40
  definition result.disability_level equals None
  definition result.taxpayer_income equals -$1.00
  assertion result.personal_minimum_deduction = $2,364.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA30_Zero_Sharing_Divisor_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Zero_Sharing_Divisor_Oracle:
  definition result.ascendant_completed_age equals 65
  definition result.ascendant_income equals $0.00
  definition result.ascendant_gives_right_to_disability_deduction equals false
  definition result.descendant_completed_age equals 20
  definition result.descendant_ordinal equals 0
  definition result.descendant_income equals $0.00
  definition result.descendant_under_three_or_adopted equals false
  definition result.international_adoption equals false
  definition result.relative_disability_level equals None
  definition result.relative_income equals $0.00
  definition result.taxpayer_income_including_exempt equals $10,000.00
  definition result.taxpayers_sharing_deduction equals 0
  definition result.closest_degree_holder_income equals $10,000.01
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.iprem equals $10,000.00
  assertion result.ascendants_deduction = $264.00
  assertion result.descendants_deduction = $676.20
```

```catala
#[test]
declaration scope Test_Oracle_NA30_Family_Minimum_Degree_Priority_Blocks_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_Oracle_NA30_Family_Minimum_Degree_Priority_Blocks_Oracle:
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
declaration scope Test_Oracle_Navarre_W2NA30_Closest_Degree_Positive_At_IPREM_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Closest_Degree_Positive_At_IPREM_Oracle:
  # Art. 62.9.b): rentas positivas iguales al IPREM permiten pasar al grado siguiente.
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
declaration scope Test_Oracle_Navarre_W2NA30_Closest_Degree_Positive_Over_IPREM_Oracle:
  output result scope Navarre_personal_and_family_minimum_deduction.NavarreFamilyMinimumDeduction
scope Test_Oracle_Navarre_W2NA30_Closest_Degree_Positive_Over_IPREM_Oracle:
  # Art. 62.9.b): rentas superiores al IPREM mantienen la prelación del grado más cercano.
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
