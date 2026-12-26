> Using Bizkaia_capital_gains

# Oracle — W2-BI-09

Casos calculados desde los arts. 44, 45 y 46 de la NF 13/2013 de Bizkaia.

```catala
#[test]
declaration scope Test_W2BI09_Bizkaia_Negative_Capital_Loss:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss

scope Test_W2BI09_Bizkaia_Negative_Capital_Loss:
  definition result.real_acquisition_amount equals $1,000.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $900.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $900.00
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0.00
  assertion result.acquisition_value = $1,000.00
  assertion result.transmission_value = $900.00
  assertion result.capital_gain_or_loss = -$100.00

#[test]
declaration scope Test_W2BI09_Bizkaia_Transmission_Market_Floor:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss

scope Test_W2BI09_Bizkaia_Transmission_Market_Floor:
  definition result.real_acquisition_amount equals $1,000.00
  definition result.acquisition_expenses_and_taxes equals $100.00
  definition result.improvements_and_investments equals $50.00
  definition result.accumulated_depreciation equals $50.00
  definition result.real_transmission_amount equals $900.00
  definition result.transmission_expenses_and_taxes equals $100.00
  definition result.normal_market_value equals $1,200.00
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0.00
  assertion result.acquisition_value = $1,100.00
  assertion result.transmission_value = $1,100.00
  assertion result.capital_gain_or_loss = $0.00
```
