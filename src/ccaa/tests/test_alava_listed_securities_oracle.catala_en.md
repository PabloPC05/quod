> Using Alava_listed_securities

# W2-VI-04 · Opción por el gravamen especial de valores cotizados

ADR 081 · CCAA_ALAVA DA 20

```catala
#[test]
declaration scope Test_Alava_04_Zero_Oracle:
  result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_Alava_04_Zero_Oracle:
  definition result.transmission_value_of_listed_securities equals $0.00
  definition result.ordinary_listed_capital_gain_or_loss equals -$750.00
  definition result.option_for_the_special_levy equals true
  assertion (result.special_levy_applies = false)
  assertion (result.listed_securities_special_levy = $0.00)
  assertion (result.listed_gain_or_loss_in_savings = (-$750.00))

#[test]
declaration scope Test_Alava_04_Negative_Oracle:
  result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_Alava_04_Negative_Oracle:
  definition result.transmission_value_of_listed_securities equals -$1.00
  definition result.ordinary_listed_capital_gain_or_loss equals -$750.00
  definition result.option_for_the_special_levy equals true
  assertion (result.special_levy_applies = false)
  assertion (result.listed_securities_special_levy = $0.00)
  assertion (result.listed_gain_or_loss_in_savings = (-$750.00))

#[test]
declaration scope Test_Alava_04_Below_Oracle:
  result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_Alava_04_Below_Oracle:
  definition result.transmission_value_of_listed_securities equals $14,999.99
  definition result.ordinary_listed_capital_gain_or_loss equals -$750.00
  definition result.option_for_the_special_levy equals true
  assertion (result.special_levy_applies = true)
  assertion (result.listed_securities_special_levy = $450.00)
  assertion (result.listed_gain_or_loss_in_savings = $0.00)

#[test]
declaration scope Test_Alava_04_At_Oracle:
  result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_Alava_04_At_Oracle:
  definition result.transmission_value_of_listed_securities equals $15,000.00
  definition result.ordinary_listed_capital_gain_or_loss equals -$750.00
  definition result.option_for_the_special_levy equals true
  assertion (result.special_levy_applies = false)
  assertion (result.listed_securities_special_levy = $0.00)
  assertion (result.listed_gain_or_loss_in_savings = (-$750.00))

#[test]
declaration scope Test_Alava_04_Above_Oracle:
  result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_Alava_04_Above_Oracle:
  definition result.transmission_value_of_listed_securities equals $15,000.01
  definition result.ordinary_listed_capital_gain_or_loss equals -$750.00
  definition result.option_for_the_special_levy equals true
  assertion (result.special_levy_applies = false)
  assertion (result.listed_securities_special_levy = $0.00)
  assertion (result.listed_gain_or_loss_in_savings = (-$750.00))

#[test]
declaration scope Test_Alava_04_Declined_Oracle:
  result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_Alava_04_Declined_Oracle:
  definition result.transmission_value_of_listed_securities equals $8,000.00
  definition result.ordinary_listed_capital_gain_or_loss equals -$750.00
  definition result.option_for_the_special_levy equals false
  assertion (result.special_levy_applies = false)
  assertion (result.listed_securities_special_levy = $0.00)
  assertion (result.listed_gain_or_loss_in_savings = (-$750.00))

#[test]
declaration scope Test_Alava_04_Fraction_Oracle:
  result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_Alava_04_Fraction_Oracle:
  definition result.transmission_value_of_listed_securities equals $1,234.56
  definition result.ordinary_listed_capital_gain_or_loss equals -$750.00
  definition result.option_for_the_special_levy equals true
  assertion (result.special_levy_applies = true)
  assertion (result.listed_securities_special_levy = $37.04)
  assertion (result.listed_gain_or_loss_in_savings = $0.00)

#[test]
declaration scope Test_Alava_04_Cent_Oracle:
  result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_Alava_04_Cent_Oracle:
  definition result.transmission_value_of_listed_securities equals $0.01
  definition result.ordinary_listed_capital_gain_or_loss equals -$750.00
  definition result.option_for_the_special_levy equals true
  assertion (result.special_levy_applies = true)
  assertion (result.listed_securities_special_levy = $0.00)
  assertion (result.listed_gain_or_loss_in_savings = $0.00)

#[test]
declaration scope Test_Alava_04_Gain_Oracle:
  result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_Alava_04_Gain_Oracle:
  definition result.transmission_value_of_listed_securities equals $10,000.00
  definition result.ordinary_listed_capital_gain_or_loss equals $1,000.00
  definition result.option_for_the_special_levy equals true
  assertion (result.special_levy_applies = true)
  assertion (result.listed_securities_special_levy = $300.00)
  assertion (result.listed_gain_or_loss_in_savings = $0.00)
```
