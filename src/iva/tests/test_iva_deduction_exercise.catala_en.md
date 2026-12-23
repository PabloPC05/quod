> Using Iva_deduction_exercise

# Tests (Coder) — W4-IVA-08

## Artículos 99 y 100: fechas y cuatro años

```catala
#[test]
declaration scope Test_W4IVA08_QuotaSupported_Uses_Later_Accrual:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming
scope Test_W4IVA08_QuotaSupported_Uses_Later_Accrual:
  definition result.invoice_receipt_date equals |2026-03-01|
  definition result.operation_accrual_date equals |2026-03-10|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2026-03-12|
  assertion result.quota_supported_date = |2026-03-10|
```

```catala
#[test]
declaration scope Test_W4IVA08_QuotaSupported_Article98Four:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming
scope Test_W4IVA08_QuotaSupported_Article98Four:
  definition result.invoice_receipt_date equals |2026-03-01|
  definition result.operation_accrual_date equals |2026-03-10|
  definition result.accrual_rule_under_article_98_four equals true
  definition result.deduction_right_accrual_date equals |2026-03-15|
  assertion result.quota_supported_date = |2026-03-15|
```

```catala
#[test]
declaration scope Test_W4IVA08_Destination_Change_Requires_Rectification:
  output result scope Iva_deduction_exercise.IvaDestinationRectification
scope Test_W4IVA08_Destination_Change_Requires_Rectification:
  definition result.intended_destination_changed equals true
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals false
  assertion result.rectification_required = true
```

```catala
#[test]
declaration scope Test_W4IVA08_Justified_Loss_Excludes_Rectification:
  output result scope Iva_deduction_exercise.IvaDestinationRectification
scope Test_W4IVA08_Justified_Loss_Excludes_Rectification:
  definition result.intended_destination_changed equals true
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals true
  assertion result.rectification_required = false
```

```catala
#[test]
declaration scope Test_W4IVA08_Four_Years_Before_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline
scope Test_W4IVA08_Four_Years_Before_Deadline:
  definition result.deduction_right_accrual_date equals |2024-02-29|
  definition result.deduction_exercise_date equals |2028-02-28|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2024-03-31|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2028-02-29|
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_W4IVA08_Four_Years_Exact_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline
scope Test_W4IVA08_Four_Years_Exact_Deadline:
  definition result.deduction_right_accrual_date equals |2024-02-29|
  definition result.deduction_exercise_date equals |2028-02-29|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2024-03-31|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_W4IVA08_Four_Years_One_Day_Late:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline
scope Test_W4IVA08_Four_Years_One_Day_Late:
  definition result.deduction_right_accrual_date equals |2024-02-29|
  definition result.deduction_exercise_date equals |2028-03-01|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2024-03-31|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_right_has_lapsed = true
```

```catala
#[test]
declaration scope Test_W4IVA08_Dispute_Restarts_Four_Years:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline
scope Test_W4IVA08_Dispute_Restarts_Four_Years:
  definition result.deduction_right_accrual_date equals |2020-01-15|
  definition result.deduction_exercise_date equals |2028-04-30|
  definition result.insolvency_declared equals true
  definition result.insolvency_period_end_date equals |2020-02-28|
  definition result.dispute_final_resolution_date equals Present content |2024-04-30|
  assertion result.deduction_exercise_deadline = |2028-04-30|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

## Exceso compensable: cuatro años desde la declaración de origen

```catala
#[test]
declaration scope Test_W4IVA08_Excess_Negative_Money_Floored:
  output result scope Iva_deduction_exercise.IvaExcessCompensation
scope Test_W4IVA08_Excess_Negative_Money_Floored:
  definition result.excess_amount equals -$0.01
  definition result.origin_period_filing_date equals |2024-06-30|
  definition result.compensation_claim_date equals |2028-06-30|
  definition result.compensated_amount equals -$0.01
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_available = false
  assertion result.pending_excess_after_compensation = $0
```

```catala
#[test]
declaration scope Test_W4IVA08_Compensation_At_Four_Year_Boundary:
  output result scope Iva_deduction_exercise.IvaExcessCompensation
scope Test_W4IVA08_Compensation_At_Four_Year_Boundary:
  definition result.excess_amount equals $100.00
  definition result.origin_period_filing_date equals |2024-06-30|
  definition result.compensation_claim_date equals |2028-06-30|
  definition result.compensated_amount equals $99.99
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2028-06-30|
  assertion result.compensation_available = true
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $0.01
```

```catala
#[test]
declaration scope Test_W4IVA08_Refund_Option_Precludes_Compensation:
  output result scope Iva_deduction_exercise.IvaExcessCompensation
scope Test_W4IVA08_Refund_Option_Precludes_Compensation:
  definition result.excess_amount equals $100.00
  definition result.origin_period_filing_date equals |2024-06-30|
  definition result.compensation_claim_date equals |2025-01-01|
  definition result.compensated_amount equals $25.00
  definition result.taxpayer_opts_for_refund equals true
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $0
```
