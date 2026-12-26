> Using Iva_cash_basis_accrual

# Tests (Oracle) — W4-IVR-09 Régimen especial del criterio de caja: devengo, deducción y concurso

Oracle ciego: los valores esperados se calcularon desde los arts. 163 terdecies, 163 quinquiesdecies y 163 sexiesdecies de la LIVA fijada en `sources/liva_37_1992/2026/`; se siguió exclusivamente la interfaz congelada.

## Fronteras y clases de entrada

- El cobro de 0,00 € devenga cuota cero; el cobro acreditado elige la rama temporal incluso si el importe es cero o negativo.
- Si no hay cobro, el devengo es el 31 de diciembre del año inmediato posterior a la operación. Se cubren fechas de operación alrededor del cambio de año y 29 de febrero.
- El plazo de cuatro años se computa de fecha a fecha: el aniversario exacto está dentro y el día siguiente queda fuera.
- `boundary_dates` incluye fechas anterior, exacta y posterior al 31 de diciembre de vencimiento; `negative_money` conserva el signo de la cuota repercutida.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_zero_collection_1:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_Oracle_Iva_Cash_Basis_Accrual_zero_collection_1:
  definition result.operation_date equals |2024-06-15|
  definition result.collection_date equals Present content |2024-06-16|
  definition result.collected_amount equals $0.00
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2024-06-16|
  assertion result.vat_accrued_in_the_period = $0.00

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_zero_collection_2:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_Oracle_Iva_Cash_Basis_Accrual_zero_collection_2:
  definition result.operation_date equals |2024-06-15|
  definition result.collection_date equals Present content |2024-06-16|
  definition result.collected_amount equals -$0.01
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2024-06-16|
  assertion result.vat_accrued_in_the_period = $0.00

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_zero_collection_3:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_Oracle_Iva_Cash_Basis_Accrual_zero_collection_3:
  definition result.operation_date equals |2024-06-15|
  definition result.collection_date equals Present content |2024-06-16|
  definition result.collected_amount equals $0.00
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2024-06-16|
  assertion result.vat_accrued_in_the_period = $0.00

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_zero_collection_4:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_Oracle_Iva_Cash_Basis_Accrual_zero_collection_4:
  definition result.operation_date equals |2024-06-15|
  definition result.collection_date equals Present content |2024-06-16|
  definition result.collected_amount equals $0.01
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2024-06-16|
  assertion result.vat_accrued_in_the_period = $0.00

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_uncollected_deadline_1:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_Oracle_Iva_Cash_Basis_Accrual_uncollected_deadline_1:
  definition result.operation_date equals |2024-12-30|
  definition result.collection_date equals Absent
  definition result.collected_amount equals $0.00
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2025-12-31|
  assertion result.vat_accrued_in_the_period = $21.00

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_uncollected_deadline_2:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_Oracle_Iva_Cash_Basis_Accrual_uncollected_deadline_2:
  definition result.operation_date equals |2024-12-31|
  definition result.collection_date equals Absent
  definition result.collected_amount equals $0.00
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2025-12-31|
  assertion result.vat_accrued_in_the_period = $21.00

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_uncollected_deadline_3:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_Oracle_Iva_Cash_Basis_Accrual_uncollected_deadline_3:
  definition result.operation_date equals |2025-01-01|
  definition result.collection_date equals Absent
  definition result.collected_amount equals $0.00
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2026-12-31|
  assertion result.vat_accrued_in_the_period = $21.00

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_uncollected_deadline_4:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_Oracle_Iva_Cash_Basis_Accrual_uncollected_deadline_4:
  definition result.operation_date equals |2024-02-29|
  definition result.collection_date equals Absent
  definition result.collected_amount equals $0.00
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2025-12-31|
  assertion result.vat_accrued_in_the_period = $21.00

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_four_year_window_1:
  output result scope Iva_cash_basis_accrual.IvaCashBasisDeduction

