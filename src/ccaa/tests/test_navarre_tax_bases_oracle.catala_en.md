> Using Navarre_tax_bases

# Tests (Oracle) — W2-NA-05 Base general y base del ahorro

Casos calculados desde los arts. 12, 53 y 54 de la fuente oficial fijada. La base general suma los componentes generales y compensa saldos negativos previos hasta el 25 % del saldo positivo; la del ahorro se forma con sus dos categorías positivas y aplica el límite equivalente a la compensación declarada.

```catala
#[test]
declaration scope Test_Navarre_W2NA05_Zero_General_Boundary:
  output result scope Navarre_tax_bases.NavarreGeneralTaxBase

scope Test_Navarre_W2NA05_Zero_General_Boundary:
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
declaration scope Test_Navarre_W2NA05_One_Cent_General_Boundary:
  output result scope Navarre_tax_bases.NavarreGeneralTaxBase

scope Test_Navarre_W2NA05_One_Cent_General_Boundary:
  definition result.net_employment_income equals $0.01
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.capital_gain_or_loss_balance equals $0.00
  definition result.attributed_and_imputed_income equals $0.00
  definition result.prior_years_negative_capital_balance equals $0.00
  assertion result.general_tax_base = $0.01
  assertion result.pending_negative_capital_balance = $0.00

#[test]
declaration scope Test_Navarre_W2NA05_General_Negative_Money:
  output result scope Navarre_tax_bases.NavarreGeneralTaxBase

scope Test_Navarre_W2NA05_General_Negative_Money:
  definition result.net_employment_income equals $1,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.capital_gain_or_loss_balance equals -$400.00
  definition result.attributed_and_imputed_income equals $0.00
  definition result.prior_years_negative_capital_balance equals $0.00
  assertion result.general_tax_base = $750.00
  assertion result.pending_negative_capital_balance = -$150.00

#[test]
declaration scope Test_Navarre_W2NA05_General_Prior_Year_Compensation:
  output result scope Navarre_tax_bases.NavarreGeneralTaxBase

scope Test_Navarre_W2NA05_General_Prior_Year_Compensation:
  definition result.net_employment_income equals $1,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.capital_gain_or_loss_balance equals $0.00
  definition result.attributed_and_imputed_income equals $0.00
  definition result.prior_years_negative_capital_balance equals $100.00
  assertion result.general_tax_base = $900.00
  assertion result.pending_negative_capital_balance = $0.00

#[test]
declaration scope Test_Navarre_W2NA05_General_Pending_Compensation:
  output result scope Navarre_tax_bases.NavarreGeneralTaxBase

scope Test_Navarre_W2NA05_General_Pending_Compensation:
  definition result.net_employment_income equals $1,000.00
  definition result.net_real_estate_income equals $0.00
  definition result.net_movable_capital_income equals $0.00
  definition result.net_business_income equals $0.00
  definition result.capital_gain_or_loss_balance equals $0.00
  definition result.attributed_and_imputed_income equals $0.00
  definition result.prior_years_negative_capital_balance equals $300.00
  assertion result.general_tax_base = $750.00
  assertion result.pending_negative_capital_balance = -$50.00

#[test]
declaration scope Test_Navarre_W2NA05_Savings_Negative_Money:
  output result scope Navarre_tax_bases.NavarreSavingsTaxBase

scope Test_Navarre_W2NA05_Savings_Negative_Money:
  definition result.savings_mobiliary_income equals $1,000.00
  definition result.savings_capital_variation equals -$400.00
  definition result.prior_years_negative_savings_balance equals $0.00
  assertion result.savings_tax_base = $750.00
  assertion result.pending_negative_savings_balance = -$150.00

#[test]
declaration scope Test_Navarre_W2NA05_Savings_Prior_Year_Compensation:
  output result scope Navarre_tax_bases.NavarreSavingsTaxBase

scope Test_Navarre_W2NA05_Savings_Prior_Year_Compensation:
  definition result.savings_mobiliary_income equals $1,000.00
  definition result.savings_capital_variation equals $0.00
  definition result.prior_years_negative_savings_balance equals $100.00
  assertion result.savings_tax_base = $900.00
  assertion result.pending_negative_savings_balance = $0.00

#[test]
declaration scope Test_Navarre_W2NA05_Savings_Pending_Compensation:
  output result scope Navarre_tax_bases.NavarreSavingsTaxBase

scope Test_Navarre_W2NA05_Savings_Pending_Compensation:
  definition result.savings_mobiliary_income equals $1,000.00
  definition result.savings_capital_variation equals $0.00
  definition result.prior_years_negative_savings_balance equals $300.00
  assertion result.savings_tax_base = $700.00
  assertion result.pending_negative_savings_balance = $0.00
```
