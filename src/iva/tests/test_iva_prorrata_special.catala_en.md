> Using Iva_prorrata_special

# Tests (Coder) — W4-IVA-10

## Artículo 105: porcentaje provisional, definitivo e interrupción

```catala
#[test]
declaration scope Test_W4IVA10_Activity_Start_Takes_Precedence:
  output result scope Iva_prorrata_special.IvaProvisionalProrrataPercentage
scope Test_W4IVA10_Activity_Start_Takes_Precedence:
  definition result.previous_year_definitive_percentage equals Present content 75
  definition result.significant_circumstances_altering_the_percentage equals true
  definition result.requested_provisional_percentage equals Present content 40
  definition result.activity_start_provisional_percentage equals Present content 0
  assertion result.provisional_deduction_percentage = Present content 0
  assertion result.provisional_percentage_is_the_previous_definitive = false
```

```catala
#[test]
declaration scope Test_W4IVA10_Requested_Provisional_Percentage:
  output result scope Iva_prorrata_special.IvaProvisionalProrrataPercentage
scope Test_W4IVA10_Requested_Provisional_Percentage:
  definition result.previous_year_definitive_percentage equals Present content 75
  definition result.significant_circumstances_altering_the_percentage equals true
  definition result.requested_provisional_percentage equals Present content 100
  definition result.activity_start_provisional_percentage equals Absent
  assertion result.provisional_deduction_percentage = Present content 100
  assertion result.provisional_percentage_is_the_previous_definitive = false
```

```catala
#[test]
declaration scope Test_W4IVA10_Previous_Definitive_Percentage_Retained:
  output result scope Iva_prorrata_special.IvaProvisionalProrrataPercentage
scope Test_W4IVA10_Previous_Definitive_Percentage_Retained:
  definition result.previous_year_definitive_percentage equals Present content 63
  definition result.significant_circumstances_altering_the_percentage equals false
  definition result.requested_provisional_percentage equals Present content 80
  definition result.activity_start_provisional_percentage equals Absent
  assertion result.provisional_deduction_percentage = Present content 63
  assertion result.provisional_percentage_is_the_previous_definitive = true
```

```catala
#[test]
declaration scope Test_W4IVA10_Definitive_Zero_Percent_And_Regularisation:
  output result scope Iva_prorrata_special.IvaDefinitiveProrrataAndRegularisation
scope Test_W4IVA10_Definitive_Zero_Percent_And_Regularisation:
  definition result.definitive_deduction_percentage equals 0
  definition result.provisional_percentage_applied equals Present content 100
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0
  assertion result.definitive_deduction_amount = $0
  assertion result.provisional_regularisation_amount = -$1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA10_Definitive_One_Hundred_Percent:
  output result scope Iva_prorrata_special.IvaDefinitiveProrrataAndRegularisation
scope Test_W4IVA10_Definitive_One_Hundred_Percent:
  definition result.definitive_deduction_percentage equals 100
  definition result.provisional_percentage_applied equals Present content 99
  definition result.supported_quotas_amount equals $100.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0
  assertion result.definitive_deduction_amount = $100.00
  assertion result.provisional_regularisation_amount = $1.00
```

```catala
#[test]
declaration scope Test_W4IVA10_Negative_Quotas_Floored:
  output result scope Iva_prorrata_special.IvaDefinitiveProrrataAndRegularisation
scope Test_W4IVA10_Negative_Quotas_Floored:
  definition result.definitive_deduction_percentage equals 50
  definition result.provisional_percentage_applied equals Present content 50
  definition result.supported_quotas_amount equals -$1.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0
  assertion result.definitive_deduction_amount = $0
  assertion result.provisional_regularisation_amount = $0
```

```catala
#[test]
declaration scope Test_W4IVA10_Interrupted_Three_Year_Aggregate:
  output result scope Iva_prorrata_special.IvaInterruptedActivityProrrata
scope Test_W4IVA10_Interrupted_Three_Year_Aggregate:
  definition result.last_three_years_granting_amount equals $6,300.00
  definition result.last_three_years_total_amount equals $10,000.00
  assertion result.definitive_deduction_percentage = Present content 63
```

```catala
#[test]
declaration scope Test_W4IVA10_Interrupted_Zero_Divisor:
  output result scope Iva_prorrata_special.IvaInterruptedActivityProrrata
scope Test_W4IVA10_Interrupted_Zero_Divisor:
  definition result.last_three_years_granting_amount equals $0
  definition result.last_three_years_total_amount equals $0
  assertion result.definitive_deduction_percentage = Absent
```

## Artículo 106: prorrata especial y los límites 0 % / 100 %

```catala
#[test]
declaration scope Test_W4IVA10_Special_Prorrata_Zero_Percent:
  output result scope Iva_prorrata_special.IvaSpecialProrrataDeduction
scope Test_W4IVA10_Special_Prorrata_Zero_Percent:
  definition result.quotas_used_exclusively_in_operations_granting_deduction equals $0
  definition result.quotas_used_exclusively_in_operations_not_granting_deduction equals $500.00
  definition result.quotas_used_only_in_part_in_operations_granting_deduction equals $100.00
  definition result.deduction_percentage equals 0
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0
  assertion result.deductible_amount = $0
```

```catala
#[test]
declaration scope Test_W4IVA10_Special_Prorrata_One_Hundred_Percent:
  output result scope Iva_prorrata_special.IvaSpecialProrrataDeduction
scope Test_W4IVA10_Special_Prorrata_One_Hundred_Percent:
  definition result.quotas_used_exclusively_in_operations_granting_deduction equals $100.00
  definition result.quotas_used_exclusively_in_operations_not_granting_deduction equals $50.00
  definition result.quotas_used_only_in_part_in_operations_granting_deduction equals $20.00
  definition result.deduction_percentage equals 100
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0
  assertion result.deductible_amount = $120.00
```

```catala
#[test]
declaration scope Test_W4IVA10_Special_Prorrata_Excludes_95_96_Once:
  output result scope Iva_prorrata_special.IvaSpecialProrrataDeduction
scope Test_W4IVA10_Special_Prorrata_Excludes_95_96_Once:
  definition result.quotas_used_exclusively_in_operations_granting_deduction equals $100.00
  definition result.quotas_used_exclusively_in_operations_not_granting_deduction equals $50.00
  definition result.quotas_used_only_in_part_in_operations_granting_deduction equals $10.00
  definition result.deduction_percentage equals 50
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $5.00
  assertion result.deductible_amount = $100.00
```

```catala
#[test]
declaration scope Test_W4IVA10_Special_Prorrata_Negative_Amounts_Floored:
  output result scope Iva_prorrata_special.IvaSpecialProrrataDeduction
scope Test_W4IVA10_Special_Prorrata_Negative_Amounts_Floored:
  definition result.quotas_used_exclusively_in_operations_granting_deduction equals -$0.01
  definition result.quotas_used_exclusively_in_operations_not_granting_deduction equals $0
  definition result.quotas_used_only_in_part_in_operations_granting_deduction equals -$0.01
  definition result.deduction_percentage equals 100
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0
  assertion result.deductible_amount = $0
```
