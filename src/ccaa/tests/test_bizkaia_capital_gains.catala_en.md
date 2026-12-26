> Using Bizkaia_capital_gains

# Tests Coder W2-BI-09. Valores calculados a mano desde los arts. 44, 45 y 46 de NF 13/2013.

```catala
#[test]
declaration scope Test_BI09_Ganancia:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_BI09_Ganancia:
  definition result.real_acquisition_amount equals $100.00
  definition result.acquisition_expenses_and_taxes equals $10.00
  definition result.improvements_and_investments equals $20.00
  definition result.accumulated_depreciation equals $5.00
  definition result.real_transmission_amount equals $200.00
  definition result.transmission_expenses_and_taxes equals $5.00
  definition result.normal_market_value equals $190.00
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0.00
  assertion result.acquisition_value = $125.00
  assertion result.transmission_value = $195.00
  assertion result.capital_gain_or_loss = $70.00

#[test]
declaration scope Test_BI09_Perdida_Conserva_Signo:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_BI09_Perdida_Conserva_Signo:
  definition result.real_acquisition_amount equals $1,000.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $100.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0.00
  assertion result.capital_gain_or_loss = -$900.00

```
