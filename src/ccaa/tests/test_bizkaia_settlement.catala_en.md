> Using Bizkaia_settlement
> Using Fiscal_types

# W2-BI-29 — Cuota diferencial y gravamen especial

```catala
#[test]
declaration scope Test_BI29_Levy_9999_99:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy
scope Test_BI29_Levy_9999_99:
  definition result.transmission_value_of_listed_securities equals $9,999.99
  definition result.option_for_the_special_levy equals true
  assertion result.listed_securities_special_levy = $300.00

#[test]
declaration scope Test_BI29_Levy_10000:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy
scope Test_BI29_Levy_10000:
  definition result.transmission_value_of_listed_securities equals $10,000.00
  definition result.option_for_the_special_levy equals true
  assertion result.listed_securities_special_levy = $0.00

#[test]
declaration scope Test_BI29_Levy_10000_01:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy
scope Test_BI29_Levy_10000_01:
  definition result.transmission_value_of_listed_securities equals $10,000.01
  definition result.option_for_the_special_levy equals true
  assertion result.listed_securities_special_levy = $0.00

#[test]
declaration scope Test_BI29_Levy_Option_Not_Elected:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy
scope Test_BI29_Levy_Option_Not_Elected:
  definition result.transmission_value_of_listed_securities equals $100.00
  definition result.option_for_the_special_levy equals false
  assertion result.listed_securities_special_levy = $0.00

#[test]
declaration scope Test_BI29_Levy_Negative_Value:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy
scope Test_BI29_Levy_Negative_Value:
  definition result.transmission_value_of_listed_securities equals -$5.00
  definition result.option_for_the_special_levy equals true
  assertion result.listed_securities_special_levy = $0.00

#[test]
declaration scope Test_BI29_Differential_Tax_Refund:
  output result scope Bizkaia_settlement.BizkaiaSettlement
scope Test_BI29_Differential_Tax_Refund:
  definition result.net_tax equals $1,000.00
  definition result.withholdings_and_payments_on_account equals $1,250.00
  definition result.non_resident_tax_paid_on_residence_change equals $0.00
  definition result.territory equals Bizkaia
  assertion result.differential_tax = -$250.00
  assertion result.residence_territory = Basque content Bizkaia

#[test]
declaration scope Test_BI29_Differential_Tax_With_Change_Of_Residence:
  output result scope Bizkaia_settlement.BizkaiaSettlement
scope Test_BI29_Differential_Tax_With_Change_Of_Residence:
  definition result.net_tax equals $1,000.00
  definition result.withholdings_and_payments_on_account equals $300.00
  definition result.non_resident_tax_paid_on_residence_change equals $200.00
  definition result.territory equals Bizkaia
  assertion result.differential_tax = $500.00
```
