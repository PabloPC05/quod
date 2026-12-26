> Using Bizkaia_descendants_deduction

# Tests del Coder — W2-BI-18

```catala
#[test]
declaration scope Test_BI18_empty:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_empty:
  definition result.descendants equals []
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.descendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI18_first_child_under_six:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_first_child_under_six:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 5 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $682.00
  assertion result.descendants_deduction = $1,076.00
```

```catala
#[test]
declaration scope Test_BI18_age_6_no_complement:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_age_6_no_complement:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 6 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $682.00
```

```catala
#[test]
declaration scope Test_BI18_age_over_30_without_disability:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_age_over_30_without_disability:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 31 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI18_age_over_30_disability_exception:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_age_over_30_disability_exception:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 31 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: true -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $682.00
```

```catala
#[test]
declaration scope Test_BI18_income_disqualifies:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_income_disqualifies:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 18 -- coexists_with_taxpayer: true -- income_above_minimum_wage: true -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI18_zero_divisor_is_clamped:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_zero_divisor_is_clamped:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 0
  assertion result.descendants_deduction = $682.00
```

```catala
#[test]
declaration scope Test_BI18_age_29:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_age_29:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 29 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $682.00
  assertion result.descendants_deduction = $682.00
```

```catala
#[test]
declaration scope Test_BI18_age_30:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_age_30:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 30 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $682.00
  assertion result.descendants_deduction = $682.00
```

```catala
#[test]
declaration scope Test_BI18_ordinal_2:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_ordinal_2:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $844.00
  assertion result.descendants_deduction = $1,526.00
```

```catala
#[test]
declaration scope Test_BI18_ordinal_3:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_ordinal_3:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $1,421.00
  assertion result.descendants_deduction = $2,947.00
```

```catala
#[test]
declaration scope Test_BI18_ordinal_4:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_ordinal_4:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $1,680.00
  assertion result.descendants_deduction = $4,627.00
```

```catala
#[test]
declaration scope Test_BI18_ordinal_5:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_ordinal_5:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $2,195.00
  assertion result.descendants_deduction = $6,822.00
```

```catala
#[test]
declaration scope Test_BI18_ordinal_6:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_BI18_ordinal_6:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $15,000.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $2,195.00
  assertion result.descendants_deduction = $9,017.00
```

```catala
#[test]
declaration scope Test_BI18_alimony_cap:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_cap:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $10,000.00 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $204.60
```

```catala
#[test]
declaration scope Test_BI18_negative_alimony:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_negative_alimony:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: -$10.00 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $0.00
```

## Fronteras de importes de los artículos 79 y 80

```catala
#[test]
declaration scope Test_BI18_alimony_payment_681_99:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_681_99:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $681.99 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $102.30
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_682:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_682:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $682.00 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $102.30
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_682_01:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_682_01:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $682.01 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $102.30
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_843_99:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_843_99:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $843.99 -- alimony_ordinal_amount: $844.00 }]
  assertion result.alimony_deduction = $126.60
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_844:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_844:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $844.00 -- alimony_ordinal_amount: $844.00 }]
  assertion result.alimony_deduction = $126.60
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_844_01:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_844_01:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $844.01 -- alimony_ordinal_amount: $844.00 }]
  assertion result.alimony_deduction = $126.60
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_1420_99:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_1420_99:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,420.99 -- alimony_ordinal_amount: $1,421.00 }]
  assertion result.alimony_deduction = $213.15
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_1421:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_1421:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,421.00 -- alimony_ordinal_amount: $1,421.00 }]
  assertion result.alimony_deduction = $213.15
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_1421_01:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_1421_01:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,421.01 -- alimony_ordinal_amount: $1,421.00 }]
  assertion result.alimony_deduction = $213.15
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_1679_99:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_1679_99:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,679.99 -- alimony_ordinal_amount: $1,680.00 }]
  assertion result.alimony_deduction = $252.00
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_1680:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_1680:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,680.00 -- alimony_ordinal_amount: $1,680.00 }]
  assertion result.alimony_deduction = $252.00
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_1680_01:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_1680_01:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,680.01 -- alimony_ordinal_amount: $1,680.00 }]
  assertion result.alimony_deduction = $252.00
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_2194_99:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_2194_99:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,194.99 -- alimony_ordinal_amount: $2,195.00 }]
  assertion result.alimony_deduction = $329.25
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_2195:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_2195:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,195.00 -- alimony_ordinal_amount: $2,195.00 }]
  assertion result.alimony_deduction = $329.25
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_2195_01:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_2195_01:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,195.01 -- alimony_ordinal_amount: $2,195.00 }]
  assertion result.alimony_deduction = $329.25
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_393_99:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_393_99:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $393.99 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $59.10
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_394:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_394:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $394.00 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $59.10
```

```catala
#[test]
declaration scope Test_BI18_alimony_payment_394_01:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_BI18_alimony_payment_394_01:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 20 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $394.01 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $59.10
```

```catala

#[test]
declaration scope Test_BI18_Alimony_Per_Descendant_Ordinal_Caps:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction
scope Test_BI18_Alimony_Per_Descendant_Ordinal_Caps:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,000.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 12 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,000.00 -- alimony_ordinal_amount: $844.00 }]
  assertion result.alimony_deduction = $457.80
```
