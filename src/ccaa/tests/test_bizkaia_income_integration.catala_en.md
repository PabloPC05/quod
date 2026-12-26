> Using Bizkaia_income_integration

# Fronteras W2-BI-12 — arts. 64, 65 y 66

```catala
#[test]
declaration scope Test_BI12_General_Capital_Loss_Uses_Unrounded_25pct:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration
scope Test_BI12_General_Capital_Loss_Uses_Unrounded_25pct:
  definition result.net_employment_income equals $0.02
  definition result.net_business_income equals $0
  definition result.net_real_estate_income equals $0
  definition result.net_movable_capital_income equals $0
  definition result.capital_gain_or_loss equals $0 - $0.01
  definition result.imputed_income equals $0
  definition result.savings_income_balance equals $0
  definition result.savings_capital_gain_or_loss_balance equals $0
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0
  definition result.prior_years_savings_income_loss equals $0
  definition result.prior_years_savings_capital_loss equals $0
  assertion result.general_tax_base = $0.02
```

Se cubren saldos negativos, bases general y del ahorro, compensaciones pendientes y cero.

```catala
#[test]
declaration scope Test_BI12_General_Income_Integration:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration
scope Test_BI12_General_Income_Integration:
  definition result.net_employment_income equals $10,000.00
  definition result.net_business_income equals $2,000.00
  definition result.net_real_estate_income equals $1,000.00
  definition result.net_movable_capital_income equals $500.00
  definition result.capital_gain_or_loss equals $100.00
  definition result.imputed_income equals $0
  definition result.savings_income_balance equals $0
  definition result.savings_capital_gain_or_loss_balance equals $0
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0
  definition result.prior_years_savings_income_loss equals $0
  definition result.prior_years_savings_capital_loss equals $0
  assertion result.general_tax_base = $13,600.00
  assertion result.savings_tax_base = $0

#[test]
declaration scope Test_BI12_Savings_Positive_Sums:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration
scope Test_BI12_Savings_Positive_Sums:
  definition result.net_employment_income equals $0
  definition result.net_business_income equals $0
  definition result.net_real_estate_income equals $0
  definition result.net_movable_capital_income equals $0
  definition result.capital_gain_or_loss equals $0
  definition result.imputed_income equals $0
  definition result.savings_income_balance equals $100.00
  definition result.savings_capital_gain_or_loss_balance equals $200.00
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0
  definition result.prior_years_savings_income_loss equals $0
  definition result.prior_years_savings_capital_loss equals $0
  assertion result.general_tax_base = $0
  assertion result.savings_tax_base = $300.00

#[test]
declaration scope Test_BI12_Negative_Savings_Balances:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration
scope Test_BI12_Negative_Savings_Balances:
  definition result.net_employment_income equals $0
  definition result.net_business_income equals $0
  definition result.net_real_estate_income equals $0
  definition result.net_movable_capital_income equals $0
  definition result.capital_gain_or_loss equals $0 - $1.00
  definition result.imputed_income equals $0
  definition result.savings_income_balance equals $0 - $100.00
  definition result.savings_capital_gain_or_loss_balance equals $0 - $200.00
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0
  definition result.prior_years_savings_income_loss equals $0
  definition result.prior_years_savings_capital_loss equals $0
  assertion result.general_tax_base = $0
  assertion result.savings_tax_base = $0
```

```catala

#[test]
declaration scope Test_BI12_General_Capital_Loss_Carryforward_25pct:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration
scope Test_BI12_General_Capital_Loss_Carryforward_25pct:
  definition result.net_employment_income equals $100.00
  definition result.net_business_income equals $0.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.capital_gain_or_loss equals -$100.00
  definition result.imputed_income equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.savings_capital_gain_or_loss_balance equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $100.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $75.00
```
