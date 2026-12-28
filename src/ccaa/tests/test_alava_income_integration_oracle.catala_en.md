> Using Alava_income_integration

# W2-VI-05 · Integración y compensación en las dos bases imponibles

ADR 081 · CCAA_ALAVA 64 · CCAA_ALAVA 65 · CCAA_ALAVA 66

```catala
#[test]
declaration scope Test_Alava_05_BalanceBelow_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_BalanceBelow_Oracle:
  definition result.net_employment_income equals -$0.01
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals -$0.01
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = (-$0.01))
  assertion (result.savings_tax_base = $0.00)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $0.00)
  assertion (result.unused_general_capital_loss = $0.00)
  assertion (result.unused_savings_income_loss = $0.01)
  assertion (result.unused_savings_capital_loss = $0.00)

#[test]
declaration scope Test_Alava_05_BusinessBelow_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_BusinessBelow_Oracle:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals -$0.01
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals -$0.01
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = $0.00)
  assertion (result.savings_tax_base = $0.00)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $0.01)
  assertion (result.unused_general_capital_loss = $0.00)
  assertion (result.unused_savings_income_loss = $0.00)
  assertion (result.unused_savings_capital_loss = $0.01)

#[test]
declaration scope Test_Alava_05_BalanceAt_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_BalanceAt_Oracle:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = $0.00)
  assertion (result.savings_tax_base = $0.00)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $0.00)
  assertion (result.unused_general_capital_loss = $0.00)
  assertion (result.unused_savings_income_loss = $0.00)
  assertion (result.unused_savings_capital_loss = $0.00)

#[test]
declaration scope Test_Alava_05_BusinessAt_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_BusinessAt_Oracle:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = $0.00)
  assertion (result.savings_tax_base = $0.00)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $0.00)
  assertion (result.unused_general_capital_loss = $0.00)
  assertion (result.unused_savings_income_loss = $0.00)
  assertion (result.unused_savings_capital_loss = $0.00)

#[test]
declaration scope Test_Alava_05_BalanceAbove_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_BalanceAbove_Oracle:
  definition result.net_employment_income equals $0.01
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals $0.01
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = $0.01)
  assertion (result.savings_tax_base = $0.01)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $0.00)
  assertion (result.unused_general_capital_loss = $0.00)
  assertion (result.unused_savings_income_loss = $0.00)
  assertion (result.unused_savings_capital_loss = $0.00)

#[test]
declaration scope Test_Alava_05_BusinessAbove_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_BusinessAbove_Oracle:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.01
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals $0.01
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = $0.01)
  assertion (result.savings_tax_base = $0.01)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $0.00)
  assertion (result.unused_general_capital_loss = $0.00)
  assertion (result.unused_savings_income_loss = $0.00)
  assertion (result.unused_savings_capital_loss = $0.00)

# (700 − 100 + 900 − 500) × 0.25 = 250.
#[test]
declaration scope Test_Alava_05_LossPools_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_LossPools_Oracle:
  definition result.net_employment_income equals $700.00
  definition result.other_general_income_and_imputations equals -$100.00
  definition result.net_business_income equals $900.00
  definition result.general_capital_gain_or_loss equals -$300.00
  definition result.savings_income_balance equals -$200.00
  definition result.other_savings_capital_gain_or_loss equals $500.00
  definition result.listed_gain_or_loss_in_savings equals -$400.00
  definition result.prior_years_business_income_loss equals $500.00
  definition result.prior_years_general_capital_loss equals $200.00
  definition result.prior_years_savings_income_loss equals $100.00
  definition result.prior_years_savings_capital_loss equals $300.00
  assertion (result.general_tax_base = $750.00)
  assertion (result.savings_tax_base = $0.00)
  assertion (result.business_loss_offset = $500.00)
  assertion (result.unused_business_loss = $0.00)
  assertion (result.unused_general_capital_loss = $250.00)
  assertion (result.unused_savings_income_loss = $300.00)
  assertion (result.unused_savings_capital_loss = $200.00)

#[test]
declaration scope Test_Alava_05_SameGroupFirst_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_SameGroupFirst_Oracle:
  definition result.net_employment_income equals $800.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.00
  definition result.general_capital_gain_or_loss equals $600.00
  definition result.savings_income_balance equals $600.00
  definition result.other_savings_capital_gain_or_loss equals $500.00
  definition result.listed_gain_or_loss_in_savings equals $100.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $1,000.00
  definition result.prior_years_savings_income_loss equals $300.00
  definition result.prior_years_savings_capital_loss equals $200.00
  assertion (result.general_tax_base = $600.00)
  assertion (result.savings_tax_base = $700.00)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $0.00)
  assertion (result.unused_general_capital_loss = $200.00)
  assertion (result.unused_savings_income_loss = $0.00)
  assertion (result.unused_savings_capital_loss = $0.00)

#[test]
declaration scope Test_Alava_05_NegativeGeneral_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_NegativeGeneral_Oracle:
  definition result.net_employment_income equals -$500.00
  definition result.other_general_income_and_imputations equals $100.00
  definition result.net_business_income equals -$300.00
  definition result.general_capital_gain_or_loss equals -$60.00
  definition result.savings_income_balance equals $400.00
  definition result.other_savings_capital_gain_or_loss equals -$250.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $600.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = (-$400.00))
  assertion (result.savings_tax_base = $400.00)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $900.00)
  assertion (result.unused_general_capital_loss = $60.00)
  assertion (result.unused_savings_income_loss = $0.00)
  assertion (result.unused_savings_capital_loss = $250.00)

#[test]
declaration scope Test_Alava_05_ExhaustBusiness_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_ExhaustBusiness_Oracle:
  definition result.net_employment_income equals $500.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $400.00
  definition result.general_capital_gain_or_loss equals $800.00
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $600.00
  definition result.prior_years_general_capital_loss equals $500.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = $800.00)
  assertion (result.savings_tax_base = $0.00)
  assertion (result.business_loss_offset = $400.00)
  assertion (result.unused_business_loss = $200.00)
  assertion (result.unused_general_capital_loss = $0.00)
  assertion (result.unused_savings_income_loss = $0.00)
  assertion (result.unused_savings_capital_loss = $0.00)

#[test]
declaration scope Test_Alava_05_IncomeLossOnly_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_IncomeLossOnly_Oracle:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals -$150.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $600.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = $0.00)
  assertion (result.savings_tax_base = $600.00)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $0.00)
  assertion (result.unused_general_capital_loss = $0.00)
  assertion (result.unused_savings_income_loss = $150.00)
  assertion (result.unused_savings_capital_loss = $0.00)

# 100.01 × 0.75 = 75.0075.
#[test]
declaration scope Test_Alava_05_QuarterCent_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_QuarterCent_Oracle:
  definition result.net_employment_income equals $100.01
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.00
  definition result.general_capital_gain_or_loss equals -$100.00
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = $75.01)
  assertion (result.savings_tax_base = $0.00)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $0.00)
  assertion (result.unused_general_capital_loss = $75.00)
  assertion (result.unused_savings_income_loss = $0.00)
  assertion (result.unused_savings_capital_loss = $0.00)

#[test]
declaration scope Test_Alava_05_NegativePending_Oracle:
  result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_Alava_05_NegativePending_Oracle:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $100.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals $100.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals -$10.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals -$20.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion (result.general_tax_base = $100.00)
  assertion (result.savings_tax_base = $100.00)
  assertion (result.business_loss_offset = $0.00)
  assertion (result.unused_business_loss = $0.00)
  assertion (result.unused_general_capital_loss = $0.00)
  assertion (result.unused_savings_income_loss = $0.00)
  assertion (result.unused_savings_capital_loss = $0.00)
```
