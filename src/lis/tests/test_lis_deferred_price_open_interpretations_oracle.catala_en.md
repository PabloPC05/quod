# Oracle ciego — W4-IS-10

Los valores aplican las decisiones D-7 a D-10 de ADR 078: separar el devengo financiero de la renta comercial aplazada; limitar el deterioro a la proporción del crédito ya integrada; hacer vinculante la opción acreditada por el devengo; y, ante realización anticipada, integrar renta pendiente por la proporción del precio aplazado que se realiza.

> Using Lis_deferred_price_open_interpretations

```catala
#[test]
declaration scope Test_W4IS10_FinancialComponent_Separated_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceFinancialComponent

scope Test_W4IS10_FinancialComponent_Separated_Oracle:
  definition result.commercial_transfer_rent equals $100.00
  definition result.financial_component_separable equals true
  definition result.explicit_or_implicit_financial_component equals $12.00
  assertion result.outcome = Lis_deferred_price_open_interpretations.LisDeferredPriceFinancialOutcome {
      -- determination_status: FinancialComponentSeparated

      -- commercial_rent: Present content $100.00

      -- financial_component: Present content $12.00

    }

#[test]
declaration scope Test_W4IS10_FinancialComponent_NotSeparable_HasNoAmounts_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceFinancialComponent

scope Test_W4IS10_FinancialComponent_NotSeparable_HasNoAmounts_Oracle:
  definition result.commercial_transfer_rent equals $100.00
  definition result.financial_component_separable equals false
  definition result.explicit_or_implicit_financial_component equals $12.00
  assertion result.outcome = Lis_deferred_price_open_interpretations.LisDeferredPriceFinancialOutcome {
      -- determination_status: FinancialComponentNotSeparable

      -- commercial_rent: Absent

      -- financial_component: Absent

    }

#[test]
declaration scope Test_W4IS10_FinancialComponent_NegativeMoney_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceFinancialComponent

scope Test_W4IS10_FinancialComponent_NegativeMoney_Oracle:
  definition result.commercial_transfer_rent equals -$0.01
  definition result.financial_component_separable equals true
  definition result.explicit_or_implicit_financial_component equals -$0.01
  assertion result.outcome = Lis_deferred_price_open_interpretations.LisDeferredPriceFinancialOutcome {
      -- determination_status: FinancialComponentSeparated

      -- commercial_rent: Present content -$0.01

      -- financial_component: Present content -$0.01

    }

#[test]
declaration scope Test_W4IS10_AccrualElection_ElectedInAccrualPeriod_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceAccrualElection

scope Test_W4IS10_AccrualElection_ElectedInAccrualPeriod_Oracle:
  definition result.operation_rent equals $500.00
  definition result.operation_accrual_date equals |2026-03-01|
  definition result.tax_period_start_date equals |2026-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.accrual_option_elected_in_first_return equals true
  assertion result.rent_integrated_in_period = $500.00

#[test]
declaration scope Test_W4IS10_AccrualElection_NotElected_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceAccrualElection

scope Test_W4IS10_AccrualElection_NotElected_Oracle:
  definition result.operation_rent equals $500.00
  definition result.operation_accrual_date equals |2026-03-01|
  definition result.tax_period_start_date equals |2026-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.accrual_option_elected_in_first_return equals false
  assertion result.rent_integrated_in_period = $0.00

#[test]
declaration scope Test_W4IS10_AccrualElection_OutsidePeriod_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceAccrualElection

scope Test_W4IS10_AccrualElection_OutsidePeriod_Oracle:
  definition result.operation_rent equals $500.00
  definition result.operation_accrual_date equals |2027-01-01|
  definition result.tax_period_start_date equals |2026-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.accrual_option_elected_in_first_return equals true
  assertion result.rent_integrated_in_period = $0.00

#[test]
declaration scope Test_W4IS10_AccrualElection_AccrualInPriorPeriod_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceAccrualElection

scope Test_W4IS10_AccrualElection_AccrualInPriorPeriod_Oracle:
  definition result.operation_rent equals $500.00
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.tax_period_start_date equals |2026-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.accrual_option_elected_in_first_return equals true
  assertion result.rent_integrated_in_period = $0.00

#[test]
declaration scope Test_W4IS10_AccrualElection_ZeroThreshold_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPriceAccrualElection

scope Test_W4IS10_AccrualElection_ZeroThreshold_Oracle:
  definition result.operation_rent equals $0.00
  definition result.operation_accrual_date equals |2026-03-01|
  definition result.tax_period_start_date equals |2026-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.accrual_option_elected_in_first_return equals true
  assertion result.rent_integrated_in_period = $0.00

#[test]
declaration scope Test_W4IS10_EarlyRealisation_PositiveCentThreshold_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPricePartialEarlyRealisation

scope Test_W4IS10_EarlyRealisation_PositiveCentThreshold_Oracle:
  definition result.pending_rent_not_integrated equals $0.01
  definition result.deferred_price_pending equals $1.00
  definition result.amount_early_realised equals $0.00
  assertion result.rent_integrated_on_early_realisation = $0.00

#[test]
declaration scope Test_W4IS10_Impairment_OnlyIntegratedCreditShare_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredInstalmentCreditImpairment

scope Test_W4IS10_Impairment_OnlyIntegratedCreditShare_Oracle:
  definition result.impairment_loss_amount equals $60.00
  definition result.total_receivable_amount equals $100.00
  definition result.receivable_amount_corresponding_to_integrated_cost_or_rent equals $40.00
  assertion result.outcome = Lis_deferred_price_open_interpretations.LisDeferredCreditImpairmentOutcome {
      -- determination_status: ImpairmentDeductionDetermined

      -- deductible_impairment_loss: Present content $24.00

    }

#[test]
declaration scope Test_W4IS10_Impairment_PositiveCentIntegratedCredit_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredInstalmentCreditImpairment

scope Test_W4IS10_Impairment_PositiveCentIntegratedCredit_Oracle:
  definition result.impairment_loss_amount equals $100.00
  definition result.total_receivable_amount equals $100.00
  definition result.receivable_amount_corresponding_to_integrated_cost_or_rent equals $0.01
  assertion result.outcome = Lis_deferred_price_open_interpretations.LisDeferredCreditImpairmentOutcome {
      -- determination_status: ImpairmentDeductionDetermined

      -- deductible_impairment_loss: Present content $0.01

    }

#[test]
declaration scope Test_W4IS10_Impairment_ZeroIntegratedCredit_HasNoAmount_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredInstalmentCreditImpairment

scope Test_W4IS10_Impairment_ZeroIntegratedCredit_HasNoAmount_Oracle:
  definition result.impairment_loss_amount equals $60.00
  definition result.total_receivable_amount equals $100.00
  definition result.receivable_amount_corresponding_to_integrated_cost_or_rent equals $0.00
  assertion result.outcome = Lis_deferred_price_open_interpretations.LisDeferredCreditImpairmentOutcome {
      -- determination_status: NoIntegratedCreditAmount

      -- deductible_impairment_loss: Absent

    }

#[test]
declaration scope Test_W4IS10_Impairment_ZeroReceivable_DivisorEdge_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredInstalmentCreditImpairment

scope Test_W4IS10_Impairment_ZeroReceivable_DivisorEdge_Oracle:
  definition result.impairment_loss_amount equals $60.00
  definition result.total_receivable_amount equals $0.00
  definition result.receivable_amount_corresponding_to_integrated_cost_or_rent equals $0.00
  assertion result.outcome = Lis_deferred_price_open_interpretations.LisDeferredCreditImpairmentOutcome {
      -- determination_status: NoIntegratedCreditAmount

      -- deductible_impairment_loss: Absent

    }

#[test]
declaration scope Test_W4IS10_Impairment_NegativeMoney_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredInstalmentCreditImpairment

scope Test_W4IS10_Impairment_NegativeMoney_Oracle:
  definition result.impairment_loss_amount equals -$60.00
  definition result.total_receivable_amount equals $100.00
  definition result.receivable_amount_corresponding_to_integrated_cost_or_rent equals $40.00
  assertion result.outcome = Lis_deferred_price_open_interpretations.LisDeferredCreditImpairmentOutcome {
      -- determination_status: ImpairmentDeductionDetermined

      -- deductible_impairment_loss: Present content -$24.00

    }

#[test]
declaration scope Test_W4IS10_EarlyRealisation_HalfPrice_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPricePartialEarlyRealisation

scope Test_W4IS10_EarlyRealisation_HalfPrice_Oracle:
  definition result.pending_rent_not_integrated equals $200.00
  definition result.deferred_price_pending equals $400.00
  definition result.amount_early_realised equals $200.00
  assertion result.rent_integrated_on_early_realisation = $100.00

#[test]
declaration scope Test_W4IS10_EarlyRealisation_FullPrice_IntegratesAllPendingRent_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPricePartialEarlyRealisation

scope Test_W4IS10_EarlyRealisation_FullPrice_IntegratesAllPendingRent_Oracle:
  definition result.pending_rent_not_integrated equals $200.00
  definition result.deferred_price_pending equals $400.00
  definition result.amount_early_realised equals $400.00
  assertion result.rent_integrated_on_early_realisation = $200.00

#[test]
declaration scope Test_W4IS10_EarlyRealisation_ZeroDeferredPrice_DivisorEdge_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPricePartialEarlyRealisation

scope Test_W4IS10_EarlyRealisation_ZeroDeferredPrice_DivisorEdge_Oracle:
  definition result.pending_rent_not_integrated equals $0.00
  definition result.deferred_price_pending equals $0.00
  definition result.amount_early_realised equals $0.00
  assertion result.rent_integrated_on_early_realisation = $0.00

#[test]
declaration scope Test_W4IS10_EarlyRealisation_NegativeMoney_Oracle:
  output result scope Lis_deferred_price_open_interpretations.LisDeferredPricePartialEarlyRealisation

scope Test_W4IS10_EarlyRealisation_NegativeMoney_Oracle:
  definition result.pending_rent_not_integrated equals -$200.00
  definition result.deferred_price_pending equals $400.00
  definition result.amount_early_realised equals $200.00
  assertion result.rent_integrated_on_early_realisation = -$100.00
```
