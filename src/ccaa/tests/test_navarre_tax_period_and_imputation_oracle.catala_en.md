> Using Navarre_tax_period_and_imputation
> Using Fiscal_types

# Oracle ciego — W2-NA-45

Casos calculados desde los arts. 76, 77 y 78 del texto oficial fijado de Navarra. El período inferior por fallecimiento no altera la regla de imputación de las rentas pendientes al último período; los mínimos familiares se prorratean por días salvo tributación conjunta. El plazo de las operaciones a plazos debe ser superior a un año.

```catala
#[test]
declaration scope Test_W2NA45_Navarre_Annual_Individual_Period:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Navarre_Annual_Individual_Period:
  definition result.tax_year equals 2026
  definition result.death_date equals Absent
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 365
  definition result.days_in_tax_period equals 365
  definition result.delivery_date equals Present content |2025-01-01|
  definition result.last_installment_due_date equals Present content |2026-01-01|
  definition result.operation_installment_income equals $12,000.00
  definition result.installments_collected_in_period equals $3,000.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.prorating_share = 1.0
  assertion result.income_imputed_to_period = $12,000.00
  assertion result.pending_income_to_next_period = $0.00

#[test]
declaration scope Test_W2NA45_Navarre_Death_Period_Family_Proration:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Navarre_Death_Period_Family_Proration:
  definition result.tax_year equals 2026
  definition result.death_date equals Present content |2026-06-30|
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 365
  definition result.days_in_tax_period equals 181
  definition result.delivery_date equals Absent
  definition result.last_installment_due_date equals Absent
  definition result.operation_installment_income equals $0.00
  definition result.installments_collected_in_period equals $0.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.prorating_share = 181.0 / 365.0
  assertion result.income_imputed_to_period = $0.00
  assertion result.pending_income_to_next_period = $0.00

#[test]
declaration scope Test_W2NA45_Navarre_Death_Joint_No_Proration:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Navarre_Death_Joint_No_Proration:
  definition result.tax_year equals 2026
  definition result.death_date equals Present content |2026-06-30|
  definition result.joint_filing equals true
  definition result.days_in_tax_year equals 365
  definition result.days_in_tax_period equals 181
  definition result.delivery_date equals Absent
  definition result.last_installment_due_date equals Absent
  definition result.operation_installment_income equals $0.00
  definition result.installments_collected_in_period equals $0.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.prorating_share = 1.0
  assertion result.income_imputed_to_period = $0.00
  assertion result.pending_income_to_next_period = $0.00

#[test]
declaration scope Test_W2NA45_Navarre_Installment_Term_One_Day_Over_Year:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Navarre_Installment_Term_One_Day_Over_Year:
  definition result.tax_year equals 2026
  definition result.death_date equals Absent
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 365
  definition result.days_in_tax_period equals 365
  definition result.delivery_date equals Present content |2024-01-01|
  definition result.last_installment_due_date equals Present content |2025-01-02|
  definition result.operation_installment_income equals $12,000.00
  definition result.installments_collected_in_period equals $3,000.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.income_imputed_to_period = $3,000.00
  assertion result.pending_income_to_next_period = $9,000.00

#[test]
declaration scope Test_W2NA45_Navarre_Installment_Term_Exactly_One_Year:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Navarre_Installment_Term_Exactly_One_Year:
  definition result.tax_year equals 2026
  definition result.death_date equals Absent
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 365
  definition result.days_in_tax_period equals 365
  definition result.delivery_date equals Present content |2024-01-01|
  definition result.last_installment_due_date equals Present content |2025-01-01|
  definition result.operation_installment_income equals $12,000.00
  definition result.installments_collected_in_period equals $3,000.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.income_imputed_to_period = $12,000.00
  assertion result.pending_income_to_next_period = $0.00

#[test]
declaration scope Test_W2NA45_Navarre_Negative_Income:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Navarre_Negative_Income:
  definition result.tax_year equals 2026
  definition result.death_date equals Absent
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 365
  definition result.days_in_tax_period equals 365
  definition result.delivery_date equals Present content |2024-01-01|
  definition result.last_installment_due_date equals Present content |2025-01-02|
  definition result.operation_installment_income equals -$12,000.00
  definition result.installments_collected_in_period equals -$3,000.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.income_imputed_to_period = -$3,000.00
  assertion result.pending_income_to_next_period = -$9,000.00

#[test]
declaration scope Test_W2NA45_Navarre_Zero_Days_Divisor:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_W2NA45_Navarre_Zero_Days_Divisor:
  definition result.tax_year equals 2026
  definition result.death_date equals Absent
  definition result.joint_filing equals false
  definition result.days_in_tax_year equals 0
  definition result.days_in_tax_period equals 0
  definition result.delivery_date equals Absent
  definition result.last_installment_due_date equals Absent
  definition result.operation_installment_income equals $0.00
  definition result.installments_collected_in_period equals $0.00
  definition result.public_aid_amount equals $0.00
  definition result.public_aid_imputed_to_operation_period equals false
  assertion result.prorating_share = 0.0
  assertion result.income_imputed_to_period = $0.00
  assertion result.pending_income_to_next_period = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA45_Leap_Year_Proration_Denominator:
  output result scope Navarre_tax_period_and_imputation.NavarreTaxPeriodAndImputation
scope Test_Oracle_Navarre_W2NA45_Leap_Year_Proration_Denominator:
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
