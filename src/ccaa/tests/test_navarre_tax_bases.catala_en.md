> Using Navarre_tax_bases

# Tests (Coder) — W2-NA-05

Se prueban la frontera de cero ($0.00 y $0.01), saldos negativos y el límite de compensación del 25 por 100 en ambos ámbitos de la base.

```catala
#[test]
declaration scope Test_W2NA05_General_Zero:
  output result scope Navarre_tax_bases.NavarreGeneralTaxBase
scope Test_W2NA05_General_Zero:
  definition result.net_employment_income equals $0.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.capital_gain_or_loss_balance equals $0.00
  definition result.attributed_and_imputed_income equals $0.00
  definition result.prior_years_negative_capital_balance equals $0.00
  assertion result.general_tax_base = $0.00
  assertion result.pending_negative_capital_balance = $0.00

#[test]
declaration scope Test_W2NA05_General_One_Cent:
  output result scope Navarre_tax_bases.NavarreGeneralTaxBase
scope Test_W2NA05_General_One_Cent:
  definition result.net_employment_income equals $0.01
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.capital_gain_or_loss_balance equals $0.00
  definition result.attributed_and_imputed_income equals $0.00
  definition result.prior_years_negative_capital_balance equals $0.00
  assertion result.general_tax_base = $0.01

#[test]
declaration scope Test_W2NA05_General_Loss_One_Cent:
  output result scope Navarre_tax_bases.NavarreGeneralTaxBase
scope Test_W2NA05_General_Loss_One_Cent:
  definition result.net_employment_income equals $0.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.capital_gain_or_loss_balance equals -$0.01
  definition result.attributed_and_imputed_income equals $0.00
  definition result.prior_years_negative_capital_balance equals $0.00
  assertion result.general_tax_base = $0.00
  assertion result.pending_negative_capital_balance = -$0.01

#[test]
declaration scope Test_W2NA05_General_Gain_One_Cent:
  output result scope Navarre_tax_bases.NavarreGeneralTaxBase
scope Test_W2NA05_General_Gain_One_Cent:
  definition result.net_employment_income equals $0.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.capital_gain_or_loss_balance equals $0.01
  definition result.attributed_and_imputed_income equals $0.00
  definition result.prior_years_negative_capital_balance equals $0.00
  assertion result.general_tax_base = $0.01
  assertion result.pending_negative_capital_balance = $0.00

#[test]
declaration scope Test_W2NA05_General_Loss_Compensation:
  output result scope Navarre_tax_bases.NavarreGeneralTaxBase
scope Test_W2NA05_General_Loss_Compensation:
  definition result.net_employment_income equals $100.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.capital_gain_or_loss_balance equals -$40.00
  definition result.attributed_and_imputed_income equals $0.00
  definition result.prior_years_negative_capital_balance equals $0.00
  assertion result.general_tax_base = $75.00
  assertion result.pending_negative_capital_balance = -$15.00

#[test]
declaration scope Test_W2NA05_Savings_Zero:
  output result scope Navarre_tax_bases.NavarreSavingsTaxBase
scope Test_W2NA05_Savings_Zero:
  definition result.savings_mobiliary_income equals $0.00
  definition result.savings_capital_variation equals $0.00
  definition result.prior_years_negative_savings_balance equals $0.00
  assertion result.savings_tax_base = $0.00
  assertion result.pending_negative_savings_balance = $0.00

#[test]
declaration scope Test_W2NA05_Savings_One_Cent:
  output result scope Navarre_tax_bases.NavarreSavingsTaxBase
scope Test_W2NA05_Savings_One_Cent:
  definition result.savings_mobiliary_income equals $0.01
  definition result.savings_capital_variation equals $0.00
  definition result.prior_years_negative_savings_balance equals $0.00
  assertion result.savings_tax_base = $0.01

#[test]
declaration scope Test_W2NA05_Negative_Savings:
  output result scope Navarre_tax_bases.NavarreSavingsTaxBase
scope Test_W2NA05_Negative_Savings:
  definition result.savings_mobiliary_income equals $100.00
  definition result.savings_capital_variation equals -$40.00
  definition result.prior_years_negative_savings_balance equals $0.00
  assertion result.savings_tax_base = $75.00
  assertion result.pending_negative_savings_balance = -$15.00

```