scope Test_Oracle_Iva_Cash_Basis_Accrual_four_year_window_1:
  definition result.operation_date equals |2020-01-01|
  definition result.payment_date equals Absent
  definition result.paid_amount equals $0.00
  definition result.input_vat_amount equals $21.00
  definition result.deduction_right_arose_on equals |2021-12-31|
  definition result.deduction_exercised_on equals |2021-12-31|
  assertion result.deduction_right_date = |2021-12-31|
  assertion result.deductible_vat_in_the_period = $21.00
  assertion result.deduction_right_lapsed = false

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_four_year_window_2:
  output result scope Iva_cash_basis_accrual.IvaCashBasisDeduction

scope Test_Oracle_Iva_Cash_Basis_Accrual_four_year_window_2:
  definition result.operation_date equals |2020-01-01|
  definition result.payment_date equals Absent
  definition result.paid_amount equals $0.00
  definition result.input_vat_amount equals $21.00
  definition result.deduction_right_arose_on equals |2021-12-31|
  definition result.deduction_exercised_on equals |2025-12-30|
  assertion result.deduction_right_date = |2021-12-31|
  assertion result.deductible_vat_in_the_period = $21.00
  assertion result.deduction_right_lapsed = false

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_four_year_window_3:
  output result scope Iva_cash_basis_accrual.IvaCashBasisDeduction

scope Test_Oracle_Iva_Cash_Basis_Accrual_four_year_window_3:
  definition result.operation_date equals |2020-01-01|
  definition result.payment_date equals Absent
  definition result.paid_amount equals $0.00
  definition result.input_vat_amount equals $21.00
  definition result.deduction_right_arose_on equals |2021-12-31|
  definition result.deduction_exercised_on equals |2025-12-31|
  assertion result.deduction_right_date = |2021-12-31|
  assertion result.deductible_vat_in_the_period = $21.00
  assertion result.deduction_right_lapsed = false

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_four_year_window_4:
  output result scope Iva_cash_basis_accrual.IvaCashBasisDeduction

scope Test_Oracle_Iva_Cash_Basis_Accrual_four_year_window_4:
  definition result.operation_date equals |2020-01-01|
  definition result.payment_date equals Absent
  definition result.paid_amount equals $0.00
  definition result.input_vat_amount equals $21.00
  definition result.deduction_right_arose_on equals |2021-12-31|
  definition result.deduction_exercised_on equals |2026-01-01|
  assertion result.deduction_right_date = |2021-12-31|
  assertion result.deductible_vat_in_the_period = $0.00
  assertion result.deduction_right_lapsed = true

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_negative_money:
  output result scope Iva_cash_basis_accrual.IvaCashBasisAccrual

scope Test_Oracle_Iva_Cash_Basis_Accrual_negative_money:
  definition result.operation_date equals |2024-06-15|
  definition result.collection_date equals Present content |2024-06-16|
  definition result.collected_amount equals -$10.00
  definition result.total_operation_amount equals $100.00
  definition result.vat_rate_of_the_operation equals 21%
  assertion result.vat_accrual_date = |2024-06-16|
  assertion result.vat_accrued_in_the_period = -$2.10

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_recipient_deadline_1:
  output result scope Iva_cash_basis_accrual.IvaCashBasisRecipientDeduction

scope Test_Oracle_Iva_Cash_Basis_Accrual_recipient_deadline_1:
  definition result.recipient_is_under_the_cash_basis_regime equals false
  definition result.operation_date equals |2024-12-31|
  definition result.payment_date equals Absent
  definition result.paid_amount equals $50.00
  definition result.input_vat_amount equals $10.50
  assertion result.deduction_right_date = |2025-12-31|
  assertion result.deductible_vat_in_the_period = $10.50

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_recipient_deadline_2:
  output result scope Iva_cash_basis_accrual.IvaCashBasisRecipientDeduction

scope Test_Oracle_Iva_Cash_Basis_Accrual_recipient_deadline_2:
  definition result.recipient_is_under_the_cash_basis_regime equals false
  definition result.operation_date equals |2024-12-31|
  definition result.payment_date equals Present content |2025-12-30|
  definition result.paid_amount equals $50.00
  definition result.input_vat_amount equals $10.50
  assertion result.deduction_right_date = |2025-12-30|
  assertion result.deductible_vat_in_the_period = $10.50

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_recipient_deadline_3:
  output result scope Iva_cash_basis_accrual.IvaCashBasisRecipientDeduction

