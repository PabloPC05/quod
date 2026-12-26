> Using Navarre_capital_gains_specifics

# Tests (Coder) — W2-NA-19 art. 43

```catala
#[test]
declaration scope Test_W2NA19_NegativeMoneyEdge:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules

scope Test_W2NA19_NegativeMoneyEdge:
  definition result.capital_gain_valuation_case equals UnlistedSecurityWithoutIndependentMarketProof
  definition result.collective_investment_is_redemption equals false
  definition result.years_without_real_estate_income equals 0
  definition result.quoted_price_at_transmission equals $0
  definition result.agreed_price equals -$1
  definition result.net_equity_value equals $0
  definition result.average_profits_last_three_years equals $10
  definition result.liquidation_value equals $0
  definition result.nominal_value_received equals $0
  definition result.share_premium_received equals $0
  definition result.market_value_contributed_asset equals $0
  definition result.insurance_compensation equals $0
  definition result.damaged_part_of_acquisition_value equals $0
  definition result.damage_compensation_did_not_increase_wealth equals false
  definition result.real_right_acquisition_value equals $0
  definition result.years_of_real_right equals 0
  assertion result.specific_transmission_value = $50
  assertion result.specific_capital_gain = $0

#[test]
declaration scope Test_W2NA19_ZeroDivisorEdge:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules

scope Test_W2NA19_ZeroDivisorEdge:
  definition result.capital_gain_valuation_case equals UnlistedSecurityWithoutIndependentMarketProof
  definition result.collective_investment_is_redemption equals false
  definition result.years_without_real_estate_income equals 0
  definition result.quoted_price_at_transmission equals $0
  definition result.agreed_price equals $100
  definition result.net_equity_value equals $0
  definition result.average_profits_last_three_years equals $10
  definition result.liquidation_value equals $0
  definition result.nominal_value_received equals $0
  definition result.share_premium_received equals $0
  definition result.market_value_contributed_asset equals $0
  definition result.insurance_compensation equals $0
  definition result.damaged_part_of_acquisition_value equals $0
  definition result.damage_compensation_did_not_increase_wealth equals false
  definition result.real_right_acquisition_value equals $0
  definition result.years_of_real_right equals 0
  assertion result.specific_transmission_value = $100
  assertion result.specific_capital_gain = $0
```

```catala
#[test]
declaration scope Test_W2NA19_Proportional_Damage_Without_Wealth_Increase:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules
scope Test_W2NA19_Proportional_Damage_Without_Wealth_Increase:
  definition result.capital_gain_valuation_case equals Other
  definition result.collective_investment_is_redemption equals false
  definition result.years_without_real_estate_income equals 0
  definition result.quoted_price_at_transmission equals $0.00
  definition result.agreed_price equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.average_profits_last_three_years equals $0.00
  definition result.liquidation_value equals $0.00
  definition result.nominal_value_received equals $0.00
  definition result.share_premium_received equals $0.00
  definition result.market_value_contributed_asset equals $0.00
  definition result.insurance_compensation equals $80.00
  definition result.damaged_part_of_acquisition_value equals $60.00
  definition result.damage_compensation_did_not_increase_wealth equals true
  definition result.real_right_acquisition_value equals $0.00
  definition result.years_of_real_right equals 1
  assertion result.specific_capital_gain = $0.00
```
