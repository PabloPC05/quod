> Using Isd_canarias_successive_transfers

# W8-CA-07 · Coder · ADR 083 · ISD 2026 · Canarias · Sucesiones · sobreimposición decenal

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA07_Negative.
declaration scope Reject_CA07_Negative:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Reject_CA07_Negative:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals -$0.01
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|

#[test]
declaration scope Test_CA07_Zero:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Zero:
  definition result.reduction_base equals $0.00
  definition result.value_already_reduced equals $0.00
  definition result.previous_tax_paid equals $0.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $0.00
  assertion result.successive_transfer_reduction = $0.00

#[test]
declaration scope Test_CA07_Cent:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Cent:
  definition result.reduction_base equals $0.01
  definition result.value_already_reduced equals $0.00
  definition result.previous_tax_paid equals $0.01
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $0.01
  assertion result.successive_transfer_reduction = $0.01

#[test]
declaration scope Test_CA07_Transfer20260101:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Transfer20260101:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2026-01-01|
  definition result.accrual_date equals |2026-01-02|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $3.00

#[test]
declaration scope Test_CA07_Transfer20251231:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Transfer20251231:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $40.00

#[test]
declaration scope Test_CA07_Transfer20250101:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Transfer20250101:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-01-01|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $40.00

#[test]
declaration scope Test_CA07_Transfer20241231:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Transfer20241231:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2024-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $24.00

#[test]
declaration scope Test_CA07_Transfer20220101:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Transfer20220101:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2022-01-01|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $24.00

#[test]
declaration scope Test_CA07_Transfer20211231:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Transfer20211231:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2021-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $8.00

#[test]
declaration scope Test_CA07_Transfer20201231:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Transfer20201231:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2020-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $8.00

#[test]
declaration scope Test_CA07_Transfer20160102:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Transfer20160102:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2016-01-02|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $8.00

#[test]
declaration scope Test_CA07_Transfer20160101:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Transfer20160101:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2016-01-01|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $8.00

#[test]
declaration scope Test_CA07_Transfer20151231:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Transfer20151231:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2015-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $0.00

#[test]
declaration scope Test_CA07_PriorTaxWins:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_PriorTaxWins:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $51.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $51.00

#[test]
declaration scope Test_CA07_Exhausted:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Exhausted:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $101.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $0.00
  assertion result.successive_transfer_reduction = $3.00

#[test]
declaration scope Test_CA07_Missing_prior_effective_taxation:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Missing_prior_effective_taxation:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals false
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $0.00

#[test]
declaration scope Test_CA07_Missing_same_or_subrogated_asset:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Missing_same_or_subrogated_asset:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals false
  definition result.spouse_or_direct_relative equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $0.00

#[test]
declaration scope Test_CA07_Missing_spouse_or_direct_relative:
  output result scope Isd_canarias_successive_transfers.IsdCanariasSuccessiveTransfers

scope Test_CA07_Missing_spouse_or_direct_relative:
  definition result.reduction_base equals $100.00
  definition result.value_already_reduced equals $20.00
  definition result.previous_tax_paid equals $3.00
  definition result.prior_effective_taxation equals true
  definition result.same_or_subrogated_asset equals true
  definition result.spouse_or_direct_relative equals false
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.remaining_value = $80.00
  assertion result.successive_transfer_reduction = $0.00
```