scope Test_Oracle_Iva_Cash_Basis_Accrual_recipient_deadline_3:
  definition result.recipient_is_under_the_cash_basis_regime equals false
  definition result.operation_date equals |2024-12-31|
  definition result.payment_date equals Present content |2025-12-31|
  definition result.paid_amount equals $50.00
  definition result.input_vat_amount equals $10.50
  assertion result.deduction_right_date = |2025-12-31|
  assertion result.deductible_vat_in_the_period = $10.50

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_recipient_deadline_4:
  output result scope Iva_cash_basis_accrual.IvaCashBasisRecipientDeduction

scope Test_Oracle_Iva_Cash_Basis_Accrual_recipient_deadline_4:
  definition result.recipient_is_under_the_cash_basis_regime equals false
  definition result.operation_date equals |2024-12-31|
  definition result.payment_date equals Present content |2026-01-01|
  definition result.paid_amount equals $50.00
  definition result.input_vat_amount equals $10.50
  assertion result.deduction_right_date = |2026-01-01|
  assertion result.deductible_vat_in_the_period = $10.50


#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_insolvency_1:
  output result scope Iva_cash_basis_accrual.IvaCashBasisInsolvency

scope Test_Oracle_Iva_Cash_Basis_Accrual_insolvency_1:
  definition result.insolvency_order_date equals |2023-12-31|
  definition result.pending_accrued_vat_amount equals $21.00
  definition result.pending_input_vat_amount equals $10.50
  definition result.deduction_right_arose_on equals |2020-01-01|
  assertion result.vat_accrued_on_the_insolvency_order_date = $21.00
  assertion result.deductible_vat_on_the_insolvency_order_date = $10.50
  assertion result.deduction_right_lapsed_before_the_insolvency = false

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_insolvency_2:
  output result scope Iva_cash_basis_accrual.IvaCashBasisInsolvency

scope Test_Oracle_Iva_Cash_Basis_Accrual_insolvency_2:
  definition result.insolvency_order_date equals |2024-01-01|
  definition result.pending_accrued_vat_amount equals $21.00
  definition result.pending_input_vat_amount equals $10.50
  definition result.deduction_right_arose_on equals |2020-01-01|
  assertion result.vat_accrued_on_the_insolvency_order_date = $21.00
  assertion result.deductible_vat_on_the_insolvency_order_date = $10.50
  assertion result.deduction_right_lapsed_before_the_insolvency = false

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_insolvency_3:
  output result scope Iva_cash_basis_accrual.IvaCashBasisInsolvency

scope Test_Oracle_Iva_Cash_Basis_Accrual_insolvency_3:
  definition result.insolvency_order_date equals |2024-01-02|
  definition result.pending_accrued_vat_amount equals $21.00
  definition result.pending_input_vat_amount equals $10.50
  definition result.deduction_right_arose_on equals |2020-01-01|
  assertion result.vat_accrued_on_the_insolvency_order_date = $21.00
  assertion result.deductible_vat_on_the_insolvency_order_date = $0.00
  assertion result.deduction_right_lapsed_before_the_insolvency = true

#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Accrual_insolvency_4:
  output result scope Iva_cash_basis_accrual.IvaCashBasisInsolvency

scope Test_Oracle_Iva_Cash_Basis_Accrual_insolvency_4:
  definition result.insolvency_order_date equals |2020-01-01|
  definition result.pending_accrued_vat_amount equals $21.00
  definition result.pending_input_vat_amount equals $10.50
  definition result.deduction_right_arose_on equals |2020-01-01|
  assertion result.vat_accrued_on_the_insolvency_order_date = $21.00
  assertion result.deductible_vat_on_the_insolvency_order_date = $10.50
  assertion result.deduction_right_lapsed_before_the_insolvency = false
```
