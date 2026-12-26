# Tests Coder para W2-NA-45
> Using Navarre_tax_period_and_imputation
> Using Fiscal_types

```catala
#[test]
declaration scope Test_W2NA45_Installments_UnderYear:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Installments_UnderYear:
  # boundary_dates: vencimiento un día antes del aniversario; no se considera operación a plazos.
  definition result.tax_year equals 2024
  definition result.death_date equals Absent
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 366
  definition result.days_in_tax_period equals 366
  definition result.delivery_date equals Present content |2024-01-01|
  definition result.last_installment_due_date equals Present content |2024-12-31|
  definition result.operation_installment_income equals $1,000.00
  definition result.installments_collected_in_period equals $500.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.income_imputed_to_period = $1,000.00

#[test]
declaration scope Test_W2NA45_Installments_ExactYear:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Installments_ExactYear:
  # boundary_dates: vencimiento al aniversario y al día siguiente.
  definition result.tax_year equals 2024
  definition result.death_date equals Absent
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 366
  definition result.days_in_tax_period equals 366
  definition result.delivery_date equals Present content |2024-01-01|
  definition result.last_installment_due_date equals Present content |2025-01-01|
  definition result.operation_installment_income equals $1,000.00
  definition result.installments_collected_in_period equals $500.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.income_imputed_to_period = $1,000.00
#[test]
declaration scope Test_W2NA45_Installments_OverYear:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Installments_OverYear:
  # boundary_dates: vencimiento al aniversario y al día siguiente.
  definition result.tax_year equals 2024
  definition result.death_date equals Absent
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 366
  definition result.days_in_tax_period equals 366
  definition result.delivery_date equals Present content |2024-01-01|
  definition result.last_installment_due_date equals Present content |2025-01-02|
  definition result.operation_installment_income equals $1,000.00
  definition result.installments_collected_in_period equals $500.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.income_imputed_to_period = $500.00
#[test]
declaration scope Test_W2NA45_NegativeAndZeroDivisor:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_NegativeAndZeroDivisor:
  # negative_money y zero_divisor: importe negativo y divisor del año natural cero.
  definition result.tax_year equals 2024
  definition result.death_date equals Present content |2026-06-30|
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 0
  definition result.days_in_tax_period equals 0
  definition result.delivery_date equals Absent
  definition result.last_installment_due_date equals Absent
  definition result.operation_installment_income equals -$10.00
  definition result.installments_collected_in_period equals $0.00
  definition result.public_aid_amount equals $2.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.prorating_share = 0.0
  assertion result.income_imputed_to_period = -$8.00
```
```catala
#[test]
declaration scope Test_W2NA45_Leap_Year_Proration_Denominator:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Leap_Year_Proration_Denominator:
  definition result.tax_year equals 2024
  definition result.death_date equals Present content |2024-07-01|
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 366
  definition result.days_in_tax_period equals 183
  definition result.delivery_date equals Absent
  definition result.last_installment_due_date equals Absent
  definition result.operation_installment_income equals $0.00
  definition result.installments_collected_in_period equals $0.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.prorating_share = 0.5
```
