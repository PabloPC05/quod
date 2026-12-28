> Using Alava_listed_securities

# W2-VI-04 · Opción por el gravamen especial de valores cotizados · Coder

```catala
#[test]
declaration scope Test_VI04_value__1:
  output result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_VI04_value__1:
  definition result.transmission_value_of_listed_securities equals (-$1.00)
  definition result.ordinary_listed_capital_gain_or_loss equals (-$320.00)
  definition result.option_for_the_special_levy equals true
  assertion result.special_levy_applies = false
  assertion result.listed_securities_special_levy = $0.00
  assertion result.listed_gain_or_loss_in_savings = (-$320.00)
```

```catala
#[test]
declaration scope Test_VI04_value_0:
  output result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_VI04_value_0:
  definition result.transmission_value_of_listed_securities equals $0.00
  definition result.ordinary_listed_capital_gain_or_loss equals (-$320.00)
  definition result.option_for_the_special_levy equals true
  assertion result.special_levy_applies = false
  assertion result.listed_securities_special_levy = $0.00
  assertion result.listed_gain_or_loss_in_savings = (-$320.00)
```

```catala
#[test]
declaration scope Test_VI04_value_14999_99:
  output result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_VI04_value_14999_99:
  definition result.transmission_value_of_listed_securities equals $14,999.99
  definition result.ordinary_listed_capital_gain_or_loss equals (-$320.00)
  definition result.option_for_the_special_levy equals true
  assertion result.special_levy_applies = true
  assertion result.listed_securities_special_levy = $450.00
  assertion result.listed_gain_or_loss_in_savings = $0.00
```

```catala
#[test]
declaration scope Test_VI04_value_15000:
  output result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_VI04_value_15000:
  definition result.transmission_value_of_listed_securities equals $15,000.00
  definition result.ordinary_listed_capital_gain_or_loss equals (-$320.00)
  definition result.option_for_the_special_levy equals true
  assertion result.special_levy_applies = false
  assertion result.listed_securities_special_levy = $0.00
  assertion result.listed_gain_or_loss_in_savings = (-$320.00)
```

```catala
#[test]
declaration scope Test_VI04_value_15000_01:
  output result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_VI04_value_15000_01:
  definition result.transmission_value_of_listed_securities equals $15,000.01
  definition result.ordinary_listed_capital_gain_or_loss equals (-$320.00)
  definition result.option_for_the_special_levy equals true
  assertion result.special_levy_applies = false
  assertion result.listed_securities_special_levy = $0.00
  assertion result.listed_gain_or_loss_in_savings = (-$320.00)
```

```catala
#[test]
declaration scope Test_VI04_value_1000:
  output result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_VI04_value_1000:
  definition result.transmission_value_of_listed_securities equals $1,000.00
  definition result.ordinary_listed_capital_gain_or_loss equals (-$320.00)
  definition result.option_for_the_special_levy equals true
  assertion result.special_levy_applies = true
  assertion result.listed_securities_special_levy = $30.00
  assertion result.listed_gain_or_loss_in_savings = $0.00
```

```catala
#[test]
declaration scope Test_VI04_ordinary:
  output result scope Alava_listed_securities.AlavaListedSecuritiesSpecialLevy

scope Test_VI04_ordinary:
  definition result.transmission_value_of_listed_securities equals $5,000.00
  definition result.ordinary_listed_capital_gain_or_loss equals $250.00
  definition result.option_for_the_special_levy equals false
  assertion result.special_levy_applies = false
  assertion result.listed_securities_special_levy = $0.00
  assertion result.listed_gain_or_loss_in_savings = $250.00
```
