> Using Bizkaia_income_integration
> Using Fiscal_types

# Tests (Oracle) — W2-BI-12 Integración de rentas

Casos calculados desde los arts. 62, 63, 65 y 66 de la Norma Foral 13/2013 fijada en `sources/ccaa/2026/bizkaia/NF-13-2013.md`.

```catala
#[test]
declaration scope Test_Bizkaia_W2BI12_Empty_All_Zero:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration

scope Test_Bizkaia_W2BI12_Empty_All_Zero:
  # Arts. 62, 65 y 66: general y ahorro se integran en compartimentos separados; pérdidas con los límites legales.
  definition result.net_employment_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.capital_gain_or_loss equals $0.00
  definition result.imputed_income equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.savings_capital_gain_or_loss_balance equals $0.00
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $0.00
  assertion result.savings_tax_base = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI12_General_Income_And_Imputation:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration

scope Test_Bizkaia_W2BI12_General_Income_And_Imputation:
  # Arts. 62, 65 y 66: general y ahorro se integran en compartimentos separados; pérdidas con los límites legales.
  definition result.net_employment_income equals $10,000.00
  definition result.net_business_income equals $0.00
  definition result.net_real_estate_income equals $2,000.00
  definition result.net_movable_capital_income equals $0.00
  definition result.capital_gain_or_loss equals $0.00
  definition result.imputed_income equals $500.00
  definition result.savings_income_balance equals $0.00
  definition result.savings_capital_gain_or_loss_balance equals $0.00
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $12,500.00
  assertion result.savings_tax_base = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI12_Savings_Buckets_Separate:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration

scope Test_Bizkaia_W2BI12_Savings_Buckets_Separate:
  # Arts. 62, 65 y 66: general y ahorro se integran en compartimentos separados; pérdidas con los límites legales.
  definition result.net_employment_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.capital_gain_or_loss equals $0.00
  definition result.imputed_income equals $0.00
  definition result.savings_income_balance equals $1,000.00
  definition result.savings_capital_gain_or_loss_balance equals $2,000.00
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $0.00
  assertion result.savings_tax_base = $3,000.00

#[test]
declaration scope Test_Bizkaia_W2BI12_Business_And_Prior_Loss:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration

scope Test_Bizkaia_W2BI12_Business_And_Prior_Loss:
  # Arts. 62, 65 y 66: general y ahorro se integran en compartimentos separados; pérdidas con los límites legales.
  definition result.net_employment_income equals $0.00
  definition result.net_business_income equals $10,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.capital_gain_or_loss equals $0.00
  definition result.imputed_income equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.savings_capital_gain_or_loss_balance equals $0.00
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $3,000.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $7,000.00
  assertion result.savings_tax_base = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI12_General_Capital_Loss_25pct_Limit:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration

scope Test_Bizkaia_W2BI12_General_Capital_Loss_25pct_Limit:
  # Arts. 62, 65 y 66: general y ahorro se integran en compartimentos separados; pérdidas con los límites legales.
  definition result.net_employment_income equals $10,000.00
  definition result.net_business_income equals $0.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.capital_gain_or_loss equals -$5,000.00
  definition result.imputed_income equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.savings_capital_gain_or_loss_balance equals $0.00
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $7,500.00
  assertion result.savings_tax_base = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI12_General_Capital_Loss_Clamped:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration

scope Test_Bizkaia_W2BI12_General_Capital_Loss_Clamped:
  # Arts. 62, 65 y 66: general y ahorro se integran en compartimentos separados; pérdidas con los límites legales.
  definition result.net_employment_income equals $10,000.00
  definition result.net_business_income equals $0.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.capital_gain_or_loss equals -$10,000.00
  definition result.imputed_income equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.savings_capital_gain_or_loss_balance equals $0.00
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $7,500.00
  assertion result.savings_tax_base = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI12_Negative_All_Balances:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration

scope Test_Bizkaia_W2BI12_Negative_All_Balances:
  # Arts. 62, 65 y 66: general y ahorro se integran en compartimentos separados; pérdidas con los límites legales.
  definition result.net_employment_income equals -$1,000.00
  definition result.net_business_income equals -$2,000.00
  definition result.net_real_estate_income equals -$300.00
  definition result.net_movable_capital_income equals -$200.00
  definition result.capital_gain_or_loss equals -$1,000.00
  definition result.imputed_income equals -$100.00
  definition result.savings_income_balance equals -$300.00
  definition result.savings_capital_gain_or_loss_balance equals -$200.00
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = -$3,600.00
  assertion result.savings_tax_base = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI12_Savings_Prior_Losses:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration

scope Test_Bizkaia_W2BI12_Savings_Prior_Losses:
  # Arts. 62, 65 y 66: general y ahorro se integran en compartimentos separados; pérdidas con los límites legales.
  definition result.net_employment_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.capital_gain_or_loss equals $0.00
  definition result.imputed_income equals $0.00
  definition result.savings_income_balance equals $10,000.00
  definition result.savings_capital_gain_or_loss_balance equals $5,000.00
  definition result.prior_years_general_capital_loss equals $0
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $2,000.00
  definition result.prior_years_savings_capital_loss equals $1,000.00
  assertion result.general_tax_base = $0.00
  assertion result.savings_tax_base = $12,000.00
```

```catala

#[test]
declaration scope Test_BI12_General_Capital_Loss_Carryforward_25pct_Oracle:
  output result scope Bizkaia_income_integration.BizkaiaIncomeIntegration
scope Test_BI12_General_Capital_Loss_Carryforward_25pct_Oracle:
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
