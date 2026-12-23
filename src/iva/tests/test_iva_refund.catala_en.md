> Using Iva_refund

# Tests (Coder) — W4-IVA-13

## Artículos 115.uno y dos: saldo cero y suelo estricto en cero

```catala
#[test]
declaration scope Test_W4IVA13_Refund_Balance_Negative:
  output result scope Iva_refund.IvaRefundOfCreditBalance
scope Test_W4IVA13_Refund_Balance_Negative:
  definition result.credit_balance_at_period_end equals -$0.01
  definition result.credit_balance_at_year_end equals -$0.01
  definition result.taxpayer_opts_for_monthly_refund equals false
  assertion result.refundable_amount = $0
  assertion result.refund_request_available = false
```

```catala
#[test]
declaration scope Test_W4IVA13_Refund_Balance_Zero:
  output result scope Iva_refund.IvaRefundOfCreditBalance
scope Test_W4IVA13_Refund_Balance_Zero:
  definition result.credit_balance_at_period_end equals $0
  definition result.credit_balance_at_year_end equals $0
  definition result.taxpayer_opts_for_monthly_refund equals false
  assertion result.refundable_amount = $0
  assertion result.refund_request_available = false
```

```catala
#[test]
declaration scope Test_W4IVA13_Refund_Balance_One_Cent:
  output result scope Iva_refund.IvaRefundOfCreditBalance
scope Test_W4IVA13_Refund_Balance_One_Cent:
  definition result.credit_balance_at_period_end equals $0.01
  definition result.credit_balance_at_year_end equals $0.01
  definition result.taxpayer_opts_for_monthly_refund equals true
  assertion result.refundable_amount = $0.01
  assertion result.refund_request_available = true
  assertion result.period_of_liquidation_is_monthly = true
```

## Seis meses: término legal, extemporaneidad y fechas de fin de mes

```catala
#[test]
declaration scope Test_W4IVA13_Six_Months_Boundary_Start:
  output result scope Iva_refund.IvaRefundAdministrationDeadline
scope Test_W4IVA13_Six_Months_Boundary_Start:
  definition result.self_assessment_filing_date equals |2024-08-20|
  definition result.self_assessment_filing_deadline_end_date equals |2024-08-31|
  definition result.filing_presented_within_the_deadline equals true
  definition result.payment_order_date equals Absent
  assertion result.provisional_assessment_deadline = |2025-02-28|
  assertion result.automatic_refund_applies = true
  assertion result.late_payment_interest_accrual_start_date = |2025-03-01|
```

```catala
#[test]
declaration scope Test_W4IVA13_Six_Months_One_Day_Before:
  output result scope Iva_refund.IvaRefundAdministrationDeadline
scope Test_W4IVA13_Six_Months_One_Day_Before:
  definition result.self_assessment_filing_date equals |2024-08-20|
  definition result.self_assessment_filing_deadline_end_date equals |2024-08-31|
  definition result.filing_presented_within_the_deadline equals true
  definition result.payment_order_date equals Present content |2025-02-27|
  assertion result.provisional_assessment_deadline = |2025-02-28|
  assertion result.automatic_refund_applies = false
```

```catala
#[test]
declaration scope Test_W4IVA13_Six_Months_Exact_Deadline:
  output result scope Iva_refund.IvaRefundAdministrationDeadline
scope Test_W4IVA13_Six_Months_Exact_Deadline:
  definition result.self_assessment_filing_date equals |2024-08-20|
  definition result.self_assessment_filing_deadline_end_date equals |2024-08-31|
  definition result.filing_presented_within_the_deadline equals true
  definition result.payment_order_date equals Present content |2025-02-28|
  assertion result.provisional_assessment_deadline = |2025-02-28|
  assertion result.automatic_refund_applies = false
```

```catala
#[test]
declaration scope Test_W4IVA13_Six_Months_One_Day_Late:
  output result scope Iva_refund.IvaRefundAdministrationDeadline
scope Test_W4IVA13_Six_Months_One_Day_Late:
  definition result.self_assessment_filing_date equals |2024-08-20|
  definition result.self_assessment_filing_deadline_end_date equals |2024-08-31|
  definition result.filing_presented_within_the_deadline equals true
  definition result.payment_order_date equals Present content |2025-03-01|
  assertion result.provisional_assessment_deadline = |2025-02-28|
  assertion result.automatic_refund_applies = true
```

```catala
#[test]
declaration scope Test_W4IVA13_Late_Filing_Uses_Filing_Date:
  output result scope Iva_refund.IvaRefundAdministrationDeadline
scope Test_W4IVA13_Late_Filing_Uses_Filing_Date:
  definition result.self_assessment_filing_date equals |2024-09-10|
  definition result.self_assessment_filing_deadline_end_date equals |2024-08-31|
  definition result.filing_presented_within_the_deadline equals false
  definition result.payment_order_date equals Absent
  assertion result.provisional_assessment_deadline = |2025-03-10|
```
