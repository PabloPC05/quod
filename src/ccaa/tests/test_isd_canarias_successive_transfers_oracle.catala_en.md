> Using Isd_canarias_successive_transfers

# W8-CA-07 · Oracle · Sucesiones · sobreimposición decenal

BOC-j-2009-90008, arts. 24. ADR 083, §§ 1, 2 y 7.

Quedan 800 € tras minorar 200 € de 1.000 €. Los tramos por años naturales dan 400 €, 240 € y 80 €. Se contraponen a la cuota satisfecha dentro del decenio de fecha a fecha. En el mismo año sólo cabe la vía de cuotas.

## Años naturales y aniversario decenal

```catala
#[test]
declaration scope Test_W8_CA_07_SameYear_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_SameYear_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2026-01-01|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $30.00

#[test]
declaration scope Test_W8_CA_07_YearBefore_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_YearBefore_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $400.00

#[test]
declaration scope Test_W8_CA_07_TwoYears_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_TwoYears_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2024-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $240.00

#[test]
declaration scope Test_W8_CA_07_LeapDay_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_LeapDay_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2024-02-29|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $240.00

#[test]
declaration scope Test_W8_CA_07_FourYears_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_FourYears_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2022-01-01|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $240.00

#[test]
declaration scope Test_W8_CA_07_FiveYears_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_FiveYears_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2021-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $80.00

#[test]
declaration scope Test_W8_CA_07_SixYears_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_SixYears_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2020-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $80.00

#[test]
declaration scope Test_W8_CA_07_JustInside_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_JustInside_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2016-07-01|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $80.00

#[test]
declaration scope Test_W8_CA_07_TenYears_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_TenYears_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2016-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $80.00

#[test]
declaration scope Test_W8_CA_07_Expired_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_Expired_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2016-06-29|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $0.00

#[test]
declaration scope Test_W8_CA_07_NewYear_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_NewYear_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $400.00

#[test]
declaration scope Test_W8_CA_07_PaidWins_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_PaidWins_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $401.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $401.00

#[test]
declaration scope Test_W8_CA_07_PaidTie_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_PaidTie_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $400.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $400.00

#[test]
declaration scope Test_W8_CA_07_NoTaxation_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_NoTaxation_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $0.00
  definition result.prior_effective_taxation equals false
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $0.00

#[test]
declaration scope Test_W8_CA_07_DifferentAsset_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_DifferentAsset_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals false
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $0.00

#[test]
declaration scope Test_W8_CA_07_Collateral_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_Collateral_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $30.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals false
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $0.00

#[test]
declaration scope Test_W8_CA_07_Zero_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_Zero_Oracle:
  definition result.reduction_base equals $0.00
  definition result.value_already_reduced equals $0.00
  definition result.previous_tax_paid equals $0.00
  definition result.prior_effective_taxation equals false
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $0.00
  assertion result.successive_transfer_reduction = $0.00

#[test]
declaration scope Test_W8_CA_07_Cent_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_Cent_Oracle:
  definition result.reduction_base equals $200.01
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals $0.01
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $0.01
  assertion result.successive_transfer_reduction = $0.01

# Cuotas efectivamente pagadas tras una devolución de un céntimo.
#[test]
declaration scope Test_W8_CA_07_AdjustedPaid_Oracle:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers
scope Test_W8_CA_07_AdjustedPaid_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.value_already_reduced equals $200.00
  definition result.previous_tax_paid equals ($401.00 + (-$0.01))
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.remaining_value = $800.00
  assertion result.successive_transfer_reduction = $400.99
```
