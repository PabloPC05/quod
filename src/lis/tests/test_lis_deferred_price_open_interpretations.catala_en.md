> Using Lis_deferred_price_open_interpretations

# Tests (Coder) — W4-IS-10

```catala
#[test]
declaration scope Test_W4IS10_Financial_Separated:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceFinancialComponent

scope Test_W4IS10_Financial_Separated:
  definition result.commercial_transfer_rent equals $1,000.00
  definition result.financial_component_separable equals true
  definition result.explicit_or_implicit_financial_component equals $100.00
  assertion result.outcome.determination_status = FinancialComponentSeparated
  assertion result.outcome.commercial_rent = Present content $1,000.00
  assertion result.outcome.financial_component = Present content $100.00

#[test]
declaration scope Test_W4IS10_Financial_Not_Separable:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceFinancialComponent

scope Test_W4IS10_Financial_Not_Separable:
  definition result.commercial_transfer_rent equals $1,000.00
  definition result.financial_component_separable equals false
  definition result.explicit_or_implicit_financial_component equals $100.00
  assertion result.outcome.determination_status = FinancialComponentNotSeparable
  assertion result.outcome.commercial_rent = Absent
  assertion result.outcome.financial_component = Absent

#[test]
declaration scope Test_W4IS10_Accrual_Election_Applies:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceAccrualElection

scope Test_W4IS10_Accrual_Election_Applies:
  definition result.operation_rent equals $1,234.56
  definition result.operation_accrual_date equals |2026-06-30|
  definition result.tax_period_start_date equals |2026-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.accrual_option_elected_in_first_return equals true
  assertion result.rent_integrated_in_period = $1,234.56

#[test]
declaration scope Test_W4IS10_Accrual_Election_Not_Exercised:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceAccrualElection

scope Test_W4IS10_Accrual_Election_Not_Exercised:
  definition result.operation_rent equals $1,234.56
  definition result.operation_accrual_date equals |2026-06-30|
  definition result.tax_period_start_date equals |2026-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.accrual_option_elected_in_first_return equals false
  assertion result.rent_integrated_in_period = $0.00

#[test]
declaration scope Test_W4IS10_Accrual_Election_Accrual_In_Prior_Period:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceAccrualElection

scope Test_W4IS10_Accrual_Election_Accrual_In_Prior_Period:
  definition result.operation_rent equals $1,234.56
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.tax_period_start_date equals |2026-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.accrual_option_elected_in_first_return equals true
  assertion result.rent_integrated_in_period = $0.00

#[test]
declaration scope Test_W4IS10_Impairment_Zero_Total_Receivable:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredInstalmentCreditImpairment

scope Test_W4IS10_Impairment_Zero_Total_Receivable:
  definition result.impairment_loss_amount equals $100.00
  definition result.total_receivable_amount equals $0.00
  definition result.receivable_amount_corresponding_to_integrated_cost_or_rent equals $0.00
  assertion result.outcome.determination_status = NoIntegratedCreditAmount
  assertion result.outcome.deductible_impairment_loss = Absent

#[test]
declaration scope Test_W4IS10_Impairment_Proportional:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredInstalmentCreditImpairment

scope Test_W4IS10_Impairment_Proportional:
  definition result.impairment_loss_amount equals $100.00
  definition result.total_receivable_amount equals $1,000.00
  definition result.receivable_amount_corresponding_to_integrated_cost_or_rent equals $250.00
  assertion result.outcome.determination_status = ImpairmentDeductionDetermined
  assertion result.outcome.deductible_impairment_loss = Present content $25.00

#[test]
declaration scope Test_W4IS10_Impairment_PositiveCentIntegratedCredit:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredInstalmentCreditImpairment

scope Test_W4IS10_Impairment_PositiveCentIntegratedCredit:
  definition result.impairment_loss_amount equals $100.00
  definition result.total_receivable_amount equals $100.00
  definition result.receivable_amount_corresponding_to_integrated_cost_or_rent equals $0.01
  assertion result.outcome.determination_status = ImpairmentDeductionDetermined
  assertion result.outcome.deductible_impairment_loss = Present content $0.01

#[test]
declaration scope Test_W4IS10_Partial_Early_Realisation:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPricePartialEarlyRealisation

scope Test_W4IS10_Partial_Early_Realisation:
  definition result.pending_rent_not_integrated equals $300.00
  definition result.deferred_price_pending equals $1,000.00
  definition result.amount_early_realised equals $400.00
  assertion result.rent_integrated_on_early_realisation = $120.00

#[test]
declaration scope Test_W4IS10_Full_Early_Realisation:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPricePartialEarlyRealisation

scope Test_W4IS10_Full_Early_Realisation:
  definition result.pending_rent_not_integrated equals $300.00
  definition result.deferred_price_pending equals $1,000.00
  definition result.amount_early_realised equals $1,000.00
  assertion result.rent_integrated_on_early_realisation = $300.00

#[test]
declaration scope Test_W4IS10_Zero_Divisor:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPricePartialEarlyRealisation

scope Test_W4IS10_Zero_Divisor:
  definition result.pending_rent_not_integrated equals $300.00
  definition result.deferred_price_pending equals $0.00
  definition result.amount_early_realised equals $0.00
  assertion result.rent_integrated_on_early_realisation = $0.00

#[test]
declaration scope Test_W4IS10_Negative_Money:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPricePartialEarlyRealisation

scope Test_W4IS10_Negative_Money:
  definition result.pending_rent_not_integrated equals -$100.00
  definition result.deferred_price_pending equals $500.00
  definition result.amount_early_realised equals $100.00
  assertion result.rent_integrated_on_early_realisation = -$20.00

```
