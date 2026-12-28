> Using Alava_income_integration

# W2-VI-05 · Integración y compensación en las dos bases imponibles · Coder

```catala
#[test]
declaration scope Test_VI05_signed__0_01:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_signed__0_01:
  definition result.net_employment_income equals (-$0.01)
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals (-$0.01)
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = (-$0.01)
  assertion result.savings_tax_base = $0.00
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $0.00
  assertion result.unused_general_capital_loss = $0.00
  assertion result.unused_savings_income_loss = $0.01
  assertion result.unused_savings_capital_loss = $0.00
```

```catala
#[test]
declaration scope Test_VI05_business__0_01:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_business__0_01:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals (-$0.01)
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $0.00
  assertion result.savings_tax_base = $0.00
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $0.01
  assertion result.unused_general_capital_loss = $0.00
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $0.00
```

```catala
#[test]
declaration scope Test_VI05_capital__0_01:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_capital__0_01:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.00
  definition result.general_capital_gain_or_loss equals (-$0.01)
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals (-$0.01)
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $0.00
  assertion result.savings_tax_base = $0.00
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $0.00
  assertion result.unused_general_capital_loss = $0.01
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $0.01
```

```catala
#[test]
declaration scope Test_VI05_signed_0:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_signed_0:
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
  assertion result.general_tax_base = $0.00
  assertion result.savings_tax_base = $0.00
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $0.00
  assertion result.unused_general_capital_loss = $0.00
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $0.00
```

```catala
#[test]
declaration scope Test_VI05_business_0:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_business_0:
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
  assertion result.general_tax_base = $0.00
  assertion result.savings_tax_base = $0.00
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $0.00
  assertion result.unused_general_capital_loss = $0.00
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $0.00
```

```catala
#[test]
declaration scope Test_VI05_capital_0:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_capital_0:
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
  assertion result.general_tax_base = $0.00
  assertion result.savings_tax_base = $0.00
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $0.00
  assertion result.unused_general_capital_loss = $0.00
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $0.00
```

```catala
#[test]
declaration scope Test_VI05_signed_0_01:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_signed_0_01:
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
  assertion result.general_tax_base = $0.01
  assertion result.savings_tax_base = $0.01
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $0.00
  assertion result.unused_general_capital_loss = $0.00
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $0.00
```

```catala
#[test]
declaration scope Test_VI05_business_0_01:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_business_0_01:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.01
  definition result.general_capital_gain_or_loss equals $0.00
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $0.01
  assertion result.savings_tax_base = $0.00
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $0.00
  assertion result.unused_general_capital_loss = $0.00
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $0.00
```

```catala
#[test]
declaration scope Test_VI05_capital_0_01:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_capital_0_01:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $0.00
  definition result.general_capital_gain_or_loss equals $0.01
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.01
  definition result.prior_years_business_income_loss equals $0.00
  definition result.prior_years_general_capital_loss equals $0.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $0.01
  assertion result.savings_tax_base = $0.01
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $0.00
  assertion result.unused_general_capital_loss = $0.00
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $0.00
```

```catala
#[test]
declaration scope Test_VI05_single_limit:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_single_limit:
  definition result.net_employment_income equals $1,000.00
  definition result.other_general_income_and_imputations equals (-$100.00)
  definition result.net_business_income equals $600.00
  definition result.general_capital_gain_or_loss equals (-$100.00)
  definition result.savings_income_balance equals (-$50.00)
  definition result.other_savings_capital_gain_or_loss equals $300.00
  definition result.listed_gain_or_loss_in_savings equals (-$60.00)
  definition result.prior_years_business_income_loss equals $300.00
  definition result.prior_years_general_capital_loss equals $300.00
  definition result.prior_years_savings_income_loss equals $100.00
  definition result.prior_years_savings_capital_loss equals $50.00
  assertion result.general_tax_base = $900.00
  assertion result.savings_tax_base = $190.00
  assertion result.business_loss_offset = $300.00
  assertion result.unused_business_loss = $0.00
  assertion result.unused_general_capital_loss = $100.00
  assertion result.unused_savings_income_loss = $150.00
  assertion result.unused_savings_capital_loss = $0.00
```

```catala
#[test]
declaration scope Test_VI05_carry_forward:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_carry_forward:
  definition result.net_employment_income equals (-$200.00)
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals (-$500.00)
  definition result.general_capital_gain_or_loss equals $350.00
  definition result.savings_income_balance equals $100.00
  definition result.other_savings_capital_gain_or_loss equals (-$100.00)
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $250.00
  definition result.prior_years_general_capital_loss equals $300.00
  definition result.prior_years_savings_income_loss equals $40.00
  definition result.prior_years_savings_capital_loss equals $20.00
  assertion result.general_tax_base = (-$150.00)
  assertion result.savings_tax_base = $60.00
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $750.00
  assertion result.unused_general_capital_loss = $0.00
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $120.00
```

```catala
#[test]
declaration scope Test_VI05_prior_losses:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_prior_losses:
  definition result.net_employment_income equals $1,000.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $200.00
  definition result.general_capital_gain_or_loss equals $200.00
  definition result.savings_income_balance equals $0.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals $300.00
  definition result.prior_years_general_capital_loss equals $500.00
  definition result.prior_years_savings_income_loss equals $0.00
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $750.00
  assertion result.savings_tax_base = $0.00
  assertion result.business_loss_offset = $200.00
  assertion result.unused_business_loss = $100.00
  assertion result.unused_general_capital_loss = $50.00
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $0.00
```

```catala
#[test]
declaration scope Test_VI05_invalid_carry:
  output result scope Alava_income_integration.AlavaIncomeIntegration

scope Test_VI05_invalid_carry:
  definition result.net_employment_income equals $0.00
  definition result.other_general_income_and_imputations equals $0.00
  definition result.net_business_income equals $100.00
  definition result.general_capital_gain_or_loss equals $100.00
  definition result.savings_income_balance equals $100.00
  definition result.other_savings_capital_gain_or_loss equals $0.00
  definition result.listed_gain_or_loss_in_savings equals $0.00
  definition result.prior_years_business_income_loss equals (-$100.00)
  definition result.prior_years_general_capital_loss equals (-$100.00)
  definition result.prior_years_savings_income_loss equals (-$100.00)
  definition result.prior_years_savings_capital_loss equals $0.00
  assertion result.general_tax_base = $200.00
  assertion result.savings_tax_base = $100.00
  assertion result.business_loss_offset = $0.00
  assertion result.unused_business_loss = $0.00
  assertion result.unused_general_capital_loss = $0.00
  assertion result.unused_savings_income_loss = $0.00
  assertion result.unused_savings_capital_loss = $0.00
```
