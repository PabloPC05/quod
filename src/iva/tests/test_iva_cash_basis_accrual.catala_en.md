> Using Iva_cash_basis_accrual

# Tests (Coder) — W4-IVR-09

Las fechas límite se calculan de fecha a fecha; el devengo sin cobro usa el 31 de diciembre del año siguiente.

```catala
#[test]
declaration scope Test_W4IVR09_Deadline:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_W4IVR09_Deadline:
  # Art. 163 terdecies.uno: sin cobro, fecha límite y cuota por el total.
  definition result.operation_date equals |2020-04-29|
  definition result.collection_date equals Absent
  definition result.collected_amount equals $0
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2021-12-31|
  assertion result.vat_accrued_in_the_period = $21.00

#[test]
declaration scope Test_W4IVR09_PartialCollection:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_W4IVR09_PartialCollection:
  # Art. 163 terdecies.uno: el cobro parcial devenga por lo efectivamente percibido.
  definition result.operation_date equals |2020-04-29|
  definition result.collection_date equals Present content |2020-05-01|
  definition result.collected_amount equals $20.00
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2020-05-01|
  assertion result.vat_accrued_in_the_period = $4.20

#[test]
declaration scope Test_W4IVR09_FourYears_1:
  output result scope Iva_cash_basis_accrual.IvaCashBasisDeduction

scope Test_W4IVR09_FourYears_1:
  # Art. 163 terdecies.tres.b): cuatro años contados desde el nacimiento.
  definition result.operation_date equals |2020-06-15|
  definition result.payment_date equals Absent
  definition result.paid_amount equals $0
  definition result.input_vat_amount equals $30.00
  definition result.deduction_right_arose_on equals |2020-06-15|
  definition result.deduction_exercised_on equals |2024-06-14|
  assertion result.deduction_right_date = |2021-12-31|
  assertion result.deductible_vat_in_the_period = $30.00
  assertion result.deduction_right_lapsed = false

#[test]
declaration scope Test_W4IVR09_FourYears_2:
  output result scope Iva_cash_basis_accrual.IvaCashBasisDeduction

scope Test_W4IVR09_FourYears_2:
  # Art. 163 terdecies.tres.b): cuatro años contados desde el nacimiento.
  definition result.operation_date equals |2020-06-15|
  definition result.payment_date equals Absent
  definition result.paid_amount equals $0
  definition result.input_vat_amount equals $30.00
  definition result.deduction_right_arose_on equals |2020-06-15|
  definition result.deduction_exercised_on equals |2024-06-15|
  assertion result.deduction_right_date = |2021-12-31|
  assertion result.deductible_vat_in_the_period = $30.00
  assertion result.deduction_right_lapsed = false

#[test]
declaration scope Test_W4IVR09_FourYears_3:
  output result scope Iva_cash_basis_accrual.IvaCashBasisDeduction

scope Test_W4IVR09_FourYears_3:
  # Art. 163 terdecies.tres.b): cuatro años contados desde el nacimiento.
  definition result.operation_date equals |2020-06-15|
  definition result.payment_date equals Absent
  definition result.paid_amount equals $0
  definition result.input_vat_amount equals $30.00
  definition result.deduction_right_arose_on equals |2020-06-15|
  definition result.deduction_exercised_on equals |2024-06-16|
  assertion result.deduction_right_date = |2021-12-31|
  assertion result.deductible_vat_in_the_period = $0.00
  assertion result.deduction_right_lapsed = true

#[test]
declaration scope Test_W4IVR09_NegativeMoney:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_W4IVR09_NegativeMoney:
  # negative_money: el cobro acreditado conserva su signo.
  definition result.operation_date equals |2020-01-01|
  definition result.collection_date equals Present content |2020-02-01|
  definition result.collected_amount equals -$1.00
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2020-02-01|
  assertion result.vat_accrued_in_the_period = -$0.21


#[test]
declaration scope Test_W4IVR09_DeadlineBoundary_1:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_W4IVR09_DeadlineBoundary_1:
  # Fecha de devengo fijada por el art. 163 terdecies.uno: declaración probada en |2021-12-30|.
  definition result.operation_date equals |2020-01-01|
  definition result.collection_date equals Absent
  definition result.collected_amount equals $0
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2021-12-31|
  assertion result.vat_accrued_in_the_period = $21.00

#[test]
declaration scope Test_W4IVR09_DeadlineBoundary_2:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_W4IVR09_DeadlineBoundary_2:
  # Fecha de devengo fijada por el art. 163 terdecies.uno: declaración probada en |2021-12-31|.
  definition result.operation_date equals |2020-01-01|
  definition result.collection_date equals Absent
  definition result.collected_amount equals $0
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2021-12-31|
  assertion result.vat_accrued_in_the_period = $21.00

#[test]
declaration scope Test_W4IVR09_DeadlineBoundary_3:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_W4IVR09_DeadlineBoundary_3:
  # Fecha de devengo fijada por el art. 163 terdecies.uno: declaración probada en |2022-01-01|.
  definition result.operation_date equals |2020-01-01|
  definition result.collection_date equals Absent
  definition result.collected_amount equals $0
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2021-12-31|
  assertion result.vat_accrued_in_the_period = $21.00

#[test]
declaration scope Test_W4IVR09_ZeroBoundary_1:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_W4IVR09_ZeroBoundary_1:
  # Borde monetario de cero y cobro efectivo presente.
  definition result.operation_date equals |2020-01-01|
  definition result.collection_date equals Present content |2020-02-01|
  definition result.collected_amount equals -$0.01
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrued_in_the_period = $0.00

#[test]
declaration scope Test_W4IVR09_ZeroBoundary_2:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_W4IVR09_ZeroBoundary_2:
  # Borde monetario de cero y cobro efectivo presente.
  definition result.operation_date equals |2020-01-01|
  definition result.collection_date equals Present content |2020-02-01|
  definition result.collected_amount equals $0.00
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrued_in_the_period = $0.00

#[test]
declaration scope Test_W4IVR09_ZeroBoundary_3:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_W4IVR09_ZeroBoundary_3:
  # Borde monetario de cero y cobro efectivo presente.
  definition result.operation_date equals |2020-01-01|
  definition result.collection_date equals Present content |2020-02-01|
  definition result.collected_amount equals $0.01
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrued_in_the_period = $0.00
```
